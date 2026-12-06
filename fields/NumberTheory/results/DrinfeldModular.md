# Drinfeld Modular

Area `PaperLib.NumberTheory.DrinfeldModular` of DeepMind's PaperLib: 11 modules, 471 public theorems, 142 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticModule` | 38 | Analytic Drinfeld Modules and Triangular Coefficient Relations |
| `AndersonTModule` | 68 | Anderson $t$-Modules and Drinfeld Modules in Skew Polynomials |
| `DrinfeldModule` | 76 | Algebraic Rank-$r$ Drinfeld $F[T]$-Modules, Torsion, and Triangular Coefficient Relations |
| `GossPolynomial` | 49 | Discrete Subspaces and Lattice Exponential Functions over $C_\infty$ |
| `GossPolynomialProp` | 24 | Eisenstein Sums, Reciprocal Power Sums, and Formal Logarithms over $C_\infty$ |
| `GossPolynomials` | 22 | Goss Polynomials and Characterizing Properties |
| `ModularForm` | 26 | Drinfeld Modular Forms, Uniformizer $t$, Variants $t_n$, and Division Functions |
| `PeriodDomain` | 68 | Drinfeld Period Spaces $\Psi^r$, $\Omega^r$, Successive Minimal Bases, and Fundamental Domains |
| `ShimuraHecke` | 45 | Combinatorial Hecke Theory on Rank-$r$ Lattices |
| `ShimuraHeckeSplit` | 10 | Split-Lattice Type 1 / Type 2 Hecke Decomposition |
| `TModuleExt` | 45 | Biderivations, $\mathrm{Ext}$ Functors, and Duality Representation for Anderson $t$-Modules |

### Analytic Drinfeld Modules and Triangular Coefficient Relations

`PaperLib.NumberTheory.DrinfeldModular.AnalyticModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/AnalyticModule.lean) · 38 public theorems · 4 definitions · 1,342 lines

Flags: 1 formalization caveat

This module constructs the analytic Drinfeld $A$-module $\phi^\Lambda$ associated to any discrete rank-$r$ $A$-lattice $\Lambda \subseteq C_\infty$ ($A = F[T]$) via the finite-quotient exponential factorization `latticeExp_comp_image`: $$\phi_a^\Lambda(X) = a \cdot e^{e^\Lambda(a^{-1}\Lambda)}(X), \qquad \phi_a^\Lambda\bigl(e^\Lambda(z)\bigr) = e^\Lambda(a z).$$

**Main results**

- `DrinfeldModular.latticeDivisionSubspace`, `DrinfeldModular.finrank_latticeDivisionSubspace`: $e^\Lambda(a^{-1}\Lambda)$ is finite-dimensional over $F$ of dimension $r \cdot \deg a$.
- `DrinfeldModular.analyticDrinfeldPoly`, `DrinfeldModular.eval_analyticDrinfeldPoly_latticeExp`, `DrinfeldModular.analyticDrinfeldPoly_add`, `DrinfeldModular.analyticDrinfeldPoly_mul`, `DrinfeldModular.analyticDrinfeldPoly_scale`: ring homomorphism and scaling covariance of $\phi_a^\Lambda$.
- `DrinfeldModular.basicCoeffLattice`, `DrinfeldModular.discriminantLattice`, `DrinfeldModular.discriminantLattice_ne_zero`, `DrinfeldModular.analyticDrinfeldPoly_eq_drinfeldPoly`: identification of $\phi_a^\Lambda$ with the algebraic Drinfeld module `drinfeldPoly`.
- `DrinfeldModular.isExpEisensteinRel_lattice`, `DrinfeldModular.isDrinfeldCoeffRel_lattice`: analytic proofs of the triangular coefficient relations between $g_i$, $\alpha_i$, and $E_k$.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Goss 1980](https://openalex.org/W2110958621), *π-adic Eisenstein series for function fields*


### Anderson $t$-Modules and Drinfeld Modules in Skew Polynomials

`PaperLib.NumberTheory.DrinfeldModular.AndersonTModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/AndersonTModule.lean) · 68 public theorems · 33 definitions · 891 lines

Over a finite field $F$ of cardinality $q = \lvert F \rvert$ and an $F$-algebra $K$ with distinguished element $\theta \in K$, the twisted polynomial ring $K\{\tau\}$ with $\tau x = x^q \tau$ is realized canonically by the Ore extension `TauCeti.OreExtension (FiniteField.frobeniusAlgHom F K) 0` (`FrobeniusSkewPoly F K`). Following [Anderson 1986], [Papanikolas–Ramachandran 2003], and [Brownawell–Papanikolas 2020], this module establishes:

1. **Skew polynomial operations and constant-term differential (`FrobeniusSkewPoly`)**: the $F$-algebra homomorphism `diffConstAlgHom` ($\partial : K\{\tau\} \to K$ extracting the $\tau^0$-coefficient), degree arithmetic over fields (`natDegree_mul_of_ne_zero`), additive-group operator evaluation `evalLinearHom` on any $K$-algebra, and functorial base change along $F$-algebra maps (`baseChangeAlgHom`).
2. **Anderson $t$-modules (`TModule`)**: $d$-dimensional $t$-modules specified by $\Phi_t \in \mathrm{Mat}_d(K\{\tau\})$ with $\partial \Phi_t - \theta I_d$ nilpotent, the induced $F[X]$-action `eval` and `pointAction`, `NoNilpotence`, morphisms (`TModule.Hom`), isomorphisms (`TModule.Equiv`), short exact sequences (`TModule.IsShortExact`), and functorial base change (`TModule.baseChange`).
3. **Drinfeld, Carlitz, trivial, and triangular $t$-modules**: Drinfeld modules (`DrinfeldModule`), the Carlitz module (`carlitzTModule`), the trivial $t$-module $\mathbb{G}_{a,K}^s$ (`trivialTModule`), and $2$-dimensional triangular $t$-modules (`triangularTModule`).

**Main declarations**

- `DrinfeldModular.FrobeniusSkewPoly`, `DrinfeldModular.diffConstAlgHom`, `DrinfeldModular.evalLinearHom`, `DrinfeldModular.baseChangeAlgHom`.
- `DrinfeldModular.TModule`, `DrinfeldModular.TModule.eval`, `DrinfeldModular.TModule.NoNilpotence`, `DrinfeldModular.TModule.deg`, `DrinfeldModular.TModule.Hom`, `DrinfeldModular.TModule.Equiv`, `DrinfeldModular.TModule.IsShortExact`, `DrinfeldModular.TModule.baseChange`.
- `DrinfeldModular.DrinfeldModule`, `DrinfeldModular.carlitzTModule`, `DrinfeldModular.trivialTModule`, `DrinfeldModular.triangularTModule`.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Thakur 2004](https://doi.org/10.1142/5535), *Function Field Arithmetic*; [Anderson 1986](https://doi.org/10.1215/s0012-7094-86-05328-7), *t-Motives*; [Anderson, Brownawell & Papanikolas 2004](https://doi.org/10.4007/annals.2004.160.237), *Determination of the algebraic relations among special Γ-values in positive characteristic*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*


### Algebraic Rank-$r$ Drinfeld $F[T]$-Modules, Torsion, and Triangular Coefficient Relations

`PaperLib.NumberTheory.DrinfeldModular.DrinfeldModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/DrinfeldModule.lean) · 76 public theorems · 13 definitions · 1,335 lines

Flags: 1 formalization caveat

Over a finite field $F$ of cardinality $q = |F| \ge 2$ and $A = F[T]$, an algebraic rank-$r$ Drinfeld $A$-module over a commutative $A$-algebra $R$ is given by coefficients $g : \mathrm{Fin}\, r \to R$ ($g_1, \dots, g_r$ with discriminant $\Delta = g_r \ne 0$). Building on `PaperLib.FieldTheory.Finite.LinearizedPolynomial` (`IsQLinearized`, `qLinearizedMap`, `subspacePolynomial`) and `TauCeti.FieldTheory.Finite.Frobenius`, this module develops:

1. Rank-$r$ Drinfeld generator polynomials `drinfeldGenPoly`, operator endomorphisms `drinfeldGenEnd`, `drinfeldHom`, and operator polynomials `drinfeldPoly F g a`, with $q$-linearized structure, symbolic composition $\phi_a \circ \phi_b = \phi_{ab}$, derivative $\phi_a' = a$, degree $\deg(\phi_a) = q^{r \deg a}$, and top coefficient formula $\mathrm{lc}(\phi_a) = \Delta^{(q^{r d} - 1)/(q^r - 1)}$ for monic $a$ of degree $d$.
2. Torsion `drinfeldTorsion` and reciprocal torsion polynomial `recipTorsionPoly` ($S_a$): separability, torsion rank and cardinality over algebraically closed fields, factorization via `Submodule.subspacePolynomial`, evaluation identity $S_a(z) = \Delta_a^{-1} z^{q^{rd}} \phi_a(z^{-1})$, product expansion $S_a(X) = \prod_{0 \ne u \in \ker \phi_a} (1 - u X)$, and support sparsity ($q - 1 \mid k$ and $q \mid k \lor q \mid (k + 1)$).
3. Triangular algebraic relations between $(g_k)$, $(\alpha_k)$, and $(E_{q^k - 1})$ (with $\alpha_0 = 1$, $E_0 = -1$), equality of generated subalgebras when $T^{q^k} - T$ is a unit, and universal weighted-homogeneous polynomiality of every Drinfeld coefficient ${}_a \ell_j$ in $g_1, \dots, g_r$ of weight $q^j - 1$.
4. Concrete non-vacuity witnesses over $\mathbb{F}_2$ in rank $r = 2$.

**Main declarations**

- `DrinfeldModular.drinfeldGenPoly`, `DrinfeldModular.drinfeldGenEnd`, `DrinfeldModular.drinfeldHom`, `DrinfeldModular.drinfeldPoly`, `DrinfeldModular.isQLinearized_drinfeldPoly`, `DrinfeldModular.drinfeldPoly_comp`, `DrinfeldModular.coeff_drinfeldPoly_one`, `DrinfeldModular.derivative_drinfeldPoly`, `DrinfeldModular.natDegree_drinfeldPoly`, `DrinfeldModular.leadingCoeff_drinfeldPoly_of_monic`.
- `DrinfeldModular.separable_drinfeldPoly`, `DrinfeldModular.drinfeldTorsion`, `DrinfeldModular.finrank_drinfeldTorsion`, `DrinfeldModular.natCard_drinfeldTorsion`, `DrinfeldModular.drinfeldPoly_eq_leadingCoeff_mul_subspacePolynomial`.
- `DrinfeldModular.recipTorsionPoly`, `DrinfeldModular.coeff_zero_recipTorsionPoly`, `DrinfeldModular.eval_recipTorsionPoly`, `DrinfeldModular.inv_eval_drinfeldPoly_inv`, `DrinfeldModular.recipTorsionPoly_eq_prod`, `DrinfeldModular.recipTorsionPoly_support_spec`, `DrinfeldModular.recipTorsionPoly_coeff_cong`.
- `DrinfeldModular.IsDrinfeldCoeffRel`, `DrinfeldModular.IsExpEisensteinRel`, `DrinfeldModular.adjoin_basicCoeff_eq_eisenstein`, `DrinfeldModular.adjoin_expCoeff_eq_eisenstein`, `DrinfeldModular.adjoin_basicCoeff_eq_expCoeff`.
- `DrinfeldModular.drinfeldCoeffWeight`, `DrinfeldModular.universalDrinfeldPoly`, `DrinfeldModular.isWeightedHomogeneous_coeff_universalDrinfeldPoly`, `DrinfeldModular.coeff_drinfeldPoly_mem_adjoin_range`.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Goss 1980](https://doi.org/10.1515/crll.1980.317.16), *Modular forms for Fr [T]*


### Discrete Subspaces and Lattice Exponential Functions over $C_\infty$

`PaperLib.NumberTheory.DrinfeldModular.GossPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/GossPolynomial.lean) · 49 public theorems · 8 definitions · 1,237 lines

Flags: 1 formalization caveat

Let $F$ be a finite field of cardinality $q = |F| \ge 2$ and let $C_\infty = \mathrm{InftyComplex}\,F$ be the complete algebraically closed ultrametric field over $F((T^{-1}))$. For any discrete $F$-subspace $\Lambda \subseteq C_\infty$ (every closed ball $\{x \in \Lambda : \|x\| \le R\}$ is finite), this module develops the analytic theory of the lattice exponential function $e^\Lambda$, its power series expansion, and isogeny factorization (see `PaperLib.NumberTheory.DrinfeldModular.GossPolynomialProp` for Eisenstein sums, formal logarithms, reciprocal power sums, and Goss polynomials):

1. **Discrete $F$-subspaces**: `IsDiscreteSubspace Λ` with finite-ball characterization, submodule monotonicity, finite-subspace discreteness, nonzero scaling invariance, and cofinite divergence of norms.
2. **Lattice exponential function $e^\Lambda$**: `latticeExp Λ z`, unconditional ultrametric convergence, zero locus $\ker(e^\Lambda) = \Lambda$, $\Lambda$-periodicity, $F$-linearity, scaling $e^{c\Lambda}(cz) = c e^\Lambda(z)$, finite-subspace specialization via `Submodule.subspacePolynomial`, formal power series `expSeries Λ` and coefficients `expCoeff Λ k` with $q^k$-support sparsity, entire evaluation $\sum_{k \ge 0} \alpha_k z^{q^k} = e^\Lambda(z)$, and isogeny factorization $e^{\Lambda_2}(z) = e^{e^{\Lambda_1}(\Lambda_2)}(e^{\Lambda_1}(z))$.

**Main declarations**

- `DrinfeldModular.IsDiscreteSubspace`, `DrinfeldModular.isDiscreteSubspace_of_finite`, `DrinfeldModular.IsDiscreteSubspace.smul`: discrete $F$-subspaces of `RatFunc.InftyComplex F`.
- `DrinfeldModular.latticeExp`, `DrinfeldModular.IsDiscreteSubspace.latticeExp_eq_zero_iff`, `DrinfeldModular.IsDiscreteSubspace.latticeExp_add`, `DrinfeldModular.IsDiscreteSubspace.latticeExp_smul`, `DrinfeldModular.IsDiscreteSubspace.latticeExp_add_mem`, `DrinfeldModular.latticeExp_scale`, `DrinfeldModular.latticeExp_eq_mul_eval_subspacePolynomial`, `DrinfeldModular.expSeries`, `DrinfeldModular.expCoeff`, `DrinfeldModular.coeff_expSeries_eq_zero_of_forall_ne`, `DrinfeldModular.IsDiscreteSubspace.expSeries_eval_eq_latticeExp`, `DrinfeldModular.IsDiscreteSubspace.expCoeff_scale`, `DrinfeldModular.latticeExp_comp_image`: lattice exponential, power series, and isogeny factorization.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Goss 1980](https://openalex.org/W2110958621), *π-adic Eisenstein series for function fields*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*


### Eisenstein Sums, Reciprocal Power Sums, and Formal Logarithms over $C_\infty$

`PaperLib.NumberTheory.DrinfeldModular.GossPolynomialProp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/GossPolynomialProp.lean) · 24 public theorems · 4 definitions · 1,016 lines

Flags: 1 formalization caveat

Building on `PaperLib.NumberTheory.DrinfeldModular.GossPolynomial` (`IsDiscreteSubspace`, `latticeExp`, `expSeries`, `expCoeff`), this module develops the analytic and formal-power-series bridge needed for Goss polynomials (completed in `PaperLib.NumberTheory.DrinfeldModular.GossPolynomials`):

1. **Eisenstein sums** `eisensteinSum Λ k` ($E_k(\Lambda) = \sum_{0 \ne \lambda \in \Lambda} \lambda^{-k}$ for $k \ge 1$, $E_0(\Lambda) = -1$): summability, scaling covariance, ball truncation convergence, and vanishing for $(q - 1) \nmid k$.
2. **Reciprocal power sums** `recipPowerSum Λ k z` ($s_k^\Lambda(z) = \sum_{\lambda \in \Lambda} (z - \lambda)^{-k}$): summability, ball truncation convergence, and the partial-fraction identity $s_1^\Lambda(z) = (e^\Lambda(z))^{-1}$.
3. **Formal logarithm series** `logCoeff Λ k` ($\beta_k = -E_{q^k - 1}$) and `logSeries Λ`: compositional inversion `expSeries Λ ∘ logSeries Λ = X` and `logSeries Λ ∘ expSeries Λ = X`, together with the triangular reciprocity identities $\sum_{i+j=k} \alpha_i \beta_j^{q^i} = \sum_{i+j=k} \beta_i \alpha_j^{q^i} = 0$.

**Main declarations**

- `DrinfeldModular.eisensteinSum`, `DrinfeldModular.IsDiscreteSubspace.summable_eisensteinSum`, `DrinfeldModular.eisensteinSum_scale`, `DrinfeldModular.IsDiscreteSubspace.eisensteinSum_eq_zero_of_not_dvd`, `DrinfeldModular.IsDiscreteSubspace.tendsto_eisensteinSum_discreteBall`.
- `DrinfeldModular.recipPowerSum`, `DrinfeldModular.IsDiscreteSubspace.summable_recipPowerSum`, `DrinfeldModular.IsDiscreteSubspace.tendsto_recipPowerSum_discreteBall`, `DrinfeldModular.IsDiscreteSubspace.recipPowerSum_one_eq_inv_latticeExp`.
- `DrinfeldModular.logCoeff`, `DrinfeldModular.logSeries`, `DrinfeldModular.IsDiscreteSubspace.sum_expCoeff_mul_logCoeff_pow`, `DrinfeldModular.IsDiscreteSubspace.sum_logCoeff_mul_expCoeff_pow`, `DrinfeldModular.IsDiscreteSubspace.expSeries_subst_logSeries`, `DrinfeldModular.IsDiscreteSubspace.logSeries_subst_expSeries`.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Thakur 2004](https://doi.org/10.1142/5535), *Function Field Arithmetic*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Goss 1980](https://openalex.org/W2110958621), *π-adic Eisenstein series for function fields*; [Goss 1980](https://doi.org/10.1515/crll.1980.317.16), *Modular forms for Fr [T]*


### Goss Polynomials and Characterizing Properties

`PaperLib.NumberTheory.DrinfeldModular.GossPolynomials` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/GossPolynomials.lean) · 22 public theorems · 3 definitions · 1,472 lines

Defines the Goss polynomials `gossPoly Λ k` ($G_{k,\Lambda}(X)$) of a discrete $F$-subspace $\Lambda \subseteq C_\infty$ and proves their characterizing algebraic and analytic properties: recursion (`gossPoly_rec`), monicity/degree (`gossPoly_monic`, `natDegree_gossPoly`), vanishing at zero (`eval_zero_gossPoly`), small-$k$ power (`gossPoly_eq_X_pow`), differential equation (`X_sq_mul_derivative_gossPoly`), Frobenius power (`gossPoly_mul_char`), logarithm formula (`gossPoly_q_pow_sub_one`), finite-dimensional divisibility (`X_pow_dvd_gossPoly_of_finite`), evaluation (`eval_gossPoly_inv_latticeExp`, `eval_gossPoly_finite_sum`), scaling (`gossPoly_scale`), and sharpness/non-vacuity witnesses (`not_X_pow_dvd_gossPoly_bot`, `witness_oneDim_zmodTwo`).

**Public declarations** (extracted from source; the module docstring lists none)

`gossPoly`, `gossPoly_zero`, `gossPoly_one`, `gossPoly_rec`, `gossPoly_rec_of_le`, `gossPoly_rec_of_le_pow`, `eval_zero_gossPoly`, `X_dvd_gossPoly`, `gossPoly_monic`, `natDegree_gossPoly`, `gossPoly_eq_X_pow`, `X_sq_mul_derivative_gossPoly`, `X_pow_dvd_gossPoly_of_finite`, `IsDiscreteSubspace.gossPoly_scale`, `IsDiscreteSubspace.eval_gossPoly_scale`, `gossPoly_mul_char`, `IsDiscreteSubspace.gossPoly_q_pow_sub_one`, `eval_gossPoly_finite_sum`, `IsDiscreteSubspace.tendsto_eval_gossPoly_discreteBall`, `IsDiscreteSubspace.eval_gossPoly_inv_latticeExp`, `not_X_pow_dvd_gossPoly_bot`, `witness_oneDim_zmodTwo`, `not_isDiscreteSubspace_top`

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Goss 1980](https://doi.org/10.1515/crll.1980.317.16), *Modular forms for Fr [T]*; [Goss 1980](https://openalex.org/W2110958621), *π-adic Eisenstein series for function fields*


### Drinfeld Modular Forms, Uniformizer $t$, Variants $t_n$, and Division Functions

`PaperLib.NumberTheory.DrinfeldModular.ModularForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/ModularForm.lean) · 26 public theorems · 15 definitions · 1,013 lines

Flags: 2 formalization caveats

Building on `PaperLib.NumberTheory.DrinfeldModular.AnalyticModule`, this module defines the canonical analytic objects on the Drinfeld period domain $\Omega^r$:

- Basic modular forms: `eisensteinForm` ($E_k$), `paraEisensteinForm` ($\alpha_i$), `basicCoeffForm` ($g_i$), `discriminantForm` ($\Delta = g_r$), `drinfeldPolyOmega` ($\phi_a$), `drinfeldLeadingCoeff` ($\Delta_n$), and `recipTorsionForm` ($S_n$).
- Uniformizer and variants: `uniformizer` ($t(\boldsymbol{\omega}) = (e^{\Lambda_{\boldsymbol{\omega}'}}(\omega_1))^{-1}$), `uniformizerVariant` ($t_n(\boldsymbol{\omega}) = (e^{\Lambda_{\boldsymbol{\omega}'}}(n \omega_1))^{-1}$), the reciprocal torsion identity `uniformizerVariant_eq_div_recipTorsionForm`, and the $t$-expansion `eisensteinForm_tExpansion` of Eisenstein series.
- Division functions: `divisionFunc` ($d_{\mathbf{u}}(\boldsymbol{\omega})$) and the product expansion `recipTorsionForm_eq_prod_divisionFunc`.
- Modular forms: `IsWeakModularForm`, `IsDrinfeldModularForm`, proving modularity of $E_k$, $\alpha_i$, $g_i$, $\Delta$, and the upper-block transformation law of $t$.

**Public declarations** (extracted from source; the module docstring lists none)

`eisensteinForm`, `eisensteinForm_def`, `paraEisensteinForm`, `paraEisensteinForm_def`, `basicCoeffForm`, `discriminantForm`, `discriminantForm_ne_zero`, `drinfeldPolyOmega`, `drinfeldLeadingCoeff`, `drinfeldLeadingCoeff_ne_zero`, `recipTorsionForm`, `uniformizer`, `uniformizer_def`, `uniformizerVariant`, `uniformizerVariant_one`, `drinfeldPolyOmega_zero`, `drinfeldPolyOmega_C`, `drinfeldPolyOmega_one`, `smul_first_notMem_tail_periodLattice`, `uniformizer_ne_zero`, `uniformizerVariant_eq_div_recipTorsionForm`, `eisensteinForm_tExpansion`, `divisionFunc`, `divisionFunc_def`, `divisionFunc_add_poly`, `NonzeroPolyRem`, `finite_nonzeroPolyRem`, `recipTorsionForm_eq_prod_divisionFunc`, `IsWeakModularForm`, `isWeakModularForm_def`, `IsDrinfeldModularForm`, `isDrinfeldModularForm_def`, `isWeakModularForm_eisensteinForm`, `isWeakModularForm_paraEisensteinForm`, `isWeakModularForm_basicCoeffForm`, `isWeakModularForm_discriminantForm`, `uniformizer_actOmega_of_upperBlock`, `witness_discriminant_and_uniformizer_ne_zero_zmod2`, `witness_not_isWeakModularForm_const_one_zmod2`

**Sources**: [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Goss 1980](https://doi.org/10.1515/crll.1980.317.16), *Modular forms for Fr [T]*; [Pink 2013](https://doi.org/10.1007/s00229-012-0544-3), *Compactification of Drinfeld modular varieties and Drinfeld modular forms of arbitrary rank*; [Kapranov 1988](https://doi.org/10.1070/im1988v030n03abeh001029), *On cuspidal divisors on the modular varieties of elliptic modules*


### Drinfeld Period Spaces $\Psi^r$, $\Omega^r$, Successive Minimal Bases, and Fundamental Domains

`PaperLib.NumberTheory.DrinfeldModular.PeriodDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/PeriodDomain.lean) · 68 public theorems · 20 definitions · 1,420 lines

Flags: 1 formalization caveat

Over a finite field $F$ ($A = F[X]$, $K_\infty = \mathrm{RatFunc.InftyField}\,F$, $C_\infty = \mathrm{RatFunc.InftyComplex}\,F$), this module develops $K_\infty$-orthogonality, the Drinfeld symmetric spaces $\Psi^r$ and $\Omega^r$ with $\mathrm{GL}_r(K_\infty)$- and $\mathrm{GL}_r(F[X])$-actions, discrete $A$-lattices, successive minimal bases (SMBs), the Bruhat–Tits norm, the fundamental domain $\mathbf{F}^r$, distinguished subdomains $\mathbf{F}_{\mathbf{k}}^r$, and boundary norm estimates on $\mathbf{F}^r$.

**Main declarations**

- `IsKInftyOrthogonal`, `DrinfeldPsi`, `DrinfeldOmega`, `tailOmega`, `autFactor`, `actPsi`, `actOmega`, `glAToKInfty`, `autFactor_mul`, `periodLattice_actOmega`.
- `periodLattice`, `IsALattice`, `isALattice_iff_exists_drinfeldPsi`, `IsSMB`, `exists_isSMB`, `IsSMB.norm_eq_of_isSMB`.
- `FundamentalDomain`, `IsFundamentalIndex`, `DistinguishedDomain`, `btNorm`, `exists_mem_fundamentalDomain`, `finite_glA_orbit_inter_fundamentalDomain`, `norm_one_sub_first_div_mem_periodLattice_tailOmega`, `witness_distinguishedDomain_zmod2`, `witness_not_isKInftyOrthogonal_zmod2`.

**Sources**: [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*; [Pink 2013](https://doi.org/10.1007/s00229-012-0544-3), *Compactification of Drinfeld modular varieties and Drinfeld modular forms of arbitrary rank*; [Kapranov 1988](https://doi.org/10.1070/im1988v030n03abeh001029), *On cuspidal divisors on the modular varieties of elliptic modules*


### Combinatorial Hecke Theory on Rank-$r$ Lattices

`PaperLib.NumberTheory.DrinfeldModular.ShimuraHecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/ShimuraHecke.lean) · 45 public theorems · 17 definitions · 1,404 lines

Pure algebraic and combinatorial theory of Grassmannian subspace counts `c_{r, i}(P)`, lattice Hecke correspondences `T_{𝔭, i}` over a PID `A`, and commutativity of divisor Hecke operators on `RankLattice A V r →₀ ℤ`. The split-lattice Type 1 / Type 2 boundary decomposition lives in `PaperLib.NumberTheory.DrinfeldModular.ShimuraHeckeSplit`.

**Main declarations**

- **Grassmannian cardinalities**: `DrinfeldModular.grassmannCard`, `DrinfeldModular.grassmannCard_mul_prod_eq`, `DrinfeldModular.grassmannCard_rec`, `DrinfeldModular.grassmannCard_symm`, `DrinfeldModular.grassmannCard_modEq_one`, `DrinfeldModular.grassmannCard_cast_eq_one`, `DrinfeldModular.card_subspace_finrank_eq`, `DrinfeldModular.card_subspace_containing_eq`.
- **Rank-$r$ lattices & Hecke superlattices**: `DrinfeldModular.IsRankLattice`, `DrinfeldModular.RankLattice`, `DrinfeldModular.invSmulLattice`, `DrinfeldModular.heckeSuperlatticeEquivSubspace`, `DrinfeldModular.heckeSuperlattices`, `DrinfeldModular.card_heckeSuperlattices`, `DrinfeldModular.heckeSuperlattices_zero`, `DrinfeldModular.heckeSuperlattices_rank`, `DrinfeldModular.card_heckeSuperlattices_mem_of_mem`, `DrinfeldModular.card_heckeSuperlattices_mem_of_notMem`.
- **Divisor Hecke operators & commutativity**: `DrinfeldModular.heckeDivisorOp`, `DrinfeldModular.heckeDivisorOp_zero`, `DrinfeldModular.commute_heckeDivisorOp`.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*; [Drinfeld 1974](https://doi.org/10.1070/sm1974v023n04abeh001731), *Elliptic modules*; [Goss 1980](https://doi.org/10.1515/crll.1980.317.16), *Modular forms for Fr [T]*


### Split-Lattice Type 1 / Type 2 Hecke Decomposition

`PaperLib.NumberTheory.DrinfeldModular.ShimuraHeckeSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/ShimuraHeckeSplit.lean) · 10 public theorems · 4 definitions · 747 lines

Combinatorial boundary decomposition of Hecke superlattices `T_{𝔭, i}(Λ)` for a split rank-`r` lattice `Λ = A • ω₁ ⊕ Λ'` (`ω₁ ∉ K • Λ'`) over a PID `A` with finite residue field `A / (π)`.

**Main declarations**

- `DrinfeldModular.ambientKSpan`, `DrinfeldModular.splitRestriction_bounds`, `DrinfeldModular.heckeSplitRestriction`.
- `DrinfeldModular.heckeSuperlattices_split_dichotomy`: every `Λ̃ ∈ T_{𝔭, i}(Λ)` restricts via `Λ̃' := Λ̃ ∩ (K • Λ')` to either Type 1 (`Λ̃' ∈ T_{𝔭, i}^{(r-1)}(Λ')`, `Λ̃ = A • ω₁ ⊔ Λ̃'`) or Type 2 (`Λ̃' ∈ T_{𝔭, i-1}^{(r-1)}(Λ')`, `Λ̃ = A • (π⁻¹ ω₁ + v) ⊔ Λ̃'`).
- `DrinfeldModular.heckeSplitType1_mem`, `DrinfeldModular.heckeSplitType2_mem`, `DrinfeldModular.heckeSplitType2Equiv`, `DrinfeldModular.heckeSplitType2EquivLift`, `DrinfeldModular.card_heckeSplitType2_fiber`: exact bijection of each Type 2 fiber with `(π⁻¹ Λ') / Λ̃'` (cardinality `P^{r - i}`).
- `DrinfeldModular.heckeDivisorOp_split_pushforward`: divisor pushforward identity `proj_* (T_{𝔭, i}^{(r)} [Λ]) = T_{𝔭, i}^{(r-1)} [Λ'] + P^{r-i} T_{𝔭, i-1}^{(r-1)} [Λ']`.

**Sources**: [Gekeler 1986](https://doi.org/10.1007/bfb0072692), *Drinfeld Modular Curves*; [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Pink 2013](https://doi.org/10.1007/s00229-012-0544-3), *Compactification of Drinfeld modular varieties and Drinfeld modular forms of arbitrary rank*; [Kapranov 1988](https://doi.org/10.1070/im1988v030n03abeh001029), *On cuspidal divisors on the modular varieties of elliptic modules*; [Gekeler 1988](https://doi.org/10.1007/bf01410204), *On the coefficients of Drinfeld modular forms*


### Biderivations, $\mathrm{Ext}$ Functors, and Duality Representation for Anderson $t$-Modules

`PaperLib.NumberTheory.DrinfeldModular.TModuleExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DrinfeldModular/TModuleExt.lean) · 45 public theorems · 21 definitions · 980 lines

Following [Papanikolas–Ramachandran 2003], [Brownawell–Papanikolas 2020], and [Kędzierski–Krasoń 2024], this module develops the homological extension theory of Anderson $t$-modules over a finite field $F$ and an $F$-algebra $K$:

1. **Biderivations (`Biderivation`)**: the $F$-vector space $\mathrm{Der}(\Phi, \Psi)$ of $F$-linear maps $\delta : F[X] \to \mathrm{Mat}_{e \times d}(K\{\tau\})$ satisfying $\delta(ab) = \Psi(a)\delta(b) + \delta(a)\Phi(b)$, together with the canonical $F$-linear isomorphism `Biderivation.evalAtXEquiv` ($\delta \mapsto \delta(X)$) onto $\mathrm{Mat}_{e \times d}(K\{\tau\})$.
2. **Inner biderivations and $\mathrm{Ext}^1_\tau$ (`innerBideriv`, `ExtOne`)**: inner biderivations $\delta^{(U)}_{\Phi,\Psi}(a) = U\Phi_a - \Psi_a U$, the $F$-subspace `derInSubmodule`, the quotient $F[X]$-module `ExtOne Φ Ψ`, and functorial field-extension pushforward `ExtOne.mapFieldHom`.
3. **Vanishing-differential extensions and duality (`ExtZeroOne`, `RepresentsDual`, `RepresentsExtOne`)**: `derZeroSubmodule`, `derZeroInSubmodule`, `ExtZeroOne Φ Ψ`, `ExtZeroOne.mapFieldHom`, coherent natural representations `RepresentsDual` and `RepresentsExtOne` of $\mathrm{Ext}^1_{0,\tau}(\Phi, C)$ and $\mathrm{Ext}^1_\tau(\Phi, C)$, and invariance under $t$-module isomorphisms (`RepresentsDual.ofEquiv`, `RepresentsExtOne.ofEquiv`).

**Main declarations**

- `DrinfeldModular.Biderivation`, `DrinfeldModular.Biderivation.ofMatrix`, `DrinfeldModular.Biderivation.evalAtXEquiv`.
- `DrinfeldModular.innerBideriv`, `DrinfeldModular.derInSubmodule`, `DrinfeldModular.ExtOne`, `DrinfeldModular.ExtOne.mapFieldHom`.
- `DrinfeldModular.derZeroSubmodule`, `DrinfeldModular.derZeroInSubmodule`, `DrinfeldModular.derInSubmodule_le_derZeroSubmodule`, `DrinfeldModular.ExtZeroOne`, `DrinfeldModular.ExtZeroOne.mapFieldHom`.
- `DrinfeldModular.RepresentsDual`, `DrinfeldModular.RepresentsExtOne`, `DrinfeldModular.RepresentsDual.ofEquiv`, `DrinfeldModular.RepresentsExtOne.ofEquiv`.

**Sources**: [Goss 1996](https://doi.org/10.1007/978-3-642-61480-4), *Basic Structures of Function Field Arithmetic*; [Thakur 2004](https://doi.org/10.1142/5535), *Function Field Arithmetic*; [Anderson 1986](https://doi.org/10.1215/s0012-7094-86-05328-7), *t-Motives*; [Anderson, Brownawell & Papanikolas 2004](https://doi.org/10.4007/annals.2004.160.237), *Determination of the algebraic relations among special Γ-values in positive characteristic*


