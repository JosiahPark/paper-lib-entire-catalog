# Newton Polygon

Area `PaperLib.NumberTheory.NewtonPolygon` of DeepMind's PaperLib: 11 modules, 351 public theorems, 34 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CyclotomicExponential` | 31 | Newton Polygons of Prime-Power Cyclotomic Shifts and $p$-adic Exponential and Logarithmic Series |
| `DumasIrreducibility` | 2 | Dumas's Irreducibility Criterion via Newton Polygons |
| `ExponentialTaylor` | 36 | Coleman's Base-$p$ Newton Polygon, Discriminants, and Schur Irreducibility |
| `FormalGroupTorsion` | 55 | Newton Polygons of Formal-Group Multiplication-by-$p$ Series and Subgroup Polynomials |
| `HoffmannProduct` | 5 | Hoffmann's Product Theorem for Newton Polygons of Formal Power Series |
| `HoffmannSlope` | 21 | Hoffmann's Slope-Width Function for Newton Polygons of Power Series |
| `Perturbation` | 53 | Ultrametric Rouché Stability, Scaling and Expansion Covariance, and Dumas's Theorem |
| `ProgressionStability` | 57 | Arithmetic-Progression Slope Stability and Agreement Radii for Newton Polygons |
| `ResidualPolynomial` | 42 | Residual Polynomials over Discrete Valuation Rings and Henselian--Ore Lifting |
| `Resultant` | 23 | Tropical Resultant Intersection Formulas and Discriminant Valuation Bounds |
| `TaylorShift` | 26 | Taylor Shifts, Hasse and Formal Derivatives, and Nonarchimedean Rolle Bounds |

### Newton Polygons of Prime-Power Cyclotomic Shifts and $p$-adic Exponential and Logarithmic Series

`PaperLib.NumberTheory.NewtonPolygon.CyclotomicExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/CyclotomicExponential.lean) · 31 public theorems · 1 definitions · 932 lines

Newton polygons, slope multisets, irreducibility, and convergence radii of $\Phi_{p^k}(X + 1)$, $(X + 1)^{p^k} - 1$, $\exp(X) = \sum X^n / n!$, prime-power exponential truncations $\sum_{n=0}^{p^m} X^n / n!$, and $\log(1 + X) = \sum_{n=1}^\infty (-1)^{n-1} X^n / n$ over $\mathbb{Q}_p$ via `Polynomial.newtonPolygon`, `Polynomial.newtonSlopes`, `PowerSeries.newtonPolygon`, `PowerSeries.newtonSlopeMultiplicity`, `PowerSeries.radius`, and `TauCeti.padicRealValuation`.

**Main declarations**

- `Nat.padicValNat_choose_prime_pow`, `Polynomial.irreducible_cyclotomic_prime_pow_comp_X_add_one_padic`, `Polynomial.newtonSlopes_cyclotomic_prime_pow_comp_X_add_one_padic`, `Polynomial.newtonSlopes_X_add_one_pow_prime_pow_sub_one`: Kummer binomial valuations, Eisenstein irreducibility of $\Phi_{p^k}(X + 1)$, and slopes of $(X + 1)^{p^k} - 1$ over $\mathbb{Q}_p$.
- `PowerSeries.newtonPolygon_exp_padic`, `PowerSeries.radius_exp_padic`, `PowerSeries.newtonSlopes_trunc_exp_prime_pow_padic`, `PowerSeries.irreducible_trunc_exp_prime_pow_padic`, `PowerSeries.irreducible_trunc_exp_prime_pow_rat`, `PowerSeries.newtonSlopes_trunc_four_exp_two_padic`: Newton polygon and radius of $\exp(X)$, Coleman--Schur irreducibility over $\mathbb{Q}_p$ and $\mathbb{Q}$, and degree-$3$ non-purity.
- `PowerSeries.newtonPolygon_log_padic_of_mem_Icc`, `PowerSeries.isFiniteFace_newtonPolygon_log_padic`, `PowerSeries.newtonSlopeMultiplicity_log_padic`, `PowerSeries.radius_log_padic`: piecewise-linear Newton polygon, finite faces, slope multiplicities, and radius of $\log(1 + X)$.

**Literature-linked results**

- *theorem, close match* — Computes the p-adic Newton polygons and radii of convergence of exp(X) and log(1 + X), together with the single-slope irreducibility of Phi_{p^k}(X + 1) and prime-power exponential truncations. (9 declarations; Dwork 1982; Schikhof 1985; Neukirch 1999)

**Sources**: [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Dwork 1982](https://doi.org/10.1007/978-1-4613-8193-8), *Lectures on p-adic Differential Equations*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Dumas's Irreducibility Criterion via Newton Polygons

`PaperLib.NumberTheory.NewtonPolygon.DumasIrreducibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/DumasIrreducibility.lean) · 2 public theorems · 1 definitions · 159 lines

This module proves Dumas's irreducibility criterion for monic integer polynomials over `ℚ` and `ℤ` using `p`-adic Newton polygons (`Polynomial.irreducible_of_forall_mem_newtonSlopes_eq_div` and `Polynomial.forall_mem_newtonSlopes_eq_iff` from `TauCeti.NumberTheory.NewtonPolygon`).

**Main results**

- `Polynomial.irreducible_map_rat_of_dumas`: Dumas's irreducibility criterion over `ℚ` for a monic polynomial `f : ℤ[X]` of positive degree.
- `Polynomial.irreducible_of_dumas`: Dumas's irreducibility criterion over `ℤ`, deduced via Gauss's lemma.

**Literature-linked results**

- *theorem, exact match* — Proves Dumas's single-segment coprime-endpoint Newton polygon irreducibility criterion over discrete valuation rings and Q. (2 declarations; Koblitz 1984; Ore 1923; Neukirch 1999)

**Sources**: [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Ore 1923](https://doi.org/10.1007/bf02403925), *Zur Theorie der algebraischen Körper*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Coleman's Base-$p$ Newton Polygon, Discriminants, and Schur Irreducibility

`PaperLib.NumberTheory.NewtonPolygon.ExponentialTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/ExponentialTaylor.lean) · 36 public theorems · 4 definitions · 1,116 lines

This module develops Coleman's (1987) base-$p$ Newton-polygon and discriminant theory for the exponential Taylor polynomials $E_n(X) = \sum_{k=0}^n X^k / k!$ and their monic integral scalings $F_n(X) = \sum_{k=0}^n (n! / k!) X^k$, together with Coleman's deduction via Dumas's factor-degree decomposition and Lucas's congruence of Schur's (1930) irreducibility theorem over $\mathbb{Q}$ and $\mathbb{Z}$:

1. **Exponential Taylor polynomials and derivative identities**: `Polynomial.expTaylor` and `Polynomial.scaledExpTaylor`, bridging `expTaylor` to `PowerSeries.trunc` of `PowerSeries.exp` and establishing $E_{n+1}'(X) = E_n(X)$, $E_n'(X) = E_n(X) - X^n / n!$, and the universal identity $F_n'(X) = F_n(X) - X^n$.
2. **Coleman's discriminant formulas**: resultant computation of $\mathrm{disc}(F_n) = (-1)^{n(n-1)/2} (n!)^n$ over any commutative ring $R$, $\mathrm{disc}(E_n) = (-1)^{n(n-1)/2} (n!)^{2 - n}$ in $\mathbb{Q}$, and $(\prod_{i < j} (\alpha_i - \alpha_j))^2 = (-1)^{n(n-1)/2} (n!)^n$ for any degree-sized root enumeration of $E_n$.
3. **Coleman's base-$p$ Newton polygon and Schur irreducibility**: for every prime $p$ and $n \in \mathbb{N}$, each base-$p$ digit $a_j = \lfloor n / p^j \rfloor \bmod p$ contributes a primitive lattice segment of rational slope $q_{p, j} = -(p^j - 1) / ((p - 1) p^j)$ with reduced denominator $p^j$ and Dumas lattice multiplicity $a_j$. Combining Dumas's theorem at a prime factor of $\binom{n}{d}$ with Lucas's congruence proves that $E_n \in \mathbb{Q}[X]$ and $F_n \in \mathbb{Z}[X]$ are irreducible for all $n \ge 1$, while $E_0 = 1$ is a unit and $E_6$ is reducible over $\mathbb{Q}_2$.

**Main declarations**

- **Polynomials & derivatives**: `Polynomial.expTaylor`, `Polynomial.expTaylor_eq_trunc_exp`, `Polynomial.derivative_expTaylor_succ`, `Polynomial.derivative_expTaylor`, `Polynomial.scaledExpTaylor`, `Polynomial.monic_scaledExpTaylor`, `Polynomial.scaledExpTaylor_eq_C_mul_expTaylor`, `Polynomial.derivative_scaledExpTaylor`.
- **Discriminants**: `Polynomial.discr_scaledExpTaylor`, `Polynomial.natAbs_discr_scaledExpTaylor_int`, `Polynomial.discr_expTaylor_rat`, `Polynomial.discrSqrt_sq_expTaylor_rat`.
- **Base-$p$ Newton polygon & Schur irreducibility**: `PowerSeries.expTaylorRatSlope`, `PowerSeries.den_expTaylorRatSlope`, `PowerSeries.strictAnti_expTaylorRatSlope`, `PowerSeries.newtonSlopes_trunc_exp_padic`, `PowerSeries.newtonLatticeMultiplicity_trunc_exp_padic`, `PowerSeries.ratNewtonSlopes_trunc_exp_padic_subset`, `PowerSeries.irreducible_trunc_exp_rat`, `Polynomial.irreducible_expTaylor_rat`, `Polynomial.irreducible_scaledExpTaylor_rat`, `Polynomial.irreducible_scaledExpTaylor_int`, `Polynomial.not_irreducible_expTaylor_zero`, `PowerSeries.not_irreducible_trunc_seven_exp_two_padic`.

**Literature-linked results**

- *theorem, exact match* — Proves Schur's theorem that the n-th exponential Taylor polynomial is irreducible over Q (and its integer scaling over Z) for every n >= 1 via Coleman's Newton polygon argument. (6 declarations; Coleman 1987; Filaseta & Lam 2002)

**Sources**: [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schinzel 2000](https://doi.org/10.1017/cbo9780511542916), *Polynomials with Special Regard to Reducibility*; [Coleman 1987](https://doi.org/10.5169/seals-87891), *On the Galois groups of the exponential Taylor polynomials*; [Filaseta & Lam 2002](https://doi.org/10.4064/aa105-2-4), *On the irreducibility of the generalized Laguerre polynomials*


### Newton Polygons of Formal-Group Multiplication-by-$p$ Series and Subgroup Polynomials

`PaperLib.NumberTheory.NewtonPolygon.FormalGroupTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/FormalGroupTorsion.lean) · 55 public theorems · 3 definitions · 973 lines

Newton-polygon theory for height-$1$ and height-$2$ multiplication-by-$p$ series $[p](T) - c$ over a complete ultrametric field with `v : AddValuation K (WithTop ℝ)` and `‖x‖ = b ^ (-(v x).untop₀)` (`1 < b`), coordinate valuation invariance under $(T)$-fixing automorphisms, and Fargues's subgroup-polynomial, logarithmic-derivative, and finite-sum identities.

**Main declarations**

- `PowerSeries.isRestricted_of_forall_nonneg_addValuation`, `PowerSeries.norm_evalAt_eq_of_strict_dominant`, `PowerSeries.addValuation_evalAt_eq_of_unit_linear`, `Polynomial.addValuation_eval_eq_of_unit_linear`, `PowerSeries.exists_unitSlope_eq_neg_addValuation_of_evalAt_eq_zero`
- `PowerSeries.HasHeightTwoNewtonProfile`, `PowerSeries.HasHeightOneNewtonProfile`, their `isFiniteFace*`, `newtonPolygon*`, `addValuation_root*`, and `addValuation_preimage*` theorems, and $\mathbb{C}_p$ witnesses using `PaperLib.PadicComplex.addVal`
- `Polynomial.subgroupPolynomial`, `Polynomial.derivative_subgroupPolynomial_eval_zero`, `Polynomial.addValuation_derivative_subgroupPolynomial_eval_zero`, `Polynomial.derivative_pow_eq_natCast_mul`, `Polynomial.eval_derivative_pow_div_eval_pow`, `Polynomial.eval_derivative_X_pow_div_pow`, `Finset.fargues_weighted_sum_sdiff`

**Literature-linked results**

- *theorem, close match* — Computes Newton faces and root/preimage valuations for height-one and height-two formal group profiles together with subgroup-polynomial derivatives and Fargues's weighted sum identity. (7 declarations; Lubin & Tate 1965; Fargues 2011; Oort 2000)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Silverman 1994](https://doi.org/10.1007/978-1-4612-0851-8), *Advanced Topics in the Arithmetic of Elliptic Curves*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Lubin & Tate 1965](https://doi.org/10.2307/1970622), *Formal complex multiplication in local fields*; [Fargues 2011](https://doi.org/10.24033/asens.2157), *La filtration canonique des points de torsion des groupes p-divisibles*; [Oort 2000](https://doi.org/10.2307/2661381), *Newton Polygons and Formal Groups: Conjectures by Manin and Grothendieck*


### Hoffmann's Product Theorem for Newton Polygons of Formal Power Series

`PaperLib.NumberTheory.NewtonPolygon.HoffmannProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/HoffmannProduct.lean) · 5 public theorems · 0 definitions · 1,339 lines

Let $K$ be a ring equipped with an additive valuation $v : K \to \mathbb{R} \cup \{\infty\}$ satisfying $v(x) = \infty \implies x = 0$. For nonzero formal power series $f, g \in K\llbracket X \rrbracket$ with supremum active slopes $S = S(f) \le S(g)$, Hoffmann's product theorem describes the slope-length function $(fg)^*$ on all slopes in $\overline{\mathbb{R}} = \mathbb{R} \cup \{-\infty, \infty\}$:

1. $(f g)^*(t) = f^*(t) + g^*(t)$ for all $t < S$;
2. if $f^*(t) + g^*(t) \neq 0$ for infinitely many $t < S$, then $(f g)^*(t) = 0$ for all $t \ge S$;
3. if $f^*(t) + g^*(t) \neq 0$ for only finitely many $t < S$ and $(S < \infty \land f^*(S) \neq 0) \implies g^*(S) = 0$, then $(f g)^*(S) = \infty$ and $(f g)^*(t) = 0$ for all $t > S$.

**Main results**

- `PowerSeries.hoffmannSlopeWidth_mul_of_lt`: part (i) of Hoffmann's product theorem.
- `PowerSeries.hoffmannSlopeWidth_mul_ge_of_infinite`: part (ii) of Hoffmann's product theorem.
- `PowerSeries.hoffmannSlopeWidth_mul_of_finite`: part (iii) of Hoffmann's product theorem.
- `PowerSeries.hoffmannSlopeWidth_mul_X_pow`: invariance of slope widths under `X ^ m`.
- `PowerSeries.hoffmannSlopeWidth_mul_of_finite_sharp`: sharpness of the `g*(S) = 0` condition.

**Literature-linked results**

- *theorem, exact match* — Proves Hoffmann's theorem on the additivity of finite-edge Newton slope widths under multiplication of formal power series, including infinite-slope and sharpness cases. (5 declarations; Hoffmann 1994)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Hoffmann 1994](https://doi.org/10.1007/bf02568188), *The Newton polygon of a product of power series*


### Hoffmann's Slope-Width Function for Newton Polygons of Power Series

`PaperLib.NumberTheory.NewtonPolygon.HoffmannSlope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/HoffmannSlope.lean) · 21 public theorems · 2 definitions · 539 lines

For a formal power series $f = \sum_{i=0}^\infty a_i X^i \in K\llbracket X \rrbracket$ over a ring $K$ equipped with an additive valuation $v : K \to \mathbb{R} \cup \{\infty\}$, Hoffmann's slope-length function $f^* : \overline{\mathbb{R}} \to \overline{\mathbb{N}}$ records the horizontal projection length of the face of the Newton polygon $\mathrm{NP}(f)$ of slope $s$:

- for $s \in \mathbb{R}$, $f^*(s)$ is the width $u - l$ when $\mathrm{NP}(f)$ has a finite face $[l, u]$ of slope $s$, $\infty$ when $\mathrm{NP}(f)$ has an infinite supporting face of slope $s$, and $0$ otherwise;
- $f^*(-\infty) = \infty$ when $f \neq 0$ and the coefficient heights $n \mapsto v(a_n)$ admit no real affine minorant (vertical Newton polygon), and $0$ otherwise;
- $f^*(\infty) = \infty$ when $f \neq 0$ has finite coefficient support (a polynomial), and $0$ otherwise.

**Main definitions**

- `PowerSeries.hoffmannSlopeWidth`: the horizontal projection length `f*(s) : ℕ∞` at slope `s : EReal`.
- `PowerSeries.hoffmannMaxSlope`: the supremum active slope `S(f) : EReal`.

**Main results**

- `PowerSeries.hoffmannSlopeWidth_coe_eq_of_isFiniteFace`: on a finite face `[l, u]`, `f*(r) = u - l`.
- `PowerSeries.hoffmannSlopeWidth_coe_ne_zero_iff`: `f*(r) ≠ 0` iff `r` is a unit slope of `NP(f)`.
- `PowerSeries.hoffmannMaxSlope_eq_linearGrowthInf`: for admissible non-polynomial series, `S(f) = linearGrowthInf (fun n ↦ (v (coeff n f)).toEReal)`.
- `PowerSeries.exists_isFiniteFace_of_coe_lt_hoffmannMaxSlope`: every real slope `r < S(f)` cuts out a finite face on `NP(f)`.
- `PowerSeries.zero_le_hoffmannMaxSlope_of_nonneg`: for nonzero `f` with nonnegative valuations `0 ≤ v (coeff n f)`, we have `0 ≤ S(f)`.

**Literature-linked results**

- *theorem, close match* — Characterizes the maximal Newton slope as the supremum of unit slopes and linear-growth infimum, and proves existence of finite faces below the maximal slope. (5 declarations; Hoffmann 1994)

**Sources**: [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Hoffmann 1994](https://doi.org/10.1007/bf02568188), *The Newton polygon of a product of power series*


### Ultrametric Rouché Stability, Scaling and Expansion Covariance, and Dumas's Theorem

`PaperLib.NumberTheory.NewtonPolygon.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/Perturbation.lean) · 53 public theorems · 2 definitions · 1,004 lines

This module develops ultrametric perturbation stability, root-scaling and monomial-expansion covariance, and Dumas's primitive lattice-segment decomposition for Newton polygons and finite slope multisets of univariate polynomials over a valued ring:

1. **Ultrametric Rouché stability**: if $g$ lies on or above $\mathcal{N}_v(f)$ everywhere and strictly above $v(f_n)$ at every finite contact index $\mathcal{N}_v(f)(n) = v(f_n) \neq \top$, then $\psi_{\mathcal{N}_v(f + g)} = \psi_{\mathcal{N}_v(f)}$, $\mathcal{N}_v(f + g) = \mathcal{N}_v(f)$, and $\mathcal{S}_v(f + g) = \mathcal{S}_v(f)$.
2. **Root scaling and monomial expansion**: `Polynomial.scaleRoots` shears $\mathcal{N}_v(f)$ by $(\deg_{\mathrm{nat}}(f) - n)\,v(s)$ and shifts slopes by $-v(s)$; `Polynomial.expand` ($q > 0$) scales supporting slopes by $q$, dilates abscissae, interpolates linearly on subdivided unit edges, and divides finite slopes by $q$ with $q$-fold multiplicity.
3. **Dumas lattice multiplicity**: `Polynomial.newtonLatticeMultiplicity` and `Polynomial.ratNewtonSlopes` count primitive lattice steps $(\mathrm{den}(q), \mathrm{num}(q))$, giving rationality, denominator divisibility, face lattice points, product additivity, Dumas's factor-degree/height decompositions, and $\mathbb{Q}_p$ Rouché and Dumas witnesses.

**Main declarations**

- **Rouché stability**: `Polynomial.supportingValue_newtonPolygon_add_eq`, `Polynomial.newtonPolygon_add_eq_left`, `Polynomial.newtonPolygon_add_eq_right`, `Polynomial.newtonSlopes_add_eq_left`, `Polynomial.newtonSlopes_add_eq_right`, `Polynomial.newtonPolygon_add_eq_left_of_lt`, `Polynomial.newtonSlopes_add_eq_left_of_lt`, `Polynomial.newtonPolygon_add_eq_left_of_mem_Icc_lt`, `Polynomial.newtonSlopes_add_eq_left_of_mem_Icc_lt`.
- **Scaling & expansion**: `Polynomial.newtonPolygon_scaleRoots`, `Polynomial.newtonPolygon_scaleRoots_apply_of_le`, `Polynomial.newtonPolygon_scaleRoots_apply_of_lt`, `Polynomial.newtonSlopes_scaleRoots`, `Polynomial.supportingValue_newtonPolygon_expand`, `Polynomial.newtonPolygon_expand_mul`, `Polynomial.newtonPolygon_expand_mul'`, `Polynomial.newtonPolygon_expand_mul_add`, `Polynomial.newtonSlopes_expand`, `Polynomial.count_newtonSlopes_expand`, `Polynomial.card_newtonSlopes_expand`.
- **Dumas & $\mathbb{Q}_p$ witnesses**: `Polynomial.newtonLatticeMultiplicity`, `Polynomial.ratNewtonSlopes`, `Polynomial.exists_rat_eq_of_mem_newtonSlopes`, `Polynomial.den_dvd_count_newtonSlopes`, `Polynomial.newtonLatticeMultiplicity_mul_den`, `Polynomial.newtonLatticeMultiplicity_pos_iff`, `Polynomial.sub_eq_newtonLatticeMultiplicity_mul_den_of_isFiniteFace`, `Polynomial.exists_int_newtonPolygon_left_of_isFiniteFace`, `Polynomial.newtonPolygon_add_mul_den_of_isFiniteFace`, `Polynomial.newtonLatticeMultiplicity_mul`, `Polynomial.newtonLatticeMultiplicity_le_of_dvd`, `Polynomial.ratNewtonSlopes_subset_of_dvd`, `Polynomial.ne_zero_and_coeff_zero_ne_zero_of_dvd`, `Polynomial.natDegree_eq_sum_newtonLatticeMultiplicity_mul_den_of_dvd`, `Polynomial.untop₀_leadingCoeff_sub_coeff_zero_eq_sum_of_dvd`, `Polynomial.newtonSlopes_X_sq_sub_p_add_p_sq_mul_X_padicRealValuation`, `Polynomial.irreducible_X_sq_sub_p_add_p_sq_mul_X_padic`, `Polynomial.newtonSlopes_one_add_X_sq_ne_add_inv_p_mul_X_padicRealValuation`, `Polynomial.newtonLatticeMultiplicity_X_sq_sub_p_padicRealValuation_neg_half`, `Polynomial.newtonLatticeMultiplicity_X_sq_sub_p_padicRealValuation_zero`, `Polynomial.ratNewtonSlopes_X_sq_sub_p_padicRealValuation`.

**Literature-linked results**

- *theorem, close match* — Proves invariance of Newton polygons and slope multisets under strictly higher-lying perturbations and additivity of lattice multiplicities across factors. (5 declarations; Neukirch 1999; Ore 1923; Dwork 1982)

**Sources**: [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Ore 1923](https://doi.org/10.1007/bf02403925), *Zur Theorie der algebraischen Körper*; [Dwork 1982](https://doi.org/10.1007/978-1-4613-8193-8), *Lectures on p-adic Differential Equations*


### Arithmetic-Progression Slope Stability and Agreement Radii for Newton Polygons

`PaperLib.NumberTheory.NewtonPolygon.ProgressionStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/ProgressionStability.lean) · 57 public theorems · 16 definitions · 1,164 lines

For a sequence of Newton slope multisets $S_n$ indexed by levels $n \ge 1$ and a base integer $p \ge 2$, strong arithmetic-progression slope stability requires the existence of a starting level $n_0 \ge 1$ such that for all $n \ge n_0$, $$ S_n = \left(\bigsqcup_{j = 0}^{p^{n - n_0} - 1} \frac{j + (\{0\} \sqcup S_{n_0})}{p^{n - n_0}}\right) \setminus \{0\}, $$ where all unions preserve multiplicity and the final operation removes one occurrence of $0$. Restricting the adjacent-level transition to the open interval $(0, b / p)$ for $1 \le b \le p$ defines eventual stability of the first $b$ slope blocks: $$ S_{n + 1} \cap (0, b / p) = \bigsqcup_{j = 0}^{b - 1} \frac{j + S_n}{p} \sqcup \left\{\frac{1}{p}, \dots, \frac{b - 1}{p}\right\}. $$

**Main definitions**

- `NewtonPolygon.slopeScale`, `NewtonPolygon.slopeShiftDiv`, `NewtonPolygon.slopeReflect`, `NewtonPolygon.slopeOpenInterval`, `NewtonPolygon.slopeGrid`: multiset scaling, affine block shifts, reflection about $1/2$, open-interval restriction, and interior $p$-adic grid slopes.
- `NewtonPolygon.slopeBlockSum`: the $b$-block adjacent progression multiset.
- `NewtonPolygon.slopeProgression`: the $k$-step progression operator from level $n_0$ to $n_0 + k$.
- `NewtonPolygon.IsProgressionSlopeStable`, `NewtonPolygon.IsAdjacentSlopeStable`, `NewtonPolygon.IsFirstBlockStable`, `NewtonPolygon.maxStableBlocks`: full and partial block slope-stability predicates and maximal stable block count.
- `NewtonPolygon.piecewiseLinearEval`, `NewtonPolygon.agreementRadius`: continuous piecewise-linear extension on $[0, \infty)$ and initial agreement radius in `ℝ≥0∞`.
- `NewtonPolygon.hodgeOrdinate`, `NewtonPolygon.contactChordOrdinate`: quadratic Hodge ordinate and linear contact-chord ordinate between consecutive residue contacts modulo $d$.

**Main results**

- `NewtonPolygon.isProgressionSlopeStable_iff_isAdjacentSlopeStable`: equivalence of multi-step progression slope stability and adjacent-level $p$-block stability with the same starting level.
- `NewtonPolygon.eventually_break_mul_of_isProgressionSlopeStable`: progression slope stability forces eventual geometric growth $s_{n + 1} = p s_n$ of the conductor sequence $s_n = |S_n| + 1$.
- `NewtonPolygon.isFirstBlockStable_self_iff_isProgressionSlopeStable`: for $(0, 1)$-supported slope multisets, stability of the first $p$ blocks is equivalent to full slope stability.
- `NewtonPolygon.isProgressionSlopeStable_of_half_blocks`: under $(0, 1)$-support, reflection symmetry $S_n = 1 - S_n$, and cardinality growth $|S_{n + 1}| + 1 = p (|S_n| + 1)$, stability of the first $\lceil p / 2 \rceil$ blocks suffices for full slope stability.
- `NewtonPolygon.exists_growing_left_interval_of_loss` and `NewtonPolygon.eventually_fixed_left_interval_of_growing`: quantitative bounded-loss partial stability implies growing left-interval stability and eventual stability on every fixed open interval $(0, c/p)$ with $0 < c < 1$.
- `NewtonPolygon.agreementRadius_eq_top_iff` and `NewtonPolygon.natCast_le_agreementRadius_iff`: characterizations of infinite and integer initial agreement radii.
- `NewtonPolygon.contactChordOrdinate_sub_hodgeOrdinate_le` and `NewtonPolygon.contactChordOrdinate_sub_hodgeOrdinate_le_floor`: sharp real and integer bounds for the vertical excess of a contact chord over the quadratic Hodge ordinate.

**Literature-linked results**

- *theorem, close match* — Proves equivalence of adjacent, first-block, and progression slope stability, characterizes infinite agreement radius, and bounds the contact-chord excess above the Hodge ordinate. (5 declarations; Wan 2004; Oort 2000)

**Sources**: [Dwork 1982](https://doi.org/10.1007/978-1-4613-8193-8), *Lectures on p-adic Differential Equations*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Wan 2004](https://doi.org/10.4310/ajm.2004.v8.n3.a4), *Variation of p-adic Newton polygons for L-functions of exponential sums*; [Oort 2000](https://doi.org/10.2307/2661381), *Newton Polygons and Formal Groups: Conjectures by Manin and Grothendieck*


### Residual Polynomials over Discrete Valuation Rings and Henselian--Ore Lifting

`PaperLib.NumberTheory.NewtonPolygon.ResidualPolynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/ResidualPolynomial.lean) · 42 public theorems · 4 definitions · 969 lines

For a discrete valuation ring `O` with fraction field `K`, residue field `IsLocalRing.ResidueField O`, and uniformizer `ϖ`, we construct the normalized real additive valuation `IsDiscreteValuationRing.realAddVal O K`, the graded uniformizer residue maps `IsDiscreteValuationRing.gradedResidue K ϖ m`, and the residual polynomial `Polynomial.residualPolynomial f ϖ q` along the finite Newton face of any rational slope `q : ℚ`. We establish degree, endpoint-unit, multiplicativity, and uniformizer-covariance laws, deduce Ore's irreducibility criterion and factor-count bound on pure segments, and prove Henselian lifting of nonzero simple residual roots at integer slopes `-m` to roots of exact valuation `m`.

**Main declarations**

- `IsDiscreteValuationRing.realAddVal`, `PadicInt.realAddVal_eq_padicRealValuation`, `IsDiscreteValuationRing.gradedResidue`.
- `Polynomial.residualPolynomial`, `Polynomial.residualPolynomialHom`, `Polynomial.residualPolynomial_mul`, `Polynomial.residualPolynomial_mul_unit`.
- `Polynomial.irreducible_of_irreducible_residualPolynomial`, `Polynomial.card_normalizedFactors_le_residualPolynomial`, `Polynomial.exists_isRoot_realAddVal_eq_of_residualPolynomial`, `Polynomial.irreducible_X_sq_add_X_add_one_padic_two`, `Polynomial.exists_isRoot_one_add_p_X_add_p_cube_X_sq`.

**Literature-linked results**

- *theorem, close match* — Proves multiplicativity of Ore's residual polynomial, bounds the number of irreducible factors, and establishes irreducibility and root lifting from simple residual roots. (4 declarations; Ore 1923; Neukirch 1999; Cohen 1993)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Ore 1923](https://doi.org/10.1007/bf02403925), *Zur Theorie der algebraischen Körper*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*


### Tropical Resultant Intersection Formulas and Discriminant Valuation Bounds

`PaperLib.NumberTheory.NewtonPolygon.Resultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/Resultant.lean) · 23 public theorems · 1 definitions · 1,014 lines

Over any field `K` with `v : AddValuation K (WithTop ℝ)`, extending `v` across a finite splitting extension expresses `v (f.resultant g)` and `v f.discr` via `f.newtonSlopes v`, `g.newtonSlopes v` without completeness or base-field splitting assumptions.

**Main declarations**

- `AddValuation.exists_extension_of_isAlgebraic`: algebraic extension of real additive valuations.
- `Polynomial.tropicalResultant`, `Polynomial.tropicalResultant_le_addValuation_resultant`, `Polynomial.addValuation_resultant_eq_tropicalResultant_of_disjoint`: tropical resultant pairing, universal lower bound, and disjoint-slope exactness (`Polynomial.le_addValuation_resultant_...` and `Polynomial.addValuation_resultant_eq_of_forall_mem_newtonSlopes_eq` for pure slopes).
- `Polynomial.le_addValuation_discr_of_newtonSlopes`, `Polynomial.addValuation_discr_eq_of_forall_mem_newtonSlopes_eq`, `Polynomial.addValuation_discr_eq_of_coprime_newtonSlopes`, `Polynomial.addValuation_discr_of_eisenstein`: sorted-slope discriminant lower bound, pure Swan-Eisenstein formulas, and tame coprime-slope and Eisenstein corollaries.

**Literature-linked results**

- *theorem, close match* — Proves valuation inequalities and exact formulas for discriminants of pure-slope, coprime-slope, and Eisenstein polynomials, along with strict inequality when slopes coincide. (5 declarations; Neukirch 1999; Cassels 1986; Serre 1979)

**Sources**: [Gelfand, Kapranov & Zelevinsky 1994](https://doi.org/10.1007/978-0-8176-4771-1), *Discriminants, Resultants, and Multidimensional Determinants*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Taylor Shifts, Hasse and Formal Derivatives, and Nonarchimedean Rolle Bounds

`PaperLib.NumberTheory.NewtonPolygon.TaylorShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/NewtonPolygon/TaylorShift.lean) · 26 public theorems · 0 definitions · 833 lines

For a ring `R` equipped with an additive valuation `v`, ultrametric subadditivity ensures that natural-number multiples never decrease valuation (`AddValuation.le_map_nsmul`). Specializing to polynomials over a commutative ring `R` with a real-valued additive valuation `v : AddValuation R (WithTop ℝ)`, this module develops the Newton-polygon geometry of Taylor variable shifts `X ↦ X + c`, Hasse derivatives `hasseDeriv k f`, and formal derivatives `derivative f`, culminating in the nonarchimedean Gauss–Lucas upper slope bound and the mixed-characteristic $p$-adic Rolle slope shift with explicit sharpness witnesses over $\mathbb{Q}_p$.

**Main declarations**

- `AddValuation.le_map_nsmul`, `AddValuation.le_map_natCast_mul`, `AddValuation.le_map_mul_natCast`: natural-multiple valuation monotonicity over any ring.
- `Polynomial.supportingValue_addValuation_coeff_taylor`, `Polynomial.supportingValue_newtonPolygon_taylor`: supporting-value invariance of `taylor c f` at all slopes $\tau \ge \sigma$ when $-\sigma \le v(c)$.
- `Polynomial.supportingFace_addValuation_coeff_taylor`, `Polynomial.isFiniteFace_newtonPolygon_taylor_iff`, `Polynomial.newtonPolygon_taylor_eq_of_isFiniteFace`, `Polynomial.count_newtonSlopes_taylor`, `Polynomial.natTrailingDegree_add_card_filter_newtonSlopes_lt_taylor`, `Polynomial.natTrailingDegree_add_card_filter_newtonSlopes_le_taylor`: strict high-slope face, polygon-tail, slope-multiplicity, and cumulative low-slope invariance under Taylor shift.
- `Polynomial.newtonPolygon_le_newtonPolygon_hasseDeriv`, `Polynomial.newtonPolygon_le_newtonPolygon_derivative`: unconditional Newton-polygon lower bounds for Hasse derivatives and formal derivatives.
- `Polynomial.natDegree_derivative_eq_of_addValuation_eq`, `Polynomial.newtonPolygon_derivative_natDegree_sub_one`, `Polynomial.le_of_mem_newtonSlopes_derivative`, `Polynomial.le_of_mem_newtonSlopes_derivative_of_forall_eq`, `Polynomial.newtonSlopes_derivative_eq_replicate_of_forall_eq`: nonarchimedean Gauss–Lucas upper slope bound and pure-polynomial derivative theorem.
- `Polynomial.le_add_padicValNat_of_mem_newtonSlopes_derivative`, `Polynomial.newtonSlopes_X_pow_p_sub_X`, `Polynomial.newtonSlopes_derivative_X_pow_p_sub_X`, `Polynomial.norm_eq_rpow_and_one_lt_of_isRoot_derivative_X_pow_p_sub_X`: mixed-characteristic $p$-adic Rolle slope bound and sharpness witness on $X^p - X$.
- `Polynomial.newtonSlopes_X_sub_one_mul_X_padic`, `Polynomial.natTrailingDegree_X_sub_one_mul_X_padic`, `Polynomial.newtonSlopes_taylor_p_X_sub_one_mul_X_padic`, `Polynomial.natTrailingDegree_taylor_p_X_sub_one_mul_X_padic`: concrete $p$-adic Taylor-shift witness on $(X - 1) X$ shifted by $p \in \mathbb{Q}_p$.

**Literature-linked results**

- *theorem, close match* — Establishes supporting-value bounds under Taylor translation and describes Newton slopes of formal derivatives, illustrated on X^p - X. (6 declarations; Bosch, Güntzer & Remmert 1984; Schikhof 1985; Dwork 1982)

**Sources**: [Koblitz 1984](https://doi.org/10.1007/978-1-4612-1112-9), *p-adic Numbers, p-adic Analysis, and Zeta-Functions*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Bosch, Güntzer & Remmert 1984](https://doi.org/10.1007/978-3-642-52229-1), *Non-Archimedean Analysis*; [Schikhof 1985](https://doi.org/10.1017/cbo9780511623844), *Ultrametric Calculus*; [Dwork 1982](https://doi.org/10.1007/978-1-4613-8193-8), *Lectures on p-adic Differential Equations*


