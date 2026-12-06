# Sequenceable

Area `PaperLib.GroupTheory.Sequenceable` of DeepMind's PaperLib: 10 modules, 345 public theorems, 53 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianInduction` | 12 | Primary-Factor Induction and Splitting for Finite Abelian Groups |
| `AndersonIhrig` | 22 | The Anderson–Ihrig Solvable Binary Group Sequencing Theorem |
| `Basic` | 108 | Sequenceable, Binary, R-Sequenceable, and Terraced Groups |
| `FriedlanderGordonMiller` | 22 | The Friedlander–Gordon–Miller Abelian R-Sequenceability Theorem |
| `ProductInt` | 9 | Subset Sequenceability in `ℤ` and Products with `ℤ` |
| `SmallGroups` | 29 | Small-Group Witnesses for Sequenceable, Binary, R-Sequenceable, and Terraced Groups |
| `Subset` | 43 | Subset Sequenceability, Group Bridges, and Canonical Open Conjectures |
| `WeakSequenceable` | 53 | Weak Sequenceability of Subsets and Multisets |
| `ZModPerm` | 35 | Full-Cycle Permutations and Difference-Orthogonal Permutations on `ZMod` |
| `ZeroSumRamsey` | 12 | Zero-Sum-Free Ramsey Bounds and Weak-Sequenceability Extensions |

### Primary-Factor Induction and Splitting for Finite Abelian Groups

`PaperLib.GroupTheory.Sequenceable.AbelianInduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/AbelianInduction.lean) · 12 public theorems · 8 definitions · 494 lines

This module provides reusable structural induction and splitting principles for finite abelian groups built on top of `AddCommGroup.exists_pi_zmod_prime_pow_pos_addEquiv`:

1. **Primary-factor separation (`AddCommGroup.exists_addEquiv_pi_zmod_two_prod`)**: every finite additive abelian group decomposes as `(Fin k → ZMod 2) × (∀ j : Fin r, ZMod (m j))`, where each remaining cyclic modulus `m j` is either an odd integer `> 1` or a power `2 ^ n` with `2 ≤ n`.
2. **Primary-factor induction**: additive and multiplicative induction principles (both standalone and with a fixed ambient direct factor `N`) reducing any isomorphism-invariant property of finite abelian groups (or `N × H`) to elementary abelian $2$-groups, odd-order cyclic extensions `ZMod m` (`Odd m`, `1 < m`), and $2$-power cyclic extensions `ZMod (2 ^ n)` (`2 ≤ n`).
3. **Even-order $2$-power splitting**: every finite abelian group of even order splits off a nontrivial cyclic $2$-power direct factor `ZMod (2 ^ l)` (`1 ≤ l`).
4. **Elementary abelian $2$-group characterization**: every finite group satisfying `∀ x : G, x ^ 2 = 1` is isomorphic to `Multiplicative (Fin k → ZMod 2)` for some `k : ℕ`.

**Main declarations**

- `AddCommGroup.exists_addEquiv_pi_zmod_two_prod`: separates all `ZMod 2` factors from odd (`> 1`) and `2 ^ n` (`2 ≤ n`) cyclic factors.
- `AddCommGroup.induction_on_elementaryAbelianTwo_and_zmod`, `AddCommGroup.prod_induction_on_elementaryAbelianTwo_and_zmod`: additive primary-factor induction principles (standalone and with a fixed direct factor `N`).
- `CommGroup.induction_on_elementaryAbelianTwo_and_zmod`, `CommGroup.prod_induction_on_elementaryAbelianTwo_and_zmod`: multiplicative primary-factor induction principles (standalone and with a fixed direct factor `N`).
- `AddCommGroup.exists_addEquiv_zmod_two_pow_prod_of_even_card`, `CommGroup.exists_mulEquiv_zmod_two_pow_prod_of_even_card`, `CommGroup.exists_mulEquiv_zmod_two_pow_prod_of_even_natCard`: splitting off a nontrivial $2$-power cyclic factor from an even-order finite abelian group.
- `Group.exists_mulEquiv_elementaryAbelianTwo_of_sq_eq_one`: classification of finite groups of exponent dividing $2$.
- `AddCommGroup.exists_addEquiv_pi_zmod_two_prod_zmod_twelve`, `CommGroup.exists_mulEquiv_zmod_two_pow_prod_zmod_six`, `Group.exists_mulEquiv_elementaryAbelianTwo_klein`: concrete witnesses on nontrivial finite abelian groups.

**Literature-linked results**

- *theorem, broader than source* — Proves primary-factor splitting and structural induction principles for finite abelian groups and elementary abelian 2-groups. (12 declarations; Lang 2002; Rotman 1995)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*


### The Anderson–Ihrig Solvable Binary Group Sequencing Theorem

`PaperLib.GroupTheory.Sequenceable.AndersonIhrig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/AndersonIhrig.lean) · 22 public theorems · 4 definitions · 448 lines

Classification of sequenceability for finite solvable binary groups (Anderson–Ihrig, 1993): every finite solvable group possessing a unique element of order $2$, except the quaternion group $Q_8$ (`QuaternionGroup 2`), is sequenceable.

**Main declarations**

- `QuaternionGroup.isSolvable`, `DihedralGroup.isSolvable`, `QuaternionGroup.isBinaryGroup`, `QuaternionGroup.nonempty_mulEquiv_two_iff`.
- `IsSequenceable.isBinaryGroup`, `IsAddSequenceable.isAddBinaryGroup`, `isSequenceable_and_not_isBinaryGroup_multiplicative_zmod_one`: Gordon's necessity theorem and `[Nontrivial G]` sharpness witness.
- `isSequenceable_quaternionGroup_three`, `not_comm_and_isBinaryGroup_and_isSequenceable_quaternionGroup_three`, `isBinaryGroup_and_isSequenceable_multiplicative_zmod_four`: base-case witnesses.
- `isSolvable_and_isBinaryGroup_and_not_isSequenceable_quaternionGroup_two`, `isSolvable_and_not_isBinaryGroup_and_not_isSequenceable_dihedralGroup_three`, `isSolvable_and_not_isBinaryGroup_and_not_isSequenceable_klein`, `infinite_and_isSolvable_and_isBinaryGroup_and_not_isSequenceable_int_prod_zmod_two`: hypothesis-sharpness counterexamples.
- `Group.IsSolvable.isSequenceable_of_isBinaryGroup`: the Anderson–Ihrig solvable binary group sequencing theorem.
- `AddGroup.IsSolvable.isAddSequenceable_of_isAddBinaryGroup`, `CommGroup.isSequenceable_of_isBinaryGroup`, `CommGroup.isSequenceable_iff_isBinaryGroup`, `AddCommGroup.isAddSequenceable_iff_isAddBinaryGroup`, `QuaternionGroup.isSequenceable_iff`, `Group.IsSolvable.isSequenceable_prod_zmod_two_pow_of_odd_natCard`, `Group.IsSolvable.isSequenceable_prod_zmod_two_pow_of_odd`: corollaries for additive groups, abelian groups, dicyclic groups, and odd-by-cyclic-$2$-power direct products.

**Literature-linked results**

- *theorem, exact match* — Stating the Anderson–Ihrig (1993) classification that every finite solvable binary group other than Q₈ is sequenceable. (1 declaration; Anderson & Ihrig 1993)
- *theorem, exact match* — Proves Gordon's (1961) abelian sequenceability characterization (necessity unconditionally and sufficiency via Anderson–Ihrig). (6 declarations; Gordon 1961; Anderson & Ihrig 1993)
- *theorem, close match* — Proves solvability/binary criteria, sharpness witnesses (Q₈, D₆, V₄, ℤ × ℤ/2ℤ), and corollaries of the Anderson–Ihrig theorem. (15 declarations; Anderson & Ihrig 1993; Gordon 1961)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Anderson & Ihrig 1993](https://doi.org/10.1002/jcd.3180010103), *Every finite solvable group with a unique element of order two, except the quaternion group, has a symmetric sequencing*; [Gordon 1961](https://doi.org/10.2140/pjm.1961.11.1309), *Sequences in groups with distinct partial products*


### Sequenceable, Binary, R-Sequenceable, and Terraced Groups

`PaperLib.GroupTheory.Sequenceable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/Basic.lean) · 108 public theorems · 16 definitions · 991 lines

Flags: states conjecture(s)

Foundational definitions and structural API for combinatorial group sequencings: consecutive quotients/differences and partial products/sums, sequenceable groups, binary groups, R-sequenceable groups, terraced groups, and canonical open conjecture predicates.

**Main declarations**

- `consecutiveQuotient`, `addConsecutiveDiff`, `partialProd`, `partialSum`, `consecutiveQuotient_partialProd`, `partialProd_consecutiveQuotient`, `prod_consecutiveQuotient`.
- `IsSequencing`, `IsPartialProductSequencing`, `IsSequenceable`, `isSequenceable_of_subsingleton`, `IsSequenceable.prod_univ_ne_one` (with additive counterparts).
- `IsBinaryGroup`, `isBinaryGroup_iff_existsUnique_sq_eq_one`, `sq_eq_one_iff_eq_one_of_odd_card`, `sq_eq_one_iff_eq_one_of_odd_natCard`, `isBinaryGroup_prod_of_odd_card`, `isBinaryGroup_prod_of_odd_natCard`, `isAddBinaryGroup_zmod_two_mul`, `isAddBinaryGroup_zmod_two_pow`, `isBinaryGroup_prod_zmod_two_pow_of_odd`, `isBinaryGroup_prod_zmod_two_pow_of_odd_natCard`, `isSolvable_prod_zmod_two_pow`, `not_nonempty_mulEquiv_quaternionGroup_of_odd_prod_zmod_two_pow`, `not_nonempty_mulEquiv_quaternionGroup_of_odd_natCard_prod_zmod_two_pow`.
- `rConsecutiveQuotient`, `addRConsecutiveDiff`, `IsRSequencing`, `IsRSequenceable`.
- `IsTerrace`, `IsNormalizedTerrace`, `IsTerraced`, `IsSequenceable.isTerraced`, `isTerraced_iff_isSequenceable_of_sq_eq_one`.
- `KeedwellConjectureFor`, `KeedwellConjecture`, `keedwellConjecture_iff_finite`, `BaileyConjectureFor`, `BaileyConjecture`, `baileyConjecture_iff_finite`.

**Literature-linked results**

- *conjecture, exact match* — Formulates Keedwell's conjecture that every finite non-abelian group other than D₆, D₈, Q₈ is sequenceable. (2 declarations; Keedwell 1981; Ollis 2013)
- *conjecture, exact match* — Formulates Bailey's conjecture that every finite group other than non-cyclic elementary abelian 2-groups is terraced. (2 declarations; Bailey 1984; Ollis 2013)
- *theorem, close match* — Proves structural equivalences and basic properties of group sequencings, partial products, and binary groups. (57 declarations; Gordon 1961; Ollis 2013)
- *theorem, close match* — Proves basic characterizations and functoriality lemmas for R-sequencings and R-sequenceable groups. (20 declarations; Ringel 1974; Ollis 2013)
- *theorem, close match* — Proves basic characterizations, normalization, and functoriality lemmas for terraces and terraced groups. (25 declarations; Bailey 1984; Ollis 2013)
- *theorem, close match* — Proves definitional and [Finite G]-quantification equivalences for KeedwellConjecture. (3 declarations; Keedwell 1981; Ollis 2013)
- *theorem, close match* — Proves definitional and [Finite G]-quantification equivalences for BaileyConjecture. (3 declarations; Bailey 1984; Ollis 2013)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Gordon 1961](https://doi.org/10.2140/pjm.1961.11.1309), *Sequences in groups with distinct partial products*; [Ollis 2013](https://doi.org/10.37236/30), *Sequenceable Groups and Related Topics*; [Ringel 1974](https://doi.org/10.1007/978-3-642-65759-7), *Map Color Theorem*; [Bailey 1984](https://doi.org/10.1111/j.2517-6161.1984.tb01305.x), *Quasi-Complete Latin Squares: Construction and Randomization*; [Keedwell 1981](https://doi.org/10.1016/0012-365x(81)90220-x), *On the sequenceability of non-abelian groups of order pq*


### The Friedlander–Gordon–Miller Abelian R-Sequenceability Theorem

`PaperLib.GroupTheory.Sequenceable.FriedlanderGordonMiller` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/FriedlanderGordonMiller.lean) · 22 public theorems · 1 definitions · 356 lines

Canonical module for the Friedlander–Gordon–Miller (1978) conjecture proved by Alspach–Kreher–Pastine (*Australas. J. Combin.* 67 (2017), 11–24, Theorem 1.2): a finite commutative group is R-sequenceable if and only if it is not binary (equivalently, its Sylow $2$-subgroup is trivial or non-cyclic).

**Main declarations**

- `isRSequenceable_of_subsingleton`, `isAddRSequenceable_of_subsingleton`: trivial-group R-sequenceability under standard Lean axioms.
- `IsRSequenceable.prod_univ_map_eq_one`, `IsAddRSequenceable.sum_univ_map_eq_zero`, `IsRSequenceable.prod_univ_eq_one`, `IsAddRSequenceable.sum_univ_eq_zero`, `IsRSequenceable.not_isBinaryGroup`, `IsAddRSequenceable.not_isAddBinaryGroup`, `CommGroup.not_isSequenceable_and_isRSequenceable`, `AddCommGroup.not_isAddSequenceable_and_isAddRSequenceable`: standard-axioms obstructions and necessity half of the FGM theorem.
- `not_isAddBinaryGroup_and_isAddRSequenceable_zmod_three`, `not_isAddBinaryGroup_and_isAddRSequenceable_zmod_two_prod`: nontrivial base-case witnesses under standard Lean axioms.
- `isAddBinaryGroup_and_not_isAddRSequenceable_zmod_two`, `isAddBinaryGroup_and_not_isAddRSequenceable_zmod_four`, `infinite_and_not_isAddBinaryGroup_and_not_isAddRSequenceable_int`, `not_isRSequenceable_dihedralGroup_three`, `not_comm_and_not_isBinaryGroup_and_not_isRSequenceable_dihedralGroup_three`: hypothesis-sharpness counterexamples under standard Lean axioms.
- `CommGroup.isRSequenceable_of_not_isBinaryGroup`, `AddCommGroup.isAddRSequenceable_of_not_isAddBinaryGroup`, `CommGroup.isRSequenceable_iff_not_isBinaryGroup`, `AddCommGroup.isAddRSequenceable_iff_not_isAddBinaryGroup`: unconditional `[AKP]` Theorem 1.2 and iff characterizations under standard Lean axioms.
- `CommGroup.isSequenceable_or_isRSequenceable`, `AddCommGroup.isAddSequenceable_or_isAddRSequenceable`, `Subgroup.isSubsetSequenceable_sdiff_one_of_finite`, `AddSubgroup.isAddSubsetSequenceable_sdiff_zero_of_finite`: unconditional dichotomy and punctured-subgroup subset-sequenceability consequences (combining `[AKP]` with Gordon / Anderson–Ihrig).

**Literature-linked results**

- *theorem, exact match* — Proves the Friedlander–Gordon–Miller abelian R-sequenceability theorem (Alspach–Kreher–Pastine, 2017) and necessity/sharpness witnesses. (16 declarations; Alspach, Kreher & Pastine 2017; Ollis 2013)
- *theorem, close match* — Proves the dichotomy that every finite abelian group is either sequenceable or R-sequenceable, and subset-sequenceability corollaries. (6 declarations; Gordon 1961; Alspach, Kreher & Pastine 2017)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Ringel 1974](https://doi.org/10.1007/978-3-642-65759-7), *Map Color Theorem*; [Alspach, Kreher & Pastine 2017](https://openalex.org/W2740572915), *The Friedlander-Gordon-Miller conjecture is true.*; [Ollis 2013](https://doi.org/10.37236/30), *Sequenceable Groups and Related Topics*; [Gordon 1961](https://doi.org/10.2140/pjm.1961.11.1309), *Sequences in groups with distinct partial products*


### Subset Sequenceability in `ℤ` and Products with `ℤ`

`PaperLib.GroupTheory.Sequenceable.ProductInt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/ProductInt.lean) · 9 public theorems · 1 definitions · 1,206 lines

Foundational results on additive subset sequenceability in `ℤ` and product groups `ℤ × H`:

1. **Unconditional sequenceability in `ℤ`**: every finite subset `S ⊆ ℤ \ {0}` is additively subset-sequenceable (`Finset.isAddSubsetSequenceable_int`, `AddCommGroup.grahamSubsetConjectureFor_int`), proved via reduction to positive sum and a two-pointer walk separating suffix sums of positive parts from prefix sums of negated negative parts.
2. **Product-by-`ℤ` reduction hypothesis**: canonical hypothesis predicate `AddCommGroup.KravitzProdIntSequencingHypothesis` (`arXiv:2407.01835`) asserting that `GrahamSubsetConjectureFor H` implies `GrahamSubsetConjectureFor (ℤ × H)`.
3. **Unconditional base cases and sharpness witnesses**: `GrahamSubsetConjectureFor (ℤ × PUnit)`, one-sided-sign subsets of `ℤ × H` (`Finset.isAddSubsetSequenceable_int_prod_of_pos_fst`, `Finset.isAddSubsetSequenceable_int_prod_of_neg_fst`), and explicit mixed-sign and zero-exclusion witnesses in `ℤ × ZMod 2`.

**Main declarations**

- `Finset.isAddSubsetSequenceable_int`, `AddCommGroup.grahamSubsetConjectureFor_int`: every finite subset of `ℤ \ {0}` is additively subset-sequenceable.
- `AddCommGroup.KravitzProdIntSequencingHypothesis`, `AddCommGroup.kravitzProdIntSequencingHypothesis_def`, `AddCommGroup.kravitzProdIntSequencingHypothesis_iff`: canonical hypothesis predicate for Kravitz's product-by-`ℤ` theorem (`arXiv:2407.01835`).
- `AddCommGroup.grahamSubsetConjectureFor_int_prod_punit`, `Finset.isAddSubsetSequenceable_int_prod_of_pos_fst`, `Finset.isAddSubsetSequenceable_int_prod_of_neg_fst`, `AddCommGroup.isAddSubsetSequenceable_int_prod_zmod_two_witness`, `AddCommGroup.not_isAddSubsetSequenceable_int_prod_zmod_two_zero`: unconditional base cases and sharpness witnesses in products with `ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves definitional unfolding lemmas for KravitzProdIntSequencingHypothesis. (2 declarations; Kravitz 2024)
- *theorem, close match* — Proves unconditional additive subset sequenceability in ℤ and base cases / sharpness witnesses in ℤ × H. (7 declarations; Kravitz 2024; Alspach & Liversidge 2020; Erdős & Graham 1980)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Kravitz 2024](https://doi.org/10.48550/arxiv.2407.01835), *Rearranging small sets for distinct partial sums*; [Alspach & Liversidge 2020](https://doi.org/10.26493/2590-9770.1291.c54), *On strongly sequenceable abelian groups*; [Erdős & Graham 1980](https://openalex.org/W1489006728), *Old and new problems and results in combinatorial number theory*


### Small-Group Witnesses for Sequenceable, Binary, R-Sequenceable, and Terraced Groups

`PaperLib.GroupTheory.Sequenceable.SmallGroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/SmallGroups.lean) · 29 public theorems · 7 definitions · 357 lines

This module provides concrete `[Nontrivial]` positive and negative witnesses for every predicate introduced in `PaperLib.GroupTheory.Sequenceable.Basic`:

1. **Sequenceability on small abelian groups**: $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}/4\mathbb{Z}$ are additively sequenceable; $\mathbb{Z}/3\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ are not.
2. **Binary groups on small groups**: $\mathbb{Z}/2\mathbb{Z}$, $\mathbb{Z}/4\mathbb{Z}$, and $Q_8$ (`QuaternionGroup 2`) are binary; $\mathbb{Z}/3\mathbb{Z}$, $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$, and $D_6$ (`DihedralGroup 3`) are not.
3. **R-sequenceability on small abelian groups**: $\mathbb{Z}/3\mathbb{Z}$, $\mathbb{Z}/5\mathbb{Z}$, and $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ are additively R-sequenceable; $\mathbb{Z}/2\mathbb{Z}$ is not.
4. **Terraced small abelian groups**: $\mathbb{Z}/2\mathbb{Z}$ and $\mathbb{Z}/3\mathbb{Z}$ are additively terraced; $\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$ is not.
5. **Non-sequenceability of $D_6$, $D_8$, and $Q_8$**: a sound kernel-verified backtracking checker `canExtendSequencing` proves that `DihedralGroup 3`, `DihedralGroup 4`, and `QuaternionGroup 2` are not sequenceable.
6. **Explicit normalized terraces for $D_6$, $D_8$, and $Q_8$**: `dihedralGroupThreeTerrace`, `dihedralGroupFourTerrace`, and `quaternionGroupTwoTerrace` prove that all three exceptional small nonabelian groups are terraced.

**Main declarations**

- `isAddSequenceable_zmod_two`, `isAddSequenceable_zmod_four`, `not_isAddSequenceable_zmod_three`, `not_isAddSequenceable_zmod_two_prod`.
- `isAddBinaryGroup_zmod_two`, `isAddBinaryGroup_zmod_four`, `isBinaryGroup_quaternionGroup_two`, `not_isAddBinaryGroup_zmod_three`, `not_isAddBinaryGroup_zmod_two_prod`, `not_isBinaryGroup_dihedralGroup_three`.
- `isAddRSequenceable_zmod_three`, `isAddRSequenceable_zmod_five`, `isAddRSequenceable_zmod_two_prod`, `not_isAddRSequenceable_zmod_two`.
- `isAddTerraced_zmod_two`, `isAddTerraced_zmod_three`, `not_isAddTerraced_zmod_two_prod`.
- `not_isSequenceable_dihedralGroup_three`, `not_isSequenceable_dihedralGroup_four`, `not_isSequenceable_quaternionGroup_two`.
- `dihedralGroupThreeTerrace`, `isNormalizedTerrace_dihedralGroupThreeTerrace`, `isTerraced_dihedralGroup_three`, `dihedralGroupFourTerrace`, `isNormalizedTerrace_dihedralGroupFourTerrace`, `isTerraced_dihedralGroup_four`, `quaternionGroupTwoTerrace`, `isNormalizedTerrace_quaternionGroupTwoTerrace`, `isTerraced_quaternionGroup_two`.

**Literature-linked results**

- *theorem, close match* — Verifies concrete small-group positive and negative witnesses for sequenceability, binary groups, R-sequenceability, and terraces. (29 declarations; Gordon 1961; Bailey 1984; Ollis 2013)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Bailey 1984](https://doi.org/10.1111/j.2517-6161.1984.tb01305.x), *Quasi-Complete Latin Squares: Construction and Randomization*; [Ollis 2013](https://doi.org/10.37236/30), *Sequenceable Groups and Related Topics*; [Gordon 1961](https://doi.org/10.2140/pjm.1961.11.1309), *Sequences in groups with distinct partial products*


### Subset Sequenceability, Group Bridges, and Canonical Open Conjectures

`PaperLib.GroupTheory.Sequenceable.Subset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/Subset.lean) · 43 public theorems · 8 definitions · 806 lines

Flags: states conjecture(s)

Foundational theory for distinct-partial-product orderings and sequenceability of finite subsets of groups, connections to sequenceable and R-sequenceable groups, cyclic even-order sequencings, and canonical statements of Graham's / Alspach's subset sequenceability conjecture and the Costa–Morini–Pasotti–Pellegrini (CMPP) conjecture.

**Main declarations**

- `HasDistinctPartialProd`, `HasDistinctPartialSum`, `IsSubsetSequencing`, `IsAddSubsetSequencing`, `IsSubsetSequenceable`, `IsAddSubsetSequenceable`: definitions, `@[simp, grind =]` unfolding lemmas, finiteness, length, `MulEquiv`/`AddEquiv` transport, and `Multiplicative` bridges.
- `isSubsetSequencing_iff_forall_subinterval_prod_ne_one`, `isAddSubsetSequencing_iff_forall_subinterval_sum_ne_zero`: interval-product/sum characterization of subset sequencings.
- `isSubsetSequenceable_empty`, `isSubsetSequenceable_singleton`, `isSubsetSequenceable_pair`, `isAddSubsetSequenceable_empty`, `isAddSubsetSequenceable_singleton`, `isAddSubsetSequenceable_pair`, `not_isAddSubsetSequenceable_pair_zero`: base-case subset sequenceability and zero-exclusion sharpness.
- `IsSequencing.isSubsetSequencing_tail`, `IsSequenceable.isSubsetSequenceable_compl_one`, `IsRSequencing.isSubsetSequencing_rConsecutiveQuotient`, `IsRSequenceable.isSubsetSequenceable_compl_one`, `Subgroup.isSubsetSequenceable_sdiff_one` (and additive/multiplicative counterparts): bridges from group sequenceability and R-sequenceability to `H \ {1}` / `H \ {0}`.
- `isAddSequenceable_zmod_two_mul`, `isAddSubsetSequenceable_zmod_five_compl`, `grahamSubsetConjectureFor_zmod_three`: infinite even-cyclic family and small-group witnesses.
- `GrahamSubsetConjectureFor`, `GrahamSubsetConjecture`, `GrahamPrimeSubsetConjecture`, `CmppConjectureFor`, `CmppConjecture`: canonical `Prop` formulations of Graham's / Alspach's conjecture and the CMPP conjecture.

**Literature-linked results**

- *conjecture, exact match* — Formulates the Graham–Alspach subset sequenceability conjecture and Graham's prime cyclic conjecture. (3 declarations; Erdős & Graham 1980; Alspach & Liversidge 2020; Hicks, Ollis & Schmitt 2019)
- *conjecture, exact match* — Formulates the Costa–Morini–Pasotti–Pellegrini (CMPP) zero-sum subset sequenceability conjecture. (2 declarations; Costa, Morini, Pasotti & Pellegrini 2017)
- *theorem, close match* — Proves structural characterizations of subset sequencings and bridges from sequenceable and R-sequenceable groups. (32 declarations; Alspach & Liversidge 2020; Hicks, Ollis & Schmitt 2019; Gordon 1961)
- *theorem, close match* — Proves unfolding lemmas and small-group cases (ZMod 3) for the Graham–Alspach subset conjecture. (7 declarations; Erdős & Graham 1980; Alspach & Liversidge 2020; Hicks, Ollis & Schmitt 2019)
- *theorem, close match* — Proves definitional unfolding lemmas for the CMPP conjecture predicates. (4 declarations; Costa, Morini, Pasotti & Pellegrini 2017)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Alspach & Liversidge 2020](https://doi.org/10.26493/2590-9770.1291.c54), *On strongly sequenceable abelian groups*; [Hicks, Ollis & Schmitt 2019](https://doi.org/10.1002/jcd.21652), *Distinct partial sums in cyclic groups: polynomial method and constructive approaches*; [Costa, Morini, Pasotti & Pellegrini 2017](https://doi.org/10.1016/j.disc.2017.11.013), *A problem on partial sums in abelian groups*; [Erdős & Graham 1980](https://openalex.org/W1489006728), *Old and new problems and results in combinatorial number theory*; [Gordon 1961](https://doi.org/10.2140/pjm.1961.11.1309), *Sequences in groups with distinct partial products*


### Weak Sequenceability of Subsets and Multisets

`PaperLib.GroupTheory.Sequenceable.WeakSequenceable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/WeakSequenceable.lean) · 53 public theorems · 6 definitions · 694 lines

Foundational definitions and structural API for $t$-weak sequenceability of subsets and multisets in arbitrary (not necessarily abelian) groups:

1. **Prefix products / prefix sums (`Sequenceable.prefixProd`, `Sequenceable.prefixSum`)** and the $t$-weak distinctness predicate `Sequenceable.HasTWeakPartialProd` (`HasTWeakPartialSum`), requiring `prefixProd a i ≠ prefixProd a j` whenever `1 ≤ j - i ≤ t`.
2. **$t$-weak subset and multiset sequenceability**: `Sequenceable.IsTWeakSubsetSequencing`, `Sequenceable.IsTWeakSubsetSequenceable`, `Sequenceable.IsTWeakMultisetSequencing`, and `Sequenceable.IsTWeakMultisetSequenceable` (with `@[to_additive]` additive counterparts), along with `MulEquiv`/`AddEquiv` transport, `Multiplicative` bridges, and bridges from full subset sequenceability (`IsSubsetSequencing`).
3. **Base cases and zero-exclusion sharpness**: $t$-weak subset sequenceability of `∅`, singletons `{x}` (`x ≠ 1`), and pairs `{x, y}` (`x * y ≠ 1` when `2 ≤ t`) in left-cancellative monoids, plus non-sequenceability of `{0, a}` when `1 ≤ t`.

**Main declarations**

- `Sequenceable.prefixProd`, `Sequenceable.prefixSum`, `Sequenceable.prefixProd_zero`, `Sequenceable.prefixProd_succ`, `Sequenceable.prefixProd_last_eq_list_prod`, `Sequenceable.prefixProd_append_left`, `Sequenceable.prefixProd_append_right`, `Sequenceable.prefixProd_snoc_castSucc`, `Sequenceable.prefixProd_snoc_last`, `Sequenceable.prefixProd_inv_mul_eq_list_prod`.
- `Sequenceable.HasTWeakPartialProd`, `Sequenceable.HasTWeakPartialSum`, `Sequenceable.IsTWeakSubsetSequencing`, `Sequenceable.IsAddTWeakSubsetSequencing`, `Sequenceable.IsTWeakSubsetSequenceable`, `Sequenceable.IsAddTWeakSubsetSequenceable`, `Sequenceable.IsTWeakMultisetSequencing`, `Sequenceable.IsAddTWeakMultisetSequencing`, `Sequenceable.IsTWeakMultisetSequenceable`, `Sequenceable.IsAddTWeakMultisetSequenceable`.
- `Sequenceable.isTWeakSubsetSequenceable_empty`, `Sequenceable.isTWeakSubsetSequenceable_singleton`, `Sequenceable.isTWeakSubsetSequenceable_pair`, `Sequenceable.not_isAddTWeakSubsetSequenceable_pair_zero`.

**Literature-linked results**

- *theorem, close match* — Proves foundational monotonicity, functoriality, and structural lemmas for t-weak subset and multiset sequencings. (53 declarations; Costa & Della Fiore 2024; Costa, Morini, Pasotti & Pellegrini 2017; Hicks, Ollis & Schmitt 2019)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Costa & Della Fiore 2024](https://doi.org/10.1002/jcd.21936), *Alternating parity weak sequencing*; [Costa, Morini, Pasotti & Pellegrini 2017](https://doi.org/10.1016/j.disc.2017.11.013), *A problem on partial sums in abelian groups*; [Hicks, Ollis & Schmitt 2019](https://doi.org/10.1002/jcd.21652), *Distinct partial sums in cyclic groups: polynomial method and constructive approaches*


### Full-Cycle Permutations and Difference-Orthogonal Permutations on `ZMod`

`PaperLib.GroupTheory.Sequenceable.ZModPerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/ZModPerm.lean) · 35 public theorems · 2 definitions · 623 lines

This module develops two reusable finite-permutation interfaces used in group sequencing and complete-mapping constructions:

1. **Full-cycle permutations (`Equiv.Perm.IsFullCycle`)**: permutations `P` of a finite type `α` whose forward orbit map `k ↦ (P ^ (k : ℕ)) x` on `Fin (Fintype.card α)` is bijective for every basepoint `x : α`. This captures single-cycle permutations without fixing a basepoint or excluding subsingleton carriers, bridges cleanly to `Equiv.Perm.SameCycle`, is invariant under conjugation, equivalence transport, and product commutation (`(L * M).IsFullCycle ↔ (M * L).IsFullCycle`), and characterizes right translations `Equiv.addRight c` on `ZMod m` by the unit condition `IsUnit c`.
2. **Difference-orthogonal permutations on `ZMod k` (`ZMod.PermOrthogonal`)**: pairs of permutations `R, S : Equiv.Perm (ZMod k)` whose combined forward-difference equations `R a - a = v` and `S b - b = v` admit at least two solutions for every target `v : ZMod k`. A pigeonhole counting argument shows that this is equivalent to having *exactly* two combined solutions for every `v` (for `[NeZero k]`), specializes cleanly to the self-inverse criterion `PermOrthogonal X X⁻¹` (including a half-range sufficiency test over `v.val ≤ k / 2`), and holds for reflections `Equiv.subLeft c` against `Equiv.neg` on `ZMod (2 ^ n)` whenever `c` is a unit.

**Main declarations**

- `Equiv.Perm.IsFullCycle`, `Equiv.Perm.isFullCycle_iff`: full-cycle predicate on a finite type.
- `Equiv.Perm.IsFullCycle.injective_pow_apply`, `Equiv.Perm.IsFullCycle.surjective_pow_apply`, `Equiv.Perm.isFullCycle_iff_injective`, `Equiv.Perm.isFullCycle_iff_surjective`, `Equiv.Perm.IsFullCycle.pow_card_apply`, `Equiv.Perm.IsFullCycle.pow_card_eq_one`, `Equiv.Perm.isFullCycle_iff_forall_exists_pow_apply_eq`, `Equiv.Perm.isFullCycle_iff_forall_sameCycle`, `Equiv.Perm.IsFullCycle.ne_of_one_lt_card`, `Equiv.Perm.IsFullCycle.permCongr`, `Equiv.Perm.IsFullCycle.conj`, `Equiv.Perm.isFullCycle_mul_comm`: structural API and `SameCycle` bridge for full cycles.
- `Equiv.Perm.addRight_pow_apply`, `Equiv.Perm.isFullCycle_addRight_zmod_iff`, `Equiv.Perm.isFullCycle_addRight_one_zmod`, `Equiv.Perm.isFullCycle_addRight_one_sub_two_pow`: full-cycle right translations on `ZMod`.
- `Equiv.Perm.exists_isFullCycle_zmod_four`, `Equiv.Perm.exists_not_isFullCycle_zmod_four`: positive and negative witnesses on `ZMod 4`.
- `ZMod.PermOrthogonal`, `ZMod.permOrthogonal_iff`, `ZMod.PermOrthogonal.symm`, `ZMod.permOrthogonal_comm`: difference-orthogonal permutations on `ZMod k`.
- `ZMod.permOrthogonal_iff_two_le_card_add_card`, `ZMod.permOrthogonal_iff_card_add_card_eq_two`, `ZMod.permOrthogonal_iff_card_eq_two`: two-fold difference-count characterizations.
- `ZMod.card_filter_inv_apply_sub_eq`, `ZMod.permOrthogonal_self_inv_iff`, `ZMod.permOrthogonal_self_inv_iff_card_add_card_eq_two`, `ZMod.permOrthogonal_self_inv_iff_exists`, `ZMod.permOrthogonal_self_inv_of_forall_val_le_half`: self-inverse difference orthogonality.
- `ZMod.permOrthogonal_subLeft_neg_of_isUnit`, `ZMod.permOrthogonal_subLeft_one_neg`, `ZMod.permOrthogonal_subLeft_two_pow_sub_one_neg`: reflection orthogonality on `ZMod (2 ^ n)`.
- `ZMod.exists_permOrthogonal_zmod_four`, `ZMod.exists_not_permOrthogonal_zmod_four`: positive and negative witnesses on `ZMod 4`.

**Literature-linked results**

- *theorem, broader than source* — Proves characterizations, conjugation invariance, and ZMod criteria for full-cycle and difference-orthogonal permutations. (35 declarations; Wielandt 1964; Keedwell & Dénes 2015)

**Sources**: [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Wielandt 1964](https://doi.org/10.1016/c2013-0-11702-3), *Finite Permutation Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*


### Zero-Sum-Free Ramsey Bounds and Weak-Sequenceability Extensions

`PaperLib.GroupTheory.Sequenceable.ZeroSumRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sequenceable/ZeroSumRamsey.lean) · 12 public theorems · 0 definitions · 681 lines

Ramsey-theoretic existence of subsets avoiding short product-`1` / zero-sum sublists in arbitrary (not necessarily abelian) groups, together with greedy extension theorems for $t$-weak partial products and $t$-weak multiset sequencings, together with sharpness results and `ZMod` examples:

1. **Zero-sum-free Ramsey theorem (`Sequenceable.exists_subset_no_subprod_one`, `Sequenceable.exists_subset_no_subsum_zero`)**: by induction on `t` via $r$-uniform two-color hypergraph Ramsey numbers (`Finset.exists_isHypergraphRamsey₂`), every sufficiently large finite subset `S ⊆ G` contains a subset `T` of size `≥ l` having no nonempty duplicate-free sublist of length `≤ t` with product `1` (sum `0`). Consequently `T` is $t$-weakly subset-sequenceable.
2. **Greedy $t$-weak extension (`Sequenceable.HasTWeakPartialProd.exists_extend_inj`, `Sequenceable.IsTWeakMultisetSequencing.exists_extend_finset`)**: any finite sequence (or $t$-weak multiset sequencing) can be injectively extended by `h` distinct elements from any finite set `S ⊆ G \ {1}` with `h + (t - 1) ≤ S.card`.
3. **Sharpness and `ZMod` examples**: general sharpness of the `t - 1` cardinality margin on `ℤ` for all `t ≥ 2` and in `ZMod 3`, alongside small-modulus examples in `ZMod 7` and `ZMod 6`.

**Main declarations**

- `Sequenceable.exists_subset_no_subprod_one`, `Sequenceable.exists_subset_no_subsum_zero`.
- `Sequenceable.hasTWeakPartialProd_of_forall_nodup_prod_ne_one`, `Sequenceable.hasTWeakPartialSum_of_forall_nodup_sum_ne_zero`, `Sequenceable.isTWeakSubsetSequenceable_of_forall_nodup_prod_ne_one`, `Sequenceable.isAddTWeakSubsetSequenceable_of_forall_nodup_sum_ne_zero`, `Sequenceable.exists_subset_isTWeakSubsetSequenceable`, `Sequenceable.exists_subset_isAddTWeakSubsetSequenceable`.
- `Sequenceable.HasTWeakPartialProd.exists_extend_inj`, `Sequenceable.HasTWeakPartialSum.exists_extend_inj`, `Sequenceable.IsTWeakMultisetSequencing.exists_extend_finset`, `Sequenceable.IsAddTWeakMultisetSequencing.exists_extend_finset`.
- `Sequenceable.exists_not_extend_hasTWeakPartialSum_int`, `Sequenceable.not_exists_extend_finset_zmod_three`, `Sequenceable.forall_nodup_sum_ne_zero_zmod_seven`, `Sequenceable.isAddTWeakSubsetSequenceable_zmod_seven`, `Sequenceable.isAddTWeakSubsetSequenceable_zmod_six`, `Sequenceable.not_forall_nodup_sum_ne_zero_zmod_six`.

**Literature-linked results**

- *theorem, close match* — Proves zero-sum-free Ramsey existence bounds, greedy extension theorems for t-weak partial products/multisets, and sharpness witnesses. (12 declarations; Olson 1969; Gao & Geroldinger 2006; Costa & Della Fiore 2024)

**Sources**: [Evans 2018](https://doi.org/10.1007/978-3-319-94430-2), *Orthogonal Latin Squares Based on Groups*; [Keedwell & Dénes 2015](https://doi.org/10.1016/c2014-0-03412-0), *Latin Squares and their Applications*; [Olson 1969](https://doi.org/10.1016/0022-314x(69)90021-3), *A combinatorial problem on finite Abelian groups, I*; [Gao & Geroldinger 2006](https://doi.org/10.1016/j.exmath.2006.07.002), *Zero-sum problems in finite abelian groups: A survey*; [Costa & Della Fiore 2024](https://doi.org/10.1002/jcd.21936), *Alternating parity weak sequencing*


