# Extreme Value

Area `PaperLib.Statistics.ExtremeValue` of DeepMind's PaperLib: 3 modules, 226 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FisherTippettGnedenko/GevGpdDomains` | 62 | Generalized Extreme Value and Pareto Distributions, Max-Stability, and Max-Domains of Attraction |
| `FisherTippettPickands/MaxStablePareto` | 112 | Max-Stable Generalized Extreme Value and Generalized Pareto Distributions |
| `PickandsBalkemaHillTail/GeneralizedParetoHill` | 52 | Generalized Pareto Threshold Stability, Mean-Excess Characterization, and Hill's Estimator |

### Generalized Extreme Value and Pareto Distributions, Max-Stability, and Max-Domains of Attraction

`PaperLib.Statistics.ExtremeValue.FisherTippettGnedenko.GevGpdDomains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExtremeValue/FisherTippettGnedenko/GevGpdDomains.lean) · 62 public theorems · 9 definitions · 1,279 lines

This module develops the unified analytic theory linking the standard Generalized Extreme Value (GEV) cumulative distribution function `gevCdf` and the Pickands–Balkema–de Haan Generalized Pareto (GPD) survival function `gpdSurvival`, built directly on TauCeti's canonical probability measures `TauCeti.Probability.generalizedExtremeValueMeasure` and `TauCeti.Probability.generalizedParetoMeasure`.

**Main Definitions**

- `Statistics.DecisionDesignEvt.gevCdf`: standard GEV cumulative distribution function $G_\gamma(x)$ with location $0$, scale $1$, and shape $\gamma \in \mathbb{R}$.
- `Statistics.DecisionDesignEvt.gpdSurvival`: GPD survival function $\bar{H}_{\gamma,\sigma}(y) = 1 - H_{\gamma,\sigma}(y)$.
- `Statistics.DecisionDesignEvt.gevScale`, `Statistics.DecisionDesignEvt.gevLoc`, `Statistics.DecisionDesignEvt.gevScaleReal`, `Statistics.DecisionDesignEvt.gevLocReal`: discrete and continuous affine max-stability normalizations for $G_\gamma$.
- `Statistics.DecisionDesignEvt.excessSurvival`: conditional threshold-excess survival function $\bar{F}_u(y) = (1 - F(u + y)) / (1 - F(u))$.
- `Statistics.DecisionDesignEvt.InMaxDomainOfAttraction`: membership $F \in D(G_\gamma)$ in the max-domain of attraction of $G_\gamma$.
- `Statistics.DecisionDesignEvt.IsTailEquivalent`: asymptotic tail equivalence along a filter.

**Main Results**

- Closed-form evaluations, bounds, monotonicity, global continuity, boundary limits, and continuity in the shape parameter $\gamma \to 0$ for both `gevCdf` and `gpdSurvival`.
- `Statistics.DecisionDesignEvt.gevCdf_eq_exp_neg_gpdSurvival`: exact link $G_\gamma(y) = \exp(-\bar{H}_{\gamma,1}(y))$ for $y \ge 0$.
- `Statistics.DecisionDesignEvt.gevCdf_rpow_maxStable` and `Statistics.DecisionDesignEvt.gevCdf_maxStable`: continuous and discrete exact max-stability.
- `Statistics.DecisionDesignEvt.gpdSurvival_thresholdStable`: exact threshold-excess stability.
- `Statistics.DecisionDesignEvt.tendsto_pow_exp_neg_iff_mul_one_sub` and `Statistics.DecisionDesignEvt.tendsto_pow_zero_iff_mul_one_sub_atTop`: Poisson-exponential tail-limit equivalences.
- `Statistics.DecisionDesignEvt.gev_maxStability_gpd_threshold_equiv`: exact equivalence between GEV max-attraction on $[0, \infty)$ and GPD peaks-over-threshold convergence.
- `Statistics.DecisionDesignEvt.inMaxDomainOfAttraction_iff_of_tailEquivalent`: tail-equivalence invariance of $D(G_\gamma)$.
- Concrete non-vacuity and sharpness witnesses covering Gumbel ($\gamma = 0$), Fréchet ($\gamma > 0$), reverse Weibull ($\gamma < 0$), and degenerate distributions.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Max-stability of GEV, tail-equivalence invariance of max-domains of attraction, and Gumbel/Frechet/reverse-Weibull domains for exponential, Pareto, and reverse-Weibull laws. (6 declarations; Gnedenko 1943)
- *theorem, exact match* — Threshold stability of the Generalized Pareto survival function and peaks-over-threshold convergence from max-domain of attraction membership. (4 declarations; Balkema & de Haan 1974)

**Sources**: [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Fisher & Tippett 1928](https://doi.org/10.1017/s0305004100015681), *Limiting forms of the frequency distribution of the largest or smallest member of a sample*; [Gnedenko 1943](https://doi.org/10.2307/1968974), *Sur La Distribution Limite Du Terme Maximum D'Une Serie Aleatoire*; [Pickands 1975](https://doi.org/10.1214/aos/1176343003), *Statistical Inference Using Extreme Order Statistics*; [Balkema & de Haan 1974](https://doi.org/10.1214/aop/1176996548), *Residual Life Time at Great Age*


### Max-Stable Generalized Extreme Value and Generalized Pareto Distributions

`PaperLib.Statistics.ExtremeValue.FisherTippettPickands.MaxStablePareto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExtremeValue/FisherTippettPickands/MaxStablePareto.lean) · 112 public theorems · 14 definitions · 1,384 lines

This module develops the unified Jenkinson--von Mises Generalized Extreme Value (GEV) distribution family, exact affine max-stability across all shape parameters, explicit max-domain-of-attraction convergence for exponential, Pareto, and uniform i.i.d. maxima, and the Pickands--Balkema--de Haan Generalized Pareto (GPD) threshold-excess theory.

**Main Definitions**

- `Dynamics.AnosovBlackwellExtreme.gevCDF`: the three-parameter Jenkinson--von Mises GEV cumulative distribution function $G_{\xi,\mu,\sigma}(x)$ with shape $\xi$, location $\mu$, and scale $\sigma$.
- `Dynamics.AnosovBlackwellExtreme.gevNormScale`, `Dynamics.AnosovBlackwellExtreme.gevNormLoc`, `Dynamics.AnosovBlackwellExtreme.gevNormScaleReal`, `Dynamics.AnosovBlackwellExtreme.gevNormLocReal`: discrete and continuous affine max-stability normalizing sequences for $G_{\xi,\mu,\sigma}$.
- `Dynamics.AnosovBlackwellExtreme.InMaxDomainOfAttraction`: membership $F \in D(G_\xi)$ in the max-domain of attraction of the standard GEV law $G_{\xi,0,1}$.
- `Dynamics.AnosovBlackwellExtreme.exponentialCDF`, `Dynamics.AnosovBlackwellExtreme.paretoCDF`, `Dynamics.AnosovBlackwellExtreme.uniformCDF`, `Dynamics.AnosovBlackwellExtreme.diracCDF`: canonical cumulative distribution functions for the exponential, Pareto, uniform, and degenerate point-mass families.
- `Dynamics.AnosovBlackwellExtreme.gpdCDF`, `Dynamics.AnosovBlackwellExtreme.gpdSurvival`, `Dynamics.AnosovBlackwellExtreme.gpdMeasure`, `Dynamics.AnosovBlackwellExtreme.gpdMeanExcess`: the Generalized Pareto cumulative distribution function, survival function, probability measure, and mean-excess function.

**Main Results**

- Closed-form evaluations, support bounds, monotonicity, global continuity, boundary limits, and smooth shape continuity as $\xi \to 0$ (`gevCDF_zero`, `gevCDF_of_ne_zero`, `tendsto_gevCDF_shape_zero`, `tendsto_gpdSurvival_shape_zero`).
- `Dynamics.AnosovBlackwellExtreme.gevCDF_isMaxStable_allShapes` and `Dynamics.AnosovBlackwellExtreme.gevCDF_rpow_maxStable`: discrete and continuous exact affine max-stability for all shape parameters $\xi \in \mathbb{R}$ and scales $\sigma > 0$.
- `Dynamics.AnosovBlackwellExtreme.iidMax_cdf_eq_pow`: exact $n$-th power law for the maximum of i.i.d. real random variables.
- Explicit max-domain-of-attraction convergence for exponential ($\xi = 0$), Pareto ($\xi = 1/\alpha > 0$), uniform ($\xi = -1 < 0$), and GEV distributions, plus the negative sharpness witness `Dynamics.AnosovBlackwellExtreme.not_inMaxDomainOfAttraction_dirac`.
- `Dynamics.AnosovBlackwellExtreme.generalizedPareto_thresholdStability` and `Dynamics.AnosovBlackwellExtreme.generalizedPareto_condMeasure_excess`: exact Peaks-Over-Threshold stability at both survival-function and conditional-measure levels.
- `Dynamics.AnosovBlackwellExtreme.generalizedPareto_meanExcess_linear`, `Dynamics.AnosovBlackwellExtreme.generalizedPareto_meanExcess_zero_shape`, and `Dynamics.AnosovBlackwellExtreme.not_integrable_id_gpdMeasure_of_one_le`: affine mean-excess linearity for $\xi < 1$, constant mean excess for $\xi = 0$, and sharp integrability breakdown at $\xi \ge 1$.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Exact affine max-stability of the GEV distribution family across all shape parameters. (3 declarations; Fisher & Tippett 1928)
- *theorem, exact match* — Explicit max-domain-of-attraction membership for Pareto and uniform i.i.d. maxima and GEV self-attraction. (3 declarations; Gnedenko 1943)
- *theorem, exact match* — Threshold stability of the Generalized Pareto distribution and linearity of its mean-excess function. (3 declarations; Pickands 1975)

**Sources**: [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*; [Fisher & Tippett 1928](https://doi.org/10.1017/s0305004100015681), *Limiting forms of the frequency distribution of the largest or smallest member of a sample*; [Gnedenko 1943](https://doi.org/10.2307/1968974), *Sur La Distribution Limite Du Terme Maximum D'Une Serie Aleatoire*; [Pickands 1975](https://doi.org/10.1214/aos/1176343003), *Statistical Inference Using Extreme Order Statistics*


### Generalized Pareto Threshold Stability, Mean-Excess Characterization, and Hill's Estimator

`PaperLib.Statistics.ExtremeValue.PickandsBalkemaHillTail.GeneralizedParetoHill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExtremeValue/PickandsBalkemaHillTail/GeneralizedParetoHill.lean) · 52 public theorems · 10 definitions · 1,350 lines

This module develops exact peaks-over-threshold and tail-index estimation theory in extreme value statistics on top of canonical probability measures from `Mathlib` and `TauCeti`. All results are proved unconditionally under standard Lean axioms.

**Main sections and results**

- **Generalized Pareto Distribution and Exact Threshold Stability**: `gpdCdf`, `gpdTailSurvival`, `gpdSupportDomain`, `gpdUpperEndpoint`, `gpdSurvival_excessThresholdStability_exact`, `hasLaw_gpd_excessThresholdStability`, `gpdThresholdStability_semigroup`, and `gpdSurvival_excessThresholdStability_converse_scale`.
- **Affine Mean-Residual-Life (Mean Excess) Characterization**: `meanExcessFn`, general layer-cake identity `meanExcessFn_eq_cond_integral`, `cond_integral_excess_generalizedParetoMeasure`, `integral_Ioi_gpdTailSurvival`, `meanExcessFn_gpdTailSurvival`, and the exact bidirectional ODE characterization `meanExcessLinear_characterizes_gpdFamily`.
- **Peaks-Over-Threshold Poisson–GPD–GEV Duality**: `poissonGpdMaxCdf`, `poissonGpdMaxCdf_eq_exp_neg_mul_survival`, `poissonGpdMaxCdf_eq_gevCdf`, and `poissonGpdMaxCdf_one_eq_gevCdf`.
- **Rényi Exponential Spacings and Exact Finite-Sample Properties of Hill's Estimator**: `hillEstimator`, `renyi_expOrderStatistics_eq_map_spacings`, `paretoLogSpacing_renyiExp_hillUnbiased`, `hillEstimator_mse_tendsto_zero`, and `hillEstimator_mse_tendsto_zero_along`.
- **Concrete Non-Degenerate Witnesses**: Heavy-tailed and finite-endpoint GPD stability witnesses, Weibull non-affinity sharpness witness, and an i.i.d. `paretoMeasure 1 2` product-space witness for Hill's estimator.

**Literature-linked results**

- *theorem, exact match* — Exact threshold stability of the GPD, characterization of the GPD family by linearity of the mean-excess function, and Poisson-GPD equality with GEV. (5 declarations; Balkema & de Haan 1974)
- *theorem, exact match* — Renyi exponential order-statistic representation, unbiasedness of Hill estimator on Pareto data, and L2/MSE consistency. (3 declarations; Hill 1975)

**Sources**: [Pickands 1975](https://doi.org/10.1214/aos/1176343003), *Statistical Inference Using Extreme Order Statistics*; [Balkema & de Haan 1974](https://doi.org/10.1214/aop/1176996548), *Residual Life Time at Great Age*; [Hill 1975](https://doi.org/10.1214/aos/1176343247), *A Simple General Approach to Inference About the Tail of a Distribution*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*


