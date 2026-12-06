# Real Reductive

Area `PaperLib.RepresentationTheory.RealReductive` of DeepMind's PaperLib: 19 modules, 1,114 public theorems, 744 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticComponentGroup` | 34 | Analytic Component Groups and Tempered Parameters for Unitary Groups |
| `ArchimedeanInterlacingSum` | 51 | Archimedean Elliptic-Torus Interlacing Integral for Unitary Discrete Series |
| `ArchimedeanRallisSocle` | 79 | Archimedean Unitary Rallis Cone Combinatorics and Formal $K$-Type Socle Model |
| `ChamberPacketCard` | 59 | Weyl Chamber Cosets, Minimal Blattner Types, and Discrete Packet Cardinality for $U(p, q)$ |
| `DegenerateKtypeLattice` | 64 | Archimedean Siegel Degenerate Principal Series and the Unitary $K$-Type Lattice |
| `DiscretePseudocoefficientTrace` | 70 | Discrete-Series Pseudocoefficients, Harish-Chandra Characters, and Spectral Trace Isolation |
| `DiscreteThetaParameter` | 35 | Discrete-Series Harish-Chandra Parameter Transfer for Real Unitary Theta Lifts |
| `EllipticWeylCharacter` | 75 | Harish-Chandra Elliptic Weyl Character Theory for Real Reductive Unitary Signature Groups |
| `GelfandInvolutionCrit` | 68 | Gelfand's Anti-Involution Criterion and Codimension-One Unitary Pairs |
| `HechtMinimalType` | 57 | Hecht-Schmid Minimal `K`-Types and Chamber Separation for `U(p, q)` |
| `HermitianCayleyTube` | 37 | Generalized Biholomorphic Cayley Transform and Siegel Automorphy on Hermitian Tube Domains |
| `InvariantDistributionTranspose` | 63 | Hermitian Transposition and Invariant Functionals for Unitary Pairs |
| `KostantPartitionSum` | 53 | Noncompact Kostant Partition Sums for Unitary Groups of Signature `(p, q)` |
| `OscillatorSemigroupKernel` | 55 | The Oscillator Semigroup, Siegel Contraction Disk, and Gaussian Kernel Calculus |
| `ParthasarathyCasimir` | 81 | Parthasarathy's Dirac-Casimir Square Identity and Unitary Dirac Inequality on `U(p, q)` |
| `PaulConservationIndex` | 45 | Paul's First-Occurrence Conservation Law for Real Unitary Theta Lifts |
| `ShilovBoundaryOrbit` | 38 | Korányi–Wolf Shilov Boundary Orbits and Siegel–Weil Support Filtrations |
| `TernaryMaslovCocycle` | 77 | The Lion--Vergne Ternary Maslov Index and Metaplectic Cocycle |
| `UnitaryDiscreteExhaustion` | 73 | Harish-Chandra Discrete Series Exhaustion on `U(p, q)` |

### Analytic Component Groups and Tempered Parameters for Unitary Groups

`PaperLib.RepresentationTheory.RealReductive.AnalyticComponentGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/AnalyticComponentGroup.lean) · 34 public theorems · 27 definitions · 1,448 lines

Formalizes cuspidal Levi embeddings into indefinite unitary groups $U(p, q)$, path-connected Cartan centralizers with trivial analytic component group, Hecht-Schmid non-degenerate limits of discrete series, hyperoctahedral Weyl uniqueness, Cayley absorption exhaustion, and discrete-series isolation (Knapp-Zuckerman 1982).

**Public declarations** (extracted from source; the module docstring lists none)

`sigMat`, `sigMat_conjTranspose`, `IsIndefUnitary`, `glOneBlock`, `glOneBlock_mul`, `isIndefUnitary_glOneBlock`, `leviIdxEquiv`, `leviIdxEquiv_symm_inl`, `leviEmbed`, `leviEmbed_mul`, `isIndefUnitary_leviEmbed`, `polarUnit`, `splitTorusMat`, `splitTorusMat_add`, `cptCentEmbed`, `cartanCentSet`, `mem_cartanCentSet_iff`, `isPathConnected_cartanCent`, `analyticCompCard_eq_one`, `glSignFlip`, `glSignFlip_conj_polar`, `LimitDSParam`, `limitDSParam_ext`, `IsNondegLimit`, `card_wall_le_two`, `IsStrictDS`, `isStrictDS_iff`, `TemperedIndParam`, `temperedIndParam_ext`, `IsBasicTempered`, `TemperedWeylEquiv`, `temperedWeylEquiv_refl`, `temperedWeylEquiv_symm`, `temperedWeylEquiv_trans`, `isBasic_of_weylEquiv`, `foldedMultiset`, `card_foldedMultiset`, `weylEquiv_iff_folded`, `infCharMultiset`, `card_infCharMultiset` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Analytic Component Groups and Tempered Parameters for Unitary Groups. (34 declarations; Vogan 1984; Salamanca-Riba & Vogan 1998)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Vogan 1984](https://doi.org/10.2307/2007074), *Unitarizability of Certain Series of Representations*; [Salamanca-Riba & Vogan 1998](https://doi.org/10.2307/121036), *On the Classification of Unitary Representations of Real Reductive Groups*


### Archimedean Elliptic-Torus Interlacing Integral for Unitary Discrete Series

`PaperLib.RepresentationTheory.RealReductive.ArchimedeanInterlacingSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/ArchimedeanInterlacingSum.lean) · 51 public theorems · 48 definitions · 1,438 lines

Classical elliptic-torus Weyl integral and sign-alternating interlacing theorem for regular discrete series of codimension-one unitary pairs $U(p_1, q_1) \times U(p_0, q_0)$ ($p_0 + q_0 = d + 2$), following Beuzart-Plessis (2020, Astérisque 418, Thm. 1 and Sec. 12.3--12.5), He (2017), Gross--Wallach (1996), and Harris (2014).

**Public declarations** (extracted from source; the module docstring lists none)

`DiscreteSeriesPair`, `posCountLam`, `negCountLam`, `posCountMu`, `negCountMu`, `lineSign`, `IsRegularWeights`, `IsSignedTorus`, `IsCodimOne`, `IsAdmissiblePair`, `IsCompactPair`, `IsClassicalGT`, `lam_ne_mu_of_regular`, `count_sum_of_signed`, `sum_eps_of_signed`, `isCodimOne_iff_lineSign`, `weylNumerator`, `weylDenom`, `IsRegularTorus`, `weylNumerator_eq_det`, `weylNumerator_perm_weights`, `weylNumerator_perm_angles`, `weylDenom_eq_vandermonde`, `weylDenom_snoc_zero`, `circleAvg`, `circleAvg_fourier_mode`, `circleAvg_char_orthog`, `torusAvg`, `torusAvg_prod`, `torusAvg_det_mul_det`, `radialCauchyKernel`, `hasSum_radialCauchyKernel`, `circleAvg_radialCauchy`, `stepSignIntegral`, `stepSignIntegral_pos_apply`, `stepSignIntegral_neg_apply`, `tendsto_radial_step_pos`, `tendsto_radial_step_neg`, `stepSignIntegral_jump`, `stepSignIntegral_diff_eq` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Archimedean Elliptic-Torus Interlacing Integral for Unitary Discrete Series. (51 declarations; Vogan 1984; Salamanca-Riba & Vogan 1998)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Vogan 1984](https://doi.org/10.2307/2007074), *Unitarizability of Certain Series of Representations*; [Salamanca-Riba & Vogan 1998](https://doi.org/10.2307/121036), *On the Classification of Unitary Representations of Real Reductive Groups*


### Archimedean Unitary Rallis Cone Combinatorics and Formal $K$-Type Socle Model

`PaperLib.RepresentationTheory.RealReductive.ArchimedeanRallisSocle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/ArchimedeanRallisSocle.lean) · 79 public theorems · 31 definitions · 1,452 lines

Motivated by the degenerate Siegel principal series $I_n(s_0, \chi_\infty)$ of the quasi-split real unitary group $G = \mathrm{U}(n, n)$ with maximal compact subgroup $K \cong \mathrm{U}(n) \times \mathrm{U}(n)$, this module formalizes the $K$-type cone combinatorics of S. T. Lee and C.-B. Zhu (*Trans. Amer. Math. Soc.* **350** (1998), 5017–5046, Theorem 4.3) and S. S. Kudla and S. Rallis (*Israel J. Math.* **69** (1990), 25–45, Theorem 1.1; *Ann. of Math.* (2) **132** (1990), 1–48).

**Public declarations** (extracted from source; the module docstring lists none)

`sigSet`, `mem_sigSet`, `swap_mem_sigSet`, `card_sigSet`, `weilShift`, `weilShift_swap`, `weilShift_self`, `weilShift_parity_sigSet`, `weilShift_bounds_sigSet`, `weilShift_inj_on_sigSet`, `rallisPoint`, `rallisPoint_self`, `rallisPoint_neg_of_sum`, `comp_flip_mem_sigSet`, `comp_flip_shift_and_point`, `seesaw_shift_and_point`, `IsDomTuple`, `dualWeight`, `dualWeight_dualWeight`, `posRank`, `negRank`, `posRank_add_negRank_le`, `InRelativeCone`, `relative_zero_band`, `inRelativeCone_iff_ranks`, `HasParityShift`, `IsAdmissibleWeight`, `doubledWeight`, `doubledWeight_injective`, `InRallisCone`, `inRallisCone_admissible`, `inRallisCone_iff_doubled`, `isAdmissible_dualWeight`, `inRallisCone_dualWeight`, `rallisCone_disjoint_of_le`, `rallisCone_pin_middle_band`, `subcritGapWeight`, `isAdmissible_subcritGap`, `not_inRallisCone_subcritGap`, `posCut` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Archimedean Unitary Rallis Coinvariant Socle in the Degenerate Siegel Principal Series. (79 declarations; Kudla 1986; Weil 1964)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kudla 1986](https://doi.org/10.1007/bf01388961), *On the local theta-correspondence*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Weyl Chamber Cosets, Minimal Blattner Types, and Discrete Packet Cardinality for $U(p, q)$

`PaperLib.RepresentationTheory.RealReductive.ChamberPacketCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/ChamberPacketCard.lean) · 59 public theorems · 40 definitions · 1,400 lines

Combinatorial and weight-lattice structure of discrete-series $L$-packets for $U(p, q)$ following Vogan and Zuckerman (1984), Knapp and Vogan (1995), and Gross and Wallach (1996):

1. Weyl chamber cosets $S_{p + q} / (S_p \times S_q)$, $(p, q)$-shuffles, and $\binom{p + q}{p}$.
2. Harish-Chandra parameters, compact signature, and minimal Blattner $K$-type separation.
3. Hodge bidegree partition $r(I) + s(I) = p q$, conjugate symmetry, $U(2, 1)$/$U(2, 2)$ packets, and sharpness (middle Blattner separation, wall collision, and compact collapse).

**Public declarations** (extracted from source; the module docstring lists none)

`chamberSet`, `mem_chamberSet`, `card_chamberSet`, `complChamber`, `card_complChamber`, `complSwapEquiv`, `choose_symm_compl`, `holoChamber`, `mem_holoChamber`, `holoChamber_mem`, `antiChamber`, `mem_antiChamber`, `antiChamber_mem`, `one_le_choose_add`, `two_le_choose_of_pos`, `choose_wall_recurrence`, `permActChamber`, `mem_permActChamber`, `permActChamber_laws`, `chamberShuffle`, `IsPQShuffle`, `isPQShuffle_one`, `isPQShuffle_chamberShuffle`, `eq_chamberShuffle_of_shuf`, `chamberShuffle_holoChamber`, `exists_perm_chamberSet`, `blockPerm`, `weylShuffleEquiv`, `weyl_orbit_stabilizer_card`, `IsDominantWt`, `IsKDominant`, `twoRho`, `doubledHCChar`, `fieldHCChar`, `fieldHCChar_injective`, `doubledHCChar_strictAnti`, `compactSign`, `compactSign_recovery`, `chamberParam`, `chamberParam_injective` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Weyl Chamber Cosets, Minimal Blattner Types, and Discrete Packet Cardinality for $U(p, q)$. (59 declarations; Vogan 1984; Salamanca-Riba & Vogan 1998)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Vogan 1984](https://doi.org/10.2307/2007074), *Unitarizability of Certain Series of Representations*; [Salamanca-Riba & Vogan 1998](https://doi.org/10.2307/121036), *On the Classification of Unitary Representations of Real Reductive Groups*


### Archimedean Siegel Degenerate Principal Series and the Unitary $K$-Type Lattice

`PaperLib.RepresentationTheory.RealReductive.DegenerateKtypeLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/DegenerateKtypeLattice.lean) · 64 public theorems · 54 definitions · 1,404 lines

Flags: 4 formalization caveats

This module develops the algebraic and analytic representation theory of the archimedean Siegel degenerate principal series $I_r(s, \chi_\ell)$ of $\mathrm{U}(r, r)$ restricted to its maximal compact subgroup $K_\infty = \mathrm{U}(r) \times \mathrm{U}(r)$, following Kudla--Rallis and Lee--Zhu: dominant highest-weight pairs, Weyl dimension ratios, unitary phase and Siegel Levi characters, elementary $\mathfrak{p}_\pm$ root-step $L^1$ descent, the complete irreducibility equivalence $2s + r + \ell \notin 2\mathbb{Z}$ ($r \ge 2$), complex Gamma intertwining recurrences, real complementary series positivity and scalar uniqueness on $|s| < 1/2$, and wall sharpness.

**Public declarations** (extracted from source; the module docstring lists none)

`WeightPair`, `RootStep`, `IsDominant`, `isDominant_zero`, `isDominant_const`, `dualWt`, `dualWt_involutive`, `isDominant_dualWt_iff`, `shiftWt`, `isDominant_shiftWt_iff`, `partnerWt`, `partnerWt_involutive`, `isDominant_partner_iff`, `IsSiegelPair`, `mkSiegelPair`, `isSiegelPair_mk`, `wtSum`, `wtSum_dualWt`, `wtSum_partnerWt`, `pairCentralSum`, `siegelPair_central_sum`, `IsRegularTorus`, `isRegularTorus_fin_two`, `weylTorusDen`, `weylTorusDen_ne_zero`, `weylDimNum`, `weylDimDen`, `weylDimRatio`, `ktypeDimRatio`, `weylDimDen_ne_zero`, `weylDimRatio_zero`, `weylDimRatio_real_pos`, `weylDimRatio_ne_zero`, `weylDimRatio_shiftWt`, `weylDimRatio_dualWt`, `ktypeDimRatio_eq_sq`, `complexMod`, `complexMod_pos_and_mul`, `phaseChar`, `norm_phaseChar` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Archimedean Siegel Degenerate Principal Series and the Unitary $K$-Type Lattice. (64 declarations; Kudla 1986; Weil 1964)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kudla 1986](https://doi.org/10.1007/bf01388961), *On the local theta-correspondence*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Discrete-Series Pseudocoefficients, Harish-Chandra Characters, and Spectral Trace Isolation

`PaperLib.RepresentationTheory.RealReductive.DiscretePseudocoefficientTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/DiscretePseudocoefficientTrace.lean) · 70 public theorems · 52 definitions · 1,298 lines

Flags: 1 formalization caveat

This module develops discrete-series $L$-packets, regular elliptic Harish-Chandra characters, cuspidal Paley-Wiener pseudocoefficients, regular orbital integral matching, and virtual tempered trace isolation for real unitary groups $U(p, q)$ of signature $(p, q)$ with $p + q \ge 2$, following Harish-Chandra (1966), L. Clozel and P. Delorme (1984, 1990), and D. Kazhdan (1986).

**Main declarations**

- `RealReductive.DiscretePseudocoefficientTrace.realSplitRank` and `DiscreteSeriesParameter`: real split rank $\min(p, q)$, $(p, q)$-shuffles, and discrete-series $L$-packets of $U(p, q)$.
- `RealReductive.DiscretePseudocoefficientTrace.IsRegularElliptic` and `discreteSeriesCharacter`: regular elliptic torus, Harish-Chandra characters, and Schur-Fourier chamber orthogonality.

**Sources**: [Harish-Chandra 1966](https://doi.org/10.1007/bf02392813), *Discrete series for semisimple Lie groups. II: Explicit determination of the characters*; [Clozel & Delorme 1990](https://doi.org/10.24033/asens.1602), *Le théorème de Paley-Wiener invariant pour les groupes de Lie réductifs. II*; [Kazhdan 1986](https://doi.org/10.1007/bf02792530), *Cuspidal geometry ofp-adic groups*


### Discrete-Series Harish-Chandra Parameter Transfer for Real Unitary Theta Lifts

`PaperLib.RepresentationTheory.RealReductive.DiscreteThetaParameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/DiscreteThetaParameter.lean) · 35 public theorems · 33 definitions · 1,178 lines

For an equal-rank real unitary group `U(r, s)` (`r + s = n`) and its determinantal metaplectic cover paired with `U(p, q)` (`p + q = m ≥ n`, excess dimension `k = m - n`), discrete series representations `π_Λ` are parameterized modulo the compact Weyl group `S_r × S_s` by regular Harish-Chandra parameters whose doubled coordinates `(2 α_1 > ... > 2 α_r, 2 β_1 > ... > 2 β_s)` have uniform parity `m + n - 1 (mod 2)` and pairwise distinct entries across both blocks.

**Main declarations**

- `RealReductive.DiscreteThetaParameter.DoubledHCParameter`
- `RealReductive.DiscreteThetaParameter.IsRegularHCParameter`
- `RealReductive.DiscreteThetaParameter.HasTargetCoverParity`
- `RealReductive.DiscreteThetaParameter.IsChamberSeparated`
- `RealReductive.DiscreteThetaParameter.neutralStringSet`
- `RealReductive.DiscreteThetaParameter.plusDiscreteLift`
- `RealReductive.DiscreteThetaParameter.minusDiscreteLift`
- `RealReductive.DiscreteThetaParameter.inverseDiscreteLift`
- `RealReductive.DiscreteThetaParameter.inverseDiscreteLift_plusDiscreteLift`
- `RealReductive.DiscreteThetaParameter.inverseDiscreteLift_minusDiscreteLift`
- `RealReductive.DiscreteThetaParameter.isDiscreteThetaLiftAt_iff`
- `RealReductive.DiscreteThetaParameter.DualSplittingShift`
- `RealReductive.DiscreteThetaParameter.linearPlusDiscreteLift`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Discrete-Series Harish-Chandra Parameter Transfer for Real Unitary Theta Lifts. (35 declarations; Kudla 1986; Weil 1964)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kudla 1986](https://doi.org/10.1007/bf01388961), *On the local theta-correspondence*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Harish-Chandra Elliptic Weyl Character Theory for Real Reductive Unitary Signature Groups

`PaperLib.RepresentationTheory.RealReductive.EllipticWeylCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/EllipticWeylCharacter.lean) · 75 public theorems · 43 definitions · 1,403 lines

Flags: 4 formalization caveats

Discrete-series character theory on the compact Cartan torus $T \subset U(p) \times U(q) \subset U(p, q)$ ($n = p + q \ge 2$, $q_G = p q$) and general positive-root gradings, following Harish-Chandra (1966), *Discrete series for semisimple Lie groups II*, Acta Math. 116, 1–111 (Theorem 13 and Corollary 1 to Lemma 83), and M. Atiyah and W. Schmid (1977), *A geometric construction of the discrete series for semisimple Lie groups*, Invent. Math. 42, 1–62 (Theorem 4.1).

**Public declarations** (extracted from source; the module docstring lists none)

`EllipticRootGrading`, `EllipticRootGrading.ext`, `EllipticRootGrading.ext_iff`, `rootPairing`, `rootFactor`, `rootFactor_zero`, `rootFactor_eq_two_mul_I_mul_sin`, `rootFactor_neg`, `conj_rootFactor`, `rootFactor_ne_zero_iff`, `gradingWeylDenominator`, `u31RootGrading`, `u31OppositeGrading`, `u22RootGrading`, `u22OppositeGrading`, `u31RootGrading_nondegenerate`, `u22RootGrading_nondegenerate`, `posRootPairs`, `mem_posRootPairs_iff`, `permAct`, `permAct_apply`, `permAct_one`, `permAct_mul`, `weylDenominator`, `weylDenominator_eq_prod_sin`, `weylDenominator_eq_vandermonde`, `IsRegularTorus`, `isRegularTorus_iff_ne_zero`, `weylDenominator_permAct`, `conj_weylDenominator`, `intParitySign`, `weylDenominator_add_two_pi_int`, `halfSymSpaceDim`, `halfSymSpaceDim_eq`, `compactWeylDenominator`, `gradingWeylDenominator_u31_eq`, `gradingWeylDenominator_u31Opp_eq`, `gradingWeylDenominator_u22_eq`, `gradingWeylDenominator_u22Opp_eq`, `intWeight` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Harish-Chandra Elliptic Weyl Character Theory for Real Reductive Unitary Signature Groups. (75 declarations; Knapp & Zuckerman 1982; Wallach 1979)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Knapp & Zuckerman 1982](https://doi.org/10.2307/2007019), *Classification of Irreducible Tempered Representations of Semisimple Groups*; [Wallach 1979](https://doi.org/10.1090/s0002-9947-79-99965-3), *The analytic continuation of the discrete series. II*


### Gelfand's Anti-Involution Criterion and Codimension-One Unitary Pairs

`PaperLib.RepresentationTheory.RealReductive.GelfandInvolutionCrit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/GelfandInvolutionCrit.lean) · 68 public theorems · 35 definitions · 1,416 lines

Gelfand's anti-involution criterion for commutativity of bi-invariant convolution algebras and invariant distributions on $U(n) \hookrightarrow U(n + 1)$ and $U(p, q)$, following Aizenbud, Gourevitch, Rallis, and Schiffmann (2010), *Ann. of Math.* (2) **172**, 1407–1434, Theorem A, and Sun and Zhu (2012), *Ann. of Math.* (2) **175**, 23–44, Theorem A.

**Public declarations** (extracted from source; the module docstring lists none)

`codimEmbed`, `codimEmbed_castSucc_castSucc`, `codimEmbed_castSucc_last`, `codimEmbed_last_castSucc`, `codimEmbed_last_last`, `codimEmbed_one`, `codimEmbed_mul`, `codimEmbed_conjTranspose`, `codimEmbed_transpose`, `codimEmbed_injective`, `codimEmbed_mem_unitary_iff`, `unitaryCodimHom`, `coe_unitaryCodimHom`, `unitaryCodimHom_injective`, `unitary_border_norm_sq_eq`, `mem_range_unitaryCodimHom_iff`, `HermitianSignature`, `signatureMatrix`, `signatureMatOf`, `signatureMatrix_mul_self`, `signatureMatrix_conjTranspose`, `signatureMatOf_mul_self_and_adj`, `IsIndefiniteUnitary`, `isIndefiniteUnitary_one`, `mul_isIndefiniteUnitary`, `isUnit_of_isIndefiniteUnitary`, `inv_isIndefiniteUnitary`, `codimEmbed_isIndefiniteUnitary`, `transpose_mem_unitaryGroup`, `unitaryTranspose`, `coe_unitaryTranspose`, `unitaryTranspose_self`, `unitaryTranspose_mul`, `unitaryTranspose_codimHom`, `sigTwistedTranspose`, `sigTwistedTranspose_self`, `sigTwistedTranspose_mul`, `sigTwistedTranspose_indefinite`, `sigTwistedTranspose_codimEmbed`, `BorderedBlock` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Gelfand's Anti-Involution Criterion and Codimension-One Unitary Pairs. (68 declarations; Kobayashi 1998; Aizenbud, Gourevitch, Rallis & Schiffmann 2010)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kobayashi 1998](https://doi.org/10.1007/s002220050203), *Discrete decomposability of the restriction of A_q(λ) with respect to reductive subgroups II*; [Aizenbud, Gourevitch, Rallis & Schiffmann 2010](https://doi.org/10.4007/annals.2010.172.1407), *Multiplicity one theorems*


### Hecht-Schmid Minimal `K`-Types and Chamber Separation for `U(p, q)`

`PaperLib.RepresentationTheory.RealReductive.HechtMinimalType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/HechtMinimalType.lean) · 57 public theorems · 42 definitions · 1,413 lines

Concrete combinatorial and root-theoretic core of Blattner's multiplicity formula (Hecht and Schmid, 1975, Theorem 1.3) and Vogan's minimal `K`-type separation theory (Knapp and Vogan, 1995, Theorem 11.178) for discrete-series Vogan packets of `U(p, q)` relative to `U(p) × U(q)`.

**Public declarations** (extracted from source; the module docstring lists none)

`stdHalfRho`, `strictAnti_stdHalfRho`, `IsRegularGap`, `isRegularGap_stdHalfRho`, `strictAnti_of_isRegularGap`, `chamberSubsets`, `card_chamberSubsets`, `shuffleRank`, `shuffleRank_lt`, `shuffleRank_bijective`, `shufflePerm`, `shufflePerm_lt_card_iff`, `shufflePerm_symm_strictMono`, `chamberWeight`, `rootVec`, `sum_rootVec`, `compactPosRoots`, `noncompactPosRoots`, `chamberPosRoots`, `disjoint_compact_noncompact`, `compact_union_noncompact_eq`, `card_compactPosRoots`, `card_chamberPosRoots_chamberWeight`, `card_noncompactPosRoots`, `halfRootSum`, `halfRootSum_chamber_decomp`, `halfRootSum_chamber_eq_perm`, `blattnerParam`, `blattnerParam_add_two_rho_c`, `two_mul_blattnerParam_apply`, `IsBlockDominant`, `isBlockDominant_blattnerParam`, `innerWeight`, `weightNormSq`, `innerWeight_rootVec`, `weightNormSq_nonneg`, `kostantSolutions`, `mem_kostantSolutions_iff`, `kostantSolutions_zero`, `noncompactKostant` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Hecht-Schmid Minimal `K`-Types and Chamber Separation for `U(p, q)`. (57 declarations; Kobayashi 1998; Aizenbud, Gourevitch, Rallis & Schiffmann 2010)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kobayashi 1998](https://doi.org/10.1007/s002220050203), *Discrete decomposability of the restriction of A_q(λ) with respect to reductive subgroups II*; [Aizenbud, Gourevitch, Rallis & Schiffmann 2010](https://doi.org/10.4007/annals.2010.172.1407), *Multiplicity one theorems*


### Generalized Biholomorphic Cayley Transform and Siegel Automorphy on Hermitian Tube Domains

`PaperLib.RepresentationTheory.RealReductive.HermitianCayleyTube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/HermitianCayleyTube.lean) · 37 public theorems · 49 definitions · 1,483 lines

This module formalizes A. Koranyi and J. A. Wolf's generalized Cayley transform `c(Z) = i (I_r + Z) (I_r - Z)⁻¹` mapping the bounded matrix ball `D_r = {Z ∈ M_r(ℂ) : I_r - Zᴴ Z > 0}` onto the Hermitian tube domain `T_r = {W ∈ M_r(ℂ) : (2i)⁻¹ (W - Wᴴ) > 0}` for `U(r, r)` at genus `r ≥ 2`, together with G. Shimura's fractional-linear action and Siegel automorphy cocycle `j(g, W) = det(C_g W + D_g)`.

**Public declarations** (extracted from source; the module docstring lists none)

`hermitian_skewHermitian_decomp`, `hermRealPart`, `hermImagPart`, `twoPointKernel`, `tubeBasepoint`, `ballDefect`, `IsBallMatrix`, `ballMatrixSet`, `IsTubeMatrix`, `tubeMatrixSet`, `conjTranspose_twoPointKernel`, `isHermitian_parts_and_defect`, `cartesian_splitting_unique`, `hermImagPart_tubeBasepoint`, `origin_and_basepoint_mem`, `norm_mulVec_lt_of_isBallMatrix`, `isUnit_det_one_sub_of_isBallMatrix`, `isUnit_det_add_of_isTubeMatrix`, `cayleyMap`, `invCayleyMap`, `cayley_basepoint_and_comm`, `twoPointKernel_cayleyMap`, `hermImagPart_cayleyMap`, `ballDefect_invCayleyMap`, `cayley_shift_identities`, `cayley_left_right_inverse`, `cayley_bijOn_ball_tube`, `det_hermImagPart_cayleyMap`, `ballGramForm`, `tubeGramForm`, `cayleyConjBlock`, `invConjBlock`, `IsBallGroup`, `IsTubeGroup`, `gramForm_hermitian_involutive`, `cayleyConjBlock_intertwine`, `cayleyGroupConj`, `invGroupConj`, `ballGroupSubmonoid`, `tubeGroupSubmonoid` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Generalized Biholomorphic Cayley Transform and Siegel Automorphy on Hermitian Tube Domains. (37 declarations; Kudla 1986; Weil 1964)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kudla 1986](https://doi.org/10.1007/bf01388961), *On the local theta-correspondence*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Hermitian Transposition and Invariant Functionals for Unitary Pairs

`PaperLib.RepresentationTheory.RealReductive.InvariantDistributionTranspose` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/InvariantDistributionTranspose.lean) · 63 public theorems · 44 definitions · 1,439 lines

Flags: 1 formalization caveat

Concrete matrix and linear-functional formalization of the Gelfand-Kazhdan anti-involution criterion of Aizenbud, Gourevitch, Rallis, and Schiffmann (2010) and Sun and Zhu (2012) for codimension-one unitary pairs $U(V_0) \subset U(V_1)$.

**Public declarations** (extracted from source; the module docstring lists none)

`signatureSign`, `signatureSign_sq`, `signatureGram`, `signatureGram_conj`, `signatureGram_mul_self`, `signatureGram_det`, `IsInvolutiveGram`, `isInvolutiveGram_sig`, `IsGramUnitary`, `isGramUnitary_one`, `isGramUnitary_mul`, `unitary_inv_eq`, `isGramUnitary_inv`, `IsGramSkew`, `IsGramHermitian`, `lieBracket`, `adjointAct`, `isGramSkew_add`, `isGramSkew_lieBracket`, `isGramSkew_adjointAct`, `isGramHermitian_adjoint`, `cayleyOfSkew`, `isGramUnitary_cayley`, `entryStar`, `entryStar_involutive`, `entryStar_mul`, `isGramUnitary_entryStar`, `isGramSkew_entryStar`, `tauMap`, `tauMap_involutive`, `tauMap_mul`, `tauMap_pow`, `tauMap_lieBracket`, `tauMap_eq_entryStar_inv`, `isGramUnitary_tauMap`, `isGramSkew_tauMap`, `isGramHermitian_tauMap`, `borderMat`, `headEntry`, `topBorder` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Hermitian Transposition and Invariant Functionals for Unitary Pairs. (63 declarations; Kobayashi 1998; Aizenbud, Gourevitch, Rallis & Schiffmann 2010)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kobayashi 1998](https://doi.org/10.1007/s002220050203), *Discrete decomposability of the restriction of A_q(λ) with respect to reductive subgroups II*; [Aizenbud, Gourevitch, Rallis & Schiffmann 2010](https://doi.org/10.4007/annals.2010.172.1407), *Multiplicity one theorems*


### Noncompact Kostant Partition Sums for Unitary Groups of Signature `(p, q)`

`PaperLib.RepresentationTheory.RealReductive.KostantPartitionSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/KostantPartitionSum.lean) · 53 public theorems · 30 definitions · 1,448 lines

Combinatorics, pointed-cone geometry, single-root step recursion, finite inclusion-exclusion inversion, analytic generating series on contracting torus and open polydisk domains, and closed low-rank formulas for the noncompact Kostant partition function `Q_{p, q}(ν)` of `G = U(p, q)` (`p + q ≥ 2`), following H. Hecht and W. Schmid (1975, *Invent. Math.* 31, 129-154) and A. W. Knapp (1986, *Representation Theory of Semisimple Groups*, Ch. XII).

**Public declarations** (extracted from source; the module docstring lists none)

`rootVec`, `rootVec_self`, `rootVec_swap`, `sum_rootVec`, `dotWeight`, `dotWeight_zero_right`, `dotWeight_add_right`, `dotWeight_neg_right`, `dotWeight_sub_right`, `dotWeight_zsmul_right`, `dotWeight_rootVec`, `IsNoncompactPair`, `isNoncompactPair_swap`, `ne_of_isNoncompactPair`, `allNoncompactPairs`, `card_allNoncompactPairs`, `IsRegularChamber`, `noncompactPairs`, `dotWeight_pos_of_mem`, `card_noncompactPairs`, `splitRank`, `splitRank_self`, `splitRank_symm`, `IsStronglyOrthog`, `card_le_splitRank`, `exists_stronglyOrthog_max`, `subsetRootSum`, `subsetRootSum_empty`, `subsetRootSum_zero`, `subsetRootSum_apply`, `dotWeight_subsetRootSum`, `IsOpenHalfspace`, `isOpenHalfSpace_chamber`, `SubsetDecomp`, `finite_subsetDecomp`, `KostantDecomp`, `kostantCount`, `noncompactCone`, `kostantCount_zero`, `kostantCount_pos_iff` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Noncompact Kostant Partition Sums for Unitary Groups of Signature `(p, q)`. (53 declarations; Knapp & Zuckerman 1982; Vogan 1979)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Knapp & Zuckerman 1982](https://doi.org/10.2307/2007019), *Classification of Irreducible Tempered Representations of Semisimple Groups*; [Vogan 1979](https://doi.org/10.2307/1971266), *The Algebraic Structure of the Representations of Semisimple Lie Groups. I*


### The Oscillator Semigroup, Siegel Contraction Disk, and Gaussian Kernel Calculus

`PaperLib.RepresentationTheory.RealReductive.OscillatorSemigroupKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/OscillatorSemigroupKernel.lean) · 55 public theorems · 40 definitions · 1,444 lines

Flags: 2 formalization caveats

Analytic and algebraic foundations of Howe's contraction oscillator semigroup $\mathcal{H}^0$, the Siegel--Cayley contraction transform, Bargmann--Fock nuclearity, and Schur-complement Gaussian kernel composition with metaplectic cocycle scalars.

**Public declarations** (extracted from source; the module docstring lists none)

`dualPairDim`, `dualPairDim_eq`, `four_le_dualPairDim`, `siegelReal`, `siegelImag`, `siegelMat`, `siegelReal_siegelMat`, `siegelImag_siegelMat`, `siegelMat_real_imag`, `siegelMat_transpose`, `IsSiegelUpper`, `isSiegelUpper_siegelMat_iff`, `isSiegelUpper_det_imag_pos`, `realToComplex`, `realToComplex_zero`, `im_realToComplex_mulVec`, `isUnit_det_add_I_of_posSemidef`, `isSiegelUpper_units_det`, `spectralFloor`, `spectralFloor_pos_and_le`, `quadPairForm`, `oscillatorKernel`, `oscillatorKernel_zero_zero`, `norm_oscillatorKernel`, `norm_oscillatorKernel_le`, `integrable_oscillatorKernel_sq`, `l2NormSq_oscillatorKernel`, `spaceKernel`, `spaceKernel_integrable_and_l2`, `siegelCayley`, `siegelInvCayley`, `siegelCayley_eq_inv_mul`, `siegelCayley_isSymm`, `siegelInvCayley_isSymm`, `cayleyDefect_eq`, `norm_siegelCayley_mulVec_lt`, `siegelInvCayley_siegelCayley`, `siegelCayley_siegelInvCayley`, `scalarCayley_lt_one`, `modeWeight` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for The Oscillator Semigroup, Siegel Contraction Disk, and Gaussian Kernel Calculus. (55 declarations; Kudla 1986; Weil 1964)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kudla 1986](https://doi.org/10.1007/bf01388961), *On the local theta-correspondence*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Parthasarathy's Dirac-Casimir Square Identity and Unitary Dirac Inequality on `U(p, q)`

`PaperLib.RepresentationTheory.RealReductive.ParthasarathyCasimir` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/ParthasarathyCasimir.lean) · 81 public theorems · 57 definitions · 1,450 lines

Algebraic Dirac theory of Parthasarathy (1972) and Huang-Pandzic (2006) for `u(p, q)`.

**Public declarations** (extracted from source; the module docstring lists none)

`basisWeight`, `rootVec`, `weightDot`, `weightNormSq`, `weightDot_comm`, `weightNormSq_add`, `weightNormSq_neg`, `weightDot_basisWeight`, `weightDot_rootVec`, `weightNormSq_zero`, `weightNormSq_nonneg`, `weylAct`, `weylAct_one`, `weightNormSq_weylAct`, `leftBlock`, `rightBlock`, `leftBlock_injective`, `rightBlock_injective`, `leftBlock_ne_rightBlock`, `posRootsG`, `posRootsK`, `posRootsN`, `noncompactRoot`, `noncompactRoot_leftBlock`, `disjoint_posRootsK_posRootsN`, `posRootsK_union_posRootsN`, `card_posRootsG`, `card_posRootsN`, `choose_two_split`, `card_posRootsK`, `rhoG`, `rhoK`, `rhoN`, `rhoG_eq_rhoK_add_rhoN`, `rhoN_apply`, `weightDot_rhoK_rhoN`, `weightNormSq_rhoG_eq_add`, `casimirScalarG`, `casimirScalarK`, `diracScalar_combine` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Parthasarathy's Dirac-Casimir Square Identity and Unitary Dirac Inequality on `U(p, q)`. (81 declarations; Vogan 1984; Salamanca-Riba & Vogan 1998)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Vogan 1984](https://doi.org/10.2307/2007074), *Unitarizability of Certain Series of Representations*; [Salamanca-Riba & Vogan 1998](https://doi.org/10.2307/121036), *On the Classification of Unitary Representations of Real Reductive Groups*


### Paul's First-Occurrence Conservation Law for Real Unitary Theta Lifts

`PaperLib.RepresentationTheory.RealReductive.PaulConservationIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/PaulConservationIndex.lean) · 45 public theorems · 22 definitions · 775 lines

For a reductive dual pair `(U(r, s), U(p, q))` inside `Sp(2(r + s)(p + q), ℝ)`, real indefinite Hermitian spaces `V_{p, q}` over `ℂ/ℝ` are organized into Witt towers `V_d = {V_{p₀(d)+t, q₀(d)+t}}` indexed by fixed signature difference `d = p - q ∈ ℤ`, where the step-`t` space has ambient dimension `m_t(d) = |d| + 2 t` and relative `ℝ`-split rank (Witt index) `min(p, q) = t`.

**Main declarations**

- `RealReductive.PaulConservationIndex.HermitianSignature`
- `RealReductive.PaulConservationIndex.HermitianSignature.gramMatrix`
- `RealReductive.PaulConservationIndex.HermitianSignature.gramMatrix_signature_eq_signatureDiff`
- `RealReductive.PaulConservationIndex.HermitianSignature.le_splitRank_of_isIsotropicSubspaceMap`
- `RealReductive.PaulConservationIndex.wittTowerSig`
- `RealReductive.PaulConservationIndex.IsComplementaryTowerPair`
- `RealReductive.PaulConservationIndex.two_mul_add_two_le_sum_of_complementary_isotropic`

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Paul's First-Occurrence Conservation Law for Real Unitary Theta Lifts. (45 declarations; Paul 1998; Li 1989)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Paul 1998](https://doi.org/10.1006/jfan.1998.3330), *Howe Correspondence for Real Unitary Groups*; [Li 1989](https://doi.org/10.1007/bf01389041), *Singular unitary representations of classical groups*


### Korányi–Wolf Shilov Boundary Orbits and Siegel–Weil Support Filtrations

`PaperLib.RepresentationTheory.RealReductive.ShilovBoundaryOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/ShilovBoundaryOrbit.lean) · 38 public theorems · 25 definitions · 1,488 lines

Korányi–Wolf orbit stratification of the unitary Shilov boundary $S_r = U(r)$ under the real Siegel parabolic $P_r = \mathrm{GL}_r(\mathbb{C}) \ltimes \mathrm{Herm}_r(\mathbb{C})$ and its archimedean Siegel–Weil support and vanishing filtrations (Korányi–Wolf, Ann. of Math. (2) 81 (1965), 265–288, Thm. 4.6 & Sec. 6, and Shimura, *Arithmeticity in the Theory of Automorphic Forms*, AMS, 2000, Ch. I, Sec. 3–4).

**Public declarations** (extracted from source; the module docstring lists none)

`bergmanDefect`, `defectOp`, `defectRank`, `defectNullity`, `mem_unitary_iff_bergmanDefect_zero`, `bergmanDefect_radial_tendsto`, `defectRank_add_defectNullity`, `defectRank_one`, `defectRank_eq_self_iff_isUnit_det`, `siegelTubeAct`, `cayleyToUnit`, `unitToCayley`, `siegelBallAct`, `isHermitian_siegelTubeAct`, `rank_siegelTubeAct_zero`, `isUnit_det_add_complexI`, `cayleyToUnit_mem_openCell`, `unitToCayley_isHermitian_inv`, `exists_siegelTube_cayley_trans`, `siegelBallAct_mem_and_defectRank`, `siegelBallAct_cayleyToUnit`, `siegelBallAct_unitary_conj`, `shilovCell`, `diagOrbitRep`, `projFirst`, `partialCayley`, `natCard_orbitIndex`, `diagOrbitRep_mem_shilovCell`, `shilovCell_nonempty_and_disjoint`, `iUnion_shilovCell_eq_unitary`, `partialCayley_mem_shilovCell`, `partialCayley_zero_and_top`, `exists_partialCayley_conj`, `shilovCell_eq_siegelOrbit`, `not_isUnit_det_defect_of_lt`, `closedStage`, `degenCurve`, `vanishSubmod`, `minorTest`, `IsStageSupported` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Korányi–Wolf Shilov Boundary Orbits and Siegel–Weil Support Filtrations. (38 declarations; Paul 1998; Li 1989)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Paul 1998](https://doi.org/10.1006/jfan.1998.3330), *Howe Correspondence for Real Unitary Groups*; [Li 1989](https://doi.org/10.1007/bf01389041), *Singular unitary representations of classical groups*


### The Lion--Vergne Ternary Maslov Index and Metaplectic Cocycle

`PaperLib.RepresentationTheory.RealReductive.TernaryMaslovCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/TernaryMaslovCocycle.lean) · 77 public theorems · 36 definitions · 1,419 lines

Symplectic pairings (`IsSymplecticForm`, `stdSymplecticForm`, `symplecticAutSubgroup`), Lagrangian graphs (`IsLagrangian`, `symmGraph`), Sylvester signatures (`quadSignature`, `symmSignature`, `isHermitian_of_isSymm`), the ternary Maslov index (`ternaryMaslov`, `ternaryMaslov_cocycle`), and the metaplectic cocycle (`weilFactor`, `metaplecticCocycle`, `GraphTriple`, `rankTwoTriple`, `rankFourTriple`) after G. Lion and M. Vergne (1980), Part I, Sec. 1.5--1.7.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSymplecticForm`, `symplecticProd`, `IsSymplecticForm.symplecticProd`, `stdSymplecticMat`, `transpose_stdSymplecticMat`, `stdSymplecticMat_mul_self`, `stdSymplecticForm`, `stdSymplecticForm_apply`, `stdSymplecticForm_eq_gram`, `isSymplecticForm_std`, `finrank_stdSymplectic`, `half_finrank_stdSymplectic`, `IsSymplecticMat`, `isSymplecticMat_one`, `IsSymplecticMat.mul`, `symplecticMatInv`, `symplecticMatInv_mul_self`, `IsSymplecticMat.inv_mem`, `IsSymplectomorphism`, `symplecticAutSubgroup`, `symplecticMatAut`, `isSymplectomorphism_matAut`, `tensorSymmMat`, `isSymm_tensorSymmMat`, `tensorSymmMat_sub_right`, `IsIsotropic`, `IsLagrangian`, `IsLagrangian.isIsotropic`, `IsLagrangian.two_mul_finrank`, `IsLagrangian.finrank_eq_half`, `isLagrangian_iff_finrank`, `isCompl_iff_inf_eq_bot`, `symplecticAct`, `symplecticAct_one`, `symplecticAct_mul`, `isLagrangian_symplecticAct_iff`, `verticalLagrangian`, `finrank_verticalLagrangian`, `isLagrangian_vertical`, `symmGraph` …

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for The Lion--Vergne Ternary Maslov Index and Metaplectic Cocycle. (77 declarations; Kudla 1986; Weil 1964)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Kudla 1986](https://doi.org/10.1007/bf01388961), *On the local theta-correspondence*; [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*


### Harish-Chandra Discrete Series Exhaustion on `U(p, q)`

`PaperLib.RepresentationTheory.RealReductive.UnitaryDiscreteExhaustion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RealReductive/UnitaryDiscreteExhaustion.lean) · 73 public theorems · 36 definitions · 1,366 lines

This module formalizes Harish-Chandra's discrete-series uniqueness and exhaustion theorems on the indefinite unitary group $U(p, q)$ ($1 \le p + q$) restricted to its compact elliptic maximal torus $T \simeq U(1)^{p+q} \subset U(p) \times U(q)$, following Harish-Chandra (1966), *Discrete series for semisimple Lie groups. II. Explicit determination of the characters*, Acta Math. **116**, 1-111, Theorems 13 and 16, and A. W. Knapp (1986), *Representation Theory of Semisimple Groups: An Overview Based on Examples*, Princeton Math. Ser. 36, Princeton Univ. Press, Theorems 9.20 and 12.21.

**Main declarations**

- **Compact vs. full Weyl group coset index**: `embedCompactWeyl`, `compactWeylHom`, `IsBlockPreserving`, `sign_embedCompact`, `isBlock_range`, `card_blockSubgroup`, `weylCoset_index`, `choose_pos_weyl`.
- **Shifted Harish-Chandra lattice and chamber combinatorics**: `twoRhoG`, `IsHCParity`, `IsRegularHC`, `IsCompactDominant`, `IsChamberParam`, `actPermParam`, `actCompactParam`, `unique_compactSort`, `pSubsets`, `shufOfSub`, `orbitChambers`, `card_orbitChambers`.
- **Regular elliptic torus, Weyl denominator, and character formula**: `IsRegularTorus`, `IsUnitTorus`, `weylDenom`, `weylDenom_nonzero`, `weylDenom_perm`, `hcUnitarySign`, `hcExp`, `torusMonom`, `hcNumerator`, `hcRegChar`, `chamberSign`, `hcTrueChar`, `regChar_torus`, `trueChar_param`, `tempered_trueChar`.
- **Harish-Chandra orthogonality and uniqueness**: `altCharInner`, `altInner_self`, `altInner_orthog`, `unique_regChar`, `unique_trueChar`, `InfCharMatch`, `infChar_perm`, `casimirSum`, `casimirSum_eq`.
- **Low-rank verifications and sharpness**: concrete ground instances and sharpness counterexamples on $U(1, 1)$ and $U(2, 1)$.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Harish-Chandra Discrete Series Exhaustion on `U(p, q)`. (73 declarations; Knapp & Zuckerman 1982; Wallach 1979)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Gangolli & Varadarajan 1988](https://doi.org/10.1007/978-3-642-72956-0), *Harmonic Analysis of Spherical Functions on Real Reductive Groups*; [Knapp & Zuckerman 1982](https://doi.org/10.2307/2007019), *Classification of Irreducible Tempered Representations of Semisimple Groups*; [Wallach 1979](https://doi.org/10.1090/s0002-9947-79-99965-3), *The analytic continuation of the discrete series. II*


