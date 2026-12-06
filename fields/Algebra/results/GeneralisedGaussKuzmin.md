# Generalised Gauss Kuzmin

Area `PaperLib.Algebra.GeneralisedGaussKuzmin` of DeepMind's PaperLib: 22 modules, 754 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedVariation` | 26 | Bounded-Variation Spectral Gap and BV-vs-$L^1$ Correlation Decay for the Gauss Map |
| `DiamondVaaler` | 11 | Diamond–Vaaler Law for Trimmed Continued-Fraction Partial-Quotient Sums |
| `DigitMixing` | 70 | Exponential $\psi$-Mixing of Generalised Continued-Fraction Digits |
| `Entropy` | 11 | Rohlin and Nakada Entropy Formulas for Continued-Fraction Dynamics |
| `Equidistribution` | 40 | Quantitative Generalised Gauss–Kuzmin Equidistribution Theorems |
| `Ergodicity` | 32 | Strong Mixing, Ergodicity, and Exact First Moments of Generalised Gauss Measures |
| `GaussMap` | 75 | Generalised Gauss Maps, Möbius Branches, and Continued-Fraction Dynamics |
| `InvariantMeasure` | 109 | Generalised Gauss Invariant Measures, Functional Equation, and Measure-Preserving Dynamics |
| `KestenMixing` | 6 | Kesten–Szüsz Exponential Mixing of Convergent Denominator Residue Classes |
| `KhinchinLaw` | 45 | Khinchin's Law, Khinchin's Constant, and Khinchin's Approximation Speed |
| `KhintchineLevy` | 21 | Almost-Everywhere Khinchin–Lévy Denominator Growth Law |
| `Levy` | 24 | The Logarithmic Gauss Integral and Lévy's Continued-Fraction Theorems |
| `LipschitzContraction` | 12 | Generalised Gauss–Kuzmin Rate Bounds and Explicit Lipschitz Contraction |
| `MarkovOperator` | 41 | Markov Operators, Doob `h`-Transforms, and Abstract Kuzmin–Lipschitz Equidistribution |
| `ModuloState` | 38 | Admissible Denominator Residue Pairs and Continuant Step Permutations |
| `NakadaErgodicity` | 21 | Ergodicity of Nakada's Natural Extension and Jager's Equidistribution Theorem |
| `NakadaExtension` | 42 | Nakada's Natural Extension of the Gauss Map and Its Invariant Probability Measure |
| `PsiMixing` | 12 | Quantitative Khinchin–Lévy Concentration and Classical Gauss–Kuzmin Mixing |
| `SkewProductBV` | 14 | Skew-Product Gauss–Kuzmin BV Operator and Spectral Gap |
| `SkewSpectralGap` | 2 | Exponential BV Spectral Gap for the Skew-Product Gauss–Kuzmin Operator |
| `TailMixing` | 32 | Exponential $\psi$-Mixing, Tail-$\sigma$-Algebra Equidistribution, and `gaussMap^[2]` Ergodicity |
| `TransferOperator` | 70 | Generalised Gauss–Kuzmin Transfer Operator, Doob Normalization, and Koopman Duality |

### Bounded-Variation Spectral Gap and BV-vs-$L^1$ Correlation Decay for the Gauss Map

`PaperLib.Algebra.GeneralisedGaussKuzmin.BoundedVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/BoundedVariation.lean) · 26 public theorems · 10 definitions · 1,475 lines

This module establishes the bounded-variation (BV) spectral gap for the classical Gauss–Kuzmin normalized Markov operator `GenContFract.gaussMarkovOp` on `BoundedVariationFun (Set.Ico (0 : ℝ) 1) ℝ`, and deduces exponential decay of correlations for arbitrary bounded-variation observables against `L^1(GenContFract.gaussMeasure)`:

1. **Canonical closed-interval extension (`GenContFract.extIccGauss`)**: extends `w : BoundedVariationFun (Set.Ico (0 : ℝ) 1) ℝ` to `[0, 1]` by setting `extIccGauss w 1` to the left limit of `w` at `1` (and `0` outside `[0, 1]`), preserving total variation `eVariationOn (extIccGauss w) (Icc 0 1) = eVariationOn w univ`, uniform norm, positivity, linearity, and constant `1`.
2. **BV Markov operator (`GenContFract.gaussMarkovCLM`) and Lasota–Yorke inequality**: defines `gaussMarkovCLM` on `BoundedVariationFun (Set.Ico (0 : ℝ) 1) ℝ`, proves positivity, fixed point `gaussMarkovCLM (const 1) = const 1`, expectation invariance under `Dynamics.restrictIcoMeasure gaussMeasure`, and the explicit Lasota–Yorke inequality with contraction factor `19 / 24 < 1`.
3. **Uniform covering lower bound (`GenContFract.gaussMarkovCLM_covering_lower_bound`)**: proves Liverani's uniform covering condition on finite collections of open subintervals of `(0, 1)` by embedding continued-fraction cylinders inside each interval.
4. **BV spectral gap and BV-vs-$L^1$ correlation decay**: applies `PaperLib.Dynamics.existsUnique_bv_eigenfunction_and_spectral_gap` to obtain the spectral gap for `gaussMarkovCLM` (`GenContFract.gaussMarkovCLM_spectral_gap`), and proves exponential decay of correlations for `BoundedVariationFun (Set.Ico (0 : ℝ) 1) ℝ` and for any `f : ℝ → ℝ` with `BoundedVariationOn f (Set.Icc 0 1)` against any `Integrable g gaussMeasure` across all `n : ℕ`.
5. **Non-vacuity witness**: verifies that `Set.indicator (Set.Icc 0 (1 / 2)) 1` has bounded variation on `[0, 1]` yet is discontinuous on `[0, 1]`.

**Main declarations**

- `GenContFract.extIccGauss`, `GenContFract.eVariationOn_extIccGauss_Icc`: canonical closed-interval extension and exact variation preservation.
- `GenContFract.gaussMarkovLasotaYorkeConst`, `GenContFract.gaussMarkovCLM`, `GenContFract.gaussMarkovCLM_const_one`, `GenContFract.integral_gaussMarkovCLM_restrictIcoMeasure`, `GenContFract.variation_gaussMarkovCLM_le`, `GenContFract.gaussMarkovCLM_covering_lower_bound`: BV Markov operator, expectation invariance, Lasota–Yorke inequality (`ρ = 19 / 24`), and uniform covering bound.
- `GenContFract.gaussMarkovCLM_spectral_gap`: unique invariant BV eigenfunction `const 1` and exponential spectral gap on `BoundedVariationFun (Set.Ico (0 : ℝ) 1) ℝ`.
- `GenContFract.exists_abs_integral_comp_iterate_gaussMap_mul_sub_le_bv`, `GenContFract.exists_abs_integral_comp_iterate_gaussMap_mul_sub_le_of_boundedVariationOn`: BV-vs-$L^1(\mathrm{gaussMeasure})$ exponential decay of correlations for all `n : ℕ` and all `Integrable g gaussMeasure`.
- `GenContFract.stepIndicator_boundedVariationOn_Icc_and_not_continuousOn`: discontinuous BV witness separating BV correlation decay from Lipschitz correlation decay.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.BoundedVariation` covering bounded-variation Lasota–Yorke inequalities, spectral gap of the normalized Gauss–Kuzmin Markov operator on BV([0, 1)), and exponential decay of correlations against L^1 observables. (26 declarations; Lasota & Yorke 1973; Baladi 2000; Iosifescu & Kraaikamp 2002)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Boyarsky & Góra 1997](https://doi.org/10.1007/978-1-4612-2024-4), *Laws of Chaos*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Lasota & Yorke 1973](https://doi.org/10.1090/s0002-9947-1973-0335758-1), *On the existence of invariant measures for piecewise monotonic transformations*


### Diamond–Vaaler Law for Trimmed Continued-Fraction Partial-Quotient Sums

`PaperLib.Algebra.GeneralisedGaussKuzmin.DiamondVaaler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/DiamondVaaler.lean) · 11 public theorems · 8 definitions · 1,475 lines

This module formalizes the Diamond–Vaaler strong law of large numbers (1986) for trimmed regular continued-fraction partial-quotient sums `trimmedPartQuotSum x K` (`S_K^{\mathrm{trim}}(x)`), obtained by removing one occurrence of the maximum partial quotient among `a_1(x), …, a_K(x)`:

1. **Trimmed partial-quotient sum API**: definition of `GenContFract.trimmedPartQuotSum`, boundary evaluations at `K = 0` and `K = 1`, fractional-part and integer-translation invariance, and the erased-maximum representation `exists_mem_Icc_trimmedPartQuotSum_eq_sum_erase`.
2. **Two-digit $\psi$-mixing and $L^2(\mu_1)$ concentration along geometric grids**: combining exponential $\psi$-mixing of `digitSigmaAlgebra` (`12 * (23 / 24) ^ k`, valid even at gap `0`) with the single-digit tail bound `gaussMeasure_real_cfDigit_ge_le_four` shows via the first Borel–Cantelli lemma that along any rational-step geometric grid `N_m = ⌊(1 + 1 / (q + 1)) ^ m⌋₊` and truncation scale `M_m = ⌊N_m * (log N_m) ^ (3 / 4)⌋₊`, `gaussMeasure`-almost surely at most one digit in `1..N_{m+1}` exceeds `M_m` for all sufficiently large `m`. Decomposing the truncated partial-quotient sums into finite cylinder-indicator sums gives the exact logarithmic mean `log M_m / log 2 + O(1)` and $L^2(\mu_1)$ variance `O(N_m M_m + N_m (log M_m) ^ 2)`, yielding `gaussMeasure`-almost-everywhere convergence to `1` after normalizing by `K * log K / log 2`.
3. **Measure transfer to `[0, 1)` and `ℝ`**: absolute continuity `volume.restrict (Ico 0 1) ≪ gaussMeasure` transfers the full-measure law to Lebesgue-almost every `x ∈ [0, 1)`, and `1`-periodicity (`trimmedPartQuotSum_fract`) extends it to Lebesgue-almost every `x ∈ ℝ`.
4. **Sharpness of maximum-digit trimming**: by the Borel–Bernstein theorem applied to `φ(k) = C * k * log (k + 2)`, the untrimmed partial-quotient sum satisfies `limsup_{K → ∞} (∑_{l=1}^K a_l(x)) / (K * log K) = +∞` for Lebesgue-almost every `x ∈ [0, 1)`, and therefore fails to converge after normalization by `K * log K / log 2`.

**Main declarations**

- `GenContFract.trimmedPartQuotSum`, `GenContFract.trimmedPartQuotSum_def`, `GenContFract.trimmedPartQuotSum_zero`, `GenContFract.trimmedPartQuotSum_one`, `GenContFract.trimmedPartQuotSum_fract`, `GenContFract.trimmedPartQuotSum_add_int`, `GenContFract.exists_mem_Icc_trimmedPartQuotSum_eq_sum_erase`: trimmed partial-quotient sum and structural properties.
- `GenContFract.ae_gaussMeasure_tendsto_trimmedPartQuotSum_div`, `GenContFract.ae_restrict_Ico_tendsto_trimmedPartQuotSum_div`, `GenContFract.ae_volume_tendsto_trimmedPartQuotSum_div`: Diamond–Vaaler almost-everywhere strong law under `gaussMeasure`, `volume.restrict (Ico 0 1)`, and `volume` on `ℝ`.
- `GenContFract.ae_restrict_Ico_frequently_sum_cfPartQuotNat_ge`, `GenContFract.ae_restrict_Ico_not_tendsto_sum_cfPartQuotNat_div`: divergence of untrimmed partial-quotient sums at scale `K * log K`.

**Literature-linked results**

- *theorem, exact match* — Proves the Diamond–Vaaler strong law of large numbers for trimmed continued-fraction partial-quotient sums. (3 declarations; Diamond & Vaaler 1986)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.DiamondVaaler` covering the Diamond–Vaaler strong law of large numbers for trimmed regular continued-fraction partial-quotient sums after removing a maximal partial quotient. (8 declarations; Diamond & Vaaler 1986; Iosifescu & Kraaikamp 2002)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Diamond & Vaaler 1986](https://doi.org/10.2140/pjm.1986.122.73), *Estimates for partial sums of continued fraction partial quotients*


### Exponential $\psi$-Mixing of Generalised Continued-Fraction Digits

`PaperLib.Algebra.GeneralisedGaussKuzmin.DigitMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/DigitMixing.lean) · 70 public theorems · 10 definitions · 1,278 lines

Flags: 2 formalization caveats

This module establishes full multiplicative $\psi$-mixing (`ProbabilityTheory.IsPsiMixing`) of the generalised continued-fraction partial-quotient digit process `j x ↦ (genGaussDigit N ((genGaussMap N)^[j] x)).toNat` under the invariant Borel probability measure `genGaussMeasure N` for every integer scale `1 ≤ N`, with explicit geometric rate `(16 / genKuzminRate N) * genKuzminRate N ^ r`, without any `Irrational` or `ℚ` machinery:

1. **Generalised continuants (`genDen`, `genDenPrev`, `genNum`, `genNumPrev`)**: `ℕ`-valued continuants satisfying `u_{n+1} = a (n+1) * u_n + N * u_{n-1}`, shift laws under `j ↦ a (j + 1)`, Cassini's identity `p_{n-1} * q_n - p_n * q_{n-1} = (-N)^n`, and bounds for `N ≤ a j`.
2. **Möbius cylinder maps and open cylinders (`genCylinderMap`, `genCylinder`)**: parametrization of the `n`-th open cylinder as `genCylinderMap N a n '' Ioo 0 1`, step law along `genGaussBranch N (a 1)`, exact open-interval formula and Lebesgue measure `N^n / (q_n * (q_n + q_{n-1}))`, derivative `(-N)^n / (q_n + t * q_{n-1})^2`, and direct dynamical inversion on `(0, 1)`.
3. **Uniform `8`-Lipschitz cylinder Jacobian (`genCylinderJacobian`)**: factorization `f₁ * f₂` showing `LipschitzOnWith 8 (genCylinderJacobian N a n) (Icc 0 1)` for `1 ≤ N`, `1 ≤ n`, and `N ≤ a j`, yielding cylinder $\psi$-mixing with constant `16 * genKuzminRate N ^ k` via the uniform density lower bound `1 / 2 ≤ genGaussDensity N y` on `[0, 1]`.
4. **Finite-horizon $\sigma$-algebra mixing and `IsPsiMixing`**: matching digit atoms `genDigitAtom N n w` to `genCylinder` outside the `genGaussMeasure N`-null set `(Ioo 0 1)ᶜ ∪ ⋃ j ∈ Finset.range (n + 1), (genGaussMap N)^[j] ⁻¹' {0}`, extending the mixing bound to `genDigitSigmaAlgebra N n`, deducing `GenContFract.isPsiMixing_genGaussDigit` for all `1 ≤ N`, and exhibiting a concrete witness at `N = 2` (`genKuzminRate 2 < 1 / 2`).

**Main declarations**

- `GenContFract.genDen`, `GenContFract.genDenPrev`, `GenContFract.genNum`, `GenContFract.genNumPrev`, `GenContFract.genNumPrev_mul_genDen_sub_int`: `ℕ`-valued generalised continuants and Cassini's identity.
- `GenContFract.genCylinderMap`, `GenContFract.genCylinder`, `GenContFract.genCylinderMap_succ`, `GenContFract.volume_real_genCylinder`, `GenContFract.iterate_genGaussMap_genCylinderMap`, `GenContFract.toNat_genGaussDigit_iterate_genGaussMap_genCylinderMap`: Möbius cylinder parametrization, measure, and dynamical digit inversion on `(0, 1)`.
- `GenContFract.genCylinderJacobian`, `GenContFract.lipschitzOnWith_genCylinderJacobian`, `GenContFract.one_half_le_genGaussDensity`, `GenContFract.abs_genGaussMeasure_real_genCylinder_inter_preimage_sub_le`: uniform `8`-Lipschitz cylinder Jacobian and exponential $\psi$-mixing for generalised cylinders.
- `GenContFract.genDigitSigmaAlgebra`, `GenContFract.genDigitAtom`, `GenContFract.abs_genGaussMeasure_real_genDigitSigmaAlgebra_inter_preimage_sub_le`, `GenContFract.isPsiMixing_genGaussDigit`, `GenContFract.isPsiMixing_gaussDigit`, `GenContFract.genGaussDigit_psiMixing_two_witness`: finite-horizon mixing, full `ProbabilityTheory.IsPsiMixing` theorem for `1 ≤ N`, classical `N = 1` specialization, and concrete `N = 2` witness.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.DigitMixing` covering exponential multiplicative psi-mixing of generalised continued-fraction partial-quotient digit processes via Möbius cylinder Jacobians and transfer-operator bounds. (70 declarations; Iosifescu & Kraaikamp 2002; Rohlin 1964; Lévy 1929; Einsiedler & Ward 2010)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Rohlin 1964](https://doi.org/10.1090/trans2/039/01), *Exact endomorphisms of a Lebesgue space*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


### Rohlin and Nakada Entropy Formulas for Continued-Fraction Dynamics

`PaperLib.Algebra.GeneralisedGaussKuzmin.Entropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/Entropy.lean) · 11 public theorems · 8 definitions · 1,314 lines

This module establishes **Rohlin's entropy formula** (1961) for the classical Gauss continued-fraction system `(GenContFract.gaussMap, GenContFract.gaussMeasure)` and **Nakada's natural extension** (1981) `(GenContFract.nakadaMap, GenContFract.nakadaMeasure)` under standard Lean axioms:

- **Truncated-partition lower bound**: for each `M ≥ 1`, conditioning the finite digit partition `{A_1, …, A_M, R_M}` (`A_d = (1 / (d + 1), 1 / d]`) against any pullback partition `R.preimage gaussMap` via inverse-branch Jacobians and Jensen's inequality for `Real.negMulLog`, iterating along `Finpartition.dynamicalRefinement`, and letting `M → ∞` against `GenContFract.integral_log_gaussMeasure` yields `ENNReal.ofReal (Real.pi ^ 2 / (6 * Real.log 2)) ≤ kolmogorovSinaiEntropy gaussMap gaussMeasure`.
- **Factor monotonicity**: `Prod.fst` semiconjugates `(nakadaMap, nakadaMeasure)` onto `(gaussMap, gaussMeasure)`, giving `kolmogorovSinaiEntropy gaussMap gaussMeasure ≤ kolmogorovSinaiEntropy nakadaMap nakadaMeasure`.
- **Katok cover upper bound**: restricting `(nakadaMap, nakadaMeasure)` to the full-measure invariant compact metric square `[0, 1] × [0, 1]` and combining Katok's upper scale entropy formula (`δ = 1 / 2`) with Egorov's theorem for `ae_tendsto_log_cfDenSeq_div_gaussMeasure`, disjoint open cylinder volume bounds, and contraction along inverse Möbius branches yields `kolmogorovSinaiEntropy nakadaMap nakadaMeasure ≤` `ENNReal.ofReal (Real.pi ^ 2 / (6 * Real.log 2))`.
- **Consequences and witnesses**: exact entropies of `gaussMap`, `nakadaMap`, and `nakadaInvMap`, metric-entropy forms of Lévy's First and Second Theorems, numerical brackets `2 < h < 3`, iterate scaling `h(T^2) = h(T̂^2) = π^2 / (3 log 2)`, and non-existence of one-sided generating partitions of cardinality at most `7`.

**Main declarations**

- `GenContFract.kolmogorovSinaiEntropy_gaussMap`, `GenContFract.kolmogorovSinaiEntropy_gaussMap_toReal`: Rohlin's formula `h_{gaussMeasure}(gaussMap) = π^2 / (6 * log 2)`.
- `GenContFract.kolmogorovSinaiEntropy_nakadaMap`, `GenContFract.kolmogorovSinaiEntropy_nakadaMap_toReal`, `GenContFract.kolmogorovSinaiEntropy_nakadaInvMap`, `GenContFract.kolmogorovSinaiEntropy_nakadaInvMap_toReal`: Kolmogorov–Sinai entropy of Nakada's planar natural extension and its symmetric inverse map.
- `GenContFract.ae_tendsto_log_cfDenSeq_div_eq_half_entropy`, `GenContFract.ae_tendsto_log_abs_sub_convergent_div_eq_neg_entropy`: Lévy's asymptotic laws for continued-fraction denominators and convergent errors expressed via metric entropy.
- `GenContFract.gaussMap_entropy_bounds_witness`, `GenContFract.nakadaMap_iterate_entropy_witness`, `GenContFract.not_isOneSidedGenerator_gaussMap_of_card_le_seven`: numerical brackets, Abramov iterate witnesses, and small-alphabet generator obstruction.

**Literature-linked results**

- *theorem, exact match* — Proves Rohlin's entropy formula for the Gauss map and the entropy formula for Nakada's natural extension. (6 declarations; Rohlin 1964; Nakada 1981)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.Entropy` covering Rohlin's entropy formula pi^2 / (6 log 2) for the classical Gauss continued-fraction map and Kolmogorov–Sinai entropy of Nakada's planar natural extension. (5 declarations; Rohlin 1964; Nakada 1981; Dajani & Kraaikamp 2002; Einsiedler & Ward 2010)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Rohlin 1964](https://doi.org/10.1090/trans2/039/01), *Exact endomorphisms of a Lebesgue space*; [Nakada 1981](https://doi.org/10.3836/tjm/1270215165), *Metrical Theory for a Class of Continued Fraction Transformations and Their Natural Extensions*


### Quantitative Generalised Gauss–Kuzmin Equidistribution Theorems

`PaperLib.Algebra.GeneralisedGaussKuzmin.Equidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/Equidistribution.lean) · 40 public theorems · 0 definitions · 827 lines

This module establishes the quantitative geometric equidistribution theorems for the one-parameter family of generalised Gauss transformations `GenContFract.genGaussMap` (`N ≥ 1`), their normalized Markov operators `GenContFract.genGaussMarkovOp`, and their Ruelle–Perron–Frobenius transfer operators `GenContFract.genGaussTransferOp`:

- Stationary `genGaussDensity N` expectation invariance of `genGaussMarkovOp N` for bounded measurable, continuous, and Lipschitz observables on `[0, 1]`.
- Geometric uniform convergence of `n`-fold iterates `(genGaussMarkovOp N)^[n] u` of Lipschitz observables `u` on `[0, 1]` to the stationary `genGaussDensity N` expectation at explicit rate `genKuzminRate N ^ n`, and weighted pointwise/uniform convergence of unnormalized transfer iterates `(genGaussTransferOp N)^[n] f` to `(∫_[0, 1] f) · genGaussDensity N`.
- Quantitative measurable-set, total-variation, and cumulative-distribution bounds for pushforwards of general weighted-Lipschitz initial Borel probability densities and of restricted Lebesgue measure on `[0, 1]` toward `genGaussMeasure N` and `genGaussCDF N`.
- Recovery of the classical Gauss–Kuzmin theorem at `N = 1` with explicit geometric rate `(23 / 24) ^ n`, quantitative partial-quotient digit equidistribution to the stationary Gauss–Kuzmin–Lévy law, and large-scale `x / N ^ (n + 1)` spectral acceleration as `N → ∞`.

**Main declarations**

- `GenContFract.genGaussDensity_eq_normConst_mul_kernel`, `GenContFract.setIntegral_genGaussMarkovOp_mul_density`, `GenContFract.setIntegral_genGaussMarkovOp_mul_density_of_continuousOn`, `GenContFract.setIntegral_genGaussMarkovOp_mul_density_of_lipschitzOnWith`: multiplicative factorization of `genGaussDensity` via `genGaussKernel` and stationary `genGaussDensity N` expectation invariance for bounded measurable, continuous, and Lipschitz observables on `[0, 1]`.
- `GenContFract.abs_iterate_genGaussMarkovOp_sub_integral_le`, `GenContFract.tendstoUniformlyOn_iterate_genGaussMarkovOp`, `GenContFract.abs_iterate_genGaussTransferOp_sub_density_le`, `GenContFract.lipschitzOnWith_add_mul_of_lipschitzOnWith`, `GenContFract.abs_iterate_genGaussTransferOp_sub_density_le_of_lipschitzOnWith`, `GenContFract.tendstoUniformlyOn_iterate_genGaussTransferOp`: quantitative and uniform density equidistribution for normalized and unnormalized transfer iterates.
- `GenContFract.abs_setIntegral_preimage_iterate_genGaussMap_sub_le`, `GenContFract.abs_withDensity_preimage_iterate_genGaussMap_sub_le`, `GenContFract.abs_volume_preimage_iterate_genGaussMap_sub_le`, `GenContFract.abs_volume_preimage_iterate_genGaussMap_sub_le_log`: quantitative Borel-set and total-variation equidistribution bounds.
- `GenContFract.abs_withDensity_preimage_iterate_Icc_sub_genGaussCDF_le`, `GenContFract.abs_volume_preimage_iterate_Icc_sub_genGaussCDF_le`, `GenContFract.abs_volume_preimage_iterate_Iic_sub_genGaussCDF_le`, `GenContFract.tendstoUniformlyOn_volume_preimage_iterate_genGaussCDF`, `GenContFract.abs_volume_preimage_iterate_gaussMap_Icc_sub_gaussCDF_le`, `GenContFract.tendsto_volume_preimage_iterate_gaussMap_Icc`: generalised and classical Gauss–Kuzmin cumulative distribution bounds and convergence.
- `GenContFract.abs_volume_genGaussDigit_iterate_sub_le_int`, `GenContFract.abs_volume_genGaussDigit_iterate_sub_le`, `GenContFract.abs_volume_gaussDigit_iterate_sub_le`, `GenContFract.abs_volume_preimage_iterate_Icc_sub_genGaussCDF_le_div_pow`: quantitative partial-quotient digit convergence and `O(N ^ (-n - 1))` large-scale mixing bound.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.Equidistribution` covering quantitative geometric Gauss–Kuzmin equidistribution bounds for one-parameter generalised Gauss transformations, normalized Markov operators, and Ruelle–Perron–Frobenius transfer operators. (40 declarations; Iosifescu & Kraaikamp 2002; Lévy 1929; Einsiedler & Ward 2010; Baladi 2000)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


### Strong Mixing, Ergodicity, and Exact First Moments of Generalised Gauss Measures

`PaperLib.Algebra.GeneralisedGaussKuzmin.Ergodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/Ergodicity.lean) · 32 public theorems · 1 definitions · 853 lines

This module builds on the quantitative Generalised Gauss–Kuzmin equidistribution bounds of `PaperLib.Algebra.GeneralisedGaussKuzmin.Equidistribution` to establish the ergodic-theoretic mixing hierarchy and exact first moments of the generalised Gauss dynamical systems `(ℝ, genGaussMeasure N, genGaussMap N)` (`1 ≤ N`) and the classical Gauss map `(ℝ, gaussMeasure, gaussMap)`:

- Bochner integration and integrability bridges identifying `∫ x, f x ∂genGaussMeasure α` with the weighted Lebesgue integral `∫ x in [0, 1], genGaussDensity α x • f x` for every `0 < α`.
- Quantitative exponential decay of correlations between a Lipschitz observable `u` on `[0, 1]` and a bounded Borel measurable observable `v` (or any Borel set `A`), at the explicit geometric rate `genKuzminRate N ^ n` (`(23 / 24) ^ n` at `N = 1`).
- Strong mixing (`MeasureTheory.IsStronglyMixing`), weak mixing (`MeasureTheory.IsWeaklyMixing`), and ergodicity (`Ergodic`) of `genGaussMap N` on `genGaussMeasure N` for every integer `1 ≤ N`, together with `ℝ`-valued and `ℝ≥0∞`-valued asymptotic independence of Borel sets and classical `N = 1` specializations for `gaussMap` and `gaussMeasure`.
- Exact first moment `∫ x, x ∂genGaussMeasure α = 1 / Real.log (1 + 1 / α) - α` for every real `0 < α`, specializing at `N = 1` to `∫ x, x ∂gaussMeasure = 1 / Real.log 2 - 1 ∈ (0, 1 / 2)` and the strictly negative centered affine mean `∫ x, (2 * x - 1) ∂gaussMeasure = 2 / Real.log 2 - 3`.
- Non-vacuity and sharpness witnesses showing that the identity map `id` (despite preserving `gaussMeasure`) and the degenerate scale `genGaussMap 0` both fail ergodicity and strong mixing on `gaussMeasure`.

**Main declarations**

- `GenContFract.integral_genGaussMeasure`, `GenContFract.integral_genGaussMeasure_real`, `GenContFract.setIntegral_genGaussMeasure_real`, `GenContFract.integral_gaussMeasure`, `GenContFract.integral_gaussMeasure_real`, `GenContFract.integrable_genGaussMeasure_of_continuousOn`: Bochner integration and integrability bridges for `genGaussMeasure α` (`0 < α`) and `gaussMeasure`.
- `GenContFract.abs_integral_comp_iterate_genGaussMap_mul_sub_le`, `GenContFract.abs_setIntegral_preimage_iterate_genGaussMap_measure_sub_le`, `GenContFract.abs_integral_comp_iterate_gaussMap_mul_sub_le`: quantitative exponential decay of correlations at rate `genKuzminRate N ^ n` (`(23 / 24) ^ n` at `N = 1`).
- `GenContFract.isStronglyMixing_genGaussMap`, `GenContFract.isWeaklyMixing_genGaussMap`, `GenContFract.ergodic_genGaussMap`, `GenContFract.tendsto_genGaussMeasure_real_inter_preimage_iterate`, `GenContFract.tendsto_genGaussMeasure_inter_preimage_iterate`, `GenContFract.isStronglyMixing_gaussMap`, `GenContFract.isWeaklyMixing_gaussMap`, `GenContFract.ergodic_gaussMap`, `GenContFract.tendsto_gaussMeasure_real_inter_preimage_iterate`, `GenContFract.tendsto_gaussMeasure_inter_preimage_iterate`: strong mixing, weak mixing, ergodicity, and Borel-set asymptotic independence for `genGaussMap N` (`1 ≤ N`) and `gaussMap`.
- `GenContFract.integral_id_genGaussMeasure_of_pos`, `GenContFract.integral_id_genGaussMeasure`, `GenContFract.integral_id_gaussMeasure`, `GenContFract.integral_id_gaussMeasure_pos`, `GenContFract.integral_id_gaussMeasure_lt_half`, `GenContFract.integral_id_gaussMeasure_ne_half`, `GenContFract.integral_two_mul_sub_one_gaussMeasure`, `GenContFract.integral_two_mul_sub_one_gaussMeasure_neg`, `GenContFract.integral_two_mul_sub_one_gaussMeasure_ne_zero`: exact first moments and strict inequalities for `genGaussMeasure α` (`0 < α`) and `gaussMeasure`.
- `GenContFract.not_ergodic_id_gaussMeasure`, `GenContFract.not_ergodic_zero_genGaussMap_gaussMeasure`, `GenContFract.exists_ergodic_gaussMeasure_and_not`, `GenContFract.exists_isStronglyMixing_gaussMeasure_and_not`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.Ergodicity` covering strong mixing, ergodicity, and exact first moments of generalised Gauss continued-fraction dynamical systems. (32 declarations; Einsiedler & Ward 2010; Dajani & Kraaikamp 2002; Iosifescu & Kraaikamp 2002)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*


### Generalised Gauss Maps, Möbius Branches, and Continued-Fraction Dynamics

`PaperLib.Algebra.GeneralisedGaussKuzmin.GaussMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/GaussMap.lean) · 75 public theorems · 6 definitions · 733 lines

Flags: 6 formalization caveats

This file develops the algebraic and order-theoretic foundations of the one-parameter family of generalised Gauss transformations `T_α(x) = Int.fract (α / x)` and their inverse Möbius branches `ψ_{α, b}(x) = α / (b + x)` over linear ordered floor division rings and fields, specializing at `α = 1` to the classical Gauss continued-fraction map `T(x) = Int.fract x⁻¹`.

**Main declarations**

- `GenContFract.genGaussMap`, `GenContFract.gaussMap`: the generalised Gauss map `x ↦ Int.fract (α / x)` and classical specialization `x ↦ Int.fract x⁻¹`.
- `GenContFract.genGaussDigit`, `GenContFract.gaussDigit`: the digit map `x ↦ ⌊α / x⌋` and classical continued-fraction digit `x ↦ ⌊x⁻¹⌋`.
- `GenContFract.genGaussBranch`, `GenContFract.gaussBranch`: the inverse Möbius branches `x ↦ α / (b + x)` and `x ↦ (b + x)⁻¹`.
- `GenContFract.genGaussMap_genGaussBranch_of_commute`, `GenContFract.genGaussDigit_genGaussBranch_of_commute`, `GenContFract.genGaussBranch_genGaussDigit_genGaussMap_of_commute`, `GenContFract.genGaussMap_genGaussBranch`, `GenContFract.genGaussDigit_genGaussBranch`, `GenContFract.genGaussBranch_genGaussDigit_genGaussMap`: exact right- and left-inverse identities between `genGaussMap`, `genGaussDigit`, and `genGaussBranch` over floor division rings (under `Commute α x`) and floor fields.
- `GenContFract.strictAntiOn_genGaussBranch`, `GenContFract.image_genGaussBranch_Icc`, `GenContFract.image_genGaussBranch_Ioo`: strict antitonicity and exact interval images of the Möbius branches over any strict ordered field.
- `GenContFract.genGaussDigit_eq_iff_mem_Ioc`, `GenContFract.iUnion_Ioc_genGauss_eq_Ioc`, `GenContFract.pairwiseDisjoint_Ioc_genGauss`, `GenContFract.preimage_genGaussMap_Iic_inter_Icc`: cylinder partition of `(0, 1]` and exact disjoint decomposition of sublevel preimages `(T_N ⁻¹' (-∞, x]) ∩ [0, 1]`.
- `GenContFract.IntFractPair.stream_fr_eq_iterate_gaussMap`, `GenContFract.IntFractPair.stream_succ_b_eq_gaussDigit_iterate`, `GenContFract.of_partDens_get?_eq_gaussDigit_iterate`, `GenContFract.Irrational.gaussMap`, `GenContFract.Irrational.iterate_gaussMap_fract`, `GenContFract.Irrational.of_partDens_get?_eq_gaussDigit_iterate`: exact dynamical bridge between iterates of `gaussMap`, irrationality preservation, and the continued-fraction expansion `GenContFract.of`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.GaussMap` covering generalised Gauss transformations T_alpha(x) = fract(alpha / x), inverse Möbius branches, partial-quotient digits, and cylinder partitions over linearly ordered floor division rings and fields. (75 declarations; Dajani & Kraaikamp 2002; Iosifescu & Kraaikamp 2002; Einsiedler & Ward 2010)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Olds 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*


### Generalised Gauss Invariant Measures, Functional Equation, and Measure-Preserving Dynamics

`PaperLib.Algebra.GeneralisedGaussKuzmin.InvariantMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/InvariantMeasure.lean) · 109 public theorems · 7 definitions · 988 lines

Flags: 3 formalization caveats

This module constructs the one-parameter family of generalised Gauss densities `ρ_α`, cumulative distribution functions `G_α`, and Borel probability measures `μ_α` supported on `[0, 1]`, proves Gauss's telescoping logarithmic functional equation, and establishes exact Borel invariance of `μ_N` under the generalised Gauss map `T_N` (`N ≥ 1`) together with the stationary Gauss–Kuzmin–Lévy partial-quotient digit law.

**Main declarations**

- `GenContFract.genGaussNormConst`, `GenContFract.genGaussDensity`, `GenContFract.gaussDensity`, `GenContFract.genGaussCDF`, `GenContFract.gaussCDF`, `GenContFract.genGaussMeasure`, `GenContFract.gaussMeasure`: normalizing constant, densities, cumulative distribution functions, and Borel probability measures supported on `[0, 1]`.
- `GenContFract.setIntegral_inv_add_Icc`, `GenContFract.setIntegral_inv_add_Ioc`, `GenContFract.setIntegral_inv_add_Icc_eq_log_div`, `GenContFract.setIntegral_inv_add_Ioc_eq_log_div`, `GenContFract.setIntegral_genGaussDensity_Icc`, `GenContFract.isProbabilityMeasure_genGaussMeasure`, `GenContFract.hasSum_genGaussCDF_sub`, `GenContFract.tsum_genGaussCDF_sub`: exact interval integrals, probability normalization (`0 < α`), and Gauss's telescoping logarithmic functional equation.
- `GenContFract.measurePreserving_genGaussMap`, `GenContFract.measurePreserving_iterate_genGaussMap`, `GenContFract.measurePreserving_gaussMap`, `GenContFract.genGaussMeasure_real_genGaussDigit_iterate_eq`, `GenContFract.gaussMeasure_real_gaussDigit_iterate_eq`: exact invariance under `genGaussMap N` (`1 ≤ N`) and the stationary Gauss–Kuzmin–Lévy partial-quotient digit distribution.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.InvariantMeasure` covering generalised Gauss invariant densities rho_alpha, cumulative distribution functions, Gauss's telescoping logarithmic functional equation, and exact measure-preserving dynamics on [0, 1]. (110 declarations; Einsiedler & Ward 2010; Dajani & Kraaikamp 2002; Iosifescu & Kraaikamp 2002; Lévy 1929)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Olds 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


### Kesten–Szüsz Exponential Mixing of Convergent Denominator Residue Classes

`PaperLib.Algebra.GeneralisedGaussKuzmin.KestenMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/KestenMixing.lean) · 6 public theorems · 3 definitions · 1,172 lines

This module proves the Kesten–Szüsz exponential congruence mixing theorems for regular continued-fraction convergent denominators modulo `v ≥ 2` with respect to Lebesgue probability measure `volume.restrict (Set.Ico (0 : ℝ) 1)` on `[0, 1)`, building on:

- `PaperLib.Algebra.GeneralisedGaussKuzmin.ModuloState`: admissible residue pairs `G_v` (`admissibleModPairs v`), total cardinality `k(v)` (`admissibleModPairCard v`), marginal fiber multiplicities `m(u, v)` (`admissibleModFiberCard v u`), continuant permutations `continuantModStep v a`, and skew-product Gauss orbit cocycle `skewModStep`.
- `PaperLib.Algebra.GeneralisedGaussKuzmin.SkewProductBV`: the skew-product BV Markov operator `kestenMarkovCLM v`, joint expectation `kestenJointIntegral v`, and skew-product Koopman duality `kestenMarkovCLM_koopman_iterate`.
- `PaperLib.Algebra.GeneralisedGaussKuzmin.SkewSpectralGap`: the exponential BV spectral gap `kestenMarkovCLM_spectral_gap`.

**Main declarations**

- `GenContFract.exists_kesten_szusz_congruence_mixing`: combined Kesten–Szüsz exponential joint and marginal congruence mixing and non-uniformity of marginal weights for every `v ≥ 2`.
- `GenContFract.exists_abs_measureReal_convDen_pair_mod_sub_le`: joint admissible-pair mixing `|ℙ(F ∩ {q_{m + p - 1} ≡ u₁, q_{m + p} ≡ u₂ (mod v)} ∩ E) - (1 / k(v)) ℙ(F) ℙ(E)| ≤ C_v λ_v^p ℙ(F) ℙ(E)` for `F ∈ digitSigmaAlgebra m`, `E ∈ tailSigmaAlgebra (m + p + 1)`, and `m + p ≥ 1`.
- `GenContFract.exists_abs_measureReal_convDen_mod_sub_le`: marginal denominator-congruence mixing `|ℙ(F ∩ {q_{m + p} ≡ u (mod v)} ∩ E) - (m(u, v) / k(v)) ℙ(F) ℙ(E)| ≤ v C_v λ_v^p ℙ(F)`.
- `GenContFract.exists_abs_measureReal_convDen_mod_sub_le_rpow_sqrt`: stretched-exponential `λ_v ^ √p` marginal mixing corollary.
- `GenContFract.tendsto_measureReal_convDen_mod`, `GenContFract.exists_tendsto_measureReal_convDen_mod_ne_inv`: asymptotic marginal weights `lim_{p → ∞} ℙ(q_p ≡ u (mod v)) = m(u, v) / k(v)` and non-uniformity at `u = 1`.

**Literature-linked results**

- *theorem, close match* — Proves exponential congruence mixing of continued-fraction convergent denominators modulo v >= 2. (3 declarations; Kesten 1960; Kesten 1962; Kesten 1966; Iosifescu & Kraaikamp 2002)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.KestenMixing` covering exponential congruence mixing of regular continued-fraction convergent denominators modulo v >= 2 with respect to Lebesgue measure on [0, 1). (3 declarations; Kesten 1960; Kesten 1962; Kesten 1966; Iosifescu & Kraaikamp 2002)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Kesten 1960](https://doi.org/10.2307/1969938), *Uniform Distribution Mod 1*; [Kesten 1962](https://doi.org/10.4064/aa-7-4-355-380), *Uniform distribution mod 1 (II)*; [Kesten 1966](https://doi.org/10.4064/aa-12-2-193-212), *On a conjecture of Erdös and Szüsz related to uniform distribution mod 1*


### Khinchin's Law, Khinchin's Constant, and Khinchin's Approximation Speed

`PaperLib.Algebra.GeneralisedGaussKuzmin.KhinchinLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/KhinchinLaw.lean) · 45 public theorems · 4 definitions · 1,477 lines

This module develops the classical metric continued-fraction theorems of Khinchin (1935, 1936) on top of the ergodic classical Gauss system `(ℝ, gaussMeasure, gaussMap)` and the quantitative Khinchin–Lévy theory of `PaperLib.Algebra.GeneralisedGaussKuzmin.PsiMixing`:

1. **Stationary Gauss–Kuzmin probability distribution**: `GenContFract.gaussKuzminProb`, `GenContFract.gaussKuzminPMF`, exact telescoping partial sums `∑ k ∈ Finset.Icc 1 M, gaussKuzminProb k = 1 - log₂((M + 2) / (M + 1))`, and `HasSum gaussKuzminProb 1`.
2. **Khinchin's Law**: for Lebesgue-almost every `x ∈ [0, 1)`, the asymptotic empirical frequency of every partial quotient `k ≥ 1` in `(cfDigit x (j + 1))` and `(x.partialQuotient j)` equals `gaussKuzminProb k`.
3. **Khinchin's Constant and Geometric-Mean Theorem**: `GenContFract.khinchinLogConstant`, `GenContFract.khinchinConstant` (`2 < khinchinConstant < 3`), integrability of `log ((gaussDigit x).toNat)` under `gaussMeasure`, and almost-everywhere convergence of the partial-quotient geometric means to `khinchinConstant`.
4. **Arithmetic-Mean Divergence and Khinchin's Approximation Speed**: almost-everywhere divergence of partial-quotient arithmetic means to `+∞`, `n * log n < cfDigit x n` infinitely often a.e., almost-everywhere convergence `log (convDen x n) / n → π² / (12 * log 2)`, `liminf |x - x.convergent n| * q_n² * log q_n = 0` a.e., and `q_{n+1} / (q_n * log q_n) > M` infinitely often a.e., together with a general convergent lower bound `log q_k / (a_{k+1} + 2) ≤ |α - p / q| * q² * log q` for irrational `α` and explicit non-vacuity / separation witnesses.

**Main declarations**

- `GenContFract.gaussKuzminProb`, `GenContFract.gaussKuzminPMF`, `GenContFract.sum_Icc_gaussKuzminProb`, `GenContFract.hasSum_gaussKuzminProb`: stationary Gauss–Kuzmin probability law.
- `GenContFract.ae_tendsto_freq_cfDigit`, `GenContFract.ae_tendsto_freq_partialQuotient`: Khinchin's Law on `[0, 1)`.
- `GenContFract.khinchinLogConstant`, `GenContFract.khinchinConstant`, `GenContFract.khinchinConstant_gt_one`, `GenContFract.khinchinConstant_gt_two`, `GenContFract.khinchinConstant_lt_three`, `GenContFract.ae_tendsto_geomMean_cfDigit`, `GenContFract.ae_tendsto_geomMean_partialQuotient`: Khinchin's constant and geometric-mean convergence theorem.
- `GenContFract.ae_frequently_cfDigit_gt_mul_log`, `GenContFract.ae_tendsto_arithMean_cfDigit_atTop`, `GenContFract.ae_tendsto_log_convDen_div`, `GenContFract.ae_frequently_convergent_err_mul_sq_mul_log_lt`, `GenContFract.ae_frequently_den_convergent_div_gt`: arithmetic-mean divergence and Khinchin's approximation speed.
- `GenContFract.exists_khinchin_and_not_khinchin_witness`: non-vacuity and separation witnesses for Khinchin's laws.

**Literature-linked results**

- *theorem, exact match* — Proves Khinchin's geometric-mean law, bounds on Khinchin's constant, and divergence of arithmetic partial-quotient means. (6 declarations; Khintchine 1935; Iosifescu & Kraaikamp 2002; Dajani & Kraaikamp 2002)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.KhinchinLaw` covering stationary Gauss–Kuzmin digit probabilities, Khinchin's constant and geometric-mean theorem, unboundedness of arithmetic partial-quotient means, and Khinchin's Diophantine approximation speed. (39 declarations; Khintchine 1935; Iosifescu & Kraaikamp 2002; Dajani & Kraaikamp 2002; Einsiedler & Ward 2010)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Khintchine 1935](https://openalex.org/W7020755163), *Metrische Kettenbruchprobleme*


### Almost-Everywhere Khinchin–Lévy Denominator Growth Law

`PaperLib.Algebra.GeneralisedGaussKuzmin.KhintchineLevy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/KhintchineLevy.lean) · 21 public theorems · 1 definitions · 374 lines

This module establishes the almost-everywhere Khinchin–Lévy exponential growth law for regular continued-fraction continuant denominators `Dynamics.convDen x k` together with its quadratic-irrational separation witness at the golden-ratio fractional part `(√5 - 1) / 2`:

1. **Khinchin–Lévy constant (`GenContFract.khintchineLevyConst`)**: `π ^ 2 / (12 * log 2)`, identified with the Gauss logarithmic moment `∫ x, (-Real.log x) ∂gaussMeasure` and shown to satisfy `1 < khintchineLevyConst`.
2. **Fractional-part and integer-translation invariance of `Dynamics.convDen`**: `Dynamics.convDen (Int.fract x) k = Dynamics.convDen x k` and `1`-periodicity `Dynamics.convDen (x + m) k = Dynamics.convDen x k` for all `x : ℝ`, `m : ℤ`, and `k : ℕ`.
3. **Almost-everywhere Khinchin–Lévy theorem**: combining Birkhoff's pointwise ergodic theorem for `gaussMap` on `(ℝ, gaussMeasure)` applied to `-Real.log` with the uniform `log 2` Gauss-orbit product discrepancy bound `abs_log_convDen_sub_sum_neg_log_le`, we prove `Real.log (Dynamics.convDen x k) / k → khintchineLevyConst` as `k → ∞` for `gaussMeasure`-almost every `x`, for `μ`-almost every `x` under any Borel measure `μ ≪ gaussMeasure` (or `μ ≪ volume.restrict (Icc 0 1)`), for restricted Lebesgue-almost every `x ∈ [0, 1)`, and — by `1`-periodicity and countable additivity over `[m, m + 1)` — for Lebesgue-almost every `x : ℝ`.
4. **Quadratic-irrational separation at `x_* = (√5 - 1) / 2`**: `x_*` is irrational in `[0, 1)` with fixed Gauss orbit `gaussMap x_* = x_*`, Fibonacci denominators `Dynamics.convDen x_* k = Nat.fib (k + 1)`, and strictly smaller asymptotic growth rate `Real.log (Dynamics.convDen x_* k) / k → Real.log ((1 + √5) / 2) < 1 / 2 < khintchineLevyConst`, demonstrating that the almost-everywhere law does not extend to all irrational numbers in `[0, 1)`.

**Main declarations**

- `GenContFract.khintchineLevyConst`, `GenContFract.khintchineLevyConst_def`, `GenContFract.integral_neg_log_gaussMeasure_eq_khintchineLevyConst`, `GenContFract.khintchineLevyConst_pos`, `GenContFract.one_lt_khintchineLevyConst`: the Khinchin–Lévy constant `π ^ 2 / (12 * log 2)` and its positivity and `> 1` bounds.
- `Dynamics.convDen_fract`, `Dynamics.convDen_add_int`, `Dynamics.convDen_int_add`: fractional-part invariance and `ℤ`-periodicity of `Dynamics.convDen`.
- `GenContFract.ae_gaussMeasure_tendsto_log_convDen_div`, `GenContFract.ae_tendsto_log_convDen_div_of_ac`, `GenContFract.ae_tendsto_log_convDen_div_of_ac_volume`, `GenContFract.ae_restrict_Ico_tendsto_log_convDen_div`, `GenContFract.ae_volume_tendsto_log_convDen_div`: almost-everywhere Khinchin–Lévy convergence under `gaussMeasure`, absolutely continuous measures, `volume.restrict (Ico 0 1)`, and `volume`.
- `GenContFract.irrational_sqrt_five_sub_one_div_two`, `GenContFract.gaussMap_sqrt_five_sub_one_div_two`, `GenContFract.convDen_sqrt_five_sub_one_div_two`, `GenContFract.tendsto_log_convDen_div_sqrt_five_sub_one_div_two`, `GenContFract.log_one_add_sqrt_five_div_two_lt_half`, `GenContFract.log_one_add_sqrt_five_div_two_lt_khintchineLevyConst`, `GenContFract.log_one_add_sqrt_five_div_two_ne_khintchineLevyConst`, `GenContFract.not_tendsto_log_convDen_div_sqrt_five_sub_one_div_two`, `GenContFract.exists_irrational_mem_Ico_not_tendsto_log_convDen_div`: golden-ratio Fibonacci denominators and quadratic-irrational separation witness.

**Literature-linked results**

- *theorem, exact match* — Proves the almost-everywhere Khinchin–Lévy exponential growth law for regular continued-fraction convergent denominators. (5 declarations; Lévy 1936; Khintchine 1935; Einsiedler & Ward 2010)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.KhintchineLevy` covering the almost-everywhere Khinchin–Lévy exponential growth law pi^2 / (12 log 2) for continued-fraction convergent denominators and its quadratic-irrational separation witness at the golden ratio. (16 declarations; Lévy 1936; Khintchine 1935; Einsiedler & Ward 2010; Dajani & Kraaikamp 2002)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Lévy 1936](https://openalex.org/W2427608511), *Sur le développement en fraction continue d'un nombre choisi au hasard*; [Khintchine 1935](https://openalex.org/W7020755163), *Metrische Kettenbruchprobleme*


### The Logarithmic Gauss Integral and Lévy's Continued-Fraction Theorems

`PaperLib.Algebra.GeneralisedGaussKuzmin.Levy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/Levy.lean) · 24 public theorems · 0 definitions · 1,000 lines

This module evaluates the logarithmic expectation of the classical Gauss invariant probability measure `GenContFract.gaussMeasure` and establishes the exact Gauss-map product identity together with Lévy's First and Second Theorems (1936) under standard Lean axioms:

- **Logarithmic Gauss integral**: `Real.log` is `gaussMeasure`-integrable, `∫ x in (0 : ℝ)..1, Real.log x / (1 + x) = -(Real.pi ^ 2 / 12)`, and `∫ x, Real.log x ∂gaussMeasure = -(Real.pi ^ 2 / (12 * Real.log 2)) < 0`.
- **Exact Gauss-map product identity**: for `x ∈ [0, 1)`, `1 ≤ n`, and `1 ≤ cfDigit x k` (`1 ≤ k ≤ n`), `∏ k ∈ Finset.range n, gaussMap^[k] x = 1 / (q_n + gaussMap^[n] x * q_{n - 1})`, yielding the two-sided bracket `(q_n)⁻¹ / 2 ≤ ∏_{k < n} gaussMap^[k] x ≤ (q_n)⁻¹` and the two-sided convergent error bracket `1 / (2 * q_n * q_{n + 1}) ≤ |x - p_n / q_n| ≤ 1 / (q_n * q_{n + 1})`.
- **Lévy's First and Second Theorems**: mutual absolute continuity between `gaussMeasure` and Lebesgue measure restricted to `[0, 1)` (and `(0, 1)`), combined with Birkhoff's pointwise ergodic theorem for `ergodic_gaussMap`, yields for Lebesgue-a.e. `x ∈ [0, 1)` (and `(0, 1)`):
- `Real.log (cfDenSeq (cfDigit x) n : ℝ) / n → Real.pi ^ 2 / (12 * Real.log 2)`,
- `(cfDenSeq (cfDigit x) n : ℝ) ^ ((n : ℝ)⁻¹) → Real.exp (Real.pi ^ 2 / (12 * Real.log 2))`,
- `Real.log |x - (cfNumSeq (cfDigit x) n : ℝ) / cfDenSeq (cfDigit x) n| / n →` `-(Real.pi ^ 2 / (6 * Real.log 2))`.
- **Witnesses**: concrete rational attainment for `prod_iterate_gaussMap_eq`, exceptional zero and golden-ratio counterexamples demonstrating necessity of the a.e. quantifier in both Lévy theorems, and non-integrability of `x⁻¹` against `gaussMeasure`.

**Main declarations**

- `GenContFract.integral_log_div_one_add_unit`, `GenContFract.integrable_log_gaussMeasure`, `GenContFract.integral_log_gaussMeasure`, `GenContFract.integral_log_gaussMeasure_neg`: exact logarithmic integral evaluations on `(0, 1)` and against `gaussMeasure`.
- `GenContFract.prod_iterate_gaussMap_eq`, `GenContFract.inv_div_two_le_prod_iterate_gaussMap`, `GenContFract.prod_iterate_gaussMap_le_inv`, `GenContFract.abs_sub_cfNumSeq_div_cfDenSeq_bounds`: exact Gauss-map product formula, reciprocal continuant brackets, and convergent error bounds.
- `GenContFract.gaussMeasure_absolutelyContinuous_volume_Ico`, `GenContFract.volume_Ico_absolutelyContinuous_gaussMeasure`, `GenContFract.ae_gaussMeasure_iff_ae_volume_Ico`, `GenContFract.ae_volume_Ioo_iff_ae_volume_Ico`: mutual absolute continuity and almost-everywhere equivalence among `gaussMeasure`, `volume.restrict (Ico 0 1)`, and `volume.restrict (Ioo 0 1)`.
- `GenContFract.ae_tendsto_log_cfDenSeq_div_gaussMeasure`, `GenContFract.ae_tendsto_log_cfDenSeq_div`, `GenContFract.ae_tendsto_log_cfDenSeq_div_Ioo`, `GenContFract.ae_tendsto_cfDenSeq_rpow_inv`: Lévy's First Theorem in logarithmic and `n`-th root forms.
- `GenContFract.ae_tendsto_log_abs_sub_convergent_div_gaussMeasure`, `GenContFract.ae_tendsto_log_abs_sub_convergent_div`, `GenContFract.ae_tendsto_log_abs_sub_convergent_div_Ioo`: Lévy's Second Theorem.
- `GenContFract.prod_iterate_gaussMap_two_thirds_witness`, `GenContFract.not_tendsto_log_cfDenSeq_div_zero`, `GenContFract.not_tendsto_log_cfDenSeq_div_golden`, `GenContFract.not_tendsto_log_abs_sub_convergent_div_golden`, `GenContFract.not_integrable_inv_gaussMeasure`: rational attainment, irrational sharpness, and integrability-boundary witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Lévy's First and Second Theorems on almost-everywhere convergent denominator growth and rational approximation rates. (7 declarations; Lévy 1936; Dajani & Kraaikamp 2002)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.Levy` covering the logarithmic expectation of the Gauss invariant measure and Lévy's First and Second Theorems on convergent denominator growth and Diophantine approximation error decay. (17 declarations; Lévy 1936; Lévy 1929; Dajani & Kraaikamp 2002; Iosifescu & Kraaikamp 2002)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Lévy 1936](https://openalex.org/W2427608511), *Sur le développement en fraction continue d'un nombre choisi au hasard*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


### Generalised Gauss–Kuzmin Rate Bounds and Explicit Lipschitz Contraction

`PaperLib.Algebra.GeneralisedGaussKuzmin.LipschitzContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/LipschitzContraction.lean) · 12 public theorems · 2 definitions · 475 lines

Flags: 1 formalization caveat

This module defines the explicit rational Kuzmin–Lipschitz contraction constant `GenContFract.genKuzminRate` (`θ_N`) for the normalized generalised Gauss–Kuzmin Markov operator `GenContFract.genGaussMarkovOp N` (`N ≥ 1`) and proves sharp `1 / N`-scaling and Lipschitz contraction estimates on `[0, 1]`:

- The rational contraction rate `θ_N = (N + 2) / (2 N (N + 1)) + 1 / (N + 1) ^ 3 + N / (2 (N + 1) (N + 2))` in `ℝ` (`GenContFract.genKuzminRate`) and bundled in `ℝ≥0` (`GenContFract.genKuzminRateNNReal`).
- Classical specialization `θ_1 = 23 / 24`, strict positivity `0 < θ_N`, strict `1 / N` scaling `θ_N < 1 / N`, and uniform sub-unit contraction `θ_N ≤ 23 / 24 < 1` for every `N ≥ 1`.
- Explicit one-step and `n`-fold Lipschitz contraction on `[0, 1]`, showing via Abel summation by parts and telescoping rational series majorants that `genGaussMarkovOp N` maps `K`-Lipschitz functions on `[0, 1]` to `(θ_N * K)`-Lipschitz functions on `[0, 1]`.

**Main declarations**

- `GenContFract.genKuzminRate`, `GenContFract.genKuzminRateNNReal`: explicit Lipschitz contraction factor `θ_N` in `ℝ` and `ℝ≥0`.
- `GenContFract.genKuzminRate_one`, `GenContFract.genKuzminRateNNReal_one`: classical value `θ_1 = 23 / 24`.
- `GenContFract.genKuzminRate_lt_inv_natCast`, `GenContFract.genKuzminRate_le_twentyThree_div_twentyFour`, `GenContFract.genKuzminRate_lt_one`: strict `1 / N` scaling and uniform sub-unit bounds for `N ≥ 1`.
- `GenContFract.lipschitzOnWith_genGaussMarkovOp`, `GenContFract.lipschitzOnWith_iterate_genGaussMarkovOp`: explicit one-step and iterated Lipschitz contraction of `genGaussMarkovOp N` on `[0, 1]`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.LipschitzContraction` covering explicit rational Kuzmin–Lipschitz contraction rates theta_N, sharp 1/N scaling bounds, and uniform Lipschitz contraction of the normalized generalised Gauss–Kuzmin Markov operator. (12 declarations; Lévy 1929; Iosifescu & Kraaikamp 2002; Hensley 2006)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


### Markov Operators, Doob `h`-Transforms, and Abstract Kuzmin–Lipschitz Equidistribution

`PaperLib.Algebra.GeneralisedGaussKuzmin.MarkovOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/MarkovOperator.lean) · 41 public theorems · 2 definitions · 531 lines

Flags: 1 formalization caveat

This module develops set-restricted real Markov operators (`MeasureTheory.IsMarkovOperatorOn`), Doob `h`-transforms (`MeasureTheory.doobTransform`), and the abstract Kuzmin–Lipschitz geometric equidistribution theorem on pseudo-metric measure spaces:

- Pointwise Markov operators on a domain `s : Set α` satisfying additivity, real scalar homogeneity, monotonicity on `s`, and unit preservation, together with locality (`Set.EqOn` invariance), constant/subtraction/order/interval-sandwich bounds, absolute-value sublinearity, composition closure, and iterate closure.
- Doob `h`-conjugacy `(P u)(x) = L(u · h)(x) / h(x)` characterizing when `doobTransform L h` is a Markov operator via positive eigenfunctions `L h = h` on `s` and relating `n`-fold iterates of `doobTransform L h` and `L`.
- Abstract Kuzmin–Lipschitz geometric equidistribution: when an operator contracts the Lipschitz seminorm on a bounded measurable set `s` by a factor `θ` while preserving weighted integrals against a probability density `ρ` on `s`, its iterates converge geometrically (and uniformly on `s` when `θ < 1`) to the `ρ`-weighted integral.

**Main declarations**

- `MeasureTheory.IsMarkovOperatorOn`: predicate that `P : (α → ℝ) → (α → ℝ)` is additive, `ℝ`-homogeneous, monotone on `s`, and preserves `1` on `s`.
- `MeasureTheory.doobTransform`: Doob `h`-transform `u ↦ fun x ↦ L (fun y ↦ u y * h y) x / h x`.
- `MeasureTheory.IsMarkovOperatorOn.mem_Icc_of_mem_Icc`, `MeasureTheory.IsMarkovOperatorOn.comp`, `MeasureTheory.IsMarkovOperatorOn.iterate`: Kuzmin interval sandwich bound and semigroup closure.
- `MeasureTheory.isMarkovOperatorOn_doobTransform_iff`, `MeasureTheory.iterate_doobTransform_mul`, `MeasureTheory.iterate_doobTransform_apply`, `MeasureTheory.iterate_eq_iterate_doobTransform_mul`: Doob Markov criterion and iterate conjugacy.
- `MeasureTheory.lipschitzOnWith_iterate_of_contract`, `MeasureTheory.abs_sub_setIntegral_le_of_lipschitzOnWith`, `MeasureTheory.setIntegral_iterate_mul_eq_of_lipschitz_contract`, `MeasureTheory.abs_iterate_sub_setIntegral_le`, `MeasureTheory.abs_iterate_sub_setIntegral_le_of_lipschitz_contract`, `MeasureTheory.tendstoUniformlyOn_iterate_of_lipschitz_contract`, `MeasureTheory.tendsto_iterate_of_lipschitz_contract`: abstract Kuzmin–Lipschitz geometric equidistribution and uniform/pointwise convergence.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.MarkovOperator` covering set-restricted positive Markov operators, Doob h-transforms, and abstract Kuzmin–Lipschitz geometric equidistribution on pseudo-metric measure spaces. (41 declarations; Baladi 2000; Boyarsky & Góra 1997; Iosifescu & Kraaikamp 2002)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Boyarsky & Góra 1997](https://doi.org/10.1007/978-1-4612-2024-4), *Laws of Chaos*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*


### Admissible Denominator Residue Pairs and Continuant Step Permutations

`PaperLib.Algebra.GeneralisedGaussKuzmin.ModuloState` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/ModuloState.lean) · 38 public theorems · 6 definitions · 663 lines

This module develops the finite modular state space and continuant step dynamics for regular continued-fraction convergent denominators modulo `v ≥ 2`:

1. **Admissible denominator-pair space and fiber multiplicities**: defines `admissibleModPairs v` (`G_v`), its cardinality `admissibleModPairCard v` (`k(v)`), and the marginal fiber multiplicity `admissibleModFiberCard v u` (`m(u, v)`), proving fiber partition identities, lower bounds `1 ≤ m(u, v) ≤ v` and `v + 1 ≤ k(v)`, `m(1, v) = v`, and exact `v = 2` evaluations.
2. **Continuant step permutation and uniform five-step transitivity**: constructs the bijection `continuantModStep v a` (`τ_{v, a}`) on `G_v` with explicit inverse, proves that consecutive convergent denominator residues `(q_{n-1}(x) mod v, q_n(x) mod v)` lie in `G_v` and evolve via `continuantModStep` on `[0, 1)`, and establishes uniform five-step transitivity over digits in `{1, …, v}` for all `v ≥ 2`.

**Main declarations**

- `GenContFract.admissibleModPairs`, `GenContFract.admissibleModPairCard`, `GenContFract.admissibleModFiberCard`, `GenContFract.continuantModStep`: admissible residue-pair space `G_v`, total cardinality `k(v)`, marginal fiber multiplicity `m(u, v)`, and continuant step permutation `τ_{v, a}`.
- `GenContFract.one_le_admissibleModFiberCard`, `GenContFract.admissibleModFiberCard_le`, `GenContFract.sum_admissibleModFiberCard_eq`, `GenContFract.admissibleModFiberCard_one`, `GenContFract.add_one_le_admissibleModPairCard`, `GenContFract.convDenModPair`, `GenContFract.convDenModPair_succ`, `GenContFract.exists_five_step_continuantModStep`: arithmetic bounds, denominator residue evolution, and uniform five-step transitivity on `G_v`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.ModuloState` covering admissible residue pairs modulo v >= 2, fiber multiplicities, and invertible continuant step permutations for modular continued-fraction denominator dynamics. (38 declarations; Hensley 2006; Kesten 1966; Iosifescu & Kraaikamp 2002)

**Sources**: [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Olds 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Kesten 1966](https://doi.org/10.4064/aa-12-2-193-212), *On a conjecture of Erdös and Szüsz related to uniform distribution mod 1*


### Ergodicity of Nakada's Natural Extension and Jager's Equidistribution Theorem

`PaperLib.Algebra.GeneralisedGaussKuzmin.NakadaErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/NakadaErgodicity.lean) · 21 public theorems · 9 definitions · 1,204 lines

This module proves ergodicity of Nakada's planar natural extension `(\Omega, \bar\nu_G, \mathcal{G})` and establishes Jager's almost-sure equidistribution theorem for the `\mathcal{G}`-orbits of the basepoints `(x, 0)`:

- Defines the symmetric backward Nakada map `nakadaInvMap`, the full-measure bijective irrational core `nakadaIrrDomain = ((0, 1) \ ℚ)^2`, and the measurable equivalence `nakadaIrrEquiv` agreeing `\bar\nu_G`-almost everywhere with `nakadaMap`.
- Constructs a measure-preserving isomorphism between `(\Omega, \bar\nu_G, \mathcal{G})` and Rokhlin's bilateral natural extension `(BilateralExtension gaussMap, bilateralShift gaussMap)` to deduce `Ergodic nakadaMap nakadaMeasure` from `ergodic_gaussMap`.
- Proves exponential 2-step contraction `|\mathcal{G}^n(x, y).2 - \mathcal{G}^n(x, 0).2| ≤ (1 / 2) ^ (n / 2)` along irrational basepoints and combines this with `ae_tendsto_perturbed_occupationMeasure_map_of_ergodic` to prove Jager's theorem: for Lebesgue-a.e. `x ∈ [0, 1)`, the empirical occupation measures of `t ↦ \mathcal{G}^t(x, 0)` converge weakly to `\bar\nu_G`, hitting indicators converge to `\bar\nu_G.real Δ` for every `\bar\nu_G`-continuity set `Δ`, and cumulative first-return times satisfy `j_n(Δ, (x, 0)) / n → 1 / \bar\nu_G.real Δ`.

**Main declarations**

- **Backward map, irrational core, and ergodicity**: `GenContFract.nakadaInvMap`, `GenContFract.nakadaInvMap_def`, `GenContFract.nakadaInvMap_of_ne_zero`, `GenContFract.measurable_nakadaInvMap`, `GenContFract.nakadaIrrDomain`, `GenContFract.nakadaIrrDomain_def`, `GenContFract.measurableSet_nakadaIrrDomain`, `GenContFract.nakadaIrrDomain_subset_nakadaDomain`, `GenContFract.nakadaMeasure_nakadaIrrDomain_compl`, `GenContFract.nakadaMap_mem_nakadaIrrDomain`, `GenContFract.nakadaInvMap_mem_nakadaIrrDomain`, `GenContFract.nakadaInvMap_nakadaMap_of_mem`, `GenContFract.nakadaMap_nakadaInvMap_of_mem`, `GenContFract.nakadaIrrEquiv`, `GenContFract.nakadaIrrEquiv_ae_eq_nakadaMap`, `GenContFract.measurePreserving_nakadaInvMap`, `GenContFract.ergodic_nakadaMap`.
- **Jager's equidistribution and return-time asymptotics**: `GenContFract.nakadaReturnTimeSum`, `GenContFract.nakadaReturnTimeSum_zero`, `GenContFract.nakadaReturnTimeSum_succ`, `GenContFract.ae_tendsto_birkhoffAverage_nakadaMap_zero`, `GenContFract.ae_tendsto_indicator_nakadaMap_zero_of_null_frontier`, `GenContFract.ae_tendsto_nakadaReturnTimeSum_div`.
- **Witnesses**: `GenContFract.nakadaMap_ergodic_separation_witness`, `GenContFract.nakadaEquidistribution_rectangle_witness`.

**Literature-linked results**

- *theorem, exact match* — Proves Jager's almost-sure planar equidistribution theorem for Nakada natural-extension orbits of (x, 0). (3 declarations; Jager 1986; Dajani & Kraaikamp 2002)
- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.NakadaErgodicity` covering ergodicity of Nakada's planar natural extension of the Gauss map and Jager's almost-sure orbit equidistribution theorem. (18 declarations; Nakada 1981; Jager 1986; Dajani & Kraaikamp 2002)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Nakada 1981](https://doi.org/10.3836/tjm/1270215165), *Metrical Theory for a Class of Continued Fraction Transformations and Their Natural Extensions*; [Jager 1986](https://doi.org/10.1016/1385-7258(86)90006-5), *The distribution of certain sequences connected with the continued fraction*


### Nakada's Natural Extension of the Gauss Map and Its Invariant Probability Measure

`PaperLib.Algebra.GeneralisedGaussKuzmin.NakadaExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/NakadaExtension.lean) · 42 public theorems · 6 definitions · 942 lines

Flags: 2 formalization caveats

This module constructs Nakada's planar natural extension `(\Omega, \bar\nu_G, \mathcal{G})` of the classical Gauss continued-fraction dynamical system `([0, 1), \nu_G, G)` over `ℝ × ℝ`, proves the exact rectangular integration formula `\bar\nu_G([0, a] × [0, b]) = \log(1 + ab) / \log 2`, establishes that both coordinate projections are measure-preserving factors onto `(ℝ, gaussMeasure)`, and proves exact Borel measure invariance of `\bar\nu_G` under `\mathcal{G}`.

**Main declarations**

- **Domain and Markov rectangles**: `GenContFract.nakadaDomain`, `GenContFract.measurableSet_nakadaDomain`, `GenContFract.closure_nakadaDomain`, `GenContFract.nakadaVerticalRect`, `GenContFract.nakadaHorizontalRect`.
- **Planar natural extension map**: `GenContFract.nakadaMap`, `GenContFract.nakadaMap_zero_left`, `GenContFract.nakadaMap_of_ne_zero`, `GenContFract.nakadaMap_fst`, `GenContFract.iterate_nakadaMap_fst`, `GenContFract.nakadaMap_snd_eq_gaussBranch`, `GenContFract.mapsTo_nakadaMap_nakadaDomain`, `GenContFract.iterate_nakadaMap_mem_nakadaDomain`, `GenContFract.measurable_nakadaMap`, `GenContFract.bijOn_nakadaMap_open_rect`.
- **Invariant density and probability measure**: `GenContFract.nakadaDensity`, `GenContFract.nakadaDensity_pole_witness`, `GenContFract.nakadaDensity_pos_of_nonneg`, `GenContFract.nakadaDensity_bounds`, `GenContFract.continuousOn_nakadaDensity`, `GenContFract.setIntegral_nakadaDensity_Icc_prod_Icc`, `GenContFract.setIntegral_nakadaDensity_nakadaDomain`, `GenContFract.nakadaMeasure`, `GenContFract.instIsProbabilityMeasureNakadaMeasure`, `GenContFract.nakadaMeasure_apply`, `GenContFract.nakadaMeasure_real_apply`, `GenContFract.nakadaMeasure_eq_zero_iff`, `GenContFract.ae_nakadaMeasure_eq`, `GenContFract.nakadaMeasure_real_Icc_prod_Icc`, `GenContFract.nakadaMeasure_real_Ico_prod_Icc`.
- **Coordinate marginals and measure preservation**: `GenContFract.measurePreserving_fst_nakadaMeasure`, `GenContFract.measurePreserving_snd_nakadaMeasure`, `GenContFract.measurePreserving_nakadaMap`, `GenContFract.nakadaMeasure_preimage_nakadaMap`.
- **Concrete witnesses**: `GenContFract.nakadaMap_eval_witness`, `GenContFract.nakadaMeasure_Icc_witness`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.NakadaExtension` covering Nakada's planar natural extension of the classical Gauss continued-fraction map, its invariant probability density 1 / (log 2 * (1 + xy)^2), rectangular measure formula, and factor projections. (43 declarations; Nakada 1981; Dajani & Kraaikamp 2002; Iosifescu & Kraaikamp 2002)

**Sources**: [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Nakada 1981](https://doi.org/10.3836/tjm/1270215165), *Metrical Theory for a Class of Continued Fraction Transformations and Their Natural Extensions*


### Quantitative Khinchin–Lévy Concentration and Classical Gauss–Kuzmin Mixing

`PaperLib.Algebra.GeneralisedGaussKuzmin.PsiMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/PsiMixing.lean) · 12 public theorems · 1 definitions · 1,425 lines

This module re-exports `PaperLib.Algebra.GeneralisedGaussKuzmin.TailMixing` (absolute continuity equivalence, exponential $\psi$-mixing of cylinders and $\mathcal{F}_0^n$ events, tail-$\sigma$-algebra total-variation convergence, `gaussMap^[2]` ergodicity, and the single-digit tail bound) and establishes the quantitative Khinchin–Lévy theorem for regular continued-fraction convergent denominators `Dynamics.convDen x k`:

1. **Exact Khinchin–Lévy logarithmic moment**: via the geometric expansion of `(1 + x)⁻¹` and term-by-term integration of `x ^ n * (-Real.log x)` on `[0, 1]`, we prove `∫ x in Icc 0 1, (-Real.log x) / (1 + x) = Real.pi ^ 2 / 12` and deduce `∫ x, (-Real.log x) ∂gaussMeasure = Real.pi ^ 2 / (12 * Real.log 2)`.
2. **Exact Gauss-orbit product identity**: for every irrational `x ∈ [0, 1)` and `k : ℕ`, `∏ j ∈ Finset.range k, gaussMap^[j] x = 1 / (q_k(x) + T^k(x) * q_{k-1}(x))`, yielding the uniform logarithmic discrepancy bound `|Real.log (Dynamics.convDen x k) - ∑ j < k, (-Real.log (gaussMap^[j] x))| ≤ Real.log 2`.
3. **Quantitative Khinchin–Lévy concentration**: truncating `-Real.log x` at `δ_k = (k + 2)⁻²` and bounding the `L^2(gaussMeasure)` variance of the centered Birkhoff sum via exponential correlation decay (`abs_integral_comp_iterate_genGaussMap_mul_sub_le`), we prove that for every finite Borel measure `μ ≪ volume.restrict (Icc 0 1)` (or `μ ≪ gaussMeasure`), `μ.real {x ∈ Ico 0 1 | (k : ℝ) ^ (3 / 4) < |log q_k(x) - (π ^ 2 / (12 * log 2)) * k|} → 0` as `k → ∞`.
4. **Domain-authentic non-vacuity and sharpness witnesses**: concrete separation witnesses for `digitSigmaAlgebra`, `tailSigmaAlgebra`, and `μ ≪ volume.restrict (Icc 0 1)`.

**Main declarations**

- `GenContFract.hasSum_alternating_inv_sq`, `GenContFract.setIntegral_neg_log_div_one_add_unit`, `GenContFract.integrable_neg_log_gaussMeasure`, `GenContFract.integral_neg_log_gaussMeasure`: exact Khinchin–Lévy logarithmic moment `π ^ 2 / (12 * log 2)`.
- `GenContFract.abs_cfDenSeq_mul_sub_cfNumSeq_eq_prod`, `GenContFract.mul_cfDenSeq_add_iterate_gaussMap_mul_cfDenPrev`, `GenContFract.abs_log_convDen_sub_sum_neg_log_le`: exact Gauss-orbit product identity and `log 2` discrepancy bound for `Dynamics.convDen x k`.
- `GenContFract.tendsto_gaussMeasure_real_abs_log_convDen_sub_gt`, `GenContFract.tendsto_measureReal_abs_log_convDen_sub_gt_of_ac`, `GenContFract.tendsto_measureReal_abs_log_convDen_sub_gt`: quantitative Khinchin–Lévy concentration at scale `k ^ (3 / 4)` for `gaussMeasure`, `μ ≪ gaussMeasure`, and `μ ≪ volume.restrict (Icc 0 1)`.
- `GenContFract.exists_digitSigmaAlgebra_measurable_and_not`, `GenContFract.exists_measure_ac_volume_and_not`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.PsiMixing` covering quantitative Khinchin–Lévy exponential concentration bounds and classical Gauss–Kuzmin psi-mixing consequences. (12 declarations; Iosifescu & Kraaikamp 2002; Lévy 1929; Lévy 1936; Rohlin 1964)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*; [Lévy 1936](https://openalex.org/W2427608511), *Sur le développement en fraction continue d'un nombre choisi au hasard*; [Rohlin 1964](https://doi.org/10.1090/trans2/039/01), *Exact endomorphisms of a Lebesgue space*


### Skew-Product Gauss–Kuzmin BV Operator and Spectral Gap

`PaperLib.Algebra.GeneralisedGaussKuzmin.SkewProductBV` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/SkewProductBV.lean) · 14 public theorems · 10 definitions · 1,423 lines

This module defines the skew-product Gauss–Kuzmin Markov operator `kestenMarkovCLM v` on the bounded-variation fiber space `{p : Fin v × Fin v // p ∈ admissibleModPairs v} → BoundedVariationFun (Set.Ico (0 : ℝ) 1) ℝ` and establishes its exponential BV spectral gap via Birkhoff projective cone contraction:

1. **Skew-product BV Markov operator (`GenContFract.kestenMarkovCLM`)**: proves constant unit family preservation (`kestenMarkovCLM_unit`), pointwise nonnegativity (`kestenMarkovCLM_nonneg`), and normalized joint expectation invariance (`kestenJointIntegral_kestenMarkovCLM`) under `Dynamics.restrictIcoMeasure gaussMeasure`.
2. **Joint Lasota–Yorke inequality (`GenContFract.sum_variation_kestenMarkovCLM_le`)**: obtains the contraction factor `19 / 24` across the finite fiber sum by reindexing over the bijections `continuantModStep v (j + 1)`.
3. **Uniform covering lower bound and BV spectral gap** (in `SkewSpectralGap`): combines continued-fraction cylinder embedding with five-step transitivity on `admissibleModPairs v` and Hilbert projective metric contraction on an invariant pointed BV cone.

**Main declarations**

- `GenContFract.kestenMarkovFun`, `GenContFract.kestenMarkovCLM`, `GenContFract.kestenUnitFamily`, `GenContFract.kestenJointIntegral`: skew-product Markov operator, constant unit family, and normalized joint expectation functional.
- `GenContFract.kestenMarkovCLM_unit`, `GenContFract.kestenMarkovCLM_nonneg`, `GenContFract.kestenJointIntegral_unit`, `GenContFract.kestenJointIntegral_kestenMarkovCLM`: Markov preservation and expectation invariance.
- `GenContFract.sum_variation_kestenMarkovCLM_le`: joint Lasota–Yorke inequality (`ρ = 19 / 24`).
- `GenContFract.kestenMarkovCLM_ge_single_branch`: single-branch positive lower bound for `kestenMarkovCLM v`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.SkewProductBV` covering the skew-product Gauss–Kuzmin Markov operator on modular bounded-variation fiber spaces, joint Lasota–Yorke inequalities, and Koopman adjoint duality. (14 declarations; Lasota & Yorke 1973; Baladi 2000; Hensley 2006; Iosifescu & Kraaikamp 2002)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Lasota & Yorke 1973](https://doi.org/10.1090/s0002-9947-1973-0335758-1), *On the existence of invariant measures for piecewise monotonic transformations*


### Exponential BV Spectral Gap for the Skew-Product Gauss–Kuzmin Operator

`PaperLib.Algebra.GeneralisedGaussKuzmin.SkewSpectralGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/SkewSpectralGap.lean) · 2 public theorems · 4 definitions · 1,338 lines

This module proves the uniform covering lower bound (`GenContFract.kestenMarkovCLM_covering_lower_bound`) and the exponential BV spectral gap (`GenContFract.kestenMarkovCLM_spectral_gap`) for `GenContFract.kestenMarkovCLM v` (`v ≥ 2`) via Hilbert projective metric contraction on an invariant pointed BV cone.

**Main declarations**

- `GenContFract.kestenMarkovCLM_covering_lower_bound`: uniform covering lower bound across all admissible residue-pair fibers `G_v` on finite collections of open subintervals of `[0, 1)`.
- `GenContFract.kestenMarkovCLM_spectral_gap`: exponential convergence of `(kestenMarkovCLM v ^ p) W` in BV norm to `(kestenJointIntegral v W) • kestenUnitFamily v` for all `W` and `p : ℕ`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.SkewSpectralGap` covering uniform covering lower bounds and exponential bounded-variation spectral gap for the skew-product Gauss–Kuzmin operator via Hilbert projective cone contraction. (2 declarations; Baladi 2000; Lasota & Yorke 1973; Hensley 2006; Iosifescu & Kraaikamp 2002)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Lasota & Yorke 1973](https://doi.org/10.1090/s0002-9947-1973-0335758-1), *On the existence of invariant measures for piecewise monotonic transformations*


### Exponential $\psi$-Mixing, Tail-$\sigma$-Algebra Equidistribution, and `gaussMap^[2]` Ergodicity

`PaperLib.Algebra.GeneralisedGaussKuzmin.TailMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/TailMixing.lean) · 32 public theorems · 5 definitions · 1,284 lines

Flags: 1 formalization caveat

This module establishes exponential $\psi$-mixing, tail-$\sigma$-algebra total-variation convergence, `gaussMap^[2]` ergodicity, and single-digit tail bounds for the classical Gauss continued-fraction system `(ℝ, gaussMeasure, gaussMap)`:

1. **Absolute continuity equivalence**: `μ ≪ gaussMeasure ↔ μ ≪ volume.restrict (Icc 0 1)` for Borel measures `μ` on `ℝ`, nullity of `ℚ` under `gaussMeasure`, and small-set vanishing under `μ ≪ ν`.
2. **Exponential $\psi$-mixing of cylinders and $\mathcal{F}_0^n$ events**: using `abs_setIntegral_preimage_iterate_genGaussMap_measure_sub_le` and a uniform Lipschitz bound (`K = 6`) on the normalized cylinder Jacobian `cylinderJacobian a n`, we prove `|gaussMeasure.real (I ∩ gaussMap^[n + k] ⁻¹' B) - gaussMeasure.real I * gaussMeasure.real B| ≤ 12 * (23 / 24) ^ k * gaussMeasure.real I * gaussMeasure.real B` for every cylinder `I = cylinder a n` and Borel set `B`, and extend to all events in `digitSigmaAlgebra n`.
3. **Tail-$\sigma$-algebra total-variation convergence (`[IK, p. 166]`)**: for any Borel probability measure `μ` with `μ ≪ gaussMeasure` (equivalently `μ ≪ volume.restrict (Icc 0 1)`), `⨆ A : {A // MeasurableSet[tailSigmaAlgebra n] A}, |μ.real A.1 - gaussMeasure.real A.1| → 0`.
4. **Ergodicity of `gaussMap^[2]` and Birkhoff averages**: `IsStronglyMixing (gaussMap^[2]) gaussMeasure`, `Ergodic (gaussMap^[2]) gaussMeasure`, and `μ`-a.e. Birkhoff convergence for any `μ ≪ gaussMeasure`.
5. **Single-digit tail bound**: `gaussMeasure.real {x ∈ Ico 0 1 | t ≤ (cfDigit x j : ℝ)} ≤ (2 / Real.log 2) / t` for `1 ≤ j` and `0 < t`.

**Main declarations**

- `GenContFract.volume_restrict_Icc_absolutelyContinuous_gaussMeasure`, `GenContFract.gaussMeasure_absolutelyContinuous_volume_restrict_Icc`, `GenContFract.absolutelyContinuous_gaussMeasure_iff_volume_restrict_Icc`, `GenContFract.tendsto_measureReal_of_absolutelyContinuous`.
- `GenContFract.digitSigmaAlgebra`, `GenContFract.digitAtom`, `GenContFract.abs_gaussMeasure_real_cylinder_inter_preimage_sub_le`, `GenContFract.abs_gaussMeasure_real_digitSigmaAlgebra_inter_preimage_sub_le`.
- `GenContFract.tailSigmaAlgebra`, `GenContFract.tendsto_iSup_abs_measureReal_sub_tailSigmaAlgebra`, `GenContFract.tendsto_iSup_abs_measureReal_sub_tailSigmaAlgebra_of_ac_volume`, `GenContFract.forall_abs_measureReal_sub_lt_of_tailSigmaAlgebra`.
- `MeasureTheory.IsStronglyMixing.iterate`, `GenContFract.isStronglyMixing_iterate_two_gaussMap`, `GenContFract.ergodic_iterate_two_gaussMap`, `GenContFract.ae_tendsto_birkhoffAverage_iterate_two_gaussMap_of_ac`.
- `GenContFract.gaussMeasure_real_cfDigit_ge_le`, `GenContFract.gaussMeasure_real_cfDigit_ge_le_four`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.TailMixing` covering exponential psi-mixing of cylinder events, tail-sigma-algebra total-variation decay, exactness and ergodicity of gaussMap^[2], and single-digit tail bounds. (32 declarations; Iosifescu & Kraaikamp 2002; Rohlin 1964; Lévy 1929; Dajani & Kraaikamp 2002)

**Sources**: [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Dajani & Kraaikamp 2002](https://doi.org/10.5948/upo9781614440277), *Ergodic Theory of Numbers*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory with a view towards Number Theory*; [Rohlin 1964](https://doi.org/10.1090/trans2/039/01), *Exact endomorphisms of a Lebesgue space*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


### Generalised Gauss–Kuzmin Transfer Operator, Doob Normalization, and Koopman Duality

`PaperLib.Algebra.GeneralisedGaussKuzmin.TransferOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GeneralisedGaussKuzmin/TransferOperator.lean) · 70 public theorems · 6 definitions · 933 lines

Flags: 6 formalization caveats

This module develops `GenContFract.genGaussTransferOp`, its Doob-normalized Markov operator `GenContFract.genGaussMarkovOp` with respect to `GenContFract.genGaussKernel`, and Koopman–Perron–Frobenius adjoint duality on `[0, 1]`:

- The weight kernel `h_α(x) = (α + x)⁻¹`, the unnormalized transfer operator `(L_N f)(x)`, and the normalized Markov operator `(P_N u)(x)` with weights `(N + x) / ((N + j + x) * (N + j + 1 + x))`.
- Absolute summability on `[0, 1]` for bounded functions, exact fixed points `L_N h_N = h_N` and `P_N 1 = 1`, unconditional Doob normalization `P_N = doobTransform L_N h_N`, `n`-fold iterate conjugacy, and preservation of continuity, measurability, and Kuzmin interval bounds on `[0, 1]`.
- One-step and iterated `L¹([0, 1])` Koopman adjoint duality between `genGaussMap N` and `genGaussTransferOp N`, Borel preimage transport, and stationary kernel expectation invariance.

**Main declarations**

- `GenContFract.genGaussKernel`, `GenContFract.gaussKernel`: invariant weight kernel `x ↦ (α + x)⁻¹` and classical specialization `x ↦ (1 + x)⁻¹`.
- `GenContFract.genGaussTransferOp`, `GenContFract.gaussTransferOp`: generalised and classical Gauss–Kuzmin Ruelle–Perron–Frobenius transfer operators.
- `GenContFract.genGaussMarkovOp`, `GenContFract.gaussMarkovOp`: Doob-normalized generalised and classical Gauss–Kuzmin Markov operators.
- `GenContFract.genGaussTransferOp_genGaussKernel`, `GenContFract.genGaussMarkovOp_one`, `GenContFract.genGaussMarkovOp_eq_doobTransform`, `GenContFract.iterate_genGaussMarkovOp_mul_kernel`, `GenContFract.iterate_genGaussTransferOp_eq`: eigenfunction fixed point, unit preservation, Doob representation, and iterate conjugacy.
- `GenContFract.setIntegral_comp_genGaussMap_mul`, `GenContFract.setIntegral_comp_iterate_genGaussMap_mul`, `GenContFract.setIntegral_preimage_iterate_genGaussMap`, `GenContFract.setIntegral_genGaussMarkovOp_mul_kernel`: Koopman adjoint duality and stationary kernel expectation invariance.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GeneralisedGaussKuzmin.TransferOperator` covering the generalised Gauss–Kuzmin Ruelle–Perron–Frobenius transfer operator, Doob-normalized Markov operator, weight kernel h_alpha(x) = (alpha + x)^{-1}, and Koopman–Perron–Frobenius duality. (70 declarations; Baladi 2000; Iosifescu & Kraaikamp 2002; Lévy 1929)

**Sources**: [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Iosifescu & Kraaikamp 2002](https://doi.org/10.1007/978-94-015-9940-5), *Metrical Theory of Continued Fractions*; [Boyarsky & Góra 1997](https://doi.org/10.1007/978-1-4612-2024-4), *Laws of Chaos*; [Lévy 1929](https://doi.org/10.24033/bsmf.1150), *Sur les lois de probabilité dont dépendent les quotients complets et incomplets d'une fraction continue*


