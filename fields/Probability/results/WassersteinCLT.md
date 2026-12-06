# Wasserstein CLT

Area `PaperLib.Probability.WassersteinCLT` of DeepMind's PaperLib: 3 modules, 77 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 61 | Foundations for Quadratic Wasserstein Central Limit Theorems |
| `IsotropicBonis` | 11 | Bonis's Multivariate Quadratic Wasserstein Central Limit Theorem for Isotropic Laws |
| `WishartTensor` | 5 | Mikulincer's Quadratic Wasserstein Central Limit Theorem for Wishart Symmetric Tensors |

### Foundations for Quadratic Wasserstein Central Limit Theorems

`PaperLib.Probability.WassersteinCLT.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WassersteinCLT/Basic.lean) · 61 public theorems · 14 definitions · 1,092 lines

Flags: 1 formalization caveat

Standard Lean axioms foundational infrastructure for multivariate and tensor-valued quadratic Wasserstein ($W_2$) central limit theorems:

1. **Squared $2$-Wasserstein Kantorovich bridges and linear pushforwards**: primal Kantorovich identity `wassersteinEDist_two_sq_eq_transportCost`, single-coupling upper bound `wassersteinEDist_two_sq_le_lintegral`, continuous linear pushforward contraction `wassersteinEDist_two_sq_map_continuousLinearMap_le`, and exact invariance under linear isometric equivalences `wassersteinEDist_two_sq_map_linearIsometryEquiv`.
2. **Normalized independent sum laws**: `iidScaledSumLaw` ($S_k(\mu) = \mathrm{Law}(k^{-1/2} \sum_{i=1}^k Y_i)$), probability-measure preservation, boundary values $S_0(\mu) = \delta_0$ and $S_1(\mu) = \mu$, functoriality under continuous linear maps, and exact Gaussian stability `iidScaledSumLaw_multivariateGaussian` and `iidScaledSumLaw_stdGaussian`.
3. **Fourth-moment matrices and isotropy criteria**: moment hierarchy ($L^4 \subseteq L^2 \subseteq L^1$) from fourth-moment integrability, `fourthMomentMatrix` ($M_4(\mu)_{ij} = \int y_i y_j \|y\|_2^2\,\mathrm{d}\mu$), symmetry, Hilbert--Schmidt (Frobenius) norm identity and scalar fourth-moment upper bound `frobenius_norm_fourthMomentMatrix_le_integral_norm_pow_four`, inner-product isotropy criterion `covMatrix_eq_one_of_integral_zero_of_inner`, and the univariate symmetric Rademacher law `rademacherLaw`.
4. **Multinomial-weighted symmetric tensor powers and Wishart symmetric tensor laws**: `SymMultiIndex`, `SymEuclideanTensor`, `symEuclideanTensorPower` with exact inner-product and norm identities $\langle x^{\otimes d}, y^{\otimes d} \rangle = \langle x, y \rangle^d$ and $\|x^{\otimes d}\|_2 = \|x\|_2^d$, Gaussian $L^p$ integrability, `gaussianSymTensorLaw`, `gaussianSymTensorMean`, `centeredGaussianSymTensorLaw`, `wishartSymTensorLaw`, `gaussianSymTensorCovMatrix`, positive semidefiniteness, and the degree-$1$ exact Gaussian identification `symEuclideanTensorOneEquiv` and `wishartSymTensorLaw_one_eq_multivariateGaussian`.

**Main declarations**

- `ProbabilityTheory.wassersteinEDist_two_sq_eq_transportCost`, `ProbabilityTheory.wassersteinEDist_two_sq_le_lintegral`, `ProbabilityTheory.wassersteinEDist_two_sq_map_continuousLinearMap_le`, `ProbabilityTheory.wassersteinEDist_map_linearIsometryEquiv`, `ProbabilityTheory.wassersteinEDist_two_sq_map_linearIsometryEquiv`.
- `ProbabilityTheory.iidScaledSumLaw`, `ProbabilityTheory.iidScaledSumLaw_zero`, `ProbabilityTheory.iidScaledSumLaw_one`, `ProbabilityTheory.iidScaledSumLaw_map_continuousLinearMap`, `ProbabilityTheory.iidScaledSumLaw_multivariateGaussian`, `ProbabilityTheory.iidScaledSumLaw_stdGaussian`, `ProbabilityTheory.rademacherLaw`, `ProbabilityTheory.euclideanSpaceFinOneEquiv`.
- `ProbabilityTheory.memLp_id_four_of_integrable_norm_pow_four`, `ProbabilityTheory.memLp_id_two_of_integrable_norm_pow_four`, `ProbabilityTheory.integrable_id_of_integrable_norm_pow_four`, `ProbabilityTheory.fourthMomentMatrix`, `ProbabilityTheory.integrable_entry_fourthMomentMatrix`, `ProbabilityTheory.frobenius_norm_fourthMomentMatrix_eq_sqrt_sum`, `ProbabilityTheory.frobenius_norm_fourthMomentMatrix_le_integral_norm_pow_four`, `ProbabilityTheory.covMatrix_eq_one_of_integral_zero_of_inner`.
- `ProbabilityTheory.SymMultiIndex`, `ProbabilityTheory.SymEuclideanTensor`, `ProbabilityTheory.symEuclideanTensorPower`, `ProbabilityTheory.inner_symEuclideanTensorPower`, `ProbabilityTheory.norm_symEuclideanTensorPower`, `ProbabilityTheory.memLp_symEuclideanTensorPower_stdGaussian`, `ProbabilityTheory.gaussianSymTensorLaw`, `ProbabilityTheory.gaussianSymTensorMean`, `ProbabilityTheory.centeredGaussianSymTensorLaw`, `ProbabilityTheory.wishartSymTensorLaw`, `ProbabilityTheory.gaussianSymTensorCovMatrix`, `ProbabilityTheory.posSemidef_gaussianSymTensorCovMatrix`, `ProbabilityTheory.covMatrix_centeredGaussianSymTensorLaw`, `ProbabilityTheory.symEuclideanTensorOneEquiv`, `ProbabilityTheory.wishartSymTensorLaw_one_eq_multivariateGaussian`.

**Literature-linked results**

- *theorem, close match* — Normalized k-sample convolution laws, fourth-moment matrices, and Gaussian and Wishart symmetric Euclidean tensor laws for quadratic Wasserstein central limit theorems. (66 declarations; Ledoux, Nourdin & Peccati 2015; Nourdin & Peccati 2008)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*


### Bonis's Multivariate Quadratic Wasserstein Central Limit Theorem for Isotropic Laws

`PaperLib.Probability.WassersteinCLT.IsotropicBonis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WassersteinCLT/IsotropicBonis.lean) · 11 public theorems · 0 definitions · 485 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

Formalizes Thomas Bonis's optimal-rate multivariate central limit theorem in the quadratic Wasserstein distance $W_2$ for centered isotropic probability measures on $\mathbb{R}^N$ with finite fourth moment (T. Bonis, *Probab. Theory Relat. Fields* **178** (2020), 827–860, Theorem 1), together with its inner-product isotropy, scalar fourth-moment, finite-dimensional Hilbert-space, and univariate Rademacher corollaries, as well as unconditional base-case (under standard Lean axioms) and hypothesis-sharpness witnesses.

**Megatheorems (literature results taken as axioms)**

- `bonis_isotropic_wasserstein_clt` — Bonis's Isotropic Multivariate Quadratic Wasserstein Central Limit Theorem [Bonis 2020; Ledoux, Nourdin & Peccati 2015]

**Main declarations**

- `ProbabilityTheory.bonis_isotropic_wasserstein_clt`: canonical `megatheorem` for Bonis's Theorem 1 bounding $W_2^2(S_k(\mu), \mathcal{N}(0, I_N)) \le C (\sqrt{N}/k) \|M_4(\mu)\|_{\mathrm{HS}}$.
- `ProbabilityTheory.bonis_isotropic_wasserstein_clt_inner`, `ProbabilityTheory.bonis_isotropic_wasserstein_clt_inner_frobenius`: inner-product isotropy formulations (`@[megatheorem_corollary]`).
- `ProbabilityTheory.bonis_isotropic_wasserstein_clt_fourth_moment`: scalar fourth-moment formulation (`@[megatheorem_corollary]`).
- `ProbabilityTheory.bonis_isotropic_wasserstein_clt_hilbert`, `ProbabilityTheory.bonis_isotropic_wasserstein_clt_hilbert_fourth_moment`: isometric transfer to finite-dimensional real Hilbert spaces (`@[megatheorem_corollary]`).
- `ProbabilityTheory.bonis_wasserstein_clt_rademacher`: $O(1/k)$ quadratic Wasserstein CLT for symmetric Rademacher sums (`@[megatheorem_corollary]`).
- `ProbabilityTheory.wassersteinEDist_iidScaledSumLaw_stdGaussian_eq_zero`, `ProbabilityTheory.stdGaussian_bonis_premises`, `ProbabilityTheory.not_bonis_bound_const_zero`, `ProbabilityTheory.not_bonis_bound_zero_samples`, `ProbabilityTheory.not_bonis_bound_uncentered`: unconditional base-case (under standard Lean axioms), joint non-vacuity, and hypothesis-sharpness theorems.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: Bonis's optimal O(1/k) squared quadratic Wasserstein multivariate central limit theorem for centered isotropic laws with finite fourth moment. (1 declaration; Bonis 2020; Ledoux, Nourdin & Peccati 2015)
- *theorem, close match* — Frobenius, fourth-moment, finite-dimensional Hilbert-space, and Rademacher specializations together with sharpness counterexamples for Bonis's isotropic Wasserstein CLT. (11 declarations; Bonis 2020; Ledoux, Nourdin & Peccati 2015)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Bonis 2020](https://doi.org/10.1007/s00440-020-00989-4), *Stein's method for normal approximation in Wasserstein distances with application to the multivariate central limit theorem*; [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*


### Mikulincer's Quadratic Wasserstein Central Limit Theorem for Wishart Symmetric Tensors

`PaperLib.Probability.WassersteinCLT.WishartTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/WassersteinCLT/WishartTensor.lean) · 5 public theorems · 1 definitions · 1,410 lines

Proves under standard Lean axioms Dan Mikulincer's non-asymptotic quadratic Wasserstein central limit theorem for centered higher-order Gaussian Wishart symmetric tensors on $\mathrm{Sym}_d(\mathbb{R}^n)$ (D. Mikulincer, *Int. Math. Res. Not.* **2022**, no. 18, 14139–14169, Theorems 2 and 5, combined with the Stein--transport inequality of M. Ledoux, I. Nourdin, and G. Peccati, *Geom. Funct. Anal.* **25** (2015), no. 1, 256–306), together with its degree-$d$ exponential prefactor corollary for $d \ge 2$, isometric Hilbert-space transfer corollary, unconditional degree-$1$ exact Gaussian base case, and $k = 0$ sample-size sharpness counterexample.

**Main declarations**

- `ProbabilityTheory.mikulincer_wishart_tensor_wasserstein_clt`: proves $W_2^2(W_{n,d,k}, \mathcal{N}(0, \Sigma_{n,d})) \le (d + 1)^{C d} \|\Sigma_{n,d}\|_{\mathrm{op}} \|\Sigma_{n,d}^{-1}\|_{\mathrm{op}}^2 (n^{2d - 1} / k)$ for $n \ge 2, d \ge 1, k \ge 1$ under standard Lean axioms via the Mehler--Ornstein--Uhlenbeck Stein kernel, independent sample averaging, and the dynamical transport--Stein inequality.
- `ProbabilityTheory.mikulincer_wishart_tensor_wasserstein_clt_two_le_deg`: $d^{C' d}$ prefactor formulation for tensor degrees $d \ge 2$.
- `ProbabilityTheory.mikulincer_wishart_tensor_wasserstein_clt_isometric`: isometric transfer along any linear isometric equivalence $e \colon \mathrm{Sym}_d(\mathbb{R}^n) \to H$, recording Gaussianity of the pushed-forward target measure.
- `ProbabilityTheory.wassersteinEDist_wishartSymTensorLaw_deg_one_eq_zero`: degree-$1$ exact Gaussian identity $W_2^2(W_{n,1,k}, \mathcal{N}(0, \Sigma_{n,1})) = 0$.
- `ProbabilityTheory.not_mikulincer_wishart_bound_zero_samples`: refutation of omitting $1 \le k$ at $n = 2, d = 1, k = 0$ for every $C \in \mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Fully proved under standard Lean axioms: Mikulincer's quadratic Wasserstein central limit theorem for centered higher-order Gaussian Wishart symmetric tensors. (1 declaration; Mikulincer 2020; Ledoux, Nourdin & Peccati 2015)
- *theorem, close match* — Isometric Hilbert-space transport corollaries, degree-one exact Gaussianity, and zero-sample boundary witnesses for Wishart symmetric tensor laws. (4 declarations; Mikulincer 2020; Nourdin & Peccati 2008)

**Sources**: [Nourdin & Peccati 2012](https://doi.org/10.1017/cbo9781139084659), *Normal Approximations with Malliavin Calculus*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Mikulincer 2020](https://doi.org/10.1093/imrn/rnaa336), *A CLT in Stein's Distance for Generalized Wishart Matrices and Higher-Order Tensors*; [Ledoux, Nourdin & Peccati 2015](https://doi.org/10.1007/s00039-015-0312-0), *Stein's method, logarithmic Sobolev and transport inequalities*; [Nourdin & Peccati 2008](https://doi.org/10.1007/s00440-008-0162-x), *Stein's method on Wiener chaos*


