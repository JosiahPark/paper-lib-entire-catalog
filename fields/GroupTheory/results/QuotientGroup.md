# Quotient Group

Area `PaperLib.GroupTheory.QuotientGroup` of DeepMind's PaperLib: 5 modules, 312 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Butterfly` | 79 | Zassenhaus's Butterfly Lemma and Schreier's Subnormal Refinement Theorem |
| `CentralQuotient` | 52 | Central Quotients, Commutator Pairings, Schur's Theorems, and Capable Groups |
| `PrimeCubeCapability` | 42 | Berkovich--Zhmud Formula and Capability of Groups of Order $p^3$ |
| `Saturation` | 72 | Power-Saturated Subgroups, Group Isolators, and Universal Torsion-Free Quotients |
| `Subdirect` | 67 | Subdirect Decompositions, Remak's Theorem, Goursat's Bijection, and Monolithic Quotients |

### Zassenhaus's Butterfly Lemma and Schreier's Subnormal Refinement Theorem

`PaperLib.GroupTheory.QuotientGroup.Butterfly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/QuotientGroup/Butterfly.lean) · 79 public theorems · 15 definitions · 966 lines

In an arbitrary group `G`, subgroup normality is not transitive and `Subgroup G` need not be modular. Nevertheless, relative normality (`Subgroup.IsNormalStep`) interacts cleanly with intersections and normalized joins: given `A' ⊴ A` and `B' ⊴ B`, the induced wings `A' ⊔ (A ⊓ B') ⊴ A' ⊔ (A ⊓ B)` and `B' ⊔ (A' ⊓ B) ⊴ B' ⊔ (A ⊓ B)` have canonically isomorphic factor groups via `(A ⊓ B) ⧸ ((A' ⊓ B) ⊔ (A ⊓ B'))`, yielding Schreier's refinement theorem.

**Main declarations**

- `Subgroup.IsNormalStep`, `Subgroup.SubnormalSeries`: relative normal steps and subnormal series from `⊥` to `⊤` with `Factor`, `IsRefinement`, and `Equivalent`.
- `Subgroup.coe_sup_of_isNormalStep_left`, `Subgroup.isNormalStep_sup_inf_right`, `Subgroup.isNormalStep_sup_inf_left`, `Subgroup.isNormalStep_butterfly_spine`, `Subgroup.butterfly_inf_sup_eq`: butterfly pointwise joins, relative normality, and spine meet.
- `QuotientGroup.butterflySpineLeftMulEquiv`, `QuotientGroup.zassenhausButterflyMulEquiv`: Zassenhaus spine and symmetric butterfly group isomorphisms.
- `Subgroup.SubnormalSeries.exists_common_refinement`: **Schreier's refinement theorem**.
- `Subgroup.dihedralFourSubnormalSeries`, `Subgroup.not_normal_dihedralFourReflSubgroup`, `QuotientGroup.natCard_zassenhausButterfly_dihedralFour_left`: `DihedralGroup 4` witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.QuotientGroup.Butterfly` covering relative normality, subnormal series, Zassenhaus's butterfly lemma isomorphisms, and Schreier's common-refinement theorem. (81 declarations; Zassenhaus 1934; Schreier 1928; Lang 2002; Robinson 1996)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Zassenhaus 1934](https://doi.org/10.1007/bf02940667), *Zum Satz von Jordan-Hölder-Schreier*; [Schreier 1928](https://doi.org/10.1007/bf02940619), *Über den Jordan-Hölderschen Satz*


### Central Quotients, Commutator Pairings, Schur's Theorems, and Capable Groups

`PaperLib.GroupTheory.QuotientGroup.CentralQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/QuotientGroup/CentralQuotient.lean) · 52 public theorems · 5 definitions · 827 lines

This module studies how the central quotient `G ⧸ Subgroup.center G` controls simple commutators, the derived subgroup `_root_.commutator G`, nilpotent generation, and the inverse problem of realizing a group as a central quotient `E ⧸ Subgroup.center E`:

1. **Central quotient commutator pairing and class-two bilinearity**: Well-defined descent `QuotientGroup.centralCommutator` of `(x, y) ↦ ⁅x, y⁆` across any central subgroup `Z ≤ Subgroup.center G`, central supplement reduction `_root_.commutator G = ⁅H, H⁆ ≤ H` when `H ⊔ Z = ⊤`, and bimultiplicativity, bundled homomorphism `QuotientGroup.centralCommutatorHom`, power identities, and exponent divisibility when `_root_.commutator G ≤ Subgroup.center G`.
2. **Schur's central-quotient transfer and finiteness theorem**: Annihilation of `_root_.commutator G` by `(Subgroup.center G).index` via transfer, sharp simple commutator bound `Nat.card (commutatorSet G) ≤ 1 + ((Subgroup.center G).index - 1) ^ 2`, finiteness of `_root_.commutator G` when `G ⧸ Subgroup.center G` is finite, unconditional divisibility `Nat.card ↥(_root_.commutator G) ∣ m ^ (m ^ 3 + 1)`, and prime-divisor reflection.
3. **Hall's nilpotent supplement criterion and Baer's capability obstructions**: Hall's theorem `H ⊔ _root_.commutator G = ⊤ → H = ⊤` for nilpotent `G`, the capability class `Group.IsCapable`, triviality of nilpotent capable groups with cyclic abelianization (hence non-capability of nontrivial cyclic groups), capability of the Klein four-group via `DihedralGroup 4 ⧸ Subgroup.center (DihedralGroup 4)`, and `Equiv.Perm (Fin 3)` as a sharpness witness showing nilpotency cannot be omitted.

**Main declarations**

- `QuotientGroup.centralCommutator`, `QuotientGroup.range_centralCommutator`
- `Subgroup.commutator_eq_of_sup_le_center`, `Subgroup.commutator_le_of_sup_le_center`
- `QuotientGroup.centralCommutatorHom`, `QuotientGroup.ker_centralCommutatorHom`, `Subgroup.exponent_commutator_dvd_exponent_quotient_center`
- `Subgroup.pow_index_center_eq_one_of_mem_commutator`, `Subgroup.exponent_commutator_dvd_index_center`, `Subgroup.card_commutatorSet_le_one_add_index_center_sub_one_sq`, `Subgroup.card_commutator_dvd_index_center_pow_cube_add_one`, `Subgroup.dvd_index_center_of_prime_dvd_card_commutator`
- `Subgroup.eq_top_of_sup_commutator_eq_top`, `Subgroup.sup_commutator_eq_top_iff`
- `Group.IsCapable`, `Group.isCapable_congr`, `Group.subsingleton_of_isNilpotent_of_isCapable_of_isCyclic_quotient_commutator`, `Group.not_isCapable_of_isCyclic`
- `DihedralGroup.quotientCenterFourMulEquiv`, `Group.instIsCapableMultiplicativeZModTwoProd`, `Group.not_isCapable_multiplicative_zmod_two`, `Group.perm_fin_three_capable_nonNilpotent_witness`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.QuotientGroup.CentralQuotient` covering central-quotient commutator pairings, class-two bilinearity, Schur's central-quotient transfer and finiteness theorem, Hall's nilpotent supplement criterion, and Baer's capability theory. (59 declarations; Schur 1904; Baer 1938; Baer 1938; Hall 1958)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; Gorenstein 2007, *Finite Groups*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*; [Schur 1904](https://doi.org/10.1515/crll.1904.127.20), *Über die Darstellung der endlichen Gruppen durch gebrochen lineare Substitutionen*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501973-3), *Groups with preassigned central and central quotient group*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501972-1), *Groups with abelian central quotient group*; [Hall 1958](https://doi.org/10.1215/ijm/1255448649), *Some sufficient conditions for a group to be nilpotent*


### Berkovich--Zhmud Formula and Capability of Groups of Order $p^3$

`PaperLib.GroupTheory.QuotientGroup.PrimeCubeCapability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/QuotientGroup/PrimeCubeCapability.lean) · 42 public theorems · 14 definitions · 1,302 lines

Flags: 1 formalization caveat

This module develops cross-universe capability transfer, the Berkovich--Zhmud prime-index abelian normal subgroup cardinality identity, Beyl--Felgner--Schmid's capability classification for non-abelian groups of order $p^3$, and an explicit order-$p^6$ two-step nilpotent central-quotient witness classifying capability for abelian groups of order $p^3$:

1. **Cross-universe capability transfer (`FreeGroup` quotient descent)**: `Group.IsCapable.of_mulEquiv_univ` and `Group.isCapable_congr_univ` transport `Group.IsCapable` across any group isomorphism `e : G ≃* H` between arbitrary universes `Type u` and `Type v`.
2. **Berkovich--Zhmud prime-index abelian normal subgroup formula**: `Subgroup.natCard_eq_index_mul_commutator_mul_center` proves that if $G$ is a finite noncommutative group with an abelian normal subgroup $A \trianglelefteq G$ of prime index $p$, then $|G| = [G : A] \cdot |[G, G]| \cdot |Z(G)|$.
3. **Capability of non-abelian groups of order $p^3$**:
- `QuaternionGroup.not_isCapable_two`: $Q_8$ is not capable.
- `ModularMaximalCyclicGroup.not_isCapable_zero`: $\mathrm{Mod}_{p, 0} = C_{p^2} \rtimes C_p$ is not capable for any odd prime $p$.
- `Group.heisenbergCentralExtensionAct`, `Group.HeisenbergCentralExtension`, and `TauCeti.HeisenbergGroup.isCapable_zmod`: explicit order-$p^4$ semidirect product $(\mathbb{Z}/p\mathbb{Z})^3 \rtimes \mathbb{Z}/p\mathbb{Z}$ realizing the Heisenberg group $\mathbb{H}_{p^3}$ as $E / Z(E)$ for every odd prime $p$.
- `Group.isCapable_iff_exponent_eq_prime_of_not_isMulCommutative_of_natCard_eq_prime_cube`: a non-abelian group $G$ of order $p^3$ ($p$ prime) is capable if and only if $G \cong D_8$ ($p = 2$) or $G$ has exponent $p$ ($G \cong \mathbb{H}_{p^3}$ for odd $p$).
4. **Order-$p^6$ two-step nilpotent witness and abelian order-$p^3$ capability classification**:
- `Group.TwoStepNilpotentCube`: explicit nilpotency-class-$2$ group of order $p^6$ whose center has order $p^3$ and whose central quotient is $(\mathbb{Z}/p\mathbb{Z})^3$, proving `Group.isCapable_pi_zmod_three`.
- `Group.isCapable_iff_mulEquiv_pi_zmod_three_of_isMulCommutative_of_natCard_eq_prime_cube`: an abelian group $G$ of order $p^3$ ($p$ prime) is capable if and only if $G \cong (\mathbb{Z}/p\mathbb{Z})^3$.
- Complete witness families at $p = 2$ and $p = 3$.

**Main declarations**

- `Group.IsCapable.of_mulEquiv_univ`, `Group.isCapable_congr_univ`
- `Subgroup.natCard_eq_index_mul_commutator_mul_center`
- `QuaternionGroup.not_isCapable_two`, `ModularMaximalCyclicGroup.not_isCapable_zero`
- `Group.heisenbergCentralExtensionAct`, `Group.HeisenbergCentralExtension`, `Group.quotientCenterHeisenbergCentralExtensionMulEquiv`, `TauCeti.HeisenbergGroup.isCapable_zmod`
- `Group.isCapable_iff_exponent_eq_prime_of_not_isMulCommutative_of_natCard_eq_prime_cube`
- `Group.TwoStepNilpotentCube`, `Group.natCard_twoStepNilpotentCube`, `Group.center_twoStepNilpotentCube`, `Group.natCard_center_twoStepNilpotentCube`, `Group.quotientCenterTwoStepNilpotentCubeMulEquiv`, `Group.isCapable_pi_zmod_three`, `Group.isCapable_iff_mulEquiv_pi_zmod_three_of_isMulCommutative_of_natCard_eq_prime_cube`, `Group.isCapable_iff_of_natCard_eq_prime_cube`
- Concrete witnesses at $p = 2$ and $p = 3$

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.QuotientGroup.PrimeCubeCapability` covering cross-universe capability transfer, the Berkovich–Zhmud' prime-index abelian normal subgroup cardinality formula, and the Beyl–Felgner–Schmid and Baer capability classifications for groups of order p^3. (43 declarations; Beyl, Felgner & Schmid 1979; Baer 1938; Berkovich & Zhmud' 1997; Berkovich & Janko 2008)

**Sources**: [Berkovich & Zhmud' 1997](https://doi.org/10.1090/mmono/172), *Characters of Finite Groups, Part 1*; [Berkovich & Zhmud' 1998](https://doi.org/10.1090/mmono/181), *Characters of Finite Groups, Part 2*; [Berkovich & Janko 2008](https://doi.org/10.1515/9783110208221), *Groups of Prime Power Order, Volume 1*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Beyl, Felgner & Schmid 1979](https://doi.org/10.1016/0021-8693(79)90311-9), *On groups occurring as center factor groups*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501973-3), *Groups with preassigned central and central quotient group*


### Power-Saturated Subgroups, Group Isolators, and Universal Torsion-Free Quotients

`PaperLib.GroupTheory.QuotientGroup.Saturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/QuotientGroup/Saturation.lean) · 72 public theorems · 5 definitions · 778 lines

This module develops root extraction, torsion-freeness criteria, element-order preservation, subgroup isolators, normal isolators, and universal torsion-free quotients for arbitrary (not necessarily commutative) groups:

1. **Torsion-freeness, power-saturated normal subgroups, and quotient element orders**: Equivalent characterizations of `IsMulTorsionFree G` without commutativity, the exact quotient criterion `IsMulTorsionFree (G ⧸ N) ↔ N.toSubmonoid.PowSaturated`, closure and functoriality of `Submonoid.PowSaturated`, and element-order divisibility and coprime preservation across normal quotients.
2. **Subgroup isolators, normal isolators, commutative radicals, and dihedral witnesses**: The isolator closure operator `Subgroup.isolatorClosureOperator`, normal isolator `Subgroup.normalIsolator`, universal torsion-free quotient `G ⧸ H.normalIsolator` with universal descent `QuotientGroup.liftNormalIsolator`, the radical formula on abelian groups, and explicit witnesses on `DihedralGroup 0` and `Multiplicative ℤ`.

**Main declarations**

- `Group.isMulTorsionFree_iff_pow_eq_one`, `Group.isMulTorsionFree_iff_forall_isOfFinOrder`, `Group.tfae_isMulTorsionFree`
- `QuotientGroup.isMulTorsionFree_iff_powSaturated`, `QuotientGroup.powSaturated_comap_mk'_iff`
- `Subgroup.powSaturated_top`, `Subgroup.powSaturated_bot_iff_isMulTorsionFree`, `Submonoid.PowSaturated.inf`, `Subgroup.powSaturated_sInf`, `Subgroup.powSaturated_iInf`, `Submonoid.PowSaturated.comap`, `MonoidHom.powSaturated_ker`, `Submonoid.PowSaturated.map_mulEquiv`
- `QuotientGroup.orderOf_mk_eq_zero_of_finite`, `QuotientGroup.orderOf_mk_eq_of_coprime`
- `Subgroup.isolator`, `Subgroup.isolatorClosureOperator`, `Subgroup.normalIsolator`
- `QuotientGroup.instIsMulTorsionFreeQuotientNormalIsolator`, `QuotientGroup.liftNormalIsolator`, `QuotientGroup.liftNormalIsolatorEquiv`, `QuotientGroup.existsUnique_monoidHom_comp_mk'_normalIsolator`
- `Subgroup.isolator_eq_normalIsolator_of_commGroup`, `Subgroup.mem_isolator_commGroup_iff`, `Subgroup.isolator_bot_eq_torsion`
- `DihedralGroup.isolator_bot_zero`, `DihedralGroup.normalIsolator_bot_zero`

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.QuotientGroup.Saturation` covering non-abelian torsion-freeness criteria, power-saturated subgroups, subgroup and normal isolator closure operators, universal torsion-free quotients, and abelian radical formulas. (77 declarations; Kurosch 1955; Robinson 1996; Baumslag 2007)

**Sources**: [Kurosch 1955](https://openalex.org/W1514684815), *The Theory of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Baumslag 2007](https://doi.org/10.1090/cbms/002), *Lecture Notes on Nilpotent Groups*


### Subdirect Decompositions, Remak's Theorem, Goursat's Bijection, and Monolithic Quotients

`PaperLib.GroupTheory.QuotientGroup.Subdirect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/QuotientGroup/Subdirect.lean) · 67 public theorems · 15 definitions · 858 lines

Subdirect decompositions and quotient-intersection theory for arbitrary (possibly non-abelian) groups: (1) `QuotientGroup.piMk'`, `QuotientGroup.piLiftMk`, binary and finite indexed Remak–Chinese remainder theorems (`QuotientGroup.surjective_prodMk'_iff_sup_eq_top`, `QuotientGroup.surjective_piMk'_iff_forall_sup_iInf_eq_top`), and the Klein four-group counterexample; (2) Goursat's canonical isomorphism `Subgroup.goursatMulEquiv`, fibered-product inverse `QuotientGroup.goursatSubgroup`, normality criterion `normal_goursatSubgroup_iff`, and quotient isomorphism `QuotientGroup.quotientGoursatSubgroupMulEquiv`; (3) `MonoidHom.IsSubdirectEmbedding`, `Group.monolith`, `Group.IsMonolithic`, Zorn separation (`Group.exists_maximal_normal_notMem`), Birkhoff's subdirect representation (`Group.isSubdirectEmbedding_birkhoffSubdirectHom`), and concrete witnesses.

**Main declarations**

- `QuotientGroup.piMk'`, `QuotientGroup.piLiftMk`, `QuotientGroup.quotientiInfMulEquivRangePiMk`, `QuotientGroup.surjective_prodMk'_iff_sup_eq_top`, `QuotientGroup.quotientInfMulEquivProdOfSupEqTop`, `QuotientGroup.surjective_piMk'_iff_forall_sup_iInf_eq_top`, `QuotientGroup.quotientiInfMulEquivPiOfForallSupInfEqTop`, `QuotientGroup.not_surjective_piMk'_kleinFourSubgroups`.
- `Subgroup.goursatMulEquiv`, `Subgroup.mem_iff_goursatMulEquiv_mk_eq`, `Subgroup.eq_goursatMulEquiv_of_forall_mem`, `QuotientGroup.goursatSubgroup`, `QuotientGroup.normal_goursatSubgroup_iff`, `QuotientGroup.quotientGoursatSubgroupMulEquiv`.
- `MonoidHom.IsSubdirectEmbedding`, `Group.monolith`, `Group.IsMonolithic`, `QuotientGroup.isMonolithic_iff`, `Group.exists_maximal_normal_notMem`, `Group.MonolithicQuotientIndex`, `Group.birkhoffSubdirectHom`, `Group.isSubdirectEmbedding_birkhoffSubdirectHom`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.GroupTheory.QuotientGroup.Subdirect` covering subdirect decompositions of groups, Remak's Chinese remainder theorem, Goursat's lemma bijection for binary subdirect products, monolithic quotients, and Birkhoff's subdirect representation theorem. (73 declarations; Goursat 1889; Remak 1930; Birkhoff 1944; Robinson 1996)

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic algebra. Groups, rings and fields*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Goursat 1889](https://doi.org/10.24033/asens.317), *Sur les substitutions orthogonales et les divisions régulières de l'espace*; [Remak 1930](https://doi.org/10.1515/crll.1930.162.1), *Über minimale invariante Untergruppen in der Theorie der endlichen Gruppen*; [Birkhoff 1944](https://doi.org/10.1090/s0002-9904-1944-08235-9), *Subdirect unions in universal algebra*


