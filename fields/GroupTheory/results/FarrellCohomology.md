# Farrell Cohomology

Area `PaperLib.GroupTheory.FarrellCohomology` of DeepMind's PaperLib: 11 modules, 224 public theorems, 153 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlternatingFourHomology` | 9 | Alternating Group `A₄` Homology and Induced Maps |
| `ConditionBPrime` | 11 | Condition B', the Implication Lemma, and Sharpness Witnesses |
| `DihedralHomology` | 24 | Dihedral Group Homology and Coprime-Index Normal Invariants |
| `ExtensionHomology` | 35 | Extension Homology, Cohomology, and Tate Cohomology Isomorphisms |
| `FarrellTate` | 45 | Equivariant Farrell–Tate Cohomology and Torsion Subcomplex Reduction |
| `GruenSwan` | 12 | Mackey's Formula and Mod-$p$ Swan's Theorem for $p$-Normal Groups |
| `KleinFourAction` | 7 | Mod-2 Projective Resolution and `C₃`-Action on the Homology of the Klein Four-Group |
| `KleinFourHomology` | 8 | Explicit Group Homology and Induced Maps for the Klein Four-Group |
| `PNormal` | 48 | Zassenhaus $p$-Normal Groups |
| `SmallGroupHomology` | 20 | Explicit Group Homology and Induced Maps for Small Finite Groups |
| `TatePrimaryBridge` | 5 | Bridge from Mod-$p$ Cohomology Isomorphisms to $p$-Primary Tate Cohomology |

### Alternating Group `A₄` Homology and Induced Maps

`PaperLib.GroupTheory.FarrellCohomology.AlternatingFourHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/AlternatingFourHomology.lean) · 9 public theorems · 11 definitions · 1,176 lines

Normal Klein four-subgroup `altFourV4 ◁ A₄`, polynomial / binomial-matrix kernel computation for the order-3 action `v4SigmaMatrix - 1` on `H_q(V₄; 𝔽₂)`, explicit mod-2 Betti numbers of `A₄` matching Grunewald's Poincaré series `(1 + t³)/((1 - t²)(1 - t³))`, and the Schwermer–Vogtmann lemma on induced maps for `C₃ ↪ A₄` and `C₂ ↪ A₄`.

**Main declarations**

- Normal Klein four-subgroup of `A₄`: `groupHomology.altFourV4`, `groupHomology.altFourV4MulEquiv`, `groupHomology.altFourV4_index`.
- Induced maps on homology for order-3 and order-2 subgroups of `A₄` (Schwermer–Vogtmann): `groupHomology.map_injective_of_card_three_alternatingFour`, `groupHomology.map_one_eq_zero_of_card_two_alternatingFour`, `groupHomology.map_injective_int_of_card_two_alternatingFour`, `groupHomology.map_injective_zmodTwo_of_card_two_alternatingFour`.
- Explicit `𝔽₂`-homology dimensions of `A₄`: `groupHomology.finrank_alternatingGroup_fin_four_zmodTwo`, `groupHomology.nontrivial_alternatingGroup_fin_four_zmodTwo`.

**Sources**: [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Schwermer & Vogtmann 1983](https://doi.org/10.1007/bf02564653), *The integral homology of SL 2 and PSL 2 of euclidean imaginary quadratic integers*; [Berkove 2000](https://doi.org/10.1090/s0002-9947-00-02505-8), *The Mod-2 cohomology of the Bianchi groups*


### Condition B', the Implication Lemma, and Sharpness Witnesses

`PaperLib.GroupTheory.FarrellCohomology.ConditionBPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/ConditionBPrime.lean) · 11 public theorems · 2 definitions · 891 lines

This module formalizes:

1. Condition B' in both finite coprime-kernel form (`Group.SatisfiesConditionBPrimeCoprime`) and diagram-compatible general form (`Group.SatisfiesConditionBPrime`).
2. The implication Lemma (`Condition B' => Condition B`): subgroups satisfying Condition B' induce isomorphisms on mod-$p$ group homology in all degrees (and, in the finite coprime-kernel case, bijections on $p$-primary Tate cohomology for every trivial $G$-module in all integer degrees).
3. `[Nontrivial]` positive, negative, and sharpness witnesses:
- $S_3 \le S_4$ at $p = 3$ (positive Swan / Condition B' witness),
- $D_4 \le S_4$ at $p = 2$ (necessity of $p$-normality in Swan's theorem),
- $3\mathbb{Z} \le \mathbb{Z}$ at $p = 3$ (necessity of diagram compatibility / finite index in Condition B').

**Main declarations**

- `Group.SatisfiesConditionBPrimeCoprime`, `Group.satisfiesConditionBPrimeCoprime_def`, `Group.satisfiesConditionBPrimeCoprime_iff`, `Group.SatisfiesConditionBPrimeCoprime.not_dvd_index`, `Group.SatisfiesConditionBPrimeCoprime.isIso_groupHomology_zmod`, `Group.SatisfiesConditionBPrimeCoprime.bijOn_primaryComponent_tateCohomology_res`.
- `Group.SatisfiesConditionBPrime`, `Group.satisfiesConditionBPrime_def`, `Group.satisfiesConditionBPrime_iff`, `Group.SatisfiesConditionBPrime.isIso_groupHomology_zmod`.
- `Group.exists_swan_witness_perm_fin_four_three`, `Group.exists_not_isPNormal_swan_counterexample_perm_fin_four_two`, `Group.exists_infinite_quotient_iso_not_homology_iso`: `[Nontrivial]` witnesses and sharpness counterexamples.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Swan 1960](https://doi.org/10.1215/ijm/1255456050), *The p-period of a finite group*; [Farrell 1977](https://doi.org/10.1016/0022-4049(77)90018-4), *An extension of Tate cohomology to a class of infinite groups*


### Dihedral Group Homology and Coprime-Index Normal Invariants

`PaperLib.GroupTheory.FarrellCohomology.DihedralHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/DihedralHomology.lean) · 24 public theorems · 12 definitions · 696 lines

Coprime-index normal-subgroup invariants equivalence in group homology, Wall's computation of the mod-`ℓ` homology of finite dihedral groups `Dₙ` for odd primes `ℓ > 2`, explicit `𝔽₃`-homology dimension formulas for `D₃ ≅ S₃`, and the Schwermer–Vogtmann lemma on induced maps for `C₂ ↪ D₃` and `C₃ ↪ D₃`.

**Main declarations**

- Coprime-index normal-subgroup invariants and transfer: `groupHomology.normalConjMap`, `groupHomology.normalInvariants`, `groupHomology.transferTrivial`, `groupHomology.normalInvariantsLinearEquiv`.
- Dihedral group mod-`ℓ` homology (odd prime `ℓ ≠ 2`): `groupHomology.dihedralSign`, `groupHomology.dihedralRotations`, `groupHomology.dihedralRotationsMulEquiv`, `groupHomology.dihedralRotations_index`, `groupHomology.dihedralThreeMulEquivPermFinThree`, `groupHomology.dihedralTrivialZModLinearEquivOfDvd`, `groupHomology.nontrivial_dihedral_zmod_of_dvd`, `groupHomology.subsingleton_dihedral_zmod`, `groupHomology.finrank_dihedral_zmod`, `groupHomology.finrank_dihedral_three_zmodThree`, `groupHomology.finrank_perm_fin_three_zmodThree`.
- Schwermer–Vogtmann lemma (`\label{inducedMaps}`, items 1 and 2): `groupHomology.map_injective_of_card_two_dihedralThree`, `groupHomology.map_injective_of_card_three_dihedralThree`, `groupHomology.map_eq_zero_of_card_three_dihedralThree`.

**Sources**: [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Schwermer & Vogtmann 1983](https://doi.org/10.1007/bf02564653), *The integral homology of SL 2 and PSL 2 of euclidean imaginary quadratic integers*; [Wall 1961](https://doi.org/10.1017/s0305004100035155), *Resolutions for extensions of groups*; [Handel 1993](https://doi.org/10.2748/tmj/1178225952), *On products in the cohomology of the dihedral groups*


### Extension Homology, Cohomology, and Tate Cohomology Isomorphisms

`PaperLib.GroupTheory.FarrellCohomology.ExtensionHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/ExtensionHomology.lean) · 35 public theorems · 19 definitions · 1,435 lines

Higher-degree corestriction–coinflation exactness in group homology over an arbitrary commutative ring `k`, field-linear duality between trivial group cohomology and group homology, the extension homology isomorphism lemma for extensions `1 → T → E → Q → 1` whose kernel `T` has trivial homology, extension closure of trivial homology, finite coprime-order criteria, cohomology and Tate cohomology companions (including integral `p`-primary Tate cohomology in all integer degrees), and a concrete counterexample (`V₄ ⋊ C₃`) showing that the extension lemma fails when the roles of `T` and `Q` are reversed.

**Main declarations**

- `groupHomology.HCoresCoinf`, `groupHomology.epi_coinf`, `groupHomology.HCoresCoinf_exact`, `groupHomology.isIso_coinf`, `groupHomology.isIso_coinf_all`.
- `groupHomology.groupCohomologyIsoDualGroupHomology`, `groupHomology.subsingleton_groupCohomology_trivial_iff`.
- `groupHomology.HasTrivialHomology`, `groupHomology.hasTrivialHomology_def`, `groupHomology.hasTrivialHomology_iff`, `groupHomology.hasTrivialHomology_iff_isZero`, `groupHomology.hasTrivialHomology_congr`, `groupHomology.hasTrivialHomology_iff_cohomology`.
- `groupHomology.trivialToRes`, `groupHomology.resTrivialTo`, `groupHomology.isIso_map_quotientGroupMk'_of_subsingleton`, `groupHomology.isIso_map_of_surjective`, `groupHomology.isIso_map_of_extension`, `groupHomology.HasTrivialHomology.isIso_map_quotientGroupMk'`, `groupHomology.HasTrivialHomology.isIso_map_of_extension`, `groupHomology.HasTrivialHomology.of_normal`, `groupHomology.HasTrivialHomology.of_extension`.
- `groupHomology.hasTrivialHomology_of_isUnit_natCard`, `groupHomology.hasTrivialHomology_zmod_of_coprime`, `groupHomology.hasTrivialHomology_zmod_of_not_dvd`, `groupHomology.isIso_map_quotientGroupMk'_zmod_of_coprime`.
- `groupCohomology.isIso_map_quotientGroupMk'_of_subsingleton`, `groupCohomology.isIso_map_of_extension`, `groupCohomology.isIso_map_of_extension_of_hasTrivialHomology`.
- `TateCohomology.isIso_infl_of_subsingleton`, `TateCohomology.isIso_posMap_of_extension_of_hasTrivialHomology`, `TateCohomology.tateCohomologyIsoQuotientOfIsUnitCard`, `TateCohomology.tateCohomologyIsoQuotientZModOfCoprime`, `TateCohomology.pPowerTorsionTateCohomologyEquivQuotient`, `TateCohomology.primaryComponentTateCohomologyEquivQuotient`, `TateCohomology.bijOn_pPowerTorsion_posMap_int`.
- `groupHomology.hasTrivialHomology_zmod_two_multiplicative_zmod_three`, `groupHomology.not_hasTrivialHomology_zmod_two_multiplicative_zmod_two_prod`, `groupHomology.exists_extension_trivial_quotient_not_iso_homology`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*


### Equivariant Farrell–Tate Cohomology and Torsion Subcomplex Reduction

`PaperLib.GroupTheory.FarrellCohomology.FarrellTate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/FarrellTate.lean) · 45 public theorems · 32 definitions · 1,479 lines

Reusable Layer 3 infrastructure for virtual cohomological dimension, finite-group Farrell–Tate cohomology, equivariant finite-stabilizer cellular complexes, their `ℓ`-torsion subcomplexes, Condition A / Condition B orbit-wise cell merging, terminal-vertex edge cut-off invariance, iterated `E₁`-complex reduction, and `1`-dimensional connected-component decompositions.

**Main declarations**

- **Virtual cohomological dimension & finite-group Farrell–Tate cohomology**: `TauCeti.TateCohomology.HasVirtualCohomologicalDimensionLE`, `TauCeti.TateCohomology.virtualCohomologicalDimension`, `TauCeti.TateCohomology.virtualCohomologicalDimension_eq_zero_of_finite`, `TauCeti.TateCohomology.farrellIsoGroupCohomology`, `TauCeti.TateCohomology.farrellIsoGroupHomology`.
- **`ℓ`-primary vanishing & Condition B**: `TauCeti.TateCohomology.exists_orderOf_eq_prime_iff_dvd_natCard`, `TauCeti.TateCohomology.pPowerTorsion_tateCohomology_eq_bot_of_not_dvd_natCard`, `TauCeti.TateCohomology.bijOn_pPowerTorsion_res_tfae_of_not_dvd_index`, `TauCeti.TateCohomology.IsModPrimeHomologyIso`, `bijective_groupCohomology_res_zmod_of_isModPrimeHomologyIso`, `bijective_tateCohomology_res_zmod_of_isModPrimeHomologyIso_of_not_dvd_index`, `IsPrimaryTateResIso`, `isPrimaryTateResIso_zmod_of_isModPrimeHomologyIso`.
- **Equivariant cellular complexes & `ℓ`-torsion subcomplex**: `FiniteStabilizerCellComplex`, `FiniteStabilizerCellComplex.e1PrimaryComplex`, `FiniteStabilizerCellComplex.IsTorsionCell`, `FiniteStabilizerCellComplex.torsionSubcomplex`, `FiniteStabilizerCellComplex.e1PrimaryComplexTorsionSubcomplexIso`.
- **Condition A, Lemma `\ref{A}`, terminal cut-off & Theorem `\ref{pivotal}`**: `quasiIso_g_of_shortExact_twoTerm_iso`, `quasiIso_of_twoDegree_kernel_iso`, `FiniteStabilizerCellComplex.ConditionA`, `FiniteStabilizerCellComplex.quasiIso_of_cellMerge`, `FiniteStabilizerCellComplex.IsTerminalVertex`, `FiniteStabilizerCellComplex.quasiIso_of_terminalEdgeCutoff`, `ReductionChain`, `ReductionChain.quasiIso_toHom`, `ReductionChain.farrellIsoReduced`.
- **`1`-dimensional connected-component decomposition & witnesses**: `FiniteStabilizerCellComplex.quotientGraph`, `FiniteStabilizerCellComplex.e1PrimaryDiffComponentBlock`, `FiniteStabilizerCellComplex.e1PrimaryTermOneEquivPiComponents_e1PrimaryDiff`, `witness_nontrivial_zmod2_vcd_and_conditionB`, `witness_sharpness_bot_not_isPrimaryTateResIso`, `intervalTwoEdgeComplex_conditionA`, `intervalTwoEdgeComplex_isTerminalVertex`.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Serre 1971](https://doi.org/10.1007/bfb0058710), *Cohomologie des groupes discrets*; [Farrell 1977](https://doi.org/10.1016/0022-4049(77)90018-4), *An extension of Tate cohomology to a class of infinite groups*; [Ikenaga 1984](https://doi.org/10.1016/0021-8693(84)90148-0), *Homological dimension and Farrell cohomology*


### Mackey's Formula and Mod-$p$ Swan's Theorem for $p$-Normal Groups

`PaperLib.GroupTheory.FarrellCohomology.GruenSwan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/GruenSwan.lean) · 12 public theorems · 4 definitions · 1,138 lines

This module formalizes:

1. Strong closure of the Sylow center $Z(P)$ in $P$ with respect to a $p$-normal finite group $G$.
2. The Mackey double-coset formula for restriction after corestriction in ordinary group cohomology (`groupCohomology.corestriction_mackey`) in every degree `n : ℕ`.
3. Mod-$p$ Swan's Theorem (Grün–Swan): for a $p$-normal finite group $G$, a Sylow $p$-subgroup $P$, and $N = N_G(Z(P))$, restriction and corestriction are isomorphisms on mod $p$ cohomology and homology in all degrees.

**Main declarations**

- `Group.IsPNormal.stronglyClosed_center`: strong closure of $Z(P)$ in $P$ wrt $G$.
- `groupCohomology.mackeyResHom`, `groupCohomology.mackeyTerm`, `groupCohomology.corestriction_mackey`, `groupCohomology.mackeyTerm_eq_of_mk_eq`, `groupCohomology.mackeyTerm_self_one`: Mackey's double-coset formula in all degrees of group cohomology.
- `Group.IsPNormal.isIso_res_normalizer_center_zmod`, `Group.IsPNormal.isIso_corestriction_normalizer_center_zmod`, `Group.isIso_groupHomology_map_zmod_of_finrank_eq`, `Group.isIso_groupHomology_map_zmod_of_isIso_res`, `Group.IsPNormal.isIso_map_normalizer_center_groupHomology_zmod`: mod $p$ cohomology and homology forms of Swan's theorem.

**Sources**: [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Swan 1960](https://doi.org/10.1215/ijm/1255456050), *The p-period of a finite group*; [Grün 1936](https://doi.org/10.1515/crll.1936.174.1), *Beiträge zur Gruppentheorie. I.*


### Mod-2 Projective Resolution and `C₃`-Action on the Homology of the Klein Four-Group

`PaperLib.GroupTheory.FarrellCohomology.KleinFourAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/KleinFourAction.lean) · 7 public theorems · 21 definitions · 1,131 lines

Explicit minimal free resolution of the trivial `𝔽₂[V₄]`-module (`v4F2Resolution`), explicit order-3 automorphism `v4SigmaAut` of `V₄ ≅ C₂ × C₂`, chain-level lifts of `v4SigmaAut` and of the canonical inclusion `C₂ ↪ V₄` (`v4SigmaChainMap`, `v4Incl₁F2ChainMap`), the resulting binomial matrix action `v4SigmaMatrix` of `C₃` on `H_q(V₄; 𝔽₂) ≅ 𝔽₂^{q+1}`, and the explicit image of `kleinFourIncl₁` in `H_q(V₄; 𝔽₂)`.

**Main declarations**

- `groupHomology.v4SigmaAut`: order-3 automorphism `(a, b) ↦ (b, a + b)` of `KleinFourProd`.
- `groupHomology.v4F2Resolution`: explicit free resolution of `Rep.trivial (ZMod 2) KleinFourProd (ZMod 2)` with `n`-th term `Rep.free (ZMod 2) KleinFourProd (Fin (n + 1))`.
- `groupHomology.v4SigmaChainMap`: chain map lifting `v4SigmaAut` on `v4F2Resolution`.
- `groupHomology.v4SigmaMatrix`: `(q + 1) × (q + 1)` matrix over `ZMod 2` representing the induced action of `v4SigmaAut` on `H_q(V₄; 𝔽₂)`.
- `groupHomology.v4F2HomologyEquiv`, `groupHomology.v4F2HomologyEquiv_sigma`: explicit identification `H_q(V₄; 𝔽₂) ≃ₗ[ZMod 2] (Fin (q + 1) → ZMod 2)` intertwining `v4SigmaAut` with `v4SigmaMatrix q`.
- `groupHomology.cyclicTwo_mem_zpowers`, `groupHomology.v4Incl₁F2ChainMap`, `groupHomology.map_kleinFourIncl₁_f2`: chain map lifting `kleinFourIncl₁ : C₂ →* V₄` and proof that its induced map hits the top basis vector `Pi.single ⟨q, _⟩ 1` in `H_q(V₄; 𝔽₂)`.

**Sources**: [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Schwermer & Vogtmann 1983](https://doi.org/10.1007/bf02564653), *The integral homology of SL 2 and PSL 2 of euclidean imaginary quadratic integers*; [Berkove 2000](https://doi.org/10.1090/s0002-9947-00-02505-8), *The Mod-2 cohomology of the Bianchi groups*


### Explicit Group Homology and Induced Maps for the Klein Four-Group

`PaperLib.GroupTheory.FarrellCohomology.KleinFourHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/KleinFourHomology.lean) · 8 public theorems · 32 definitions · 1,482 lines

Explicit tensor-product free resolution `Q = P ⊠ P` of the Klein four-group `V₄ ≅ C₂ × C₂` over an arbitrary commutative ring `k`, explicit computation of `H_q(V₄; 𝔽₂)` and `H_q(V₄; ℤ)` in every degree, Schwermer–Vogtmann injectivity of order-2 subgroup inclusions (`\label{inducedMaps}`, item 3), and Rahm's Lemma 32 (`\label{D2blocks}`) on the linear independence of the three order-2 subgroups in `H_q(V₄; ℤ)` for odd `q ≥ 3` (together with its sharpness at `q = 1`).

**Main declarations**

- `groupHomology.KleinFourProd`, `groupHomology.CyclicTwo`, `groupHomology.kleinFourIncl₁`, `groupHomology.kleinFourIncl₂`, `groupHomology.kleinFourIncl₃`.
- `groupHomology.kleinFourProdZModTwoLinearEquiv`, `groupHomology.finrank_kleinFour_zmodTwo`.
- `groupHomology.kleinFourProdIntLinearEquivOdd`, `groupHomology.kleinFourProdIntLinearEquivEven`, `groupHomology.two_smul_kleinFour_int`.
- `groupHomology.map_injective_of_card_two_kleinFour`.
- `groupHomology.kleinFour_three_inclusions_sum_injective`, `groupHomology.kleinFour_three_inclusions_sum_not_injective_one`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Adem & Milgram 2004](https://doi.org/10.1007/978-3-662-06280-7), *Cohomology of Finite Groups*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Schwermer & Vogtmann 1983](https://doi.org/10.1007/bf02564653), *The integral homology of SL 2 and PSL 2 of euclidean imaginary quadratic integers*; [Şengün 2011](https://doi.org/10.1080/10586458.2011.594671), *On the Integral Cohomology of Bianchi Groups*


### Zassenhaus $p$-Normal Groups

`PaperLib.GroupTheory.FarrellCohomology.PNormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/PNormal.lean) · 48 public theorems · 4 definitions · 994 lines

Flags: 1 formalization caveat

This module formalizes Zassenhaus's notion of a $p$-normal group (`Group.IsPNormal`), together with embedded Sylow center characterizations, normalizer-conjugacy criteria, Grün's fusion control for Sylow centers, structural closure properties, and `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Subgroup.map_subtype_center_eq_centralizer_inf`, `Subgroup.mem_map_subtype_center_iff`, `Subgroup.map_subtype_center_eq_self_iff`, `Subgroup.map_map_subtype_center_mulEquiv`, `Subgroup.conj_smul_map_subtype_center`, `Subgroup.normalizer_le_normalizer_map_subtype_center`: embedded center $Z(H) \le G$ and its conjugation/normalizer API.
- `Sylow.conj_smul_map_subtype_center`, `Sylow.le_normalizer_center`, `Sylow.normalizer_le_normalizer_center`, `Sylow.sylowNormalizerCenter`, `Sylow.center_le_of_le_normalizer_center`: Sylow $p$-subgroups inside $N_G(Z(P))$.
- `Group.IsPNormal`, `Group.isPNormal_def`, `Group.isPNormal_iff_forall_sylow`, `Group.isPNormal_iff_centralizer_inf`, `Group.isPNormal_iff_of_sylow`, `Group.isPNormal_iff_exists_sylow`, `Group.isPNormal_iff_forall_conj`, `Group.isPNormal_iff_normalizer_center_ge`: definition and equivalent characterizations of $p$-normal groups.
- `Group.IsPNormal.center_sylow_unique`, `Group.IsPNormal.sylow_le_normalizer_center`, `Group.IsPNormal.le_normalizer_center_iff`, `Group.IsPNormal.center_eq_of_le_normalizer_center`, `Group.IsPNormal.exists_mem_normalizer_center_smul_eq`, `Group.IsPNormal.exists_conj_eq_on_center`, `Group.IsPNormal.exists_conj_eq_of_mem_center`, `Group.IsPNormal.of_overgroup_sylow`: normalizer conjugacy and fusion control in $Z(P)$.
- `Group.IsPNormal.of_mulEquiv`, `Group.isPNormal_congr`, `Group.IsPNormal.of_subsingleton_sylow`, `Group.IsPNormal.of_sylow_normal`, `Group.IsPNormal.of_isPGroup`, `Group.IsPNormal.of_forall_isMulCommutative_sylow`, `Group.IsPNormal.of_isMulCommutative`, `Group.IsPNormal.of_commGroup`, `Group.IsPNormal.of_isMulCommutative_sylow`, `Group.IsPNormal.of_card_sylow_le_prime_sq`, `Group.IsPNormal.of_card_sylow_dvd_prime_sq`, `Group.IsPNormal.of_not_prime_cube_dvd_card`, `Group.IsPNormal.of_not_dvd_card`: invariance and sufficient criteria for $p$-normality.
- `Group.isPNormal_two_perm_fin_three`, `Group.isPNormal_three_perm_fin_three`, `Group.isPNormal_two_alternatingGroup_fin_four`, `Group.isPNormal_three_alternatingGroup_fin_four`, `Group.isPNormal_dihedralGroup`, `Group.not_isPNormal_two_perm_fin_four`: `[Nontrivial]` positive and negative witnesses.

**Sources**: Gorenstein 2007, *Finite Groups*; [Huppert 1967](https://doi.org/10.1007/978-3-642-64981-3), *Endliche Gruppen I*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Grün 1936](https://doi.org/10.1515/crll.1936.174.1), *Beiträge zur Gruppentheorie. I.*; [Isaacs 2008](https://doi.org/10.1090/gsm/092), *Finite Group Theory*


### Explicit Group Homology and Induced Maps for Small Finite Groups

`PaperLib.GroupTheory.FarrellCohomology.SmallGroupHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/SmallGroupHomology.lean) · 20 public theorems · 12 definitions · 697 lines

General functoriality, inner conjugation, normal-subgroup transfer-after-corestriction, and explicit integral/mod-`p` group homology and inversion-automorphism computations for finite cyclic groups on Mathlib's canonical `groupHomology` with trivial coefficients (`Rep.trivial`).

**Main declarations**

- General functoriality & transfer: `groupHomology.trivialResHom`, `groupHomology.map_injective_of_leftInverse`, `groupHomology.H0TrivialLinearEquiv`, `groupHomology.map_zero_trivial_bijective`, `groupHomology.map_zero_trivial_injective`, `groupHomology.innerConjHom`, `groupHomology.map_innerConjHom_eq_id`, `groupHomology.map_eq_of_conj_trivial`, `groupHomology.normalConjAut`, `groupHomology.map_subtype_comp_transfer_eq_sum_conj`.
- Cyclic groups: `groupHomology.cyclicTrivialZModLinearEquiv`, `groupHomology.finrank_cyclic_zmod`, `groupHomology.cyclicTrivialIntLinearEquivOdd`, `groupHomology.map_inv_cyclic`.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Schwermer & Vogtmann 1983](https://doi.org/10.1007/bf02564653), *The integral homology of SL 2 and PSL 2 of euclidean imaginary quadratic integers*


### Bridge from Mod-$p$ Cohomology Isomorphisms to $p$-Primary Tate Cohomology

`PaperLib.GroupTheory.FarrellCohomology.TatePrimaryBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/FarrellCohomology/TatePrimaryBridge.lean) · 5 public theorems · 4 definitions · 799 lines

This module formalizes:

1. A reusable bridge from mod-$p$ cohomology isomorphism (for a subgroup $H \le G$ of a finite group $G$ with $p \nmid [G : H]$) to bijections on the $p$-primary components of Tate cohomology $\widehat{H}^q(-; M)_{(p)}$ for arbitrary trivial $G$-modules $M$ in every integer degree $q \in \mathbb{Z}$ (via devissage from $\mathbb{Z}/p$ to $\mathbb{Z}/p^k$, $\mathbb{Z}$, finitely generated abelian groups, and directed unions).
2. Swan's Theorem (Grün–Swan) in full $p$-primary Tate cohomology generality for a $p$-normal finite group $G$, a Sylow $p$-subgroup $P$, and $N = N_G(Z(P))$.

**Main declarations**

- `TateCohomology.bijOn_primaryComponent_res_of_isIso_groupCohomology_zmod`, `TateCohomology.bijOn_primaryComponent_cor_of_isIso_groupCohomology_zmod`: general bridge from mod-$p$ cohomology isomorphism to $p$-primary Tate cohomology for all trivial $G$-modules $M$ and all $q \in \mathbb{Z}$.
- `Group.IsPNormal.bijOn_primaryComponent_tateCohomology_res`, `Group.IsPNormal.bijOn_primaryComponent_tateCohomology_cor`, `Group.IsPNormal.primaryComponentTateCohomologyEquivNormalizerCenter`: Swan's Theorem (`Gruen-Swan`) on $p$-primary Tate cohomology in full generality.

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Evens 1991](https://doi.org/10.1093/oso/9780198535805.001.0001), *The Cohomology of Groups*; [Swan 1960](https://doi.org/10.1215/ijm/1255456050), *The p-period of a finite group*; [Swan 1960](https://doi.org/10.2307/1970135), *Periodic Resolutions for Finite Groups*


