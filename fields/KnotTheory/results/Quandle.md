# Quandle

Area `PaperLib.KnotTheory.Quandle` of DeepMind's PaperLib: 3 modules, 135 public theorems, 95 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FoxColoringCocycle/QuandleCocycleColoring` | 20 | Reidemeister III Quandle Coloring Invariance, Knot Separation, and CJKLS Cocycle Invariants |
| `FoxColoringCocycle/QuandleColoringMoves` | 52 | Racks, Quandles, Colorings, and Reidemeister I--II Boltzmann Invariance |
| `LatinMedialInnDisplace/LatinMedialQuandle` | 63 | Displacement Groups, Toyoda--Bruck Equivalence, and Odd Order of Involutory Latin Quandles |

### Reidemeister III Quandle Coloring Invariance, Knot Separation, and CJKLS Cocycle Invariants

`PaperLib.KnotTheory.Quandle.FoxColoringCocycle.QuandleCocycleColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Quandle/FoxColoringCocycle/QuandleCocycleColoring.lean) · 20 public theorems · 25 definitions · 1,203 lines

Reidemeister III coloring equivalence, full Reidemeister I--III invariance of quandle coloring counts (`quandleColoringCount_reidemeisterInv`), Fox/dihedral separation of the trefoil and figure-eight knots, Reidemeister III Boltzmann weight invariance, the full CJKLS 2-cocycle partition-function invariance theorem (`quandleTwoCocycle_boltzmannInv`), and Solomon link separation via `Quandle.dihedralFourCocycle`.

**Public declarations** (extracted from source; the module docstring lists none)

`quandleColoringReidemeisterThreeEquiv`, `quandleColoringReidemeisterThreeEquiv_halfEdge_of_notMem`, `quandleColoringCount_reidemeisterInv`, `quandleColoringUnlinkEquiv`, `card_quandleColoring_unlink`, `card_quandleColoring_unknot`, `trefoilFoxEquiv`, `card_quandleColoring_trefoil_dihedral_three`, `card_quandleColoring_trefoil_dihedral_five`, `figureEightPDCode`, `figureEightFoxEquiv`, `card_quandleColoring_figureEight_dihedral_five`, `card_quandleColoring_figureEight_dihedral_three`, `not_reidemeisterEquiv_trefoil_unknot`, `not_reidemeisterEquiv_figureEight_unknot`, `not_reidemeisterEquiv_trefoil_figureEight`, `boltzmannWeight_reidemeisterThree`, `quandleTwoCocycle_boltzmannInv`, `solomonLinkPDCode`, `solomonLinkPDCode_def`, `solomonFoxEquiv`, `card_quandleColoring_solomon_dihedralFour`, `card_quandleColoring_twoUnlink_dihedralFour`, `solomonWitnessColoring`, `boltzmannWeight_solomonWitnessColoring`, `coeff_quandleCocyclePartition_solomon_one_ne_zero`, `coeff_quandleCocyclePartition_unlink_one_eq_zero`, `not_reidemeisterEquiv_solomon_unlink`

**Literature-linked results**

- *theorem, exact match* — Reidemeister III bijection and full Reidemeister I–III invariance of finite quandle coloring counts |Col(D, Q)|. (4 declarations; Joyce 1982; Matveev 1984)
- *theorem, close match* — Fox/dihedral coloring counts separating the trefoil (3_1), figure-eight knot (4_1), and unknot. (5 declarations; Crowell & Fox 1977; Lickorish 1997)
- *theorem, exact match* — Carter–Jelsovsky–Kamada–Langford–Saito (CJKLS) 2-cocycle Boltzmann state-sum invariance theorem and separation of Solomon's (2, 4)-torus link from the 2-unlink. (3 declarations; Carter, Jelsovsky, Kamada et al. 2003)

**Sources**: [Joyce 1982](https://doi.org/10.1016/0022-4049(82)90077-9), *A classifying invariant of knots, the knot quandle*; [Matveev 1984](https://doi.org/10.1070/sm1984v047n01abeh002630), *Distributive groupoids in knot theory*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Lickorish 1997](https://doi.org/10.1007/978-1-4612-0691-0), *An Introduction to Knot Theory*; [Carter, Jelsovsky, Kamada et al. 2003](https://doi.org/10.1090/s0002-9947-03-03046-0), *Quandle cohomology and state-sum invariants of knotted curves and surfaces*


### Racks, Quandles, Colorings, and Reidemeister I--II Boltzmann Invariance

`PaperLib.KnotTheory.Quandle.FoxColoringCocycle.QuandleColoringMoves` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Quandle/FoxColoringCocycle/QuandleColoringMoves.lean) · 52 public theorems · 40 definitions · 1,393 lines

Canonical rack and quandle instances (conjugation with `conjugation_act_eq` and `conjugation_invAct_eq`, Takasaki dihedral, affine Alexander), `QuandleColoring` / `EdgeQuandleColoring` / `FoxColoring` equivalences, Alexander module correspondence, Reidemeister I--II coloring bijections, CJKLS Boltzmann weights, coboundary invariance, and Reidemeister I--II Boltzmann weight preservation under the standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`RackStruct`, `QuandleStruct`, `rightAct`, `rightAct_def`, `rightAct_apply`, `rightAct_fix`, `conjugationQuandle`, `conjugation_act_eq`, `conjugation_invAct_eq`, `conjugation_rightAct_eq`, `dihedralTakasakiQuandle`, `dihedral_act_eq`, `dihedral_invAct_eq`, `dihedral_rightAct_eq`, `alexanderModuleQuandle`, `alexander_act_eq`, `alexander_invAct_eq`, `alexander_rightAct_eq`, `laurentTUnit`, `laurentTUnit_val`, `laurentTUnit_inv_val`, `underIncomingSlot`, `isOver_underIncomingSlot`, `orientation_underIncomingSlot`, `underIncomingSlot_eq_iff`, `DiagramEdge`, `diagramEdge`, `crossingSlotAct`, `crossingSlotAct_def`, `crossingSlotAct_of_isOver`, `crossingSlotAct_underIncomingSlot`, `crossingSlotAct_add_two_cancel`, `crossingSlotAct_all_of_underIncoming`, `QuandleColoring`, `overColor`, `overColor_def`, `underInColor`, `underInColor_def`, `underOutColor`, `underOutColor_def` …

**Literature-linked results**

- *theorem, exact match* — Reidemeister I–II invariance and coboundary invariance of the CJKLS Boltzmann weight and cocycle partition function. (4 declarations; Carter, Jelsovsky, Kamada et al. 2003)

**Sources**: [Joyce 1982](https://doi.org/10.1016/0022-4049(82)90077-9), *A classifying invariant of knots, the knot quandle*; [Fenn & Rourke 1992](https://doi.org/10.1142/s0218216592000203), *Racks and links in codimension two*; [Takasaki 1943](https://openalex.org/W2510841239), *Abstraction of symmetric transformations*; [Crowell & Fox 1977](https://doi.org/10.1007/978-1-4612-9935-6), *Introduction to Knot Theory*; [Carter, Jelsovsky, Kamada et al. 2003](https://doi.org/10.1090/s0002-9947-03-03046-0), *Quandle cohomology and state-sum invariants of knotted curves and surfaces*


### Displacement Groups, Toyoda--Bruck Equivalence, and Odd Order of Involutory Latin Quandles

`PaperLib.KnotTheory.Quandle.LatinMedialInnDisplace.LatinMedialQuandle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Quandle/LatinMedialInnDisplace/LatinMedialQuandle.lean) · 63 public theorems · 30 definitions · 1,350 lines

This module develops three structural results for Latin and medial quandles using standard Lean axioms:

1. **Displacement groups and Joyce cosets**: For any rack `R`, `Dis(R) ≤ R ≃◃ R` generated by `L_x L_y⁻¹` is normal in `Aut(R)` and `Inn(R)`, with abelian cyclic quotient `Inn(R) ⧸ Dis(R)` generated by `[L_{x₀}]`, while `envelDisplacementSubgroup R = ker(ε)` (induced by `Rack.toEnvelGroup.map`) satisfies `EnvelGroup R ⧸ ker ≃* Multiplicative ℤ` for nonempty `R` and surjects onto `Dis(R)` via `Rack.toEnvelGroup.map (Rack.innerAutHom R)`. On any connected quandle `Q`, `Dis(Q)` acts transitively and yields Joyce's homogeneous coset representation `Q ≃◃ JoyceCoset Fix_{Dis(Q)}(x₀) _`.
2. **Toyoda--Bruck equivalence**: Given a medial Latin quandle `(Q, e)`, `MedialAffineCarrier Q e` is an `AddCommGroup` under `a ⊕ b = R_e⁻¹(a) ◃ L_e⁻¹(b)` and a module over the commutative localization ring `AffineQuandleRing = ℤ[t, t⁻¹, (1 - t)⁻¹]`, yielding explicit quandle isomorphisms `Q ≃◃ AddAlexander (MedialAffineCarrier Q e) (toyodaLeftAut hL e)` and `Q ≃◃ Alexander AffineQuandleRing (MedialAffineCarrier Q e) affineRingUnitT`, plus the converse for `R`-modules with `IsUnit (1 - t)`.
3. **Glauberman--Stein odd order and no 2-element subquandle**: Any Latin quandle admits no 2-element subquandle (`Nat.card U ≠ 2`, `Fintype.card U ≠ 2`), and any finite nonempty involutory Latin quandle has odd order (`Odd (Fintype.card Q)`). Using `Quandle.isInvolutory_dihedral`, we deduce `isLatin_dihedral_iff` (`IsLatin (Dihedral n) ↔ Odd n`) for `n > 0` and verify witnesses `Dihedral 3` (`Dis(D₃) ≃* Multiplicative (ZMod 3)`, `Inn(D₃) ≃* Equiv.Perm (Fin 3)`), `Dihedral 5`, and the 4-element medial Latin non-involutory quandle on `ZMod 2 × ZMod 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`displacementSubgroup`, `displacementSubgroup_def`, `mem_displacementSubgroup_of_mul_inv`, `displacementSubgroup_le_innerAutSubgroup`, `conj_innerAut_mul_inv`, `inv_mul_mem_displacementSubgroup`, `displacementInInn`, `displacementInInn_def`, `mem_displacementInInn_iff`, `envelDisplacementSubgroup`, `envelDisplacementSubgroup_def`, `mem_envelDisplacementSubgroup_iff`, `envelQuotientDisplacementEquiv`, `zpowQuotientDisHom`, `zpowQuotientDisHom_apply`, `surjective_zpowQuotientDisHom`, `innQuotientDis_comm`, `isCyclic_innQuotientDis`, `map_envelDisplacementSubgroup_eq_displacementSubgroup`, `quandleDisplacementGroup_normalIn_innGroup`, `innerAut_zpow_self`, `mem_innerAutSubgroup_iff_exists_dis_mul_zpow`, `displacementSubgroup_isPretransitive_of_isConnected`, `disConjAut`, `coe_disConjAut_apply`, `coe_disConjAut_symm_apply`, `disJoyceCosetEquiv`, `disJoyceCosetEquiv_mk`, `disJoyceCosetEquiv_symm_smul`, `disJoyceCosetEquivOfLatin`, `rightActEquiv`, `rightActEquiv_apply`, `act_rightActEquiv_symm`, `rightActEquiv_symm_act`, `rightActAut`, `rightActAut_apply`, `rightActAut_symm_apply`, `left_right_comm`, `MedialAffineCarrier`, `val_ofVal` …

**Literature-linked results**

- *theorem, exact match* — Normality of Dis(Q) in Inn(Q), cyclicity of Inn(Q)/Dis(Q), transitivity of Dis(Q) on connected quandles, and Joyce's homogeneous coset representation. (5 declarations; Hulpke, Stanovský & Vojtěchovský 2016; Joyce 1982)
- *theorem, exact match* — Toyoda–Bruck equivalence identifying medial Latin quandles with affine Alexander modules over ℤ[t, t⁻¹, (1 - t)⁻¹]. (4 declarations; Toyoda 1941; Bruck 1944; Jedlička, Pilitowska, Stanovský & Zamojska-Dzienio 2015)
- *theorem, close match* — Absence of 2-element subquandles in Latin quandles and odd order of finite nonempty involutory Latin quandles. (3 declarations; Stein 1957; Glauberman 1964; Stanovský 2015)

**Sources**: [Hulpke, Stanovský & Vojtěchovský 2016](https://doi.org/10.1016/j.jpaa.2015.07.014), *Connected quandles and transitive groups*; [Stanovský 2015](https://doi.org/10.48550/arxiv.1505.06609), *A guide to self-distributive quasigroups, or latin quandles*; [Joyce 1982](https://doi.org/10.1016/0022-4049(82)90077-9), *A classifying invariant of knots, the knot quandle*; [Toyoda 1941](https://doi.org/10.3792/pia/1195578751), *On axioms of linear functions*; [Bruck 1944](https://doi.org/10.1090/s0002-9947-1944-0009963-x), *Some results in the theory of quasigroups*; [Jedlička, Pilitowska, Stanovský & Zamojska-Dzienio 2015](https://doi.org/10.1016/j.jalgebra.2015.04.046), *The structure of medial quandles*; [Stein 1957](https://doi.org/10.1090/s0002-9947-1957-0094404-6), *On the foundations of quasigroups*; [Glauberman 1964](https://doi.org/10.1016/0021-8693(64)90017-1), *On loops of odd order*


