# Padic Hodge

Area `PaperLib.NumberTheory.PadicHodge` of DeepMind's PaperLib: 15 modules, 1,115 public theorems, 257 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcyclicPhiModule` | 66 | Duals, Acyclicity, and Filtration Shrinkage for Filtered $(\varphi, N)$-Modules |
| `BanachColmez` | 82 | Banach–Colmez Categories, Curvature Filtrations, and Categorified Height |
| `CanonicalForms` | 62 | Canonical Frobenius Forms and Classification for Rank-Two Product-Ring Modules |
| `KatoReciprocity/GaussTwistedEuler` | 51 | Primitive Gauss Sums, Pro-$p$ Hecke Euler Stripping, and Crystalline Multipliers |
| `KatoReciprocity/KubotaTwistedFactor` | 44 | Pro-$p$ Tower Moduli, Kato Smoothing Multipliers, and Betti Parity Projectors |
| `KatoReciprocity/SiegelLogDifferential` | 44 | Smoothed Siegel Units, Logarithmic Differentials, and Kato-Kings Eisenstein Moments |
| `KatoReciprocity/SiegelLogResidue` | 35 | Periodic Bernoulli Tower Distributions and Auxiliary $(c, d)$-Smoothing Integrality |
| `KatoReciprocity/SyntomicLogKernel` | 52 | Pro-$p$ Modular Diamond Towers and Filtered Crystalline Frobenius Modules |
| `MatrixFrobNorm` | 110 | Matrix Frobenius Shifts, Semilinear Conjugation, and Twisted Matrix Norms |
| `Monodromy` | 78 | Rank-Two Monodromy Operators and Simultaneous $(\varphi, N)$ Normal Forms |
| `PeriodAlgebra` | 104 | Tilting Perfection Sequences, Polynomial $B_{\mathrm{st}}$, and Filtration Windows |
| `ProductRingFrobenius` | 158 | Cyclic Frobenius Shift, Idempotents, and Norm Equations on Product Rings |
| `QuasiBanachColmez` | 51 | Quasi-Banach–Colmez (`qBC`) Envelopes in Ambient Abelian Categories |
| `SemistablePComplex` | 82 | Semistable $P$-Complexes, Bloch–Kato Exponentials, Trace Isomorphisms, and Bézout Convolutions |
| `ValuedModule` | 96 | Rational Additive Valuations and Ultrametric Quadratic Slope Bounds |

### Duals, Acyclicity, and Filtration Shrinkage for Filtered $(\varphi, N)$-Modules

`PaperLib.NumberTheory.PadicHodge.AcyclicPhiModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/AcyclicPhiModule.lean) · 66 public theorems · 9 definitions · 1,331 lines

Dual filtered $(\varphi, N)$-modules, orthogonal dual filtrations, Fargues–Fontaine degrees and slopes, canonical quotients, acyclicity, codimension-$1$ filtration shrinkage to weak admissibility (both unrestricted and bounded within a fixed filtration window), and $\mathbb{Q}_p$ separation witnesses.

**Main declarations**

- **Orthogonal dual filtrations & shrinkage**: `Submodule.orthZFiltration`, `Submodule.zGradedDim_orthZFiltration`, `Submodule.hodgeEndpoint_orthZFiltration`, `Submodule.hodgeEndpoint_mono_of_le`, `Submodule.shrinkZFiltration`, `Submodule.hodgeEndpoint_shrinkZFiltration`, `Submodule.exists_codimOne_between_not_le`.
- **Dual filtered $(\varphi, N)$-modules**: `FilteredPhiNModule.dualFrobenius`, `FilteredPhiNModule.dual`, `FilteredPhiNModule.dual_monodromy_eq_zero_iff`, `FilteredPhiNModule.hodgeEndpoint_dual`, `FilteredPhiNModule.newtonEndpoint_dual`, `FilteredPhiNModule.IsPhiNStable.dualAnnihilator`, `FilteredPhiNModule.IsPhiNStable.dualCoannihilator`.
- **Fargues–Fontaine degree, slopes, quotients, & acyclicity**: `FilteredPhiNModule.ffDeg`, `FilteredPhiNModule.ffSlope`, `FilteredPhiNModule.ffDeg_dual`, `FilteredPhiNModule.quotient`, `FilteredPhiNModule.ffDeg_eq_add_of_strict_exact`, `FilteredPhiNModule.ffDeg_subobject_add_quotient`, `FilteredPhiNModule.IsAcyclic`, `FilteredPhiNModule.isWeaklyAdmissible_iff_isAcyclic_and_ffDeg_eq_zero`, `FilteredPhiNModule.isAcyclic_iff_forall_quotient_ffDeg_nonneg`, `FilteredPhiNModule.IsAcyclic.of_strict_surjective`, `FilteredPhiNModule.isWeaklyAdmissible_dual_iff`.
- **Filtration shrinkage**: `FilteredPhiNModule.exists_shrinkZFiltration_isAcyclic_of_pos`, `FilteredPhiNModule.isAcyclic_of_le_isWeaklyAdmissible`, `FilteredPhiNModule.isAcyclic_iff_exists_le_isWeaklyAdmissible`, `FilteredPhiNModule.filtration_one_ne_bot_of_ffDeg_pos`, `FilteredPhiNModule.exists_shrinkZFiltration_bounds_of_pos`, `FilteredPhiNModule.isAcyclic_iff_exists_le_isWeaklyAdmissible_of_bounds`.
- **Witnesses**: `FilteredPhiNModule.isWeaklyAdmissible_padicRankOneModule_one`, `FilteredPhiNModule.isAcyclic_swapPadicModule`, `FilteredPhiNModule.isWeaklyAdmissible_swapPadicModule_dual`, `FilteredPhiNModule.shiftedRankOnePadicModule`, `FilteredPhiNModule.isAcyclic_shiftedRankOnePadicModule`, `FilteredPhiNModule.not_isWeaklyAdmissible_shiftedRankOnePadicModule`, `FilteredPhiNModule.not_isAcyclic_shiftedRankOnePadicModule_dual`, `FilteredPhiNModule.not_isAcyclic_scalarPPadicModule`, `FilteredPhiNModule.not_isAcyclic_steinbergPadicModule`, `FilteredPhiNModule.steinbergPadicModule_dual_monodromy_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Slope additivity in strict exact sequences, positivity of acyclic degrees, and codimension-one filtration shrinkage to weak admissibility. (66 declarations; Colmez & Fontaine 2000; Berger 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*


### Banach–Colmez Categories, Curvature Filtrations, and Categorified Height

`PaperLib.NumberTheory.PadicHodge.BanachColmez` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/BanachColmez.lean) · 82 public theorems · 12 definitions · 1,287 lines

Reusable categorical infrastructure for Banach–Colmez abelian categories equipped with an additive dimension–height pair `(dim, ht)`, curvature sign structures and canonical two-step filtrations, and categorified height functors `(h, ext1)` with five-lemma height deduction.

**Main declarations**

- **Dimension–height**: `PadicHodge.IsBanachColmezDimHt`, `PadicHodge.dim_congr`, `PadicHodge.ht_congr`, `PadicHodge.dim_shortExact`, `PadicHodge.ht_shortExact`, `PadicHodge.dim_biprod`, `PadicHodge.ht_biprod`, `PadicHodge.dim_kernel_add_dim_image`, `PadicHodge.ht_kernel_add_ht_image`, `PadicHodge.dim_cokernel_add_dim_image`, `PadicHodge.ht_cokernel_add_ht_image`, `PadicHodge.ht_nonneg_of_dim_eq_zero`, `PadicHodge.isZero_of_dim_eq_zero_of_ht_eq_zero`, `PadicHodge.bcRank`, `PadicHodge.bcDeg`, `PadicHodge.isRudakovSemistable_bcRank_bcDeg_iff`.
- **Curvature & filtration**: `PadicHodge.HasCurvatureStructure`, `PadicHodge.HasPosCurvature`, `PadicHodge.IsZeroCurvature`, `PadicHodge.HasNegCurvature`, `PadicHodge.HasNonposCurvature`, `PadicHodge.HasNonnegCurvature`, `PadicHodge.isZeroCurvature_iff_nonpos_and_nonneg`, `PadicHodge.isZeroCurvature_of_nonpos_of_ht_zero`, `PadicHodge.isZeroCurvature_of_nonneg_of_ht_zero`, `PadicHodge.exists_canonicalFiltration`, `PadicHodge.canonicalFiltration_unique`, `PadicHodge.hasNonposCurvature_quot_pos`, `PadicHodge.hom_factors_through_nonposQuot`, `PadicHodge.hasNonposCurvature_iff_shortExact_dim_zero_zeroCurvature`, `PadicHodge.ht_nonneg_of_nonposCurvature`, `PadicHodge.hasNonposCurvature_iff_of_shortExact_zeroCurvature`, `PadicHodge.hasNonnegCurvature_iff_of_shortExact_zeroCurvature`, `PadicHodge.isZeroCurvature_iff_of_shortExact_zeroCurvature`.
- **Categorified height**: `PadicHodge.IsCategorifiedHeightFunctor`, `PadicHodge.isZero_h_of_zeroCurvature`, `PadicHodge.ext1_isZero_of_nonposCurvature`, `PadicHodge.shortExact_h_of_nonposCurvature`, `PadicHodge.finrank_h_of_nonposCurvature`, `PadicHodge.finrank_h_eq_ht_add_finrank_ext1`, `PadicHodge.exact_h_of_exact_nonpos`, `PadicHodge.ht_eq_of_fiveLemma_h`.
- **Witnesses**: `PadicHodge.ratDualCategorifiedHeight_witness`, `PadicHodge.exists_nonneg_ht_zero_not_zeroCurvature`.

**Literature-linked results**

- *theorem, close match* — Additivity of dimension and height on short exact sequences, uniqueness of canonical curvature filtrations, and five-lemma height deduction. (82 declarations; Colmez 2002; Colmez & Fontaine 2000)

**Sources**: [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Colmez 2002](https://doi.org/10.1017/s1474748002000099), *Espaces de Banach de dimension finie*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*


### Canonical Frobenius Forms and Classification for Rank-Two Product-Ring Modules

`PaperLib.NumberTheory.PadicHodge.CanonicalForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/CanonicalForms.lean) · 62 public theorems · 17 definitions · 925 lines

Suffix norm concentration (`scalar_phiNorm_normalization`), $2 \times 2$ lower-triangularization and Jordan normal form (`exists_conj_lowerTriMat2`, `exists_conj_jordan2`), intermediate Frobenius shapes (`exists_shape_of_phi`), standard Frobenius canonical forms (`exists_standard_frob_form`, `exists_standard_frob_form_basisIdemp`), and the F-semisimple / F-scalar / non-F-semisimple classification with errata counterexamples and sharpness witnesses.

**Main declarations**

- Scalar normalization: `firstCoordScalarVec`, `suffixNormMat`, `firstCoordMat`, `mul_mapMatrixFrobShift_suffixNormMat`, `suffixNormMatUnit`, `matrixPhiNorm_firstCoordMat`, `scalar_phiNorm_normalization`.
- Shapes: `exists_conj_lowerTriMat2`, `exists_conj_jordan2`, `coordSwapMat`, `shape_of_phi`, `IsIntermediateFrobShape`, `exists_shape_of_phi`, `exists_shape_of_phi_isAlgClosed`.
- Canonical forms: `traceNormVec`, `unipotent_trace_normalization_eq`, `IsStandardFrobWith`, `exists_standard_frob_form_basisIdemp`, `exists_standard_frob_form`, `exists_standard_frob_form_isAlgClosed`.
- Classification: `IsFSemisimple`, `IsFScalar`, `IsNonFSemisimple`, `IsStandardFrobMatrix`, `classification_trichotomy`, invariance, biconditionals, errata counterexamples, witnesses.

**Literature-linked results**

- *theorem, close match* — Semilinear conjugation of invertible 2x2 matrices over E^f into standard diagonal or unipotent-triangular Frobenius canonical forms and trichotomy classification. (62 declarations; Colmez & Fontaine 2000; Berger 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*


### Primitive Gauss Sums, Pro-$p$ Hecke Euler Stripping, and Crystalline Multipliers

`PaperLib.NumberTheory.PadicHodge.KatoReciprocity.GaussTwistedEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/KatoReciprocity/GaussTwistedEuler.lean) · 51 public theorems · 18 definitions · 1,323 lines

Gauss-sum Fourier inversion on $(\mathbb{Z}/M\mathbb{Z})^\times$, Satake Hecke recurrences across pro-$p$ cyclotomic towers $M = N p^n$ ($n \ge 1$), and Kato's two-regime $p$-stabilized twisted $L$-series trace and crystalline Frobenius multiplier identities across critical twists $1 \le r \le k - 1$ ($k \ge 2$):

1. **Primitive Gauss sums and Fourier factorization**: `rootAddChar`, `tau`, `twistedExpSum`, coprime factorization, primitive non-coprime vanishing, Gauss-sum duality `tau_mul_tau_inv`, nonvanishing `tau_ne_zero`, and Euclidean norm `norm_tau_eq_sqrt`.
2. **Satake Hecke polynomials and pro-$p$ $U_p^n$ recurrences**: `SatakeRootPair`, `heckePoly`, `satakeSymPower`, `IsHeckeEigenSequence`, `pStabilizedCoeff`, $U_p^n$-eigenform scaling $a_{p^n m}(f_\alpha) = \alpha_p^n a_m(f_\alpha)$, and the general $U_p^n$ recurrence.
3. **Kato's two-regime twisted trace and crystalline multipliers**: Dirichlet convolution Euler stripping, ramified $p^n$-conductor tower trace (`ramified_tower_coeff_trace`, `ramified_tower_LSeries_trace`), unramified Euler factor (`unramifiedEulerFactor_eq_hecke_zpow`), Perrin-Riou / Kato crystalline multiplier (`crystallineMultiplier_mul_unramifiedEulerFactor`), the Cayley-Hamilton crystalline resolvent, and smoothed parity-projected synthesis.
4. **Concrete producers and sharpness counterexamples**: canonical Hecke eigen-sequences, closed ground `SatakeRootPair` producers at $p = 5$ ($k = 2, 4$), cuspidal Weil-number producers with convergent critical `LSeries`, imprimitive mod-$25$ Fourier non-vanishing, and exceptional-zero crystalline non-invertibility at $\alpha_p = p^r$.

**Public declarations** (extracted from source; the module docstring lists none)

`rootAddChar`, `rootAddChar_apply`, `isPrimitive_rootAddChar`, `tau`, `tau_def`, `tau_eq_gaussSum`, `twistedExpSum`, `twistedExpSum_eq_gaussSum_mulShift`, `twistedExpSum_eq_sum_units_pow`, `twistedExpSum_one`, `twistedExpSum_of_coprime`, `twistedExpSum_eq_zero_of_not_coprime`, `twistedExpSum_eq_inv_mul_tau`, `tau_mul_tau_inv`, `tau_ne_zero`, `norm_tau_eq_sqrt`, `SatakeRootPair`, `heckePoly`, `heckePoly_zero`, `heckePoly_eq_mul_linear`, `satakeSymPower`, `satakeSymPower_zero`, `satakeSymPower_one`, `satakeSymPower_succ_left`, `sub_mul_satakeSymPower`, `satakeSymPower_recurrence`, `IsHeckeEigenSequence`, `pStabilizedCoeff`, `pStabilizedCoeff_zero`, `pStabilizedCoeff_of_not_dvd`, `pStabilizedCoeff_one`, `pStabilizedCoeff_mul_prime`, `pStabilizedCoeff_pow_mul`, `hecke_up_iter_formula`, `hecke_up_iter_of_not_dvd`, `pDepletedSeq`, `pDepletedSeq_zero`, `heckeEulerSeq`, `convolution_heckeEulerSeq_eq_pDepleted`, `LSeries_heckeEulerSeq` …

**Literature-linked results**

- *theorem, close match* — Gauss-sum Fourier inversion on (Z/MZ)^x, Satake recurrence across M = N p^n, and two-regime p-stabilized twisted L-value multiplier identities. (51 declarations; Mazur, Tate & Teitelbaum 1986; Scholl 1998; Kato 1993)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Mazur, Tate & Teitelbaum 1986](https://doi.org/10.1007/bf01388731), *On p-adic analogues of the conjectures of Birch and Swinnerton-Dyer*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*; [Kato 1993](https://doi.org/10.1007/bfb0084729), *Lectures on the approach to Iwasawa theory for Hasse-Weil L-functions via BdR. Part I*


### Pro-$p$ Tower Moduli, Kato Smoothing Multipliers, and Betti Parity Projectors

`PaperLib.NumberTheory.PadicHodge.KatoReciprocity.KubotaTwistedFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/KatoReciprocity/KubotaTwistedFactor.lean) · 44 public theorems · 22 definitions · 900 lines

Algebraic foundations for cyclotomic pro-$p$ tower levels $M = N p^n$ ($N \ge 1$, prime $p \nmid N$, $n \ge 1$), Kato's auxiliary $(c, d)$-smoothing twist factors, Stickelberger distribution cocycles, and Betti complex-conjugation parity projectors across critical twists $1 \le r \le k - 1$ ($k \ge 2$):

1. **Pro-$p$ cyclotomic tower moduli**: `TowerModulus`, composite modulus $M = N p^n$, tower step $n \mapsto n + 1$, coprimality $\gcd(N, p^n) = 1$, and divisibility invariants.
2. **Auxiliary $(c, d)$-smoothing twist multipliers**: `smoothingFactor`, `katoSmoothingMultiplier`, `smoothing_exponent_sum`, critical reflection symmetry $r \mapsto k - r$, factored Euler expansion, Stickelberger distribution cocycle, strict interior nonvanishing ($2 \le r \le k
- 2$), and exact endpoint nonvanishing criteria at $r \in \{1, k - 1\}$.
3. **Critical parity signs and Betti parity projectors**: `criticalParitySign`, involutive square law, even/odd character evaluations, `parityProjector`, idempotence, orthogonality, completeness, fixed-eigenspace characterization, and `criticalParityProjector`.
4. **Concrete producers and sharpness counterexamples**: closed ground `TowerModulus` producers at $n = 1, 2$ ($M = 15, 75$), primitive quadratic, quartic, and wild mod-$25$ Dirichlet characters, Betti conjugation on $\mathbb{C}$, critical-endpoint smoothing degeneracy, and mismatched-parity period annihilation.

**Public declarations** (extracted from source; the module docstring lists none)

`TowerModulus`, `TowerModulus.modulus`, `TowerModulus.modulus_def`, `TowerModulus.step`, `TowerModulus.step_modulus`, `TowerModulus.shift`, `TowerModulus.shift_modulus`, `TowerModulus.modulus_dvd_shift_modulus`, `TowerModulus.modulus_pos`, `TowerModulus.modulus_ne_zero`, `TowerModulus.coprime_tame_prime_pow`, `TowerModulus.dvd_modulus_factors`, `TowerModulus.prime_dvd_modulus`, `TowerModulus.totient_modulus`, `galoisTwistedTrace`, `galoisTwistedTrace_def`, `fourier_galois_orthogonality_sum`, `fourier_galois_inversion`, `towerNormMap`, `galoisTwistedTrace_changeLevel`, `galoisTwistedTrace_inflate_eq_zero_of_not_factorsThrough`, `smoothingFactor`, `smoothingFactor_def`, `katoSmoothingMultiplier`, `katoSmoothingMultiplier_def`, `smoothing_exponent_sum`, `katoSmoothingMultiplier_reflect_swap`, `katoSmoothingMultiplier_factored`, `smoothingFactor_mul_cocycle`, `katoSmoothingMultiplier_changeLevel`, `norm_char_eq_one_of_coprime`, `smoothingFactor_ne_zero_of_three_le`, `smoothingFactor_two_ne_zero_iff`, `katoSmoothingMultiplier_ne_zero_of_interior`, `criticalParitySign`, `criticalParitySign_def`, `criticalParitySign_sq_eq_one`, `criticalParitySign_eq_one_or_neg_one`, `criticalParitySign_even_and_odd`, `criticalParitySign_succ` …

**Literature-linked results**

- *theorem, close match* — Norm-compatibility of Stickelberger tower distributions, smoothing integrality, and parity-projector decomposition across critical twists. (44 declarations; Scholl 1998; Mazur, Tate & Teitelbaum 1986; Kato 1993)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*; [Mazur, Tate & Teitelbaum 1986](https://doi.org/10.1007/bf01388731), *On p-adic analogues of the conjectures of Birch and Swinnerton-Dyer*; [Kato 1993](https://doi.org/10.1007/bfb0084729), *Lectures on the approach to Iwasawa theory for Hasse-Weil L-functions via BdR. Part I*


### Smoothed Siegel Units, Logarithmic Differentials, and Kato-Kings Eisenstein Moments

`PaperLib.NumberTheory.PadicHodge.KatoReciprocity.SiegelLogDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/KatoReciprocity/SiegelLogDifferential.lean) · 44 public theorems · 27 definitions · 1,220 lines

Flags: 2 formalization caveats

This module builds on `PaperLib.NumberTheory.PadicHodge.KatoReciprocity.SiegelLogResidue` to develop formal $q$-series logarithmic differentials, $(c, d)$-smoothed Siegel units, Kato's Siegel-Eisenstein logarithmic derivative identity, Hecke $U_p$-trace compatibility, diamond equivariance, higher-weight Eisenstein $q$-expansions, and Kato-Kings symmetric polynomial moments over arbitrary pro-levels $M_n = N p^n$ ($N \ge 1$, prime $p$, tower depth $n \ge 1$) and weights $k \ge 2$ ($1 \le r \le k - 1$).

**Public declarations** (extracted from source; the module docstring lists none)

`qDeriv`, `coeff_qDeriv`, `qDeriv_zero`, `qDeriv_one`, `qDeriv_C`, `qDeriv_add`, `qDeriv_mul`, `coeff_iterate_qDeriv`, `iterate_qDeriv_map`, `qLogDerivUnit`, `qLogDerivUnit_one`, `constantCoeff_qLogDerivUnit`, `qLogDerivUnit_mul`, `qLogDerivUnit_inv`, `qLogDerivUnit_zpow`, `qLogDerivUnit_prod`, `qLogDifferential`, `qLogDifferential_zero_one`, `constantCoeff_qLogDifferential`, `coeff_succ_qLogDifferential`, `qLogDifferential_mul`, `qLogDifferential_zpow`, `eulerFactorSeries`, `eulerFactorSeries_zero_left`, `eulerFactorInvSeries`, `eulerFactorSeries_mul_inv`, `eulerFactorUnit`, `coeff_qLogDerivUnit_eulerFactorUnit`, `siegelBilateralFactor`, `siegelPartialUnit`, `siegelPartialUnit_zero`, `siegelInfiniteSeries`, `constantCoeff_siegelInfiniteSeries`, `siegelUnitProduct`, `bilateralTrace`, `coeff_qLogDerivUnit_siegelUnitProduct`, `smoothedTraceTwo`, `smoothedSiegelUnitSeries`, `smoothedEisensteinTwo`, `constantCoeff_smoothedEisensteinTwo` …

**Literature-linked results**

- *theorem, close match* — Kato's Siegel-Eisenstein logarithmic derivative identity, U_p trace norm-compatibility, diamond equivariance, and symmetric polynomial Eisenstein moments. (44 declarations; Scholl 1998; Kato 1993)

**Sources**: [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*; [Kato 1993](https://doi.org/10.1007/bfb0084729), *Lectures on the approach to Iwasawa theory for Hasse-Weil L-functions via BdR. Part I*


### Periodic Bernoulli Tower Distributions and Auxiliary $(c, d)$-Smoothing Integrality

`PaperLib.NumberTheory.PadicHodge.KatoReciprocity.SiegelLogResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/KatoReciprocity/SiegelLogResidue.lean) · 35 public theorems · 12 definitions · 581 lines

This module establishes the cyclotomic residue, Bernoulli distribution, and auxiliary $(c, d)$-smoothing arithmetic underlying Kato's explicit reciprocity tower over arbitrary pro-levels $M_n = N p^n$ ($N \ge 1$, prime $p$, tower depth $n \ge 1$) and weights $k \ge 2$:

1. **Periodic Bernoulli polynomials and tower distributions**: periodic Bernoulli functions $B_k(\langle x \rangle)$ on $\mathbb{Q}$, explicit degree-$1$ and degree-$2$ formulas, Raabe's multiplication identity, and trace compatibility across $N p^{n+1} \to N p^n$ for all $n \ge 1$.
2. **Auxiliary $(c, d)$-smoothing integrality and pole cancellation**: exact divisibility $24 \mid (c^2 - 1)$ and $12 \mid (c^2 - 1)$ when $\gcd(c, 6) = 1$, tower-lifting of `SmoothingPair`, vanishing of constant-term and homogeneous poles under Kato's degree-zero divisor and $(c^2 - c^{2 - k} \sigma_c)$, and wild Galois layer congruences modulo $N p^{n+1}$.
3. **Concrete `0`-axiom producers and sharpness counterexamples**: explicit smoothing pairs across composite tame levels and higher $p$-power depths ($n = 1, 2$), together with sharpness counterexamples at $c = 2$, $c = 3$, unsmoothed poles, and collapsed depth $n = 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`towerModulus`, `towerModulus_zero`, `towerModulus_succ`, `towerModulus_pos`, `two_le_towerModulus`, `periodicBernoulliPoly`, `periodicBernoulliPoly_zero`, `periodicBernoulliPoly_one`, `periodicBernoulliPoly_two`, `periodicBernoulliPoly_intCast`, `periodicBernoulliPoly_add_intCast`, `periodicBernoulliPoly_add_one`, `bernoulli_poly_distribution`, `periodicBernoulliPoly_distribution`, `towerBernoulliDist`, `towerBernoulliDist_add_modulus`, `towerBernoulliDist_step`, `twentyFour_dvd_sq_sub_one`, `twelve_dvd_sq_sub_one`, `smoothingShiftInt_cast_rat`, `SmoothingPair`, `SmoothingPair.coprime_six_c`, `SmoothingPair.coprime_six_d`, `isCoprime_six_towerModulus_succ`, `SmoothingPair.liftSucc`, `SmoothingPair.liftSucc_c`, `SmoothingPair.liftSucc_d`, `SmoothingPair.valuationShift`, `SmoothingPair.valuationShift_liftSucc`, `SmoothingPair.twelve_mul_valuationShift`, `SmoothingPair.valuationShift_pos`, `katoDivisorEval`, `katoWeightSmoothing`, `katoDivisorEval_const`, `katoWeightSmoothing_homogeneous_pole`, `katoDivisorEval_bernoulli_add_pole`, `wildTowerUnit`, `wildTowerUnit_coprime`, `wildTowerUnit_mul_modEq`, `smoothingPairFiveOne` …

**Literature-linked results**

- *theorem, close match* — Kubert-Bernoulli distribution relation across N p^n -> N p^{n+1} and p-adic integrality of (c, d)-smoothed Bernoulli tower cocycles. (35 declarations; Scholl 1998; Kato 1993)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Scholl 1998](https://doi.org/10.1017/cbo9780511662010.011), *An introduction to Kato's Euler systems*; [Kato 1993](https://doi.org/10.1007/bfb0084729), *Lectures on the approach to Iwasawa theory for Hasse-Weil L-functions via BdR. Part I*


### Pro-$p$ Modular Diamond Towers and Filtered Crystalline Frobenius Modules

`PaperLib.NumberTheory.PadicHodge.KatoReciprocity.SyntomicLogKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/KatoReciprocity/SyntomicLogKernel.lean) · 52 public theorems · 25 definitions · 840 lines

Under standard Lean axioms, this module develops the foundational arithmetic and linear-algebraic infrastructure for Tsuji–Kato syntomic comparison on pro-$p$ modular towers $X_1(N p^n)$ ($n \ge 1$) over an arbitrary characteristic-zero field $E$:

1. **Pro-$p$ diamond unit groups and wild fiber Galois trace**: reduction homomorphisms on $(\mathbb{Z}/N p^n \mathbb{Z})^\times$, explicit $p$-fold wild lifts for $n \ge 1$, exact fiber cardinality $p$ (`card_diamondStepFiber_eq`), sharpness at $n = 0$ (`tame_base_fiber_card_ne_p`), and $(\mathbb{Z}/N p^n \mathbb{Z})^\times$-equivariant tower trace (`traceTower_diamondTower`, `traceTower_pullbackTower`).
2. **Filtered crystalline Frobenius modules and Euler operators**: `FilteredFrobeniusModule`, stationarity of $\mathrm{Fil}^r D = \mathrm{Fil}^1 D$ across $1 \le r \le k - 1$, crystalline Euler operators $1 - p^{-r}\varphi$ (`synConeOp`) and $1 - p^{r-1}\varphi^{-1}$ (`crisEulerOp`), Poincaré-duality adjointness (`deRham_pairing_crisEulerOp_eq_synConeOp_dual`), explicit quadratic Eichler–Shimura resolvent (`isSyntomicInvertible_of_quad_hecke`), morphisms `FilteredFrobeniusHom`, concrete ordinary ($p = 5, k = 2$) and supersingular ($p = 3, k = 4, a_3 = 0$) realizations, and the exceptional-eigenvalue $\alpha_p = p^r$ sharpness obstruction.

**Public declarations** (extracted from source; the module docstring lists none)

`DiamondUnits`, `diamondCastHom`, `diamondStepHom`, `diamondStepLift`, `diamondStepFiber`, `card_diamondStepFiber_eq`, `tame_base_fiber_card_ne_p`, `TowerSpace`, `diamondTower`, `pullbackTower`, `traceTower`, `traceTower_diamondTower`, `traceTower_pullbackTower`, `FilteredFrobeniusModule`, `hodgeProj_idem`, `fil_critical_eq_fil_one`, `fil_one_eq_range_hodgeProj`, `synConeOp`, `crisEulerOp`, `deRham_pairing_crisEulerOp_eq_synConeOp_dual`, `IsSyntomicInvertible`, `synResolvent`, `synConeOp_frob_symm_pow`, `not_isSyntomicInvertible_of_frob_eigenvector`, `isSyntomicInvertible_of_quad_hecke`, `FilteredFrobeniusHom`, `FilteredFrobeniusHom.id`, `scalarFilteredHom`, `twoStepFil`, `eigenformFilteredModule`, `holomorphicRank1Module`, `ordinaryWeight2Mod5`, `ordinaryMod5ConeMatrix`, `ordinaryWeight2Mod5_matrix_and_invertible`, `supersingularWeight4Mod3`, `isSyntomicInvertible_supersingularWeight4Mod3`, `ordinaryMod5HeckeEnd`, `supersingularMod3TwistEnd`, `isSyntomicInvertible_ordinaryWeight2Mod5_one`, `isSyntomicInvertible_supersingularWeight4Mod3_two` …

**Literature-linked results**

- *theorem, close match* — Wild fiber Galois trace identities, syntomic cone invertibility away from Frobenius eigenvalue p^r, and resolvent formulas on filtered Frobenius modules. (52 declarations; Tsuji 1999; Kato 1993; Besser 2000)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Rubin 2000](https://doi.org/10.1515/9781400865208), *Euler Systems*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*; [Kato 1993](https://doi.org/10.1007/bfb0084729), *Lectures on the approach to Iwasawa theory for Hasse-Weil L-functions via BdR. Part I*; [Besser 2000](https://doi.org/10.1007/bf02834843), *Syntomic regulators and p-adic integration I: Rigid syntomic regulators*


### Matrix Frobenius Shifts, Semilinear Conjugation, and Twisted Matrix Norms

`PaperLib.NumberTheory.PadicHodge.MatrixFrobNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/MatrixFrobNorm.lean) · 110 public theorems · 17 definitions · 573 lines

$2 \times 2$ matrix constructors and unit API (`diagMat2`, `lowerTriMat2`, `upperTriMat2`, `antiDiagMat2`), pointwise coordinate evaluation, the entrywise cyclic Frobenius shift `mapMatrixFrobShift`, $\varphi$-semilinear conjugation `semilinearConj`, and the twisted matrix Frobenius norm $\mathrm{Nm}_\varphi(P) = P \varphi(P) \cdots \varphi^{f-1}(P)$ over product rings $E^f$ (`Fin f → E`).

**Main declarations**

- $2 \times 2$ constructors & units: `diagMat2`, `lowerTriMat2`, `upperTriMat2`, `antiDiagMat2`, `diagMat2Unit`, `lowerTriMat2Unit`, `unipLowerTriMat2Unit`, `det_*`, `isUnit_*_iff`.
- Evaluation & shift: `constMat`, `constMatRingHom`, `evalCoordMatrix`, `evalCoordMatrixRingHom`, `isUnit_matrix_iff_forall_evalCoordMatrix`, `isUnit_matrix_iff_forall_det_ne_zero`, `mapMatrixFrobShift`, `mapMatrixFrobShiftRingEquiv`, `det_evalCoordMatrix`, `det_mapMatrixFrobShift`, `mapMatrixFrobShift_inv`.
- Semilinear conjugation & matrix norm: `semilinearConj`, `semilinearConjUnit`, `semilinearConj_inv_of_mul_mapMatrixFrobShift`, `matrixPhiNormAux`, `matrixPhiNorm`, `mul_mapMatrixFrobShift_matrixPhiNorm`, `matrixPhiNorm_semilinearConj`, `matrixPhiNorm_diagMat2`, `matrixPhiNorm_lowerTriMat2_const`, `matrixPhiNorm_lowerTriMat2_const_one`, `phiTrace_basisIdemp`, `matrixPhiNorm_lowerTriMat2_basisIdemp`.

**Literature-linked results**

- *theorem, close match* — Multiplicativity, unit preservation, determinant norm compatibility, and cyclic shift commutation for twisted Frobenius matrix norms over E^f. (110 declarations; Colmez & Fontaine 2000; Berger 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*


### Rank-Two Monodromy Operators and Simultaneous $(\varphi, N)$ Normal Forms

`PaperLib.NumberTheory.PadicHodge.Monodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/Monodromy.lean) · 78 public theorems · 5 definitions · 914 lines

Characteristic-free $2 \times 2$ nilpotency over fields and product rings $E^f$ (`Fin f → E`), strictly triangular $2 \times 2$ constructors (`lowerLeftMat2`, `upperRightMat2`), linear basis conjugation `linearConjUnit`, the $(\varphi, N)$ commutation relation `IsMonodromyRelation` ($N \varphi = q \varphi N$), the classification of monodromy operators on standard Frobenius forms, and the simultaneous $(\varphi, N)$ normal form for rank-two modules with nontrivial monodromy.

**Main declarations**

- $2 \times 2$ nilpotency: `mul_self_eq_trace_smul_sub_det`, `det_eq_zero_of_isNilpotent_fin_two`, `trace_eq_zero_of_isNilpotent_fin_two`, `isNilpotent_iff_mul_self_eq_zero_fin_two_field`, `mul_self_eq_zero_of_isNilpotent_fin_two`, `isNilpotent_iff_mul_self_eq_zero_fin_two`.
- Constructors, linear conjugation & monodromy relation: `lowerLeftMat2`, `upperRightMat2`, `linearConjUnit`, `isNilpotent_linearConjUnit_iff`, `IsMonodromyRelation`, `isMonodromyRelation_iff_entries`, `isMonodromyRelation_semilinearConj_iff`, `isMonodromyRelation_semilinearConjUnit_iff`.
- Classification in standard form: `diag_eq_zero_of_isMonodromyRelation_diagMat2`, `existsUnique_apply_10_of_isMonodromyRelation_diagMat2`, `existsUnique_apply_01_of_isMonodromyRelation_diagMat2`, `isMonodromyRelation_diagMat2_iff_eq_zero`, `isMonodromyRelation_diagMat2_iff_exists_lowerLeftMat2`, `isMonodromyRelation_diagMat2_iff_exists_upperRightMat2`, `isMonodromyRelation_diagMat2_and_isNilpotent_iff`, `eq_zero_of_isMonodromyRelation_lowerTriMat2_const`, `eq_zero_of_isMonodromyRelation_isNonFSemisimple_isAlgClosed`.
- Simultaneous normal form & witnesses: `exists_monodromy_normal_form_diagMat2`, `exists_monodromy_normal_form_of_isStandardFrobMatrix`, `exists_monodromy_normal_form`, `exists_monodromy_normal_form_isAlgClosed`, `witness_monodromy_nonconst_geomVec_rat`, `witness_isNilpotent_char_two_zmod2`, `witness_sharpness_isNilpotent_pow_eq_neg_one_rat`, `witness_sharpness_part1b_pow_eq_neg_one_rat`, `witness_sharpness_pow_ne_one_rat`.

**Literature-linked results**

- *theorem, close match* — Characteristic-free 2x2 nilpotency classification and simultaneous (phi, N) normal forms across F-semisimple, F-scalar, and non-F-semisimple Frobenius classes. (78 declarations; Colmez & Fontaine 2000; Berger 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*


### Tilting Perfection Sequences, Polynomial $B_{\mathrm{st}}$, and Filtration Windows

`PaperLib.NumberTheory.PadicHodge.PeriodAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/PeriodAlgebra.lean) · 104 public theorems · 18 definitions · 998 lines

Flags: 1 formalization caveat

Under standard Lean axioms, algebraic and combinatorial infrastructure for $p$-adic Hodge theory: (1) $p$-power tilting perfection sequences, Frobenius shift, valuation readout, and integrality; (2) polynomial $B_{\mathrm{st}} = B[X]$ with Frobenius `polyFrob` ($X \mapsto p X$), monodromy `polyMonodromy` ($-d/dX$), commutation $N \circ \varphi = p \cdot (\varphi \circ N)$, kernel/fixed-point theorems under $\mathbb{N}$-torsion-freeness, evaluation embeddings `bstEmbedding`, and principal $t$-adic filtrations `principalPowerFiltration` with Galois scaling invariance; (3) filtration-window equivalence and Hodge–Tate weight sign convention extending `PaperLib.NumberTheory.ModularityLifting.HodgeFiltration`; and (4) ordered weight level sets, layer-cake identities, antitone telescoping in $\mathbb{N}$, and Abel summation by parts.

**Public declarations** (extracted from source; the module docstring lists none)

`IsTiltingSequence`, `isTiltingSequence_def`, `isTiltingSequence_iff`, `IsTiltingSequence.pow_add`, `isTiltingSequence_one`, `tiltingFrob`, `tiltingFrob_def`, `tiltingFrob_apply`, `IsTiltingSequence.tiltingFrob_succ`, `IsTiltingSequence.tiltingFrob`, `IsTiltingSequence.mul`, `tiltingValuation`, `tiltingValuation_def`, `tiltingValuation_apply`, `IsIntegralTiltingSequence`, `isIntegralTiltingSequence_def`, `isIntegralTiltingSequence_iff`, `exists_isTiltingSequence_rat`, `exists_not_isTiltingSequence_rat`, `exists_isIntegralTiltingSequence_int`, `exists_not_isIntegralTiltingSequence_int`, `polyFrob`, `polyFrob_def`, `polyFrob_C`, `polyFrob_X`, `polyFrob_X_pow`, `polyFrob_coeff`, `polyMonodromy`, `polyMonodromy_def`, `polyMonodromy_C`, `polyMonodromy_X`, `polyMonodromy_X_pow`, `polyMonodromy_mul`, `polyMonodromy_coeff`, `polyMonodromy_polyFrob`, `polyMonodromy_eq_zero_iff`, `bst_fixed_iff`, `polyMonodromy_zmod_two_counterexample`, `bstEmbedding`, `bstEmbedding_def` …

**Literature-linked results**

- *theorem, close match* — Tilting p-power laws, commutation N o phi = p (phi o N) and monodromy kernel characterization on B[X], and graded dimension formulas for Z-filtrations. (104 declarations; Colmez & Fontaine 2000; Berger 2008; Bloch & Kato 2007)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Cyclic Frobenius Shift, Idempotents, and Norm Equations on Product Rings

`PaperLib.NumberTheory.PadicHodge.ProductRingFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/ProductRingFrobenius.lean) · 158 public theorems · 23 definitions · 1,005 lines

For a ring or field $E$ and $f \in \mathbb{N}$, the product ring $E^f$ (`Fin f → E`) carries the left cyclic shift $\varphi(x_0, x_1, \dots, x_{f-1}) = (x_1, \dots, x_{f-1}, x_0)$, modeling $\tau \otimes 1_E$ on $L_0 \otimes_{\mathbb{Q}_p} E \cong E^f$ for an unramified extension $L_0 / \mathbb{Q}_p$ of degree $f$.

**Main declarations**

- Cyclic shift & constant vectors: `cyclicNext`, `cyclicPrev`, `cyclicPerm`, `frobShift`, `frobShiftRingEquiv`, `constVec`, `constVecRingHom`, `frobShift_eq_self_iff`, `frobShift_eq_self_iff_exists_constVec`.
- Idempotents, supports & right permutation action: `basisIdemp`, `subsetIdemp`, `suppFinset`, `permActVec`, `permActRingEquiv`, `permActFinset`.
- Block repetition: `repeatIndex`, `repeatVec`, `repeatVecRingHom`.
- Norm, trace & geometric twists: `phiNorm`, `phiNormHom`, `phiTrace`, `phiTraceHom`, `geomVec`.
- Twisted norm equation: `partialRatioProd`, `normSolVec`, `exists_twisted_frobShift_solution_iff`, `mul_eq_mul_frobShift_iff_exists_normSolVec`, `norm_lemma_solvability`, `constVec_mul_eq_constVec_mul_frobShift_iff`.
- Additive & inhomogeneous equations: `exists_sub_frobShift_eq_iff_phiTrace_eq_zero`, `exists_frobShift_sub_eq_iff_phiTrace_eq_zero`, `inhomogeneous_frobShift_geomVec_iff`, `frobShift_mul_eq_zero_or_all_ne_zero`, `one_of_frobShift_mul`.

**Literature-linked results**

- *theorem, close match* — Ring automorphism properties of frobShift, fixed-subring identification with constant vectors, and solvability criteria for x / phi(x) norm equations. (158 declarations; Colmez & Fontaine 2000; Berger 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*


### Quasi-Banach–Colmez (`qBC`) Envelopes in Ambient Abelian Categories

`PaperLib.NumberTheory.PadicHodge.QuasiBanachColmez` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/QuasiBanachColmez.lean) · 51 public theorems · 11 definitions · 1,431 lines

Reusable categorical theory of quasi-Banach–Colmez (`qBC`) envelopes relative to a Banach–Colmez abelian subcategory `BC` and a torsion subcategory `Tors` inside an ambient abelian category `𝒱`.

**Main declarations**

- **Predicates & invariants**: `PadicHodge.IsQBC`, `PadicHodge.isQBC_of_bc`, `PadicHodge.isQBC_of_tors`, `PadicHodge.isQBC_congr`, `PadicHodge.isQBC_biprod`, `PadicHodge.qbcHt`, `PadicHodge.qbcHasNonposCurvature`, `PadicHodge.qbcHasNonnegCurvature`, `PadicHodge.qbcIsZeroCurvature`, `PadicHodge.HasQuasiBanachColmez`.
- **Well-definedness & curvature API**: `PadicHodge.qbcHt_eq_of_shortExact`, `PadicHodge.qbcHt_of_bc`, `PadicHodge.qbcHt_of_tors`, `PadicHodge.qbcHt_congr`, `PadicHodge.qbcHasNonposCurvature_iff_of_shortExact`, `PadicHodge.qbcHasNonposCurvature_congr`, `PadicHodge.qbcHasNonnegCurvature_iff_of_shortExact`, `PadicHodge.qbcHasNonnegCurvature_congr`, `PadicHodge.qbcIsZeroCurvature_iff_of_shortExact`, `PadicHodge.qbcIsZeroCurvature_congr`, `PadicHodge.qbcIsZeroCurvature_iff_nonpos_and_nonneg`, `PadicHodge.qbcHt_eq_zero_of_zeroCurvature`, `PadicHodge.qbcHt_nonneg_of_nonposCurvature`, `PadicHodge.qbcIsZeroCurvature_of_nonpos_of_ht_zero`, `PadicHodge.qbcIsZeroCurvature_of_tors`, `PadicHodge.qbcIsZeroCurvature_of_bc`.
- **Presentations & abelian closure**: `PadicHodge.isQBC_of_presentation`, `PadicHodge.qbcHt_of_presentation`, `PadicHodge.exists_compatible_tors_sub`, `PadicHodge.isQBC_kernel`, `PadicHodge.isQBC_cokernel`, `PadicHodge.isQBC_image`, `PadicHodge.exists_tors_sub_shortExact`, `PadicHodge.qbcHt_shortExact`, `PadicHodge.qbcHt_kernel_add_image`, `PadicHodge.qbcHt_biprod`, `PadicHodge.qbcHasNonposCurvature_of_mono`, `PadicHodge.qbcHasNonnegCurvature_of_epi`, `PadicHodge.qbcHasNonposCurvature_of_shortExact`, `PadicHodge.qbcHasNonnegCurvature_of_shortExact`, `PadicHodge.qbcIsZeroCurvature_of_shortExact`, `PadicHodge.qbcHasNonposCurvature_biprod`, `PadicHodge.qbcIsZeroCurvature_biprod`.
- **Categorified height on `qBC`**: `PadicHodge.shortExact_h_of_qbc_nonposCurvature`, `PadicHodge.qbc_finrank_h_of_nonposCurvature`, `PadicHodge.qbc_isZero_h_of_zeroCurvature`, `PadicHodge.exact_h_of_qbc_exact_nonpos`, `PadicHodge.qbc_ht_eq_of_fiveLemma_h`.
- **Witness**: `PadicHodge.gradedQBC_witness`.

**Literature-linked results**

- *theorem, close match* — Well-definedness of height and curvature signs across torsion-by-BC presentations, closure under biproducts, and vanishing height at zero curvature. (51 declarations; Colmez 2002; Colmez & Nizioł 2016)

**Sources**: [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Colmez 2002](https://doi.org/10.1017/s1474748002000099), *Espaces de Banach de dimension finie*; [Colmez & Nizioł 2016](https://doi.org/10.1007/s00222-016-0683-3), *Syntomic complexes and p-adic nearby cycles*


### Semistable $P$-Complexes, Bloch–Kato Exponentials, Trace Isomorphisms, and Bézout Convolutions

`PaperLib.NumberTheory.PadicHodge.SemistablePComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/SemistablePComplex.lean) · 82 public theorems · 34 definitions · 1,162 lines

Reusable (under standard Lean axioms) infrastructure for the semistable $P$-complex $C_{\mathrm{st}, P}(M)$ of a filtered $(\varphi, N)$-module (Nekovář–Nizioł, Besser–Loeffler–Zerbes), its Bloch–Kato exponential isomorphism for convenient modules, the canonical trace isomorphism for $K_0(1)$ and its polynomial-divisibility compatibility, the convenient de Rham duality pairing, and Besser's polynomial convolution and Bézout decompositions.

**Main declarations**

- `PadicHodge.scalePoly`, `PadicHodge.aeval_scalePoly`, `FilteredPhiNModule.frobEndF`, `FilteredPhiNModule.monodromyEndF`, `FilteredPhiNModule.evalFrob`, `FilteredPhiNModule.monodromyEndF_comp_evalFrob`: scaling & $N P(\varphi) = P(p\varphi) N$.
- `FilteredPhiNModule.stDiff0`, `FilteredPhiNModule.stDiff1`, `FilteredPhiNModule.stDiff1_comp_stDiff0`, `FilteredPhiNModule.H0St`, `FilteredPhiNModule.Z1St`, `FilteredPhiNModule.B1St`, `FilteredPhiNModule.H1St`, `FilteredPhiNModule.H2St`, `FilteredPhiNModule.changePolyDeg1`, `FilteredPhiNModule.changePolyDeg2`, `FilteredPhiNModule.changePolyH1`: semistable $P$-complex and functoriality in $P \mid Q$.
- `FilteredPhiNModule.IsConvenient`, `FilteredPhiNModule.H0St_eq_bot_of_isConvenient`, `FilteredPhiNModule.subsingleton_H2St_of_isConvenient`, `FilteredPhiNModule.bkExpEquiv`: convenience and the Bloch–Kato exponential isomorphism.
- `PadicHodge.evalSigma`, `PadicHodge.HasNoBadRoots`, `FilteredPhiNModule.tateTwistOne`, `FilteredPhiNModule.traceStPEquiv`, `FilteredPhiNModule.traceStPEquiv_changePolyH1`, `FilteredPhiNModule.cupStPairing`, `FilteredPhiNModule.traceStPEquiv_cupStPairing_eq_deRham`: canonical trace isomorphism on $K_0(1)$ and convenient duality pairing.
- `PadicHodge.polyConvLinear`, `PadicHodge.bezoutLinearCofactor`, `PadicHodge.polyConvLinear_bezout`, `PadicHodge.bezout_quadratic_linear`, `PadicHodge.bezout_linear_linear`: Besser polynomial convolution and Bézout identities.
- `FilteredPhiNModule.exists_traceStPEquiv_rat_witness`, `FilteredPhiNModule.exists_not_hasNoBadRoots_rat_witness`, `FilteredPhiNModule.exists_isConvenient_rat_witness`, `FilteredPhiNModule.exists_not_isConvenient_rat_witness`: concrete rational witnesses.

**Literature-linked results**

- *theorem, exact match* — Bloch-Kato exponential isomorphism for convenient modules, trace isomorphism compatibility under polynomial divisibility, and explicit Bézout cofactor identities. (82 declarations; Nekovář & Nizioł 2016; Besser 2000; Bloch & Kato 2007)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Nekovář & Nizioł 2016](https://doi.org/10.2140/ant.2016.10.1695), *Syntomic cohomology and p-adic regulators for varieties over p-adic fields*; [Besser 2000](https://doi.org/10.1007/bf02834843), *Syntomic regulators and p-adic integration I: Rigid syntomic regulators*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*


### Rational Additive Valuations and Ultrametric Quadratic Slope Bounds

`PaperLib.NumberTheory.PadicHodge.ValuedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicHodge/ValuedModule.lean) · 96 public theorems · 7 definitions · 693 lines

Flags: 1 formalization caveat

This module develops totalized rational extractions `AddValuation.ratVal` for additive valuations $v : E \to \mathbb{Q} \cup \{\infty\}$ (`WithTop ℚ`), valuation-theoretic predicates (`IsPadicNormalized`, `IsValIntegral`, `IsValUnit`, `IsValMaximal`), a positive rational rescaling bridge `AddValuation.toRatScaled` from integer-valued valuations `AddValuation E (WithTop ℤ)` (modeling normalization $v_p(p) = 1$ across ramified extensions of $\mathbb{Q}_p$), and ultrametric quadratic-root slope bounds.

**Main declarations**

- `AddValuation.ratVal`: totalized rational extraction $E \to \mathbb{Q}$ sending $x$ to `(v x).untopD 0`, with zero/one/negation/multiplication/inversion/division/power/product API.
- `AddValuation.IsPadicNormalized`, `AddValuation.IsValIntegral`, `AddValuation.IsValUnit`, `AddValuation.IsValMaximal`: predicates for $v(p) = 1$, $v(x) \ge 0$, $v(x) = 0$, and $v(x) > 0$, with closure rules, `comap` transfer, `ratVal` characterizations, and witnesses on $\mathbb{Q}_p$.
- `AddValuation.toRatScaled`, `AddValuation.padicRat`: positive rational rescaling from `WithTop ℤ` to `WithTop ℚ` and the canonical normalized $p$-adic valuation on $\mathbb{Q}_p$.
- `AddValuation.min_le_ratVal_add`, `AddValuation.add_ne_zero_of_ne`, `AddValuation.map_add_eq_min_of_ne`, `AddValuation.ratVal_add_eq_min_of_ne`: ultrametric inequality and strict-triangle equality for additive valuations.
- `AddValuation.min_ratVal_le_zero_of_isValUnit_add`, `AddValuation.min_ratVal_eq_zero_of_isValUnit_add_of_nonneg_mul`, `AddValuation.pos_ratVal_of_isValMaximal_add_pos_mul`, `AddValuation.ratVal_lt_mul_of_isValMaximal_add_pos_mul`: quadratic-root slope bounds constraining the valuations of nonzero $\varepsilon_0, \varepsilon_1$ from $\varepsilon_0 + \varepsilon_1$ and $\varepsilon_0 \varepsilon_1$.

**Literature-linked results**

- *theorem, close match* — Ultrametric strong triangle equalities and quadratic root valuation / slope bounds over valued fields. (96 declarations; Colmez & Fontaine 2000; Berger 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Colmez & Fontaine 2000](https://doi.org/10.1007/s002220000042), *Construction des représentations p-adiques semi-stables*; [Berger 2008](https://doi.org/10.2140/ant.2008.2.91), *Construction de (φ, Γ)-modules: représentations p-adiques et B-paires*


