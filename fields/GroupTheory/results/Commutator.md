# Commutator

Area `PaperLib.GroupTheory.Commutator` of DeepMind's PaperLib: 18 modules, 598 public theorems, 110 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BavardDuality` | 8 | Bavard's Duality Theorem and Free-Group Commutator Positivity |
| `BoundedCentralizer` | 22 | Quantitative Schur Central-Index Theorem and B. H. Neumann's Bounded-Centralizer Theorem |
| `BoundedConjugacy` | 26 | FC-Centers, BFC Extensions, and Compact Topological FC-Groups |
| `CommutatorLength` | 59 | Commutator Length, Commutator Width, and Stable Commutator Length |
| `CommutingProbability` | 39 | Commuting Probability, Gustafson's `5 / 8` Gap, and Isoclinic `5 / 8` Rigidity |
| `CoprimeCommutator` | 36 | Coprime Commutators and the Lower Fitting Series |
| `GradedLie` | 73 | Lazard's Associated Graded Lie Ring of a Strongly Central Filtration |
| `HaarRelativeProbability` | 34 | Haar-Measure Relative $n$-th Nilpotency Degree and Continuous Relative $n$-Isoclinism |
| `HallPetrescu` | 13 | Iterated Element Commutators and the Hall–Petrescu Collection Formula |
| `MetabelianPower` | 36 | Metabelian Power-Commutator Expansion |
| `OuterCommutatorWord` | 27 | Outer Commutator Words and Outer Commutator Varieties |
| `PowerCommutatorPrime` | 5 | Cyclic Wreath Products of Prime Order and the Hall–Petrescu Class-$p$ Power Formula |
| `RelativeDegreeBounds` | 15 | Sharp Upper Bounds for Relative Commutativity Degrees |
| `RelativeProbability` | 54 | Relative and Multiple Element Commutativity Degrees |
| `RestrictedLowerCentral` | 32 | Restricted Lower $p$-Central Series (Zassenhaus Filtration) |
| `ThreeSubgroups` | 35 | Relative Three-Subgroups Calculus and Central-Series Commutator Pairings |
| `VerbalProbability/Basic` | 40 | Verbal Satisfaction Probabilities, Engel Words, and Pairwise Subgroup-Generation Probabilities |
| `VerbalProbability/TwoEngelGap` | 44 | The `95 / 96` Probability Gap for the `2`-Engel Word |

### Bavard's Duality Theorem and Free-Group Commutator Positivity

`PaperLib.GroupTheory.Commutator.BavardDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/BavardDuality.lean) · 8 public theorems · 17 definitions · 1,037 lines

Bavard's Hahn-Banach duality theorem for arbitrary groups `G` and `g ∈ _root_.commutator G`: extremal attainment when `0 < Group.stableCommutatorLength g`, variational supremum formula, and vanishing criterion, together with exact formulas `scl([a, b]) = 1 / 2`, `cl([a, b] ^ n) = n / 2 + 1`, `cl([a, b] ^ 2) = 2`, and `cw(FreeGroup (Fin 2)) = ⊤`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.Group.exists_homogeneousQuasimorphism_eq_stableCommutatorLength`, `PaperLib.Group.stableCommutatorLength_eq_sSup`, `PaperLib.Group.stableCommutatorLength_eq_zero_iff`: Bavard's duality theorem, extremal attainment, and vanishing criterion.
- `PaperLib.FreeGroup.stableCommutatorLength_commutator_gen`, `PaperLib.FreeGroup.commutatorLength_commutator_gen_pow`, `PaperLib.FreeGroup.commutatorLength_commutator_gen_sq`, `PaperLib.FreeGroup.commutatorWidth_fin_two`, `PaperLib.Group.exists_not_isCommutatorProduct_one`: exact free-group commutator length, stable commutator length, infinite commutator width, and nontrivial non-commutator witness.

**Literature-linked results**

- *theorem, exact match* — Bavard's duality theorem: extremal homogeneous quasimorphism attainment when scl_G(g) > 0, variational supremum formula, and vanishing criterion. (3 declarations; Bavard 1991)
- *theorem, close match* — Exact free-group evaluations scl([a, b]) = 1/2, cl([a, b]^n) = ⌊n/2⌋ + 1, cl([a, b]^2) = 2, infinite commutator width cw(F₂) = ∞, and nontrivial non-commutator witness. (5 declarations; Bavard 1991; Culler 1981; Calegari 2009; Calegari & Fujiwara 2010)

**Sources**: [Bavard 1991](https://zbmath.org/?q=an:0810.20026), *Longueur stable des commutateurs*; [Culler 1981](https://doi.org/10.1016/0040-9383(81)90033-1), *Using surfaces to solve equations in free groups*; [Calegari 2009](https://doi.org/10.1090/s0894-0347-09-00634-1), *Stable commutator length is rational in free groups*; [Calegari & Fujiwara 2010](https://doi.org/10.4171/ggd/75), *Stable commutator length in word-hyperbolic groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Quantitative Schur Central-Index Theorem and B. H. Neumann's Bounded-Centralizer Theorem

`PaperLib.GroupTheory.Commutator.BoundedCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/BoundedCentralizer.lean) · 22 public theorems · 3 definitions · 919 lines

For a group $G$ whose center $Z(G)$ has finite index $[G : Z(G)] = m$, Issai Schur proved that the derived subgroup $[G, G]$ is finite and that its exponent divides $m$ via the center transfer homomorphism $g \mapsto g^{[G : Z(G)]}$. More generally, Bernhard H. Neumann (1954) proved that a group $G$ has finite derived subgroup $[G, G]$ if and only if the conjugacy classes of $G$ have uniformly bounded finite cardinality (equivalently, every centralizer $C_G(x)$ has finite index at most $n$), with $|[G, G]|$ bounded explicitly in terms of $n$ (sharpened quantitatively by James Wiegold in 1957).

**Main declarations**

- **Conjugation-invariant word-length bound**: `Subgroup.finite_and_natCard_closure_le_of_conjInvariant_pow_eq_one`.
- **Quantitative Schur central-index theorem**: `Group.schurCommutatorBound`, `Group.schurCommutatorBound_def`, `Group.schurCommutatorBound_zero`, `Group.schurCommutatorBound_one`, `Group.schurCommutatorBound_mono`, `Group.finite_commutator_of_finiteIndex_center`, `Group.natCard_commutator_le_of_index_center_le`.
- **B. H. Neumann's bounded-centralizer-index theorem (1954)**: `Group.bNeumannBound`, `Group.bNeumannBound_def`, `Group.bNeumannBound_zero`, `Group.bNeumannBound_one`, `Group.bNeumannBound_mono`, `Group.finite_and_natCard_commutator_le_of_forall_index_centralizer_le`, `Group.natCard_commutator_le_of_forall_index_centralizer_le`, `Group.exists_commutator_bound_of_forall_index_centralizer_le`, `Group.forall_finiteIndex_and_index_centralizer_le_of_finite_commutator`, `Group.finite_commutator_iff_exists_forall_index_centralizer_le`.
- **Infinite and finite non-abelian witnesses**: `Group.infinite_mulInt_prod_dihedral_four`, `Group.not_isMulCommutative_mulInt_prod_dihedral_four`, `Group.finiteIndex_and_index_centralizer_le_two_mulInt_prod_dihedral_four`, `Group.natCard_commutator_mulInt_prod_dihedral_four`, `Equiv.Perm.forall_index_centralizer_le_three_fin_three`, `Equiv.Perm.natCard_commutator_fin_three`.

**Literature-linked results**

- *theorem, close match* — Explicit quantitative cardinal bounds for Schur's central-index theorem and B. H. Neumann's bounded-centralizer theorem. (2 declarations; Neumann 1954; Neumann 1951)
- *theorem, exact match* — Schur's finiteness of [G, G] when [G : Z(G)] &lt; ∞ and B. H. Neumann's equivalence between finiteness of [G, G] and uniformly bounded conjugacy-class sizes. (4 declarations; Neumann 1954; Neumann 1951; Segal 1999)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Neumann 1951](https://doi.org/10.1112/plms/s3-1.1.178), *Groups with Finite Classes of Conjugate Elements (In Memoriam Issai Schur)*; [Segal 1999](https://doi.org/10.1093/qjmath/50.200.505), *On groups with bounded conjugacy classes*


### FC-Centers, BFC Extensions, and Compact Topological FC-Groups

`PaperLib.GroupTheory.Commutator.BoundedConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/BoundedConjugacy.lean) · 26 public theorems · 0 definitions · 512 lines

This module develops the commutator and topological rigidity theory of finite-conjugacy-class (FC) groups and connects `Group.fcCenter` (`PaperLib.GroupTheory.Geometric.WreathProduct.ICC`) and `Group.IsFCGroup` (`PaperLib.GroupTheory.Growth.LocallySubexponential`) with the canonical `Group.IsBFC` API (`PaperLib.GroupTheory.BoundedConjugacy.Basic`) and B. H. Neumann's 1954 BFC theorem (`PaperLib.GroupTheory.BoundedConjugacy.Neumann`).

**Main declarations**

- `Group.map_fcCenter_le`, `MulEquiv.map_fcCenter`, `Group.fcCenter_characteristic`, `Group.fcCenter_eq_top_of_isMulCommutative`, `Group.instIsFCGroupFcCenter`: FC-center characteristicity and hereditary FC structure.
- `Group.isFCGroup_iff_forall_finite_conjugatesOf`, `Group.isFCGroup_iff_fcCenter_eq_top`, `Group.IsFCGroup.finite_conjugatesOf`, `Group.IsFCGroup.fcCenter_eq_top`, `Group.IsFCGroup.finiteIndex_centralizer_singleton`, `Group.IsFCGroup.finiteIndex_centralizer_of_finite`, `Group.instIsFCGroupOfIsMulCommutative`, `Group.instIsFCGroupProd`, `Group.instIsFCGroupPi`, `RestrictedBase.instIsFCGroup`: FC-group characterizations and permanence instances.
- `Group.IsBFC.toIsFCGroup`, `Group.isBFC_iff_exists_encard_conjugatesOf_le`, `Group.IsBFC.of_finiteIndex_center`, `Group.IsBFC.of_surjective`, `MulEquiv.isBFC_iff`, `Group.instIsBFCPi`: complementary `Group.IsBFC` bridge and permanence extensions.
- `Group.IsFCGroup.finiteIndex_center_of_normal_abelian_finiteIndex`, `Group.IsFCGroup.finiteIndex_center_of_abelian_finiteIndex`, `Group.IsFCGroup.toIsBFC_of_normal_abelian_finiteIndex`, `Group.IsFCGroup.toIsBFC_of_abelian_finiteIndex`: abelian-by-finite FC center theorem.
- `Group.isClosed_setOf_encard_conjugatesOf_le`, `Group.fcCenter_eq_iUnion_encard_conjugatesOf_le`, `Group.measurableSet_fcCenter`, `Group.IsFCGroup.toIsBFC_of_compactSpace`, `Group.IsFCGroup.finite_commutator_of_compactSpace`: topological and compact Hausdorff FC theory.
- `RestrictedBase.infinite_commutator_permFinThree_nat`, `RestrictedBase.not_isBFC_permFinThree_nat`, `RestrictedBase.permFinThree_isFCGroup_not_isBFC`: restricted-product FC sharpness witness.

**Literature-linked results**

- *theorem, close match* — FC and BFC permanence, BFC collapse of compact Hausdorff FC-groups and abelian-by-finite FC-groups, and non-BFC FC-group witness ⊕_ℕ S₃. (8 declarations; Neumann 1951; Neumann 1954; Segal 1999)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wilson 1998](https://doi.org/10.1093/oso/9780198500827.001.0001), *Profinite Groups*; [Neumann 1951](https://doi.org/10.1112/plms/s3-1.1.178), *Groups with Finite Classes of Conjugate Elements (In Memoriam Issai Schur)*; [Neumann 1954](https://doi.org/10.1112/jlms/s1-29.2.236), *Groups Covered By Permutable Subsets*; [Segal 1999](https://doi.org/10.1093/qjmath/50.200.505), *On groups with bounded conjugacy classes*


### Commutator Length, Commutator Width, and Stable Commutator Length

`PaperLib.GroupTheory.Commutator.CommutatorLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/CommutatorLength.lean) · 59 public theorems · 6 definitions · 742 lines

This module develops the algebraic and asymptotic calculus of commutator products in arbitrary groups: the predicate `Group.IsCommutatorProduct` of being a product of `k` simple commutators, commutator length `Group.commutatorLength` on `_root_.commutator G`, commutator width `Group.commutatorWidth` in `ℕ∞`, stable commutator length `Group.stableCommutatorLength` with Fekete's subadditive limit theorem, and Culler's power-product identity yielding the universal upper bound `scl([a, b]) ≤ 1 / 2`.

**Main declarations**

- `Group.IsCommutatorProduct`: predicate that `g : G` is a product of `k` simple commutators.
- `Group.commutatorLength`: minimal number of simple commutators representing `g ∈ commutator G`.
- `Group.commutatorWidth`: supremum in `ℕ∞` of `Group.commutatorLength` across `commutator G`.
- `Group.stableCommutatorLength`, `Group.tendsto_commutatorLength_div_atTop`: stable commutator length `inf_{n ≥ 1} cl(g ^ n) / n` and Fekete convergence `lim_{n → ∞} cl(g ^ n) / n = scl(g)`.
- `Group.culler_pow_mul_eq`, `Group.isCommutatorProduct_mul_pow_mul_inv`, `Group.isCommutatorProduct_commutatorElement_pow`, `Group.stableCommutatorLength_commutatorElement_le_half`: Culler's power-product identity and the universal bound `scl([a, b]) ≤ 1 / 2`.
- `Group.commutatorMap`, `Group.commutatorLength_map_le`, `Group.stableCommutatorLength_map_le`, `Group.commutatorLength_prod`, `Group.commutatorWidth_prod`, `Group.commutatorWidth_eq_zero_iff`, `Group.commutatorWidth_le_one_iff`, `Group.stableCommutatorLength_zpow`, `Group.stableCommutatorLength_eq_zero_of_isOfFinOrder`: functorial monotonicity, direct product max formulas, commutative and width-one criteria, power homogeneity, and torsion vanishing.

**Literature-linked results**

- *theorem, exact match* — Products of k simple commutators, commutator length on [G, G], commutator width in ℕ∞, and stable commutator length. (6 declarations; Calegari 2009; Calegari & Fujiwara 2010)
- *theorem, close match* — Monotonicity, conjugacy invariance, power homogeneity, and torsion/finite-group vanishing of stable commutator length. (7 declarations; Calegari 2009; Calegari & Fujiwara 2010)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Calegari 2009](https://doi.org/10.1090/s0894-0347-09-00634-1), *Stable commutator length is rational in free groups*; [Calegari & Fujiwara 2010](https://doi.org/10.4171/ggd/75), *Stable commutator length in word-hyperbolic groups*


### Commuting Probability, Gustafson's `5 / 8` Gap, and Isoclinic `5 / 8` Rigidity

`PaperLib.GroupTheory.Commutator.CommutingProbability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/CommutingProbability.lean) · 39 public theorems · 0 definitions · 953 lines

For a finite group `G`, Mathlib's commuting probability `commProb G = Nat.card { p : G × G // Commute p.1 p.2 } / (Nat.card G : ℚ) ^ 2` equals the ratio `Nat.card (ConjClasses G) / Nat.card G` of conjugacy classes to group elements. Following William H. Gustafson (1973), this module establishes the central-index and smallest-prime upper bounds on `commProb G`, proves the universal `(5 / 8, 1)` commutativity gap (refined to `(11 / 27, 1)` on finite groups of odd order), derives the exact commuting-probability formula for groups whose derived subgroup has order `2`, characterizes the extremal value `commProb G = 5 / 8` via central index `4` and central-quotient isomorphism with the Klein four-group, and evaluates `commProb` on `DihedralGroup 4`, `Equiv.Perm (Fin 3)`, and `DihedralGroup 5`.

**Main declarations**

- **Unconditional conjugacy-class and central-index bounds**: `Group.two_mul_card_conjClasses_le_card_add_card_center`, `commProb_le_one_add_inv_index_center`, `index_center_mul_two_mul_commProb_sub_one_le_one`, `cast_index_center_le_inv_two_mul_commProb_sub_one`, `index_center_le_floor_inv_two_mul_commProb_sub_one`.
- **Prime-refined non-commutative gap and smallest-prime specializations**: `Group.mul_card_conjClasses_le_card_add_sub_one_mul_card_center`, `Subgroup.sq_le_index_center_of_forall_subgroup_quotient_center`, `commProb_le_of_forall_subgroup_quotient_center`, `commProb_prime_gap_lt_add_one_div_two_mul`, `commProb_prime_gap_strictAntiOn`, `commProb_le_minFac_index_center_gap_of_not_isMulCommutative`, `commProb_le_minFac_card_gap_of_not_isMulCommutative`.
- **Gustafson's `5 / 8` theorem and odd-order `11 / 27` refinement**: `commProb_le_five_eighths_of_not_isMulCommutative`, `five_eighths_lt_commProb_iff_isMulCommutative`, `commProb_le_eleven_twenty_sevenths_of_odd_card_of_not_isMulCommutative`, `eleven_twenty_sevenths_lt_commProb_iff_isMulCommutative_of_odd_card`.
- **Exact formula for derived subgroups of order `2`**: `Subgroup.commutator_le_center_of_card_commutator_eq_two`, `ConjClasses.carrier_mk_eq_smul_commutator_of_card_commutator_eq_two`, `ConjClasses.card_carrier_mk_eq_two_of_card_commutator_eq_two`, `Subgroup.index_centralizer_eq_two_of_card_commutator_eq_two`, `Group.two_mul_card_conjClasses_eq_card_add_card_center_of_card_commutator_eq_two`, `Group.card_conjClasses_eq_of_card_commutator_eq_two`, `commProb_eq_one_add_inv_index_center_of_card_commutator_eq_two`.
- **Characterization of the `5 / 8` extremum**: `Subgroup.index_center_eq_four_iff_nonempty_quotient_center_mulEquiv_kleinFour`, `commProb_eq_five_eighths_iff_index_center_eq_four`, `commProb_eq_five_eighths_iff_nonempty_quotient_center_mulEquiv_kleinFour`, `tfae_commProb_eq_five_eighths`, `Subgroup.card_commutator_eq_two_of_index_center_eq_four`, `Subgroup.commutator_le_center_of_index_center_eq_four`, `card_commutator_eq_two_of_commProb_eq_five_eighths`, `commutator_le_center_of_commProb_eq_five_eighths`.
- **Explicit finite-group witnesses (`D₄`, `S₃`, `D₅`)**: `DihedralGroup.card_center_four`, `DihedralGroup.index_center_four`, `DihedralGroup.card_commutator_four`, `DihedralGroup.commProb_four`, `Equiv.Perm.index_center_fin_three`, `Equiv.Perm.commProb_fin_three`, `DihedralGroup.index_center_five`, `DihedralGroup.commProb_five`.

**Literature-linked results**

- *theorem, exact match* — Gustafson's universal bound Pr(xy = yx) ≤ 5/8 for non-abelian finite groups and characterization of equality via G/Z(G) ≅ C₂ × C₂. (8 declarations; Gustafson 1973; Erfanian, Rezaei & Lescot 2007)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*; [Erfanian, Rezaei & Lescot 2007](https://doi.org/10.1080/00927870701545044), *On the Relative Commutativity Degree of a Subgroup of a Finite Group*


### Coprime Commutators and the Lower Fitting Series

`PaperLib.GroupTheory.Commutator.CoprimeCommutator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/CoprimeCommutator.lean) · 36 public theorems · 3 definitions · 1,453 lines

This module develops the $\delta_k^*$-commutators of Acciarri, Shumyatsky, and Thillaisundaram, their powers, the characteristic subgroups $\delta_k^*(G)$, finite surjective lifting of $\delta_k^*$-commutators, the general finite identity $\delta_1^*(G) = \gamma_\infty(G)$, the finite solvable equality $\delta_k^*(G) = \gamma_\infty^{(k)}(G)$, and the Sylow intersection theorem $P \cap \delta_k^*(G) = \langle c \in P \mid c \text{ is a } \delta_k^*\text{-commutator} \rangle$ (together with its $n$-th power formulation for $|G| = p^a n$ with $p \nmid n$), plus concrete `[Nontrivial]` witnesses on $\mathrm{Sym}(3)$, $\mathrm{Sym}(4)$, and $A_5$. All results are proved under standard Lean axioms.

**Main declarations**

- `Group.IsDeltaStarCommutator`, `Group.IsDeltaStarPower`, `Subgroup.deltaStarSubgroup`, `Subgroup.instCharacteristicDeltaStarSubgroup`, `Subgroup.instNormalDeltaStarSubgroup`, `Subgroup.deltaStarSubgroup_antitone`, `Subgroup.map_deltaStarSubgroup_le`, `MulEquiv.map_deltaStarSubgroup`.
- `Group.exists_isDeltaStarCommutator_map_eq`, `Group.exists_isDeltaStarPower_map_eq_dvd`, `Subgroup.map_deltaStarSubgroup_of_surjective`, `Subgroup.deltaStarSubgroup_quotient_eq`.
- `Group.commute_of_coprime_orderOf_of_isNilpotent`, `Subgroup.deltaStarSubgroup_one_eq_nilpotentResidual`.
- `Subgroup.deltaStarSubgroup_eq_lowerFittingSeries_of_isSolvable`, `Subgroup.sylow_inf_deltaStarSubgroup_eq_closure`, `Subgroup.sylow_inf_deltaStarSubgroup_eq_closure_pow`.
- Concrete witnesses on `Equiv.Perm (Fin 3)`, `Equiv.Perm (Fin 4)`, and `alternatingGroup (Fin 5)`.

**Literature-linked results**

- *theorem, close match* — Recursive coprime δ_k*-commutators, their prime-power/exponent powers, and the generated characteristic subgroups δ_k*(G). (3 declarations; Gorenstein 2007; Isaacs 2008)
- *theorem, close match* — Surjective invariance of δ_k*(G), identification of δ₁*(G) with the nilpotent residual γ_∞(G) and of δ_k*(G) with the lower Fitting series in finite solvable groups, and Sylow generation. (5 declarations; Gorenstein 2007; Isaacs 2008; Robinson 1996)

**Sources**: Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*


### Lazard's Associated Graded Lie Ring of a Strongly Central Filtration

`PaperLib.GroupTheory.Commutator.GradedLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/GradedLie.lean) · 73 public theorems · 23 definitions · 1,040 lines

For a group $G$ and a $0$-indexed strongly central filtration $F_0 = G \ge F_1 \ge \cdots$ (`PaperLib.Subgroup.IsStronglyCentralFiltration F`, with $[F_m, F_n] \le F_{m + n + 1}$), Michel Lazard (1954) showed that $[x, y] = x y x^{-1} y^{-1}$ descends to a $\mathbb{Z}$-bilinear bracket on $\mathrm{gr}^F(G) = \bigoplus_{m \ge 0} (F_m / F_{m + 1})_{\mathrm{add}}$ whose Jacobi identity reflects the Hall–Witt identity. Building on `PaperLib.Subgroup.IsStronglyCentralFiltration`, we construct graded pieces and symbols, prove bimultiplicativity, coset descent, skew-symmetry, and the homogeneous Leibniz identity, assemble the `LieRing` structure and functoriality, and specialize to `Group.LowerCentralLieRing G` with abelianization, nilpotent/perfect characterizations, and $D_4$.

**Main declarations**

- `PaperLib.Subgroup.IsStronglyCentralFiltration.GradedPiece`, `gradedSymbol`, `gradedPieceCongr`, `AssociatedGraded`, `gradedOf`, `gradedLof`.
- `PaperLib.Subgroup.IsStronglyCentralFiltration.gradedBracketBilin`, `gradedBracketBilin_unique`, `gradedBracketBilin_swap`, `gradedBracketBilin_self`, `gradedBracketBilin_leibniz`.
- `PaperLib.Subgroup.IsStronglyCentralFiltration.instLieRingAssociatedGraded`, `gradedPieceMap`, `associatedGradedLieHom`, `associatedGradedLieHom_id`, `associatedGradedLieHom_comp`.
- `Group.LowerCentralLieRing`, `Group.lowerCentralLieOf`, `Group.lowerCentralGradedPieceZeroEquiv`, `Group.isMulCommutative_iff_subsingleton_lowerCentralGradedPiece_one`, `Group.isPerfect_iff_subsingleton_lowerCentralLieRing`, `DihedralGroup.lowerCentralLieRing_bracket_sr_r_four_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Graded abelian quotients F_m/F_{m+1}, direct-sum carrier gr^F(G), commutator-induced ℤ-bilinear Lie bracket, and the lower central Lie ring. (7 declarations; Lazard 1954; Bourbaki 1998)
- *theorem, exact match* — Well-definedness and Lie-ring axioms of Lazard's associated graded commutator bracket, abelian/perfect criteria, and non-vanishing bracket on D₄. (4 declarations; Lazard 1954; Bourbaki 1998)

**Sources**: Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*


### Haar-Measure Relative $n$-th Nilpotency Degree and Continuous Relative $n$-Isoclinism

`PaperLib.GroupTheory.Commutator.HaarRelativeProbability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/HaarRelativeProbability.lean) · 34 public theorems · 11 definitions · 1,151 lines

This module develops the Haar-measure relative $n$-th nilpotency degree `PaperLib.Group.haarRelNilpotencyDegree` for closed subgroups of compact topological groups, proves its coincidence with the finite multiple relative commutativity degree `Group.multRelCommProb` on finite discrete groups, defines continuous relative $n$-isoclinism `PaperLib.Group.ContinuousRelNIsoclinism`, and establishes invariance of `PaperLib.Group.haarRelNilpotencyDegree` under continuous relative $n$-isoclinism, central-factor absorption, and continuous group isomorphisms.

**Main definitions**

- `PaperLib.Group.haarRelNilpotencyDegree`: for a compact topological group `G`, a closed subgroup `H : Subgroup G`, and `n : ℕ`, the normalized product Haar measure of the commuting locus `{(f, g) : (Fin n → H) × G | iteratedElemCommutator n (fun i ↦ (f i : G)) g = 1}` computed with respect to `TauCeti.haarProb`.
- `PaperLib.Group.ContinuousRelNIsoclinism` and `PaperLib.Group.IsContinuousRelNIsoclinic`: a relative $n$-isoclinism between subgroup pairs `(H₁, G₁)` and `(H₂, G₂)` whose quotient isomorphism `G₁ ⧸ Z_n(G₁) ≃* G₂ ⧸ Z_n(G₂)` is a topological isomorphism.

**Main results**

- `PaperLib.Subgroup.isClosed_upperCentralSeries` and `PaperLib.Subgroup.isClosed_subgroupOf_upperCentralSeries`: closedness of the $n$-th upper central series subgroup and its restriction to any subgroup in a Hausdorff topological group.
- `PaperLib.Subgroup.upperCentralSeries_eq_subgroupOf_of_sup_eq_top`: equality `Z_n(H) = Z_n(G).subgroupOf H` whenever `H ⊔ Z_n(G) = ⊤`.
- `PaperLib.Group.haarProb_unique`, `PaperLib.Group.map_haarProb_eq_of_surjective`, and `PaperLib.Group.measurePreserving_haarProb_of_surjective`: uniqueness and pushforward invariance of `TauCeti.haarProb` under continuous surjective group homomorphisms between compact topological groups.
- `PaperLib.Group.haarRelNilpotencyDegree_le_one`, `PaperLib.Group.haarRelNilpotencyDegree_eq_one_of_iteratedCommutator_eq_bot`, and `PaperLib.Group.haarRelNilpotencyDegree_eq_multRelCommProb_of_finite`: basic bounds and coincidence with `Group.multRelCommProb` on finite discrete groups.
- `PaperLib.Group.haarRelNilpotencyDegree_eq_of_isContinuousRelNIsoclinic`: invariance of the Haar relative $n$-th nilpotency degree under continuous relative $n$-isoclinism for compact Hausdorff second-countable groups.
- `PaperLib.Group.haarRelNilpotencyDegree_eq_of_sup_upperCentralSeries_eq_top`: invariance under passing to `H` or `⊤` when `H ⊔ Z_n(G) = ⊤`.
- `PaperLib.Group.haarRelNilpotencyDegree_map_continuousMulEquiv`: invariance under continuous group isomorphisms and automorphisms.
- `PaperLib.Circle.haarRelNilpotencyDegree_eq_one` and `PaperLib.DihedralGroup.haarRelNilpotencyDegree_three`: concrete evaluations on the compact circle group and the finite dihedral group $D_3$.

**Literature-linked results**

- *theorem, close match* — Haar-probability n-th relative nilpotency degree on compact groups and continuous relative n-isoclinism of subgroup pairs. (3 declarations; Gustafson 1973; Erfanian, Rezaei & Lescot 2007; Hall 1940)
- *theorem, close match* — Gustafson–Lescot–Hall invariance of compact Haar relative nilpotency degree under continuous relative n-isoclinism and coincidence with finite counting probability. (5 declarations; Gustafson 1973; Erfanian, Rezaei & Lescot 2007; Hall 1940)

**Sources**: [Bröcker & tom Dieck 1985](https://doi.org/10.1007/978-3-662-12918-0), *Representations of Compact Lie Groups*; [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*; [Erfanian, Rezaei & Lescot 2007](https://doi.org/10.1080/00927870701545044), *On the Relative Commutativity Degree of a Subgroup of a Finite Group*; [Hall 1940](https://doi.org/10.1515/crll.1940.182.130), *The classification of prime-power groups*


### Iterated Element Commutators and the Hall–Petrescu Collection Formula

`PaperLib.GroupTheory.Commutator.HallPetrescu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/HallPetrescu.lean) · 13 public theorems · 8 definitions · 632 lines

This module develops right-normed iterated element commutators `Group.iteratedCommutator`, the characterization of `lowerCentralSeries` as the subgroup generated by iterated commutators, and the Hall–Petrescu collection formula $$x^n y^n = (x y)^n \prod_{k = 2}^n c_k^{\binom{n}{k}}, \qquad c_k \in \gamma_{k - 1}(\langle x, y \rangle),$$ proved via Petrescu's free-group kernel-intersection theorem.

**Main declarations**

- `Group.iteratedCommutator`, `MonoidHom.map_iteratedCommutator`, `Group.iteratedCommutator_eq_one_of_one_mem`, `Group.iteratedCommutator_mem_lowerCentralSeries`.
- `Subgroup.lowerCentralSeries_eq_normalClosure_iteratedCommutator`, `Subgroup.lowerCentralSeries_eq_closure_iteratedCommutator`.
- `Group.exists_hallPetrescu`, `Group.exists_commutator_pow_hallPetrescu`.

**Literature-linked results**

- *theorem, exact match* — Right-normed iterated element commutator of a list of group elements. (1 declaration; Hall 1934; Huppert 1967)
- *theorem, exact match* — Generation of γ_k(G) by iterated commutators and the Hall–Petrescu binomial power-commutator collection identity x^n y^n = (xy)^n ∏_{k=2}^n c_k^{C(n,k)}. (5 declarations; Hall 1934; Huppert 1967; Robinson 1996)

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hall 1934](https://doi.org/10.1112/plms/s2-36.1.29), *A Contribution to the Theory of Groups of Prime-Power Order*


### Metabelian Power-Commutator Expansion

`PaperLib.GroupTheory.Commutator.MetabelianPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/MetabelianPower.lean) · 36 public theorems · 7 definitions · 815 lines

This module develops the right-action element commutator `Group.rightComm`, the bi-indexed left-normed right iterated commutator `Group.rightIteratedComm`, and Xu's exact binomial power-commutator expansion in metabelian groups: $$(a b^{-1})^n = a^n \Biggl(\prod_{\substack{i \ge 1,\; j \ge 1 \\ i + j \le n}} [i a, j b]^{\binom{n}{i + j}}\Biggr) b^{-n},$$ where $[x, y] := x^{-1} y^{-1} x y$ and $[i a, j b] = [a, b, \underbrace{a, \dots, a}_{i - 1}, \underbrace{b, \dots, b}_{j - 1}]$.

**Main definitions**

- `Group.rightComm`: the right-action element commutator `a⁻¹ * b⁻¹ * a * b`.
- `Group.rightIteratedComm`: the bi-indexed left-normed right iterated commutator `[i a, j b]`.
- `Group.metabelianCommProd`: the metabelian binomial commutator product `∏_{1 ≤ i, j ≤ n, i + j ≤ n} [i a, j b] ^ n.choose (i + j)`.

**Main results**

- `Group.IsMetabelian.mul_inv_pow_eq`, `Group.IsMetabelian.mul_pow_eq`: the metabelian power-commutator expansion for `(a * b⁻¹) ^ n` and `(a * b) ^ n`.
- `Group.IsMetabelian.mul_inv_sq_eq`, `Group.IsMetabelian.mul_inv_cube_eq`: quadratic and cubic specializations.
- `DihedralGroup.rightComm_sr_zero_r_one_four`, `DihedralGroup.mul_inv_sq_sr_zero_r_one_four`, `DihedralGroup.mul_inv_cube_sr_zero_r_one_three`: nontrivial metabelian witnesses on `DihedralGroup 4` and `DihedralGroup 3`.
- `Equiv.Perm.not_mul_inv_cube_eq_fin_four`, `Equiv.Perm.exists_not_mul_inv_cube_eq_fin_four`: sharpness counterexample showing metabelianity cannot be dropped for `n ≥ 3` (in `S₄`).

**Literature-linked results**

- *theorem, close match* — Right commutator [x, y] = x⁻¹y⁻¹xy, bi-indexed iterated commutator [i a, j b], and metabelian binomial commutator product. (3 declarations; Hall 1934; Huppert 1967)
- *theorem, close match* — Exact metabelian power-commutator expansion and non-metabelian failure witness on S₄. (5 declarations; Hall 1934; Huppert 1967)

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Hall 1934](https://doi.org/10.1112/plms/s2-36.1.29), *A Contribution to the Theory of Groups of Prime-Power Order*


### Outer Commutator Words and Outer Commutator Varieties

`PaperLib.GroupTheory.Commutator.OuterCommutatorWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/OuterCommutatorWord.lean) · 27 public theorems · 7 definitions · 555 lines

This module develops disjoint-alphabet outer commutators of free-group words, finitary word composition, polynilpotent words, the inductive class of outer commutator words, and outer commutator varieties of groups.

**Main declarations**

- `PaperLib.FreeGroup.outerComm`, `PaperLib.FreeGroup.outerComm_def`, `PaperLib.FreeGroup.evalWord_outerComm`: disjoint-alphabet outer commutator `⁅FreeGroup.map Sum.inl u, FreeGroup.map Sum.inr w⁆` in `FreeGroup (α ⊕ β)`.
- `PaperLib.FreeGroup.outerCommFin`, `PaperLib.FreeGroup.outerCommFin_def`, `PaperLib.FreeGroup.evalWord_outerCommFin`, `PaperLib.FreeGroup.map_finSumFinEquiv_outerComm`: finitary block outer commutator in `FreeGroup (Fin (s + t))` and compatibility with `finSumFinEquiv`.
- `PaperLib.FreeGroup.compWord`, `PaperLib.FreeGroup.compWord_def`, `PaperLib.FreeGroup.evalWord_compWord`: composite word `u ∘ v : FreeGroup (Fin (s * t))` substituting disjoint `t`-variable blocks of `v` into `u`.
- `PaperLib.FreeGroup.polynilpotentArity`, `PaperLib.FreeGroup.polynilpotentWord`, `PaperLib.FreeGroup.evalWord_polynilpotentWord_cons`: iterated composites of `FreeGroup.nilpotentWord` associated to a class tuple `cs : List ℕ`.
- `PaperLib.FreeGroup.IsOuterCommutator`: inductive predicate characterizing outer commutator words in `FreeGroup (Fin m)`, with weight positivity (`PaperLib.FreeGroup.IsOuterCommutator.pos`), weight-`1` uniqueness (`PaperLib.FreeGroup.IsOuterCommutator.eq_of_one`), conjugation and inversion closure of value sets (`PaperLib.FreeGroup.conj_mem_range_evalWord`, `PaperLib.FreeGroup.IsOuterCommutator.inv_mem_range`), neutrality at `1` in weight at least `2` (`PaperLib.FreeGroup.IsOuterCommutator.evalWord_eq_one_of_eq_one`), closure under composition (`PaperLib.FreeGroup.IsOuterCommutator.compWord`), positive benchmarks (`PaperLib.FreeGroup.isOuterCommutator_commutatorWord`, `PaperLib.FreeGroup.isOuterCommutator_nilpotentWord`, `PaperLib.FreeGroup.isOuterCommutator_solvableWord`, `PaperLib.FreeGroup.isOuterCommutator_polynilpotentWord`), and negative witness `PaperLib.FreeGroup.not_isOuterCommutator_exponentWord_two`.
- `PaperLib.Group.Variety.IsOuterCommutator`, `PaperLib.Group.Variety.isOuterCommutator_def`, `PaperLib.Group.Variety.isOuterCommutator_iff`: mixin class for varieties whose defining laws are outer commutator words, with instances on `top`, `bot`, `abelian`, `nilpotent c`, and `solvable d`, and negative witness `PaperLib.Group.Variety.not_isOuterCommutator_exponent_two`.

**Sources**: [Neumann 1967](https://doi.org/10.1007/978-3-642-88599-0), *Varieties of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Gruenberg 1957](https://doi.org/10.1112/plms/s3-7.1.29), *Residual Properties of Infinite Soluble Groups*; [Turner-Smith 1964](https://doi.org/10.1112/plms/s3-14.2.321), *Marginal Subgroup Properties for Outer Commutator Words*; [Fernández-Alcober & Morigi 2010](https://doi.org/10.1112/jlms/jdq047), *Outer commutator words are uniformly concise*


### Cyclic Wreath Products of Prime Order and the Hall–Petrescu Class-$p$ Power Formula

`PaperLib.GroupTheory.Commutator.PowerCommutatorPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/PowerCommutatorPrime.lean) · 5 public theorems · 5 definitions · 1,121 lines

This module develops two general ingredients for power-commutator calculations modulo lower central subgroups of length $p$ (for odd primes $p > 2$):

1. **`Group.CyclicWreathPrime p`**: the restricted regular wreath product $(\mathbb{Z}/p\mathbb{Z})^{\mathbb{Z}/p\mathbb{Z}} \rtimes (\mathbb{Z}/p\mathbb{Z}) = C_p \wr C_p$, realized as a semidirect product via the cyclic coordinate shift `Group.cyclicWreathShiftHom p`. For prime $p$, we prove $\gamma_p(C_p \wr C_p) = \bot$ (`0`-indexed `lowerCentralSeries`), $\mho_1(\gamma_1(C_p \wr C_p)) = \bot$, and exhibit elements $x_0, y_0 \in C_p \wr C_p$ such that $x_0^p = y_0^p = 1$ yet $(x_0 y_0)^p \ne 1$.
2. **`Group.hallPetrescu_pow_prime_of_nilpotencyClass_le`**: evaluating the free-group Hall–Petrescu word at exponent $p$ produces a universal integer $N$ with $p \nmid N$ such that for every group $H$ satisfying $\gamma_p(H) = \bot$ and $\mho_1(\gamma_1(H)) = \bot$, and every pair $x, y \in H$ with $[x, \gamma_j(H)] \le \gamma_{j+2}(H)$ for $1 \le j \le p - 2$, $$x^p y^p = (x y)^p \cdot [y, \dots, y, x, y]^N.$$

**Main declarations**

- `Group.cyclicWreathShiftHom`, `Group.cyclicWreathShiftHom_apply`, `Group.CyclicWreathPrime`, `Group.cyclicWreathPrime_lowerCentralSeries_prime_eq_bot`, `Group.cyclicWreathPrime_agemo_lowerCentralSeries_one_eq_bot`, `Group.exists_cyclicWreathPrime_pow_ne_one`.
- `Group.hallPetrescu_pow_prime_of_nilpotencyClass_le`.

**Literature-linked results**

- *theorem, exact match* — Cyclic coordinate-shift action and the regular wreath product C_p ≀ C_p. (2 declarations; Hall 1934; Huppert 1967)
- *theorem, exact match* — Nilpotency class p and failure of exponent p in C_p ≀ C_p, alongside Hall's prime-power commutator identity x^p y^p = (xy)^p [y, …, y, x, y]^N. (4 declarations; Hall 1934; Huppert 1967)

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; Gorenstein 2007, *Finite Groups*; [Hall 1934](https://doi.org/10.1112/plms/s2-36.1.29), *A Contribution to the Theory of Groups of Prime-Power Order*


### Sharp Upper Bounds for Relative Commutativity Degrees

`PaperLib.GroupTheory.Commutator.RelativeDegreeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/RelativeDegreeBounds.lean) · 15 public theorems · 0 definitions · 681 lines

For a finite group `G` and a subgroup `H : Subgroup G`, the relative commutativity degree `Group.relCommProb H ⊤` admits an averaging representation over `G` in terms of the intersections `H ⊓ Subgroup.centralizer {g}`, leading to the sharp upper bound `Group.relCommProb H ⊤ ≤ (1 + ((Subgroup.centralizer (H : Set G)).index : ℚ)⁻¹) / 2`. Equality at the threshold `3 / 4` holds if and only if both `Subgroup.centralizer (H : Set G)` has index `2` in `G` and `(Subgroup.center G).subgroupOf H` has index `2` in `H`, which in particular forces `H` to be commutative and—under the structural condition `Subgroup.centralizer (H : Set G) ≤ H ⊔ Subgroup.center G`—implies `(Subgroup.center G).index = 4` and `⁅H, (⊤ : Subgroup G)⁆ = commutator G` of cardinality `2`.

**Main results**

- **Averaging formula, upper bounds, and direct products**: `Group.relCommProb_top_eq_sum_centralizer_inf`, `Group.relCommProb_top_le_half_one_add_centralizer`, `Group.relCommProb_top_le_half_one_add_inv_index_centralizer`, `Group.relCommProb_top_le_half_one_add_union_center_of_le`, `Group.relCommProb_prod_top`.
- **Characterization of `relCommProb H ⊤ = 3 / 4` and structural consequences**: `Group.relCommProb_top_eq_three_fourths_iff`, `Group.isMulCommutative_of_relCommProb_top_eq_three_fourths`, `Group.index_center_eq_four_of_relCommProb_top_eq_three_fourths`, `Group.commutator_top_eq_commutator_of_relCommProb_top_eq_three_fourths`.
- **Concrete computations and sharpness witnesses**: `DihedralGroup.relCommProb_zpowers_r_four`, `DihedralGroup.relCommProb_closure_r2_s_four`, `DihedralGroup.relCommProb_closure_r2_sr_four`, `Equiv.Perm.relCommProb_zpowers_swap_fin_three`, `Equiv.Perm.relCommProb_alternatingGroup_fin_three`, `Group.relCommProb_dihedralFour_prod_permThree`.

**Literature-linked results**

- *theorem, exact match* — Erfanian–Rezaei–Lescot upper bound on relative commutativity degree Pr(H, G) and characterization of the 3/4 threshold. (6 declarations; Erfanian, Rezaei & Lescot 2007; Gustafson 1973)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Erfanian, Rezaei & Lescot 2007](https://doi.org/10.1080/00927870701545044), *On the Relative Commutativity Degree of a Subgroup of a Finite Group*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*


### Relative and Multiple Element Commutativity Degrees

`PaperLib.GroupTheory.Commutator.RelativeProbability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/RelativeProbability.lean) · 54 public theorems · 6 definitions · 719 lines

Flags: 2 formalization caveats

For a finite group `G` and subgroups `H K : Subgroup G`, the relative commutativity degree `Group.relCommProb H K` measures the probability that a uniformly random pair `(h, k) : H × K` commutes (`⁅(h : G), (k : G)⁆ = 1`). More generally, for `n : ℕ`, the multiple relative commutativity degree `Group.multRelCommProb n H K` measures the probability that a uniformly random tuple `(f, k) : (Fin n → H) × K` satisfies the left-normed iterated commutator relation `Group.iteratedElemCommutator n (fun i ↦ (f i : G)) (k : G) = 1`.

**Main declarations**

- **Left-normed iterated commutators**: `Group.leftIteratedComm`, `Group.leftIteratedComm_zero`, `Group.leftIteratedComm_succ`, `Group.leftIteratedComm_one`, `Group.leftIteratedComm_snoc`, `MonoidHom.map_leftIteratedComm`, `Group.iteratedElemCommutator`, `Group.iteratedElemCommutator_zero`, `Group.iteratedElemCommutator_one`, `Group.iteratedElemCommutator_succ`, `Group.iteratedElemCommutator_snoc`, `Group.iteratedElemCommutator_one_right`, `MonoidHom.map_iteratedElemCommutator`, `Subgroup.leftIteratedComm`, `Subgroup.leftIteratedComm_zero`, `Subgroup.leftIteratedComm_succ`, `Subgroup.leftIteratedComm_one`, `Subgroup.leftIteratedComm_snoc`, `Subgroup.map_leftIteratedComm`, `Subgroup.iteratedCommutator`, `Subgroup.iteratedCommutator_zero`, `Subgroup.iteratedCommutator_one`, `Subgroup.iteratedCommutator_succ`, `Subgroup.iteratedCommutator_snoc`, `Subgroup.iteratedCommutator_bot_right`, `Subgroup.iteratedCommutator_eq_bot_of_snoc`, `Subgroup.iteratedCommutator_comm_one`, `Subgroup.map_iteratedCommutator`, `Group.leftIteratedComm_mem_leftIteratedComm`, `Group.iteratedElemCommutator_mem_iteratedCommutator`, `Subgroup.iteratedCommutator_const_eq_bot_iff`, `Subgroup.iteratedCommutator_prod`, `Subgroup.iteratedCommutator_prod_eq_bot_iff`, `Subgroup.iteratedCommutator_pi_eq_bot_iff`.
- **Relative and multiple relative commutativity degrees**: `Group.relCommProb`, `Group.relCommProb_def`, `Group.relCommProb_pos`, `Group.relCommProb_nonneg`, `Group.relCommProb_le_one`, `Group.relCommProb_comm`, `Group.relCommProb_top_top_eq_commProb`, `Group.relCommProb_eq_one_iff`, `Group.relCommProb_bot_left`, `Group.relCommProb_bot_right`, `Group.relCommProb_eq_one`, `Group.relCommProb_congr`, `Group.card_mul_relCommProb_eq_sum_natCard_centralizer`, `Group.multRelCommProb`, `Group.multRelCommProb_def`, `Group.multRelCommProb_pos`, `Group.multRelCommProb_nonneg`, `Group.multRelCommProb_le_one`, `Group.multRelCommProb_zero`, `Group.multRelCommProb_one_eq_relCommProb`, `Group.multRelCommProb_bot_right`, `Group.multRelCommProb_eq_one_iff`, `Group.card_pow_le_card_pow_succ_mul_multRelCommProb`, `Group.multRelCommProb_congr`.
- **Finite-group witnesses**: `Multiplicative.relCommProb_zmod_two`, `DihedralGroup.relCommProb_top_top_three`.

**Literature-linked results**

- *theorem, close match* — Left-normed iterated element and subgroup commutators, relative commutativity degree Pr(H, K), and n-tuple multiple relative commutativity degree. (6 declarations; Erfanian, Rezaei & Lescot 2007; Gustafson 1973)
- *theorem, close match* — Centralizer-sum formula for Pr(H, K) and positivity, monotonicity, and trivial-commutator characterization of multiple relative commutativity degrees. (5 declarations; Erfanian, Rezaei & Lescot 2007; Gustafson 1973)

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Erfanian, Rezaei & Lescot 2007](https://doi.org/10.1080/00927870701545044), *On the Relative Commutativity Degree of a Subgroup of a Finite Group*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*


### Restricted Lower $p$-Central Series (Zassenhaus Filtration)

`PaperLib.GroupTheory.Commutator.RestrictedLowerCentral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/RestrictedLowerCentral.lean) · 32 public theorems · 7 definitions · 944 lines

This module develops Zassenhaus's restricted lower $p$-central series $\Gamma_s(G)$ of a group $G$, Lazard's explicit formula in terms of `lowerCentralSeries`, Zassenhaus's commutator pairing and $p$-power laws for prime $p$, elementary abelian $p$-group quotients, the degreewise filtration on simplicial groups `SimplicialObject GrpCat`, and nontrivial finite-group witnesses on `Multiplicative (ZMod 4)` and `DihedralGroup 4`.

**Main declarations**

- **Restricted lower $p$-central series**: `Subgroup.restrictedLowerPCentralSeries`, `Subgroup.restrictedLowerPCentralSeries_def`, `Subgroup.generator_pow_mem_restrictedLowerPCentralSeries`, `Subgroup.generator_pow_succ_mem_restrictedLowerPCentralSeries`, `Subgroup.restrictedLowerPCentralSeries_zero`, `Subgroup.restrictedLowerPCentralSeries_one`, `Subgroup.restrictedLowerPCentralSeries_antitone`, `Subgroup.map_restrictedLowerPCentralSeries_le`, `Subgroup.map_restrictedLowerPCentralSeries_eq_of_surjective`, `Subgroup.restrictedLowerPCentralSeries_characteristic`, `Subgroup.restrictedLowerPCentralSeries_normal`, `Subgroup.lowerCentralSeries_le_restrictedLowerPCentralSeries`, `Subgroup.lowerCentralSeries_sub_one_le_restrictedLowerPCentralSeries`.
- **Lazard–Zassenhaus theorems (prime $p$)**: `Subgroup.restrictedLowerPCentralSeries_eq_iSup_pow_lowerCentralSeries`, `Subgroup.restrictedLowerPCentralSeries_rec`, `Subgroup.commutator_restrictedLowerPCentralSeries_le`, `Subgroup.pow_prime_mem_restrictedLowerPCentralSeries`, `Subgroup.pow_two_mem_restrictedLowerPCentralSeries`, `Subgroup.isStronglyCentralFiltration_restrictedLowerPCentralSeries`, `Subgroup.commutator_restrictedLowerPCentralSeries_self_le_succ`, `Subgroup.isMulCommutative_quotient_restrictedLowerPCentralSeries`, `Subgroup.quotient_restrictedLowerPCentralSeries_pow_prime_eq_one`, `Subgroup.quotient_restrictedLowerPCentralSeries_pow_two_eq_one`, `Subgroup.isPGroup_quotient_restrictedLowerPCentralSeries`.
- **Simplicial group filtration**: `Subgroup.restrictedLowerPCentralFiltration`, `Subgroup.restrictedLowerPCentralFiltration_obj`, `Subgroup.restrictedLowerPCentralFiltrationIncl`, `Subgroup.restrictedLowerPCentralFiltrationStep`, `Subgroup.restrictedLowerPCentralFiltrationMap`, `Subgroup.restrictedLowerPCentralFiltrationMap_id`, `Subgroup.restrictedLowerPCentralFiltrationMap_comp`, `Subgroup.restrictedLowerPCentralFiltrationMap_comp_incl`, `Subgroup.restrictedLowerPCentralFiltrationStep_comp_incl`, `Subgroup.restrictedLowerPCentralFiltrationFunctor`.
- **Concrete witnesses**: `Multiplicative.restrictedLowerPCentralSeries_two_zmod_four_ne_bot`, `Multiplicative.restrictedLowerPCentralSeries_two_zmod_four_ne_top`, `Multiplicative.restrictedLowerPCentralSeries_four_zmod_four_eq_bot`, `DihedralGroup.restrictedLowerPCentralSeries_two_four_ne_bot`, `DihedralGroup.restrictedLowerPCentralSeries_three_four_eq_bot`, `DihedralGroup.restrictedLowerPCentralSeries_four_four_eq_bot`.

**Literature-linked results**

- *theorem, exact match* — Zassenhaus–Lazard restricted lower p-central series (dimension subgroups mod p) and induced simplicial group filtration. (3 declarations; Lazard 1954; Huppert 1967)
- *theorem, exact match* — Lazard's closed formula Γ_s(G) = ∏_{i p^j ≥ s} γ_i(G)^{p^j}, strong centrality [Γ_r, Γ_s] ≤ Γ_{r+s}, p-power shift Γ_s^p ≤ Γ_{ps}, and elementary abelian step quotients. (5 declarations; Lazard 1954; Huppert 1967)

**Sources**: [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1--3*; [Lazard 1954](https://doi.org/10.24033/asens.1021), *Sur les groupes nilpotents et les anneaux de Lie*


### Relative Three-Subgroups Calculus and Central-Series Commutator Pairings

`PaperLib.GroupTheory.Commutator.ThreeSubgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/ThreeSubgroups.lean) · 35 public theorems · 0 definitions · 630 lines

Given a group $G$ and subgroups $A, B, C, K \le G$, Philip Hall's absolute three-subgroups lemma (`Subgroup.commutator_commutator_eq_bot_of_rotate`) asserts that $[[B, C], A] = \{1\}$ and $[[C, A], B] = \{1\}$ force $[[A, B], C] = \{1\}$. Passing to the subgroup $M = A \vee B \vee C$ and its normal intersection $K \cap M \trianglelefteq M$ lifts this criterion to any target subgroup $K$ normalized by $A$, $B$, and $C$, unlocking exact index laws across the lower central series $\gamma_n(H)$, the derived series $G^{(d)}$, and the upper central series $Z_n(G)$, together with class-two nilpotency of derived centralizers and centralization of perfect subgroups.

**Main declarations**

- `Subgroup.commutator_commutator_le_of_le_normalizer`, `Subgroup.commutator_commutator_right_le_of_le_normalizer`, `Subgroup.commutator_commutator_le_of_rotate`, `Subgroup.commutator_commutator_right_le_of_rotate`, `Subgroup.commutator_commutator_le_normalClosure_sup`, `Subgroup.commutator_commutator_le_sup_of_normal`: relative three-subgroups calculus.
- `Subgroup.commutator_subgroup_lowerCentralSeries_le`, `Subgroup.commutator_lowerCentralSeries_le`, `Subgroup.commutator_top_lowerCentralSeries_le`, `Subgroup.derivedSeries_le_lowerCentralSeries_two_pow_sub_one`, `Subgroup.derivedSeries_eq_bot_of_lowerCentralSeries_eq_bot`, `Subgroup.commutator_lowerCentralSeries_upperCentralSeries_le`, `Subgroup.commutator_lowerCentralSeries_upperCentralSeries_le_of_lt`, `Subgroup.commutator_lowerCentralSeries_upperCentralSeries_eq_bot`, `Subgroup.commutator_lowerCentralSeries_upperCentralSeries_succ_eq_bot`, `Subgroup.upperCentralSeries_succ_le_centralizer_lowerCentralSeries`: lower central, derived, and upper central index laws.
- `Subgroup.commutator_self_commutator_eq_bot_of_commutator_commutator_eq_bot`, `Subgroup.commutator_self_le_centralizer_of_commutator_commutator_eq_bot`, `Subgroup.commutator_self_inf_centralizer_commutator_eq_bot`, `Subgroup.commutator_inf_centralizer_commutator_le`, `Subgroup.lowerCentralSeries_two_inf_centralizer_commutator_eq_bot`, `Subgroup.isNilpotent_inf_centralizer_commutator`, `Subgroup.nilpotencyClass_inf_centralizer_commutator_le`, `Subgroup.lowerCentralSeries_two_centralizer_commutator_eq_bot`, `Subgroup.isNilpotent_centralizer_commutator`, `Subgroup.nilpotencyClass_centralizer_commutator_le`, `Subgroup.commutator_upperCentralSeries_eq_bot_of_isPerfect`, `Subgroup.upperCentralSeries_le_centralizer_of_isPerfect`: centralizer nilpotency and perfect subgroup centralization.
- `Equiv.Perm.centralizer_commutator_fin_three_eq_alternatingGroup`, `Equiv.Perm.card_centralizer_commutator_fin_three`, `Equiv.Perm.centralizer_commutator_fin_three_ne_bot`, `Equiv.Perm.upperCentralSeries_two_fin_three`, `Equiv.Perm.not_centralizer_commutator_le_upperCentralSeries_two_fin_three`, `DihedralGroup.lowerCentralSeries_one_four_ne_bot`, `DihedralGroup.lowerCentralSeries_two_four_eq_bot`, `DihedralGroup.upperCentralSeries_two_four_eq_top`, `DihedralGroup.commutator_lowerCentralSeries_one_upperCentralSeries_two_four`: sharpness and nontriviality witnesses on $\mathfrak{S}_3$ and $D_4$.

**Literature-linked results**

- *theorem, exact match* — Relative three-subgroups lemma, [γ_m(G), γ_n(G)] ≤ γ_{m+n+1}(G), [γ_m(G), Z_n(G)] ≤ Z_{n-m}(G), Grün-type perfect centralization, and class-2 nilpotency of C_G([G, G]). (8 declarations; Hall 1934; Ellis 2001; Robinson 1996)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; Gorenstein 2007, *Finite Groups*; [Hall 1934](https://doi.org/10.1112/plms/s2-36.1.29), *A Contribution to the Theory of Groups of Prime-Power Order*; [Ellis 2001](https://doi.org/10.1090/s0002-9947-01-02812-4), *On the relation between upper central quotients and lower central series of a group*


### Verbal Satisfaction Probabilities, Engel Words, and Pairwise Subgroup-Generation Probabilities

`PaperLib.GroupTheory.Commutator.VerbalProbability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/VerbalProbability/Basic.lean) · 40 public theorems · 5 definitions · 605 lines

Flags: 2 formalization caveats

This module develops finitary word satisfaction probabilities `PaperLib.Group.wordProb G w` for group words `w : FreeGroup α` over finite alphabets `α`, the canonical two-variable left-normed Engel words `PaperLib.FreeGroup.engelWord n : FreeGroup (Fin 2)` and their identity characterization via `Group.IsBoundedEngel n G`, pairwise subgroup-generation probabilities `PaperLib.Group.subgroupGenProb2 ℭ G` for group classes `ℭ : GroupClass`, reductions of both invariants to Mathlib's commuting probability `commProb G`, complement pair-counting formulas via `Set.ncard`, and exact benchmark evaluations on `DihedralGroup 4` and `Equiv.Perm (Fin 3)`, under standard Lean axioms.

**Main definitions**

- `PaperLib.FreeGroup.engelWord`: canonical `2`-variable left-normed Engel word `[x₀, _n x₁]`.
- `PaperLib.Group.wordProb`: finitary word satisfaction probability of `w : FreeGroup α` in `G`.
- `PaperLib.Group.subgroupGenProb2`: pairwise subgroup-generation probability for a group class `ℭ : GroupClass`.

**Main results**

- `PaperLib.FreeGroup.evalWord_const_one`, `PaperLib.FreeGroup.engelWord_def`, `PaperLib.FreeGroup.engelWord_zero`, `PaperLib.FreeGroup.engelWord_succ`, `PaperLib.FreeGroup.engelWord_one_eq_commutatorWord`, `PaperLib.FreeGroup.evalWord_engelWord`, `PaperLib.Group.satisfiesIdentity_engelWord_iff`, `PaperLib.Group.IsBoundedEngel.satisfiesIdentity_engelWord`: canonical `2`-variable Engel words and equivalence between `Group.SatisfiesIdentity` and `Group.IsBoundedEngel`.
- `PaperLib.Group.wordProb_def`, `PaperLib.Group.wordProb_eq_zero_of_infinite`, `PaperLib.Group.wordProb_one`, `PaperLib.Group.wordProb_nonneg`, `PaperLib.Group.inv_card_pow_le_wordProb`, `PaperLib.Group.wordProb_pos`, `PaperLib.Group.wordProb_le_one`, `PaperLib.Group.wordProb_eq_one_iff`, `PaperLib.Group.SatisfiesIdentity.wordProb_eq_one`, `PaperLib.Group.wordProb_prod`, `PaperLib.MulEquiv.wordProb_eq`: positivity, law characterization, product multiplicativity, and isomorphism invariance for word satisfaction probabilities.
- `PaperLib.Group.wordProb_fin_two_eq`, `PaperLib.Group.cast_ncard_evalWord_eq_one`, `PaperLib.Group.cast_ncard_evalWord_ne_one`, `PaperLib.Group.wordProb_commutatorWord`, `PaperLib.Group.wordProb_engelWord_eq`, `PaperLib.Group.wordProb_engelWord_one`, `PaperLib.Group.wordProb_engelWord_eq_one_iff`, `PaperLib.Group.IsBoundedEngel.wordProb_engelWord_eq_one`, `PaperLib.Group.cast_ncard_engelCommutator_ne_one`: two-variable specialization, complement counting, commutator-word reduction to `commProb`, and `n`-Engel word probability formulas.
- `PaperLib.Group.subgroupGenProb2_def`, `PaperLib.Group.subgroupGenProb2_eq_zero_of_infinite`, `PaperLib.Group.subgroupGenProb2_nonneg`, `PaperLib.Group.subgroupGenProb2_le_one`, `PaperLib.IsGroupClass.subgroupGenProb2_pos`, `PaperLib.IsGroupClass.subgroupGenProb2_congr`, `PaperLib.Group.cast_ncard_subgroupGen2`, `PaperLib.Group.cast_ncard_not_subgroupGen2`, `PaperLib.Subgroup.isMulCommutative_closure_pair_iff`, `PaperLib.Group.subgroupGenProb2_isMulCommutative`: pairwise subgroup-generation probabilities for group classes and reduction of the commutative class to `commProb`.
- `PaperLib.DihedralGroup.instIsBoundedEngelTwoFour`, `PaperLib.DihedralGroup.wordProb_engelWord_two_four`, `PaperLib.Equiv.Perm.wordProb_engelWord_two_fin_three`: concrete `2`-Engel probability benchmarks on `DihedralGroup 4` (`1`) and `Equiv.Perm (Fin 3)` (`2 / 3`).

**Sources**: [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*; [Erdős & Turán 1968](https://doi.org/10.1007/bf01894517), *On some problems of a statistical group-theory. IV*; [Guralnick & Wilson 2000](https://doi.org/10.1006/jabr.2000.8357), *Probabilistic Generation of Finite Simple Groups*; [Heineken 1961](https://doi.org/10.1215/ijm/1255631589), *Engelsche Elemente der Länge drei*; [Lescot 1995](https://doi.org/10.1006/jabr.1995.1331), *Isoclinism Classes and Commutativity Degrees of Finite Groups*; [Eberhard 2015](https://doi.org/10.1112/blms/bdv050), *Commuting probabilities of finite groups*; [Delizia, Jezernik, Moravec & Nicotera 2020](https://doi.org/10.1007/s11856-020-1999-7), *Gaps in probabilities of satisfying some commutator-like identities*


### The `95 / 96` Probability Gap for the `2`-Engel Word

`PaperLib.GroupTheory.Commutator.VerbalProbability.TwoEngelGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Commutator/VerbalProbability/TwoEngelGap.lean) · 44 public theorems · 2 definitions · 1,033 lines

Following Delizia, Jezernik, Moravec, and Nicotera (2020), this module proves the unconditional upper bound `PaperLib.Group.wordProb G (PaperLib.FreeGroup.engelWord 2) ≤ 95 / 96` on every finite group `G` that is not `2`-Engel (`¬ Group.IsBoundedEngel 2 G`), under standard Lean axioms, combining:

1. the three-point commutator shift, nine explicit bijections `PaperLib.Group.twoEngelQuadEquiv G` on `G⁴`, and double central-quotient descent via Gustafson's `5 / 8` bound when `γ₃(G) ≠ ⊥`; and
2. triple-commutator centrality, trilinearity, and the `7 / 8` polarization bound when `γ₃(G) = ⊥`.

**Main definitions**

- `PaperLib.Group.twoEngelQuadEquiv`: nine explicit bijections on `G⁴` implementing the quadruple-commutator counting argument for the `2`-Engel word.

**Main results**

- `PaperLib.Group.engelCommutator_two_eq_one_iff_commutatorElement_conj`, `PaperLib.Group.engelCommutator_two_eq_one_iff_commute_conj`, `PaperLib.Group.commutatorElement_conj_eq_of_engelCommutator_two`, `PaperLib.Group.commutatorElement_quadruple_eq_one_of_nine_engelCommutator_two`, `PaperLib.Group.twoEngelQuadEquiv_def` (with coordinatewise `@[simp]` lemmas `PaperLib.Group.twoEngelQuadEquiv_zero_apply` through `PaperLib.Group.twoEngelQuadEquiv_eight_symm_apply`), `PaperLib.Group.ncard_quadruple_commutator_ne_one_le`, `PaperLib.Group.cast_ncard_quadruple_commutator_ne_one_le`.
- `PaperLib.Group.lowerCentralSeries_three_eq_bot_iff_isMulCommutative_quotient_center`, `PaperLib.Group.le_cast_ncard_quadruple_commutator_ne_one_of_lowerCentralSeries_three_ne_bot`, `PaperLib.Group.wordProb_engelWord_two_le_of_lowerCentralSeries_three_ne_bot`, `PaperLib.Group.lowerCentralSeries_three_eq_bot_of_lt_wordProb_engelWord_two`, `PaperLib.Group.isNilpotent_of_lt_wordProb_engelWord_two`, `PaperLib.Group.nilpotencyClass_le_three_of_lt_wordProb_engelWord_two`.
- Class-`3` trilinearity (`γ₃(G) = ⊥`): `PaperLib.Group.commutatorElement_commutatorElement_mem_center_of_lowerCentralSeries_three_eq_bot` along with `PaperLib.Group.commutatorElement_commutatorElement_mul_left`, `PaperLib.Group.commutatorElement_commutatorElement_mul_mid`, `PaperLib.Group.commutatorElement_commutatorElement_mul_right`, `PaperLib.Group.le_cast_ncard_engelCommutator_two_ne_one_of_lowerCentralSeries_three_eq_bot`, `PaperLib.Group.wordProb_engelWord_two_le_seven_eighths_of_lowerCentralSeries_three_eq_bot`.
- `PaperLib.Group.wordProb_engelWord_two_le_of_not_isBoundedEngel`, `PaperLib.Group.wordProb_engelWord_two_le_of_not_satisfiesIdentity`, `PaperLib.Group.tfae_wordProb_engelWord_two_gap`, `PaperLib.Group.ninety_five_ninety_sixths_lt_wordProb_engelWord_two_iff`, `PaperLib.DihedralGroup.lowerCentralSeries_three_eight`, `PaperLib.DihedralGroup.wordProb_engelWord_two_eight`, `PaperLib.Equiv.Perm.lowerCentralSeries_three_fin_three_ne_bot`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Delizia, Jezernik, Moravec & Nicotera 2020](https://doi.org/10.1007/s11856-020-1999-7), *Gaps in probabilities of satisfying some commutator-like identities*; [Gustafson 1973](https://doi.org/10.1080/00029890.1973.11993437), *What is the Probability that Two Group Elements Commute?*; [Heineken 1961](https://doi.org/10.1215/ijm/1255631589), *Engelsche Elemente der Länge drei*


