# Perrin Riou Syntomic Regulator

Area `PaperLib.NumberTheory.PerrinRiouSyntomicRegulator` of DeepMind's PaperLib: 5 modules, 271 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AmiceIwasawaAlgebra` | 88 | Cyclotomic Amice–Mellin Transform and Analytic Iwasawa Power-Series Algebras |
| `ColemanKubotaLeopoldt` | 42 | Coleman Logarithmic Regulator, Mazur Cyclotomic Reciprocity, and Gauss-Sum Twists |
| `CyclotomicWachFrobenius` | 64 | Tate Twists, Cartier Duality, and Cyclotomic Frobenius Inversion for Filtered $\varphi$-Modules |
| `KerPsiTwists` | 59 | Cyclotomic Differential Twists, $\Gamma$-Action, and Iwasawa Involution on |
| `TemperedDistributions` | 18 | Tempered $p$-Adic Distributions and the Amice–Vélu / Colmez Growth-Order Equivalence |

### Cyclotomic Amice–Mellin Transform and Analytic Iwasawa Power-Series Algebras

`PaperLib.NumberTheory.PerrinRiouSyntomicRegulator.AmiceIwasawaAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PerrinRiouSyntomicRegulator/AmiceIwasawaAlgebra.lean) · 88 public theorems · 13 definitions · 1,194 lines

This module develops logarithmic growth-order analytic power series on the open unit disc and the cyclotomic differential calculus on formal and bounded analytic power series over ultrametric fields (the companion module `TemperedDistributions` links these spaces to `TauCeti.LocallyAnalyticDistribution` via the Amice–Vélu / Colmez equivalence):

- `SyntomicRegulator.HasLogGrowthOrder`: logarithmic growth order $h$ on $K\llbracket X \rrbracket$, proving convergence on the open unit disc (`PowerSeries.OnOpenDisc`), submodule structure (`logGrowthSubmodule`), multiplicative growth-order grading under Cauchy products in ultrametric fields, the bounded Iwasawa algebra `boundedSeriesSubalgebra`, and sharp order-$1$ growth of $\log(1 + X)$ over $\mathbb{Q}_p$.
- Cyclotomic Frobenius $\varphi(f)(X) = f((1+X)^p - 1)$ (`frobSeries`), $\Gamma$-action $\sigma_\gamma(f)(X) = f((1+X)^\gamma - 1)$ (`gammaActSeries`), logarithmic coordinate isomorphism `expCoordEquiv` conjugating $\partial = (1+X)\frac{d}{dX}$ to $\frac{d}{dt}$, the Mellin–Euler operator $\nabla = \log(1+X)\,\partial$ (`mellinNabla`) and Perrin-Riou differential product $\Delta_h = \prod_{i=0}^{h-1} (\nabla - i) = \log(1+X)^h \partial^h$ (`mellinDelta`), together with $\psi$ left-inverse to $\varphi$ and Mellin projection onto $(\cdot)^{\psi = 0}$ over both $\mathbb{Z}_p\llbracket X \rrbracket$ and $\Lambda_{\mathbb{Q}_p} = \mathcal{H}_0(\mathbb{Q}_p)$.

**Public declarations** (extracted from source; the module docstring lists none)

`HasLogGrowthOrder`, `hasLogGrowthOrder_def`, `hasLogGrowthOrder_iff`, `HasLogGrowthOrder.mono`, `hasLogGrowthOrder_zero`, `hasLogGrowthOrder_C`, `hasLogGrowthOrder_one`, `hasLogGrowthOrder_X`, `hasLogGrowthOrder_monomial`, `HasLogGrowthOrder.add`, `HasLogGrowthOrder.neg`, `HasLogGrowthOrder.sub`, `HasLogGrowthOrder.smul`, `HasLogGrowthOrder.mul`, `HasLogGrowthOrder.pow`, `HasLogGrowthOrder.onOpenDisc`, `hasLogGrowthOrder_zero_iff_bddAbove`, `logGrowthSubmodule`, `mem_logGrowthSubmodule_iff`, `boundedSeriesSubalgebra`, `mem_boundedSeriesSubalgebra_iff`, `HasLogGrowthOrder.mahlerDerivation`, `HasLogGrowthOrder.iterate_mahlerDerivation`, `padic_norm_natCast_le_one`, `hasLogGrowthOrder_zero_map_padicInt`, `hasLogGrowthOrder_one_log_padic`, `not_hasLogGrowthOrder_zero_log_padic`, `hasSubst_frobParam`, `frobSeries`, `frobSeries_def`, `frobSeries_X`, `frobSeries_one_add_X`, `constantCoeff_frobSeries`, `map_frobSeries`, `gammaActSeries`, `gammaActSeries_def`, `gammaActSeries_X`, `gammaActSeries_one_add_X`, `gammaActSeries_natCast`, `mahlerDerivation_binomialSeries` …

**Literature-linked results**

- *theorem, close match* — Growth-order filtrations, Frobenius and psi operator identities, and cyclotomic differential calculus on analytic Iwasawa power-series algebras. (88 declarations; Perrin-Riou 1994; Colmez 1998; Perrin-Riou 2000)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Perrin-Riou 1994](https://doi.org/10.1007/bf01231755), *Théorie d'Iwasawa des représentations p-adiques sur un corps local*; [Colmez 1998](https://doi.org/10.2307/121003), *Theorie d'Iwasawa des Representations de de Rham d'un Corps Local*; [Perrin-Riou 2000](https://openalex.org/W1503661441), *p-adic L-Functions and p-adic Representations*


### Coleman Logarithmic Regulator, Mazur Cyclotomic Reciprocity, and Gauss-Sum Twists

`PaperLib.NumberTheory.PerrinRiouSyntomicRegulator.ColemanKubotaLeopoldt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PerrinRiouSyntomicRegulator/ColemanKubotaLeopoldt.lean) · 42 public theorems · 7 definitions · 904 lines

Flags: 1 formalization caveat

This module develops the Coleman logarithmic regulator and Coates–Wiles homomorphisms, proves self-contained Bernoulli / Kubota–Leopoldt $p$-adic $L$-value reciprocity on Mazur's cyclotomic unit $g_c(X) = ((1 + X)^c - 1)/X$, and establishes the finite-character Gauss-sum twist theorem and general-modulus Gauss-sum inversion:

- **Coleman logarithmic regulator and Coates–Wiles homomorphisms**: for formal power series $g \in \mathbb{Q}_p\llbracket X \rrbracket$ with $g(0) \neq 0$, the Coleman logarithm `colemanLogSeries g` $= \log(g / g(0))$, the Coates–Wiles homomorphisms $\delta_k(g) = \partial^k(\log(g/g(0)))|_{X=0}$ (`coatesWilesHom`), and the Frobenius-corrected operator `colemanBigLog p g` $= (1 - p^{-1}\varphi)\log(g/g(0))$ are multiplicative homomorphisms whose evaluation at $X = 0$ introduces the Euler factor $(1 - p^{k-1})$.
- **Mazur cyclotomic unit and Bernoulli / Kubota–Leopoldt reciprocity**: for any unit $c \in \mathbb{Z}_p^\times$, the integral power series `mazurCyclotomicUnit c` $= ((1 + X)^c - 1)/X \in \mathbb{Z}_p\llbracket X \rrbracket^\times$ satisfies under logarithmic coordinates $t \frac{d}{dt}\Phi_{\exp}(\log(g_c/c)) = B'(c t) - B'(t)$, yielding $\delta_1(g_c) = (c-1)/2$, $\delta_k(g_c) = (c^k - 1) B_k / k$ for all $k \ge 2$, $(\partial \widetilde{\log}(g_c))(0) = 0$, and $(\partial^k \widetilde{\log}(g_c))(0) = (1 - p^{k-1})(c^k - 1) B_k / k$ for all $k \ge 2$.
- **Finite-character Gauss-sum twist and inversion**: for any primitive $N$-th root of unity $\zeta$ in a commutative ring $L$ and Dirichlet character $\eta \bmod N$, the Gauss-twisted root sum (`gaussTwistSum`) satisfies the exact Dirac/binomial moment identity with factor $\tau(\eta^{-1}, \psi_\zeta)$, together with general-modulus Gauss-sum inversion $\tau(\chi, e)\tau(\chi^{-1}, e^{-1}) = N$ for primitive characters over any integral domain $L$.

**Public declarations** (extracted from source; the module docstring lists none)

`colemanLogSeries`, `colemanLogSeries_def`, `colemanLogSeries_eq_logOf`, `constantCoeff_colemanLogSeries`, `mahlerDerivation_colemanLogSeries`, `colemanLogSeries_mul`, `coatesWilesHom`, `coatesWilesHom_def`, `coatesWilesHom_zero`, `coatesWilesHom_mul`, `colemanBigLog`, `colemanBigLog_def`, `constantCoeff_iterate_mahlerDerivation_colemanBigLog`, `constantCoeff_iterate_mahlerDerivation_colemanBigLog_of_pos`, `mazurCyclotomicUnit`, `coeff_mazurCyclotomicUnit`, `constantCoeff_mazurCyclotomicUnit`, `mul_X_mazurCyclotomicUnit`, `isUnit_mazurCyclotomicUnit`, `X_mul_derivative_expCoordEquiv_colemanLogSeries_mazurCyclotomicUnit`, `coatesWilesHom_one_mazurCyclotomicUnit`, `coatesWilesHom_mazurCyclotomicUnit`, `colemanBigLog_mazurCyclotomicUnit_value`, `colemanBigLog_mazurCyclotomicUnit_one`, `colemanBigLog_mazurCyclotomicUnit_two`, `colemanBigLog_mazurCyclotomicUnit_two_witness`, `rootAddChar`, `rootAddChar_apply`, `rootAddChar_natCast`, `rootAddChar_isPrimitive`, `gaussTwistSum`, `gaussTwistSum_def`, `gaussTwistSum_add`, `gaussTwistSum_sum`, `gaussTwistSum_pow_root`, `gaussTwistSum_pow_root_of_isPrimitive`, `polyMahlerDeriv`, `polyMahlerDeriv_apply`, `coe_polyMahlerDeriv`, `coe_iterate_polyMahlerDeriv` …

**Literature-linked results**

- *theorem, close match* — Bernoulli and Kubota-Leopoldt p-adic L-value interpolation of cyclotomic Coleman series, Mazur cyclotomic reciprocity, and Gauss-sum twist formulas. (42 declarations; Coleman 1979; Coates & Wiles 1977; Perrin-Riou 1994)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Coleman 1979](https://doi.org/10.1007/bf01390028), *Division values in local fields*; [Coates & Wiles 1977](https://doi.org/10.1007/bf01402975), *On the conjecture of Birch and Swinnerton-Dyer*; [Perrin-Riou 1994](https://doi.org/10.1007/bf01231755), *Théorie d'Iwasawa des représentations p-adiques sur un corps local*


### Tate Twists, Cartier Duality, and Cyclotomic Frobenius Inversion for Filtered $\varphi$-Modules

`PaperLib.NumberTheory.PerrinRiouSyntomicRegulator.CyclotomicWachFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PerrinRiouSyntomicRegulator/CyclotomicWachFrobenius.lean) · 64 public theorems · 24 definitions · 1,458 lines

Under standard Lean axioms, this module develops Tate twists, Cartier-Tate duality, canonical crystalline filtered $\varphi$-modules, cyclotomic power-series extensions $D \otimes_K K\llbracket X \rrbracket$, Perrin-Riou Euler factors, and formal inversion of $1 - \Phi$:

- **Tate twists and Cartier duality**: `tateTwist` ($M(k)$), exact Newton and Hodge endpoint shifts, weak admissibility invariance (`tateTwist_isWeaklyAdmissible_iff`), and `tateDualPhiModule` ($D^*(1)$) on `Module.Dual K D` preserving crystallinity and obeying the exact Frobenius pairing law.
- **Canonical explicit crystalline modules**: the rank-one Tate module `tatePhiModule` ($\mathbb{Q}_p(k)$) and the rank-two unramified crystalline module `rankTwoUnramifiedPhiModule` with non-split Hodge filtration, stable-line classification, and weak admissibility criterion.
- **Cyclotomic analytic modules and differential twists**: `cyclotomicFrob`, `cyclotomicGammaAct`, `cyclotomicPartial`, `cyclotomicNabla`, `cyclotomicDelta`, `cyclotomicExpCoord`, `cyclotomicEvalZero`, `cyclotomicLogCoeff`, and bounded operators `cyclotomicFrobBounded`, `cyclotomicPsiBounded`, `cyclotomicMellinProjBounded`, proving $\Psi \circ \Phi = \mathrm{id}$, $\partial^k \circ \Phi_{M(k)} = \Phi_M \circ \partial^k$, and Taylor extraction.
- **Euler factors and formal $(1 - \Phi)^{-1}$**: `eulerFactorPos`, `eulerFactorDual`, `perrinRiouEulerOp` with eigenvector evaluation and exact adjoint-inverse duality (`tateDualPhiModule_eulerOp_adjoint`), plus `oneSubFrobInv` with existence, uniqueness, $\Gamma$-equivariance, and $\nabla - h$ compatibility on $\Delta_h$.

**Public declarations** (extracted from source; the module docstring lists none)

`tateTwist`, `tateTwist_frobenius_apply`, `tateTwist_frobenius_symm_apply`, `tateTwist_monodromy`, `tateTwist_filtration_apply`, `tateTwist_isCrystalline`, `tateTwist_zero`, `tateTwist_add`, `tateTwist_isPhiNStable_iff`, `tateTwist_newtonEndpoint`, `tateTwist_hodgeEndpoint`, `tateTwist_isWeaklyAdmissible_iff`, `tateDualPhiModule`, `tateDualPhiModule_frobenius_apply`, `tateDualPhiModule_frobenius_symm_apply`, `tateDualPhiModule_pairing_frobenius`, `tateDualPhiModule_isCrystalline`, `tatePhiModule`, `tatePhiModule_isCrystalline`, `tatePhiModule_frobenius_apply`, `tatePhiModule_isWeaklyAdmissible`, `rankTwoUnramifiedPhiModule`, `rankTwoUnramifiedPhiModule_isCrystalline`, `rankTwoUnramifiedPhiModule_frobenius_apply`, `rankTwoUnramifiedPhiModule_hodgeEndpoint`, `rankTwoUnramifiedPhiModule_newtonEndpoint`, `rankTwoUnramifiedPhiModule_proper_stable_lines`, `rankTwoUnramifiedPhiModule_isWeaklyAdmissible`, `cyclotomicFrob`, `cyclotomicFrob_tmul`, `cyclotomicGammaAct`, `cyclotomicGammaAct_tmul`, `cyclotomicPartial`, `cyclotomicPartial_tmul`, `cyclotomicNabla`, `cyclotomicNabla_tmul`, `cyclotomicDelta`, `cyclotomicDelta_tmul`, `cyclotomicExpCoord`, `cyclotomicExpCoord_tmul` …

**Literature-linked results**

- *theorem, close match* — Cartier-Tate duality isomorphisms, slope/admissibility properties, and cyclotomic Frobenius inversion on filtered phi-modules. (64 declarations; Perrin-Riou 1994; Cherbonnier & Colmez 1999; Colmez 1998)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Perrin-Riou 2000](https://openalex.org/W1503661441), *p-adic L-Functions and p-adic Representations*; [Perrin-Riou 1994](https://doi.org/10.1007/bf01231755), *Théorie d'Iwasawa des représentations p-adiques sur un corps local*; [Cherbonnier & Colmez 1999](https://doi.org/10.1090/s0894-0347-99-00281-7), *Théorie d'Iwasawa des représentations p-adiques d'un corps local*; [Bloch & Kato 2007](https://doi.org/10.1007/978-0-8176-4574-8_9), *L-Functions and Tamagawa Numbers of Motives*; [Colmez 1998](https://doi.org/10.2307/121003), *Theorie d'Iwasawa des Representations de de Rham d'un Corps Local*


### Cyclotomic Differential Twists, $\Gamma$-Action, and Iwasawa Involution on

`PaperLib.NumberTheory.PerrinRiouSyntomicRegulator.KerPsiTwists` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PerrinRiouSyntomicRegulator/KerPsiTwists.lean) · 59 public theorems · 17 definitions · 1,222 lines

$\Lambda_{\mathbb{Q}_p}^{\psi = 0}$

**Public declarations** (extracted from source; the module docstring lists none)

`unitsZPowCharacter`, `unitsZPowCharacter_apply`, `unitsZPowCharacter_ofNat`, `unitsZPowCharacter_zero`, `kerPsiBounded`, `mem_kerPsiBounded_iff`, `kerPsiBounded_ext`, `mahlerDerivationBounded`, `coe_mahlerDerivationBounded`, `psiSeriesBounded_mahlerDerivationBounded`, `ofUnitsMeasureKerPsi`, `coe_ofUnitsMeasureKerPsi`, `ofUnitsMeasureKerPsi_smul`, `ofUnitsMeasureKerPsi_injective`, `exists_pow_smul_eq_ofUnitsMeasureKerPsi`, `liftUnitsMeasureEndo`, `liftUnitsMeasureEndo_eq_of_scale`, `liftUnitsMeasureEndo_ofUnitsMeasureKerPsi`, `liftUnitsMeasureEndo_id`, `liftUnitsMeasureEndo_comp`, `liftUnitsMeasureEndo_smul`, `partialUnitsMeasure`, `invPartialUnitsMeasure`, `partialUnitsMeasure_apply`, `invPartialUnitsMeasure_apply`, `partialUnitsMeasure_comp_invPartialUnitsMeasure`, `invPartialUnitsMeasure_comp_partialUnitsMeasure`, `partialKerPsi`, `coe_partialKerPsi`, `partialKerPsi_ofUnitsMeasureKerPsi`, `partialKerPsi_eq_liftUnitsMeasureEndo`, `invPartialKerPsi`, `invPartialKerPsi_ofUnitsMeasureKerPsi`, `partial_comp_invPartialKerPsi`, `invPartialKerPsi_comp_partial`, `partialEquivKerPsi`, `partialEquivKerPsi_apply`, `partialEquivKerPsi_symm_apply`, `zpowPartialKerPsi`, `zpowPartialKerPsi_zero` …

**Literature-linked results**

- *theorem, close match* — Bijectivity of cyclotomic differential twists on ker(psi), commutation relations with the Gamma-action, and Iwasawa involution identities. (59 declarations; Perrin-Riou 1994; Colmez 1998)

**Sources**: [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Perrin-Riou 1994](https://doi.org/10.1007/bf01231755), *Théorie d'Iwasawa des représentations p-adiques sur un corps local*; [Colmez 1998](https://doi.org/10.2307/121003), *Theorie d'Iwasawa des Representations de de Rham d'un Corps Local*


### Tempered $p$-Adic Distributions and the Amice–Vélu / Colmez Growth-Order Equivalence

`PaperLib.NumberTheory.PerrinRiouSyntomicRegulator.TemperedDistributions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PerrinRiouSyntomicRegulator/TemperedDistributions.lean) · 18 public theorems · 7 definitions · 560 lines

This module develops tempered locally analytic $p$-adic distributions $\mathcal{D}_h(\mathbb{Z}_p, K)$ of growth order $h \in \mathbb{R}$ on the canonical carrier `TauCeti.LocallyAnalyticDistribution p K`:

- `SyntomicRegulator.temperedDistSubmodule`: the $K$-submodule of locally analytic distributions satisfying stage-seminorm growth $\|\mu\|_m \le C (p^m)^h$, monotone in $h$.
- `SyntomicRegulator.mem_temperedDistSubmodule_iff_hasLogGrowthOrder` and `SyntomicRegulator.temperedDistAmiceEquiv`: the genuine Amice–Vélu / Colmez equivalence identifying $\mathcal{D}_h(\mathbb{Z}_p, K)$ with logarithmic growth-order analytic series $\mathcal{H}_h(K)$ for every $h \ge 0$ via `gaussNorm_amiceRadius_le_stageSeminorm` and `stageSeminorm_le_mul_gaussNorm_amiceRadius_succ`.
- `SyntomicRegulator.distConv`, `SyntomicRegulator.stageSeminorm_distConv_le`, and `SyntomicRegulator.temperedDistConv`: bilinear convolution on locally analytic distributions, stage-seminorm submultiplicativity $\|\mu * \nu\|_m \le \|\mu\|_m \|\nu\|_m$, and the graded convolution pairing $\mathcal{D}_{h_1} \times \mathcal{D}_{h_2} \to \mathcal{D}_{h_1 + h_2}$.
- `SyntomicRegulator.ofMeasureTempered`, `SyntomicRegulator.ofPadicMeasureTempered`, and `SyntomicRegulator.ofPadicUnitsMeasureTempered`: canonical injective embeddings of $D(\mathbb{Z}_p, K)$, $D(\mathbb{Z}_p, \mathbb{Z}_p)$, and $D(\mathbb{Z}_p^\times, \mathbb{Z}_p)$ into $\mathcal{D}_0(\mathbb{Z}_p, K)$, together with the sharpness witness `exists_temperedDist_order_one_not_order_zero` realizing $\log(1 + X) \in \mathcal{D}_1 \setminus \mathcal{D}_0$ outside the range of continuous measures.

**Public declarations** (extracted from source; the module docstring lists none)

`temperedDistSubmodule`, `mem_temperedDistSubmodule_iff`, `temperedDistSubmodule_mono`, `mem_temperedDistSubmodule_iff_hasLogGrowthOrder`, `temperedDistAmiceEquiv`, `coe_temperedDistAmiceEquiv`, `amiceTransform_temperedDistAmiceEquiv_symm`, `distConv`, `amiceTransform_distConv`, `stageSeminorm_distConv_le`, `distConv_mem_temperedDistSubmodule`, `temperedDistConv`, `coe_temperedDistConv`, `ofMeasure_mem_temperedDistSubmodule_zero`, `ofMeasureTempered`, `coe_ofMeasureTempered`, `ofMeasureTempered_injective`, `ofPadicMeasureTempered`, `ofPadicMeasureTempered_smul`, `amiceTransform_ofPadicMeasureTempered`, `ofPadicMeasureTempered_injective`, `ofPadicUnitsMeasureTempered`, `amiceTransform_ofPadicUnitsMeasureTempered`, `ofPadicUnitsMeasureTempered_injective`, `exists_temperedDist_order_one_not_order_zero`

**Literature-linked results**

- *theorem, exact match* — Amice-Velu-Colmez isomorphism identifying tempered distributions of order h on Z_p with analytic power series of logarithmic growth order h on the open unit disc. (18 declarations; Perrin-Riou 1994; Colmez 1998; Perrin-Riou 2000)

**Sources**: [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Perrin-Riou 1994](https://doi.org/10.1007/bf01231755), *Théorie d'Iwasawa des représentations p-adiques sur un corps local*; [Colmez 1998](https://doi.org/10.2307/121003), *Theorie d'Iwasawa des Representations de de Rham d'un Corps Local*; [Perrin-Riou 2000](https://openalex.org/W1503661441), *p-adic L-Functions and p-adic Representations*


