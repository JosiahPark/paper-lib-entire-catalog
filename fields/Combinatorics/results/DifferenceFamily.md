# Difference Family

Area `PaperLib.Combinatorics.DifferenceFamily` of DeepMind's PaperLib: 3 modules, 197 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 57 | Difference Families, Relative Difference Families, and Cyclic Verification |
| `Development` | 96 | Difference Family Development, Short Orbits, Multipliers, and `ZMod` Automorphisms |
| `Mirroring` | 44 | Block Mirroring, Mirror Equivalence, and Triple-Difference Correlation Signatures |

### Difference Families, Relative Difference Families, and Cyclic Verification

`PaperLib.Combinatorics.DifferenceFamily.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceFamily/Defs.lean) · 57 public theorems · 7 definitions · 1,150 lines

This module establishes the foundational theory, `@[to_additive]` multiplicative–additive bridges, counting identities, invariance and isomorphism transport lemmas, cyclic `ZMod` short-orbit subgroups, computable `List ℕ` `mergeSort` verification certificates, and concrete `[Nontrivial]` witnesses for:

1. **Difference families** (`Finset.IsMulDifferenceFamily`, `Finset.IsDifferenceFamily`).
2. **Subgroup-relative difference families** (`Finset.IsMulRelativeDifferenceFamily`, `Finset.IsRelativeDifferenceFamily`).
3. **Cyclic short-orbit subgroups in `ZMod v`** (`ZMod.zmodOrderSubgroup`, `ZMod.zmodOrderFinset`), including characteristicness under every additive automorphism of `ZMod v`.
4. **Computable `List ℕ` verification certificates for `ZMod v`** (`ZMod.listBlockToZMod`, `ZMod.listBlockDiffs`, `ZMod.listFamilyDiffs`, `ZMod.isDifferenceFamily_of_mergeSort_eq`, `ZMod.isRelativeDifferenceFamily_of_mergeSort_eq`).
5. **Concrete positive and negative witnesses** in `ZMod 13` and `ZMod 15`.

**Main declarations**

- `Finset.IsMulDifferenceFamily`, `Finset.IsDifferenceFamily`, `Finset.IsMulDifferenceFamily.counting_eq`, `Finset.IsDifferenceFamily.counting_eq`, `Finset.IsMulDifferenceFamily.pos`, `Finset.IsMulDifferenceFamily.lt_card_mul`, `Finset.isMulDifferenceFamily_unique_iff`, `Finset.isDifferenceFamily_unique_iff`, `Finset.IsMulDifferenceFamily.image_mul_right`, `Finset.IsDifferenceFamily.image_add_right`, `MulEquiv.isMulDifferenceFamily_map_iff`, `AddEquiv.isDifferenceFamily_map_iff`, `Finset.isMulDifferenceFamily_map_ofAdd_iff`, `Finset.isDifferenceFamily_map_ofMul_iff`.
- `Finset.IsMulRelativeDifferenceFamily`, `Finset.IsRelativeDifferenceFamily`, `Finset.IsMulRelativeDifferenceFamily.counting_eq`, `Finset.IsRelativeDifferenceFamily.counting_eq`, `Finset.isMulRelativeDifferenceFamily_bot_iff`, `Finset.isRelativeDifferenceFamily_bot_iff`, `Finset.isMulRelativeDifferenceFamily_unique_iff`, `Finset.isRelativeDifferenceFamily_unique_iff`, `Finset.IsMulRelativeDifferenceFamily.image_mul_right`, `Finset.IsRelativeDifferenceFamily.image_add_right`, `MulEquiv.isMulRelativeDifferenceFamily_map_iff`, `AddEquiv.isRelativeDifferenceFamily_map_iff`, `Finset.isMulRelativeDifferenceFamily_map_ofAdd_iff`, `Finset.isRelativeDifferenceFamily_map_ofMul_iff`.
- `ZMod.zmodOrderSubgroup`, `ZMod.mem_zmodOrderSubgroup_iff`, `ZMod.mem_zmodOrderSubgroup_iff_nsmul_eq_zero`, `ZMod.mem_zmodOrderSubgroup_iff_exists`, `ZMod.card_zmodOrderSubgroup`, `AddEquiv.map_zmodOrderSubgroup`, `ZMod.zmodOrderFinset`, `ZMod.mem_zmodOrderFinset_iff`, `ZMod.card_zmodOrderFinset`.
- `ZMod.listBlockToZMod`, `ZMod.listBlockDiffs`, `ZMod.listFamilyDiffs`, `ZMod.isDifferenceFamily_of_mergeSort_eq`, `ZMod.isRelativeDifferenceFamily_of_mergeSort_eq_of_dvd`, `ZMod.isRelativeDifferenceFamily_of_mergeSort_eq`.
- `Finset.isDifferenceFamily_zmod_thirteen`, `Finset.isMulDifferenceFamily_zmod_thirteen`, `Finset.not_isDifferenceFamily_zmod_thirteen`, `Finset.isRelativeDifferenceFamily_zmod_fifteen`, `Finset.isMulRelativeDifferenceFamily_zmod_fifteen`, `Finset.not_isRelativeDifferenceFamily_zmod_fifteen`.

**Literature-linked results**

- *theorem, related* — Computable mergeSort verification theorems and concrete ZMod 13 / ZMod 15 Steiner difference family witnesses. (57 declarations; Wilson 1972; Bose 1939; Buratti 1998)

**Sources**: [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Wilson 1972](https://doi.org/10.1016/0022-314x(72)90009-1), *Cyclotomy and difference families in elementary abelian groups*; [Buratti 1998](https://doi.org/10.1002/(sici)1520-6610(1998)6:3<165::aid-jcd1>3.0.co;2-d), *Recursive constructions for difference matrices and relative difference families*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*


### Difference Family Development, Short Orbits, Multipliers, and `ZMod` Automorphisms

`PaperLib.Combinatorics.DifferenceFamily.Development` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceFamily/Development.lean) · 96 public theorems · 20 definitions · 1,248 lines

This module develops the block-design geometry and symmetry theory of difference families and short-orbit relative difference families:

1. **Indexed block development (`Finset.DevelopedBlock`)**: for arbitrary `(v, k, l)`, developing a difference family `F : ι → Finset G` over `ι × G` produces a `Configuration.IsBlockDesign` of cardinality `Fintype.card ι * Fintype.card G` without collapsing repeated translates.
2. **Set-family development (`Finset.differenceFamilyDevelopment`)**: when `l = 1` and `2 ≤ k`, the translate map `ι × G → Finset G` is injective and produces a `(v, k, 1)`-BIBD (`Finset.IsBIBD`) and Steiner `2`-design (`Configuration.IsSteinerTwoDesign`) with `Fintype.card ι * v` blocks.
3. **Short-orbit / subgroup development (`Finset.subgroupDiffFamilyDevelopment`)**: for a `(v, k, k, 1)`-relative difference family relative to `H : AddSubgroup G` with `2 ≤ k`, adjoining the `v / k` right cosets `Finset.subgroupBlockCosets H` yields a `(v, k, 1)`-BIBD and Steiner `2`-design with `Fintype.card ι * v + v / k` blocks, with an explicit computable coset formula for `ZMod.zmodOrderSubgroup v k`.
4. **Multiplier equivalence and multiplier automorphism groups**: `Finset.AreMultiplierEquiv`, `Finset.IsDiffFamilyMultiplier`, `Finset.diffFamilyMultiplierAddSubgroup`, `Finset.diffFamilyMultiplierSubgroup`, induced `Configuration.Iso` equivalences, and induced `Configuration.Collineation` automorphisms on ordinary and `ZMod` short-orbit developments.
5. **`ZMod` unit-automorphism bridge (`ZMod.unitAddEquiv`, `ZMod.unitAddAut`)**: canonical equivalence `(ZMod v)ˣ ≃ (ZMod v ≃+ ZMod v)` and multiplicative isomorphism `(ZMod v)ˣ ≃* Multiplicative (ZMod v ≃+ ZMod v)`, reducing the order of `Finset.diffFamilyMultiplierAddSubgroup F` to a computable unit filter on `(ZMod v)ˣ`.

**Main declarations**

- `Finset.DevelopedBlock`, `Finset.mem_developedBlock_iff`, `Finset.card_developedBlock`, `Finset.pointCount_developedBlock`, `Finset.pairLineCount_developedBlock`, `Finset.IsDifferenceFamily.isBlockDesign_developedBlock`, `Finset.IsDifferenceFamily.isSteinerTwoDesign_developedBlock`.
- `Finset.differenceFamilyDevelopment`, `Finset.mem_differenceFamilyDevelopment_iff`, `Finset.IsDifferenceFamily.lt_group_card`, `Finset.IsDifferenceFamily.injective_translate`, `Finset.IsDifferenceFamily.card_differenceFamilyDevelopment`, `Finset.IsDifferenceFamily.isBIBD_differenceFamilyDevelopment`, `Finset.IsDifferenceFamily.isBlockDesign_differenceFamilyDevelopment`, `Finset.IsDifferenceFamily.isSteinerTwoDesign_differenceFamilyDevelopment`.
- `Finset.subgroupCosetFinset`, `Finset.subgroupBlockCosets`, `Finset.subgroupDiffFamilyDevelopment`, `Finset.card_subgroupCosetFinset`, `Finset.subgroupCosetFinset_eq_iff`, `Finset.card_subgroupBlockCosets`, `Finset.IsRelativeDifferenceFamily.injective_translate`, `Finset.IsRelativeDifferenceFamily.disjoint_differenceFamilyDevelopment_subgroupBlockCosets`, `Finset.IsRelativeDifferenceFamily.card_subgroupDiffFamilyDevelopment`, `Finset.IsRelativeDifferenceFamily.isBIBD_subgroupDiffFamilyDevelopment`, `Finset.IsRelativeDifferenceFamily.isSteinerTwoDesign_subgroupDiffFamilyDevelopment`, `ZMod.subgroupCosetFinset_zmodOrderSubgroup`, `ZMod.subgroupBlockCosets_zmodOrderSubgroup`.
- `Finset.AreMultiplierEquiv`, `Finset.AreMultiplierEquiv.isDifferenceFamily_iff`, `Finset.AreMultiplierEquiv.nonempty_iso_differenceFamilyDevelopment`, `Finset.AreMultiplierEquiv.nonempty_iso_zmodSubgroupDiffFamilyDevelopment`, `Finset.IsDiffFamilyMultiplier`, `Finset.diffFamilyMultiplierAddSubgroup`, `Finset.diffFamilyMultiplierSubgroup`, `Finset.IsDiffFamilyMultiplier.toCollineation`, `Finset.IsDiffFamilyMultiplier.toZModSubgroupCollineation`.
- `ZMod.unitAddEquiv`, `ZMod.addEquiv_apply_eq_mul`, `ZMod.unitAddEquiv_injective`, `ZMod.exists_unitAddEquiv_eq`, `ZMod.unitAddEquivEquiv`, `ZMod.unitAddAut`, `ZMod.card_diffFamilyMultiplierAddSubgroup_eq`, `ZMod.card_diffFamilyMultiplierAddSubgroup_eq_card_filter_coprime`.

**Literature-linked results**

- *theorem, close match* — BIBD/Steiner 2-design developments in ZMod 13 and ZMod 15 and computable multiplier-subgroup order reduction. (96 declarations; Bose 1939; Wilson 1972; Buratti 1998)

**Sources**: [Colbourn & Rosa 1999](https://doi.org/10.1093/oso/9780198535768.001.0001), *Triple Systems*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Bose 1939](https://doi.org/10.1111/j.1469-1809.1939.tb02219.x), *On the Construction of Balanced Incomplete Block Designs*; [Wilson 1972](https://doi.org/10.1016/0022-314x(72)90009-1), *Cyclotomy and difference families in elementary abelian groups*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Buratti 1998](https://doi.org/10.1002/(sici)1520-6610(1998)6:3<165::aid-jcd1>3.0.co;2-d), *Recursive constructions for difference matrices and relative difference families*


### Block Mirroring, Mirror Equivalence, and Triple-Difference Correlation Signatures

`PaperLib.Combinatorics.DifferenceFamily.Mirroring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DifferenceFamily/Mirroring.lean) · 44 public theorems · 15 definitions · 1,354 lines

This module develops block and family mirroring for additive difference families and subgroup-relative difference families, reduced mirroring enumeration bounds, multiplier-invariant triple-difference correlation signatures, fast computable `List ℕ` verification certificates in `ZMod v`, and concrete `[Nontrivial]` witnesses in `ZMod 13` and `ZMod 15`:

1. **Block mirroring (`Finset.mirrorBlock`)**: reflecting a finite subset `B ⊆ G` about a center `c : G` via `x ↦ c - x`, involution `mirrorBlock c (mirrorBlock c B) = B`, endpoint preservation `b₁, b₂ ∈ mirrorBlock (b₁ + b₂) B`, negation-translation decomposition, and invariance of internal difference counts `addDiffCount (mirrorBlock c B) (mirrorBlock c B) d`.
2. **Selective family mirroring (`Finset.mirrorFamily`)**: reflecting blocks indexed by a Boolean mask `s : ι → Bool`, preserving `(v, k, l)`-difference families and `(v, u, k, l)`-relative difference families, proving multiplier equivalence between complementary masks `s` and `fun i ↦ !s i` (via `AddEquiv.neg G` and shifts `fun i ↦ -c i`) and induced isomorphisms of set-family and short-orbit Steiner `2`-designs, symmetry breaking at a base index `i₀`, and exact reduced-mask counting (`2 ^ (t - 1)` for `t = v / (k * (k - 1))`).
3. **Multiplier-invariant triple-difference signatures (`Finset.blockTripleDiffs`, `Finset.tripleMatchCount`, `Finset.familyTripleMatchSig`)**: translation and automorphism invariance of scaled consecutive triple differences `(r₁ • (x - y), r₂ • (y - z))` and pairwise match counts, proving `AreMultiplierEquiv.familyTripleMatchSig_eq`.
4. **Computable `List ℕ` certificates in `ZMod v` (`ZMod.listTripleCodes`, `ZMod.listFamilyTripleSig`, `ZMod.listFamilyTripleSigFast`)**: linear-time sorted merge intersection counting, integer-packed triple codes, lexicographic list sorting, the insertion-sort evaluation bridge `ZMod.listFamilyTripleSig_eq_fast`, the exact multiset bridge `ZMod.ofList_listFamilyTripleSig_eq`, and the non-equivalence certificate `ZMod.not_areMultiplierEquiv_of_listFamilyTripleSig_ne`.
5. **Concrete `[Nontrivial]` witnesses**: mirroring of `(13, 3, 1)`-difference families in `ZMod 13` and `(15, 3, 3, 1)`-relative difference families in `ZMod 15`, and computable separation of non-multiplier-equivalent `(15, 3, 3, 1)`-relative difference families in `ZMod 15` via `ZMod.listFamilyTripleSig`.

**Main declarations**

- `Finset.mirrorBlock`, `Finset.mirrorBlock_def`, `Finset.mem_mirrorBlock_iff`, `Finset.card_mirrorBlock`, `Finset.mirrorBlock_mirrorBlock`, `Finset.mem_mirrorBlock_self_of_add`, `Finset.mirrorBlock_eq_image_neg_add`, `Finset.addDiffCount_mirrorBlock`.
- `Finset.mirrorFamily`, `Finset.mirrorFamily_def`, `Finset.mirrorFamily_apply_true`, `Finset.mirrorFamily_apply_false`, `Finset.mirrorFamily_false`, `Finset.card_mirrorFamily`, `Finset.isDifferenceFamily_mirrorFamily_iff`, `Finset.isRelativeDifferenceFamily_mirrorFamily_iff`, `Finset.areMultiplierEquiv_mirrorFamily_not`, `Finset.areMultiplierEquiv_mirrorFamily_all`, `Finset.nonempty_iso_differenceFamilyDevelopment_mirrorFamily_not`, `Finset.nonempty_iso_zmodSubgroupDiffFamilyDevelopment_mirrorFamily_not`, `Finset.exists_areMultiplierEquiv_mirrorFamily_false_at`, `Finset.IsDifferenceFamily.div_mul_pred_eq_card`, `Finset.IsRelativeDifferenceFamily.div_mul_pred_eq_card`, `Finset.card_reducedMirrorMasks`, `Finset.card_reducedMirrorMasks_of_one_le`.
- `Finset.blockTripleDiffs`, `Finset.tripleMatchCount`, `Finset.blockTripleDiffs_image_add_right`, `Finset.blockTripleDiffs_map_addEquiv`, `Finset.tripleMatchCount_image_add_right`, `Finset.tripleMatchCount_map_addEquiv`, `Finset.familyTripleMatchSig`, `Finset.AreMultiplierEquiv.familyTripleMatchSig_eq`.
- `ZMod.listTripleCodes`, `ZMod.listFamilyTripleSig`, `ZMod.listFamilyTripleSigFast`, `ZMod.listFamilyTripleSig_eq_fast`, `ZMod.ofList_listFamilyTripleSig_eq`, `ZMod.not_areMultiplierEquiv_of_listFamilyTripleSig_ne`.
- `Finset.isDifferenceFamily_mirror_zmod_thirteen`, `Finset.not_isDifferenceFamily_mirror_zmod_thirteen`, `Finset.isRelativeDifferenceFamily_mirror_zmod_fifteen`, `Finset.not_areMultiplierEquiv_mirror_zmod_fifteen`, `Finset.mirrorCount_zmod_thirteen_fifteen`.

**Literature-linked results**

- *theorem, related* — Multiplier invariance of triple-difference signatures, fast non-equivalence separation certificates, and ZMod 13 / 15 mirroring witnesses. (44 declarations; Wilson 1972; Colbourn & Dinitz 2006; Beth, Jungnickel & Lenz 1999)

**Sources**: [Colbourn & Rosa 1999](https://doi.org/10.1093/oso/9780198535768.001.0001), *Triple Systems*; [Beth, Jungnickel & Lenz 1999](https://doi.org/10.1017/cbo9780511549533), *Design Theory*; [Colbourn & Dinitz 2006](https://doi.org/10.1201/9781420010541), *Handbook of Combinatorial Designs*; [Wilson 1972](https://doi.org/10.1016/0022-314x(72)90009-1), *Cyclotomy and difference families in elementary abelian groups*


