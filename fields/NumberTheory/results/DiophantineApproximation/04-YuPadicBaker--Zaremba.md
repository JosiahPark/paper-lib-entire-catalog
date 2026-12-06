# Diophantine Approximation — YuPadicBaker – Zaremba

Area `PaperLib.NumberTheory.DiophantineApproximation` of DeepMind's PaperLib: 296 modules, 7,081 public theorems, 1,163 definitions. This file is part 4 of 4 (32 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `YuPadicBaker` | 5 | Coordinate-Ring Bridge and Baker–Yu Multiplicity Obstruction |
| `YuPadicBounds` | 8 | Quantitative Inequalities and Extrapolation Step Bounds for Kunrui Yu's Theorem |
| `YuPadicBox` | 19 | Weighted Boxes, Vaaler Cube-Slicing, and Lattice Box Counting |
| `YuPadicCases` | 4 | Refutation of the Four Multiplicity-Obstruction Cases for Kunrui Yu's Theorem |
| `YuPadicCovolume` | 37 | Weighted Euclidean Covolumes for Kunrui Yu's Theorem |
| `YuPadicCube` | 6 | Prékopa–Leindler Cube-Slice Ratios and Quotient Sumset Box Bounds |
| `YuPadicDeriv` | 30 | Invariant Derivations, Graded Translations, and Jacobian Rank for Yu's Multiplicity Estimate |
| `YuPadicExtraction` | 16 | Regular-Sequence Extraction and Graded Local Length for Yu's Theorem |
| `YuPadicExtrap` | 8 | Auxiliary $v$-Adic Series and Baker–Schwarz Extrapolation |
| `YuPadicFeldman` | 25 | Feldman Polynomials, Binomial Expansions, and Archimedean/$v$-Adic Bounds |
| `YuPadicGeometry` | 6 | Quotient-Sumset and Graded Quotient Dimension Bounds for Kunrui Yu's Theorem |
| `YuPadicGraded` | 10 | Graded Cutting, Prime Filtrations, and Asymptotic Binomial Extraction |
| `YuPadicLattice` | 16 | Arithmetic Lattice, Optimal Sublattice, Rank-One Bound, and Mod-`p` Unimodular Coordinates |
| `YuPadicLength` | 6 | Local Length Bounds for Yu's Multiplicity Estimate |
| `YuPadicLocal` | 57 | Local $\mathfrak{p}$-Adic Analysis for Kunrui Yu's Theorem |
| `YuPadicLogarithms` | 58 | Kunrui Yu's $p$-Adic Linear Forms in Logarithms and Coates–Győry Effective $S$-Unit Bounds |
| `YuPadicMinkowski` | 12 | Minkowski Covering, Ball Counting, and Quotient Sumsets for Kunrui Yu's Theorem |
| `YuPadicMultiplicity` | 1 | Multiplicity Estimate on `G_a × G_m^r` for Kunrui Yu's Theorem |
| `YuPadicOrbit` | 3 | Translation-Orbit Distinctness for Yu's Multiplicity Estimate |
| `YuPadicParams` | 101 | Explicit Parameter System for Kunrui Yu's $p$-Adic Linear Forms Bound (under standard Lean axioms) |
| `YuPadicProjection` | 3 | Orthogonal Lattice Projection and Korkine–Zolotarev Projection Bases |
| `YuPadicProof` | 1 | Proof Assembly for Kunrui Yu's $p$-Adic Linear Forms in Logarithms Bound |
| `YuPadicRing` | 37 | Coordinate Ring and Graded Blowup for Yu's Multiplicity Estimate |
| `YuPadicSchwarz` | 25 | Shifted `p`-Adic Power Series and CRT Hermite Schwarz Lemma |
| `YuPadicSeries` | 57 | Nonarchimedean Order API and `p`-Adic Exp/Log |
| `YuPadicSharp` | 16 | Sharp $p$-Adic Valuation Bounds of Kunrui Yu |
| `YuPadicSiegel` | 7 | Siegel Construction and Liouville Bound for Yu's Theorem |
| `YuPadicSlice` | 9 | Unit-Ball Volume Ratios and Coordinate-Slice Covolumes |
| `YuPadicTaylor` | 15 | Iterated Derivations and Taylor Local Length Bounds |
| `Zaharescu` | 7 | Zaharescu's Quadratic Diophantine Approximation Theorem |
| `Zaremba/Basic` | 39 | Zaremba's Conjecture, Small-Denominator Optimality, and Niederreiter's Prime-Power Bounds |
| `Zaremba/KorobovBound` | 24 | Korobov Bounds and the Moshchevitin–Murphy–Shkredov Theorem on Zaremba's Conjecture |

### Coordinate-Ring Bridge and Baker–Yu Multiplicity Obstruction

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicBaker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicBaker.lean) · 5 public theorems · 1 definitions · 788 lines

This module connects the extrapolated vanishing of `auxPsi` from `YuPadicExtrap` to the algebraic multiplicity estimate `yu_multiplicity_estimate` from `YuPadicMultiplicity`:

1. Coordinate-ring auxiliary polynomial `auxCoordPoly`, membership in `yuDegOneSubmodule`, and nonvanishing `auxCoordPoly_ne_zero`.
2. Exact iterated-derivation and origin-evaluation identity `yuEvalOrigin_coordTranslate_iterDeriv_auxCoordPoly`.
3. Full-rank determinant witness `exists_det_ne_zero_of_ker_eq_span`.
4. The complete Baker–Yu multiplicity obstruction theorem `yu_baker_multiplicity_obstruction`.

**Public declarations** (extracted from source; the module docstring lists none)

`auxCoordPoly`, `auxCoordPoly_mem_degOne`, `auxCoordPoly_ne_zero`, `yuEvalOrigin_coordTranslate_iterDeriv_auxCoordPoly`, `exists_det_ne_zero_of_ker_eq_span`, `yu_baker_multiplicity_obstruction`

**Literature-linked results**

- *theorem, close match* — Links iterated derivations of the translated coordinate-ring auxiliary polynomial to extrapolated vanishing and derives the four-case multiplicity obstruction. (4 declarations; Yu 2007; Yu 1999; Wustholz 1989)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*


### Quantitative Inequalities and Extrapolation Step Bounds for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicBounds.lean) · 8 public theorems · 1 definitions · 1,418 lines

This module defines `yuTargetConst` (definitionally identical to `NumberField.yuPadicConst`) and proves all quantitative inequalities needed for Kunrui Yu's (2007) $p$-adic linear forms in logarithms theorem:

- `yu_trivial_bound_le`: discharges the case `¬ (e < (p - 1) * ord)`.
- `yu_r1_bound_le`: discharges the rank-`1` optimal-sublattice case `r = 1`.
- `yu_hstep_bound_holds`: verifies the full `K`-step Schwarz extrapolation inequality `hstep_bound` required by `yu_baker_multiplicity_obstruction`, combining the four Siegel/extrapolation budgets (left branch of `min`) with the target-constant dominance bound (right branch of `min`).

**Public declarations** (extracted from source; the module docstring lists none)

`yuTargetConst`, `yuTargetConst_def`, `yuTargetConst_zero_d`, `yuTargetConst_zero_e`, `yu_trivial_bound_le`, `yu_r1_bound_le`, `yu_step_bound_left`, `yu_W_le_target`, `yu_hstep_bound_holds`

**Literature-linked results**

- *theorem, close match* — Discharges the trivial small-order case, rank-1 sublattice case, and inductive K-step Schwarz extrapolation inequality for Kunrui Yu's theorem. (5 declarations; Yu 2007; Yu 1999; Yu 1998)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Yu 1998](https://doi.org/10.1515/crll.1998.090), *P-adic logarithmic forms and group varieties I*


### Weighted Boxes, Vaaler Cube-Slicing, and Lattice Box Counting

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicBox.lean) · 19 public theorems · 2 definitions · 760 lines

This module defines `ℓ_∞` weighted boxes `weightedBox h Λ U = {x ∈ Λ | ∀ j, |(weightedEmbed h x) j| ≤ U}` and the unit cube-slice volume `cubeSliceVol h Λ` in `latSpan h Λ`, proves Vaaler's lower bound `2 ^ finrank ℤ Λ ≤ cubeSliceVol h Λ`, and establishes Minkowski counting and `t`-fold sumset inclusions for `weightedBox h Λ U`.

**Public declarations** (extracted from source; the module docstring lists none)

`weightedBox`, `mem_weightedBox`, `zero_mem_weightedBox`, `weightedBall_subset_weightedBox`, `weightedBox_subset_weightedBall`, `finite_weightedBox`, `sumset_weightedBox_subset`, `cubeSliceVol`, `cubeSliceVol_def`, `cubeSlice_subset_closedBall`, `cubeSlice_measure_lt_top`, `two_pow_finrank_le_volume_real_cubeSlice`, `two_pow_finrank_le_cubeSliceVol`, `cubeSliceVol_pos`, `latSpan_bot`, `cubeSliceVol_bot`, `cubeSliceVol_le_unitBallVol_mul_sqrt_pow`, `lattice_box_ncard_ge`, `lattice_box_ncard_le`, `lattice_box_sumset_mem`, `weightedBox_minkowski_bounds`

**Literature-linked results**

- *theorem, close match* — Proves Vaaler's cube-slicing inequality and two-sided Minkowski lattice-point counting bounds for weighted boxes. (4 declarations; Vaaler 1979; Yu 2007; Cassels 1959)

**Sources**: [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Vaaler 1979](https://doi.org/10.2140/pjm.1979.83.543), *A geometric inequality with applications to linear forms*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Refutation of the Four Multiplicity-Obstruction Cases for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicCases` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicCases.lean) · 4 public theorems · 0 definitions · 776 lines

This module proves that none of the four numerical disjuncts produced by `yu_baker_multiplicity_obstruction` can hold for the explicit parameter system defined in `YuPadicParams`:

- `yu_not_case1`: refutes the pure-torus obstruction (`1 ≤ dT ≤ r - 1`).
- `yu_not_case2`: refutes the mixed torus/polynomial obstruction (`1 ≤ dT ≤ r`).
- `yu_not_case3`: refutes the sublattice-quotient obstruction (`r' ≤ r - 1`, `dT ≤ r'`).
- `yu_not_case4`: refutes the mixed sublattice-quotient/polynomial obstruction (`r' ≤ r - 1`, `dT ≤ r'`).

**Public declarations** (extracted from source; the module docstring lists none)

`yu_not_case1`, `yu_not_case2`, `yu_not_case3`, `yu_not_case4`

**Literature-linked results**

- *theorem, close match* — Refutes each of the four numerical multiplicity-obstruction disjuncts under the explicit parameter system for Kunrui Yu's p-adic linear forms bound. (4 declarations; Yu 2007; Yu 1999; Wustholz 1989)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*


### Weighted Euclidean Covolumes for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicCovolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicCovolume.lean) · 37 public theorems · 9 definitions · 1,099 lines

This module develops the (under standard Lean axioms) Euclidean geometry of sublattices of `ℤ^n` equipped with positive diagonal weights `h : Fin n → ℝ`:

1. Explicit unit-ball volume `unitBallVol k = (√π)^k / Γ(k/2 + 1)` with recurrence and sharp elementary bounds `2^k ≤ unitBallVol k * k!` and `unitBallVol r ≤ 2^(r - r') * unitBallVol r'`.
2. Weighted Euclidean embedding `weightedEmbed h : (Fin n → ℤ) →ₗ[ℤ] EuclideanSpace ℝ (Fin n)` and sublattice covolume `latCovolume h Λ`, with basis-independence, Cauchy–Binet Plücker formula, lower bound `δ^k ≤ latCovolume h Λ`, index scaling, existence of `A^rank * covolume` minimizers, orthogonal-block Gram factorization, and hyperplane covolume bound.

**Public declarations** (extracted from source; the module docstring lists none)

`unitBallVol`, `unitBallVol_zero`, `unitBallVol_one`, `unitBallVol_two`, `unitBallVol_pos`, `unitBallVol_add_two`, `two_pow_le_unitBallVol_mul_factorial`, `unitBallVol_succ_le_two_mul`, `unitBallVol_le_two_pow_mul`, `volume_real_closedBall_eq_unitBallVol`, `weightedEmbed`, `weightedEmbed_apply`, `weightedEmbed_injective`, `norm_weightedEmbed_ge_of_ne_zero`, `linearIndependent_weightedEmbed`, `latSpan`, `mem_latSpan_of_mem`, `latSpan_mono`, `latSpanBasis`, `latSpanBasis_apply`, `finrank_latSpan`, `latCovolume`, `latIso`, `latRealize`, `latRealizeMap`, `latRealizeMap_eq_latIso`, `norm_latRealizeMap`, `inner_latRealizeMap`, `latRealizeMap_injective`, `range_latRealizeMap`, `latRealizeRealBasis`, `latRealizeRealBasis_apply`, `latRealize_eq_span_basis`, `discreteTopology_latRealize`, `isZLattice_latRealize`, `latCovolume_sq_eq_det_gram`, `covolume_latRealize_eq_latCovolume`, `latCovolume_pos`, `latCovolume_bot`, `latCovolume_top` …

**Literature-linked results**

- *theorem, close match* — Proves the Cauchy-Binet/Plucker formula for weighted lattice covolumes, index multiplicativity, attainment of minimal covolumes, and linear-form kernel covolume bounds. (4 declarations; Yu 2007; Cassels 1959; Bombieri & Vaaler 1983)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Bombieri & Vaaler 1983](https://doi.org/10.1007/bf01393823), *On Siegel's lemma*


### Prékopa–Leindler Cube-Slice Ratios and Quotient Sumset Box Bounds

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicCube.lean) · 6 public theorems · 0 definitions · 1,060 lines

This module proves the two key geometric volume estimates for weighted `ℓ_∞` boxes:

1. `cubeSliceVol_slice_ratio` and `cubeSliceVol_div_latCovolume_le`: via Fubini along `latSpan h M_J ⊕ (latSpan h M_J)ᗮ`, Prékopa–Leindler central-slice maximality, and the exact coordinate-projection determinant identity, `((∏ j ∈ J, h j) / 2 ^ J.card) * (cubeSliceVol h Λ₀ / V(Λ₀)) ≤ cubeSliceVol h M_J / V(M_J)`.
2. `quotient_inter_sumset_box_ncard_ge`, `inter_sumset_box_ncard_ge`, and `quotient_inter_sumset_box_two_pow_ncard_ge`: unified quotient-sumset lower bounds on `mkQ Λ₁ '' (N ∩ sumset t (weightedBox h Λ₀ U))` yielding `cubeSliceVol h N` when `Λ₁ = ⊥` and `2 ^ d` for general saturated `Λ₁ ≤ N`.

**Public declarations** (extracted from source; the module docstring lists none)

`cubeSliceVol_slice_ratio`, `cubeSliceVol_slice_ratio_delta`, `cubeSliceVol_div_latCovolume_le`, `quotient_inter_sumset_box_ncard_ge`, `inter_sumset_box_ncard_ge`, `quotient_inter_sumset_box_two_pow_ncard_ge`

**Literature-linked results**

- *theorem, close match* — Proves Fubini and Prekopa-Leindler central-slice volume-to-covolume ratio inequalities and quotient sumset lattice-box cardinality lower bounds. (5 declarations; Leindler 1972; Vaaler 1979; Yu 2007)

**Sources**: [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Leindler 1972](https://doi.org/10.1007/978-3-0348-7283-6_17), *On a Certain Converse of Hölder’s Inequality*; [Vaaler 1979](https://doi.org/10.2140/pjm.1979.83.543), *A geometric inequality with applications to linear forms*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Invariant Derivations, Graded Translations, and Jacobian Rank for Yu's Multiplicity Estimate

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicDeriv.lean) · 30 public theorems · 6 definitions · 1,100 lines

This module builds the commuting invariant derivations and graded translations on `YuCoordRing` and `YuGradedRing`, together with the characteristic-zero Jacobian rank theorem:

1. **Invariant derivations** `coordDerivX = ∂_X` and `coordDerivWeight w : X^ℓ e^x ↦ w(x) X^ℓ e^x`, commuting pairwise, preserving `V₁^m`, and lifting degree-preservingly via `liftGradedDeriv` to `YuGradedRing` while killing `T_R`.
2. **Character translations** `coordTranslate χ s : X ↦ X + s, e^x ↦ χ(x)^s e^x`, commuting with all invariant derivations and lifting via `gradedTranslate` to graded automorphisms of `YuGradedRing`.
3. **Jacobian rank theorem** `jacobian_rank_ge_of_derivs`: over a characteristic-zero field `k`, any `m` derivations `D_i` of `YuCoordRing k Λ₀` that are linearly independent modulo `P` produce a Jacobian span of dimension `≥ m - (trdeg_k κ(P) - δ)` where `δ = 1` whenever the `D_i` simultaneously kill an element whose image in `κ(P)` is transcendental over `k`.

**Public declarations** (extracted from source; the module docstring lists none)

`coordDerivX`, `coordDerivX_coordMon`, `coordDerivX_coordX`, `coordDerivX_coordExp`, `coordDerivWeight`, `coordDerivWeight_coordMon`, `coordDerivWeight_coordX`, `coordDerivWeight_coordExp`, `coordDerivX_comm_coordDerivWeight`, `coordDerivWeight_comm`, `coordDerivX_mapsTo_degOne`, `coordDerivWeight_mapsTo_degOne`, `deriv_mapsTo_pow`, `liftGradedDeriv`, `coe_liftGradedDeriv_coeff`, `liftGradedDeriv_X`, `liftGradedDeriv_monomial`, `liftGradedDeriv_comm`, `coordTranslate`, `coordTranslate_coordX`, `coordTranslate_coordExp`, `coordTranslate_coordMon`, `coordTranslate_trans`, `coordTranslate_zero`, `coordTranslate_symm`, `coordTranslate_comm_coordDerivX`, `coordTranslate_comm_coordDerivWeight`, `coordTranslate_mapsTo_degOne`, `gradedTranslate`, `coe_gradedTranslate_coeff`, `gradedTranslate_mem_grade`, `gradedTranslate_homogenizeIdeal`, `gradedTranslate_comm_liftGradedDeriv`, `derivation_eq_zero_of_transcendenceBasis`, `jacobian_rank_ge_of_derivs`

**Literature-linked results**

- *theorem, close match* — Proves commutativity of translations with invariant derivations and the characteristic-zero Jacobian rank lower bound via transcendence bases. (5 declarations; Wustholz 1989; Philippon 1986; Yu 2007)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Philippon 1986](https://doi.org/10.24033/bsmf.2060), *Lemmes de zéros dans les groupes algébriques commutatifs*


### Regular-Sequence Extraction and Graded Local Length for Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicExtraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicExtraction.lean) · 16 public theorems · 4 definitions · 1,072 lines

This module provides the extraction and local-length machinery for Yu's multiplicity estimate:

1. `yuEvalOrigin` and `yuDerivs`: origin evaluation and commuting derivations on `YuCoordRing k Λ₀`.
2. `exists_regular_seq_and_prime`: Cohen–Macaulay regular-sequence induction with linear prime avoidance, extracting a weakly regular sequence `g : Fin j → V₁` and a minimal prime `P` of height `j` whose translates `P_s = τ_{-s}(P)` satisfy mixed-order vanishing.
3. `linearIndependent_yuDerivs_resField` and `exists_jacobian_submatrix`: full-rank Jacobian extraction modulo `P`.
4. `homogenizeIdeal_mem_minimalPrimes`, `length_homogenizeIdeal_ge_prod`, and `length_homogenizeIdeal_ge_prod_weighted`: transferring minimal primes and mixed-order local length lower bounds directly into `YuGradedRing k Λ₀ L₀ Ω`.

**Public declarations** (extracted from source; the module docstring lists none)

`yuEvalOrigin`, `yuEvalOrigin_coordX`, `yuEvalOrigin_coordExp`, `yuEvalOrigin_coordMon`, `yuDerivs`, `yuDerivs_zero`, `yuDerivs_succ`, `yuDerivs_comm`, `yuDerivs_mapsTo_degOne`, `coordTranslate_comm_yuDerivs`, `iterDeriv_comp_embedding`, `deriv_aeval`, `exists_regular_seq_and_prime`, `linearIndependent_yuDerivs_resField`, `exists_jacobian_submatrix`, `homogenizeIdeal_mem_minimalPrimes`, `localizedQuotLength`, `length_homogenizeIdeal_ge_prod`, `length_homogenizeIdeal_ge_prod_weighted`

**Literature-linked results**

- *theorem, close match* — Constructs a weakly regular sequence and minimal prime via prime avoidance and proves weighted local length lower bounds for homogenized ideals. (5 declarations; Wustholz 1989; Philippon 1986; Yu 2007)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Philippon 1986](https://doi.org/10.24033/bsmf.2060), *Lemmes de zéros dans les groupes algébriques commutatifs*


### Auxiliary $v$-Adic Series and Baker–Schwarz Extrapolation

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicExtrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicExtrap.lean) · 8 public theorems · 2 definitions · 788 lines

This module provides the analytic side of the extrapolation loop for Kunrui Yu's $p$-adic linear forms in logarithms bound:

1. Multinomial factorial expansion `sum_mul_pow_div_factorial` over `multiTupleEq m j`.
2. Auxiliary $v$-adic power series `auxSeries` with decay `HasDecay v _ (yuRho p e) (2 * L₀ * ρ)`.
3. Exponential approximation error `orderGe_padicExp_sum_w_sub_zpow` and exact Taylor shift decomposition `coeff_shiftSeries_auxSeries_eq`.
4. Forward and backward bridges (`orderGe_coeff_shiftSeries_auxSeries_of_vanish`, `auxPsi_eq_zero_of_orderGe_shiftSeries`) and `K`-round Schwarz extrapolation (`extrapolation_auxPsi_eq_zero`).

**Public declarations** (extracted from source; the module docstring lists none)

`multiTupleEq`, `mem_multiTupleEq`, `sum_mul_pow_div_factorial`, `auxSeries`, `hasDecay_auxSeries`, `orderGe_padicExp_sum_w_sub_zpow`, `coeff_shiftSeries_auxSeries_eq`, `orderGe_coeff_shiftSeries_auxSeries_of_vanish`, `auxPsi_eq_zero_of_orderGe_shiftSeries`, `extrapolation_auxPsi_eq_zero`

**Literature-linked results**

- *theorem, close match* — Proves analytic decay, v-adic exponential approximation accuracy, and extrapolated vanishing of the auxiliary function auxPsi. (5 declarations; Yu 2007; Yu 1999; Yu 1998)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*; [Yu 1998](https://doi.org/10.1515/crll.1998.090), *P-adic logarithmic forms and group varieties I*


### Feldman Polynomials, Binomial Expansions, and Archimedean/$v$-Adic Bounds

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicFeldman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicFeldman.lean) · 25 public theorems · 9 definitions · 1,119 lines

This module defines and analyzes the generalized binomial and Feldman polynomials needed for Kunrui Yu's $p$-adic linear forms in logarithms bound:

1. Generalized binomial polynomials `binomPoly`, integer binomial values `intChoose`, and Feldman polynomials `feldmanPoly kF ℓ`.
2. Explicit scaled integer shift polynomials `feldmanShiftScaledInt` and integer coefficients `feldmanShiftInt kF ℓ s m = d_{kF}^m * (taylor s (feldmanPoly kF ℓ)).coeff m`, where `d_{kF} = Nat.lcmUpto kF`.
3. Chebyshev's linear bound `Real.log (Nat.lcmUpto k : ℝ) ≤ 2.9 * k`.
4. Exact nonnegative integer expansion `binomMulPowCoeff` for `X^σ * binomPoly τ`, yielding the exact integer identity `z^σ * intChoose z τ = ∑ κ, c(τ, σ, κ) * intChoose z κ`.
5. $L^1$-norm archimedean bounds on shifted Feldman polynomials (`abs_feldmanShiftInt_le`) and product integer binomial bounds via weighted AM-GM (`prod_abs_intChoose_le`).
6. $v$-adic decay `hasDecay_feldmanPoly` and denominator-valuation bounds `orderGe_taylor_feldmanPoly_coeff`.

**Public declarations** (extracted from source; the module docstring lists none)

`binomPoly`, `intChoose`, `feldmanPoly`, `binomPoly_zero`, `intChoose_zero`, `intChoose_ofNat`, `natDegree_binomPoly`, `leadingCoeff_binomPoly`, `binomPoly_ne_zero`, `natDegree_feldmanPoly`, `feldmanPoly_ne_zero`, `eval_binomPoly_int`, `eval_binomPoly_nat`, `taylor_binomPoly`, `binomScaledInt`, `binomShiftScaledInt`, `feldmanShiftScaledInt`, `feldmanShiftInt`, `cast_feldmanShiftInt`, `log_lcmUpto_le`, `binomMulPowCoeff`, `binomMulPowCoeff_zero`, `binomMulPowCoeff_eq_zero_of_lt`, `binomMulPowCoeff_eq_zero_of_gt`, `X_pow_mul_binomPoly`, `pow_mul_intChoose`, `polyL1`, `polyL1_nonneg`, `abs_coeff_le_polyL1`, `abs_feldmanShiftInt_le`, `abs_intChoose_le`, `prod_abs_intChoose_le`, `hasDecay_feldmanPoly`, `orderGe_taylor_feldmanPoly_coeff`

**Literature-linked results**

- *theorem, close match* — Proves explicit archimedean size bounds on scaled integer Feldman shift coefficients and v-adic decay bounds for Feldman Taylor expansions. (4 declarations; Fel'dman 1968; Yu 2007; Yu 1999)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Fel'dman 1968](https://doi.org/10.1070/sm1968v006n03abeh001067), *Improved estimate for a linear form of the logarithms of algebraic numbers*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*


### Quotient-Sumset and Graded Quotient Dimension Bounds for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicGeometry.lean) · 6 public theorems · 4 definitions · 1,314 lines

This module builds the bridge between lattice geometry (`YuPadicCube`, `YuPadicSlice`, `YuPadicProjection`) and the graded coordinate ring (`YuPadicRing`, `YuPadicGraded`) for the multiplicity estimate:

1. `algSublattice_of_prime`: the algebraic torus sublattice `Λ₁(P) ≤ Λ₀` is saturated.
2. `trdeg_split_coordX`: decomposition `d₀ = d_T + δ_X` with `δ_X ∈ {0, 1}` and an explicit polynomial in `P` witnessing `δ_X = 0` for `YuPadicOrbit`.
3. `exists_quotientPiece_lower_bound_transc` (Cases 1 & 2, Prékopa–Leindler cube-slice ratio) and `exists_quotientPiece_lower_bound_alg` (Cases 3 & 4, Vaaler cube-slicing + Korkine–Zolotarev projection basis): sharp lower bounds on `finrank k (quotientPiece (homogenizeIdeal P) m)` over `weightedBox h Λ₀ U` with zero `ω_r / ω_{d_T}` or factorial loss.

**Public declarations** (extracted from source; the module docstring lists none)

`algSublattice_of_prime`, `trdeg_split_coordX`, `coordXFactor`, `coordXFactor_of_transc`, `coordXFactor_of_alg`, `yuQuotientPieceDim`, `exists_quotientPiece_lower_bound_transc`, `exists_quotientPiece_lower_bound_alg`

**Literature-linked results**

- *theorem, close match* — Proves saturation of the torus sublattice attached to a prime ideal, splits transcendence degree into torus and additive parts, and establishes asymptotic quotient-piece lower bounds. (4 declarations; Wustholz 1989; Philippon 1986; Yu 2007)

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*; [Philippon 1986](https://doi.org/10.24033/bsmf.2060), *Lemmes de zéros dans les groupes algébriques commutatifs*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Graded Cutting, Prime Filtrations, and Asymptotic Binomial Extraction

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicGraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicGraded.lean) · 10 public theorems · 1 definitions · 1,307 lines

This module develops the commutative-algebra infrastructure used in the weighted multiplicity estimate for Kunrui Yu's theorem:

1. **Degree-1 cutting and binomial-sum telescoping** (`finrank_quotientPiece_mono_of_nonZeroDivisor`, `finrank_quotientPiece_add_span_singleton`, `sum_choose_le_of_iterated_sum`): cutting a homogeneous quotient by a degree-1 non-zerodivisor drops the graded dimension by one finite difference, and iterating `c` times yields the exact binomial-weighted sum bound.
2. **Homogeneous prime filtration** (`exists_homogeneous_prime_filtration`): every homogeneous quotient `R ⧸ I` of a Noetherian `ℕ`-graded `k`-algebra has a finite homogeneous prime filtration whose multiplicity at any minimal prime `p` is at least the localized length `Module.length R_p (R ⧸ I)_p`.
3. **Asymptotic Chu–Vandermonde extraction** (`leading_coeff_le_of_sum_choose_le`): extracts the exact leading-coefficient inequality `C₁ * d! / (c + d)! ≤ C₂` from a binomial-weighted sum.

**Public declarations** (extracted from source; the module docstring lists none)

`finrank_quotientPiece_mono_of_nonZeroDivisor`, `finrank_quotientPiece_add_span_singleton`, `finrank_quotientPiece_add_span_singleton_zero`, `finrank_quotientPiece_anti`, `sum_finrank_quotientPiece_le_of_step`, `sum_choose_le_of_iterated_sum`, `exists_homogeneous_prime_filtration`, `sum_choose_mul_choose`, `tendsto_choose_add_div_pow`, `leading_coeff_le_of_sum_choose_le`

**Literature-linked results**

- *theorem, close match* — Proves graded dimension drops under degree-1 cutting, existence of homogeneous prime filtrations, and asymptotic leading-coefficient bounds. (5 declarations; Matsumura 1987; Eisenbud 1995; Wustholz 1989)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*


### Arithmetic Lattice, Optimal Sublattice, Rank-One Bound, and Mod-`p` Unimodular Coordinates

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicLattice.lean) · 16 public theorems · 4 definitions · 1,472 lines

This module constructs the arithmetic lattice machinery for Kunrui Yu's `p`-adic linear forms in logarithms bound:

1. **Arithmetic lattice `yuArithLattice`**: the sublattice `M ≤ ℤ^n` of exponent vectors `x` with `v(∏ j, α j ^ x j - 1) < 1`. Its index in `ker(localValHom v α)` divides `p ^ f - 1`, giving covolume bounds via `latCovolume_ker_linearForm_le`.
2. **Optimal sublattice `Λ₀ ≤ M`**: minimizing `A ^ (rank Λ) * V_Λ` among sublattices containing `b`, automatically saturated in `M` and `p`-saturated in `ℤ^n`.
3. **Base case `r = 1`**: explicit upper bound on `localOrder v (∏ j, α j ^ b j - 1)` when `Module.finrank ℤ Λ₀ = 1`.
4. **Mod-`p` unimodular coordinates `I = insert i₀ J`** and exact `p`-adic linear form decomposition `L_p(λ) = ∑_{a ∈ J} δ_a(λ) η_a + λ_{i₀} ε` with `OrderGe v (η a) (yuR p e)` and `compOrder v ε = ord_v(Ξ) + e * j_0 - e * v_0`.

**Public declarations** (extracted from source; the module docstring lists none)

`localValHom`, `localValHom_apply`, `valuation_prod_zpow_eq_one_of_ker`, `yuArithLattice`, `mem_yuArithLattice`, `yuArithLattice_le_ker_localValHom`, `relIndex_yuArithLattice_dvd`, `finrank_and_covolume_yuArithLattice`, `mem_yuArithLattice_of_prime_smul`, `exists_optimal_sublattice`, `optimal_weighted_covolume_le`, `yuQ_pow_props`, `localOrder_le_of_finrank_eq_one`, `exists_mod_p_unimodular_coords`, `padicLogLatticeHom`, `padicLogLatticeHom_apply`, `orderGe_padicLogLatticeHom`, `exists_linear_form_decomp`, `abs_delta_le`

**Literature-linked results**

- *theorem, close match* — Proves divisibility of the arithmetic-lattice index by p^f - 1, existence and covolume control of an optimal sublattice, the rank-1 bound, and linear-form decomposition. (5 declarations; Yu 2007; Yu 1999; Yu 1998)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Yu 1998](https://doi.org/10.1515/crll.1998.090), *P-adic logarithmic forms and group varieties I*


### Local Length Bounds for Yu's Multiplicity Estimate

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicLength.lean) · 6 public theorems · 5 definitions · 1,487 lines

This module proves the three local length theorems bridging the Taylor local length bound (`YuPadicTaylor.length_localizedModule_ge_choose`) and the multiplicity estimate:

1. `length_localizedModule_pow_le`: Lech-type upper bound `length R_p (R ⧸ I^k)_p ≤ ((k + c - 1).choose c) * length R_p (R ⧸ I)_p` for any `c`-generated ideal `I`.
2. `length_localizedModule_ge_pow` (Case I, unweighted): `((T₁ + 1)^t : ℕ∞) ≤ length R_p (R ⧸ I)_p` for a `t`-generated ideal `I` vanishing to order `≤ T₁` along `t` derivations with non-vanishing Jacobian determinant mod `p`.
3. `length_localizedModule_ge_pow_weighted` (Case II, weighted): `((T₁ + 1)^t : ℕ∞) ≤ length R_p (R ⧸ I)_p` for a `(t + 1)`-generated ideal `I` vanishing to order `≤ T₁` along `t` derivations killing `a_t ∈ p`, with an extra derivation `D_extra` satisfying `D_extra a_t ∉ p` and non-vanishing `t × t` Jacobian determinant mod `p`, proved via the flat radical extension `S = AdjoinRoot (X^(T₁+1) - C a_t)` and Case I's Taylor bound.

**Public declarations** (extracted from source; the module docstring lists none)

`length_localizedModule_pow_le`, `iterDeriv_mem_of_pow`, `length_localizedModule_ge_pow`, `length_localizedModule_ge_prod`, `length_localizedModule_ge_prod_weighted`, `length_localizedModule_ge_pow_weighted`

**Literature-linked results**

- *theorem, close match* — Proves Lech's ideal-power length upper bound and weighted/unweighted localized quotient length lower bounds under iterated derivation vanishing. (5 declarations; Lech 1960; Wustholz 1989; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Lech 1960](https://doi.org/10.1007/bf02591323), *Note on multiplicities of ideals*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*


### Local $\mathfrak{p}$-Adic Analysis for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicLocal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicLocal.lean) · 57 public theorems · 8 definitions · 972 lines

This module provides the (under standard Lean axioms) local $\mathfrak{p}$-adic machinery needed in the proof of Kunrui Yu's bound `NumberField.yu_padicLogarithms_bound`:

1. Exact ramification/inertia valuation bridge for height-one primes `v` of `𝓞 K` lying over a rational prime `p`, together with the `v`-adic Liouville evaluation bound from `TauCeti`.
2. The `ρ`-free prime-power step choice `(q, r_k, ρ)` satisfying `1/2 ≤ ρ`, `q / ρ ≤ 2`, `(e / (p - 1)) / ρ ≤ 1`, `ρ ≤ 2 e`, `1 / (ρ f log p) ≤ 2 / log 3`, and `q / (ρ f log p) ≤ 2 / log 2`, together with exact Lifting-the-Exponent and root-of-unity exclusion on `v.adicCompletion K`.

**Public declarations** (extracted from source; the module docstring lists none)

`localOrder`, `compOrder`, `localOrder_zero`, `localOrder_one`, `compOrder_zero`, `compOrder_one`, `compOrder_neg`, `compOrder_inv`, `compOrder_algebraMap`, `compOrder_mul`, `compOrder_div`, `compOrder_pow`, `compOrder_zpow`, `valued_eq_exp_neg_compOrder`, `valued_le_exp_neg_iff`, `valued_lt_exp_neg_iff`, `valued_le_exp_neg_of_real_le`, `real_le_compOrder_of_valued_le`, `valued_add_le_exp_neg`, `valued_sub_le_exp_neg`, `valued_mul_le_exp_neg`, `valued_sum_le_exp_neg`, `valued_intCast_le_one`, `compOrder_add_eq_left_of_lt`, `valued_add_eq_of_lt_compOrder`, `valuation_natCast_prime`, `localOrder_natCast_prime`, `compOrder_natCast_prime`, `valuation_intCast_eq_one_of_not_dvd`, `compOrder_intCast_eq`, `compOrder_natCast_eq`, `absNorm_asIdeal_eq_pow_inertiaDeg`, `localOrder_aeval_mul_le`, `abs_localOrder_mul_le_absLogHeight₁`, `yuStepSeq`, `yuStepSeq_pos`, `yuStepSeq_strictMono_add`, `yuStepSeq_ge_succ`, `exists_yuStepSeq_gt`, `yuStepIdx₀` …

**Literature-linked results**

- *theorem, close match* — Proves rho-free prime-power step inequalities and exact p-adic lifting-the-exponent order formulas in local completions. (5 declarations; Yu 2007; Yu 1999; Robert 2000)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*


### Kunrui Yu's $p$-Adic Linear Forms in Logarithms and Coates–Győry Effective $S$-Unit Bounds

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicLogarithms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicLogarithms.lean) · 58 public theorems · 8 definitions · 1,404 lines

Flags: 4 results depend on megatheorems · 1 formalization caveat

This module registers Kunrui Yu's (2007) explicit $\mathfrak{p}$-adic valuation bound for multiplicative forms $\prod_{j=1}^n \alpha_j^{b_j} - 1$ over number fields as a canonical `PaperLib` megatheorem, develops its (under standard Lean axioms) additive valuation, modified height, and structural-constant API, proves unconditional (under standard Lean axioms) base-case witnesses and hypothesis-sharpness counterexamples (multiplicative dependence and a Lifting-the-Exponent unbounded-order family), and deduces `@[megatheorem_corollary]` consequences including the rational specialization, direct discharge of `TauCeti.abs_padicValRat_le_of_add_eq_one` for rational $S$-unit equations, and the Coates–Győry effective upper bounds for coprime $S$-smooth integer triples $a + b = c$, reduced `abc` triples, and heights of solutions to the rational $S$-unit equation $u + v = 1$.

**Main declarations**

- `NumberField.padicOrder`, `NumberField.padicOrder_def`, `NumberField.padicOrder_rat_eq_padicValRat`, `NumberField.under_int_asIdeal_rat`, `NumberField.ramificationIdx_int_rat`, `NumberField.inertiaDeg_int_rat`: proved in Lean with standard axioms, additive $\mathfrak{p}$-adic valuation $\mathrm{ord}_{\mathfrak{p}}(x) = -\log(v(x))$ on any number field $K$, with algebraic rules and canonical identification over $\mathbb{Q}$ with `padicValRat`.
- `NumberField.yuMaxExponent`, `NumberField.yuModifiedLogHeight`, `NumberField.yuPadicConst`, `NumberField.ratSUnitPadicConst`, `NumberField.sUnitLogConst`, `NumberField.sUnitPillaiBound`: proved under standard Lean axioms, definitions of Yu's modified exponent $B(b) = \max(\max_j |b_j|, 3)$, modified height $h'_{\mathfrak{p}}(\alpha) = \max(h(\alpha), f_{\mathfrak{p}} (\log p) / d, 1 / d)$, explicit structural constant $C_{\mathrm{Yu}}(n, d, e, f, p)$, and the derived rational $S$-unit and Coates–Győry bounds, together with positivity and monotonicity APIs.
- `NumberField.yu_padicLogarithms_bound`: canonical `megatheorem` asserting Kunrui Yu's $\mathfrak{p}$-adic upper bound $\mathrm{ord}_{\mathfrak{p}}(\prod_j \alpha_j^{b_j} - 1) \le C_{\mathrm{Yu}}(n, d, e, f, p) (\log B(b)) \prod_j h'_{\mathfrak{p}}(\alpha_j)$.
- `NumberField.yu_padicLogarithms_bound_rat_two_three`, `NumberField.yu_padicLogarithms_bound_rat_three_two_five`: proved under standard Lean axioms, unconditional base-case witnesses over $\mathbb{Q}$ for $n = 1, p = 2$ and $n = 2, p = 3$.
- `NumberField.exists_prod_zpow_sub_one_eq_zero`, `NumberField.succ_le_padicValNat_one_add_prime_pow_prime_pow`, `NumberField.exists_padicOrder_gt_const`: proved under standard Lean axioms, hypothesis-sharpness counterexamples showing that neither the nonvanishing hypothesis $\prod_j \alpha_j^{b_j} - 1 \ne 0$ nor the dependence on the exponent size $B(b)$ can be dropped.
- `Rat.yu_padicValRat_prod_zpow_sub_one_le`, `NumberField.ratSUnit_padicNorm_sub_one_ge`, `NumberField.abs_padicValRat_le_of_mem_ratSUnitSolutionSet`, `NumberField.sUnit_max_le_sUnitPillaiBound`, `NumberField.ratSUnitAbcTriple_max_le_sUnitPillaiBound`, `NumberField.sUnit_absLogHeight₁_le`: `@[megatheorem_corollary]` consequences specializing Yu's bound to $\mathbb{Q}$, discharging `TauCeti.abs_padicValRat_le_of_add_eq_one`, and establishing Coates–Győry effective bounds for coprime $S$-smooth triples and rational $S$-unit equations.

**Literature-linked results**

- *theorem, exact match* — Proves Kunrui Yu's explicit p-adic linear forms in logarithms bound over number fields and deduces effective rational S-unit and Pillai height bounds. (7 declarations; Yu 2007; Yu 1999; Yu 1998; Coates 1969)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Evertse & Győry 2015](https://doi.org/10.1017/cbo9781316160749), *Unit Equations in Diophantine Number Theory*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Coates 1969](https://doi.org/10.4064/aa-15-3-279-305), *An effective p-adic analogue of a theorem of Thue*; [Györy 1979](https://doi.org/10.1007/bf02566294), *On the number of solutions of linear equations in units of an algebraic number field*; [Yu 1998](https://doi.org/10.1515/crll.1998.090), *P-adic logarithmic forms and group varieties I*


### Minkowski Covering, Ball Counting, and Quotient Sumsets for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicMinkowski.lean) · 12 public theorems · 5 definitions · 1,292 lines

This module builds on `YuPadicCovolume` to prove:

1. Existence of a short `ℤ`-basis via Minkowski's second theorem (`exists_short_basis_sum_norm_le`).
2. Nearest-lattice-point covering (`exists_lattice_point_near`) and upper/lower counts of lattice points in Euclidean balls (`lattice_ball_ncard_ge`, `lattice_ball_ncard_le`).
3. Exact `t`-fold sumset inclusion `t Ω ⊇ Λ ∩ E((1 - ε) t U)` via Euclidean-division coordinate rounding (`lattice_sumset_mem`, `weightedBall_minkowski_bounds`).
4. Asymptotic lower bounds for quotient projections `π_{Λ₀ / Λ₁}(t Ω)` of any saturated sublattice `Λ₁ ≤ Λ₀` (`quotient_sumset_ncard_ge`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_short_basis_sum_norm_le`, `exists_lattice_point_near`, `finite_closedBall_inter_lattice`, `lattice_ball_ncard_ge`, `lattice_ball_ncard_le`, `lattice_sumset_mem`, `weightedBall`, `mem_weightedBall`, `sumset`, `mem_sumset`, `sumset_weightedBall_subset`, `finite_weightedBall`, `weightedBall_minkowski_bounds`, `quotient_sumset_ncard_ge`

**Literature-linked results**

- *theorem, close match* — Proves short-basis existence via Minkowski's second theorem, nearest-point covering, two-sided Euclidean ball counts, and quotient sumset lower bounds. (6 declarations; Cassels 1959; Gruber 2007; Yu 2007)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Multiplicity Estimate on `G_a × G_m^r` for Kunrui Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicMultiplicity.lean) · 1 public theorems · 0 definitions · 1,391 lines

This module proves the algebraic multiplicity estimate (`yu_multiplicity_estimate`) for an auxiliary polynomial `F ∈ yuDegOneSubmodule k Λ₀ L₀ (weightedBox h Λ₀ U)` vanishing to high order along `r = finrank ℤ Λ₀` commuting derivations `D_0 = ∂_X`, `D_1 = D_{w_1}, …, D_{r-1} = D_{w_{r-1}}` at translates `0 ≤ s ≤ (r + 1) * S'`.

**Public declarations** (extracted from source; the module docstring lists none)

`yu_multiplicity_estimate`

**Literature-linked results**

- *theorem, exact match* — Proves the weighted multiplicity estimate on G_a x G_m^r underlying Kunrui Yu's p-adic Baker-Wustholz theorem. (1 declaration; Wustholz 1989; Philippon 1986; Yu 2007)

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*; [Philippon 1986](https://doi.org/10.24033/bsmf.2060), *Lemmes de zéros dans les groupes algébriques commutatifs*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Translation-Orbit Distinctness for Yu's Multiplicity Estimate

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicOrbit.lean) · 3 public theorems · 0 definitions · 619 lines

This module proves that the prime translates `τ_s(P)` (`s : ℤ`) of a prime ideal `P ⊂ YuCoordRing k Λ₀` over a characteristic-zero field `k` are pairwise distinct whenever:

1. **Additive case (`δ_X = 0`)**: `X mod P` is algebraic over the torus quotient field `κ_T = Frac(k[Λ₀] / (P ∩ k[Λ₀]))` (`translates_pairwise_ne_of_isAlgebraic_coordX`), proved via a self-contained confluent Vandermonde lemma (`confluent_vandermonde_eq_zero`).
2. **Multiplicative case (Case II)**: `e^c mod P` is algebraic over `k` for some `c ∈ Λ₀` whose character value `χ(c) ∈ kˣ` has infinite multiplicative order (`translates_pairwise_ne_of_isAlgebraic_coordExp`).

**Public declarations** (extracted from source; the module docstring lists none)

`confluent_vandermonde_eq_zero`, `translates_pairwise_ne_of_isAlgebraic_coordX`, `translates_pairwise_ne_of_isAlgebraic_coordExp`

**Literature-linked results**

- *theorem, close match* — Proves pairwise distinctness of integer prime translates in both the additive algebraic-X case and the multiplicative torus-character case. (3 declarations; Wustholz 1989; Philippon 1986; Yu 2007)

**Sources**: [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*; [Philippon 1986](https://doi.org/10.24033/bsmf.2060), *Lemmes de zéros dans les groupes algébriques commutatifs*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Explicit Parameter System for Kunrui Yu's $p$-Adic Linear Forms Bound (under standard Lean axioms)

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicParams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicParams.lean) · 101 public theorems · 18 definitions · 1,476 lines

This module defines the explicit (under standard Lean axioms) parameter system (`yuKF`, `yuRSNat`, `yuKSteps`, `yuXNat`, `yuAVal`, `yuS0`, `yuS`, `yuLLogNat`, `yuFB3`, `yuEps`, `yuY0`, `yuL0`, `yuT0`, `yuU`, `yuM`, `yuT`, `yuS'`, `yuT'`) for Kunrui Yu's (2007) $p$-adic Baker–Wüstholz proof and establishes the elementary numerical inequalities, parameter bounds, covering-radius condition `yu_hcov_holds`, and Siegel box-counting inequality `yu_hcount_holds`.

**Public declarations** (extracted from source; the module docstring lists none)

`exp_one_lt_272_div_100`, `one_lt_log_three`, `log_two_lt_seven_tenths`, `sixty_nine_hundredths_lt_log_two`, `one_div_yuRho_mul_log_lt_two`, `yuQ_div_yuRho_mul_log_lt_three`, `pred_mul_natLog_le`, `e_mul_natLog_le_yuRho_mul`, `e_mul_natLog_le_two_mul_e_mul_log`, `two_pow_clog_le_two_mul`, `clog_two_le_self`, `one_sub_mul_le_pow_real`, `three_quarters_le_pow_one_sub_eps`, `pow_one_add_eps_le_two`, `pow_succ_le_factorial_mul_exp`, `factorial_ge_seven_halves_mul_pow`, `unitBallVol_le_two_pow`, `choose_le_pow_self`, `choose_mul_pow_le_add_pow`, `sqrt_pow_le_pow_pred`, `yuKF`, `yuKF_def`, `yuRSNat`, `yuRSNat_def`, `yuKSteps`, `yuKSteps_def`, `yuXNat`, `yuXNat_def`, `yuAVal`, `yuAVal_def`, `yuS0`, `yuS0_def`, `yuS`, `yuS_def`, `yuLLogNat`, `yuLLogNat_def`, `yuFB3`, `yuFB3_def`, `yuEps`, `yuEps_def` …

**Literature-linked results**

- *theorem, close match* — Verifies the explicit step monotonicity, covering-radius condition, and Siegel dimension-counting inequality for Kunrui Yu's parameter choice. (4 declarations; Yu 2007; Yu 1999)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*


### Orthogonal Lattice Projection and Korkine–Zolotarev Projection Bases

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicProjection.lean) · 3 public theorems · 2 definitions · 403 lines

Specialization of `PaperLib.ZLattice.exists_primitive_short_vector`, `PaperLib.ZLattice.exists_orth_proj_lattice`, and `PaperLib.ZLattice.exists_korkineZolotarev_basis` to weighted embeddings `weightedEmbed h : (Fin n → ℤ) →ₗ[ℤ] EuclideanSpace ℝ (Fin n)` of integer sublattices `Λ ≤ Fin n → ℤ`, proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.NumberField.YuPadic.exists_primitive_short_vector`: Minkowski's first theorem with primitive vector extraction in `EuclideanSpace ℝ (Fin m)`.
- `PaperLib.NumberField.YuPadic.exists_orth_proj_lattice`: orthogonal projection of `Λ₀` onto `(latSpan h Λ₁)ᗮ` is a `ℤ`-lattice of covolume `latCovolume h Λ₀ / latCovolume h Λ₁`.
- `PaperLib.NumberField.YuPadic.exists_kz_basis_of_optimal_sublattice`: Korkine–Zolotarev complementary basis for a saturated sublattice `Λ₁ ≤ Λ₀`, assuming an optimal-sublattice parameter `A > 0` satisfying `A ^ (finrank ℤ Λ₀ - finrank ℤ K) * latCovolume h Λ₀ ≤ latCovolume h K` for every intermediate `Λ₁ ≤ K ≤ Λ₀`; yields `V_N ≤ V_{Λ₁} * (r' / A) ^ I.card` for every intermediate span `N = Λ₁ ⊔ span {v_i : i ∈ I}`, where `V_N := latCovolume h N` and `V_{Λ₁} := latCovolume h Λ₁`.

**Literature-linked results**

- *theorem, close match* — Specializes primitive short vectors, orthogonal-projection sublattice covolume factorization, and Korkine-Zolotarev complementary bases to weighted integer sublattices. (3 declarations; Cassels 1959; Gruber 2007; Yu 2007)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Proof Assembly for Kunrui Yu's $p$-Adic Linear Forms in Logarithms Bound

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicProof.lean) · 1 public theorems · 0 definitions · 218 lines

This module assembles the complete proof under standard Lean axioms of Kunrui Yu's (2007) explicit $\mathfrak{p}$-adic valuation bound `NumberField.YuPadic.yu_padicLogarithms_bound_core` by combining:

1. The trivial small-order branch (`yu_trivial_bound_le`) when $e \ge (p - 1)\mathrm{ord}_v$.
2. Optimal sublattice selection (`exists_optimal_sublattice`, `optimal_weighted_covolume_le`) inside the arithmetic lattice `yuArithLattice v α hα`.
3. The rank-`1` base case (`localOrder_le_of_finrank_eq_one`, `yu_r1_bound_le`).
4. For rank $r \ge 2$, the Baker–Yu multiplicity obstruction (`yu_baker_multiplicity_obstruction`) instantiated with Minkowski box bounds (`weightedBox_minkowski_bounds`, `yu_hcov_holds`, `yu_hcount_holds`) and the step-bound inequality (`yu_hstep_bound_holds`), followed by refutation of all four multiplicity cases (`yu_not_case1`–`yu_not_case4`).

**Public declarations** (extracted from source; the module docstring lists none)

`yu_padicLogarithms_bound_core`

**Literature-linked results**

- *theorem, exact match* — Assembles the complete proof of Kunrui Yu's explicit p-adic valuation bound for multiplicative forms over arbitrary number fields. (1 declaration; Yu 2007; Yu 1999; Yu 1998; Baker & Wüstholz 1993)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Yu 1998](https://doi.org/10.1515/crll.1998.090), *P-adic logarithmic forms and group varieties I*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*


### Coordinate Ring and Graded Blowup for Yu's Multiplicity Estimate

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicRing.lean) · 37 public theorems · 14 definitions · 1,142 lines

This module builds the algebraic coordinate ring and graded blowup infrastructure for the weighted multiplicity estimate on `G = 𝔾ₐ × 𝔾ₘ^r` over a field `k`:

1. **Coordinate ring** `YuCoordRing k Λ₀ := Polynomial (AddMonoidAlgebra k Λ₀)` together with its `k`-algebra isomorphism to `Localization.Away (∏ i, X_{i+1})` inside `MvPolynomial (Fin (r + 1)) k`, yielding `IsDomain`, `Algebra.FiniteType k`, `IsNoetherianRing`, `TauCeti.Ring.IsCohenMacaulay`, `ringKrullDim = r + 1`, the dimension formula `ht P + dim (B ⧸ P) = r + 1`, and global Cohen–Macaulay unmixedness / exact height for weakly regular sequences.
2. **Graded blowup** `YuGradedRing k Λ₀ L₀ Ω := TauCeti.coeffSubalgebra (fun m ↦ V₁ ^ m)`, exact monomial basis and dimension `finrank k (V₁ ^ m) = (m * (L₀ - 1) + 1) * |sumset m Ω|`, homogenization `homogenizeIdeal J` of ideals of `B`, regularity transfer from `B ⧸ J` to `R ⧸ homogenizeIdeal J`, and localization agreement `(H_c)_p = (I_c)_p` away from `T_R`.

**Public declarations** (extracted from source; the module docstring lists none)

`YuCoordRing`, `torusDenom`, `torusDenom_ne_zero`, `coordMon`, `coordX`, `coordExp`, `coordMon_zero_zero`, `coordMon_mul`, `coordExp_zero`, `coordExp_add`, `coordExp_neg_mul`, `coordExp_mul_neg`, `coordX_pow_mul_coordExp`, `coordExpUnit`, `coe_coordExpUnit`, `coe_coordExpUnit_inv`, `isUnit_coordExp`, `coordExp_zsmul`, `linearIndependent_coordMon`, `eq_sum_coordMon`, `coordRingEquivLocalization`, `isDomain_yuCoordRing`, `finiteType_yuCoordRing`, `isNoetherianRing_yuCoordRing`, `isCohenMacaulay_yuCoordRing`, `ringKrullDim_yuCoordRing`, `height_add_ringKrullDim_quotient_yuCoordRing`, `associatedPrimes_quotient_ofList_and_height`, `yuDegOneSet`, `yuDegOneSubmodule`, `YuGradedRing`, `yuGradedMonomial`, `coe_yuGradedMonomial`, `one_mem_yuDegOneSubmodule`, `yuDegOneSet_finite`, `yuDegOneSubmodule_pow_eq_span`, `finrank_yuDegOneSubmodule_pow`, `isNoetherianRing_yuGradedRing`, `yuDegOneSubmodule_monotone`, `iSup_yuDegOneSubmodule_pow_eq_top` …

**Literature-linked results**

- *theorem, close match* — Proves generation by the degree-1 submodule, primality and homogeneity of homogenized ideals, and regular-element criteria in graded blowup quotients. (5 declarations; Eisenbud 1995; Matsumura 1987; Wustholz 1989)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*


### Shifted `p`-Adic Power Series and CRT Hermite Schwarz Lemma

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicSchwarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicSchwarz.lean) · 25 public theorems · 5 definitions · 1,343 lines

This module builds on `YuPadicSeries` to provide:

1. `HasDecay`, `shiftSeries`, and `padicExpSeries` with multiplicativity (`shiftSeries_mul`), exponential shift (`shiftSeries_padicExpSeries`), and polynomial Taylor shift.
2. Direct linear-factor division (`exists_div_X_sub_C`) and exact-zero Schwarz lemma (`padic_schwarz_exact`).
3. Approximate-zero `p`-adic Schwarz lemma (`padic_schwarz_approx`) via a CRT Hermite interpolating polynomial.

**Public declarations** (extracted from source; the module docstring lists none)

`HasDecay`, `shiftSeries`, `padicExpSeries`, `coeff_shiftSeries`, `coeff_padicExpSeries`, `HasDecay.mono_const`, `HasDecay.add`, `HasDecay.sub`, `HasDecay.smul`, `HasDecay.mul`, `HasDecay.summable_shiftTerm`, `HasDecay.shiftSeries`, `shiftSeries_add`, `shiftSeries_sub`, `HasDecay.zero`, `HasDecay.finset_sum`, `shiftSeries_zero`, `shiftSeries_finset_sum`, `shiftSeries_C_mul`, `shiftSeries_polynomial`, `hasDecay_polynomial`, `hasDecay_intPolynomial`, `hasDecay_padicExpSeries`, `shiftSeries_padicExpSeries`, `shiftSeries_mul`, `exists_div_X_sub_C`, `padic_schwarz_exact`, `padic_schwarz_approx`

**Literature-linked results**

- *theorem, close match* — Proves multiplicativity of shifted p-adic series and both exact-zero and approximate-zero CRT Hermite p-adic Schwarz lemmas. (5 declarations; Yu 2007; Yu 1999; Robert 2000)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*


### Nonarchimedean Order API and `p`-Adic Exp/Log

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicSeries.lean) · 57 public theorems · 4 definitions · 982 lines

This module provides the (under standard Lean axioms) nonarchimedean analytic machinery on `v.adicCompletion K` required for the `p`-adic extrapolation in Kunrui Yu's bound `NumberField.yu_padicLogarithms_bound`:

1. `OrderGe v x r` (`x ≠ 0 → r ≤ compOrder v x`) with the `NonarchimedeanRing` instance on `v.adicCompletion K`, ultrametric summability, and factorial valuation bounds.
2. `padicExp` and `padicLogOneAdd` on `InExpDisk v p` with exact valuations, `padicExp_add`, `padicExp_padicLogOneAdd`, `padicLogOneAdd_mul`, and `padicLogOneAdd_zpow`.

**Public declarations** (extracted from source; the module docstring lists none)

`OrderGe`, `orderGe_zero`, `orderGe_iff`, `OrderGe.le_compOrder`, `orderGe_neg_iff`, `orderGe_iff_valued_le`, `OrderGe.mono`, `OrderGe.of_int`, `OrderGe.valued_le_of_int`, `OrderGe.add`, `OrderGe.sub`, `OrderGe.mul`, `OrderGe.pow`, `OrderGe.sum`, `OrderGe.prod`, `orderGe_intCast`, `orderGe_natCast`, `orderGe_one`, `orderGe_div`, `OrderGe.tsum`, `tendsto_zero_of_orderGe`, `summable_of_orderGe_cofinite`, `summable_of_orderGe_nat`, `summable_of_orderGe_linear`, `compOrder_tsum_eq_head`, `pred_mul_multiplicity_le_sub_one`, `multiplicity_le_natLog`, `compOrder_factorial_le`, `compOrder_natCast_le_div_pred`, `compOrder_natCast_le_log`, `InExpDisk`, `inExpDisk_zero`, `inExpDisk_neg_iff`, `inExpDisk_iff`, `InExpDisk.add`, `InExpDisk.sub`, `InExpDisk.mul_intCast`, `InExpDisk.mul`, `InExpDisk.margin_pos`, `padicExp` …

**Literature-linked results**

- *theorem, close match* — Proves mutual inverse identities, injectivity, and multiplicative homomorphism laws for p-adic exponential and logarithm on the disk of convergence. (5 declarations; Robert 2000; Gouvêa 2014)

**Sources**: [Robert 2000](https://doi.org/10.1007/978-1-4757-3254-2), *A Course in p-adic Analysis*; [Gouvêa 2014](https://doi.org/10.1007/978-3-030-47295-5), *p-adic Numbers*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Sharp $p$-Adic Valuation Bounds of Kunrui Yu

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicSharp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicSharp.lean) · 16 public theorems · 3 definitions · 504 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module registers the sharp 2007 $p$-adic valuation bound of Kunrui Yu (*Forum Math.* **19**, 187–280, p. 190) as a canonical `PaperLib` megatheorem, alongside its modified logarithmic height and structural constant API, unconditional rational base cases ($n = 1, p = 2$ and $n = 2, p = 3$) and hypothesis-sharpness counterexamples (vanishing $\Lambda = 0$ at $(2, 4)$, unbounded $p$-adic order without $\log B$, and the $B = 1$ threshold counterexample refuting $1 \le B$ in place of $3 \le B$) proved under standard Lean axioms, and `@[megatheorem_corollary]` consequences using `TauCeti.rationalPrimeBelow` and normalized $\mathfrak{P}$-adic logarithms.

**Megatheorems (literature results taken as axioms)**

- `yu_padicLogarithms_sharp_bound` — Kunrui Yu's Sharp $p$-Adic Valuation Bound [Yu 2007; Yu 1999; Baker & Wüstholz 1993]

**Main definitions**

- `PaperLib.NumberField.yuSharpHeight`: Kunrui Yu's sharp modified logarithmic height $h^\star_D(\alpha) = \max\bigl(h(\alpha), \frac{1}{16 e^2 D^2}\bigr)$.
- `PaperLib.NumberField.yuSharpConst`: Kunrui Yu's sharp structural constant $C^\star_{\mathrm{Yu}}(n, D, e, f, p) = (16 e D)^{2n+2} n^{3/2} \log(2 n D) \log(2 D) e^n \frac{p^f}{(f \log p)^2}$.
- `PaperLib.NumberField.SatisfiesYuSharpBound`: predicate asserting $\mathrm{ord}_{\mathfrak{P}}(\prod_j \alpha_j^{b_j} - 1) < n\, C^\star_{\mathrm{Yu}}(n, [L:\mathbb{Q}], e, f, p)\, (\log B)\, \prod_j h^\star_D(\alpha_j)$.

**Main results**

- `PaperLib.NumberField.yuSharpHeight_def`, `PaperLib.NumberField.inv_sixteen_exp_sq_finrank_sq_le_yuSharpHeight`, `PaperLib.NumberField.yuSharpHeight_pos`, `PaperLib.NumberField.yuSharpConst_def`, `PaperLib.NumberField.yuSharpConst_zero_left`, `PaperLib.NumberField.yuSharpConst_zero_degree`, `PaperLib.NumberField.yuSharpConst_pos`, `PaperLib.NumberField.satisfiesYuSharpBound_iff`: defining equations, boundary evaluations, and strict positivity lemmas under standard Lean axioms.
- `PaperLib.NumberField.yu_padicLogarithms_sharp_bound_rat_two_three`, `PaperLib.NumberField.yu_padicLogarithms_sharp_bound_rat_three_two_five`, `PaperLib.NumberField.yuSharpBound_counterexample_B_eq_one`, `PaperLib.NumberField.exists_yuSharpBound_prod_zpow_sub_one_eq_zero`, `PaperLib.NumberField.exists_padicOrder_one_add_prime_gt`: unconditional base cases and hypothesis-sharpness counterexamples under standard Lean axioms.
- `PaperLib.NumberField.yu_padicLogarithms_sharp_bound`: canonical `megatheorem` asserting Kunrui Yu's sharp $p$-adic valuation upper bound over arbitrary number fields $L$ and height-one primes $\mathfrak{P}$.
- `PaperLib.NumberField.yu_padicLogarithms_sharp_bound_rationalPrimeBelow`, `PaperLib.NumberField.yu_padicLogarithms_sharp_bound_yuMaxExponent`, `PaperLib.NumberField.inertiaDeg_mul_log_mul_padicOrder_lt_of_yuSharp`: `@[megatheorem_corollary]` consequences.

**Literature-linked results**

- *theorem, exact match* — States Kunrui Yu's sharp 2007 p-adic valuation bound for multiplicative forms over number fields. Axiomatized as a PaperLib megatheorem. (1 declaration; Yu 2007; Yu 1999; Baker & Wüstholz 1993)
- *theorem, close match* — Proves defining-formula, boundary, and positivity APIs, unconditional small-prime rational base cases, sharpness counterexamples, and prime-below, modified-exponent, and inertia-degree consequences of Yu's sharp bound. (16 declarations; Yu 2007; Yu 1999)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Shorey & Tijdeman 1986](https://doi.org/10.1017/cbo9780511566042), *Exponential Diophantine Equations*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*; [Baker & Wüstholz 1993](https://doi.org/10.1515/crll.1993.442.19), *Logarithmic forms and group varieties.*


### Siegel Construction and Liouville Bound for Yu's Theorem

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicSiegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicSiegel.lean) · 7 public theorems · 2 definitions · 786 lines

This module builds the algebraic auxiliary function `auxPsi`, its Siegel's lemma construction `exists_siegel_coeffs`, and the $v$-adic Liouville upper bound `localOrder_auxPsi_mul_le`:

1. Multi-index set `multiIndexFinset m T` and exact cardinality `(T + m + 1).choose (m + 1)`.
2. Denominator-clearing house bounds `natDenominator_and_house_mul_le` and `exists_cleared_prod_zpow_house_le` for products `∏_j α_j^{q s x_j}` over a height box.
3. Auxiliary values `auxPsi`, Siegel's lemma construction `exists_siegel_coeffs` with explicit $L^1$ coefficient bound, and the $v$-adic Liouville upper bound `localOrder_auxPsi_mul_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`multiIndexFinset`, `mem_multiIndexFinset`, `card_multiIndexFinset`, `natDenominator_and_house_mul_le`, `exists_cleared_prod_zpow_house_le`, `auxPsi`, `auxPsi_eq`, `exists_siegel_coeffs`, `localOrder_auxPsi_mul_le`

**Literature-linked results**

- *theorem, close match* — Proves denominator-clearing house bounds, constructs small integer coefficients via Siegel's lemma, and establishes the v-adic Liouville upper bound on nonzero evaluations of auxPsi. (5 declarations; Yu 2007; Bombieri & Vaaler 1983; Yu 1999)

**Sources**: [Baker & Wüstholz 2007](https://doi.org/10.1017/cbo9780511542862), *Logarithmic Forms and Diophantine Geometry*; [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*; [Bombieri & Vaaler 1983](https://doi.org/10.1007/bf01393823), *On Siegel's lemma*; [Yu 1999](https://doi.org/10.4064/aa-89-4-337-378), *p-adic logarithmic forms and group varieties II*


### Unit-Ball Volume Ratios and Coordinate-Slice Covolumes

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicSlice.lean) · 9 public theorems · 0 definitions · 887 lines

This module provides two geometric ingredients for Kunrui Yu's multiplicity estimate:

1. **Sharp unit-ball volume ratios** (`two_pow_le_rpow_mul_unitBallVol`, `two_pow_le_sqrt_pow_mul_unitBallVol`, `sqrt_add_two_div_three_le_unitBallVol_div`, `factorial_mul_unitBallVol_ratio_le`, `factorial_mul_unitBallVol_ratio_le_zero`).
2. **Hadamard's inequality and exact coordinate-slice covolume** (`det_gram_le_prod_norm_sq`, `exists_coord_injective_subset`, `latCovolume_coordSlice_mul_le`): for any coordinate slice `M_J = {x ∈ Λ₀ : ∀ j ∈ J, x j = 0}` with `J ⊆ S` (`π_S` injective on `Λ₀`), we prove `latCovolume h M_J * ∏ j ∈ J, h j ≤ latCovolume h Λ₀`.

**Public declarations** (extracted from source; the module docstring lists none)

`latSpan_eq_span_basis`, `eq_of_le_of_finrank_eq_of_sat`, `two_pow_le_rpow_mul_unitBallVol`, `two_pow_le_sqrt_pow_mul_unitBallVol`, `sqrt_add_two_div_three_le_unitBallVol_div`, `factorial_mul_unitBallVol_ratio_le`, `factorial_mul_unitBallVol_ratio_le_zero`, `exists_coord_injective_subset`, `latCovolume_coordSlice_mul_le`

**Literature-linked results**

- *theorem, close match* — Proves sharp unit-ball volume ratio inequalities and coordinate-slice covolume bounds for weighted sublattices. (5 declarations; Gruber 2007; Cassels 1959; Yu 2007)

**Sources**: [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Iterated Derivations and Taylor Local Length Bounds

`PaperLib.NumberTheory.DiophantineApproximation.YuPadicTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/YuPadicTaylor.lean) · 15 public theorems · 7 definitions · 1,448 lines

This module proves the local-length lower bound used in the weighted multiplicity estimate for Kunrui Yu's theorem:

- `powDeriv`, `iterDeriv`: iterated applications of commuting `k`-derivations on a commutative `k`-algebra `R`, satisfying the multivariate Leibniz rule.
- `length_localizedModule_ge_choose`: if `p` is a prime ideal of a `k`-algebra `R` over a field `k` of characteristic `0`, `I ≤ p` is an ideal whose elements vanish modulo `p` under all iterated derivations of order `≤ T'` along `t` commuting derivations `D₁, …, Dₜ`, and there exist `a₁, …, aₜ ∈ p` with non-vanishing Jacobian determinant `det (Dᵢ aⱼ mod p) ≠ 0`, then `((T' + t).choose t : ℕ∞) ≤ Module.length R_p (R ⧸ I)_p`.

**Public declarations** (extracted from source; the module docstring lists none)

`powDeriv`, `powDeriv_zero`, `powDeriv_succ`, `powDeriv_one_apply`, `powDeriv_add`, `powDeriv_comm`, `powDeriv_one_eq_zero`, `powDeriv_mul`, `iterDeriv`, `iterDeriv_zero`, `iterDeriv_single_one`, `iterDeriv_one_eq_zero`, `iterDeriv_mul`, `iterDeriv_succ`, `iterDeriv_map_of_comm`, `iterDeriv_mem_of_mapsTo`, `length_localizedModule_ge_choose`

**Literature-linked results**

- *theorem, close match* — Proves the multivariate Leibniz rule and the binomial localized-module length lower bound from iterated derivation vanishing modulo a prime ideal. (3 declarations; Wustholz 1989; Philippon 1986; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra: with a View Toward Algebraic Geometry*; [Waldschmidt 2000](https://doi.org/10.1007/978-3-662-11569-5), *Diophantine Approximation on Linear Algebraic Groups*; [Wustholz 1989](https://doi.org/10.2307/1971514), *Multiplicity Estimates on Group Varieties*; [Philippon 1986](https://doi.org/10.24033/bsmf.2060), *Lemmes de zéros dans les groupes algébriques commutatifs*


### Zaharescu's Quadratic Diophantine Approximation Theorem

`PaperLib.NumberTheory.DiophantineApproximation.Zaharescu` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Zaharescu.lean) · 7 public theorems · 0 definitions · 275 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module formalizes Zaharescu's theorem (1995, Theorem 2) on small fractional parts of $n^2 \xi$ uniformly in $\xi \in \mathbb{R}$ and $N \ge 1$ with exponent $4/7 - \varepsilon$, strengthening Heilbronn's (1948) uniform exponent $1/2 - \varepsilon$. It registers the canonical `PaperLib` megatheorem `PaperLib.Real.zaharescu_quad_distInt_bound`, proves unconditional base-case witnesses ($N = 1$ and $\varepsilon \ge 4 / 7$), a metric Lebesgue measure bound, and hypothesis-sharpness counterexamples (failure at $N = 0$ and metric impossibility of any uniform exponent $\theta > 1$) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), and derives `@[megatheorem_corollary]` consequences for nearest-integer witnesses and rational arguments $\xi = p / q$.

**Megatheorems (literature results taken as axioms)**

- `zaharescu_quad_distInt_bound` — Zaharescu's Quadratic Diophantine Approximation Theorem [Zaharescu 1995; Heilbronn 1948; Vaughan 1997]

**Main results**

- `PaperLib.Real.zaharescu_quad_distInt_bound_one`: unconditional $N = 1$ base case with $C = 1 / 2$.
- `PaperLib.Real.zaharescu_quad_distInt_bound_of_four_div_seven_le`: unconditional uniform bound for $\varepsilon \ge 4 / 7$ with $C = 1 / 2$.
- `PaperLib.Real.not_zaharescu_quad_distInt_zero`: sharpness counterexample showing $1 \le N$ is necessary.
- `PaperLib.Real.volume_setOf_exists_sq_distInt_mul_le`: Lebesgue measure upper bound $\le 2 \eta N$ on $[0, 1]$ for quadratic fractional-part hits $\|n^2 \xi\|_{\mathbb{Z}} \le \eta$.
- `PaperLib.Real.not_zaharescu_quad_exponent_gt_one`: metric sharpness showing no uniform exponent $\theta > 1$ can hold.
- `PaperLib.Real.zaharescu_quad_distInt_bound`: Zaharescu's uniform quadratic Diophantine approximation theorem with exponent $4 / 7 - \varepsilon$ (`megatheorem`).
- `PaperLib.Real.zaharescu_quad_exists_int_approx`: explicit nearest-integer witness form $\lvert n^2 \xi - k \rvert \le C N^{-4/7 + \varepsilon}$ (`@[megatheorem_corollary]`).
- `PaperLib.Real.zaharescu_quad_distInt_rat_bound`: rational specialization for $\xi = p / q$ with $q \ge 2$ and $1 \le n^2 < q$ (`@[megatheorem_corollary]`).

**Literature-linked results**

- *theorem, exact match* — States Zaharescu's Theorem 2 (Invent. Math. 121 (1995), 379-388) on small fractional parts of n^2 xi uniformly in xi and N >= 1 with exponent 4/7 - epsilon. Formalized as a PaperLib megatheorem. (1 declaration; Zaharescu 1995; Heilbronn 1948; Vaughan 1997)
- *theorem, close match* — Proves unconditional base cases (N = 1, epsilon >= 4/7), metric measure bound and impossibility of uniform exponents > 1, and integer/rational approximation consequences of Zaharescu's theorem. (7 declarations; Zaharescu 1995; Heilbronn 1948; Harman 1998)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Harman 1998](https://doi.org/10.1093/oso/9780198500834.001.0001), *Metric Number Theory*; [Karatsuba 1993](https://doi.org/10.1007/978-3-642-58018-5), *Basic Analytic Number Theory*; [Zaharescu 1995](https://doi.org/10.1007/bf01884304), *Small values of n^2 alpha (mod 1)*; [Heilbronn 1948](https://doi.org/10.1093/qmath/os-19.1.249), *On the distribution of the sequence n^2 theta (mod 1)*


### Zaremba's Conjecture, Small-Denominator Optimality, and Niederreiter's Prime-Power Bounds

`PaperLib.NumberTheory.DiophantineApproximation.Zaremba.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Zaremba/Basic.lean) · 39 public theorems · 6 definitions · 936 lines

Flags: states conjecture(s)

Develops the standard Lean axioms continued-fraction infrastructure for Zaremba's 1972 conjecture on bounded partial quotients of reduced rational numbers `a / q`, establishes exact small-denominator optimality refuting bounds `k ≤ 4` globally and `k ≤ 1` for primes, and proves Niederreiter's 1986 unconditional Zaremba bounds for all powers of `2`, `3`, and `5` via the van der Poorten–Shallit folding invariant `GenContFract.IsFoldableTail`.

**Main declarations**

- **Maximum partial quotient (`Rat`)**: `Rat.maxPartialQuotient`, `Rat.maxPartialQuotient_def`, `Rat.maxPartialQuotient_int`, `Rat.maxPartialQuotient_nat`, `Rat.maxPartialQuotient_zero`, `Rat.maxPartialQuotient_one`, `Rat.maxPartialQuotient_of_regularCF_eq`, `Rat.maxPartialQuotient_le_iff`, `Rat.le_maxPartialQuotient_of_mem_tail`, `Rat.maxPartialQuotient_eq_zero_iff`, `Rat.two_le_maxPartialQuotient_of_floor_ne`, `Rat.two_le_maxPartialQuotient_div`, `Rat.maxPartialQuotient_le_iff_of_partDens`, `Rat.maxPartialQuotient_le_of_isFoldableTail`, `Rat.maxPartialQuotient_one_div`, `Rat.maxPartialQuotient_sub_one_div`, `Rat.maxPartialQuotient_one_sub_le_succ`, `Rat.maxPartialQuotient_sub_div_le_succ`, `Rat.isFoldableTail_of_two_mul_lt`, `Rat.isFoldableTail_min_sub_of_coprime`, `Rat.eq_continuant_of_evalCF_eq_div`, `Rat.eq_fib_of_evalCF_ones`, `Nat.fib_ne_four`.
- **Canonical open conjectures & small-denominator optimality (`Nat`)**: `Nat.ZarembaConjectureAt`, `Nat.zarembaConjectureAt_def`, `Nat.ZarembaConjecture`, `Nat.zarembaConjecture_def`, `Nat.HensleyPrimeZarembaConjectureAt`, `Nat.hensleyPrimeZarembaConjectureAt_def`, `Nat.ZarembaConjectureAt.mono`, `Nat.ZarembaConjectureAt.zarembaConjecture`, `Nat.ZarembaConjectureAt.hensleyPrimeZarembaConjectureAt`, `Nat.three_le_maxPartialQuotient_of_coprime_four`, `Nat.three_le_maxPartialQuotient_of_coprime_nine`, `Nat.five_le_maxPartialQuotient_of_coprime_six`, `Nat.five_le_maxPartialQuotient_of_coprime_fiftyFour`, `Nat.not_zarembaConjectureAt_of_le_four`, `Nat.five_le_of_zarembaConjectureAt`, `Nat.not_hensleyPrimeZarembaConjectureAt_of_le_one`.
- **Niederreiter's prime-power Zaremba theorem (`Nat`)**: `Nat.exists_coprime_pow_isFoldableTail`, `Nat.exists_coprime_two_pow_maxPartialQuotient_le_three`, `Nat.exists_coprime_three_pow_maxPartialQuotient_le_three`, `Nat.exists_coprime_five_pow_maxPartialQuotient_le_four`.

**Literature-linked results**

- *conjecture, exact match* — Open parameterized Zaremba conjecture at bound k asserting every denominator q >= 1 admits a coprime numerator whose regular continued fraction has partial quotients at most k. (1 declaration; Bourgain & Kontorovich 2014; Huang 2015; Niederreiter 1986)
- *conjecture, exact match* — Zaremba's classical open conjecture asserting a uniform bound of 5 on partial quotients of reduced fractions across all positive denominators. (1 declaration; Bourgain & Kontorovich 2014; Huang 2015; Niederreiter 1986)
- *conjecture, exact match* — Hensley's open prime-denominator Zaremba conjecture asserting bounded partial quotients at threshold k for all sufficiently large prime denominators. (1 declaration; Hensley 1990; Bourgain & Kontorovich 2014; Huang 2015)

**Sources**: [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Bourgain & Kontorovich 2014](https://doi.org/10.4007/annals.2014.180.1.3), *On Zaremba's conjecture*; [Huang 2015](https://doi.org/10.1007/s00039-015-0327-6), *An Improvement to Zaremba's Conjecture*; [Niederreiter 1986](https://doi.org/10.1007/bf01559394), *Dyadic fractions with small partial quotients*; [Hensley 1990](https://doi.org/10.1016/0022-314x(90)90139-i), *The distribution of badly approximable rationals and continuants with bounded digits, II*


### Korobov Bounds and the Moshchevitin–Murphy–Shkredov Theorem on Zaremba's Conjecture

`PaperLib.NumberTheory.DiophantineApproximation.Zaremba.KorobovBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/DiophantineApproximation/Zaremba/KorobovBound.lean) · 24 public theorems · 1 definitions · 475 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

Formalizes real-valued partial-quotient bounds (`PaperLib.Zaremba.HasBoundedZarembaNumerator`), establishes elementary logarithm-ratio positivity and finite-threshold absorption guards for Korobov's `O(log q / log log q)` scale (`q ≥ 3`), proves unconditional base cases (under standard Lean axioms via Niederreiter's prime-power theorems and conditional global Zaremba) together with sharp counterexamples at `q ≤ 2` and `a = 1`, registers the Moshchevitin–Murphy–Shkredov Korobov bound (IMRN 2026) as the canonical `megatheorem` `PaperLib.Zaremba.moshchevitin_murphy_shkredov_korobov_bound`, and derives its uniform squarefree, prime-power, large-prime-factor, and odd-prime consequences as `@[megatheorem_corollary]` theorems.

**Megatheorems (literature results taken as axioms)**

- `moshchevitin_murphy_shkredov_korobov_bound` — Moshchevitin–Murphy–Shkredov Korobov Bound [Moshchevitin, Murphy & Shkredov 2026; Moshchevitin, Murphy & Shkredov 2020]

**Main definitions**

- `PaperLib.Zaremba.HasBoundedZarembaNumerator`: existence of a coprime numerator `1 ≤ a < q` whose regular continued-fraction partial quotients are bounded above by `B : ℝ`, with interface lemmas `PaperLib.Zaremba.hasBoundedZarembaNumerator_def`, `PaperLib.Zaremba.hasBoundedZarembaNumerator_iff_nat`, `PaperLib.Zaremba.zarembaConjectureAt_iff_hasBoundedZarembaNumerator`, `PaperLib.Zaremba.HasBoundedZarembaNumerator.mono`, `PaperLib.Zaremba.hasBoundedZarembaNumerator_self`, `PaperLib.Zaremba.not_hasBoundedZarembaNumerator_zero`, `PaperLib.Zaremba.not_hasBoundedZarembaNumerator_one`, `PaperLib.Zaremba.not_hasBoundedZarembaNumerator_of_le_one`, and `PaperLib.Zaremba.not_hasBoundedZarembaNumerator_of_lt_two`.

**Main results**

- **Korobov logarithm guards (`PaperLib.Zaremba`, standard Lean axioms)**: `PaperLib.Zaremba.one_lt_log_natCast_of_three_le`, `PaperLib.Zaremba.log_log_natCast_pos_of_three_le`, `PaperLib.Zaremba.one_lt_log_div_log_log_of_three_le`, `PaperLib.Zaremba.exists_pos_korobov_bound_of_eventually`.
- **Base cases and hypothesis-sharpness counterexamples (`PaperLib.Zaremba`, standard Lean axioms)**: `PaperLib.Zaremba.hasBoundedZarembaNumerator_prime_pow_of_mem_two_three_five`, `PaperLib.Zaremba.exists_korobov_bound_of_zarembaConjecture`, `PaperLib.Zaremba.log_div_log_log_two_neg`, `PaperLib.Zaremba.not_exists_pos_korobov_bound_two`, `PaperLib.Zaremba.exists_prime_not_maxPartialQuotient_one_div_le_korobov`.
- **Canonical `megatheorem`**: `PaperLib.Zaremba.moshchevitin_murphy_shkredov_korobov_bound`.
- **`@[megatheorem_corollary]` consequences**: `PaperLib.Zaremba.moshchevitin_murphy_shkredov_large_primeFactors`, `PaperLib.Zaremba.moshchevitin_murphy_shkredov_squarefree_eventually`, `PaperLib.Zaremba.moshchevitin_murphy_shkredov_squarefree`, `PaperLib.Zaremba.moshchevitin_murphy_shkredov_prime_pow`, `PaperLib.Zaremba.moshchevitin_murphy_shkredov_prime_pow_uniform`, `PaperLib.Zaremba.moshchevitin_murphy_shkredov_prime`.

**Sources**: [Hensley 2006](https://doi.org/10.1142/5931), *Continued Fractions*; [Guy 2004](https://doi.org/10.1007/978-0-387-26677-0), *Unsolved Problems in Number Theory*; [Moshchevitin, Murphy & Shkredov 2026](https://doi.org/10.1093/imrn/rnag048), *On Korobov Bound Concerning Zaremba's Conjecture*; [Moshchevitin, Murphy & Shkredov 2020](https://doi.org/10.1007/s11856-020-2039-3), *Popular products and continued fractions*; [Niederreiter 1978](https://doi.org/10.1090/s0002-9904-1978-14532-7), *Quasi-Monte Carlo methods and pseudo-random numbers*; [Niederreiter 1986](https://doi.org/10.1007/bf01559394), *Dyadic fractions with small partial quotients*


