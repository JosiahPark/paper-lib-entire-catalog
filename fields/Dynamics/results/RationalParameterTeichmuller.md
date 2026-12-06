# Rational Parameter Teichmuller

Area `PaperLib.Dynamics.RationalParameterTeichmuller` of DeepMind's PaperLib: 22 modules, 627 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BeltramiDiffeo` | 6 | Global Diffeomorphism and Uniform Bounds for Smooth Small-Distortion Beltrami Maps |
| `BeltramiHomeo` | 12 | Measurable Small-Distortion Beltrami Homeomorphisms |
| `BeltramiMap` | 8 | Measurable Compact-Support Beltrami Homeomorphisms |
| `BeltramiSmooth` | 16 | Smooth Regularity of Small-Distortion Beltrami Solutions via $L^4$ Difference Quotients |
| `BeltramiStoilow` | 5 | Stoilow Conjugation and Holomorphy of Small-Distortion Beltrami Homeomorphisms |
| `BeltramiUniqueness` | 5 | `L²` Uniqueness of Compact-Support Beltrami Homeomorphisms |
| `BeurlingBeltrami` | 28 | Beurling `L^p` Interpolation and Compact-Support Beltrami Solutions |
| `FixedPointMultiplicity` | 65 | Projective Fixed-Point Multiplicity, Dynamical Classes, and Reciprocal Charts |
| `InvariantBeltrami` | 100 | Dynamically Invariant Beltrami Forms, Sullivan Dimension Bounds, and Dynamical Moduli Groups |
| `JoukowskiDynamics` | 4 | Fatou–Liouville Criterion and Rotation Separation for Joukowski Maps |
| `MilnorModuli` | 47 | Universal Quadratic Multiplier Invariants and Milnor's Moduli Equivalence |
| `ParabolicFatou` | 26 | Parabolic Fatou Coordinates for Joukowski Maps |
| `ParabolicPetal` | 1 | Attracting Leau–Fatou Petals and Exclusion of Multiplier-1 Cycles for Joukowski Maps |
| `ParameterSpace/Basic` | 74 | Projective Line Möbius Actions, Matrix Polynomial Actions, and Resultant Transformations |
| `ParameterSpace/Moduli` | 56 | Field Resultant Criterion, Rational Map Moduli, and Concrete Quadratic Witnesses |
| `ProjectiveMultiplier` | 80 | Projective Multipliers and the Rational Holomorphic Fixed-Point Index |
| `RayLanding` | 2 | Periodic Dynamical Ray Landing via Finite-Area Estimates |
| `ResidueIndex` | 45 | The Residue Fixed-Point Index and Real Non-Attractive Multipliers |
| `SmoothBeltrami` | 11 | Smooth Beltrami Homeomorphisms and Uniform Inverse Morrey Bounds |
| `SnailLemma` | 1 | Milnor's Snail Lemma via an Area–Length Rectangle Estimate |
| `TinyBeltrami` | 29 | Small-Distortion Measurable Riemann Mapping Theorem in $L^4$ |
| `UnivalentGrowth` | 6 | Koebe Growth and Omitted-Value Bounds for Univalent Functions |

### Global Diffeomorphism and Uniform Bounds for Smooth Small-Distortion Beltrami Maps

`PaperLib.Dynamics.RationalParameterTeichmuller.BeltramiDiffeo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeltramiDiffeo.lean) · 6 public theorems · 0 definitions · 812 lines

Pure-proof under standard Lean axioms that for every smooth compactly supported Beltrami coefficient $\mu \in C_c^\infty(\mathbb{C}, \mathbb{C})$ with $\|\mu\|_\infty \le \varepsilon_0$ and $\mathrm{supp}\,\mu \subseteq \overline{B(0, R)}$, the normalized $L^4$ Beltrami solution $\psi_\mu(w) = w + (P h_\mu)(w)$ from `TinyBeltrami`:

1. is $C^2(\mathbb{C})$ and solves $\bar\partial \psi_\mu = \mu\,\partial \psi_\mu$ everywhere;
2. has nonvanishing holomorphic derivative $\partial \psi_\mu(z) = e^{s(z)} \neq 0$ everywhere;
3. is a global $C^1$ diffeomorphism $\mathbb{C} \simeq_t \mathbb{C}$ with $C^1$ inverse;
4. satisfies uniform displacement and inverse $1/2$-Hölder bounds depending ONLY on $R$.

**Main declarations**

- `Dynamics.conjWirtingerDeriv_wirtingerDeriv_comm`: mixed Wirtinger derivatives commute for $C^2$.
- `Dynamics.tendsto_wirtingerDeriv_cobounded_zero`: $\partial u(w) \to 0$ at $\infty$ for $C^1$ $u$.
- `Dynamics.contDiff_two_and_wirtingerDeriv_ne_zero_of_smooth`: $C^2$ and $\partial \psi_\mu \ne 0$.
- `Dynamics.exists_beltramiSmoothHomeo`: global homeomorphism $\mathbb{C} \simeq_t \mathbb{C}$ with $C^1$ inverse for smooth $\mu$.
- `Dynamics.exists_uniform_beltramiSmooth_bounds`: uniform displacement and lower $1/2$-Hölder bounds depending only on the support radius $R$.

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*


### Measurable Small-Distortion Beltrami Homeomorphisms

`PaperLib.Dynamics.RationalParameterTeichmuller.BeltramiHomeo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeltramiHomeo.lean) · 12 public theorems · 2 definitions · 731 lines

Under standard Lean axioms, measurable Riemann mapping theorem for small-distortion compactly supported Beltrami coefficients $\mu \in L^\infty(\mathbb{C})$ with $\|\mu\|_\infty \le \varepsilon_0$ and $\mathrm{supp}\,\mu \subseteq \overline{B(0, R)}$.

**Main declarations**

- `Dynamics.exists_cauchyTransform_sup_bound`: global uniform bound on $\|P h\|_\infty$ in terms of $\|h\|_{L^4}$ and the support radius $R$.
- `Dynamics.tendsto_beltramiSourceLp_and_tendstoUniformly_beltramiMap_of_ae`: $L^4$ source convergence and uniform convergence of `beltramiMap` on $\mathbb{C}$ under a.e. convergence.
- `Dynamics.exists_smooth_approx_beltrami`: smooth compactly supported mollification sequence converging a.e. and in $L^4$.
- `Dynamics.exists_uniform_beltramiMap_bounds`, `Dynamics.bijective_beltramiMap`: uniform displacement, $1/2$-Hölder lower bound, and bijectivity for measurable small-distortion maps.
- `Dynamics.beltramiHomeo`: global homeomorphism $\mathbb{C} \simeq_t \mathbb{C}$ for measurable small-distortion $\mu$.
- `Dynamics.tendstoUniformly_beltramiHomeo_and_symm_of_ae`: uniform convergence of both $e_k$ and $e_k^{-1}$ on $\mathbb{C}$.
- `Dynamics.beltramiSphereHomeo`: sphere extension $\widehat{\mathbb{C}} \simeq_t \widehat{\mathbb{C}}$ fixing $\infty$.

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*


### Measurable Compact-Support Beltrami Homeomorphisms

`PaperLib.Dynamics.RationalParameterTeichmuller.BeltramiMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeltramiMap.lean) · 8 public theorems · 1 definitions · 880 lines

This file extends the smooth compact-support Beltrami solver of `SmoothBeltrami.lean` to arbitrary measurable compactly supported Beltrami coefficients `μ` with `‖μ‖ ≤ k < 1`:

1. `exists_smooth_ae_approx_beltrami`: smooth compactly supported mollifications preserving the pointwise bound `‖μ_n z‖ ≤ k` everywhere and converging almost everywhere to `μ`.
2. `compactBeltramiMap_congr_ae_and_radius`: independence of `compactBeltramiMap` from the a.e. representative of `μ` and the enclosing support radius `R`.
3. `exists_uniform_compactBeltrami_homeo` and `compactBeltramiHomeo`: every measurable compactly supported `μ` with `k * ‖B_p‖ < 1` induces a homeomorphism `ℂ ≃ₜ ℂ` equal to `compactBeltramiMap`, together with uniform inverse displacement and inverse Morrey Hölder bounds depending only on `p, k, R`.
4. `tendstoUniformly_compactBeltramiHomeo_symm_of_ae_tendsto`: uniform convergence of both forward and inverse compact-support Beltrami homeomorphisms under a.e. convergence of `μ_n`.
5. `contDiffOn_compactBeltramiHomeo_of_contDiffOn`: local `C¹` regularity, Beltrami equation, and positive Jacobian on any open set `U ⊆ ℂ` where `μ` is smooth.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_smooth_ae_approx_beltrami`, `beltramiSourceLp_unique`, `compactBeltramiMap_congr_ae_and_radius`, `exists_uniform_compactBeltrami_homeo`, `compactBeltramiHomeo`, `compactBeltramiHomeo_apply`, `exists_holderWith_compactBeltramiHomeo_symm`, `tendstoUniformly_compactBeltramiHomeo_symm_of_ae_tendsto`, `contDiffOn_compactBeltramiHomeo_of_contDiffOn`

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*; [Morrey 1938](https://doi.org/10.1090/s0002-9947-1938-1501936-8), *On the solutions of quasi-linear elliptic partial differential equations*


### Smooth Regularity of Small-Distortion Beltrami Solutions via $L^4$ Difference Quotients

`PaperLib.Dynamics.RationalParameterTeichmuller.BeltramiSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeltramiSmooth.lean) · 16 public theorems · 3 definitions · 1,276 lines

Pure-proof under standard Lean axioms that for every smooth compactly supported Beltrami coefficient $\mu \in C_c^\infty(\mathbb{C}, \mathbb{C})$ with $\|\mu\|_\infty \le \varepsilon_0$ and $\mathrm{supp}\,\mu \subseteq \overline{B(0, R)}$, and every $g \in C_c^\infty(\mathbb{C})$ supported in $\overline{B(0, R)}$, the $L^4$ solution $h = (I - M_\mu T_4)^{-1} g$ yields a $C^2$ Cauchy transform $P h$ solving $\bar\partial (P h) = g + \mu\,\partial (P h)$ everywhere with $(P h)(w) \to 0$ at $\infty$.

**Main declarations**

- `Dynamics.mollifyBump`: standard sequence of smooth bump mollifiers of outer radius `1/(m+1)`.
- `Dynamics.beurlingT4_translateLp`: translation equivariance of the $L^4$ Beurling transform.
- `Dynamics.diffQuotLp4`: real $L^4$ difference quotient along direction `v`.
- `Dynamics.tendsto_diffQuotLp4_beltramiInv`: $L^4$ difference-quotient bootstrap for $(I - M_\mu T_4)^{-1}$.
- `Dynamics.contDiff_two_cauchyTransform_beltramiInv`: $C^2$ regularity of $P h$ for smooth compactly supported $\mu, g$.

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*


### Stoilow Conjugation and Holomorphy of Small-Distortion Beltrami Homeomorphisms

`PaperLib.Dynamics.RationalParameterTeichmuller.BeltramiStoilow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeltramiStoilow.lean) · 5 public theorems · 0 definitions · 1,121 lines

standard Lean axioms Stoilow conjugation theorems for `Dynamics.beltramiHomeo` proved via exact Jacobian cancellation, uniform $L^4$ bounds on $\partial e_k$, $(4, 4, 2)$ Hölder bounds, and Weyl's lemma (`TauCeti.Analysis.Complex.Wirtinger.Weyl`).

**Main declarations**

- `Dynamics.det_fderiv_eq_normSq_wirtinger_sub`: $\det_{\mathbb{R}} Df = |\partial f|^2 - |\bar\partial f|^2$.
- `Dynamics.det_mul_conjWirtingerDeriv_conj`: exact Jacobian-cancellation identity for $(\det_{\mathbb{R}} D e(z)) \cdot \bar\partial(e \circ f \circ e^{-1})(e(z))$.
- `Dynamics.differentiableOn_beltramiHomeo_of_ae_zero`: `beltramiHomeo` is holomorphic on any open set where $\mu = 0$ a.e.
- `Dynamics.differentiableOn_conj_beltramiHomeo`: for any orientation-preserving $C^1$ local diffeomorphism $f$ on an open set $U$ pulling $\mu$ back to $\mu$ a.e., $e \circ f \circ e^{-1}$ is holomorphic on $e(U)$.
- `Dynamics.differentiableOn_conj_beltramiHomeo_of_differentiableOn_of_isolated_crit`: holomorphic variant with isolated critical points, using removable singularities.

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Branner & Fagella 2014](https://doi.org/10.1017/cbo9781107337602), *Quasiconformal Surgery in Holomorphic Dynamics*


### `L²` Uniqueness of Compact-Support Beltrami Homeomorphisms

`PaperLib.Dynamics.RationalParameterTeichmuller.BeltramiUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeltramiUniqueness.lean) · 5 public theorems · 0 definitions · 1,191 lines

This file establishes the `L²` uniqueness theory for measurable compact-support Beltrami homeomorphisms on `ℂ`, including across arbitrary finite singular sets:

1. `beurlingLp_ae_eq_beurlingL2`: for compactly supported `f ∈ L^p(ℂ)` (`2 ≤ p < ∞`), the `L^p` and `L²` Beurling transforms agree almost everywhere.
2. `compactBeltramiMap_indep_p`: independence of `compactBeltramiMap` from the supercritical exponent `p > 2`.
3. `hasWeakFDerivOn_cauchyTransform_L2`: weak Fréchet derivative `D(T f) = wirtingerCLM (B₂ f) f` for compactly supported `f ∈ L²(ℂ)`.
4. `hasWeakFDerivOn_of_contDiffOn_compl_finite`: removable finite singular sets for weak derivatives of continuous maps with `L¹_loc` derivative.
5. `eq_compactBeltramiHomeo_of_contDiffOn_compl_finite`: any homeomorphism `φ : ℂ ≃ₜ ℂ` with `φ z - z → 0` at `∞` that is `C¹` off a finite set `S` and solves `∂̄φ = μ * ∂φ` on `Sᶜ` coincides everywhere with `compactBeltramiHomeo μ`.

**Public declarations** (extracted from source; the module docstring lists none)

`beurlingLp_ae_eq_beurlingL2`, `compactBeltramiMap_indep_p`, `hasWeakFDerivOn_cauchyTransform_L2`, `hasWeakFDerivOn_of_contDiffOn_compl_finite`, `eq_compactBeltramiHomeo_of_contDiffOn_compl_finite`

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Lehto & Virtanen 1973](https://doi.org/10.1007/978-3-642-65513-5), *Quasiconformal Mappings in the Plane*


### Beurling `L^p` Interpolation and Compact-Support Beltrami Solutions

`PaperLib.Dynamics.RationalParameterTeichmuller.BeurlingBeltrami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/BeurlingBeltrami.lean) · 28 public theorems · 5 definitions · 1,432 lines

This module establishes the analytic core of the planar Measurable Riemann Mapping Theorem:

1. Riesz–Thorin interpolation between `‖beurlingL2 ℂ‖ ≤ 1` and the `L^4` Mihlin–Hörmander bound, yielding `p ∈ (2, 4)` with `k * ‖beurlingLp p‖ < 1` for every `0 ≤ k < 1`.
2. Contraction fixed-point solution of `h = μ + μ * B_p h` in `L^p(ℂ)` for compactly supported measurable `μ` with `‖μ‖_∞ ≤ k < 1`, global Morrey `(1 - 2/p)`-Hölder continuity of `T h` (yielding continuity of `f(w) = w + T h(w)`), decay `f(w) - w → 0` at infinity, weak derivatives `∂̄f = h` and `∂f = 1 + B_p h`, holomorphicity of `f` outside the support disc, and uniform convergence `f_n → f` on `ℂ` under a.e. convergence `μ_n → μ`.

**Public declarations** (extracted from source; the module docstring lists none)

`eLpNorm_beurlingL2_le_rpow`, `exists_beurlingLp_mul_lt_one`, `memLp_mul_of_ae_norm_le`, `mulBeltramiLp`, `coeFn_mulBeltramiLp`, `norm_mulBeltramiLp_sub_le`, `norm_mulBeltramiLp_le`, `memLp_of_support_subset_closedBall`, `thBeltramiSrcLp₁`, `beltramiSourceLp_eq`, `beltramiSourceLp_ae_eq`, `norm_beltramiSourceLp_le`, `beltramiSourceFun`, `support_beltramiSourceFun_subset`, `beltramiSourceFun_ae_eq`, `compactBeltramiMap`, `norm_cauchyTransform_le_of_lt_norm`, `exists_norm_cauchyTransform_le_global`, `exists_smooth_approx_compactSupport`, `exists_holderWith_cauchyTransform`, `wirtingerCLM`, `wirtingerCLM_apply`, `wirtingerCLM_fderiv`, `wirtingerCLM_conj_eq`, `wirtingerCLM_hol_eq`, `det_wirtingerCLM`, `hasWeakFDerivOn_cauchyTransform`, `continuous_compactBeltramiMap`, `tendsto_compactBeltramiMap_sub_id_cocompact`, `hasWeakFDerivOn_compactBeltramiMap`, `differentiableOn_compactBeltramiMap_compl_closedBall`, `tendsto_eLpNorm_zero_of_ae_tendsto_zero`, `tendstoUniformly_compactBeltramiMap_of_ae_tendsto`

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*; [Morrey 1938](https://doi.org/10.1090/s0002-9947-1938-1501936-8), *On the solutions of quasi-linear elliptic partial differential equations*


### Projective Fixed-Point Multiplicity, Dynamical Classes, and Reciprocal Charts

`PaperLib.Dynamics.RationalParameterTeichmuller.FixedPointMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/FixedPointMultiplicity.lean) · 65 public theorems · 8 definitions · 1,016 lines

Flags: 1 formalization caveat

Canonical embedding of nonzero polynomials into $\mathrm{Rat}_{\deg P}(K)$ (`Polynomial.toRatMap`), non-identity rational maps (`Dynamics.RatMap.IsNotIdentity`), projective fixed-point multiplicity (`Dynamics.RatMap.fixedPtMultiplicity`), multiple, superattracting, and weakly repelling fixed points (`Dynamics.RatMap.IsMultipleFixedPt`, `Dynamics.IsWeaklyRepellingFixedPt`, `Dynamics.RatMap.IsSuperattractingFixedPt`, `Dynamics.RatMap.IsWeaklyRepellingFixedPt`), the reciprocal chart at $\infty$ (`Polynomial.reciprocalChartMap`), $\mathrm{GL}_2$/$\mathrm{PGL}_2$ invariance, Beardon's count $\sum_{z \in \mathrm{Fix}(f)} m(f, z) = d + 1$, and $\mathbb{Q}$/$\mathbb{C}$ witnesses.

**Main declarations**

- `Polynomial.isRationalMapPair_one`, `Polynomial.toRatMap`, `Polynomial.fixedPtPoly_pairMobiusConj`, `Polynomial.fixedPtPoly_reflect`, `Polynomial.reciprocalChartMap`, `Polynomial.reciprocalChartMap_eq_eval_reflect_div`.
- `Dynamics.IsWeaklyRepellingFixedPt`, `Dynamics.IsRepellingFixedPt.isWeaklyRepellingFixedPt`.
- `Dynamics.RatMap.IsNotIdentity`, `Dynamics.RatMap.IsNotIdentity.of_two_le`, `Dynamics.RatMap.isNotIdentity_gl_smul_iff`, `Dynamics.RatMap.isNotIdentity_smul_iff`, `Dynamics.RatMap.isNotIdentity_iff_exists_evalP1_ne`.
- `Dynamics.RatMap.fixedPtMultiplicity`, `Dynamics.RatMap.IsMultipleFixedPt`, `Dynamics.RatMap.fixedPtMultiplicity_pos_iff`, `Dynamics.RatMap.fixedPtMultiplicity_eq_one_iff`, `Dynamics.RatMap.isMultipleFixedPt_iff_projMultiplier_eq_one`, `Dynamics.RatMap.fixedPtMultiplicity_gl_smul`, `Dynamics.RatMap.fixedPtMultiplicity_smul`, `Dynamics.RatMap.IsNotIdentity.finite_fixedPoints`, `Dynamics.RatMap.IsNotIdentity.sum_fixedPtMultiplicity_eq`, `Dynamics.RatMap.IsNotIdentity.ncard_fixedPoints_le`.
- `Dynamics.RatMap.IsSuperattractingFixedPt`, `Dynamics.RatMap.IsWeaklyRepellingFixedPt`, `Dynamics.RatMap.isSuperattractingFixedPt_finite_iff`, `Dynamics.RatMap.isWeaklyRepellingFixedPt_finite_iff`, `Dynamics.RatMap.eventuallyEq_reciprocalChartMap_nhds_zero`, `Dynamics.RatMap.hasDerivAt_reciprocalChartMap_zero`.

**Sources**: [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*


### Dynamically Invariant Beltrami Forms, Sullivan Dimension Bounds, and Dynamical Moduli Groups

`PaperLib.Dynamics.RationalParameterTeichmuller.InvariantBeltrami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/InvariantBeltrami.lean) · 100 public theorems · 17 definitions · 1,126 lines

Formalizes dynamically invariant Beltrami forms, the invariant $L^\infty$ Beltrami submodule $\mathcal{B}_1(f) \le L^\infty(\mathbb{C}, \mathbb{C})$, iterate and measurable support splittings, pointwise Wirtinger straightening equivalences, disjoint invariant-support linear independence and Sullivan wandering-set dimension bounds, and dynamical centralizers with marked moduli groups.

**Main declarations**

- `Differentiable.quasiMeasurePreserving_volume`, `Dynamics.IsHolomorphicBeltramiInvariantOn`, `Dynamics.IsHolomorphicBeltramiInvariant`, `Dynamics.IsInvariantBeltramiCoeff`, `Dynamics.beltramiInvarianceDefect`, `Dynamics.invariantBeltramiSubmodule`, `Dynamics.invariantBeltramiIndicatorLinearMap`.
- `Dynamics.planarWirtingerDerivBar_eq_zero_iff_intertwining`, `Dynamics.planarWirtingerDerivBar_eq_zero_iff_beltrami_invariant`, `Dynamics.linearIndependent_of_aedisjoint_invariantBeltramiSubmodule`, `Dynamics.card_le_finrank_of_aedisjoint_invariantBeltramiSubmodule`, `Dynamics.card_le_finrank_of_wandering_partition`, `Dynamics.not_module_finite_invariantBeltramiSubmodule_add_one`.
- `Dynamics.homeoCentralizer`, `Dynamics.IsQCDynamicalAut`, `Dynamics.restrictHomeomorphHom`, `Dynamics.trivialOnSubgroup`, `Dynamics.MarkedDynModuli`, `Dynamics.markedDynModuliToHomeomorph`, `Dynamics.homeoCentralizerConjMulEquiv`, `Dynamics.markedDynModuliConjMulEquiv`.

**Sources**: [McMullen 1995](https://doi.org/10.1515/9781400882557), *Complex Dynamics and Renormalization*; [Branner & Fagella 2014](https://doi.org/10.1017/cbo9781107337602), *Quasiconformal Surgery in Holomorphic Dynamics*; [Sullivan 1985](https://doi.org/10.2307/1971308), *Quasiconformal Homeomorphisms and Dynamics I. Solution of the Fatou-Julia Problem on Wandering Domains*; [McMullen & Sullivan 1998](https://doi.org/10.1006/aima.1998.1726), *Quasiconformal Homeomorphisms and Dynamics III. The Teichmüller Space of a Holomorphic Dynamical System*


### Fatou–Liouville Criterion and Rotation Separation for Joukowski Maps

`PaperLib.Dynamics.RationalParameterTeichmuller.JoukowskiDynamics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/JoukowskiDynamics.lean) · 4 public theorems · 0 definitions · 1,026 lines

Building on the attracting/repelling Fatou coordinates of `ParabolicFatou`, this file proves the three global dynamical obstructions for the Joukowski family `joukowskiMap A u = A + u + u⁻¹`:

1. **Unified Fatou–Liouville Criterion** (`not_exists_wedge_conj_of_disjoint_crit_orbits`): any injective holomorphic conjugation `β₀ : parabolicWedge R₂ → U` for `(joukowskiMap A)^[N]` (`N ≥ 1`) into a backward-invariant set `U ⊆ ℂ \ {0}` whose forward orbits avoid `0` and which misses the non-singular forward orbits of `+1` and `-1` extends via iterated holomorphic quadratic lifts to an injective entire function omitting `0`, contradicting `Differentiable.exists_eq_mul_add_of_injective`.
2. **Critical Escape Dichotomy** (`joukowski_one_tendsto_infty_of_neg_one_not`): if `A ≠ 0` and `-1 ∉ joukowskiBasinInfty A`, then `+1 ∈ joukowskiBasinInfty A`.
3. **Rotation-Separation & No Periodic Ray to `∞`** (`rotation_separation_inter_nonempty`, `not_tendsto_infty_periodic_ray_joukowski`): using `TauCeti.Contour.windingNumber`, a closed `C¹` curve in `ℂ \ {0}` winding non-trivially about `0` meets every unimodular rotate of itself; hence no periodic ray of period `N ≥ 2` outside `joukowskiBasinInfty A` whose first iterate is disjoint from itself can tend to `∞`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_exists_wedge_conj_of_disjoint_crit_orbits`, `joukowski_one_tendsto_infty_of_neg_one_not`, `rotation_separation_inter_nonempty`, `not_tendsto_infty_periodic_ray_joukowski`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Rees 1990](https://doi.org/10.1007/bf01231191), *Components of degree two hyperbolic rational maps*; [Milnor 1993](https://doi.org/10.1080/10586458.1993.10504267), *Geometry and Dynamics of Quadratic Rational Maps*


### Universal Quadratic Multiplier Invariants and Milnor's Moduli Equivalence

`PaperLib.Dynamics.RationalParameterTeichmuller.MilnorModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/MilnorModuli.lean) · 47 public theorems · 14 definitions · 1,009 lines

Universal commutative-ring quadratic multiplier numerators $S_1, S_2, S_3$ (`Polynomial.quadMultNum1`, `Polynomial.quadMultNum2`, `Polynomial.quadMultNum3`), Milnor's linear relation $S_3 = S_1 - 2 \, \mathrm{Res}_{2, 2}$ and $\mathrm{M}_2(R)$-covariance, symmetric invariants $\sigma_1, \sigma_2, \sigma_3$ on `RatMap 2 K` and `RationalModuli 2 K`, quadratic normal forms (`Dynamics.RatMap.quadTwoFixNF`, `Dynamics.RatMap.quadUnipotentNF`), and the characteristic-free Milnor--Silverman equivalence $\Sigma : \mathcal{M}_2(K) \simeq K \times K$.

**Main declarations**

- `Polynomial.quadMultNum1`, `Polynomial.quadMultNum2`, `Polynomial.quadMultNum3`, `Polynomial.resultant_two_two`, `Polynomial.quadMultNum3_eq_sub_two_mul_resultant`, `Polynomial.quadMultNum1_pairAdjConj`, `Polynomial.quadMultNum2_pairAdjConj`, `Polynomial.quadMultNum3_pairAdjConj`.
- `Dynamics.RatMap.quadSigma1`, `Dynamics.RatMap.quadSigma2`, `Dynamics.RatMap.quadSigma3`, `Dynamics.RationalModuli.milnorCoord`, `Dynamics.RatMap.quadTwoFixNF`, `Dynamics.RatMap.quadUnipotentNF`, `Dynamics.RationalModuli.milnorEquiv`.

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Milnor 1993](https://doi.org/10.1080/10586458.1993.10504267), *Geometry and Dynamics of Quadratic Rational Maps*


### Parabolic Fatou Coordinates for Joukowski Maps

`PaperLib.Dynamics.RationalParameterTeichmuller.ParabolicFatou` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/ParabolicFatou.lean) · 26 public theorems · 6 definitions · 1,284 lines

Flags: 2 formalization caveats

This file develops the parabolic Fatou coordinate infrastructure at `∞` for the Joukowski family `joukowskiMap A u = A + u + u⁻¹` (`A ≠ 0`):

1. **Wide Attracting Petal and Complement Bound**: in the normalized coordinate `v = u / A`, `normJoukowski c v = v + 1 + c / v` (`c = A⁻²`) preserves the wide wedge `widePetal R₀ = {v | v.re + |v.im| / 2 > R₀}` on which orbits escape to `∞`, and every sufficiently large point outside `widePetal R₀` lies in the left half-plane `{v | v.re < -R₁}`.
2. **Attracting and Repelling Fatou Coordinates** (`exists_attracting_fatou_coord`, `exists_repelling_fatou_coord`): constructed via uniform Weierstrass convergence of `v_k ∓ k - c * log (±v_k)`, with Cauchy derivative estimates `‖Φ_±' - 1‖ ≤ 1 / 4` and univalence.
3. **Generic Banach-Contraction Inverse** (`exists_wedge_right_inverse_of_coord_approx`): on the shift-invariant open convex wedge `parabolicWedge R₂ = {w | w.re - |w.im| > R₂}`.

**Public declarations** (extracted from source; the module docstring lists none)

`joukowskiMap`, `joukowskiMap_apply`, `joukowskiMap_one`, `joukowskiMap_neg_one`, `joukowskiMap_inv`, `hasDerivAt_joukowskiMap`, `differentiableAt_joukowskiMap`, `joukowskiBasinInfty`, `mem_joukowskiBasinInfty_iff`, `ne_zero_of_mem_joukowskiBasinInfty`, `map_mem_joukowskiBasinInfty`, `mem_joukowskiBasinInfty_of_map`, `parabolicWedge`, `mem_parabolicWedge_iff`, `isOpen_parabolicWedge`, `convex_parabolicWedge`, `add_one_mem_parabolicWedge`, `add_nat_mem_parabolicWedge_shift`, `normJoukowski`, `normJoukowski_apply`, `normJoukowski_conj`, `normJoukowski_iterate_conj`, `widePetal`, `mem_widePetal_iff`, `mul_mem_joukowskiBasinInfty_of_mem_widePetal`, `re_lt_neg_of_not_mem_widePetal`, `log_mul_of_re_pos`, `norm_log_one_add_sub_self_le_sq`, `exists_attracting_fatou_coord`, `exists_repelling_fatou_coord`, `exists_wedge_right_inverse_of_coord_approx`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Milnor 1993](https://doi.org/10.1080/10586458.1993.10504267), *Geometry and Dynamics of Quadratic Rational Maps*


### Attracting Leau–Fatou Petals and Exclusion of Multiplier-1 Cycles for Joukowski Maps

`PaperLib.Dynamics.RationalParameterTeichmuller.ParabolicPetal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/ParabolicPetal.lean) · 1 public theorems · 0 definitions · 1,193 lines

This file rules out parabolic periodic points of multiplier `1` for the Joukowski family `joukowskiMap A u = A + u + u⁻¹` (`A ≠ 0`) when the critical point `-1` is periodic:

1. **Non-identity of Iterates** (`joukowskiMap_iter_not_eventuallyEq_id`): for `N ≥ 1`, no pole-free point has `(joukowskiMap A)^[N] = id` locally, using finiteness of the pole set and escape of `widePetal` orbits.
2. **Parabolic Normal Form & Formal Fatou Cancellation** (`exists_parabolic_normal_form`, `exists_formal_fatou_coeffs`): reduces a multiplier-`1` fixed point to `g1(z) = z (1 - z^p / p + z^(p+1) r(z))` and inductively cancels the `z^1, ..., z^p` error terms using `geom_sum_mul` and `dslope`.
3. **Attracting Petal Coordinate** (`exists_attracting_petal_coord`): constructs a holomorphic attracting Fatou coordinate `Φ` on `{v | R₁ < v.re}` in `v = z^(-p)` coordinates via summable `p`-series telescoping, then inverts via `exists_wedge_right_inverse_of_coord_approx`.
4. **Exclusion of Multiplier-1 Cycles** (`joukowski_no_parabolic_mult_one_periodic`): applies `not_exists_wedge_conj_of_disjoint_crit_orbits` to the attracting basin of a multiplier-`1` periodic point when `-1` is periodic (so `+1` escapes to `∞` and `-1` is superattracting).

**Public declarations** (extracted from source; the module docstring lists none)

`joukowski_no_parabolic_mult_one_periodic`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Rees 1990](https://doi.org/10.1007/bf01231191), *Components of degree two hyperbolic rational maps*


### Projective Line Möbius Actions, Matrix Polynomial Actions, and Resultant Transformations

`PaperLib.Dynamics.RationalParameterTeichmuller.ParameterSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/ParameterSpace/Basic.lean) · 74 public theorems · 13 definitions · 693 lines

This module develops the algebraic and projective-line foundation for degree-$d$ rational map parameter spaces: `P1.equivOnePoint` and `DecidableEq`-free $\mathrm{GL}_2(K)$/$\mathrm{PGL}_2(K)$ Möbius actions on `P1 K`; fractional linear polynomials (`mobiusNum`, `mobiusDen`) and degree-$d$ matrix actions (`pairLeftAct`, `pairRightComp`, `pairAdjConj`, `pairMobiusConj`) with degree bounds, action laws, and iterate commutation (`iteratePair_pairMobiusConj`); and universal commutative-ring Sylvester resultant transformation laws under left action, right precomposition, adjugate conjugation, and $\mathrm{GL}_2(R)$ Möbius conjugation.

**Main declarations**

- `P1.equivOnePoint`, `P1.equivProjectivization_equivOnePoint`, `P1.instMulActionGL`, `P1.instMulActionPGL`, `P1.smul_infty`, `P1.smul_finite`, `P1.equivOnePoint_smul`.
- `Polynomial.mobiusNum`, `Polynomial.mobiusDen`, `Polynomial.pairLeftAct`, `Polynomial.pairRightComp`, `Polynomial.pairAdjConj`, `Polynomial.pairMobiusConj`, `Polynomial.pairAdjConj_coe_gl`, `Polynomial.pairMobiusConj_scalar`, `Polynomial.iteratePair_pairMobiusConj`.
- `Polynomial.resultant_mobiusNum_mobiusDen`, `Polynomial.resultant_pairLeftAct`, `Polynomial.resultant_pairRightComp`, `Polynomial.resultant_pairAdjConj`, `Polynomial.resultant_pairMobiusConj`.

**Literature-linked results**

- *theorem, exact match* — Universal commutative-ring Sylvester resultant transformation laws under GL₂ left action, right precomposition, and Möbius conjugation. (5 declarations; Gelfand, Kapranov & Zelevinsky 1994; Lang 2002; Silverman 2007)
- *theorem, exact match* — Equivalence P1 K ≃ OnePoint K, GL₂/PGL₂ Möbius actions, fractional linear polynomials, degree-d matrix pair actions, and iterate commutation. (69 declarations; Silverman 2007; Silverman 1998; Milnor 1993; Beardon 1991)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Silverman 1998](https://doi.org/10.1215/s0012-7094-98-09404-2), *The space of rational maps on ℙ¹*; [Milnor 1993](https://doi.org/10.1080/10586458.1993.10504267), *Geometry and Dynamics of Quadratic Rational Maps*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*


### Field Resultant Criterion, Rational Map Moduli, and Concrete Quadratic Witnesses

`PaperLib.Dynamics.RationalParameterTeichmuller.ParameterSpace.Moduli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/ParameterSpace/Moduli.lean) · 56 public theorems · 17 definitions · 699 lines

This module builds on `PaperLib.Dynamics.RationalParameterTeichmuller.ParameterSpace.Basic` to establish the field resultant coprimality criterion `Polynomial.isRationalMapPair_iff_resultant_ne_zero`, invariance of `IsRationalMapPair` and equivariance of `Polynomial.evalP1` under `Polynomial.pairMobiusConj`, the projective parameter space `Dynamics.RatMap d K`, moduli space `Dynamics.RationalModuli d K`, automorphism stabilizer `Dynamics.RatMap.autGroup`, equivariance of evaluation, fixed points, and iteration, the stabilizer conjugacy isomorphism `Dynamics.RatMap.autGroupMulEquiv`, and concrete quadratic witnesses over $\mathbb{Q}$.

**Main declarations**

- `Polynomial.isRationalMapPair_iff_resultant_ne_zero`, `Polynomial.IsRationalMapPair.pairMobiusConj`, `Polynomial.IsRationalMapPair.C_mul_unit`, `Polynomial.evalP1_pairMobiusConj`.
- `Dynamics.RatPair`, `Dynamics.ratPairSetoid`, `Dynamics.RatMap`, `Dynamics.RatMap.mkPair`, `Dynamics.RatMap.evalP1`, `Dynamics.RatMap.fixedPoints`, `Dynamics.RatMap.iterate`, `Dynamics.IsMobiusConjugate`, `Dynamics.RationalModuli`, `Dynamics.RatMap.toModuli`, `Dynamics.RatMap.autGroup`, `Dynamics.RatMap.evalP1_smul_apply`, `Dynamics.RatMap.iterate_smul`, `Dynamics.RatMap.autGroup_smul`, `Dynamics.RatMap.autGroupMulEquiv`.
- `Dynamics.swapGL`, `Dynamics.swapPGL`, `Dynamics.ratMapSq`, `Dynamics.ratMapSqAddX`, `Dynamics.ratMapSqAddOne`, `Dynamics.swapPGL_mem_autGroup_ratMapSq`, `Dynamics.swapPGL_notMem_autGroup_ratMapSqAddX`, `Dynamics.not_isMobiusConjugate_ratMapSq_ratMapSqAddOne`, `Dynamics.instNontrivialRationalModuliTwoRat`.

**Literature-linked results**

- *theorem, exact match* — Field Sylvester resultant coprimality criterion for degree-d rational map pairs and invariance under Möbius conjugation and unit scaling. (6 declarations; Gelfand, Kapranov & Zelevinsky 1994; Silverman 2007; Lang 2002)
- *theorem, exact match* — Projective parameter space RatMap d K, moduli space RationalModuli d K, automorphism stabilizer group autGroup, Möbius conjugacy equivariance, and concrete quadratic witnesses. (50 declarations; Silverman 1998; Milnor 1993; Silverman 2007; Mañé, Sad & Sullivan 1983)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; Milnor 2006, *Dynamics in One Complex Variable*; [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Silverman 1998](https://doi.org/10.1215/s0012-7094-98-09404-2), *The space of rational maps on ℙ¹*; [Milnor 1993](https://doi.org/10.1080/10586458.1993.10504267), *Geometry and Dynamics of Quadratic Rational Maps*; [Mañé, Sad & Sullivan 1983](https://doi.org/10.24033/asens.1446), *On the dynamics of rational maps*


### Projective Multipliers and the Rational Holomorphic Fixed-Point Index

`PaperLib.Dynamics.RationalParameterTeichmuller.ProjectiveMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/ProjectiveMultiplier.lean) · 80 public theorems · 6 definitions · 991 lines

Flags: 2 formalization caveats

Affine fixed-point polynomials (`Polynomial.fixedPtPoly`), Bruhat generation and transitivity helpers on $\mathrm{GL}_2(K)$ and $\mathbb{P}^1(K)$, projective fixed-point multipliers (`Dynamics.RatMap.projMultiplier`), simple fixed points (`Dynamics.RatMap.IsSimpleFixedPt`), and holomorphic fixed-point indices (`Dynamics.RatMap.holomorphicIndex`) for degree-$d$ rational maps on $\mathbb{P}^1(K)$, together with $\mathrm{GL}_2(K)$/$\mathrm{PGL}_2(K)$ conjugacy invariance, agreement with `Dynamics.fixedPtMultiplier`, the characteristic-free rational holomorphic fixed-point index theorem, and $\mathbb{Q}$-witnesses.

**Main declarations**

- `Matrix.GeneralLinearGroup.diag2`, `Matrix.GeneralLinearGroup.trans2`, `Matrix.GeneralLinearGroup.fin_two_induction`, `Polynomial.pairMobiusConj_swapGL`, `P1.exists_gl_smul_eq_infty`, `P1.exists_gl_smul_pair_zero_infty`.
- `Polynomial.fixedPtPoly`, `Polynomial.IsRationalMapPair.fixedPtPoly_ne_zero`, `Dynamics.RatMap.projMultiplier`, `Dynamics.RatMap.IsSimpleFixedPt`, `Dynamics.RatMap.holomorphicIndex`.
- `Dynamics.RatMap.projMultiplier_gl_smul`, `Dynamics.RatMap.projMultiplier_smul`, `Dynamics.RatMap.hasDerivAt_div_projMultiplier`, `Dynamics.RatMap.sum_holomorphicIndex_eq_one`, `Dynamics.RatMap.forall_projMultiplier_ne_one_iff_ncard_fixedPoints`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*


### Periodic Dynamical Ray Landing via Finite-Area Estimates

`PaperLib.Dynamics.RationalParameterTeichmuller.RayLanding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/RayLanding.lean) · 2 public theorems · 0 definitions · 694 lines

This module proves finite-area derivative decay and periodic ray landing with Stolz convergence for a bounded holomorphic injection $\psi : \mathbb{D} \to \mathbb{C}$ conjugating $w \mapsto w^d$ ($d \ge 2$) to a continuous sphere map $g : \widehat{\mathbb{C}} \to \widehat{\mathbb{C}}$ with finitely many fixed points:

1. **Finite-area derivative decay**: by `TauCeti.integrableOn_norm_deriv_sq_of_isBounded`, the mean-value identity `DiffContOnCl.circleAverage`, and polar Fubini (`TauCeti.lintegral_circleLIntegral_eq_lintegral`), any bounded holomorphic injection $\psi : \mathbb{D} \to \mathbb{C}$ satisfies $(1 - \|w\|)\,\|\psi'(w)\| \to 0$ as $\|w\| \to 1^-$.
2. **Periodic ray landing and Stolz convergence**: for any $\eta \in S^1$ with $\eta^d = \eta$, integrating the decay bound over $[t^d, t]$ shows $\mathrm{dist}(\psi(t\eta), \psi(t^d\eta)) \to 0$, so the radial cluster set is a connected subset of the finite fixed-point set of $g$, hence a singleton $\{z_*\}$, with uniform Stolz convergence $\psi(e^Z \eta) \to z_*$ on $\{Z = -s + i\alpha : 0 < s < s_0,\ |\alpha| < s / 4\}$.

**Main declarations**

- `Dynamics.tendsto_one_sub_norm_mul_deriv_of_injOn_isBounded`
- `Dynamics.exists_periodic_ray_landing_and_stolz`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Milnor 2000](https://doi.org/10.1017/cbo9780511569159.006), *Local connectivity of Julia sets: expository lectures*


### The Residue Fixed-Point Index and Real Non-Attractive Multipliers

`PaperLib.Dynamics.RationalParameterTeichmuller.ResidueIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/ResidueIndex.lean) · 45 public theorems · 2 definitions · 1,252 lines

Flags: 1 formalization caveat

Projective residue fixed-point index `Dynamics.RatMap.residueFixedPtIndex` on $\mathbb{P}^1(\mathbb{C})$ for degree-$d$ rational maps $f \in \mathrm{Rat}_d(\mathbb{C})$ (defined at both simple and multiple/parabolic fixed points via Cauchy residues in the standard affine and reciprocal holomorphic charts), small-circle contour integral representations, agreement with $(1 - \lambda(f, z))^{-1}$ at simple fixed points, $\mathrm{GL}_2(\mathbb{C})$ and $\mathrm{PGL}_2(\mathbb{C})$ Möbius conjugacy invariance, Milnor's unrestricted rational holomorphic fixed-point formula $\sum_{z \in \mathrm{Fix}(f)} \iota_{\mathrm{res}}(f, z) = 1$, the Coelho–Kalantari and Kumar–Nayak real non-attractive fixed-point theorems, dual real/imaginary multiplier balance laws, and the sharpness counterexample $z \mapsto z^{-(n - 1)}$ ($n \ge 3$).

**Main declarations**

- `Dynamics.RatMap.residueFixedPtIndex`, `Dynamics.RatMap.residueFixedPtIndex_mkPair_infty_eq_reciprocalChartMap`, `Dynamics.RatMap.residueFixedPtIndex_swapGL_infty`.
- `Dynamics.RatMap.isIsolatedHolomorphicFixedPt_eval_div_of_mem_fixedPoints`, `Dynamics.RatMap.eventually_residueFixedPtIndex_mkPair_finite_eq_circleIntegral`, `Dynamics.RatMap.residueFixedPtIndex_mkPair_finite_eq_circleIntegral`, `Dynamics.RatMap.IsSimpleFixedPt.residueFixedPtIndex_eq`, `Dynamics.RatMap.IsSuperattractingFixedPt.residueFixedPtIndex_eq_one`, `Polynomial.residueFixedPtIndex_toRatMap_finite`, `Polynomial.residueFixedPtIndex_toRatMap_infty`.
- `Dynamics.RatMap.residueFixedPtIndex_gl_smul`, `Dynamics.RatMap.residueFixedPtIndex_smul`, `Dynamics.IsMobiusConjugate.exists_pgl_residueFixedPtIndex_eq`.
- `Dynamics.RatMap.IsNotIdentity.sum_residueFixedPtIndex_eq_one`, `Dynamics.RatMap.sum_residueFixedPtIndex_eq_one_of_two_le`.
- `Complex.re_inv_one_sub_eq_one_sub_re_div_norm_sq`, `Complex.im_inv_one_sub_eq_im_div_norm_sq`, `Dynamics.RatMap.exists_ne_superattracting_one_le_re_projMultiplier`, `Dynamics.RatMap.exists_fixedPoint_one_le_re_projMultiplier`, `Polynomial.exists_isFixedPt_one_le_re_derivative`, `Dynamics.RatMap.exists_ne_superattracting_re_projMultiplier_le_one`, `Polynomial.exists_isFixedPt_re_derivative_le_one`, `Dynamics.RatMap.exists_re_projMultiplier_lt_one_of_forall_ne_one`, `Polynomial.exists_re_derivative_lt_one_of_one_lt_re`, `Dynamics.RatMap.exists_nonneg_im_projMultiplier`, `Dynamics.RatMap.exists_im_projMultiplier_le_zero`, `Polynomial.exists_isFixedPt_nonneg_im_derivative`, `Dynamics.RatMap.invPowRatMap`, `Dynamics.RatMap.re_projMultiplier_invPowRatMap_lt_one`, `Dynamics.RatMap.not_exists_isSuperattractingFixedPt_invPowRatMap`, `Dynamics.RatMap.invPowRatMap_three_witness`.

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Blanchard 1984](https://doi.org/10.1090/s0273-0979-1984-15240-6), *Complex analytic dynamics on the Riemann sphere*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*


### Smooth Beltrami Homeomorphisms and Uniform Inverse Morrey Bounds

`PaperLib.Dynamics.RationalParameterTeichmuller.SmoothBeltrami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/SmoothBeltrami.lean) · 11 public theorems · 1 definitions · 1,490 lines

For a smooth (`C^∞`), compactly supported Beltrami map `μ : ℂ → ℂ` with `‖μ z‖ ≤ k < 1` and `k * ‖B_p‖ < 1` (`2 < p < ∞`), this file proves that `f := compactBeltramiMap ... μ` is a global `C¹` orientation-preserving diffeomorphism of `ℂ`, that its inverse `g = f⁻¹` solves an inverse Beltrami equation with coefficient `ν_g` supported in a disk `closedBall 0 R'` whose radius depends ONLY on `p, k, R`, and therefore that `g - id` satisfies a uniform `(1 - 2/p)`-Hölder Morrey estimate independent of `μ`.

**Public declarations** (extracted from source; the module docstring lists none)

`wirtingerCLM_smul`, `wirtingerCLM_one_zero`, `wirtingerCLM_comp`, `wirtingerCLM_beltrami_comp`, `wirtingerCLM_inv_beltrami`, `exists_local_isothermal_chart`, `exists_local_holomorphic_factorization`, `smooth_compactBeltramiMap_contDiff_and_beltrami`, `smooth_compactBeltramiMap_bijective_and_det_pos`, `eLpNorm_le_of_support_subset_closedBall`, `exists_uniform_smooth_compactBeltrami_homeo`

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*; [Morrey 1938](https://doi.org/10.1090/s0002-9947-1938-1501936-8), *On the solutions of quasi-linear elliptic partial differential equations*


### Milnor's Snail Lemma via an Area–Length Rectangle Estimate

`PaperLib.Dynamics.RationalParameterTeichmuller.SnailLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/SnailLemma.lean) · 1 public theorems · 0 definitions · 1,021 lines

This module proves Milnor's Snail Lemma (`Dynamics.milnor_snail_lemma`) for a bounded holomorphic injection $\psi : \mathbb{D} \to \mathbb{C}$ conjugating $w \mapsto w^d$ ($d \ge 2$) to a continuous sphere map $g : \widehat{\mathbb{C}} \to \widehat{\mathbb{C}}$ with finitely many fixed points that is locally represented near the landing point $z_*$ of a periodic ray by an analytic germ $g_{\mathbb{C}}$:

- The attracting case $\|g_{\mathbb{C}}'(z_*)\| < 1$ is excluded because $z_* \notin \psi(\mathbb{D})$ (in particular $\psi(0) \ne z_*$), while attracting contraction would keep $\psi(t^{d^k} \eta)$ close to $z_*$.
- The indifferent case $\|g_{\mathbb{C}}'(z_*)\| = 1$, $g_{\mathbb{C}}'(z_*) \ne 1$ is excluded by an elementary area–length rectangle contradiction on the logarithmic lift $W(u) = \log(\psi(e^{-e^u}\eta) - z_*)$: $W(u - \log d) - W(u) \to i\theta$ ($\theta \ne 0$) forces linear area growth in $N$ while the $2\pi i \mathbb{Z}$-disjointness of the image bounds the area by $O(1) + o(N)$.

**Main declarations**

- `Dynamics.milnor_snail_lemma`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Milnor 2000](https://doi.org/10.1017/cbo9780511569159.006), *Local connectivity of Julia sets: expository lectures*


### Small-Distortion Measurable Riemann Mapping Theorem in $L^4$

`PaperLib.Dynamics.RationalParameterTeichmuller.TinyBeltrami` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/TinyBeltrami.lean) · 29 public theorems · 9 definitions · 1,205 lines

Under standard Lean axioms, linear $L^4$ Beltrami solver, universal $1/2$-Hölder estimate for the Cauchy transform, holomorphic parameter dependence, and $C^1$ uniqueness for compactly supported Beltrami coefficients $\mu \in L^\infty(\mathbb{C})$ with $\|\mu\|_\infty \le \varepsilon_0$, where $\varepsilon_0 = (4(\|T_4\| + 1))^{-1}$ depends only on the operator norm of the planar Beurling transform $T_4$ on $L^4(\mathbb{C})$.

**Main declarations**

- `Dynamics.beurlingT4`, `Dynamics.beltramiEps`: the $L^4$ Beurling operator and universal distortion threshold $\varepsilon_0 > 0$.
- `Dynamics.beltramiSource`, `Dynamics.beltramiMap`: unique compactly supported $L^4$ solution $h = (I - M_\mu T_4)^{-1}\mu$ and normalized Beltrami map $\psi_\mu(w) = w + (P h)(w)$.
- `Dynamics.exists_holder_cauchyTransform_memLp4`: universal $1/2$-Hölder bound for the planar Cauchy transform on compactly supported $L^4$ sources.
- `Dynamics.eq_cauchyTransform_of_contDiff_tendsto_zero`, `Dynamics.beltramiMap_eq_of_contDiff`: Cauchy representation and uniqueness of normalized $C^1$ Beltrami solutions.
- `Dynamics.differentiableOn_beltramiMap_param`: holomorphic dependence of $\psi_{\mu_\lambda}(w)$ on a complex parameter $\lambda$ when $\lambda \mapsto \mu_\lambda$ is holomorphic in $L^\infty$.

**Sources**: [Astala, Iwaniec & Martin 2008](https://doi.org/10.1515/9781400830114), *Elliptic Partial Differential Equations and Quasiconformal Mappings in the Plane*; [Ahlfors 2006](https://doi.org/10.1090/ulect/038), *Lectures on Quasiconformal Mappings*; [Ahlfors & Bers 1960](https://doi.org/10.2307/1970141), *Riemann's Mapping Theorem for Variable Metrics*


### Koebe Growth and Omitted-Value Bounds for Univalent Functions

`PaperLib.Dynamics.RationalParameterTeichmuller.UnivalentGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalParameterTeichmuller/UnivalentGrowth.lean) · 6 public theorems · 0 definitions · 1,041 lines

This file establishes self-contained quantitative distortion, omitted-value, and local boundedness bounds for injective holomorphic functions on the open unit disc `Metric.ball (0 : ℂ) 1`:

1. **Weak Area Bound** (`norm_deriv_zero_le_three_of_inv_add_injOn`): for `G z = z⁻¹ + h z` injective on the punctured unit disc with `h` holomorphic on the unit disc and `h 0 = 0`, `‖deriv h 0‖ ≤ 3`.
2. **Weak Bieberbach Bound** (`norm_deriv_deriv_zero_le_twelve_of_injOn`): for normalized univalent `f` on the unit disc (`f 0 = 0`, `deriv f 0 = 1`), `‖deriv (deriv f) 0‖ ≤ 12`.
3. **Koebe `1/12` Omitted-Value Bound** (`norm_deriv_zero_le_twelve_mul_dist_omitted`): if `f` is univalent on the unit disc and omits `w`, then `‖deriv f 0‖ ≤ 12 * ‖w - f 0‖`.
4. **Koebe Growth Bound** (`norm_deriv_le_koebe_growth`, `norm_sub_le_koebe_growth`): for any univalent `f` on the unit disc and `z ∈ ball 0 1`, `‖deriv f z‖ ≤ ‖deriv f 0‖ / (1 - ‖z‖) ^ 14` and `‖f z - f 0‖ ≤ ‖deriv f 0‖ * ‖z‖ / (1 - ‖z‖) ^ 14`.
5. **Univalent Local Boundedness** (`isLocallyBoundedOn_ball_of_injOn_omits`): a family of univalent maps on the unit disc with bounded values at `0` and omitting a bounded sequence of values is locally bounded on `ball 0 1`, ready for `TauCeti.montel`.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_deriv_zero_le_three_of_inv_add_injOn`, `norm_deriv_deriv_zero_le_twelve_of_injOn`, `norm_deriv_zero_le_twelve_mul_dist_omitted`, `norm_deriv_le_koebe_growth`, `norm_sub_le_koebe_growth`, `isLocallyBoundedOn_ball_of_injOn_omits`

**Sources**: [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*


