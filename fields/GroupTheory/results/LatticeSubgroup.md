# Lattice Subgroup

Area `PaperLib.GroupTheory.LatticeSubgroup` of DeepMind's PaperLib: 5 modules, 375 public theorems, 41 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 124 | Lattice-Valued Subsets, $L$-Subgroups, and Level Cuts |
| `ClassicalPronormal` | 56 | Classical Subgroup Conjugation and Pronormal Subgroups |
| `Nilpotent` | 68 | Commutators, Descending Central Chains, and Nilpotent $L$-Subgroups |
| `Normalizer` | 101 | Conjugate $L$-Subgroups, Coset Normalizers, and Normal Closures |
| `Pronormal` | 26 | Pronormal, Maximal, and Nilpotent $L$-Subgroups |

### Lattice-Valued Subsets, $L$-Subgroups, and Level Cuts

`PaperLib.GroupTheory.LatticeSubgroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeSubgroup/Basic.lean) · 124 public theorems · 21 definitions · 1,275 lines

This module develops the foundational theory of lattice-valued subsets ($L$-subsets) and lattice-valued subgroups ($L$-subgroups) taking values in a complete lattice $L$:

- **$L$-subsets** (`LSubset`): tips `LSubset.tip`, tails `LSubset.tail`, level subsets `LSubset.level`, $L$-points `LSubset.point`, set products `LSubset.setProd` (associative on semigroups over an `Order.Frame`), images `LSubset.map` and preimages `LSubset.comap`, characteristic $L$-subsets `LSubset.char`, and the sup-property `LSubset.HasSupProperty`.
- **$L$-subgroups** (`IsLSubgroup`, `LSubgroup`): predicates and bundled structures for $L$-subgroups of a group $G$, their complete lattice structure, generated $L$-subgroups `LSubgroup.gen`, level-cut subgroups `LSubgroup.levelSubgroup`, characteristic $L$-subgroups `LSubgroup.ofSubgroup`, constant $L$-subgroups `LSubgroup.const`, trivial $L$-subgroups `LSubgroup.trivialSubgroup`, properness `LSubgroup.IsProperIn`, normality `LSubgroup.IsNormalIn`, and homomorphic images `LSubgroup.map` and preimages `LSubgroup.comap`.
- **Level-cut and generation theorems**: level-cut characterizations of $L$-subgroups, sub-objects, and normal $L$-subgroups (`isLSubgroup_iff_forall_nonempty_level`, `LSubgroup.IsLSubgroupOf_iff_level`, `LSubgroup.isNormalIn_iff_forall_nonempty_level`), together with the generation formula `LSubgroup.gen_form` and sup-property level formula `LSubgroup.gen_sup` over a frame.

**Main declarations**

- `LSubset.tip`, `LSubset.tail`, `LSubset.level`, `LSubset.point`, `LSubset.setProd`, `LSubset.map`, `LSubset.comap`, `LSubset.char`, `LSubset.HasSupProperty`.
- `IsLSubgroup`, `isLSubgroup_iff_forall_nonempty_level`, `LSubgroup`, `LSubgroup.gen`, `LSubgroup.levelSubgroup`, `LSubgroup.ofSubgroup`, `LSubgroup.const`, `LSubgroup.trivialSubgroup`, `LSubgroup.IsProperIn`, `LSubgroup.IsLSubgroupOf_iff_level`, `LSubgroup.IsNormalIn`, `LSubgroup.isNormalIn_iff_forall_nonempty_level`, `LSubgroup.map`, `LSubgroup.comap`, `LSubgroup.gen_form`, `LSubgroup.gen_sup`.

**Sources**: [Mordeson, Bhutani & Rosenfeld 2005](https://doi.org/10.1007/b12359), *Fuzzy Group Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Rosenfeld 1971](https://doi.org/10.1016/0022-247x(71)90199-5), *Fuzzy groups*; [Anthony & Sherwood 1979](https://doi.org/10.1016/0022-247x(79)90182-3), *Fuzzy groups redefined*; [Das 1981](https://doi.org/10.1016/0022-247x(81)90164-5), *Fuzzy groups and level subgroups*; [Liu 1982](https://doi.org/10.1016/0165-0114(82)90003-3), *Fuzzy invariant subgroups and fuzzy ideals*; [Ajmal & Thomas 1994](https://doi.org/10.1016/0020-0255(94)90064-7), *The lattices of fuzzy subgroups and fuzzy normal subgroups*


### Classical Subgroup Conjugation and Pronormal Subgroups

`PaperLib.GroupTheory.LatticeSubgroup.ClassicalPronormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeSubgroup/ClassicalPronormal.lean) · 56 public theorems · 4 definitions · 841 lines

This module develops classical subgroup conjugation `Subgroup.conj` and pronormality (`Subgroup.IsPronormal` and relative pronormality `Subgroup.IsPronormalIn`) on arbitrary groups:

1. **Subgroup conjugation (`Subgroup.conj`)**: `Subgroup.conj x H` is the image of `H` under `MulAut.conj x`, i.e. the subgroup $x H x^{-1}$, together with membership, group-action, lattice, normalizer, homomorphism, and `subgroupOf` APIs.
2. **Pronormal subgroups (`Subgroup.IsPronormal`, `Subgroup.IsPronormalIn`)**: `H` is pronormal in `G` if for every `x : G` there exists `y ∈ H ⊔ Subgroup.conj x H` with `Subgroup.conj y H = Subgroup.conj x H`; `H.IsPronormalIn K` holds iff `H ≤ K` and `(H.subgroupOf K).IsPronormal`.
3. **Permanence and structural theorems (in Lean with standard axioms)**:
- Normal subgroups, subgroups of index `2`, and maximal subgroups (`IsCoatom`) are pronormal.
- Pronormality passes to intermediate overgroups (`Subgroup.IsPronormal.of_le`, `Subgroup.IsPronormalIn.mono`), conjugates (`Subgroup.IsPronormal.conj'`), surjective images (`Subgroup.IsPronormal.map`), and any overgroup of `normalizer H` (making `normalizer H` both abnormal and self-normalizing).
- **Subnormality theorem**: every pronormal subnormal subgroup is normal (`Subgroup.IsPronormal.normal_of_isSubnormal` and `Subgroup.IsPronormalIn.normal_of_isSubnormal`).
- **Nilpotent rigidity**: in a nilpotent group (or nilpotent intermediate subgroup), pronormality coincides with normality (`Subgroup.IsPronormal.normal_iff_of_isNilpotent`).
4. **Non-abelian witnesses**:
- `alternatingGroup α` is pronormal in `Equiv.Perm α`.
- In `Equiv.Perm (Fin 4)` ($S_4$), the $8$-element Sylow $2$-subgroup `closure {Equiv.swap 1 3, c[0, 1, 2, 3]}` has index `3`, is pronormal, and is not normal.
- In `Equiv.Perm (Fin 4)` ($S_4$), `zpowers (Equiv.swap 0 1 * Equiv.swap 2 3)` is not pronormal.
- In `DihedralGroup 4`, `zpowers (DihedralGroup.sr 0)` is neither normal nor pronormal.

**Main declarations**

- `Subgroup.conj`, `Subgroup.conj_def`, `Subgroup.mem_conj_iff`, `Subgroup.conj_one`, `Subgroup.conj_mul`, `Subgroup.conj_inv`, `Subgroup.conj_conj_inv`, `Subgroup.conj_mono`, `Subgroup.conj_eq_self_of_normal`, `Subgroup.conj_map_hom`, `Subgroup.conj_subgroupOf`, `Subgroup.normalizer_conj`.
- `Subgroup.IsPronormal`, `Subgroup.isPronormal_def`, `Subgroup.isPronormal_iff`, `Subgroup.IsPronormalIn`, `Subgroup.isPronormalIn_def`, `Subgroup.isPronormalIn_iff`, `Subgroup.isPronormalIn_top_iff`, `Subgroup.isPronormalIn_iff_subgroupOf`.
- `Subgroup.Normal.isPronormal`, `Subgroup.IsPronormalIn.of_normal_subgroupOf`, `Subgroup.IsPronormal.of_le`, `Subgroup.IsPronormalIn.mono`, `Subgroup.IsPronormal.conj'`, `Subgroup.IsPronormal.exists_mem_sup_conj_eq`, `Subgroup.IsPronormalIn.map`, `Subgroup.IsPronormal.map`, `Subgroup.IsPronormal.of_index_eq_two`, `Subgroup.IsPronormal.normalizer`, `Subgroup.IsPronormal.of_isCoatom`, `Subgroup.IsPronormal.normal_of_isSubnormal`, `Subgroup.IsPronormalIn.normal_of_isSubnormal`, `Subgroup.IsPronormal.normal_iff_of_isNilpotent`, `Subgroup.IsPronormalIn.normal_subgroupOf_iff_of_isNilpotent`.
- `Subgroup.isPronormal_alternatingGroup`, `Subgroup.permFinFour_dihedral_witness`, `Subgroup.not_isPronormal_zpowers_permFinFour`, `Subgroup.not_isPronormal_zpowers_sr_dihedralFour`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Rose 1965](https://doi.org/10.1007/bf01112050), *Abnormal depth and hypereccentric length in finite soluble groups*


### Commutators, Descending Central Chains, and Nilpotent $L$-Subgroups

`PaperLib.GroupTheory.LatticeSubgroup.Nilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeSubgroup/Nilpotent.lean) · 68 public theorems · 5 definitions · 1,070 lines

This module develops commutator $L$-subgroups, descending central chains, nilpotent $L$-subgroups, ascending normalizer series, and subnormality in nilpotent $L$-groups over a complete lattice or frame $L$:

1. **Commutator $L$-subset and commutator $L$-subgroup (`LSubgroup.commSet`, `LSubgroup.commutator`)**: For `L`-subsets `θ₁ θ₂ : G → L`, `commSet θ₁ θ₂ x` takes `⨆ p : G × G, ⨆ (_ : ⁅p.1, p.2⁆ = x), θ₁ p.1 ⊓ θ₂ p.2` when `x` is a commutator and `LSubset.tail θ₁ ⊓ LSubset.tail θ₂` otherwise, and `commutator θ₁ θ₂ := gen (commSet θ₁ θ₂)`. Includes monotonicity, symmetry, identity/tip/tail bounds, containment under normality (`commutator_le_of_isNormalIn_left`, `commutator_le_of_isNormalIn_right`), normality of commutators over a frame (`commutator_isNormalIn`), and exact coincidence with classical subgroup commutators `Subgroup.commutator` (`commutator_ofSubgroup`).
2. **Descending central chain and nilpotency (`LSubgroup.descendingCentralChain`, `LSubgroup.IsNilpotent`)**: Defined inductively by `Z₀(η) = η` and `Z_{i+1}(η) = commutator (Z_i(η)) η`. Over a frame, each `Z_i(η)` is normal in `η` and the chain is antitone (`descendingCentralChain_isNormalIn`, `descendingCentralChain_antitone`). An `L`-subgroup `μ` is nilpotent (`LSubgroup.IsNilpotent μ`) when `LSubset.tip μ ≠ LSubset.tail μ` and `descendingCentralChain μ c = μ.trivialSubgroup` for some `c : ℕ`. On characteristic `L`-subgroups of proper subgroups over a nontrivial lattice, this matches `Group.IsNilpotent` (`ofSubgroup_isNilpotent_iff`).
3. **Normalizer series and nilpotent subnormality (`LSubgroup.normalizerSeries`)**: Over a frame, iterated coset normalizers `η₀ = η`, `η_{i+1} = normalizer η_i μ` satisfy `descendingCentralChain μ (c - i) ≤ normalizerSeries η μ i` for all `i ≤ c` whenever `η ≤ μ` shares the tip and tail of `μ` and `descendingCentralChain μ c = μ.trivialSubgroup` (`descendingCentralChain_le_normalizerSeries`). Consequently, the ascending normalizer series reaches `μ` in at most `c` steps (`normalizerSeries_eq_top_of_isNilpotent`), and every such `η` is subnormal in `μ` (`IsSubnormalIn.of_isNilpotent`).
4. **Non-abelian benchmark witness**: In `DihedralGroup 4 × Equiv.Perm (Fin 2)` over `Prop`, the characteristic `L`-subgroup of `DihedralGroup 4 × {1}` is nilpotent of class `2`, and the reflection subgroup `zpowers (DihedralGroup.sr 0) × {1}` has matching tip and tail, is subnormal, reaches the parent `L`-subgroup in two normalizer steps, and is not normal.

**Main declarations**

- `LSubgroup.commSet`, `LSubgroup.commSet_def`, `LSubgroup.commSet_apply_of_exists`, `LSubgroup.commSet_apply_of_not_exists`, `LSubgroup.le_commSet`, `LSubgroup.commSet_le`, `LSubgroup.commSet_le_iff`, `LSubgroup.tail_inf_tail_le_commSet`, `LSubgroup.commSet_mono`, `LSubgroup.commSet_apply_one`, `LSubgroup.commSet_le_of_le`, `LSubgroup.commSet_le_of_isNormalIn_right`, `LSubgroup.commSet_le_of_isNormalIn_left`.
- `LSubgroup.commutator`, `LSubgroup.commutator_def`, `LSubgroup.commutator_apply`, `LSubgroup.commSet_le_commutator`, `LSubgroup.commutator_le`, `LSubgroup.commutator_mono`, `LSubgroup.commutator_le_of_le`, `LSubgroup.commutator_comm`, `LSubgroup.commutator_apply_one`, `LSubgroup.commutator_tip`, `LSubgroup.tail_inf_tail_le_commutator_tail`, `LSubgroup.commutator_le_of_isNormalIn_right`, `LSubgroup.commutator_le_of_isNormalIn_left`, `LSubgroup.commutator_isNormalIn`, `LSubgroup.commutator_ofSubgroup`.
- `LSubgroup.descendingCentralChain`, `LSubgroup.descendingCentralChain_zero`, `LSubgroup.descendingCentralChain_succ`, `LSubgroup.descendingCentralChain_le`, `LSubgroup.descendingCentralChain_apply_one`, `LSubgroup.descendingCentralChain_tip`, `LSubgroup.descendingCentralChain_tail`, `LSubgroup.descendingCentralChain_isNormalIn`, `LSubgroup.descendingCentralChain_antitone`, `LSubgroup.IsNilpotent`, `LSubgroup.isNilpotent_def`, `LSubgroup.isNilpotent_iff`, `LSubgroup.ofSubgroup_isNilpotent_iff`.
- `LSubgroup.normalizerSeries`, `LSubgroup.normalizerSeries_zero`, `LSubgroup.normalizerSeries_succ`, `LSubgroup.normalizerSeries_le`, `LSubgroup.normalizerSeries_monotone`, `LSubgroup.normalizerSeries_isNormalIn_succ`, `LSubgroup.descendingCentralChain_le_normalizerSeries`, `LSubgroup.normalizerSeries_eq_of_descendingCentralChain_eq`, `LSubgroup.normalizerSeries_eq_top_of_isNilpotent`, `LSubgroup.IsSubnormalIn.of_descendingCentralChain_eq`, `LSubgroup.IsSubnormalIn.of_isNilpotent`, `LSubgroup.dihedralProdPerm_nilpotent_witness`.

**Sources**: [Mordeson, Bhutani & Rosenfeld 2005](https://doi.org/10.1007/b12359), *Fuzzy Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Ajmal & Thomas 1994](https://doi.org/10.1016/0020-0255(94)90064-7), *The lattices of fuzzy subgroups and fuzzy normal subgroups*; [Ajmal & Thomas 1995](https://doi.org/10.1016/0020-0255(94)00050-l), *A complete study of the lattices of fuzzy congruences and fuzzy normal subgroups*; [Mukherjee & Bhattacharya 1984](https://doi.org/10.1016/0020-0255(84)90050-1), *Fuzzy normal subgroups and fuzzy cosets*; [Liu 1982](https://doi.org/10.1016/0165-0114(82)90003-3), *Fuzzy invariant subgroups and fuzzy ideals*


### Conjugate $L$-Subgroups, Coset Normalizers, and Normal Closures

`PaperLib.GroupTheory.LatticeSubgroup.Normalizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeSubgroup/Normalizer.lean) · 101 public theorems · 8 definitions · 1,349 lines

This module develops conjugation of $L$-subgroups by $L$-points, coset-based normalizers, normal closures, and subnormality for lattice-valued subgroups ($L$-subgroups) over a complete lattice or frame $L$:

1. **Conjugate $L$-subgroups (`LSubgroup.conjPt`)**: For `η : LSubgroup G L`, `a : L`, and `z : G`, `η.conjPt a z` is the $L$-subgroup `fun x ↦ a ⊓ η (z * x * z⁻¹)`, together with its level-cut characterization (`LSubgroup.conjPt_eq_iff_levelSubgroup_conj`), frame commutation with homomorphic images (`LSubgroup.map_conjPt`) and set products (`LSubgroup.setProd_conjPt`, `LSubgroup.setProdNormal`), and normality criterion (`LSubgroup.isNormalIn_iff_forall_conjPt_le`).
2. **Coset normalizer (`LSubgroup.normalizer`)**: Defined directly over a frame $L$ via left/right $L$-point coset commutation `a_x ∘ η = η ∘ a_x`. `LSubgroup.normalizer η μ` is the largest $L$-subgroup of `μ` in which `η` is normal (`LSubgroup.isNormalIn_normalizer`, `LSubgroup.le_normalizer_of_isNormalIn`), characterized in general by the two-sided conjugate condition `η.conjPt a z ≤ η ∧ η.conjPt a z⁻¹ ≤ η` (`LSubgroup.normalizer_eq_iSup_conjPt_symm`), and in torsion or finite groups by the one-sided condition `η.conjPt a z ≤ η` (`LSubgroup.normalizer_eq_iSup_conjPt_of_isOfFinOrder`, `LSubgroup.normalizer_eq_iSup_conjPt_of_finite`).
3. **Normal closure and subnormality (`LSubgroup.normalClosure`, `LSubgroup.IsSubnormalIn`)**: Defined via the conjugate $L$-subset `LSubgroup.conjSet`, `LSubgroup.normalClosure η μ` is the smallest normal $L$-subgroup of `μ` containing `η` (`LSubgroup.isNormalIn_normalClosure`, `LSubgroup.normalClosure_le_of_isNormalIn`). Iterating normal closures produces `LSubgroup.normalClosureSeries`, and finite termination defines `LSubgroup.IsSubnormalIn`, characterized equivalently by ascending normal chains (`LSubgroup.isSubnormalIn_iff_exists_ascending_chain`).

**Main declarations**

- `LSubgroup.conjPt`, `LSubgroup.conjPt_def`, `LSubgroup.conjPt_apply`, `LSubgroup.conjPt_tip`, `LSubgroup.conjPt_le_of_point_mem`, `LSubgroup.conjPt_conjPt`, `LSubgroup.conjPt_of_isNormalIn`, `LSubgroup.IsNormalIn.conjPt_eq_of_tip_eq`, `LSubgroup.isNormalIn_iff_forall_conjPt_le`, `LSubgroup.conjPt_eq_iff_levelSubgroup_conj`.
- `LSubgroup.map_conjPt`, `LSubgroup.setProd_conjPt`, `LSubgroup.setProd_isLSubgroup_iff_comm`, `LSubgroup.setProd_normal_isLSubgroup`, `LSubgroup.setProdNormal`, `LSubgroup.setProdOfComm`.
- `LSubgroup.setProd_point_comm_iff`, `LSubgroup.normalizer`, `LSubgroup.normalizer_def`, `LSubgroup.normalizer_apply`, `LSubgroup.le_normalizer`, `LSubgroup.normalizer_le`, `LSubgroup.isNormalIn_normalizer`, `LSubgroup.le_normalizer_of_isNormalIn`, `LSubgroup.isNormalIn_iff_normalizer_eq`, `LSubgroup.normalizer_eq_iSup_conjPt_symm`, `LSubgroup.normalizer_eq_iSup_conjPt_of_isOfFinOrder`, `LSubgroup.normalizer_eq_iSup_conjPt_of_finite`.
- `LSubgroup.conjSet`, `LSubgroup.normalClosure`, `LSubgroup.le_normalClosure`, `LSubgroup.normalClosure_le`, `LSubgroup.isNormalIn_normalClosure`, `LSubgroup.normalClosure_le_of_isNormalIn`, `LSubgroup.conjPt_le_normalClosure`, `LSubgroup.normalClosureSeries`, `LSubgroup.IsSubnormalIn`, `LSubgroup.IsSubnormalIn.le`, `LSubgroup.isSubnormalIn_iff_exists_ascending_chain`.

**Sources**: [Mordeson, Bhutani & Rosenfeld 2005](https://doi.org/10.1007/b12359), *Fuzzy Group Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Mukherjee & Bhattacharya 1984](https://doi.org/10.1016/0020-0255(84)90050-1), *Fuzzy normal subgroups and fuzzy cosets*; [Ajmal & Prajapati 1992](https://doi.org/10.1016/0020-0255(92)90107-j), *Fuzzy cosets and fuzzy normal subgroups*; [Ajmal & Thomas 1994](https://doi.org/10.1016/0020-0255(94)90064-7), *The lattices of fuzzy subgroups and fuzzy normal subgroups*; [Ajmal & Thomas 1995](https://doi.org/10.1016/0020-0255(94)00050-l), *A complete study of the lattices of fuzzy congruences and fuzzy normal subgroups*


### Pronormal, Maximal, and Nilpotent $L$-Subgroups

`PaperLib.GroupTheory.LatticeSubgroup.Pronormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/LatticeSubgroup/Pronormal.lean) · 26 public theorems · 3 definitions · 694 lines

This module develops pronormal and maximal $L$-subgroups over a complete lattice or frame $L$, including level-cut reduction, homomorphic images, normalizers, set products with normal $L$-subgroups, maximality, subnormality, and nilpotent rigidity:

1. **Pronormality and maximality (`LSubgroup.IsPronormalIn`, `LSubgroup.IsMaximalIn`)**: An $L$-subgroup `η` is pronormal in `μ` if `η ≤ μ` and for every $L$-point `a_x ≤ μ` there exists `b_y ≤ η ⊔ η.conjPt a x` with `η.conjPt b y = η.conjPt a x`; it is maximal in `μ` if it is proper in `μ` (`LSubgroup.IsProperIn`) and admits no strictly intermediate $L$-subgroup.
2. **Permanence and structural theorems (in Lean with standard axioms)**:
- Reduction to and from classical pronormality on characteristic $L$-subgroups (`LSubgroup.ofSubgroup_isPronormalIn`, `LSubgroup.ofSubgroup_isPronormalIn_iff`).
- Level-cut subgroups over an upper well-ordered frame (`LSubgroup.IsPronormalIn.levelSubgroup`), surjective homomorphic images under the sup-property (`LSubgroup.IsPronormalIn.map`), and intermediate overgroups (`LSubgroup.IsPronormalIn.mono`).
- Normality implies pronormality (`LSubgroup.IsNormalIn.isPronormalIn`), coset normalizers of pronormal $L$-subgroups with matching tip are pronormal (`LSubgroup.IsPronormalIn.normalizer`), and set products of normal $L$-subgroups with pronormal $L$-subgroups of matching tip are pronormal (`LSubgroup.IsNormalIn.setProdNormal_isPronormalIn`).
- Maximality implies pronormality over any frame (`LSubgroup.IsMaximalIn.isPronormalIn`).
- **Subnormality theorem**: every pronormal subnormal $L$-subgroup over a frame is normal (`LSubgroup.IsPronormalIn.isNormalIn_of_isSubnormalIn`, `LSubgroup.IsPronormalIn.iff_isNormalIn_of_isSubnormalIn`).
- **Nilpotent rigidity**: in a nilpotent $L$-group over a frame, an $L$-subgroup sharing its tip and tail is normal iff it is pronormal (`LSubgroup.IsPronormalIn.isNormalIn_iff_of_isNilpotent`).
3. **Non-abelian witnesses**:
- In `Equiv.Perm (Fin 4)` over `Bool`, the characteristic $L$-subgroup of the $8$-element Sylow $2$-subgroup `closure {Equiv.swap 1 3, c[0, 1, 2, 3]}` is pronormal in `⊤` and not normal.
- In `DihedralGroup 4` over `Bool`, the characteristic $L$-subgroup of `zpowers (DihedralGroup.sr 0)` is not pronormal in `⊤`.

**Main declarations**

- `LSubgroup.IsPronormalIn`, `LSubgroup.isPronormalIn_def`, `LSubgroup.isPronormalIn_iff`, `LSubgroup.IsPronormalIn.le`, `LSubgroup.isPronormalIn_self`, `LSubgroup.IsPronormalIn.mono`.
- `LSubgroup.IsMaximalIn`, `LSubgroup.isMaximalIn_def`, `LSubgroup.isMaximalIn_iff`, `LSubgroup.IsMaximalIn.isProperIn`, `LSubgroup.IsMaximalIn.le`, `LSubgroup.IsMaximalIn.ne`, `LSubgroup.IsMaximalIn.eq_or_eq`.
- `LSubgroup.ofSubgroup_isPronormalIn`, `LSubgroup.ofSubgroup_isPronormalIn_iff`, `LSubgroup.IsPronormalIn.levelSubgroup`, `LSubgroup.IsPronormalIn.map`, `LSubgroup.IsNormalIn.isPronormalIn`, `LSubgroup.IsPronormalIn.normalizer`, `LSubgroup.IsNormalIn.setProdNormal_isPronormalIn`, `LSubgroup.IsMaximalIn.isPronormalIn`, `LSubgroup.IsPronormalIn.isNormalIn_of_isSubnormalIn`, `LSubgroup.IsPronormalIn.iff_isNormalIn_of_isSubnormalIn`, `LSubgroup.IsPronormalIn.isNormalIn_iff_of_isNilpotent`.
- `LSubgroup.permFinFour_dihedral_ofSubgroup_pronormal_not_normal`, `LSubgroup.dihedralFour_zpowers_sr_ofSubgroup_not_pronormal`.

**Sources**: [Mordeson, Bhutani & Rosenfeld 2005](https://doi.org/10.1007/b12359), *Fuzzy Group Theory*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Ajmal & Thomas 1994](https://doi.org/10.1016/0020-0255(94)90064-7), *The lattices of fuzzy subgroups and fuzzy normal subgroups*; [Ajmal & Prajapati 1992](https://doi.org/10.1016/0020-0255(92)90107-j), *Fuzzy cosets and fuzzy normal subgroups*; [Rose 1965](https://doi.org/10.1007/bf01112050), *Abnormal depth and hypereccentric length in finite soluble groups*; [Mukherjee & Bhattacharya 1984](https://doi.org/10.1016/0020-0255(84)90050-1), *Fuzzy normal subgroups and fuzzy cosets*


