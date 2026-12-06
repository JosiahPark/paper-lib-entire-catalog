# Steinhaus Multiplicative

Area `PaperLib.NumberTheory.SteinhausMultiplicative` of DeepMind's PaperLib: 16 modules, 167 public theorems, 27 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticPillars` | 14 | Asymptotic Steinhaus Moment Pillars, Uniform Sathe–Selberg Shells, and Dirichlet Sidon Bounds |
| `Basic` | 88 | Steinhaus Multiplicative Characters, Prime-Factor Shells, and Elementary Bounds |
| `FullIntervalSidon` | 1 | Full-Interval Dirichlet Sidon Asymptotic |
| `HomogeneousLower` | 1 | Bondarenko–Seip Homogeneous Steinhaus First-Moment Lower Bound |
| `HomogeneousSidon` | 1 | Balasubramanian–Calado–Queffélec Homogeneous Dirichlet Sidon Bounds |
| `HomogeneousSidonLower` | 7 | Homogeneous Dirichlet Sidon Lower Bound on $\Omega$-Shells |
| `HomogeneousSidonSlice` | 3 | Block-Fourier Projection and Spliced Weissler–Sidon Slice Bound |
| `IntervalSidonLower` | 1 | Smooth-Shell Kahane–Salem–Zygmund Lower Bound for the Full-Interval Dirichlet Sidon Constant |
| `IntervalSidonSlice` | 14 | Smooth–Rough Exponent Splitting and Homogeneous Polytorus Slice Estimates |
| `LandauShell` | 17 | Fixed-$m$ Landau Asymptotics for $\Omega$-Shells and Steinhaus First Moments |
| `RoughOmegaShell` | 3 | Rough-Prime Homogeneous $\Omega$-Shells and Rankin–Mertens Upper Bound |
| `ShellReciprocalLower` | 1 | Abel-Summation Reciprocal Lower Bound on Homogeneous $\Omega$-Shells |
| `ShellReciprocalMoments` | 7 | Reciprocal Moments, Rankin–Mertens Bounds, and Pair Energy on Homogeneous $\Omega$-Shells |
| `SmoothRoughEnergy` | 5 | Smooth/Rough Product-Torus Splitting and Pair Energy for Steinhaus Shells |
| `UniformSatheSelberg` | 1 | Selberg's Uniform Sathe–Selberg Bounds on Homogeneous $\Omega$-Shells |
| `UniformShellLower` | 3 | Uniform Sathe–Selberg Lower Bound on Homogeneous $\Omega$-Shells |

### Asymptotic Steinhaus Moment Pillars, Uniform Sathe–Selberg Shells, and Dirichlet Sidon Bounds

`PaperLib.NumberTheory.SteinhausMultiplicative.AsymptoticPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/AsymptoticPillars.lean) · 14 public theorems · 0 definitions · 576 lines

Flags: **1 megatheorem** (stated, not proved) · 4 results depend on megatheorems

This module collects the asymptotic analytic and probabilistic number theory results governing Steinhaus random multiplicative functions on intervals and homogeneous prime-factor shells together with their direct quantitative corollaries:

1. **Harper's full-interval Steinhaus first-moment bounds** (`megatheorem` + corollaries): two-sided Gaussian-multiplicative-chaos order $\Theta(\sqrt{x} / (\log\log x)^{1/4})$ for `steinhausIntervalMoment x` on $x \ge 16$, global extensions to $x \ge 2$ and $x \ge 3$, asymptotic `IsBigO` bound on `atTop`, and Helson's $o(\sqrt{x})$ cancellation limit.
2. **Bondarenko–Seip homogeneous Steinhaus lower bound and Selberg's uniform Sathe–Selberg shell estimates (standard Lean axioms)**: universal constant $c_{\mathrm{BS}} > 0$ bounding `steinhausFirstMoment` of `omegaShell m x` below by $c_{\mathrm{BS}}\sqrt{|N_\Omega(m, x)|}$ uniformly for $1 \le m \le \frac{\log\log x}{2 e}$ (proved unconditionally in `HomogeneousLower`), Selberg's uniform counting bounds on `omegaShell m x` for $1 \le m \le (2 - \delta)\log\log x$ ($\delta \in (0, 2)$) deduced from `UniformSatheSelberg`, elementary dyadic nonemptiness of subcritical shells, and the synthesized two-sided uniform shell order on $1 \le m \le \frac{\log\log x}{2 e}$ across all $x \ge 16$.
3. **Asymptotic Dirichlet Sidon constants (standard Lean axioms)**: the Defant–Frerick–Ortega-Cerdà–Ounaïes–Seip full-interval limit $\frac{\log(\sqrt{x} / \mathrm{Sid}_{\mathrm{Dir}}(\{1, \dots, \lfloor x\rfloor\}))}{\sqrt{\log x \log\log x}} \to \frac{1}{\sqrt{2}}$ deduced from `FullIntervalSidon` with its two-sided $\varepsilon$-exponential bounds, and the Balasubramanian–Calado–Queffélec $m$-homogeneous shell Sidon bounds $\Theta_m(x^{(m - 1)/(2 m)} / (\log x)^{(m - 1)/2})$ deduced from `HomogeneousSidon` with their `IsBigO` consequence.

**Megatheorems (literature results taken as axioms)**

- `harper_steinhaus_first_moment_bounds` — Harper's Steinhaus First-Moment Bounds [Harper 2020]

**Main declarations**

- `SteinhausMultiplicative.two_pow_mem_omegaShell_of_le_log_log`, `SteinhausMultiplicative.steinhausFirstMoment_omegaShell_elementary_bounds`
- `SteinhausMultiplicative.harper_steinhaus_first_moment_bounds`, `SteinhausMultiplicative.steinhausIntervalMoment_bounds_from_two`, `SteinhausMultiplicative.steinhausIntervalMoment_bounds_from_three`, `SteinhausMultiplicative.steinhausIntervalMoment_isBigO`, `SteinhausMultiplicative.tendsto_steinhausIntervalMoment_div_sqrt_zero`
- `SteinhausMultiplicative.bondarenko_seip_homogeneous_steinhaus_lower_bound`, `SteinhausMultiplicative.bondarenko_seip_two_sided_bounds`, `SteinhausMultiplicative.selberg_uniform_omega_shell_bounds`, `SteinhausMultiplicative.uniform_steinhausFirstMoment_omegaShell_bounds`
- `SteinhausMultiplicative.dfos_dirichlet_sidon_asymptotic`, `SteinhausMultiplicative.dfos_dirichlet_sidon_bounds`, `SteinhausMultiplicative.balasubramanian_calado_queffelec_homogeneous_sidon_bounds`, `SteinhausMultiplicative.dirichletSidonConstant_omegaShell_isBigO`

**Literature-linked results**

- *theorem, exact match* — States Harper's theorem that the first absolute moment of a Steinhaus random multiplicative function up to x has exact order sqrt(x) / (log log x)^(1/4). (1 declaration; Harper 2020)
- *theorem, exact match* — Proves the Bondarenko-Seip uniform square-root lower bound and two-sided Steinhaus first-moment bounds on homogeneous Omega-shells. (3 declarations; Bondarenko & Seip 2015; Selberg 1954)
- *theorem, exact match* — Proves Selberg's uniform Sathe-Selberg two-sided counting bounds for homogeneous prime-factor shells. (1 declaration; Selberg 1954)
- *theorem, exact match* — Proves the Defant-Frerick-Ortega-Cerdà-Ounaïes-Seip full-interval asymptotic and two-sided bounds for the Dirichlet Sidon constant. (2 declarations; Defant, Frerick, Ortega-Cerdà et al. 2011; Brevig 2014)
- *theorem, exact match* — Proves the Balasubramanian-Calado-Queffélec two-sided asymptotic order of the Dirichlet Sidon constant on m-homogeneous Omega-shells. (2 declarations; Balasubramanian, Calado & Queffélec 2006; Brevig 2014)
- *theorem, close match* — Derives global interval Steinhaus moment bounds and Helson's o(sqrt(x)) cancellation law from Harper's first-moment pillar alongside elementary shell bounds. (6 declarations; Harper 2020; Bondarenko & Seip 2015)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Harper 2020](https://doi.org/10.1017/fmp.2019.7), *Moments of random multiplicative functions, I: Low moments, better than squareroot cancellation, and critical multiplicative chaos*; [Bondarenko & Seip 2015](https://doi.org/10.1112/s0025579315000236), *Helson's problem for sums of a random multiplicative function*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Brevig 2014](https://doi.org/10.1016/j.bulsci.2013.12.002), *On the Sidon constant for Dirichlet polynomials*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*


### Steinhaus Multiplicative Characters, Prime-Factor Shells, and Elementary Bounds

`PaperLib.NumberTheory.SteinhausMultiplicative.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/Basic.lean) · 88 public theorems · 13 definitions · 1,293 lines

This module develops the foundational harmonic-analytic and multiplicative-number-theoretic core for Steinhaus random multiplicative functions on the countable polytorus $\mathbb{T}^{\mathbb{N}} = (\mathbb{N} \to \mathrm{Circle})$ equipped with its normalized Haar probability measure `TauCeti.haarProb (ℕ → Circle)`:

1. **Prime enumeration, prime-exponent valuations, $\Omega$-shells, Steinhaus characters, and Dirichlet Sidon constants**: strictly increasing prime enumeration `nthPrime`, finitely supported prime-exponent vector `primeExpFinsupp`, homogeneous total-multiplicity shell `omegaShell` and ball `omegaBall`, Steinhaus monomial character `steinhausChar`, first absolute moments `steinhausFirstMoment` and `steinhausIntervalMoment`, character spectrum `dirichletSpectrum`, and finite Sidon constant `dirichletSidonConstant`.
2. **Finite-prime torus pushforward bridge**: coordinate truncation `truncTorus` pushing `TauCeti.haarProb (ℕ → Circle)` forward to `TauCeti.haarProb (Fin r → Circle)`, truncated exponent vectors `truncExpVec`, prime-index support bounds via `Nat.primeCounting`, and exact identifications of `steinhausFirstMoment` and `dirichletSidonConstant` with finite-dimensional polytorus integrals and `PontryaginDual.torusSpectrum` Sidon constants.
3. **Second moment, exact small-$x$ evaluations, and Weissler bounded-$\Omega$ bounds**: Parseval second-moment identity, $1 \le M_1(J) \le \sqrt{|J|}$ on nonempty subsets of $\mathbb{N}_+$, exact evaluations $M_1(\{1\}) = 1$ and $M_1(\{1, 2\}) = 4 / \pi$, and the universal Weissler hypercontractive lower bound $2^{-m/2}\sqrt{|J|} \le M_1(J) \le \sqrt{|J|}$ for $\Omega(n) \le m$ on $J$.
4. **Hypothesis-sharpness obstructions at $m = 0$ and above $2 \log\log x$**: degeneration of `omegaShell 0 x` to `{1}`, exact evaluation along dyadic powers $x_m = 2^m$ where the Sathe–Selberg main term tends to $0$, and exponential blow-up inside the logarithmic scale $m = 8k + 1$, $x_k = \exp(\exp k)$.
5. **Elementary Dirichlet Sidon bounds and prime-shell Sidon exactness**: two-sided bounds $1 \le \mathrm{Sid}_{\mathrm{Dir}}(J) \le \sqrt{|J|}$ on nonempty subsets of $\mathbb{N}_+$ and exact evaluation $\mathrm{Sid}_{\mathrm{Dir}}(N_\Omega(1, x)) = 1$ for all $x \ge 2$.

**Main declarations**

- `SteinhausMultiplicative.nthPrime`, `SteinhausMultiplicative.primeExpFinsupp`, `SteinhausMultiplicative.omegaShell`, `SteinhausMultiplicative.omegaBall`, `SteinhausMultiplicative.steinhausChar`, `SteinhausMultiplicative.steinhausFirstMoment`, `SteinhausMultiplicative.steinhausIntervalMoment`, `SteinhausMultiplicative.dirichletSpectrum`, `SteinhausMultiplicative.dirichletSidonConstant`
- `SteinhausMultiplicative.truncTorus`, `SteinhausMultiplicative.map_truncTorus_haarProb`, `SteinhausMultiplicative.truncExpVec`, `SteinhausMultiplicative.exists_prime_index_bound`, `SteinhausMultiplicative.steinhausFirstMoment_eq_torus_integral`, `SteinhausMultiplicative.dirichletSidonConstant_eq_torus_sidonConstant`, `SteinhausMultiplicative.image_truncExpVec_omegaShell_one`
- `SteinhausMultiplicative.integral_norm_sq_steinhausChar_sum`, `SteinhausMultiplicative.steinhausFirstMoment_bounds_of_nonempty`, `SteinhausMultiplicative.steinhausFirstMoment_pair_one_two`, `SteinhausMultiplicative.steinhausIntervalMoment_eq_four_div_pi`, `SteinhausMultiplicative.steinhausFirstMoment_bounds_of_cardFactors_le`
- `SteinhausMultiplicative.omegaShell_zero`, `SteinhausMultiplicative.tendsto_steinhausFirstMoment_omegaShell_zero_div_sqrt`, `SteinhausMultiplicative.omegaShell_two_pow`, `SteinhausMultiplicative.tendsto_satheSelberg_scale_two_pow_zero`, `SteinhausMultiplicative.tendsto_omegaShell_two_pow_ratio_atTop`, `SteinhausMultiplicative.tendsto_omegaShell_log_scale_ratio_atTop`
- `SteinhausMultiplicative.dirichletSidonConstant_bounds_of_nonempty`, `SteinhausMultiplicative.dirichletSidonConstant_omegaShell_one`

**Literature-linked results**

- *theorem, close match* — Establishes Haar orthogonality of Steinhaus characters, Parseval L2 identities, Cauchy-Schwarz upper bounds, and duality between Steinhaus moments and Sidon constants. (88 declarations; Harper 2020; Defant, Frerick, Ortega-Cerdà et al. 2011; Balasubramanian, Calado & Queffélec 2006; Brevig 2014)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Harper 2020](https://doi.org/10.1017/fmp.2019.7), *Moments of random multiplicative functions, I: Low moments, better than squareroot cancellation, and critical multiplicative chaos*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*; [Brevig 2014](https://doi.org/10.1016/j.bulsci.2013.12.002), *On the Sidon constant for Dirichlet polynomials*


### Full-Interval Dirichlet Sidon Asymptotic

`PaperLib.NumberTheory.SteinhausMultiplicative.FullIntervalSidon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/FullIntervalSidon.lean) · 1 public theorems · 0 definitions · 816 lines

This module proves under standard Lean axioms the Defant–Frerick–Ortega-Cerdà–Ounaïes–Seip full-interval asymptotic for the Dirichlet Sidon constant `dirichletSidonConstant`:

**Main declarations**

- `SteinhausMultiplicative.dirichlet_sidon_asymptotic`: full-interval limit $\log(\sqrt{x} / \mathrm{Sid}_{\mathrm{Dir}}(\{1, \dots, \lfloor x \rfloor\})) / \sqrt{\log x \log\log x} \to 1 / \sqrt{2}$ as $x \to \infty$.

**Literature-linked results**

- *theorem, exact match* — Proves the Defant-Frerick-Ortega-Cerdà-Ounaïes-Seip asymptotic sqrt(x) * exp(-(1/sqrt(2) + o(1)) sqrt(log x log log x)) for the full-interval Dirichlet Sidon constant. (1 declaration; Defant, Frerick, Ortega-Cerdà et al. 2011; Brevig 2014)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Brevig 2014](https://doi.org/10.1016/j.bulsci.2013.12.002), *On the Sidon constant for Dirichlet polynomials*


### Bondarenko–Seip Homogeneous Steinhaus First-Moment Lower Bound

`PaperLib.NumberTheory.SteinhausMultiplicative.HomogeneousLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/HomogeneousLower.lean) · 1 public theorems · 0 definitions · 900 lines

This module proves the universal Bondarenko–Seip lower bound $$c \sqrt{|N_\Omega(m, x)|} \le M_1\bigl(N_\Omega(m, x)\bigr)$$ uniformly for all $x \ge 16$ and $1 \le m \le \frac{\log\log x}{2 e}$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), via:

1. Smooth/rough prime-coordinate Weissler reduction (`SmoothRoughEnergy.smoothRough_weissler_lower_bound`) on `Fin r₀ → Circle`, isolating single-prime linear terms `S_poly` on rough primes $p \in (\sqrt{x}, x]$.
2. $L^1$–$L^2$–$L^4$ interpolation (`PontryaginDual.integral_sq_pow_three_le_integral_sq_mul_integral_pow_four`) combined with Parseval moments (`SmoothRoughEnergy.integral_norm_sq_omegaShell_pi`, `SmoothRoughEnergy.integral_norm_sq_mul_omegaShell_pi`), the reciprocal lower bound (`ShellReciprocalLower.sum_omegaShell_inv_ge`), GCD four-tuple energy (`SmoothRoughEnergy.sum_gcd_quad_omegaShell_energy_le`, `ShellReciprocalMoments`), and `UniformSatheSelberg`.

**Main declarations**

- `SteinhausMultiplicative.steinhausFirstMoment_omegaShell_lower_bound`

**Literature-linked results**

- *theorem, exact match* — Proves the uniform Bondarenko-Seip square-root lower bound for the first moment of a Steinhaus random multiplicative function on homogeneous Omega-shells. (1 declaration; Bondarenko & Seip 2015; Weissler 1980)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Bondarenko & Seip 2015](https://doi.org/10.1112/s0025579315000236), *Helson's problem for sums of a random multiplicative function*; [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*


### Balasubramanian–Calado–Queffélec Homogeneous Dirichlet Sidon Bounds

`PaperLib.NumberTheory.SteinhausMultiplicative.HomogeneousSidon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/HomogeneousSidon.lean) · 1 public theorems · 0 definitions · 1,190 lines

This module establishes the unconditional two-sided asymptotic order of the finite Dirichlet Sidon constant `SteinhausMultiplicative.dirichletSidonConstant` on the $m$-homogeneous prime-factor shells $N_\Omega(m, x) = \{1 \le n \le \lfloor x \rfloor : \Omega(n) = m\}$ (`SteinhausMultiplicative.omegaShell m x`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

**Main declarations**

- `SteinhausMultiplicative.homogeneous_sidon_bounds`

**Literature-linked results**

- *theorem, exact match* — Proves the Balasubramanian-Calado-Queffélec two-sided asymptotic order x^((m-1)/(2m)) / (log x)^((m-1)/2) for the Dirichlet Sidon constant on m-homogeneous shells. (1 declaration; Balasubramanian, Calado & Queffélec 2006; Defant, Frerick, Ortega-Cerdà et al. 2011; Brevig 2014)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Brevig 2014](https://doi.org/10.1016/j.bulsci.2013.12.002), *On the Sidon constant for Dirichlet polynomials*


### Homogeneous Dirichlet Sidon Lower Bound on $\Omega$-Shells

`PaperLib.NumberTheory.SteinhausMultiplicative.HomogeneousSidonLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/HomogeneousSidonLower.lean) · 7 public theorems · 1 definitions · 285 lines

This module establishes the unconditional polynomial lower bound for the finite Dirichlet Sidon constant `SteinhausMultiplicative.dirichletSidonConstant` on the $m$-homogeneous prime-factor shells $N_\Omega(m, x) = \{1 \le n \le \lfloor x \rfloor : \Omega(n) = m\}$ (`SteinhausMultiplicative.omegaShell m x`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with the prime-power reconstruction and dyadic prime-counting bounds shared with `SteinhausMultiplicative.HomogeneousSidon`.

**Main declarations**

- `SteinhausMultiplicative.prodNthPrimePow`, `SteinhausMultiplicative.prodNthPrimePow_def`, `SteinhausMultiplicative.prodNthPrimePow_pos`, `SteinhausMultiplicative.cardFactors_prodNthPrimePow`, `SteinhausMultiplicative.prodNthPrimePow_truncExpVec`, `SteinhausMultiplicative.truncExpVec_prodNthPrimePow`
- `SteinhausMultiplicative.exists_dyadic_primeCounting_upper`
- `SteinhausMultiplicative.homogeneous_sidon_lower_ge_two`

**Literature-linked results**

- *theorem, close match* — Establishes the unconditional polynomial lower bound for the Dirichlet Sidon constant on m-homogeneous prime-factor shells. (7 declarations; Balasubramanian, Calado & Queffélec 2006; Brevig 2014)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*; [Brevig 2014](https://doi.org/10.1016/j.bulsci.2013.12.002), *On the Sidon constant for Dirichlet polynomials*


### Block-Fourier Projection and Spliced Weissler–Sidon Slice Bound

`PaperLib.NumberTheory.SteinhausMultiplicative.HomogeneousSidonSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/HomogeneousSidonSlice.lean) · 3 public theorems · 1 definitions · 576 lines

This module establishes the coordinate-block coefficient slice estimate on analytic polytorus trigonometric polynomials on $\mathbb{T}^R$: partitioning prime coordinates into blocks and fixing multi-degrees with distinguished top-block degree $r \ge 1$ yields an $\ell_1$ bound combining the homogeneous polytorus Sidon inequality on the top block with Weissler's hypercontractive inequality on the remaining blocks.

**Main declarations**

- `SteinhausMultiplicative.blockDeg`, `SteinhausMultiplicative.blockDeg_def`, `SteinhausMultiplicative.sum_blockDeg`
- `SteinhausMultiplicative.sum_norm_blockFilter_le`

**Literature-linked results**

- *theorem, close match* — Proves the spliced Weissler-Sidon l1 coefficient bound for block-projected analytic trigonometric polynomials on the polytorus. (3 declarations; Defant, Frerick, Ortega-Cerdà et al. 2011; Weissler 1980; Balasubramanian, Calado & Queffélec 2006)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*; [Balasubramanian, Calado & Queffélec 2006](https://doi.org/10.4064/sm175-3-7), *The Bohr inequality for ordinary Dirichlet series*


### Smooth-Shell Kahane–Salem–Zygmund Lower Bound for the Full-Interval Dirichlet Sidon Constant

`PaperLib.NumberTheory.SteinhausMultiplicative.IntervalSidonLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/IntervalSidonLower.lean) · 1 public theorems · 2 definitions · 1,366 lines

This module proves under standard Lean axioms the lower-bound half of the Defant–Frerick–Ortega-Cerdà–Ounaïes–Seip full-interval Dirichlet Sidon asymptotic, expressed as the eventual upper bound on the normalized logarithmic ratio: for every $\varepsilon > 0$, eventually as $x \to \infty$,

**Main declarations**

- `SteinhausMultiplicative.dirichlet_sidon_lower_eventually`: for every $\varepsilon > 0$, eventually $\log(\sqrt{x} / \mathrm{Sid}_{\mathrm{Dir}}(\{1, \dots, \lfloor x \rfloor\})) / \sqrt{\log x \log\log x} \le 1 / \sqrt{2} + \varepsilon$.

**Literature-linked results**

- *theorem, exact match* — Proves the smooth-shell Kahane-Salem-Zygmund lower-bound half of the full-interval Dirichlet Sidon asymptotic. (1 declaration; Defant, Frerick, Ortega-Cerdà et al. 2011; Brevig 2014)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Brevig 2014](https://doi.org/10.1016/j.bulsci.2013.12.002), *On the Sidon constant for Dirichlet polynomials*


### Smooth–Rough Exponent Splitting and Homogeneous Polytorus Slice Estimates

`PaperLib.NumberTheory.SteinhausMultiplicative.IntervalSidonSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/IntervalSidonSlice.lean) · 14 public theorems · 5 definitions · 568 lines

This module develops the coordinate-splitting and homogeneous Fourier-slice machinery used in the DFOOS full-interval Dirichlet Sidon upper bound:

- splitting exponent vectors `Fin R → ℤ` into low-prime (`Fin r₀ → ℤ`) and high-prime (`Fin (R - r₀) → ℤ`) coordinates (`lowExpProj`, `highExpProj`, `spliceExpVec`);
- Haar-averaging slice extraction over the smooth primes (`low_prime_slice_bound`) and homogeneous degree-$k$ extraction over `Circle` (`homogeneous_proj_bound`);
- injecting the support of a $k$-homogeneous high-prime slice into `roughOmegaShell N₀ N k` (`card_slice_sphere_le_roughOmegaShell`);
- hypercontractive Bohnenblust–Hille + Hölder (`sum_norm_sphere_le_card_rpow_mul_bh`) and Parseval + Cauchy–Schwarz (`sum_norm_sphere_le_sqrt_card_mul_norm`) coefficient bounds on subsets of `torusAnalyticL1Sphere k n`.

**Main declarations**

- `SteinhausMultiplicative.lowExpProj`, `SteinhausMultiplicative.lowExpProj_def`, `SteinhausMultiplicative.lowExpProj_apply`, `SteinhausMultiplicative.highExpProj`, `SteinhausMultiplicative.highExpProj_def`, `SteinhausMultiplicative.highExpProj_apply`, `SteinhausMultiplicative.spliceExpVec`, `SteinhausMultiplicative.spliceExpVec_def`, `SteinhausMultiplicative.spliceExpVec_apply`, `SteinhausMultiplicative.spliceExpVec_low_high`, `SteinhausMultiplicative.lowExpProj_splice`, `SteinhausMultiplicative.highExpProj_splice`
- `SteinhausMultiplicative.low_prime_slice_bound`, `SteinhausMultiplicative.homogeneous_proj_bound`
- `SteinhausMultiplicative.card_slice_sphere_le_roughOmegaShell`, `SteinhausMultiplicative.sum_norm_sphere_le_card_rpow_mul_bh`, `SteinhausMultiplicative.sum_norm_sphere_le_sqrt_card_mul_norm`

**Literature-linked results**

- *theorem, close match* — Establishes Haar-averaging low-prime slice extraction, homogeneous high-prime projections, and rough-shell support bounds for the full-interval Sidon upper bound. (14 declarations; Defant, Frerick, Ortega-Cerdà et al. 2011; Weissler 1980)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*


### Fixed-$m$ Landau Asymptotics for $\Omega$-Shells and Steinhaus First Moments

`PaperLib.NumberTheory.SteinhausMultiplicative.LandauShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/LandauShell.lean) · 17 public theorems · 0 definitions · 724 lines

Standard Lean axioms fixed-$m$ Landau counting asymptotic for $N_\Omega(m, x) = \{1 \le n \le \lfloor x \rfloor : \Omega(n) = m\}$, fixed-$m$ two-sided Steinhaus first-moment bounds via Weissler's inequality, and the exact $m = 1$ constant $\frac{\sqrt{\pi}}{2}$ via the complex $\ell_1^n$ projection constant:

1. **Squarefree comparison and powerful-divisor bound**: squarefree inclusion in `omegaShell m x`, equality at $m = 1$, and prime-square remainder bound.
2. **Landau counting asymptotic**: strong induction on $m \ge 1$ via `ArithmeticFunction.uniform_satheSelberg_squarefree_cardDistinctFactors` and `ArithmeticFunction.sum_primesLE_inv_sq_le_two`.
3. **Fixed-$m$ Steinhaus shell growth**: quantitative bounds ($c_1 < 2^{-m/2}$, $c_2 > 1$), explicit thresholds, and two-sided `IsBigO` via `steinhausFirstMoment_bounds_of_cardFactors_le`.
4. **Exact $m = 1$ identity and $\frac{\sqrt{\pi}}{2}$ limit**: identification with `NormedSpace.projectionConstant ℂ (PiLp 1 (fun _ : Fin (Nat.primeCounting ⌊x⌋₊) ↦ ℂ))` and limits normalized by $\sqrt{\pi(\lfloor x \rfloor)}$ and $\sqrt{x / \log x}$.
5. **Concrete witness**: `omegaShell 2 6 = {4, 6}` against `ArithmeticFunction.squarefreeCardDistinctFactorsCount 2 6 = 1`.

**Main declarations**

- `SteinhausMultiplicative.squarefreeCardDistinctFactorsCount_le_card_omegaShell`, `SteinhausMultiplicative.card_omegaShell_one_eq_squarefreeCardDistinctFactorsCount`, `SteinhausMultiplicative.card_omegaShell_sub_squarefreeCardDistinctFactorsCount_le`
- `SteinhausMultiplicative.tendsto_card_omegaShell_div_landau`, `SteinhausMultiplicative.card_omegaShell_isEquivalent_landau`, `SteinhausMultiplicative.card_omegaShell_bounds_of_fixed_m`
- `SteinhausMultiplicative.eventually_steinhausFirstMoment_omegaShell_bounds`, `SteinhausMultiplicative.steinhausFirstMoment_omegaShell_fixed_m_bounds`, `SteinhausMultiplicative.steinhausFirstMoment_omegaShell_isBigO`, `SteinhausMultiplicative.landau_sqrt_isBigO_steinhausFirstMoment_omegaShell`
- `SteinhausMultiplicative.steinhausFirstMoment_omegaShell_one_eq_projectionConstant_piLp_one`, `SteinhausMultiplicative.tendsto_steinhausFirstMoment_omegaShell_one_div_sqrt_primeCounting`, `SteinhausMultiplicative.tendsto_steinhausFirstMoment_omegaShell_one_div_sqrt_div_log`
- `SteinhausMultiplicative.omegaShell_two_six`, `SteinhausMultiplicative.card_omegaShell_two_six`, `SteinhausMultiplicative.squarefreeCardDistinctFactorsCount_two_six`, `SteinhausMultiplicative.squarefreeCardDistinctFactorsCount_lt_card_omegaShell_two_six`

**Literature-linked results**

- *theorem, close match* — Proves Landau's fixed-m counting asymptotic for Omega-shells, two-sided fixed-m Steinhaus first-moment bounds via Weissler's inequality, and the exact m = 1 constant sqrt(pi)/2. (17 declarations; Selberg 1954; Weissler 1980; Bondarenko & Seip 2015)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*; [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*; [Bondarenko & Seip 2015](https://doi.org/10.1112/s0025579315000236), *Helson's problem for sums of a random multiplicative function*


### Rough-Prime Homogeneous $\Omega$-Shells and Rankin–Mertens Upper Bound

`PaperLib.NumberTheory.SteinhausMultiplicative.RoughOmegaShell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/RoughOmegaShell.lean) · 3 public theorems · 1 definitions · 277 lines

This module defines the $N_0$-rough homogeneous prime-factor shell `SteinhausMultiplicative.roughOmegaShell N₀ N k`, consisting of integers $1 \le b \le N$ whose prime factors all exceed $N_0$ and whose total prime-factor multiplicity satisfies $\Omega(b) = k$, and proves a quantitative Rankin–Mertens Euler-product upper bound on its cardinality under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `SteinhausMultiplicative.roughOmegaShell`, `SteinhausMultiplicative.roughOmegaShell_def`, `SteinhausMultiplicative.mem_roughOmegaShell`: $N_0$-rough $\Omega$-shell up to $N$.
- `SteinhausMultiplicative.card_roughOmegaShell_le`: quantitative Rankin–Mertens upper bound $|N_\Omega^{> y_0}(k, x)| \le x w^{-k} \exp(w(\log\log x + 8))$ for $x, y_0 \ge 4$ and $0 < w \le y_0 / 2$.

**Literature-linked results**

- *theorem, close match* — Proves a quantitative Rankin-Mertens Euler-product cardinality upper bound for rough homogeneous Omega-shells. (3 declarations; Defant, Frerick, Ortega-Cerdà et al. 2011; Hildebrand & Tenenbaum 1993; Rankin 1938)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Defant, Frerick, Ortega-Cerdà et al. 2011](https://doi.org/10.4007/annals.2011.174.1.13), *The Bohnenblust-Hille inequality for homogeneous polynomials is hypercontractive*; [Hildebrand & Tenenbaum 1993](https://doi.org/10.5802/jtnb.101), *Integers without large prime factors*; [Rankin 1938](https://doi.org/10.1112/jlms/s1-13.4.242), *The Difference between Consecutive Prime Numbers*


### Abel-Summation Reciprocal Lower Bound on Homogeneous $\Omega$-Shells

`PaperLib.NumberTheory.SteinhausMultiplicative.ShellReciprocalLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/ShellReciprocalLower.lean) · 1 public theorems · 0 definitions · 542 lines

This module establishes the uniform Abel-summation reciprocal lower bound `SteinhausMultiplicative.sum_omegaShell_inv_ge` on `SteinhausMultiplicative.omegaShell j y` for all sufficiently large `y ≥ X_low` and all `1 ≤ j ≤ log log y` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `SteinhausMultiplicative.sum_omegaShell_inv_ge`

**Literature-linked results**

- *theorem, close match* — Proves a uniform Abel-summation reciprocal lower bound on homogeneous Omega-shells across 1 &lt;= j &lt;= log log y. (1 declaration; Bondarenko & Seip 2015; Selberg 1954)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Bondarenko & Seip 2015](https://doi.org/10.1112/s0025579315000236), *Helson's problem for sums of a random multiplicative function*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


### Reciprocal Moments, Rankin–Mertens Bounds, and Pair Energy on Homogeneous $\Omega$-Shells

`PaperLib.NumberTheory.SteinhausMultiplicative.ShellReciprocalMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/ShellReciprocalMoments.lean) · 7 public theorems · 0 definitions · 1,119 lines

This module establishes the multiplicative reciprocal-sum upper bounds, Rankin counting estimates, and GCD pair-energy estimates for homogeneous total-multiplicity shells `SteinhausMultiplicative.omegaShell k z` needed for the Bondarenko–Seip homogeneous Steinhaus lower bound under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Euler-product and inductive reciprocal upper bounds**: multiplicative Euler-product expansion `sum_factoredNumbersIcc_pow_cardFactors_div_le`, inductive factorial-weighted reciprocal upper bound `factorial_mul_sum_omegaShell_inv_le`, shifted factorial helper `pow_div_factorial_sub_le`, and the uniform subcritical estimate `sum_omegaShell_inv_le_of_le_log_log` for `k ≤ log log x / (2 e)`.
2. **Rankin counting and GCD pair-energy bounds**: Rankin reciprocal bound `sum_omegaShell_inv_rankin_le` with weight `1 / 3`, Chebyshev shell cardinality bound `card_omegaShell_le_pow_div_log_rpow` giving `|N_Ω(r, y)| ≪ 3^r y / (log y)^{2/3}`, and the convergent dyadic pair-energy bound `sum_omegaShell_pair_max_inv_sq_le`.

**Main declarations**

- `SteinhausMultiplicative.sum_factoredNumbersIcc_pow_cardFactors_div_le`
- `SteinhausMultiplicative.factorial_mul_sum_omegaShell_inv_le`
- `SteinhausMultiplicative.pow_div_factorial_sub_le`
- `SteinhausMultiplicative.sum_omegaShell_inv_le_of_le_log_log`
- `SteinhausMultiplicative.sum_omegaShell_inv_rankin_le`
- `SteinhausMultiplicative.card_omegaShell_le_pow_div_log_rpow`
- `SteinhausMultiplicative.sum_omegaShell_pair_max_inv_sq_le`

**Literature-linked results**

- *theorem, close match* — Establishes Euler-product reciprocal upper bounds, Rankin shell estimates, and GCD pair-energy bounds for homogeneous Omega-shells. (7 declarations; Bondarenko & Seip 2015; Rankin 1938; Selberg 1954)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Bondarenko & Seip 2015](https://doi.org/10.1112/s0025579315000236), *Helson's problem for sums of a random multiplicative function*; [Rankin 1938](https://doi.org/10.1112/jlms/s1-13.4.242), *The Difference between Consecutive Prime Numbers*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


### Smooth/Rough Product-Torus Splitting and Pair Energy for Steinhaus Shells

`PaperLib.NumberTheory.SteinhausMultiplicative.SmoothRoughEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/SmoothRoughEnergy.lean) · 5 public theorems · 0 definitions · 754 lines

This module develops the harmonic-analytic and elementary multiplicative machinery supporting the smooth/rough prime factorization split of `SteinhausMultiplicative.omegaShell`:

1. `SteinhausMultiplicative.integral_haarProb_pi_append`: Fubini product decomposition of `TauCeti.haarProb (Fin (r₀ + r₁) → G)` along `Fin.append`.
2. `SteinhausMultiplicative.integral_norm_sq_omegaShell_pi` and `SteinhausMultiplicative.integral_norm_sq_mul_omegaShell_pi`: Parseval $L^2$ and fourth-moment cross-product identities for smooth-prime Dirichlet polynomials on `Fin r₀ → Circle`.
3. `SteinhausMultiplicative.sum_gcd_quad_omegaShell_energy_le`: GCD four-tuple parametrization reducing weighted `b₁ * b₂ = b₃ * b₄` pair energy on `omegaShell j Y` to `u = gcd b₁ b₃`.
4. `SteinhausMultiplicative.smoothRough_weissler_lower_bound`: hypercontractive Weissler reduction (`Circle.weissler_pi`) on the rough-prime torus variables $p > \sqrt{x}$, isolating the single-prime linear slice sums on `Fin r₀ → Circle`.

**Main declarations**

- `SteinhausMultiplicative.integral_haarProb_pi_append`
- `SteinhausMultiplicative.integral_norm_sq_omegaShell_pi`
- `SteinhausMultiplicative.integral_norm_sq_mul_omegaShell_pi`
- `SteinhausMultiplicative.sum_gcd_quad_omegaShell_energy_le`
- `SteinhausMultiplicative.smoothRough_weissler_lower_bound`

**Literature-linked results**

- *theorem, close match* — Proves Fubini product-torus Haar splitting, smooth-prime fourth-moment energy bounds, and the smooth/rough Weissler lower-bound reduction. (5 declarations; Bondarenko & Seip 2015; Weissler 1980)

**Sources**: [Defant, García, Maestre & Sevilla-Peris 2019](https://doi.org/10.1017/9781108691611), *Dirichlet Series and Holomorphic Functions in High Dimensions*; [Queffélec & Queffélec 2013](https://doi.org/10.1007/978-93-86279-61-3), *Diophantine Approximation and Dirichlet Series*; [Bondarenko & Seip 2015](https://doi.org/10.1112/s0025579315000236), *Helson's problem for sums of a random multiplicative function*; [Weissler 1980](https://doi.org/10.1016/0022-1236(80)90042-7), *Logarithmic Sobolev inequalities and hypercontractive estimates on the circle*


### Selberg's Uniform Sathe–Selberg Bounds on Homogeneous $\Omega$-Shells

`PaperLib.NumberTheory.SteinhausMultiplicative.UniformSatheSelberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/UniformSatheSelberg.lean) · 1 public theorems · 2 definitions · 1,004 lines

This module establishes Selberg's uniform two-sided counting bounds for the homogeneous prime-factor shells $N_\Omega(m, x) = \{1 \le n \le \lfloor x \rfloor : \Omega(n) = m\}$ (`SteinhausMultiplicative.omegaShell m x`) across the full subcritical range $1 \le m \le (2 - \delta)\log\log x$ ($\delta \in (0, 2)$) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `SteinhausMultiplicative.uniform_selberg_omega_shell_bounds`

**Literature-linked results**

- *theorem, exact match* — Proves Selberg's uniform two-sided Sathe-Selberg counting bounds for homogeneous Omega-shells across the subcritical range 1 &lt;= m &lt;= (2 - delta) log log x. (1 declaration; Selberg 1954)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


### Uniform Sathe–Selberg Lower Bound on Homogeneous $\Omega$-Shells

`PaperLib.NumberTheory.SteinhausMultiplicative.UniformShellLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/SteinhausMultiplicative/UniformShellLower.lean) · 3 public theorems · 2 definitions · 837 lines

This module proves the uniform Sathe–Selberg lower bound for the homogeneous prime-factor shells $N_\Omega(m, x) = \{1 \le n \le \lfloor x \rfloor : \Omega(n) = m\}$ (`SteinhausMultiplicative.omegaShell m x`) across the range $1 \le m \le 2 \log\log x$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with the elementary prime-shell (`m = 1`) and factorial-growth bounds needed for the two-sided uniform theorem in `UniformSatheSelberg`.

**Main declarations**

- `SteinhausMultiplicative.pow_div_factorial_ge_sqrt_of_le_two_mul`
- `SteinhausMultiplicative.exists_card_omegaShell_one_bounds`
- `SteinhausMultiplicative.exists_uniform_omegaShell_lower_bound`

**Literature-linked results**

- *theorem, close match* — Proves the uniform Sathe-Selberg lower bound for homogeneous Omega-shells across 1 &lt;= m &lt;= 2 log log x alongside prime-shell and Stirling factorial estimates. (3 declarations; Selberg 1954)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Selberg 1954](https://doi.org/10.18311/jims/1954/17018), *Note on a Paper By L. G. Sathe*


