# Channel Capacity — IdentificationConverse – WiretapSecrecyCode

Area `PaperLib.InformationTheory.ChannelCapacity` of DeepMind's PaperLib: 115 modules, 3,687 public theorems, 933 definitions. This file is part 2 of 2 (43 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IdentificationConverse` | 16 | Ahlswede–Dueck–Winter Strong Converse and Identification Capacity Theorem |
| `InformationSpectrum` | 34 | Information-Spectrum Channel Coding: Feinstein's Lemma and Verdú–Han Capacity |
| `InformationSpectrumExt` | 34 | Information-Spectrum Limits in Probability and Spectral Inf-Mutual Information |
| `InterferenceAlignment` | 24 | Asymptotic SIMO Interference Alignment and Zero-Forcing Stream Bounds |
| `InterferenceAlignment/PolynomialRank` | 17 | Polynomial Nonvanishing and Interference Alignment Reduced Matrix Rank |
| `InterferenceAlignment/SIMOAlgebra` | 27 | SIMO Interference Alignment Algebra and MIMO-to-SIMO Reduction |
| `KernelBlahutArimoto` | 51 | Blahut–Arimoto Convergence for General Markov Kernels and Averaged Kernel Families |
| `LiangPoorCMAC` | 6 | Liang–Poor Achievable Secrecy Region for Cognitive Multiple-Access Channels |
| `MAryErasure` | 51 | $m$-ary Erasure Channels, Dispersion, Resilience Thresholds, and Greedy Water-Filling |
| `MacCommonCoding` | 10 | Slepian–Wolf Coding Theorem for the Two-User DM-MAC with a Common Message |
| `MacCommonDensities` | 60 | Information Densities, Variances, and Chebyshev Concentration for the Two-User DM-MAC |
| `MacCommonMessage` | 12 | Two-User Multiple-Access Channel with Common Message: Block Codes and Superposition Laws |
| `MimoCapacity/CdsParameterCalculus` | 2 | Parameter Continuity and Exact Differentiation for Weichselberger CDS Equivalents |
| `MimoCapacity/CdsStability` | 11 | Stability and Thompson Multiplicative Contraction for CDS Deterministic Equivalents |
| `MimoCapacity/ErgodicRateCalculus` | 2 | Parameter Continuity and Exact Differentiation for Weichselberger Ergodic Sum-Rates |
| `MimoCapacity/WeichselbergerApproximation` | 2 | Quantitative $O(N^{-1/2})$ Fixed-Point and Derivative Approximation for Weichselberger MIMO |
| `MimoCapacity/WeichselbergerConcentration` | 18 | Gaussian Poincaré Variance Bounds and Resolvent Calculus for Weichselberger MIMO Channels |
| `MimoCapacity/WeichselbergerDualDeriv` | 2 | Entrywise Dual-Resolvent Stein Identity and Directional Calculus for Weichselberger MIMO Channels |
| `MimoCapacity/WeichselbergerDualStein` | 1 | Exact Complex Gaussian Dual-Resolvent Stein Identity for Weichselberger MIMO Channels |
| `MimoCapacity/WeichselbergerResolvent` | 36 | Weichselberger MIMO Channel Resolvents, Woodbury Identities, and Complex Gaussian Stein IBP |
| `MimoCapacity/WeichselbergerStein` | 1 | Exact Complex Gaussian Stein Identities for Weichselberger MIMO Resolvents |
| `MimoCapacity/WeichselbergerSteinApprox` | 3 | Quantitative $O(N^{-1/2})$ Stein Approximation Bounds for Weichselberger MIMO Resolvents |
| `Mismatched` | 43 | Mismatched Channel Mutual Information, Maximum-Likelihood Decoding, and Achievability |
| `MultipleAccess` | 30 | Two-User Multiple-Access Channels, Block Codes, and Dominant Face Geometry |
| `MultipleAccessChannel/CapacityRegion` | 55 | Gaussian Multiple Access Channel Polymatroid Capacity Region |
| `NestedLinearMAC` | 18 | Nested Linear Code Compute--Forward Multiple-Access Rate Regions |
| `NomaChannel` | 69 | Baseband Non-Orthogonal Multiple Access (NOMA) Channels and QoS Power Allocation |
| `OutputSymmetric` | 57 | Binary-Input Output-Symmetric (BIOS) Discrete Memoryless Channels |
| `ParallelGaussianWaterfilling` | 39 | Parallel Gaussian Water-Filling Power Allocation and Capacity Optimality |
| `RadioPropagation/CloseInLoss` | 89 | Close-In Free-Space Reference Path Loss Models with Diffraction and Shadow Fading |
| `RadioPropagation/Decibel` | 97 | Decibel and dBm Power Algebra and Non-Coherent Aggregation |
| `RadioPropagation/SlantPath` | 71 | Friis Free-Space Path Loss, Specific Attenuation, and Slant-Path Geometry |
| `Relay/CompressForwardCoupling` | 16 | Leave-One-Out Ensemble Coupling and Conditional Stage Independence for Compress-Forward |
| `Relay/CompressForwardDecoding` | 12 | Forward Layered Compress-Forward Decoding and Ordered-Partition Achievability |
| `Relay/CompressForwardEnsemble` | 26 | Multi-Block Compress-Forward Random Codebook Ensemble and Marginal Invariance |
| `Relay/CompressForwardPacking` | 20 | Compress-Forward Stage and Source Packing Bounds |
| `Relay/LayeredPartitionEntropy` | 24 | Conditional Channel Laws and Stage-Sum Entropy Telescoping for Ordered Relay Partitions |
| `Relay/RelayMarkovCovering` | 10 | Single-Block Multivariate Markov Covering for Compress-Forward Relay Networks |
| `SimplexCapacity` | 27 | Simplex Set Channel Capacity, Information Radius, and Carathéodory Reduction |
| `SoftCovering` | 12 | Total-Variation Data Processing and Soft Covering Lemmas |
| `WaterFilling` | 66 | Water-Filling Power Allocation over Parallel and Matrix Gaussian Channels |
| `WiretapChannel` | 47 | Single-Letter Wiretap Secrecy Rates, Side-Information Cancellation, and Additive-Noise Entropy |
| `WiretapSecrecyCode/Basic` | 75 | Discrete Memoryless Wiretap Secrecy Codes, Rényi Measures, and Smooth Max-Information |

### Ahlswede–Dueck–Winter Strong Converse and Identification Capacity Theorem

`PaperLib.InformationTheory.ChannelCapacity.IdentificationConverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/IdentificationConverse.lean) · 16 public theorems · 6 definitions · 1,455 lines

This module proves the **Ahlswede–Dueck–Winter strong converse** for randomized identification over discrete memoryless channels (Ahlswede–Dueck 1989; Ahlswede–Winter 2002), together with the **Ahlswede–Dueck direct coding theorem** establishing that identification capacity equals Shannon's single-letter mutual-information capacity: $C_{\mathrm{ID}}(W) = C(W)$.

**Main declarations**

- `InformationTheory.pmf_pi_exp_mul_sum_le`, `InformationTheory.pmf_pi_sum_ge_le_exp`, `InformationTheory.pmf_pi_sum_le_le_exp`, `InformationTheory.pmf_pi_abs_sum_sub_ge_le`.
- `InformationTheory.ahlswedeDueckWinter_strong_converse`, `InformationTheory.logb_le_of_isErrorBounded_id`, `InformationTheory.maxIdCodeSize_le_two_pow_two_pow`, `InformationTheory.logb_maxIdCodeSize_le`.
- `InformationTheory.IsAchievableIdRate.le_infoCapacity`, `InformationTheory.idCapacity_le_infoCapacity`.
- `InformationTheory.isAchievableIdRate_of_lt_infoCapacity`, `InformationTheory.infoCapacity_le_idCapacity`, `InformationTheory.idCapacity_eq_infoCapacity`.
- `InformationTheory.idCapacity_binarySymmetricChannel`, `InformationTheory.idCapacity_binarySymmetricChannel_quarter`, `InformationTheory.isAchievableIdRate_binarySymmetricChannel_quarter`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*; [Ahlswede & Dueck 1989](https://doi.org/10.1109/18.42172), *Identification via channels*; [Ahlswede & Winter 2002](https://doi.org/10.1109/18.985947), *Strong converse for identification via quantum channels*


### Information-Spectrum Channel Coding: Feinstein's Lemma and Verdú–Han Capacity

`PaperLib.InformationTheory.ChannelCapacity.InformationSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/InformationSpectrum.lean) · 34 public theorems · 5 definitions · 1,451 lines

Flags: 1 formalization caveat

Single-shot information density and its lower tail probability for discrete channels, Feinstein's random-coding threshold achievability lemma (1954), Verdú–Han's general threshold converse lemma (1994), and Verdú–Han's general channel capacity theorem (1994, Theorem 1) equating the operational capacity of an arbitrary sequence of finite discrete channels to the supremum over input sequences of the spectral inf-information rate, together with exact evaluations for the noiseless and constant binary channel sequences. All proofs are carried out under standard Lean axioms.

**Main declarations**

- `InformationTheory.infoDensity`, `InformationTheory.infoDensity_def`, `InformationTheory.infoDensity_pure`, `InformationTheory.infoDensity_eq_log_joint_sub_of_pos`.
- `InformationTheory.infoTailProb`, `InformationTheory.infoTailProb_def`, `InformationTheory.infoTailProb_nonneg`, `InformationTheory.infoTailProb_le_one`, `InformationTheory.infoTailProb_mono`, `InformationTheory.infoTailProb_eq_sum_infoDensity_le`, `InformationTheory.infoTailProb_le_exp`, `InformationTheory.one_sub_card_left_mul_exp_neg_le_infoTailProb`, `InformationTheory.one_sub_card_right_mul_exp_neg_le_infoTailProb`, `InformationTheory.infoTailProb_uniformFintype_map_eq_one_of_le_exp`.
- `InformationTheory.exists_code_avgDecoderErrProb_le` (Feinstein's random-coding achievability).
- `InformationTheory.infoTailProb_le_avgDecoderErrProb_add` (Verdú–Han threshold converse).
- `InformationTheory.seqPlimInfInfoRate`, `InformationTheory.IsAchievableSeqRate`, `InformationTheory.seqOperationalCapacity`, `InformationTheory.exists_codes_supp_of_lt_seqPlimInfInfoRate`, `InformationTheory.isAchievableSeqRate_of_lt_seqPlimInfInfoRate`, `InformationTheory.IsAchievableSeqRate.tendsto_infoTailProb_of_codes`, `InformationTheory.IsAchievableSeqRate.le_seqPlimInfInfoRate_of_codes`, `InformationTheory.IsAchievableSeqRate.exists_le_seqPlimInfInfoRate`, `InformationTheory.seqPlimInfInfoRate_le_log_of_card_le`, `InformationTheory.bddAbove_range_seqPlimInfInfoRate_of_card_le`, `InformationTheory.bddAbove_isAchievableSeqRate_iff_bddAbove_range_seqPlimInfInfoRate`, `InformationTheory.seqPlimInfInfoRate_le_seqOperationalCapacity`, `InformationTheory.seqOperationalCapacity_eq_sSup_seqPlimInfInfoRate`.
- `InformationTheory.seqOperationalCapacity_pure_bool`, `InformationTheory.seqOperationalCapacity_const_uniform_bool`.

**Sources**: [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Verdú & Han 1994](https://doi.org/10.1109/18.335960), *A general formula for channel capacity*; [Hayashi 2009](https://doi.org/10.1109/tit.2009.2030478), *Information Spectrum Approach to Second-Order Coding Rate in Channel Coding*


### Information-Spectrum Limits in Probability and Spectral Inf-Mutual Information

`PaperLib.InformationTheory.ChannelCapacity.InformationSpectrumExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/InformationSpectrumExt.lean) · 34 public theorems · 4 definitions · 1,008 lines

Flags: 1 formalization caveat

Foundational information-spectrum primitives (Han 2003): limit inferior and limit superior in probability (`ProbabilityTheory.probLiminf`, `ProbabilityTheory.probLimsup`) along sequences of probability spaces, monotonicity, convergence-in-probability and almost-sure collapse to constants, normalized multi-letter channel information density (`InformationTheory.generalInfoDensity`), spectral inf-mutual information rate (`InformationTheory.spectralInfMutualInfo`), non-asymptotic threshold change-of-measure bounds, nonnegativity, and finite-alphabet cardinality upper bounds.

**Main declarations**

- `ProbabilityTheory.probLiminf`, `ProbabilityTheory.probLimsup`: limit inferior and limit superior in probability for sequences of real-valued random variables.
- `ProbabilityTheory.probLiminf_eq_of_tendsto_prob`, `ProbabilityTheory.probLiminf_const_space_eq_of_ae_tendsto`, `ProbabilityTheory.probLimsup_eq_of_tendsto_prob`, `ProbabilityTheory.probLiminf_le_probLimsup`: convergence-to-constant and ordering properties.
- `InformationTheory.generalInfoDensity`, `InformationTheory.spectralInfMutualInfo`: normalized natural-logarithm information density and spectral inf-mutual information rate for general multi-letter discrete channels.
- `InformationTheory.prob_generalInfoDensity_lt_neg_le`, `InformationTheory.prob_generalInfoDensity_ge_log_card_left_add_le`, `InformationTheory.prob_generalInfoDensity_ge_log_card_right_add_le`, `InformationTheory.spectralInfMutualInfo_nonneg`, `InformationTheory.spectralInfMutualInfo_le_log_card_left`, `InformationTheory.spectralInfMutualInfo_le_log_card_right`: Feinstein/Verdú–Han threshold bounds, nonnegativity, and alphabet cardinality upper bounds.

**Sources**: [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Verdú & Han 1994](https://doi.org/10.1109/18.335960), *A general formula for channel capacity*


### Asymptotic SIMO Interference Alignment and Zero-Forcing Stream Bounds

`PaperLib.InformationTheory.ChannelCapacity.InterferenceAlignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/InterferenceAlignment.lean) · 24 public theorems · 8 definitions · 941 lines

Flags: 2 formalization caveats

Time-varying block-diagonal interference channel matrices, zero-forcing interference alignment profiles, universal matrix-rank bounds on achievable per-user stream counts, Gou–Jafar SIMO rational-dimension parameters, unconditional two-user SISO alignment almost everywhere, a sharpness counterexample when $N_T > N_R$, Gou–Jafar's generic SIMO interference alignment theorem (proved unconditionally under standard Lean axioms), and the resulting asymptotic degrees-of-freedom limit.

**Main declarations**

- `InformationTheory.iaEta`, `InformationTheory.iaRho`, `InformationTheory.iaExtensionLen`, `InformationTheory.iaSIMOStreamLen`, `InformationTheory.iaUserStreamLen`, `InformationTheory.sum_iaUserStreamLen_eq`.
- `InformationTheory.timeVaryingBlockMatrix`, `InformationTheory.timeVaryingBlockMatrix_def`, `InformationTheory.timeVaryingBlockMatrix_apply_prod`, `InformationTheory.timeVaryingBlockMatrix_apply`.
- `InformationTheory.IsZeroForcingAligned`, `InformationTheory.isZeroForcingAligned_iff`, `InformationTheory.IsZeroForcingAligned.card_le_height`, `InformationTheory.IsZeroForcingAligned.card_le_width`.
- `InformationTheory.iaChannelMeasure`, `InformationTheory.iaChannelMeasure_def`, `InformationTheory.sigmaFinite_iaChannelMeasure`, `InformationTheory.not_exists_isZeroForcingAligned_threeUserTwoByOne`, `InformationTheory.ae_exists_isZeroForcingAligned_twoUserSISO`.
- `InformationTheory.gouJafar_simo_interference_alignment`, `InformationTheory.tendsto_iaTotalStreamFraction`, `InformationTheory.ae_exists_isZeroForcingAligned_and_dof`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gou & Jafar 2010](https://doi.org/10.1109/tit.2010.2080830), *Degrees of Freedom of the K User M × N MIMO Interference Channel*; [Cadambe & Jafar 2008](https://doi.org/10.1109/tit.2008.926344), *Interference alignment and degrees of freedom of the K-user interference channel*


### Polynomial Nonvanishing and Interference Alignment Reduced Matrix Rank

`PaperLib.InformationTheory.ChannelCapacity.InterferenceAlignment.PolynomialRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/InterferenceAlignment/PolynomialRank.lean) · 17 public theorems · 33 definitions · 1,454 lines

This module develops multivariate polynomial nonvanishing, Lebesgue almost-everywhere nonvanishing over `ℂ`, matrix left inverses and submatrix rank characterizations, Kronecker-product injectivity and multivariate Vandermonde grids, degree-bound determinant extraction, a row-independent polynomial determinant criterion, and full-rank witnesses for the Gou–Jafar Case 1 and Case 2 reduced interference-alignment matrices.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_mvPolynomial_eval_ne_zero`, `exists_mvPolynomial_eval_snd_ne_zero`, `ae_mvPolynomial_eval_ne_zero`, `exists_leftInverse_of_mulVec_injective`, `mulVec_injective_iff_exists_submatrix_det_ne_zero`, `kronecker_mulVec_injective`, `monomialGridMatrix`, `monomialGridMatrix_apply`, `monomialGridMatrix_mulVec_injective`, `coeff_det_of_natDegree_le`, `det_independentRow_ne_zero`, `gouJafarCase1ReducedMatrix`, `gouJafarCase1ReducedMatrix_apply_inl`, `gouJafarCase1ReducedMatrix_apply_inr`, `exists_gouJafarCase1ReducedMatrix_mulVec_injective`, `GouJafarReducedCol`, `gouJafarReducedMatrix`, `gouJafarReducedMatrix_apply_inl`, `gouJafarReducedMatrix_apply_inr_inl`, `gouJafarReducedMatrix_apply_inr_inr`, `exists_gouJafarReducedMatrix_mulVec_injective`

**Sources**: [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Gou & Jafar 2010](https://doi.org/10.1109/tit.2010.2080830), *Degrees of Freedom of the K User M × N MIMO Interference Channel*; [Cadambe & Jafar 2008](https://doi.org/10.1109/tit.2008.926344), *Interference alignment and degrees of freedom of the K-user interference channel*; [Schwartz 1980](https://doi.org/10.1145/322217.322225), *Fast probabilistic algorithms for verification of polynomial identities*; [Zippel 1979](https://doi.org/10.1007/3-540-09519-5_73), *Probabilistic algorithms for sparse polynomials*


### SIMO Interference Alignment Algebra and MIMO-to-SIMO Reduction

`PaperLib.InformationTheory.ChannelCapacity.InterferenceAlignment.SIMOAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/InterferenceAlignment/SIMOAlgebra.lean) · 27 public theorems · 20 definitions · 924 lines

Algebraic and measure-theoretic machinery reducing a time-varying $K$-user $N_R \times N_T$ MIMO interference channel to a $(K N_T)$-user $R \times 1$ SIMO interference channel ($R = \lfloor N_R / N_T \rfloor$), together with Cramer-rule polynomial alignment, monomial containment, and witness reductions from low-dimensional systems to full-rank matrices.

**Public declarations** (extracted from source; the module docstring lists none)

`simoRxIdx_lt`, `simoSubChannel`, `simoSubChannel_apply`, `ae_simoSubChannel_of_ae_volume`, `simoBlockChanMat`, `simoBlockChanMat_apply`, `exists_mimo_zf_of_simo_zf`, `iaRefIdx`, `iaRefIdx_def`, `iaRefIdx_ne_self`, `iaRefIdx_injective`, `iaRefIdx_lt_succ`, `IANonRef`, `IAVarIdx`, `card_iaVarIdx`, `SIMOChanIdx`, `SIMOWIdx`, `iaRefMatrixPoly`, `iaRefMatrixPoly_apply`, `iaRefDetPoly`, `iaRefDetPoly_def`, `iaAllRefDetPoly`, `iaAllRefDetPoly_def`, `iaCramerNumPoly`, `iaCramerNumPoly_def`, `iaRefDetPoly_mul_X_eq`, `iaClearedMonomPoly`, `iaClearedMonomPoly_def`, `iaDenomPoly`, `iaDenomPoly_def`, `IAStreamCol`, `card_iaStreamCol`, `iaSIMOPrecoder`, `iaSIMOPrecoder_apply`, `iaBoundaryNonRef`, `iaBoundaryNonRef_val`, `IABoundaryCol`, `IAInterfCol`, `iaFullPolyMat`, `iaFullPolyMat_apply_inl` …

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gou & Jafar 2010](https://doi.org/10.1109/tit.2010.2080830), *Degrees of Freedom of the K User M × N MIMO Interference Channel*; [Cadambe & Jafar 2008](https://doi.org/10.1109/tit.2008.926344), *Interference alignment and degrees of freedom of the K-user interference channel*


### Blahut–Arimoto Convergence for General Markov Kernels and Averaged Kernel Families

`PaperLib.InformationTheory.ChannelCapacity.KernelBlahutArimoto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/KernelBlahutArimoto.lean) · 51 public theorems · 10 definitions · 1,078 lines

This module develops the exponential-tilt Blahut–Arimoto algorithm (Arimoto 1972; Blahut 1972; Csiszár 1974; Csiszár–Tusnády 1984) for general Markov kernels $\kappa : K \leadsto Y$ with a finite nonempty input alphabet $K$ and an arbitrary measurable output space $Y$, as well as for averaged (compound / fading) channel families $\kappa : \Theta \to \mathrm{Kernel}\, K\, Y$ integrated against a probability measure $\mu_\Theta$.

**Main definitions**

- `PaperLib.InformationTheory.ChannelCapacity.baaTiltNorm`, `PaperLib.InformationTheory.ChannelCapacity.baaTiltStep`, `PaperLib.InformationTheory.ChannelCapacity.baaTiltSeq`: abstract exponential-tilt normalization, single-step update, and iterate sequence on `PMF K`.
- `PaperLib.InformationTheory.ChannelCapacity.kernelBaaDiv`, `PaperLib.InformationTheory.ChannelCapacity.kernelBaaStep`, `PaperLib.InformationTheory.ChannelCapacity.kernelBaaSeq`: conditional KL score, single-step Blahut–Arimoto update, and iterate sequence for a general Markov kernel.
- `PaperLib.InformationTheory.ChannelCapacity.avgChannelMutualInfo`, `PaperLib.InformationTheory.ChannelCapacity.avgBaaDiv`, `PaperLib.InformationTheory.ChannelCapacity.avgBaaStep`, `PaperLib.InformationTheory.ChannelCapacity.avgBaaSeq`: averaged mutual information, averaged conditional KL score, single-step update, and iterate sequence for a parameterized Markov kernel family.

**Main results**

- `PaperLib.InformationTheory.ChannelCapacity.discreteKLDiv_sub_discreteKLDiv_baaTiltStep`, `PaperLib.InformationTheory.ChannelCapacity.monotone_baaTiltSeq`, `PaperLib.InformationTheory.ChannelCapacity.baaTiltSeq_step_sub_le`, `PaperLib.InformationTheory.ChannelCapacity.baaTiltSeq_sub_le`, `PaperLib.InformationTheory.ChannelCapacity.tendsto_baaTiltSeq`: abstract log-ratio identity, monotone ascent, Arimoto–Csiszár telescoping $O(1/T)$ rate, and global convergence to the supremum.
- `PaperLib.InformationTheory.ChannelCapacity.klDiv_apply_comp_toMeasure_le`, `PaperLib.InformationTheory.ChannelCapacity.channelMutualInfo_toMeasure_le_log_card`, `PaperLib.InformationTheory.ChannelCapacity.toReal_channelMutualInfo_add_toReal_klDiv_comp`: automatic finiteness bounds and real-valued Kemperman–Golden identity for finite-input Markov kernels.
- `PaperLib.InformationTheory.ChannelCapacity.monotone_channelMutualInfo_kernelBaaSeq`, `PaperLib.InformationTheory.ChannelCapacity.channelMutualInfo_sub_kernelBaaSeq_le`, `PaperLib.InformationTheory.ChannelCapacity.channelMutualInfo_sub_kernelBaaSeq_uniform_le`, `PaperLib.InformationTheory.ChannelCapacity.tendsto_channelMutualInfo_kernelBaaSeq`: single Markov kernel Blahut–Arimoto monotonicity, $O(1/T)$ rate, and global convergence to capacity.
- `PaperLib.InformationTheory.ChannelCapacity.avgChannelMutualInfo_le_log_card`, `PaperLib.InformationTheory.ChannelCapacity.monotone_avgChannelMutualInfo_avgBaaSeq`, `PaperLib.InformationTheory.ChannelCapacity.avgChannelMutualInfo_sub_avgBaaSeq_le`, `PaperLib.InformationTheory.ChannelCapacity.avgChannelMutualInfo_sub_avgBaaSeq_uniform_le`, `PaperLib.InformationTheory.ChannelCapacity.tendsto_avgChannelMutualInfo_avgBaaSeq`: averaged / fading kernel family Blahut–Arimoto capacity bound, monotonicity, $O(1/T)$ rate, and global convergence.
- `PaperLib.InformationTheory.ChannelCapacity.kernelBaaStep_id_eq_uniformFintype`, `PaperLib.InformationTheory.ChannelCapacity.kernelBaaSeq_uniform_id_bool`, `PaperLib.InformationTheory.ChannelCapacity.exists_kernelBaaSeq_strict_improvement_id_bool`: one-step uniformization for noiseless identity channels and concrete Boolean fixed-point and strict-improvement benchmarks.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Arimoto 1972](https://doi.org/10.1109/tit.1972.1054753), *An algorithm for computing the capacity of arbitrary discrete memoryless channels*; [Blahut 1972](https://doi.org/10.1109/tit.1972.1054855), *Computation of channel capacity and rate-distortion functions*; [Csiszár & Tusnády 1984](https://zbmath.org/?q=an:0547.60004), *Information geometry and alternating minimization procedures*


### Liang–Poor Achievable Secrecy Region for Cognitive Multiple-Access Channels

`PaperLib.InformationTheory.ChannelCapacity.LiangPoorCMAC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/LiangPoorCMAC.lean) · 6 public theorems · 0 definitions · 298 lines

Unconditional proof of the Liang–Poor (2008) single-letter achievability theorem for discrete memoryless Cognitive Multiple-Access Channels with Confidential Messages (CMAC-CM), its topological closure corollary, and base-case and secrecy-penalty sharpness theorems, all proved under standard Lean axioms.

**Main results**

- `InformationTheory.liangPoor_cmac_achievability`: Liang–Poor (2008), Corollary 3, showing `cmacSingleLetterRegion W ⊆ operationalCMACSecrecyRegion W`.
- `InformationTheory.closure_cmacSingleLetterRegion_subset_operationalCMACSecrecyRegion`: closure of `cmacSingleLetterRegion W` is contained in `operationalCMACSecrecyRegion W`.
- `InformationTheory.zero_mem_cmacSingleLetterRegion_and_operational`: unconditional zero-rate membership in both regions for every finite CMAC-CM with nonempty input alphabets.
- `InformationTheory.eq_zero_of_mem_cmacSingleLetterRegion_fullEavesBool`: single-letter converse `R.2 = 0` on the full-eavesdropper channel `cmacFullEavesBool`.
- `InformationTheory.not_mem_cmacSingleLetterRegion_and_operational_fullEavesBool`: `(0, Real.log 2)` belongs to neither region on `cmacFullEavesBool`.
- `InformationTheory.exists_fullEavesBool_unpenalized_condMutualInfo_eq_log_two`: sharpness of the `- I(U; Y₂ | X₂, Q)` secrecy penalty on `cmacFullEavesBool`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Liang & Poor 2008](https://doi.org/10.1109/tit.2007.915978), *Multiple-Access Channels With Confidential Messages*


### $m$-ary Erasure Channels, Dispersion, Resilience Thresholds, and Greedy Water-Filling

`PaperLib.InformationTheory.ChannelCapacity.MAryErasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MAryErasure.lean) · 51 public theorems · 6 definitions · 644 lines

Flags: 2 formalization caveats

This module extends the discrete erasure channel framework with finite $m$-ary noiseless and erasure channels, channel dispersion via information density variance, integer erasure resilience thresholds for i.i.d.\ erasures, logarithmic erasure costs for non-uniform channels, and greedy prefix optimality for protection sets under a total cost budget. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.InformationTheory.mAryErasureChannel`: finite $m$-ary erasure channel over alphabet `α` with erasure probability `ε ∈ [0, 1]`.
- `PaperLib.InformationTheory.erasureChannelDispersion`: channel dispersion `ε * (1 - ε) * (Real.logb 2 m) ^ 2`.
- `PaperLib.InformationTheory.erasureResilienceThreshold`: maximum integer number of i.i.d.\ erasures tolerable while maintaining survival probability at least `1 - δ`.
- `PaperLib.InformationTheory.nonUniformErasureCost`: logarithmic erasure cost `-log (1 - ε) = log (1 / (1 - ε))`.
- `PaperLib.InformationTheory.nonUniformSurvivalProb`: joint non-erasure survival probability over a finite set `S`.
- `PaperLib.InformationTheory.greedyExposedCount`: maximum prefix length of `xs` within cost budget `C`.

**Main results**

- `PaperLib.InformationTheory.infoCapacity_pure`, `PaperLib.InformationTheory.infoCapacity_mAryErasureChannel`, `PaperLib.InformationTheory.operationalMaxCapacity_mAryErasureChannel`, `PaperLib.InformationTheory.operationalAvgCapacity_mAryErasureChannel`: closed-form single-letter and operational capacities `(1 - ε) * Real.logb 2 (Fintype.card α)`.
- `PaperLib.InformationTheory.erasureChannelDispersion_eq_twoPointVariance`, `PaperLib.InformationTheory.variance_infoDensity_mAryErasureChannel`: exact information-density variance under uniform input equals `erasureChannelDispersion (Fintype.card α) ε`.
- `PaperLib.InformationTheory.pow_one_sub_ge_one_sub_iff`, `PaperLib.InformationTheory.le_erasureResilienceThreshold_iff_exp`: exact characterization of i.i.d.\ erasure resilience thresholds.
- `PaperLib.InformationTheory.prod_one_sub_eq_exp_neg_sum`, `PaperLib.InformationTheory.one_sub_le_nonUniformSurvivalProb_iff`: exponential-sum reduction for non-uniform survival probabilities.
- `PaperLib.InformationTheory.greedy_protection_optimal_of_sorted`, `PaperLib.InformationTheory.card_le_of_sum_le_budget_sorted`, `PaperLib.InformationTheory.strict_gain_of_nonconst`: greedy prefix protection optimality and strict gain over the uniform worst-case bound for non-constant costs.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Gallager 1968, *Information Theory and Reliable Communication*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Polyanskiy, Poor & Verdú 2010](https://doi.org/10.1109/tit.2010.2043769), *Channel coding rate in the finite blocklength regime*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Slepian–Wolf Coding Theorem for the Two-User DM-MAC with a Common Message

`PaperLib.InformationTheory.ChannelCapacity.MacCommonCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MacCommonCoding.lean) · 10 public theorems · 9 definitions · 1,212 lines

Likelihood-ratio threshold sets, change-of-measure collision bounds, the non-asymptotic superposition random-coding bound with unique joint threshold decoding, and the **Slepian–Wolf (1973) achievability theorem** (in nats and bits) for the two-user discrete memoryless multiple-access channel (DM-MAC) with a common message (under standard Lean axioms).

**Public declarations** (extracted from source; the module docstring lists none)

`macThresholdSet₁`, `mem_macThresholdSet₁_iff`, `macThresholdSet₂`, `mem_macThresholdSet₂_iff`, `macThresholdSet₁₂`, `mem_macThresholdSet₁₂_iff`, `macThresholdSet₀₁₂`, `mem_macThresholdSet₀₁₂_iff`, `macJointThresholdSet`, `mem_macJointThresholdSet_iff`

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Slepian & Wolf 1973](https://doi.org/10.1002/j.1538-7305.1973.tb02004.x), *A coding theorem for multiple access channels with correlated sources*


### Information Densities, Variances, and Chebyshev Concentration for the Two-User DM-MAC

`PaperLib.InformationTheory.ChannelCapacity.MacCommonDensities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MacCommonDensities.lean) · 60 public theorems · 18 definitions · 1,482 lines

Flags: 4 formalization caveats

Single-letter conditional and output marginal probability mass functions, information densities in nats, information variances, single-letter mutual-information and conditional-mutual-information expectation identities, $n$-letter block superposition joint distributions, block information densities, block mean and variance identities, and Chebyshev concentration bounds for the two-user discrete memoryless multiple-access channel (DM-MAC) with a common message (under standard Lean axioms).

**Main declarations**

- Marginals: `macCondYGivenV₁`, `macCondYGivenV₂`, `macCondYGivenV`, `macOutputPMF`.
- Single-letter densities & variances: `macInfoDensity₁/₂/₁₂/₀₁₂`, `macInfoVariance₁/₂/₁₂/₀₁₂`.
- Single-letter expectations: `sum_macCommonJointPMF_mul_macInfoDensity₁/₂/₁₂/₀₁₂`.
- Block laws & Chebyshev bounds: `macCommonBlockJointPMF`, `macBlockInfoDensity₁/₂/₁₂/₀₁₂`, `chebyshev_macBlockInfoDensity₁/₂/₁₂/₀₁₂`, `chebyshev_not_macThreshold₁/₂/₁₂/₀₁₂`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Slepian & Wolf 1973](https://doi.org/10.1002/j.1538-7305.1973.tb02004.x), *A coding theorem for multiple access channels with correlated sources*


### Two-User Multiple-Access Channel with Common Message: Block Codes and Superposition Laws

`PaperLib.InformationTheory.ChannelCapacity.MacCommonMessage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MacCommonMessage.lean) · 12 public theorems · 6 definitions · 304 lines

Flags: 1 formalization caveat

Operational `(n, M₀, M₁, M₂)` block codes, codeword and uniform-message average decoding error probabilities, achievable rate triples `(R₀, R₁, R₂)` in nats and bits, topological closedness of the achievable rate region in `ℝ × ℝ × ℝ`, and the single-letter superposition joint distribution `p₀(v) p₁(x₁ | v) p₂(x₂ | v) W(y | x₁, x₂)` for a two-user discrete memoryless multiple-access channel (DM-MAC) with a common message (under standard Lean axioms).

**Main declarations**

- `InformationTheory.MacCommonBlockCode`, `InformationTheory.macCommonCodeWordError`, `InformationTheory.macCommonAvgBlockError`.
- `InformationTheory.IsAchievableMacCommonRateTriple`, `InformationTheory.IsAchievableMacCommonRateTripleBits`, `InformationTheory.isAchievableMacCommonRateTripleBits_iff`, `InformationTheory.isClosed_setOf_isAchievableMacCommonRateTriple`.
- `InformationTheory.macCommonJointPMF`, `InformationTheory.macCommonJointPMF_apply`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Slepian & Wolf 1973](https://doi.org/10.1002/j.1538-7305.1973.tb02004.x), *A coding theorem for multiple access channels with correlated sources*


### Parameter Continuity and Exact Differentiation for Weichselberger CDS Equivalents

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.CdsParameterCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/CdsParameterCalculus.lean) · 2 public theorems · 1 definitions · 1,106 lines

Establishes Jacobi differentiation of `Matrix.posLogDet`, local Lipschitz stability of the CDS fixed point along `s ↦ (s : ℂ) • Q k` for general transmit eigenbases `UT`, and exact `s`-parameter continuity on `[0, ∞)` and differentiation on `(0, ∞)` for `InformationTheory.cdsJointDE`, under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.hasDerivAt_cdsJointDE_smul`, `PaperLib.InformationTheory.continuousOn_cdsJointDE_smul` (`\label{thm:mimo-cds-smul-deriv}`).

**Literature-linked results**

- *theorem, close match* — Continuity on [0, ∞) and exact s-differentiation on (0, ∞) along s ↦ s • Q_k for general transmit eigenbases UT of the Couillet–Debbah–Silverstein (CDS) joint deterministic equivalent cdsJointDE via Jacobi log-det differentiation and fixed-point stationarity. (2 declarations; Couillet, Debbah & Silverstein 2011; Lu, Gao & Xiao 2016; Couillet & Debbah 2011)

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Stability and Thompson Multiplicative Contraction for CDS Deterministic Equivalents

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.CdsStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/CdsStability.lean) · 11 public theorems · 0 definitions · 514 lines

Unitary transmit-basis reduction (`UT = 1`), algebraic linearity and monotonicity of `cdsRMat` and `cdsXiGeneral`, abstract Thompson multiplicative fixed-point contraction, and quantitative scaling contraction for the general-PSD Couillet–Debbah–Silverstein (CDS) fixed-point operator, under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.cdsRMat_add`, `PaperLib.InformationTheory.cdsRMat_smul`, `PaperLib.InformationTheory.cdsRMat_sub_posSemidef`, `PaperLib.InformationTheory.cdsXiGeneral_smul_gamma` (`\label{lem:mimo-cds-linearity}`).
- `PaperLib.InformationTheory.ergodicJointSumRate_eq_unitary_conj`, `PaperLib.InformationTheory.cdsJointDE_eq_unitary_conj` (`\label{thm:mimo-unitary-reduction}`).
- `PaperLib.InformationTheory.mul_contraction_fixedPoint_bounds`, `PaperLib.InformationTheory.cdsGammaStep_mono`, `PaperLib.InformationTheory.cdsPsiGeneral_scale_ge`, `PaperLib.InformationTheory.cdsGammaStep_scale_le`, `PaperLib.InformationTheory.cdsGammaFixedPoint_bounds` (`\label{thm:mimo-thompson-contraction}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Parameter Continuity and Exact Differentiation for Weichselberger Ergodic Sum-Rates

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.ErgodicRateCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/ErgodicRateCalculus.lean) · 2 public theorems · 2 definitions · 351 lines

Establishes exact `s`-parameter continuity on `[0, 1]` and differentiation on `(0, ∞)` along `s ↦ (s : ℂ) • Q k` for `InformationTheory.ergodicJointSumRate` via dominated convergence and differentiation under the expectation sign, under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.continuousOn_ergodicJointSumRate_smul`, `PaperLib.InformationTheory.hasDerivAt_ergodicJointSumRate_smul` (`\label{thm:mimo-ergodic-smul-deriv}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Quantitative $O(N^{-1/2})$ Fixed-Point and Derivative Approximation for Weichselberger MIMO

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerApproximation.lean) · 2 public theorems · 0 definitions · 1,357 lines

Channels

**Main results**

- `PaperLib.InformationTheory.weichselberger_mean_fixedPoint_approx`: $O(N^{-1/2})$ convergence of `𝔼[γ(H)]` and `𝔼[ψ(H)]` to `cdsGammaFixedPoint` and `cdsPsiFixedPoint` (`\label{thm:mimo-weichselberger-fp-approx}`).
- `PaperLib.InformationTheory.abs_weichselberger_deriv_discrepancy_le`: uniform $O(N^{-1/2})$ bound on the per-antenna `s`-derivative discrepancy along `s ∈ (0, 1]` (`\label{thm:mimo-weichselberger-deriv-discrepancy}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Gaussian Poincaré Variance Bounds and Resolvent Calculus for Weichselberger MIMO Channels

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerConcentration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerConcentration.lean) · 18 public theorems · 4 definitions · 1,268 lines

This module develops directional derivative calculus and $O(1/N)$ Gaussian Poincaré variance bounds for the random Weichselberger MIMO resolvent observables `weichselbergerGamma` and `weichselbergerPsi` under `weichselbergerMeasure`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.weichselbergerDirEta`: unit-scaled complex direction vector for real/imaginary coordinate perturbations (`1/√2` or `i/√2`).
- `PaperLib.InformationTheory.weichselbergerGramDirDeriv`: directional derivative of the Weichselberger received Gram matrix along a single real/imaginary channel coordinate.

**Main results**

- `PaperLib.InformationTheory.sum_col_norm_sq_res_le`, `PaperLib.InformationTheory.weichselbergerPsi_coe_eq_sub_quad`, `PaperLib.InformationTheory.weichselbergerPsi_eq_sub_quad`, `PaperLib.InformationTheory.weichselbergerPsi_le_diag_re`, `PaperLib.InformationTheory.weichselbergerRes_quad_Qcol_le`, `PaperLib.InformationTheory.weichselbergerLeaveOne_dual_quad_le` (`\label{lem:mimo-weichselberger-concentration-bounds}`).
- `PaperLib.InformationTheory.contDiff_weichselbergerHadamard_entry`, `PaperLib.InformationTheory.contDiff_weichselbergerRes_real`, `PaperLib.InformationTheory.contDiff_weichselbergerLeaveOne_inv_real`, `PaperLib.InformationTheory.weichselbergerHadamard_dir_eq`, `PaperLib.InformationTheory.weichselbergerSample_dir_ne`, `PaperLib.InformationTheory.hasDerivAt_weichselbergerRes_dir` (`\label{lem:mimo-weichselberger-resolvent-deriv}`).
- `PaperLib.InformationTheory.variance_weichselbergerGamma_le`, `PaperLib.InformationTheory.variance_weichselbergerPsi_le` (`\label{thm:mimo-weichselberger-poincare}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Bakry, Gentil & Ledoux 2014](https://doi.org/10.1007/978-3-319-00227-9), *Analysis and Geometry of Markov Diffusion Operators*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Entrywise Dual-Resolvent Stein Identity and Directional Calculus for Weichselberger MIMO Channels

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerDualDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerDualDeriv.lean) · 2 public theorems · 2 definitions · 707 lines

This module proves the entrywise complex Gaussian integration-by-parts (Stein) identity and uniform entry bounds for the transmit-side dual resolvent `weichselbergerDualRes` under `complexGaussianRealPi`, under standard Lean axioms. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.norm_FRH_Winv_BD_mulVec_le`, `PaperLib.InformationTheory.weichselbergerDualRes_stein_entry` (`\label{thm:mimo-weichselberger-dual-stein-entry}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Exact Complex Gaussian Dual-Resolvent Stein Identity for Weichselberger MIMO Channels

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerDualStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerDualStein.lean) · 1 public theorems · 0 definitions · 472 lines

This module proves the exact complex Gaussian integration-by-parts (Stein) identity for the transmit-side dual resolvent `1 - weichselbergerDualRes` under `weichselbergerMeasure`. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.integral_one_sub_weichselbergerDualRes_apply` (`\label{thm:mimo-weichselberger-dual-stein}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Weichselberger MIMO Channel Resolvents, Woodbury Identities, and Complex Gaussian Stein IBP

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerResolvent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerResolvent.lean) · 36 public theorems · 7 definitions · 1,230 lines

This module develops the resolvent and dual resolvent calculus for multi-user Weichselberger MIMO multiple-access channels (in the transmit eigenbasis `U_T = 1`), establishing Loewner and quadratic-form bounds, leave-one-user-out Woodbury identities, pointwise bounds and continuity for the random channel parameters `γ` and `ψ`, and complex Gaussian Stein integration-by-parts identities on `InformationTheory.complexGaussianRealPi`.

**Main definitions**

- `PaperLib.InformationTheory.weichselbergerHadamard`: Hadamard-weighted complex channel matrix `Ωtilde ⊙ H`.
- `PaperLib.InformationTheory.weichselbergerGram`: normalized received Gram matrix `σsq⁻¹ • ∑ k, F_k G_k Q_k G_kᴴ F_kᴴ`.
- `PaperLib.InformationTheory.weichselbergerRes`: receive-side resolvent `(1 + Gram)⁻¹`.
- `PaperLib.InformationTheory.weichselbergerLeaveOneGram`: leave-one-user-out receive matrix `1 + σsq⁻¹ • ∑ k' ≠ k, F_{k'} G_{k'} Q_{k'} G_{k'}ᴴ F_{k'}ᴴ`.
- `PaperLib.InformationTheory.weichselbergerDualRes`: transmit-side dual resolvent `(1 + σsq⁻¹ • B_kᴴ W_k⁻¹ B_k)⁻¹`.
- `PaperLib.InformationTheory.weichselbergerGamma`: random receive-side quadratic form `γ_{k,i}(H)`.
- `PaperLib.InformationTheory.weichselbergerPsi`: random transmit-side observable `ψ_{k,m}(H)`.

**Main results**

- **Loewner and quadratic-form helpers**: `PaperLib.InformationTheory.re_dotProduct_conjTranspose_mul_le`, `PaperLib.InformationTheory.posSemidef_mul_conjTranspose_le_of_conjTranspose_mul_le`, `PaperLib.InformationTheory.posSemidef_mul_self_le_self_of_le_one`, and `PaperLib.InformationTheory.posSemidef_one_add_inv_mul_mul_inv_le`.
- **Positivity, Woodbury identities, bounds, and continuity**: `PaperLib.InformationTheory.weichselbergerGram_posSemidef`, `PaperLib.InformationTheory.weichselbergerRes_posDef`, `PaperLib.InformationTheory.weichselbergerRes_le_one`, `PaperLib.InformationTheory.weichselbergerLeaveOneGram_posDef`, `PaperLib.InformationTheory.weichselbergerLeaveOneGram_inv_le_one`, `PaperLib.InformationTheory.weichselbergerDualRes_posDef`, `PaperLib.InformationTheory.weichselbergerDualRes_le_one`, `PaperLib.InformationTheory.weichselbergerRes_eq_woodbury`, `PaperLib.InformationTheory.weichselbergerDualRes_eq_sub_res`, `PaperLib.InformationTheory.weichselbergerPsi_eq_sub_res`, `PaperLib.InformationTheory.weichselbergerGamma_nonneg`, `PaperLib.InformationTheory.weichselbergerGamma_le_col_norm_sq`, `PaperLib.InformationTheory.weichselbergerGamma_le`, `PaperLib.InformationTheory.weichselbergerPsi_nonneg`, `PaperLib.InformationTheory.weichselbergerPsi_le`, `PaperLib.InformationTheory.continuous_weichselbergerGram`, `PaperLib.InformationTheory.continuous_weichselbergerRes`, `PaperLib.InformationTheory.continuous_weichselbergerLeaveOneGram`, `PaperLib.InformationTheory.continuous_weichselbergerDualRes`, `PaperLib.InformationTheory.continuous_weichselbergerGamma`, and `PaperLib.InformationTheory.continuous_weichselbergerPsi`.
- **Complex Gaussian Stein identities**: `PaperLib.InformationTheory.integral_realPairToComplex_mul_eq` and `PaperLib.InformationTheory.integral_star_realPairToComplex_mul_eq`.

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Exact Complex Gaussian Stein Identities for Weichselberger MIMO Resolvents

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerStein.lean) · 1 public theorems · 2 definitions · 850 lines

This module proves the exact complex Gaussian integration-by-parts (Stein) identity for the receive-side resolvent `1 - weichselbergerRes` under `weichselbergerMeasure`. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.integral_one_sub_weichselbergerRes_eq` (`\label{thm:mimo-weichselberger-stein-res}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Quantitative $O(N^{-1/2})$ Stein Approximation Bounds for Weichselberger MIMO Resolvents

`PaperLib.InformationTheory.ChannelCapacity.MimoCapacity.WeichselbergerSteinApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MimoCapacity/WeichselbergerSteinApprox.lean) · 3 public theorems · 1 definitions · 1,450 lines

Combining the $O(1/N)$ Gaussian Poincaré variance bounds (`WeichselbergerConcentration`) with the exact receive-side and dual-side complex Gaussian Stein identities (`WeichselbergerStein`, `WeichselbergerDualStein`), this module proves the entrywise receive-side Stein resolvent identity and quantitative $O(N^{-1/2})$ approximation bounds for the mean random resolvent observables `𝔼[γ(H)]` and `𝔼[ψ(H)]`. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.InformationTheory.integral_one_sub_weichselbergerRes_apply`: entrywise receive-side complex Gaussian Stein identity for `1 - weichselbergerRes` (`\label{lem:mimo-stein-approx-entrywise}`).
- `PaperLib.InformationTheory.abs_mean_weichselbergerGamma_sub_inv_le`: quantitative receive-side Stein approximation error (`\label{thm:mimo-stein-approx-gamma}`).
- `PaperLib.InformationTheory.abs_mean_weichselbergerPsi_sub_cdsPsiGeneral_le`: quantitative transmit-side dual Stein approximation error (`\label{thm:mimo-stein-approx-psi}`).

**Sources**: [Couillet & Debbah 2011](https://doi.org/10.1017/cbo9780511994746), *Random Matrix Methods for Wireless Communications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Couillet, Debbah & Silverstein 2011](https://doi.org/10.1109/tit.2011.2133151), *A Deterministic Equivalent for the Analysis of Correlated MIMO Multiple Access Channels*; [Lu, Gao & Xiao 2016](https://doi.org/10.1109/tit.2016.2573309), *Free Deterministic Equivalents for the Analysis of MIMO Multiple Access Channel*


### Mismatched Channel Mutual Information, Maximum-Likelihood Decoding, and Achievability

`PaperLib.InformationTheory.ChannelCapacity.Mismatched` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Mismatched.lean) · 43 public theorems · 9 definitions · 1,355 lines

Flags: 1 formalization caveat

Mismatched base-$2$ channel mutual information $I_{\mathrm{mis}}(p, W, \hat{W})$, divergence defect identities, Bayes-posterior relative-entropy bound $I_{\mathrm{mis}}(p, W, \hat{W}) \le I(p, W)$ with equality characterization, concavity in $\hat{W}$ on output-marginal-preserving slices, mismatched maximum-likelihood decoders (`IsMismatchedMLDecoder`, `mismatchedMLDecoder`), non-asymptotic random-coding and tie-preserving half-codebook expurgation bounds, operational mismatched capacities, and achievability coding theorems.

**Main declarations**

- `PaperLib.InformationTheory.mismatchedMutualInfo`, `PaperLib.InformationTheory.mismatchedMutualInfo_def`, `PaperLib.InformationTheory.mismatchedMutualInfo_self`, `PaperLib.InformationTheory.mismatchedMutualInfo_eq_sub_klDiv`, `PaperLib.InformationTheory.mismatchedMutualInfo_le_channelMutualInfo`, `PaperLib.InformationTheory.mismatchedMutualInfo_eq_channelMutualInfo_iff`, `PaperLib.InformationTheory.mismatchedMutualInfo_concave_right`.
- `PaperLib.InformationTheory.IsMismatchedMLDecoder`, `PaperLib.InformationTheory.isMismatchedMLDecoder_def`, `PaperLib.InformationTheory.isMismatchedMLDecoder_iff`, `PaperLib.InformationTheory.mismatchedMLDecoder`, `PaperLib.InformationTheory.isMismatchedMLDecoder_mismatchedMLDecoder`, `PaperLib.InformationTheory.mismatchedMLDecoder_orderEmbOfFin`.
- `PaperLib.InformationTheory.IsMismatchedAchievableMaxRate`, `PaperLib.InformationTheory.isMismatchedAchievableMaxRate_def`, `PaperLib.InformationTheory.isMismatchedAchievableMaxRate_iff`, `PaperLib.InformationTheory.IsMismatchedAchievableAvgRate`, `PaperLib.InformationTheory.isMismatchedAchievableAvgRate_def`, `PaperLib.InformationTheory.isMismatchedAchievableAvgRate_iff`, `PaperLib.InformationTheory.operationalMismatchedMaxCapacity`, `PaperLib.InformationTheory.operationalMismatchedMaxCapacity_def`, `PaperLib.InformationTheory.operationalMismatchedAvgCapacity`, `PaperLib.InformationTheory.operationalMismatchedAvgCapacity_def`, `PaperLib.InformationTheory.IsMismatchedAchievableMaxRate.isAchievableMaxRate`, `PaperLib.InformationTheory.IsMismatchedAchievableAvgRate.isAchievableAvgRate`, `PaperLib.InformationTheory.IsMismatchedAchievableMaxRate.isMismatchedAchievableAvgRate`, `PaperLib.InformationTheory.isMismatchedAchievableMaxRate_zero`, `PaperLib.InformationTheory.isMismatchedAchievableAvgRate_zero`, `PaperLib.InformationTheory.operationalMismatchedMaxCapacity_le_operationalMaxCapacity`, `PaperLib.InformationTheory.operationalMismatchedMaxCapacity_nonneg`, `PaperLib.InformationTheory.operationalMismatchedAvgCapacity_nonneg`, `PaperLib.InformationTheory.operationalMismatchedMaxCapacity_le_operationalMismatchedAvgCapacity`, `PaperLib.InformationTheory.operationalMismatchedAvgCapacity_le_operationalAvgCapacity`.
- `PaperLib.InformationTheory.mismatchedInfoVariance`, `PaperLib.InformationTheory.mismatchedInfoVariance_def`, `PaperLib.InformationTheory.mismatchedInfoVariance_nonneg`, `PaperLib.InformationTheory.sum_channelJointPMF_mul_mismatchedInfoDensity`, `PaperLib.InformationTheory.sum_channelJointPMF_pi_mul_mismatchedBlockInfoDensity`, `PaperLib.InformationTheory.sum_channelJointPMF_pi_mul_mismatchedBlockInfoDensity_sub_sq`, `PaperLib.InformationTheory.mismatchedThresholdSet_compl_prob_le_chebyshev`, `PaperLib.InformationTheory.mismatchedThresholdSet_falseAlarm_prob_le`, `PaperLib.InformationTheory.exists_mismatchedML_blockCode_avgBlockError_le`, `PaperLib.InformationTheory.exists_expurgated_mismatchedML_code_maxBlockError_le`, `PaperLib.InformationTheory.isMismatchedAchievableMaxRate_of_lt_mismatchedMutualInfo_pmf`, `PaperLib.InformationTheory.isMismatchedAchievableAvgRate_of_lt_mismatchedMutualInfo_pmf`, `PaperLib.InformationTheory.isMismatchedAchievableMaxRate_of_lt_mismatchedMutualInfo`, `PaperLib.InformationTheory.isMismatchedAchievableAvgRate_of_lt_mismatchedMutualInfo`, `PaperLib.InformationTheory.mismatchedMutualInfo_le_operationalMismatchedMaxCapacity`, `PaperLib.InformationTheory.mismatchedMutualInfo_le_operationalMismatchedAvgCapacity`, `PaperLib.InformationTheory.mismatchedMutualInfo_le_operationalMaxCapacity`, `PaperLib.InformationTheory.mismatchedMutualInfo_le_operationalAvgCapacity`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Gallager 1968, *Information Theory and Reliable Communication*; [Merhav, Kaplan, Lapidoth & Shamai 1994](https://doi.org/10.1109/18.340469), *On information rates for mismatched decoders*; [Scarlett, Martinez & Guillén i Fàbregas 2014](https://doi.org/10.1109/tit.2014.2310453), *Mismatched Decoding: Error Exponents, Second-Order Rates and Saddlepoint Approximations*


### Two-User Multiple-Access Channels, Block Codes, and Dominant Face Geometry

`PaperLib.InformationTheory.ChannelCapacity.MultipleAccess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MultipleAccess.lean) · 30 public theorems · 10 definitions · 581 lines

Flags: 1 formalization caveat

This module defines $n$-fold memoryless two-user multiple-access channel extensions (`macExtend`), operational deterministic block codes (`TwoUserBlockCode`), message-pair and average decoding error probabilities (`macCodeWordError`, `macAvgBlockError`), operational achievable rate pairs with and without per-block input cost constraints (`IsAchievableMACRatePair`, `IsAchievableMACRatePairWithCost`), the single-letter mutual-information MAC rate region (`macSingleLetterRegion`), successive-cancellation corner points (`macCornerA`, `macCornerB`), and the dominant-face segment characterization (`IsOnMACDominantFace`, `isOnMACDominantFace_iff_segment`).

**Main declarations**

- `InformationTheory.macExtend`, `InformationTheory.TwoUserBlockCode`, `InformationTheory.macCodeWordError`, `InformationTheory.macAvgBlockError`, `InformationTheory.IsAchievableMACRatePair`, `InformationTheory.IsAchievableMACRatePairWithCost`: operational two-user memoryless MAC block-coding framework.
- `InformationTheory.macSingleLetterRegion`, `InformationTheory.macCornerA`, `InformationTheory.macCornerB`, `InformationTheory.IsOnMACDominantFace`, `InformationTheory.macCornerA_mem_macSingleLetterRegion`, `InformationTheory.macCornerB_mem_macSingleLetterRegion`, `InformationTheory.macCornerA_isOnMACDominantFace`, `InformationTheory.macCornerB_isOnMACDominantFace`, `InformationTheory.isOnMACDominantFace_iff_segment`, `InformationTheory.macSingleLetterRegion_eq_of_map_eq`: single-letter MAC region, corner points, dominant-face segment characterization, and joint-law invariance.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Slepian & Wolf 1973](https://doi.org/10.1002/j.1538-7305.1973.tb02004.x), *A coding theorem for multiple access channels with correlated sources*


### Gaussian Multiple Access Channel Polymatroid Capacity Region

`PaperLib.InformationTheory.ChannelCapacity.MultipleAccessChannel.CapacityRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/MultipleAccessChannel/CapacityRegion.lean) · 55 public theorems · 9 definitions · 1,141 lines

This module develops the polymatroid capacity region of a $K$-user additive white Gaussian noise multiple access channel (AWGN-MAC) over a finite user index type `ι` with signal-to-noise ratio weights $w_i = P_i h_i / \sigma_0^2 \ge 0$:

- **Polymatroid capacity set function**: `macCapacity w J = Real.log (1 + ∑ i ∈ J, w i)` and its symmetric specialization `symmMacCapacity m snr J = Real.log (1 + J.card * snr)`, establishing nonnegativity, `IsPolymatroidRank`, strict submodularity under positive weights, and antitonicity of normalized per-user capacities `symmMacCapacity m snr J / J.card`.
- **Capacity region geometry**: `macCapacityRegion w` (nonnegativity plus all subset sum bounds), downward closure, nonemptiness, convexity, closedness, coordinate upper bounds, and compactness in both `ι → ℝ` and `PiLp 2 (fun _ : ι ↦ ℝ)`.
- **Maximal face and interference-as-noise rate bounds**: `macMaximalFace w`, `macInterferenceRate w Ω i`, and `symmMacInterferenceRate m snr`, proving that every point on the maximal face satisfies $\alpha_i \ge r_{i, \Omega}$, that the interference-rate lower-bound simplex coincides with `macMaximalFace w` when $|\iota| \le 2$, and that for $|\iota| \ge 3$ with positive weights it strictly overshoots `macCapacityRegion w`.
- **Polymatroid tight-set union closure and greedy completion**: tight-set closure under finite unions (`sum_union_eq_macCapacity_of_tight`), strict unilateral rate-increase slack whenever $\sum_i \alpha_i < C(\Omega)$ (`exists_update_add_mem_macCapacityRegion_of_sum_lt`), coordinatewise monotone completion to the maximal face (`exists_le_mem_macMaximalFace`), and exact slice upper bounds (`macSliceUpper`) characterizing unilateral feasibility.
- **Three-user matrix representation**: explicit $7 \times 3$ constraint matrix `threeUserMacMatrix`, equivalence with `macCapacityRegion`, and computation of the $-2$ determinant of rows $\{3, 4, 5\}$ showing failure of total unimodularity for $m = 3$.

**Main definitions**

- `PaperLib.InformationTheory.macCapacity`, `PaperLib.InformationTheory.symmMacCapacity`: Gaussian MAC coalition sum-rate capacity set functions.
- `PaperLib.InformationTheory.macCapacityRegion`, `PaperLib.InformationTheory.macMaximalFace`: polymatroid capacity region and its maximal sum-rate face.
- `PaperLib.InformationTheory.macInterferenceRate`, `PaperLib.InformationTheory.symmMacInterferenceRate`, `PaperLib.InformationTheory.macSliceUpper`: interference-as-noise guaranteed rates and unilateral feasibility upper bounds.
- `PaperLib.InformationTheory.threeUserMacMatrix`, `PaperLib.InformationTheory.threeUserMacRhs`: three-user constraint matrix and right-hand side vector.

**Main results**

- `PaperLib.InformationTheory.isPolymatroidRank_macCapacity`, `PaperLib.InformationTheory.macCapacity_union_add_inter_lt`, `PaperLib.InformationTheory.symmMacCapacity_div_card_anti`: polymatroid rank property, strict submodularity, and per-user capacity antitonicity.
- `PaperLib.InformationTheory.convex_macCapacityRegion`, `PaperLib.InformationTheory.isClosed_macCapacityRegion`, `PaperLib.InformationTheory.isCompact_macCapacityRegion`, `PaperLib.InformationTheory.isCompact_piLp_macCapacityRegion`, `PaperLib.InformationTheory.isCompact_macMaximalFace`: convexity, closedness, and compactness of the capacity region and maximal face.
- `PaperLib.InformationTheory.macMaximalFace_eq_box_of_card_le_two`, `PaperLib.InformationTheory.exists_not_mem_macCapacityRegion_of_interferenceRate`: interference-rate characterization for $|\iota| \le 2$ and overshoot for $|\iota| \ge 3$.
- `PaperLib.InformationTheory.sum_union_eq_macCapacity_of_tight`, `PaperLib.InformationTheory.exists_update_add_mem_macCapacityRegion_of_sum_lt`, `PaperLib.InformationTheory.update_mem_macCapacityRegion_iff`, `PaperLib.InformationTheory.exists_le_mem_macMaximalFace`: tight-set union closure, unilateral slack and slice bounds, and greedy completion to the maximal face.
- `PaperLib.InformationTheory.mem_macCapacityRegion_fin_three_iff`, `PaperLib.InformationTheory.threeUserMacMatrix_submatrix_det_eq_neg_two`: three-user constraint matrix equivalence and $-2$ minor witness.

**Literature-linked results**

- *theorem, close match* — Strict submodularity and polymatroid rank axioms of Gaussian MAC subset capacities, convexity/compactness of the capacity region, tight-set lattice closure, greedy completion to the maximal face, and 3-user facet characterizations. (55 declarations; Tse & Hanly 1998)

**Sources**: [Tse & Hanly 1998](https://doi.org/10.1109/18.737513), *Multiaccess fading channels. I: Polymatroid structure, optimal resource allocation and throughput capacities*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Nested Linear Code Compute--Forward Multiple-Access Rate Regions

`PaperLib.InformationTheory.ChannelCapacity.NestedLinearMAC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/NestedLinearMAC.lean) · 18 public theorems · 3 definitions · 727 lines

This module formalizes the rate regions (`cfmaRatePointA`, `cfmaRatePointB`, `cfmaNestedLinearRegion`) for compute--forward multiple access (CFMA) with nested linear codes over a finite field `F`, proves containment inside `macSingleLetterRegion` under independent discrete inputs, characterizes exact dominant-face attainment and strict corner separation, establishes impossibility of the naive marginal-entropy strict inequality `H(X_k | Y) < H(S | Y) ≤ (1/2) H(X₁, X₂ | Y)`, and proves joint-law invariance of the CFMA corner points.

**Main declarations**

- `PaperLib.InformationTheory.cfmaRatePointA`, `PaperLib.InformationTheory.cfmaRatePointB`, `PaperLib.InformationTheory.cfmaNestedLinearRegion`: nested linear code CFMA corner points and rate region.
- `PaperLib.InformationTheory.cfmaRatePointA_mem_macSingleLetterRegion`, `PaperLib.InformationTheory.cfmaRatePointB_mem_macSingleLetterRegion`, `PaperLib.InformationTheory.cfmaNestedLinearRegion_subset_macSingleLetterRegion`: inclusion in the single-letter MAC region.
- `PaperLib.InformationTheory.isOnMACDominantFace_cfmaRatePointA_iff`, `PaperLib.InformationTheory.isOnMACDominantFace_cfmaRatePointB_iff`, `PaperLib.InformationTheory.cfmaRatePointA_isOnMACDominantFace_ne_cornerA_iff`, `PaperLib.InformationTheory.cfmaRatePointB_isOnMACDominantFace_ne_cornerB_iff`: exact dominant-face and corner-separation characterizations.
- `PaperLib.InformationTheory.not_condEntropyGivenRV_lt_and_le_half_left`, `PaperLib.InformationTheory.not_condEntropyGivenRV_lt_and_le_half_right`: unconditional impossibility of the marginal-entropy strict half-joint-entropy inequality.
- `PaperLib.InformationTheory.cfmaRatePointA_eq_of_map_eq`, `PaperLib.InformationTheory.cfmaRatePointB_eq_of_map_eq`: joint-law invariance of the CFMA corner points.

**Literature-linked results**

- *theorem, exact match* — Inclusion of cfmaRatePointA, cfmaRatePointB, and cfmaNestedLinearRegion in macSingleLetterRegion under independent inputs, necessary and sufficient Markov conditions for MAC dominant-face attainment, strict corner separation, and joint-law invariance. (18 declarations; Lim, Feng, Pastore et al. 2016; Nazer & Gastpar 2009; El Gamal & Kim 2011)

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Lim, Feng, Pastore et al. 2016](https://doi.org/10.48550/arxiv.1606.09548), *A Joint Typicality Approach to Algebraic Network Information Theory*; [Nazer & Gastpar 2009](https://doi.org/10.48550/arxiv.0908.2119), *Compute-and-Forward: Harnessing Interference through Structured Codes*


### Baseband Non-Orthogonal Multiple Access (NOMA) Channels and QoS Power Allocation

`PaperLib.InformationTheory.ChannelCapacity.NomaChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/NomaChannel.lean) · 69 public theorems · 8 definitions · 982 lines

Flags: 5 formalization caveats

This module formalizes the baseband signal model, achievable rate calculus, successive interference cancellation (SIC) sum-rate chain rule, exact quality-of-service (QoS) power-allocation thresholds, and multi-cluster energy efficiency for uplink non-orthogonal multiple access (NOMA) over complex fading channels.

**Main declarations**

- **Baseband superposition and achievable rates**: `PaperLib.InformationTheory.NomaChannel.superposedSignal`, `PaperLib.InformationTheory.NomaChannel.normSq_receivedTerm_eq`, `PaperLib.InformationTheory.NomaChannel.omaRate`, `PaperLib.InformationTheory.NomaChannel.nomaCleanRate`, `PaperLib.InformationTheory.NomaChannel.nomaInterfRate`, together with zero-signal `@[simp]` identities, nonnegativity (`omaRate_nonneg`, `nomaCleanRate_nonneg`, `nomaInterfRate_nonneg`), monotonicity in power and channel norm-squared, and anti-monotonicity in noise variance.
- **SIC sum-rate chain rule and capacity dominance**: `PaperLib.InformationTheory.NomaChannel.nomaCleanRate_add_nomaInterfRate`, `PaperLib.InformationTheory.NomaChannel.nomaCleanRate_add_nomaInterfRate_le`, and `PaperLib.InformationTheory.NomaChannel.nomaCleanRate_add_nomaInterfRate_strictMono_split`.
- **Exact QoS thresholds and convex-combination power allocation**: `PaperLib.InformationTheory.NomaChannel.qosThreshold`, `PaperLib.InformationTheory.NomaChannel.nomaCleanRate_ge_omaRate_iff`, `PaperLib.InformationTheory.NomaChannel.nomaInterfRate_ge_omaRate_iff`, `PaperLib.InformationTheory.NomaChannel.qosSplitFactor`, `PaperLib.InformationTheory.NomaChannel.qosSplitFactor_mem_Icc`, `PaperLib.InformationTheory.NomaChannel.qosSplitFactor_lt_half`, `PaperLib.InformationTheory.NomaChannel.qosSplitFactor_strictMono_beta2`, `PaperLib.InformationTheory.NomaChannel.sicWeakFirst_qos_of_qosSplitFactor`, and `PaperLib.InformationTheory.NomaChannel.not_nomaInterfRate_ge_omaRate_of_qosSplitFactor`.
- **Multi-cluster energy efficiency and swapped-SIC counterexample**: `PaperLib.InformationTheory.NomaChannel.clusterEnergyEfficiency`, `PaperLib.InformationTheory.NomaChannel.networkEnergyEfficiency`, `PaperLib.InformationTheory.NomaChannel.networkEnergyEfficiency_nonneg`, `PaperLib.InformationTheory.NomaChannel.networkEnergyEfficiency_le_of_power_ge`, and `PaperLib.InformationTheory.NomaChannel.sampleNomaPair_swappedSic_counterexample`.

**Literature-linked results**

- *theorem, close match* — Defines uplink power-domain NOMA superposition signals, OMA/NOMA SIC achievable rates, QoS power-split thresholds, and cluster energy efficiency. (6 declarations; Ding, Yang, Fan & Poor 2014; Islam, Avazov, Dobre & Kwak 2017)
- *theorem, close match* — Proves the two-user uplink NOMA SIC sum-rate chain rule, power-split monotonicity, and QoS power allocation upper bound &lt;= 1/2. (8 declarations; Ding, Yang, Fan & Poor 2014; Islam, Avazov, Dobre & Kwak 2017)

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Ding, Yang, Fan & Poor 2014](https://doi.org/10.1109/lsp.2014.2343971), *On the Performance of Non-Orthogonal Multiple Access in 5G Systems with Randomly Deployed Users*; [Islam, Avazov, Dobre & Kwak 2017](https://doi.org/10.1109/comst.2016.2621116), *Power-Domain Non-Orthogonal Multiple Access (NOMA) in 5G Systems: Potentials and Challenges*


### Binary-Input Output-Symmetric (BIOS) Discrete Memoryless Channels

`PaperLib.InformationTheory.ChannelCapacity.OutputSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/OutputSymmetric.lean) · 57 public theorems · 9 definitions · 625 lines

Binary-input output-symmetric (BIOS) discrete memoryless channels over `ZMod 2`, developing the involution-equivariant symmetry action on single-letter and block memoryless extensions `dmcExtend`, invariance of conditional output entropy and channel mutual information under input-bit flipping, attainment of single-letter information capacity at `PMF.uniformFintype (ZMod 2)`, exact positivity characterization `0 < infoCapacity W ↔ W 0 ≠ W 1`, and canonical BIOS channel models over `ZMod 2` (noiseless, trivial, binary symmetric `bscZMod2`, and binary erasure `becZMod2`). All results in this module are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.IsOutputSymmetric`: output-symmetry predicate for a binary-input channel `W : DiscreteChannel (ZMod 2) Y` with respect to an involution `π : Y → Y`.
- `PaperLib.InformationTheory.outputSymAct`, `PaperLib.InformationTheory.outputSymEquiv`: single-letter `ZMod 2` action on `Y` generated by `π` and its induced self-inverse equivalence.
- `PaperLib.InformationTheory.outputSymBlockAct`, `PaperLib.InformationTheory.outputSymBlockEquiv`: coordinatewise `(Fin n → ZMod 2)` action on `Fin n → Y` and its induced equivalence.
- `PaperLib.InformationTheory.noiselessZMod2Channel`, `PaperLib.InformationTheory.trivialOutputChannel`, `PaperLib.InformationTheory.bscZMod2`, `PaperLib.InformationTheory.becZMod2`: canonical BIOS channel models over `ZMod 2`.

**Main results**

- `PaperLib.InformationTheory.IsOutputSymmetric.apply_add`, `PaperLib.InformationTheory.IsOutputSymmetric.map_add_one`: equivariance of single-letter transition laws under `ZMod 2` translation and pushforward by `π`.
- `PaperLib.InformationTheory.IsOutputSymmetric.dmcExtend_apply_add`, `PaperLib.InformationTheory.IsOutputSymmetric.dmcExtend_apply_eq_zero_act`: block memoryless extension equivariance and zero-codeword reduction.
- `PaperLib.InformationTheory.IsOutputSymmetric.pmfShannonEntropyReal_eq`, `PaperLib.InformationTheory.IsOutputSymmetric.channelOutputPMF_map_add_one`, `PaperLib.InformationTheory.IsOutputSymmetric.channelMutualInfo_map_add_one`: input-invariance of conditional output entropy and bit-flip invariance of mutual information.
- `PaperLib.InformationTheory.IsOutputSymmetric.channelMutualInfo_le_uniformFintype`, `PaperLib.InformationTheory.IsOutputSymmetric.infoCapacity_eq_channelMutualInfo_uniformFintype`, `PaperLib.InformationTheory.IsOutputSymmetric.uniformFintype_mem_optimalInputSet`, `PaperLib.InformationTheory.IsOutputSymmetric.infoCapacity_pos_iff`: Gallager's BIOS bound, uniform-input capacity attainment, and positivity criterion.
- `PaperLib.InformationTheory.infoCapacity_noiselessZMod2Channel`, `PaperLib.InformationTheory.infoCapacity_trivialOutputChannel`, `PaperLib.InformationTheory.infoCapacity_bscZMod2`, `PaperLib.InformationTheory.infoCapacity_becZMod2`: closed-form capacities for canonical BIOS channels.

**Sources**: Gallager 1968, *Information Theory and Reliable Communication*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Arıkan 2009](https://doi.org/10.1109/tit.2009.2021379), *Channel Polarization: A Method for Constructing Capacity-Achieving Codes for Symmetric Binary-Input Memoryless Channels*


### Parallel Gaussian Water-Filling Power Allocation and Capacity Optimality

`PaperLib.InformationTheory.ChannelCapacity.ParallelGaussianWaterfilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/ParallelGaussianWaterfilling.lean) · 39 public theorems · 4 definitions · 853 lines

Flags: 3 formalization caveats

This module formalizes the classical water-filling power allocation and sum-rate optimality theory for parallel independent additive white Gaussian noise (AWGN) channels (Cover and Thomas, *Elements of Information Theory*; Gallager, *Information Theory and Reliable Communication*). Given a finite family of parallel subchannels indexed by `ι` with nonnegative channel power gains `g : ι → ℝ`, common noise power `σSq > 0`, and total transmit power budget `P ≥ 0`:

1. **Water-filling allocation**: For a water level `c : ℝ`, each active subchannel (`0 < g i`) receives power `max (c - σSq / g i) 0`, while nonpositive-gain subchannels receive `0` (`waterfillAlloc`).
2. **Total allocated power**: `waterfillPowerSum g σSq c = ∑ i, waterfillAlloc g σSq c i` is nonnegative, vanishes for `c ≤ 0` when `0 < σSq`, is continuous and monotone in `c`, is strictly increasing on `{c | ∃ i, 0 < g i ∧ σSq / g i ≤ c}`, and diverges to `atTop` as `c → atTop` whenever at least one subchannel has positive gain.
3. **Water-level threshold**: Whenever `0 < σSq`, `0 < P`, and `∃ i, 0 < g i`, there exists a unique positive water level `c = waterfillThreshold g σSq P > 0` satisfying `waterfillPowerSum g σSq c = P`.
4. **Parallel Gaussian sum rate and global optimality**: For `parallelGaussianSumRate g σSq p = ∑ i, Real.logb 2 (1 + g i * p i / σSq)`, water-filling maximizes the sum rate over all nonnegative power allocations `p` with `∑ i, p i ≤ P`, and is the unique maximizer on all positive-gain coordinates `{i | 0 < g i}` when `0 < P`.
5. **Equal-power Jensen bound and high-SNR asymptotics**: Equal power allocation is bounded above by Jensen's inequality (with exact equality for constant gains), and as `P → atTop` with all gains positive, `waterfillThreshold g σSq P - (P + ∑ i, σSq / g i) / |ι| → 0`, each normalized share `waterfillAlloc g σSq (waterfillThreshold g σSq P) i / P → |ι|⁻¹`, and the rate gap between water-filling and equal-power allocation vanishes.
6. **Two-channel witness**: Explicit evaluation on `g = ![1, 4]`, `σSq = 1`, `P = 1 / 2`, where channel `0` is inactive (`0` power), channel `1` receives `1 / 2`, and equal power `(1/4, 1/4)` achieves strictly smaller sum rate than water-filling.

**Main declarations**

- `InformationTheory.waterfillAlloc`, `InformationTheory.waterfillAlloc_def`, `InformationTheory.waterfillAlloc_apply`, `InformationTheory.waterfillAlloc_nonneg`, `InformationTheory.waterfillAlloc_eq_zero_of_nonpos`, `InformationTheory.waterfillAlloc_monotone`, `InformationTheory.continuous_waterfillAlloc`.
- `InformationTheory.waterfillPowerSum`, `InformationTheory.waterfillPowerSum_def`, `InformationTheory.waterfillPowerSum_apply`, `InformationTheory.waterfillPowerSum_nonneg`, `InformationTheory.waterfillPowerSum_eq_zero_of_nonpos`, `InformationTheory.waterfillPowerSum_monotone`, `InformationTheory.continuous_waterfillPowerSum`, `InformationTheory.waterfillPowerSum_strictMonoOn`, `InformationTheory.tendsto_waterfillPowerSum_atTop`.
- `InformationTheory.existsUnique_waterfillThreshold`, `InformationTheory.waterfillThreshold`, `InformationTheory.waterfillThreshold_pos`, `InformationTheory.waterfillPowerSum_waterfillThreshold`, `InformationTheory.sum_waterfillAlloc_waterfillThreshold_eq`, `InformationTheory.waterfillThreshold_eq_of_eq`, `InformationTheory.waterfillAlloc_waterfillThreshold_nonneg`.
- `InformationTheory.parallelGaussianSumRate`, `InformationTheory.parallelGaussianSumRate_def`, `InformationTheory.parallelGaussianSumRate_apply`, `InformationTheory.parallelGaussianSumRate_nonneg`, `InformationTheory.parallelGaussianSumRate_le_waterfill`, `InformationTheory.eq_waterfillAlloc_of_isMax_parallelGaussianSumRate`.
- `InformationTheory.parallelGaussianSumRate_equalPower_le_jensen`, `InformationTheory.parallelGaussianSumRate_equalPower_of_const`, `InformationTheory.tendsto_waterfillThreshold_sub_div_atTop`, `InformationTheory.tendsto_waterfillAlloc_div_atTop`, `InformationTheory.tendsto_parallelGaussianSumRate_waterfill_sub_equalPower_atTop`.
- `InformationTheory.waterfill_twoChannel_witness`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Gallager 1968, *Information Theory and Reliable Communication*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Close-In Free-Space Reference Path Loss Models with Diffraction and Shadow Fading

`PaperLib.InformationTheory.ChannelCapacity.RadioPropagation.CloseInLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/RadioPropagation/CloseInLoss.lean) · 89 public theorems · 12 definitions · 899 lines

This module develops the mathematical theory of close-in (`CI`) and close-in with diffraction (`CID`) free-space reference path loss propagation models, Gaussian log-normal shadow fading distributions, and amplifier link budgets over `PaperLib.RadioPropagation.fsplDB`, `PaperLib.RadioPropagation.toDecibel`, `PaperLib.RadioPropagation.amplitudeToDecibel`, and `ProbabilityTheory.gaussianReal`, formalized under standard Lean axioms:

1. **Close-in path loss models and link-budget primitives**: `PaperLib.RadioPropagation.ciBaselineConstDB` ($32.4\,\mathrm{dB}$), `PaperLib.RadioPropagation.ciBaseInterceptDB`, `PaperLib.RadioPropagation.ciPathLossGeneralDB`, `PaperLib.RadioPropagation.ciPathLossGeneralDiffDB`, `PaperLib.RadioPropagation.ciPathLossDB`, `PaperLib.RadioPropagation.ciPathLossDiffDB`, `PaperLib.RadioPropagation.ciExcessPathLossDiffDB`, `PaperLib.RadioPropagation.rxAfterLnaDBm`, and `PaperLib.RadioPropagation.maxMeasurablePathLossDB`.
2. **Structural reductions and frequency scaling**: reduction at $d = d_0$ and $d = 1\,\mathrm{m}$, free-space specialization at path loss exponent $n_{\mathrm{CI}} = 2$, vanishing diffraction reduction ($\alpha = 0$ or $\varphi = 0$), general carrier-frequency scaling, and $\mathrm{MHz}$ vs.\ $\mathrm{GHz}$ reference decompositions.
3. **Certified $1\,\mathrm{GHz}$, $1\,\mathrm{m}$ free-space bounds**: interval enclosures showing $32.44 < \mathrm{FSPL}(c, 1, 10^9) < 32.45\,\mathrm{dB}$ for all $c \in [299792458, 300000000]$ and bounding the approximation error of the $32.4\,\mathrm{dB}$ intercept strictly to $(0.04, 0.05)\,\mathrm{dB}$.
4. **Excess path loss invariance and strict monotonicity**: frequency independence of excess path loss beyond the reference distance and strict monotonicity in distance ($n_{\mathrm{CI}} > 0$) and diffraction loss ($\alpha > 0$).
5. **Gaussian shadow-fading laws and link budgets**: pushforward laws `PaperLib.RadioPropagation.ciPathLossGeneralLaw`, `PaperLib.RadioPropagation.ciPathLossLaw`, and `PaperLib.RadioPropagation.ciPathLossDiffLaw` under $\chi \sim \mathcal{N}(0, \sigma^2)$, closed-form expectations, variances, standard deviations, and post-LNA link-budget threshold equivalences.

**Main definitions**

- `PaperLib.RadioPropagation.ciBaselineConstDB`, `PaperLib.RadioPropagation.ciBaseInterceptDB`, `PaperLib.RadioPropagation.ciPathLossGeneralDB`, `PaperLib.RadioPropagation.ciPathLossGeneralDiffDB`, `PaperLib.RadioPropagation.ciPathLossDB`, `PaperLib.RadioPropagation.ciPathLossDiffDB`, `PaperLib.RadioPropagation.ciExcessPathLossDiffDB`.
- `PaperLib.RadioPropagation.ciPathLossGeneralLaw`, `PaperLib.RadioPropagation.ciPathLossLaw`, `PaperLib.RadioPropagation.ciPathLossDiffLaw`.
- `PaperLib.RadioPropagation.rxAfterLnaDBm`, `PaperLib.RadioPropagation.maxMeasurablePathLossDB`.

**Main results**

- `PaperLib.RadioPropagation.fsplOneGHz_bounds`, `PaperLib.RadioPropagation.fsplOneGHz_tight_bounds`, `PaperLib.RadioPropagation.ciPathLossGeneralDB_ghz_sub_ciPathLossDB_bounds`, `PaperLib.RadioPropagation.ciPathLossGeneralDiffDB_ghz_sub_ciPathLossDiffDB_bounds`.
- `PaperLib.RadioPropagation.ciPathLossGeneralDB_at_ref`, `PaperLib.RadioPropagation.ciPathLossGeneralDiffDB_at_ref`, `PaperLib.RadioPropagation.ciPathLossGeneralDB_freeSpace`, `PaperLib.RadioPropagation.ciPathLossGeneralDB_ghz`, `PaperLib.RadioPropagation.ciPathLossGeneralDB_mhz`, `PaperLib.RadioPropagation.ciPathLossGeneral_sub_fspl_indep_freq`, `PaperLib.RadioPropagation.ciPathLossGeneralDiff_sub_fspl_indep_freq`.
- `PaperLib.RadioPropagation.ciPathLossGeneralDB_strictMonoOn_dist`, `PaperLib.RadioPropagation.ciPathLossGeneralDiffDB_strictMonoOn_dist`, `PaperLib.RadioPropagation.ciPathLossDB_strictMonoOn_dist`, `PaperLib.RadioPropagation.ciPathLossDiffDB_strictMonoOn_dist`.
- `PaperLib.RadioPropagation.gaussianReal_map_ciPathLossGeneralDB`, `PaperLib.RadioPropagation.ciPathLossGeneralLaw_eq_map`, `PaperLib.RadioPropagation.integral_id_ciPathLossGeneralLaw`, `PaperLib.RadioPropagation.variance_id_ciPathLossGeneralLaw`, `PaperLib.RadioPropagation.sqrt_variance_id_ciPathLossGeneralLaw`, and counterparts for `PaperLib.RadioPropagation.ciPathLossLaw` and `PaperLib.RadioPropagation.ciPathLossDiffLaw`.
- `PaperLib.RadioPropagation.rxAfterLnaDBm_le_iff`, `PaperLib.RadioPropagation.rxAfterLnaDBm_eq_wattsToDBm`.

**Literature-linked results**

- *theorem, exact match* — Exact FSPL anchoring at d = d₀, certified 32.4 dB 1 GHz / 1 m free-space intercept bounds, frequency independence of excess path loss above d₀, distance monotonicity, and Gaussian mean/variance of log-normal shadow fading. (8 declarations; Sun, Rappaport, Thomas et al. 2016)
- *theorem, close match* — Directional link-budget and maximum measurable path-loss identities for millimeter-wave propagation measurements. (3 declarations; Sulyman, Alwarafy, MacCartney et al. 2016)

**Sources**: [Sun, Rappaport, Thomas et al. 2016](https://doi.org/10.1109/tvt.2016.2543139), *Investigation of Prediction Accuracy, Sensitivity, and Parameter Stability of Large-Scale Propagation Path Loss Models for 5G Wireless Communications*; [Sulyman, Alwarafy, MacCartney et al. 2016](https://doi.org/10.1109/twc.2016.2594067), *Directional Radio Propagation Path Loss Models for Millimeter-Wave Wireless Networks in the 28-, 60-, and 73-GHz Bands*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*


### Decibel and dBm Power Algebra and Non-Coherent Aggregation

`PaperLib.InformationTheory.ChannelCapacity.RadioPropagation.Decibel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/RadioPropagation/Decibel.lean) · 97 public theorems · 8 definitions · 811 lines

Flags: 3 formalization caveats

This module develops the logarithmic algebra, order-isomorphism theory, non-coherent multi-emitter power aggregation, radiometric interference threshold identities, and rational power-comparison certification lemmas for base-$10$ decibel ($\mathrm{dB}$) and milliwatt-referenced decibel ($\mathrm{dBm}$) power scales, formalized under standard Lean axioms:

1. **Power and amplitude decibel transforms**: `PaperLib.RadioPropagation.toDecibel` ($L_{\mathrm{dB}}(x) = 10 \log_{10}(x)$), `PaperLib.RadioPropagation.fromDecibel` ($L_{\mathrm{dB}}^{-1}(L) = 10^{L / 10}$), and `PaperLib.RadioPropagation.amplitudeToDecibel` ($A_{\mathrm{dB}}(x) = 20 \log_{10}(x)$), together with multiplicative-to-additive identities and inverse laws on $(0, \infty) \leftrightarrow \mathbb{R}$.
2. **Milliwatt-referenced $\mathrm{dBm}$ transforms**: `PaperLib.RadioPropagation.wattsToDBm` ($P_{\mathrm{dBm}}(P) = 10 \log_{10}(1000 P)$) and `PaperLib.RadioPropagation.dBmToWatts` ($P_{\mathrm{W}}(L) = 10^{(L - 30) / 10}$), order isomorphisms on $(0, \infty) \leftrightarrow \mathbb{R}$, and link-budget addition/subtraction laws.
3. **Non-coherent multi-emitter aggregation**: `PaperLib.RadioPropagation.noncoherentSumPower` ($P_{\mathrm{tot}}(s, P) = \sum_{i \in s} P_i$), scaling for $n$ identical emitters, and exact emitter-count threshold equivalences.
4. **Thermal noise and radiometric sensitivity**: `PaperLib.RadioPropagation.thermalNoiseWatts` ($N_{\mathrm{th}}(k_B, \Delta T, B) = k_B \Delta T B$), `PaperLib.RadioPropagation.permissibleInterferenceDBm`, and sensitivity-fraction equivalence.
5. **Rational power-comparison certification**: reduction of strict and non-strict base-$10$ logarithmic inequalities (`PaperLib.RadioPropagation.toDecibel_lt_div_of_pow_lt`, `PaperLib.RadioPropagation.div_lt_toDecibel_of_lt_pow`, `PaperLib.RadioPropagation.wattsToDBm_lt_of_pow_lt`, `PaperLib.RadioPropagation.lt_wattsToDBm_of_lt_pow`, and companions) to elementary integer/natural power inequalities decidable by `norm_num`.

**Main definitions**

- `PaperLib.RadioPropagation.toDecibel`, `PaperLib.RadioPropagation.fromDecibel`, `PaperLib.RadioPropagation.amplitudeToDecibel`.
- `PaperLib.RadioPropagation.wattsToDBm`, `PaperLib.RadioPropagation.dBmToWatts`.
- `PaperLib.RadioPropagation.noncoherentSumPower`, `PaperLib.RadioPropagation.thermalNoiseWatts`, `PaperLib.RadioPropagation.permissibleInterferenceDBm`.

**Main results**

- `PaperLib.RadioPropagation.toDecibel_def`, `PaperLib.RadioPropagation.toDecibel_zero`, `PaperLib.RadioPropagation.toDecibel_one`, `PaperLib.RadioPropagation.toDecibel_ten`.
- `PaperLib.RadioPropagation.fromDecibel_def`, `PaperLib.RadioPropagation.fromDecibel_zero`, `PaperLib.RadioPropagation.fromDecibel_ten`, `PaperLib.RadioPropagation.fromDecibel_pos`.
- `PaperLib.RadioPropagation.amplitudeToDecibel_def`, `PaperLib.RadioPropagation.amplitudeToDecibel_zero`, `PaperLib.RadioPropagation.amplitudeToDecibel_one`, `PaperLib.RadioPropagation.amplitudeToDecibel_ten`, `PaperLib.RadioPropagation.amplitudeToDecibel_eq_toDecibel_sq`.
- `PaperLib.RadioPropagation.wattsToDBm_def`, `PaperLib.RadioPropagation.wattsToDBm_zero`, `PaperLib.RadioPropagation.wattsToDBm_millivatts_one`, `PaperLib.RadioPropagation.wattsToDBm_one`, `PaperLib.RadioPropagation.wattsToDBm_eq_toDecibel_add`.
- `PaperLib.RadioPropagation.dBmToWatts_def`, `PaperLib.RadioPropagation.dBmToWatts_zero`, `PaperLib.RadioPropagation.dBmToWatts_thirty`, `PaperLib.RadioPropagation.dBmToWatts_pos`.
- `PaperLib.RadioPropagation.toDecibel_mul`, `PaperLib.RadioPropagation.toDecibel_div`, `PaperLib.RadioPropagation.toDecibel_inv`, `PaperLib.RadioPropagation.toDecibel_pow`, `PaperLib.RadioPropagation.toDecibel_zpow`, `PaperLib.RadioPropagation.toDecibel_rpow`, `PaperLib.RadioPropagation.amplitudeToDecibel_mul`, `PaperLib.RadioPropagation.amplitudeToDecibel_div`, `PaperLib.RadioPropagation.amplitudeToDecibel_inv`, `PaperLib.RadioPropagation.amplitudeToDecibel_pow`.
- `PaperLib.RadioPropagation.fromDecibel_toDecibel`, `PaperLib.RadioPropagation.toDecibel_fromDecibel`, `PaperLib.RadioPropagation.fromDecibel_add`, `PaperLib.RadioPropagation.fromDecibel_sub`, `PaperLib.RadioPropagation.fromDecibel_neg`, `PaperLib.RadioPropagation.dBmToWatts_wattsToDBm`, `PaperLib.RadioPropagation.wattsToDBm_dBmToWatts`, `PaperLib.RadioPropagation.dBmToWatts_eq_fromDecibel_sub`, `PaperLib.RadioPropagation.dBmToWatts_eq_fromDecibel_div`, `PaperLib.RadioPropagation.wattsToDBm_mul`, `PaperLib.RadioPropagation.wattsToDBm_div`.
- `PaperLib.RadioPropagation.toDecibel_strictMonoOn`, `PaperLib.RadioPropagation.fromDecibel_strictMono`, `PaperLib.RadioPropagation.toDecibel_le_iff`, `PaperLib.RadioPropagation.toDecibel_lt_iff`, `PaperLib.RadioPropagation.toDecibel_le_iff_le_fromDecibel`, `PaperLib.RadioPropagation.le_toDecibel_iff_fromDecibel_le`, `PaperLib.RadioPropagation.toDecibel_lt_iff_lt_fromDecibel`, `PaperLib.RadioPropagation.lt_toDecibel_iff_fromDecibel_lt`, `PaperLib.RadioPropagation.amplitudeToDecibel_strictMonoOn`, `PaperLib.RadioPropagation.amplitudeToDecibel_le_iff`, `PaperLib.RadioPropagation.amplitudeToDecibel_lt_iff`, `PaperLib.RadioPropagation.wattsToDBm_strictMonoOn`, `PaperLib.RadioPropagation.dBmToWatts_strictMono`, `PaperLib.RadioPropagation.wattsToDBm_le_iff`, `PaperLib.RadioPropagation.wattsToDBm_lt_iff`, `PaperLib.RadioPropagation.wattsToDBm_le_iff_le_dBmToWatts`, `PaperLib.RadioPropagation.le_wattsToDBm_iff_dBmToWatts_le`, `PaperLib.RadioPropagation.wattsToDBm_lt_iff_lt_dBmToWatts`, `PaperLib.RadioPropagation.lt_wattsToDBm_iff_dBmToWatts_lt`.
- `PaperLib.RadioPropagation.noncoherentSumPower_def`, `PaperLib.RadioPropagation.noncoherentSumPower_empty`, `PaperLib.RadioPropagation.noncoherentSumPower_singleton`, `PaperLib.RadioPropagation.noncoherentSumPower_zero`, `PaperLib.RadioPropagation.noncoherentSumPower_nonneg`, `PaperLib.RadioPropagation.noncoherentSumPower_pos`, `PaperLib.RadioPropagation.noncoherentSumPower_mono`, `PaperLib.RadioPropagation.noncoherentSumPower_add`, `PaperLib.RadioPropagation.noncoherentSumPower_const`, `PaperLib.RadioPropagation.noncoherentSumPower_mul_const`, `PaperLib.RadioPropagation.noncoherentSumPower_const_mul`, `PaperLib.RadioPropagation.wattsToDBm_mul_nat`, `PaperLib.RadioPropagation.wattsToDBm_noncoherentSum_const`, `PaperLib.RadioPropagation.aggregate_wattsToDBm_le_iff`, `PaperLib.RadioPropagation.aggregate_wattsToDBm_lt_iff`.
- `PaperLib.RadioPropagation.thermalNoiseWatts_def`, `PaperLib.RadioPropagation.thermalNoiseWatts_zero_left`, `PaperLib.RadioPropagation.thermalNoiseWatts_zero_mid`, `PaperLib.RadioPropagation.thermalNoiseWatts_zero_right`, `PaperLib.RadioPropagation.thermalNoiseWatts_pos`, `PaperLib.RadioPropagation.permissibleInterferenceDBm_def`, `PaperLib.RadioPropagation.permissibleInterferenceDBm_zero_snr`, `PaperLib.RadioPropagation.permissibleInterferenceDBm_eq_fraction`.
- `PaperLib.RadioPropagation.toDecibel_lt_div_of_pow_lt`, `PaperLib.RadioPropagation.div_lt_toDecibel_of_lt_pow`, `PaperLib.RadioPropagation.toDecibel_le_div_of_pow_le`, `PaperLib.RadioPropagation.div_le_toDecibel_of_le_pow`, `PaperLib.RadioPropagation.wattsToDBm_lt_of_pow_lt`, `PaperLib.RadioPropagation.lt_wattsToDBm_of_lt_pow`, `PaperLib.RadioPropagation.wattsToDBm_le_of_pow_le`, `PaperLib.RadioPropagation.le_wattsToDBm_of_le_pow`, `PaperLib.RadioPropagation.wattsToDBm_lt_div_of_pow_lt`, `PaperLib.RadioPropagation.div_lt_wattsToDBm_of_lt_pow`, `PaperLib.RadioPropagation.amplitudeToDecibel_lt_div_of_pow_lt`, `PaperLib.RadioPropagation.div_lt_amplitudeToDecibel_of_lt_pow`.

**Literature-linked results**

- *theorem, close match* — Multiplicative-to-additive homomorphism and order isomorphism between (0, ∞) and ℝ for dB and dBm power scales, 10 log₁₀ n multi-emitter aggregation, and thermal-noise interference thresholds. (9 declarations; Haenggi 2012)

**Sources**: [Haenggi & Ganti 2009](https://doi.org/10.1561/9781601982995), *Interference in Large Wireless Networks*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*


### Friis Free-Space Path Loss, Specific Attenuation, and Slant-Path Geometry

`PaperLib.InformationTheory.ChannelCapacity.RadioPropagation.SlantPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/RadioPropagation/SlantPath.lean) · 71 public theorems · 13 definitions · 770 lines

Flags: 7 formalization caveats

This module develops the logarithmic and linear algebra of Friis free-space propagation, effective-aperture antenna gain compensation, distance-scaled atmospheric and rain attenuation, and planar vs. spherical-earth slant-path geometry for line-of-sight and satellite-to-terrestrial radio links, formalized under standard Lean axioms:

1. **Free-space path loss and Friis link budgets**: `PaperLib.RadioPropagation.wavelength` ($\lambda = c / f_c$), `PaperLib.RadioPropagation.fsplLinear` ($L_{\mathrm{FS}} = (4 \pi d f_c / c)^2$), `PaperLib.RadioPropagation.fsplDB` ($\mathrm{FSPL} = 20 \log_{10}(4 \pi d f_c / c)$), `PaperLib.RadioPropagation.friisReceivedWatts`, `PaperLib.RadioPropagation.friisReceivedDBm`, and `PaperLib.RadioPropagation.apertureGain` ($G_{\mathrm{ap}} = 4 \pi A_e f_c^2 / c^2$), together with the logarithmic Friis link-budget identity, first-meter reference decomposition, frequency-shift law, and effective-aperture frequency compensation.
2. **Terrestrial specific attenuation**: `PaperLib.RadioPropagation.specificLossDB` ($A_{\mathrm{spec}}(\gamma, d) = \gamma (d / 1000)$), `PaperLib.RadioPropagation.ituRainSpecificAtten` ($\gamma_{\mathrm{rain}}(k, \alpha, R) = k R^\alpha$), and `PaperLib.RadioPropagation.terrestrialTotalPathLossDB`, together with first-meter decomposition and strict distance monotonicity.
3. **Planar and spherical-earth slant-path geometry**: `PaperLib.RadioPropagation.degToRad`, `PaperLib.RadioPropagation.planarSlantRange` ($d_{\mathrm{slant}}(h, \alpha) = h / \sin\alpha$), `PaperLib.RadioPropagation.slantAtmoLossDB` ($A_{\mathrm{slant}}(A_0, \alpha) = A_0 / \sin\alpha$), and `PaperLib.RadioPropagation.sphericalSlantRange` ($d_{\mathrm{sph}}(R_E, h, \alpha) = \sqrt{(R_E + h)^2 - R_E^2 \cos^2\alpha} - R_E \sin\alpha$), establishing strict elevation antitonicity on $(0, \pi/2]$, horizon divergence as $\alpha \to 0^+$, the strict spherical-vs.-planar inequality $d_{\mathrm{sph}}(R_E, h, \alpha) < d_{\mathrm{slant}}(h, \alpha)$ on $(0, \pi/2)$, and certified trigonometric bounds at $15^\circ$ and $10^\circ$.

**Main definitions**

- `PaperLib.RadioPropagation.wavelength`, `PaperLib.RadioPropagation.fsplLinear`, `PaperLib.RadioPropagation.fsplDB`, `PaperLib.RadioPropagation.friisReceivedWatts`, `PaperLib.RadioPropagation.friisReceivedDBm`, `PaperLib.RadioPropagation.apertureGain`.
- `PaperLib.RadioPropagation.specificLossDB`, `PaperLib.RadioPropagation.ituRainSpecificAtten`, `PaperLib.RadioPropagation.terrestrialTotalPathLossDB`.
- `PaperLib.RadioPropagation.degToRad`, `PaperLib.RadioPropagation.planarSlantRange`, `PaperLib.RadioPropagation.slantAtmoLossDB`, `PaperLib.RadioPropagation.sphericalSlantRange`.

**Main results**

- `PaperLib.RadioPropagation.wavelength_def`, `PaperLib.RadioPropagation.wavelength_zero_speed`, `PaperLib.RadioPropagation.wavelength_zero_freq`, `PaperLib.RadioPropagation.wavelength_pos`.
- `PaperLib.RadioPropagation.fsplLinear_def`, `PaperLib.RadioPropagation.fsplLinear_zero_dist`, `PaperLib.RadioPropagation.fsplLinear_zero_freq`, `PaperLib.RadioPropagation.fsplLinear_pos`.
- `PaperLib.RadioPropagation.fsplDB_def`, `PaperLib.RadioPropagation.fsplDB_zero_dist`, `PaperLib.RadioPropagation.fsplDB_zero_freq`, `PaperLib.RadioPropagation.fsplDB_eq_toDecibel_fsplLinear`, `PaperLib.RadioPropagation.fsplDB_eq_wavelength`.
- `PaperLib.RadioPropagation.friisReceivedWatts_def`, `PaperLib.RadioPropagation.friisReceivedWatts_zero_power`, `PaperLib.RadioPropagation.friisReceivedWatts_pos`, `PaperLib.RadioPropagation.friisReceivedDBm_def`, `PaperLib.RadioPropagation.wattsToDBm_friisReceivedWatts`.
- `PaperLib.RadioPropagation.apertureGain_def`, `PaperLib.RadioPropagation.apertureGain_zero_area`, `PaperLib.RadioPropagation.apertureGain_zero_freq`, `PaperLib.RadioPropagation.apertureGain_pos`, `PaperLib.RadioPropagation.friisReceivedWatts_aperture`.
- `PaperLib.RadioPropagation.fsplDB_ref_dist`, `PaperLib.RadioPropagation.fsplDB_first_meter`, `PaperLib.RadioPropagation.fsplDB_excess_over_one_meter_indep_freq`, `PaperLib.RadioPropagation.fsplDB_freq_shift`, `PaperLib.RadioPropagation.fsplDB_strictMonoOn_dist`.
- `PaperLib.RadioPropagation.specificLossDB_def`, `PaperLib.RadioPropagation.specificLossDB_zero_left`, `PaperLib.RadioPropagation.specificLossDB_zero_right`, `PaperLib.RadioPropagation.specificLossDB_add_left`, `PaperLib.RadioPropagation.specificLossDB_nonneg`, `PaperLib.RadioPropagation.specificLossDB_pos`.
- `PaperLib.RadioPropagation.ituRainSpecificAtten_def`, `PaperLib.RadioPropagation.ituRainSpecificAtten_zero_coeff`, `PaperLib.RadioPropagation.ituRainSpecificAtten_nonneg`, `PaperLib.RadioPropagation.ituRainSpecificAtten_pos`.
- `PaperLib.RadioPropagation.terrestrialTotalPathLossDB_def`, `PaperLib.RadioPropagation.terrestrialTotalPathLossDB_eq_first_meter`, `PaperLib.RadioPropagation.terrestrialTotalPathLossDB_strictMonoOn`.
- `PaperLib.RadioPropagation.degToRad_def`, `PaperLib.RadioPropagation.degToRad_zero`, `PaperLib.RadioPropagation.degToRad_ninety`, `PaperLib.RadioPropagation.degToRad_180`, `PaperLib.RadioPropagation.degToRad_strictMono`, `PaperLib.RadioPropagation.degToRad_pos_iff`, `PaperLib.RadioPropagation.degToRad_le_pi_div_two_iff`.
- `PaperLib.RadioPropagation.planarSlantRange_def`, `PaperLib.RadioPropagation.planarSlantRange_zero_height`, `PaperLib.RadioPropagation.planarSlantRange_zenith`, `PaperLib.RadioPropagation.planarSlantRange_pos`, `PaperLib.RadioPropagation.planarSlantRange_strictAntiOn`, `PaperLib.RadioPropagation.tendsto_planarSlantRange_atTop_nhdsGT_zero`.
- `PaperLib.RadioPropagation.slantAtmoLossDB_def`, `PaperLib.RadioPropagation.slantAtmoLossDB_zero`, `PaperLib.RadioPropagation.slantAtmoLossDB_zenith`, `PaperLib.RadioPropagation.slantAtmoLossDB_pos`, `PaperLib.RadioPropagation.slantAtmoLossDB_strictAntiOn`, `PaperLib.RadioPropagation.fsplDB_planarSlantRange_strictAntiOn`.
- `PaperLib.RadioPropagation.sphericalSlantRange_def`, `PaperLib.RadioPropagation.sphericalSlantRange_zenith`, `PaperLib.RadioPropagation.sphericalSlantRange_horizon`, `PaperLib.RadioPropagation.sphericalSlantRange_nonneg`, `PaperLib.RadioPropagation.sphericalSlantRange_pos`, `PaperLib.RadioPropagation.sphericalSlantRange_quadratic_law`, `PaperLib.RadioPropagation.sphericalSlantRange_lt_planarSlantRange`.
- `PaperLib.RadioPropagation.sin_degToRad_15_eq`, `PaperLib.RadioPropagation.inv_sin_degToRad_15_eq`, `PaperLib.RadioPropagation.three_point_eight_six_lt_inv_sin_degToRad_15`, `PaperLib.RadioPropagation.sin_degToRad_10_bounds`.

**Literature-linked results**

- *theorem, close match* — Logarithmic Friis link-budget identity, 1 m reference decomposition of free-space path loss, frequency independence of distance-excess FSPL, and effective-aperture frequency cancellation. (5 declarations; Samimi, Rappaport & MacCartney 2015)
- *theorem, close match* — Distance monotonicity of combined FSPL and specific attenuation, elevation-angle antitonicity of slant range, and strict spherical-Earth curvature reduction below the flat-Earth cosecant approximation. (4 declarations; Sulyman, Alwarafy, MacCartney et al. 2016)

**Sources**: [Sulyman, Alwarafy, MacCartney et al. 2016](https://doi.org/10.1109/twc.2016.2594067), *Directional Radio Propagation Path Loss Models for Millimeter-Wave Wireless Networks in the 28-, 60-, and 73-GHz Bands*; [Samimi, Rappaport & MacCartney 2015](https://doi.org/10.1109/lwc.2015.2417559), *Probabilistic Omnidirectional Path Loss Models for Millimeter-Wave Outdoor Communications*; [Haenggi 2012](https://doi.org/10.1017/cbo9781139043816), *Stochastic Geometry for Wireless Networks*


### Leave-One-Out Ensemble Coupling and Conditional Stage Independence for Compress-Forward

`PaperLib.InformationTheory.ChannelCapacity.Relay.CompressForwardCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Relay/CompressForwardCoupling.lean) · 16 public theorems · 15 definitions · 1,481 lines

Paper-independent ensemble-factoring theorems for multi-block compress-forward over $d$-node discrete memoryless relay networks ($3 \le d$), proved under standard Lean axioms:

1. **Real and leave-$k'_S$-out compression rules**: `cfRealCompressRule`, `cfSkipCompressRule`, and the single-block atypicality bridge `cfEnsemble_block_notTypical_eq_singleBlock`.
2. **Wave-stage indexing and candidate/conditioning tuples**: `prefixParts_subset_relay`, `activeSet_subset_relay`, `condSet_subset_relay`, `waveStageBlock`, `cfWaveActiveTuple`, and `cfWaveCondTuple`.
3. **Wave-$w$ leave-$k'_S$-out coupling and conditional stage independence**: `cfBlock_real_eq_skip_of_ne` and `cfEnsemble_wave_leaveOneOut_le`.
4. **Phase-2 unused-source-codeword independence**: `cfSrcKnownTuple`, `cfEnsemble_wrongSource_eq`, and `cfEnsemble_wrongSource_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`cfRealCompressRule`, `cfRealCompressRule_apply`, `cfSkipCompressRule`, `cfSkipCompressRule_apply`, `cfEnsemble_block_notTypical_eq_singleBlock`, `prefixParts_subset_relay`, `activeSet_subset_relay`, `condSet_subset_relay`, `waveStageBlock`, `waveStageBlock_val`, `cfWaveActiveTuple`, `cfWaveCondTuple`, `cfBlock_real_eq_skip_of_ne`, `cfEnsemble_wave_leaveOneOut_le`, `cfSrcKnownTuple`, `cfEnsemble_wrongSource_eq`, `cfEnsemble_wrongSource_le`

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Forward Layered Compress-Forward Decoding and Ordered-Partition Achievability

`PaperLib.InformationTheory.ChannelCapacity.Relay.CompressForwardDecoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Relay/CompressForwardDecoding.lean) · 12 public theorems · 11 definitions · 1,477 lines

Flags: 3 formalization caveats

Forward wave-by-wave ordered-partition layered compress-forward decoder, finite-blocklength ensemble average decoding error bound, and complete unconditional proof of the Yassaee--Aref ordered-partition compress-forward achievability theorem over discrete memoryless $d$-node relay networks ($3 \le d$), proved under standard Lean axioms:

1. **Forward wave-by-wave layered decoder**: `cfLookupWaveIdx`, `cfWaveCandTuple`, `cfWaveConsistent`, `cfDecodeWaveStep`, `cfDecodeWaves`, `cfSrcReconTuple`, `cfSrcConsistent`, and `cfLayeredDecoder`.
2. **Finite-blocklength ensemble error bound**: `cfEnsemble_layeredDecoder_avgError_le`, combining the single-block Markov covering bound, the wave-$w$ leave-one-out packing bound, and the Phase-2 wrong-source-message packing bound via a three-event union bound.
3. **Unconditional achievability theorem**: `yassaee_aref_ordered_partition_cf_achievable_aux`, establishing `IsAchievableRelayAvgRate hd W R` for every rate below the ordered-partition compress-forward rate bound.

**Public declarations** (extracted from source; the module docstring lists none)

`cfLookupWaveIdx`, `cfLookupWaveIdx_of_neg`, `cfWaveCandTuple`, `cfWaveConsistent`, `cfDecodeWaveStep`, `cfDecodeWaves`, `cfDecodeWaves_apply`, `cfSrcReconTuple`, `cfSrcConsistent`, `cfLayeredDecoder`, `cfLayeredDecoder_apply`, `cfEnsemble_layeredDecoder_avgError_le`, `yassaee_aref_ordered_partition_cf_achievable_aux`

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Multi-Block Compress-Forward Random Codebook Ensemble and Marginal Invariance

`PaperLib.InformationTheory.ChannelCapacity.Relay.CompressForwardEnsemble` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Relay/CompressForwardEnsemble.lean) · 26 public theorems · 27 definitions · 1,221 lines

Paper-independent random codebook ensemble and strictly causal multi-block relay execution infrastructure for discrete memoryless $d$-node relay networks ($3 \le d$), proved under standard Lean axioms:

1. **Single-block and multi-block codebooks**: `CFBlockCodebook`, `cfBlockCodebookEquiv`, `CFMultiBlockCodebook`, and their product ensemble distributions `cfBlockCodebookPMF` and `cfMultiBlockPMF` with exact product evaluations.
2. **Causal per-relay compression execution and block trajectory law**: `CFCompressRule`, `cfRelayPrevIdx`, `cfBlockPrevIdx`, `cfBlockCurrIdx`, `cfBlockInput`, `cfBlockYhat`, `cfBlockOutcome`, and `cfBlockTrajectoryPMF` with exact block-product factorization.
3. **Strictly causal `RelayNetworkBlockCode` with tail padding**: `cfMsgEquiv`, `extractBlocks`, `cfMultiBlockRelayCode`, exact pushforward identity `relayTrajectoryPMF_cfMultiBlockRelayCode_map_extractBlocks`, and padding-eliminated error formulas `relayCodeWordError_cfMultiBlockRelayCode` and `relayAvgBlockError_cfMultiBlockRelayCode`.
4. **Single-block marginal invariance**: `cfEnsemble_block_expectation_eq_singleBlock`, proving that the ensemble expectation of any observable of block `b₀` coincides with its single-block i.i.d. expectation under `channelJointPMF (cfInputPMF hd pX1 pX) W` and independent per-relay compression codebooks drawn from `cfYhatGivenX`.
5. **Deterministic code existence**: `exists_relayBlockCode_avgError_le_of_ensemble`.

**Public declarations** (extracted from source; the module docstring lists none)

`CFBlockCodebook`, `cfBlockCodebookEquiv`, `CFMultiBlockCodebook`, `cfBlockCodebookPMF`, `cfBlockCodebookPMF_apply`, `cfMultiBlockPMF`, `cfMultiBlockPMF_apply`, `CFCompressRule`, `cfRelayPrevIdx`, `cfBlockPrevIdx`, `cfBlockCurrIdx`, `cfBlockPrevIdx_zero`, `cfBlockPrevIdx_succ`, `cfBlockPrevIdx_congr`, `cfBlockYhat`, `cfBlockInput`, `cfBlockInput_source`, `cfBlockInput_relay`, `cfBlockInput_dest`, `cfBlockInput_congr`, `cfBlockOutcome`, `cfBlockTrajectoryPMF`, `cfBlockTrajectoryPMF_apply`, `cfMsgEquiv`, `extractBlocks`, `extractBlocks_apply`, `cfMultiBlockRelayCode`, `relayTrajectoryPMF_cfMultiBlockRelayCode_map_extractBlocks`, `relayCodeWordError_cfMultiBlockRelayCode`, `relayAvgBlockError_cfMultiBlockRelayCode`, `cfEnsemble_block_expectation_eq_singleBlock`, `exists_relayBlockCode_avgError_le_of_ensemble`

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Compress-Forward Stage and Source Packing Bounds

`PaperLib.InformationTheory.ChannelCapacity.Relay.CompressForwardPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Relay/CompressForwardPacking.lean) · 20 public theorems · 9 definitions · 741 lines

Change-of-measure packing bounds for ordered-partition layered compress-forward decoding over discrete memoryless $d$-node relay networks ($3 \le d$), proved under standard Lean axioms:

1. **Stage marginals and active/conditioning equivalences**: decoder-facing stage projection `stageProj`, stage marginal `stageMarginalPMF`, and `stageSplitEquiv` splitting `P.prefixParts l` into `P.activeSet S l ∪ P.condSet S l` (and at stage `l - 1`).
2. **Wrong-codeword stage channel and single-stage packing bound**: `stageWrongChannel`, its block extension factorization `dmcExtend_stageWrongChannel_apply`, sensitivity constant `stagePackingConst`, and `stageWrongCodewordPacking_le`.
3. **Multi-stage ordered-partition product packing bound**: uniform sensitivity constant `orderedPartitionPackingConst` and `orderedPartitionWrongWavePacking_le`, telescoping via `sum_stage_wrong_exponent_eq_orderedPartitionRateBound` and handling start-up waves where `S ⊆ P.prefixParts w`.
4. **Phase-2 source wrong-message packing bound**: `sourceProj`, `sourceMarginalPMF`, `sourcePackingConst`, and `sourceWrongMsgPacking_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`stageProj`, `stageProj_apply`, `stageMarginalPMF`, `stageSplitEquiv`, `stageSplitEquiv_apply_subRV`, `stageSplitEquiv_apply_stageProj`, `stageSplitEquiv_symm_apply_x_active`, `stageSplitEquiv_symm_apply_x_cond`, `stageSplitEquiv_symm_apply_yhat_active`, `stageSplitEquiv_symm_apply_yhat_cond`, `stageSplitEquiv_symm_apply_yDest`, `stageWrongChannel`, `stageWrongChannel_apply`, `dmcExtend_stageWrongChannel_apply`, `stagePackingConst`, `stagePackingConst_nonneg`, `stageWrongCodewordPacking_le`, `orderedPartitionPackingConst`, `orderedPartitionPackingConst_nonneg`, `orderedPartitionWrongWavePacking_le`, `sourceProj`, `sourceProj_apply`, `sourceMarginalPMF`, `sourcePackingConst`, `sourcePackingConst_nonneg`, `sourceWrongMsgPacking_le`

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Conditional Channel Laws and Stage-Sum Entropy Telescoping for Ordered Relay Partitions

`PaperLib.InformationTheory.ChannelCapacity.Relay.LayeredPartitionEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Relay/LayeredPartitionEntropy.lean) · 24 public theorems · 3 definitions · 565 lines

Flags: 1 formalization caveat

Single-letter marginal, conditional-channel, and stage-telescoping identities for the factored compress-forward joint distribution `cfJointPMF` and ordered relay partitions `OrderedRelayPartition` over $d$-node discrete memoryless relay networks ($3 \le d$), proved under standard Lean axioms.

**Main declarations**

- `PaperLib.InformationTheory.cfJointPMF_map_x_source`, `PaperLib.InformationTheory.cfJointPMF_map_x_relay`, `PaperLib.InformationTheory.cfJointPMF_map_x_relays`, `PaperLib.InformationTheory.cfJointPMF_map_x_source_and_relays`, `PaperLib.InformationTheory.cfJointPMF_condEntropy_source_given_relays`, `PaperLib.InformationTheory.cfJointPMF_source_mi_eq_entropy_sub`.
- `PaperLib.InformationTheory.cfYhatGivenX`, `PaperLib.InformationTheory.cfYhatGivenX_apply`, `PaperLib.InformationTheory.cfYhatGivenX_apply_of_ne_zero`, `PaperLib.InformationTheory.cfYhatGivenX_mul_pX`, `PaperLib.InformationTheory.cfJointPMF_map_relay_triple`, `PaperLib.InformationTheory.cfJointPMF_condYhat_eq_pi`.
- `PaperLib.InformationTheory.stageOf`, `PaperLib.InformationTheory.mem_parts_stageOf`, `PaperLib.InformationTheory.stageOf_eq_iff`, `PaperLib.InformationTheory.partSet_disjoint`, `PaperLib.InformationTheory.mem_partSet_iff`, `PaperLib.InformationTheory.activeSet_disjoint`, `PaperLib.InformationTheory.biUnion_activeSet`, `PaperLib.InformationTheory.biUnion_activeSet_pred`, `PaperLib.InformationTheory.activeSet_pred_subset_condSet`, `PaperLib.InformationTheory.disjoint_activeSet_condSet`, `PaperLib.InformationTheory.activeSet_union_condSet`.
- `PaperLib.InformationTheory.stageCondEntropy_eq_zero_of_empty`, `PaperLib.InformationTheory.relayCondMI_eq_condEntropy_sub`, `PaperLib.InformationTheory.sum_stage_wrong_exponent_eq_orderedPartitionRateBound`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*


### Single-Block Multivariate Markov Covering for Compress-Forward Relay Networks

`PaperLib.InformationTheory.ChannelCapacity.Relay.RelayMarkovCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/Relay/RelayMarkovCovering.lean) · 10 public theorems · 12 definitions · 1,399 lines

Single-block random covering selector, leave-one-out coupling, single-block compress-forward outcome distribution, and the multivariate Markov covering lemma for $d$-node discrete memoryless relay networks ($3 \le d$), proved under standard Lean axioms.

**Main declarations**

- `PaperLib.InformationTheory.cfRelayCompressIdx`, `PaperLib.InformationTheory.cfRelayCompressIdx_def`, `PaperLib.InformationTheory.cfRelayCompressIdxSkip`, `PaperLib.InformationTheory.cfRelayCompressIdxSkip_def`, `PaperLib.InformationTheory.cfRelayCompressIdxSkip_ne`, `PaperLib.InformationTheory.cfRelayCompressIdxSkip_congr`, `PaperLib.InformationTheory.cfRelayCompressIdx_eq_cfRelayCompressIdxSkip`.
- `PaperLib.InformationTheory.cfSingleBlockOutcomePMF`, `PaperLib.InformationTheory.cfSingleBlockOutcomePMF_def`, `PaperLib.InformationTheory.cfSingleBlockOutcomePMF_map_xy`, `PaperLib.InformationTheory.cfSingleBlockNotTypicalProb`, `PaperLib.InformationTheory.cfSingleBlockNotTypicalProb_def`, `PaperLib.InformationTheory.cfSingleBlockNotTypicalProb_nonneg`.
- `PaperLib.InformationTheory.cf_singleBlock_not_strongTypical_tendsto_zero`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Yassaee & Aref 2014](https://doi.org/10.1109/tit.2014.2334328), *Compress-and-Forward Scheme for Relay Networks: Backword Decoding and Connection to Bisubmodular Flows*; [Cover & El Gamal 1979](https://doi.org/10.1109/tit.1979.1056084), *Capacity theorems for the relay channel*


### Simplex Set Channel Capacity, Information Radius, and Carathéodory Reduction

`PaperLib.InformationTheory.ChannelCapacity.SimplexCapacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/SimplexCapacity.lean) · 27 public theorems · 5 definitions · 1,382 lines

Channel capacity $C(A)$ of a subset $A \subseteq \mathrm{PMF}\,Y$ of output distributions on a finite alphabet $Y$, its entropy-difference variational formula, metric characterizations of $C(A) = 0$ (singleton/empty sets via strict concavity of Shannon entropy) and $C(A) = \log_2 |Y|$ (all Dirac masses in the closure $\overline{A}$, or in $A$ when $A$ is compact), the minimax Kullback–Leibler information radius $R(A) = \inf_q \sup_{p \in A} D(p \Vert q)$ and diameter $\mathrm{diam}_{\mathrm{KL}}(A)$ with the Kemperman–Topsøe equality $\mathrm{ofReal}(\log 2 \cdot C(A)) = R(A)$, and Carathéodory support reduction showing that any nonempty compact $A \subseteq \mathrm{PMF}\,Y$ has a nonempty finite subset $T \subseteq A$ with $|T| \le |Y|$ and $C(T) = C(A)$.

**Main declarations**

- `InformationTheory.instTopologicalSpacePMF`, `InformationTheory.instMetricSpacePMF`, `InformationTheory.instCompactSpacePMF`: pointwise / $\ell_1$ metric and compact topology on `PMF Y` (scoped in `scoped[InformationTheory.PMFTopology]`).
- `InformationTheory.simplexSetCapacity`, `InformationTheory.simplexSetCapacity_def`, `InformationTheory.bddAbove_simplexSetCapacity`, `InformationTheory.channelMutualInfo_le_simplexSetCapacity`, `InformationTheory.simplexSetCapacity_empty`, `InformationTheory.simplexSetCapacity_nonneg`, `InformationTheory.simplexSetCapacity_le_logb_card`, `InformationTheory.simplexSetCapacity_mono`, `InformationTheory.simplexSetCapacity_eq_infoCapacity`, `InformationTheory.simplexSetCapacity_eq_sSup_entropy_sub`.
- `InformationTheory.simplexSetCapacity_eq_zero_iff`, `InformationTheory.simplexSetCapacity_closure`, `InformationTheory.simplexSetCapacity_eq_logb_card_iff_closure`, `InformationTheory.simplexSetCapacity_eq_logb_card_iff_of_isCompact`.
- `InformationTheory.simplexInfoRadius`, `InformationTheory.simplexInfoRadius_def`, `InformationTheory.simplexInfoDiameter`, `InformationTheory.simplexInfoDiameter_def`, `InformationTheory.ofReal_mul_simplexSetCapacity_le_simplexInfoRadius`, `InformationTheory.simplexInfoRadius_le_simplexInfoDiameter`, `InformationTheory.ofReal_mul_simplexSetCapacity_eq_simplexInfoRadius`.
- `InformationTheory.exists_finset_subset_card_le_simplexSetCapacity_eq`, `InformationTheory.exists_finset_subset_card_le_image_simplexSetCapacity_eq`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Sibson 1969](https://doi.org/10.1007/bf00537520), *Information radius*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*


### Total-Variation Data Processing and Soft Covering Lemmas

`PaperLib.InformationTheory.ChannelCapacity.SoftCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/SoftCovering.lean) · 12 public theorems · 5 definitions · 1,161 lines

Total-variation ($\ell_1$) data processing inequalities for discrete channels and probability mass functions, together with the expected and doubly-exponential strong soft covering theorems for independent random codebooks over discrete memoryless channels.

**Main declarations**

- `InformationTheory.pmfL1Dist_bind_le`, `InformationTheory.pmfL1Dist_channelJointPMF_left`, `InformationTheory.pmfL1Dist_channelJointPMF_right`, `InformationTheory.pmfL1Dist_channelJointPMF_le`.
- `InformationTheory.softCoveringOutputPMF`, `InformationTheory.softCoveringOutputPMF_def`, `InformationTheory.softCoveringOutputPMF_apply`, `InformationTheory.toReal_softCoveringOutputPMF_apply`.
- `InformationTheory.exists_channelThresholdSet_prob_le_exp`, `InformationTheory.softCovering_expected_tvDist_le_exp`, `InformationTheory.strong_softCovering_prob_le_exp_exp`.
- `InformationTheory.exists_pmfL1Dist_bind_lt`, `InformationTheory.exists_binarySymmetricChannel_softCovering`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Han 2003](https://doi.org/10.1007/978-3-662-12066-8), *Information-Spectrum Methods in Information Theory*; [Cuff 2013](https://doi.org/10.1109/tit.2013.2279330), *Distributed Channel Synthesis*; [Cuff 2016](https://doi.org/10.1109/isit.2016.7541842), *Soft covering with high probability*; [Wyner 1975](https://doi.org/10.1002/j.1538-7305.1975.tb02040.x), *The wire-tap channel*


### Water-Filling Power Allocation over Parallel and Matrix Gaussian Channels

`PaperLib.InformationTheory.ChannelCapacity.WaterFilling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/WaterFilling.lean) · 66 public theorems · 6 definitions · 1,397 lines

Flags: 3 formalization caveats

This module develops the convex optimization theory of water-filling power allocation across parallel Gaussian channels with gains $g : \iota \to \mathbb{R}$ and power budget $P \ge 0$ over a finite index type $\iota$, together with its complex positive-semidefinite matrix generalization for $\log\mathrm{Re}\det(\mathbf{I}_\iota + \mathbf{D}\mathbf{\Lambda}\mathbf{D})$.

**Main definitions**

- `PaperLib.InformationTheory.waterFillingModeAlloc`: single-mode allocation $p(\xi, \mu) = \max(0, \mu - \xi^{-1})$ for $\xi > 0$ and $0$ for $\xi \le 0$.
- `PaperLib.InformationTheory.waterFillingTotal`: total allocated power $T_g(\mu) = \sum_{i \in \iota} p(g_i, \mu)$ as a function of the water level $\mu$.
- `PaperLib.InformationTheory.waterFillingLevel`: canonical water-filling level $\mu^\star(g, P) = \inf \{ \mu \ge 0 \mid P \le T_g(\mu) \}$.
- `PaperLib.InformationTheory.waterFillingAlloc`: optimal power allocation $p_i^\star(g, P) = p(g_i, \mu^\star(g, P))$.
- `PaperLib.InformationTheory.scaledWaterFillingAlloc`: bandwidth-scaled allocation $p_i^{\star,\kappa}(g, P) = p_i^\star(g / \kappa, P)$.
- `PaperLib.InformationTheory.waterFillingCov`: diagonal complex water-filling transmit covariance matrix $\mathrm{diag}(p_i^\star(g, P))_{i \in \iota}$.

**Main results**

- `PaperLib.InformationTheory.waterFillingModeAlloc_kkt`: single-mode KKT optimality conditions.
- `PaperLib.InformationTheory.existsUnique_waterFillingLevel` and `PaperLib.InformationTheory.waterFillingTotal_waterFillingLevel`: IVT existence, uniqueness, and exact budget saturation $\sum_{i \in \iota} p_i^\star(g, P) = P$.
- `PaperLib.InformationTheory.waterFillingAlloc_eq_of_large_power`: high-power closed-form expansion once all subchannels are active.
- `PaperLib.InformationTheory.waterFillingAlloc_mono`, `PaperLib.InformationTheory.waterFillingAlloc_lipschitz`, `PaperLib.InformationTheory.waterFillingAlloc_sum_logb_strictMono`, `PaperLib.InformationTheory.measurable_waterFillingLevel`, and `PaperLib.InformationTheory.measurable_waterFillingAlloc`: monotonicity, Lipschitz continuity, strict sum-rate monotonicity, and Borel measurability.
- `PaperLib.InformationTheory.sum_log_le_sum_log_waterFillingAlloc`, `PaperLib.InformationTheory.sum_logb_two_le_sum_logb_two_waterFillingAlloc`, `PaperLib.InformationTheory.scaledWaterFillingAlloc_eq_mul_waterFillingAlloc`, and `PaperLib.InformationTheory.sum_mul_logb_two_le_scaledWaterFillingAlloc`: global optimality and fractional-bandwidth scaling for parallel Gaussian channels.
- `PaperLib.InformationTheory.posLogDet_diagonal_mul_le_waterFilling`, `PaperLib.InformationTheory.eq_diagonal_of_posDef_re_det_eq_prod_diag`, and `PaperLib.InformationTheory.eq_waterFillingCov_of_posLogDet_eq`: Hadamard equality criterion, global PSD optimality, and strict uniqueness of `waterFillingCov`.

**Literature-linked results**

- *theorem, exact match* — Continuity, piecewise-linear monotonicity, and coercivity of waterFillingTotal, exact power-budget identity ∑_i p_i* = P, high-SNR closed-form expansion once all subchannels are active, scaling equivariance, measurability, and global log-sum capacity optimality. (42 declarations; Boyd & Vandenberghe 2004; Cover & Thomas 2006; Gallager 1968)
- *theorem, close match* — Single-mode KKT optimality, Intermediate Value Theorem existence and uniqueness of the water level, Hadamard equality criterion, and strict uniqueness of the diagonal water-filling covariance matrix maximizing log Re det(I + D Λ D) on the PSD cone. (24 declarations; Lozano, Tulino & Verdú 2006; Boyd & Vandenberghe 2004; Cover & Thomas 2006)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; Gallager 1968, *Information Theory and Reliable Communication*; [Lozano, Tulino & Verdú 2006](https://doi.org/10.1109/tit.2006.876220), *Optimum power allocation for parallel Gaussian channels with arbitrary input distributions*


### Single-Letter Wiretap Secrecy Rates, Side-Information Cancellation, and Additive-Noise Entropy

`PaperLib.InformationTheory.ChannelCapacity.WiretapChannel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/WiretapChannel.lean) · 47 public theorems · 11 definitions · 1,222 lines

Flags: 1 formalization caveat

This module develops the single-letter measure-theoretic foundations of memoryless wiretap channels and additive-noise mutual information under standard Lean axioms, following Wyner (1975), Csiszár and Körner (1978), and Leung-Yan-Cheong and Hellman (1978):

1. **Csiszár–Körner wiretap secrecy rates and secrecy capacity**: `ℝ≥0∞`-valued direct-input and auxiliary pre-coded secrecy rates (`wiretapInputSecrecyRateNats`, `wiretapInputSecrecyRateBits`, `wiretapSecrecyRateNats`, `wiretapSecrecyRateBits`) defined via truncated `ℝ≥0∞` subtraction so infinite eavesdropper mutual information yields zero secrecy rate, variational secrecy capacity over arbitrary auxiliary measurable spaces (`wiretapSecrecyCapacityNats`, `wiretapSecrecyCapacityBits`), pre- and post-processing Markov-kernel data-processing inequalities (`channelMutualInfo_comp_left_le`, `channelMutualInfo_comp_right_le`), and random-variable secrecy rates (`wiretapSecrecyRateRVNats`, `wiretapSecrecyRateRVBits`) with measurable-equivalence invariance.
2. **Side-information eavesdropper and additive interference cancellation**: irrelevance of an independent auxiliary coordinate (`mutualInfoRV_prod_indepFun_right`) and invariance of mutual and conditional mutual information under known additive side-information interference (`mutualInfoRV_add_known_interference_prod`, `condMutualInfoRV_add_known_interference`, `condMutualInfoRV_add_interference_add_noise`).
3. **Additive-noise differential-entropy decompositions**: exact identities `I(X; f(X) + V) = h(f(X) + V) - h(V)` for independent square-integrable signals and finite-entropy noise on `ℝ` (`toReal_mutualInfoRV_add_indep_eq_diffEntropy_sub`) and on `EuclideanSpace ℝ ι` (`toReal_mutualInfoRV_add_indep_eq_multivariateDiffEntropy_sub`).
4. **Scalar Gaussian wiretap benchmark**: the scalar additive white Gaussian noise Markov kernel (`scalarAWGNKernel`) and the Leung-Yan-Cheong–Hellman closed-form positive secrecy rate (`gaussianWiretapSecrecyRateBits`, `wiretapInputSecrecyRateBits_gaussianReal_scalarAWGNKernel`, `wiretapSecrecyRateRVBits_gaussianReal_add_indep`, `wiretapSecrecyRateRVBits_gaussianReal_add_indep_pos`).

**Main declarations**

- `PaperLib.InformationTheory.wiretapInputSecrecyRateNats`, `PaperLib.InformationTheory.wiretapInputSecrecyRateBits`, `PaperLib.InformationTheory.wiretapSecrecyRateNats`, `PaperLib.InformationTheory.wiretapSecrecyRateBits`, `PaperLib.InformationTheory.wiretapSecrecyCapacityNats`, `PaperLib.InformationTheory.wiretapSecrecyCapacityBits`.
- `PaperLib.InformationTheory.channelMutualInfo_comp_left_le`, `PaperLib.InformationTheory.channelMutualInfo_comp_right_le`, `PaperLib.InformationTheory.wiretapSecrecyRateBits_le_wiretapSecrecyCapacityBits`, `PaperLib.InformationTheory.wiretapInputSecrecyRateBits_le_wiretapSecrecyCapacityBits`, `PaperLib.InformationTheory.wiretapSecrecyCapacityNats_le`.
- `PaperLib.InformationTheory.wiretapSecrecyRateRVNats`, `PaperLib.InformationTheory.wiretapSecrecyRateRVBits`, `PaperLib.InformationTheory.sub_div_log_two_le_toReal_wiretapSecrecyRateRVBits`, `PaperLib.InformationTheory.wiretapSecrecyRateRVBits_eq_wiretapInputSecrecyRateBits`, `PaperLib.InformationTheory.mutualInfoRV_comp_measurableEquiv_left`, `PaperLib.InformationTheory.mutualInfoRV_comp_measurableEquiv_right`, `PaperLib.InformationTheory.wiretapSecrecyRateRVBits_comp_measurableEquiv`.
- `PaperLib.InformationTheory.mutualInfoRV_prod_indepFun_right`, `PaperLib.InformationTheory.mutualInfoRV_add_known_interference_prod`, `PaperLib.InformationTheory.condMutualInfoRV_add_known_interference`, `PaperLib.InformationTheory.condMutualInfoRV_add_interference_add_noise`.
- `PaperLib.InformationTheory.toReal_mutualInfoRV_add_indep_eq_diffEntropy_sub`, `PaperLib.InformationTheory.toReal_mutualInfoRV_add_indep_eq_multivariateDiffEntropy_sub`.
- `PaperLib.InformationTheory.scalarAWGNKernel`, `PaperLib.InformationTheory.gaussianWiretapSecrecyRateBits`, `PaperLib.InformationTheory.wiretapInputSecrecyRateBits_gaussianReal_scalarAWGNKernel`, `PaperLib.InformationTheory.wiretapSecrecyRateRVBits_gaussianReal_add_indep`, `PaperLib.InformationTheory.wiretapSecrecyRateRVBits_gaussianReal_add_indep_pos`.

**Sources**: [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Wyner 1975](https://doi.org/10.1002/j.1538-7305.1975.tb02040.x), *The wire-tap channel*; [Csiszár & Körner 1978](https://doi.org/10.1109/tit.1978.1055892), *Broadcast channels with confidential messages*; [Leung-Yan-Cheong & Hellman 1978](https://doi.org/10.1109/tit.1978.1055917), *The Gaussian wire-tap channel*


### Discrete Memoryless Wiretap Secrecy Codes, Rényi Measures, and Smooth Max-Information

`PaperLib.InformationTheory.ChannelCapacity.WiretapSecrecyCode.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/ChannelCapacity/WiretapSecrecyCode/Basic.lean) · 75 public theorems · 21 definitions · 1,052 lines

Flags: 3 formalization caveats

Foundational finite-alphabet carriers, natural-base entropy/divergence functionals, and smooth max-information bounds for discrete memoryless wiretap channel coding under standard Lean axioms, built directly over canonical `InformationTheory.DiscreteChannel`, `InformationTheory.ChannelBlockCode`, `InformationTheory.dmcExtend`, `InformationTheory.compChannel`, `InformationTheory.channelOutputPMF`, `InformationTheory.channelJointPMF`, `InformationTheory.channelMutualInfoNat`, `PaperLib.InformationTheory.jointMutualInfoReal`, `InformationTheory.infoCapacity`, `InformationTheory.pmfShannonEntropyReal`, `InformationTheory.discreteKLDiv`, `PMF.uniformFintype`, and `PMF.prod`:

1. **Natural-base conditional entropies, Rényi quantities, mutual information & capacity**:
- `PaperLib.InformationTheory.condChannelEntropy` and `PaperLib.InformationTheory.condJointEntropy`, with the chain rule `condJointEntropy_eq_sub`, swap symmetry `condJointEntropy_channelJointPMF_swap`, and `condEntropyReal` bridge.
- `PaperLib.InformationTheory.renyiDivOrder` ($D_{1+s}(P \Vert Q)$) and `PaperLib.InformationTheory.condRenyiEntropy` ($H_{1+s}(A \mid E)$), with exponential moment identities, KL domination `discreteKLDiv_le_renyiDivOrder`, order monotonicity `renyiDivOrder_mono`, and $s \to 0^+$ right-hand limits `tendsto_renyiDivOrder_nhdsGT_zero` and `tendsto_condRenyiEntropy_nhdsGT_zero`.
- `PaperLib.InformationTheory.jointMutualInfoNat` ($I(X \wedge Y)$) and `PaperLib.InformationTheory.channelCapacityNat` ($C_W$), with entropy/KL decompositions and capacity attainment `isGreatest_range_channelMutualInfoNat`.
2. **Randomized wiretap secrecy codes and memoryless degradation**:
- `PaperLib.InformationTheory.WiretapSecrecyCode` (with deterministic embedding `WiretapSecrecyCode.ofBlockCode`), average decoding error probability `PaperLib.InformationTheory.avgDecodingError` (agreeing with `avgBlockError` on `ofBlockCode`), and mutual-information secrecy leakage `PaperLib.InformationTheory.secrecyLeakage`.
- Memoryless extension distributivity `PaperLib.InformationTheory.dmcExtend_compChannel` and degraded-channel data processing (`channelMutualInfoNat_compChannel_le`, `channelCapacityNat_compChannel_le`).
3. **Subnormalized channels, smooth max-information & positivity constants**:
- `PaperLib.InformationTheory.SubnormChannel`, `PaperLib.InformationTheory.maskedSubchannel`, `PaperLib.InformationTheory.maxInfo` ($I_{\max}(W)$), `PaperLib.InformationTheory.smoothAdmSet`, and $\varepsilon$-smooth max-information `PaperLib.InformationTheory.smoothMaxInfo` ($I_{\max}^\varepsilon(W)$).
- Encoded channels `PaperLib.InformationTheory.encodedChannel`, Hoeffding smoothing parameter `PaperLib.InformationTheory.smoothEps`, and minimum positive probability constants `PaperLib.InformationTheory.minPosProb`, `PaperLib.InformationTheory.minPosChannelProb`, and `PaperLib.InformationTheory.channelConst`.

**Main definitions**

- `PaperLib.InformationTheory.condChannelEntropy`, `PaperLib.InformationTheory.condJointEntropy`, `PaperLib.InformationTheory.renyiDivOrder`, `PaperLib.InformationTheory.condRenyiEntropy`, `PaperLib.InformationTheory.jointMutualInfoNat`, `PaperLib.InformationTheory.channelCapacityNat`.
- `PaperLib.InformationTheory.WiretapSecrecyCode`, `PaperLib.InformationTheory.WiretapSecrecyCode.ofBlockCode`, `PaperLib.InformationTheory.avgDecodingError`, `PaperLib.InformationTheory.secrecyLeakage`.
- `PaperLib.InformationTheory.SubnormChannel`, `PaperLib.InformationTheory.SubnormChannel.ofChannel`, `PaperLib.InformationTheory.maskedSubchannel`, `PaperLib.InformationTheory.maxInfo`, `PaperLib.InformationTheory.smoothAdmSet`, `PaperLib.InformationTheory.smoothMaxInfo`, `PaperLib.InformationTheory.encodedChannel`, `PaperLib.InformationTheory.smoothEps`, `PaperLib.InformationTheory.minPosProb`, `PaperLib.InformationTheory.minPosChannelProb`, `PaperLib.InformationTheory.channelConst`.

**Main results**

- `PaperLib.InformationTheory.condJointEntropy_eq_sub`, `PaperLib.InformationTheory.condJointEntropy_eq_condEntropyReal`, `PaperLib.InformationTheory.condJointEntropy_channelJointPMF_swap`, `PaperLib.InformationTheory.discreteKLDiv_le_renyiDivOrder`, `PaperLib.InformationTheory.renyiDivOrder_mono`, `PaperLib.InformationTheory.tendsto_renyiDivOrder_nhdsGT_zero`, `PaperLib.InformationTheory.tendsto_condRenyiEntropy_nhdsGT_zero`, `PaperLib.InformationTheory.isGreatest_range_channelMutualInfoNat`, `PaperLib.InformationTheory.channelMutualInfoNat_compChannel_le`, `PaperLib.InformationTheory.channelCapacityNat_compChannel_le`.
- `PaperLib.InformationTheory.avgDecodingError_ofBlockCode`, `PaperLib.InformationTheory.dmcExtend_compChannel`, `PaperLib.InformationTheory.smoothMaxInfo_le_of_mem`, `PaperLib.InformationTheory.neg_log_toReal_le_channelConst`.

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [El Gamal & Kim 2011](https://doi.org/10.1017/cbo9781139030687), *Network Information Theory*; [Hayashi 2007](https://doi.org/10.1007/978-3-540-74636-2), *Quantum Information Theory and Quantum Statistics*; [Wyner 1975](https://doi.org/10.1002/j.1538-7305.1975.tb02040.x), *The wire-tap channel*; [Csiszár & Körner 1978](https://doi.org/10.1109/tit.1978.1055892), *Broadcast channels with confidential messages*; [Rényi 1961](https://openalex.org/W2122882636), *On Measures of Entropy and Information*; [Vitanov, Dupuis, Tomamichel & Renner 2013](https://doi.org/10.1109/tit.2013.2238656), *Chain Rules for Smooth Min- and Max-Entropies*


