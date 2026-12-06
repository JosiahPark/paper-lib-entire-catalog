# Exterior Power

Area `PaperLib.GroupTheory.ExteriorPower` of DeepMind's PaperLib: 13 modules, 775 public theorems, 179 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianSchurMultiplier` | 52 | Miller's Isomorphism and Schur Multipliers of Commutative Groups |
| `ExteriorCentralizer` | 28 | Tensor and Exterior Centralizers of Normal Subgroups |
| `FreePresentation` | 28 | Free Presentations, Injectivity on Free Groups, and the Exterior Center |
| `MillerIsomorphism` | 11 | Miller's Presentation Isomorphism for the Non-Abelian Exterior Square |
| `NonabelianExterior` | 84 | The Non-Abelian Exterior Product of Two Normal Subgroups |
| `NonabelianSquare` | 71 | The Non-Abelian Exterior Square of a Group |
| `NonabelianTensor` | 76 | The Non-Abelian Tensor Product of Groups |
| `NonabelianTensorMod/Basic` | 95 | Non-Abelian Tensor Square Modulo $q$: Presentation and Structural Identities |
| `NonabelianTensorMod/Exterior` | 98 | Non-Abelian Exterior Square Modulo $q$, Centers, Quotient Invariance, and Abelian Case |
| `NonabelianTensorSquare` | 70 | The Non-Abelian Tensor Square of a Group |
| `Pairing` | 17 | Exterior Multiplication Pairings and Abelianization Comparisons |
| `Wedge2` | 65 | Multiplicative Second Exterior Powers of Commutative Groups |
| `Wedge3` | 80 | Multiplicative Third Exterior Powers of Commutative Groups |

### Miller's Isomorphism and Schur Multipliers of Commutative Groups

`PaperLib.GroupTheory.ExteriorPower.AbelianSchurMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/AbelianSchurMultiplier.lean) · 52 public theorems · 19 definitions · 1,415 lines

For any multiplicative commutative group $A$, C. Miller (1952) proved that the homological Schur multiplier $M(A) = H_2(A, \mathbb{Z})$ (`Group.SchurMultiplier A`) is canonically isomorphic to the multiplicative second exterior power $\Lambda^2 A$ (`Wedge2 A`), characteristic-free (including at $p = 2$ and for infinite commutative groups). We establish:

1. **Miller's characteristic-free isomorphism** (`Wedge2.toSchurMultiplier`, `Wedge2.schurMultiplierAddEquiv`, `Group.SchurMultiplier.subsingleton_of_isCyclic`): the antisymmetrized $2$-cycle $[a \mid b] - [b \mid a]$ (`Wedge2.antisymCycle`) induces an additive bijection $\Lambda^2 A \xrightarrow{\sim} M(A)$ via projective $\mathbb{Z}$-module splitting of $\mathrm{im}(\partial_2)$ (`Submodule.free_of_isPrincipalIdealRing`) on $F(A) / [F(A), R]$ and an upper-triangular Heisenberg central extension (`TauCeti.FactorSet.ofBimultiplicative`), yielding cyclic vanishing $M(G) = 0$.
2. **Direct product and cyclic product decompositions** (`Wedge2.prodAddEquiv`, `Group.SchurMultiplier.prodAddEquiv`, `ZMod.tensorProductAddEquivGcd`, `Wedge2.piMultiplicativeZModAddEquiv`, `Group.SchurMultiplier.piMultiplicativeZModAddEquiv`): Künneth–Miller decompositions for $A \times B$, $\mathbb{Z}/m\mathbb{Z} \otimes_{\mathbb{Z}} \mathbb{Z}/n\mathbb{Z} \simeq+ \mathbb{Z}/\gcd(m, n)\mathbb{Z}$ for all $m, n \in \mathbb{N}$, and $M\bigl(\prod_{i < d} \mathbb{Z}/m_i\mathbb{Z}\bigr) \simeq+ \prod_{i < d} (\mathbb{Z}/m_i\mathbb{Z})^i$ when $m_j \mid m_i$ ($i \le j$).
3. **Schur multipliers of finite abelian $p$-groups and refined exponent bounds** (`IsPGroup.existsUnique_antitone_exponents_pi_multiplicative_zmod`, `IsPGroup.abelianExponents`, `two_mul_sum_fin_mul_le_of_antitone`, `IsPGroup.natCard_schurMultiplier_le_rpow_refined`, `IsPGroup.exists_natCard_schurMultiplier_eq_pow_and_two_mul_le`, `IsPGroup.natCard_schurMultiplier_le_rpow_rank_mul`, `IsPGroup.nonempty_schurMultiplier_addEquiv_elementaryAbelian`, `IsPGroup.natCard_schurMultiplier_elementaryAbelian`): unique antitone invariant-factor decomposition, exact order $|M(G)| = p^{\sum_{i < d} i \alpha_i}$, refined pairing bound $2 \sum_{i < d} i \alpha_i \le (d - 1)(n - (\alpha_0 - \alpha_{d - 1}))$, rank-order bound $|M(G)| \le p^{(d - 1)n / 2}$, and elementary abelian exact structure $M((\mathbb{Z}/p\mathbb{Z})^d) \simeq+ (\mathbb{Z}/p\mathbb{Z})^{d(d - 1)/2}$.
4. **Non-vacuity witnesses** (`schurMultiplierZModFourProdTwoAddEquiv`, `nontrivial_schurMultiplier_zmod_four_prod_two`, `subsingleton_schurMultiplier_zmod_four`): $M(\mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}) \simeq+ \mathbb{Z}/2\mathbb{Z}$ and $M(\mathbb{Z}/4\mathbb{Z}) = 0$.

**Main declarations**

- `Wedge2.antisymChain`, `Wedge2.antisymCycle`, `Wedge2.toSchurMultiplier`, `Wedge2.bijective_toSchurMultiplier`, `Wedge2.schurMultiplierAddEquiv`.
- `Group.SchurMultiplier.subsingleton_of_isCyclic`, `Group.SchurMultiplier.instSubsingletonOfIsCyclic`.
- `Wedge2.prodAddEquiv`, `Group.SchurMultiplier.prodAddEquiv`, `ZMod.tensorProductAddEquivGcd`, `Wedge2.piMultiplicativeZModAddEquiv`, `Wedge2.natCard_piMultiplicativeZMod`, `Group.SchurMultiplier.piMultiplicativeZModAddEquiv`, `Group.SchurMultiplier.natCard_piMultiplicativeZMod`.
- `IsPGroup.eq_of_antitone_pi_zmod_pow_addEquiv`, `IsPGroup.eq_of_antitone_pi_multiplicative_zmod_pow_mulEquiv`, `IsPGroup.existsUnique_antitone_exponents_pi_multiplicative_zmod`, `IsPGroup.abelianExponents`, `IsPGroup.nonempty_schurMultiplier_addEquiv_pi_abelianExponents`, `IsPGroup.natCard_schurMultiplier_eq_pow_sum_abelianExponents`.
- `two_mul_sum_fin_mul_le_of_antitone`, `IsPGroup.two_mul_sum_abelianExponents_le`, `IsPGroup.natCard_schurMultiplier_le_rpow_refined`, `IsPGroup.exists_natCard_schurMultiplier_eq_pow_and_two_mul_le`, `IsPGroup.natCard_schurMultiplier_le_rpow_rank_mul`, `IsPGroup.natCard_schurMultiplier_le_rpow_rank_mul_of_nontrivial`, `IsPGroup.rank_eq_of_natCard_eq_pow_of_pow_eq_one`, `IsPGroup.nonempty_schurMultiplier_addEquiv_elementaryAbelian`, `IsPGroup.natCard_schurMultiplier_elementaryAbelian`.
- `schurMultiplierZModFourProdTwoAddEquiv`, `natCard_schurMultiplier_zmod_four_prod_two`, `nontrivial_schurMultiplier_zmod_four_prod_two`, `subsingleton_schurMultiplier_zmod_four`, `natCard_schurMultiplier_zmod_four`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*; [Green 1956](https://doi.org/10.1098/rspa.1956.0198), *On the number of automorphisms of a finite group*


### Tensor and Exterior Centralizers of Normal Subgroups

`PaperLib.GroupTheory.ExteriorPower.ExteriorCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/ExteriorCentralizer.lean) · 28 public theorems · 7 definitions · 431 lines

This module develops the elementwise and global tensor and exterior centralizers of two normal subgroups $H, K \trianglelefteq G$, their normality in $K$, their conjugation-equivariance isomorphisms along $K$-conjugates in $H$, and their $(H, K)$-swap characterizations:

- **Elementwise and global centralizers** (`Subgroup.tensorCentralizerElem`, `Subgroup.tensorCentralizer`, `Subgroup.exteriorCentralizerElem`, `Subgroup.exteriorCentralizer`): for $h \in H$, the subgroups $C_K^\otimes(h) \le C_K^\wedge(h) \le C_K(h)$, the diagonal-subgroup characterization $k \in C_K^\wedge(h) \iff h \otimes k \in \nabla(H \cap K)$, the global intersections $C_K^\otimes(H) \le C_K^\wedge(H) \le C_K(H)$, and normality of $C_K^\otimes(H)$ and $C_K^\wedge(H)$ in $K$.
- **Conjugation invariance** (`Subgroup.tensorCentralizerElemConjEquiv`, `Subgroup.exteriorCentralizerElemConjEquiv`, `Subgroup.centralizerElemConjEquiv`): conjugation by $k_0 \in K$ induces group isomorphisms preserving cardinalities across $K$-orbits in $H$.
- **Swap characterizations and trivial-subgroup evaluations** (`Subgroup.mem_tensorCentralizer_comm_iff`, `Subgroup.mem_exteriorCentralizer_comm_iff`, `Subgroup.mem_centralizer_comm_iff`, `Subgroup.tensorCentralizer_bot_left`, `Subgroup.exteriorCentralizer_bot_left`): $h \in C_H^\otimes(K) \iff C_K^\otimes(h) = \top$, $h \in C_H^\wedge(K) \iff C_K^\wedge(h) = \top$, and $C_K^\otimes(\bot) = C_K^\wedge(\bot) = \top$.

**Main declarations**

- `Subgroup.tensorCentralizerElem`, `Subgroup.mem_tensorCentralizerElem_iff`, `Subgroup.tensorCentralizerElem_le_centralizer`, `Subgroup.tensorCentralizer`, `Subgroup.tensorCentralizer_def`, `Subgroup.mem_tensorCentralizer_iff`, `Subgroup.tensorCentralizer_le_centralizer`, `Subgroup.instNormalTensorCentralizer`.
- `Subgroup.exteriorCentralizerElem`, `Subgroup.mem_exteriorCentralizerElem_iff`, `Subgroup.mem_exteriorCentralizerElem_iff_tprod_mem_nablaSubgroup`, `Subgroup.tensorCentralizerElem_le_exteriorCentralizerElem`, `Subgroup.exteriorCentralizerElem_le_centralizer`, `Subgroup.exteriorCentralizer`, `Subgroup.exteriorCentralizer_def`, `Subgroup.mem_exteriorCentralizer_iff`, `Subgroup.mem_exteriorCentralizer_iff_forall_tprod_mem_nablaSubgroup`, `Subgroup.tensorCentralizer_le_exteriorCentralizer`, `Subgroup.exteriorCentralizer_le_centralizer`, `Subgroup.instNormalExteriorCentralizer`.
- `Subgroup.tensorCentralizerElemConjEquiv`, `Subgroup.natCard_tensorCentralizerElem_conj`, `Subgroup.exteriorCentralizerElemConjEquiv`, `Subgroup.natCard_exteriorCentralizerElem_conj`, `Subgroup.centralizerElemConjEquiv`, `Subgroup.natCard_centralizer_conj`.
- `Subgroup.mem_tensorCentralizer_comm_iff`, `Subgroup.mem_exteriorCentralizer_comm_iff`, `Subgroup.mem_centralizer_comm_iff`, `Subgroup.tensorCentralizer_bot_left`, `Subgroup.exteriorCentralizer_bot_left`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Niroomand & Russo 2009](https://doi.org/10.1007/s00013-009-0077-5), *A note on the exterior centralizer*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Ellis 1995](https://doi.org/10.1112/jlms/51.2.243), *Tensor Products and q-Crossed Modules*; [Blyth, Fumagalli & Morigi 2010](https://doi.org/10.1515/jgt.2009.032), *Some structural results on the non-abelian tensor square of groups*


### Free Presentations, Injectivity on Free Groups, and the Exterior Center

`PaperLib.GroupTheory.ExteriorPower.FreePresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/FreePresentation.lean) · 28 public theorems · 10 definitions · 1,472 lines

This module proves the **Miller–Brown–Loday free group theorem** (`commutatorHom` is injective on free groups, identifying `NonabelianExteriorSquare (FreeGroup α)` with `commutator (FreeGroup α)`), establishes the **free presentation quotient isomorphism** $G \wedge G \simeq_* [F / [F, R], F / [F, R]]$ and the **Hopf–Schur kernel identification** $\ker(\kappa_G) \simeq_* \mathrm{Multiplicative}(M(G))$ for an arbitrary group $G$, and develops the **exterior center** $Z^\wedge(G)$ (`Group.exteriorCenter`), proving its coincidence with the Beyl–Tappe epicenter $Z^*(G)$ (`Group.epicenter`) and its capability characterization:

1. **Five-term / Peiffer commutator identities** (`NonabelianExteriorSquare.wedge_commutatorElement_right`, `NonabelianExteriorSquare.wedge_commutatorHom_right`): in $G \wedge G$, $a \wedge \kappa_G(t) = (a \cdot t)\, t^{-1}$ and $\kappa_G(t) \wedge a = t\, (a \cdot t)^{-1}$.
2. **Miller–Brown–Loday Free Group Theorem** (`NonabelianExteriorSquare.injective_commutatorHom_freeGroup`, `NonabelianExteriorSquare.freeGroupCommutatorMulEquiv`): reduction to finitely generated free groups via finite support, inductive tower of semidirect products $E_{k+1} = E_k \rtimes \mathbb{Z}$, and the splitting $\sigma : F_n \to_* E_n$ yielding injectivity of $\kappa_{F_\alpha} : F_\alpha \wedge F_\alpha \xrightarrow{\sim} [F_\alpha, F_\alpha]$.
3. **Free Presentation Quotient and Schur Multiplier Identification** (`NonabelianExteriorSquare.commutatorQuotMulEquiv`, `NonabelianExteriorSquare.coe_commutatorQuotMulEquiv_comp_proj`, `NonabelianExteriorSquare.kerCommutatorHomMulEquiv`): for every free presentation $\pi : \mathrm{FreeGroup}(\alpha) \twoheadrightarrow G$ with $R = \ker(\pi)$, $G \wedge G \simeq_* [F/[F, R], F/[F, R]]$ intertwines $\kappa_G$ with the canonical central extension $F/[F, R] \to_* G$, identifying $\ker(\kappa_G)$ with $\mathrm{Multiplicative}(M(G))$.
4. **Exterior Center and Capability** (`Group.exteriorCenter`, `Group.exteriorCenter_le_center`, `Group.exteriorCenter_congr`, `Group.exteriorCenter_eq_epicenter`, `Group.isCapable_iff_exteriorCenter_eq_bot`, `Group.exteriorCenter_le_of_isCapable_quotient`, `Group.exteriorCenter_eq_top_of_isCyclic`): characterization of capability via $Z^\wedge(G) = 1$, vanishing on $S_3 = \mathrm{Perm}(\mathrm{Fin}\, 3)$ and $D_8 = \mathrm{DihedralGroup}\, 4$, equality with $\top$ on $\mathbb{Z}/4\mathbb{Z}$, and nontrivial proper witness on $\mathbb{Z}/4\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z}$.

**Main declarations**

- `NonabelianExteriorSquare.wedge_commutatorElement_right`, `NonabelianExteriorSquare.wedge_commutatorElement_left`, `NonabelianExteriorSquare.wedge_commutatorHom_right`, `NonabelianExteriorSquare.wedge_commutatorHom_left`
- `NonabelianExteriorSquare.injective_commutatorHom_freeGroup`, `NonabelianExteriorSquare.freeGroupCommutatorMulEquiv`, `NonabelianExteriorSquare.freeGroupCommutatorMulEquiv_wedge`, `NonabelianExteriorSquare.coe_freeGroupCommutatorMulEquiv_wedge`, `NonabelianExteriorSquare.coe_freeGroupCommutatorMulEquiv`, `NonabelianExteriorSquare.freeGroupCommutatorMulEquiv_symm_commutatorElement`
- `NonabelianExteriorSquare.commutatorQuotMulEquiv`, `NonabelianExteriorSquare.commutatorQuotMulEquiv_wedge`, `NonabelianExteriorSquare.coe_commutatorQuotMulEquiv_wedge`, `NonabelianExteriorSquare.commutatorQuotMulEquiv_symm_commutatorElement`, `NonabelianExteriorSquare.coe_commutatorQuotMulEquiv_comp_proj`, `NonabelianExteriorSquare.kerCommutatorHomMulEquiv`, `NonabelianExteriorSquare.hopfFreeAddEquiv_toAdd_kerCommutatorHomMulEquiv_iff`, `NonabelianExteriorSquare.kerCommutatorHomMulEquiv_symm_hopfFreeAddEquiv_symm`
- `Group.exteriorCenter`, `Group.exteriorCenter_def`, `Group.mem_exteriorCenter_iff`, `Group.exteriorCenter_le_center`, `Group.instNormalExteriorCenter`, `Group.mem_exteriorCenter_map_iff`, `Group.exteriorCenter_congr`, `Group.exteriorCenter_eq_epicenter`, `Group.isCapable_iff_exteriorCenter_eq_bot`, `Group.exteriorCenter_le_of_isCapable_quotient`, `Group.exteriorCenter_eq_top_of_isCyclic`
- `Group.exteriorCenter_perm_fin_three`, `Group.exteriorCenter_dihedralGroup_four`, `Group.exteriorCenter_multiplicative_zmod_four`, `Group.exteriorCenter_zmod_four_prod_zmod_two_witness`

**Sources**: [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Ellis 1995](https://doi.org/10.1112/jlms/51.2.243), *Tensor Products and q-Crossed Modules*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Beyl, Felgner & Schmid 1979](https://doi.org/10.1016/0021-8693(79)90311-9), *On groups occurring as center factor groups*; [Ellis 1987](https://doi.org/10.1017/s0017089500006637), *Non-abelian exterior products of groups and exact sequences in the homology of groups*


### Miller's Presentation Isomorphism for the Non-Abelian Exterior Square

`PaperLib.GroupTheory.ExteriorPower.MillerIsomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/MillerIsomorphism.lean) · 11 public theorems · 9 definitions · 960 lines

This module establishes Clair Miller's (1952) presentation isomorphism identifying the non-abelian exterior square $G \wedge G$ of an arbitrary group $G$ with the central cover $[F, F] / [F, R]$ of any free presentation $1 \to R \to F \xrightarrow{\pi} G \to 1$, together with its main homological and capability consequences:

1. **Free-group commutator isomorphism** (`NonabelianExteriorSquare.freeGroupCommutatorEquiv`): for any free group $F = \mathrm{FreeGroup}\,\alpha$, the commutator homomorphism $\kappa_F : F \wedge F \to [F, F]$ is a group isomorphism. Choosing a well-order on $\alpha$ yields a section of the abelianization $(F \wedge F) \times (\alpha \to_0 \mathbb{Z})$ on which the free generators act by explicit permutations whose commutators realize $a \wedge b$.
2. **Miller's central-cover isomorphism** (`NonabelianExteriorSquare.centralCoverMulEquiv`): for every surjective homomorphism $\pi : \mathrm{FreeGroup}\,\alpha \twoheadrightarrow G$ with kernel $R = \ker(\pi)$, descending along $F \wedge F \twoheadrightarrow G \wedge G$ identifies $G \wedge G \simeq_* \pi.\mathrm{CentralCover} = [F, F] / [F, R]$ compatibly with $\kappa_G : G \wedge G \to G$ and the canonical projection $\pi.\mathrm{CentralCover} \to G$.
3. **Schur multiplier kernel, Miller's cardinality formula, universal central extension, and exterior center** (`NonabelianExteriorSquare.kerCommutatorHomMulEquivSchurMultiplier`, `NonabelianExteriorSquare.instFinite`, `NonabelianExteriorSquare.natCard_eq_mul`, `NonabelianExteriorSquare.isUniversalCentralExtension_commutatorHom`, `NonabelianExteriorSquare.exteriorCenter`, `NonabelianExteriorSquare.exteriorCenter_eq_epicenter`): for every group $G$, $\ker(\kappa_G) \simeq_* \mathrm{Multiplicative}(M(G))$, if $G$ is finite then $G \wedge G$ is finite of cardinality $|G \wedge G| = |M(G)| \cdot |[G, G]|$, if $G$ is perfect then $\kappa_G$ is a universal central extension of $G$, and the exterior center $Z^\wedge(G) = \{g \in G \mid \forall y \in G,\; g \wedge y = 1\}$ coincides with the Beyl–Tappe epicenter $Z^*(G)$ (hence $G$ is capable iff $Z^\wedge(G) = 1$).

**Main declarations**

- `NonabelianExteriorSquare.freeGroupCommutatorEquiv`: isomorphism $(\mathrm{FreeGroup}\,\alpha) \wedge (\mathrm{FreeGroup}\,\alpha) \simeq_* \mathrm{commutator}\,(\mathrm{FreeGroup}\,\alpha)$.
- `NonabelianExteriorSquare.centralCoverMulEquiv`: isomorphism $G \wedge G \simeq_* \pi.\mathrm{CentralCover}$ for any surjective free presentation $\pi : \mathrm{FreeGroup}\,\alpha \twoheadrightarrow G$.
- `NonabelianExteriorSquare.kerCommutatorHomMulEquivSchurMultiplier`: canonical isomorphism $\ker(\kappa_G) \simeq_* \mathrm{Multiplicative}(\mathrm{SchurMultiplier}\, G)$.
- `NonabelianExteriorSquare.instFinite`, `NonabelianExteriorSquare.natCard_eq_mul`: finiteness of $G \wedge G$ for finite $G$ and Miller's order formula $|G \wedge G| = |M(G)| \cdot |[G, G]|$.
- `NonabelianExteriorSquare.isUniversalCentralExtension_commutatorHom`: for perfect $G$, $\kappa_G : G \wedge G \to_* G$ is a universal central extension.
- `NonabelianExteriorSquare.exteriorCenter`, `NonabelianExteriorSquare.mem_exteriorCenter_iff`, `NonabelianExteriorSquare.exteriorCenter_le_center`, `NonabelianExteriorSquare.exteriorCenter_eq_epicenter`: the exterior center $Z^\wedge(G)$ and its equality with the Beyl–Tappe epicenter `Group.epicenter G`.

**Sources**: [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Ellis 1995](https://doi.org/10.1112/jlms/51.2.243), *Tensor Products and q-Crossed Modules*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Beyl, Felgner & Schmid 1979](https://doi.org/10.1016/0021-8693(79)90311-9), *On groups occurring as center factor groups*


### The Non-Abelian Exterior Product of Two Normal Subgroups

`PaperLib.GroupTheory.ExteriorPower.NonabelianExterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/NonabelianExterior.lean) · 84 public theorems · 18 definitions · 1,193 lines

This module develops the **Brown–Loday non-abelian exterior product** $H \wedge K$ of two normal subgroups $H, K \trianglelefteq G$ acting compatibly on each other by conjugation, together with the commutator epimorphisms, the central kernel $J(G, H, K)$, the Schur multiplier of a triple $M(G, H, K)$, and $(H, K)$-swap symmetries (centralizer subgroups and their centralizer-quotient embedding live in `PaperLib.GroupTheory.ExteriorPower.ExteriorCentralizer`):

- **Compatible conjugation actions** (`Subgroup.conjActionOn`, `Subgroup.instIsCompatibleActionPairConjActionOn`): for normal subgroups $H, K \trianglelefteq G$, conjugation restricts to homomorphisms $H \to_* \mathrm{MulAut}(K)$ and $K \to_* \mathrm{MulAut}(H)$ forming a compatible action pair.
- **Commutator epimorphism and central kernel** (`Subgroup.tensorKappaHom`, `Subgroup.tensorKernel`, `Subgroup.tensorKernel_le_center`): the surjective commutator map $\kappa_{H, K} : H \otimes K \twoheadrightarrow [H, K]$ sending $h \otimes k \mapsto [h, k]$ shares its kernel $J(G, H, K)$ with both Brown–Loday boundary maps and hence lies in $Z(H \otimes K)$.
- **The non-abelian exterior product and triple Schur multiplier** (`Subgroup.nablaSubgroup`, `Subgroup.NonabelianExterior`, `Subgroup.NonabelianExterior.wedge`, `Subgroup.NonabelianExterior.lift`, `Subgroup.NonabelianExterior.exteriorKappaHom`, `Subgroup.schurMultiplierTriple`, `Subgroup.NonabelianExterior.topTopMulEquiv`): quotienting $H \otimes K$ by the central subgroup $\nabla(H \cap K) = \langle x \otimes x \mid x \in H \cap K \rangle$ yields $H \wedge K$, with commutator epimorphism $\kappa'_{H, K} : H \wedge K \twoheadrightarrow [H, K]$, central kernel $M(G, H, K) = \ker \kappa'_{H, K}$, descended left and right actions, and the canonical identification $G \wedge G \simeq_* \mathrm{NonabelianExteriorSquare}(G)$ for $H = K = \top$.
- **Swap symmetries and nontriviality witnesses** (`Subgroup.tensorSwapMulEquiv`, `Subgroup.natCard_tensorKernel_comm`, `Subgroup.exteriorSwapMulEquiv`): canonical swap isomorphisms $H \otimes K \simeq_* K \otimes H$ and $H \wedge K \simeq_* K \wedge H$ preserving $J(G, H, K)$, together with explicit non-abelian nontriviality instances on $S_3$ and $C_2 \times C_2$.

**Main declarations**

- `Subgroup.conjActionOn`, `Subgroup.instIsCompatibleActionPairConjActionOn`.
- `Subgroup.tensorKappaHom`, `Subgroup.tensorKappaHom_surjective`, `Subgroup.tensorKernel`, `Subgroup.tensorKernel_eq_ker_boundaryLeft`, `Subgroup.tensorKernel_eq_ker_boundaryRight`, `Subgroup.tensorKernel_le_center`, `Subgroup.quotientTensorKernelMulEquiv`.
- `Subgroup.nablaSubgroup`, `Subgroup.NonabelianExterior`, `Subgroup.NonabelianExterior.wedge`, `Subgroup.NonabelianExterior.lift`, `Subgroup.NonabelianExterior.hom_ext`, `Subgroup.NonabelianExterior.induction_on`, `Subgroup.NonabelianExterior.instFinite`, `Subgroup.NonabelianExterior.exteriorKappaHom`, `Subgroup.NonabelianExterior.exteriorKappaHom_surjective`, `Subgroup.schurMultiplierTriple`, `Subgroup.schurMultiplierTriple_le_center`, `Subgroup.quotientSchurMultiplierTripleMulEquiv`, `Subgroup.NonabelianExterior.actionLeft`, `Subgroup.NonabelianExterior.actionRight`, `Subgroup.NonabelianExterior.topTopMulEquiv`.
- `Subgroup.tensorSwapMulEquiv`, `Subgroup.tprod_eq_one_iff_swap`, `Subgroup.natCard_tensorKernel_comm`, `Subgroup.exteriorSwapMulEquiv`, `Subgroup.wedge_eq_one_iff_swap`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Ellis 1987](https://doi.org/10.1017/s0017089500006637), *Non-abelian exterior products of groups and exact sequences in the homology of groups*; [Ellis 1998](https://doi.org/10.1023/a:1008652316165), *The Schur Multiplier of a Pair of Groups*


### The Non-Abelian Exterior Square of a Group

`PaperLib.GroupTheory.ExteriorPower.NonabelianSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/NonabelianSquare.lean) · 71 public theorems · 12 definitions · 806 lines

This module constructs the **Miller–Brown–Loday non-abelian exterior square** $G \wedge G$ of an arbitrary group $G$, introduced by Miller (1952) as the group of universal commutators modulo self-commutators and developed systematically by Brown and Loday (1987) via non-abelian tensor products for groups acting on themselves by conjugation:

- **Crossed-alternating maps** (`IsCrossedAlternating`): binary maps $f : G \to G \to Q$ into a group $Q$ satisfying the conjugated left and right derivation identities $f(g_1 g_2, h) = f(g_1 g_2 g_1^{-1}, g_1 h g_1^{-1})\, f(g_1, h)$ and $f(g, h_1 h_2) = f(g, h_1)\, f(h_1 g h_1^{-1}, h_1 h_2 h_1^{-1})$ together with $f(g, g) = 1$, from which identity annihilation, inverse-pair annihilation, skew-inversion $f(h, g) = f(g, h)^{-1}$, and conjugated inverse formulas follow purely algebraically.
- **Universal group presentation** (`NonabelianExteriorSquare`, `NonabelianExteriorSquare.wedge`, `NonabelianExteriorSquare.lift`, `NonabelianExteriorSquare.liftEquiv`): the quotient of $\mathrm{FreeGroup}(G \times G)$ by the normal closure of the crossed-derivation and diagonal relators, representing crossed-alternating maps out of $G \times G$ by group homomorphisms out of $G \wedge G$.
- **Functoriality and the commutator homomorphism** (`NonabelianExteriorSquare.map`, `NonabelianExteriorSquare.mapEquiv`, `NonabelianExteriorSquare.conjAut`, `NonabelianExteriorSquare.commutatorHom`): functorial action of group homomorphisms and isomorphisms, the conjugation action homomorphism $G \to_* \mathrm{MulAut}(G \wedge G)$, the canonical homomorphism $\kappa_G : G \wedge G \to G$ sending $g \wedge h \mapsto [g, h]$ with image $[G, G]$ (surjective when $G$ is perfect), and explicit nontriviality on $S_3 = \mathrm{Perm}(\mathrm{Fin}\, 3)$.
- **Automatic commutativity for abelian groups** (`NonabelianExteriorSquare.commute_wedge_wedge`, `NonabelianExteriorSquare.mul_comm_of_commGroup`, `NonabelianExteriorSquare.instCommGroup`): when $G$ is commutative, double-expanding $(g_1 g_2) \wedge (h_1 h_2)$ in two orders cancels outer factors to force all generators $g_1 \wedge h_1$ and $g_2 \wedge h_2$ to commute, upgrading $G \wedge G$ to an abelian group without imposing commutativity in the presentation.

**Main declarations**

- `IsCrossedAlternating`: crossed-alternating predicate on binary maps $G \to G \to Q$.
- `NonabelianExteriorSquare`: the non-abelian exterior square $G \wedge G$ of a group $G$.
- `NonabelianExteriorSquare.wedge`: universal generator $g \wedge h \in G \wedge G$.
- `NonabelianExteriorSquare.lift`, `NonabelianExteriorSquare.liftEquiv`: universal property identifying group homomorphisms $(G \wedge G) \to_* Q$ with crossed-alternating maps $G \to G \to Q$.
- `NonabelianExteriorSquare.map`, `NonabelianExteriorSquare.mapEquiv`, `NonabelianExteriorSquare.conjAut`: functoriality and the conjugation action homomorphism $G \to_* \mathrm{MulAut}(G \wedge G)$.
- `NonabelianExteriorSquare.commutatorHom`: canonical commutator homomorphism $G \wedge G \to_* G$ with range `commutator G`.
- `NonabelianExteriorSquare.instIsMulCommutative`, `NonabelianExteriorSquare.instCommGroup`: automatic commutativity of $G \wedge G$ when `G` is a `CommGroup`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Brown, Johnson & Robertson 1987](https://doi.org/10.1016/0021-8693(87)90248-1), *Some computations of non-abelian tensor products of groups*


### The Non-Abelian Tensor Product of Groups

`PaperLib.GroupTheory.ExteriorPower.NonabelianTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/NonabelianTensor.lean) · 76 public theorems · 17 definitions · 1,450 lines

This module develops the **Brown–Loday non-abelian tensor product** $H \otimes K$ of two groups acting compatibly on one another by automorphisms:

- **Compatible action pairs** (`Group.IsCompatibleActionPair`): given homomorphisms $\varphi : H \to_* \mathrm{MulAut}(K)$ and $\psi : K \to_* \mathrm{MulAut}(H)$, compatibility requires $\psi(\varphi(h_1)(k))(h_1 h_2 h_1^{-1}) = h_1\,\psi(k)(h_2)\,h_1^{-1}$ and $\varphi(\psi(k_1)(h))(k_1 k_2 k_1^{-1}) = k_1\,\varphi(h)(k_2)\,k_1^{-1}$.
- **Universal group presentation** (`Group.IsNonabelianTensorMap`, `Group.NonabelianTensorProduct`, `Group.NonabelianTensorProduct.tprod`, `Group.NonabelianTensorProduct.lift`, `Group.NonabelianTensorProduct.liftEquiv`): quotient of $\mathrm{FreeGroup}(H \times K)$ by the normal closure of the left and right crossed-multiplicativity relators, representing crossed-multiplicative pairings $H \to K \to Q$ by group homomorphisms out of $H \otimes K$.
- **Actions, boundaries, and Brown–Loday Peiffer identities** (`Group.NonabelianTensorProduct.actionLeft`, `Group.NonabelianTensorProduct.actionRight`, `Group.NonabelianTensorProduct.boundaryLeft`, `Group.NonabelianTensorProduct.boundaryRight`, `Group.NonabelianTensorProduct.peiffer_actionLeft_boundaryLeft`, `Group.NonabelianTensorProduct.peiffer_actionRight_boundaryRight`, `Group.NonabelianTensorProduct.tprod_boundaryLeft`, `Group.NonabelianTensorProduct.tprod_boundaryRight`): crossed-module structures on both boundaries, centrality of their kernels, and centralizer multiplicativity on stabilizers.
- **Ellis finiteness and trivial-action tensor identification** (`Group.NonabelianTensorProduct.instFinite`, `Group.NonabelianTensorProduct.instCommGroupOfTrivial`, `Group.NonabelianTensorProduct.trivialMulEquivTensorProduct`): finiteness of $H \otimes K$ for finite $H, K$, and $H \otimes K \simeq_* \mathrm{Multiplicative}(H^{\mathrm{ab}}_{\mathrm{add}} \otimes_{\mathbb{Z}} K^{\mathrm{ab}}_{\mathrm{add}})$ when $\varphi = 1$ and $\psi = 1$.

**Main declarations**

- `Group.IsCompatibleActionPair`, `Group.IsCompatibleActionPair.symm`, `Group.IsCompatibleActionPair.trivial`, `Group.IsCompatibleActionPair.conj`.
- `Group.IsNonabelianTensorMap`, `Group.NonabelianTensorProduct`, `Group.NonabelianTensorProduct.tprod`, `Group.NonabelianTensorProduct.lift`, `Group.NonabelianTensorProduct.liftEquiv`, `Group.NonabelianTensorProduct.map`.
- `Group.NonabelianTensorProduct.actionLeft`, `Group.NonabelianTensorProduct.actionRight`, `Group.NonabelianTensorProduct.boundaryLeft`, `Group.NonabelianTensorProduct.boundaryRight`, `Group.NonabelianTensorProduct.peiffer_actionLeft_boundaryLeft`, `Group.NonabelianTensorProduct.peiffer_actionRight_boundaryRight`, `Group.NonabelianTensorProduct.ker_boundaryLeft_le_center`, `Group.NonabelianTensorProduct.ker_boundaryRight_le_center`, `Group.NonabelianTensorProduct.tprod_boundaryLeft`, `Group.NonabelianTensorProduct.tprod_boundaryRight`, `Group.NonabelianTensorProduct.tprod_mul_right_of_fix`, `Group.NonabelianTensorProduct.tprod_mul_left_of_fix`.
- `Group.NonabelianTensorProduct.instFinite`, `Group.NonabelianTensorProduct.instCommGroupOfTrivial`, `Group.NonabelianTensorProduct.trivialMulEquivTensorProduct`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Brown, Johnson & Robertson 1987](https://doi.org/10.1016/0021-8693(87)90248-1), *Some computations of non-abelian tensor products of groups*; [Ellis 1987](https://doi.org/10.1017/s0017089500006637), *Non-abelian exterior products of groups and exact sequences in the homology of groups*


### Non-Abelian Tensor Square Modulo $q$: Presentation and Structural Identities

`PaperLib.GroupTheory.ExteriorPower.NonabelianTensorMod.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/NonabelianTensorMod/Basic.lean) · 95 public theorems · 15 definitions · 1,353 lines

This module develops the presentation, universal property, functoriality, conjugation action, canonical boundary homomorphism $\eta_{\mathrm{pre}} : G \otimes^q G \to_* G$, central normal subgroups $\nabla^q(G)$ and $\Delta^q(G)$, and crossed-module structure of the **non-abelian tensor square modulo $q$** (`NonabelianTensorSquareMod q G`) for an arbitrary group $G$ and $q \in \mathbb{N}$.

**Main declarations**

- `nonabelianTensorModRelSet`, `nonabelianTensorModRelSubgroup`, `NonabelianTensorSquareMod`, `mkTensorModHom`, `tensorMod`, `diagMod`: presentation of $G \otimes^q G$ with generators $g \otimes^q h$ and $\{g\}$.
- `IsTensorModHom`, `liftTensorMod`, `tensorMod_hom_ext`, `tensorSquareMod_subgroup_eq_top`: universal property and subgroup-generation principle.
- `mapTensorMod`, `mapEquivTensorMod`, `conjAutTensorMod`, `instMulDistribMulActionTensorSquareMod`, `etaPre`: functoriality, conjugation action, and boundary map $\eta_{\mathrm{pre}}$.
- `nablaMod`, `deltaMod`, `tensorMod_peiffer`, `tensorMod_commutator_right`, `tensorMod_commutator_left`, `tensorMod_commutator_self`, `nablaMod_le_center`, `deltaMod_le_nablaMod`, `exponent_nablaMod_dvd`, `symmProdHom`, `tensorMod_commutator_mem_eq_one`, `diagMod_mul_of_odd_of_commute`, `smul_diagMod_eq`, `instIsCrossedModuleEtaPre`: structural identities and crossed-module structure on `etaPre q G`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Conduché & Rodríguez-Fernández 1992](https://doi.org/10.1016/0022-4049(92)90092-t), *Non-abelian tensor and exterior products modulo q and universal q-central relative extensions*; [Ellis 1995](https://doi.org/10.1112/jlms/51.2.243), *Tensor Products and q-Crossed Modules*; [Rocco 1991](https://doi.org/10.1007/bf01244898), *On a construction related to the non-abelian tensor square of a group*


### Non-Abelian Exterior Square Modulo $q$, Centers, Quotient Invariance, and Abelian Case

`PaperLib.GroupTheory.ExteriorPower.NonabelianTensorMod.Exterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/NonabelianTensorMod/Exterior.lean) · 98 public theorems · 15 definitions · 1,205 lines

This module builds on `PaperLib.GroupTheory.ExteriorPower.NonabelianTensorMod.Basic` to develop the Brown–Loday–Conduché–Rodríguez-Fernández **non-abelian exterior square modulo $q$** ($G \wedge^q G$, `NonabelianExteriorSquareMod q G`) for a group $G$ and $q \in \mathbb{N}$:

1. **Universal presentation of $G \wedge^q G$**: defined as the quotient $(G \otimes^q G) / \nabla^q(G)$ with generators `wedgeMod q g h` and `diagWedgeMod q g`, universal property `IsExteriorModHom` / `liftExteriorMod` / `exteriorMod_hom_ext`, functoriality `mapExteriorMod` and `mapEquivExteriorMod`, conjugation action `conjAutExteriorMod`, integer power laws `diagWedgeMod_inv` and `diagWedgeMod_zpow`, and the $q = 0$ identification `mulEquivNonabelianExteriorSquare`.
2. **Crossed-module boundary, $q$-Schur multiplier, centers, and quotient invariance**: canonical crossed module `etaHom : NonabelianExteriorSquareMod q G →* G` (`range_etaHom`, `etaHom_zero_comp`, `instIsCrossedModuleEtaHom`), $q$-Schur multiplier `schurMultiplierMod`, $q$-exterior center `exteriorQCenter` and $q$-power exterior center `exteriorQPowerCenter` with isomorphism invariance, and quotient invariance `exteriorSquareModQuotientMulEquiv` whenever $A \le E^{\wedge, q}(G)$.
3. **Abelian groups and separation witnesses**: commutativity `instIsMulCommutative_tensorSquareMod_of_commGroup` and finite generation `instFG_tensorSquareMod_of_commGroup_of_fg` of $A \otimes^q A$, plus non-triviality and separation witnesses on `Equiv.Perm (Fin 3)` and `Multiplicative (ZMod 4)`.

**Main declarations**

- `NonabelianExteriorSquareMod`, `mkExteriorModHom`, `wedgeMod`, `diagWedgeMod`, `exteriorSquareMod_subgroup_eq_top`.
- `IsExteriorModHom`, `liftExteriorMod`, `exteriorMod_hom_ext`, `mapExteriorMod`, `mapEquivExteriorMod`, `conjAutExteriorMod`, `mulEquivNonabelianExteriorSquare`.
- `etaHom`, `range_etaHom`, `etaHom_zero_comp`, `instIsCrossedModuleEtaHom`, `schurMultiplierMod`, `schurMultiplierMod_le_center`.
- `exteriorQCenter`, `exteriorQPowerCenter`, `exteriorSquareModQuotientMulEquiv`.
- `instIsMulCommutative_tensorSquareMod_of_commGroup`, `instFG_tensorSquareMod_of_commGroup_of_fg`.
- `exists_isTensorModHom`, `exists_not_isTensorModHom`, `wedgeMod_swap_fin3_ne_one`, `diagWedgeMod_two_ofAdd_one_ne_one`, `subsingleton_exteriorSquareMod_zero_of_isCyclic`, `exteriorQCenter_two_zmod4_eq_top`, `exteriorQPowerCenter_two_zmod4_ne_top`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Beyl & Tappe 1982](https://doi.org/10.1007/bfb0067022), *Group Extensions, Representations, and the Schur Multiplicator*; [Conduché & Rodríguez-Fernández 1992](https://doi.org/10.1016/0022-4049(92)90092-t), *Non-abelian tensor and exterior products modulo q and universal q-central relative extensions*; [Ellis 1995](https://doi.org/10.1112/jlms/51.2.243), *Tensor Products and q-Crossed Modules*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*


### The Non-Abelian Tensor Square of a Group

`PaperLib.GroupTheory.ExteriorPower.NonabelianTensorSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/NonabelianTensorSquare.lean) · 70 public theorems · 22 definitions · 1,293 lines

This module constructs the **Brown–Loday–Johnson–Robertson non-abelian tensor square** $G \otimes G$ of an arbitrary group $G$, obtained from `NonabelianExteriorSquare` by omitting the diagonal relators $g \otimes g = 1$:

1. **Crossed-bilinear maps and universal presentation** (`IsCrossedBilinear`, `NonabelianTensorSquare`, `NonabelianTensorSquare.tprod`, `NonabelianTensorSquare.lift`, `NonabelianTensorSquare.liftEquiv`): universal group presentation $\mathrm{FreeGroup}(G \times G) / N_{\otimes}(G)$, functoriality `map`/`mapEquiv`, conjugation automorphisms `conjAut`, and commutator homomorphism $\kappa_G : G \otimes G \to_* G$ with image $[G, G]$.
2. **Crossed-module structure, swap involution, and Brown–Johnson–Robertson calculus**: $\kappa_G : G \otimes G \to_* G$ is a crossed module with $J_2(G) := \ker(\kappa_G) \le Z(G \otimes G)$, the swap involution `swapAut` sending $g \otimes h \mapsto (h \otimes g)^{-1}$ gives $g \otimes h = 1 \iff h \otimes g = 1$, and the BJR identities $[x, h] \otimes y = (x \otimes h)(y \cdot (x \otimes h)^{-1})$, $y \otimes [x, h] = (y \cdot (x \otimes h))(x \otimes h)^{-1}$, $y \cdot (x \otimes x) = x \otimes x$, $[u, v] = \kappa_G(u) \otimes \kappa_G(v)$, and commuting-power multiplicativity $(x^m) \otimes (y^n) = (x \otimes y)^{mn}$ hold unconditionally.
3. **Diagonal subgroup $\nabla(G)$, exterior quotient, finiteness, and commutative equivalence**: $\nabla(G) := \langle g \otimes g \mid g \in G \rangle \le Z(G \otimes G)$ satisfies $(G \otimes G) / \nabla(G) \simeq_* G \wedge G$; if $N \trianglelefteq G$ satisfies $n \otimes g = 1$ for all $n \in N, g \in G$ then $G \otimes G \to (G/N) \otimes (G/N)$ is an isomorphism; for perfect $G$, $\nabla(G) = 1$, $G \otimes G \simeq_* G \wedge G$, and $\kappa_G$ is a universal central extension; for finite $G$, $G \otimes G$ is finite of order $|G \wedge G| \cdot |\nabla(G)|$; and for commutative $G$, $G \otimes G$ is commutative and isomorphic to $G_{\mathrm{add}} \otimes_{\mathbb{Z}} G_{\mathrm{add}}$.

**Main declarations**

- `IsCrossedBilinear`, `IsCrossedAlternating.isCrossedBilinear`, `NonabelianTensorSquare`, `NonabelianTensorSquare.tprod`, `NonabelianTensorSquare.lift`, `NonabelianTensorSquare.liftEquiv`, `NonabelianTensorSquare.map`, `NonabelianTensorSquare.mapEquiv`, `NonabelianTensorSquare.conjAut`, `NonabelianTensorSquare.commutatorHom`.
- `NonabelianTensorSquare.instIsCrossedModuleCommutatorHom`, `NonabelianTensorSquare.ker_commutatorHom_le_center`, `NonabelianTensorSquare.swapAut`, `NonabelianTensorSquare.tprod_eq_one_iff_swap`, `NonabelianTensorSquare.tprod_commutatorElement_left`, `NonabelianTensorSquare.tprod_commutatorElement_right`, `NonabelianTensorSquare.commutatorElement_tprod_tprod`, `NonabelianTensorSquare.tprod_commutatorHom_eq_commutatorElement`, `NonabelianTensorSquare.tprod_self_mem_commutator_eq_one`, `NonabelianTensorSquare.tprod_zpow_zpow_of_commute`.
- `NonabelianTensorSquare.nablaSubgroup`, `NonabelianTensorSquare.quotientNablaEquivExteriorSquare`, `NonabelianTensorSquare.ker_map_quotientMk_of_forall_tprod_eq_one`, `NonabelianTensorSquare.nablaSubgroup_eq_bot_of_isPerfect`, `NonabelianTensorSquare.isUniversalCentralExtension_commutatorHom`, `NonabelianTensorSquare.instFinite`, `NonabelianTensorSquare.natCard_eq_mul_nablaSubgroup`, `NonabelianTensorSquare.mulEquivTensorProduct`, `NonabelianTensorSquare.addEquivTensorProduct`.

**Sources**: [Karpilovsky 1987](https://openalex.org/W631147175), *The Schur Multiplier*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*; [Brown, Johnson & Robertson 1987](https://doi.org/10.1016/0021-8693(87)90248-1), *Some computations of non-abelian tensor products of groups*; [Rocco 1991](https://doi.org/10.1007/bf01244898), *On a construction related to the non-abelian tensor square of a group*; [Blyth, Fumagalli & Morigi 2010](https://doi.org/10.1515/jgt.2009.032), *Some structural results on the non-abelian tensor square of groups*


### Exterior Multiplication Pairings and Abelianization Comparisons

`PaperLib.GroupTheory.ExteriorPower.Pairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/Pairing.lean) · 17 public theorems · 4 definitions · 366 lines

This module connects the multiplicative exterior powers $\Lambda^2 G$ (`Wedge2 G`) and $\Lambda^3 G$ (`Wedge3 G`) of commutative groups with graded exterior-algebra multiplication and compares the Miller–Brown–Loday non-abelian exterior square $G \wedge G$ (`NonabelianExteriorSquare G`) with $\Lambda^2(G^{\mathrm{ab}})$:

1. **Exterior multiplication pairing** (`wedge2Wedge1`): for a commutative group $G$, the pure triple assignment $(u, v) \mapsto (w \mapsto u \wedge v \wedge w)$ descends to a canonical additive homomorphism $\Lambda^2 G \to+ (\mathrm{Additive}(G) \to+ \Lambda^3 G)$ that is natural with respect to group homomorphisms (`Wedge3.map_wedge2Wedge1`) and intertwines under `Wedge2.equivExteriorPower` and `Wedge3.equivExteriorPower` with the $\mathbb{Z}$-module graded exterior product `exteriorPower.wedge ℤ (Additive G) 2 1` (`Wedge3.equivExteriorPower_wedge2Wedge1`).
2. **Abelianization comparison** (`NonabelianExteriorSquare.toWedge2Abelianization`): for an arbitrary group $G$, projecting factors to $G^{\mathrm{ab}}$ induces a canonical surjective group homomorphism $G \wedge G \twoheadrightarrow \mathrm{Multiplicative}(\Lambda^2 G^{\mathrm{ab}})$ that is natural with respect to `Abelianization.map`, annihilates every conjugate pair $g \wedge (z g z^{-1})$ (`NonabelianExteriorSquare.toWedge2Abelianization_wedge_conj_eq_one`), and fails to be injective on $S_3 = \mathrm{Perm}(\mathrm{Fin}\, 3)$ (`NonabelianExteriorSquare.not_injective_toWedge2Abelianization_permFin3`).
3. **Commutative equivalence** (`NonabelianExteriorSquare.mulEquivWedge2`, `NonabelianExteriorSquare.addEquivWedge2`): when $G$ is commutative, $G \wedge G$ is canonically isomorphic to $\Lambda^2 G$ both multiplicatively and additively.

**Main declarations**

- `wedge2Wedge1`, `wedge2Wedge1_wedge2`, `wedge2Wedge1_wedge2_apply`, `Wedge3.map_wedge2Wedge1`, `Wedge3.equivExteriorPower_wedge2Wedge1`: exterior multiplication pairing $\Lambda^2 G \to+ (\mathrm{Additive}(G) \to+ \Lambda^3 G)$, functorial naturality, and compatibility with `exteriorPower.wedge`.
- `NonabelianExteriorSquare.isCrossedAlternating_wedge2_abelianization`, `NonabelianExteriorSquare.toWedge2Abelianization`, `NonabelianExteriorSquare.map_toWedge2Abelianization`, `NonabelianExteriorSquare.toWedge2Abelianization_surjective`, `NonabelianExteriorSquare.toWedge2Abelianization_wedge_conj_eq_one`: canonical surjective comparison $G \wedge G \twoheadrightarrow \Lambda^2(G^{\mathrm{ab}})$ and conjugate annihilation.
- `NonabelianExteriorSquare.toWedge2Abelianization_wedge_swap_fin3`, `NonabelianExteriorSquare.not_injective_toWedge2Abelianization_permFin3`: explicit nontrivial kernel witness on $\mathrm{Perm}(\mathrm{Fin}\, 3)$.
- `NonabelianExteriorSquare.mulEquivWedge2`, `NonabelianExteriorSquare.addEquivWedge2`: canonical multiplicative and additive isomorphisms between $G \wedge G$ and $\Lambda^2 G$ for commutative groups.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*; [Brown & Loday 1987](https://doi.org/10.1016/0040-9383(87)90004-8), *Van Kampen theorems for diagrams of spaces*


### Multiplicative Second Exterior Powers of Commutative Groups

`PaperLib.GroupTheory.ExteriorPower.Wedge2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/Wedge2.lean) · 65 public theorems · 15 definitions · 792 lines

This module constructs the universal alternating multiplicative second exterior power $\Lambda^2 G$ (`Wedge2 G`) of a commutative group $G$, its unit-group specialization $\Lambda^2 A^\times$ (`UnitWedge2 A`) for a commutative monoid $A$, and its canonical additive group isomorphism with the $\mathbb{Z}$-module second exterior power $\bigwedge^2_{\mathbb{Z}} G_{\mathrm{add}}$:

- Alternating multiplicatively bilinear maps (`IsAlternatingMulBilinear`) from a multiplicative commutative group $G$ into an additive commutative group $M$, together with their identity, inversion, skew-symmetry, and integer-power laws (`IsAlternatingMulBilinear.map_one_left`, `IsAlternatingMulBilinear.map_inv_left`, `IsAlternatingMulBilinear.map_swap`, `IsAlternatingMulBilinear.map_zpow_left`).
- The universal quotient `Wedge2 G`, pure exterior wedges `Wedge2.wedge2` (`wedge2`), universal lifting (`Wedge2.lift`, `Wedge2.lift_unique`, `Wedge2.liftEquiv`), and homomorphism extensionality (`Wedge2.hom_ext`, `Wedge2.hom_eq_iff`).
- Functorial pushforwards along monoid homomorphisms (`Wedge2.map`), surjectivity preservation (`Wedge2.map_surjective`), induced additive equivalences (`Wedge2.mapEquiv`), unit-group pushforwards along semiring homomorphisms (`mapWedge2`), and vanishing on cyclic groups (`wedge2_eq_zero_of_isCyclic`, `Wedge2.subsingleton_of_isCyclic`).
- The $2 \times 2$ integer determinant witness on $\mathbb{Z}^2$ (`detMulBilinearWitness`), separation and nontriviality witnesses (`exists_isAlternatingMulBilinear`, `not_isAlternatingMulBilinear_const_one`, `exists_not_isAlternatingMulBilinear`, `wedge2_basis_ne_zero`, `Wedge2.instNontrivialIntProd`), and the natural additive isomorphism `Wedge2.equivExteriorPower` between `Wedge2 G` and `⋀[ℤ]^2 (Additive G)` (`Wedge2.equivExteriorPower_map`).

**Main declarations**

- `IsAlternatingMulBilinear`: predicate for alternating multiplicatively bilinear maps `G → G → M`.
- `Wedge2`, `UnitWedge2`, `Wedge2.wedge2`: the multiplicative second exterior power $\Lambda^2 G$, its unit specialization $\Lambda^2 A^\times$, and the pure exterior product $u \wedge v$.
- `Wedge2.lift`, `Wedge2.liftEquiv`, `Wedge2.hom_ext`: universal property and extensionality of $\Lambda^2 G$.
- `Wedge2.map`, `Wedge2.map_surjective`, `Wedge2.mapEquiv`, `mapWedge2`: functoriality of $\Lambda^2 G$ and $\Lambda^2 A^\times$.
- `wedge2_eq_zero_of_isCyclic`, `Wedge2.subsingleton_of_isCyclic`: vanishing of $\Lambda^2 G$ for cyclic groups.
- `detMulBilinearWitness`, `Wedge2.instNontrivialIntProd`: $2 \times 2$ determinant witness and nontriviality of $\Lambda^2(\mathbb{Z}^2)$.
- `IsAlternatingMulBilinear.toAlternatingMap`, `Wedge2.equivExteriorPower`, `Wedge2.equivExteriorPower_map`: natural isomorphism $\Lambda^2 G \simeq+ \bigwedge^2_{\mathbb{Z}} G_{\mathrm{add}}$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Miller 1952](https://doi.org/10.1090/s0002-9939-1952-0049191-5), *The Second Homology Group of a Group; Relations among Commutators*


### Multiplicative Third Exterior Powers of Commutative Groups

`PaperLib.GroupTheory.ExteriorPower.Wedge3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/ExteriorPower/Wedge3.lean) · 80 public theorems · 16 definitions · 889 lines

This module constructs the universal alternating multiplicative third exterior power $\Lambda^3 G$ (`Wedge3 G`) of a commutative group $G$, its unit-group specialization `UnitWedge3 A` for a commutative monoid $A$, and its canonical additive group isomorphism with the third $\mathbb{Z}$-module exterior power $\bigwedge^3_{\mathbb{Z}} G_{\mathrm{add}}$ of the underlying additive group `Additive G`:

1. **Alternating multiplicatively trilinear maps**: the predicate `IsAlternatingMulTrilinear` on ternary maps $f : G \to G \to G \to M$ into an additive commutative group $M$, together with slotwise identity, inversion, transposition, and integer-power consequences.
2. **Universal quotient and triple exterior product**: the relation set `wedge3RelSet`, relation subgroup `wedge3RelSubgroup`, quotient group `Wedge3 G`, pure triple wedge `Wedge3.wedge3` (`wedge3`), universal lift `Wedge3.lift`, extensionality `Wedge3.hom_ext`, and universal equivalence `Wedge3.liftEquiv`.
3. **Functoriality and cyclic vanishing**: functorial pushforwards `Wedge3.map`, `Wedge3.mapEquiv`, and `mapWedge3`, preservation of surjectivity `Wedge3.map_surjective`, and vanishing of `Wedge3 G` whenever $G$ is cyclic (`wedge3_eq_zero_of_isCyclic`, `Wedge3.subsingleton_of_isCyclic`).
4. **Determinant witnesses and exterior-power isomorphism**: the $3 \times 3$ integer determinant witness `detMulTrilinearWitness` proving nontriviality of `Wedge3 (Multiplicative (ℤ × ℤ × ℤ))`, the correspondence `IsAlternatingMulTrilinear.toAlternatingMap` / `isAlternatingMulTrilinear_of_alternatingMap`, and the natural additive isomorphism `Wedge3.equivExteriorPower : Wedge3 G ≃+ ⋀[ℤ]^3 (Additive G)`.

**Main declarations**

- `IsAlternatingMulTrilinear`, `isAlternatingMulTrilinear_def`, `isAlternatingMulTrilinear_iff`: alternating multiplicatively trilinear ternary maps and slotwise algebraic consequences.
- `wedge3RelSet`, `wedge3RelSubgroup`, `Wedge3`, `Wedge3.mkHom`, `UnitWedge3`, `Wedge3.wedge3`: construction of $\Lambda^3 G$, $\Lambda^3 A^\times$, and pure triple exterior products.
- `Wedge3.lift`, `Wedge3.hom_ext`, `Wedge3.hom_eq_iff`, `Wedge3.lift_unique`, `Wedge3.liftEquiv`: universal property and extensionality of $\Lambda^3 G$.
- `Wedge3.map`, `Wedge3.map_surjective`, `Wedge3.mapEquiv`, `mapWedge3`, `wedge3_eq_zero_of_isCyclic`, `Wedge3.subsingleton_of_isCyclic`: functoriality and cyclic vanishing.
- `detMulTrilinearWitness`, `wedge3_basis_ne_zero`, `Wedge3.instNontrivialIntProd`, `IsAlternatingMulTrilinear.toAlternatingMap`, `isAlternatingMulTrilinear_of_alternatingMap`, `Wedge3.equivExteriorPower`, `Wedge3.equivExteriorPower_map`: nontriviality witnesses and natural isomorphism with $\bigwedge^3_{\mathbb{Z}} G_{\mathrm{add}}$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


