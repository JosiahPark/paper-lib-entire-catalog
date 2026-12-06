# Discrepancy

Area `PaperLib.NumberTheory.Discrepancy` of DeepMind's PaperLib: 35 modules, 980 public theorems, 197 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AistleitnerBound` | 11 | The Aistleitner–Bilyk–Nikolov Non-Uniform Discrepancy Bound |
| `Basic` | 70 | Multidimensional $L_2$ and $L_\infty$ Geometric Discrepancy Foundations |
| `BoxDensity` | 8 | Dense Box-Limit Theorems and Generalized Discrepancy Witnesses |
| `Centered` | 39 | Hickernell's Centered $L_2$ Discrepancy |
| `ChenLowerBound` | 4 | Chen's Discrepancy Lower Bound for Absolutely Continuous Planar Measures |
| `ChenTravaglini` | 14 | Moment Obstruction and Higher-Dimensional Half-Space Discrepancy of Centered Grids |
| `CosecantDedekind` | 33 | Cosecant-Squared Lattice Sums, Dedekind Sums, and Continued Fractions |
| `ErdosTuranKoksma` | 24 | Multidimensional Erdős–Turán–Koksma–Szüsz Discrepancy Inequality |
| `FibonacciCosecant` | 14 | Hyperbolic Fibonacci Cone Decomposition and Borda's Cosecant-Squared Asymptotic |
| `FourierRKHS` | 52 | Fourier Representation, Diaphony, 1D Identities, and Sobolev RKHS Discrepancy |
| `Generalized` | 51 | Generalized Star Discrepancy on Bounded Regions and Boxes |
| `GoldenNormSeries` | 15 | Dedekind Zeta Value of `ℚ(√5)` and Golden Norm Series |
| `HalfSpace` | 55 | Centered Regular Grids and Half-Space Discrepancy on the Hypercube |
| `Hammersley` | 23 | Hammersley Point Sets and $O_d((\log N)^{d-1}/N)$ Star Discrepancy |
| `HardyKrause` | 35 | Multidimensional Zaremba Identity and Hardy--Krause Koksma--Hlawka Inequality |
| `HardyKrauseVariation` | 61 | Alternating Box Differences, Vitali Variation, and Hardy--Krause Variation |
| `InitialDiscrepancy` | 15 | Initial Weighted $L_p$ Discrepancies and $L_1$-Curse Open Conjectures |
| `KoksmaHlawka` | 8 | The Koksma--Hlawka Inequality and Exact Sharpness |
| `KoksmaHlawkaExt` | 15 | One-Dimensional Star Discrepancy, Subsequence Bounds, and Koksma--Hlawka Inequality |
| `KroneckerWeyl` | 19 | Multidimensional Kronecker--Weyl Uniform Distribution |
| `L2Equidistribution` | 49 | $L_2$ Equidistribution Criteria, Centred Regular Grids, and Radical-Inverse Shifts |
| `MeasureDiscrepancy` | 57 | Measure-Theoretic Closed-Box Discrepancy, Bridges, and Quantile Bounds |
| `NiederreiterGrid` | 51 | Niederreiter's Finite-Grid Formula for Star Discrepancy |
| `PeriodicDiscrepancy` | 47 | The Multidimensional Erdős–Turán–Koksma Inequality |
| `PlanarDiscrepancy` | 9 | Explicit Planar $L^1$ Half-Space Discrepancy Bound ($d = 2$) |
| `PlanarHalfSpace` | 11 | Planar Half-Space Slicing, Dihedral Reduction, and Midpoint Rule |
| `PlanarLattice` | 20 | Planar Rational Lattices and Symmetrized Lattices |
| `PlanarSawtooth` | 20 | Sawtooth Double-Box Smoothing, Universal Sandwich, and Fourier Decay |
| `Rotation` | 12 | Discrepancy and Uniform Distribution of Irrational Circle Rotations |
| `RothLowerBound` | 10 | Roth's Haar-Wavelet Lower Bounds for $L_2$ Discrepancies |
| `SchmidtLowerBound` | 9 | Schmidt's Two-Dimensional $L_\infty$ Discrepancy Lower Bound |
| `Sequence` | 51 | Sequence Discrepancy, Uniform Distribution, van Aardenne-Ehrenfest, and Halton Sequences |
| `TypeRotation` | 5 | Discrepancy of Affine Kronecker Rotations for Irrationals of Finite Type |
| `WeightedLevShift` | 3 | Weighted Lev $L_p$-Shift Identity and Periodic--Extreme Domination |
| `WeightedLp` | 60 | Weighted $L_p$ Geometric Discrepancies and Complexity Predicates |

### The Aistleitner–Bilyk–Nikolov Non-Uniform Discrepancy Bound

`PaperLib.NumberTheory.Discrepancy.AistleitnerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/AistleitnerBound.lean) · 11 public theorems · 0 definitions · 339 lines

Proves unconditionally under standard Lean axioms the Aistleitner–Bilyk–Nikolov transference theorem for closed-box star discrepancy of arbitrary Borel probability measures supported on $[0, 1]^d$, accompanies it with direct one-dimensional base-case and hypothesis-sharpness theorems, and derives consequences for all sample sizes $N \ge 1$, closed axis-aligned rectangles, two-dimensional probability measures, and planar permutons.

**Main results**

- `NumberTheory.Discrepancy.aistleitner_bilyk_nikolov_measureStarDiscrepancy`: for every dimension $d \ge 1$, there exists $C_d > 0$ such that for every Borel probability measure $\mu$ on $\mathbb{R}^d$ with $\mu(([0, 1]^d)^c) = 0$ and every $N \ge 2$, some $N$-point configuration $\mathcal{P}$ in $[0, 1]^d$ satisfies $D^*(\mu_{\mathcal{P}}, \mu) \le C_d (\log N)^{d - 1/2} / N$.
- `NumberTheory.Discrepancy.exists_aistleitner_bound_dim_one`, `NumberTheory.Discrepancy.not_exists_aistleitner_bound_at_one`, `NumberTheory.Discrepancy.not_exists_aistleitner_bound_without_support`: direct $d = 1$ quantile proof of the Aistleitner–Bilyk–Nikolov bound and sharpness refutations for $N = 1$ and unsupported measures under standard Lean axioms.
- `NumberTheory.Discrepancy.exists_measureStarDiscrepancy_le_all_nat`, `NumberTheory.Discrepancy.exists_measureRectDiscrepancy_le`, `NumberTheory.Discrepancy.exists_measureRectDiscrepancy_le_all_nat`, `NumberTheory.Discrepancy.exists_measureStarDiscrepancy_two_le`, `NumberTheory.Discrepancy.exists_measureRectDiscrepancy_two_le`, `NumberTheory.Discrepancy.exists_planar_empiricalPointMeasure_rect_le`, `NumberTheory.Discrepancy.exists_permuton_empiricalPointMeasure_rect_le`: extensions to all $N \ge 1$, rectangular discrepancy, $d = 2$ exponent $3 / 2$, planar measures on $\mathbb{R} \times \mathbb{R}$, and permutons.

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Aistleitner, Bilyk & Nikolov 2018](https://doi.org/10.1007/978-3-319-91436-7_8), *Tusnády's Problem, the Transference Principle, and Non-uniform QMC Sampling*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*


### Multidimensional $L_2$ and $L_\infty$ Geometric Discrepancy Foundations

`PaperLib.NumberTheory.Discrepancy.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/Basic.lean) · 70 public theorems · 15 definitions · 1,407 lines

Flags: 2 formalization caveats

Foundational theory of multidimensional unnormalized $L_2$ star, extreme, and periodic geometric discrepancies and $L_\infty$ star and extreme discrepancies for $N$-point configurations $\mathcal{P} : \mathrm{Fin}\,N \to \mathbb{R}^d$ on the half-open unit cube $[0, 1)^d$ (`PaperLib.MeasureTheory.unitCube d`).

**Main declarations**

- `NumberTheory.Discrepancy.axisBox`, `NumberTheory.Discrepancy.periodicIco`, `NumberTheory.Discrepancy.periodicBox`: axis-aligned half-open and periodic boxes in $\mathbb{R}^d$ with measurability and Lebesgue volume formulas.
- `NumberTheory.Discrepancy.pointCount`, `NumberTheory.Discrepancy.localDiscrepancy`: point-counting function $A(\mathcal{P}, B)$ and unnormalized local discrepancy $\Delta(\mathcal{P}, B) = A(\mathcal{P}, B) - N \lambda(B)$.
- `NumberTheory.Discrepancy.l2StarDiscrepancySq`, `NumberTheory.Discrepancy.l2StarDiscrepancy`, `NumberTheory.Discrepancy.l2ExtremeDiscrepancySq`, `NumberTheory.Discrepancy.l2ExtremeDiscrepancy`, `NumberTheory.Discrepancy.l2PeriodicDiscrepancySq`, `NumberTheory.Discrepancy.l2PeriodicDiscrepancy`: squared and unsquared unnormalized $L_2$ star, extreme, and periodic discrepancies, permutation invariance, and domination $L_{2, N}^{\mathrm{extr}}(\mathcal{P}) \le L_{2, N}^{\mathrm{per}}(\mathcal{P})$.
- `NumberTheory.Discrepancy.l2StarDiscrepancySq_eq_warnock`, `NumberTheory.Discrepancy.l2ExtremeDiscrepancySq_eq_warnock`, `NumberTheory.Discrepancy.l2PeriodicDiscrepancySq_eq_warnock`: Warnock's exact closed-form formulas for all dimensions $d \in \mathbb{N}$.
- `NumberTheory.Discrepancy.geomShift`, `NumberTheory.Discrepancy.l2PeriodicDiscrepancySq_eq_integral_geomShift`, `NumberTheory.Discrepancy.exists_geomShift_l2StarDiscrepancy_le_periodic`: coordinatewise geometric shifts modulo $1$ and Lev's geometric-shift identity.
- `NumberTheory.Discrepancy.linfStarDiscrepancy`, `NumberTheory.Discrepancy.linfExtremeDiscrepancy`, `NumberTheory.Discrepancy.linfStarDiscrepancy_le_extreme`, `NumberTheory.Discrepancy.linfExtremeDiscrepancy_le_two_pow_mul_star`: unnormalized $L_\infty$ star and extreme discrepancies and their equivalence $D_N^*(\mathcal{P}) \le D_N(\mathcal{P}) \le 2^d D_N^*(\mathcal{P})$.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Lev 1995](https://doi.org/10.1007/bf01874577), *On two versions of L2-discrepancy and geometrical interpretation of diaphony*


### Dense Box-Limit Theorems and Generalized Discrepancy Witnesses

`PaperLib.NumberTheory.Discrepancy.BoxDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/BoxDensity.lean) · 8 public theorems · 2 definitions · 670 lines

Unanchored-box count error bounds derived from `linfExtremeDiscrepancy_le_two_pow_mul_star`, general affine-rescaled and unscaled dense box-limit theorems recovering a closed box as the $\varepsilon$-neighborhood limit superior of low-discrepancy configurations, and concrete positive and sharpness witnesses (`Halton` boxes on $[1, 3]^2$ and overlapping boxes $[0, 1]^2$, $[0, 2]^2$ for the region-union discrepancy inequality).

**Main declarations**

- `NumberTheory.Discrepancy.abs_div_pointCount_axisBox_sub_volume_le`: unanchored-box counting error bound in $[0, 1)^d$ from `linfExtremeDiscrepancy_le_two_pow_mul_star`.
- `NumberTheory.Discrepancy.inter_limsup_closedBox_eq`, `NumberTheory.Discrepancy.inter_limsup_closedBox_eq_of_tendsto_genStarDiscrepancy`, `NumberTheory.Discrepancy.inter_limsup_closedBox_eq_of_tendsto_shift`: dense box-limit theorems recovering `closedBox a b` from vanishing discrepancy.
- `NumberTheory.Discrepancy.exists_genStarDiscrepancy_haltonBox_one_three_le`, `NumberTheory.Discrepancy.tendsto_genStarDiscrepancy_haltonBox_one_three_zero`, `NumberTheory.Discrepancy.inter_limsup_haltonBox_one_three_eq`: positive $2$-dimensional Halton-box witnesses on $[1, 3]^2$.
- `NumberTheory.Discrepancy.exists_not_genStarDiscrepancy_union_of_overlap`: sharpness witness on overlapping boxes $[0, 1]^2$ and $[0, 2]^2$ showing the null-intersection assumption `volume (Ω₁ ∩ Ω₂) = 0` cannot be dropped from `genStarDiscrepancy_union_le` or `genStarDiscrepancy_union_lt`.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Halton 1960](https://doi.org/10.1007/bf01386213), *On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*


### Hickernell's Centered $L_2$ Discrepancy

`PaperLib.NumberTheory.Discrepancy.Centered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/Centered.lean) · 39 public theorems · 5 definitions · 991 lines

Geometric definition, closed-form kernel identity, hyperoctahedral symmetry, center-cluster evaluations, and exact uniform-cube mean-square expectations for Hickernell's unnormalized centered $L_2$ discrepancy $\mathrm{CD}_{2, N}(\mathcal{P})$ of $N$-point configurations $\mathcal{P} : \mathrm{Fin}\,N \to \mathbb{R}^d$.

**Main declarations**

- `NumberTheory.Discrepancy.centeredIco`, `NumberTheory.Discrepancy.centeredProjBox`, `NumberTheory.Discrepancy.centeredBox`, `NumberTheory.Discrepancy.volume_real_centeredIco`, `NumberTheory.Discrepancy.min_one_sub`, `NumberTheory.Discrepancy.volume_real_centeredProjBox`: corner-anchored intervals $J(t)$, projected boxes $J_u(\mathbf{t})$, and Lebesgue volumes.
- `NumberTheory.Discrepancy.l2CenteredDiscrepancySq`, `NumberTheory.Discrepancy.l2CenteredDiscrepancy`, `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_comp_equiv`, `NumberTheory.Discrepancy.localDiscrepancy_centeredProjBox_empty`, `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_eq_sum_univ`: geometric centered $L_2$ discrepancies, permutation invariance, and full-powerset sum representation on $[0, 1)^d$.
- `NumberTheory.Discrepancy.setIntegral_centeredIco_volume_sq`, `NumberTheory.Discrepancy.setIntegral_centeredIco_indicator_mul_volume`, `NumberTheory.Discrepancy.setIntegral_centeredIco_indicator_mul_indicator`, `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_eq_hickernell`: 1D centered kernel integrals and Hickernell's closed-form formula in all dimensions $d \in \mathbb{N}$.
- `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_reflect_finset`, `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_one_sub`, `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_comp_coord_equiv`, `NumberTheory.Discrepancy.l2StarDiscrepancySq_one_sub_ne_quarter_two`, `NumberTheory.Discrepancy.l2CenteredDiscrepancySq_const_half`, `NumberTheory.Discrepancy.l2StarDiscrepancySq_const_half`: hyperoctahedral symmetry, reflection asymmetry of star discrepancy, and cube-center evaluations.
- `NumberTheory.Discrepancy.integral_l2CenteredDiscrepancySq_uniformCube`, `NumberTheory.Discrepancy.integral_l2StarDiscrepancySq_uniformCube`: exact mean-square expectations under the i.i.d. uniform measure on $([0, 1]^d)^N$.

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*


### Chen's Discrepancy Lower Bound for Absolutely Continuous Planar Measures

`PaperLib.NumberTheory.Discrepancy.ChenLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/ChenLowerBound.lean) · 4 public theorems · 3 definitions · 1,472 lines

Unconditional two-dimensional discrepancy lower bounds for arbitrary absolutely continuous probability measures supported on $[0, 1]^2$, proved under standard Lean axioms. Using Lebesgue's differentiation theorem on $\mathbb{R}^2$ to select an interior subsquare on which the Radon–Nikodym density $\frac{d\mu}{d\lambda}$ has positive value and small $L^1$ oscillation, combined with Fubini's theorem for two-dimensional Haar inner products of cumulative density errors and Bessel's inequality over empty dyadic boxes, we prove that every $N$-point configuration in $\mathbb{R}^2$ ($N \ge 1$) has a closed anchored box $[0, t_1] \times [0, t_2] \subseteq [0, 1]^2$ on which the normalized $\mu$-discrepancy is at least $c_\mu \sqrt{\log N} / N$.

**Main declarations**

- `NumberTheory.Discrepancy.chen_lower_bound_closedBox_two`, `NumberTheory.Discrepancy.chen_lower_bound_measureStarDiscrepancy_two_lt`, `NumberTheory.Discrepancy.chen_lower_bound_measureStarDiscrepancy_two`, `NumberTheory.Discrepancy.chen_lower_bound_measureRectDiscrepancy_two`: for every probability measure $\mu \ll \lambda$ on $\mathbb{R}^2$ with $\mu(([0, 1]^2)^c) = 0$, there exists $c > 0$ such that for every $N \ge 1$ and every $P : \mathrm{Fin}\, N \to \mathbb{R}^2$, $D^*(\mu_{\mathcal{P}}, \mu) > \frac{c \sqrt{\log N}}{N}$ (and some $t \in [0, 1]^2$ achieves closed-box discrepancy $\ge \frac{c \sqrt{\log N}}{N}$).

**Sources**: [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chen 1980](https://doi.org/10.1112/s0025579300010044), *On irregularities of distribution*; [Schmidt 1972](https://doi.org/10.4064/aa-21-1-45-50), *Irregularities of distribution, VII*


### Moment Obstruction and Higher-Dimensional Half-Space Discrepancy of Centered Grids

`PaperLib.NumberTheory.Discrepancy.ChenTravaglini` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/ChenTravaglini.lean) · 14 public theorems · 2 definitions · 1,167 lines

While W. W. L. Chen and G. Travaglini, "An $L^1$ estimate for half-space discrepancy", *Acta Arithmetica* 146 (2011), no. 3, 203–214, Theorem 1 (`doi:10.4064/aa146-3-1`), proves the *existence* of an $N$-point configuration in $[-1, 1]^d$ whose spherical $L^1(\mathbb{S}^{d-1})$ half-space discrepancy is $O_d((\log N)^d)$ (via translation averaging), and while the unshifted centered subcube grid `centeredGrid 2 M` in dimension $d = 2$ satisfies the explicit uniform bound `8 * (log ((2M + 1)^2))^2` (`PlanarDiscrepancy.lean`), the deterministic unshifted subcube-center grid `centeredGrid d M` fails every polylogarithmic $L^1(\mathbb{S}^{d-1})$ half-space discrepancy bound in all dimensions $d \ge 3$.

**Main declarations**

- `NumberTheory.Discrepancy.ae_halfSpaceDiscrepancy_zero`, `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_zero`, `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_zero_le`, `NumberTheory.Discrepancy.not_exists_halfSpaceDiscrepancy_bound_zero`
- `NumberTheory.Discrepancy.sum_centeredGrid_inner_sq`, `NumberTheory.Discrepancy.integral_centeredCube_inner_sq`, `NumberTheory.Discrepancy.integral_mul_halfSpaceDiscrepancy`, `NumberTheory.Discrepancy.le_intervalIntegral_abs_halfSpaceDiscrepancy`, `NumberTheory.Discrepancy.le_of_forall_integral_abs_halfSpaceDiscrepancy_le`
- `NumberTheory.Discrepancy.not_exists_mul_pow_sub_two_le_log_pow`, `NumberTheory.Discrepancy.not_exists_halfSpaceDiscrepancy_bound_of_three_le`, `NumberTheory.Discrepancy.not_chen_travaglini_halfSpace_l1_discrepancy_of_three_le`, `NumberTheory.Discrepancy.not_chen_travaglini_halfSpace_l1_discrepancy_three`, `NumberTheory.Discrepancy.not_chen_travaglini_halfSpace_l1_discrepancy`

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Chen & Travaglini 2011](https://doi.org/10.4064/aa146-3-1), *An L1 estimate for half-space discrepancy*; [Alexander 1990](https://doi.org/10.1007/bf02123006), *Geometric methods in the study of irregularities of distribution*; [Beck 1987](https://doi.org/10.1007/bf02392553), *Irregularities of distribution. I*


### Cosecant-Squared Lattice Sums, Dedekind Sums, and Continued Fractions

`PaperLib.NumberTheory.Discrepancy.CosecantDedekind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/CosecantDedekind.lean) · 33 public theorems · 4 definitions · 1,308 lines

Flags: 1 formalization caveat

Euler's cosecant-squared partial-fraction series on $\mathbb{R} \setminus \mathbb{Z}$, the cosecant-squared lattice sum $\sum_{r=1}^{q-1} \sin^{-2}(\pi r / q) \sin^{-2}(\pi r p / q)$ and its double congruence-lattice reciprocal-square identity, the inhomogeneous fractional-part bridge to `GaussSum.dedekindSum`, Hickerson's continued-fraction telescoping identity, and logarithmic convergent-denominator growth plus quadratic-logarithmic cosecant-squared lattice sum bounds for irrationals with bounded partial quotients.

**Main declarations**

- `NumberTheory.Discrepancy.hasSum_int_one_div_add_sq`, `tsum_int_one_div_add_sq`
- `NumberTheory.Discrepancy.cosecantSqLatticeSum`, `cosecantSqLatticeSum_def`, `cosecantSqLatticeSum_zero`, `cosecantSqLatticeSum_one`, `cosecantSqLatticeSum_nonneg`, `cosecantSqLatticeSum_neg_left`, `cosecantSqLatticeSum_add_mul`, `cosecantSqLatticeSum_congr`, `cosecantSqLatticeSum_eq_of_mul_modEq_one`, `cosecantSqLatticeSum_one_two`
- `NumberTheory.Discrepancy.nonMultCongruenceLattice`, `nonMultCongruenceLattice_def`, `mem_nonMultCongruenceLattice`, `summable_nonMultCongruenceLattice_inv_sq`, `tsum_nonMultCongruenceLattice_inv_sq`
- `NumberTheory.Discrepancy.sum_half_sub_fract_eq_dedekindSum`
- `NumberTheory.Discrepancy.cfPartialQuotient`, `cfPartialQuotient_def`, `cfPartialQuotient_zero`, `cfPartialQuotient_succ`, `one_le_cfPartialQuotient_succ`, `den_convergent_zero`, `num_convergent_zero`, `den_convergent_one`, `num_convergent_one`, `den_convergent_add_two`, `num_convergent_add_two`, `abs_twelve_mul_dedekindSum_convergent_sub_altSum_le`, `abs_twelve_mul_dedekindSum_convergent_add_altSum_range_le`
- `NumberTheory.Discrepancy.log_den_convergent_le_of_bdd`, `le_log_den_convergent`, `cosecantSqLatticeSum_convergent_le_of_bdd`

**Sources**: [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Davenport 1956](https://doi.org/10.1112/s0025579300001807), *Note on irregularities of distribution*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*


### Multidimensional Erdős–Turán–Koksma–Szüsz Discrepancy Inequality

`PaperLib.NumberTheory.Discrepancy.ErdosTuranKoksma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/ErdosTuranKoksma.lean) · 24 public theorems · 2 definitions · 840 lines

This module establishes the multidimensional Erdős–Turán–Koksma–Szüsz discrepancy inequality with Cochrane's $(3/2)^d$ exponential constant via tensor-product Vaaler trigonometric approximation (`PaperLib.NumberTheory.Analytic.VaalerApproximation`), together with its normalized counterpart, the axis-aligned box-hitting criterion, and planar grid and diagonal benchmark witnesses.

**Main declarations**

- `NumberTheory.Discrepancy.prodWeight`: multiplicative frequency weight $r(\mathbf{k}) = \prod_{i=1}^d \max\{1, |k_i|\}$, with `prodWeight_zero`, `one_le_prodWeight`, `prodWeight_pos`, `prodWeight_neg`, `prodWeight_finOne`, and `prodWeight_eq_prod_filter_ne_zero`.
- `NumberTheory.Discrepancy.freqBox`: punctured cubic frequency box $\mathcal{B}_d(K) = \{\mathbf{k} \in \mathbb{Z}^d \setminus \{\mathbf{0}\} : \|\mathbf{k}\|_\infty \le K\}$, with `mem_freqBox` and `card_freqBox`.
- `NumberTheory.Discrepancy.abs_localDiscrepancy_fract_axisBox_le_etks`, `NumberTheory.Discrepancy.linfExtremeDiscrepancy_fract_le_etks`, `NumberTheory.Discrepancy.linfStarDiscrepancy_fract_le_etks`, `NumberTheory.Discrepancy.linfExtremeDiscrepancy_fract_div_le_etks`, `NumberTheory.Discrepancy.linfStarDiscrepancy_fract_div_le_etks`: unnormalized and normalized multidimensional Erdős–Turán–Koksma–Szüsz discrepancy bounds.
- `NumberTheory.Discrepancy.exists_fract_mem_axisBox_of_linfExtremeDiscrepancy_div_lt`, `NumberTheory.Discrepancy.exists_fract_mem_axisBox_of_etks_lt`: axis-aligned box-hitting criteria when normalized extreme discrepancy (or the Erdős–Turán–Koksma–Szüsz bound) is strictly smaller than box volume.
- `NumberTheory.Discrepancy.linfExtremeDiscrepancy_planar_grid_div_le`, `NumberTheory.Discrepancy.exists_planar_grid_mem_axisBox`, `NumberTheory.Discrepancy.not_exists_planar_diag_fract_mem_offDiag_axisBox`, `NumberTheory.Discrepancy.quarter_le_linfExtremeDiscrepancy_planar_diag_div`, `NumberTheory.Discrepancy.norm_sum_stdExp_planar_diag_antiDiag`: positive and negative two-dimensional benchmark witnesses.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Cochrane 1987](https://doi.org/10.1016/0022-314x(87)90045-x), *On a trigonometric inequality of Vinogradov*; [Vaaler 1985](https://doi.org/10.1090/s0273-0979-1985-15349-2), *Some extremal functions in Fourier analysis*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*


### Hyperbolic Fibonacci Cone Decomposition and Borda's Cosecant-Squared Asymptotic

`PaperLib.NumberTheory.Discrepancy.FibonacciCosecant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/FibonacciCosecant.lean) · 14 public theorems · 14 definitions · 1,134 lines

Consecutive Fibonacci lattice identities, the hyperbolic simplicial-cone decomposition of the Fibonacci congruence lattice $\Lambda^*(F_n, F_{n+1})$, Borda's exact asymptotic for the Fibonacci cosecant-squared lattice sum (both parameterized by the golden norm series and unconditionally), and the Binet logarithmic growth rate of Fibonacci numbers.

**Main declarations**

- `NumberTheory.Discrepancy.isCoprime_fib_nat_succ`
- `NumberTheory.Discrepancy.fibBasisVec`, `fibBasisVec_def`, `fibBasisVec_fst`, `fibBasisVec_snd`, `fibBasisVec_zero`, `fibBasisVec_dvd_congruence`, `fibBasisVec_det`, `fibBasisVec_span_iff`, `fibBasisVec_coords_unique`
- `NumberTheory.Discrepancy.tendsto_fibCongruenceLattice_inv_sq_of_hasSum`
- `NumberTheory.Discrepancy.tendsto_cosecantSqLatticeSum_fib_of_hasSum`
- `NumberTheory.Discrepancy.tendsto_fibCongruenceLattice_inv_sq`
- `NumberTheory.Discrepancy.tendsto_cosecantSqLatticeSum_fib`
- `NumberTheory.Discrepancy.tendsto_log_fib_succ_div_nat`

**Sources**: [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*; [Davenport 1956](https://doi.org/10.1112/s0025579300001807), *Note on irregularities of distribution*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*


### Fourier Representation, Diaphony, 1D Identities, and Sobolev RKHS Discrepancy

`PaperLib.NumberTheory.Discrepancy.FourierRKHS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/FourierRKHS.lean) · 52 public theorems · 12 definitions · 1,396 lines

Flags: 1 formalization caveat

Fourier-analytic and reproducing-kernel Hilbert space theory of multidimensional $L_2$ star, extreme, and periodic discrepancies for point configurations in $[0, 1)^d$:

1. **Zinterhof exponential-sum identity and diaphony**: weights $r(\mathbf{k})$, diaphony $F_N(\mathcal{P})$, absolute summability, and the exponential-sum representation of $(L_{2,N}^{\mathrm{per}}(\mathcal{P}))^2$.
2. **One-dimensional Koksma Parseval identity and comparison**: Koksma's Fourier identity for $(L_{2,N}(\mathcal{P}))^2$ and $L_{2,N}^{\mathrm{per}}(\mathcal{P}) \le \sqrt{2}\, L_{2,N}(\mathcal{P})$.
3. **One-dimensional periodic--extreme relation and monotone formulas**: the exact identity $(L_{2,N}^{\mathrm{per}}(\mathcal{P}))^2 = 2 (L_{2,N}^{\mathrm{extr}}(\mathcal{P}))^2$ and closed-form expressions for ordered point sets in $[0, 1)$.
4. **Anchored Sobolev RKHS and Morokoff--Caflisch inequality**: canonical `RKHS` realization of $H_d$ on $[0, 1)^d$, its closed extreme subspace $H_d^{\mathrm{extr}} \subseteq H_d$ via `RKHS.RKHSSubmodule`, reproducing kernels, worst-case quadrature error identities via `RKHS.quadratureErrorCLM`, and $L_{2,N}^{\mathrm{extr}}(\mathcal{P}) \le L_{2,N}(\mathcal{P})$.

**Public declarations** (extracted from source; the module docstring lists none)

`zinterhofWeight1D`, `zinterhofWeight1D_def`, `zinterhofWeight1D_zero`, `zinterhofWeight1D_of_ne_zero`, `zinterhofWeight1D_pos`, `zinterhofWeight1D_neg`, `zinterhofWeight`, `zinterhofWeight_def`, `zinterhofWeight_zero`, `zinterhofWeight_pos`, `zinterhofWeight_neg`, `diaphony`, `diaphony_def`, `diaphony_nonneg`, `summable_zinterhof_exp`, `l2PeriodicDiscrepancySq_eq_tsum_exp`, `l2PeriodicDiscrepancy_eq_diaphony`, `summable_koksma_exp`, `l2PeriodicDiscrepancySq_one_eq_tsum_pnat`, `l2StarDiscrepancySq_one_eq_koksma`, `l2PeriodicDiscrepancy_le_sqrt_two_mul_star`, `l2PeriodicDiscrepancySq_one_eq_two_mul_extreme`, `l2PeriodicDiscrepancy_one_eq_sqrt_two_mul_extreme`, `l2PeriodicDiscrepancySq_one_of_monotone`, `l2ExtremeDiscrepancySq_one_of_monotone`, `l2ExtremeDiscrepancySq_one_eq_twelfth_add_of_monotone`, `AnchoredSobolevSpace`, `zero_toLp`, `add_toLp`, `neg_toLp`, `sub_toLp`, `smul_toLp`, `toLp_injective`, `toLpAddHom`, `toLpLinear`, `norm_eq_norm_toLp`, `inner_eq_inner_toLp`, `toLpEquiv`, `toLpEquiv_apply`, `toLpEquiv_symm_apply` …

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Lev 1995](https://doi.org/10.1007/bf01874577), *On two versions of L2-discrepancy and geometrical interpretation of diaphony*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*


### Generalized Star Discrepancy on Bounded Regions and Boxes

`PaperLib.NumberTheory.Discrepancy.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/Generalized.lean) · 51 public theorems · 6 definitions · 1,019 lines

Flags: 2 formalization caveats

Theory of normalized generalized star discrepancy $D^*(A, \Omega)$ for finite point sets $A \subset \mathbb{R}^d$ relative to measurable regions $\Omega \subset \mathbb{R}^d$, unit-cube equivalence with `linfStarDiscrepancy`, affine box scaling and Halton boxes, and region-union discrepancy inequalities for null-intersecting measurable regions.

**Main declarations**

- `NumberTheory.Discrepancy.nonnegOrthant`, `NumberTheory.Discrepancy.closedBox`: the nonnegative orthant $[0, \infty)^d$ and closed boxes $\prod_{i=1}^d [a_i, b_i]$, with measurability, compactness, boundedness, volume formula, and boundary-nullness.
- `NumberTheory.Discrepancy.genStarDiscrepancy`, `NumberTheory.Discrepancy.genStarDiscrepancy_nonneg`, `NumberTheory.Discrepancy.genStarDiscrepancy_le_one`, `NumberTheory.Discrepancy.abs_div_card_sub_volume_le_genStarDiscrepancy`: normalized generalized star discrepancy $D^*(A, \Omega)$ and its basic bounds.
- `NumberTheory.Discrepancy.genStarDiscrepancy_unitCube`, `NumberTheory.Discrepancy.genStarDiscrepancy_image_unitCube`, `NumberTheory.Discrepancy.boxScale`, `NumberTheory.Discrepancy.boxUnscale`, `NumberTheory.Discrepancy.genStarDiscrepancy_image_boxScale_eq`, `NumberTheory.Discrepancy.genStarDiscrepancy_image_boxUnscale_eq`, `NumberTheory.Discrepancy.genStarDiscrepancy_image_sub_eq_boxUnscale`: unit-cube equivalence with `linfStarDiscrepancy P / N` and affine box scaling/unscaling.
- `NumberTheory.Discrepancy.radicalInverse_injective`, `NumberTheory.Discrepancy.haltonSeq_injective`, `NumberTheory.Discrepancy.haltonBox`, `NumberTheory.Discrepancy.exists_genStarDiscrepancy_haltonBox_le`, `NumberTheory.Discrepancy.tendsto_genStarDiscrepancy_haltonBox_zero`: injectivity of Halton sequences, scaled Halton boxes, and $O_d((\log M)^d / M)$ discrepancy upper bounds on $[a, b]$.
- `NumberTheory.Discrepancy.genStarDiscrepancy_union_le`, `NumberTheory.Discrepancy.genStarDiscrepancy_union_lt`, `NumberTheory.Discrepancy.genStarDiscrepancy_biUnion_le`: region-union discrepancy inequalities for null-intersecting measurable regions.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Halton 1960](https://doi.org/10.1007/bf01386213), *On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*


### Dedekind Zeta Value of `ℚ(√5)` and Golden Norm Series

`PaperLib.NumberTheory.Discrepancy.GoldenNormSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/GoldenNormSeries.lean) · 15 public theorems · 15 definitions · 1,158 lines

Evaluates `L(2, χ₅) = 4π² / (25√5)`, proves `(goldenNormCount m : ℤ) = ∑ d ∈ m.divisors, χ₅(d)` via the norm-Euclidean ring `ℤ[φ]`, and deduces `∑_{a≥1, b≥0} (a² + 3ab + b²)⁻² = 2π⁴ / (75√5)`.

**Main declarations**

- `NumberTheory.Discrepancy.chi5`, `NumberTheory.Discrepancy.hasSum_chi5_div_sq`
- `NumberTheory.Discrepancy.goldenNormCount`, `NumberTheory.Discrepancy.goldenNormCount_eq_sum_divisors`
- `NumberTheory.Discrepancy.hasSum_goldenNorm_inv_sq`, `NumberTheory.Discrepancy.summable_goldenNorm_inv_sq`, `NumberTheory.Discrepancy.tsum_goldenNorm_inv_sq`

**Sources**: [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Borda 2017](https://doi.org/10.1016/j.jnt.2016.08.016), *On the theorem of Davenport and generalized Dedekind sums*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*


### Centered Regular Grids and Half-Space Discrepancy on the Hypercube

`PaperLib.NumberTheory.Discrepancy.HalfSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/HalfSpace.lean) · 55 public theorems · 6 definitions · 993 lines

This module develops the geometric and measure-theoretic foundations of half-space discrepancy for centered regular grids inside the $d$-dimensional cube $[-1, 1]^d \subseteq \mathbb{R}^d$ (`EuclideanSpace ℝ (Fin d)`), together with directional $L^1$ integration over the unit sphere $\mathbb{S}^{d-1}$ equipped with `TauCeti.Probability.uniformSphereMeasure`:

1. **Centered hypercube (`centeredCube`)**: $[-1, 1]^d$ in `EuclideanSpace ℝ (Fin d)`, its compactness, closedness, measurability, Euclidean diameter bound $\|x\| \le \sqrt{d}$, central symmetry, and Lebesgue measure $2^d$.
2. **Centered regular subcube grid (`centeredGridPt`, `centeredGrid`)**: the $(2M + 1)^d$ centers $h j$ ($h = 2 / (2M + 1)$, $j \in \{-M, \dots, M\}^d$) of the congruent subcubes tiling $[-1, 1]^d$, injectivity of the index map, cardinality $(2M + 1)^d$, containment in `centeredCube d`, central symmetry, and reindexed summation.
3. **Half-space slices (`halfSpaceCube`) and signed half-space discrepancy (`halfSpaceDiscrepancy`)**: $P_{\theta, t} = \{x \in [-1, 1]^d \mid \langle \theta, x \rangle \le t\}$, complementary volume identity $\mathrm{vol}(P_{\theta, -t}) + \mathrm{vol}(P_{\theta, t}) = 2^d$, uniform bound $|D_{d, M}(\theta, t)| \le (2M + 1)^d$, vanishing for $t < -\sqrt{d}$ and $t \ge \sqrt{d}$, joint measurability on $\mathbb{S}^{d-1} \times \mathbb{R}$, and $L^1$ integrability on $\mathbb{S}^{d-1}$.
4. **Threshold negation symmetry (`integral_abs_halfSpaceDiscrepancy_neg`)**: for $d \ge 2$ and $t > 0$, atomlessness of directional linear observables on $\mathbb{S}^{d-1}$ implies that $D_{d, M}(\theta, -t) = -D_{d, M}(\theta, t)$ for $\sigma_d$-almost every $\theta$, whence the spherical $L^1$ discrepancy is even in $t$.
5. **Unconditional one-dimensional bound and sharpness witnesses** (under standard Lean axioms): in dimension $d = 1$, $|D_{1, M}(\theta, t)| \le 1 / 2$ everywhere and the spherical $L^1$ norm is bounded by $\frac{1}{2} \log(2M + 1)$ for $M \ge 1$; at $M = 0$ and $t = 0$, the spherical $L^1$ norm equals $1 / 2$ for all $d \ge 1$ (showing necessity of $M \ge 1$ in polylogarithmic bounds); and along coordinate axes at $t = 0$, $|D_{d, M}(e_0, 0)| = (2M + 1)^{d-1} / 2$ (showing necessity of spherical averaging).

**Main declarations**

- `NumberTheory.Discrepancy.centeredCube`, `NumberTheory.Discrepancy.volume_centeredCube`, `NumberTheory.Discrepancy.volume_real_centeredCube`
- `NumberTheory.Discrepancy.centeredGridPt`, `NumberTheory.Discrepancy.centeredGrid`, `NumberTheory.Discrepancy.card_centeredGrid`
- `NumberTheory.Discrepancy.halfSpaceCube`, `NumberTheory.Discrepancy.halfSpaceDiscrepancy`, `NumberTheory.Discrepancy.measurable_uncurry_halfSpaceDiscrepancy`, `NumberTheory.Discrepancy.integrable_abs_halfSpaceDiscrepancy`
- `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_neg`
- `NumberTheory.Discrepancy.abs_halfSpaceDiscrepancy_one_le_half`, `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_one_le`
- `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_zero_zero`, `NumberTheory.Discrepancy.exists_theta_abs_halfSpaceDiscrepancy_ge`

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Chen & Travaglini 2011](https://doi.org/10.4064/aa146-3-1), *An L1 estimate for half-space discrepancy*; [Alexander 1990](https://doi.org/10.1007/bf02123006), *Geometric methods in the study of irregularities of distribution*; [Beck 1987](https://doi.org/10.1007/bf02392553), *Irregularities of distribution. I*


### Hammersley Point Sets and $O_d((\log N)^{d-1}/N)$ Star Discrepancy

`PaperLib.NumberTheory.Discrepancy.Hammersley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/Hammersley.lean) · 23 public theorems · 1 definitions · 452 lines

Flags: 1 formalization caveat

Finite $d$-dimensional Hammersley low-discrepancy point sets `hammersleyPoints d N` in $[0, 1)^d$ and their $O_d((\log N)^{d-1})$ unnormalized (equivalently $O_d((\log N)^{d-1} / N)$ normalized) star and extreme $L_\infty$ discrepancy upper bounds for all dimensions $d \in \mathbb{N}$ and all $N \ge 2$, deduced via a general Roth--Halton prefix-lifting inequality from Halton sequence bounds.

**Main declarations**

- `NumberTheory.Discrepancy.hammersleyPoints`: $d$-dimensional $N$-point Hammersley point set in $[0, 1)^d$, with `hammersleyPoints_def`, `hammersleyPoints_zero`, `hammersleyPoints_succ_castSucc`, `hammersleyPoints_succ_last`, `hammersleyPoints_one_apply`, and `hammersleyPoints_mem_unitCube`.
- `NumberTheory.Discrepancy.linfStarDiscrepancy_snoc_div_le`: general Roth--Halton prefix-lifting inequality showing that appending $k / M$ increases unnormalized star discrepancy by at most $1$ above the prefix maximum over $1 \le a \le M$.
- `NumberTheory.Discrepancy.linfStarDiscrepancy_hammersleyPoints_one_le`, `NumberTheory.Discrepancy.linfStarDiscrepancy_hammersleyPoints_one_eq`, `NumberTheory.Discrepancy.exists_linfStarDiscrepancy_hammersleyPoints_le`, `NumberTheory.Discrepancy.exists_linfStarDiscrepancy_div_hammersleyPoints_le`, `NumberTheory.Discrepancy.exists_linfExtremeDiscrepancy_hammersleyPoints_le`, `NumberTheory.Discrepancy.exists_linfExtremeDiscrepancy_div_hammersleyPoints_le`: dimension-$1$ sharpness and $d$-dimensional Hammersley discrepancy bounds.
- `NumberTheory.Discrepancy.hammersleyPoints_one_two_val`, `NumberTheory.Discrepancy.hammersleyPoints_two_two_val`, `NumberTheory.Discrepancy.linfStarDiscrepancy_hammersleyPoints_one_two_le`, `NumberTheory.Discrepancy.not_linfStarDiscrepancy_hammersleyPoints_zero_points_gt_zero`, `NumberTheory.Discrepancy.not_linfStarDiscrepancy_hammersleyPoints_one_one_lt_one`, `NumberTheory.Discrepancy.one_half_le_linfStarDiscrepancy_hammersleyPoints_two_one`, `NumberTheory.Discrepancy.not_linfStarDiscrepancy_hammersleyPoints_two_one_le_mul_log`: concrete positive, negative, and boundary witnesses.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Hammersley 1960](https://doi.org/10.1111/j.1749-6632.1960.tb42846.x), *Monte Carlo methods for solving multivariable problems*; [Halton 1960](https://doi.org/10.1007/bf01386213), *On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*


### Multidimensional Zaremba Identity and Hardy--Krause Koksma--Hlawka Inequality

`PaperLib.NumberTheory.Discrepancy.HardyKrause` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/HardyKrause.lean) · 35 public theorems · 5 definitions · 1,212 lines

Flags: 1 formalization caveat

This module develops the multidimensional Hardy--Krause smooth variation and proves Zaremba's exact representation formula and the multidimensional Koksma--Hlawka quadrature error bound for functions in `QMC.IsMixedSmooth 1` on the unit cube $[0, 1]^d$, together with open-domain mixed smoothness closure (`IsMixedSmoothOn`) and separable-product smoothness API.

**Main declarations**

- `NumberTheory.Discrepancy.subsetMultiIdx`, `NumberTheory.Discrepancy.anchorAtOne`: characteristic multi-index $\mathbf{1}_u \in \{0, 1\}^s$ and anchored point $(t_u, 1_{u^c})$.
- `NumberTheory.Discrepancy.hardyKrauseSmoothVariation`, `NumberTheory.Discrepancy.qmcQuadError`: Hardy--Krause smooth variation $V_{\mathrm{HK}}(f)$ and quasi-Monte Carlo quadrature error.
- `NumberTheory.Discrepancy.pointwise_eq_zaremba_sum`: Zaremba's exact pointwise representation identity for functions in `QMC.IsMixedSmooth 1`.
- `NumberTheory.Discrepancy.integral_sub_avg_eq_zaremba`: Zaremba's quadrature error identity expressing integration error as a sum of local discrepancy integrals over nonempty coordinate subsets.
- `NumberTheory.Discrepancy.abs_integral_sub_avg_le_hardyKrause_mul_starDiscrepancy`: multidimensional Hardy--Krause Koksma--Hlawka inequality `qmcQuadError d f P ≤ hardyKrauseSmoothVariation d f * BracketingCover.starDiscrepancy P`.
- `NumberTheory.Discrepancy.IsMixedSmoothOn`, `NumberTheory.Discrepancy.mixedPartialDeriv_add`, `NumberTheory.Discrepancy.isMixedSmooth_add`, `NumberTheory.Discrepancy.mixedPartialDeriv_const_mul`, `NumberTheory.Discrepancy.isMixedSmooth_const_mul`, `NumberTheory.Discrepancy.mixedPartialDeriv_const_mul_prod`, `NumberTheory.Discrepancy.isMixedSmooth_const_mul_prod`, `NumberTheory.Discrepancy.hardyKrauseSmoothVariation_mul_two_fin2`: algebraic closure, separable-product smoothness API, and an explicit 2D witness.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Zaremba 1968](https://doi.org/10.4064/ap-21-1-85-96), *Some applications of multidimensional integration by parts*; [Owen 2005](https://doi.org/10.1142/9789812567765_0004), *Multidimensional Variation for Quasi-Monte Carlo*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Hlawka 1961](https://doi.org/10.1007/bf02415361), *Funktionen von beschränkter Variatiou in der Theorie der Gleichverteilung*


### Alternating Box Differences, Vitali Variation, and Hardy--Krause Variation

`PaperLib.NumberTheory.Discrepancy.HardyKrauseVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/HardyKrauseVariation.lean) · 61 public theorems · 13 definitions · 1,175 lines

Foundational theory of multidimensional alternating box differences $\Delta(f; a, b)$, coordinate face restrictions, tensor partitions of $[0, 1]^\iota$, Vitali variation $V^{(\iota)}(f)$, and Hardy--Krause variation $V_{\mathrm{HK}}(f)$ on the unit cube $[0, 1]^\iota$, proved under standard Lean axioms.

**Main declarations**

- `NumberTheory.Discrepancy.alternatingDiff`, `NumberTheory.Discrepancy.faceRestrict`: multidimensional alternating box differences $\Delta(f; a, b)$ over an arbitrary finite index type `ι`, coordinatewise splitting and subgrid telescoping, product factorization, face restrictions to coordinate subsets, and face expansions relative to the top corner $1$.
- `NumberTheory.Discrepancy.UnitGrid`, `NumberTheory.Discrepancy.gridLo`, `NumberTheory.Discrepancy.gridHi`, `NumberTheory.Discrepancy.gridMesh`, `NumberTheory.Discrepancy.gridVariation`: strictly increasing finite partitions of $[0, 1]$, tensor-grid cells and mesh, and grid variation sums.
- `NumberTheory.Discrepancy.vitaliVariation`, `NumberTheory.Discrepancy.hardyKrauseVariation`: `ℝ≥0∞`-valued Vitali variation and Hardy--Krause variation, subbox additivity bound, uniform oscillation bound $|f(x) - f(1)| \le V_{\mathrm{HK}}(f)$, equivalence with Mathlib's `eVariationOn` on $[0, 1]$ in dimension $1$, and exact evaluation on $\prod_i x_i$.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Owen 2005](https://doi.org/10.1142/9789812567765_0004), *Multidimensional Variation for Quasi-Monte Carlo*; [Hlawka 1961](https://doi.org/10.1007/bf02415361), *Funktionen von beschränkter Variatiou in der Theorie der Gleichverteilung*; [Zaremba 1968](https://doi.org/10.4064/ap-21-1-85-96), *Some applications of multidimensional integration by parts*


### Initial Weighted $L_p$ Discrepancies and $L_1$-Curse Open Conjectures

`PaperLib.NumberTheory.Discrepancy.InitialDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/InitialDiscrepancy.lean) · 15 public theorems · 4 definitions · 770 lines

Flags: states conjecture(s)

Exact initial discrepancy evaluations $\mathrm{disc}_p(0, d)$ at $N = 0$ points for the weighted star, extreme, and periodic $L_p$-discrepancies ($p \in [1, \infty]$), star-versus-periodic minimal and inverse discrepancy comparison via the weighted Lev shift, and canonical domain `Prop` definitions for the open $L_1$-discrepancy curse-of-dimensionality questions.

**Main declarations**

- `NumberTheory.Discrepancy.initWeightedLpStarDiscrepancy_eq`, `NumberTheory.Discrepancy.initWeightedLpStarDiscrepancy_top_eq`: exact initial star $L_p$ discrepancy $(p + 1)^{-d/p}$ for finite $p > 0$ and $1$ for $p = \infty$.
- `NumberTheory.Discrepancy.initWeightedLpExtremeDiscrepancy_eq`, `NumberTheory.Discrepancy.initWeightedLpExtremeDiscrepancy_top_eq`: exact initial extreme $L_p$ discrepancy $((p + 1)(p + 2))^{-d/p}$ for finite $p > 0$ and $1$ for $p = \infty$.
- `NumberTheory.Discrepancy.initWeightedLpPeriodicDiscrepancy_eq`, `NumberTheory.Discrepancy.initWeightedLpPeriodicDiscrepancy_top_eq`: exact initial periodic $L_p$ discrepancy $(p + 1)^{-d/p}$ for $p \in [1, \infty)$ and $1$ for $p = \infty$.
- `NumberTheory.Discrepancy.minWeightedLpStarDiscrepancy_le_periodic`, `NumberTheory.Discrepancy.invWeightedLpStarDiscrepancy_le_periodic`: comparison of minimal and inverse star versus periodic discrepancies across all weight classes and exponents $p \in [1, \infty]$.
- `NumberTheory.Discrepancy.StarL1DiscrepancyCurseConjecture`, `NumberTheory.Discrepancy.ExtremeL1DiscrepancyCurseConjecture`, `NumberTheory.Discrepancy.PeriodicL1DiscrepancyCurseConjecture`, `NumberTheory.Discrepancy.periodicL1DiscrepancyCurseConjecture_of_star`: open conjectures on the curse of dimensionality for star, extreme, and periodic $L_1$-discrepancies and the conditional implication from star to periodic $L_1$-discrepancy.

**Literature-linked results**

- *conjecture, exact match* — Formulates the open conjecture that unweighted L1 star discrepancy with non-negative or equal-weight QMC rules suffers from the curse of dimensionality. (1 declaration; Novak & Woźniakowski 2010; Novak & Pillichshammer 2023)
- *conjecture, exact match* — Formulates the open conjecture that unweighted L1 extreme discrepancy suffers from the curse of dimensionality. (1 declaration; Novak & Woźniakowski 2010; Novak & Pillichshammer 2023)
- *conjecture, exact match* — Formulates the open conjecture that unweighted periodic L1 discrepancy suffers from the curse of dimensionality. (1 declaration; Novak & Woźniakowski 2010; Novak & Pillichshammer 2023)

**Sources**: [Novak & Woźniakowski 2008](https://openalex.org/W3119524009), *Tractability of Multivariate Problems: Volume I: Linear Information*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Novak & Woźniakowski 2010](https://doi.org/10.4171/084), *Standard Information for Functionals*; [Novak & Pillichshammer 2023](https://doi.org/10.1016/j.jco.2023.101769), *The curse of dimensionality for the L-discrepancy with finite p*; [Lev 1995](https://doi.org/10.1007/bf01874577), *On two versions of L2-discrepancy and geometrical interpretation of diaphony*


### The Koksma--Hlawka Inequality and Exact Sharpness

`PaperLib.NumberTheory.Discrepancy.KoksmaHlawka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/KoksmaHlawka.lean) · 8 public theorems · 2 definitions · 1,154 lines

Lebesgue integrability of functions of finite Hardy--Krause variation on $[0, 1]^d$, the multidimensional Koksma--Hlawka quadrature error bound against `NumberTheory.BracketingCover.starDiscrepancy`, its classical one-dimensional Koksma specialization against Mathlib's `eVariationOn`, exact Hardy--Krause variation of anchored-box indicators, and exact sharpness of the constant $d_\infty^*(x)$, proved under standard Lean axioms.

**Main declarations**

- `NumberTheory.Discrepancy.integrableOn_closedUnitCube_of_hardyKrauseVariation_ne_top`: every function $f \colon [0, 1]^d \to \mathbb{R}$ of finite Hardy--Krause variation is Lebesgue integrable on $[0, 1]^d$.
- `NumberTheory.Discrepancy.koksma_hlawka`, `NumberTheory.Discrepancy.koksma_one_dim`: the multidimensional Koksma--Hlawka inequality and its one-dimensional Koksma specialization.
- `NumberTheory.Discrepancy.hardyKrauseVariation_indicator_anchoredBox`, `NumberTheory.Discrepancy.hardyKrauseVariation_indicator_anchoredBox_le_one`, `NumberTheory.Discrepancy.hardyKrauseVariation_indicator_anchoredBox_eq_one`, `NumberTheory.Discrepancy.koksma_hlawka_sharp`, `NumberTheory.Discrepancy.starDiscrepancy_le_of_koksma_hlawka`: exact Hardy--Krause variation of anchored-box indicators and sharpness of the Koksma--Hlawka inequality.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Hlawka 1961](https://doi.org/10.1007/bf02415361), *Funktionen von beschränkter Variatiou in der Theorie der Gleichverteilung*; [Owen 2005](https://doi.org/10.1142/9789812567765_0004), *Multidimensional Variation for Quasi-Monte Carlo*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*


### One-Dimensional Star Discrepancy, Subsequence Bounds, and Koksma--Hlawka Inequality

`PaperLib.NumberTheory.Discrepancy.KoksmaHlawkaExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/KoksmaHlawkaExt.lean) · 15 public theorems · 0 definitions · 1,232 lines

Exact one-dimensional closed-form star discrepancy formula for monotone point configurations, subsequence star discrepancy stability, integration-by-parts quadrature identity, Hölder $L^p$--$L^q$ and $L^1$--$L^\infty$ quadrature bounds for differentiable integrands, the full one-dimensional Koksma--Hlawka inequality for functions of bounded variation on $[0, 1]$, and sharpness results.

**Main declarations**

- `NumberTheory.Discrepancy.starDiscrepancy_finOne_eq`, `NumberTheory.Discrepancy.linfStarDiscrepancy_finOne_eq`: exact one-dimensional closed-form star discrepancy formula for ordered points $0 \le x_0 \le \dots \le x_{N-1} \le 1$.
- `NumberTheory.Discrepancy.starDiscrepancy_finOne_subseq_le`, `NumberTheory.Discrepancy.starDiscrepancy_finOne_subseq_le_sharp`, `NumberTheory.Discrepancy.starDiscrepancy_subseq_le`: subsequence star discrepancy stability bounds in dimension one and general dimension $d$.
- `NumberTheory.Discrepancy.integral_sub_avg_eq_integral_localDiscrepancy`: exact quadrature error identity via integration by parts.
- `NumberTheory.Discrepancy.abs_integral_sub_avg_le_eLpNorm_mul`, `NumberTheory.Discrepancy.abs_integral_sub_avg_le_rpow_mul`, `NumberTheory.Discrepancy.abs_integral_sub_avg_le_integral_abs_deriv_mul_starDiscrepancy`: Hölder $L^p$--$L^q$ and $L^1$--$L^\infty$ quadrature error bounds.
- `NumberTheory.Discrepancy.abs_integral_sub_avg_le_eVariationOn_mul_starDiscrepancy`: one-dimensional Koksma--Hlawka inequality for any function of bounded variation on $[0, 1]$, together with `NumberTheory.Discrepancy.boundedVariationOn_of_hasDerivAt` and `NumberTheory.Discrepancy.eVariationOn_le_integral_abs_deriv`.
- `NumberTheory.Discrepancy.starDiscrepancy_finOne_midpointGrid`, `NumberTheory.Discrepancy.abs_integral_sub_avg_id_singleton_zero`, `NumberTheory.Discrepancy.koksmaHlawka_equality_witness`: sharpness examples and the exact discrepancy of the midpoint grid.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Hlawka 1961](https://doi.org/10.1007/bf02415361), *Funktionen von beschränkter Variatiou in der Theorie der Gleichverteilung*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*


### Multidimensional Kronecker--Weyl Uniform Distribution

`PaperLib.NumberTheory.Discrepancy.KroneckerWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/KroneckerWeyl.lean) · 19 public theorems · 2 definitions · 1,196 lines

Multidimensional Kronecker--Weyl uniform distribution theory in $[0, 1]^d$, bridging discrete Cesàro equidistribution on the unit additive torus `UnitAddTorus (Fin d)` with box-counting uniform distribution (`IsUniformlyDistributedCube`) of fractional-part orbits $n \mapsto (\{n \theta_0\}, \dots, \{n \theta_{d-1}\})$:

- `1`-indexed Cesàro averages along `UnitAddTorus.torusMk (n • α)` for complex and real continuous observables under `UnitAddTorus.IsNonResonantModZ`, and conversely from `IsUniformlyDistributedCube` via multidimensional Riemann step approximations on $[0, 1)^d$.
- Multidimensional Kronecker--Weyl uniform distribution theorem: equivalence between `IsUniformlyDistributedCube (fun n i ↦ Int.fract ((n : ℝ) * θ i))`, `UnitAddTorus.IsNonResonantModZ θ`, and `LinearIndependent ℚ (Fin.cons (1 : ℝ) θ)`.
- Practical asymptotic box-frequency bounds for both half-open boxes `axisBox x y` and closed boxes `Set.pi Set.univ fun i ↦ Set.Icc (x i) (y i)`.
- Positive and negative examples (`Fin 1` at $\sqrt{2}$, `Fin 2` at $(\sqrt{2}, \sqrt{3})$, diagonal `Fin 2` at $(\sqrt{2}, \sqrt{2})$, and `0` in all positive dimensions).

**Main declarations**

- `NumberTheory.Discrepancy.tendsto_cesaro_Icc_continuousMap_complex_of_isNonResonantModZ`, `NumberTheory.Discrepancy.tendsto_cesaro_Icc_continuousMap_of_isNonResonantModZ`: $1$-indexed Cesàro equidistribution of continuous torus observables under non-resonance.
- `NumberTheory.Discrepancy.tendsto_cesaro_Icc_continuousMap_of_isUniformlyDistributedCube`, `NumberTheory.Discrepancy.tendsto_cesaro_Icc_continuousMap_complex_of_isUniformlyDistributedCube`: Weyl integration on `UnitAddTorus (Fin d)` from uniform distribution in $[0, 1]^d$.
- `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_mul_of_isNonResonantModZ`, `NumberTheory.Discrepancy.isNonResonantModZ_of_isUniformlyDistributedCube_fract_mul`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_mul_iff`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_mul_iff_linearIndependent`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_mul`: multidimensional Kronecker--Weyl uniform distribution theorem and equivalences.
- `NumberTheory.Discrepancy.IsUniformlyDistributedCube.eventually_card_filter_mem_axisBox_le`, `NumberTheory.Discrepancy.IsUniformlyDistributedCube.eventually_le_card_filter_mem_axisBox`, `NumberTheory.Discrepancy.eventually_card_filter_fract_mul_mem_axisBox_le`, `NumberTheory.Discrepancy.eventually_le_card_filter_fract_mul_mem_axisBox`, `NumberTheory.Discrepancy.eventually_card_filter_fract_mul_mem_pi_Icc_le`, `NumberTheory.Discrepancy.eventually_le_card_filter_fract_mul_mem_pi_Icc`: asymptotic counting bounds for half-open and closed boxes.
- `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_mul_finOne_sqrt_two`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_mul_finTwo_sqrt_two_sqrt_three`, `NumberTheory.Discrepancy.not_isUniformlyDistributedCube_fract_mul_finTwo_diag_sqrt_two`, `NumberTheory.Discrepancy.not_isUniformlyDistributedCube_fract_mul_zero`: positive and negative uniform-distribution examples.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*; [Ostrowski 1922](https://doi.org/10.1007/bf02940581), *Bemerkungen zur Theorie der Diophantischen Approximationen*; [Schmidt 1964](https://doi.org/10.1090/s0002-9947-1964-0159802-4), *Metrical theorems on fractional parts of sequences*


### $L_2$ Equidistribution Criteria, Centred Regular Grids, and Radical-Inverse Shifts

`PaperLib.NumberTheory.Discrepancy.L2Equidistribution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/L2Equidistribution.lean) · 49 public theorems · 9 definitions · 1,447 lines

Flags: 3 formalization caveats

Unconditional $L_2$ and diaphony characterizations of uniform distribution in $[0, 1]^d$, Niederreiter's one-dimensional monotone $L_2$ star discrepancy identity and optimal centred regular grid, and self-similar block-shift, digit-expansion, and symmetrized van der Corput identities for base-$b$ radical inversion.

**Main declarations**

- `Optimization.argminOn_congr_add_const`, `Optimization.argminOn_comp_strictMonoOn`: invariance of the global minimizer set `Optimization.argminOn` under additive shifts and strictly monotone post-compositions.
- `NumberTheory.Discrepancy.seqL2StarDiscrepancy`, `NumberTheory.Discrepancy.seqL2ExtremeDiscrepancy`, `NumberTheory.Discrepancy.seqL2PeriodicDiscrepancy`, `NumberTheory.Discrepancy.l2PeriodicDiscrepancy_le_two_pow_mul_linfExtremeDiscrepancy`, `NumberTheory.Discrepancy.seqL2PeriodicDiscrepancy_le_two_pow_mul_seqExtremeDiscrepancy`: normalized sequence $L_2$ discrepancies and the $2^d$ periodic-to-extreme domination bound.
- `NumberTheory.Discrepancy.isUniformlyDistributedCube_l2_tfae`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_iff_tendsto_seqL2StarDiscrepancy`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_iff_tendsto_seqL2ExtremeDiscrepancy`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_iff_tendsto_seqL2PeriodicDiscrepancy`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_iff_tendsto_diaphony`: six-way unconditional equivalence between uniform distribution in $[0, 1]^d$ and vanishing normalized $L_\infty$ and $L_2$ discrepancies, plus equivalence with vanishing diaphony on $[0, 1)^d$.
- `NumberTheory.Discrepancy.centeredRegularGrid`, `NumberTheory.Discrepancy.centeredRegularGridSet`, `NumberTheory.Discrepancy.l2StarDiscrepancySq_one_of_monotone`, `NumberTheory.Discrepancy.twelfth_le_l2StarDiscrepancySq_one`, `NumberTheory.Discrepancy.l2StarDiscrepancySq_centeredRegularGrid`, `NumberTheory.Discrepancy.l2StarDiscrepancySq_one_eq_twelfth_iff_of_monotone`, `NumberTheory.Discrepancy.l2StarDiscrepancySq_one_eq_twelfth_iff`, `NumberTheory.Discrepancy.argminOn_l2StarDiscrepancy_one_monotone`: centred regular grid $\Gamma_N$, Niederreiter's one-dimensional monotone $L_2$ formula, universal $1/12$ lower bound, and global minimizer characterization.
- `NumberTheory.Discrepancy.radicalInverse_mul_pow_add`, `NumberTheory.Discrepancy.radicalInverse_mul_pow`, `NumberTheory.Discrepancy.radicalInverse_pow`, `NumberTheory.Discrepancy.image_range_radicalInverse_pow`, `NumberTheory.Discrepancy.sum_range_radicalInverse_pow`, `NumberTheory.Discrepancy.radicalInverse_eq_sum_digits`, `NumberTheory.Discrepancy.vanDerCorput`, `NumberTheory.Discrepancy.symmVanDerCorput`: block-shift, scaling, block-bijection, and finite digit-sum identities for $\phi_b$, together with the base-$2$ van der Corput and symmetrized van der Corput sequences.

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Lev 1995](https://doi.org/10.1007/bf01874577), *On two versions of L2-discrepancy and geometrical interpretation of diaphony*; [Halton 1960](https://doi.org/10.1007/bf01386213), *On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals*; [Davenport 1956](https://doi.org/10.1112/s0025579300001807), *Note on irregularities of distribution*


### Measure-Theoretic Closed-Box Discrepancy, Bridges, and Quantile Bounds

`PaperLib.NumberTheory.Discrepancy.MeasureDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/MeasureDiscrepancy.lean) · 57 public theorems · 5 definitions · 1,281 lines

Flags: 1 formalization caveat

Closed-box measure-theoretic star and rectangular discrepancies `measureStarDiscrepancy` and `measureRectDiscrepancy` for Borel measures on $\mathbb{R}^d$, developed in Lean with standard axioms:

- **Empirical and unit-cube measures**: normalized empirical measure `empiricalPointMeasure` of an $N$-point configuration $\mathcal{P} : \mathrm{Fin}\,N \to \alpha$ and product uniform measure `unitCubeMeasure` on $[0, 1]^d$, with probability-measure instances, support properties, and closed-box volume formulas.
- **Measure-theoretic star and rectangular discrepancies**: supremum definitions over closed anchored boxes $[\mathbf{0}, \mathbf{t}]$ ($\mathbf{t} \in [0, 1]^d$) and closed axis-aligned boxes $[\mathbf{x}, \mathbf{y}]$ ($\mathbf{x}, \mathbf{y} \in [0, 1]^d$, $x_i \le y_i$), boundedness above, pseudometric properties, and the $2^d$ inclusion-exclusion equivalence valid even in the presence of atoms.
- **Bridges to geometric discrepancy, Halton prefixes, and Hammersley point sets**: inequality $D_N^*(\mathcal{P}) / N \le D^*(\mu_{\mathcal{P}}, \mu_{[0, 1]^d})$ for arbitrary configurations, exact equality when $\mathcal{P} \subset [0, 1)^d$, Halton sequence bounds in all dimensions, and Hammersley $O_d((\log N)^{d - 1} / N)$ bounds (giving $O(\log N / N)$ in dimension $d = 2$).
- **Planar $\mathbb{R} \times \mathbb{R}$ bridges**: pushforward/pullback lemmas along `MeasurableEquiv.finTwoArrow` connecting $\mathrm{Fin}\,2 \to \mathbb{R}$ discrepancy with closed rectangles $[a_1, b_1] \times [a_2, b_2] \subseteq [0, 1]^2$ and bivariate permutons.
- **One-dimensional quantile bound and sharpness witnesses**: unconditional $1 / (2N) \le 1 / N$ quantile upper bound for every Borel probability measure supported on $[0, 1]$, together with $N = 1$ and out-of-cube Dirac sharpness witnesses.

**Main declarations**

- `NumberTheory.Discrepancy.empiricalPointMeasure`, `NumberTheory.Discrepancy.unitCubeMeasure`: empirical point-set measure and $d$-dimensional unit-cube uniform measure.
- `NumberTheory.Discrepancy.measureStarDiscrepancy`, `NumberTheory.Discrepancy.measureRectDiscrepancy`: closed-box star and rectangular discrepancies between Borel measures on $\mathbb{R}^d$.
- `NumberTheory.Discrepancy.measureStarDiscrepancy_le_measureRectDiscrepancy`, `NumberTheory.Discrepancy.measureRectDiscrepancy_le_two_pow_mul_star`: equivalence $D^*(\mu, \nu) \le D^{\mathrm{rect}}(\mu, \nu) \le 2^d D^*(\mu, \nu)$ for arbitrary finite Borel measures (including measures with atoms).
- `NumberTheory.Discrepancy.linfStarDiscrepancy_div_le_measureStarDiscrepancy`, `NumberTheory.Discrepancy.measureStarDiscrepancy_empiricalPointMeasure_unitCubeMeasure`, `NumberTheory.Discrepancy.exists_measureStarDiscrepancy_halton_le`, `NumberTheory.Discrepancy.hammersleyPointSet`, `NumberTheory.Discrepancy.exists_measureStarDiscrepancy_hammersley_le`, `NumberTheory.Discrepancy.exists_measureStarDiscrepancy_unitCubeMeasure_two_le`: bridges to `linfStarDiscrepancy`, Halton prefixes, and Hammersley point sets.
- `NumberTheory.Discrepancy.exists_measureStarDiscrepancy_dim_one_le`, `NumberTheory.Discrepancy.half_le_measureStarDiscrepancy_singleton_one`, `NumberTheory.Discrepancy.measureStarDiscrepancy_empiricalPointMeasure_dirac_neg_one`: one-dimensional generalized-quantile upper bound and hypothesis-sharpness witnesses in Lean with standard axioms.

**Sources**: [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Aistleitner, Bilyk & Nikolov 2018](https://doi.org/10.1007/978-3-319-91436-7_8), *Tusnády's Problem, the Transference Principle, and Non-uniform QMC Sampling*; [Hammersley 1960](https://doi.org/10.1111/j.1749-6632.1960.tb42846.x), *Monte Carlo methods for solving multivariable problems*; [Halton 1960](https://doi.org/10.1007/bf01386213), *On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals*


### Niederreiter's Finite-Grid Formula for Star Discrepancy

`PaperLib.NumberTheory.Discrepancy.NiederreiterGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/NiederreiterGrid.lean) · 51 public theorems · 7 definitions · 694 lines

Finite coordinate-grid discretization of multidimensional $L_\infty$ star discrepancy on the half-open unit cube $[0, 1)^d$ (`PaperLib.MeasureTheory.unitCube d`), reducing the continuous supremum over anchored boxes $[0, t)$ ($t \in [0, 1]^d$) to a finite maximum over $(N + 1)^d$ grid points formed from the coordinates of the $N$-point configuration together with $0$ and $1$.

**Main declarations**

- `NumberTheory.Discrepancy.closedAxisBox`, `NumberTheory.Discrepancy.volume_real_closedAxisBox`, `NumberTheory.Discrepancy.volume_real_Icc_zero`: closed axis-aligned boxes $\prod_{i=1}^d [x_i, y_i] \subset \mathbb{R}^d$ and their Lebesgue volumes.
- `NumberTheory.Discrepancy.coordGrid`, `NumberTheory.Discrepancy.upperCoordGrid`, `NumberTheory.Discrepancy.lowerCoordGrid`: one-dimensional coordinate grids in $\mathbb{R}$ generated by $P_{k, j}$ together with $1$ or $0$.
- `NumberTheory.Discrepancy.pointGrid`, `NumberTheory.Discrepancy.upperPointGrid`, `NumberTheory.Discrepancy.lowerPointGrid`: product coordinate grids in $\mathbb{R}^d$ of cardinalities at most $N^d$ and $(N + 1)^d$, with nonemptiness and cube-enclosure lemmas.
- `NumberTheory.Discrepancy.linfStarDiscrepancy_eq_max_grid`, `NumberTheory.Discrepancy.linfStarDiscrepancy_eq_max_pointGrid`: Niederreiter's exact finite-grid and narrowed finite-grid formulas for unnormalized $L_\infty$ star discrepancy.
- `NumberTheory.Discrepancy.starDiscrepancy_eq_max_grid`, `NumberTheory.Discrepancy.starDiscrepancy_eq_max_pointGrid`: normalized finite-grid formulas for `NumberTheory.BracketingCover.starDiscrepancy`.
- `NumberTheory.Discrepancy.one_half_le_linfStarDiscrepancy`, `NumberTheory.Discrepancy.linfStarDiscrepancy_pos`, `NumberTheory.Discrepancy.inv_two_mul_le_starDiscrepancy`, `NumberTheory.Discrepancy.starDiscrepancy_pos`, `NumberTheory.Discrepancy.linfStarDiscrepancy_singleton_half`: universal positivity lower bounds and concrete midpoint evaluation.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Niederreiter 1972](https://doi.org/10.1007/bf02412017), *Discrepancy and convex programming*; [Caflisch 1998](https://doi.org/10.1017/s0962492900002804), *Monte Carlo and quasi-Monte Carlo methods*


### The Multidimensional Erdős–Turán–Koksma Inequality

`PaperLib.NumberTheory.Discrepancy.PeriodicDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/PeriodicDiscrepancy.lean) · 47 public theorems · 7 definitions · 1,447 lines

Flags: 2 formalization caveats

Multidimensional periodic $L_\infty$ discrepancy, Erdős–Turán–Koksma frequency weights, Cochrane's tensor-product Vaaler proof of the multidimensional Erdős–Turán–Koksma discrepancy inequality with explicit constant $C_{\mathrm{ETK}}(d) = (d + 1) 2^d$ for star, extreme, and periodic $L_\infty$ discrepancies, quantitative box-hitting and multidimensional Weyl equidistribution corollaries, and sharpness / vanishing-exponential-sum witnesses in dimensions $d = 1$ and $d \ge 0$.

**Main declarations**

- `NumberTheory.Discrepancy.linfPeriodicDiscrepancy`, `NumberTheory.Discrepancy.seqPeriodicDiscrepancy`, `NumberTheory.Discrepancy.linfExtremeDiscrepancy_le_linfPeriodicDiscrepancy`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy_le_periodic`: unnormalized and normalized periodic $L_\infty$ discrepancies and domination over extreme and star discrepancies.
- `NumberTheory.Discrepancy.erdosTuranWeight`, `NumberTheory.Discrepancy.erdosTuranFreqFinset`, `NumberTheory.Discrepancy.erdosTuranConst`: product frequency weights $R(\mathbf{h}) = \prod_{i=1}^d \max(1, |h_i|)$, truncated nonzero frequency box $\Lambda_d(N)$, and dimensional constant $C_{\mathrm{ETK}}(d) = (d + 1) 2^d$.
- `NumberTheory.Discrepancy.linfStarDiscrepancy_fract_le_erdos_turan_koksma`, `NumberTheory.Discrepancy.linfPeriodicDiscrepancy_fract_le_erdos_turan_koksma`, `NumberTheory.Discrepancy.linfExtremeDiscrepancy_fract_le_erdos_turan_koksma`, `NumberTheory.Discrepancy.seqPeriodicDiscrepancy_fract_le_erdos_turan_koksma`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy_fract_le_erdos_turan_koksma`, `NumberTheory.Discrepancy.seqStarDiscrepancy_fract_le_erdos_turan_koksma`: unnormalized and normalized multidimensional Erdős–Turán–Koksma inequalities.
- `NumberTheory.Discrepancy.exists_mem_Icc_fract_mem_axisBox_of_seqExtremeDiscrepancy_lt`, `NumberTheory.Discrepancy.exists_mem_Icc_fract_mem_axisBox_of_erdos_turan_koksma_lt`, `NumberTheory.Discrepancy.exists_mem_Icc_fract_mem_periodicBox_of_seqPeriodicDiscrepancy_lt`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_fract_of_tendsto_stdExp`: quantitative box-hitting principles and multidimensional Weyl sufficiency criterion.
- `NumberTheory.Discrepancy.seqStarDiscrepancy_const_zero_finOne`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy_const_zero_finOne`, `NumberTheory.Discrepancy.not_seqExtremeDiscrepancy_const_zero_le_const_div`, `NumberTheory.Discrepancy.seqPeriodicDiscrepancy_fract_div_natCast_le`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy_fract_div_natCast_le`, `NumberTheory.Discrepancy.seqPeriodicDiscrepancy_korobovLattice_le`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy_korobovLattice_le`: sharpness witness for the exponential-sum term and vanishing-sum rational grid / Korobov lattice benchmarks in dimension $1$ and arbitrary dimension $d$.

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Cochrane 1987](https://doi.org/10.1016/0022-314x(87)90045-x), *On a trigonometric inequality of Vinogradov*; [Vaaler 1985](https://doi.org/10.1090/s0273-0979-1985-15349-2), *Some extremal functions in Fourier analysis*; [Lev 1995](https://doi.org/10.1007/bf01874577), *On two versions of L2-discrepancy and geometrical interpretation of diaphony*


### Explicit Planar $L^1$ Half-Space Discrepancy Bound ($d = 2$)

`PaperLib.NumberTheory.Discrepancy.PlanarDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/PlanarDiscrepancy.lean) · 9 public theorems · 1 definitions · 827 lines

Flags: 1 formalization caveat

This module completes the unconditional proof under standard Lean axioms of the two-dimensional ($d = 2$) spherical $L^1$ half-space discrepancy estimate of W. W. L. Chen and G. Travaglini, "An $L^1$ estimate for half-space discrepancy", *Acta Arithmetica* 146 (2011), no. 3, 203–214 (`doi:10.4064/aa146-3-1`), for the centered regular grid `centeredGrid 2 M` of $N = (2M + 1)^2$ subcube centers inside `centeredCube 2` ($[-1, 1]^2$):

1. **Non-singular geometric-sum majorant on slopes (`planarGeomMajorant`, `integral_planarGeomMajorant_le`)**: for $L > 0$, frequency $m \in \mathbb{N}$, and slope $\alpha \in \mathbb{R}$, the continuous function $$G_L(m, \alpha) = \frac{L}{1 + L\,|m\alpha - \mathrm{round}(m\alpha)|}$$ majorizes exponential sums $\sum_{k=a}^b e^{2\pi i m (x_0 - \alpha k)}$ over intervals of length at most $L$ up to a factor of $2$, and satisfies $\int_0^1 G_L(m, \alpha)\,d\alpha = 2 \log(1 + L / 2)$ for every $m \ge 1$.
2. **Sawtooth sum bound and octant majorization**: combining the universal double-box sandwich and Fourier decay weights from `PlanarSawtooth.lean` with `planarGeomMajorant` bounds `planarAngleDiscrepancy M t φ` across $\varphi \in (0, \pi / 4)$ by an integrable series in $\alpha = \tan \varphi \in (0, 1)$.
3. **Explicit uniform $L^1(\mathbb{S}^1)$ discrepancy bounds (`integral_abs_halfSpaceDiscrepancy_two_le_mul_one_add_log_sq`, `integral_abs_halfSpaceDiscrepancy_two_le`, `exists_halfSpaceDiscrepancy_two_bound`)**: for every $M \in \mathbb{N}$ and $t \in \mathbb{R}$, $$\int_{\mathbb{S}^1} |D_{2, M}(\theta, t)|\,d\sigma_2(\theta) \le 8\,(1 + \log(2M + 1))^2,$$ and hence for every $M \ge 1$ and $t \in \mathbb{R}$, with $N = (2M + 1)^2$, $$\int_{\mathbb{S}^1} |D_{2, M}(\theta, t)|\,d\sigma_2(\theta) \le 8\,(\log N)^2.$$

**Main declarations**

- `NumberTheory.Discrepancy.planarGeomMajorant`, `NumberTheory.Discrepancy.continuous_planarGeomMajorant`, `NumberTheory.Discrepancy.integral_planarGeomMajorant_le`
- `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_two_le_mul_one_add_log_sq`
- `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_two_le`
- `NumberTheory.Discrepancy.exists_halfSpaceDiscrepancy_two_bound`
- `NumberTheory.Discrepancy.sSup_integral_abs_halfSpaceDiscrepancy_two_le`

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Chen & Travaglini 2011](https://doi.org/10.4064/aa146-3-1), *An L1 estimate for half-space discrepancy*; [Beck 1987](https://doi.org/10.1007/bf02392553), *Irregularities of distribution. I*


### Planar Half-Space Slicing, Dihedral Reduction, and Midpoint Rule

`PaperLib.NumberTheory.Discrepancy.PlanarHalfSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/PlanarHalfSpace.lean) · 11 public theorems · 8 definitions · 768 lines

This module develops the geometric and measure-theoretic reduction of two-dimensional ($d = 2$) spherical $L^1$ half-space discrepancy for the centered regular subcube grid `centeredGrid 2 M` inside the planar square `centeredCube 2` ($[-1, 1]^2$), following the planar slicing approach to the discrepancy theorem of W. W. L. Chen and G. Travaglini, "An $L^1$ estimate for half-space discrepancy", *Acta Arithmetica* 146 (2011), no. 3, 203–214 (`doi:10.4064/aa146-3-1`):

1. **Angular parameterization and 8-fold dihedral reduction (`planarAngleDiscrepancy`, `integral_abs_halfSpaceDiscrepancy_two_eq_four_div_pi_integral`)**: using invariance of `centeredCube 2` and `centeredGrid 2 M` under coordinate reflection and coordinate swap, the directional integral over $\mathbb{S}^1$ with respect to `TauCeti.Probability.uniformSphereMeasure` reduces to $(4 / \pi)$ times the angular integral over the fundamental octant $(0, \pi / 4)$.
2. **Clamped ramp and horizontal row slicing (`clampedRamp`, `card_filter_centeredGrid_two_eq_sum_clampedRamp`, `scaled_volume_halfSpaceCube_two_eq_integral_clampedRamp`)**: for directions $\theta(\varphi) = (\cos \varphi, \sin \varphi)$ with $\cos \varphi > 0$, both the grid-point count and the normalized slice area $\bigl(\frac{2M + 1}{2}\bigr)^2 \mathrm{vol}(P_{\theta, t})$ decompose across horizontal rows in terms of the $1$-Lipschitz ramp $\mathrm{clamp}_L(u) = \max(0, \min(L, u))$ with $L = 2M + 1$.
3. **Midpoint quadrature bound (`abs_sum_clampedRamp_sub_integral_le_one`)**: for slopes $\alpha \in (0, 1)$, the midpoint sum of $x \mapsto \mathrm{clamp}_L(y_0 - \alpha x)$ over $k \in \{-M, \dots, M\}$ differs from its integral over $[-L / 2, L / 2]$ by at most $1$, since linearity makes midpoint quadrature exact on all unit subintervals except at most the two cells containing the kink points of $\mathrm{clamp}_L$.

**Main declarations**

- `NumberTheory.Discrepancy.planarAngleDiscrepancy`, `NumberTheory.Discrepancy.intervalIntegrable_planarAngleDiscrepancy`, `NumberTheory.Discrepancy.integral_abs_halfSpaceDiscrepancy_two_eq_four_div_pi_integral`
- `NumberTheory.Discrepancy.clampedRamp`, `NumberTheory.Discrepancy.abs_clampedRamp_sub_clampedRamp_le`, `NumberTheory.Discrepancy.continuous_clampedRamp`
- `NumberTheory.Discrepancy.card_filter_centeredGrid_two_eq_sum_clampedRamp`, `NumberTheory.Discrepancy.scaled_volume_halfSpaceCube_two_eq_integral_clampedRamp`
- `NumberTheory.Discrepancy.abs_sum_clampedRamp_sub_integral_le_one`

**Sources**: [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Chen & Travaglini 2011](https://doi.org/10.4064/aa146-3-1), *An L1 estimate for half-space discrepancy*; [Alexander 1990](https://doi.org/10.1007/bf02123006), *Geometric methods in the study of irregularities of distribution*


### Planar Rational Lattices and Symmetrized Lattices

`PaperLib.NumberTheory.Discrepancy.PlanarLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/PlanarLattice.lean) · 20 public theorems · 7 definitions · 1,397 lines

Flags: 1 formalization caveat

Exact closed-form $L_2$ star, extreme, and periodic discrepancy formulas for the planar rational lattice $\mathcal{L}(p, q) = \{(h / q, \{h p / q\}) : 0 \le h < q\}$ and its Davenport symmetrization $\widetilde{\mathcal{L}}(p, q) = \mathcal{L}(p, q) \sqcup \mathcal{L}(-p, q)$ in $[0, 1)^2$, together with a uniform perturbation bound for squared $L_2$ star discrepancy.

**Main declarations**

- `planarRationalLattice`, `planarRationalLattice_def`, `planarRationalLattice_zero`, `planarRationalLattice_one`, `planarRationalLattice_mem_unitCube`, `injective_planarRationalLattice`, `planarRationalLattice_add_mul`, `planarRationalLattice_congr`: $\mathcal{L}(p, q) \subset [0, 1)^2$, injectivity, and congruence invariance modulo $q$.
- `symmPlanarRationalLattice`, `symmPlanarRationalLattice_def`, `symmPlanarRationalLattice_add_mul`, `symmPlanarRationalLattice_mem_unitCube`, `symmPlanarRationalLattice_congr`: the symmetrized lattice $\widetilde{\mathcal{L}}(p, q)$.
- `l2PeriodicDiscrepancySq_planarRationalLattice`, `l2ExtremeDiscrepancySq_planarRationalLattice`, `l2PeriodicDiscrepancySq_planarRationalLattice_eq_four_mul_extreme`, `l2StarDiscrepancySq_planarRationalLattice`, `l2StarDiscrepancySq_planarRationalLattice_eq_cosecant`: exact $L_2$ formulas for $\mathcal{L}(p, q)$.
- `l2PeriodicDiscrepancySq_symmPlanarRationalLattice`, `l2ExtremeDiscrepancySq_symmPlanarRationalLattice`, `l2StarDiscrepancySq_symmPlanarRationalLattice`: exact $L_2$ discrepancy formulas for $\widetilde{\mathcal{L}}(p, q)$.
- `abs_l2StarDiscrepancySq_sub_le`: explicit Lipschitz bound for `l2StarDiscrepancySq`.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*; [Davenport 1956](https://doi.org/10.1112/s0025579300001807), *Note on irregularities of distribution*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*; [Rademacher & Grosswald 1972](https://doi.org/10.5948/upo9781614440161), *Dedekind Sums*


### Sawtooth Double-Box Smoothing, Universal Sandwich, and Fourier Decay

`PaperLib.NumberTheory.Discrepancy.PlanarSawtooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/PlanarSawtooth.lean) · 20 public theorems · 5 definitions · 827 lines

Flags: 2 formalization caveats

This module develops the one-dimensional periodic sawtooth smoothing and Fourier decay estimates underlying planar half-space discrepancy bounds (cf. W. W. L. Chen and G. Travaglini, "An $L^1$ estimate for half-space discrepancy", *Acta Arithmetica* 146 (2011), no. 3, 203–214, `doi:10.4064/aa146-3-1`):

1. **Periodic sawtooth and clamped-ramp rounding (`planarSawtooth`, `clampedRamp_floor_add_half_sub_clampedRamp`)**: for $\psi(x) = \mathrm{fract}(x) - 1 / 2$ and integer $L \ge 1$, the rounding discrepancy $\mathrm{clamp}_L(\lfloor w + 1 / 2 \rfloor) - \mathrm{clamp}_L(w)$ equals $-\psi(w + 1 / 2)$ for $w \in [0, L)$ and vanishes identically outside $[0, L)$.
2. **Double-box convolution smoothing (`doubleBoxSawtooth`, `doubleBoxSawtooth_sandwich`)**: convolving $\psi$ twice with the normalized symmetric box kernel on $[-\delta, \delta]$ ($\delta > 0$) yields a continuous $1$-periodic function $\psi_2$ satisfying the universal pointwise sandwich $$\psi_2(x + 2\delta) - 2\delta \le \psi(x) \le \psi_2(x - 2\delta) + 2\delta$$ at every $x \in \mathbb{R}$ (including integer jump discontinuities of $\psi$).
3. **Fourier series on `UnitAddCircle` and decay weights (`doubleBoxCircle`, `norm_fourierCoeff_doubleBoxCircle_le`, `summable_fourierCoeff_doubleBoxCircle`, `fourierDecayWeight`, `tsum_fourierDecayWeight_le`)**: lifting $\psi_2$ to $C(\mathbb{R} / \mathbb{Z}, \mathbb{C})$ gives vanishing zero mode, exact nonzero Fourier coefficients $-\frac{1}{2\pi i m} \bigl(\frac{\sin(2\pi m \delta)}{2\pi m \delta}\bigr)^2$, cubic $O(|m|^{-3})$ summability, and an explicit $O(\log L)$ bound for the associated decay weights at $\delta = 1 / (2L)$.

**Main declarations**

- `NumberTheory.Discrepancy.planarSawtooth`, `NumberTheory.Discrepancy.clampedRamp_floor_add_half_sub_clampedRamp`
- `NumberTheory.Discrepancy.doubleBoxSawtooth`, `NumberTheory.Discrepancy.continuous_doubleBoxSawtooth`, `NumberTheory.Discrepancy.doubleBoxSawtooth_periodic`, `NumberTheory.Discrepancy.doubleBoxSawtooth_sandwich`
- `NumberTheory.Discrepancy.doubleBoxCircle`, `NumberTheory.Discrepancy.fourierCoeff_doubleBoxCircle_zero`, `NumberTheory.Discrepancy.fourierCoeff_doubleBoxCircle_ne_zero`, `NumberTheory.Discrepancy.norm_fourierCoeff_doubleBoxCircle_le`, `NumberTheory.Discrepancy.summable_fourierCoeff_doubleBoxCircle`
- `NumberTheory.Discrepancy.fourierDecayWeight`, `NumberTheory.Discrepancy.summable_fourierDecayWeight`, `NumberTheory.Discrepancy.tsum_fourierDecayWeight_le`

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Chen & Travaglini 2011](https://doi.org/10.4064/aa146-3-1), *An L1 estimate for half-space discrepancy*; [Vaaler 1985](https://doi.org/10.1090/s0273-0979-1985-15349-2), *Some extremal functions in Fourier analysis*


### Discrepancy and Uniform Distribution of Irrational Circle Rotations

`PaperLib.NumberTheory.Discrepancy.Rotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/Rotation.lean) · 12 public theorems · 1 definitions · 441 lines

Quantitative continued-fraction convergent discrepancy upper bounds and uniform-distribution characterization for one-dimensional circle-rotation sequences $j \mapsto (\{j \alpha\})$ in $[0, 1]^1$.

**Main declarations**

- `NumberTheory.Discrepancy.seqStarDiscrepancy_fract_mul_convDen_le`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy_fract_mul_convDen_le`: convergent-denominator discrepancy bounds $D_{q_k(\alpha)}^*(\{j\alpha\}) \le 2 / q_k(\alpha)$ and $D_{q_k(\alpha)}(\{j\alpha\}) \le 4 / q_k(\alpha)$ for every irrational $\alpha$ and $k \in \mathbb{N}$.
- `NumberTheory.Discrepancy.exists_frequently_seqStarDiscrepancy_fract_mul_le`, `NumberTheory.Discrepancy.exists_frequently_seqExtremeDiscrepancy_fract_mul_le`: infinitely many $N \ge 1$ achieving $D_N^*(\{j\alpha\}) \le C / N$ and $D_N(\{j\alpha\}) \le C / N$ for irrational $\alpha$.
- `NumberTheory.Discrepancy.isUniformlyDistributedCube_finOne_fract_mul_iff`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_finOne_fract_mul_of_irrational`: uniform distribution of $j \mapsto (\{j\alpha\})$ in $[0, 1]^1$ if and only if $\alpha$ is irrational.
- `NumberTheory.Discrepancy.isUniformlyDistributedCube_finOne_fract_mul_sqrt_two`, `NumberTheory.Discrepancy.exists_frequently_seqExtremeDiscrepancy_fract_mul_sqrt_two`, `NumberTheory.Discrepancy.not_isUniformlyDistributedCube_finOne_fract_mul_zero`, `NumberTheory.Discrepancy.not_isUniformlyDistributedCube_finOne_fract_mul_half`, `NumberTheory.Discrepancy.not_exists_frequently_seqExtremeDiscrepancy_fract_mul_zero`, `NumberTheory.Discrepancy.not_exists_frequently_seqExtremeDiscrepancy_fract_mul_half`: concrete irrational ($\alpha = \sqrt{2}$) and rational ($\alpha = 0$, $\alpha = 1 / 2$) examples.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Khinchin 1963](https://doi.org/10.5948/upo9780883859261), *Continued Fractions*; [Ostrowski 1922](https://doi.org/10.1007/bf02940581), *Bemerkungen zur Theorie der Diophantischen Approximationen*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*


### Roth's Haar-Wavelet Lower Bounds for $L_2$ Discrepancies

`PaperLib.NumberTheory.Discrepancy.RothLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/RothLowerBound.lean) · 10 public theorems · 5 definitions · 978 lines

Haar-wavelet proof of Roth's lower bounds for extreme, periodic, and standard (star) unnormalized $L_2$ geometric discrepancy in every dimension $d \ge 1$, together with Bessel's inequality for orthogonal multidimensional dyadic Haar wavelets and the explicit 2D extreme $L_2$ bound $(L_{2, N}^{\mathrm{extr}}(\mathcal{P}))^2 \ge 2^{-21} (2 + \log_2 N)$.

**Main declarations**

- `NumberTheory.Discrepancy.haar_bessel_inequality`, `NumberTheory.Discrepancy.haar_bessel_inequality_of_suppSet_subset`: Bessel's inequality for finite orthogonal families of valid $d$-dimensional dyadic Haar wavelets on $[0, 1)^d$ and on measurable subsets $S \subseteq [0, 1)^d$ containing their supports.
- `NumberTheory.Discrepancy.haarInner_localDiscrepancy_axisBox_eq`, `NumberTheory.Discrepancy.haarInner_localDiscrepancy_axisBox_sq_div_haarNormSq`: exact Haar coefficient and normalized squared energy of $y \mapsto \Delta(\mathcal{P}, [x, y))$ on a dyadic box avoiding every point of $\mathcal{P}$.
- `NumberTheory.Discrepancy.roth_lower_bound_l2ExtremeDiscrepancySq_two`: explicit two-dimensional lower bound $(L_{2, N}^{\mathrm{extr}}(\mathcal{P}))^2 \ge 2^{-21} (2 + \log_2 N)$ for all $N \ge 1$.
- `NumberTheory.Discrepancy.roth_lower_bound_l2ExtremeDiscrepancySq`, `NumberTheory.Discrepancy.roth_lower_bound_l2StarDiscrepancySq`: explicit $d$-dimensional squared lower bounds of order $(1 + \log N)^{d - 1}$ for all $d \ge 1$ and $N \ge 1$.
- `NumberTheory.Discrepancy.roth_lower_bound_l2ExtremeDiscrepancy`, `NumberTheory.Discrepancy.roth_lower_bound_l2PeriodicDiscrepancy`, `NumberTheory.Discrepancy.roth_lower_bound_l2StarDiscrepancy`: Roth's lower bounds $L_{2, N}^{\bullet}(\mathcal{P}) \ge c_d (1 + \log N)^{(d - 1) / 2}$ for extreme, periodic, and standard $L_2$ discrepancy in every dimension $d \ge 1$.

**Sources**: [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Roth 1954](https://doi.org/10.1112/s0025579300000541), *On irregularities of distribution*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*


### Schmidt's Two-Dimensional $L_\infty$ Discrepancy Lower Bound

`PaperLib.NumberTheory.Discrepancy.SchmidtLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/SchmidtLowerBound.lean) · 9 public theorems · 5 definitions · 1,180 lines

Unconditional two-dimensional $L_\infty$ discrepancy lower bounds proved in Lean with standard axioms via Halász's Riesz-product method over empty dyadic boxes:

- $D_N^*(\mathcal{P}) \ge \frac{1}{8192} \log N$ for every $N \ge 1$ and every $N$-point configuration $\mathcal{P}$ in $\mathbb{R}^2$;
- analogous lower bounds for extreme discrepancy, normalized sequence discrepancies, closed anchored boxes $[0, t_1] \times [0, t_2] \subseteq [0, 1]^2$, and closed-box measure star and rectangular discrepancies `measureStarDiscrepancy` and `measureRectDiscrepancy`.

**Main declarations**

- `NumberTheory.Discrepancy.schmidt_lower_bound_linfStarDiscrepancy_two_explicit`, `NumberTheory.Discrepancy.schmidt_lower_bound_linfStarDiscrepancy_two`, `NumberTheory.Discrepancy.schmidt_lower_bound_linfExtremeDiscrepancy_two`, `NumberTheory.Discrepancy.schmidt_lower_bound_seqStarDiscrepancy_two`, `NumberTheory.Discrepancy.schmidt_lower_bound_seqExtremeDiscrepancy_two`: Schmidt's two-dimensional $L_\infty$ discrepancy lower bounds of order $\log N$ (unnormalized) and $(\log N) / N$ (normalized).
- `NumberTheory.Discrepancy.schmidt_lower_bound_closedBox_two`, `NumberTheory.Discrepancy.schmidt_lower_bound_measureStarDiscrepancy_two`, `NumberTheory.Discrepancy.schmidt_lower_bound_measureRectDiscrepancy_two`: closed-box and measure-discrepancy versions of Schmidt's lower bound valid for all point configurations in $\mathbb{R}^2$.

**Sources**: [Beck & Chen 1987](https://doi.org/10.1017/cbo9780511565984), *Irregularities of Distribution*; [Matoušek 1999](https://doi.org/10.1007/978-3-642-03942-3), *Geometric Discrepancy*; [Schmidt 1972](https://doi.org/10.4064/aa-21-1-45-50), *Irregularities of distribution, VII*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*


### Sequence Discrepancy, Uniform Distribution, van Aardenne-Ehrenfest, and Halton Sequences

`PaperLib.NumberTheory.Discrepancy.Sequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/Sequence.lean) · 51 public theorems · 7 definitions · 1,442 lines

Flags: 3 formalization caveats

Discrepancy theory for infinite sequences $\omega : \mathbb{N} \to \mathbb{R}^d$ ($1$-indexed via `seqPrefix`), normalized $L_\infty$ star and extreme sequence discrepancies, uniform distribution in $[0, 1]^d$, $L_2 \le L_\infty$ domination and Roth's normalized $L_\infty$ lower bounds, van Aardenne-Ehrenfest's theorem, and Halton low-discrepancy sequences in all dimensions $d$.

**Main declarations**

- `NumberTheory.Discrepancy.seqPrefix`, `NumberTheory.Discrepancy.pointCount_seqPrefix_eq_card_Icc`, `NumberTheory.Discrepancy.seqStarDiscrepancy`, `NumberTheory.Discrepancy.seqExtremeDiscrepancy`.
- `NumberTheory.Discrepancy.IsUniformlyDistributedCube`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_tfae`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_iff_openBox`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_finOne_fract_iff`.
- `NumberTheory.Discrepancy.l2StarDiscrepancy_le_linfStarDiscrepancy`, `NumberTheory.Discrepancy.l2ExtremeDiscrepancy_le_linfExtremeDiscrepancy`, `NumberTheory.Discrepancy.roth_lower_bound_seqStarDiscrepancy`, `NumberTheory.Discrepancy.roth_lower_bound_seqExtremeDiscrepancy`, `NumberTheory.Discrepancy.van_aardenne_ehrenfest_seqStarDiscrepancy`, `NumberTheory.Discrepancy.van_aardenne_ehrenfest_seqExtremeDiscrepancy`, `NumberTheory.Discrepancy.not_bddAbove_mul_seqStarDiscrepancy`, `NumberTheory.Discrepancy.not_bddAbove_mul_seqExtremeDiscrepancy`.
- `NumberTheory.Discrepancy.radicalInverse`, `NumberTheory.Discrepancy.haltonSeq`, `NumberTheory.Discrepancy.abs_localDiscrepancy_haltonSeq_elementary_le_one`, `NumberTheory.Discrepancy.exists_seqExtremeDiscrepancy_haltonSeq_le`, `NumberTheory.Discrepancy.exists_seqStarDiscrepancy_haltonSeq_le`, `NumberTheory.Discrepancy.isUniformlyDistributedCube_haltonSeq`.

**Sources**: [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Halton 1960](https://doi.org/10.1007/bf01386213), *On the efficiency of certain quasi-random sequences of points in evaluating multi-dimensional integrals*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Roth 1954](https://doi.org/10.1112/s0025579300000541), *On irregularities of distribution*


### Discrepancy of Affine Kronecker Rotations for Irrationals of Finite Type

`PaperLib.NumberTheory.Discrepancy.TypeRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/TypeRotation.lean) · 5 public theorems · 0 definitions · 644 lines

This module establishes the Kuipers–Niederreiter discrepancy theorem for one-dimensional affine Kronecker sequences $m \mapsto (\{m \alpha + \beta\})$ when $\alpha \in \mathbb{R}$ is an irrational of finite type $t \ge 1$, uniformly in the shift $\beta \in \mathbb{R}$:

- a pigeonhole reciprocal-distance bound $\sum_{k=1}^{n} \|k\alpha\|_{\mathbb{Z}}^{-1} \le 2 (1 + \log \max(n, 1)) / \eta$ under a uniform spacing lower bound $\eta > 0$;
- an Abel-summation weighted bound $\sum_{k=1}^{K} (k \|k\alpha\|_{\mathbb{Z}})^{-1} \le C K^{t - 1 + \delta} (1 + \log K)^2$ for every $\delta > 0$;
- the uniform extreme-discrepancy estimates $D_M(\{j\alpha + \beta\}) \le C M^{-1/t + \varepsilon}$ for all $M \ge 1$ and $D_M(\{j\alpha + \beta\}) \le M^{-1/t + \varepsilon}$ for all $M \ge M_0$ (uniformly in $\beta \in \mathbb{R}$), via the one-dimensional Erdős–Turán inequality;
- the concrete example $\alpha = \sqrt{2}$.

**Main declarations**

- `NumberTheory.Discrepancy.sum_fin_inv_distInt_le_of_sep`: pigeonhole reciprocal nearest-integer distance sum bound for an arbitrary finite family of real numbers under spacing $\eta > 0$.
- `NumberTheory.Discrepancy.sum_Icc_inv_distInt_mul_le_of_sep`: pigeonhole reciprocal nearest-integer distance sum bound under spacing $\eta > 0$.
- `NumberTheory.Discrepancy.sum_Icc_inv_distInt_mul_le`: pigeonhole reciprocal nearest-integer distance sum bound for multiples $k\alpha$ ($1 \le k \le n$) under spacing $\eta > 0$.
- `NumberTheory.Discrepancy.sum_Icc_inv_mul_inv_distInt_le_of_isIrrationalOfType`: weighted reciprocal nearest-integer distance sum bound for irrationals of finite type $t \ge 1$.
- `NumberTheory.Discrepancy.exists_seqExtremeDiscrepancy_affine_le_of_isIrrationalOfType`: uniform $O_{\alpha, t, \varepsilon}(M^{-1/t + \varepsilon})$ extreme discrepancy bound for affine Kronecker rotations $j \mapsto (\{j\alpha + \beta\})$.
- `NumberTheory.Discrepancy.exists_seqExtremeDiscrepancy_affine_le_rpow_of_isIrrationalOfType`: eventually unit-constant $M^{-1/t + \varepsilon}$ extreme discrepancy bound uniformly in $\beta$.
- `NumberTheory.Discrepancy.exists_seqExtremeDiscrepancy_affine_sqrt_two`: uniform extreme discrepancy bound at $\alpha = \sqrt{2}$.

**Sources**: [Drmota & Tichy 1997](https://doi.org/10.1007/bfb0093404), *Sequences, Discrepancies and Applications*; [Niederreiter 1992](https://doi.org/10.1137/1.9781611970081), *Random Number Generation and Quasi-Monte Carlo Methods*; [Ostrowski 1922](https://doi.org/10.1007/bf02940581), *Bemerkungen zur Theorie der Diophantischen Approximationen*; [Cochrane 1987](https://doi.org/10.1016/0022-314x(87)90045-x), *On a trigonometric inequality of Vinogradov*; [Beck 2014](https://doi.org/10.1007/978-3-319-10741-7), *Probabilistic Diophantine Approximation*


### Weighted Lev $L_p$-Shift Identity and Periodic--Extreme Domination

`PaperLib.NumberTheory.Discrepancy.WeightedLevShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/WeightedLevShift.lean) · 3 public theorems · 1 definitions · 764 lines

Measurability, integrability, extreme-versus-periodic domination $L_{p, N}^{\mathrm{ex}}(\mathcal{P}, \mathcal{A}) \le L_{p, N}^{\mathrm{per}}(\mathcal{P}, \mathcal{A})$, and the weighted $L_p$ version of Lev's geometric-shift identity for $p \in [1, \infty)$ together with the shift-selection domination theorem for all $p \in [1, \infty]$.

**Main declarations**

- `NumberTheory.Discrepancy.weightedLpExtremeDiscrepancy_le_periodic`: $L_{p, N}^{\mathrm{ex}}(\mathcal{P}, \mathcal{A}) \le L_{p, N}^{\mathrm{per}}(\mathcal{P}, \mathcal{A})$ for all $p \in [1, \infty]$ (including $p = 0, \infty$).
- `NumberTheory.Discrepancy.weightedLpPeriodicDiscrepancy_rpow_eq_integral_geomShift`: weighted Lev $L_p$-shift identity $(L_{p, N}^{\mathrm{per}}(\mathcal{P}, \mathcal{A}))^p = \int_{[0, 1)^d} (L_{p, N}^*(\mathcal{P} + \boldsymbol{\delta} \bmod 1, \mathcal{A}))^p\, d\boldsymbol{\delta}$ for $p \in [1, \infty)$.
- `NumberTheory.Discrepancy.exists_geomShift_weightedLpStarDiscrepancy_le_periodic`: existence of a torus shift $\boldsymbol{\delta} \in [0, 1)^d$ satisfying $L_{p, N}^*(\mathcal{P} + \boldsymbol{\delta} \bmod 1, \mathcal{A}) \le L_{p, N}^{\mathrm{per}}(\mathcal{P}, \mathcal{A})$ for every $p \in [1, \infty]$.

**Sources**: [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Novak & Woźniakowski 2008](https://openalex.org/W3119524009), *Tractability of Multivariate Problems: Volume I: Linear Information*; [Lev 1995](https://doi.org/10.1007/bf01874577), *On two versions of L2-discrepancy and geometrical interpretation of diaphony*; [Novak & Pillichshammer 2023](https://doi.org/10.1016/j.jco.2023.101769), *The curse of dimensionality for the L-discrepancy with finite p*


### Weighted $L_p$ Geometric Discrepancies and Complexity Predicates

`PaperLib.NumberTheory.Discrepancy.WeightedLp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Discrepancy/WeightedLp.lean) · 60 public theorems · 16 definitions · 666 lines

Flags: 2 formalization caveats

Foundational theory of weighted local discrepancy and general parametric $L_p$ geometric discrepancy for $p \in [1, \infty]$, minimal and inverse discrepancies across unconstrained, non-negative, and QMC weight classes, curse of dimensionality and polynomial tractability predicates, and star, extreme, and periodic weighted $L_p$-discrepancies.

**Main declarations**

- `NumberTheory.Discrepancy.WeightConstraint`, `NumberTheory.Discrepancy.AdmissibleWeights`, `NumberTheory.Discrepancy.qmcWeights`: weight constraints (`unconstrained`, `nonneg`, `qmc`).
- `NumberTheory.Discrepancy.weightedLocalDiscrepancy`: weighted local discrepancy $\Delta_{\mathcal{P}, \mathcal{A}}(B) = \sum_{k} a_k \mathbf{1}_B(P_k) - \lambda(B)$.
- `NumberTheory.Discrepancy.weightedLpDiscrepancy`: general parametric $L_p$ discrepancy on a measurable parameter space $(\Omega, \mu)$ for $p \in [1, \infty]$.
- `NumberTheory.Discrepancy.minWeightedDiscrepancy`, `NumberTheory.Discrepancy.initWeightedDiscrepancy`, `NumberTheory.Discrepancy.invWeightedDiscrepancy`, `NumberTheory.Discrepancy.SuffersCurseOfDimensionality`, `NumberTheory.Discrepancy.IsDiscrepancyPolynomiallyTractable`: minimal, initial, inverse discrepancy, and information-based tractability / curse predicates.
- `NumberTheory.Discrepancy.orderedBoxDomain`, `NumberTheory.Discrepancy.weightedPeriodicIco`, `NumberTheory.Discrepancy.weightedPeriodicBox`, `NumberTheory.Discrepancy.weightedLpStarDiscrepancy`, `NumberTheory.Discrepancy.weightedLpExtremeDiscrepancy`, `NumberTheory.Discrepancy.weightedLpPeriodicDiscrepancy`: test-domain geometries and star, extreme, and periodic weighted $L_p$-discrepancies.

**Sources**: [Novak & Woźniakowski 2008](https://openalex.org/W3119524009), *Tractability of Multivariate Problems: Volume I: Linear Information*; [Dick & Pillichshammer 2010](https://doi.org/10.1017/cbo9780511761188), *Digital Nets and Sequences*; [Novak & Woźniakowski 2010](https://doi.org/10.4171/084), *Standard Information for Functionals*; [Novak & Pillichshammer 2023](https://doi.org/10.1016/j.jco.2023.101769), *The curse of dimensionality for the L-discrepancy with finite p*; [Hickernell 1998](https://doi.org/10.1090/s0025-5718-98-00894-1), *A generalized discrepancy and quadrature error bound*


