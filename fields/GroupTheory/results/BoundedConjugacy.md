# Bounded Conjugacy

Area `PaperLib.GroupTheory.BoundedConjugacy` of DeepMind's PaperLib: 3 modules, 93 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 63 | Bounded Conjugacy Classes, Relative Centralizer Indices, and Logarithmic Rank Bounds |
| `GuralnickMaroti` | 10 | The Guralnick–Maróti and Neumann–Vaughan-Lee Derived-Subgroup Bounds |
| `Neumann` | 20 | Commuting-Subgroup Doubling, Dietzmann's Lemma, B. H. Neumann's Theorem, and Wiegold's 2-BFC |

### Bounded Conjugacy Classes, Relative Centralizer Indices, and Logarithmic Rank Bounds

`PaperLib.GroupTheory.BoundedConjugacy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedConjugacy/Basic.lean) · 63 public theorems · 5 definitions · 867 lines

Flags: 1 formalization caveat · states conjecture(s)

This module develops the foundational theory of groups with bounded finite conjugacy classes ($n$-BFC and BFC groups), the BFC-number invariant, relative centralizer indices and iterated Poincaré intersection bounds, logarithmic generating-rank and automorphism-order inequalities for finite groups, logarithmic relative generation over finite-index subgroups, and the canonical open centerless perfect BFC conjecture of Neumann and Vaughan-Lee (1977).

**Main declarations**

- **$n$-BFC groups and closure properties**: `Group.IsNBFC`, `Group.isNBFC_iff`, `Group.isNBFC_iff_orbit`, `Group.isNBFC_iff_centralizer_index`, `Group.IsNBFC.finite_conjClass`, `Group.IsNBFC.ncard_conjClass_le`, `Group.IsNBFC.finite_conjClass_carrier`, `Group.IsNBFC.ncard_conjClass_carrier_le`, `Group.IsNBFC.finiteIndex_centralizer`, `Group.IsNBFC.index_centralizer_le`, `Group.not_isNBFC_zero`, `Group.IsNBFC.one_le`, `Group.IsNBFC.mono`, `Group.isNBFC_one_iff_isMulCommutative`, `Group.instIsNBFCOneOfIsMulCommutative`, `Group.IsNBFC.two_le_of_not_isMulCommutative`, `Group.IsNBFC.two_le_of_center_eq_bot`, `Group.isNBFC_natCard`, `MulEquiv.isNBFC_iff`, `Subgroup.instIsNBFC`, `QuotientGroup.instIsNBFC`, `Prod.instIsNBFC`.
- **Relative centralizer index and iterated Poincaré bounds**: `Subgroup.centralizerIndex`, `Subgroup.centralizerIndex_def`, `Subgroup.centralizerIndex_top`, `Subgroup.centralizerIndex_bot`, `Subgroup.centralizerIndex_one`, `Subgroup.instFiniteIndexCentralizerSubgroupOf`, `Subgroup.centralizerIndex_pos`, `Subgroup.centralizerIndex_le`, `Subgroup.finiteIndex_iInf_centralizer_finset`, `Subgroup.relIndex_iInf_centralizer_finset_le`, `Subgroup.finiteIndex_iInf_centralizer_range`, `Subgroup.relIndex_iInf_centralizer_range_le`, `Group.IsNBFC.finiteIndex_center`, `Group.IsNBFC.index_center_le_pow_rank`, `Group.IsNBFC.natCard_le_pow_rank_of_center_eq_bot`.
- **BFC groups and the BFC-number**: `Group.IsBFC`, `Group.isBFC_iff`, `Group.IsBFC.of_isNBFC`, `Group.instIsBFCOfFinite`, `Group.IsBFC.finiteIndex_centralizer`, `Group.bfcNumber`, `Group.bfcNumber_def`, `Group.isNBFC_bfcNumber`, `Group.instIsNBFCBfcNumber`, `Group.bfcNumber_le_iff`, `Group.ncard_conjClass_le_bfcNumber`, `Group.one_le_bfcNumber`, `Group.bfcNumber_eq_one_iff`, `Group.two_le_bfcNumber_of_not_isMulCommutative`, `Group.exists_ncard_conjClass_eq_bfcNumber`, `MulEquiv.bfcNumber_eq`, `Subgroup.instIsBFC`, `Subgroup.bfcNumber_le`, `QuotientGroup.instIsBFC`, `QuotientGroup.bfcNumber_le`, `Prod.instIsBFC`, `Prod.bfcNumber_le`.
- **Logarithmic rank, automorphism group order, and relative generation**: `Subgroup.exists_finset_sup_closure_eq_top_and_two_pow_le_index`, `Subgroup.exists_fin_sup_closure_eq_top_and_le_logb_index`, `Group.two_pow_rank_le_natCard`, `Group.rank_le_logb_natCard`, `MulAut.finite_of_finite`, `MulAut.natCard_le_pow_rank`, `MulAut.natCard_le_rpow_logb`, `MulAut.natCard_lt_pow_rank`, `MulAut.natCard_lt_rpow_logb`.
- **Non-degenerate benchmark witness and Neumann–Vaughan-Lee conjecture**: `Equiv.Perm.bfcNumber_fin_three`, `Group.NeumannVaughanLeeConjecture`, `Group.neumannVaughanLeeConjecture_def`, `Group.neumannVaughanLeeConjecture_iff`, `Group.neumannVaughanLeeConjecture_iff_isNBFC`, `Group.neumannVaughanLeeConjecture_univ_iff`, `Group.natCard_le_bfcNumber_sq_of_neumannVaughanLee`, `Group.natCard_le_sq_of_neumannVaughanLee`, `Group.natCard_le_bfcNumber_sq_of_subsingleton`.

**Literature-linked results**

- *conjecture, exact match* — Open Neumann–Vaughan-Lee conjecture asserting that every finite centerless perfect group G satisfies |G| ≤ bfc(G)². (1 declaration; Neumann & Vaughan-Lee 1977)
- *theorem, close match* — Centralizer-index characterizations, monotonicity, subgroup/quotient/product stability, and finite-center-index bounds for n-BFC groups. (46 declarations; Neumann 1954)
- *theorem, close match* — Logarithmic generating-rank bounds and automorphism-group cardinality estimates |Aut(G)| ≤ |G|^{log₂ |G|} for finite and BFC groups. (11 declarations; Segal 1999)
- *theorem, close match* — Equivalent formulations and universe-polymorphic consequences of the Neumann–Vaughan-Lee conjecture on finite centerless perfect BFC groups. (6 declarations; Neumann & Vaughan-Lee 1977)

**Sources**: [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Neumann & Vaughan-Lee 1977](https://doi.org/10.1112/plms/s3-35.2.213), *An Essay on BFC Groups*; [Segal 1999](https://doi.org/10.1093/qjmath/50.200.505), *On groups with bounded conjugacy classes*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### The Guralnick–Maróti and Neumann–Vaughan-Lee Derived-Subgroup Bounds

`PaperLib.GroupTheory.BoundedConjugacy.GuralnickMaroti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedConjugacy/GuralnickMaroti.lean) · 10 public theorems · 0 definitions · 191 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module states the quantitative derived-subgroup bound of Guralnick and Maróti (2011) for groups with bounded finite conjugacy classes ($n$-BFC groups with $n > 1$) as an isolated missing pillar megatheorem, provides its specializations to the BFC-number of BFC groups, deduces the uniform Neumann–Vaughan-Lee bound (1977) across all $n \in \mathbb{N}$, and proves in Lean with standard axioms both the $n = 2$ base case (via Wiegold's theorem, witnessed by `DihedralGroup 4`) and the $n = 1$ sharpness witness (`Multiplicative (ZMod 3)`).

**Megatheorems (literature results taken as axioms)**

- `guralnick_maroti_commutator_bound` — Guralnick–Maróti Derived-Subgroup Bound [Guralnick & Maróti 2011]

**Main declarations**

- **Guralnick–Maróti derived-subgroup bound**: `Group.guralnick_maroti_commutator_bound`, `Group.guralnick_maroti_natCard_commutator_lt`, `Group.bfcNumber_guralnick_maroti_lt`, `Group.bfcNumber_guralnick_maroti_lt_of_not_isMulCommutative`.
- **Neumann–Vaughan-Lee derived-subgroup bound**: `Group.neumann_vaughanLee_commutator_bound`, `Group.neumann_vaughanLee_natCard_commutator_le`, `Group.bfcNumber_neumann_vaughanLee_le`.
- **Unconditional base case ($n = 2$) and sharpness ($n = 1$) under standard Lean axioms**: `Group.guralnick_maroti_base_two`, `Group.guralnick_maroti_base_two_witness`, `Group.guralnick_maroti_sharpness_at_one`, `Group.guralnick_maroti_sharpness_at_one_witness`.

**Literature-linked results**

- *theorem, exact match* — Guralnick–Maróti theorem proving that every group G with maximum conjugacy class size n ≥ 2 has finite derived subgroup of order strictly less than n^{(7 + log₂ n)/2}. (1 declaration; Guralnick & Maróti 2011)
- *theorem, close match* — Corollaries of the Guralnick–Maróti commutator bound for Nat.card [G, G] and bfc(G), together with unconditional base-case n = 2 and sharpness n = 1 witnesses. (7 declarations; Guralnick & Maróti 2011)
- *theorem, close match* — Deduction of the classical Neumann–Vaughan-Lee exponent bound |[G, G]| ≤ n^{(1 + 5 log₂ n)/2} from the sharper Guralnick–Maróti inequality for n ≥ 2. (3 declarations; Neumann & Vaughan-Lee 1977)

**Sources**: [Guralnick & Maróti 2011](https://doi.org/10.1016/j.aim.2010.06.023), *Average dimension of fixed point spaces with applications*; [Neumann & Vaughan-Lee 1977](https://doi.org/10.1112/plms/s3-35.2.213), *An Essay on BFC Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Commuting-Subgroup Doubling, Dietzmann's Lemma, B. H. Neumann's Theorem, and Wiegold's 2-BFC

`PaperLib.GroupTheory.BoundedConjugacy.Neumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/BoundedConjugacy/Neumann.lean) · 20 public theorems · 0 definitions · 937 lines

This module proves B. H. Neumann's characterization of BFC groups as precisely the groups with finite derived subgroup, Wiegold's sharp structural and cardinality bounds for $2$-BFC groups, and the supporting conjugacy-doubling and word-reduction infrastructure:

1. **Commuting-subgroup conjugacy growth and bounded centralizer chain**: conjugating a product $h c$ ($h \in H$, $c \in C_G(H)$) by $u v$ ($u \in H$, $v \in C_G(H)$) splits coordinatewise, forcing any non-commuting pair $c, v \in C_G(H)$ with $[c, v] \notin [H, H]$ to at least double conjugacy class size when adjoining $c, v$ to $H$. Iterating at most $\lfloor \log_2 n \rfloor$ times in an $n$-BFC group yields a finitely generated subgroup $H \le G$ with $\mathrm{rank}(H) \le 2 \lfloor \log_2 n \rfloor$ and $[C_G(H), C_G(H)] \le [H, H]$.
2. **Dietzmann's lemma**: a finite subset $S \subseteq G$ closed under conjugation and inversion whose elements have order bounded by $M$ generates a finite subgroup $\langle S \rangle$ in which every element is a product of at most $(M - 1)|S|$ elements of $S$. Central transfer and Schur's finite-commutator-set and finite-central-quotient theorems are imported from `PaperLib.GroupTheory.QuotientGroup.CentralQuotient` and `Mathlib.GroupTheory.Schreier`.
3. **B. H. Neumann's theorem**: a group $G$ is BFC if and only if $[G, G]$ is finite, and whenever $[G, G]$ is finite, $G$ is $|[G, G]|$-BFC with $\mathrm{bfc}(G) \le |[G, G]|$.
4. **Wiegold's $2$-BFC theorem**: every $2$-BFC group satisfies $[G, G] \le Z(G)$, is nilpotent of class at most $2$, and satisfies $|[G, G]| \le 2$, with both bounds attained on `DihedralGroup 4` (reusing `DihedralGroup.card_commutator_four` from `PaperLib.GroupTheory.Commutator.CommutingProbability`).
5. **Infinite-dihedral sharpness witness**: the infinite dihedral group `DihedralGroup 0` has an infinite conjugacy class at `sr 0`, is not BFC, and has infinite derived subgroup.

**Main declarations**

- **Commuting-subgroup doubling and centralizer chain**: `Subgroup.conj_mul_conj_eq_of_mem_centralizer`, `Subgroup.injOn_prod_conj_mul_of_mem_centralizer`, `Subgroup.two_mul_ncard_conjClass_le_sup_closure`, `Group.IsNBFC.two_mul_ncard_conjClass_le_sup_closure`, `Group.IsNBFC.exists_fg_rank_le_and_commutator_centralizer_le`.
- **Dietzmann's lemma**: `Subgroup.exists_list_prod_length_le_of_conj_inv_of_orderOf_le`, `Subgroup.finite_closure_of_conj_inv_of_orderOf_le`.
- **B. H. Neumann's theorem**: `Group.IsNBFC.finite_commutator`, `Group.IsBFC.finite_commutator`, `Group.isNBFC_card_commutator`, `Group.bfcNumber_le_card_commutator`, `Group.isBFC_iff_finite_commutator`.
- **Wiegold's $2$-BFC theorem**: `Group.IsNBFC.commutator_le_center_of_two`, `Group.IsNBFC.isNilpotent_of_two`, `Group.IsNBFC.nilpotencyClass_le_two_of_two`, `Group.IsNBFC.ncard_commutator_le_two_of_two`, `DihedralGroup.bfcNumber_four`.
- **Infinite-dihedral sharpness witness**: `DihedralGroup.infinite_conjClass_sr_zero`, `DihedralGroup.not_isBFC_zero`, `DihedralGroup.infinite_commutator_zero`.

**Literature-linked results**

- *theorem, exact match* — Commuting-subgroup conjugacy-doubling chain, Dietzmann's bounded-order normal-subset lemma, and B. H. Neumann's theorem equating BFC groups with groups having finite derived subgroup. (15 declarations; Neumann 1954)
- *theorem, exact match* — Wiegold's 2-BFC theorem proving that every 2-BFC group has central derived subgroup of order at most 2 and nilpotency class at most 2, attained on D₈. (5 declarations; Wiegold 1957)

**Sources**: [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Wiegold 1957](https://doi.org/10.1098/rspa.1957.0007), *Groups with boundedly finite classes of conjugate elements*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


