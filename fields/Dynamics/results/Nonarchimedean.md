# Nonarchimedean

Area `PaperLib.Dynamics.Nonarchimedean` of DeepMind's PaperLib: 7 modules, 268 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FormalLinearization` | 44 | Poincaré–Dulac–Siegel Formal Power Series Linearization |
| `HermanYoccoz` | 3 | Ultrametric Herman–Yoccoz–Siegel Linearization Theorem |
| `LinearOrbit` | 71 | Multiplicative Independence, Zariski-Dense Orbits, and Parametric Linearization |
| `ParametricLinearization` | 8 | Parametric Formal and Ultrametric Analytic Linearization along a Fixed Subvariety |
| `PoonenUniformization` | 46 | Tate-Algebra Mahler Uniformization and Strassmann Dynamics |
| `Resonance` | 50 | Multi-Index Eigenvalue Resonances and Homological Denominators |
| `SmallDivisor` | 46 | Siegel–Diophantine Small-Divisor Bounds and Ultrametric Convergence |

### Poincaré–Dulac–Siegel Formal Power Series Linearization

`PaperLib.Dynamics.Nonarchimedean.FormalLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/FormalLinearization.lean) · 44 public theorems · 7 definitions · 764 lines

For a finite coordinate index type `ι` and an eigenvalue tuple `eig : ι → R` over a commutative ring `R`, a multivariate formal power series endomorphism `f : ι → MvPowerSeries ι R` tangent to the diagonal linear map `Xⱼ ↦ eig j • Xⱼ` can be conjugated to its linear part via a normalized formal power series map `h : ι → MvPowerSeries ι R` solving `h_j(eig • X) = f_j(h(X))` whenever all homological resonance denominators `∏ i, eig i ^ m i - eig j` of total degree `≥ 2` are units in `R`.

**Main declarations**

- `Dynamics.IsTangentToDiagonal`, `Dynamics.IsTangentToIdentity`, `Dynamics.nonlinearPart`: multivariate formal power series maps fixing the origin with diagonal or identity linear part, together with their order-`≥ 2` nonlinear remainders.
- `Dynamics.coeff_subst_eq_of_coeff_eq_of_lt`, `Dynamics.coeff_subst_eq_zero_of_lt_two`: degree causality of multivariate formal power series substitution into series of order `≥ 2`.
- `Dynamics.quadraticSeries`: canonical diagonal-plus-quadratic map `Xⱼ ↦ eig j • Xⱼ + Xⱼ ^ 2`.
- `Dynamics.IsFormalLinearizer`: mixin `Prop` class for normalized formal linearizers solving `MvPowerSeries.rescale eig (h j) = MvPowerSeries.subst h (f j)` with identity linear part.
- `Dynamics.formalLinearizerTrunc`, `Dynamics.formalLinearizer`, `Dynamics.isFormalLinearizer_formalLinearizer`, `Dynamics.eq_formalLinearizer_of_isFormalLinearizer`, `Dynamics.existsUnique_isFormalLinearizer`: recursive approximants, canonical limit series, and existence and uniqueness of normalized formal linearizers under `Dynamics.HasUnitResonanceDenoms`.
- `Dynamics.IsNonResonant.isFormalLinearizer_formalLinearizer`, `Dynamics.IsNonResonant.eq_formalLinearizer_of_isFormalLinearizer`, `Dynamics.IsNonResonant.coeff_formalLinearizer_of_two_le`, `Dynamics.IsNonResonant.coeff_single_two_formalLinearizer_quadraticSeries`: field specializations and explicit degree-`2` quadratic formal linearizer coefficient formula.
- `Dynamics.coeff_single_two_formalLinearizer_quadraticSeries_two_rat`, `Dynamics.formalLinearizer_quadraticSeries_two_rat_ne_X`, `Dynamics.not_isTangentToDiagonal_const_one`, `Dynamics.not_isTangentToIdentity_zero`, `Dynamics.not_isFormalLinearizer_X_quadraticSeries_two_rat`: concrete witnesses over `ℚ` and `ℤ`.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*; [Herman & Yoccoz 1983](https://doi.org/10.1007/bfb0061427), *Generalizations of some theorems of small divisors to non-Archimedean fields*


### Ultrametric Herman–Yoccoz–Siegel Linearization Theorem

`PaperLib.Dynamics.Nonarchimedean.HermanYoccoz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/HermanYoccoz.lean) · 3 public theorems · 14 definitions · 1,488 lines

This module proves the **unconditional ultrametric Herman–Yoccoz–Siegel linearization theorem** in arbitrary finite dimension over any complete ultrametric normed field $K$: if an eigenvalue tuple $\lambda : \iota \to K$ satisfies a Siegel–Diophantine bound $\|\lambda^m - \lambda_j\| > C |m|^{-\alpha}$ (`Dynamics.SatisfiesSiegelBoundWith eig C α`), then for **every** formal power series map $f : \iota \to K[[X_i]]$ tangent to $\mathrm{diag}(\lambda)$ whose nonlinear coefficients satisfy a Cauchy bound $\|\mathrm{coeff}_e(f_j - \lambda_j X_j)\| \le M B^{\deg(e)}$ ($\deg(e) \ge 2$), the canonical normalized formal linearizer `Dynamics.formalLinearizer eig f` has strictly positive radius of convergence — with **no** auxiliary growth assumption on `formalLinearizer`, and **no** restriction on $\|\lambda_i\|$ (holding on unit spheres, contracting spheres, expanding spheres, and mixed-norm tuples alike).

**Main declarations**

- `Dynamics.SatisfiesSiegelBoundWith.exists_coeff_bound_formalLinearizer_of_ultrametric`: explicit geometric growth bound $\|\mathrm{coeff}_d(\mathrm{formalLinearizer}\,\lambda\,f\,j)\| \le R^{\deg(d)}$ for an explicit constant $R > 0$ depending only on $\lambda, C, \alpha, M, B$.
- `Dynamics.SatisfiesSiegelBoundWith.exists_radius_summable_eval_formalLinearizer_of_ultrametric`: unconditional open-polydisc summability of `formalLinearizer eig f` on $\|x_i\| < r$ ($r > 0$) over any complete ultrametric normed field $K$.
- `Dynamics.SatisfiesSiegelCondition.exists_radius_summable_eval_formalLinearizer_of_ultrametric`: intrinsic Siegel-condition wrapper (`SatisfiesSiegelCondition eig`).

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Herman & Yoccoz 1983](https://doi.org/10.1007/bfb0061427), *Generalizations of some theorems of small divisors to non-Archimedean fields*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*


### Multiplicative Independence, Zariski-Dense Orbits, and Parametric Linearization

`PaperLib.Dynamics.Nonarchimedean.LinearOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/LinearOrbit.lean) · 71 public theorems · 12 definitions · 942 lines

Once a nonlinear local map is conjugated to its diagonal linear part `yᵢ ↦ eig i * yᵢ`, polynomial relations along forward orbits reduce to linear iterates `linearIterate eig y k = fun i ↦ eig i ^ k * y i`. Over an integral domain `R`, evaluating a multivariate polynomial `P : MvPolynomial ι R` along forward linear iterates produces a finite linear combination of geometric progressions `k ↦ (multiIndexMonomial eig m) ^ k`. When `eig : ι → Rˣ` is multiplicatively independent, these monomial bases are pairwise distinct, and Vandermonde elimination forces Zariski density of every forward orbit starting outside the coordinate hyperplanes. Along a positive-dimensional fixed subvariety of dimension `r`, tangential unit eigenvalues `eig i = 1` (`i < r`) create automatic tangential resonances while collapsing all eigenvalue monomials to their normal factor `transverseMonomial r eig m`, as illustrated on Voisin's cubic-fourfold tuple `(1, 1, -2, -2)`.

**Main declarations**

- `Dynamics.zpowProd`, `Dynamics.zpowProdMonoidHom`, `Dynamics.IsMultiplicativelyIndependent`: integer-exponent Laurent monomials `∏ i, eig i ^ a i`, the bundled Laurent evaluation homomorphism `Multiplicative (ι → ℤ) →* G`, and group-theoretic multiplicative independence, together with injectivity, kernel, coordinate-power, monomial-injectivity, and non-resonance consequences.
- `Dynamics.prime_pow_prod_unique`, `Dynamics.isMultiplicativelyIndependent_primes_rat`, `Dynamics.isMultiplicativelyIndependent_two_three_rat`, `Dynamics.isMultiplicativelyIndependent_two_rat`, `Dynamics.isMultiplicativelyIndependent_neg_two`, `Dynamics.not_isMultiplicativelyIndependent_const_one`: prime-factorization and characteristic-zero witnesses for multiplicative independence and its negation.
- `Dynamics.linearIterate`, `Dynamics.IsOutsideCoordHyperplanes`, `Dynamics.IsZariskiDenseSet`, `Dynamics.isZariskiDenseSet_iff_vanishingIdeal_eq_bot`, `Dynamics.IsZariskiDenseSet.zariskiClosure_eq_univ`, `Dynamics.isZariskiDenseSet_iff_zariskiClosure_eq_univ`: diagonal linear iterates, the outside-coordinate-hyperplanes predicate, polynomial Zariski density over commutative semirings, and bridges to `MvPolynomial.vanishingIdeal` and `MvPolynomial.zariskiClosure`.
- `Dynamics.eq_zero_of_sum_mul_pow_eq_zero`, `Dynamics.IsMultiplicativelyIndependent.eq_zero_of_eval_linearIterate_eq_zero`, `Dynamics.IsMultiplicativelyIndependent.isZariskiDenseSet_range_linearIterate`, `Dynamics.IsMultiplicativelyIndependent.zariskiClosure_range_linearIterate_eq_univ`: Vandermonde elimination of geometric progressions and Zariski density of forward linear orbits outside coordinate hyperplanes.
- `Dynamics.IsFixedSubvarietyEigenvalues`, `Dynamics.transverseDegree`, `Dynamics.transverseMonomial`, `Dynamics.IsTransverselyNonResonant`, `Dynamics.transverseLinearizerStep_spec`, `Dynamics.transverseLinearizerStep_unique`: eigenvalue tuples adapted to an `r`-dimensional fixed subvariety, tangential resonances, transverse non-resonance, and single-step transverse homological equations.
- `Dynamics.voisinEigenvalues`, `Dynamics.isTransverselyNonResonant_voisinEigenvalues`, `Dynamics.voisinAffineLine`, `Dynamics.eval_voisinAffineLine_eq_zero_of_eval_linearIterate_eq_zero`: Voisin's cubic-fourfold eigenvalue tuple `(1, 1, -2, -2)`, its affine orbit line, and Zariski closure along the normal line over characteristic-zero fields.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell–Lang problem for étale maps*


### Parametric Formal and Ultrametric Analytic Linearization along a Fixed Subvariety

`PaperLib.Dynamics.Nonarchimedean.ParametricLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/ParametricLinearization.lean) · 8 public theorems · 2 definitions · 699 lines

This module develops formal and ultrametric analytic linearization of power series maps along a positive-dimensional smooth fixed subvariety $F = \{X_r = \dots = X_{n-1} = 0\}$ where the tangential eigenvalues satisfy $\lambda_i = 1$ ($i < r$) and the normal eigenvalues are transversely non-resonant (`Dynamics.IsTransverselyNonResonant`).

**Main declarations**

- `Dynamics.isTransverselyNonResonant_of_normal`: reduces full transverse non-resonance (all $j < n$) to normal-index transverse non-resonance ($r \le j$).
- `Dynamics.parametricFormalLinearizerTrunc`, `Dynamics.parametricFormalLinearizer`: canonical normalized parametric formal linearizer along an $r$-dimensional fixed subvariety.
- `Dynamics.coeff_parametricFormalLinearizer_of_transverseDegree_lt_two`, `Dynamics.coeff_parametricFormalLinearizer_of_two_le_transverseDegree`: definitional recursion equations for the parametric formal linearizer.
- `Dynamics.existsUnique_parametricFormalLinearizer`, `Dynamics.existsUnique_parametricFormalLinearizer_of_normal`: existence and uniqueness of the normalized parametric formal linearizer over any field $K$.
- `Dynamics.norm_coeff_parametricFormalLinearizer_le_of_ultrametric`: unconditional ultrametric geometric coefficient bound $\|\mathrm{coeff}_d(h_j)\| \le R^{\deg(d) - 1}$ whenever the transverse resonance denominators admit a uniform lower bound $c > 0$.
- `Dynamics.summable_eval_parametricFormalLinearizer_of_ultrametric`: unconditional open-polydisc analytic convergence of the parametric formal linearizer over any complete ultrametric field $K$.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell–Lang problem for étale maps*; [Herman & Yoccoz 1983](https://doi.org/10.1007/bfb0061427), *Generalizations of some theorems of small divisors to non-Archimedean fields*


### Tate-Algebra Mahler Uniformization and Strassmann Dynamics

`PaperLib.Dynamics.Nonarchimedean.PoonenUniformization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/PoonenUniformization.lean) · 46 public theorems · 15 definitions · 998 lines

Over a complete ultrametric normed field $K$, an analytic self-map $F = (F_0, \dots, F_{n-1})$ of $O_K^n$ is given by unit-radius Tate series with $\|F_i\| \le 1$. Its forward-difference operator $\Delta_F(H) = H \circ F - H$ contracts by $\delta$ whenever $\|F_i - X_i\| \le \delta$. When $\mathrm{char}(K) = 0$ and $\|m\| = p^{-v_p(m)}$ on positive integers, Legendre's bound $p^{-m/(p-1)} \le \|m!\|$ yields Poonen's $(n+1)$-variable Mahler uniformization ($c > 1/(p-1)$), Bell's corollary over $\mathbb{Q}_p$ ($p \ge 3$), congruence boosting $c \mapsto \min(p c, c + 1)$, and Strassmann dynamical rigidity on uniformized polydiscs.

**Main declarations**

- `Dynamics.UnitTate`, `Dynamics.tateX`, `Dynamics.tateSubst`, `Dynamics.tateCompIter`, `Dynamics.tateEvalAt`, `Dynamics.tateEvalMap`, `Dynamics.tateForwardDiff`
- `Dynamics.norm_tateForwardDiff_le`, `Dynamics.norm_iterate_tateForwardDiff_le`, `Dynamics.tateCompIter_eq_sum_choose_tateForwardDiff`
- `Dynamics.padic_natCast_norm_eq`, `Dynamics.rpow_neg_div_le_norm_factorial_of_natCast_norm`
- `Dynamics.poonenIterSeries`, `Dynamics.poonenMahlerSeries`, `Dynamics.poonenOrbitSeries`, `Dynamics.eval_poonenMahlerSeries_eq_evalAt_poonenOrbitSeries`, `Dynamics.poonen_tate_mahler_uniformization`, `Dynamics.bell_padic_orbit_uniformization`
- `Dynamics.norm_tateCompIter_prime_sub_X_le`, `Dynamics.exists_pow_iterate_congruence_gt_inv_sub_one`, `Dynamics.exists_pow_poonen_tate_mahler_uniformization`
- `Dynamics.finite_or_univ_eval_tateEvalMap_eq_zero`, `Dynamics.iterate_eq_self_of_finite_orbit_tateUniformized`, `Dynamics.eval_iterate_eq_zero_of_periodic_subvariety_tateUniformized`
- `Dynamics.padicThreeNonlinearTateMap`, `Dynamics.padicThreeNonlinearTateMap_eval_zero`, `Dynamics.padicThreeNonlinearTateMap_eval_one`, `Dynamics.padicThreeNonlinearTateMap_eval_two`, `Dynamics.sharpness_prime_two_exponent_one`

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Baker & Rumely 2010](https://doi.org/10.1090/surv/159), *Potential Theory and Dynamics on the Berkovich Projective Line*; [Poonen 2014](https://doi.org/10.1112/blms/bdu010), *p-adic interpolation of iterates*; [Bell 2006](https://doi.org/10.1112/s002461070602268x), *A Generalised Skolem–Mahler–Lech Theorem for Affine Varieties*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell–Lang problem for étale maps*


### Multi-Index Eigenvalue Resonances and Homological Denominators

`PaperLib.Dynamics.Nonarchimedean.Resonance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/Resonance.lean) · 50 public theorems · 8 definitions · 533 lines

For a finite index type `ι` and an eigenvalue tuple `eig : ι → R`, formal conjugacy of a nonlinear local map to its diagonal linear part `xᵢ ↦ eig i * xᵢ` reduces degree-by-degree to solving scalar homological equations `(∏ i, eig i ^ m i - eig j) * c = b` for multi-indices `m : ι → ℕ` of total degree `∑ i, m i ≥ 2`. This module develops multi-index total degrees, eigenvalue monomials, homological resonance denominators, resonance and non-resonance predicates, invertible-denominator typeclasses over commutative rings and fields, the single-step homological linearizer solver, and concrete positive and negative witnesses over `ℚ` and `ℤ`.

**Main declarations**

- `Dynamics.multiIndexDegree`, `Dynamics.multiIndexMonomial`: total degree `∑ i, m i` and monomial `∏ i, eig i ^ m i` of a finite multi-index `m : ι → ℕ`, together with bridges to `Finsupp.degree` and `Finsupp.prod` and invariance under index equivalences.
- `Dynamics.resonanceDenom`, `Dynamics.IsResonantMultiIndex`, `Dynamics.HasResonance`, `Dynamics.IsNonResonant`: homological resonance denominators `∏ i, eig i ^ m i - eig j` and multi-index resonance / non-resonance predicates in degrees `≥ 2`.
- `Dynamics.HasUnitResonanceDenoms`: mixin `Prop` class asserting that all resonance denominators of degree `≥ 2` are units in a commutative ring `R`, equivalent to `Dynamics.IsNonResonant` over a field (`Dynamics.hasUnitResonanceDenoms_iff_isNonResonant`).
- `Dynamics.formalLinearizerStep`, `Dynamics.formalLinearizerStep_spec`, `Dynamics.formalLinearizerStep_unique`: explicit solution and uniqueness for the single-step homological equation `multiIndexMonomial eig m * c = eig j * c + rhs`.
- `Dynamics.isNonResonant_const_prime_rat`, `Dynamics.isNonResonant_const_two_rat`, `Dynamics.instHasUnitResonanceDenomsConstTwoRat`, `Dynamics.isNonResonant_const_two_int`, `Dynamics.not_hasUnitResonanceDenoms_const_two_int`: concrete witnesses separating non-resonance from unit resonance denominators over `ℚ` and `ℤ`.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*; [Herman & Yoccoz 1983](https://doi.org/10.1007/bfb0061427), *Generalizations of some theorems of small divisors to non-Archimedean fields*


### Siegel–Diophantine Small-Divisor Bounds and Ultrametric Convergence

`PaperLib.Dynamics.Nonarchimedean.SmallDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Nonarchimedean/SmallDivisor.lean) · 46 public theorems · 2 definitions · 1,008 lines

Over a normed field `K` and a finite coordinate index type `ι`, formal existence of the normalized power series linearizer `Dynamics.formalLinearizer` does not automatically yield analytic convergence because homological resonance denominators `∏ i, eig i ^ m i - eig j` can become arbitrarily small. Siegel's polynomial small-divisor bound `C * |m| ^ (-α) < ‖Δ_{m, j}(eig)‖` controls the inverse denominators `‖Δ_{m, j}(eig)⁻¹‖ < C⁻¹ * |m| ^ α` and yields conditional single-step coefficient-transfer bounds and open-polydisc summability whenever an a priori polynomial-loss Cauchy bound is known for the composed nonlinear remainder `(f_j - λ_j X_j) ∘ h`.

**Main declarations**

- `Dynamics.SatisfiesSiegelBoundWith`, `Dynamics.SatisfiesSiegelCondition`: quantitative `(C, α)`-Siegel bound and existential Siegel–Diophantine small-divisor condition on `eig : ι → K`, together with index-equivalence invariance.
- `Dynamics.SatisfiesSiegelBoundWith.isNonResonant`, `Dynamics.SatisfiesSiegelBoundWith.hasUnitResonanceDenoms`, `Dynamics.SatisfiesSiegelBoundWith.norm_inv_resonanceDenom_lt`, `Dynamics.SatisfiesSiegelBoundWith.norm_formalLinearizerStep_le`, `Dynamics.SatisfiesSiegelBoundWith.isFormalLinearizer_formalLinearizer`: non-resonance, unit denominators, inverse small-divisor bounds, and single-step Cauchy estimates.
- `Dynamics.SatisfiesSiegelBoundWith.norm_coeff_formalLinearizer_le_of_two_le`, `Dynamics.SatisfiesSiegelBoundWith.norm_coeff_formalLinearizer_le`, `Dynamics.SatisfiesSiegelBoundWith.summable_norm_coeff_formalLinearizer_mul_pow`, `Dynamics.SatisfiesSiegelBoundWith.summable_norm_coeff_formalLinearizer_mul_prod`, `Dynamics.SatisfiesSiegelBoundWith.summable_eval_formalLinearizer`: conditional single-step coefficient-transfer bounds and radial / open-polydisc summability given an a priori bound on the composed nonlinear remainder `(f_j - λ_j X_j) ∘ h`.
- `Dynamics.satisfiesSiegelBoundWith_const_of_two_le_norm`, `Dynamics.satisfiesSiegelCondition_const_two_real`, `Dynamics.not_satisfiesSiegelBoundWith_const_one_real`, `Dynamics.not_satisfiesSiegelCondition_const_one_real`: uniform expanding positive witnesses and resonant negative witnesses.
- `Dynamics.norm_coeff_sq_le_of_ultrametric`, `Dynamics.norm_coeff_quadraticFormalLinearizer_le_pow_sub_one_of_ultrametric`, `Dynamics.norm_coeff_quadraticFormalLinearizer_le_pow_of_ultrametric`, `Dynamics.summable_norm_coeff_quadraticFormalLinearizer_mul_pow_of_ultrametric`, `Dynamics.summable_norm_coeff_quadraticFormalLinearizer_mul_prod_of_ultrametric`, `Dynamics.summable_eval_quadraticFormalLinearizer_of_ultrametric`, `Dynamics.norm_coeff_formalLinearizer_le_of_ultrametric`, `Dynamics.summable_eval_formalLinearizer_of_ultrametric`, `Dynamics.summable_eval_formalLinearizer_of_ultrametric_sphere`: combinatorial-factor-free ultrametric square bound and unconditional quadratic and general linearization convergence.
- `Dynamics.le_norm_resonanceDenom_of_ultrametric_sphere`, `Dynamics.satisfiesSiegelBoundWith_of_ultrametric_sphere`, `Dynamics.satisfiesSiegelBoundWith_padic_prime`, `Dynamics.isFormalLinearizer_quadraticSeries_padic`, `Dynamics.summable_quadraticFormalLinearizer_padic`, `Dynamics.summable_eval_quadraticFormalLinearizer_padic`: ultrametric non-unit sphere bounds and `p`-adic quadratic linearization over `ℚ_[p]`.

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis: A Systematic Approach to Rigid Analytic Geometry*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Siegel 1942](https://doi.org/10.2307/1968952), *Iteration of Analytic Functions*; [Herman & Yoccoz 1983](https://doi.org/10.1007/bfb0061427), *Generalizations of some theorems of small divisors to non-Archimedean fields*


