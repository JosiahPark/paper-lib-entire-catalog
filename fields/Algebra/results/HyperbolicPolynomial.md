# Hyperbolic Polynomial

Area `PaperLib.Algebra.HyperbolicPolynomial` of DeepMind's PaperLib: 8 modules, 194 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryDeriv` | 13 | Boundary Specialization, Partial Differentiation, and Coefficient Positivity |
| `Capacity` | 47 | Polynomial Capacity, Doubly-Stochastic Scaling, and Gurvits's Main Inequality |
| `DeterminantalPencil` | 30 | Product and Hermitian Determinantal Polynomials |
| `Extremal` | 2 | Gurvits's Extremal Uniqueness Theorem and Null-Space Characterization |
| `Garding` | 16 | Gårding's Hyperbolicity Theorem, Cone Convexity, and Lineality Subspaces |
| `GardingCone` | 36 | Hyperbolic Line Polynomials and Topological Characterizations of Hyperbolic Cones |
| `LinearFormPow` | 21 | Linear-Form Powers, Diagonal Dominance, and Gurvits Extremality |
| `Stability` | 29 | Multivariate Right-Half-Plane Stability and Directional Slice Bounds |

### Boundary Specialization, Partial Differentiation, and Coefficient Positivity

`PaperLib.Algebra.HyperbolicPolynomial.BoundaryDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/BoundaryDeriv.lean) · 13 public theorems · 2 definitions · 1,156 lines

This module develops boundary coordinate specialization (`MvPolynomial.specializeZeroAt`) and boundary partial differentiation (`MvPolynomial.pderivZeroAt`), proves strict degree-`n` coefficient positivity for strongly H-stable homogeneous polynomials and coefficient nonnegativity for H-stable homogeneous polynomials (up to positive-orthant normalization), establishes limit closure under coefficientwise convergence, and proves H-stability and strong H-stability closure under `MvPolynomial.pderivZeroAt`.

**Main declarations**

- `MvPolynomial.specializeZeroAt`, `MvPolynomial.pderivZeroAt`, `MvPolynomial.coeff_specializeZeroAt`, `MvPolynomial.coeff_pderivZeroAt`: boundary coordinate specialization $x_k = 0$ and boundary derivative $p'_k|_{x_k = 0}$.
- `MvPolynomial.IsHomogeneous.coeff_div_eval_pos_of_isStronglyHStable`, `MvPolynomial.IsHomogeneous.coeff_div_eval_nonneg_of_isHStable`: strict coefficient positivity for strongly H-stable polynomials and coefficient nonnegativity for H-stable polynomials.
- `MvPolynomial.IsHomogeneous.eq_zero_or_isHStable_of_tendsto_coeff`: coefficientwise limit closure.
- `MvPolynomial.IsHomogeneous.pderivZeroAt_eq_zero_or_isHStable`, `MvPolynomial.IsHomogeneous.pderivZeroAt_isStronglyHStable`: boundary derivative closure for H-stable and strongly H-stable homogeneous polynomials.

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*


### Polynomial Capacity, Doubly-Stochastic Scaling, and Gurvits's Main Inequality

`PaperLib.Algebra.HyperbolicPolynomial.Capacity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/Capacity.lean) · 47 public theorems · 8 definitions · 1,261 lines

Flags: 2 formalization caveats

This module develops subset degree (`MvPolynomial.subsetDegree`), nonnegative and strictly positive homogeneous polynomial cones (`MvPolynomial.HasNonnegHomogCoeffs`, `MvPolynomial.HasPosHomogCoeffs`), doubly-stochastic homogeneous polynomials (`MvPolynomial.IsDoublyStochasticHomog`), index-agnostic homogeneous capacity (`MvPolynomial.homogCapacity`) bridged definitionally on `Fin m` to `MvPolynomial.polyCapacity`, unit-product capacity characterization, capacity `1` for doubly-stochastic homogeneous polynomials, compact minimizer attainment and doubly-stochastic positive coordinate scaling on `HasPosHomogCoeffs`, the Van der Waerden constant (`Real.vdwConst`) and Gurvits factor (`Real.gurvitsFactor`) with strict monotonicity, Gurvits's one-step boundary derivative capacity bound, and Gurvits's refined degree-aware permanent-type mixed-derivative inequality.

**Main declarations**

- `MvPolynomial.subsetDegree`, `MvPolynomial.HasNonnegHomogCoeffs`, `MvPolynomial.HasPosHomogCoeffs`, `MvPolynomial.IsDoublyStochasticHomog`: subset rank, homogeneous positivity cones, and doubly-stochastic homogeneous polynomials.
- `MvPolynomial.homogCapacity`, `MvPolynomial.homogCapacity_fin_eq_polyCapacity`, `MvPolynomial.homogCapacity_eq_sInf_prod_eq_one`, `MvPolynomial.IsDoublyStochasticHomog.homogCapacity_eq_one`, `MvPolynomial.HasPosHomogCoeffs.exists_pos_scaling_isDoublyStochasticHomog`: polynomial capacity, unit-product formula, doubly-stochastic capacity `1`, and positive scaling to doubly-stochastic form.
- `Real.vdwConst`, `Real.gurvitsFactor`, `Real.gurvitsFactor_antitone`, `Real.gurvitsFactor_strictAntiOn_Ici_one`, `Real.prod_gurvitsFactor_Icc_eq_vdwConst`: Van der Waerden constants and Gurvits factors.
- `MvPolynomial.homogCapacity_pderivZeroAt_ge_gurvitsFactor_mul`, `MvPolynomial.coeff_ones_ge_prod_gurvitsFactor_mul_polyCapacity`, `MvPolynomial.coeff_ones_ge_vdwConst_mul_polyCapacity`: Gurvits's one-step capacity inequality, degree-refined mixed-derivative lower bound, and Van der Waerden capacity bound.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*; [Gurvits 2005](https://doi.org/10.1007/11549345_39), *On the Complexity of Mixed Discriminants and Related Problems*; [Egorychev 1981](https://doi.org/10.1016/0001-8708(81)90044-x), *The solution of van der Waerden's problem for permanents*


### Product and Hermitian Determinantal Polynomials

`PaperLib.Algebra.HyperbolicPolynomial.DeterminantalPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/DeterminantalPencil.lean) · 30 public theorems · 4 definitions · 1,287 lines

This module constructs the canonical matrix-indexed families of homogeneous H-stable polynomials:

- `Matrix.prodLinearPoly`: the product of row linear forms $\mathrm{Prod}_A(x) = \prod_{i \in \iota} \sum_{j \in \kappa} A_{i, j} x_j$, its permanent mixed-monomial identity, capacity bridge to `Matrix.capacity`, H-stability for nonnegative matrices without zero rows, doubly-stochastic specialization, and subset-degree / variable-degree row-support formulas.
- `Matrix.detLinearPoly` and `Matrix.realDetLinearPoly`: the determinantal polynomial $\mathrm{Det}_{\mathbf{A}}(t) = \det(\sum_{k \in \kappa} t_k A_k)$ and its real-coefficient counterpart for Hermitian tuples, together with `Matrix.permanentalMixedDiscriminant`, its bridge to `Matrix.mixedDiscriminant` and `Matrix.permanent`, H-stability and coefficient nonnegativity for positive semidefinite tuples with positive definite sum, doubly-stochastic normalization when $\sum_i A_i = I$ and $\mathrm{tr}(A_i) = 1$, and the subset-degree rank identity $\mathrm{Rank}_{\mathrm{Det}_{\mathbf{A}}}(S) = \mathrm{rank}(\sum_{k \in S} A_k)$.

**Main declarations**

- `Matrix.prodLinearPoly`
- `Matrix.coeff_ones_prodLinearPoly`
- `Matrix.homogCapacity_prodLinearPoly`
- `Matrix.isHStable_prodLinearPoly`
- `Matrix.isDoublyStochasticHomog_prodLinearPoly`
- `Matrix.subsetDegree_prodLinearPoly_eq`
- `Matrix.degreeOf_prodLinearPoly_eq`
- `Matrix.detLinearPoly`
- `Matrix.permanentalMixedDiscriminant`
- `Matrix.coeff_ones_detLinearPoly`
- `Matrix.permanentalMixedDiscriminant_eq_factorial_mul_mixedDiscriminant`
- `Matrix.permanentalMixedDiscriminant_diagonal`
- `Matrix.isHStable_detLinearPoly_of_posSemidef`
- `Matrix.realDetLinearPoly`
- `Matrix.map_realDetLinearPoly_of_isHermitian`
- `Matrix.hasNonnegHomogCoeffs_realDetLinearPoly`
- `Matrix.isDoublyStochasticHomog_realDetLinearPoly`
- `Matrix.subsetDegree_realDetLinearPoly_eq_rank`

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Bapat 1989](https://doi.org/10.1016/0024-3795(89)90009-8), *Mixed discriminants of positive semidefinite matrices*; [Gurvits 2005](https://doi.org/10.1007/11549345_39), *On the Complexity of Mixed Discriminants and Related Problems*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*


### Gurvits's Extremal Uniqueness Theorem and Null-Space Characterization

`PaperLib.Algebra.HyperbolicPolynomial.Extremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/Extremal.lean) · 2 public theorems · 0 definitions · 882 lines

This module proves **Gurvits's Extremal Uniqueness Theorem**: an H-stable homogeneous polynomial $p \in \mathrm{Hom}_+(\iota, |\iota|)$ on a nonempty finite set $\iota$ with $\mathrm{Cap}(p) > 0$ achieves equality $[\prod_i x_i] p = \mathrm{vdw}(|\iota|)\,\mathrm{Cap}(p)$ if and only if $p(x) = (\sum_{i \in \iota} a_i x_i)^{|\iota|}$ for strictly positive reals $a_i > 0$, and characterizes extremality by the lineality dimension $\dim_{\mathbb{R}} \mathrm{Null}_p = |\iota| - 1$.

**Main declarations**

- `MvPolynomial.isGurvitsExtremal_iff_eq_linearFormPow`: Gurvits's extremal uniqueness theorem characterizing `IsGurvitsExtremal` as positive linear-form powers.
- `MvPolynomial.isGurvitsExtremal_iff_finrank_hyperbolicNullSubspace`: equivalence between `IsGurvitsExtremal` and `Module.finrank ℝ Null_p = Fintype.card ι - 1` on `Hom_{+}(ι, |ι|)` with positive capacity.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*; [Egorychev 1981](https://doi.org/10.1016/0001-8708(81)90044-x), *The solution of van der Waerden's problem for permanents*; [Bauschke, Güler, Lewis & Sendov 2001](https://doi.org/10.4153/cjm-2001-020-6), *Hyperbolic Polynomials and Convex Analysis*


### Gårding's Hyperbolicity Theorem, Cone Convexity, and Lineality Subspaces

`PaperLib.Algebra.HyperbolicPolynomial.Garding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/Garding.lean) · 16 public theorems · 1 definitions · 1,309 lines

This module gives a complete proof (under standard Lean axioms) of Gårding's hyperbolicity and cone-convexity theorem for homogeneous hyperbolic polynomials, establishes the equivalence with multivariate right-half-plane stability (`MvPolynomial.IsHStable`) and strong H-stability from standard-basis nonvanishing, and develops the lineality subspace (`MvPolynomial.hyperbolicNullSubspace`) together with its cone-intersection, translation-invariance, orthogonal-projection, and repeated-root characterizations.

**Main declarations**

- `MvPolynomial.IsHyperbolicIn.of_mem_hyperbolicPosCone`, `MvPolynomial.IsHyperbolicIn.hyperbolicPosCone_eq`, `MvPolynomial.IsHyperbolicIn.hyperbolicNonnegCone_eq`, `MvPolynomial.IsHyperbolicIn.convex_hyperbolicPosCone`, `MvPolynomial.IsHyperbolicIn.convex_hyperbolicNonnegCone`: Gårding's hyperbolicity and cone convexity theorem.
- `MvPolynomial.IsHomogeneous.isHStable_iff_isHyperbolicIn_one`, `MvPolynomial.IsHomogeneous.isStronglyHStable_of_isHStable_of_eval_single_ne_zero`: bridge between H-stability and Gårding hyperbolicity.
- `MvPolynomial.hyperbolicNullSubspace`, `MvPolynomial.mem_hyperbolicNullSubspace_iff_eval_real_add`, `MvPolynomial.IsHyperbolicIn.coe_hyperbolicNullSubspace_eq_inter_cones`, `MvPolynomial.eval_orthComplProj_hyperbolicNullSubspace`, `MvPolynomial.IsHyperbolicIn.sub_smul_mem_hyperbolicNullSubspace_of_eq_pow`: lineality space, translation invariance, cone-intersection characterization, orthogonal projection invariance, and repeated-root null vectors.

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Gårding 1959](https://doi.org/10.1512/iumj.1959.8.58061), *An Inequality for Hyperbolic Polynomials*; [Renegar 2006](https://doi.org/10.1007/s10208-004-0136-z), *Hyperbolic Programs, and Their Derivative Relaxations*; [Bauschke, Güler, Lewis & Sendov 2001](https://doi.org/10.4153/cjm-2001-020-6), *Hyperbolic Polynomials and Convex Analysis*; [Gårding 1951](https://doi.org/10.1007/bf02395740), *Linear hyperbolic partial differential equations with constant coefficients*


### Hyperbolic Line Polynomials and Topological Characterizations of Hyperbolic Cones

`PaperLib.Algebra.HyperbolicPolynomial.GardingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/GardingCone.lean) · 36 public theorems · 5 definitions · 843 lines

This module defines directional line polynomials (`MvPolynomial.hyperbolicLinePoly`), Gårding hyperbolicity (`MvPolynomial.IsHyperbolicIn`), and the open and closed hyperbolic cones (`MvPolynomial.hyperbolicPosCone`, `MvPolynomial.hyperbolicNonnegCone`), proves real normalization up to `p(e)`, establishes the shifted-polynomial coefficient characterizations of $C_e(p)$ and $N_e(p)$, and identifies $C_e(p)$ as the connected component of $e$ in $\{x \mid p(x) \neq 0\}$ and $N_e(p)$ as $\overline{C_e(p)}$.

**Main declarations**

- `MvPolynomial.hyperbolicLinePoly`, `MvPolynomial.IsHyperbolicIn`, `MvPolynomial.hyperbolicPosCone`, `MvPolynomial.hyperbolicNonnegCone`: directional line polynomial, Gårding hyperbolicity, and open/closed hyperbolic cones.
- `MvPolynomial.eq_zero_of_eval_real_eq_zero`, `MvPolynomial.IsHyperbolicIn.exists_real_homog_normalized`: vanishing identity on `ℝ^ι` and normalized real representation of an `e`-hyperbolic polynomial.
- `MvPolynomial.shiftedRealLinePoly`, `MvPolynomial.IsHyperbolicIn.mem_hyperbolicPosCone_iff_shifted_coeff_pos`, `MvPolynomial.IsHyperbolicIn.mem_hyperbolicNonnegCone_iff_shifted_coeff_nonneg`: shifted coefficient characterizations of $C_e(p)$ and $N_e(p)$.
- `MvPolynomial.IsHyperbolicIn.isOpen_hyperbolicPosCone`, `MvPolynomial.IsHyperbolicIn.isClosed_hyperbolicNonnegCone`, `MvPolynomial.IsHyperbolicIn.hyperbolicPosCone_eq_connectedComponentIn`, `MvPolynomial.IsHyperbolicIn.hyperbolicNonnegCone_eq_closure`: openness, closedness, connected component, and closure characterizations.

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Gårding 1951](https://doi.org/10.1007/bf02395740), *Linear hyperbolic partial differential equations with constant coefficients*; [Gårding 1959](https://doi.org/10.1512/iumj.1959.8.58061), *An Inequality for Hyperbolic Polynomials*; [Renegar 2006](https://doi.org/10.1007/s10208-004-0136-z), *Hyperbolic Programs, and Their Derivative Relaxations*


### Linear-Form Powers, Diagonal Dominance, and Gurvits Extremality

`PaperLib.Algebra.HyperbolicPolynomial.LinearFormPow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/LinearFormPow.lean) · 21 public theorems · 2 definitions · 698 lines

This module establishes nonsingularity of strictly column-diagonally dominant real matrices, analyzes positive homogeneous linear-form powers $(\sum_i a_i x_i)^{|\iota|}$ (evaluating their capacity, all-ones monomial coefficient, and codimension-one lineality space $\dim \mathrm{Null}_p = |\iota| - 1$), defines Gurvits-extremal H-stable polynomials (`MvPolynomial.IsGurvitsExtremal`), and proves their structural upgrade to strong H-stability and strictly positive homogeneous coefficients (`HasPosHomogCoeffs`).

**Main declarations**

- `Matrix.det_ne_zero_of_strictColDiagDominant`: nonsingularity of strictly column-diagonally dominant real matrices.
- `MvPolynomial.linearFormPow`, `MvPolynomial.coeff_ones_linearFormPow`, `MvPolynomial.homogCapacity_linearFormPow`, `MvPolynomial.finrank_hyperbolicNullSubspace_linearFormPow`: positive linear-form powers $(\sum_i a_i x_i)^{|\iota|}$ and their capacity, mixed-derivative, and null-space dimension.
- `MvPolynomial.IsGurvitsExtremal`, `MvPolynomial.IsGurvitsExtremal.isStronglyHStable`, `MvPolynomial.IsGurvitsExtremal.hasPosHomogCoeffs`, `MvPolynomial.IsGurvitsExtremal.C_mul_scaleVars`: Gurvits extremality, upgrade to strong H-stability and strictly positive homogeneous coefficients, and invariance under positive coordinate scaling.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*


### Multivariate Right-Half-Plane Stability and Directional Slice Bounds

`PaperLib.Algebra.HyperbolicPolynomial.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HyperbolicPolynomial/Stability.lean) · 29 public theorems · 4 definitions · 567 lines

This module develops multivariate right-half-plane stability (`MvPolynomial.IsHStable`, `MvPolynomial.IsStronglyHStable`) for homogeneous polynomials, bridges to `MvPolynomial.IsHalfPlaneStable` and `MvPolynomial.IsRealStable`, linear matrix coordinate substitutions (`MvPolynomial.compLinearMatrix`), directional root characterizations (`MvPolynomial.dirDiffPoly`), modulus domination on the closed right half-polydomain, and real-line slice root reality.

**Main declarations**

- `MvPolynomial.IsHStable`, `MvPolynomial.IsStronglyHStable`, `MvPolynomial.IsHomogeneous.isHStable_iff_isHalfPlaneStable`, `MvPolynomial.IsHomogeneous.isHStable_map_real_iff_isRealStable`: multivariate right-half-plane stability and bridges to upper-half-plane and real stability.
- `MvPolynomial.compLinearMatrix`, `MvPolynomial.IsHStable.compLinearMatrix_of_nonneg`, `MvPolynomial.IsHStable.isStronglyHStable_compLinearMatrix_of_pos`: matrix substitution closure.
- `MvPolynomial.dirDiffPoly`, `MvPolynomial.IsHomogeneous.isHStable_iff_pos_roots_dirDiffPoly`, `MvPolynomial.IsHomogeneous.norm_eval_ge_norm_eval_re_of_isHStable`, `MvPolynomial.IsHomogeneous.im_eq_zero_of_eval_line_eq_zero_of_isHStable`: directional roots, modulus bound, and real-line slices.

**Sources**: [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Borcea & Brändén 2009](https://doi.org/10.1007/s00222-009-0189-3), *The Lee-Yang and Pólya-Schur programs. I. Linear operators preserving stability*; [Borcea & Brändén 2009](https://doi.org/10.1002/cpa.20295), *The Lee-Yang and Pólya-Schur programs. II. Theory of stable polynomials and applications*; [Wagner 2010](https://doi.org/10.1090/s0273-0979-2010-01321-5), *Multivariate stable polynomials: theory and applications*; [Gurvits 2006](https://doi.org/10.1145/1132516.1132578), *Hyperbolic polynomials approach to Van der Waerden/Schrijver-Valiant like conjectures*


