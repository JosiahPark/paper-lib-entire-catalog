# Vector Measure

Area `PaperLib.MeasureTheory.VectorMeasure` of DeepMind's PaperLib: 15 modules, 434 public theorems, 88 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedVariation` | 37 | Vector Measures of Bounded Variation and Infinite-Variation $\ell^2(\mathbb{N})$ Witness |
| `ControlMeasure` | 52 | Pettis $\varepsilon$-$\delta$ Continuity and Bartle–Dunford–Schwartz Control Measures |
| `Convolution` | 34 | Convolution of Vector Measures Valued in Normed Algebras |
| `FrechetNikodym` | 66 | The Fréchet–Nikodym Symmetric-Difference Space and the Vitali–Hahn–Saks Theorem |
| `Lyapunov` | 9 | Lyapunov's Convexity Theorem for Atomless Signed Measures |
| `LyapunovConvexity` | 25 | Lyapunov's Convexity Theorem and the Dvoretzky–Wald–Wolfowitz Simplex Partition |
| `LyapunovConvexityExt` | 11 | Lyapunov's Convexity Theorem for Finite-Dimensional Vector Measures |
| `Nikodym` | 14 | Nikodym's Convergence and Uniform Boundedness Theorems for Vector Measures |
| `PolarDecomposition` | 14 | Polar Decomposition and Scalar Integration for Hilbert-Valued Vector Measures |
| `RadonNikodym` | 10 | The Radon–Nikodým Property, Phillips's Theorem, and Bochner Duality |
| `RegularTuple` | 45 | Tuples of scalar measures of regular variation and the dual of vector-valued continuous functions |
| `Rybakov` | 18 | Rybakov's Theorem for Vector Measures |
| `Semivariation` | 29 | Calculus of Semivariation for Vector Measures |
| `SignedRadon` | 57 | Signed Radon Measures and Schwartz Distributional Order |
| `UhlLyapunov` | 13 | Uhl's Weak Lyapunov Convexity Theorem for Banach-Space Vector Measures |

### Vector Measures of Bounded Variation and Infinite-Variation $\ell^2(\mathbb{N})$ Witness

`PaperLib.MeasureTheory.VectorMeasure.BoundedVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/BoundedVariation.lean) · 37 public theorems · 3 definitions · 777 lines

This module develops the Banach-space theory of countably additive vector measures of bounded total variation and constructs the canonical harmonic diagonal vector measure into $\ell^2(\mathbb{N}; \mathbb{R})$ of finite semivariation and infinite total variation:

1. **Bounded-variation vector measures (`MeasureTheory.VectorMeasure.HasBoundedVariation`)**: characterizes $\mu.\mathrm{variation}\;\mathrm{univ} < \infty$, proves closure under linear operations, restriction, pushforward, `MeasureTheory.Measure.withDensityᵥ`, continuous linear post-composition, and `RCLike` scalar targets ($\mathbb{R}$ and $\mathbb{C}$).
2. **Total-variation Banach space (`MeasureTheory.VectorMeasure.boundedVariationSubmodule`)**: equips $\mathcal{M}_{\mathrm{bv}}(X, E)$ with the total-variation norm $\lVert \mu \rVert = |\mu|(X)$, proves the four-term norm–semivariation–variation–total-variation inequality chain, identifies $\mathcal{M}_{\mathrm{bv}}(X, \mathbb{K}) = \top$ for `RCLike` scalar spaces, and establishes Banach-space completeness whenever $E$ is complete.
3. **Infinite-variation witness (`MeasureTheory.VectorMeasure.harmonicLp2Measure`)**: constructs $S \mapsto (\mathbf{1}_S(k) / (k + 1))_{k \in \mathbb{N}} \in \ell^2(\mathbb{N}; \mathbb{R})$, proving countable additivity, exact semivariation $\bigl(\sum_{k=0}^\infty (k + 1)^{-2}\bigr)^{1/2} < \infty$, and infinite total variation $|\mu_{\mathrm{harm}}|(\mathbb{N}) = \infty$.

**Main declarations**

- `MeasureTheory.VectorMeasure.HasBoundedVariation`
- `MeasureTheory.VectorMeasure.boundedVariationSubmodule`
- `MeasureTheory.VectorMeasure.boundedVariationSubmodule_eq_top_of_rclike`
- `MeasureTheory.VectorMeasure.boundedVariationSubmodule.instCompleteSpace`
- `MeasureTheory.VectorMeasure.harmonicLp2Measure`
- `MeasureTheory.VectorMeasure.semivariation_harmonicLp2Measure_univ_eq`
- `MeasureTheory.VectorMeasure.variation_harmonicLp2Measure_univ_eq_top`
- `MeasureTheory.VectorMeasure.not_hasBoundedVariation_harmonicLp2Measure`

**Literature-linked results**

- *theorem, exact match* — Bounded-variation predicate, Banach space of bounded-variation vector measures under total variation norm, and harmonic diagonal l^2(N) counterexample measure. (5 declarations; Diestel & Uhl 1977; Kluvánek & Knowles 1975)
- *theorem, exact match* — Finiteness of total variation, scalar coincidence, semivariation &lt;= total variation bound, and strict separation via the harmonic l^2(N) vector measure. (6 declarations; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kluvánek & Knowles 1975](https://openalex.org/W1552699874), *Vector measures and control systems*


### Pettis $\varepsilon$-$\delta$ Continuity and Bartle–Dunford–Schwartz Control Measures

`PaperLib.MeasureTheory.VectorMeasure.ControlMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/ControlMeasure.lean) · 52 public theorems · 3 definitions · 954 lines

This module develops quantitative $\varepsilon$-$\delta$ continuity and Bartle–Dunford–Schwartz control measures for countably additive vector measures $\mu : \Sigma \to E$ on an arbitrary measurable space $(X, \Sigma)$:

1. **Quantitative $\varepsilon$-$\delta$ continuity and Pettis equivalence**: `MeasureTheory.VectorMeasure.IsEpsDeltaContinuous` expresses norm $\varepsilon$-$\delta$ continuity of $\mu$ with respect to any nonnegative measure $\nu$. In normed additive commutative groups, $\mu \ll \nu$ is equivalent to $\varepsilon$-$\delta$ continuity (`MeasureTheory.VectorMeasure.absolutelyContinuous_iff_isEpsDeltaContinuous`). Over $\mathbb{R}$, null-set continuity, semivariation nullity, scalar continuity $\ell \circ \mu \ll \nu$ for all $\ell \in E^*$, norm $\varepsilon$-$\delta$ continuity, and semivariation $\varepsilon$-$\delta$ continuity are equivalent (`MeasureTheory.VectorMeasure.absolutelyContinuous_tfae`).
2. **Control measures**: `MeasureTheory.VectorMeasure.IsControlMeasure` characterizes finite measures sharing the exact same $\mu$-null sets as $\mu$, yielding reverse $\varepsilon$-$\delta$ semivariation control and mutual absolute continuity of control measures.
3. **Bartle–Dunford–Schwartz control measure theorem**: every vector measure into a real normed space admits a finite control measure $\nu \le \lVert \mu \rVert_{\mathrm{sv}}$ formed as a dyadic convex combination of unit-ball scalar variations (`MeasureTheory.VectorMeasure.exists_bartleDunfordSchwartz_controlMeasure`, `MeasureTheory.VectorMeasure.controlMeasure`).

**Main declarations**

- `MeasureTheory.VectorMeasure.IsEpsDeltaContinuous`
- `MeasureTheory.VectorMeasure.absolutelyContinuous_iff_isEpsDeltaContinuous`
- `MeasureTheory.VectorMeasure.absolutelyContinuous_tfae`
- `MeasureTheory.VectorMeasure.IsControlMeasure`
- `MeasureTheory.VectorMeasure.exists_bartleDunfordSchwartz_controlMeasure`
- `MeasureTheory.VectorMeasure.controlMeasure`

**Literature-linked results**

- *theorem, exact match* — Quantitative epsilon-delta continuity, control-measure predicate, and chosen Bartle-Dunford-Schwartz finite control measure. (3 declarations; Diestel & Uhl 1977; Bartle, Dunford & Schwartz 1955; Pettis 1938)
- *theorem, exact match* — Pettis theorem: equivalence of null-set absolute continuity, epsilon-delta continuity, semivariation nullity, and scalarized absolute continuity. (4 declarations; Pettis 1938; Diestel & Uhl 1977)
- *theorem, exact match* — Bartle-Dunford-Schwartz theorem: every countably additive vector measure admits a finite nonnegative control measure dominated by its semivariation. (4 declarations; Bartle, Dunford & Schwartz 1955; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*; [Pettis 1938](https://doi.org/10.1090/s0002-9947-1938-1501970-8), *On integration in vector spaces*


### Convolution of Vector Measures Valued in Normed Algebras

`PaperLib.MeasureTheory.VectorMeasure.Convolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/Convolution.lean) · 34 public theorems · 1 definitions · 717 lines

This module defines the multiplicative and additive convolution (`MeasureTheory.VectorMeasure.mconv` and `MeasureTheory.VectorMeasure.conv`, scoped notations `∗ₘᵥ` and `∗ᵥ`) of two countably additive vector measures on a measurable monoid or additive monoid valued in a real non-unital normed ring `R`, via pushforward of the product vector measure `MeasureTheory.VectorMeasure.prod` paired through `ContinuousLinearMap.mul ℝ R`.

**Main definitions**

- `MeasureTheory.VectorMeasure.mconv`, `MeasureTheory.VectorMeasure.conv`: multiplicative and additive convolution of vector measures (`mconv_def`, `conv_def`, `mconv_apply`, `mconv_apply_symm`).

**Main results**

- `MeasureTheory.VectorMeasure.variation_mconv_le`, `MeasureTheory.VectorMeasure.instIsFiniteMeasureVariationMconv`: total-variation bound `|μ ∗ₘᵥ ν| ≤ |μ| ∗ₘ |ν|` and finiteness closure.
- `MeasureTheory.VectorMeasure.zero_mconv`, `MeasureTheory.VectorMeasure.mconv_zero`, `MeasureTheory.VectorMeasure.mconv_add`, `MeasureTheory.VectorMeasure.add_mconv`, `MeasureTheory.VectorMeasure.neg_mconv`, `MeasureTheory.VectorMeasure.mconv_neg`, `MeasureTheory.VectorMeasure.sub_mconv`, `MeasureTheory.VectorMeasure.mconv_sub`, `MeasureTheory.VectorMeasure.mconv_smul_left`, `MeasureTheory.VectorMeasure.mconv_smul_right`: algebraic linearity laws.
- `MeasureTheory.VectorMeasure.dirac_prod_dirac`, `MeasureTheory.VectorMeasure.dirac_mconv_dirac`, `MeasureTheory.VectorMeasure.dirac_mconv`, `MeasureTheory.VectorMeasure.mconv_dirac`, `MeasureTheory.VectorMeasure.dirac_one_mconv`, `MeasureTheory.VectorMeasure.mconv_dirac_one`: Dirac convolution identities without requiring `MeasurableSingletonClass`.
- `MeasureTheory.VectorMeasure.integral_mconv`, `MeasureTheory.VectorMeasure.integral_mconv_symm`, `MeasureTheory.VectorMeasure.integral_mconv_flip_mul`, `MeasureTheory.VectorMeasure.integral_mconv_mul_symm`, `MeasureTheory.VectorMeasure.integral_mconv_mul`, `MeasureTheory.VectorMeasure.integral_mconv_smul`, `MeasureTheory.VectorMeasure.integral_mconv_smul_symm`: Fubini integration formulas for convolutions in general non-commutative and commutative normed algebras.
- `MeasureTheory.VectorMeasure.mconv_assoc`, `MeasureTheory.VectorMeasure.mconv_comm`, `MeasureTheory.VectorMeasure.map_mconv_monoidHom`, `MeasureTheory.VectorMeasure.mapRangeL_mconv`: associativity for general non-commutative algebras, commutativity, and functoriality under measurable monoid homomorphisms and continuous multiplicative linear maps.
- `MeasureTheory.VectorMeasure.dirac_perm_mconv_ne_comm`, `MeasureTheory.VectorMeasure.dirac_prodZeroDivisor_mconv`, `MeasureTheory.VectorMeasure.dirac_real_conv`: non-abelian group, zero-divisor strict variation drop, and additive real-line convolution witnesses.

**Literature-linked results**

- *theorem, exact match* — Convolution of vector measures on a measurable monoid valued in a real non-unital normed ring, preserving bounded variation. (2 declarations; Diestel & Uhl 1977; Bogachev 2007)
- *theorem, exact match* — Submultiplicativity of total variation under convolution, Dirac unit/multiplication laws, Fubini-type integration formula, associativity, and commutativity in the commutative case. (6 declarations; Diestel & Uhl 1977; Bogachev 2007)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*


### The Fréchet–Nikodym Symmetric-Difference Space and the Vitali–Hahn–Saks Theorem

`PaperLib.MeasureTheory.VectorMeasure.FrechetNikodym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/FrechetNikodym.lean) · 66 public theorems · 9 definitions · 728 lines

This module constructs the Fréchet–Nikodym symmetric-difference space on measurable subsets and deduces the Vitali–Hahn–Saks equicontinuity theorem for setwise Cauchy sequences of vector measures without assuming finite total variation:

1. **Fréchet–Nikodym space (`MeasureTheory.FrechetNikodym`)**: measurable subsets $A \in \Sigma$ form a `BooleanAlgebra` and, when `[IsFiniteMeasure ν]`, carry $d_\nu(A, B) = \nu(A \triangle B)$ with isometric $L^1(\nu; \mathbb{R})$ indicator embedding (`MeasureTheory.FrechetNikodym.toLp`) onto the closed $\{0, 1\}$-valued subset, yielding `CompleteSpace` and `BaireSpace` properties, $2$-Lipschitz joint and $1$-Lipschitz coordinatewise Boolean operations, and uniform continuity of $\nu$-absolutely continuous vector measures.
2. **Vitali–Hahn–Saks theorem (`MeasureTheory.VectorMeasure.vitali_hahn_saks`)**: for an arbitrary (not necessarily finite or $\sigma$-finite) measure $\nu$, any setwise Cauchy sequence of $\nu$-absolutely continuous vector measures into a normed group $E$ is uniformly $\varepsilon$-$\delta$ continuous with respect to $\nu$ in norm (and in semivariation over $\mathbb{R}$).

**Main declarations**

- `MeasureTheory.FrechetNikodym`
- `MeasureTheory.FrechetNikodym.toLp`
- `MeasureTheory.FrechetNikodym.isometry_toLp`
- `MeasureTheory.FrechetNikodym.range_toLp_eq`
- `MeasureTheory.FrechetNikodym.isClosed_range_toLp`
- `MeasureTheory.FrechetNikodym.completeSpace`
- `MeasureTheory.FrechetNikodym.baireSpace`
- `MeasureTheory.FrechetNikodym.uniformContinuous_eval_vectorMeasure`
- `MeasureTheory.VectorMeasure.vitali_hahn_saks`
- `MeasureTheory.VectorMeasure.vitali_hahn_saks_of_tendsto`
- `MeasureTheory.VectorMeasure.vitali_hahn_saks_semivariation`

**Literature-linked results**

- *theorem, exact match* — Frechet-Nikodym Boolean algebra equipped with the L^1 symmetric-difference pseudometric, isometric indicator embedding into L^1(nu), and completeness. (5 declarations; Diestel & Uhl 1977; Bogachev 2007)
- *theorem, exact match* — Baire completeness of the Frechet-Nikodym space and the Vitali-Hahn-Saks uniform absolute continuity theorem for setwise Cauchy/convergent sequences of vector measures. (8 declarations; Vitali 1907; Hahn 1922; Saks 1933; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Vitali 1907](https://doi.org/10.1007/bf03013514), *Sull’integrazione per serie*; [Hahn 1922](https://doi.org/10.1007/bf01696876), *Über Folgen linearer Operationen*; [Saks 1933](https://doi.org/10.2307/1989603), *Addition to the Note on Some Functionals*


### Lyapunov's Convexity Theorem for Atomless Signed Measures

`PaperLib.MeasureTheory.VectorMeasure.Lyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/Lyapunov.lean) · 9 public theorems · 9 definitions · 1,267 lines

This module establishes **Lyapunov's Convexity Theorem** for finite tuples of atomless signed measures on an arbitrary measurable space $(\alpha, \Sigma)$ via Lindenstrauss's (1966) functional analytic proof combining the Banach–Alaoglu and Krein–Milman theorems in the weak-$*$ dual of $L^1(\mu_0)$:

1. **Intrinsic and $\mu$-dominated Lyapunov convexity** (`MeasureTheory.SignedMeasure.convex_range_of_isAtomless_totalVariation`, `MeasureTheory.SignedMeasure.convex_range_of_isAtomless`): for any finite tuple $\nu = (\nu_0, \dots, \nu_{d-1})$ of signed measures whose total variations are atomless (in particular, whenever $\nu_i \ll \mu$ for a $\sigma$-finite atomless measure $\mu$), the vector range \[ \bigl\{(\nu_0(E), \dots, \nu_{d-1}(E)) \in \mathbb{R}^d : E \in \Sigma\bigr\} \] is convex.
2. **Proportional measurable splitting** (`MeasureTheory.SignedMeasure.exists_measurableSet_apply_eq_mul_of_isAtomless`): for every $\theta \in [0, 1]$, there exists $E \in \Sigma$ with $\nu_i(E) = \theta \, \nu_i(\alpha)$ for all $i$.
3. **Sharpness counterexamples** (`MeasureTheory.SignedMeasure.not_convex_range_dirac_real`, `MeasureTheory.SignedMeasure.not_convex_range_of_isAtomless_without_sigmaFinite`): showing that neither `IsAtomless` nor `SigmaFinite` on a dominating measure $\mu$ can be omitted.

**Main declarations**

- `MeasureTheory.SignedMeasure.absolutelyContinuous_toENNRealVectorMeasure_iff`
- `MeasureTheory.SignedMeasure.convex_range_of_isAtomless_totalVariation`
- `MeasureTheory.SignedMeasure.convex_range_of_isAtomless`
- `MeasureTheory.SignedMeasure.convex_range_of_isAtomless_of_null`
- `MeasureTheory.SignedMeasure.exists_measurableSet_apply_eq_mul_of_isAtomless_totalVariation`
- `MeasureTheory.SignedMeasure.exists_measurableSet_apply_eq_mul_of_isAtomless`
- `MeasureTheory.SignedMeasure.exists_measurableSet_apply_eq_mul_of_isAtomless_of_null`
- `MeasureTheory.SignedMeasure.not_convex_range_dirac_real`
- `MeasureTheory.SignedMeasure.not_convex_range_of_isAtomless_without_sigmaFinite`

**Literature-linked results**

- *theorem, exact match* — Lyapunov's convexity theorem (and proportional scaling corollary) for finite tuples of atomless signed measures, with Dirac non-convexity counterexample. (6 declarations; Liapounoff 1940; Lindenstrauss 1966; Halmos 1948; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; Rudin 1991, *Functional analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Liapounoff 1940](https://zbmath.org/0024.38504), *Sur les fonctions-vecteurs complètement additives*; [Lindenstrauss 1966](https://doi.org/10.1512/iumj.1966.15.15064), *A Short Proof of Liapounoff's Convexity Theorem*; [Halmos 1948](https://doi.org/10.1090/s0002-9904-1948-09020-6), *The range of a vector measure*


### Lyapunov's Convexity Theorem and the Dvoretzky–Wald–Wolfowitz Simplex Partition

`PaperLib.MeasureTheory.VectorMeasure.LyapunovConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/LyapunovConvexity.lean) · 25 public theorems · 5 definitions · 1,197 lines

This module establishes Lindenstrauss's weak-$*$ extreme-point proof of Lyapunov's convexity and compactness theorem for Bochner set integrals over atomless finite measures, together with the bang-bang barycenter principle and the Dvoretzky–Wald–Wolfowitz measurable simplex partition theorem, under standard Lean axioms.

**Main declarations**

- `MeasureTheory.unitBoxWeakDual`, `MeasureTheory.mem_unitBoxWeakDual_iff`, `MeasureTheory.convex_unitBoxWeakDual`, `MeasureTheory.isClosed_unitBoxWeakDual`, `MeasureTheory.isCompact_unitBoxWeakDual`, `MeasureTheory.weightToWeakDual`, `MeasureTheory.weightToWeakDual_apply`, `MeasureTheory.weightToWeakDual_mem_unitBoxWeakDual`, `MeasureTheory.weightToWeakDual_indicatorConstLp_one`, `MeasureTheory.exists_density_of_mem_unitBoxWeakDual`, `MeasureTheory.measOfWeakDual`, `MeasureTheory.measOfWeakDual_apply`, `MeasureTheory.measOfWeakDual_le`, `MeasureTheory.measOfWeakDual_real_apply`, `MeasureTheory.integral_measOfWeakDual_eq`, `MeasureTheory.exists_mem_unitBoxWeakDual_of_le`: weak-$*$ unit order-box in $(L^1(\mu))^*$, Radon–Nikodym representation by $[0, 1]$-valued measurable densities, and the induced sub-measure correspondence.
- `MeasureTheory.IsAtomless.exists_measurable_partition_sum_setIntegral_eq`, `MeasureTheory.IsAtomless.exists_measurable_partition_sum_setIntegral_eq_finiteDimensional`: Dvoretzky–Wald–Wolfowitz measurable simplex partition theorem for finite families of integrable functions into $\mathbb{R}^\iota$ and arbitrary finite-dimensional real normed spaces.
- `MeasureTheory.IsAtomless.exists_measurableSet_integral_eq_of_mem_Icc`, `MeasureTheory.IsAtomless.exists_measurableSet_integral_eq_of_mem_Icc_finiteDimensional`: bang-bang barycenter realization of $\int_\Omega w(\omega)\,f(\omega)\,d\mu(\omega)$ as $\int_B f(\omega)\,d\mu(\omega)$ for $[0, 1]$-valued measurable weights.
- `MeasureTheory.IsAtomless.exists_measurableSet_subset_setIntegral_eq_smul`, `MeasureTheory.IsAtomless.convex_range_setIntegral`, `MeasureTheory.IsAtomless.isCompact_range_setIntegral` (together with their `*_finiteDimensional` counterparts on `NormedSpace ℝ F` `[FiniteDimensional ℝ F]`): Halmos's scaling lemma and Lyapunov's convexity and compactness theorems for the range of set integrals.
- `MeasureTheory.not_convex_range_setIntegral_dirac`, `MeasureTheory.range_setIntegral_Icc_real`: sharpness counterexample on a Dirac point mass and explicit non-degenerate range evaluation on $[0, 1]$.

**Literature-linked results**

- *theorem, exact match* — Weak-* compact unit box [0, 1] in (L^1(mu))* and induced sub-measure representation used in Lindenstrauss's proof. (3 declarations; Lindenstrauss 1966; Diestel & Uhl 1977; Rudin 1991)
- *theorem, exact match* — Dvoretzky-Wald-Wolfowitz measurable simplex partition theorem, bang-bang barycenter principle, Halmos scaling lemma, and Lyapunov's compactness and convexity theorems for finite-dimensional set integrals. (8 declarations; Liapounoff 1940; Dvoretzky, Wald & Wolfowitz 1951; Lindenstrauss 1966; Halmos 1948)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; Rudin 1991, *Functional analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Lindenstrauss 1966](https://doi.org/10.1512/iumj.1966.15.15064), *A Short Proof of Liapounoff's Convexity Theorem*; [Liapounoff 1940](https://zbmath.org/0024.38504), *Sur les fonctions-vecteurs complètement additives*; [Dvoretzky, Wald & Wolfowitz 1951](https://doi.org/10.2140/pjm.1951.1.59), *Relations among certain ranges of vector measures*; [Halmos 1948](https://doi.org/10.1090/s0002-9904-1948-09020-6), *The range of a vector measure*


### Lyapunov's Convexity Theorem for Finite-Dimensional Vector Measures

`PaperLib.MeasureTheory.VectorMeasure.LyapunovConvexityExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/LyapunovConvexityExt.lean) · 11 public theorems · 6 definitions · 1,372 lines

This module establishes Lyapunov's classical compactness and convexity theorem for nonatomic countably additive vector measures taking values in finite-dimensional real normed spaces, proved under standard Lean axioms via the Hilbert-space weak-$L^2$ Lindenstrauss–Krein–Milman method together with Halmos's monotone range-chain theorem and Johnson's atomic–atomless decomposition.

**Main declarations**

- `MeasureTheory.VectorMeasure.hasBoundedVariation_of_finiteDimensional`: every countably additive vector measure into a finite-dimensional real normed space has bounded total variation.
- `MeasureTheory.VectorMeasure.exists_integrable_eq_withDensityᵥ_of_finiteDimensional`: Radon–Nikodym representation of finite-dimensional vector measures whose total variation is absolutely continuous with respect to a $\sigma$-finite measure.
- `MeasureTheory.VectorMeasure.range_setIntegral_eq_image_Icc_of_isAtomless`: Lindenstrauss's bang–bang characterization equating the set-integral range over measurable sets with the image of measurable $[0, 1]$-valued densities.
- `MeasureTheory.VectorMeasure.isCompact_range_of_isNonatomic`, `MeasureTheory.VectorMeasure.convex_range_of_isNonatomic`: Lyapunov's convexity theorem — the range of any nonatomic finite-dimensional vector measure is compact and convex.
- `MeasureTheory.VectorMeasure.sub_mem_range_of_mem_range`: central symmetry of the range of any vector measure about $\frac{1}{2} G(X)$.
- `MeasureTheory.VectorMeasure.isCompact_range_of_finiteDimensional`: unconditional norm-compactness of the range of an arbitrary (possibly atomic) finite-dimensional vector measure.
- `MeasureTheory.VectorMeasure.exists_monotone_range_chain_of_isNonatomic`: Halmos's monotone measurable chain $t \mapsto \varphi(t) \subseteq A$ realizing $G(\varphi(t)) = t \cdot G(A)$ simultaneously for all $t \in [0, 1]$.
- `MeasureTheory.VectorMeasure.exists_isNonatomic_compact_convex_range_euclidean`, `MeasureTheory.VectorMeasure.not_isNonatomic_dirac_euclidean`, `MeasureTheory.VectorMeasure.not_convex_range_dirac_euclidean`: non-vacuity and sharpness witnesses in $\mathbb{R}^2$.

**Literature-linked results**

- *theorem, exact match* — Compactness of the range of any finite-dimensional vector measure, Lyapunov convexity for nonatomic finite-dimensional vector measures, and Halmos's monotone range-chain theorem. (8 declarations; Liapounoff 1940; Lindenstrauss 1966; Halmos 1948; Johnson 1970)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; Rudin 1991, *Functional analysis*; [Liapounoff 1940](https://zbmath.org/0024.38504), *Sur les fonctions-vecteurs complètement additives*; [Lindenstrauss 1966](https://doi.org/10.1512/iumj.1966.15.15064), *A Short Proof of Liapounoff's Convexity Theorem*; [Halmos 1948](https://doi.org/10.1090/s0002-9904-1948-09020-6), *The range of a vector measure*; [Johnson 1970](https://doi.org/10.1090/s0002-9939-1970-0279266-8), *Atomic and Nonatomic Measures*


### Nikodym's Convergence and Uniform Boundedness Theorems for Vector Measures

`PaperLib.MeasureTheory.VectorMeasure.Nikodym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/Nikodym.lean) · 14 public theorems · 4 definitions · 575 lines

This module establishes Nikodym's convergence theorem and Nikodym's uniform boundedness theorem for countably additive vector measures on a measurable space $(X, \Sigma)$ without assuming finite total variation or completeness of the target space:

1. **Nikodym's convergence theorem (`MeasureTheory.VectorMeasure.ofTendsto`, `MeasureTheory.VectorMeasure.nikodymLimit`)**: pulling back disjoint sequences along the strictly positive dyadic measure on $(\mathbb{N}, \mathcal{P}(\mathbb{N}))$ and applying the Vitali–Hahn–Saks theorem shows that setwise Cauchy sequences of vector measures on $\Sigma$ are uniformly sequentially continuous along $S_k \downarrow \emptyset$, and setwise limits on $\Sigma$ are automatically countably additive. The sequence $\delta_{n, 1}$ on finite subsets of $\mathbb{N}$ witnesses necessity of setwise convergence on the full $\sigma$-algebra.
2. **Nikodym's uniform boundedness theorem (`MeasureTheory.VectorMeasure.nikodym_boundedness`)**: via signed-measure gliding-hump diagonalization and Banach–Steinhaus on the complete dual space $E^*$ (without assuming completeness of $E$), setwise bounded families of vector measures on $\Sigma$ are uniformly bounded in norm and semivariation across all indices and subsets of $X$.

**Main declarations**

- `MeasureTheory.VectorMeasure.tendsto_uniform_of_antitone_iInter_empty`
- `MeasureTheory.VectorMeasure.tendsto_iSup_enorm_of_antitone_iInter_empty`
- `MeasureTheory.VectorMeasure.hasSum_limit_of_tendsto`
- `MeasureTheory.VectorMeasure.ofTendsto`
- `MeasureTheory.VectorMeasure.nikodymLimit`
- `MeasureTheory.VectorMeasure.tendsto_dirac_nat_of_finite_and_apply_univ`
- `MeasureTheory.VectorMeasure.nikodym_boundedness`
- `MeasureTheory.VectorMeasure.exists_semivariation_le_of_forall_measurableSet_norm_le`
- `MeasureTheory.VectorMeasure.exists_measurableSet_unbounded_of_unbounded`
- `MeasureTheory.VectorMeasure.exists_unbounded_dirac_family`

**Literature-linked results**

- *theorem, exact match* — Countably additive limit vector measure of a setwise convergent or setwise Cauchy sequence of vector measures. (2 declarations; Nikodym 1933; Diestel & Uhl 1977)
- *theorem, exact match* — Nikodym's convergence theorem: uniform countable additivity and countable additivity of the setwise limit of vector measures. (4 declarations; Nikodym 1933; Diestel & Uhl 1977)
- *theorem, exact match* — Nikodym's uniform boundedness theorem: a setwise bounded family of countably additive vector measures is uniformly bounded across all measurable sets. (3 declarations; Nikodym 1933; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nikodym 1933](https://doi.org/10.1007/bf01708880), *Sur les suites convergentes de fonctions parfaitement additives d'ensemble abstrait*; [Nikodym 1933](https://doi.org/10.1007/bf01708879), *Sur les familles bornées de fonctions parfaitement additives d'ensemble abstrait*


### Polar Decomposition and Scalar Integration for Hilbert-Valued Vector Measures

`PaperLib.MeasureTheory.VectorMeasure.PolarDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/PolarDecomposition.lean) · 14 public theorems · 6 definitions · 490 lines

Flags: 2 formalization caveats

This module establishes the Radon–Nikodym polar decomposition and scalar-integrand Bochner bridge for bounded-variation vector measures taking values in an arbitrary complete inner-product space $Y$ over $\mathbb{K} \in \{\mathbb{R}, \mathbb{C}\}$:

1. **Scalar-action vector-measure density bridge (`integral_lsmul_withDensityᵥ`)**: for any integrable Hilbert-valued density $g \in L^1(\nu; Y)$ and scalar integrand $f : X \to \mathbb{K}$, the paired vector-measure integral $\int^{\mathrm{v}} f(x) \, \mathrm{d}(\nu.\mathrm{withDensity}_v\,g)$ under `ContinuousLinearMap.lsmul ℝ 𝕜` coincides unconditionally with the Bochner integral $\int_X f(x) \cdot g(x) \, \mathrm{d}\nu(x)$ (matching zero outside integrability).
2. **Hilbert-space Radon–Nikodym and polar decomposition (`polarDensity`)**: via Riesz duality on the Hilbert space $L^2(|\mu|; Y)$, every bounded-variation vector measure $\mu : \Sigma \to Y$ admits a strongly measurable polar density $h = \mathrm{polarDensity}\;\mathbb{K}\;\mu : X \to Y$ satisfying $\|h(x)\| \le 1$ everywhere, $\|h(x)\| = 1$ $|\mu|$-almost everywhere, and $|\mu|.\mathrm{withDensity}_v\,h = \mu$.
3. **Normalized variation probability measure (`variationProb`)**: equips any nonzero bounded-variation vector measure $\mu$ with the probability law $p = |\mu|(X)^{-1} |\mu|$ and expresses scalar-integrand synthesis as $|\mu|(X) \int_X f(x) \cdot h(x) \, \mathrm{d}p(x)$, accompanied by an infinite-dimensional witness on $\ell^2(\mathbb{N}; \mathbb{C})$.

**Main declarations**

- `MeasureTheory.VectorMeasure.integral_lsmul_withDensityᵥ`
- `MeasureTheory.VectorMeasure.polarDensity`
- `MeasureTheory.VectorMeasure.stronglyMeasurable_polarDensity`
- `MeasureTheory.VectorMeasure.norm_polarDensity_le_one`
- `MeasureTheory.VectorMeasure.integrable_polarDensity`
- `MeasureTheory.VectorMeasure.withDensityᵥ_polarDensity`
- `MeasureTheory.VectorMeasure.ae_norm_polarDensity_eq_one`
- `MeasureTheory.VectorMeasure.integral_lsmul_eq_bochner_polarDensity`
- `MeasureTheory.VectorMeasure.variationProb`
- `MeasureTheory.VectorMeasure.isProbabilityMeasure_variationProb`
- `MeasureTheory.VectorMeasure.integral_lsmul_eq_smul_integral_variationProb`
- `MeasureTheory.VectorMeasure.exists_polarDensity_lp2_witness`

**Literature-linked results**

- *theorem, exact match* — Unit-norm polar Radon-Nikodym density d mu / d|mu| and normalized variation probability measure. (2 declarations; Diestel & Uhl 1977; Rudin 1987; Bochner 1933)
- *theorem, exact match* — Polar decomposition mu = u d|mu| with ||u|| = 1 |mu|-a.e. for Hilbert-valued vector measures of bounded variation and Bochner-integral synthesis formula. (8 declarations; Diestel & Uhl 1977; Rudin 1987; Bochner 1933)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; Rudin 1987, *Real and Complex Analysis*; [Bochner 1933](https://doi.org/10.4064/fm-20-1-262-176), *Integration von Funktionen, deren Werte die Elemente eines Vektorraumes sind*


### The Radon–Nikodým Property, Phillips's Theorem, and Bochner Duality

`PaperLib.MeasureTheory.VectorMeasure.RadonNikodym` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/RadonNikodym.lean) · 10 public theorems · 11 definitions · 1,418 lines

This module develops the Radon–Nikodým Property (RNP) for normed and Banach spaces over `ℝ` or `ℂ`, following Diestel and Uhl (*Vector Measures*, Chapters III–IV):

1. **The Radon–Nikodým Property (`MeasureTheory.HasRadonNikodymProperty`)**: characterizes spaces `E` in which every `μ`-absolutely continuous countably additive `E`-valued vector measure of bounded total variation on a finite measure space admits a Bochner-integrable density, proves invariance under `ContinuousLinearEquiv` and `LinearIsometryEquiv`, and establishes RNP for `ℝ` and `𝕜` (`RCLike 𝕜`).
2. **Phillips's Reflexive RNP Theorem (`MeasureTheory.HasRadonNikodymProperty.of_surjective_inclusionInDoubleDual`)**: every reflexive real Banach space has the Radon–Nikodým Property via total-variation reduction, separable reflexive subspaces, weak ball compactness, and upward Bochner martingale convergence.
3. **Bochner $L^1$–$L^\infty$ Duality (`MeasureTheory.bochnerDualLinearIsometryEquiv`)**: when `StrongDual ℝ E` has RNP on `(Ω, Σ, μ)`, `g ↦ (f ↦ ∫ ω, g ω (f ω) ∂μ)` gives a linear isometry equivalence `Lp (StrongDual ℝ E) ⊤ μ ≃ₗᵢ[ℝ] StrongDual ℝ (Lp E 1 μ)`.

**Main declarations**

- `MeasureTheory.HasRadonNikodymProperty`, `MeasureTheory.hasRadonNikodymProperty_def`, `MeasureTheory.hasRadonNikodymProperty_iff`, `MeasureTheory.HasRadonNikodymProperty.exists_integrable_eq_setIntegral`, `MeasureTheory.HasRadonNikodymProperty.continuousLinearEquiv_iff`, `MeasureTheory.HasRadonNikodymProperty.linearIsometryEquiv_iff`, `MeasureTheory.hasRadonNikodymProperty_real`, `MeasureTheory.hasRadonNikodymProperty_self`
- `MeasureTheory.HasRadonNikodymProperty.of_surjective_inclusionInDoubleDual`, `MeasureTheory.HasRadonNikodymProperty.of_finiteDimensional`
- `MeasureTheory.bochnerDualLinearIsometryEquiv`, `MeasureTheory.bochnerDualLinearIsometryEquiv_apply`

**Literature-linked results**

- *theorem, exact match* — Radon-Nikodym Property predicate for normed/Banach spaces and the Bochner dual linear isometric equivalence L^1(mu; E)* ~= L^infty(mu; E*) under RNP. (2 declarations; Diestel & Uhl 1977; Bourgin 1983)
- *theorem, exact match* — Isomorphic invariance of RNP and Phillips's theorem that every reflexive (in particular finite-dimensional) Banach space has the Radon-Nikodym Property. (5 declarations; Phillips 1943; Diestel & Uhl 1977; Bourgin 1983)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bourgin 1983](https://doi.org/10.1007/bfb0069321), *Geometric Aspects of Convex Sets with the Radon-Nikodým Property*; [Phillips 1943](https://doi.org/10.2307/2371776), *On Weakly Compact Subsets of a Banach Space*


### Tuples of scalar measures of regular variation and the dual of vector-valued continuous functions

`PaperLib.MeasureTheory.VectorMeasure.RegularTuple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/RegularTuple.lean) · 45 public theorems · 9 definitions · 719 lines

Let `X` be a compact topological space with its Borel σ-algebra, `𝕜` be `ℝ` or `ℂ` (any `RCLike` field), and `ι` be a finite index type. Given a tuple `ν : ι → regularSubmodule X 𝕜` of scalar measures of finite regular variation, pairing coordinatewise with a continuous vector-valued function `f : C(X, ι → 𝕜)` defines a continuous linear functional

**Main definitions**

- `PaperLib.MeasureTheory.VectorMeasure.coordProjContinuousMap`: coordinate projection `C(X, ι → 𝕜) →L[𝕜] C(X, 𝕜)`.
- `PaperLib.MeasureTheory.VectorMeasure.singleContinuousMap`: single-coordinate embedding `C(X, 𝕜) →L[𝕜] C(X, ι → 𝕜)`.
- `PaperLib.MeasureTheory.VectorMeasure.tupleToDual`: the coordinatewise integration map `(ι → regularSubmodule X 𝕜) →L[𝕜] StrongDual 𝕜 C(X, ι → 𝕜)`.
- `PaperLib.MeasureTheory.VectorMeasure.diracTuple`: coordinatewise Dirac measure tuples.
- `PaperLib.MeasureTheory.VectorMeasure.continuousMapEuclideanEquiv`: canonical continuous linear equivalence `C(X, EuclideanSpace 𝕜 ι) ≃L[𝕜] C(X, ι → 𝕜)`.
- `PaperLib.MeasureTheory.VectorMeasure.euclideanTupleToDual`: the canonical dual pairing `(ι → regularSubmodule X 𝕜) →L[𝕜] StrongDual 𝕜 C(X, EuclideanSpace 𝕜 ι)`.

**Main results**

- `PaperLib.MeasureTheory.VectorMeasure.norm_tupleToDual_opNorm_le`: operator norm bound `‖tupleToDual X 𝕜 ι‖ ≤ Fintype.card ι`.
- `PaperLib.MeasureTheory.VectorMeasure.tupleToDual_injective`: injectivity of `tupleToDual` on compact Hausdorff spaces.
- `PaperLib.MeasureTheory.VectorMeasure.linearIndependent_tupleToDual_iff`, `PaperLib.MeasureTheory.VectorMeasure.ker_tupleToDual_linearCombination`, and `PaperLib.MeasureTheory.VectorMeasure.finrank_span_tupleToDual`: preservation of linear independence, linear-combination kernels, and span dimension.
- `PaperLib.MeasureTheory.VectorMeasure.linearIndependent_diracTuple`: linear independence of coordinatewise Dirac tuples on `T1` Borel spaces.
- `PaperLib.MeasureTheory.VectorMeasure.euclideanTupleToDual_injective`, `PaperLib.MeasureTheory.VectorMeasure.linearIndependent_euclideanTupleToDual_iff`, `PaperLib.MeasureTheory.VectorMeasure.ker_euclideanTupleToDual_linearCombination`, and `PaperLib.MeasureTheory.VectorMeasure.finrank_span_euclideanTupleToDual`: Euclidean counterparts.

**Literature-linked results**

- *theorem, exact match* — Coordinatewise pairing of finite tuples of regular Borel measures with vector-valued continuous functions and Dirac tuple witnesses. (6 declarations; Rudin 1987; Diestel & Uhl 1977; Kakutani 1941)
- *theorem, exact match* — Injectivity, operator-norm bound, and linear-independence preservation of the coordinatewise Riesz pairing on vector-valued continuous functions. (6 declarations; Rudin 1987; Diestel & Uhl 1977)

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Kakutani 1941](https://doi.org/10.2307/1968778), *Concrete Representation of Abstract (M)-Spaces (A characterization of the Space of Continuous Functions)*


### Rybakov's Theorem for Vector Measures

`PaperLib.MeasureTheory.VectorMeasure.Rybakov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/Rybakov.lean) · 18 public theorems · 4 definitions · 783 lines

This module proves Rybakov's theorem (`PaperLib.MeasureTheory.VectorMeasure.exists_rybakov_strongDual`): for every countably additive vector measure $\mu : \Sigma \to E$ on an arbitrary measurable space $(X, \Sigma)$ taking values in a real normed space $E$ (without assuming completeness or separability of $E$ or finite total variation of $\mu$), there exists a single continuous linear functional $\ell \in E^*$ with $\lVert \ell \rVert \le 1$ whose scalar variation $|\ell \circ \mu|$ is a control measure for $\mu$.

**Main definitions**

- `PaperLib.MeasureTheory.VectorMeasure.rybakovFunctional`: canonical unit-ball continuous linear functional $\ell_\mu \in E^*$ whose scalar variation $|\ell_\mu \circ \mu|$ is a control measure for $\mu$.

**Main results**

- `PaperLib.MeasureTheory.VectorMeasure.exists_rybakov_strongDual`, `PaperLib.MeasureTheory.VectorMeasure.exists_strongDual_variation_eq_zero_iff`: Rybakov's control-measure theorem and its three-way nullity characterization.
- `PaperLib.MeasureTheory.VectorMeasure.norm_rybakovFunctional_le_one`, `PaperLib.MeasureTheory.VectorMeasure.isControlMeasure_variation_rybakovFunctional`, `PaperLib.MeasureTheory.VectorMeasure.variation_rybakovFunctional_le_semivariation`, `PaperLib.MeasureTheory.VectorMeasure.variation_rybakovFunctional_eq_zero_iff_semivariation`: control, semivariation domination, and null-set properties of `rybakovFunctional`.
- `PaperLib.MeasureTheory.VectorMeasure.mapRange_rybakovFunctional_eq_zero_iff`, `PaperLib.MeasureTheory.VectorMeasure.rybakovFunctional_ne_zero`, `PaperLib.MeasureTheory.VectorMeasure.exists_rybakovFunctional_ne_zero`: faithfulness and non-vacuity of `rybakovFunctional`.

**Literature-linked results**

- *theorem, exact match* — Chosen unit-ball continuous linear functional witnessing Rybakov's control-measure theorem. (1 declaration; Rybakov 1970; Diestel & Uhl 1977)
- *theorem, exact match* — Rybakov's theorem (1970) strengthening Bartle-Dunford-Schwartz: existence of l in E* with ||l|| &lt;= 1 such that |l o mu| is a finite control measure for mu. (6 declarations; Rybakov 1970; Bartle, Dunford & Schwartz 1955; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Rybakov 1970](https://doi.org/10.1007/bf01093500), *Theorem of Bartle, Dunford, and Schwartz concerning vector measures*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*


### Calculus of Semivariation for Vector Measures

`PaperLib.MeasureTheory.VectorMeasure.Semivariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/Semivariation.lean) · 29 public theorems · 0 definitions · 448 lines

This module develops the algebraic and analytic calculus of the semivariation of a countably additive vector measure, proves the Bartle–Dunford–Schwartz subset norm sandwich, and establishes countable subadditivity and sequential continuity of semivariation at $\emptyset$.

**Main declarations**

- `MeasureTheory.VectorMeasure.semivariation_def`, `MeasureTheory.VectorMeasure.semivariation_smul`, `MeasureTheory.VectorMeasure.semivariation_mapRangeL_le`, `MeasureTheory.VectorMeasure.semivariation_restrict_apply`, `MeasureTheory.VectorMeasure.semivariation_dirac`, `MeasureTheory.VectorMeasure.semivariation_eq_variation`: semivariation calculus.
- `MeasureTheory.VectorMeasure.iSup_enorm_subset_le_semivariation`, `MeasureTheory.VectorMeasure.semivariation_le_two_mul_iSup_enorm_subset`, `MeasureTheory.VectorMeasure.semivariation_eq_zero_iff`, `MeasureTheory.VectorMeasure.semivariation_iUnion_le`, `MeasureTheory.VectorMeasure.tendsto_semivariation_of_antitone_iInter_empty`: subset sandwich, nullity, countable subadditivity, and sequential continuity at $\emptyset$.

**Literature-linked results**

- *theorem, exact match* — Finiteness, subadditivity, countable subadditivity, and the Bartle-Dunford-Schwartz subset-supremum norm sandwich sup_{B subset A} ||mu(B)|| &lt;= ||mu||(A) &lt;= 2 sup_{B subset A} ||mu(B)||. (9 declarations; Bartle, Dunford & Schwartz 1955; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Bartle, Dunford & Schwartz 1955](https://doi.org/10.4153/cjm-1955-032-1), *Weak Compactness and Vector Measures*


### Signed Radon Measures and Schwartz Distributional Order

`PaperLib.MeasureTheory.VectorMeasure.SignedRadon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/SignedRadon.lean) · 57 public theorems · 15 definitions · 929 lines

Develops the theory of signed Radon measures on topological measurable spaces—pairs of mutually singular locally finite nonnegative measures representing the positive and negative Jordan parts of a locally finite signed measure without assuming finite total variation—together with their integration theory and canonical embedding into real-valued Schwartz distributions on open subsets of normed spaces (Folland, *Real Analysis*, §7.3). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MeasureTheory.SignedRadonMeasure`: mutually singular pair of locally finite measures `(posPart, negPart)` on a topological measurable space, with `Zero`, `Inhabited`, `InvolutiveNeg`, `SMul ℝ≥0`, and `SMul ℝ` instances.
- `PaperLib.MeasureTheory.SignedRadonMeasure.totalVariation`: total variation measure `ν⁺ + ν⁻`, with `IsLocallyFiniteMeasure` instance.
- `PaperLib.MeasureTheory.SignedRadonMeasure.restrict`: restriction to an arbitrary subset.
- `PaperLib.MeasureTheory.SignedRadonMeasure.ofMeasure`, `ofNegMeasure`, `ofJordanDecomposition`, `withSignedDensity`, `addOfMutuallySingular`: canonical constructors and mutually singular sum.
- `PaperLib.MeasureTheory.SignedRadonMeasure.IsNonpos`, `IsNonneg`, `IsNonposOn`, `IsNonnegOn`: global and subset sign predicates.
- `PaperLib.MeasureTheory.SignedRadonMeasure.Integrable`, `integral`: Bochner integrability and signed integral `∫ F dν⁺ - ∫ F dν⁻`.
- `PaperLib.MeasureTheory.SignedRadonMeasure.toDistribution`: canonical embedding into real-valued Schwartz distributions `𝓓'(Ω, ℝ)` on open subsets `Ω`.

**Main results**

- `PaperLib.MeasureTheory.SignedRadonMeasure.integrable_iff_totalVariation`, `integrable_of_hasCompactSupport`: total-variation and compactly-supported continuous integrability criteria.
- `PaperLib.MeasureTheory.SignedRadonMeasure.integrable_withSignedDensity_iff`, `integral_withSignedDensity`: integrability and integral formula for signed densities.
- `PaperLib.MeasureTheory.SignedRadonMeasure.integral_addOfMutuallySingular`, `integral_nonpos_of_isNonpos`: additivity across mutually singular sums and sign preservation.
- `PaperLib.MeasureTheory.SignedRadonMeasure.toDistribution_apply`: evaluation of `toDistribution` on smooth compactly supported test functions.
- `PaperLib.MeasureTheory.SignedRadonMeasure.eqOn_open_of_toDistribution_eq`: distributional uniqueness of signed Radon measures restricted to an open set in finite dimensions.
- `PaperLib.MeasureTheory.SignedRadonMeasure.isNonposOn_open_iff_toDistribution_nonpos`: equivalence between measure-theoretic nonpositivity on an open set and distributional nonpositivity.
- `PaperLib.MeasureTheory.SignedRadonMeasure.exists_infinite_posPart_signedRadonMeasure_real`: witness on `ℝ` with infinite positive mass, a negative Dirac atom, and local nonpositivity.

**Literature-linked results**

- *theorem, exact match* — Locally finite signed Radon measures as mutually singular Jordan pairs, total variation, integration, and embedding into real-valued Schwartz distributions. (8 declarations; Folland 1984; Schwartz 1966; Bogachev 2007)
- *theorem, exact match* — Total-variation integrability criterion, compact-support integrability, uniqueness of signed Radon measures from their induced Schwartz distributions, and positivity/nonpositivity order equivalence. (7 declarations; Folland 1984; Schwartz 1966; Rudin 1987)

**Sources**: [Folland 1984](https://openalex.org/W1582706191), *Real Analysis: Modern Techniques and Their Applications*; Rudin 1987, *Real and Complex Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Schwartz 1966](https://openalex.org/W1490039160), *Théorie des distributions*


### Uhl's Weak Lyapunov Convexity Theorem for Banach-Space Vector Measures

`PaperLib.MeasureTheory.VectorMeasure.UhlLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/VectorMeasure/UhlLyapunov.lean) · 13 public theorems · 3 definitions · 633 lines

This module develops nonatomicity for Banach-space-valued vector measures and proves Uhl's weak extension of Lyapunov's convexity theorem (`Uhl 1969, Proc. Amer. Math. Soc. 23, 158–163`; `Diestel–Uhl, Vector Measures, Theorem IX.1.10`): if $\mu$ is a finite nonnegative measure on a measurable space $(X, \Sigma)$, $E$ is a real Banach space, $f \in \mathcal{L}_1(\mu, E)$ is Bochner integrable, and the indefinite Bochner integral vector measure $G(A) = \int_A f \, d\mu$ is nonatomic, then the norm closure $\overline{G(\Sigma)}$ of its range is both convex and norm-compact.

**Main declarations**

- `MeasureTheory.VectorMeasure.IsNonatomic`: nonatomicity of a countably additive vector measure (`∀ A ∈ Σ, G A ≠ 0 → ∃ B ∈ Σ, B ⊆ A ∧ G B ≠ 0 ∧ G (A \ B) ≠ 0`).
- `MeasureTheory.VectorMeasure.isNonatomic_def`, `MeasureTheory.VectorMeasure.isNonatomic_iff`, `MeasureTheory.VectorMeasure.isNonatomic_zero`, `MeasureTheory.VectorMeasure.IsNonatomic.neg`, `MeasureTheory.VectorMeasure.IsNonatomic.restrict`: definitional lemmas and closure properties.
- `MeasureTheory.IsAtomless.exists_subset_setIntegral_eq_half`: half-mass measurable subset splitting for integrable real-valued functions against an atomless finite measure.
- `MeasureTheory.IsAtomless.isNonatomic_withDensityᵥ`: any Bochner indefinite integral `μ.withDensityᵥ f` with respect to an atomless finite measure `μ` is nonatomic.
- `MeasureTheory.VectorMeasure.isAtomless_restrict_support_of_isNonatomic_withDensityᵥ`: if `μ.withDensityᵥ f` is nonatomic for a strongly measurable integrable function `f`, then `μ` restricted to `{x | f x ≠ 0}` is atomless.
- `MeasureTheory.VectorMeasure.isCompact_closure_range_withDensityᵥ`, `MeasureTheory.VectorMeasure.convex_closure_range_withDensityᵥ`: Uhl's weak Lyapunov convexity and norm-compactness theorem for Radon–Nikodym representable nonatomic Banach-space vector measures.
- `MeasureTheory.VectorMeasure.not_isNonatomic_dirac`, `MeasureTheory.VectorMeasure.not_convex_closure_range_dirac_withDensityᵥ`: Dirac point-mass counterexamples showing nonatomicity is sharp.

**Literature-linked results**

- *theorem, exact match* — Nonatomicity predicate for Banach-space-valued countably additive vector measures. (1 declaration; Uhl 1969; Diestel & Uhl 1977)
- *theorem, exact match* — Uhl's weak Lyapunov convexity theorem (1969): the norm closure of the range of a nonatomic Radon-Nikodym-representable Banach-space vector measure is compact and convex. (7 declarations; Uhl 1969; Halmos 1948; Diestel & Uhl 1977)

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Bourgin 1983](https://doi.org/10.1007/bfb0069321), *Geometric Aspects of Convex Sets with the Radon-Nikodým Property*; [Uhl 1969](https://doi.org/10.1090/s0002-9939-1969-0264029-1), *The Range of a Vector-Valued Measure*; [Halmos 1948](https://doi.org/10.1090/s0002-9904-1948-09020-6), *The range of a vector measure*


