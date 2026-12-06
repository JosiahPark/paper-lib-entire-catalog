# Padic Interpolation

Area `PaperLib.NumberTheory.PadicInterpolation` of DeepMind's PaperLib: 7 modules, 254 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EpsAnalytic` | 97 | `ε`-Analytic Functions on `ℤ_[p]` and Mahler Operator Polynomials |
| `HasseOverconvergence` | 8 | Hasse-Invariant Overconvergence |
| `NilpotentDerivation` | 64 | Nilpotent Derivations on Restricted Power Series Balls |
| `NilpotentDerivationAction` | 12 | `ε`-Analytic Actions and Sharpness for Nilpotent Derivations |
| `OperatorAction` | 46 | Continuous, `ε`-Analytic, and Locally Analytic Operator Actions |
| `OverconvergentAction` | 16 | Overconvergence of `p`-Adic Operator Actions Along Banach Chains |
| `UnitProdValuation` | 11 | Unit-Product Valuation Estimates |

### `ε`-Analytic Functions on `ℤ_[p]` and Mahler Operator Polynomials

`PaperLib.NumberTheory.PadicInterpolation.EpsAnalytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/EpsAnalytic.lean) · 97 public theorems · 14 definitions · 1,398 lines

This module develops Mahler operator polynomials `ContinuousLinearMap.mahlerPoly`, the `ε`-analytic predicate `PadicInt.IsEpsAnalytic`, Amice's equivalence with locally analytic functions, and the ultrametric Banach `R`-algebra `PadicInt.EpsAnalytic p ε R`.

**Main declarations**

- `ContinuousLinearMap.mahlerPoly`: Mahler operator polynomials `f_k(T)`, product identity `mahlerPoly_comp_mahlerPoly`, and shift formulas `mahlerPoly_add_algebraMap` and `mahlerPoly_sub_intCast`.
- `PadicInt.idContinuousMap`, `PadicInt.IsEpsAnalytic`: canonical inclusion `ℤ_[p] → R` and the `ε`-analytic decay predicate on `C(ℤ_[p], E)`.
- `PadicInt.isLocallyAnalytic_iff_exists_isEpsAnalytic`: Amice equivalence with locally analytic functions.
- `PadicInt.EpsAnalytic`: ultrametric Banach `R`-algebra of `ε`-analytic functions with Mahler basis `mahlerBasis`, coordinate `idFun`, polynomial embedding `ofPolynomial`, restriction `mono`, dilation `compMul`, and `ε = 0` identification `ofContinuousMapZero` / `toContinuousMapZero`.
- Nontrivial witnesses on `ℚ_[p]` (`isEpsAnalytic_idContinuousMap_padic`, `exists_not_isEpsAnalytic_padic`).

**Literature-linked results**

- *theorem, exact match* — Vandermonde-Mahler product identities, Banach algebra completeness of EpsAnalytic, and Amice's characterization of locally analytic functions on Z_p. (97 declarations; Amice 1964; Mahler 1958; Schneider & Teitelbaum 2001)

**Sources**: [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Amice 1964](https://doi.org/10.24033/bsmf.1606), *Interpolation p-adique*; [Mahler 1958](https://doi.org/10.1515/crll.1958.199.23), *An Interpolation Series for Continuous Functions of a p-adic Variable*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL2*


### Hasse-Invariant Overconvergence

`PaperLib.NumberTheory.PadicInterpolation.HasseOverconvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/HasseOverconvergence.lean) · 8 public theorems · 1 definitions · 467 lines

This module develops two reusable $p$-adic overconvergence tools:

1. **Hasse-kernel annihilation**: if $R / (\pi)$ is Noetherian, multiplication by $\varphi(\pi)$ on $S$ is injective, and $\ker(R/(\pi) \to S/(\varphi(\pi)))$ is $h$-power torsion, then a uniform power $h^{k M}$ kills $\ker(R/(\pi^k) \to S/(\varphi(\pi)^k))$ for every $k \in \mathbb{N}$ (with an `IsLocalization.Away` specialization).
2. **Banach Hasse-interpolation**: for a family of ultrametric submultiplicative seminorms with lattice-gauge bounds and $\|h^{-1}\|_s \to 1$, bounds on $\|x\|_\infty$ and $\|x\|_r$ interpolate to $\|x\|_s \le p^{c - \delta k}$ for any $\delta < 1$.

**Main declarations**

- `Padic.exists_hasse_pow_mul_mem_pow_span`, `Padic.exists_hasse_pow_mul_mem_pow_span_of_isLocalization_away`.
- `Padic.unitBallSubring`, `Padic.unitBallSubring_def`, `Padic.mem_unitBallSubring_iff`, `Padic.exists_seminorm_le_of_seminorm_infty_le`, `Padic.exists_seminorm_le_of_seminorm_infty_le_of_tendsto`.
- `Padic.exists_hasse_pow_mul_mem_pow_span_padicInt_poly_witness`, `Padic.unitBallSubring_padic_witness`.

**Literature-linked results**

- *theorem, close match* — Uniform h^{kM} kernel annihilation across mod-pi^k towers and ultrametric Banach seminorm interpolation for overconvergent families. (8 declarations; Coleman 1997; Berger 2002)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Coleman 1997](https://doi.org/10.1007/s002220050127), *P-adic Banach spaces and families of modular forms*; [Berger 2002](https://doi.org/10.1007/s002220100202), *Représentations p-adiques et équations différentielles*


### Nilpotent Derivations on Restricted Power Series Balls

`PaperLib.NumberTheory.PadicInterpolation.NilpotentDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/NilpotentDerivation.lean) · 64 public theorems · 17 definitions · 1,233 lines

This module constructs the restricted power series polyball algebras `PolyBall p m S = S⟨X/p^m, Y/p^m, Z/p^m⟩` over an ultrametric commutative Banach algebra `S`, their radius-shrinking transitions, their filtered colimit `PolyBallColimit`, the isometric rescaling equivalence to the unit polyball `PolyBall p 0 S`, and the upper-triangular nilpotent derivation `∇_θ = θ + X_1 ∂_{X_0}`. We establish the exact Mahler polynomial formula in both subset-product and maximal-contiguous-block forms, and deduce polyradius independence of Gauss norms and operator norms of `mahlerPoly p (nilpDeriv p m θ) k`.

**Main declarations**

- `Padic.polyBallRadius`, `Padic.PolyBall`, `Padic.polyBallVar`, `Padic.polyBallMonomial`, `Padic.polyBallNormMonomial`, `Padic.polyBallRestrict`, `Padic.PolyBallColimit`: restricted power series polyballs on `MvPowerSeries.IsRestricted.subring`, radius-shrinking transitions, and filtered colimit.
- `Padic.polyBallRescaleEquiv`, `Padic.isometry_polyBallRescaleEquiv`, `Padic.polyBallRescaleEquiv_eq_restrictedRescaleEquiv`: isometric `S`-algebra equivalence from `PolyBall p m S` to `PolyBall p 0 S`.
- `Padic.nilpDeriv`, `Padic.nilpDeriv_mul`, `Padic.nilpDerivColimit`: the continuous nilpotent derivation `θ + X_1 ∂_{X_0}`, its Leibniz rule, transition commutation, and colimit lift.
- `Padic.maximalBlocks`, `Padic.nilpSubsetOp`, `Padic.nilpBlockOp`, `Padic.mahlerPoly_nilpDeriv_monomial`, `Padic.mahlerPoly_nilpDeriv_monomial_blocks`, `Padic.mahlerPoly_nilpDeriv_normMonomial_blocks`: exact Mahler polynomial formulas.
- `Padic.norm_mahlerPoly_nilpDeriv_eq`, `Padic.norm_mahlerPoly_nilpDeriv_normMonomial_eq`: polyradius independence of operator norms and normalized-monomial Gauss norms.

**Literature-linked results**

- *theorem, close match* — Isometric unit-polyball rescaling and exact Mahler polynomial expansion of the derivation nabla_theta = theta + X_1 d/dX_0. (64 declarations; Poonen 2014; Hansel 1986; Amice 1964)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Poonen 2014](https://doi.org/10.1112/blms/bdu010), *p-adic interpolation of iterates*; [Hansel 1986](https://doi.org/10.1016/0304-3975(86)90168-4), *Une démonstration simple du théorème de Skolem-Mahler-Lech*; [Amice 1964](https://doi.org/10.24033/bsmf.1606), *Interpolation p-adique*


### `ε`-Analytic Actions and Sharpness for Nilpotent Derivations

`PaperLib.NumberTheory.PadicInterpolation.NilpotentDerivationAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/NilpotentDerivationAction.lean) · 12 public theorems · 1 definitions · 1,099 lines

This module proves the sharp fixed-ball and radius-shrinking `ε`-analytic extension theorem for the nilpotent upper-triangular derivation `∇_θ = θ + X_1 ∂_{X_0}` on the restricted power series polyballs `PolyBall p m S`, together with unique locally analytic assembly on the filtered colimit `PolyBallColimit`, and the sharpness counterexample on `PolyBall p m ℚ_[p]` showing that `∇_0` fails to extend to an `ε`-analytic action on any fixed ball for `0 < ε < 1 / p`.

**Main declarations**

- `Padic.norm_mahlerPoly_nilpDeriv_le`, `Padic.hasEpsAnalyticAction_nilpDeriv_of_norm_le_one`, `Padic.hasEpsAnalyticAction_nilpDeriv_of_hasContinuousAction`: sharp fixed-ball Mahler norm bounds and `ε`-analytic extensions for `nilpDeriv p m θ`.
- `Padic.norm_polyBallRestrict_comp_mahlerPoly_nilpDeriv_le`, `Padic.existsUnique_stageAction_nilpDeriv`, `Padic.existsUnique_colimit_locallyAnalyticAction_nilpDeriv`: arbitrary-`ε` radius-shrinking stagewise extensions and unique locally analytic action on `PolyBallColimit`.
- `Padic.unbounded_weighted_norm_mahlerPoly_nilpDeriv_zero`, `Padic.not_hasEpsAnalyticAction_nilpDeriv_zero`, `Padic.not_hasLocallyAnalyticAction_nilpDeriv_zero`: sharpness counterexample on `PolyBall p m ℚ_[p]`.
- `Padic.nontrivial_polyBall_padic`, `Padic.hasEpsAnalyticAction_nilpDeriv_zero_padic`, `Padic.not_hasEpsAnalyticAction_nilpDeriv_zero_half_inv_p`: nontrivial positive and negative witnesses on `PolyBall p m ℚ_[p]`.

**Literature-linked results**

- *theorem, close match* — Radius-shrinking epsilon-analytic extension of nabla_theta, unique locally analytic colimit action on PolyBallColimit, and sharpness failure on a fixed polyball. (12 declarations; Poonen 2014; Amice 1964; Schneider & Teitelbaum 2001)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Poonen 2014](https://doi.org/10.1112/blms/bdu010), *p-adic interpolation of iterates*; [Amice 1964](https://doi.org/10.24033/bsmf.1606), *Interpolation p-adique*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL2*


### Continuous, `ε`-Analytic, and Locally Analytic Operator Actions

`PaperLib.NumberTheory.PadicInterpolation.OperatorAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/OperatorAction.lean) · 46 public theorems · 7 definitions · 1,382 lines

This module characterizes continuous, `ε`-analytic, and locally analytic actions of `p`-adic function algebras on Banach modules over Tate rings, establishes their Mahler series expansions, uniqueness, intertwining propagation under `compMul`, colimit uniqueness on filtered direct limits, truncated Legendre valuation bounds for multinomial coefficients, and perturbation stability under `p ^ N • T₂`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ContinuousLinearMap.HasContinuousAction`, `PaperLib.ContinuousLinearMap.HasEpsAnalyticAction`, `PaperLib.ContinuousLinearMap.HasLocallyAnalyticAction`: predicates asserting that an operator extends to a continuous algebra action of `C(ℤ_[p], R)`, `PadicInt.EpsAnalytic p ε R`, or the compatible system over all `ε > 0`.
- `PaperLib.ContinuousLinearMap.epsAnalyticAction_hasSum`, `PaperLib.ContinuousLinearMap.epsAnalyticAction_eq_tsum`, `PaperLib.ContinuousLinearMap.epsAnalyticAction_unique`, `PaperLib.ContinuousLinearMap.continuousAction_hasSum`, `PaperLib.ContinuousLinearMap.continuousAction_eq_tsum`, `PaperLib.ContinuousLinearMap.continuousAction_unique`: Mahler series expansions and uniqueness.
- `PaperLib.ContinuousLinearMap.epsAnalyticAction_comp_eq_comp_compMul`, `PaperLib.ContinuousLinearMap.comp_epsAnalyticAction_eq_compMul_comp`: intertwining propagation under dilation `compMul`.
- `PaperLib.ContinuousLinearMap.hasEpsAnalyticAction_iff`, `PaperLib.ContinuousLinearMap.hasContinuousAction_iff`, `PaperLib.ContinuousLinearMap.hasLocallyAnalyticAction_iff`: Mahler polynomial growth characterizations.
- `PaperLib.PadicInt.directLimit_epsAnalytic_eq_of_ofPolynomial`, `PaperLib.PadicInt.directLimit_epsAnalyticAction_stage_unique`, `PaperLib.PadicInt.directLimit_epsAnalyticAction_unique`, `PaperLib.PadicInt.directLimit_locallyAnalyticAction_unique`: colimit uniqueness for filtered direct limits of Hausdorff topological modules.
- `PaperLib.Padic.padicTruncVal`, `PaperLib.Padic.multiplicity_factorial_eq_padicTruncVal_add`, `PaperLib.Padic.multiplicity_factorial_le_padicTruncVal_add_div`, `PaperLib.Padic.padicTruncVal_sum_le`, `PaperLib.Padic.multiplicity_multinomial_add`, `PaperLib.Padic.multiplicity_multinomial_le`, `PaperLib.Padic.multiplicity_factorial_sub_sum_sub_le`: truncated Legendre valuation and `p`-adic valuation bounds for multinomial coefficients and factorial quotients.
- `PaperLib.ContinuousLinearMap.HasLocallyAnalyticAction.hasEpsAnalyticAction_add_pow_p_smul`: perturbation stability of locally analytic actions under `T₁ + (p : R) ^ N • T₂` for `‖T₂‖ ≤ 1`.
- Nontrivial witnesses on `ℚ_[p]` (`PaperLib.ContinuousLinearMap.hasContinuousAction_id_padic`, `PaperLib.ContinuousLinearMap.not_hasLocallyAnalyticAction_inv_p_smul_padic`, `PaperLib.ContinuousLinearMap.not_hasContinuousAction_inv_p_smul_padic`).

**Literature-linked results**

- *theorem, close match* — Mahler-polynomial norm characterizations, uniqueness on direct limits, p^N perturbation stability, and separating Q_p witnesses. (33 declarations; Amice 1964; Mahler 1958; Schneider & Teitelbaum 2001)
- *theorem, close match* — Truncated Legendre p-adic factorial bounds and subadditive multinomial valuation estimates. (13 declarations; Robert 2000)

**Sources**: [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Amice 1964](https://doi.org/10.24033/bsmf.1606), *Interpolation p-adique*; [Mahler 1958](https://doi.org/10.1515/crll.1958.199.23), *An Interpolation Series for Continuous Functions of a p-adic Variable*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL2*


### Overconvergence of `p`-Adic Operator Actions Along Banach Chains

`PaperLib.NumberTheory.PadicInterpolation.OverconvergentAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/OverconvergentAction.lean) · 16 public theorems · 1 definitions · 1,134 lines

This module develops stagewise `ε`-analytic operator extensions and propagates `ε`-analytic actions from a limit ultrametric Banach space back to finite stages along a chain of ultrametric Banach modules satisfying a norm-interpolation or continuous logarithmic-convexity inequality.

**Main declarations**

- `ContinuousLinearMap.stageEpsAnalyticAction`: unique continuous `R`-linear stage action `PadicInt.EpsAnalytic p ε R →L[R] (V →L[R] W)` extending polynomial evaluation when `p ^ (-k * ε) * ‖ι ∘ mahlerPoly p T k‖` is uniformly bounded.
- `ContinuousLinearMap.exists_tendsto_mahlerPoly_of_banachChain`, `ContinuousLinearMap.existsUnique_stageEpsAnalyticAction_of_banachChain`: overconvergence of Mahler decay and unique stagewise `γ`-analytic extensions (`γ > ε`) along Banach chains with norm interpolation, without requiring injectivity of the transition maps.
- `ContinuousLinearMap.exists_directLimit_epsAnalyticAction_of_banachChain`, `ContinuousLinearMap.exists_directLimit_locallyAnalyticAction_of_banachChain`: assembly of overconvergent stage actions on `Module.DirectLimit`.
- `ContinuousLinearMap.norm_interpolation_of_hasse_tendsto`: bridge connecting `Padic.exists_seminorm_le_of_seminorm_infty_le_of_tendsto` to Banach-chain overconvergence.
- `ContinuousLinearMap.norm_comp_mahlerPoly_le_of_log_convex`, `ContinuousLinearMap.existsUnique_stageEpsAnalyticAction_of_log_convex`: continuous logarithmic-convexity variant for two-norm interpolation bounds.
- Nontrivial witnesses on `ℚ_[p]` (`banachChain_padic_witness`, `logConvex_padic_witness`).

**Literature-linked results**

- *theorem, close match* — Propagation of epsilon-analytic and locally analytic actions from a limit Banach space back to finite chain stages under log-convex / Hasse norm interpolation. (16 declarations; Berger 2002; Coleman 1997; Amice 1964; Schneider & Teitelbaum 2001)

**Sources**: [Schneider 2002](https://doi.org/10.1007/978-3-662-04728-6), *Nonarchimedean Functional Analysis*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Schneider 2011](https://doi.org/10.1007/978-3-642-21147-8), *p-Adic Lie Groups*; [Berger 2002](https://doi.org/10.1007/s002220100202), *Représentations p-adiques et équations différentielles*; [Coleman 1997](https://doi.org/10.1007/s002220050127), *P-adic Banach spaces and families of modular forms*; [Amice 1964](https://doi.org/10.24033/bsmf.1606), *Interpolation p-adique*; [Schneider & Teitelbaum 2001](https://doi.org/10.1090/s0894-0347-01-00377-0), *Locally analytic distributions and p-adic representation theory, with applications to GL2*


### Unit-Product Valuation Estimates

`PaperLib.NumberTheory.PadicInterpolation.UnitProdValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/PadicInterpolation/UnitProdValuation.lean) · 11 public theorems · 4 definitions · 869 lines

This module develops two reusable $p$-adic valuation tools:

1. **Unit-product valuation exponents and radii**: for a prime $p$ and $n, m \in \mathbb{N}$, the exponent $\nu_{n, m} = m p^{n - m} + \sum_{k = 1}^{m - 1} k (p - 1) p^{n - (k + 1)}$ and radius $\rho_{n, m} = p^{-\nu_{n, m}}$, together with the step identity $\nu_{n, m + 1} - \nu_{n, m} = p^{n - (m + 1)}$, the radius ratio $\rho_{n, m} / \rho_{n, m + 1} = p^{p^{n - (m + 1)}}$, and the congruence fibre count for $(\mathbb{Z}/p^n\mathbb{Z})^\times \to (\mathbb{Z}/p^k\mathbb{Z})^\times$.
2. **Unit-congruence polynomial valuation inequalities**: for a valuation $v$ on a commutative ring $A$ with $v(p) < 1$ and unit-indexed elements $c_\lambda$ congruent to $\lambda c_1 \pmod{p^n}$, the equivalence $v(\prod_\lambda (T - c_\lambda)) \le v(p^{\nu_{n, m}}) \iff$ $\exists \lambda,\, v(T - c_\lambda) \le v(p^m)$, its comparison across levels $1 \le m \le n$, and its pullback to `TauCeti.ValuationSpectrum A`.

**Main declarations**

- `Padic.padicUnitProdExp`, `Padic.padicUnitProdExp_def`, `Padic.padicUnitProdExp_zero`, `Padic.padicUnitProdExp_one`, `Padic.padicUnitProdExp_succ`, `Padic.padicUnitProdExp_succ_sub`, `Padic.padicUnitProdExp_strictMono`.
- `Padic.padicUnitProdRadius`, `Padic.padicUnitProdRadius_def`, `Padic.padicUnitProdRadius_zero`, `Padic.padicUnitProdRadius_pos`, `Padic.padicUnitProdRadius_div_succ`.
- `Padic.card_units_congr_pow`, `Padic.card_units_exact_pow`.
- `Valuation.val_unitProd_le_iff`, `Valuation.val_unitProd_le_iff_of_subring`, `Valuation.val_unitProd_le_iff_of_congr`, `Valuation.val_unitProd_le_iff_of_congr_subring`, `Valuation.spv_unitProd_vle_iff`.

**Literature-linked results**

- *theorem, close match* — Recurrence and strict monotonicity of unit-product exponents, congruence-fiber unit counts, and valuation bounds on unit products in valued rings. (19 declarations; Mahler 1958; Poonen 2014; Hansel 1986)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Mahler 1958](https://doi.org/10.1515/crll.1958.199.23), *An Interpolation Series for Continuous Functions of a p-adic Variable*; [Poonen 2014](https://doi.org/10.1112/blms/bdu010), *p-adic interpolation of iterates*; [Hansel 1986](https://doi.org/10.1016/0304-3975(86)90168-4), *Une démonstration simple du théorème de Skolem-Mahler-Lech*


