# Padic Fourier

Area `PaperLib.NumberTheory.PadicFourier` of DeepMind's PaperLib: 7 modules, 326 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 78 | Canonical $p$-adic Fourier Analysis on $\mathbb{Q}_p^n$ |
| `Distribution` | 113 | Schwartz--Bruhat Test Functions, LF Inductive Limit, Lizorkin Spaces, and $p$-adic Distributions |
| `KozyrevWavelet` | 30 | $p$-adic Kozyrev Wavelets and Complex Vladimirov Eigenfunctions on $\mathbb{Q}_p$ |
| `PlancherelL2` | 40 | Plancherel $L^2$ Fourier Isometry and $L^1$ Uniform Continuity on $\mathbb{Q}_p^n$ |
| `RieszKernel` | 31 | $p$-adic Gamma Function, Power Distributions, Riesz Kernels, and Taibleson's Fourier Theorem |
| `Vladimirov` | 23 | The Vladimirov--Taibleson Fractional Differentiation Operator on $\mathbb{Q}_p^n$ |
| `VladimirovDistrib` | 11 | Distributional Vladimirov--Taibleson Operator and Kochubei's Coincidence Lemma |

### Canonical $p$-adic Fourier Analysis on $\mathbb{Q}_p^n$

`PaperLib.NumberTheory.PadicFourier.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/Basic.lean) · 78 public theorems · 8 definitions · 1,489 lines

This module develops canonical self-dual Fourier analysis, Haar measure normalization, ultrametric balls and spheres, dilation and translation laws, Plancherel/Parseval duality, punctured/zero-integral Schwartz bijectivity, $L^2$-density, and Schwartz convolution on finite-dimensional $p$-adic vector spaces $\mathbb{Q}_p^n = (\mathrm{Fin}\,n \to \mathbb{Q}_p)$ equipped with the supremum norm.

**Main declarations**

- `PadicAnalysis.padicBall`, `PadicAnalysis.padicSphere`, `PadicAnalysis.padicBall_eq_localLatticeBox`, `PadicAnalysis.padicSphere_eq_sdiff`, `PadicAnalysis.isOpen_padicBall`, `PadicAnalysis.isCompact_padicBall`, `PadicAnalysis.measurableSet_padicBall`, `PadicAnalysis.isOpen_padicSphere`, `PadicAnalysis.isCompact_padicSphere`, `PadicAnalysis.measurableSet_padicSphere`, `PadicAnalysis.pairwiseDisjoint_padicSphere`, `PadicAnalysis.iUnion_padicSphere_eq_compl_zero`, `PadicAnalysis.norm_eq_zpow_of_ne_zero`, `PadicAnalysis.norm_sub_eq_max_of_ne_norm`, `PadicAnalysis.norm_add_eq_max_of_ne_norm`: ultrametric closed balls and spheres on $\mathbb{Q}_p^n$ and their topological, measure-theoretic, and isosceles properties.
- `PadicAnalysis.padicDot`, `PadicAnalysis.norm_padicDot_le`, `PadicAnalysis.padicDotBilin`, `PadicAnalysis.padicDotBilin_isSymm`, `PadicAnalysis.padicDotBilin_nondegenerate`: canonical dot-product pairing on $\mathbb{Q}_p^n$ and its ultrametric Cauchy--Schwarz bound.
- `PadicAnalysis.padicAddHaar`, `PadicAnalysis.padicAddHaar_integerBox`, `PadicAnalysis.padicAddHaar_one_eq_map`, `PadicAnalysis.integral_padicAddHaar_one`, `PadicAnalysis.padicAddHaar_padicBall`, `PadicAnalysis.padicAddHaar_real_padicBall`, `PadicAnalysis.padicAddHaar_padicSphere`, `PadicAnalysis.padicAddHaar_real_padicSphere`, `PadicAnalysis.padicAddHaar_smul_units`, `PadicAnalysis.padicAddHaar_smul`, `PadicAnalysis.integral_padicAddHaar_smul_units`, `PadicAnalysis.integral_padicAddHaar_smul`: canonical product additive Haar measure on $\mathbb{Q}_p^n$ normalized by $\mu(\mathbb{Z}_p^n) = 1$, exact ball and sphere volumes, and homogeneous dilation scaling.
- `PadicAnalysis.padicFourier`, `PadicAnalysis.padicFourier_eq_localFourierTransform`, `PadicAnalysis.padicFourier_zero`, `PadicAnalysis.padicFourier_smul`, `PadicAnalysis.padicFourier_add`, `PadicAnalysis.padicFourier_dilate`, `PadicAnalysis.padicFourier_add_right`, `PadicAnalysis.padicFourier_mul_addChar`, `PadicAnalysis.padicFourier_indicator_padicBall`, `PadicAnalysis.padicFourier_mem_localSchwartz`, `PadicAnalysis.padicFourier_padicFourier`, `PadicAnalysis.padicFourier_inv`, `PadicAnalysis.integral_norm_sq_padicFourier`, `PadicAnalysis.integral_padicFourier_mul_conj`, `PadicAnalysis.padicFourier_zeroIntegral_bijective_punctured`, `PadicAnalysis.dense_localSchwartz_padicLp`, `PadicAnalysis.dense_zeroIntegralLocalSchwartz_padicLp`: canonical dot-product Fourier transform with respect to Tate's additive character $\psi_p$, exact ball-indicator duality, self-dual inversion, Plancherel and Parseval identities, punctured/zero-integral bijection, and $L^2$-density.
- `PadicAnalysis.padicConv`, `PadicAnalysis.padicConv_comm`, `PadicAnalysis.padicConv_mem_localSchwartz`, `PadicAnalysis.padicFourier_padicConv`: Schwartz convolution on $\mathbb{Q}_p^n$ and the Fourier convolution theorem.
- `PadicAnalysis.padicBall_zero_measure_two`, `PadicAnalysis.padicFourier_indicator_unitBall_two`, `PadicAnalysis.padicSphere_one_measure_two`: concrete $2$-adic non-vacuity witnesses.

**Literature-linked results**

- *theorem, exact match* — Dilation/translation laws, ball-indicator Fourier duality, Parseval/Plancherel identities on test functions, and L^2 density. (78 declarations; Bruhat 1961; Vladimirov 1988)

**Sources**: [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*


### Schwartz--Bruhat Test Functions, LF Inductive Limit, Lizorkin Spaces, and $p$-adic Distributions

`PaperLib.NumberTheory.PadicFourier.Distribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/Distribution.lean) · 113 public theorems · 39 definitions · 1,428 lines

Topological and distributional foundations of $p$-adic Fourier analysis on $\mathbb{Q}_p^n = (\mathrm{Fin}\,n \to \mathbb{Q}_p)$ over `PaperLib.NumberTheory.PadicFourier.Basic`:

1. **Sphere character integrals, Young's inequality, and inverse Fourier transform**: three-case character integral over `padicSphere p n γ`, $L^1$ convolution and Young's inequality for `padicConv p n`, `padicInvFourier p n`, and $L^1$ continuity of `padicFourier p n`.
2. **Schwartz--Bruhat space `BruhatTestFunction p n` and finite-dimensional levels**: bundled $C_c^\infty(\mathbb{Q}_p^n)$ test functions, fixed-level submodules `bruhatLevelSubmodule`, coset indicator decomposition, finite-dimensionality, and sup-norm Banach structure.
3. **Canonical LF inductive limit topology and automatic continuity**: locally convex Hausdorff LF topology on `BruhatTestFunction p n`, level inclusion continuity, and `BruhatTestFunction.continuous_of_linear`.
4. **Lizorkin subspaces, projections, and direct sums**: zero-integral `lizorkinSubmodule p n` ($\Phi(\mathbb{Q}_p^n)$) and origin-vanishing `puncturedSubmodule p n` ($\Psi(\mathbb{Q}_p^n)$), projections via $\chi_0 = \mathbf{1}_{B_p^n(0)}$, direct sums, and automatic continuity.
5. **Distributions, distributional Fourier isomorphisms, and annihilator of $\Phi$**: strong duals `BruhatDistribution p n`, `LizorkinDistribution p n`, `PuncturedDistribution p n`, regular distributions, Fourier homeomorphisms, $\mathcal{F}\Lambda_f = \Lambda_{\mathcal{F}f}$, and annihilator characterization of $\Phi(\mathbb{Q}_p^n)$.

**Main declarations**

- `PadicAnalysis.integral_padicSphere_padicCanonicalAddChar`: exact three-case sphere character integral.
- `PadicAnalysis.padicConv_integrable`, `PadicAnalysis.integral_norm_padicConv_le`: $L^1$ convolution and Young.
- `PadicAnalysis.padicInvFourier`, `PadicAnalysis.padicInvFourier_eq_integral`, `PadicAnalysis.padicInvFourier_padicFourier`, `PadicAnalysis.padicFourier_padicInvFourier`: inverse Fourier.
- `PadicAnalysis.BruhatTestFunction`, `PadicAnalysis.bruhatLevelSubmodule`, `PadicAnalysis.exists_coset_representatives_padicBall`, `PadicAnalysis.bruhatLevelSubmodule_coset_decomp`: Schwartz--Bruhat space, level submodules, and coset decomposition.
- `PadicAnalysis.withSeminorms_bruhatLFSeminorms`, `PadicAnalysis.BruhatTestFunction.continuous_of_linear`: LF topology and automatic continuity.
- `PadicAnalysis.lizorkinSubmodule`, `PadicAnalysis.LizorkinTestFunction`, `PadicAnalysis.puncturedSubmodule`, `PadicAnalysis.PuncturedTestFunction`, `PadicAnalysis.bruhatToLizorkinProj`, `PadicAnalysis.bruhatToPuncturedProj`, `PadicAnalysis.bruhatLizorkinDirectSumCLE`, `PadicAnalysis.bruhatPuncturedDirectSumCLE`, `PadicAnalysis.LizorkinTestFunction.continuous_of_linear`, `PadicAnalysis.PuncturedTestFunction.continuous_of_linear`: Lizorkin/punctured spaces and continuity.
- `PadicAnalysis.BruhatDistribution`, `PadicAnalysis.LizorkinDistribution`, `PadicAnalysis.PuncturedDistribution`, `PadicAnalysis.regularBruhatDistrib`, `PadicAnalysis.regularLizorkinDistrib`, `PadicAnalysis.regularPuncturedDistrib`, `PadicAnalysis.bruhatFourierCLE`, `PadicAnalysis.lizorkinFourierCLE`, `PadicAnalysis.bruhatDistribFourier`, `PadicAnalysis.puncturedToLizorkinDistribFourier`, `PadicAnalysis.lizorkinToPuncturedDistribInvFourier`, `PadicAnalysis.bruhatDistribFourier_regular`, `PadicAnalysis.bruhatDistrib_eq_zero_on_lizorkin_iff`, `PadicAnalysis.eq_const_of_integral_mul_zero_on_lizorkin`: distributions and annihilator of $\Phi$.

**Literature-linked results**

- *theorem, exact match* — Sphere character integrals, Young's L^1 convolution inequality, Fourier inversion on D(Q_p^n), and distributional Fourier automorphisms. (113 declarations; Bruhat 1961; Albeverio, Khrennikov & Shelkovich 2006; Vladimirov 1988)

**Sources**: [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Albeverio, Khrennikov & Shelkovich 2006](https://doi.org/10.1007/s00041-006-6014-0), *Harmonic Analysis in the p-Adic Lizorkin Spaces: Fractional Operators, Pseudo-Differential Equations, p-Adic Wavelets, Tauberian Theorems*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*


### $p$-adic Kozyrev Wavelets and Complex Vladimirov Eigenfunctions on $\mathbb{Q}_p$

`PaperLib.NumberTheory.PadicFourier.KozyrevWavelet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/KozyrevWavelet.lean) · 30 public theorems · 6 definitions · 1,056 lines

This module develops Kozyrev's orthonormal $p$-adic Haar wavelet basis on $\mathbb{Q}_p$ (dimension $n = 1$) and extends the Vladimirov--Taibleson operator on the Lizorkin space $\Phi(\mathbb{Q}_p^n)$ to complex fractional orders $\alpha \in \mathbb{C}$ over `PaperLib.NumberTheory.PadicFourier.Vladimirov`:

1. **Complex Vladimirov symbol and Lizorkin operator**: complex-order Fourier multiplier `vladimirovComplexSymbol p n α ξ = (‖ξ‖ : ℂ) ^ α`, agreement with `vladimirovSymbol` and `vladimirovTestFun` for real orders, invariance of the Lizorkin space $\Phi(\mathbb{Q}_p^n)$ under `vladimirovComplexTestFun p n α`, linearity `vladimirovComplexLizorkinLinearMap`, and semigroup composition `vladimirovComplexTestFun_comp`.
2. **Kozyrev wavelets, support, Lizorkin membership, and Fourier transform**: $p$-adic Haar wavelets `kozyrevWaveletFun p k m l x`, their bundled `BruhatTestFunction p 1` and $L^2(\mathbb{Q}_p, \mu_p^1)$ representatives `kozyrevWavelet` and `kozyrevWaveletLp`, localization inside $B_p^1(1)$ for $k \le 1$ and $\|m\|_p \le 1$, exact closed-form Fourier transform `padicFourier_kozyrevWavelet`, and zero mean / Lizorkin membership for $p \nmid l$.
3. **Orthonormality and Vladimirov spectral theory**: pairwise $L^2$-orthogonality across distinct scales, disjoint shifts, and distinct characters, the full orthonormal system `orthonormal_kozyrevWavelet`, radial specialization `orthonormal_kozyrevWavelet_radial`, Kozyrev's complex eigenfunction theorem `vladimirovComplexTestFun_kozyrevWavelet` with eigenvalue $p^{\alpha (1 - k)}$, analytic derivative at $\alpha = 0$, and a $2$-adic witness.

**Main declarations**

- `PadicAnalysis.vladimirovComplexSymbol`, `PadicAnalysis.vladimirovComplexTestFun`, `PadicAnalysis.vladimirovComplexLizorkinLinearMap`, `PadicAnalysis.vladimirovComplexTestFun_comp`: complex-order Vladimirov multiplier, Lizorkin invariance, and additive semigroup law.
- `PadicAnalysis.kozyrevWaveletFun`, `PadicAnalysis.kozyrevWavelet`, `PadicAnalysis.kozyrevWaveletLp`, `PadicAnalysis.kozyrevWavelet_support_subset_padicBall`, `PadicAnalysis.integral_kozyrevWavelet`, `PadicAnalysis.kozyrevWavelet_mem_lizorkinSubmodule`, `PadicAnalysis.padicFourier_kozyrevWavelet`: Kozyrev wavelets in $\mathcal{D}(\mathbb{Q}_p)$, $\Phi(\mathbb{Q}_p)$, and $L^2(\mathbb{Q}_p, \mu_p^1)$, and their Fourier transforms.
- `PadicAnalysis.inner_kozyrevWavelet_eq_zero_of_ne_scale`, `PadicAnalysis.inner_kozyrevWavelet_eq_zero_of_disjoint_shift`, `PadicAnalysis.inner_kozyrevWavelet_same_scale_shift`, `PadicAnalysis.orthonormal_kozyrevWavelet`, `PadicAnalysis.orthonormal_kozyrevWavelet_radial`: $L^2$-orthonormality of Kozyrev wavelets.
- `PadicAnalysis.vladimirovComplexTestFun_kozyrevWavelet`, `PadicAnalysis.hasDerivAt_vladimirovComplexTestFun_kozyrevWavelet`, `PadicAnalysis.kozyrevWavelet_two_eigenvalue`: complex Vladimirov eigenfunctions, analytic derivative in $\alpha$ at $0$, and concrete $2$-adic witness.

**Literature-linked results**

- *theorem, exact match* — L^2 orthonormality, zero-mean Lizorkin membership, and exact Vladimirov eigenvalue law D^alpha psi = p^{alpha(1-gamma)} psi for p-adic wavelets. (30 declarations; Albeverio, Khrennikov & Shelkovich 2006; Vladimirov 1988)

**Sources**: [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Albeverio, Khrennikov & Shelkovich 2006](https://doi.org/10.1007/s00041-006-6014-0), *Harmonic Analysis in the p-Adic Lizorkin Spaces: Fractional Operators, Pseudo-Differential Equations, p-Adic Wavelets, Tauberian Theorems*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*


### Plancherel $L^2$ Fourier Isometry and $L^1$ Uniform Continuity on $\mathbb{Q}_p^n$

`PaperLib.NumberTheory.PadicFourier.PlancherelL2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/PlancherelL2.lean) · 40 public theorems · 3 definitions · 778 lines

This module extends the canonical $p$-adic Fourier transform from the Schwartz--Bruhat space $\mathcal{D}(\mathbb{Q}_p^n)$ to the Hilbert space $L^2(\mathbb{Q}_p^n, \mu_p^n)$ and establishes the fundamental $L^1$ and $L^1 \cap L^2$ Fourier-analytic properties on $\mathbb{Q}_p^n = (\mathrm{Fin}\,n \to \mathbb{Q}_p)$ over `PaperLib.NumberTheory.PadicFourier.Distribution`:

1. **Dense embedding of `BruhatTestFunction p n` into $L^2(\mathbb{Q}_p^n, \mu_p^n)$**: the linear embedding `bruhatToLp p n`, its dense range `denseRange_bruhatToLp`, inner-product and $L^2$-norm formulas, and Plancherel norm preservation for `bruhatFourierCLE p n`.
2. **Unitary $L^2$ Fourier--Plancherel equivalence**: the unitary linear isometric equivalence `padicFourierL2 p n : Lp ℂ 2 (padicAddHaar p n) ≃ₗᵢ[ℂ] Lp ℂ 2 (padicAddHaar p n)` and its inverse `padicInvFourierL2 p n`, intertwining `bruhatToLp`, preserving norms and inner products, and satisfying $L^2$ reflection-inversion symmetry.
3. **$L^1 \cap L^2$ agreement, Plancherel/Parseval, and uniqueness**: agreement of `padicFourierL2` and `padicInvFourierL2` with the integral transforms `padicFourier` and `padicInvFourier` on $L^1 \cap L^2$, the resulting `MemLp`, `eLpNorm`, norm-squared, and inner-product Plancherel/Parseval identities, and uniqueness of the $L^2$ isometry extending `bruhatFourierCLE p n`.
4. **$L^1 \to L^\infty$ bound and uniform continuity**: pointwise supremum bound $\|\mathcal{F}_p f(y)\| \le \|f\|_{L^1}$ and uniform continuity of $\mathcal{F}_p f$ and $\mathcal{F}_p^{-1} f$ for every $f \in L^1(\mathbb{Q}_p^n, \mu_p^n)$.
5. **Concrete $2$-adic non-vacuity witnesses**: `padicFourierL2_unitBall_two_witness` and `uniformContinuous_padicFourier_unitBall_two_witness`.

**Main declarations**

- `PadicAnalysis.bruhatToLp`, `PadicAnalysis.denseRange_bruhatToLp`, `PadicAnalysis.norm_bruhatToLp_eq`, `PadicAnalysis.norm_bruhatToLp_bruhatFourierCLE`: dense Schwartz--Bruhat embedding into $L^2(\mathbb{Q}_p^n, \mu_p^n)$.
- `PadicAnalysis.padicFourierL2`, `PadicAnalysis.padicInvFourierL2`, `PadicAnalysis.padicFourierL2_bruhatToLp`, `PadicAnalysis.padicInvFourierL2_bruhatToLp`, `PadicAnalysis.norm_padicFourierL2`, `PadicAnalysis.inner_padicFourierL2`, `PadicAnalysis.padicFourierL2_padicFourierL2_eq_neg`, `PadicAnalysis.padicInvFourierL2_coeFn_neg`: unitary $L^2$ Fourier equivalence and symmetry.
- `PadicAnalysis.coeFn_padicFourierL2_toLp`, `PadicAnalysis.coeFn_padicInvFourierL2_toLp`, `PadicAnalysis.memLp_padicFourier_two`, `PadicAnalysis.eLpNorm_padicFourier_two_eq`, `PadicAnalysis.integral_norm_sq_padicFourier_eq`, `PadicAnalysis.integral_inner_padicFourier_eq`, `PadicAnalysis.existsUnique_linearIsometry_padicFourierL2`: $L^1 \cap L^2$ agreement, Plancherel/Parseval identities, and uniqueness.
- `PadicAnalysis.norm_padicFourier_le`, `PadicAnalysis.uniformContinuous_padicFourier`, `PadicAnalysis.uniformContinuous_padicInvFourier`: $L^1 \to L^\infty$ bound and uniform continuity.

**Literature-linked results**

- *theorem, exact match* — Isometric L^2 extension from Schwartz-Bruhat functions, L^1 uniform continuity, and consistency on L^1 cap L^2. (40 declarations; Bruhat 1961; Vladimirov 1988)

**Sources**: [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*


### $p$-adic Gamma Function, Power Distributions, Riesz Kernels, and Taibleson's Fourier Theorem

`PaperLib.NumberTheory.PadicFourier.RieszKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/RieszKernel.lean) · 31 public theorems · 6 definitions · 1,005 lines

Flags: 3 formalization caveats

This module develops the meromorphic family of homogeneous power distributions $|x|_p^s$ and Riesz kernel distributions $R_s$ on $\mathbb{Q}_p^n = (\mathrm{Fin}\,n \to \mathbb{Q}_p)$ over `Vladimirov`, proving all results under standard Lean axioms:

1. **$p$-adic Gamma function (`padicGamma`)**: $\Gamma_p^{(n)}(s) = (1 - p^{s - n})/(1 - p^{-s})$, non-vanishing of $p^w - 1$ for $\mathrm{Re}(w) \ne 0$, and $\Gamma_p^{(n)}(s)\,\Gamma_p^{(n)}(n - s) = 1$.
2. **Power distribution (`padicPowerDistrib`, `padicPowerClearedDistrib`)**: meromorphic continuation of $|x|_p^s$ on $\mathcal{D}(\mathbb{Q}_p^n)$, integral representation for $\mathrm{Re}(s) > -n$, pole locus $\mathrm{Re}(s) = -n$, and global integral on $\Psi$.
3. **Riesz kernel (`rieszKernelDistrib`, `rieszKernelClearedDistrib`)**: meromorphic $R_s$, denominator-cleared variant, $R_0 = \delta_0$, $R_s = \Gamma_p^{(n)}(s)^{-1}|x|_p^{s - n}$, and half-plane integral formulas.
4. **Taibleson's Fourier transform theorem**: duality $\mathcal{F}_p(R_s) = |x|_p^{-s}$ for $p^{s - n} \ne 1$ and $\mathcal{F}_p(|x|_p^s) = R_{-s}$ for $p^{-s - n} \ne 1$, via the truncated Riesz kernel identity on $(-\infty, 0)$ and Laurent-polynomial continuation.
5. **Concrete $2$-adic non-vacuity witnesses**: explicit evaluations on $\mathbb{Q}_2^1$.

**Public declarations** (extracted from source; the module docstring lists none)

`padicGamma`, `padicGamma_def`, `padicGamma_zero`, `cpow_prime_ne_one_of_re_ne_zero`, `re_eq_zero_of_cpow_prime_eq_one`, `cpow_prime_ofReal_ne_one_of_ne_zero`, `padicGamma_mul_padicGamma_sub`, `padicPowerDistrib`, `padicPowerDistrib_def`, `padicPowerDistrib_apply`, `padicPowerClearedDistrib`, `padicPowerClearedDistrib_def`, `padicPowerClearedDistrib_apply`, `one_sub_cpow_smul_padicPowerDistrib`, `padicPowerDistrib_pole_re`, `padicPowerDistrib_eq_integral`, `padicPowerDistrib_eq_integral_of_punctured`, `rieszKernelDistrib`, `rieszKernelDistrib_def`, `rieszKernelDistrib_apply`, `rieszKernelClearedDistrib`, `rieszKernelClearedDistrib_def`, `rieszKernelClearedDistrib_apply`, `one_sub_cpow_smul_rieszKernelDistrib`, `rieszKernelClearedDistrib_zero`, `rieszKernelClearedDistrib_dim`, `rieszKernelDistrib_zero`, `rieszKernelDistrib_eq_padicPowerDistrib`, `rieszKernelDistrib_eq_integral_of_pos_re`, `rieszKernelDistrib_eq_integral_of_neg_re`, `bruhatDistribFourier_rieszKernelClearedDistrib`, `bruhatDistribFourier_rieszKernelDistrib`, `bruhatDistribFourier_padicPowerDistrib`, `padicGamma_two_witness`, `rieszKernelDistrib_zero_two_witness`, `bruhatDistribFourier_rieszKernelDistrib_two_witness`

**Literature-linked results**

- *theorem, exact match* — Functional equation Gamma_p^{(n)}(s) Gamma_p^{(n)}(n - s) = 1, analytic continuation across poles via cleared distributions, and Fourier transform of Riesz kernels. (31 declarations; Vladimirov 1988; Albeverio, Khrennikov & Shelkovich 2006)

**Sources**: [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*; [Albeverio, Khrennikov & Shelkovich 2006](https://doi.org/10.1007/s00041-006-6014-0), *Harmonic Analysis in the p-Adic Lizorkin Spaces: Fractional Operators, Pseudo-Differential Equations, p-Adic Wavelets, Tauberian Theorems*


### The Vladimirov--Taibleson Fractional Differentiation Operator on $\mathbb{Q}_p^n$

`PaperLib.NumberTheory.PadicFourier.Vladimirov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/Vladimirov.lean) · 23 public theorems · 6 definitions · 1,217 lines

This module develops the Vladimirov--Taibleson pseudo-differential / fractional differentiation operator $D^{\alpha, n}$ ($\alpha > 0$) on $\mathbb{Q}_p^n = (\mathrm{Fin}\,n \to \mathbb{Q}_p)$ over `PaperLib.NumberTheory.PadicFourier.Distribution`:

1. **Fourier multipliers and truncated Riesz kernel**: radial symbols `vladimirovSymbol p n α ξ = ‖ξ‖ ^ α` and `vladimirovInvSymbol p n α ξ`, local constancy away from the origin, shellwise integrability of $\|y\|^{-\alpha - n}$ outside $B_p^n(\ell)$, and the exact spectral identity `integral_rieszKernel_sub_one`.
2. **Test-function operator and hypersingular integral representation**: `vladimirovTestFun p n α u` defined via $\mathcal{F}_p^{-1}(|\cdot|_p^\alpha \mathcal{F}_p u)$, pointwise hypersingular integral `vladimirovPointwise p n α f`, exact coincidence `vladimirovTestFun_eq_vladimirovPointwise`, exterior decay, and $L^1$ integrability.
3. **Lizorkin invariance and topological automorphism**: invariance of $\Phi(\mathbb{Q}_p^n)$ under $D^{\alpha, n}$, two-sided inverse `vladimirovInvTestFun`, and topological linear automorphism `vladimirovLizorkinCLE : LizorkinTestFunction p n ≃L[ℂ] LizorkinTestFunction p n`.

**Main declarations**

- `PadicAnalysis.vladimirovSymbol`, `PadicAnalysis.vladimirovInvSymbol`, `PadicAnalysis.integral_rieszKernel_sub_one`: radial symbol $|\xi|_p^\alpha$, inverse symbol, and truncated Riesz kernel spectral identity.
- `PadicAnalysis.vladimirovTestFun`, `PadicAnalysis.vladimirovPointwise`, `PadicAnalysis.vladimirovTestFun_eq_vladimirovPointwise`, `PadicAnalysis.vladimirovTestFun_eq_of_notMem_padicBall`, `PadicAnalysis.integrable_vladimirovTestFun`, `PadicAnalysis.padicFourier_vladimirovTestFun`: Vladimirov--Taibleson operator on $\mathcal{D}(\mathbb{Q}_p^n)$, hypersingular integral representation, exterior decay, and Fourier multiplier identity.
- `PadicAnalysis.vladimirovTestFun_mem_lizorkinSubmodule`, `PadicAnalysis.vladimirovInvTestFun`, `PadicAnalysis.vladimirovLizorkinCLE`: invariance of $\Phi(\mathbb{Q}_p^n)$ and topological automorphism.

**Literature-linked results**

- *theorem, exact match* — Semigroup composition law on Lizorkin test functions and pointwise equality of the Fourier multiplier D^{alpha,n} with the hypersingular integral. (23 declarations; Vladimirov 1988; Kochubei 1992; Albeverio, Khrennikov & Shelkovich 2006)

**Sources**: [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*; [Kochubei 1992](https://doi.org/10.1070/im1992v039n03abeh002247), *Parabolic equations over the field of p-adic numbers*; [Albeverio, Khrennikov & Shelkovich 2006](https://doi.org/10.1007/s00041-006-6014-0), *Harmonic Analysis in the p-Adic Lizorkin Spaces: Fractional Operators, Pseudo-Differential Equations, p-Adic Wavelets, Tauberian Theorems*


### Distributional Vladimirov--Taibleson Operator and Kochubei's Coincidence Lemma

`PaperLib.NumberTheory.PadicFourier.VladimirovDistrib` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicFourier/VladimirovDistrib.lean) · 11 public theorems · 2 definitions · 746 lines

This module extends the Vladimirov--Taibleson operator $D^{\alpha, n}$ ($\alpha > 0$) from `PaperLib.NumberTheory.PadicFourier.Vladimirov` to Lizorkin distributions $\Phi'(\mathbb{Q}_p^n)$ and bounded locally constant functions on $\mathbb{Q}_p^n = (\mathrm{Fin}\,n \to \mathbb{Q}_p)$:

1. **Bilinear symmetry on test functions**: `integral_vladimirovTestFun_mul` proving $\int (D^{\alpha, n} u)\,v\,d\mu_p^n = \int u\,(D^{\alpha, n} v)\,d\mu_p^n$ for $u, v \in \mathcal{D}(\mathbb{Q}_p^n)$.
2. **Distributional operator and Fourier intertwining**: continuous linear operator `vladimirovDistrib : LizorkinDistribution p n →L[ℂ] LizorkinDistribution p n`, compatibility with regular distributions of test functions `vladimirovDistrib_regularLizorkinDistrib_testFun`, and Fourier intertwining `lizorkinToPuncturedDistribInvFourier_vladimirovDistrib` with the multiplier operator `puncturedMulVladimirovSymbol` on $\Psi(\mathbb{Q}_p^n)$.
3. **Kochubei's coincidence lemma**: absolute convergence of the pointwise hypersingular integral `vladimirovPointwise p n α f` for every bounded locally constant function $f \colon \mathbb{Q}_p^n \to \mathbb{C}$, continuity and local integrability `locallyIntegrable_vladimirovPointwise`, and distributional coincidence `vladimirovDistrib_regularLizorkinDistrib` in $\Phi'(\mathbb{Q}_p^n)$.

**Main declarations**

- `PadicAnalysis.integral_vladimirovTestFun_mul`: symmetry of $D^{\alpha, n}$ on $\mathcal{D}(\mathbb{Q}_p^n)$.
- `PadicAnalysis.puncturedMulVladimirovSymbol`, `PadicAnalysis.vladimirovDistrib`, `PadicAnalysis.vladimirovDistrib_regularLizorkinDistrib_testFun`, `PadicAnalysis.lizorkinToPuncturedDistribInvFourier_vladimirovDistrib`: multiplication by $|\xi|_p^\alpha$ on $\Psi(\mathbb{Q}_p^n)$, distributional Vladimirov--Taibleson operator on $\Phi'(\mathbb{Q}_p^n)$, and Fourier intertwining.
- `PadicAnalysis.integrable_rieszKernel_mul_sub_of_isLocallyConstant`, `PadicAnalysis.continuous_vladimirovPointwise`, `PadicAnalysis.locallyIntegrable_vladimirovPointwise`, `PadicAnalysis.vladimirovDistrib_regularLizorkinDistrib`: Kochubei's coincidence lemma for bounded locally constant functions.
- `PadicAnalysis.vladimirovPointwise_const_zero_witness`, `PadicAnalysis.vladimirovDistrib_const_zero_witness`: concrete $2$-adic base-case witnesses.

**Literature-linked results**

- *theorem, exact match* — Bilinear self-adjointness on test functions and Kochubei's coincidence lemma identifying distributional and hypersingular D^{alpha,n} on bounded locally constant functions. (11 declarations; Kochubei 1992; Vladimirov 1988; Albeverio, Khrennikov & Shelkovich 2006)

**Sources**: [Zúñiga-Galindo 2016](https://doi.org/10.1007/978-3-319-46738-2), *Pseudodifferential Equations Over Non-Archimedean Spaces*; [Vladimirov, Volovich & Zelenov 1994](https://doi.org/10.1142/1581), *p-Adic Analysis and Mathematical Physics*; [Kochubei 1992](https://doi.org/10.1070/im1992v039n03abeh002247), *Parabolic equations over the field of p-adic numbers*; [Vladimirov 1988](https://doi.org/10.1070/rm1988v043n05abeh001924), *Generalized functions over the field of p-adic numbers*; [Albeverio, Khrennikov & Shelkovich 2006](https://doi.org/10.1007/s00041-006-6014-0), *Harmonic Analysis in the p-Adic Lizorkin Spaces: Fractional Operators, Pseudo-Differential Equations, p-Adic Wavelets, Tauberian Theorems*


