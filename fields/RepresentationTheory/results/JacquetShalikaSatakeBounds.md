# Jacquet Shalika Satake Bounds

Area `PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds` of DeepMind's PaperLib: 7 modules, 191 public theorems, 47 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IsobaricPositivity` | 18 | Isobaric Concatenation, Character Twists, and Positivity of Self-Dual Rankin--Selberg Series |
| `JacquetShalikaBounds` | 11 | Jacquet--Shalika Satake Bounds and $\mathrm{Re}(s) = 1$ Nonvanishing Synthesis |
| `MirabolicKirillov` | 44 | Mirabolic Subgroups, Hermitian Satake Tuples, and Kirillov Schur Series |
| `RankinSelbergEuler` | 63 | Partial Rankin--Selberg Euler Products and Log-Dirichlet Series |
| `RankinSelbergPoles` | 31 | Rankin--Selberg Convergence, Landau Extension, Partial Dedekind Zeta, and Simple Poles |
| `UnitLineNonvanishing` | 11 | $\mathrm{Re}(s) = 1$ Euler-Product Nonvanishing for Dedekind Zeta, Standard, and Rankin--Selberg |
| `UnitarySatakeBound` | 13 | Mirabolic Kirillov $L^2$-Integrability and the Jacquet--Shalika Satake Bound |

### Isobaric Concatenation, Character Twists, and Positivity of Self-Dual Rankin--Selberg Series

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.IsobaricPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/IsobaricPositivity.lean) · 18 public theorems · 2 definitions · 858 lines

This module isolates the additive and multiplicative functoriality operations on Satake parameter families needed for the global Jacquet--Shalika nonvanishing theorem on $\mathrm{Re}(s) = 1$:

1. **Isobaric sums and character twists**: `isobaricSatake` (via `finSigmaFinEquiv`) and `satakeTwist` ($A(\mathfrak{p})_i \mathrm{N}\mathfrak{p}^{-w}$), together with power-sum additivity `satakePowerSum_isobaric` and preservation of `IsHermitianSatakeTuple`.
2. **Global Dirichlet series identities**: conjugation symmetry `partialRankinDirichlet_star`, twist-shift identities `partialRankinDirichlet_twist_left` and `partialRankinDirichlet_twist_right`, and nonnegativity/positivity `partialRankinDirichlet_self_star_ge_one` ($L^S(\sigma, \Sigma \times \overline{\Sigma}) \ge 1$).
3. **Analytic-continuation factorization and log convergence**: `partialRankinDirichlet_isobaric_of_two_lt_re`, `partialRankinDirichlet_isobaric_of_differentiableOn`, and `summable_globalSelfLogRealTerm_of_idealTerm_summable`.

**Public declarations** (extracted from source; the module docstring lists none)

`isobaricSatake`, `isobaricSatake_finSigmaFinEquiv`, `satakeTwist`, `satakeTwist_zero`, `norm_satakeTwist`, `satakePowerSum_isobaric`, `isHermitianSatakeTuple_isobaric`, `isHermitianSatakeTuple_twist`, `unramifiedRSCoeff_star`, `partialRankinDirichlet_star`, `unramifiedRSCoeff_twist_left`, `idealTerm_unramifiedRankin_twist_left`, `partialRankinDirichlet_twist_left`, `partialRankinDirichlet_twist_right`, `partialRankinDirichlet_self_star_ge_one`, `partialRankinDirichlet_isobaric_of_two_lt_re`, `partialRankinDirichlet_isobaric_of_differentiableOn`, `summable_globalSelfLogRealTerm_of_idealTerm_summable`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Jacquet & Shalika 1976](https://doi.org/10.1007/bf01390166), *A non-vanishing theorem for zeta functions ofGL n*


### Jacquet--Shalika Satake Bounds and $\mathrm{Re}(s) = 1$ Nonvanishing Synthesis

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.JacquetShalikaBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/JacquetShalikaBounds.lean) · 11 public theorems · 0 definitions · 667 lines

This module provides the local-to-global synthesis and non-degenerate witness suite completing the Jacquet--Shalika unitarity Satake-parameter bound $q_v^{-1/2} < |\alpha_i| < q_v^{1/2}$ and $\mathrm{Re}(s) = 1$ Euler-product nonvanishing theory:

1. **Exact $\mathrm{GL}_n$ Kirillov $L^2$-integrability characterization**: `kirillovL2Term_le_localRSCauchyCoeff_mul_pow`, `summable_kirillovL2Term_of_forall_mul_lt`, and the sharp equivalence `kirillovL2Term_summable_iff_lt_sqrt` / `kirillovL2Term_summable_iff_strict_unitarity` for all ranks $n \ge 1$ and $q > 1$.
2. **Local-to-global synthesis**: `satake_bound_of_kirillovL2_and_abscissa`, `inv_rank_le_abscissaOfAbsConv_le_one_of_differentiableOn`, `abscissaOfAbsConv_rank_one_eq_one_of_differentiableOn`, `jacquetShalika_satake_and_nonvanishing_package`, and `jacquetShalika_standardL_full_package_rat`.
3. **Instantiated non-degenerate witnesses**: `exists_nondegenerate_gl3_satake_witness` ($\mathrm{GL}_3$ off-circle Hermitian parameters strictly inside $(3^{-1/2}, 3^{1/2})$ with convergent Kirillov $L^2$-series) and `exists_nondegenerate_global_isobaric_witness` (nonempty finite place set $S$ over $\mathbb{Q}$, rank-$2$ isobaric family $\mathbf{1} \boxplus |\cdot|^{-i}$, abscissa sandwich $1/2 \le \sigma_a \le 1$, and nonvanishing on $\mathrm{Re}(s) = 1$).

**Public declarations** (extracted from source; the module docstring lists none)

`kirillovL2Term_le_localRSCauchyCoeff_mul_pow`, `summable_kirillovL2Term_of_forall_mul_lt`, `kirillovL2Term_summable_iff_lt_sqrt`, `kirillovL2Term_summable_iff_strict_unitarity`, `satake_bound_of_kirillovL2_and_abscissa`, `inv_rank_le_abscissaOfAbsConv_le_one_of_differentiableOn`, `abscissaOfAbsConv_rank_one_eq_one_of_differentiableOn`, `jacquetShalika_satake_and_nonvanishing_package`, `jacquetShalika_standardL_full_package_rat`, `exists_nondegenerate_gl3_satake_witness`, `exists_nondegenerate_global_isobaric_witness`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Jacquet & Shalika 1976](https://doi.org/10.1007/bf01390166), *A non-vanishing theorem for zeta functions ofGL n*


### Mirabolic Subgroups, Hermitian Satake Tuples, and Kirillov Schur Series

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.MirabolicKirillov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/MirabolicKirillov.lean) · 44 public theorems · 18 definitions · 594 lines

Flags: 1 formalization caveat

This module collects the canonical definitions and algebraic foundations for local mirabolic Kirillov theory on $\mathrm{GL}_n(F_v)$ over a non-Archimedean local field $F_v$:

1. **Mirabolic, modular, and representation predicates**: diagonal embeddings `mirabolicDiagUnit`, mirabolic subgroups `glMirabolicSubgroup`, determinant modulus `detModulusChar`, Borel modular character `glBorelModularChar`, one-dimensional representations `oneDimCharRep`, `RepCharHomSpace`, generic unipotent characters `genericUnipotentAddChar`, `GenericWhittakerSpace`, `IsGenericWhittakerRep`, and unitary representations `IsUnitaryRep`.
2. **Hermitian Satake tuples (`IsHermitianSatakeTuple`)**: nonzero Satake tuples $\alpha_0, \dots, \alpha_{n-1} \in \mathbb{C}^\times$ satisfying the contragredient symmetry $\{\overline{\alpha_i}^{-1}\} = \{\alpha_i\}$ as multisets, with central norm identity $\|\prod_i \alpha_i\| = 1$, reciprocal lower bounds, closure under conjugation, inversion, unit-circle twisting, and isobaric concatenation (`IsHermitianSatakeTuple.append`).
3. **Schur evaluations and Kirillov / local Rankin--Selberg series**: `satakeSchurEval`, `partitionYoungDiagrams`, the Cauchy identity `sum_satakeSchurEval_mul_eq_hsymm`, `domYoungDiagrams`, `kirillovLayerCoeff`, `localRSCauchyCoeff`, `kirillovL2Term`, and `localRSFactor`.

**Main declarations**

- `JacquetShalika.mirabolicDiagUnit`, `JacquetShalika.glMirabolicSubgroup`, `JacquetShalika.detModulusChar`, `JacquetShalika.glBorelModularChar`, `JacquetShalika.oneDimCharRep`, `JacquetShalika.RepCharHomSpace`, `JacquetShalika.genericUnipotentAddChar`, `JacquetShalika.GenericWhittakerSpace`, `JacquetShalika.IsGenericWhittakerRep`, `JacquetShalika.IsUnitaryRep`
- `JacquetShalika.IsHermitianSatakeTuple`, `JacquetShalika.IsHermitianSatakeTuple.norm_prod_eq_one`, `JacquetShalika.IsHermitianSatakeTuple.inv_lt_norm_of_forall_lt`, `JacquetShalika.IsHermitianSatakeTuple.star`, `JacquetShalika.IsHermitianSatakeTuple.inv`, `JacquetShalika.IsHermitianSatakeTuple.smul_unitCircle`, `JacquetShalika.IsHermitianSatakeTuple.append`, `JacquetShalika.isHermitianSatakeTuple_of_norm_eq_one`, `JacquetShalika.isHermitianSatakeTuple_gl2_complementary`
- `JacquetShalika.satakeSchurEval`, `JacquetShalika.partitionYoungDiagrams`, `JacquetShalika.sum_satakeSchurEval_mul_eq_hsymm`, `JacquetShalika.domYoungDiagrams`, `JacquetShalika.kirillovLayerCoeff`, `JacquetShalika.localRSCauchyCoeff`, `JacquetShalika.kirillovL2Term`, `JacquetShalika.localRSFactor`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive ${\germ p}$-adic groups. I*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Casselman & Shalika 1980](https://openalex.org/W93116817), *The unramified principal series of p-adic groups. II. The Whittaker function*


### Partial Rankin--Selberg Euler Products and Log-Dirichlet Series

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.RankinSelbergEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/RankinSelbergEuler.lean) · 63 public theorems · 16 definitions · 1,171 lines

Flags: 2 formalization caveats

This module constructs unramified partial Rankin--Selberg Dirichlet series and Euler products over a number field `F`, together with the Cauchy--Schwarz bounds for their local and global logarithmic expansions:

1. **Prime-ideal Schur factorization**: Dedekind-domain prime multiplicities `idealPrimeOrd`, prime supports `idealPrimeSupport`, prime-indexed Young diagram families `idealPrimePartitions`, `idealSatakeSchurProd`, and `unramifiedRSCoeff`, yielding the Cauchy Schur expansion `unramifiedRSCoeff_eq_sum_schur` and self-dual nonnegativity `unramifiedRSCoeff_self_star_nonneg`.
2. **Global `TauCeti.EulerProductData` and local Euler factors**: `unramifiedRankinBaseData`, `unramifiedRankinEulerData`, `partialRankinDirichlet`, `localRankinEulerFactor`, and `partialRankinEulerProd`, with local series identity `hasSum_hsymm_mul_pow_complex` and `eulerFactor_unramifiedRankinEulerData_eq`.
3. **Power-sum traces and log-Dirichlet series**: `satakePowerSum`, `localRankinLogTerm`, `exp_tsum_localRankinLogTerm_eq`, self-dual positivity `real_log_norm_localRSFactor`, global log terms `globalRankinLogTerm` and `globalSelfLogRealTerm`, convergence for $\mathrm{Re}(s) > 2$ under $\|A(\mathfrak{p})_i\| \le q_{\mathfrak{p}}^{1/2}$, and Cauchy--Schwarz comparison `tsum_norm_globalRankinLogTerm_sq_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`idealPrimeOrd`, `idealPrimeOrd_bot`, `idealPrimeOrd_top`, `idealPrimeOrd_mul`, `idealPrimeOrd_prime`, `idealPrimeOrd_prime_pow`, `idealPrimeSupport`, `mem_idealPrimeSupport_iff`, `mem_idealPrimeSupport_iff_le`, `idealPrimeSupport_bot`, `idealPrimeSupport_top`, `idealPrimeSupport_mul`, `idealPrimeSupport_prime_pow`, `disjoint_idealPrimeSupport_of_isRelPrime`, `prod_idealPrimeSupport_pow_idealPrimeOrd`, `eq_of_idealPrimeOrd_eq`, `idealPrimePartitions`, `idealPrimePartitions_bot`, `mem_idealPrimePartitions_iff`, `idealSatakeSchurProd`, `idealSatakeSchurProd_top`, `idealSatakeSchurProd_star`, `unramifiedRSCoeff`, `unramifiedRSCoeff_of_ne_bot`, `unramifiedRSCoeff_bot`, `unramifiedRSCoeff_top`, `unramifiedRSCoeff_prime_pow`, `unramifiedRSCoeff_eq_sum_schur`, `unramifiedRSCoeff_mul_of_isRelPrime`, `unramifiedRSCoeff_self_star_eq_sum_norm_sq`, `unramifiedRSCoeff_self_star_nonneg`, `norm_unramifiedRSCoeff_sq_le`, `norm_unramifiedRSCoeff_le_amgm`, `unramifiedRankinBaseData`, `unramifiedRankinEulerData`, `unramifiedRankinEulerData_apply`, `unramifiedRankinEulerData_self_star_nonneg`, `normCoeff_unramifiedRankinEulerData_self_star_nonneg`, `partialRankinDirichlet`, `localRankinEulerFactor` …

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*


### Rankin--Selberg Convergence, Landau Extension, Partial Dedekind Zeta, and Simple Poles

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.RankinSelbergPoles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/RankinSelbergPoles.lean) · 31 public theorems · 6 definitions · 1,442 lines

Flags: 1 formalization caveat

This module develops the global analytic continuation, Landau abscissa extension, partial Dedekind zeta poles, and Petersson $L^2$ residue criteria for unramified partial Rankin--Selberg Euler products over a number field `F`:

1. **Cauchy--Schwarz convergence & Landau extension**: ideal-term Cauchy--Schwarz comparison `sum_norm_idealTerm_sq_le_mul`, absolute convergence for $\mathrm{Re}(s) > 2$ under local Satake bounds $\|A(\mathfrak{p})_i\| \le q_{\mathfrak{p}}^{1/2}$, exact global log-to-Euler identity `exp_tsum_globalRankinLogTerm_eq_partialRankinDirichlet`, Landau extension `abscissaOfAbsConv_self_le_one_of_differentiableOn` to $\mathrm{Re}(s) > 1$, mixed convergence `summable_unramifiedRankin_of_one_lt_re`, and the converse local bound `norm_satake_le_sqrt_of_one_lt_re_abscissa` ($\|A(\mathfrak{p})_i\| \le q_{\mathfrak{p}}^{1/2}$ from $\sigma_a \le 1$).
2. **Partial Dedekind zeta simple pole and residue**: analytic continuation `dedekindZetaHalfPlane` and `partialDedekindZetaHalfPlane` on $\{s \in \mathbb{C} \mid 1 - 1/[F : \mathbb{Q}] < \mathrm{Re}(s)\}$, exact simple pole (`meromorphicOrderAt ... 1 = -1`) with positive residue `partialDedekindZetaResidue F S`, and full-plane rational specialization `partialDedekindZetaRat`.
3. **Petersson $L^2$ positivity, Schur orthogonality, and simple-pole characterization**: Hermitian symmetry and positivity of `AutomorphicForm.automorphicL2Inner`, Hecke--Schur orthogonality `automorphicL2Inner_eq_zero_of_distinct_hecke`, the pole-vs-holomorphy criterion `rankinSelberg_pole_iff_residue_ne_zero`, and self-dual residue positivity `residue_pos_of_meromorphicOrderAt_neg_one_of_self_dual`.

**Public declarations** (extracted from source; the module docstring lists none)

`sum_norm_idealTerm_sq_le_mul`, `summable_idealTerm_unramifiedRankin_of_self_summable`, `summable_idealTerm_self_of_two_lt_re`, `summable_idealTerm_unramifiedRankin_of_two_lt_re`, `exp_tsum_globalRankinLogTerm_eq_partialRankinDirichlet`, `abscissaOfAbsConv_self_le_two`, `abscissaOfAbsConv_self_le_one_of_differentiableOn`, `summable_unramifiedRankin_of_one_lt_re`, `norm_satake_le_sqrt_of_one_lt_re_abscissa`, `partialDedekindZetaResidue`, `partialDedekindZetaResidue_pos`, `partialDedekindZetaResidue_empty`, `partialDedekindZetaResidue_rat`, `dedekindZetaHalfPlane`, `dedekindZetaHalfPlane_eq_dedekindZeta`, `differentiableOn_dedekindZetaHalfPlane_compl`, `partialDedekindZetaHalfPlane`, `partialDedekindZetaHalfPlane_eq_partialRankinDirichlet_one`, `differentiableOn_partialDedekindZetaHalfPlane_compl`, `meromorphicAt_partialDedekindZetaHalfPlane_one`, `partialDedekindZetaRat`, `partialDedekindZetaRat_eq_partialDedekindZetaHalfPlane`, `partialDedekindZetaRat_empty_eq_dedekindZetaC`, `meromorphicOrderAt_partialDedekindZetaRat_one`, `automorphicL2Inner_smul_left`, `automorphicL2Inner_smul_right`, `automorphicL2Inner_conj_symm`, `automorphicL2Inner_self_nonneg`, `automorphicL2Inner_self_pos_of_ne_ae_zero`, `automorphicL2Inner_eq_zero_of_distinct_hecke`, `rankinSelberg_pole_iff_residue_ne_zero`, `residue_pos_of_meromorphicOrderAt_neg_one_of_self_dual`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374050), *On Euler Products and the Classification of Automorphic Forms II*


### $\mathrm{Re}(s) = 1$ Euler-Product Nonvanishing for Dedekind Zeta, Standard, and Rankin--Selberg

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.UnitLineNonvanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/UnitLineNonvanishing.lean) · 11 public theorems · 0 definitions · 1,392 lines

L-Functions

**Public declarations** (extracted from source; the module docstring lists none)

`threeFourOne_partialDedekindZetaHalfPlane_ge_one`, `partialDedekindZetaHalfPlane_ne_zero_of_one_le_re`, `partialDedekindZetaRat_ne_zero_of_one_le_re`, `not_summable_inv_absNorm_primes`, `not_summable_inv_absNorm_all_primes`, `inv_rank_le_abscissaOfAbsConv_self_star`, `landau_pole_cancellation_impossibility`, `jacquetShalika_standardL_ne_zero_on_line_one`, `jacquetShalika_rankinSelbergL_ne_zero_on_line_one`, `jacquetShalika_standardL_ne_zero_at_one`, `jacquetShalika_standardL_ne_zero_on_line_one_rat`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Jacquet & Shalika 1976](https://doi.org/10.1007/bf01390166), *A non-vanishing theorem for zeta functions ofGL n*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*


### Mirabolic Kirillov $L^2$-Integrability and the Jacquet--Shalika Satake Bound

`PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.UnitarySatakeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/JacquetShalikaSatakeBounds/UnitarySatakeBound.lean) · 13 public theorems · 5 definitions · 1,130 lines

Building on `PaperLib.RepresentationTheory.JacquetShalikaSatakeBounds.MirabolicKirillov`, this module proves the local analytic Jacquet--Shalika bound for Satake parameters of generic unitary unramified representations of $\mathrm{GL}_n(F_v)$ over a non-Archimedean local field $F_v$ ($q_v > 1$):

1. **Mirabolic modular split and Casselman--Shalika Kirillov $L^2$-density**: `mirabolicDiagUnit_snoc_one_mem`, `glBorelModularChar_snoc_one`, and `casselmanShalika_kirillovDensity_eq`.
2. **Full-column Schur shift and Cauchy convolution**: `satakeSchurEval_eq_prod_pow_mul_of_rowLen_eq_add`, `localRSCauchyCoeff_eq_sum_kirillovLayerCoeff`, and `one_le_localRSCauchyCoeff_mul`.
3. **Analytic Cauchy identity and strict Jacquet--Shalika bound**: `coe_localRSCauchyCoeff_eq_aeval_hsymm`, `hasSum_localRSCauchyCoeff_mul_pow_complex`, `hasSum_localRSCauchyCoeff_mul_pow`, and `satake_bound_of_kirillovL2_summable` proving $\|\alpha_i \overline{\alpha_j}\| < q_v$, $q_v^{-1/2} < \|\alpha_i\| < q_v^{1/2}$, and convergence of the local Rankin--Selberg series for $\mathrm{Re}(s) \ge 1$.
4. **Sharp $\mathrm{GL}_2$ complementary-series and $\mathrm{GL}_2(\mathbb{Q}_2)$ witnesses**: `gl2_complementary_kirillov_summable_iff`, `not_gl2_complementary_kirillov_summable_half`, and `exists_gl2_complementary_satake_witness`.

**Main declarations**

- `JacquetShalika.mirabolicDiagUnit_snoc_one_mem`, `JacquetShalika.glBorelModularChar_snoc_one`, `JacquetShalika.casselmanShalika_kirillovDensity_eq`
- `JacquetShalika.satakeSchurEval_eq_prod_pow_mul_of_rowLen_eq_add`, `JacquetShalika.localRSCauchyCoeff_eq_sum_kirillovLayerCoeff`, `JacquetShalika.one_le_localRSCauchyCoeff_mul`
- `JacquetShalika.coe_localRSCauchyCoeff_eq_aeval_hsymm`, `JacquetShalika.hasSum_localRSCauchyCoeff_mul_pow_complex`, `JacquetShalika.hasSum_localRSCauchyCoeff_mul_pow`, `JacquetShalika.satake_bound_of_kirillovL2_summable`
- `JacquetShalika.gl2_complementary_kirillov_summable_iff`, `JacquetShalika.not_gl2_complementary_kirillov_summable_half`, `JacquetShalika.exists_gl2_complementary_satake_witness`

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld & Hundley 2011](https://doi.org/10.1017/cbo9780511910531), *Automorphic Representations and L-Functions for the General Linear Group*; [Casselman & Shalika 1980](https://openalex.org/W93116817), *The unramified principal series of p-adic groups. II. The Whittaker function*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*


