# Morse Handle

Area `PaperLib.LowDimTopology.MorseHandle` of DeepMind's PaperLib: 5 modules, 248 public theorems, 209 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CerfBirthDeathTwoHandle/HandleBirthDeath` | 57 | Handle Chain Complexes, Cerf Birth-Death Moves, Handleslides, and Andrews-Curtis Presentations |
| `Geometry` | 59 | Euclidean Shells, Radial Scaling, and Standard Morse Handle-Complement Geometry |
| `HandleSlideCancellation/SmaleHandleCancellation` | 35 | Handle Chain Complexes, Handle Slides, Smale Cancellation, and Smith Normal Form |
| `HeegaardTrisectionLag/TrisectionLagrangianForm` | 54 | Morse Handle Chain Complexes, Van Kampen Pushouts, and Gay–Kirby Triple-Lagrangian Forms |
| `ParityGluing` | 43 | Montesinos $\mathrm{SL}_2(\mathbb{Z})$ Parity and Closed-Piece Collar Gluing |

### Handle Chain Complexes, Cerf Birth-Death Moves, Handleslides, and Andrews-Curtis Presentations

`PaperLib.LowDimTopology.MorseHandle.CerfBirthDeathTwoHandle.HandleBirthDeath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MorseHandle/CerfBirthDeathTwoHandle/HandleBirthDeath.lean) · 57 public theorems · 48 definitions · 1,425 lines

Algebraic topology of handle chain complexes under Cerf `(k, k + 1)` birth-death moves, handleslide transvections (`K_1`, `Wh(G)`, Reidemeister torsion), and `(1, 2)`-handle Andrews-Curtis and Nielsen presentation moves (`handleBirthDeath_chainHomotopyEquiv`, `twoHandleSlide_elementaryMatrix_invariance`, `andrewsCurtisMove_preserves_presentedGroup`), using standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`elementaryBirthDeathObj`, `elementaryBirthDeathObj_self`, `elementaryBirthDeathObj_succ`, `elementaryBirthDeathObj_of_ne`, `elementaryBirthDeathComplex`, `elementaryBirthDeathComplex_X`, `elementaryBirthDeathComplex_d_self`, `elementaryBirthDeathComplex_d_of_ne`, `elementaryBirthDeathComplexContractible`, `uncoupledBirthDeathHomotopyEquiv`, `coupledBirthDeathObj`, `coupledBirthDeathObj_self`, `coupledBirthDeathObj_succ`, `coupledBirthDeathObj_of_ne`, `coupledBirthDeathComplex`, `coupledBirthDeathComplex_X`, `coupledBirthDeathComplex_d_self`, `coupledBirthDeathIso`, `coupledBirthDeathHomotopyEquiv`, `handleBirthDeath_chainHomotopyEquiv`, `birthDeathRankInt`, `birthDeathRankInt_self`, `birthDeathRankInt_succ`, `birthDeathRankInt_of_ne`, `elementaryBirthDeathComplexInt`, `elementaryBirthDeathBasisInt`, `elementaryBirthDeathComplexInt_acyclic`, `reidemeisterTorsion_elementaryBirthDeathComplexInt`, `reidemeisterTorsion_birthDeath_eq`, `reidemeisterTorsion_birthDeath_sq_eq`, `rebasisComplexAt`, `rebasisComplexAt_X`, `rebasisComplexAtIso`, `rebasisComplexAtHomotopyEquiv`, `transvectionLinearEquiv`, `transvectionLinearEquiv_apply`, `transvectionLinearEquiv_symm_apply`, `transvectionLinearEquivOn`, `twoHandleSlide_algebraicK1_eq_one`, `trivialGroupRingUnitsHom` …

**Literature-linked results**

- *theorem, close match* — Elementary and coupled (k, k+1) Cerf birth–death chain complexes and chain-homotopy equivalence under algebraic birth–death cancellation. (8 declarations; Cerf 1970)
- *theorem, close match* — Triviality of handleslide transvections in K_1(R) and Wh(G), and invariance of Reidemeister torsion under birth–death moves and elementary basis transvections. (8 declarations; Milnor 1966)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*; [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*; [Turaev 2001](https://doi.org/10.1007/978-3-0348-8321-4), *Introduction to Combinatorial Torsions*; [Andrews & Curtis 1965](https://doi.org/10.1090/s0002-9939-1965-0173241-8), *Free Groups and Handlebodies*; [Hog-Angeloni, Metzler & Sieradski 1993](https://doi.org/10.1017/cbo9780511629358), *Two-Dimensional Homotopy and Combinatorial Group Theory*


### Euclidean Shells, Radial Scaling, and Standard Morse Handle-Complement Geometry

`PaperLib.LowDimTopology.MorseHandle.Geometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MorseHandle/Geometry.lean) · 59 public theorems · 13 definitions · 706 lines

This module develops Euclidean spherical shells, radial scaling homeomorphisms, and the Gompf--Stipsicz §6.2 local model of a Morse-index-$i$ critical point and its handle exterior directly on canonical `EuclideanSpace ℝ (Fin d)` carriers.

**Main declarations**

- `PaperLib.LowDimTopology.MorseHandle.closedShell`, `PaperLib.LowDimTopology.MorseHandle.openShell`, `PaperLib.LowDimTopology.MorseHandle.isCompact_closedShell`, `PaperLib.LowDimTopology.MorseHandle.closedBall_union_closedShell`, `PaperLib.LowDimTopology.MorseHandle.closedBall_inter_closedShell`, `PaperLib.LowDimTopology.MorseHandle.openShell_euclideanFinZero_eq_empty`, `PaperLib.LowDimTopology.MorseHandle.radialScaleBallHomeomorph`, `PaperLib.LowDimTopology.MorseHandle.radialScaleShellHomeomorph`.
- `PaperLib.LowDimTopology.MorseHandle.morseHandleBall`, `PaperLib.LowDimTopology.MorseHandle.standardCriticalSubmanifold`, `PaperLib.LowDimTopology.MorseHandle.standardCriticalNbhd`, `PaperLib.LowDimTopology.MorseHandle.morseHandleExterior`, `PaperLib.LowDimTopology.MorseHandle.attachingSphereXZ`, `PaperLib.LowDimTopology.MorseHandle.coreDiskXZ`, `PaperLib.LowDimTopology.MorseHandle.handleCore`, `PaperLib.LowDimTopology.MorseHandle.handleCocore`, `PaperLib.LowDimTopology.MorseHandle.isCompact_standardCriticalSubmanifold`, `PaperLib.LowDimTopology.MorseHandle.isOpen_preimage_standardCriticalNbhd`, `PaperLib.LowDimTopology.MorseHandle.isCompact_morseHandleExterior`, `PaperLib.LowDimTopology.MorseHandle.handleCore_subset_morseHandleExterior`, `PaperLib.LowDimTopology.MorseHandle.handleCocore_subset_morseHandleExterior`, `PaperLib.LowDimTopology.MorseHandle.handleCore_inter_handleCocore`, `PaperLib.LowDimTopology.MorseHandle.beltDisk_sdiff_standardCriticalNbhd`, `PaperLib.LowDimTopology.MorseHandle.handleCocore_inter_topSlice`, `PaperLib.LowDimTopology.MorseHandle.handleCore_inter_bottomSlice`, `PaperLib.LowDimTopology.MorseHandle.handleCore_inter_levelTwoDelta`.

**Sources**: [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; Munkres 2000, *Topology*; [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*


### Handle Chain Complexes, Handle Slides, Smale Cancellation, and Smith Normal Form

`PaperLib.LowDimTopology.MorseHandle.HandleSlideCancellation.SmaleHandleCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MorseHandle/HandleSlideCancellation/SmaleHandleCancellation.lean) · 35 public theorems · 33 definitions · 1,370 lines

This module develops the algebraic chain-complex foundations of Morse handlebody calculus over an arbitrary commutative ring `R`, together with Reidemeister torsion invariance over fields and Smith normal form reduction over `ℤ`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex`: a finitely supported `ℤ`-graded free chain complex presented by explicit incidence matrices `D_k : C_{k+1} → C_k` satisfying `D_k * D_{k+1} = 0`.
- `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex.toChainComplex`: the associated object of `ChainComplex (ModuleCat R) ℤ`.
- `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex.handleBasis`: the canonical ordered handle basis in each degree.
- `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex.eulerCharacteristic`: the alternating sum of handle ranks.
- `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex.basisChange`: graded invertible basis change by a family `P_k ∈ GL (Fin (C.rank k)) R`.
- `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex.handleSlide`: elementary handle slide in degree `k` implemented by a transvection matrix `Matrix.transvection i j c`.
- `PaperLib.LowDimTopology.DehnWuHandle.schurComplementEntry` and `PaperLib.LowDimTopology.DehnWuHandle.HandleChainComplex.smaleCancellation`: algebraic Smale `(k, k+1)`-handle cancellation along a unit incidence entry `D_k(j₀, i₀) = u ∈ Rˣ`, updating the degree-`k` differential by the Schur complement.

**Main results**

- `PaperLib.LowDimTopology.DehnWuHandle.handleSlide_elementaryAut_homologyIso`: elementary handle slides induce isomorphisms on all homology modules.
- `PaperLib.LowDimTopology.DehnWuHandle.handleSlide_reidemeisterTorsion_eq`: over any field `F`, elementary handle slides preserve Reidemeister torsion with respect to the canonical handle bases.
- `PaperLib.LowDimTopology.DehnWuHandle.smaleCancellation_unitIncidence_homologyIso`: algebraic Smale cancellation along a unit incidence entry is a strong deformation retraction and therefore induces isomorphisms on all homology modules while preserving Euler characteristic.
- `PaperLib.LowDimTopology.DehnWuHandle.smithNormalForm_handleReduction`: over `ℤ`, graded unimodular basis changes put any single degree-`k` incidence matrix into diagonal Smith normal form with nonzero elementary divisors; unit elementary divisors yield immediately cancellable Smale handle pairs.
- Concrete non-vacuity witnesses: sphere handle complexes, the real projective plane handle complex, and a cancellable three-handle complex exhibiting explicit slides and cancellation.

**Literature-linked results**

- *theorem, close match* — Algebraic handle slide implemented via an elementary transvection matrix, preserving Euler characteristic and inducing an isomorphism on homology. (5 declarations; Milnor 1965)
- *theorem, exact match* — Invariance of Reidemeister torsion over a field under algebraic handle slides (elementary transvections). (1 declaration; Milnor 1966)
- *theorem, close match* — Algebraic Smale (k, k+1)-handle cancellation along a unit incidence entry u ∈ Rˣ via the Schur complement, preserving Euler characteristic and homology. (6 declarations; Smale 1962)
- *theorem, close match* — Reduction of integral handle incidence matrices to Smith normal form and elimination of unit invariant factors via Smale cancellation. (2 declarations; Lang 2002)

**Sources**: [Milnor 1965](https://doi.org/10.1515/9781400878055), *Lectures on the H-Cobordism Theorem*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*; [Smale 1962](https://doi.org/10.2307/2372978), *On the Structure of Manifolds*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Morse Handle Chain Complexes, Van Kampen Pushouts, and Gay–Kirby Triple-Lagrangian Forms

`PaperLib.LowDimTopology.MorseHandle.HeegaardTrisectionLag.TrisectionLagrangianForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MorseHandle/HeegaardTrisectionLag/TrisectionLagrangianForm.lean) · 54 public theorems · 101 definitions · 1,389 lines

Foundations for Gay–Kirby trisections under standard Lean axioms: (1) `MorseHandleChainComplex`, `euler_poincare`, `weak_morse_inequalities`, and trisection Euler identities via `IsTrisectionProfile`; (2) Van Kampen quotient presentations of $\pi_1$ with the `TriodSpace` witness; (3) `stdSymplecticForm`, `IsIntegralLagrangian`, `IsSaturatedSubmodule`, `GayKirbyLagrangianTriple`, `wallForm`, `wallFormTorsFree_nondegenerate`, `mem_wallRadicalℚ_iff`, `tripleForm`, `wallTripleMaslov_intersectionForm_iso`, symmetries, and $S^4, \mathbb{CP}^2, S^2 \times S^2$.

**Public declarations** (extracted from source; the module docstring lists none)

`MorseHandleChainComplex`, `eulerChar`, `eulerChar_def`, `IsTrisectionProfile`, `d₁ℚ`, `d₂ℚ`, `d₃ℚ`, `d₄ℚ`, `d₁ℚ_comp_d₂ℚ`, `d₂ℚ_comp_d₃ℚ`, `d₃ℚ_comp_d₄ℚ`, `H₀ℚ`, `H₁ℚ`, `H₂ℚ`, `H₃ℚ`, `H₄ℚ`, `betti₀`, `betti₁`, `betti₂`, `betti₃`, `betti₄`, `euler_poincare`, `weak_morse_inequalities`, `trisectionZeroComplex`, `trisectionZeroComplex_isTrisectionProfile`, `cancellingPairMorseComplex`, `trisectionEuler_chiEqTwoAddGSubThreeK`, `trisectionEuler_general`, `trisectionEuler_balanced_stabilize`, `trisectionEuler_connectedSum`, `trisectionFundamentalGroupQuotientEquiv`, `trisection_fundamentalGroup_subsingleton_of_zero_sectors`, `trisection_simplyConnected_of_zero_sectors`, `TriodSpace`, `triodZero`, `triodCenter`, `triodSector`, `triodZero_mem_triodCenter`, `triodCenter_subset_triodSector`, `SympVec` …

**Literature-linked results**

- *theorem, exact match* — 4-manifold Morse handle chain complex (degrees 0..4), rational homology, Euler–Poincaré identity ∑(-1)^k c_k = ∑(-1)^k b_k, and weak Morse inequalities b_k ≤ c_k. (4 declarations; Milnor 1963)
- *theorem, exact match* — Trisection Euler formulas χ = 2 + g - 3k (balanced) and χ = 2 + g - (k_1 + k_2 + k_3) (unbalanced), behavior under stabilization and connected sum, and Seifert–van Kampen quotient presentation of π_1. (7 declarations; Gay & Kirby 2016)
- *theorem, exact match* — Wall's symmetric bilinear form on three integral Lagrangians (L_1, L_2, L_3) in (Z^{2g}, ω), nondegeneracy modulo torsion, isomorphism with the triple-kernel homology form, and invariance under stabilization. (13 declarations; Wall 1969)
- *theorem, close match* — Computation of the homology and intersection form of a closed oriented 4-manifold directly from the three Lagrangian subspaces of a trisection. (2 declarations; Feller, Klug, Schirmer & Zemke 2018)
- *theorem, close match* — Equivalent homology presentation of the trisection intersection form and its symmetries. (2 declarations; Florens & Moussard 2020)

**Sources**: [Gay & Kirby 2016](https://doi.org/10.2140/gt.2016.20.3097), *Trisecting 4-manifolds*; [Gompf & Stipsicz 1999](https://doi.org/10.1090/gsm/020), *4-Manifolds and Kirby Calculus*; [Milnor 1963](https://doi.org/10.1515/9781400881802), *Morse Theory*; [Wall 1969](https://doi.org/10.1007/bf01404310), *Non-additivity of the signature*; [Feller, Klug, Schirmer & Zemke 2018](https://doi.org/10.1073/pnas.1717176115), *Calculating the homology and intersection form of a 4-manifold from a trisection diagram*; [Florens & Moussard 2020](https://doi.org/10.4153/s0008414x20000863), *Torsions and intersection forms of 4-manifolds from trisection diagrams*


### Montesinos $\mathrm{SL}_2(\mathbb{Z})$ Parity and Closed-Piece Collar Gluing

`PaperLib.LowDimTopology.MorseHandle.ParityGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MorseHandle/ParityGluing.lean) · 43 public theorems · 14 definitions · 597 lines

This module provides Montesinos $\mathrm{SL}_2(\mathbb{Z})$ parity for lens-space slopes and closed-piece / collar-gluing homeomorphism helpers on top of `PaperLib.Topology.Homeomorph.{Gluing, Support}`.

**Main declarations**

- `PaperLib.Matrix.HasEvenEntrySum`, `PaperLib.Matrix.SpecialLinearGroup.IsMontesinosEven`, `PaperLib.Matrix.SpecialLinearGroup.isMontesinosEven_iff_even_diag_or_offDiag`, `PaperLib.Matrix.SpecialLinearGroup.isMontesinosEven_iff_even_mul`, `PaperLib.Matrix.SpecialLinearGroup.montesinosEvenSubgroup`, `PaperLib.Matrix.SpecialLinearGroup.exists_isMontesinosEven_colZero_iff`, `PaperLib.Matrix.SpecialLinearGroup.exists_isMontesinosEven_lensSpace`.
- `PaperLib.Homeomorph.glueOfClosed`, `PaperLib.Homeomorph.extendByIdOfClosed`, `PaperLib.Homeomorph.extendByIdOfClosedMulEquiv`, `PaperLib.Homeomorph.extendByIdOfClosedHom`, `PaperLib.Homeomorph.glueTwistAbsorb`, `PaperLib.Homeomorph.glueTwistSymm`, `PaperLib.Homeomorph.glueTwistConjugate`, `PaperLib.Homeomorph.extendCollarHomeomorph`.

**Literature-linked results**

- *theorem, close match* — Montesinos even-entry-sum condition in SL_2(Z) (the theta subgroup Γ_θ), equivalent characterizations, Bézout lift criterion for coprime first columns, and lens-space slope representatives. (7 declarations; Montesinos 1983)

**Sources**: Munkres 2000, *Topology*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Montesinos 1983](https://doi.org/10.1093/qmath/34.2.171), *On twins in the four-sphere I*


