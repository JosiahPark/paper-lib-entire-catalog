# Automorphic Form

Area `PaperLib.NumberTheory.AutomorphicForm` of DeepMind's PaperLib: 14 modules, 760 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BernsteinCenter` | 54 | Bernstein Centers, Jacquet–Emerton Fiber Adjunction, and Fredholm Polynomials |
| `CubicSchur` | 27 | Cubic Schur Polynomials: Duality, Weyl Dimension, Norm Bounds, and Newton Sums |
| `CubicSchurCore` | 50 | Cubic Schur Polynomials: Core Combinatorics, Bialternant, and Pieri Rule |
| `EigenvarietyChart` | 82 | Rank-2 Torus Weights, Partial Algebraic Shifts, Companion Reflections, and Breuil's Slope Bound |
| `GL3Hecke` | 41 | $\mathrm{GL}_3$ Hecke Splitting, Finite Euler Factors, and Eisenstein Rankin–Selberg Identities |
| `GL3Kloosterman` | 33 | $\mathrm{GL}_3$ Kloosterman Sums, Structural Reductions, and Reciprocal Zeta Bounds |
| `GL3Newform` | 55 | Spherical $\mathrm{GL}_3$ Cuspidal Newforms, induced $\mathrm{GL}_2$ Forms, and Oldforms |
| `NewvectorFiltration` | 55 | Local Newvector Filtrations, Compact-Subgroup Averaging, and Exponential Laurent Algebras |
| `RankinSelbergEmbedding` | 82 | Rankin–Selberg Embeddings, Weyl Conjugation, and Mirabolic Congruence Subgroups |
| `RankinSelbergSchur` | 72 | Rankin–Selberg Schur Combinatorics over Dedekind Domains |
| `SatakeTrace` | 108 | Iwahori–Hecke Projectors, Satake Polynomials, and Petersson–Kuznetsov Traces |
| `SpectralZeroDensity` | 46 | $\mathrm{GL}_3$ Spectral Coordinates, Localized Test Functions, and Zero-Density Estimates |
| `TripleDirichletCard` | 49 | Even Primitive Dirichlet Finite Order and the Level-$1600$ Triple Quadratic Witness |
| `ZetaLineBound` | 6 | Reciprocal Riemann Zeta Bounds on the Edge of the Critical Strip |

### Bernstein Centers, Jacquet–Emerton Fiber Adjunction, and Fredholm Polynomials

`PaperLib.NumberTheory.AutomorphicForm.BernsteinCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/BernsteinCenter.lean) · 54 public theorems · 13 definitions · 698 lines

Algebraic foundations for cuspidal Bernstein centers, Jacquet–Emerton fiber Hom-spaces, ideal-power torsion submodules, and Fredholm polynomials:

- **Unramified twist stabilizers and Bernstein components**: $\mathrm{Stab}_U(\pi) = U \cap \mathrm{Stab}_G(\pi)$, `AutomorphicForm.IsBernsteinComponent`, constancy of stabilizers across Bernstein components over commutative $G$, and `AutomorphicForm.IsCentralCharEquivariant`;
- **Cuspidal Bernstein subalgebras**: `AutomorphicForm.laurentSubalgebraOfAddSubgroup` $E[L] \le E[M]$, `AutomorphicForm.cuspidalBernsteinSubalgebra` $E[m_0\mathbb{Z}] \le E[\mathbb{Z}]$, `AutomorphicForm.cuspidalBernsteinAlgEquiv`, and primitive-root scaling invariance via `AutomorphicForm.laurentScaleEnd`;
- **Jacquet–Emerton fiber adjunction**: the $E$-linear fiber isomorphism `AutomorphicForm.jacquetEmertonFiberEquiv` (built on `Submodule.torsionBySet`, `Ideal.primaryComponent`, and `Ideal.quotientLinearMapEquivTorsionBySet`);
- **Fredholm polynomials**: `AutomorphicForm.IsFredholmPolynomial` ($P(0) \in S^\times$), multiplicative closure, `AutomorphicForm.fredholmPolyProd`, and explicit root units `AutomorphicForm.IsFredholmPolynomial.unitOfAevalEqZero` and `AutomorphicForm.IsFredholmPolynomial.rootUnit`.

**Main declarations**

- `AutomorphicForm.unramifiedTwistStabilizer`, `AutomorphicForm.IsBernsteinComponent`, `AutomorphicForm.IsCentralCharEquivariant`, `AutomorphicForm.IsBernsteinComponent.stabilizer_eq`, `AutomorphicForm.IsBernsteinComponent.unramifiedTwistStabilizer_eq`, `AutomorphicForm.IsCentralCharEquivariant.stabilizer_le_ker_pow`
- `AutomorphicForm.laurentSubalgebraOfAddSubgroup`, `AutomorphicForm.cuspidalBernsteinSubalgebra`, `AutomorphicForm.cuspidalBernsteinHom`, `AutomorphicForm.cuspidalBernsteinAlgEquiv`, `AutomorphicForm.laurentScaleEnd`, `AutomorphicForm.mem_cuspidalBernsteinSubalgebra_iff_laurentScaleEnd_eq_self`
- `AutomorphicForm.jacquetEmertonFiberEquiv`, `AutomorphicForm.torsionBySet_le_primaryComponent`
- `AutomorphicForm.IsFredholmPolynomial`, `AutomorphicForm.fredholmPolyProd`, `AutomorphicForm.IsFredholmPolynomial.unitOfAevalEqZero`, `AutomorphicForm.IsFredholmPolynomial.rootUnit`, `AutomorphicForm.isUnit_of_aeval_fredholmPolyProd_eq_zero`

**Sources**: [Bernstein & Zelevinsky 1977](https://doi.org/10.24033/asens.1333), *Induced representations of reductive p-adic groups. I*; [Bernstein 1983](https://doi.org/10.1007/bfb0073145), *P-invariant distributions on GL(N) and the classification of unitary representations of GL(N) (Non-archimedean case)*; [Emerton 2006](https://doi.org/10.1016/j.ansens.2006.08.001), *Jacquet modules of locally analytic representations of p-adic reductive groups I. Construction and first properties*; [Zelevinsky 1980](https://doi.org/10.24033/asens.1379), *Induced representations of reductive p-adic groups. II. On irreducible representations of GL(n)*


### Cubic Schur Polynomials: Duality, Weyl Dimension, Norm Bounds, and Newton Sums

`PaperLib.NumberTheory.AutomorphicForm.CubicSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/CubicSchur.lean) · 27 public theorems · 2 definitions · 610 lines

Analytic, duality, dimension, and power-sum theory for three-variable Schur polynomials $s_{(k + l, k, 0)}(\alpha, \beta, \gamma)$ building on `PaperLib.NumberTheory.AutomorphicForm.CubicSchurCore`:

- **Cofactor and unitary duality**: polynomial cofactor duality, multiset invariance, unitary duality over star semirings, and the complex set-equality bridge;
- **Weyl dimension and norm bounds**: exact tableau count $\frac{1}{2}(k + 1)(l + 1)(k + l + 2)$, general norm bound, induced-$\mathrm{GL}_2$ norm bounds (both exact $\alpha\beta = 1, \gamma = 1$ and twisted $\|\alpha\beta\| = 1, \|\gamma\| \le 1$);
- **Cubic power sums and Newton identities**: $p_k(\alpha, \beta, \gamma)$, low-degree and three-term recurrences, bivariate Newton polynomials $P_k(X_0, X_1)$ of total degree $\le k$, and norm bounds.

**Main declarations**

- `AutomorphicForm.cubicSchurEval_cofactor`, `AutomorphicForm.cubicSchurEval_eq_of_multiset_eq`, `AutomorphicForm.cubicSchurEval_star_of_multiset_eq`, `AutomorphicForm.multiset_cofactor_eq_star_of_set_eq_complex`, `AutomorphicForm.cubicSchurEval_star_of_set_eq_complex`
- `AutomorphicForm.two_mul_card_boundedSSYT_cubicYoungDiagram`, `AutomorphicForm.two_mul_cubicSchurEval_one`, `AutomorphicForm.norm_cubicSchurEval_le`, `AutomorphicForm.two_mul_norm_cubicSchurEval_le`, `AutomorphicForm.norm_cubicSchurEval_one_right_le`, `AutomorphicForm.norm_cubicSchurEval_of_norm_mul_eq_one`
- `AutomorphicForm.cubicPowerSum`, `AutomorphicForm.cubicPowerSum_two`, `AutomorphicForm.cubicPowerSum_two_eq_cubicSchurEval`, `AutomorphicForm.cubicPowerSum_add_three`, `AutomorphicForm.cubicPowerSumPoly`, `AutomorphicForm.eval_cubicPowerSumPoly_of_mul_eq_one`, `AutomorphicForm.totalDegree_cubicPowerSumPoly_le`, `AutomorphicForm.norm_cubicPowerSum_le`

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Bump 1984](https://doi.org/10.1007/bfb0100147), *Automorphic Forms on GL(3, ℝ)*


### Cubic Schur Polynomials: Core Combinatorics, Bialternant, and Pieri Rule

`PaperLib.NumberTheory.AutomorphicForm.CubicSchurCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/CubicSchurCore.lean) · 50 public theorems · 6 definitions · 784 lines

Core algebraic and combinatorial infrastructure for three-variable Schur polynomials $s_{(k + l, k, 0)}(\alpha, \beta, \gamma)$ governing unramified and ramified local Hecke eigenvalues on $\mathrm{GL}_3$:

- **Cubic Young diagrams and Schur polynomials**: the shape $(k + l, k, 0)$, the polynomial `AutomorphicForm.cubicSchurPoly` and evaluation `AutomorphicForm.cubicSchurEval`, homogeneity, symmetry, low-degree formulas, and the cubic inverse Euler factor;
- **Jacobi bialternant identity**: `AutomorphicForm.vandermonde3`, `AutomorphicForm.alternant3`, and the division-free bialternant identity over any commutative ring;
- **Full-column shift and ramified reduction**: factoring $(\alpha\beta\gamma)^{n_1}$ for three-row shapes $(n_3, n_2, n_1)$ and reducing $\gamma = 0$ to $(\alpha\beta)^k h_l(\alpha, \beta)$ via `AutomorphicForm.completeSatakePoly`;
- **Pieri multiplication and Hecke powers**: multiplying by $\alpha + \beta + \gamma$, the coefficients `AutomorphicForm.cubicHeckePowerCoeff`, their exact support, mod-$3$ congruence, total weight bound $\le 3^u$, and $(\alpha + \beta + \gamma)^u$ expansion for $\alpha\beta\gamma = 1$.

**Main declarations**

- `AutomorphicForm.cubicYoungDiagram`, `AutomorphicForm.cubicSchurPoly`, `AutomorphicForm.cubicSchurEval`, `AutomorphicForm.vandermonde3`, `AutomorphicForm.alternant3`
- `AutomorphicForm.cubicSchurPoly_mul_alternant`, `AutomorphicForm.cubicSchurEval_mul_vandermonde3`, `AutomorphicForm.prod_one_sub_eq_cubicSchurEval`, `AutomorphicForm.cubicSchurEval_diff_eq_prod_sub`
- `AutomorphicForm.eval_diagramSchurPoly_ofRowLensFin_three`, `AutomorphicForm.cubicSchurEval_zero_right`, `AutomorphicForm.cubicSchurEval_mul_zero_right`
- `AutomorphicForm.cubicSchurPoly_zero_one_mul`, `AutomorphicForm.cubicSchurEval_zero_one_mul`, `AutomorphicForm.cubicHeckePowerCoeff`, `AutomorphicForm.cubicHeckePowerCoeff_ne_zero_iff`, `AutomorphicForm.cubicHeckePowerCoeff_ne_zero_iff_exists`, `AutomorphicForm.sum_cubicHeckePowerCoeff_le`, `AutomorphicForm.pow_add_eq_sum_cubicSchurEval`

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Bump 1984](https://doi.org/10.1007/bfb0100147), *Automorphic Forms on GL(3, ℝ)*


### Rank-2 Torus Weights, Partial Algebraic Shifts, Companion Reflections, and Breuil's Slope Bound

`PaperLib.NumberTheory.AutomorphicForm.EigenvarietyChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/EigenvarietyChart.lean) · 82 public theorems · 16 definitions · 915 lines

This module develops the combinatorial weight and slope infrastructure for rank-2 ($\mathrm{GL}_2$) $p$-adic automorphic eigencurves and eigenvarieties over an embedding index set $\iota$:

- **Rank-2 diagonal torus character weights** (`PaperLib.AutomorphicForm.TorusCharacterWeight`): pairs $(\mathrm{wt}_1, \mathrm{wt}_2) \in (\iota \to R)^2$ with pointwise abelian-group and module structures, total weight $\mathrm{wt}_{\mathrm{tot}}(w, \sigma) = \mathrm{wt}_1(\sigma) + \mathrm{wt}_2(\sigma)$, and relative weight $\mathrm{wt}_{\mathrm{rel}}(w, \sigma) = \mathrm{wt}_1(\sigma) - \mathrm{wt}_2(\sigma)$.
- **Partial algebraic weight shifts and Hodge–Tate pairs** (`PaperLib.AutomorphicForm.partialWeightShift`, `PaperLib.AutomorphicForm.hodgeTateWeightPair`): defined without integer-division truncation over any commutative ring $R$ with $2$ invertible, together with their exact integral parity-compatibility predicate `PaperLib.AutomorphicForm.IsCompatibleParityWeight` ($k_\sigma \equiv w \pmod 2$ on $J$ and $w$ even off $J$) and integral lifts `PaperLib.AutomorphicForm.intPartialWeightShift` and `PaperLib.AutomorphicForm.intHodgeTateWeightPair`.
- **Dominant weights and $S$-companion reflections** (`PaperLib.AutomorphicForm.dominantEmbeddingSet`, `PaperLib.AutomorphicForm.IsDominantWeight`, `PaperLib.AutomorphicForm.companionWeight`, `PaperLib.AutomorphicForm.companionWeightEquiv`): the Weyl dot-action reflection $(\mathrm{wt}_1, \mathrm{wt}_2) \mapsto (\mathrm{wt}_2 - 1, \mathrm{wt}_1 + 1)$ on $S \subseteq \iota$, symmetric-difference composition law, total-weight invariance, and compatibility with $k_\sigma \mapsto 2 - k_\sigma$ on partial algebraic weight shifts.
- **Breuil's numerical $U_\wp$-slope companion-exclusion inequality** (`PaperLib.AutomorphicForm.HasCompanionPoint`, `PaperLib.AutomorphicForm.SatisfiesBreuilSlopeBound`, `PaperLib.AutomorphicForm.not_hasCompanionPoint_of_breuilSlopeBound`): proved over any ordered ring $R$ (such as $\mathbb{Z}$, $\mathbb{Q}$, or $\mathbb{R}$) under standard Lean axioms.

**Main declarations**

- `PaperLib.AutomorphicForm.TorusCharacterWeight`, `PaperLib.AutomorphicForm.TorusCharacterWeight.equivProd`, `PaperLib.AutomorphicForm.TorusCharacterWeight.map`, `PaperLib.AutomorphicForm.TorusCharacterWeight.totalWeight`, `PaperLib.AutomorphicForm.TorusCharacterWeight.relWeight`
- `PaperLib.AutomorphicForm.partialWeightShift`, `PaperLib.AutomorphicForm.hodgeTateWeightPair`, `PaperLib.AutomorphicForm.IsCompatibleParityWeight`, `PaperLib.AutomorphicForm.intPartialWeightShift`, `PaperLib.AutomorphicForm.intHodgeTateWeightPair`
- `PaperLib.AutomorphicForm.dominantEmbeddingSet`, `PaperLib.AutomorphicForm.IsDominantWeight`, `PaperLib.AutomorphicForm.companionWeight`, `PaperLib.AutomorphicForm.companionWeightEquiv`, `PaperLib.AutomorphicForm.companionWeight_symmDiff`, `PaperLib.AutomorphicForm.companionWeight_partialWeightShift_of_subset`
- `PaperLib.AutomorphicForm.HasCompanionPoint`, `PaperLib.AutomorphicForm.SatisfiesBreuilSlopeBound`, `PaperLib.AutomorphicForm.not_hasCompanionPoint_of_breuilSlopeBound`

**Sources**: [Chenevier 2004](https://doi.org/10.1515/crll.2004.031), *Familles p-adiques de formes automorphes pour GLn*; [Emerton 2006](https://doi.org/10.1007/s00222-005-0448-x), *On the interpolation of systems of eigenvalues attached to automorphic Hecke eigenforms*; [Bellaïche & Chenevier 2018](https://doi.org/10.24033/ast.782), *Families of Galois representations and Selmer groups*; [Buzzard 2007](https://doi.org/10.1017/cbo9780511721267.004), *Eigenvarieties*; [Coleman & Mazur 1998](https://doi.org/10.1017/cbo9780511662010.003), *The Eigencurve*


### $\mathrm{GL}_3$ Hecke Splitting, Finite Euler Factors, and Eisenstein Rankin–Selberg Identities

`PaperLib.NumberTheory.AutomorphicForm.GL3Hecke` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/GL3Hecke.lean) · 41 public theorems · 4 definitions · 1,381 lines

General arithmetic and Dirichlet-series theory of $\mathrm{GL}_3$ Hecke splitting coefficients, finite Euler-factor modifications, local cubic Euler recurrences, and the exact $\mathrm{GL}_3 \times \mathrm{GL}_2$ Eisenstein Rankin–Selberg convolution and Ramanujan residue identities:

- **$\mathrm{GL}_3$ Hecke splitting and finite Euler factors**: Möbius-twisted splitting `AutomorphicForm.gl3HeckeSplitting`, finite Euler factor `AutomorphicForm.gl3FiniteEulerFactor`, divisor-sum identity `AutomorphicForm.sum_divisors_moebius_mul_div_cpow_eq_gl3FiniteEulerFactor`, and index-dilation $L$-series factorization `AutomorphicForm.LSeries_gl3HeckeSplitting`;
- **Local cubic Euler recurrence and prime Euler factors**: degree-$3$ polynomial `AutomorphicForm.gl3EulerPoly`, recurrence predicate `AutomorphicForm.HasGL3CubicRecurrence`, unitary Satake bridge `AutomorphicForm.hasGL3CubicRecurrence_gl3HeckeCoeffFromSatake`, non-vacuity witnesses, and prime-coprime restriction `AutomorphicForm.LSeries_coprime_prime_eq_gl3EulerPoly_mul`;
- **$\mathrm{GL}_3 \times \mathrm{GL}_2$ Eisenstein Rankin–Selberg and Ramanujan residue**: local polynomial identity `AutomorphicForm.gl3_gl2_eisenstein_local_poly_identity`, prime-power and global divisor convolutions `AutomorphicForm.gl3_gl2_eisenstein_prime_pow_conv` and `AutomorphicForm.gl3_gl2_eisenstein_conv`, Rankin–Selberg $L$-series product `AutomorphicForm.LSeries_gl3_gl2_eisenstein_rankinSelberg`, and the triple-Dirichlet Ramanujan residue identity `AutomorphicForm.gl3_ramanujan_residue_identity`.

**Main declarations**

- `AutomorphicForm.gl3HeckeSplitting`, `AutomorphicForm.gl3FiniteEulerFactor`, `AutomorphicForm.sum_divisors_moebius_mul_div_cpow_eq_gl3FiniteEulerFactor`, `AutomorphicForm.LSeriesSummable_gl3HeckeSplitting`, `AutomorphicForm.LSeries_gl3HeckeSplitting`
- `AutomorphicForm.gl3EulerPoly`, `AutomorphicForm.HasGL3CubicRecurrence`, `AutomorphicForm.hasGL3CubicRecurrence_gl3HeckeCoeffFromSatake`, `AutomorphicForm.exists_hasGL3CubicRecurrence`, `AutomorphicForm.exists_not_hasGL3CubicRecurrence`, `AutomorphicForm.LSeries_coprime_prime_eq_gl3EulerPoly_mul`
- `AutomorphicForm.gl3_gl2_eisenstein_local_poly_identity`, `AutomorphicForm.gl3_gl2_eisenstein_prime_pow_conv`, `AutomorphicForm.gl3_gl2_eisenstein_conv`, `AutomorphicForm.LSeries_gl3_gl2_eisenstein_rankinSelberg`, `AutomorphicForm.gl3_ramanujan_residue_identity`

**Sources**: [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Bump 1984](https://doi.org/10.1007/bfb0100147), *Automorphic Forms on GL(3, ℝ)*; [Jacquet, Piatetski-Shapiro & Shalika 1979](https://doi.org/10.2307/1971270), *Automorphic Forms on GL(3) I*; [Jacquet, Piatetski-Shapiro & Shalika 1979](https://doi.org/10.2307/1971112), *Automorphic Forms on GL(3) II*


### $\mathrm{GL}_3$ Kloosterman Sums, Structural Reductions, and Reciprocal Zeta Bounds

`PaperLib.NumberTheory.AutomorphicForm.GL3Kloosterman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/GL3Kloosterman.lean) · 33 public theorems · 7 definitions · 1,408 lines

Reusable automorphic analytic infrastructure for $\mathrm{GL}_3$ Kuznetsov trace formulas and Kloosterman sums, re-exporting the reciprocal Riemann zeta line-bound module `PaperLib.NumberTheory.AutomorphicForm.ZetaLineBound`:

- **Additive character and short-Weyl $\mathrm{GL}_3$ Kloosterman sum**: `AutomorphicForm.eExp`, `AutomorphicForm.kloostermanTilde`, trivial bound, exact structural reduction to $\mathrm{GL}_2$ Kloosterman sums (`AutomorphicForm.kloostermanTilde_eq_zero_of_not_dvd` and `AutomorphicForm.kloostermanTilde_eq_mul_sum_kloostermanSum`), unconditional Ramanujan evaluations and Larsen bounds at $D_1 = 1$ and $D_1 = D_2$, Weil square-root saving on prime quotients (`AutomorphicForm.norm_kloostermanTilde_prime_quot_le`), canonical Larsen bound factor and pointwise predicate (`AutomorphicForm.larsenGcdFactor`, `AutomorphicForm.SatisfiesLarsenKloostermanBoundAt`), and Larsen's published $\mathrm{GL}_3$ Kloosterman bound (`AutomorphicForm.larsen_gl3_kloosterman_bound`, `AutomorphicForm.satisfiesLarsenKloostermanBoundAt_of_larsen`);
- **Long-Weyl congruence $\mathrm{GL}_3$ Kloosterman sum**: explicit Bézout witnesses `AutomorphicForm.bezoutY`, `AutomorphicForm.bezoutZ`, `AutomorphicForm.kloostermanLong`, Bézout-choice independence (`AutomorphicForm.bezout_kloostermanLong_wellDefined`), base-case evaluation, trivial bound, and base-case/sharpness verification of the Blomer--Buttcane--Maga pointwise inequality.

**Main definitions**

- Re-exported from `PaperLib.NumberTheory.AutomorphicForm.ZetaLineBound`: `AutomorphicForm.invNormSqZeta`
- `AutomorphicForm.eExp`, `AutomorphicForm.kloostermanTilde`, `AutomorphicForm.larsenGcdFactor`, `AutomorphicForm.SatisfiesLarsenKloostermanBoundAt`
- `AutomorphicForm.bezoutY`, `AutomorphicForm.bezoutZ`, `AutomorphicForm.kloostermanLong`

**Main results**

- Re-exported from `PaperLib.NumberTheory.AutomorphicForm.ZetaLineBound`: `AutomorphicForm.invNormSqZeta_zero`, `AutomorphicForm.invNormSqZeta_nonneg`, `AutomorphicForm.invNormSqZeta_pos_of_ne_zero`, `AutomorphicForm.invNormSqZeta_neg`, `AutomorphicForm.exists_invNormSqZeta_le_rpow`
- `AutomorphicForm.norm_eExp`, `AutomorphicForm.eExp_add`, `AutomorphicForm.eExp_int_eq_one`, `AutomorphicForm.norm_kloostermanTilde_le`, `AutomorphicForm.kloostermanTilde_eq_zero_of_not_dvd`, `AutomorphicForm.kloostermanTilde_eq_mul_sum_kloostermanSum`, `AutomorphicForm.kloostermanTilde_one_left`, `AutomorphicForm.norm_kloostermanTilde_one_left_le`, `AutomorphicForm.kloostermanTilde_self`, `AutomorphicForm.norm_kloostermanTilde_self_le`, `AutomorphicForm.norm_kloostermanTilde_prime_quot_le`
- `AutomorphicForm.satisfiesLarsenKloostermanBoundAt_one_left`, `AutomorphicForm.satisfiesLarsenKloostermanBoundAt_self`, `AutomorphicForm.not_satisfiesLarsenKloostermanBoundAt_half`, `AutomorphicForm.not_larsen_gl3_kloosterman_bound_half`, `AutomorphicForm.larsen_gl3_kloosterman_bound`, `AutomorphicForm.satisfiesLarsenKloostermanBoundAt_of_larsen`
- `AutomorphicForm.bezoutY_mul_add_bezoutZ_mul_modEq`, `AutomorphicForm.bezout_kloostermanLong_wellDefined`, `AutomorphicForm.kloostermanLong_one_one`, `AutomorphicForm.norm_kloostermanLong_le`, `AutomorphicForm.bbm_pointwise_one_one`, `AutomorphicForm.not_bbm_pointwise_half_one_one`

**Sources**: [Bump, Friedberg & Goldfeld 1988](https://doi.org/10.4064/aa-50-1-31-89), *Poincaré series and Kloosterman sums for SL(3, Z)*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Katz 1988](https://doi.org/10.1515/9781400882120), *Gauss Sums, Kloosterman Sums, and Monodromy Groups*; [Smith 1979](https://doi.org/10.1016/0022-314x(79)90006-4), *On n-dimensional Kloosterman sums*


### Spherical $\mathrm{GL}_3$ Cuspidal Newforms, induced $\mathrm{GL}_2$ Forms, and Oldforms

`PaperLib.NumberTheory.AutomorphicForm.GL3Newform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/GL3Newform.lean) · 55 public theorems · 16 definitions · 777 lines

Spherical automorphic newform data, Satake-reconstructed Fourier--Whittaker and log-derivative coefficients, contragredient duality, induced $\mathrm{GL}_2$ Maass newform parameters, and Gram--Schmidt oldform translates:

- **Multiplicative Hecke and log-derivative coefficients**: `AutomorphicForm.gl3HeckeCoeffFromSatake`, `AutomorphicForm.gl3LogDerivCoeffFromSatake`, and `AutomorphicForm.gl3LFunctionCard`;
- **Spherical $\mathrm{GL}_3$ cuspidal newforms and contragredients**: `AutomorphicForm.GL3CuspNewform`, `AutomorphicForm.GL3CuspNewform.contragredient`, unramified and ramified Hecke/log-derivative evaluations, and zero equivalence with completed $L$-functions on $\Re(s) \ge 1/2$;
- **Induced $\mathrm{GL}_2$ Maass newforms, oldforms, and minimal Eisenstein series**: `AutomorphicForm.GL2MaassNewform`, `AutomorphicForm.unorthOldCoeff0`, `AutomorphicForm.unorthOldCoeff1`, `AutomorphicForm.unorthOldCoeff2`, `AutomorphicForm.gramSchmidtOldCoeff`, and `AutomorphicForm.minEisensteinCoeff`.

**Main declarations**

- Satake-reconstructed coefficients and $L$-function card: `AutomorphicForm.gl3HeckeCoeffFromSatake`, `AutomorphicForm.gl3LogDerivCoeffFromSatake`, `AutomorphicForm.gl3LFunctionCard`.
- Spherical $\mathrm{GL}_3$ newforms: `AutomorphicForm.GL3CuspNewform`, `AutomorphicForm.GL3CuspNewform.heckeCoeff`, `AutomorphicForm.GL3CuspNewform.logDerivCoeff`, `AutomorphicForm.GL3CuspNewform.toLFunctionCard`, `AutomorphicForm.GL3CuspNewform.lFunction`, `AutomorphicForm.GL3CuspNewform.contragredient`.
- Induced $\mathrm{GL}_2$ forms, oldforms, and minimal Eisenstein coefficients: `AutomorphicForm.GL2MaassNewform`, `AutomorphicForm.unorthOldCoeff0`, `AutomorphicForm.unorthOldCoeff1`, `AutomorphicForm.unorthOldCoeff2`, `AutomorphicForm.gramSchmidtOldCoeff`, `AutomorphicForm.minEisensteinCoeff`.

**Sources**: [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Blomer 2017](https://doi.org/10.1007/s00208-017-1558-7), *Applications of the Kuznetsov formula on GL(3) II: the level aspect*; [Jacquet, Piatetski-Shapiro & Shalika 1979](https://doi.org/10.2307/1971270), *Automorphic Forms on GL(3) I*; [Jacquet, Piatetski-Shapiro & Shalika 1979](https://doi.org/10.2307/1971112), *Automorphic Forms on GL(3) II*


### Local Newvector Filtrations, Compact-Subgroup Averaging, and Exponential Laurent Algebras

`PaperLib.NumberTheory.AutomorphicForm.NewvectorFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/NewvectorFiltration.lean) · 55 public theorems · 12 definitions · 824 lines

Functional-analytic, representation-theoretic, and harmonic-analytic foundations for local newvector filtrations, compact-subgroup averaging projections, multivariate exponential Laurent polynomial subalgebras, and finite-product additive character orthogonality:

- **Unitary fixed submodules and compact-subgroup averaging**: for a unitary representation $\pi : K \to \mathcal{U}(H)$ on a complex Hilbert space $H$, the fixed-vector subspace $H^S = \{v \in H \mid \forall k \in S,\, \pi(k)v = v\}$ (`AutomorphicForm.fixedSubmodule`) is closed and antitone in $S$. Averaging over $S$ with respect to a left-$S$-invariant measure $\mu$ (`AutomorphicForm.subgroupAvg`) lands in $H^S$, scales $H^S$ by $\mu(S)$, and annihilates $(H^S)^\perp$.
- **Adapted newvector filtrations**: along an antitone subgroup filtration $(K_f)_{f \ge 0}$ with conductor $n_0$ and an adapted Gram–Schmidt basis $(W_j)_{j \ge 0}$ (`AutomorphicForm.IsAdaptedNewvectorBasis`), the averaging projection satisfies the sharp cutoff formula $\int_{K_f} \pi(k) W_j\, d\mu(k) = \mathbf{1}_{j + n_0 \le f}\, \mu(K_f)\, W_j$ (`AutomorphicForm.subgroupAvg_adaptedNewvectorBasis`), together with combinatorial index vanishing, uniqueness at the conductor, and finiteness corollaries.
- **Right-$K$-invariant functional collapse**: via Fréchet–Riesz representation, every $\pi$-invariant continuous linear functional $L : H \to \mathbb{C}$ (`AutomorphicForm.IsInvariantFunctional`) vanishes on $(H^K)^\perp$ and collapses orthonormal expansions over one-dimensional $K$-fixed lines to a single term (`AutomorphicForm.IsInvariantFunctional.tsum_mul_eq_single_of_span_eq`).
- **Exponential Laurent polynomial subalgebra**: $\mathbb{C}[q^{\pm z_1}, \dots, q^{\pm z_r}]$ (`AutomorphicForm.expLaurentSubalgebra`) consists of entire holomorphic functions on $\mathbb{C}^r$ (`AutomorphicForm.differentiable_of_mem_expLaurentSubalgebra`), is closed under coordinate reindexing and finite bilinear sums, and excludes non-holomorphic maps such as $z \mapsto \mathrm{Re}(z_0)$.
- **Product additive character orthogonality**: finite-product character sums and normalized averages over $A^d$ evaluate to indicators of triviality (`AutomorphicForm.sum_prod_addChar_eq_ite`, `AutomorphicForm.avg_prod_addChar_eq_ite`).

**Main declarations**

- **Fixed submodules & subgroup averaging**: `AutomorphicForm.fixedSubmodule`, `AutomorphicForm.isClosed_fixedSubmodule`, `AutomorphicForm.subgroupAvg`, `AutomorphicForm.subgroupAvg_eq_smul_of_mem_fixedSubmodule`, `AutomorphicForm.inv_measureReal_smul_subgroupAvg_of_mem_fixedSubmodule`, `AutomorphicForm.subgroupAvg_mem_fixedSubmodule`, `AutomorphicForm.subgroupAvg_eq_zero_of_mem_orthogonal`.
- **Adapted newvector filtrations**: `AutomorphicForm.IsAdaptedNewvectorBasis`, `AutomorphicForm.subgroupAvg_adaptedNewvectorBasis`, `AutomorphicForm.IsAdaptedNewvectorBasis.subgroupAvg_eq_zero_of_lt_conductor`, `AutomorphicForm.newvector_index_empty_of_gt`, `AutomorphicForm.newvector_index_unique_of_eq`, `AutomorphicForm.newvector_index_finite`.
- **Invariant functionals**: `AutomorphicForm.IsInvariantFunctional`, `AutomorphicForm.IsInvariantFunctional.rieszRep_mem_fixedSubmodule`, `AutomorphicForm.IsInvariantFunctional.eq_zero_of_mem_orthogonal`, `AutomorphicForm.IsInvariantFunctional.eq_zero_of_fixedSubmodule_eq_bot`, `AutomorphicForm.IsInvariantFunctional.tsum_mul_eq_single_of_orthonormal`, `AutomorphicForm.IsInvariantFunctional.tsum_mul_eq_single_of_span_eq`, `AutomorphicForm.IsInvariantFunctional.sum_mul_eq_single_of_span_eq`.
- **Exponential Laurent polynomials**: `AutomorphicForm.expCoord`, `AutomorphicForm.expCoordInv`, `AutomorphicForm.expLaurentSubalgebra`, `AutomorphicForm.differentiable_expCoord`, `AutomorphicForm.differentiable_expCoordInv`, `AutomorphicForm.differentiable_of_mem_expLaurentSubalgebra`, `AutomorphicForm.differentiable_coord_of_mem_expLaurentSubalgebra`, `AutomorphicForm.comp_reindex_mem_expLaurentSubalgebra`, `AutomorphicForm.sum_mul_mem_expLaurentSubalgebra`.
- **Product additive character orthogonality**: `AutomorphicForm.sum_fintype_prod_addChar_eq_ite`, `AutomorphicForm.sum_prod_addChar_eq_ite`, `AutomorphicForm.avg_prod_addChar_eq_ite`, `AutomorphicForm.sum_prod_addChar_mul_inv_eq_ite`.

**Sources**: [Casselman 1973](https://doi.org/10.1007/bf01428197), *On some results of Atkin and Lehner*; [Atkin & Lehner 1970](https://doi.org/10.1007/bf01359701), *Hecke operators on Γ₀(m)*; [Jacquet, Piatetski-Shapiro & Shalika 1979](https://doi.org/10.2307/1971270), *Automorphic Forms on GL(3) I*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*


### Rankin–Selberg Embeddings, Weyl Conjugation, and Mirabolic Congruence Subgroups

`PaperLib.NumberTheory.AutomorphicForm.RankinSelbergEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/RankinSelbergEmbedding.lean) · 82 public theorems · 12 definitions · 1,065 lines

Purely algebraic matrix, group, and congruence-subgroup infrastructure for $\mathrm{GL}_n \hookrightarrow \mathrm{GL}_{n+1}$ Rankin–Selberg embeddings over an arbitrary commutative ring $R$: mirabolic block embeddings, the longest Weyl involution and contragredient Whittaker operator, the last-two Weyl swap $w_{12}$ with its core reciprocity and column-unipotent conjugation identities, the mirabolic congruence subgroup $K_0(I) \le \mathrm{GL}_{n+1}(R)$ with its exact finite-field index, and the bottom-row Iwasawa factorization with valuation split.

**Main declarations**

- `mirabolicEmbed`, `diagLastUnit`, `det_mirabolicEmbed`, `mirabolicEmbed_injective`, `map_mirabolicEmbed`, `det_diagLastUnit`, `map_diagLastUnit`.
- `longestWeylGL`, `glOuterInvolution`, `contragredientWhittaker`, `contragredientWhittaker_involutive`, `superdiagSum_inv`, `longestWeylGL_mul_glOuterInvolution_mem_maxUnipotent`, `superdiagSum_longestWeylGL_mul_glOuterInvolution`, `contragredientWhittaker_unipotent_mul`, `contragredientWhittaker_unipotent_mul_coe`.
- `lastTwoSwapWeyl`, `det_lastTwoSwapWeyl`, `mirabolicEmbed_scalar_mul_mirabolicEmbed_eq`, `det_eq_one_of_mem_maxUnipotentSubgroup`, `mirabolicColUnipotent`, `penultimateColUnipotent`, `lastColUnipotent`, `lastTwoSwapWeyl_conj_penultimateColUnipotent`, `lastTwoSwapWeyl_conj_lastColUnipotent`, `mirabolicEmbed_mul_mirabolicColUnipotent`, `superdiagSum_mirabolicColUnipotent`, `exists_unipotent_mul_mirabolicEmbed_eq_mul_mirabolicColUnipotent`, `exists_unipotent_mul_mirabolicEmbed_eq_mul_lastColUnipotent`.
- `mirabolicCongruenceSubgroup`, `mirabolicCongruenceSubgroup_top`, `mirabolicCongruenceSubgroup_mono`, `mirabolicCongruenceSubgroup_antitone`, `lastTwoSwapWeyl_not_mem_mirabolicCongruenceSubgroup`, `mirabolicCongruenceBotEquiv`, `mirabolicCongruenceSubgroup_bot_index`, `mirabolicCongruenceSubgroup_bot_index_fin_two`, `mirabolicCongruenceSubgroup_bot_index_zmod_two`, `iwasawa_bottomRow_apply`, `valuation_iwasawa_bottomRow_apply`, `valuation_iwasawa_bottomRow_le_iff`, `valuation_iwasawa_bottomRow_le_pow_of_split`, `valuation_iwasawa_bottomRow_le_pow_iff_split`, `intValuation_iwasawa_bottomRow_le_iff_split`.

**Sources**: [Jacquet, Piatetski-Shapiro & Shalika 1983](https://doi.org/10.2307/2374264), *Rankin-Selberg Convolutions*; [Jacquet, Piatetski-Shapiro & Shalika 1979](https://doi.org/10.2307/1971270), *Automorphic Forms on GL(3) I*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Cogdell & Piatetski-Shapiro 1994](https://doi.org/10.1007/bf02698889), *Converse theorems for GL_n*


### Rankin–Selberg Schur Combinatorics over Dedekind Domains

`PaperLib.NumberTheory.AutomorphicForm.RankinSelbergSchur` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/RankinSelbergSchur.lean) · 72 public theorems · 11 definitions · 955 lines

Unramified Rankin–Selberg Dirichlet and inverse-Euler ("Möbius") coefficients of finite complex Satake families over a Dedekind domain `R`, their global Schur expansions over prime-indexed Young diagram tuples, self-dual positivity, dual-partition $L^2$ invariance, and the AM–GM bound:

- **Prime-ideal multiplicity and support (`primeIdealOrd`, `primeIdealSupport`)**: multiplicity $\mathrm{ord}_{\mathfrak{p}}(I)$ and finite support on `IsDedekindDomain.HeightOneSpectrum R`, multiplicativity, prime-power evaluation, coprime disjointness, and unique factorization.
- **Schur evaluations (`schurEval`, `youngDiagramsOfCard`)**: complex evaluation $s_\mu(\alpha)$, sign scaling, conjugation, and local Cauchy and dual Cauchy identities over `youngDiagramsOfCard`.
- **Prime-indexed partition tuples (`idealPartitionTuples`)**: the finite set $\underline{\mu}[I]$ with $|\mu(\mathfrak{p})| = \mathrm{ord}_{\mathfrak{p}}(I)$ ($\emptyset$ at $\bot$), closed under transposition and pairwise disjoint across distinct ideals.
- **Global Schur products and Rankin–Selberg coefficients (`satakeSchurProd`, `unramifiedRankinCoeff`, `unramifiedRankinMoebius`)**: Schur and dual-Schur expansions, coprime multiplicativity, self-conjugate positivity, dual-partition norm invariance, and the AM–GM bound $\|\mu_{A \times B}(I)\| \le \frac{1}{2}(\mathrm{Re}\,\lambda_{A \times \overline{A}}(I) + \mathrm{Re}\,\lambda_{B \times \overline{B}}(I))$.
- **Schur-factored bilinear transfer (`sum_norm_sq_satakeSchurProd_le_of_forall_tuple`, `sum_norm_sq_unramifiedRankinCoeff_le_of_satakeSchurProd`, `sum_norm_sq_unramifiedRankinMoebius_le_of_satakeSchurProd`, `sum_norm_sq_unramifiedRankin_le_of_satakeSchurProd`)**: disjointness of $\underline{\mu}[I]$ across distinct ideals collapses tuple-indexed bilinear $\ell^2$ bounds to both $\lambda_{A_i \times B}$ and $\mu_{A_i \times B}$ with self-dual weight $\mathrm{Re}\,\lambda_{B \times \overline{B}}(I)$, accompanied by concrete witnesses over $\mathbb{Z}$.

**Main declarations**

- `AutomorphicForm.primeIdealOrd`, `AutomorphicForm.primeIdealSupport`, `AutomorphicForm.primeIdealOrd_mul`, `AutomorphicForm.primeIdealOrd_prime_pow`, `AutomorphicForm.mem_primeIdealSupport_iff`, `AutomorphicForm.primeIdealSupport_mul`, `AutomorphicForm.disjoint_primeIdealSupport_of_isCoprime`, `AutomorphicForm.prod_primeIdealSupport_pow_primeIdealOrd`
- `AutomorphicForm.schurEval`, `AutomorphicForm.schurEval_neg`, `AutomorphicForm.schurEval_star`, `AutomorphicForm.youngDiagramsOfCard`, `AutomorphicForm.mem_youngDiagramsOfCard_iff`, `AutomorphicForm.transpose_mem_youngDiagramsOfCard`, `AutomorphicForm.sum_schurEval_mul_eq_hsymm`, `AutomorphicForm.sum_schurEval_mul_transpose_neg_eq_esymm`
- `AutomorphicForm.idealPartitionTuples`, `AutomorphicForm.mem_idealPartitionTuples_iff`, `AutomorphicForm.idealPartitionTuples_top`, `AutomorphicForm.transpose_mem_idealPartitionTuples`, `AutomorphicForm.disjoint_idealPartitionTuples_of_ne`
- `AutomorphicForm.satakeSchurProd`, `AutomorphicForm.unramifiedRankinCoeff`, `AutomorphicForm.unramifiedRankinMoebius`, `AutomorphicForm.satakeSchurProd_star`, `AutomorphicForm.unramifiedRankinCoeff_eq_sum_schur`, `AutomorphicForm.unramifiedRankinMoebius_eq_sum_schur_transpose`, `AutomorphicForm.unramifiedRankinCoeff_self_star_eq_sum_norm_sq`, `AutomorphicForm.unramifiedRankinCoeff_self_star_nonneg`, `AutomorphicForm.sum_satakeSchurProd_transpose_neg_norm_sq_eq`, `AutomorphicForm.norm_unramifiedRankinMoebius_le_half_add`, `AutomorphicForm.unramifiedRankinCoeff_mul_of_isCoprime`, `AutomorphicForm.unramifiedRankinMoebius_mul_of_isCoprime`
- `AutomorphicForm.sum_norm_sq_satakeSchurProd_le_of_forall_tuple`, `AutomorphicForm.sum_norm_sq_unramifiedRankinCoeff_le_of_satakeSchurProd`, `AutomorphicForm.sum_norm_sq_unramifiedRankinMoebius_le_of_satakeSchurProd`, `AutomorphicForm.sum_norm_sq_unramifiedRankin_le_of_satakeSchurProd`
- `AutomorphicForm.unramifiedRankinCoeff_int_span_four`, `AutomorphicForm.unramifiedRankinMoebius_int_span_four`, `AutomorphicForm.exists_nontrivial_rankinSelbergSchur_int`

**Sources**: [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Jacquet, Piatetski-Shapiro & Shalika 1983](https://doi.org/10.2307/2374264), *Rankin-Selberg Convolutions*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### Iwahori–Hecke Projectors, Satake Polynomials, and Petersson–Kuznetsov Traces

`PaperLib.NumberTheory.AutomorphicForm.SatakeTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/SatakeTrace.lean) · 108 public theorems · 19 definitions · 959 lines

Algebraic and spectral foundations for Iwahori–Hecke projectors, complete homogeneous Satake polynomials, local unramified inverse Euler factors, and Petersson–Kuznetsov spectral traces:

- **Iwahori–Hecke projectors**: quadratic polynomial $H_q(T) = (T - q)(T + 1)$, factors $e_+(T) = T + 1$ and $e_-(q, T) = T - q$, normalized projectors $p_+(u, T)$ and $p_-(q, u, T)$, explicit unit inverse $q^{-1}(T - (q - 1))$, and orthogonal eigen-idempotents over any ring $R$;
- **Satake polynomials and Euler factors**: $h_m(\alpha, \beta)$, Hecke recurrences, Satake trace $t(\alpha) = \alpha + \alpha^{-1}$, local inverse Euler factors ($\zeta$, $\mathrm{GL}_2$, twisted $\mathrm{GL}_2$, $\mathrm{Sym}^2$, $\mathrm{Sym}^3$, Rankin–Selberg, $\mathrm{GL}_m$), truncated Satake generating series, and Clebsch–Gordan factorizations;
- **Petersson–Kuznetsov traces**: Chebyshev specialization (`Polynomial.Chebyshev.S`), archimedean $|S_m(2\cos\theta)| \le m + 1$ bounds, balance predicate, Sato–Tate moments, and Kuznetsov–Zagier Fubini reciprocity.

**Main declarations**

- `AutomorphicForm.iwahoriQuad`, `AutomorphicForm.iwahoriSphericalFactor`, `AutomorphicForm.iwahoriSignFactor`, `AutomorphicForm.iwahoriSphericalProj`, `AutomorphicForm.iwahoriSignProj`, `AutomorphicForm.iwahoriUnitOfQuadEqZero`
- `AutomorphicForm.iwahoriQuad_eq_zero_iff`, `AutomorphicForm.iwahoriSphericalProj_add_iwahoriSignProj`, `AutomorphicForm.iwahoriSphericalProj_sq`, `AutomorphicForm.iwahoriSignProj_sq`, `AutomorphicForm.iwahoriSphericalProj_mul_iwahoriSignProj`, `AutomorphicForm.iwahoriSignProj_mul_iwahoriSphericalProj`, `AutomorphicForm.mul_iwahoriSphericalProj`, `AutomorphicForm.mul_iwahoriSignProj`
- `AutomorphicForm.completeSatakePoly`, `AutomorphicForm.sub_mul_completeSatakePoly`, `AutomorphicForm.completeSatakePoly_add_two`, `AutomorphicForm.satakeTrace`
- `AutomorphicForm.invZetaFactor`, `AutomorphicForm.invGL2Factor`, `AutomorphicForm.invGL2TwistFactor`, `AutomorphicForm.invSym2Factor`, `AutomorphicForm.invSym3Factor`, `AutomorphicForm.invRankinSelbergFactor`, `AutomorphicForm.invGLnFactor`, `AutomorphicForm.invGL2Factor_mul_sum_completeSatakePoly`
- `AutomorphicForm.completeSatakePoly_eq_eval_chebyshev_S_of_mul_eq_one`, `AutomorphicForm.abs_eval_chebyshev_S_two_mul_cos_le`, `AutomorphicForm.peterssonChebyshevTrace`, `AutomorphicForm.abs_peterssonChebyshevTrace_two_mul_cos_le`, `AutomorphicForm.SatisfiesPeterssonKuznetsovBalance`, `AutomorphicForm.satoTateMoment_eq_delta_add_div`, `AutomorphicForm.kuznetsovZagierTransform`, `AutomorphicForm.kuznetsovZagierLinearMap`, `AutomorphicForm.sum_mul_kuznetsovZagierTransform`

**Sources**: [Iwahori & Matsumoto 1965](https://doi.org/10.1007/bf02684396), *On some Bruhat decomposition and the structure of the Hecke rings of p-adic Chevalley groups*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Iwaniec 2002](https://doi.org/10.1090/gsm/053), *Spectral Methods of Automorphic Forms*; [Deshouillers & Iwaniec 1982](https://doi.org/10.1007/bf01390728), *Kloosterman sums and Fourier coefficients of cusp forms*; [Kuznetsov 1981](https://doi.org/10.1070/sm1981v039n03abeh001518), *Petersson's conjecture for cusp forms of weight zero and Linnik's conjecture. Sums of Kloosterman sums*


### $\mathrm{GL}_3$ Spectral Coordinates, Localized Test Functions, and Zero-Density Estimates

`PaperLib.NumberTheory.AutomorphicForm.SpectralZeroDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/SpectralZeroDensity.lean) · 46 public theorems · 17 definitions · 1,142 lines

Spectral coordinate transformations between Langlands parameters $\mu \in \mathbb{C}^3$ and difference coordinates $\nu \in \mathbb{C}^3$, generic-position predicates on the trace-zero spectral hyperplane $\mathfrak{a}_{\mathbb{C}}^*$, Weyl-symmetrized Gaussian-localized Kuznetsov test functions with odd-integer pole cancellation and tempered positivity, Rankin--Selberg archimedean normalizing factors and cuspidal families, critical-strip $L$-function zero counts, and generic-position Kuznetsov and spectral zero-density estimate predicates.

**Main declarations**

- **Spectral coordinates and generic position**: `PaperLib.AutomorphicForm.spectralNu`, `PaperLib.AutomorphicForm.spectralMu`, `PaperLib.AutomorphicForm.spectralNu_comp_perm`, `PaperLib.AutomorphicForm.IsGenericGL3Param`, `PaperLib.AutomorphicForm.exists_tempered_isGenericGL3Param`, `PaperLib.AutomorphicForm.isAutomorphicSpectrumParam_of_inSpectralPlane_of_re_eq_zero`.
- **Localized Kuznetsov test functions**: `PaperLib.AutomorphicForm.localizedGL3TestPoly`, `PaperLib.AutomorphicForm.localizedGL3GaussKernel`, `PaperLib.AutomorphicForm.localizedGL3Test`, with Weyl symmetry, odd-integer pole cancellation, and positivity on tempered parameters.
- **Normalizing factors and cuspidal families**: `PaperLib.AutomorphicForm.gl3SpectralNormFactor`, `PaperLib.AutomorphicForm.gl3SpectralNormFactor_pos`, `PaperLib.AutomorphicForm.GL3MaassCuspFamily`, `PaperLib.AutomorphicForm.GL3MaassCuspFamily.normFactorAt`, `PaperLib.AutomorphicForm.emptyGL3MaassCuspFamily`.
- **Critical-strip zero counts and spectral estimates**: `PaperLib.AutomorphicForm.gl3ZeroRect`, `PaperLib.AutomorphicForm.gl3ZeroCount`, `PaperLib.AutomorphicForm.blomerButtcaneError`, `PaperLib.AutomorphicForm.HasGenericGL3KuznetsovBound`, `PaperLib.AutomorphicForm.HasCenteredGL3ZeroDensity`, `PaperLib.AutomorphicForm.HasShiftedGL3ZeroDensity`.

**Sources**: [Blomer 2013](https://doi.org/10.1007/s00222-013-0454-3), *Applications of the Kuznetsov formula on GL(3)*; [Buttcane 2015](https://doi.org/10.1090/tran/6833), *The Spectral Kuznetsov Formula on SL(3)*; [Blomer & Buttcane 2020](https://doi.org/10.24033/asens.2451), *On the subconvexity problem for L-functions on GL(3)*; [Kim 2002](https://doi.org/10.1090/s0894-0347-02-00410-1), *Functoriality for the exterior square of GL₄ and the symmetric fourth of GL₂*


### Even Primitive Dirichlet Finite Order and the Level-$1600$ Triple Quadratic Witness

`PaperLib.NumberTheory.AutomorphicForm.TripleDirichletCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/TripleDirichletCard.lean) · 49 public theorems · 5 definitions · 684 lines

Under standard Lean axioms, analytic and arithmetic building blocks for the triple product of positive fundamental-discriminant quadratic Dirichlet characters modulo $5$, $8$, and $40$, realizing an explicit degree-$3$ self-dual level-$1600$ $L$-function record with unit determinant, Ramanujan Satake parameters, cubic Schur Euler coefficients, and prime-power logarithmic derivative:

1. **Finite order of even nonprincipal primitive Dirichlet cards**: `AutomorphicForm.dirichletData_isFiniteOrder_of_even` proves growth order $\le 1$ for `TauCeti.LFunctions.dirichletData χ hχ` whenever $\chi$ is primitive, nonprincipal, and even.
2. **Positive fundamental-discriminant characters $\chi_5, \chi_8, \chi_{40}$**: `AutomorphicForm.quadChar5`, `AutomorphicForm.quadChar8`, and `AutomorphicForm.quadChar40` realize the primitive even quadratic characters for $D = 5, 8, 40$, satisfying $\chi_5(q)\chi_8(q)\chi_{40}(q) = 1$ at every prime $q \nmid 1600$.
3. **Triple quadratic Satake parameters and level-$1600$ direct-product card**: `AutomorphicForm.tripleQuadSatake` and `AutomorphicForm.tripleQuadCard` package $L(s, \chi_5) L(s, \chi_8) L(s, \chi_{40})$ with conductor $1600$, gamma shifts $\{0, 0, 0\}$, `polarOrder = 0`, all analytic card predicates, cubic Schur coefficients, and $-\frac{L'}{L}$.

**Main declarations**

- `AutomorphicForm.orderLE_hurwitzEvenFEPair_Λ₀`, `AutomorphicForm.orderLE_dirichletData_entireCompletion_of_even`, `AutomorphicForm.dirichletData_isFiniteOrder_of_even`
- `AutomorphicForm.quadChar5`, `AutomorphicForm.quadChar8`, `AutomorphicForm.quadChar40`, `AutomorphicForm.quadChar_mul_eq_one_of_prime`
- `AutomorphicForm.tripleQuadSatake`, `AutomorphicForm.tripleQuadSatake_prod_eq_one`, `AutomorphicForm.tripleQuadSatake_inv_multiset_eq_star`, `AutomorphicForm.norm_tripleQuadSatake_eq_one`
- `AutomorphicForm.tripleQuadCard`, `AutomorphicForm.tripleQuadCard_coeff_eq`, `AutomorphicForm.tripleQuadCard_lSeriesHasSum_neg_logDeriv`

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*


### Reciprocal Riemann Zeta Bounds on the Edge of the Critical Strip

`PaperLib.NumberTheory.AutomorphicForm.ZetaLineBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AutomorphicForm/ZetaLineBound.lean) · 6 public theorems · 1 definitions · 335 lines

Continuous extension of $|\zeta(1 + i u)|^{-2}$ to the real line $\mathbb{R}$ (with value $0$ at the pole $u = 0$) and a proof under standard Lean axioms of the classical Titchmarsh vertical-line growth bound $|\zeta(1 + i u)|^{-2} \ll_\varepsilon (1 + |u|)^{2\varepsilon}$:

- **Continuous reciprocal zeta square**: `AutomorphicForm.invNormSqZeta`, value at $0$, nonnegativity, strict positivity for $u \ne 0$, and even symmetry via Schwarz reflection;
- **De la Vallée Poussin / Titchmarsh lower bound**: Euler--Maclaurin bound on $\Re(s) > 1$, $3\text{--}4\text{--}1$ trigonometric inequality, mean-value shift along horizontal segments, and logarithmic bound $|\zeta(1 + i t)|^{-2} \ll (\log t)^{18}$ for $t \ge 4$;
- **Global polynomial-epsilon bound**: compactness on $[-B, B]$ combined with $(\log |u|)^{18} \ll_\varepsilon (1 + |u|)^{2\varepsilon}$ yields `AutomorphicForm.exists_invNormSqZeta_le_rpow`.

**Main declarations**

- `AutomorphicForm.invNormSqZeta`, `AutomorphicForm.invNormSqZeta_def`, `AutomorphicForm.invNormSqZeta_zero`, `AutomorphicForm.invNormSqZeta_nonneg`, `AutomorphicForm.invNormSqZeta_pos_of_ne_zero`, `AutomorphicForm.invNormSqZeta_neg`
- `AutomorphicForm.exists_invNormSqZeta_le_rpow`

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*


