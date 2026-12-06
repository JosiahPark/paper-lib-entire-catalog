# Burnside Ring

Area `PaperLib.RepresentationTheory.BurnsideRing` of DeepMind's PaperLib: 18 modules, 893 public theorems, 296 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdicCompletion` | 33 | $\ker(\varepsilon)$-Adic Completion of Augmented Rings and the Burnside Ring |
| `ArtinBasis` | 42 | Cyclic Orbit Types and Artin's Induction Basis for Rational Representation Rings |
| `BifreeBiset` | 90 | Bifree Bisets and Bouc's Classification |
| `BisetCategory` | 79 | The Biset Grothendieck Group, Elementary Bisets, and Bouc's Decomposition Lemma |
| `BurnsideGreenFunctor` | 13 | The Burnside Green Biset Functor |
| `BurnsideModule` | 103 | The Burnside Module, Mark Homomorphisms, and Downward Recurrence Reconstruction |
| `DoubleBurnside` | 71 | Double Burnside Modules, Bifree Subgroups, and Opposite Biset Duality |
| `Fibered/Defs` | 49 | The Fibered Burnside Algebra and Double-Coset Multiplication |
| `Fibered/FiberedGSet` | 28 | Fibered $G$-Sets and the Orbit-Stabilizer Correspondence |
| `Fibered/Subcharacter` | 40 | Subcharacters and Conjugation Orbits |
| `GhostMarkDressTambara/BurnsideGreenBox` | 10 | Mackey Pairings and the Day-Convolution Box Product |
| `GreenBisetFunctor` | 51 | Biset Functors and Bouc's Green Biset Functors |
| `MappingTelescope` | 44 | Prime-Localized Rationals, Mapping Telescopes, and $p$-Adic Completion Non-Isomorphism |
| `Multiplication` | 35 | Burnside Ring Multiplication, Commutative Ring Structure, and Structure Constants |
| `OrbitType` | 68 | Subgroup Conjugacy, Weyl Groups, Orbit Types, and Isotropy Stratification |
| `RelativeBurnside` | 41 | Relative Burnside Modules, Functorial Operations, and Relative Brauer Relations |
| `RomeroGreenFunctor` | 54 | Romero's Green Biset Functors and Equivalence with Bouc's Formulation |
| `TableOfMarks` | 42 | Subgroup Fixed-Point Sets and the Table of Marks |

### $\ker(\varepsilon)$-Adic Completion of Augmented Rings and the Burnside Ring

`PaperLib.RepresentationTheory.BurnsideRing.AdicCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/AdicCompletion.lean) · 33 public theorems · 10 definitions · 445 lines

This module develops the $\ker(\varepsilon)$-adic completion of a commutative ring $B$ equipped with a ring homomorphism $\varepsilon : B \to+* A$ into a semiring $A$, together with its specialization to the Burnside ring $A(G)$ of a finite group $G$ at the augmentation ideal $I(G) = \ker(\Phi_{\{1\}})$:

1. **Levelwise $\ker(\varepsilon)$-adic quotients and transitions (`RingHom.AdicQuotient`, `RingHom.adicTransition`)**: the quotient rings $B / \ker(\varepsilon)^n$ and canonical transition ring homomorphisms $\pi_{m, n} : B / \ker(\varepsilon)^n \to+* B / \ker(\varepsilon)^m$ ($m \le n$), satisfying $\pi_{n, n} = \mathrm{id}$ and $\pi_{k, m} \circ \pi_{m, n} = \pi_{k, n}$.
2. **Coherent-sequence $\ker(\varepsilon)$-adic completion (`RingHom.AdicCompletion`, `RingHom.toAdicCompletion`, `RingHom.adicCompletionRingEquiv`)**: the subring of coherent sequences in $\prod_{n \in \mathbb{N}} B / \ker(\varepsilon)^n$, the canonical completion ring homomorphism $j_\varepsilon : B \to+* \widehat{B}_{\ker(\varepsilon)}$ with kernel $\bigcap_{n \in \mathbb{N}} \ker(\varepsilon)^n$, and the canonical ring isomorphism identifying `RingHom.AdicCompletion ε` with Mathlib's module-theoretic `AdicCompletion (RingHom.ker ε) B`.
3. **Burnside augmentation ideal and $I(G)$-adic completion (`BurnsideRing.augmentationIdeal`, `BurnsideRing.AdicCompletion`, `BurnsideRing.adicCompletionRingEquiv`)**: the augmentation ideal $I(G) = \ker(\Phi_{\{1\}}) \trianglelefteq A(G)$, properness $I(G) \ne \top$, non-vanishing $I(G) \ne \bot$ on nontrivial finite groups, the $I(G)$-adic completion $\widehat{A(G)}_{I(G)}$ with kernel $\bigcap_{n \in \mathbb{N}} I(G)^n$, and the canonical ring isomorphism with `_root_.AdicCompletion (BurnsideRing.augmentationIdeal G) (BurnsideRing G)`.

**Main declarations**

- `RingHom.AdicQuotient`, `RingHom.adicTransition`, `RingHom.adicTransition_refl`, `RingHom.adicTransition_comp`: levelwise $\ker(\varepsilon)$-power quotients and coherent transition ring homomorphisms.
- `RingHom.AdicCompletion`, `RingHom.toAdicCompletion`, `RingHom.ker_toAdicCompletion_eq_iInf`: the $\ker(\varepsilon)$-adic completion subring, canonical completion homomorphism, and intersection-of-powers kernel formula.
- `RingHom.adicQuotientRingEquiv`, `RingHom.adicCompletionRingEquiv`, `RingHom.adicCompletionRingEquiv_toAdicCompletion`: levelwise and global ring isomorphisms with `_root_.AdicCompletion (RingHom.ker ε) B` compatible with the canonical completion maps.
- `BurnsideRing.augmentationIdeal`, `BurnsideRing.augmentationIdeal_ne_top`, `BurnsideRing.augmentationIdeal_ne_bot`, `BurnsideRing.AdicCompletion`, `BurnsideRing.toAdicCompletion`, `BurnsideRing.ker_toAdicCompletion_eq_iInf`, `BurnsideRing.adicCompletionRingEquiv`: Burnside augmentation ideal $I(G)$ and $I(G)$-adic completion of $A(G)$.

**Literature-linked results**

- *theorem, exact match* — Defines the ker(epsilon)-adic completion of an augmented commutative ring and specializes it to the augmentation ideal of the Burnside ring A(G). (4 declarations; Dieck 1987; Laitinen 1979; Carlsson 1984)
- *theorem, exact match* — Proves universal properties of the augmentation-adic completion of A(G) and identifies the completion map kernel with the intersection of ideal powers. (3 declarations; Dieck 1987; Laitinen 1979; Carlsson 1984)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Laitinen 1979](https://doi.org/10.7146/math.scand.a-11795), *On the Burnside ring and stable cohomotopy of a finite group.*; [Carlsson 1984](https://doi.org/10.2307/2006940), *Equivariant Stable Homotopy and Segal's Burnside Ring Conjecture*


### Cyclic Orbit Types and Artin's Induction Basis for Rational Representation Rings

`PaperLib.RepresentationTheory.BurnsideRing.ArtinBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/ArtinBasis.lean) · 42 public theorems · 11 definitions · 674 lines

This module partitions the orbit types $\Phi(\Gamma)$ of a group $\Gamma$ into cyclic and non-cyclic orbit types, constructs the cyclic evaluation map on $R_{\mathbb{Q}}(\Gamma)$, proves that $R_{\mathbb{Q}}(\Gamma)$ is a free finite-rank $\mathbb{Z}$-module for finite $\Gamma$, establishes Artin's induction basis theorem for $\mathbb{Q} \otimes_{\mathbb{Z}} R_{\mathbb{Q}}(\Gamma)$ via $\mathrm{Ind}_C^\Gamma(1_C)$ over $(C) \in \Phi_{\mathrm{cyc}}(\Gamma)$, and deduces $\mathrm{rank}_{\mathbb{Z}}(R_{\mathbb{Q}}(\Gamma)) = |\Phi_{\mathrm{cyc}}(\Gamma)|$ with Klein four-group witnesses.

**Main declarations**

- `OrbitType.IsCyclicOrbitType`, `OrbitType.CyclicOrbitType`, `OrbitType.NonCyclicOrbitType`, `OrbitType.card_cyclicOrbitType_add_nonCyclicOrbitType`: cyclic/non-cyclic orbit types and partition identity.
- `OrbitType.equivSubgroup`, `OrbitType.cyclicOrbitTypeEquiv`, `OrbitType.nonCyclicOrbitTypeEquiv`, `OrbitType.card_orbitType_eq_card_subgroup`, `OrbitType.card_cyclicOrbitType_eq_card_cyclicSubgroup`, `OrbitType.card_nonCyclicOrbitType_eq_card_nonCyclicSubgroup`: commutative-group identifications.
- `TauCeti.repRingCyclicEval`, `TauCeti.repRingCyclicEval_injective`, `TauCeti.instModuleFiniteIntRepRingRat`, `TauCeti.instIsTorsionFreeIntRepRingRat`, `TauCeti.instModuleFreeIntRepRingRat`: cyclic evaluation and free finite-rank $\mathbb{Z}$-module structure on `TauCeti.repRing ℚ Γ`.
- `TauCeti.artinGenerator`, `TauCeti.artinGenerator_mk`, `TauCeti.repRingCyclicEval_artinGenerator`, `TauCeti.repRingCyclicEvalRat`, `TauCeti.repRingCyclicEvalEquiv`, `TauCeti.artinCyclicBasis`, `TauCeti.finrank_repRing_rat`, `TauCeti.finrank_repRing_rat_of_commGroup`, `TauCeti.finrank_repRing_rat_kleinFour`, `TauCeti.not_isCyclic_kleinFour`, `TauCeti.card_nonCyclicOrbitType_kleinFour_pos`: Artin's basis, rank formula, and witnesses.

**Literature-linked results**

- *theorem, exact match* — Defines cyclic orbit types, Artin induction generators in R(G), and the rational mark-on-cyclic evaluation equivalence. (5 declarations; Artin 1931; Serre 1977; Curtis & Reiner 1981)
- *theorem, exact match* — Proves Artin's induction theorem that rational characters of cyclic subgroups form a Q-basis of Q tensor R(G). (5 declarations; Artin 1931; Serre 1977)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, With Applications to Finite Groups and Orders, Vol. I*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Artin 1931](https://doi.org/10.1515/crll.1931.164.1), *Die gruppentheoretische Struktur der Diskriminanten algebraischer Zahlkörper.*


### Bifree Bisets and Bouc's Classification

`PaperLib.RepresentationTheory.BurnsideRing.BifreeBiset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/BifreeBiset.lean) · 90 public theorems · 23 definitions · 1,030 lines

This module formalizes $(T, S)$-bisets, opposite bisets $U^{\mathrm{op}}$, amalgamated biset products $U \times_S V$, standard transitive bifree bisets $T \times_{(P, \varphi)} S$, twisted diagonal subgroups $\Delta(P, \varphi) \le T \times S$, and Bouc's classification of transitive bifree bisets up to $(T, S)$-equivariant bijection.

**Main declarations**

- `MulAction.IsLeftFreeBiset`, `MulAction.IsRightFreeBiset`, `MulAction.IsBifreeBiset`, `MulAction.IsTransitiveBiset`, `MulAction.bisetProdSMul`, `MulAction.IsBisetEquiv`, `MulAction.OppositeBiset`: freeness, transitivity, associated left $(T \times S)$-action, equivariant bijections, and opposite bisets.
- `MulAction.AmalgamatedBisetRel`, `MulAction.amalgamatedBisetSetoid`, `MulAction.AmalgamatedBiset`, `MulAction.TransitiveBifreeRel`, `MulAction.transitiveBifreeSetoid`, `MulAction.TransitiveBifreeBiset`: amalgamated biset products and standard transitive bifree bisets.
- `MulAction.bisetPointStabilizer`, `MulAction.twistedDiagonalSubgroup`, `MulAction.twistedDiagonalEquiv`, `MulAction.boucSubgroup`, `MulAction.boucHom`, `MulAction.boucEquiv`, `MulAction.bouc_classification`, `MulAction.transitiveBifreeConjEquiv`, `MulAction.exists_isBisetEquiv_transitiveBifreeBiset_iff`, `MulAction.exists_isBisetEquiv_transitiveBifreeBiset_iff_exists_map_conj`: point stabilizers, twisted diagonal subgroups, and Bouc's classification theorem.

**Literature-linked results**

- *theorem, exact match* — Defines left-free, right-free, and bifree (T, S)-bisets, amalgamated biset products, twisted diagonal subgroups, and Bouc's transitive biset equivalence. (6 declarations; Bouc 2010; Barker 2008)
- *theorem, exact match* — Proves Bouc's classification of transitive bifree (T, S)-bisets by conjugacy classes of sections (K, phi : K -> T) / twisted diagonal subgroups. (4 declarations; Bouc 2010)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Barker 2008](https://doi.org/10.1016/j.jalgebra.2007.12.018), *Rhetorical biset functors, rational p-biset functors and their semisimplicity in characteristic zero*


### The Biset Grothendieck Group, Elementary Bisets, and Bouc's Decomposition Lemma

`PaperLib.RepresentationTheory.BurnsideRing.BisetCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/BisetCategory.lean) · 79 public theorems · 36 definitions · 1,477 lines

This module formalizes the biset Grothendieck group $B(H, G)$ of finite $(H, G)$-bisets, bilinear composition via the amalgamated biset product, external Cartesian products of bisets, elementary bisets (restriction, induction, inflation, deflation, and group isomorphism), and Bouc's five-factor decomposition of transitive bisets via Goursat's lemma.

**Main declarations**

- `MulAction.BisetProd`, `MulAction.OfProdSet`, `MulAction.CrossBiset`, `MulAction.RightHomBiset`, `MulAction.LeftHomBiset`, `MulAction.amalgamatedBisetAssocEquiv`: biset carrier adapters and associativity bijection for amalgamated biset products.
- `BurnsideRing.BisetGroup`, `BurnsideRing.BisetGroup.ofBiset`, `BurnsideRing.BisetGroup.comp`, `BurnsideRing.BisetGroup.id`, `BurnsideRing.BisetGroup.cross`: Grothendieck group $B(H, G)$, amalgamated composition, identity bisets, and external Cartesian products.
- `BurnsideRing.rightHomBiset`, `BurnsideRing.leftHomBiset`, `BurnsideRing.resBiset`, `BurnsideRing.indBiset`, `BurnsideRing.infBiset`, `BurnsideRing.defBiset`, `BurnsideRing.isoBiset`: elementary bisets associated to group homomorphisms, subgroups, normal quotients, and group isomorphisms.
- `BurnsideRing.boucFst`, `BurnsideRing.boucSnd`, `BurnsideRing.boucFstKer`, `BurnsideRing.boucSndKer`, `BurnsideRing.boucQuotEquiv`, `BurnsideRing.basis_eq_elementary_comp`, `BurnsideRing.exists_elementary_comp_eq_basis`: Goursat data and Bouc's five-factor decomposition lemma.

**Literature-linked results**

- *theorem, exact match* — Defines the Grothendieck biset group B(H, G), elementary induction/restriction/inflation/deflation/isomorphism bisets, and Bouc's quotient construction. (6 declarations; Bouc 2010)
- *theorem, exact match* — Proves Bouc's decomposition theorem writing every transitive biset basis element as Ind . Inf . Iso . Def . Res. (4 declarations; Bouc 2010)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*


### The Burnside Green Biset Functor

`PaperLib.RepresentationTheory.BurnsideRing.BurnsideGreenFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/BurnsideGreenFunctor.lean) · 13 public theorems · 8 definitions · 713 lines

This module constructs the canonical Burnside biset functor $G \mapsto A(G)$ (`burnsideBisetFunctor`) and Burnside Green biset functor (`burnsideGreenBisetFunctor`) over $\mathbb{Z}$ via the additive identification $B(G, \mathrm{PUnit}) \simeq_+ A(G)$ (`BisetGroup.equivBurnsideRingPUnit`), proves that its induced Romero internal ring structure coincides with the standard Burnside ring product on `BurnsideRing G`, and establishes nontriviality and Frobenius reciprocity witnesses on $S_3$.

**Main declarations**

- `BurnsideRing.BisetGroup.equivBurnsideRingPUnit`: canonical additive isomorphism $B(G, \mathrm{PUnit}) \simeq_+ A(G)$.
- `BurnsideRing.burnsideBisetMap`, `BurnsideRing.burnsideBisetFunctor`: canonical Burnside biset functor $G \mapsto A(G)$ over $\mathbb{Z}$.
- `BurnsideRing.burnsideExternalMul`, `BurnsideRing.burnsideGreenBisetFunctor`: canonical Burnside Green biset functor $G \mapsto A(G)$ over $\mathbb{Z}$.
- `BurnsideRing.burnsideGreenBisetFunctor_toRomero_mul`, `BurnsideRing.burnsideGreenBisetFunctor_toRomero_one`: agreement of the induced Romero ring structure on `burnsideGreenBisetFunctor.toRomero.obj G` with `BurnsideRing G`.
- `BurnsideRing.nontrivial_burnsideGreenBisetFunctor_perm_fin3`, `BurnsideRing.burnsideGreenBisetFunctor_perm_fin3_frobenius`: non-degeneracy and Frobenius reciprocity witnesses on `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Defines the Burnside biset functor B(1, -) = A(-) and equips it with Cartesian external multiplication making it a Green biset functor. (4 declarations; Bouc 2010; Romero 2012)
- *theorem, exact match* — Proves associativity, unitality, and Frobenius/projection compatibility of the Burnside Green biset functor. (4 declarations; Bouc 2010; Romero 2012)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Romero 2012](https://doi.org/10.1016/j.jalgebra.2012.06.009), *Simple modules over Green biset functors*


### The Burnside Module, Mark Homomorphisms, and Downward Recurrence Reconstruction

`PaperLib.RepresentationTheory.BurnsideRing.BurnsideModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/BurnsideModule.lean) · 103 public theorems · 20 definitions · 993 lines

This module develops the subconjugate multiplicity $n(L, H)$ and orbit multiplicity $n_o(X)$ of $G$-sets, fixed-point counting formulas on homogeneous spaces $G/H$ and finite $G$-sets $X$, the Burnside module $A(G) = \bigoplus_{o \in \Phi(G)} \mathbb{Z} \cdot o$ and its finite-Weyl submodule, the mark homomorphisms $\Phi_L : A(G) \to \mathbb{Z}$, upper-triangularity, joint injectivity, downward recurrence reconstruction $\Psi$, and Burnside's mark congruences.

**Main declarations**

- `OrbitType.subconjugateSetEquivOfConj`, `OrbitType.subconjugateCount`, `MulAction.fixedPointsQuotientSigmaEquiv`, `MulAction.card_fixedPointsSet_quotient_eq_subconjugateCount_mul_weylCard`, `OrbitType.subconjugateCount_eq_card_fixedPointsSet_quotient_div_weylCard`: subconjugate multiplicity $n(L, H)$ and homogeneous-space fixed-point formula $|(G/H)^L| = n(L, H) |W(H)|$.
- `MulAction.orbitTypeOfOrbit`, `MulAction.orbitCount`, `MulAction.fixedPointsOrbitFiberEquiv`, `MulAction.card_fixedPointsOrbitFiber`, `MulAction.card_fixedPointsSet_eq_sum_orbitCount`, `MulAction.fixedPointsSetEquivFixedPoints`, `MulAction.card_fixedPointsSet_eq_mark`, `MulAction.orbitTypeMark`: orbit-type multiplicities, orbitwise fixed-point sum, and orbit-type marks.
- `BurnsideRing`, `BurnsideRing.coeff`, `BurnsideRing.basis`, `BurnsideRing.support`, `BurnsideRing.IsSupportedOnFiniteWeyl`, `BurnsideRing.finiteWeylSubmodule`, `BurnsideRing.sum_support_coeff_smul_basis`, `BurnsideRing.sum_coeff_smul_basis`: the Burnside module $A(G)$, standard basis, support, and finite-Weyl submodule.
- `BurnsideRing.mark`, `BurnsideRing.mark_eq_coeff_mul_weylCard_add_sum`, `BurnsideRing.coeff_eq_mark_sub_sum_div_weylCard`, `BurnsideRing.mark_injective`, `BurnsideRing.mark_eq_mark_iff`, `BurnsideRing.coeffOfMarks`, `BurnsideRing.ofMarks`, `BurnsideRing.ofMarks_mark`, `BurnsideRing.IsMarkFunction`, `BurnsideRing.mark_ofMarks`, `BurnsideRing.exists_mark_eq_iff_isMarkFunction`: mark homomorphisms, downward recurrence, and Burnside's mark congruences.

**Literature-linked results**

- *theorem, exact match* — Defines the Burnside module A(G), mark homomorphism Phi, downward triangular mark-inversion operator, and mark-function congruences. (8 declarations; Dieck 1987; tom Dieck 1979; Yoshida 1983)
- *theorem, exact match* — Proves injectivity of the table of marks and downward triangular inversion reconstructing Burnside elements from mark functions. (5 declarations; Dieck 1987; tom Dieck 1979; Yoshida 1983)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Yoshida 1983](https://doi.org/10.1016/0021-8693(83)90019-4), *Idempotents of Burnside rings and dress induction theorem*


### Double Burnside Modules, Bifree Subgroups, and Opposite Biset Duality

`PaperLib.RepresentationTheory.BurnsideRing.DoubleBurnside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/DoubleBurnside.lean) · 71 public theorems · 18 definitions · 1,182 lines

This module formalizes bifree subgroups of $T \times S$, their twisted-diagonal classification and coordinate-swap involution, the $(T \times S)$-conjugacy quotient $\mathcal{B}(T, S)$, its comparison with injective subcharacter orbits in $S \backslash \mathcal{M}_S^T$, and the double Burnside module $B(T, S)_R$ over a semiring $R$ (with augmentation when $R$ is commutative), in namespace `PaperLib.RepresentationTheory.BurnsideRing`:

1. **Bifree subgroups and twisted diagonals (`IsBifreeSubgroup`, `isBifreeSubgroup_iff_exists_twistedDiagonalSubgroup`)**: trivial intersection with $T \times \{1\}$ and $\{1\} \times S$, injectivity of both coordinate projections, equivalence with injectivity of $\varphi : P \to^* T$ on $\Delta(P, \varphi)$, Bouc's subgroup characterization $L = \Delta(P, \varphi)$, and subgroup-order divisibility $\lvert L \rvert \mid \lvert T \rvert$ with quotient $[T : \mathrm{pr}_1(L)]$.
2. **Opposite biset isomorphism and coordinate swap (`oppositeBisetEquiv`, `prodSwap`, `TransitiveBifreeClass`)**: the canonical $(S, T)$-biset isomorphism $(T \times_{(P, \varphi)} S)^{\mathrm{op}} \xrightarrow{\sim} S \times_{(\varphi(P), \varphi^{-1})} T$, the coordinate-swap involution $L \mapsto L^{\mathrm{op}}$ preserving bifreeness and conjugacy with $\Delta(P, \varphi)^{\mathrm{op}} = \Delta(\varphi(P), \varphi^{-1})$, the $(T \times S)$-conjugacy quotient `TransitiveBifreeClass` ($\mathcal{B}(T, S)$) with its self-inverse equivalence `TransitiveBifreeClass.oppositeEquiv`, its injective embedding into `OrbitType (T × S)`, and its conjugacy-invariant cardinality factoring through `OrbitType.card`.
3. **Subcharacter-orbit comparison (`TransitiveBifreeClass.ofInjectiveSubcharacterOrbit`, `TransitiveBifreeClass.subgroupCard_ofInjectiveSubcharacterOrbit`, `TransitiveBifreeClass.equivInjectiveSubcharacterOrbit`)**: canonical surjection from injective $T$-subcharacter orbits in $S \backslash \mathcal{M}_S^T$ onto $\mathcal{B}(T, S)$ matching `TransitiveBifreeClass.subgroupCard` with `RepresentationTheory.SubcharacterOrbit.subgroupCard`, bijectivity when $T$ is commutative, and an explicit counterexample to injectivity on $S_3$ when $T$ is non-abelian.
4. **Double Burnside module and augmentation (`DoubleBurnsideGroup`, `doubleBurnsideOppositeLinearEquiv`, `burnsideAugmentationHom`)**: the free $R$-module $\bigoplus_{[L] \in \mathcal{B}(T, S)} R \cdot [L]$, its involutive $R$-linear opposite isomorphism $B(T, S)_R \simeq_R B(S, T)_R$, the Burnside augmentation homomorphism $\varepsilon_{T, S} : B(T, S)_R \to+ R$ (for a commutative semiring $R$) sending $r \cdot [L] \mapsto r \cdot (\lvert T \rvert / \lvert L \rvert)$, and concrete examples on $S_3$.

**Main definitions**

- `IsBifreeSubgroup`: typeclass of bifree subgroups of $T \times S$.
- `injRangeInvHom`: inverse homomorphism $\varphi^{-1} : \varphi(P) \to^* T$ for an injective homomorphism $\varphi : P \to^* S$.
- `prodSwap`: coordinate-swap subgroup $L^{\mathrm{op}} \le S \times T$.
- `oppositeBisetEquiv`: canonical bijection $(T \times_{(P, \varphi)} S)^{\mathrm{op}} \xrightarrow{\sim} S \times_{(\varphi(P), \varphi^{-1})} T$.
- `bifreeConjSetoid`, `TransitiveBifreeClass`, `TransitiveBifreeClass.oppositeEquiv`, `TransitiveBifreeClass.toOrbitType`, `TransitiveBifreeClass.subgroupCard`: $(T \times S)$-conjugacy classes $\mathcal{B}(T, S)$, opposite involution, orbit-type embedding, and subgroup cardinality.
- `TransitiveBifreeClass.IsInjectiveSubcharacterOrbit`, `TransitiveBifreeClass.ofInjectiveSubcharacterOrbit`, `TransitiveBifreeClass.equivInjectiveSubcharacterOrbit`: comparison map from injective $T$-subcharacter orbits of $S$ to $\mathcal{B}(T, S)$.
- `DoubleBurnsideGroup`, `doubleBurnsideOppositeLinearEquiv`, `burnsideAugmentationHom`: the double Burnside module $B(T, S)_R$, $R$-linear opposite isomorphism, and Burnside augmentation homomorphism (for a commutative semiring $R$).

**Main results**

- `isBifreeSubgroup_twistedDiagonalSubgroup_iff`, `isBifreeSubgroup_iff_exists_twistedDiagonalSubgroup`: twisted-diagonal classification of bifree subgroups of $T \times S$.
- `isBisetEquiv_oppositeBisetEquiv`, `prodSwap_twistedDiagonalSubgroup`, `isConjugate_prodSwap`: opposite $(S, T)$-biset isomorphism and coordinate-swap invariance of bifreeness and conjugacy.
- `IsBifreeSubgroup.card_dvd_card_left`, `IsBifreeSubgroup.card_div_eq_index_map_fst`: Lagrange divisibility $\lvert L \rvert \mid \lvert T \rvert$ and index formula.
- `TransitiveBifreeClass.opposite_ofTwistedDiagonal`, `TransitiveBifreeClass.opposite_opposite`, `TransitiveBifreeClass.injective_toOrbitType`, `TransitiveBifreeClass.subgroupCard_ofTwistedDiagonal`, `TransitiveBifreeClass.subgroupCard_dvd_card`: opposite duality, orbit-type injectivity, and cardinality bounds on $\mathcal{B}(T, S)$.
- `TransitiveBifreeClass.subgroupCard_ofInjectiveSubcharacterOrbit`, `TransitiveBifreeClass.subgroupCard_eq_subcharacterOrbit_subgroupCard`, `TransitiveBifreeClass.exists_ne_ofInjectiveSubcharacterOrbit_eq_perm_fin3`: comparison between `TransitiveBifreeClass` and `RepresentationTheory.SubcharacterOrbit`, bijectivity for commutative $T$, and non-injectivity on $S_3$.
- `doubleBurnsideOppositeLinearEquiv_opposite`, `burnsideAugmentationHom_single_mk`, `burnsideAugmentationHom_single_ofTwistedDiagonal`, `isBifreeSubgroup_diag_perm_fin3`, `not_isBifreeSubgroup_trivialHom_perm_fin3`, `exists_ne_and_isConjugate_bifreeSubgroup_perm_fin3`, `not_isConjugate_bot_diag_perm_fin3`: opposite involution, augmentation evaluation, and concrete examples on $S_3$.

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*


### The Fibered Burnside Algebra and Double-Coset Multiplication

`PaperLib.RepresentationTheory.BurnsideRing.Fibered.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/Fibered/Defs.lean) · 49 public theorems · 10 definitions · 751 lines

This module defines the $R$-linear $A$-fibered Burnside algebra $B_R^A(G)$ (`RepresentationTheory.FiberedBurnsideAlgebra`) and the $A$-fibered Burnside ring $B^A(G) = B_{\mathbb{Z}}^A(G)$ (`RepresentationTheory.FiberedBurnsideRing`), together with coordinate extraction, the standard monomial basis $[H, \varphi]_G$, finite supports, the Burnside class map `RepresentationTheory.FiberedGSet.toBurnside`, and double-coset multiplication `RepresentationTheory.FiberedBurnsideAlgebra.basisMul` on basis generators. All results in this module are proved unconditionally under standard Lean axioms.

**Main definitions**

- `RepresentationTheory.FiberedBurnsideAlgebra`, `RepresentationTheory.FiberedBurnsideRing`: formal $R$-linear combinations of $G$-orbits of $A$-subcharacters of $G$, equipped with `coeff`, `basis`, `support`, `One`, `AddCommMonoid`/`AddCommGroup`, and `Module` structures.
- `RepresentationTheory.FiberedGSet.toBurnside`: the Burnside class map $[X] \in B^A(G)$ counting $(G \times A)$-orbits by subcharacter orbit.
- `RepresentationTheory.FiberedBurnsideAlgebra.doubleCosetTerm`, `RepresentationTheory.FiberedBurnsideAlgebra.pairBasisMul`, `RepresentationTheory.FiberedBurnsideAlgebra.basisMul`, `RepresentationTheory.FiberedBurnsideAlgebra.instMul`: Mackey double-coset multiplication on standard basis generators and its $R$-bilinear extension to $B_R^A(G)$.

**Main results**

- `RepresentationTheory.FiberedBurnsideAlgebra.sum_support_coeff_smul_basis`: finite-support decomposition in the standard monomial basis.
- `RepresentationTheory.FiberedGSet.coeff_toBurnside`, `toBurnside_empty`, `toBurnside_unit`, `toBurnside_sum`, `toBurnside_ofSubcharacter`, `toBurnside_congr`: orbit-count formula and additivity, normalization, and isomorphism invariance of the Burnside class map.
- `RepresentationTheory.FiberedBurnsideAlgebra.doubleCosetTerm_respects`, `pairBasisMul_congr`, `basisMul_mk`, `basis_mul_basis`, `basisMul_top_left`, `basisMul_top_right`, `one_mul_basis`, `basis_mul_one`: well-definedness, explicit double-coset formula, and two-sided unitality of double-coset multiplication on basis generators.

**Literature-linked results**

- *theorem, exact match* — Defines the A-fibered Burnside ring B_R^A(G) and its Mackey double-coset basis multiplication. (5 declarations; Barker 2004; Dress 1973; Bouc 2010)
- *theorem, exact match* — Proves double-coset basis multiplication formulas and ring axioms for the fibered Burnside algebra. (4 declarations; Barker 2004; Boltje, Snaith & Symonds 1992; Bouc 2010)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Barker 2004](https://doi.org/10.1016/j.jalgebra.2004.07.022), *Fibred permutation sets and the idempotents and units of monomial Burnside rings*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [Boltje, Snaith & Symonds 1992](https://doi.org/10.1016/0021-8693(92)90204-y), *Algebraicisation of explicit Brauer induction*


### Fibered $G$-Sets and the Orbit-Stabilizer Correspondence

`PaperLib.RepresentationTheory.BurnsideRing.Fibered.FiberedGSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/Fibered/FiberedGSet.lean) · 28 public theorems · 14 definitions · 516 lines

This module defines genuine $A$-fibered $G$-sets `RepresentationTheory.FiberedGSet` (with finite $(G \times A)$-orbit space and free $A$-fibers, requiring no finiteness of $A$), equivariant equivalence `IsEquiv`, constructors (`empty`, `unit`, `sum`, `tensorProd`, `ofSubcharacter`), and the orbit-stabilizer correspondence (`pointSubgroup`, `pointHom`, `pointSubcharacter`, `orbitSubcharacter`).

**Main declarations**

- `RepresentationTheory.FiberedGSet`, `RepresentationTheory.FiberedGSet.IsEquiv`: $A$-fibered $G$-sets and equivariant equivalence.
- `RepresentationTheory.FiberedGSet.empty`, `RepresentationTheory.FiberedGSet.unit`, `RepresentationTheory.FiberedGSet.sum`, `RepresentationTheory.FiberedGSet.tensorProd`, `RepresentationTheory.FiberedGSet.ofSubcharacter`: algebraic constructors and homogeneous $A$-fibered $G$-sets.
- `RepresentationTheory.FiberedGSet.pointSubgroup`, `RepresentationTheory.FiberedGSet.pointHom`, `RepresentationTheory.FiberedGSet.pointSubcharacter`, `RepresentationTheory.FiberedGSet.orbitSubcharacter`: orbit-stabilizer theorem for $A$-free $(G \times A)$-sets.

**Literature-linked results**

- *theorem, exact match* — Defines finite A-fibered G-sets, tensor products over A, and point subcharacter invariants. (5 declarations; Barker 2004; Dress 1973)
- *theorem, exact match* — Proves uniqueness of point subcharacters up to G-conjugation and equivariant orbit decomposition for A-fibered G-sets. (3 declarations; Barker 2004; Dress 1973)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Barker 2004](https://doi.org/10.1016/j.jalgebra.2004.07.022), *Fibred permutation sets and the idempotents and units of monomial Burnside rings*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*


### Subcharacters and Conjugation Orbits

`PaperLib.RepresentationTheory.BurnsideRing.Fibered.Subcharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/Fibered/Subcharacter.lean) · 40 public theorems · 9 definitions · 469 lines

This module defines subgroup homomorphism conjugation `RepresentationTheory.Subcharacter.conjHom`, subcharacters (monomial pairs) $(H, \varphi)$ (`RepresentationTheory.Subcharacter`) with their $G$-conjugation action, point stabilizers $N_G(H, \varphi)$, and graph subgroups $\Gamma_\varphi(H) \le G \times A$, as well as the conjugation orbit quotient $G \backslash \mathcal{M}_G^A$ (`RepresentationTheory.SubcharacterOrbit`) and conjugacy-invariant cardinalities `RepresentationTheory.SubcharacterOrbit.stabilizerCard` and `RepresentationTheory.SubcharacterOrbit.subgroupCard`.

**Main declarations**

- `RepresentationTheory.Subcharacter.conjHom`: conjugation ${}^g\varphi : g H g^{-1} \to^* A$ of $\varphi : H \to^* A$.
- `RepresentationTheory.Subcharacter`, `RepresentationTheory.Subcharacter.stabilizer`, `RepresentationTheory.Subcharacter.graph`: monomial pairs $(H, \varphi)$, conjugation action, stabilizers $N_G(H, \varphi)$, and graph subgroups $\Gamma_\varphi(H)$.
- `RepresentationTheory.SubcharacterOrbit`, `RepresentationTheory.SubcharacterOrbit.mk`, `RepresentationTheory.SubcharacterOrbit.stabilizerCard`, `RepresentationTheory.SubcharacterOrbit.subgroupCard`: orbit quotient $G \backslash \mathcal{M}_G^A$ and invariants.

**Literature-linked results**

- *theorem, exact match* — Defines subcharacters (H, phi : H -> A), G-conjugation actions, graphs inside G x A, and subcharacter orbits. (4 declarations; Barker 2004; Snaith 1988; Boltje, Snaith & Symonds 1992)
- *theorem, exact match* — Proves equivalence between G-conjugacy of subcharacters and G-conjugacy of their graphs in G x A. (3 declarations; Barker 2004; Boltje, Snaith & Symonds 1992)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Barker 2004](https://doi.org/10.1016/j.jalgebra.2004.07.022), *Fibred permutation sets and the idempotents and units of monomial Burnside rings*; [Snaith 1988](https://doi.org/10.1007/bf01394272), *Explicit Brauer Induction*; [Boltje, Snaith & Symonds 1992](https://doi.org/10.1016/0021-8693(92)90204-y), *Algebraicisation of explicit Brauer induction*


### Mackey Pairings and the Day-Convolution Box Product

`PaperLib.RepresentationTheory.BurnsideRing.GhostMarkDressTambara.BurnsideGreenBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/GhostMarkDressTambara/BurnsideGreenBox.lean) · 10 public theorems · 30 definitions · 958 lines

Under standard Lean axioms, this module develops Mackey pairings between Dress–Green Mackey functors `AlgebraicTopology.MackeyFunctor` and the Day-convolution box product `boxProduct`, together with its elementary generators, universal linear lift, and double-coset Mackey restriction formula.

**Main definitions**

- `MackeyPairing`
- `boxProduct`, `boxTmul`, `boxProductLift`

**Main results**

- `boxProduct_ext_linear`, `boxProductLift_boxTmul`
- `boxTmul_conj`, `boxTmul_tr_left`, `boxTmul_tr_right`
- `boxProduct_tr_boxTmul`, `boxProduct_conj_boxTmul`, `boxProduct_conj_boxTmul_self`, `boxProduct_res_boxTmul`, `boxProduct_res_boxTmul_self`

**Literature-linked results**

- *theorem, exact match* — Defines Mackey pairings and the box product M [] N of Dress-Green Mackey functors via universal bilinear maps. (4 declarations; Lindner 1976; Thévenaz & Webb 1995; Webb 2000; Dress 1973)
- *theorem, exact match* — Proves the universal property, Frobenius reciprocity, conjugation equivariance, and restriction compatibility for the Mackey box product. (4 declarations; Thévenaz & Webb 1995; Lindner 1976; Webb 2000)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Lindner 1976](https://doi.org/10.1007/bf01245921), *A remark on Mackey-functors*; [Thévenaz & Webb 1995](https://doi.org/10.1090/s0002-9947-1995-1261590-5), *The Structure of Mackey Functors*; [Webb 2000](https://doi.org/10.1016/s1570-7954(00)80044-3), *A guide to mackey functors*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*


### Biset Functors and Bouc's Green Biset Functors

`PaperLib.RepresentationTheory.BurnsideRing.GreenBisetFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/GreenBisetFunctor.lean) · 51 public theorems · 40 definitions · 1,133 lines

This module develops the diagonal homomorphism and biset-category Frobenius and projection exchange identities, Bouc's replete group classes (`RepleteGroupClass`) and $R$-linear biset categories $R\mathcal{D}$ (`BisetCatObj`), biset functors $\mathcal{F}_R$ and $\mathcal{F}_{\mathcal{D}, R}$ (`BisetFunctor`, `DBisetFunctor`), and Bouc's monoidal Green biset functors (`GreenBisetFunctor`, `DGreenBisetFunctor`) with their categories and restriction functors.

**Main declarations**

- `BurnsideRing.diagHom`, `BurnsideRing.comp_rightHomBiset_diag_cross_leftHomBiset_id`, `BurnsideRing.comp_rightHomBiset_diag_cross_id_leftHomBiset`, `BurnsideRing.comp_leftHomBiset_prodMap_id_rightHomBiset_fst`, `BurnsideRing.comp_leftHomBiset_id_prodMap_rightHomBiset_snd`: diagonal homomorphism and biset-category Frobenius and projection exchange identities.
- `BurnsideRing.BisetFunctor`, `BurnsideRing.BisetFunctor.resMap`, `BurnsideRing.BisetFunctor.indMap`, `BurnsideRing.BisetFunctor.infMap`, `BurnsideRing.BisetFunctor.defMap`, `BurnsideRing.BisetFunctor.isoMap`, `BurnsideRing.BisetFunctor.Hom`, `BurnsideRing.BisetFunctor.instCategory`: biset functors over a commutative ring $R$, elementary functorial operations, morphisms, and category structure.
- `BurnsideRing.GreenBisetFunctor`, `BurnsideRing.GreenBisetFunctor.Hom`, `BurnsideRing.GreenBisetFunctor.instCategory`: Bouc's monoidal Green biset functors and their category.
- `BurnsideRing.RepleteGroupClass`, `BurnsideRing.BisetCatObj`, `BurnsideRing.DBisetFunctor`, `BurnsideRing.DBisetFunctor.Hom`, `BurnsideRing.DBisetFunctor.instCategory`, `BurnsideRing.DGreenBisetFunctor`, `BurnsideRing.DGreenBisetFunctor.Hom`, `BurnsideRing.DGreenBisetFunctor.instCategory`, `BurnsideRing.BisetFunctor.restrict`, `BurnsideRing.GreenBisetFunctor.restrict`: replete group classes $\mathcal{D}$, full $R$-linear biset subcategories $R\mathcal{D}$, $\mathcal{D}$-biset functors $\mathcal{F}_{\mathcal{D}, R}$, Green $\mathcal{D}$-biset functors, and restriction from $\mathcal{C}$ to $\mathcal{D}$.

**Literature-linked results**

- *theorem, exact match* — Defines biset functors with five canonical operations (Res, Ind, Inf, Def, Iso) and Green biset functors via external cross products. (7 declarations; Bouc 2010; Romero 2012)
- *theorem, exact match* — Proves category laws and D-restricted functoriality for biset functors and Green biset functors. (3 declarations; Bouc 2010; Romero 2012)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Romero 2012](https://doi.org/10.1016/j.jalgebra.2012.06.009), *Simple modules over Green biset functors*


### Prime-Localized Rationals, Mapping Telescopes, and $p$-Adic Completion Non-Isomorphism

`PaperLib.RepresentationTheory.BurnsideRing.MappingTelescope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/MappingTelescope.lean) · 44 public theorems · 6 definitions · 581 lines

This module develops the algebraic and cardinality theory of prime-localized rational subrings $\mathbb{Z}[1/p] \le \mathbb{Q}$, abelianized Burnside mapping telescopes of growing finite rank, and Cantor's $p$-adic uncountability obstruction distinguishing countable extension completions from uncountable $\mathrm{Ext}$-$p$ completions:

1. **Prime-localized rationals (`Rat.subringInvPrime`)**: the subring $\mathbb{Z}[1/p] \le \mathbb{Q}$ of rational numbers whose reduced denominator has no prime divisors other than $p$, its prime-power denominator presentation $q = a / p^k$ (`Rat.mem_subringInvPrime_iff_exists_div_pow`) and equivalence with `Subring.closure {(p : ℚ)⁻¹}` (`Rat.subringInvPrime_eq_closure`), countability, nontriviality, $p$-divisibility, torsion-freeness, and the stage-$k$ single-coordinate additive homomorphisms `Rat.singleCoordToInvPrime`.
2. **Mapping telescopes over $\mathbb{Z}[1/p]$ (`Finsupp.telescopeTransitionHom`, `Finsupp.telescopeStageToColimit`)**: single-step and multi-step transition homomorphisms $\phi_k : \mathbb{Z}^{\oplus I(k)} \to \mathbb{Z}^{\oplus I(k+1)}$ and $\phi_{k, m} : \mathbb{Z}^{\oplus I(k)} \to \mathbb{Z}^{\oplus I(m)}$ multiplying coordinates by powers of $p$, together with the stage-$k$ colimit embeddings $\Psi_k : \mathbb{Z}^{\oplus I(k)} \hookrightarrow \bigoplus_{n \in \mathbb{N}} \mathbb{Z}[1/p]$, transition compatibility, injectivity, and joint surjectivity for strictly increasing rank sequences $I : \mathbb{N} \to \mathbb{N}$.
3. **Cantor embedding into $\mathbb{Z}_p^\wedge$ and completion non-isomorphism (`PadicInt.ofBoolSeq`, `AddGroup.countable_of_exact_countable`, `PadicInt.isEmpty_addEquiv_completion_of_countable_base`)**: the injective Cantor map $(\mathbb{N} \to \mathrm{Bool}) \hookrightarrow \mathbb{Z}_p^\wedge$ via $p$-adic limits of binary partial sums, uncountability of $\mathbb{Z}_p^\wedge$, $\bigoplus_{n \in \mathbb{N}} \mathbb{Z}_p^\wedge$, and $\mathbb{Z}_p^\wedge / \mathbb{Z}$, additive sections of surjections onto $\mathbb{Z}$, countability of middle terms and quotients in exact sequences of countable additive groups, and non-existence of bijections or additive isomorphisms between countable-base extension completions and groups containing $\bigoplus_{n \in \mathbb{N}} \mathbb{Z}_p^\wedge$.

**Main declarations**

- `Rat.subringInvPrime`, `Rat.mem_subringInvPrime_iff`, `Rat.mem_subringInvPrime_iff_exists_div_pow`, `Rat.subringInvPrime_eq_closure`: the subring $\mathbb{Z}[1/p] \le \mathbb{Q}$ and its denominator and subring-closure characterizations.
- `Rat.countable_subringInvPrime`, `Rat.nontrivial_subringInvPrime`, `Rat.exists_nsmul_eq_of_subringInvPrime`, `Rat.eq_zero_of_nsmul_eq_zero_subringInvPrime`, `Rat.singleCoordToInvPrime`: countability, nontriviality, $p$-divisibility, torsion-freeness, and stage-$k$ coordinate embeddings $\mathbb{Z} \to+ \mathbb{Z}[1/p]$.
- `Finsupp.telescopeTransitionHom`, `Finsupp.telescopeTransitionIter`, `Finsupp.telescopeStageToColimit`, `Finsupp.telescopeStageToColimit_comp_transition`, `Finsupp.telescopeStageToColimit_comp_iter`, `Finsupp.telescopeStageToColimit_injective`, `Finsupp.telescopeStageToColimit_surjective`: mapping telescope transitions and colimit identification with $\bigoplus_{n \in \mathbb{N}} \mathbb{Z}[1/p]$.
- `PadicInt.boolPartialSum`, `PadicInt.ofBoolSeq`, `PadicInt.ofBoolSeq_injective`, `not_countable_nat_to_bool`, `PadicInt.not_countable`, `PadicInt.not_countable_finsupp`, `PadicInt.not_countable_quotient_int`: Cantor embedding and $p$-adic uncountability theorems.
- `AddCommGroup.exists_section_of_surjective_int`, `AddGroup.countable_of_exact_countable`, `AddGroup.countable_quotient_of_exact_countable`, `PadicInt.isEmpty_equiv_quotient_finsupp`, `PadicInt.isEmpty_addEquiv_quotient_finsupp`, `PadicInt.isEmpty_addEquiv_completion_of_countable_base`: splitting over $\mathbb{Z}$, exact countability, and completion non-isomorphism.

**Literature-linked results**

- *theorem, exact match* — Defines prime-localized mapping telescope colimits and binary Cantor embeddings into Z_p. (4 declarations; Laitinen 1979; Carlsson 1984)
- *theorem, exact match* — Proves uncountability of p-adic integers and the impossibility of an isomorphism between countable-base completions and mapping-telescope quotients. (4 declarations; Laitinen 1979; Carlsson 1984; Weibel 1994)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Laitinen 1979](https://doi.org/10.7146/math.scand.a-11795), *On the Burnside ring and stable cohomotopy of a finite group.*; [Carlsson 1984](https://doi.org/10.2307/2006940), *Equivariant Stable Homotopy and Segal's Burnside Ring Conjecture*


### Burnside Ring Multiplication, Commutative Ring Structure, and Structure Constants

`PaperLib.RepresentationTheory.BurnsideRing.Multiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/Multiplication.lean) · 35 public theorems · 5 definitions · 368 lines

This module equips the Burnside module $A(G)$ of a finite group $G$ with its commutative ring structure induced by the Cartesian product of finite $G$-sets, connects the Burnside class $[X]$ of a finite $G$-set $X$ to `MulAction.mark` and `MulAction.orbitTypeMark`, establishes the ring homomorphisms $\Phi_L : A(G) \to \mathbb{Z}$ and the injective total mark ring homomorphism $\Phi : A(G) \to \prod_{(L) \in \Phi(G)} \mathbb{Z}$, and proves the downward recurrence formula for basis products $(H) \cdot (K)$ together with the leading-term decomposition of generator squares $(H)^2 = |W(H)| \cdot (H) + c$.

**Main declarations**

- `BurnsideRing.ofMulAction`, `BurnsideRing.mark_ofMulAction`, `BurnsideRing.mark_ofMulAction_eq_mulAction_mark`, `BurnsideRing.mark_ofMulAction_orbitType`: Burnside class $[X] \in A(G)$ of a $G$-set $X$ and agreement of `BurnsideRing.mark` with `MulAction.mark` and `MulAction.orbitTypeMark` on finite $G$-sets.
- `BurnsideRing.basisMul`, `BurnsideRing.instMul`, `BurnsideRing.instOne`, `BurnsideRing.instCommRing`, `BurnsideRing.ofMulAction_sum`, `BurnsideRing.ofMulAction_prod`, `BurnsideRing.ofMulAction_congr`: bilinear multiplication on $A(G)$, commutative ring structure, and additivity/multiplicativity/equivariance invariance of $[X]$.
- `BurnsideRing.coeff_basis_mul_basis_eq_orbitCount`, `BurnsideRing.coeff_basis_mul_basis_eq_zero_of_not_le`, `BurnsideRing.coeff_basis_mul_basis_recurrence`, `BurnsideRing.coeff_basis_mul_self`, `BurnsideRing.basisMulSelfLower`, `BurnsideRing.exists_basis_mul_self_decomposition`: structure constants of $(H) \cdot (K)$ and leading-coefficient decomposition of $(H)^2$.
- `BurnsideRing.markRingHom`, `BurnsideRing.totalMarkRingHom`, `BurnsideRing.totalMarkRingHom_injective`: bundled mark ring homomorphisms and joint injectivity.

**Literature-linked results**

- *theorem, exact match* — Defines the Burnside class of a finite G-set, Burnside basis multiplication, and mark ring homomorphisms into the ghost ring. (4 declarations; Dieck 1987; Dress & Siebeneicher 1988)
- *theorem, exact match* — Proves injectivity of the total ghost/mark homomorphism Phi : A(G) -> prod Z and the diagonal Weyl-cardinality square decomposition (H)^2 = |W(H)| (H) + lower terms. (3 declarations; Dieck 1987; tom Dieck 1979; Yoshida 1983)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dress & Siebeneicher 1988](https://doi.org/10.1016/0001-8708(88)90052-7), *The Burnside ring of profinite groups and the Witt vector construction*; [Yoshida 1983](https://doi.org/10.1016/0021-8693(83)90019-4), *Idempotents of Burnside rings and dress induction theorem*


### Subgroup Conjugacy, Weyl Groups, Orbit Types, and Isotropy Stratification

`PaperLib.RepresentationTheory.BurnsideRing.OrbitType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/OrbitType.lean) · 68 public theorems · 17 definitions · 822 lines

This module develops subgroup conjugacy and subconjugacy, the Weyl group $W(H) = N_G(H) / H$ built on `Subgroup.normalizerQuotient`, the poset of orbit types $\Phi(G)$ and its finite-Weyl subset $\Phi_0(G)$, equivariant maps, subgroup fixed-point sets $X^L$, exact isotropy sets $X_H$, and homogeneous-space isotropy bridges identifying $(G/H)_H \simeq W(H)$.

**Main declarations**

- `Subgroup.IsConjugate`, `Subgroup.conjSetoid`, `Subgroup.IsSubconjugate`: subgroup conjugacy $g H_1 g^{-1} = H_2$, its equivalence setoid, its bridge to `TauCeti.mem_orbit_conjAct_iff`, and subconjugacy $g H_1 g^{-1} \le H_2$.
- `Subgroup.WeylGroup`, `Subgroup.WeylGroup.mk`, `Subgroup.botWeylGroupEquiv`, `Subgroup.instUniqueTopWeylGroup`, `Subgroup.IsConjugate.weylCard_eq`: the Weyl group $N_G(H) / H$ as `Subgroup.normalizerQuotient`, the trivial-subgroup isomorphism $G \simeq^* W(\bot)$, uniqueness of $W(\top)$, and conjugacy invariance of $|W(H)|$.
- `OrbitType`, `OrbitType.mk`, `OrbitType.card`, `OrbitType.weylCard`, `OrbitType.HasFiniteWeylGroup`, `OrbitType.finiteWeylOrbitTypes`: the quotient $\Phi(G)$ of subgroups modulo conjugacy, its subconjugacy preorder (and partial order on finite groups), subgroup and Weyl-group cardinalities, and the finite-Weyl subset $\Phi_0(G)$.
- `MulAction.IsEquivariant`, `MulAction.fixedPointsSet`, `MulAction.exactIsotropySet`, `MulAction.exactIsotropySetEquivOfConj`, `MulAction.orbitType_stabilizer_quotient`, `MulAction.stabilizer_orbitEquivQuotientStabilizer_symm`, `MulAction.weylGroupEquivExactIsotropyQuotient`: $G$-equivariance of maps, fixed-point and exact isotropy subsets, conjugation transport of exact isotropy sets, orbit-stabilizer compatibility, and the canonical bijection $W(H) \simeq (G/H)_H$.

**Literature-linked results**

- *theorem, exact match* — Defines subgroup conjugacy and subconjugacy, the Weyl group N_G(H)/H, orbit types Phi(G), and exact-isotropy Weyl group equivalences. (6 declarations; Dieck 1987; tom Dieck 1979)
- *theorem, exact match* — Proves stabilizer-conjugacy identification for transitive G-sets and free-transitive action of W(H) on exact H-isotropy points of G/H. (3 declarations; Dieck 1987; tom Dieck 1979)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*


### Relative Burnside Modules, Functorial Operations, and Relative Brauer Relations

`PaperLib.RepresentationTheory.BurnsideRing.RelativeBurnside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/RelativeBurnside.lean) · 41 public theorems · 17 definitions · 1,460 lines

This module develops the functorial operations on the Burnside ring $B(\Gamma)$, the Brauer relations $K(\Gamma) = \ker(f_\Gamma : B(\Gamma) \to+* R_{\mathbb{Q}}(\Gamma))$, the relative Burnside module $B(G, H) \le B(G \times H)$ spanned by graphs of subgroup homomorphisms $\rho : K \to^* H$ ($K \le G$), the relative rational representation module $R(G, H) \le R_{\mathbb{Q}}(G \times H)$, the restricted map $f_{G, H} : B(G, H) \to R(G, H)$ with kernel $K(G, H)$, the primitive Brauer relation $\Theta_P$ on $P \simeq C_p \times C_p$, and the relative Brauer relation conjecture for finite $p$-groups.

**Main declarations**

- `BurnsideRing.brauerRelations`, `BurnsideRing.mem_brauerRelations_iff`, `BurnsideRing.mem_brauerRelations_iff_mark_zpowers`, `BurnsideRing.brauerRelations_eq_bot_of_isCyclic`, `BurnsideRing.finrank_brauerRelations`: the submodule $K(\Gamma) \le B(\Gamma)$ of Brauer relations, its cyclic-mark characterization, triviality for cyclic groups, and $\mathbb{Z}$-rank $|\Phi_{\mathrm{noncyc}}(\Gamma)|$.
- `BurnsideRing.ind`, `BurnsideRing.res`, `BurnsideRing.inf`, `BurnsideRing.deflate`, `BurnsideRing.induf`, `BurnsideRing.toRepRing_ind`, `BurnsideRing.toRepRing_res`, `BurnsideRing.toRepRing_inf`, `BurnsideRing.induf_mem_brauerRelations`: induction, restriction, inflation, deflation, and induf operations on $B(\Gamma)$ with naturality into $R_{\mathbb{Q}}(\Gamma)$.
- `Subgroup.IsRightFreeProd`, `Subgroup.graphHom`, `Subgroup.isRightFreeProd_graphHom`, `Subgroup.exists_graphHom_eq_of_isRightFreeProd`: right-free subgroups of $G \times H$ and their classification as graphs $K \times \rho$ of homomorphisms $\rho : K \to^* H$.
- `BurnsideRing.IsRightFreeOrbitType`, `BurnsideRing.relativeSubmodule`, `BurnsideRing.relativeBasis`, `TauCeti.IsRightFreeFDRep`, `TauCeti.relativeRepSubmodule`, `BurnsideRing.relativeToRepRing`, `BurnsideRing.relativeBrauerRelations`: relative Burnside and representation modules $B(G, H)$, $R(G, H)$, the restricted map $f_{G, H}$, and the relative Brauer relations $K(G, H)$.
- `BurnsideRing.elementaryAbelianRelation`, `BurnsideRing.elementaryAbelianRelation_mem_brauerRelations`, `BurnsideRing.RelativeBrauerConjecture`: the primitive relation $\Theta_P = 1 - \sum_C C + p P$ on $C_p \times C_p$ and the relative Brauer relation conjecture for finite $p$-groups.

**Literature-linked results**

- *theorem, exact match* — Defines Brauer relations ker(B(G) -> R(G)), functorial biset operations on B(G), relative Burnside modules B(G, H), and primitive C_p x C_p relations. (11 declarations; Bartel & Dokchitser 2015; Minami 1995; Bouc 2010)
- *theorem, exact match* — Proves Artin-type cyclic vanishing K(G) = 0, mark-on-cyclic characterization of Brauer relations, and membership of Theta_P in K(C_p x C_p). (4 declarations; Bartel & Dokchitser 2015; Serre 1977; Artin 1931)
- *theorem, broader than source* — States the relative Brauer relation conjecture characterizing kernels K(G, H) of relative Burnside-to-representation maps for finite p-groups. (1 declaration; Bartel & Dokchitser 2015; Minami 1995; Serre 1977)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Bartel & Dokchitser 2015](https://doi.org/10.4171/jems/563), *Brauer relations in finite groups*; [Minami 1995](https://doi.org/10.1090/s0002-9947-1995-1290726-5), *The Relative Burnside Module and the Stable Maps Between Classifying Spaces of Compact Lie Groups*; [Artin 1931](https://doi.org/10.1515/crll.1931.164.1), *Die gruppentheoretische Struktur der Diskriminanten algebraischer Zahlkörper.*


### Romero's Green Biset Functors and Equivalence with Bouc's Formulation

`PaperLib.RepresentationTheory.BurnsideRing.RomeroGreenFunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/RomeroGreenFunctor.lean) · 54 public theorems · 16 definitions · 1,417 lines

This module formalizes Romero's internal characterization of Green biset functors (`RomeroGreenBisetFunctor`) via compatible $R$-algebra structures, multiplicativity along `rightHomBiset`, and Frobenius reciprocity along `leftHomBiset`, establishes the bidirectional equivalence `GreenBisetFunctor.toRomero` / `RomeroGreenBisetFunctor.toGreen` proved via Bouc's five-factor decomposition of transitive bisets, and shows that Bouc Green biset functor morphisms induce $R$-algebra homomorphisms on internal rings (`GreenBisetFunctor.Hom.toAlgHom`).

**Main declarations**

- `BurnsideRing.RomeroGreenBisetFunctor`: Romero's internal ring-and-Frobenius formulation of a Green biset functor over $R$.
- `BurnsideRing.DRomeroGreenBisetFunctor`, `BurnsideRing.RomeroGreenBisetFunctor.restrict`, `BurnsideRing.DRomeroGreenBisetFunctor.ofTop`: $\mathcal{D}$-replete Romero Green biset functors over a replete group class $\mathcal{D}$ and restriction/top specialization.
- `BurnsideRing.GreenBisetFunctor.toRomeroRing`, `BurnsideRing.GreenBisetFunctor.toRomeroAlgebra`, `BurnsideRing.GreenBisetFunctor.toRomero`: conversion from Bouc's `GreenBisetFunctor` to `RomeroGreenBisetFunctor`.
- `BurnsideRing.DGreenBisetFunctor.toRomeroRing`, `BurnsideRing.DGreenBisetFunctor.toRomeroAlgebra`, `BurnsideRing.DGreenBisetFunctor.toRomero`: conversion from Bouc's `DGreenBisetFunctor` to `DRomeroGreenBisetFunctor`.
- `BurnsideRing.GreenBisetFunctor.Hom.map_mul_ring`, `BurnsideRing.GreenBisetFunctor.Hom.map_one_ring`, `BurnsideRing.GreenBisetFunctor.Hom.toAlgHom`, `BurnsideRing.DGreenBisetFunctor.Hom.toAlgHom`: ring and $R$-algebra homomorphisms induced by morphisms of Bouc Green biset functors.
- `BurnsideRing.RomeroGreenBisetFunctor.toGreenMul`, `BurnsideRing.RomeroGreenBisetFunctor.toGreen`, `BurnsideRing.DRomeroGreenBisetFunctor.toGreen`, `BurnsideRing.toRomero_toGreen_mul`, `BurnsideRing.toRomero_toGreen_one`, `BurnsideRing.toGreen_toRomero_mul`, `BurnsideRing.toGreen_toRomero_one`, `BurnsideRing.dToRomero_toGreen_mul`, `BurnsideRing.dToRomero_toGreen_one`, `BurnsideRing.dToGreen_toRomero_mul`, `BurnsideRing.dToGreen_toRomero_one`: conversion from Romero's formulation to Bouc's formulation and round-trip coherence.

**Literature-linked results**

- *theorem, exact match* — Defines Romero's internal ring-and-Frobenius axiomatization of Green biset functors and translation maps to/from Bouc's cross-product formulation. (4 declarations; Romero 2012; Bouc 2010)
- *theorem, exact match* — Proves mutual inverseness and monoidal equivalence between Bouc's cross-product Green biset functors and Romero's internal Green biset functors. (4 declarations; Romero 2012; Bouc 2010)

**Sources**: [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Romero 2012](https://doi.org/10.1016/j.jalgebra.2012.06.009), *Simple modules over Green biset functors*


### Subgroup Fixed-Point Sets and the Table of Marks

`PaperLib.RepresentationTheory.BurnsideRing.TableOfMarks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/BurnsideRing/TableOfMarks.lean) · 42 public theorems · 6 definitions · 427 lines

This module develops the Burnside mark $\Phi_H(X) = |X^H|$ of a subgroup $H \le G$ acting on a $G$-set $X$, canonical fixed-point bijections for $G$-equivariant equivalences, disjoint unions, Cartesian products, indexed products, and conjugate subgroups $g H g^{-1}$, positivity and trivial-subgroup specializations (building on `TauCeti.fixedPoints_bot`), and the resulting additivity, multiplicativity, and conjugacy invariance identities of the table of marks.

**Main declarations**

- `MulAction.mark`, `MulAction.mark_def`, `MulAction.mark_eq_fintypeCard`, `MulAction.mark_pos_iff`, `MulAction.mark_eq_zero_iff`, `MulAction.mark_bot`: Burnside mark $\Phi_H(X) = \mathrm{Nat.card}(X^H)$ of a subgroup $H \le G$ on a $G$-set $X$, its finite positivity and vanishing characterizations, and its evaluation on the trivial subgroup via `TauCeti.fixedPoints_bot`.
- `MulAction.fixedPointsCongr`, `MulAction.fixedPointsSumEquiv`, `MulAction.fixedPointsProdEquiv`, `MulAction.fixedPointsPiEquiv`, `MulAction.fixedPointsConjEquiv`: canonical bijections on $H$-fixed points across $G$-equivariant bijections, disjoint unions, Cartesian products, indexed products, and conjugate subgroups.
- `MulAction.mark_congr`, `MulAction.mark_of_isEmpty`, `MulAction.mark_of_subsingleton`, `MulAction.mark_of_unique`, `MulAction.mark_sum`, `MulAction.mark_prod`, `MulAction.mark_pi`, `MulAction.mark_conj`: equivariance invariance, boundary evaluations, additivity, multiplicativity, and conjugation invariance of Burnside marks.
- `MulAction.mark_bot_perm_fin_three`, `MulAction.mark_top_perm_fin_three`: concrete non-vacuity evaluations of Burnside marks on `Equiv.Perm (Fin 3)` acting on `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Defines the Burnside mark Phi_H(X) = |X^H| and fixed-point equivalences under disjoint unions, products, and subgroup conjugation. (4 declarations; Dieck 1987; tom Dieck 1979)
- *theorem, exact match* — Proves additivity, multiplicativity, and conjugacy invariance of the Burnside mark. (4 declarations; Dieck 1987; tom Dieck 1979)

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [tom Dieck 1979](https://doi.org/10.1007/bfb0085965), *Transformation Groups and Representation Theory*


