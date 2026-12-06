# Height

Area `PaperLib.NumberTheory.Height` of DeepMind's PaperLib: 24 modules, 803 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArnoDensity` | 15 | Asymptotic Density of Algebraic Numbers Satisfying the Arno–Robinson–Wheeler Condition |
| `ArnoEulerProduct` | 26 | Arno Euler Product for Algebraic Numbers of Bounded Height |
| `BombieriZannierLocal` | 56 | Bombieri–Zannier Local Criterion for the Northcott Property |
| `CongruenceMahler` | 25 | Congruence Lower Bounds for Polynomial Mahler Measures |
| `Equidistribution` | 36 | Bounded-Height Counting, Peyre Equidistribution, and Manin–Peyre Conjectures |
| `FunctionField` | 64 | Admissible Absolute Values and Heights on Algebraic Function Fields |
| `FunctionFieldCanonical` | 18 | Dynamical Canonical Heights on Algebraic Function Fields |
| `LaurentGap` | 73 | Laurent Polynomial Projective Height, Lenstra's Gap Theorem, and Liouville Evaluation Bounds |
| `LehmerConjecture` | 11 | Lehmer's Height Conjecture |
| `LocalDegreeNorthcott` | 16 | Prime-Splitting and Local-Degree Criteria for the Northcott Property |
| `MahlerSeparation` | 31 | Polynomial Root Separation, Mahler's Inequality, and Lehmer's Mahler Measure Conjecture |
| `MultivariateFunctionField` | 32 | Coordinate Function-Field Heights and Northcott's Property |
| `NorthcottNumber` | 90 | Northcott Numbers, Ascending-Chain Liminf, and Bounded-Degree Northcott Finiteness |
| `NorthcottProperty` | 36 | The Northcott Property, Relative Extensions, and the Bombieri–Zannier Question |
| `PolyEval` | 55 | Polynomial Evaluation and Algebraic-Extension Weil Height Bounds |
| `PrimitivePolyCount` | 22 | Counting Primitive and Irreducible Integer Polynomials by Height |
| `ProjectiveMorphism` | 61 | Segre, Veronese, and Homogeneous Morphism Heights on Projective Space |
| `ProjectiveNorthcott` | 24 | Coordinate Ratio Bounds, Northcott Finiteness, and Unit-Tuple Projective Heights |
| `RelativeSilverman` | 32 | Silverman's Relative Discriminant Inequality |
| `Resultant` | 23 | Mahler's Discriminant, Resultant, and Root-Separation Inequalities |
| `Silverman` | 6 | Silverman's Discriminant Height Lower Bound |
| `SilvermanDiscriminant` | 8 | Silverman's Relative Discriminant and Weil Height Inequality |
| `SubspaceCovering` | 27 | Hyperplane Covering, Projective Counting, and Relative-Height Curve Bounds |
| `Voutier` | 16 | Voutier's Effective Lower Bound on the Mahler Measure and Weil Height |

### Asymptotic Density of Algebraic Numbers Satisfying the Arno–Robinson–Wheeler Condition

`PaperLib.NumberTheory.Height.ArnoDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/ArnoDensity.lean) · 15 public theorems · 2 definitions · 1,487 lines

This module proves the asymptotic density theorems of Arno, Robinson, and Wheeler (1996) for primitive integer polynomials and algebraic numbers of fixed degree `d ≥ 2` and cumulative degree `k ≤ d` bounded by naive height `H`, together with the large-degree limit `ζ(3)⁻¹` and a numerical enclosure `0.8319 < (Re ζ(3))⁻¹ < 0.8320`.

**Main results**

- `Height.tendsto_primPolyOfDegHeight_div_pow`: asymptotic density `2 ^ d * (Re ζ(d + 1))⁻¹` of primitive integer polynomials of degree `d ≥ 2` and height at most `H`.
- `Height.tendsto_arnoPrimPolyOfDegHeight_div_pow`: asymptotic density `2 ^ d * (Re ζ(d + 1))⁻¹ * arnoRelEulerProd d` of primitive integer polynomials satisfying `Height.arnoPolyCond`.
- `Height.tendsto_algSetOfDegHeight_ncard_div_pow`, `Height.tendsto_arnoSetOfDegHeight_ncard_div_pow`, and `Height.tendsto_arnoSetOfDegHeight_ratio`: asymptotic counts and relative density `arnoRelEulerProd d` for algebraic numbers of fixed degree `d ≥ 2`.
- `Height.tendsto_biUnion_arnoSetOfDegHeight_ratio`: cumulative relative density `arnoRelEulerProd d` for algebraic numbers of degree `k ≤ d`.
- `Height.tendsto_arno_cumulative_density_atTop` and `Height.tendsto_arno_cumulative_density_complex_atTop`: iterated limit `(Re ζ(3))⁻¹` and `ζ(3)⁻¹` as `H → ∞` followed by `d → ∞`.
- `Height.inv_re_riemannZeta_three_bounds`: elementary enclosure `0.8319 < (Re ζ(3))⁻¹ < 0.8320`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Asymptotic densities of primitive integer polynomials and algebraic numbers of fixed and cumulative degree satisfying the Arno-Robinson-Wheeler denominator condition, with large-degree limit 1 / zeta(3). (15 declarations; Arno, Robinson & Wheeler 1996; Schanuel 1979)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*; [Arno, Robinson & Wheeler 1996](https://doi.org/10.1006/jnth.1996.0049), *On Denominators of Algebraic Numbers and Integer Polynomials*; [Schanuel 1979](https://doi.org/10.24033/bsmf.1905), *Heights in number fields*


### Arno Euler Product for Algebraic Numbers of Bounded Height

`PaperLib.NumberTheory.Height.ArnoEulerProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/ArnoEulerProduct.lean) · 26 public theorems · 4 definitions · 633 lines

This module develops the elementary analytic theory of the relative Euler product arising in the asymptotic count of algebraic numbers of fixed degree `d ≥ 2` and bounded naive height, following Arno's factorization of the local Euler factors.

**Main definitions**

- `Height.arnoEulerFactor`: the relative local factor `1 - (p ^ (d - 1) - 1) / (p ^ (d + 2) - p)` at a prime `p` for degree `d`.
- `Height.arnoFullEulerFactor`: the full local factor `1 - p ^ (-3) - p ^ (-(d + 1)) + p ^ (-(d + 2))`.
- `Height.arnoPartialEulerProd`: the finite partial product over primes below `M`.
- `Height.arnoRelEulerProd`: the infinite relative Euler product defined as the infimum of the monotone partial products.

**Main results**

- `Height.arnoFullEulerFactor_eq_mul`: factorization of the full local Euler factor into `(1 - p ^ (-(d + 1)))` times the relative local factor.
- `Height.abs_arnoEulerFactor_sub_one_sub_inv_cube_le`: quantitative comparison between the relative local factor and the local factor `1 - p ^ (-3)` of `ζ(3)⁻¹`.
- `Height.tendsto_arnoPartialEulerProd` and `Height.arnoPartialEulerProd_sub_rel_le`: convergence of the partial products with an explicit `1 / M` tail bound.
- `Height.abs_arnoPartialEulerProd_sub_zeta_partial_le`: uniform `2 ^ (-(d - 1))` comparison between partial Euler products.
- `Height.tendsto_primPartialEulerProd`: convergence of the finite reciprocal Euler product of `ζ(k)` to `(Re ζ(k))⁻¹` for every integer `k ≥ 2`.
- `Height.tendsto_arnoRelEulerProd_atTop` and `Height.tendsto_arnoRelEulerProd_complex_atTop`: convergence of the relative Euler product to `ζ(3)⁻¹` as `d → ∞`.
- All proofs use only the standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Local Euler factor decomposition, monotonicity and convergence of partial Arno Euler products, and quantitative convergence to 1 / zeta(3). (26 declarations; Arno, Robinson & Wheeler 1996; Schanuel 1979)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Arno, Robinson & Wheeler 1996](https://doi.org/10.1006/jnth.1996.0049), *On Denominators of Algebraic Numbers and Integer Polynomials*; [Schanuel 1979](https://doi.org/10.24033/bsmf.1905), *Heights in number fields*


### Bombieri–Zannier Local Criterion for the Northcott Property

`PaperLib.NumberTheory.Height.BombieriZannierLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/BombieriZannierLocal.lean) · 56 public theorems · 8 definitions · 1,477 lines

Flags: 2 formalization caveats

For a Galois extension $L / \mathbb{Q}$, let $S(L)$ be the set of rational primes $p$ for which $L$ embeds into a finite extension of $\mathbb{Q}_p$, and for each $p \in S(L)$ let $e_p$ and $f_p$ be the ramification index and inertia degree of the local closure $\mathbb{Q}_p(\iota(L))$ over $\mathbb{Q}_p$ (canonically independent of the embedding $\iota$ because $L / \mathbb{Q}$ is normal). Bombieri and Zannier's local criterion states that \[ \liminf_{\alpha \in L} H(\alpha) \ge \exp\left(\frac{1}{2} \sum_{p \in S(L)} \frac{\log p}{e_p (p^{f_p} + 1)}\right), \] and in particular $L$ has the Northcott property whenever the series diverges.

**Main declarations**

- `Field.erealExp`, `Field.erealExp_bot`, `Field.erealExp_top`, `Field.erealExp_coe`, `Field.erealExp_strictMono`: extended-real exponential with `⊥ ↦ 0` and `⊤ ↦ ⊤`.
- `Field.bombieriZannierLocalPrimes`, `Field.mem_bombieriZannierLocalPrimes_iff`, `Field.mem_bombieriZannierLocalPrimes_iff_of_prime`, `Field.mem_bombieriZannierLocalPrimes_iff_exists_finite_extension`: the prime set $S(L)$.
- `Field.bzLocalClosure`, `Field.bzFieldRamificationIdx`, `Field.bzFieldInertiaDeg`, `Field.bzLocalRamificationIdx`, `Field.bzLocalInertiaDeg`, `Field.bzLocalTerm`, `Field.bzLocalField_eq_of_isGalois`, `Field.bzLocalRamificationIdx_eq_of_embedding`, `Field.bzLocalInertiaDeg_eq_of_embedding`: local closure $\mathbb{Q}_p(\iota(L))$, local invariants $e_p, f_p$, canonical Galois invariance, and local series terms.
- `Field.half_sum_bzLocalTerm_le_log_of_infinite`: finite-subset height bound via Vandermonde–Hadamard at infinite places and pigeonhole/Cauchy–Schwarz at $p \in T$.
- `Field.erealExp_half_tsum_bzLocalTerm_le_liminf`, `Field.exp_half_tsum_bzLocalTerm_le_liminf_ereal`, `Field.exp_half_tsum_bzLocalTerm_le_liminf`, `Field.finite_setOfPred_absMulHeight₁_le_of_not_summable`, `Field.tendsto_absMulHeight₁_cofinite_atTop_of_not_summable`, `Field.liminf_absMulHeight₁_eq_top_of_not_summable`, `Field.liminf_absMulHeight₁_eq_top_of_tsum_ennreal_eq_top`: all convergent, divergent, and unified `EReal` forms of the Bombieri–Zannier local criterion.
- `Field.bombieriZannierLocalPrimes_rat`, `Field.bzLocalRamificationIdx_rat`, `Field.bzLocalInertiaDeg_rat`, `Field.bzLocalTerm_rat`, `Field.not_summable_bzLocalTerm_rat`, `Field.finite_setOfPred_absMulHeight₁_le_rat`, `Field.tendsto_absMulHeight₁_rat_cofinite_atTop`, `Field.liminf_absMulHeight₁_rat_eq_top`: concrete witness over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Bombieri-Zannier local lower bound on liminf of Weil height in Galois extensions of Q and Northcott finiteness under divergent local series. (56 declarations; Bombieri & Zannier 2001; Widmer 2009; Amoroso & Dvornicich 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bombieri & Zannier 2001](https://openalex.org/W2727819443), *A note on heights in certain infinite extensions of Q*; [Widmer 2009](https://doi.org/10.1007/s00605-009-0162-7), *On certain infinite extensions of the rationals with Northcott property*; [Amoroso & Dvornicich 2000](https://doi.org/10.1006/jnth.1999.2451), *A Lower Bound for the Height in Abelian Extensions*


### Congruence Lower Bounds for Polynomial Mahler Measures

`PaperLib.NumberTheory.Height.CongruenceMahler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/CongruenceMahler.lean) · 25 public theorems · 2 definitions · 1,482 lines

This module establishes unconditional analytic and arithmetic lower bounds for the Mahler measure of integer polynomials satisfying coefficient or factor congruences:

1. **Asymptotic root of the coefficient $\ell^1$ norm**: power multiplicativity of `Polynomial.circleSupNorm` and $\lim_{k \to \infty} \|F^k\|_1^{1/k} = \|F\|_{\mathbb{T}}$.
2. **Resultant–Mahler inequality and modular divisibility**: global bound $|H(z)| \le \|H\|_{\mathbb{T}} \max(1, |z|)^{\deg H}$, resultant upper bound $|\mathrm{Res}(Q, H)| \le \|H\|_{\mathbb{T}}^{\deg Q} M(Q)^{\deg H}$, divisibility $m^{\deg P} \mid \mathrm{Res}(P, Q)$ when $Q = A P + m S$, and non-vanishing of $\mathrm{Res}(P, X^k \mp 1)$ for cyclotomic-free monic $P \in \mathbb{Z}[X]$.
3. **Silverman's weighted trigonometric sum bound**: Vandermonde–Hadamard upper bound on $\prod_{j=1}^J |1 - z^j|^{J + 1 - j}$ for $|z| \le 1$ and its Fejér-weighted logarithmic form.
4. **Borwein–Dobrowolski–Mossinghoff congruence theorem**: Mahler measure lower bound for cyclotomic-free monic $P \in \mathbb{Z}[X]$ with coefficients $\equiv 1 \pmod m$ ($m \ge 2$), including the mod-$4$ Graeffe root-squaring bound at $m = 2$.
5. **Silverman's geometric-progression congruence theorem**: lower bound $c(\varepsilon) \log m \le \log M(P)$ when $1 + X + \dots + X^{n-1}$ divides $P \bmod m$ with $n \ge \varepsilon \deg P$ and $P$ has no root-of-unity zeroes.

**Main declarations**

- `Polynomial.geomSeriesPoly`, `Polynomial.X_sub_one_mul_geomSeriesPoly`, `Polynomial.monic_geomSeriesPoly`, `Polynomial.natDegree_geomSeriesPoly`: truncated geometric-series polynomial $\sum_{j=0}^{n-1} X^j$.
- `Polynomial.circleSupNorm_pow`, `Polynomial.tendsto_l1Norm_pow_rpow_inv`: power multiplicativity of `circleSupNorm` and $k$-th root limit of $(F^k).\mathrm{l1Norm}$.
- `Polynomial.norm_eval_le_circleSupNorm_mul_max_pow`, `Polynomial.Monic.norm_resultant_le_circleSupNorm_pow_mul_mahlerMeasure_pow`, `Polynomial.norm_resultant_le_circleSupNorm_pow_mul_mahlerMeasure_pow`, `Polynomial.pow_dvd_resultant_of_sub_eq_mul`, `Polynomial.resultant_X_pow_sub_one_ne_zero`, `Polynomial.resultant_X_pow_add_one_ne_zero`: resultant–Mahler bounds and modular divisibility.
- `Polynomial.prod_norm_one_sub_pow_le`, `Polynomial.silverman_weighted_log_one_sub_pow_le`: Silverman's Vandermonde product and weighted logarithmic bounds on the closed unit disk.
- `Polynomial.borweinConst`, `Polynomial.borweinConst_pos`, `Polynomial.borwein_dobrowolski_mossinghoff`: Borwein–Dobrowolski–Mossinghoff bound.
- `Polynomial.silverman_congruence_log_mahlerMeasure`: Silverman's congruence bound.

**Literature-linked results**

- *theorem, exact match* — Asymptotic l1-norm root limit, resultant-Mahler divisibility bounds, Borwein-Dobrowolski-Mossinghoff mod-m congruence theorem, and Silverman's geometric-progression Mahler bound. (25 declarations; Borwein, Dobrowolski & Mossinghoff 2007; Dobrowolski 1979; Silverman 1984)

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Borwein, Dobrowolski & Mossinghoff 2007](https://doi.org/10.4007/annals.2007.166.347), *Lehmer's problem for polynomials with odd coefficients*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Silverman 1984](https://doi.org/10.1215/s0012-7094-84-05118-4), *Lower bounds for height functions*


### Bounded-Height Counting, Peyre Equidistribution, and Manin–Peyre Conjectures

`PaperLib.NumberTheory.Height.Equidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/Equidistribution.lean) · 36 public theorems · 23 definitions · 1,492 lines

Flags: states conjecture(s)

This module formalizes general Northcott bounded-height counting functions, negligible-complement asymptotic equivalence, Peyre's adelic equidistribution criterion with respect to a finite measure $\omega$ on a topological space $\Omega$, and the closed-subscheme and thin-set formulations of the Manin–Peyre linear growth conjecture on smooth Fano varieties over number fields.

**Main declarations**

- `PaperLib.Height.heightCount`, `PaperLib.Height.heightSubsetCount`, `PaperLib.Height.heightCount_mono`, `PaperLib.Height.heightCount_comp_equiv`, `PaperLib.Height.heightCount_eq_add_compl`, `PaperLib.Height.isEquivalent_heightCount_of_compl_isLittleO`.
- `PaperLib.Height.IsHeightEquidistributed`, `PaperLib.Height.IsHeightEquidistributed.smul_pos`, `PaperLib.Height.IsHeightEquidistributed.eventually_heightCount_pos`, `PaperLib.Height.IsHeightEquidistributed.tendsto_of_measure_zero`, `PaperLib.Height.IsHeightEquidistributed.eventually_ge_half_density`.
- `PaperLib.AlgebraicGeometry.projectiveSpaceMulHeight`, `PaperLib.AlgebraicGeometry.analytificationBaseChange`, `PaperLib.AlgebraicGeometry.analytificationBaseChange_hom`, `PaperLib.AlgebraicGeometry.analytificationBaseChange_fst`, `PaperLib.AlgebraicGeometry.Scheme.HasZariskiDensePoints`, `PaperLib.AlgebraicGeometry.Scheme.hasZariskiDensePoints_iff`, `PaperLib.AlgebraicGeometry.Scheme.picardRankFree`, `PaperLib.AlgebraicGeometry.Scheme.picardRankFree_def`, `PaperLib.AlgebraicGeometry.Scheme.IsProperClosedPointSubset`, `PaperLib.AlgebraicGeometry.Scheme.isProperClosedPointSubset_iff`, `PaperLib.AlgebraicGeometry.Scheme.isProperClosedPointSubset_empty`, `PaperLib.AlgebraicGeometry.Scheme.IsThinCoverPiece`, `PaperLib.AlgebraicGeometry.Scheme.isThinCoverPiece_iff`, `PaperLib.AlgebraicGeometry.Scheme.IsThinCoverPiece.isThinPointSubset`, `PaperLib.AlgebraicGeometry.Scheme.IsThinPointSubset`, `PaperLib.AlgebraicGeometry.Scheme.isThinPointSubset_iff`, `PaperLib.AlgebraicGeometry.Scheme.IsAnticanonicalHeight`, `PaperLib.AlgebraicGeometry.Scheme.isAnticanonicalHeight_iff`, `PaperLib.AlgebraicGeometry.Scheme.IsAnticanonicalHeight.isProper`, `PaperLib.AlgebraicGeometry.Scheme.IsAnticanonicalHeight.northcott`, `PaperLib.AlgebraicGeometry.Scheme.IsAnticanonicalHeight.pos`.
- `PaperLib.AlgebraicGeometry.ManinClosedSubschemeConjecture`, `PaperLib.AlgebraicGeometry.maninClosedSubschemeConjecture_iff`, `PaperLib.AlgebraicGeometry.ManinThinSetConjecture`, `PaperLib.AlgebraicGeometry.maninThinSetConjecture_iff`, `PaperLib.AlgebraicGeometry.ManinClosedSubschemeConjecture.to_thinSet`.

**Literature-linked results**

- *conjecture, exact match* — Closed-subscheme formulation of the Manin-Peyre asymptotic growth conjecture removing an exact proper closed subscheme F-point locus (IsProperClosedPointSubset) for rational points of bounded anticanonical height on positive-dimensional (dim X >= 1) integral smooth Fano varieties over number fields. (1 declaration; Franke, Manin & Tschinkel 1989; Batyrev & Manin 1990; Peyre 1995)
- *conjecture, exact match* — Thin-set formulation of the Manin-Peyre asymptotic growth conjecture removing a finite union of elementary thin cover pieces (IsThinCoverPiece) of rational points of bounded anticanonical height on positive-dimensional (dim X >= 1) integral smooth Fano varieties over number fields. (1 declaration; Peyre 1995; Franke, Manin & Tschinkel 1989; Batyrev & Manin 1990)
- *theorem, close match* — Negligible-complement counting equivalence, open-set density and positivity consequences of height equidistribution, chart invariance and [2 : 1] normalization of field-relative projective height, strict-module characterizations and empty/union closure for proper closed subscheme loci (IsProperClosedPointSubset) and thin subsets, base-change projection compatibility, properness/Northcott/positivity projections and exact projective pullback anticanonical heights on smooth proper F-schemes (using Scheme.scalarExtend), and implication from the closed-subscheme conjecture to the finite-union elementary thin-cover-piece Manin-Peyre conjecture on positive-dimensional (dim X >= 1) integral smooth Fano varieties over number fields. (36 declarations; Peyre 1995; Franke, Manin & Tschinkel 1989; Batyrev & Manin 1990)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Franke, Manin & Tschinkel 1989](https://doi.org/10.1007/bf01393904), *Rational points of bounded height on Fano varieties*; [Batyrev & Manin 1990](https://doi.org/10.1007/bf01453564), *Sur le nombre des points rationnels de hauteur borné des variétés algébriques*; [Peyre 1995](https://doi.org/10.1215/s0012-7094-95-07904-6), *Hauteurs et mesures de Tamagawa sur les variétés de Fano*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Admissible Absolute Values and Heights on Algebraic Function Fields

`PaperLib.NumberTheory.Height.FunctionField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/FunctionField.lean) · 64 public theorems · 4 definitions · 960 lines

Normalized place absolute values and Weil heights on algebraic function fields of one variable `F / k` (`TauCeti.IsFunctionField k F`) over an arbitrary constant field `k`, together with canonical specialization to `RatFunc k`. For any place `P : TauCeti.Place k F`, `P.absVal : AbsoluteValue F ℝ` sends `0 ↦ 0` and `x ≠ 0 ↦ exp(-deg(P) · ord_P(x))`. When `F / k` is an algebraic function field of one variable, every place has positive residue degree, `Place.absVal` is injective, every `x ≠ 0` has finite multiplicative support, and `TauCeti.Divisor.degree_principal` yields `∏ᶠ P, P.absVal x = 1`. Packaging `archAbsVal = 0` with `nonarchAbsVal = Set.range Place.absVal` constructs `TauCeti.IsFunctionField.admissibleAbsValues` and registers `RatFunc.instAdmissibleAbsValues` with total archimedean weight `0`.

**Main declarations**

- `TauCeti.Place.absVal`, `TauCeti.Place.isNonarchimedean_absVal`, `TauCeti.Place.absVal_algebraMap`, `TauCeti.Place.absVal_le_one_iff`, `TauCeti.Place.absVal_eq_one_iff`: normalized place absolute value and local characterizations.
- `TauCeti.IsFunctionField.absVal_injective`, `TauCeti.IsFunctionField.placeEquivNonarchAbsVal`, `TauCeti.IsFunctionField.finite_setOf_absVal_ne_one`, `TauCeti.IsFunctionField.finprod_absVal_eq_one`, `TauCeti.IsFunctionField.admissibleAbsValues`, `TauCeti.IsFunctionField.totalWeight_eq_zero`: product formula and admissible family on `F / k`.
- `TauCeti.IsFunctionField.mulHeight₁_eq_exp_degree_poles`, `TauCeti.IsFunctionField.logHeight₁_eq_finsum`, `TauCeti.IsFunctionField.logHeight₁_eq_degree_poles`, `TauCeti.IsFunctionField.logHeight₁_eq_degree_zeros`, `TauCeti.IsFunctionField.logHeight₁_of_transcendental`, `TauCeti.IsFunctionField.mulHeight₁_of_transcendental`, `TauCeti.IsFunctionField.logHeight₁_eq_zero_iff_isAlgebraic`, `TauCeti.IsFunctionField.mulHeight₁_eq_one_iff_isAlgebraic`: divisor-degree height formulas, transcendental extension degree, and Kronecker's algebraic-constant characterization.
- `TauCeti.IsFunctionField.mulHeight₁_sum_le`, `TauCeti.IsFunctionField.logHeight₁_sum_le`, `TauCeti.IsFunctionField.mulHeight₁_add_le`, `TauCeti.IsFunctionField.logHeight₁_add_le`, `TauCeti.IsFunctionField.northcott_mulHeight₁_iff_finite`, `TauCeti.IsFunctionField.northcott_logHeight₁_iff_finite`: ultrametric sum bounds and the Northcott dichotomy on `F / k`.
- `RatFunc.instAdmissibleAbsValues`, `RatFunc.totalWeight_eq_zero`, `RatFunc.instNorthcottMulHeight₁`, `RatFunc.instNorthcottLogHeight₁`, `RatFunc.logHeight₁_eq_max_natDegree`, `RatFunc.mulHeight₁_eq_exp_max_natDegree`, `RatFunc.logHeight₁_algebraMap_polynomial`, `RatFunc.logHeight₁_X`, `RatFunc.mulHeight₁_X`, `RatFunc.logHeight₁_eq_zero_iff_mem_range_C`, `RatFunc.logHeight_tuple_algebraMap_eq_iSup_natDegree`, `RatFunc.mulHeight_tuple_algebraMap_eq_exp_iSup_natDegree`, `RatFunc.projectivization_logHeight_algebraMap_eq_iSup_natDegree`: canonical instances and explicit polynomial-degree height formulas on `RatFunc k`.

**Literature-linked results**

- *theorem, close match* — Ultrametric place characterizations, product formula, degree-of-pole Weil height identity, and Northcott finiteness over finite constant fields. (64 declarations; Bombieri & Gubler 2001; Lang 1983; Hindry & Silverman 2000)

**Sources**: [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Rosen 2002](https://doi.org/10.1007/978-1-4757-6046-0), *Number Theory in Function Fields*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*


### Dynamical Canonical Heights on Algebraic Function Fields

`PaperLib.NumberTheory.Height.FunctionFieldCanonical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/FunctionFieldCanonical.lean) · 18 public theorems · 2 definitions · 724 lines

Call–Silverman dynamical canonical heights for polynomials of degree `d ≥ 2` over an algebraic function field of one variable `F / k` (`TauCeti.IsFunctionField k F`), together with:

1. Exact degree scaling, uniform proximity to `Height.logHeight₁`, and (when `k` is finite) the Northcott characterization of preperiodicity via `Dynamics.singlePreperiodicSet`.
2. Rationality `ĥ_{F/k, f}(x) ∈ ℚ` over an arbitrary constant field `k` via the local ultrametric escape radius at each place `P : TauCeti.Place k F`.
3. A minimal-polynomial coefficient height bound across finite extensions `F / L` of algebraic function fields over `k`.
4. A concrete `[Nontrivial]` witness on `RatFunc (ZMod 2)` for `f = X ^ 2 + X` at `RatFunc.X`.

**Main declarations**

- `TauCeti.IsFunctionField.canonicalHeight`, `TauCeti.IsFunctionField.canonicalHeight_def`, `TauCeti.IsFunctionField.isQuasiScalingHeight_logHeight₁`, `TauCeti.IsFunctionField.canonicalHeight_eval`, `TauCeti.IsFunctionField.canonicalHeight_iterate`, `TauCeti.IsFunctionField.exists_pos_abs_canonicalHeight_sub_logHeight₁_le`, `TauCeti.IsFunctionField.canonicalHeight_nonneg`, `TauCeti.IsFunctionField.tendsto_canonicalHeight`, `TauCeti.IsFunctionField.tendstoUniformly_canonicalHeight`, `TauCeti.IsFunctionField.eq_canonicalHeight_iff`, `TauCeti.IsFunctionField.northcott_canonicalHeight`, `TauCeti.IsFunctionField.canonicalHeight_eq_zero_of_mem_singlePreperiodicSet`, `TauCeti.IsFunctionField.canonicalHeight_eq_zero_iff_mem_singlePreperiodicSet`, `TauCeti.IsFunctionField.canonicalHeight_pos_of_notMem_singlePreperiodicSet`: Call–Silverman dynamical canonical height API on algebraic function fields.
- `TauCeti.IsFunctionField.exists_rat_canonicalHeight_eq`, `TauCeti.IsFunctionField.exists_nonneg_rat_canonicalHeight_eq`: rationality of `canonicalHeight` over any constant field `k`.
- `TauCeti.IsFunctionField.logHeight1_minpoly_coeff_le`: height bound for coefficients of `minpoly L x` in a finite extension `F / L` of function fields.
- `TauCeti.IsFunctionField.canonicalHeight_ratFunc_zmod_two_witness`: concrete witness `ĥ(RatFunc.X) = 1` for `f = X ^ 2 + X` over `RatFunc (ZMod 2)`.

**Literature-linked results**

- *theorem, close match* — Exact degree scaling, bounded difference from Weil height, preperiodicity characterization over finite constant fields, and rationality via local ultrametric escape radii. (18 declarations; Call & Silverman 1993; Bombieri & Gubler 2001)

**Sources**: [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Call & Silverman 1993](https://openalex.org/W173819425), *Canonical heights on varieties with morphisms*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*


### Laurent Polynomial Projective Height, Lenstra's Gap Theorem, and Liouville Evaluation Bounds

`PaperLib.NumberTheory.Height.LaurentGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/LaurentGap.lean) · 73 public theorems · 6 definitions · 1,465 lines

Flags: 1 formalization caveat

Field evaluation and absolute projective Weil height of Laurent polynomials, Lenstra's exponent-gap vanishing criterion at nonzero algebraic numbers of infinite multiplicative order, and Waldschmidt's Liouville lower bound for nonzero complex algebraic evaluations of integer polynomials together with fixed-height sharpness witnesses.

**Main declarations**

- `LaurentPolynomial.evalField`, `LaurentPolynomial.evalField_def`, `LaurentPolynomial.evalField_mul`, `LaurentPolynomial.evalField_toLaurent`, `LaurentPolynomial.evalField_map_toLaurent_eq_aeval`: evaluation of `f : F[T;T⁻¹]` at arbitrary field elements `β : F`, agreeing with `Polynomial.eval` on `Polynomial.toLaurent` and preserving products when `β ≠ 0`.
- `LaurentPolynomial.absProjectiveHeight`, `LaurentPolynomial.absProjectiveHeight_def`, `LaurentPolynomial.absProjectiveHeight_mul_T`, `LaurentPolynomial.absProjectiveHeight_C_mul`, `LaurentPolynomial.absProjectiveHeight_toLaurent`, `LaurentPolynomial.absProjectiveHeight_map_intCast_le`: absolute projective Weil height of a Laurent polynomial over a characteristic-zero field, invariant under monomial shifts `T m`, nonzero algebraic scalars, and field embeddings.
- `LaurentPolynomial.evalField_eq_zero_of_gap_mul`, `LaurentPolynomial.evalField_eq_zero_of_gap`, `LaurentPolynomial.exists_isOfFinOrder_evalField_eq_zero_ne_zero`, `LaurentPolynomial.exists_gap_eq_evalField_eq_zero_ne_zero`: Lenstra's multiplicative and logarithmic Laurent polynomial gap theorems, together with root-of-unity and threshold-equality sharpness counterexamples over `ℚ`.
- `Polynomial.l1Length`, `Polynomial.cast_l1Length`, `Polynomial.norm_aeval_ge_of_ne_zero`, `Polynomial.norm_aeval_gt_inv_mahler_pow_of_one_lt_norm`: integer polynomial coefficient length and Waldschmidt's sharp Liouville lower bounds in terms of the Mahler measure `NumberField.absMulHeight₁ β ^ (minpoly ℚ β).natDegree`.
- `Polynomial.fixedHeightFourPoly`, `Polynomial.fixedHeightFourRealRoot`, `Polynomial.fixedHeightFourAlg`, `Polynomial.absMulHeight₁_fixedHeightFourAlg`, `Polynomial.not_exists_height_only_liouville_lower_bound`: explicit algebraic family `β_n ∈ ℂ` with constant Weil height `NumberField.absMulHeight₁ β_n = 4` and `‖β_n‖ < (1 / 2) ^ (n - 1)`, proving that no function of `absMulHeight₁ β` alone can replace `absMulHeight₁ β ^ D` in Liouville evaluation lower bounds.

**Literature-linked results**

- *theorem, close match* — Invariance properties of Laurent projective height, Lenstra's exponent-gap vanishing theorem at non-torsion algebraic points, and Waldschmidt's Liouville lower bound for nonzero algebraic polynomial evaluations. (73 declarations; Lenstra 1999; Waldschmidt 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Lenstra 1999](https://doi.org/10.1515/9783110285581.277), *On the factorization of lacunary polynomials*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*


### Lehmer's Height Conjecture

`PaperLib.NumberTheory.Height.LehmerConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/LehmerConjecture.lean) · 11 public theorems · 2 definitions · 288 lines

Flags: states conjecture(s)

Canonical formalization of D. H. Lehmer's 1933 conjecture on the lower bound for the Mahler measure (equivalently, the absolute logarithmic Weil height) of nonzero algebraic numbers that are not roots of unity.

**Main declarations**

- `NumberField.LehmerConjectureOn`: Lehmer's lower-bound property restricted to a subset `S : Set F` of a characteristic-zero field `F`.
- `NumberField.LehmerConjecture`: Lehmer's conjecture for all elements of a characteristic-zero field `F`.
- `NumberField.lehmerConjectureOn_def`, `NumberField.lehmerConjecture_def`, `NumberField.lehmerConjecture_iff_lehmerConjectureOn_univ`, `NumberField.LehmerConjecture.lehmerConjectureOn`, `NumberField.LehmerConjectureOn.mono`, `NumberField.LehmerConjectureOn.union`, `NumberField.lehmerConjectureOn_empty`: unfolding identities and structural closure properties.
- `NumberField.lehmerConjectureOn_of_le_mul_absLogHeight₁`, `NumberField.lehmerConjectureOn_of_tendsto_mul_absLogHeight₁`: Northcott reductions showing that `LehmerConjectureOn S` holds whenever `deg(α) * absLogHeight₁ α` admits a positive lower bound above some degree threshold (in particular, when it grows unboundedly with `deg(α)`) on nonzero non-torsion algebraic elements in `S`.
- `NumberField.log_two_le_natDegree_mul_absLogHeight₁_of_not_isIntegral`, `NumberField.lehmerConjectureOn_not_isIntegral`: quantitative `Real.log 2` lower bound and unconditional proof of Lehmer's lower bound on non-integral algebraic numbers (`¬IsIntegral ℤ α`) with constant `Real.log 2 / 2`.
- `NumberField.log_two_le_absLogHeight₁_ratCast`, `NumberField.lehmerConjectureOn_range_ratCast`, `NumberField.lehmerConjecture_rat`: quantitative `Real.log 2` lower bound and unconditional proof of Lehmer's lower bound on rational elements in any characteristic-zero field `F` and for `F = ℚ`.

**Literature-linked results**

- *conjecture, exact match* — Subset-restricted formulation of Lehmer's positive lower-bound conjecture on deg(alpha) * h(alpha) for nonzero non-torsion algebraic numbers. (1 declaration; Lehmer 1933; Dobrowolski 1979; Voutier 1996)
- *conjecture, exact match* — Lehmer's open conjecture asserting a uniform positive constant C > 0 with C / deg(alpha) &lt; h(alpha) for all nonzero non-torsion algebraic elements of a characteristic-zero field. (1 declaration; Lehmer 1933; Dobrowolski 1979; Voutier 1996)
- *theorem, close match* — Equivalence with the universal subset formulation, monotonicity and union closure, Northcott asymptotic reduction, and unconditional proofs for non-integral algebraic numbers and rational scalars. (11 declarations; Lehmer 1933; Dobrowolski 1979; Northcott 1949)

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Prime-Splitting and Local-Degree Criteria for the Northcott Property

`PaperLib.NumberTheory.Height.LocalDegreeNorthcott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/LocalDegreeNorthcott.lean) · 16 public theorems · 2 definitions · 1,299 lines

This module establishes the Bombieri–Zannier prime-splitting and bounded-local-degree criteria for the Northcott property of the absolute logarithmic Weil height `NumberField.absLogHeight₁` on infinite algebraic extensions of `ℚ`.

**Main declarations**

- `NumberField.IsTotallySplitPrime`: predicate stating that a natural prime `p` splits completely in a finite extension `K / ℚ`, i.e., `p` is prime and `𝓞 K` has `[K : ℚ]` prime ideals above `(p)`.
- `NumberField.isTotallySplitPrime_iff_forall_ramificationIdx_and_inertiaDeg` and `NumberField.isTotallySplitPrime_iff_forall_absNorm`: characterizations via trivial ramification index and inertia degree (or prime absolute norm) at all height-one primes above `p`.
- `NumberField.IsTotallySplitPrime.of_algebra`, `NumberField.IsTotallySplitPrime.sup`, and `NumberField.isTotallySplitPrime_of_le_iSup`: persistence of complete splitting along subextensions, binary composita, and finite subextensions of arbitrary joins.
- `NumberField.sum_log_div_ramification_inertia_le_of_absLogHeight₁_le`: quantitative degree-independent Bombieri–Zannier upper bound on `∑ ℓ ∈ T, Real.log ℓ / (e ℓ * (ℓ ^ f ℓ + 1))` from a finite set of bounded-height elements.
- `NumberField.northcott_absLogHeight₁_of_not_summable_local_degree`: Bombieri–Zannier bounded local-degree criterion for `Northcott (NumberField.absLogHeight₁ (K := F))`.
- `NumberField.northcott_absLogHeight₁_of_not_summable_totallySplit` and `NumberField.northcott_absLogHeight₁_iSup_of_not_summable_totallySplit`: specializations to completely split primes in an algebraic extension or a compositum of number fields.
- `NumberField.exists_not_summable_totallySplit_rat` and `NumberField.not_northcott_absLogHeight₁_algebraicClosure`: concrete positive witness on `ℚ` and sharpness counterexample on `AlgebraicClosure ℚ`.

**Literature-linked results**

- *theorem, exact match* — Compositum stability of completely split primes, Bombieri-Zannier bounded-local-degree and prime-splitting criteria for the Northcott property, and failure on algebraically closed fields. (16 declarations; Bombieri & Zannier 2001; Widmer 2009; Northcott 1949)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Bombieri & Zannier 2001](https://openalex.org/W2727819443), *A note on heights in certain infinite extensions of Q*; [Widmer 2009](https://doi.org/10.1007/s00605-009-0162-7), *On certain infinite extensions of the rationals with Northcott property*; [Amoroso & Dvornicich 2000](https://doi.org/10.1006/jnth.1999.2451), *A Lower Bound for the Height in Abelian Extensions*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Polynomial Root Separation, Mahler's Inequality, and Lehmer's Mahler Measure Conjecture

`PaperLib.NumberTheory.Height.MahlerSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/MahlerSeparation.lean) · 31 public theorems · 3 definitions · 784 lines

Flags: 2 formalization caveats · states conjecture(s)

This module defines the Euclidean root separation `Polynomial.rootSeparation` and the absolute root separation `Polynomial.absRootSeparation` of a complex polynomial `f : ℂ[X]` on top of `Polynomial.mahlerMeasure` and `Polynomial.discr`, proves their basic invariance and extremality properties, establishes Mahler's strict root-separation lower bound over `ℂ[X]` and `ℤ[X]` together with the discriminant upper bound on `Polynomial.rootSeparation`, and states Lehmer's Mahler measure conjecture `Polynomial.LehmerMahlerConjecture` alongside its equivalence to the monic formulation.

**Main declarations**

- `Polynomial.rootSeparation`, `Polynomial.rootSeparation_def`, `Polynomial.absRootSeparation`, `Polynomial.absRootSeparation_def`.
- `Polynomial.rootSeparation_zero`, `Polynomial.rootSeparation_C`, `Polynomial.rootSeparation_C_mul`, `Polynomial.rootSeparation_neg`, `Polynomial.rootSeparation_comp_neg`, `Polynomial.rootSeparation_nonneg`, `Polynomial.rootSeparation_eq_zero_of_ncard_le_one`, `Polynomial.rootSeparation_pos_iff`, `Polynomial.Separable.rootSeparation_pos`, `Polynomial.rootSeparation_le_norm_sub`, `Polynomial.exists_isRoot_norm_sub_eq_rootSeparation`, `Polynomial.le_rootSeparation_iff`, `Polynomial.Monic.rootSeparation_le_two_mul_mahlerMeasure`.
- `Polynomial.absRootSeparation_zero`, `Polynomial.absRootSeparation_C`, `Polynomial.absRootSeparation_C_mul`, `Polynomial.absRootSeparation_nonneg`, `Polynomial.absRootSeparation_le_abs_norm_sub_norm`, `Polynomial.exists_isRoot_abs_norm_sub_eq_absRootSeparation`, `Polynomial.absRootSeparation_le_rootSeparation_of_injOn_norm`.
- `Polynomial.Separable.rootSeparation_pow_le_norm_discr`, `Polynomial.Monic.rootSeparation_le_rpow_mahlerMeasure_two_div`, `Polynomial.Separable.mahler_lower_bound_rootSeparation`, `Polynomial.mahler_lower_bound_rootSeparation_int`, `Polynomial.rootSeparation_X_sq_sub_one`, `Polynomial.mahler_lower_bound_X_sq_sub_one`.
- `Polynomial.LehmerMahlerConjecture`, `Polynomial.lehmerMahlerConjecture_def`, `Polynomial.lehmerMahlerConjecture_iff`, `Polynomial.lehmerMahlerConjecture_iff_monic`.

**Literature-linked results**

- *conjecture, exact match* — Lehmer's open Mahler-measure conjecture for non-cyclotomic integer polynomials. (1 declaration; Lehmer 1933; Dobrowolski 1979)
- *theorem, exact match* — Scale and symmetry invariances of root separation, Mahler's discriminant root-separation lower bound over C[X] and Z[X], and monic reduction of Lehmer's Mahler measure conjecture. (31 declarations; Mahler 1964; Lehmer 1933; Waldschmidt 2000)

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Mahler 1964](https://doi.org/10.1307/mmj/1028999140), *An inequality for the discriminant of a polynomial.*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*


### Coordinate Function-Field Heights and Northcott's Property

`PaperLib.NumberTheory.Height.MultivariateFunctionField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/MultivariateFunctionField.lean) · 32 public theorems · 6 definitions · 1,468 lines

Coordinate-wise one-variable function-field structures and Weil heights on multivariate rational function fields `FractionRing (MvPolynomial (Fin t) k)` and their finite extensions, together with transcendence-basis extraction and Northcott finiteness for finitely generated fields of positive transcendence degree over a finite field.

**Main declarations**

- `TauCeti.IsFunctionField.logHeight1_algEquiv`, `TauCeti.IsFunctionField.logHeight1_equivOfRingEquiv`, `TauCeti.IsFunctionField.logHeight1_algebraMap_finite`, `TauCeti.IsFunctionField.logHeight1_minpoly_coeff_le_of_finite`: transport, degree scaling, and minimal-polynomial coefficient height bounds for finite extensions of function fields.
- `Height.coordBaseField`, `Height.isFunctionField_coordBaseField`, `Height.coordRatFuncEquiv`: complementary coordinate base subfields and univariate rational function field identifications of `FractionRing (MvPolynomial (Fin t) k)`.
- `Height.coordLogHeight₁`, `Height.totalLogHeight₁`, `Height.totalLogHeight₁_def`, `Height.totalLogHeight₁_nonneg`, `Height.coordLogHeight₁_le_totalLogHeight₁`, `Height.coordLogHeight₁_div_eq_max_degreeOf`, `Height.exists_coprime_mvPolynomial_deg_le_of_totalLogHeight₁_le`, `Height.northcott_totalLogHeight₁`: coordinate Weil heights, coprime degree bounds, and Northcott finiteness over finite fields.
- `Height.exists_algIndep_finiteDimensional_of_fg`, `Height.northcott_sum_logHeight₁_of_finiteDimensional_mvRatFunc`, `Height.exists_northcott_sum_logHeight₁_of_fg`: finite transcendence-basis extraction and Northcott's property for finite extensions of multivariate rational function fields and arbitrary finitely generated transcendental extensions of finite fields.

**Literature-linked results**

- *theorem, close match* — Finite-extension scaling of function-field Weil heights, minimal-polynomial coefficient bounds, coprime multivariate degree bounds, and Northcott finiteness over finite constant fields. (32 declarations; Bombieri & Gubler 2001; Hindry & Silverman 2000; Northcott 1949)

**Sources**: [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Northcott Numbers, Ascending-Chain Liminf, and Bounded-Degree Northcott Finiteness

`PaperLib.NumberTheory.Height.NorthcottNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/NorthcottNumber.lean) · 90 public theorems · 9 definitions · 1,353 lines

This file develops the general set-theoretic formalism of Northcott numbers, Northcott properties, and Bogomolov properties for real-valued height functions on subsets of an arbitrary type, proves the Pazuki–Technau–Widmer ascending-chain `liminf` formula for unions of Northcott sets, and establishes the Dvornicich–Zannier bounded-degree Northcott theorem in both scalar and projective form over subfields of algebraic extensions of `ℚ`.

**Main declarations**

- `Height.heightBall`, `Height.heightZeroSet`, `Height.northcottNumber`, `Height.northcottNumber_eq_iInf`: strict sublevel balls `B(S, 𝔥, C)`, zero-height sets `Z(S, 𝔥)`, and the `ENNReal`-valued Northcott number `Nor(S, 𝔥)`.
- `Height.HasNorthcottSetProperty`, `Height.hasNorthcottSetProperty_iff_forall_pos_finite`, `Height.hasNorthcottSetProperty_iff_forall_finite_le`, `Height.hasNorthcottSetProperty_iff_northcott`: the `𝔥`-Northcott property `Nor(S, 𝔥) = ⊤` and its equivalences with finite open height balls, finite closed height balls, and `Northcott`.
- `Height.HasBogomolovSetProperty`, `Height.hasBogomolovSetProperty_iff_exists_pos_le`, `Height.HasNorthcottSetProperty.hasBogomolovSetProperty`: the `𝔥`-Bogomolov property `0 < Nor(S \ Z(S, 𝔥), 𝔥)`, its uniform positive gap characterization for nonnegative heights, and the implication `𝔥`-(N) `⇒` `𝔥`-(B).
- `Height.northcottNumber_anti`, `Height.northcottNumber_mono_height`, `Height.ofReal_le_northcottNumber_iff`, `Height.northcottNumber_le_ofReal_iff`, `Height.northcottNumber_le_ofReal_of_tendsto_of_infinite_range`, `Height.northcottNumber_le_ofReal_of_tendsto_of_injective`, `Height.northcottNumber_diff_finite`, `Height.northcottNumber_union_finite`, `Height.northcottNumber_const_mul`: monotonicity, two-sided threshold criteria, sequential upper bounds, finite-modification invariance, and positive constant scaling for `northcottNumber`.
- `Height.northcottNumber_iUnion_eq_liminf`, `Height.iInf_ofReal_diff_eq_ofReal_sInf`, `Height.northcottNumber_iUnion_eq_liminf_ofReal_sInf`, `Height.ofReal_le_northcottNumber_iUnion_of_eventually`, `Height.northcottNumber_iUnion_le_ofReal_of_frequently`: the Pazuki–Technau–Widmer `liminf` formula for ascending chains of Northcott sets, its real `sInf` form for strictly increasing chains, and asymptotic lower/upper bound corollaries.
- `Height.projRatioField`, `Height.projDeg`, `Projectivization.relDeg`, `Height.boundedDegreeSet`, `Height.hasNorthcottSetProperty_boundedDegreeSet`, `Height.hasNorthcottSetProperty_relDeg_le`, `Height.hasNorthcottSetProperty_coe_of_finiteDimensional`, `Height.northcottNumber_univ_rat`, `Height.northcottNumber_univ_algebraicClosure_rat`: intrinsic projective ratio fields and relative degrees, bounded-degree sets `L^(N)`, the Dvornicich–Zannier scalar and projective bounded-degree Northcott theorems, number-field instances, and concrete Northcott-number evaluations `Nor(ℚ, h) = ⊤` and `Nor(ℚ̄, h) = 0`.

**Literature-linked results**

- *theorem, close match* — Monotonicity and ascending-chain liminf laws for Northcott numbers, implication from the Northcott to the Bogomolov property, and scalar and projective bounded-degree Northcott finiteness. (90 declarations; Widmer 2009; Amoroso & Dvornicich 2000; Northcott 1949)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Widmer 2009](https://doi.org/10.1007/s00605-009-0162-7), *On certain infinite extensions of the rationals with Northcott property*; [Amoroso & Dvornicich 2000](https://doi.org/10.1006/jnth.1999.2451), *A Lower Bound for the Height in Abelian Extensions*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### The Northcott Property, Relative Extensions, and the Bombieri–Zannier Question

`PaperLib.NumberTheory.Height.NorthcottProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/NorthcottProperty.lean) · 36 public theorems · 5 definitions · 1,288 lines

Flags: states conjecture(s)

This module develops the general theory of the Northcott property (**Property (N)**) for subsets and algebraic extensions of $\mathbb{Q}$, extending `TauCeti.NumberTheory.Height.Absolute` and `PaperLib.NumberTheory.DiophantineApproximation.ProjHilbertVeronese.Basic`:

1. `Field.HasPropertyN`: Bombieri–Zannier's Property (N) for any subset $S$ of algebraic numbers in a field $F$ of characteristic zero, bridged to `Northcott`, `Filter.Tendsto`, `Filter.liminf`, and `IntermediateField` / `Subfield` subextensions.
2. `Projectivization.algAbsMulHeight`: absolute multiplicative Weil height on projective spaces $\mathbb{P}^n(F)$ over arbitrary algebraic extensions $F / \mathbb{Q}$, extending `Projectivization.absMulHeight` from number fields and establishing Northcott's equivalence between $\mathbb{P}^n(F)$ ($n \ge 1$) and $n = 1$ (equivalently scalar `Field.HasPropertyN`).
3. Northcott's bounded-degree theorem (`Field.hasPropertyN_bounded_degree_rat`), the construction of an infinite quadratic tower over $\mathbb{Q}$ with Property (N) (`IntermediateField.exists_infinite_hasPropertyN`), and Dvornicich–Zannier's relative Northcott theorem (`Field.hasPropertyN_bounded_degree_over`) together with invariance under finite extensions (`Field.hasPropertyN_of_finiteDimensional`) over algebraic extensions of $\mathbb{Q}$.
4. `Field.BombieriZannierQuestionFor` and `Field.BombieriZannierQuestion`: the canonical `Prop` predicates formalizing Bombieri–Zannier's open question on whether $K^{(d)}$ (and $\mathbb{Q}^{(d)}$) satisfy Property (N) for algebraic $K / \mathbb{Q}$, accompanied by positive (`ℚ`) and negative (`IsAlgClosed`) witnesses.

**Main declarations**

- `Field.HasPropertyN`, `Field.hasPropertyN_def`, `Field.hasPropertyN_iff`, `Field.hasPropertyN_iff_forall`, `Field.HasPropertyN.isAlgebraic_of_mem`, `Field.HasPropertyN.finite_le`, `Field.HasPropertyN.subset`, `Field.hasPropertyN_univ_iff_northcott`, `Field.hasPropertyN_univ_iff_tendsto`, `Field.hasPropertyN_univ_iff_liminf_eq_top`, `Field.hasPropertyN_intermediateField_iff`, `Field.hasPropertyN_numberField`: Property (N) and its order/filter characterizations.
- `Projectivization.algAbsMulHeight`, `Projectivization.algAbsMulHeight_mk`, `Projectivization.algAbsMulHeight_eq_absMulHeight`, `Field.northcott_1950_numberField`, `Field.hasPropertyN_univ_iff_projectivization_fin_two`, `Field.hasPropertyN_univ_iff_forall_projectivization`: projective absolute height and Northcott's $\mathbb{P}^n \leftrightarrow n = 1$ equivalence.
- `Field.hasPropertyN_bounded_degree_rat`, `IntermediateField.exists_quadratic_extension_absMulHeight₁_gt`, `IntermediateField.exists_infinite_hasPropertyN`: Northcott's bounded-degree theorem and infinite quadratic Property (N) tower.
- `Field.hasPropertyN_bounded_degree_over`, `Field.hasPropertyN_of_finiteDimensional`: Dvornicich–Zannier's relative Northcott theorem and preservation under finite extensions.
- `Field.BombieriZannierQuestionFor`, `Field.BombieriZannierQuestion`, `Field.hasPropertyN_rat_witness`, `Field.not_hasPropertyN_of_isAlgClosed`: Bombieri–Zannier's open question and positive/negative witnesses.
- * (`\label{sec:height-northcott-property}`):
- Northcott (1950), *An inequality in the theory of arithmetic on algebraic varieties*, Proc. Cambridge Philos. Soc. 46, Theorem 1.
- Bombieri and Zannier (2001), *A note on heights in certain infinite extensions of $\mathbb{Q}$*, Atti Accad. Naz. Lincei (9) Mat. Appl. 12, 5–14, Definition 1 and Problem 1.
- Dvornicich and Zannier (2008), *On the properties of Northcott and of Narkiewicz for fields of algebraic numbers*, Funct. Approx. Comment. Math. 39, 163–173.
- Bombieri and Gubler (2006), *Heights in Diophantine Geometry*, Theorem 1.6.8.

**Literature-linked results**

- *conjecture, exact match* — Parameterized Bombieri-Zannier open question asking whether the compositum K^(d) of extensions of degree at most d over a characteristic-zero base field K satisfies Northcott's Property (N). (1 declaration; Bombieri & Zannier 2001; Widmer 2009)
- *conjecture, exact match* — Bombieri and Zannier's open question asking whether the compositum Q^(d) of all number fields of degree at most d >= 3 satisfies Northcott's Property (N). (1 declaration; Bombieri & Zannier 2001; Widmer 2009)
- *theorem, close match* — Equivalence of scalar and projective Northcott properties, Northcott's bounded-degree theorem, infinite quadratic Northcott towers, relative bounded-degree invariance, and base-case witnesses for the Bombieri-Zannier question. (36 declarations; Bombieri & Zannier 2001; Northcott 1949; Widmer 2009; Amoroso & Dvornicich 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Bombieri & Zannier 2001](https://openalex.org/W2727819443), *A note on heights in certain infinite extensions of Q*; [Widmer 2009](https://doi.org/10.1007/s00605-009-0162-7), *On certain infinite extensions of the rationals with Northcott property*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*; [Amoroso & Dvornicich 2000](https://doi.org/10.1006/jnth.1999.2451), *A Lower Bound for the Height in Abelian Extensions*


### Polynomial Evaluation and Algebraic-Extension Weil Height Bounds

`PaperLib.NumberTheory.Height.PolyEval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/PolyEval.lean) · 55 public theorems · 15 definitions · 1,043 lines

Flags: 2 formalization caveats

Arithmetic Weil height inequalities for algebraic scalars, explicit bivariate homogeneous Nullstellensatz cofactors and relative univariate evaluation bounds over fields with admissible absolute values, and uniform algebraic-extension Weil height bounds for homogeneous polynomial systems, univariate polynomials, finite polynomial families, and equal-degree `Fin m` tuples over number fields.

**Main declarations**

- `NumberField.absMulHeight₁_neg`, `NumberField.absLogHeight₁_neg`, `NumberField.absMulHeight₁_mul_le`, `NumberField.absLogHeight₁_mul_le`, `NumberField.absMulHeight₁_add_le`, `NumberField.absLogHeight₁_add_le`, `NumberField.absMulHeight₁_sub_le`, `NumberField.absLogHeight₁_sub_le`, `NumberField.absMulHeight₁_mul_le_of_isAlgebraic`, `NumberField.absLogHeight₁_mul_le_of_isAlgebraic`, `NumberField.absMulHeight₁_add_le_of_isAlgebraic`, `NumberField.absLogHeight₁_add_le_of_isAlgebraic`, `NumberField.absMulHeight₁_sub_le_of_isAlgebraic`, `NumberField.absLogHeight₁_sub_le_of_isAlgebraic`, `NumberField.absLogHeight₁_finsetSum_le`, `NumberField.exists_not_isAlgebraic_absLogHeight₁_add_gt`: scalar height arithmetic and a `RatFunc ℚ` sharpness counterexample showing `IsAlgebraic ℚ` cannot be dropped.
- `NumberField.linearHeightConst`, `NumberField.linearHeightConst_def`, `NumberField.linearHeightConst_pos`, `NumberField.abs_absLogHeight₁_aeval_sub_le_of_natDegree_eq_one`, `NumberField.abs_absLogHeight₁_eval_sub_le_of_natDegree_eq_one`, `NumberField.exists_pos_abs_absLogHeight₁_aeval_sub_le_of_natDegree_eq_one`: linear polynomial Weil height invariance over arbitrary extensions.
- `Polynomial.homogenizeCofactorZero`, `Polynomial.homogenizeCofactorOne`, `Polynomial.toTupleMvPolynomialCofactor`, `Polynomial.isHomogeneous_homogenizeCofactorZero`, `Polynomial.isHomogeneous_homogenizeCofactorOne`, `Polynomial.homogenizeCofactor_mul_add`, `Polynomial.isHomogeneous_toTupleMvPolynomialCofactor`, `Polynomial.sum_toTupleMvPolynomialCofactor_mul`, `Height.logHeight₁_eval_le`, `Height.exists_logHeight₁_eval_ge`, `Height.exists_pos_abs_logHeight₁_eval_sub_le`: explicit bivariate Nullstellensatz cofactors on `Polynomial.homogenize` / `Polynomial.toTupleMvPolynomial` and relative evaluation height bounds.
- `NumberField.mvPolyHeightConst`, `NumberField.mvPolyTwoSidedConst`, `NumberField.log_absoluteProjectiveTupleHeight_aeval_le`, `NumberField.abs_log_absoluteProjectiveTupleHeight_aeval_sub_le`: uniform bounds on `TauCeti.absoluteProjectiveTupleHeight` of homogeneous polynomial images over all extensions.
- `NumberField.polyHeightConst`, `NumberField.finsetPolyHeightConst`, `NumberField.abs_absLogHeight₁_aeval_sub_le`, `NumberField.abs_absLogHeight₁_eval_sub_le`, `NumberField.abs_absLogHeight₁_aeval_sub_le_finsetPolyHeightConst`, `NumberField.tuplePolyHeightConst`, `NumberField.abs_absoluteLogHeightAff_aeval_sub_le`: uniform algebraic-extension bounds for univariate polynomials, finite polynomial sets, and equal-degree `Fin m` tuples, with `[Nontrivial]` witnesses over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Scalar Weil height arithmetic inequalities and two-sided height bounds under univariate, homogeneous multivariate, and tuple polynomial evaluations over number fields. (55 declarations; Bombieri & Gubler 2001; Hindry & Silverman 2000; Lang 1983; Northcott 1949)

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Counting Primitive and Irreducible Integer Polynomials by Height

`PaperLib.NumberTheory.Height.PrimitivePolyCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/PrimitivePolyCount.lean) · 22 public theorems · 8 definitions · 1,270 lines

This module provides exact combinatorial counts and analytic bounds for integer polynomials of prescribed degree and naive height, together with the Arno–Robinson–Wheeler criterion characterizing when the leading coefficient of the primitive minimal polynomial of an algebraic number equals its algebraic denominator.

**Main Definitions**

- `Height.intPolyOfDegHeight`: integer polynomials of degree `d`, positive leading coefficient, and coefficients bounded in absolute value by `H`.
- `Height.primPolyOfDegHeight`, `Height.irredPolyOfDegHeight`: primitive and irreducible subsets.
- `Height.arnoPolyCond`: the Arno–Robinson–Wheeler divisibility condition on the top two coefficients of an integer polynomial.
- `Height.arnoPrimPolyOfDegHeight`, `Height.arnoIrredPolyOfDegHeight`: subsets satisfying `Height.arnoPolyCond`.

**Main Results**

- `Height.card_intPolyOfDegHeight` and `Height.card_filter_dvd_intPolyOfDegHeight`: exact counts with and without coefficient divisibility constraints.
- `Height.leadingCoeff_primitiveMinpoly_eq_natDenominator_iff`: the Arno–Robinson–Wheeler characterization of algebraic numbers whose denominator equals the leading coefficient of their primitive minimal polynomial.
- `Height.ncard_algSetOfDegHeight_eq` and `Height.ncard_arnoSetOfDegHeight_eq`: exact `d`-to-`1` root-counting bijections in `AlgebraicClosure ℚ`.
- `Height.card_reduciblePoly_le`, `Height.tendsto_reduciblePoly_div_pow_zero`, and `Height.tendsto_arnoReduciblePoly_div_pow_zero`: Mahler-measure dyadic bounds showing that reducible primitive polynomials of degree `d ≥ 2` have negligible density `o(H^(d + 1))`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Exact lattice box counts with divisibility conditions and the Arno-Robinson-Wheeler characterization of when primitive minimal-polynomial leading coefficients equal algebraic denominators. (22 declarations; Arno, Robinson & Wheeler 1996; Schanuel 1979; Northcott 1949)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Arno, Robinson & Wheeler 1996](https://doi.org/10.1006/jnth.1996.0049), *On Denominators of Algebraic Numbers and Integer Polynomials*; [Schanuel 1979](https://doi.org/10.24033/bsmf.1905), *Heights in number fields*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Segre, Veronese, and Homogeneous Morphism Heights on Projective Space

`PaperLib.NumberTheory.Height.ProjectiveMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/ProjectiveMorphism.lean) · 61 public theorems · 5 definitions · 906 lines

This file develops the height machine for Segre embeddings, Veronese embeddings, projective linear maps, and base-point-free homogeneous polynomial morphisms on finite-dimensional projective spaces `ℙ K (ι → K)` over fields equipped with admissible absolute values (`Height.AdmissibleAbsValues K`), together with absolute projective tuple counterparts in characteristic zero and Call–Silverman dynamical canonical heights for homogeneous projective endomorphisms of degree `d ≥ 2`.

**Main declarations**

- `Projectivization.segre`, `Projectivization.segrePi`, `Projectivization.mulHeight_segre`, `Projectivization.mulHeight_segrePi`, `TauCeti.absoluteProjectiveTupleHeight_fun_mul_eq`, `Projectivization.fun_mul_ne_zero`, `Projectivization.fun_prod_ne_zero`: Segre embeddings, injectivity, and exact multiplicative/logarithmic height identities.
- `Height.mulHeight_veroneseMonomials`, `Projectivization.mulHeight_veronese`, `TauCeti.absoluteProjectiveTupleHeight_veroneseMonomials`: exact degree-`d` Veronese height scaling, including transcendental coordinates in characteristic zero.
- `Projectivization.mulHeight_map_le`, `Projectivization.abs_logHeight_map_linearEquiv_sub_le`, `Projectivization.sumDiffLinearEquiv`, `Projectivization.mulHeight_map_sumDiffLinearEquiv_ne`: bi-Lipschitz height bounds for projective linear maps and a non-invariance witness over `ℚ`.
- `MvPolynomial.IsBasePointFreeHomogeneous`, `Projectivization.homogEvalMap`, `Projectivization.abs_logHeight_homogEvalMap_sub_le`, `MvPolynomial.exists_homogeneous_sum_mul_eq_X_pow_iff`: Weil's homogeneous morphism bounds and Hilbert's Nullstellensatz criterion.
- `Projectivization.canonicalHomogHeight`, `Projectivization.eq_canonicalHomogHeight_iff`, `Projectivization.northcott_canonicalHomogHeight`, `Projectivization.canonicalHomogHeight_eq_zero_iff_exists_iterate_eq`: dynamical canonical height for homogeneous endomorphisms of degree `d ≥ 2`, Northcott transfer, and preperiodicity.

**Literature-linked results**

- *theorem, close match* — Exact Segre and Veronese projective height identities, bi-Lipschitz height bounds for projective morphisms, and Call-Silverman canonical height properties on projective space. (61 declarations; Hindry & Silverman 2000; Silverman 2007; Call & Silverman 1993; Northcott 1949)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Call & Silverman 1993](https://openalex.org/W173819425), *Canonical heights on varieties with morphisms*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*


### Coordinate Ratio Bounds, Northcott Finiteness, and Unit-Tuple Projective Heights

`PaperLib.NumberTheory.Height.ProjectiveNorthcott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/ProjectiveNorthcott.lean) · 24 public theorems · 0 definitions · 339 lines

This module develops explicit coordinate-ratio height bounds, normalized affine representatives, Northcott finiteness theorems, and number-field place and unit reductions for the projective multiplicative and logarithmic heights `Projectivization.mulHeight` and `Projectivization.logHeight` on finite-dimensional coordinate projective spaces `Projectivization K (ι → K)`.

**Main declarations**

- `Projectivization.mulHeight₁_div_le_mulHeight`, `Projectivization.logHeight₁_div_le_logHeight`, `Projectivization.mulHeight₁_rep_div_le_mulHeight`, `Projectivization.logHeight₁_rep_div_le_logHeight`: coordinate-ratio scalar height bounds in terms of projective multiplicative and logarithmic heights.
- `Projectivization.exists_rep_apply_eq_one_and_mulHeight₁_le`, `Projectivization.exists_rep_apply_eq_one_and_logHeight₁_le`: existence of a representative normalized to `1` at a coordinate with all coordinate heights bounded by the projective height.
- `Projectivization.finite_setOf_mulHeight_le`, `Projectivization.finite_setOf_logHeight_le`, `Projectivization.exists_min_mulHeight`, `Projectivization.exists_min_logHeight`: Northcott sublevel-set finiteness and minimal-height point existence on `Projectivization K (ι → K)`.
- `NumberField.finite_projectivization_mulHeight_le`, `NumberField.finite_projectivization_logHeight_le`, `NumberField.finite_projectivization_fin_mulHeight_le`, `NumberField.finite_projectivization_fin_logHeight_le`: unconditional Northcott finiteness for projective spaces over number fields.
- `NumberField.projectivization_mulHeight_eq`, `NumberField.projectivization_logHeight_eq`, `NumberField.FinitePlace.apply_unit_eq_one`, `NumberField.units_coe_tuple_ne_zero`, `NumberField.mulHeight_units_eq_prod_infinitePlace`, `NumberField.projectivization_mulHeight_units_eq_prod_infinitePlace`, `NumberField.projectivization_logHeight_units_eq_sum_infinitePlace`: place expansion of projective height over number fields and reduction to archimedean places for unit coordinates.
- `Projectivization.mulHeight_mk_one_one_rat`, `Projectivization.setOf_mulHeight_lt_one_eq_empty_rat`, `Projectivization.nonempty_and_finite_setOf_mulHeight_le_two_rat`: concrete witnesses and lower-bound sharpness on `Projectivization ℚ (Fin 2 → ℚ)`.

**Literature-linked results**

- *theorem, close match* — Affine coordinate-ratio height bounds, unit-entry normalization, projective Northcott finiteness and minimum attainment, and archimedean product formulas for algebraic unit tuples. (24 declarations; Northcott 1949; Hindry & Silverman 2000; Lang 1983)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Northcott 1949](https://doi.org/10.1017/s0305004100025202), *An inequality in the theory of arithmetic on algebraic varieties*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*


### Silverman's Relative Discriminant Inequality

`PaperLib.NumberTheory.Height.RelativeSilverman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/RelativeSilverman.lean) · 32 public theorems · 0 definitions · 1,173 lines

This module establishes the absolute-norm tower calculus for the relative discriminant ideal `TauCeti.relDiscr (𝓞 K) (𝓞 L)` across towers of algebraic number fields together with Silverman's relative discriminant inequality (Silverman, *Lower bounds for height functions*, Duke Math. J. 51 (1984), no. 2, 395–403) bounding the normalized logarithmic relative discriminant from above—and correspondingly bounding the absolute logarithmic Weil height of field generators from below—for simple extensions, subfields generated inside an arbitrary characteristic-zero ambient extension, and extensions generated by arbitrary finite tuples.

**Main declarations**

- `NumberField.absNorm_relDiscr_eq_absNorm_differentIdeal`, `NumberField.absNorm_relDiscr_pos`, `NumberField.absNorm_relDiscr_self`, `NumberField.absNorm_relDiscr_int`, `NumberField.absNorm_relDiscr_rat`, `NumberField.absNorm_relDiscr_tower`, `NumberField.relRootDiscr_tower`, `NumberField.log_relRootDiscr`, `NumberField.log_absNorm_relDiscr_div_finrank_nonneg`, `NumberField.log_absNorm_relDiscr_div_finrank_tower`, `NumberField.absNorm_relDiscr_congr`, `NumberField.relRootDiscr_congr`: absolute-norm identities, multiplicative and logarithmic tower formulas, and $K$-algebra isomorphism invariance for `TauCeti.relDiscr (𝓞 K) (𝓞 L)` and `NumberField.relRootDiscr K L`.
- `NumberField.absNorm_relDiscr_le_silverman_simple`, `NumberField.relRootDiscr_le_silverman_simple`, `NumberField.log_absNorm_relDiscr_div_finrank_le_silverman_simple`, `NumberField.silverman_lower_bound_absLogHeight₁_of_adjoin_eq_top`, `NumberField.silverman_lower_bound_absLogHeight₁_of_adjoin_eq_top'`: Silverman's relative discriminant upper bounds and generator height lower bounds for simple extensions $L = K(a)$.
- `NumberField.finiteDimensional_rat_of_finrank_pos`, `NumberField.numberField_of_finrank_pos`, `NumberField.finiteDimensional_rat_adjoin_of_isAlgebraic`, `NumberField.numberField_adjoin_of_isAlgebraic`, `NumberField.numberField_adjoin_of_isIntegral_rat`, `NumberField.log_absNorm_relDiscr_div_finrank_adjoin_le_silverman`, `NumberField.silverman_lower_bound_absLogHeight₁_adjoin`: automatic `FiniteDimensional ℚ` and `NumberField` constructors and Silverman bounds for $K(a) \subseteq \Omega$ in an arbitrary extension field $\Omega / K$.
- `NumberField.log_absNorm_relDiscr_div_finrank_le_silverman_tuple`, `NumberField.relRootDiscr_le_silverman_tuple`, `NumberField.log_absNorm_relDiscr_div_finrank_le_silverman_affine`, `NumberField.silverman_lower_bound_absoluteLogHeightAff`, `NumberField.silverman_lower_bound_absoluteLogHeightAff_adjoin`: Silverman's inequality for arbitrary finite generating tuples via `TauCeti.absoluteProjectiveTupleHeight` and `Fin n` generating tuples via `TauCeti.absoluteLogHeightAff`.
- `NumberField.silverman_eq_rat_witness`, `NumberField.silverman_eq_cyclotomicField_four_witness`, `NumberField.silverman_pos_lower_bound_goldenRatio_witness`: concrete sharpness and positivity witnesses on $\mathbb{Q}$, $\mathbb{Q}(i)$, and $\mathbb{Q}(\sqrt{5}) \subseteq \mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Multiplicative tower formula for absolute norms of relative discriminants and Silverman's relative-discriminant lower bound on the Weil height of field and tuple generators. (32 declarations; Silverman 1984; Hindry & Silverman 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Silverman 1984](https://doi.org/10.1215/s0012-7094-84-05118-4), *Lower bounds for height functions*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*


### Mahler's Discriminant, Resultant, and Root-Separation Inequalities

`PaperLib.NumberTheory.Height.Resultant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/Resultant.lean) · 23 public theorems · 0 definitions · 940 lines

Hadamard's determinant inequality in row and column $\ell^2$ form over $\mathbb{C}$, weighted and differenced Vandermonde–Hadamard bounds, Mahler's 1964 discriminant inequality and conjugate root separation, the polynomial $\ell^2$ coefficient norm with its Sylvester–Hadamard resultant bound, Mahler-measure resultant bounds, and universal separation of distinct algebraic complex numbers.

**Main declarations**

- `Matrix.norm_det_le_prod_col_l2`, `Matrix.norm_det_le_prod_row_l2`, `Matrix.norm_det_sq_le_prod_row_sum_sq`: Hadamard's determinant inequality over $\mathbb{C}$.
- `Matrix.prod_norm_sub_le_vandermonde_hadamard`, `Matrix.prod_norm_sub_sq_le_vandermonde_hadamard`, `Matrix.three_mul_max_sq_mul_prod_norm_sub_sq_le`, `Matrix.sqrt_three_mul_max_mul_prod_norm_sub_le`: Vandermonde–Hadamard inequalities.
- `Polynomial.norm_discr_le_natDegree_pow_mul_mahlerMeasure_pow`, `Polynomial.three_mul_norm_discr_mul_max_sq_le`, `Polynomial.mahler_root_separation_of_int`, `Polynomial.mahler_root_separation_of_int_unweighted`, `TauCeti.mahler_conjugate_separation_absMulHeight₁`: Mahler's discriminant and root separation.
- `Polynomial.l2Norm`, `Polynomial.mahlerMeasure_le_l2Norm`, `Polynomial.norm_resultant_le_l2Norm_pow`, `Polynomial.norm_resultant_eq_prod_roots_sub`, `Polynomial.norm_resultant_le_two_pow_mul_mahlerMeasure_pow`, `Polynomial.norm_resultant_mul_max_le_mahlerMeasure_pow_mul_norm_sub`: resultant bounds.
- `TauCeti.norm_sub_ge_of_minpoly_ne`, `TauCeti.norm_sub_ge_absMulHeight₁_of_minpoly_ne`, `TauCeti.mahler_nonconjugate_rhs_eq_absMulHeight₁`, `TauCeti.norm_sub_ge_min_of_isAlgebraic_ne`, `TauCeti.norm_sub_ge_of_isAlgebraic_ne`: algebraic number separation, with sharpness witnesses `Polynomial.norm_discr_X_sq_sub_one_eq_mahler_bound` and `Polynomial.norm_resultant_X_sub_one_X_add_one_eq_mahler_bound`.

**Literature-linked results**

- *theorem, exact match* — Row and column l2 Hadamard inequalities, Vandermonde-Hadamard bounds, Mahler's discriminant and root-separation inequalities, and Sylvester-Hadamard resultant bounds. (23 declarations; Mahler 1964; Bombieri & Gubler 2001)

**Sources**: [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Mahler 1964](https://doi.org/10.1307/mmj/1028999140), *An inequality for the discriminant of a polynomial.*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*


### Silverman's Discriminant Height Lower Bound

`PaperLib.NumberTheory.Height.Silverman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/Silverman.lean) · 6 public theorems · 0 definitions · 594 lines

This module formalizes Silverman's fundamental lower bound on the absolute multiplicative Weil height of a primitive generator of a number field extension $K / F$ in terms of the relative discriminant $\mathfrak{d}_{K/F}$ (`NumberField.silverman_absMulHeight₁_ge`) and the simplified universal form covering the trivial case $[K : F] = 1$ (`NumberField.half_mul_rpow_absNorm_relDiscr_le_absMulHeight₁`).

**Main declarations**

- `NumberField.silverman_absMulHeight₁_ge`, `NumberField.silverman_absMulHeight₁_ge_of_notMem_range`, `NumberField.silverman_absMulHeight₁_ge_adjoin`: Silverman's discriminant height lower bound for primitive generators of number field extensions of degree $d \ge 2$.
- `NumberField.half_mul_rpow_absNorm_relDiscr_le_absMulHeight₁`, `NumberField.half_mul_rpow_absNorm_relDiscr_le_absMulHeight₁_adjoin`: simplified Silverman inequality valid for all finite extensions $K / F$ (including $d = 1$).
- `NumberField.silverman_cyclotomicField_four_witness`: concrete `[Nontrivial]` witness on $\mathbb{Q}(i)$ over $\mathbb{Q}$ verifying sharpness of Silverman's bound.
- *:
- `\label{lem:height-silverman}` (Silverman, *Duke Math. J.* 51 (1984), Theorem 2; Roy–Thunder): `NumberField.silverman_absMulHeight₁_ge`, `NumberField.silverman_absMulHeight₁_ge_of_notMem_range`, `NumberField.silverman_absMulHeight₁_ge_adjoin`.
- `\label{prop:height-silverman-simplified}`: `NumberField.half_mul_rpow_absNorm_relDiscr_le_absMulHeight₁`, `NumberField.half_mul_rpow_absNorm_relDiscr_le_absMulHeight₁_adjoin`.
- `\label{prop:height-silverman-witness}`: `NumberField.silverman_cyclotomicField_four_witness`.

**Literature-linked results**

- *theorem, exact match* — Silverman's lower bound on the absolute multiplicative Weil height of a primitive generator of a number field extension in terms of the relative discriminant norm. (6 declarations; Silverman 1984; Hindry & Silverman 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lang 1983](https://doi.org/10.1007/978-1-4757-1810-2), *Fundamentals of Diophantine Geometry*; [Silverman 1984](https://doi.org/10.1215/s0012-7094-84-05118-4), *Lower bounds for height functions*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*


### Silverman's Relative Discriminant and Weil Height Inequality

`PaperLib.NumberTheory.Height.SilvermanDiscriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/SilvermanDiscriminant.lean) · 8 public theorems · 1 definitions · 1,238 lines

This module proves Silverman's upper bound on the absolute ideal norm of the relative discriminant ideal $\mathfrak{d}_{E/F}$ of a finite extension $E / F$ of algebraic number fields in terms of the absolute multiplicative and logarithmic Weil heights of any primitive generator $\alpha$ of $E$ over $F$, under standard Lean axioms.

**Main declarations**

- `NumberField.absNorm_relDiscr_le_absMulHeight₁_pow`: Silverman's relative discriminant bound $\mathrm{N}(\mathfrak{d}_{E/F}) \le (2 H(\alpha)^2)^{[E:\mathbb{Q}]([E:F]-1)}$ for $F(\alpha) = E$.
- `NumberField.absNorm_relDiscr_le_absMulHeight₁_pow_of_adjoin`: variant under `Algebra.adjoin F {α} = ⊤`.
- `NumberField.abs_discr_le_absMulHeight₁_pow`: specialization to $F = \mathbb{Q}$ bounding the absolute discriminant $|\Delta_E| \le (2 H(\alpha)^2)^{[E:\mathbb{Q}]([E:\mathbb{Q}]-1)}$.
- `NumberField.rpow_absNorm_relDiscr_le_two_mul_sq_absMulHeight₁`: normalized root bound $\mathrm{N}(\mathfrak{d}_{E/F})^{1/([E:\mathbb{Q}][E:F])} \le 2 H(\alpha)^2$.
- `NumberField.rpow_absNorm_relDiscr_le_exp_absLogHeight₁`, `NumberField.rpow_absNorm_relDiscr_le_exp_absLogHeight₁_of_adjoin`: Widmer's logarithmic-height bound $\mathrm{N}(\mathfrak{d}_{E/F})^{1/([E:\mathbb{Q}][E:F])} \le 2 \exp(2 h(\alpha))$.
- `NumberField.absNorm_relDiscr_rat_eq_silverman_bound`, `NumberField.absNorm_relDiscr_cyclotomicField_four_eq_silverman_bound`: concrete non-vacuity and sharpness witnesses over $\mathbb{Q}$ and $\mathbb{Q}(i)$.

**Literature-linked results**

- *theorem, exact match* — Silverman's upper bound on relative discriminant norms in terms of generator Weil height, Widmer's normalized root-discriminant corollary, and sharpness on Q(i). (8 declarations; Silverman 1984; Widmer 2009)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Silverman 1984](https://doi.org/10.1215/s0012-7094-84-05118-4), *Lower bounds for height functions*; [Widmer 2009](https://doi.org/10.1007/s00605-009-0162-7), *On certain infinite extensions of the rationals with Northcott property*


### Hyperplane Covering, Projective Counting, and Relative-Height Curve Bounds

`PaperLib.NumberTheory.Height.SubspaceCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/SubspaceCovering.lean) · 27 public theorems · 3 definitions · 1,469 lines

This module develops quantitative projective subspace and point-counting infrastructure over arbitrary number fields `K` under standard Lean axioms, built on `Mathlib`, `TauCeti`, and `PaperLib` height and Siegel-lemma machinery:

1. **Projective subspace loci and hyperplane duality (`Projectivization`)**: `Projectivization.subspaceLocus` associates to any subspace `W ≤ V` its projective locus `{p : ℙ K V | p.rep ∈ W}` with representative-independent API, and `Projectivization.dualHyperplaneEquiv` gives the canonical height-preserving bijection between `ℙ K (Fin (n + 1) → K)` and `n`-dimensional hyperplanes in `Fin (n + 1) → K` via `Submodule.euclideanDual`.
2. **Schmidt's Hyperplane Covering Theorem (`NumberField`)**: applying Bombieri–Vaaler subspace Siegel's lemma (`NumberField.exists_ne_zero_mem_mulHeight_rpow_le_subspaceHeight`) to the orthogonal complement of `p ∈ ℙ K (Fin (n + 1) → K)` yields a hyperplane `H` containing `p` with `H.relativeSubspaceHeight ≤ C_{K,n} * p.mulHeight ^ (1 / n)` (in particular, planes in `ℙ³(K)` of height `≪_K p.mulHeight ^ (1 / 3)`).
3. **Schanuel Upper Bound, Balanced Integral Representatives, and Dual Hyperplane Counting (`NumberField.RingOfIntegers`, `NumberField`)**: lattice counting in the Minkowski mixed box bounds algebraic integers of house `≤ R` by `C * R ^ [K : ℚ]`; class-group finiteness and Dirichlet unit balancing yield balanced integral representatives of projective tuples, proving Schanuel's upper bound `#{p ∈ ℙⁿ(K) | H_K(p) ≤ B} ≤ C * B ^ (n + 1)`, the dual hyperplane count `≪_K T ^ (n + 1)`, and the `O_K(B ^ (4 / 3))` covering of bounded-height points in `ℙ³(K)` by planes of height `≪_K B ^ (1 / 3)`.
4. **Quadratic Lower Bound on Projective Lines (`NumberField`)**: combining an explicit `ℤ`-basis lower bound on bounded-house algebraic integers, the balanced-representative fiber bound `O_K(B / H_K(p))`, and dyadic summation against Schanuel's upper bound proves `c * B ^ 2 ≤ #{p ∈ ℙ¹(K) | H_K(p) ≤ B}` over every number field `K`, and bi-Lipschitz height transport transfers this bound to every projective line `subspaceLocus L`.
5. **Paredes–Sasyk Relative-Height Curve Point Counting (`NumberField`)**: rescaling `NumberField.curve_point_counting_of_brunebarbeMaculan` from absolute height to relative height `H_K(p)` yields `#{p ∈ V(I)(K) | H_K(p) ≤ B} ≤ C * B ^ (2 / e + ε)` for every curve of degree `e`, and `≤ C * B ^ (1 + ε)` when `e ≥ 2`.
6. **Concrete `[Nontrivial]` witnesses over `ℚ`**: explicit coordinate and height-`2` hyperplanes in `ℚ^4`.

**Main declarations**

- `Projectivization.subspaceLocus`, `Projectivization.subspaceLocus_def`, `Projectivization.mem_subspaceLocus_iff`, `Projectivization.mem_subspaceLocus_mk_iff`, `Projectivization.subspaceLocus_mono`, `Projectivization.subspaceLocus_bot`, `Projectivization.subspaceLocus_top`, `Projectivization.subspaceLocus_inf`, `Projectivization.dualHyperplaneEquiv`, `Projectivization.dualHyperplaneEquiv_apply`, `Projectivization.dualHyperplaneEquiv_mk`, `Projectivization.mem_dualHyperplaneEquiv_iff`, `Projectivization.relativeSubspaceHeight_dualHyperplaneEquiv`.
- `NumberField.exists_hyperplane_mem_relativeSubspaceHeight_le`, `NumberField.exists_plane_mem_relativeSubspaceHeight_le`.
- `NumberField.RingOfIntegers.finite_house_le`, `NumberField.RingOfIntegers.exists_ncard_house_le_bound`, `NumberField.exists_balanced_integral_rep`, `NumberField.exists_ncard_proj_mulHeight_le_bound`, `NumberField.exists_ncard_hyperplane_relativeSubspaceHeight_le_bound`, `NumberField.exists_plane_covering_card_le_rpow_four_div_three`.
- `NumberField.exists_sq_le_ncard_projLine_mulHeight`, `NumberField.exists_sq_le_ncard_subspaceLocus_line`.
- `NumberField.curve_point_counting_mulHeight`, `NumberField.curve_point_counting_mulHeight_of_two_le`.
- `Projectivization.relativeSubspaceHeight_coordHyperplane_rat`, `Projectivization.mem_subspaceLocus_coordHyperplane_rat`, `Projectivization.notMem_subspaceLocus_coordHyperplane_rat`, `Projectivization.relativeSubspaceHeight_dualHyperplane_one_two_rat`.

**Literature-linked results**

- *theorem, exact match* — Schmidt's hyperplane covering bound via Bombieri-Vaaler subspace Siegel's lemma, balanced integral representatives, and Schanuel's upper bound for projective points and dual hyperplanes of bounded height. (27 declarations; Schmidt 1967; Bombieri & Vaaler 1983; Schanuel 1979; Hindry & Silverman 2000)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Schmidt 1967](https://doi.org/10.2307/1970352), *On Heights of Algebraic Subspaces and Diophantine Approximations*; [Bombieri & Vaaler 1983](https://doi.org/10.1007/bf01393823), *On Siegel's lemma*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry: An Introduction*; [Schanuel 1979](https://doi.org/10.24033/bsmf.1905), *Heights in number fields*


### Voutier's Effective Lower Bound on the Mahler Measure and Weil Height

`PaperLib.NumberTheory.Height.Voutier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Height/Voutier.lean) · 16 public theorems · 18 definitions · 1,464 lines

Flags: 1 formalization caveat

For an algebraic number $x$ of degree $d = [\mathbb{Q}(x) : \mathbb{Q}] \ge 3$ over $\mathbb{Q}$ that is not a root of unity, Voutier (1996) strengthened Dobrowolski's quantitative Lehmer bound to the completely explicit inequality $$\log M(x) > \frac{1}{4} \left(\frac{\log \log d}{\log d}\right)^3,$$ where $M(x)$ is the Mahler measure of the primitive minimal polynomial of $x$ over $\mathbb{Z}$. Because $\frac{1}{4} (\log \log 2 / \log 2)^3 < 0 < \log M(x)$ in degree $d = 2$ as well, the same lower bound holds uniformly for all degrees $d \ge 2$. Dividing by $d$ via $\log M(x) = d \cdot h(x)$ yields the corresponding effective lower bound for the absolute logarithmic Weil height $h(x)$, and evaluating on complex roots transfers the inequality to monic irreducible non-cyclotomic polynomials in $\mathbb{Z}[X]$.

**Main declarations**

- `NumberField.voutierBound`, `NumberField.voutierBound_def`, `NumberField.voutierBound_zero`, `NumberField.voutierBound_one`, `NumberField.voutierBound_two_neg`, `NumberField.voutierBound_pos`, `NumberField.voutierBound_le_inv_four_mul_exp_three`: the explicit Voutier lower-bound expression $\mathrm{voutierBound}(d) = \frac{1}{4} (\log \log d / \log d)^3$, its sign for $d = 2$ and $d \ge 3$, and its global upper bound $1 / (4 e^3)$.
- `NumberField.voutier_log_mahlerMeasure_gt_of_two_le_leadingCoeff`, `NumberField.voutier_log_mahlerMeasure_gt_of_natDegree_eq_two`: elementary special cases for non-monic algebraic numbers ($a_0 \ge 2$) and quadratic algebraic numbers ($d = 2$).
- `NumberField.exists_rootOfUnity_log_mahlerMeasure_lt_voutierBound`: hypothesis-sharpness witness showing that a primitive $5$-th root of unity $\zeta_5 \in \mathbb{C}$ satisfies $d = 4 \ge 3$ and $\log M(\zeta_5) = 0 < \mathrm{voutierBound}(4)$.
- `NumberField.voutier_log_mahlerMeasure_gt`: Corollary 2 of Voutier (1996) for algebraic elements of degree $d \ge 3$ over $\mathbb{Q}$ in any characteristic-zero field, proved unconditionally under standard Lean axioms.
- `NumberField.voutier_log_mahlerMeasure_gt_of_two_le`, `NumberField.voutier_mahlerMeasure_gt_exp`, `NumberField.voutier_absLogHeight₁_gt`, `NumberField.voutier_absMulHeight₁_gt_exp`, `NumberField.voutier_int_poly_log_mahlerMeasure_gt`, `NumberField.voutier_int_poly_log_mahlerMeasure_gt_of_irreducible_map_rat`: consequences for all degrees $d \ge 2$, absolute logarithmic and multiplicative Weil heights, and monic irreducible non-cyclotomic integer polynomials.

**Literature-linked results**

- *theorem, exact match* — Voutier's effective lower bound log M(x) > (1 / 4) * (log log d / log d)^3 for algebraic non-roots-of-unity of degree d >= 3. (1 declaration; Voutier 1996; Dobrowolski 1979)
- *theorem, close match* — Consequences of Voutier's Mahler-measure bound across all degrees d >= 2 for multiplicative Mahler measure, absolute logarithmic and multiplicative Weil heights, and monic irreducible non-cyclotomic integer polynomials. (6 declarations; Voutier 1996; Dobrowolski 1979)
- *theorem, close match* — Elementary positivity and global upper bounds for Voutier's bound, unconditional non-monic and quadratic base cases, and fifth-root-of-unity sharpness. (9 declarations; Voutier 1996; Dobrowolski 1979; Lehmer 1933)

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Everest & Ward 1999](https://doi.org/10.1007/978-1-4471-3898-3), *Heights of Polynomials and Entropy in Algebraic Dynamics*; [Voutier 1996](https://doi.org/10.4064/aa-74-1-81-95), *An effective lower bound for the height of algebraic numbers*; [Dobrowolski 1979](https://doi.org/10.4064/aa-34-4-391-401), *On a question of Lehmer and the number of irreducible factors of a polynomial*; [Lehmer 1933](https://doi.org/10.2307/1968172), *Factorization of Certain Cyclotomic Functions*


