# Sylow Intersection

Area `PaperLib.GroupTheory.SylowIntersection` of DeepMind's PaperLib: 9 modules, 194 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaerSuzukiZenkov` | 18 | The Baer–Suzuki Theorem and Zenkov's Abelian Subgroup Intersection Theorem |
| `CycleMarkov` | 8 | Conjugacy Class Cardinalities and Markov Prime-Order Sylow Intersection Bounds |
| `Defs` | 87 | Sylow Intersections, Baer's Hypercenter Theorem, and Synchronization |
| `MazurovZenkov` | 15 | The Mazurov–Zenkov Sylow Core-Intersection Property for Finite Simple Groups |
| `NormalizerCover` | 18 | Bryce–Fedri–Serena Prime-Element Coverings and Coset Intersection Counting |
| `OddOrderHall` | 24 | Bialostocki, Itô, and Mann Theorems for Odd-Order Solvable and Odd-Order Groups |
| `OddRegularOrbit` | 11 | Odd-Order $p$-Groups with Cyclic Normal Abelian Subgroups and Regular Orbits |
| `SymmetricProb` | 5 | Prime-Order Intersections of Sylow Subgroups in Symmetric and Alternating Groups |
| `WreathBound` | 8 | Wreath Prime-Order Generating Polynomials and Chernoff/Factorial Bounds |

### The Baer–Suzuki Theorem and Zenkov's Abelian Subgroup Intersection Theorem

`PaperLib.GroupTheory.SylowIntersection.BaerSuzukiZenkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/BaerSuzukiZenkov.lean) · 18 public theorems · 1 definitions · 876 lines

This module proves the commutator descent lemma for conjugacy-invariant generating sets in finite nilpotent groups, the Baer–Suzuki theorem for $O_p(G)$ and the Fitting subgroup $F(G)$, Zenkov's abelian subgroup intersection theorem ($A \cap (x B x^{-1}) \le F(G)$), the wreath-product core sharpness construction $H_0 \wr C_n$ (even for odd order), and `[Nontrivial]` separation witnesses on $\mathrm{Sym}(3)$ and $(\mathbb{Z}/3\mathbb{Z}) \wr C_3$.

**Main declarations**

- `Subgroup.exists_mem_normalizer_not_mem_of_isNilpotent`: commutator descent for a conjugacy-invariant generating set in a finite nilpotent group.
- `Subgroup.pCore_quotient_pCore_eq_bot`, `Subgroup.mem_pCore_iff_forall_conj_isPGroup`, `Subgroup.mem_fittingSubgroup_iff_forall_conj_isNilpotent`: $O_p(G / O_p(G)) = \bot$ and the **Baer–Suzuki theorem** for $O_p(G)$ and $F(G)$.
- `Subgroup.inf_le_fittingSubgroup_of_minimal_natCard_conj`, `Subgroup.exists_conj_inf_le_fittingSubgroup_of_isMulCommutative`, `Subgroup.exists_conj_self_inf_le_fittingSubgroup_of_isMulCommutative`: **Zenkov's abelian subgroup intersection theorem**.
- `Subgroup.wreathVanishingZero`, `Subgroup.wreathVanishingZero_def`, `Subgroup.mem_wreathVanishingZero`, `Subgroup.instIsMulCommutativeWreathVanishingZero`, `Subgroup.mem_conj_wreathVanishingZero`, `Subgroup.normalCore_wreathVanishingZero`, `Subgroup.wreathVanishingZero_ne_bot`, `Subgroup.natCard_iInf_conj_wreathVanishingZero_ge`, `Subgroup.ne_normalCore_inf_conj_wreathVanishingZero`: coordinate-zero vanishing subgroup of $H_0 \wr C_n$, trivial normal core, and the $|H_0|^{n - b}$ lower bound for $b$ conjugates.
- `Subgroup.baerSuzuki_positive_witness_perm_fin_three`, `Subgroup.baerSuzuki_negative_witness_perm_fin_three`, `Subgroup.zenkov_witness_perm_fin_three`, `Subgroup.wreathVanishingZero_odd_order_sharpness_witness`: `[Nontrivial]` witnesses.

**Sources**: [Baer 1957](https://doi.org/10.1007/bf02547953), *Engelsche Elemente Noetherscher Gruppen*; Gorenstein 2007, *Finite Groups*; [Aschbacher 2000](https://doi.org/10.1017/cbo9781139175319), *Finite Group Theory*; [Zenkov 1994](https://doi.org/10.1007/bf02110750), *Intersection of Abelian subgroups in finite groups*


### Conjugacy Class Cardinalities and Markov Prime-Order Sylow Intersection Bounds

`PaperLib.GroupTheory.SylowIntersection.CycleMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/CycleMarkov.lean) · 8 public theorems · 0 definitions · 305 lines

This module proves the conjugacy-class size formula for products of $k$ disjoint $p$-cycles in `Equiv.Perm (Fin n)`, order-$p$ and alternating-group sign characterizations, Markov's prime-order conjugate-intersection bounds for $p$-subgroups of `Equiv.Perm (Fin n)` and `alternatingGroup (Fin n)`, and a concrete witness in $\mathfrak{S}_5$.

**Main declarations**

- `Equiv.Perm.natCard_cycleType_replicate_prime`, `Equiv.Perm.pow_prime_eq_one_and_ne_one_iff`, `Equiv.Perm.card_support_of_cycleType_replicate`, `Equiv.Perm.sign_of_cycleType_replicate_two`, `Equiv.Perm.mem_alternatingGroup_of_cycleType_replicate_two`.
- `Equiv.Perm.card_conjInter_ne_bot_le_sum_cycleType`, `alternatingGroup.card_conjInter_ne_bot_le_sum_cycleType`.
- `Equiv.Perm.natCard_cycleType_replicate_three_fin_five`.

**Sources**: [Eberhard 2025](https://doi.org/10.1515/jgth-2025-0094), *Intersections of Sylow 2-subgroups in symmetric groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Sylow Intersections, Baer's Hypercenter Theorem, and Synchronization

`PaperLib.GroupTheory.SylowIntersection.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/Defs.lean) · 87 public theorems · 21 definitions · 1,451 lines

Flags: 1 formalization caveat

Foundational definitions, Baer's hypercenter characterizations, metanilpotent groups, Sylow core-intersection properties, good elements, conjugate-intersection probabilities, Brodkey's abelian Sylow theorem, direct-power formulas, canonical open synchronization conjectures, and `[Nontrivial]` separation witnesses.

**Main declarations**

- `Group.nonNormalSylowPrimes`, `Group.DistinctSylowProduct`, `Group.instMulActionDistinctSylowProduct`, `Subgroup.IsMaximalNilpotent`, `Group.IsMetanilpotent`.
- `Subgroup.hypercenter_eq_sInf_isMaximalNilpotent`, `Subgroup.hypercenter_eq_iInf_normalizer_sylow`, `Subgroup.hypercenter_eq_ker_mulAction_distinctSylowProduct`, `Subgroup.fittingSubgroup_quotient_hypercenter`.
- `Group.isMetanilpotent_iff_isNilpotent_quotient_fittingSubgroup`, `Group.IsMetanilpotent.isSolvable`, `Group.IsMetanilpotent.quotient`, `Group.IsMetanilpotent.subgroup`, `Group.IsMetanilpotent.isHallPiSubgroup_fittingSubgroup_of_eq_pCore`.
- `Group.HasSylowCoreIntersectionAt`, `Group.HasSylowCoreIntersection`, `Sylow.goodElements`, `Subgroup.conjInterNeBotProb`, `Group.hasSylowCoreIntersectionAt_iff_forall_sylow`, `Sylow.goodElements_eq_of_hasSylowCoreIntersectionAt`, `Sylow.mul_mem_goodElements_of_mem_normalizer`, `Sylow.natCard_goodElements_eq`, `Subgroup.conjInterNeBotProb_conj_eq`, `Group.hasSylowCoreIntersectionAt_of_isMulCommutative_sylow`, `Subgroup.inf_conj_eq_inf_centralizer_of_normal_disjoint`, `Subgroup.normalCore_le_piCore`, `Subgroup.normalCore_le_inf_fittingSubgroup`, `Subgroup.normalCore_eq_piCore_of_le`, `Subgroup.inf_conj_le_fittingSubgroup_iff_forall_prime_pCore`, `Sylow.pi`, `Sylow.goodElements_pi`, `Sylow.natCard_goodElements_pi`.
- `Group.SylowSynchronizationFor`, `Group.SylowSynchronizationConjecture`, `Group.CoreSylowSynchronizationFor`, `Group.CoreSylowSynchronizationConjecture`, `Group.OddOrderNilpotentFittingConjecture`, `Group.sylowSynchronizationFor_of_isPretransitive_distinctSylowProduct`, `Group.coreSylowSynchronizationFor_of_sylowSynchronizationFor`, `Group.coreSylowSynchronizationConjecture_of_sylowSynchronizationConjecture`, `Group.exists_conj_inf_le_fittingSubgroup_of_coreSylowSynchronizationFor`.
- `Group.isMetanilpotent_perm_fin_three`, `Group.hasSylowCoreIntersection_perm_fin_three`, `Sylow.natCard_goodElements_two_perm_fin_three`, `Sylow.goodElements_ratio_two_perm_fin_three`, `Group.f3SqD8Action`, `Group.F3SqSemidirectD8`, `Subgroup.pCore_two_f3SqSemidirectD8_eq_bot`, `Group.not_hasSylowCoreIntersectionAt_two_f3SqSemidirectD8`, `Group.not_hasSylowCoreIntersection_f3SqSemidirectD8`.

**Sources**: [Baer 1953](https://doi.org/10.1007/bf02393006), *The hypercenter of a group*; [Brodkey 1963](https://doi.org/10.1090/s0002-9939-1963-0142631-x), *A Note on Finite Groups with an Abelian Sylow Group*; [Zenkov & Mazurov 1996](https://doi.org/10.1007/bf02367025), *The intersection of Sylow subgroups in finite groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Zenkov 1994](https://doi.org/10.1007/bf02110750), *Intersection of Abelian subgroups in finite groups*; Gorenstein 2007, *Finite Groups*


### The Mazurov–Zenkov Sylow Core-Intersection Property for Finite Simple Groups

`PaperLib.GroupTheory.SylowIntersection.MazurovZenkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/MazurovZenkov.lean) · 15 public theorems · 1 definitions · 361 lines

Unconditional base cases, $p$-core triviality, hypothesis-sharpness witnesses, local core-intersection consequences for finite nonabelian simple groups, and the canonical global predicate for the Zenkov–Mazurov theorem (all proofs under standard Lean axioms):

1. **$p$-core triviality, base cases, and hypothesis-sharpness witnesses**:
- Triviality of $O_p(G)$ for every prime $p$ in any finite nonabelian simple group $G$ (`PaperLib.Subgroup.pCore_eq_bot_of_isNonabelianSimple`).
- Arbitrary commutative groups (and hence abelian finite simple groups) unconditionally satisfy $(*)_p$ and $(*)$ (`PaperLib.Group.hasSylowCoreIntersectionAt_of_isMulCommutative`, `PaperLib.Group.hasSylowCoreIntersection_of_isMulCommutative`, `PaperLib.Group.IsPrimeCyclicSimple.hasSylowCoreIntersection`).
- Every Sylow subgroup of $A_5$ has order $1$, $3$, $4$, or $5$ and is hence abelian, so $A_5$ unconditionally satisfies $(*)$ via Brodkey's theorem (`PaperLib.Sylow.isMulCommutative_alternatingGroup_fin_five`, `PaperLib.Group.hasSylowCoreIntersection_alternatingGroup_fin_five`).
- For every $n \ge 5$, $A_n$ is a finite nonabelian simple group (`PaperLib.alternatingGroup.isNonabelianSimple_of_five_le`), and all sufficiently large alternating groups $A_n$ unconditionally satisfy $(*)$ via the uniform $O(1 / n)$ odd-prime and $\le 99 / 100$ $2$-Sylow conjugate-intersection bounds (`PaperLib.Group.exists_hasSylowCoreIntersection_alternatingGroup_of_large`).
- Sharpness of simplicity on $\mathbb{F}_3^2 \rtimes D_8$ (`Group.F3SqSemidirectD8`, order $72$), which is finite and not simple (`PaperLib.Group.not_isSimpleGroup_f3SqSemidirectD8`) while failing $(*)_2$ and $(*)$ (`Group.not_hasSylowCoreIntersection_f3SqSemidirectD8`).
2. **Mazurov–Zenkov predicate and local core-intersection consequences**:
- `PaperLib.Group.MazurovZenkovProperty` (`PaperLib.Group.mazurovZenkovProperty_iff`) characterizing the Zenkov–Mazurov theorem for finite simple groups.
- Local $(*)_p$ characterizations for finite nonabelian simple groups: trivial conjugate Sylow intersection $P \cap (x \cdot P) = \bot$ and `Sylow.goodElements` equality (`PaperLib.Sylow.exists_conj_inf_eq_bot_of_isNonabelianSimple_of_hasSylowCoreIntersectionAt`, `PaperLib.Sylow.goodElements_eq_of_isNonabelianSimple_of_hasSylowCoreIntersectionAt`), together with unconditional instantiations for $A_5$ and all sufficiently large $A_n$ (`PaperLib.Sylow.exists_conj_inf_eq_bot_alternatingGroup_fin_five`, `PaperLib.Sylow.goodElements_eq_alternatingGroup_fin_five`, `PaperLib.Sylow.exists_conj_inf_eq_bot_and_goodElements_eq_alternatingGroup_of_large`).

**Main declarations**

- `PaperLib.Subgroup.pCore_eq_bot_of_isNonabelianSimple`: $O_p(G) = \bot$ for every prime $p$ in a finite nonabelian simple group $G$.
- `PaperLib.Group.hasSylowCoreIntersectionAt_of_isMulCommutative`, `PaperLib.Group.hasSylowCoreIntersection_of_isMulCommutative`, `PaperLib.Group.IsPrimeCyclicSimple.hasSylowCoreIntersection`: commutative and prime-cyclic simple base cases for $(*)_p$ and $(*)$.
- `PaperLib.Sylow.isMulCommutative_alternatingGroup_fin_five`, `PaperLib.Group.hasSylowCoreIntersection_alternatingGroup_fin_five`: $A_5$ base case via Brodkey's theorem.
- `PaperLib.alternatingGroup.isNonabelianSimple_of_five_le`, `PaperLib.Group.exists_hasSylowCoreIntersection_alternatingGroup_of_large`: nonabelian simplicity of $A_n$ ($n \ge 5$) and asymptotic alternating family satisfying $(*)$.
- `PaperLib.Group.not_isSimpleGroup_f3SqSemidirectD8`: sharpness witness showing that dropping `[IsSimpleGroup G]` breaks $(*)$.
- `PaperLib.Group.MazurovZenkovProperty`, `PaperLib.Group.mazurovZenkovProperty_iff`: canonical `Prop` predicate and per-prime characterization for the Zenkov–Mazurov property on finite simple groups.
- `PaperLib.Sylow.exists_conj_inf_eq_bot_of_isNonabelianSimple_of_hasSylowCoreIntersectionAt`, `PaperLib.Sylow.goodElements_eq_of_isNonabelianSimple_of_hasSylowCoreIntersectionAt`: trivial conjugate Sylow intersection and good-elements characterization for finite nonabelian simple groups satisfying $(*)_p$.
- `PaperLib.Sylow.exists_conj_inf_eq_bot_alternatingGroup_fin_five`, `PaperLib.Sylow.goodElements_eq_alternatingGroup_fin_five`, `PaperLib.Sylow.exists_conj_inf_eq_bot_and_goodElements_eq_alternatingGroup_of_large`: unconditional applications to $A_5$ and large $A_n$.

**Literature-linked results**

- *theorem, close match* — Unconditional p-core triviality, commutative, A_5, and large-A_n base cases, F_3^2 rtimes D_8 non-simple sharpness witness, and local Sylow core-intersection consequences for finite nonabelian simple groups. (15 declarations; Zenkov & Mazurov 1996; Brodkey 1963)

**Sources**: [Zenkov & Mazurov 1996](https://doi.org/10.1007/bf02367025), *The intersection of Sylow subgroups in finite groups*; [Brodkey 1963](https://doi.org/10.1090/s0002-9939-1963-0142631-x), *A Note on Finite Groups with an Abelian Sylow Group*; Gorenstein 2007, *Finite Groups*; [Gorenstein 1982](https://doi.org/10.1007/978-1-4684-8497-7), *Finite Simple Groups*


### Bryce–Fedri–Serena Prime-Element Coverings and Coset Intersection Counting

`PaperLib.GroupTheory.SylowIntersection.NormalizerCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/NormalizerCover.lean) · 18 public theorems · 0 definitions · 563 lines

This module develops two elementary group-theoretic tools used in Sylow intersection and normalizer-covering arguments, without unnecessary finiteness, commutativity, or decidability hypotheses:

1. **Bryce–Fedri–Serena Prime-Element Cover Lemma**: in any irredundant finite subgroup covering of an arbitrary group `G` by at most `p` subgroups (`p` prime), every `p`-element lies in the intersection of all covering subgroups, together with the `IsPGroup p (zpowers x)` formulation, the subcover corollary for arbitrary finite subgroup coverings of size `≤ p`, and the sharpness witness on `Multiplicative (ZMod 2 × ZMod 2)` (`p = 2 < 3`).
2. **Coset intersection and product-coset counting**: identification of `H ∩ (K * {g})`, `H ∩ ({g} * K)`, and pairwise right/left coset intersections as cosets of `H ⊓ K`, exact cardinality equalities via `Nat.card`, nonemptiness under subgroup factorizations `(H : Set G) * (K : Set G) = Set.univ`, the coset-counting formula `Nat.card ((H : Set G) * (K : Set G)) / Nat.card H` for finite groups, and concrete `[Nontrivial]` witnesses on `Equiv.Perm (Fin 3)`.

**Main declarations**

- `Subgroup.inter_rightCoset_eq_rightCoset_inf`, `Subgroup.inter_leftCoset_eq_leftCoset_inf`, `Subgroup.rightCoset_inter_rightCoset_eq_rightCoset_inf`, `Subgroup.leftCoset_inter_leftCoset_eq_leftCoset_inf`: coset intersection identifications.
- `Subgroup.natCard_inter_rightCoset_eq_natCard_inf`, `Subgroup.natCard_inter_leftCoset_eq_natCard_inf`, `Subgroup.natCard_mul_inter_mul_eq_natCard_inf`, `Subgroup.natCard_leftCoset_inter_leftCoset_eq_natCard_inf`: `Nat.card` equalities for nonempty coset intersections.
- `Subgroup.rightCoset_inter_rightCoset_nonempty_of_mul_eq_univ`, `Subgroup.leftCoset_inter_leftCoset_nonempty_of_mul_eq_univ`: guaranteed intersection under subgroup factorizations `H * K = Set.univ`.
- `Subgroup.natCard_mul_div_eq_natCard_rightCosets_inter_nonempty`, `Subgroup.natCard_mul_div_eq_natCard_leftCosets_inter_nonempty`: coset-counting formulas for subgroup products in finite groups.
- `Subgroup.mem_biInf_of_isIrredundantLeftCosetCover_one`, `Subgroup.mem_biInf_of_isIrredundantLeftCosetCover_one_of_isPGroup`, `Subgroup.exists_subset_isIrredundantLeftCosetCover_one_mem_biInf`: Bryce–Fedri–Serena prime-element cover lemma and subcover corollary.
- `Subgroup.exists_isIrredundantLeftCosetCover_one_kleinFour_sharp`, `Subgroup.permFinThree_coset_inter_witness`, `Subgroup.permFinThree_natCard_mul_div_witness`: `[Nontrivial]` sharpness and concrete witnesses.

**Sources**: [Bryce, Fedri & Serena 1999](https://doi.org/10.1017/s0004972700036364), *Subgroup coverings of some linear groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Bialostocki, Itô, and Mann Theorems for Odd-Order Solvable and Odd-Order Groups

`PaperLib.GroupTheory.SylowIntersection.OddOrderHall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/OddOrderHall.lean) · 24 public theorems · 3 definitions · 1,351 lines

Flags: 7 results depend on megatheorems

Proofs (under standard Lean axioms) of Bialostocki's nilpotent Hall intersection theorem, Itô's Sylow core-intersection theorem, and Mann's nilpotent injector and Fitting-intersection theorems for finite solvable groups of odd order (with Mann's injector structure and conjugacy theorems established at full finite solvable generality without parity assumptions), a under standard Lean axioms `[Nontrivial]` nonabelian odd-order witness on $C_7 \rtimes C_3$ of order $21$, and `@[megatheorem_corollary]` unconditional odd-order corollaries via the Feit–Thompson Odd Order Theorem (including the implication from `Group.CoreSylowSynchronizationConjecture` to `Group.OddOrderNilpotentFittingConjecture`).

**Main declarations**

- `Subgroup.IsHallPiSubgroup.exists_conj_inf_eq_piCore_of_isSolvable_odd`, `Subgroup.IsHallSubgroup.exists_conj_inf_eq_normalCore_of_isSolvable_odd`: Bialostocki's theorem for finite solvable groups of odd order.
- `Group.hasSylowCoreIntersectionAt_of_isSolvable_odd`, `Group.hasSylowCoreIntersection_of_isSolvable_odd`: Itô's theorem for finite solvable groups of odd order.
- `Subgroup.fittingComplCentralizer`, `Subgroup.fittingComplCentralizer_def`, `Subgroup.mem_fittingComplCentralizer_iff`, `MulEquiv.map_fittingComplCentralizer`, `Subgroup.instCharacteristicFittingComplCentralizer`, `Subgroup.instNormalFittingComplCentralizer`, `Subgroup.pCore_le_fittingComplCentralizer`, `Subgroup.map_pCore_fittingComplCentralizer_eq`, `Subgroup.fittingComplCentralizer_le_normalizer_sylow_of_ne`, `Subgroup.commutator_sylow_fittingComplCentralizer_eq_bot_of_ne`, `Subgroup.isMaximalNilpotent_biSup_sylow_fittingComplCentralizer`, `Subgroup.isMaximalNilpotent_and_fittingSubgroup_le_iff`, `Subgroup.IsMaximalNilpotent.exists_conj_eq_of_fittingSubgroup_le`, `Subgroup.exists_conj_inf_eq_fittingSubgroup_of_isSolvable_odd`: Mann's $p'$-Fitting centralizers $C_p = C_G(O_{p'}(F(G)))$, Sylow commuting/normalizing properties, injector characterization and conjugacy in finite solvable groups, and Mann's intersection theorem for solvable odd-order groups.
- `Group.F7SemidirectC3`, `Group.odd_natCard_and_hasSylowCoreIntersection_f7SemidirectC3`, `Subgroup.bialostocki_witness_f7SemidirectC3`: under standard Lean axioms `[Nontrivial]` nonabelian solvable witness of odd order $21$.
- `@[megatheorem_corollary]` unconditional odd-order theorems: `Subgroup.IsHallPiSubgroup.exists_conj_inf_eq_piCore_of_odd`, `Subgroup.IsHallSubgroup.exists_conj_inf_eq_normalCore_of_odd`, `Group.hasSylowCoreIntersectionAt_of_odd`, `Group.hasSylowCoreIntersection_of_odd`, `Subgroup.exists_conj_inf_eq_fittingSubgroup_of_odd`, `Group.oddOrderNilpotentFittingConjecture_of_coreSylowSynchronizationConjecture`, `Group.oddOrderNilpotentFittingConjecture_of_sylowSynchronizationConjecture`.

**Sources**: [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*; [Dark 1972](https://doi.org/10.1007/bf01112606), *Some examples in the theory of injectors of finite soluble groups*; [Bialostocki 1975](https://doi.org/10.1007/bf02757885), *On products of two nilpotent subgroups of a finite group*; [Itô 1958](https://doi.org/10.1007/bf02941954), *Sylowgruppen und Kompositums-Struktur*; Gorenstein 2007, *Finite Groups*


### Odd-Order $p$-Groups with Cyclic Normal Abelian Subgroups and Regular Orbits

`PaperLib.GroupTheory.SylowIntersection.OddRegularOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/OddRegularOrbit.lean) · 11 public theorems · 1 definitions · 1,472 lines

Proofs (under standard Lean axioms) of Burnside–Roquette cyclicity for finite odd $p$-groups whose normal abelian subgroups are cyclic, the odd-order nilpotent regular-orbit theorem over $\mathbb{F}_q$ ($q$ an odd prime coprime to $|H|$), multiplicative elementary abelian $q$-group centralizer bridges, and domain-authentic `[Nontrivial]` positive and hypothesis-sharpness witnesses on `QuaternionGroup 2`, `Multiplicative (ZMod 9)`, `Multiplicative (ZMod 3)` acting on `ZMod 7`, and `DihedralGroup 4` acting on `Fin 2 → ZMod 3`.

**Main declarations**

- `IsPGroup.isCyclic_of_forall_normal_isMulCommutative_isCyclic`, `Group.IsNilpotent.isCyclic_of_odd_of_forall_normal_isMulCommutative_isCyclic`: if $p$ is an odd prime and every normal abelian subgroup of a finite $p$-group $P$ (or odd-order nilpotent group $H$) is cyclic, then $P$ (resp. $H$) is cyclic.
- `DistribMulAction.exists_stabilizer_eq_bot_of_odd_isNilpotent`: every faithful $\mathbb{F}_q$-linear action of a finite nilpotent group $H$ of odd order coprime to an odd prime $q$ on a finite `(ZMod q)`-module $V$ admits a regular vector (`MulAction.stabilizer H v = ⊥`).
- `MulAut.exists_eq_of_odd_isNilpotent_elementaryAbelian`, `Subgroup.exists_inf_centralizer_singleton_eq_inf_centralizer_of_odd_isNilpotent`, `Subgroup.exists_inf_centralizer_singleton_eq_bot_of_odd_isNilpotent`: multiplicative elementary abelian $q$-group bridges producing $v \in N$ with $C_H(v) = C_H(N)$ (and $C_H(v) = \bot$ when $C_H(N) = \bot$).
- `QuaternionGroup.nontrivial_and_isPGroup_two_and_not_isCyclic_of_two`, `IsPGroup.isCyclic_witness_multiplicative_zmod_nine`, `Group.c3ZMod7Action`, `DistribMulAction.stabilizer_eq_bot_c3_zmod_seven`, `DistribMulAction.forall_stabilizer_ne_bot_dihedral_four_f3_sq`: `[Nontrivial]` positive and sharpness witnesses.

**Sources**: Gorenstein 2007, *Finite Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*; [Hargraves 1981](https://doi.org/10.1016/0021-8693(81)90312-4), *The existence of regular orbits for nilpotent groups*; [Yang 2010](https://doi.org/10.1016/j.jalgebra.2010.09.024), *Regular orbits of nilpotent subgroups of solvable linear groups*; [Doerk & Hawkes 1992](https://doi.org/10.1515/9783110870138), *Finite Soluble Groups*


### Prime-Order Intersections of Sylow Subgroups in Symmetric and Alternating Groups

`PaperLib.GroupTheory.SylowIntersection.SymmetricProb` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/SymmetricProb.lean) · 5 public theorems · 0 definitions · 758 lines

This module derives the uniform $O(1/n)$ bound on nontrivial conjugate intersections of Sylow $p$-subgroups of `Equiv.Perm (Fin n)` and `alternatingGroup (Fin n)` for odd primes $p$, the asymptotic $\le 99/100$ bound for $p = 2$, and the prime-counting helper $\pi(n)/n \to 0$, re-exporting the wreath generating and ratio bounds from `WreathBound`.

**Main declarations**

- `Equiv.Perm.sylow_conjInter_ne_bot_prob_le_of_odd_prime`, `alternatingGroup.sylow_conjInter_ne_bot_prob_le_of_odd_prime`: uniform $O(1/n)$ conjugate intersection bounds for odd primes $p$.
- `Equiv.Perm.exists_sylow_two_conjInter_ne_bot_prob_le`, `alternatingGroup.exists_sylow_two_conjInter_ne_bot_prob_le`: asymptotic $\le 99/100$ bounds for Sylow $2$-subgroups.
- `Nat.tendsto_primeCounting_div_atTop_zero`: $\pi(n) / n \to 0$ via Chebyshev's bound.

**Sources**: [Eberhard 2025](https://doi.org/10.1515/jgth-2025-0094), *Intersections of Sylow 2-subgroups in symmetric groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


### Wreath Prime-Order Generating Polynomials and Chernoff/Factorial Bounds

`PaperLib.GroupTheory.SylowIntersection.WreathBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/SylowIntersection/WreathBound.lean) · 8 public theorems · 2 definitions · 911 lines

This module defines the recursive prime-order generating polynomial `Polynomial.wreathPrimeOrderPoly p r` for the iterated cyclic wreath product `iteratedCyclicWreath p r`, proves that its $k$-th coefficient counts prime-order elements moving $p k$ points, derives the coefficientwise domination for `sylowWreathSubgroup p n`, and establishes the Chernoff and factorial ratio bounds.

**Main declarations**

- `Polynomial.wreathPrimeOrderPoly`, `TauCeti.PermutationWreathProduct.coeff_wreathPrimeOrderPoly`, `TauCeti.PermutationWreathProduct.natCard_sylowWreath_cycleType_le_coeff_prod`, `TauCeti.PermutationWreathProduct.natCard_sylowWreath_cycleType_le_exp_pow`, `TauCeti.PermutationWreathProduct.sylowWreath_cycleType_ratio_le`.

**Sources**: [Eberhard 2025](https://doi.org/10.1515/jgth-2025-0094), *Intersections of Sylow 2-subgroups in symmetric groups*; [Dixon & Mortimer 1996](https://doi.org/10.1007/978-1-4612-0731-3), *Permutation Groups*; [Robinson 1982](https://doi.org/10.1007/978-1-4684-0128-8), *A Course in the Theory of Groups*


