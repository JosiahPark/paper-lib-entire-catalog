# Conformal IFS

Area `PaperLib.Dynamics.ConformalIFS` of DeepMind's PaperLib: 16 modules, 391 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 62 | Conformal Iterated Function Systems |
| `CylinderPoint` | 25 | Conformal IFS Cylinder Point Sets and Same-Level Stability |
| `GibbsMultifractal` | 3 | Full Lower Pointwise-Dimension Multifractal Formalism for Gibbs Measures on 1D CIFSs |
| `GibbsMultifractalEndpoints` | 1 | Endpoint Multifractal Lower Bounds for Gibbs Pushforwards on 1D Conformal IFSs |
| `GibbsMultifractalInterior` | 4 | Jaerisch–Sumi Multifractal Formalism: Interior and Degenerate Lower Bounds |
| `GibbsMultifractalUpper` | 4 | Jaerisch–Sumi Multifractal Formalism: Ratio Positivity and Upper Bound |
| `GibbsPushforward` | 14 | Gibbs Measure Pushforwards, Coding CDF Intervals, and Pointwise Dimension Bounds |
| `HausdorffDim` | 7 | Hausdorff Dimension Formula for Conformal IFS |
| `IntervalDichotomy` | 16 | Interval-Attractor Dichotomy and Concrete 1D $C^{1+\alpha}$ CIFS Witnesses |
| `NonAutonomous/Basic` | 121 | Non-Autonomous Conformal Iterated Function Systems |
| `NonAutonomous/Bowen` | 12 | Bowen's Formula for Non-Autonomous Conformal Iterated Function Systems |
| `NonAutonomous/Pressure` | 39 | Lower Topological Pressure and Bowen Dimension for Non-Autonomous Conformal IFS |
| `OneDimCIFS` | 27 | One-Dimensional $C^{1+\alpha}$ Conformal Iterated Function Systems |
| `Pressure` | 26 | Topological Pressure and Similarity Specialization for Conformal IFS |
| `Refinement` | 23 | Finite CIFS Refinement (`cifsRefinementCutset`) |
| `UpperBoxDim` | 7 | Upper Box Dimension of Conformal IFS Limit Sets |

### Conformal Iterated Function Systems

`PaperLib.Dynamics.ConformalIFS.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/Basic.lean) · 62 public theorems · 4 definitions · 1,463 lines

Foundational theory of countable conformal iterated function systems (CIFSs) on finite-dimensional real inner product spaces, following Mauldin–Urbański: conformal derivative norm multiplicativity, finite word maps and the Open Set Condition, uniform bi-Lipschitz distortion bounds on compact subsets of the ambient neighborhood, the symbolic coding map and limit set, cylinder diameter bounds, non-degeneracy for nontrivial index sets, finiteness of words with large derivative, bounded overlap of incomparable cylinders, and uniform covering number scaling bounds.

**Main declarations**

- `IsConformalMap.norm_apply_eq`, `IsConformalMap.norm_comp_eq`: conformal norm scaling and operator-norm multiplicativity.
- `Dynamics.derivSupNorm`, `Dynamics.IsConformalIFS`: derivative supremum norm and CIFS axioms.
- `Dynamics.IsConformalIFS.exists_dist_bounds_on_compact`, `IsConformalIFS.exists_dist_bounds`: uniform bi-Lipschitz distortion bounds on compact subsets of `V`.
- `Dynamics.IsConformalIFS.codingMap`, `Dynamics.IsConformalIFS.limitSet`: symbolic coding map, semiconjugacy, continuity, and self-conformal limit set.
- `Dynamics.IsConformalIFS.exists_diam_image_X_bounds`, `exists_diam_image_limitSet_bounds`, `diam_limitSet_pos_of_nontrivial`: cylinder diameter bounds and non-degeneracy of the limit set.
- `Dynamics.IsConformalIFS.finite_derivSupNorm_ge`, `IsConformalIFS.exists_bounded_overlap`: large-derivative finiteness and bounded overlap of incomparable cylinders.
- `Dynamics.IsConformalIFS.exists_coveringNumber_wordMap_bounds`, `exists_coveringNumber_wordMap_diam_X_bounds`, `exists_coveringNumber_wordMap_diam_limitSet_bounds`: uniform covering number scaling bounds.
- `Dynamics.isConformalIFS_cantor`, `Dynamics.not_isConformalIFS_id`: non-vacuity witnesses on `ℝ`.

**Sources**: [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Mauldin & Urbański 1999](https://doi.org/10.1090/s0002-9947-99-02268-0), *Conformal iterated function systems with applications to the geometry of continued fractions*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### Conformal IFS Cylinder Point Sets and Same-Level Stability

`PaperLib.Dynamics.ConformalIFS.CylinderPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/CylinderPoint.lean) · 25 public theorems · 2 definitions · 917 lines

Same-level cylinder point set theory and dimension stability for countable conformal iterated function systems (CIFSs) on finite-dimensional real inner product spaces:

1. **Cylinder and branch point sets (`Dynamics.IsCylinderPointSet`, `Dynamics.IsBranchPointSet`)**: sets selecting a unique point from each level-`n` (respectively level-`1`) cylinder `wordMap S w '' X`, with `@[simp]`/`_def`/`_iff` characterizations and interior-point selectors (`closure (interior X) = X`).
2. **Global and localized covering comparisons**: uniform multiplicative comparison of global external and internal covering numbers, and shifted-radius localized covering comparisons on open and closed balls (`R + max R r` with additive constant `C`).
3. **Same-level dimension and spectrum stability**: invariance of `upperBoxDim`, `lowerBoxDim`, `assouadDim`, `upperAssouadSpectrum`, `assouadSpectrum`, `quasiAssouadDim`, `assouadPhaseTransition`, and `HasThreeParameterAssouadSpectrum` across any two same-level cylinder point sets.
4. **Non-vacuity witnesses**: positive and negative branch-point-set witnesses on the middle-thirds Cantor CIFS.

**Main declarations**

- `Dynamics.IsCylinderPointSet`, `Dynamics.IsBranchPointSet`: same-level cylinder point sets and branch point sets.
- `Dynamics.IsConformalIFS.closure_interior_X`, `Dynamics.IsConformalIFS.wordMap_image_interior_disjoint_image_X`, `Dynamics.IsConformalIFS.isCylinderPointSet_range_of_mem_interior`, `Dynamics.IsConformalIFS.isBranchPointSet_range_of_mem_interior`: interior-point selectors.
- `Dynamics.IsConformalIFS.exists_externalCoveringNumber_le_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.exists_coveringNumber_le_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.exists_externalCoveringNumber_inter_closedBall_le_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.exists_externalCoveringNumber_inter_ball_le_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.exists_coveringNumber_inter_closedBall_le_of_isCylinderPointSet`: global and localized covering comparisons.
- `Dynamics.IsConformalIFS.upperBoxDim_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.lowerBoxDim_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.assouadDim_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.upperAssouadSpectrum_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.assouadSpectrum_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.quasiAssouadDim_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.assouadPhaseTransition_eq_of_isCylinderPointSet`, `Dynamics.IsConformalIFS.hasThreeParameterAssouadSpectrum_iff_of_isCylinderPointSet`: dimension and Assouad spectrum stability across same-level cylinder point sets.
- `Dynamics.isBranchPointSet_cantor`, `Dynamics.not_isBranchPointSet_empty_cantor`, `Dynamics.not_isBranchPointSet_two_in_branch_cantor`: non-vacuity witnesses on the Cantor CIFS.

**Sources**: [Fraser 2020](https://doi.org/10.1017/9781108778459), *Assouad Dimension and Fractal Geometry*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Full Lower Pointwise-Dimension Multifractal Formalism for Gibbs Measures on 1D CIFSs

`PaperLib.Dynamics.ConformalIFS.GibbsMultifractal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/GibbsMultifractal.lean) · 3 public theorems · 0 definitions · 359 lines

This module completes the Jaerisch–Sumi (2017, *Adv. Math.*) multifractal formalism for the lower pointwise dimension level sets `lowerPointwiseDimLevelSet ν α` of pushforward measures `ν = μ.map (fun ω ↦ h.codingMap ω.1)` from zero-pressure Hölder Gibbs probability measures `μ` on full shifts over finite alphabets (`Nontrivial ι`) to 1D conformal IFS limit sets satisfying the open set condition on `Icc a b`.

**Main results**

- **Complete Jaerisch–Sumi equality (`Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_eq`, `Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_eq_of_mem_Icc`)**: combining the sharp upper bound, interior lower bound, degenerate-spectrum equality, non-degenerate endpoint lower bounds, and empty-spectrum outside `[α₋, α₊]`, for every `α : ℝ`, `dimH (lowerPointwiseDimLevelSet ν α) = if α ∈ Icc α₋ α₊ then ENNReal.ofReal (β*(α)) else 0`.
- **Non-vacuity benchmark (`Dynamics.exists_nondegenerate_gibbs_cifs_multifractal_witness`)**: instantiates all hypotheses simultaneously on the middle-third Cantor IFS `isConformalIFS_cantor` with an asymmetric `(1/3, 2/3)` Bernoulli zero-pressure Hölder Gibbs measure (`birkhoffRatioLower < birkhoffRatioUpper`).

**Main declarations**

- `Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_eq_of_mem_Icc`
- `Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_eq`
- `Dynamics.exists_nondegenerate_gibbs_cifs_multifractal_witness`

**Sources**: [Jaerisch & Sumi 2017](https://doi.org/10.1016/j.aim.2017.04.021), *Pointwise Hölder exponents of the complex analogues of the Takagi function in random complex dynamics*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### Endpoint Multifractal Lower Bounds for Gibbs Pushforwards on 1D Conformal IFSs

`PaperLib.Dynamics.ConformalIFS.GibbsMultifractalEndpoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/GibbsMultifractalEndpoints.lean) · 1 public theorems · 7 definitions · 1,390 lines

This module establishes the non-degenerate endpoint lower bounds (`α = birkhoffRatioLower φ ψ` or `α = birkhoffRatioUpper φ ψ` when `α₋ < α₊`) for the Jaerisch–Sumi multifractal formalism on 1D conformal IFSs.

**Main ideas**

- Given an endpoint `α ∈ {α₋, α₊}` with `α₋ < α₊`:
- Select interior target slopes `α_k ∈ (α₋, α₊)` converging to `α`, together with equilibrium measures `μ_{q_k}` (`-β'(q_k) = α_k`, `(∫ η_k dμ_{q_k}) / (∫ φ dμ_{q_k}) = β*(α_k)`).
- Fix an interior-mapped length-2 word `w₀` and extract, for each stage `k`, a large block length `L_k` and finite nonempty family `G_k ⊆ (Fin L_k → ι)` of blocks prefixed by `w₀` on which Birkhoff sums of `φ`, `ψ`, and log-normalized `μ_{q_k}`-probabilities stay uniformly `ε_k`-close to their ergodic expectations (`GoodStageData`).
- Concatenate blocks according to a rapidly growing repetition schedule `R_k` and form the non-stationary product probability measure `P_prod = Measure.infinitePi P_blk` on `∀ m, Fin (L m) → ι` and its pushforward `ν_star` onto `ℝ`. By equal-length cylinder disjointness (`wordMap_image_Ioo_disjoint_image_Icc`), `le_lowerPointwiseDim_of_ball_hitSeq`, and `lowerPointwiseDim_map_codingMap_eq_of_hitSeq`, `ν_star`-almost every point lies in `lowerPointwiseDimLevelSet ν α` with `lowerPointwiseDim ν_star x ≥ ENNReal.ofReal (β*(α))`.

**Main declarations**

- `Dynamics.le_dimH_lowerPointwiseDimLevelSet_map_codingMap_endpoints`

**Sources**: [Jaerisch & Sumi 2017](https://doi.org/10.1016/j.aim.2017.04.021), *Pointwise Hölder exponents of the complex analogues of the Takagi function in random complex dynamics*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Jaerisch–Sumi Multifractal Formalism: Interior and Degenerate Lower Bounds

`PaperLib.Dynamics.ConformalIFS.GibbsMultifractalInterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/GibbsMultifractalInterior.lean) · 4 public theorems · 0 definitions · 992 lines

Develops the hitting-time pointwise dimension evaluator and the Hausdorff dimension lower bounds in the interior `α ∈ (α₋, α₊)` and degenerate `α₋ = α₊` regimes of the Jaerisch–Sumi multifractal formalism for pushforward Gibbs measures `ν := μ.map (fun ω ↦ h.codingMap ω.1)`:

1. **Hitting-time pointwise dimension evaluator (`Dynamics.lowerPointwiseDim_map_codingMap_eq_of_hitSeq`)**: for any zero-pressure Hölder Gibbs measure `μ_any` and any sequence `m : ℕ → ℕ` of interior-word `w₀` visits satisfying `m(t + 1) / m(t) → 1` and `S_{m t} ψ_any / S_{m t} φ → γ ≥ 0`, both the logarithmic ball ratio converges to `γ` and `lowerPointwiseDim ν_any (h.codingMap ω.1) = ENNReal.ofReal γ`.
2. **Interior lower bound (`Dynamics.le_dimH_lowerPointwiseDimLevelSet_map_codingMap_of_mem_Ioo`)**: when `α ∈ (α₋, α₊)`, applying `exists_gibbsMeasure_slopeBeta` at the dual parameter `q` with `-β'(q) = α`, Birkhoff's ergodic theorem, and `lowerPointwiseDim_map_codingMap_eq_of_hitSeq` yields `ENNReal.ofReal (sftBetaStar (FullRel ι) φ ψ α) ≤ dimH (lowerPointwiseDimLevelSet ν α)`.
3. **Degenerate-spectrum equality (`Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_of_birkhoffRatioLower_eq`)**: when `α₋ = α₊`, full-shift Livšic cohomology collapse `ψ ~ α • φ` identifies `β*(α) = α = dim_H Λ` and forces `dimH (lowerPointwiseDimLevelSet ν α) = ENNReal.ofReal (sftBetaStar (FullRel ι) φ ψ α)`.

**Main declarations**

- `Dynamics.lowerPointwiseDim_map_codingMap_eq_of_hitSeq`
- `Dynamics.le_lowerPointwiseDim_of_ball_hitSeq`
- `Dynamics.le_dimH_lowerPointwiseDimLevelSet_map_codingMap_of_mem_Ioo`
- `Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_of_birkhoffRatioLower_eq`

**Sources**: [Jaerisch & Sumi 2017](https://doi.org/10.1016/j.aim.2017.04.021), *Pointwise Hölder exponents of the complex analogues of the Takagi function in random complex dynamics*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Jaerisch–Sumi Multifractal Formalism: Ratio Positivity and Upper Bound

`PaperLib.Dynamics.ConformalIFS.GibbsMultifractalUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/GibbsMultifractalUpper.lean) · 4 public theorems · 0 definitions · 863 lines

Establishes the foundational positivity, Gibbs-slope bridge, and Hausdorff dimension upper bound for the Jaerisch–Sumi multifractal formalism of pushforward Gibbs measures `ν := μ.map (fun ω ↦ h.codingMap ω.1)` under finite-alphabet one-dimensional conformal iterated function systems:

1. **Ratio positivity & Gibbs–slope bridge**: strict positivity `Dynamics.birkhoffRatioLower_pos_of_gibbs`, nonnegativity of `sftBetaStar` on `[α₋, α₊]`, existence of ergodic Ruelle–Gibbs equilibrium measures `μ_q` at `sftSlopeBeta (FullRel ι) φ ψ q` (`Dynamics.exists_gibbsMeasure_slopeBeta`), and uniform lower comparability of `μ_q([u])` against `diam(φ_u([a, b])) ^ β * μ([u]) ^ q`.
2. **Upper bound (`Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_le`)**: `dimH (lowerPointwiseDimLevelSet ν α) ≤ ENNReal.ofReal (sftBetaStar (FullRel ι) φ ψ α)` for all `α ∈ [α₋, α₊]`, via minimal stopping-cylinder covers (`0 ≤ q`) and prefix cylinder balls (`q < 0`).

**Main declarations**

- `Dynamics.birkhoffRatioLower_pos_of_gibbs`
- `Dynamics.sftBetaStar_nonneg_of_mem_Icc`
- `Dynamics.exists_gibbsMeasure_slopeBeta`
- `Dynamics.dimH_lowerPointwiseDimLevelSet_map_codingMap_le`

**Sources**: [Jaerisch & Sumi 2017](https://doi.org/10.1016/j.aim.2017.04.021), *Pointwise Hölder exponents of the complex analogues of the Takagi function in random complex dynamics*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*


### Gibbs Measure Pushforwards, Coding CDF Intervals, and Pointwise Dimension Bounds

`PaperLib.Dynamics.ConformalIFS.GibbsPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/GibbsPushforward.lean) · 14 public theorems · 1 definitions · 1,480 lines

Bridges one-sided full-shift Gibbs measures (`Dynamics.IsOneSidedGibbsMeasure`) with pushforward measures under 1D conformal IFS coding maps `ν := μ.map (fun ω ↦ h.codingMap ω.1)`:

1. **Symbolic Gibbs dynamics**: cylinder quasi-mixing, ergodicity for `oneSidedMarkovShift (FullRel ι)`, and uniform exponential cylinder decay for nontrivial `ι`.
2. **Coding pushforward**: Borel measurability, `ν.support = h.limitSet`, atomlessness `NullSingletonClass ν`, and exact values on open/half-open/closed cylinders and `cdf ν`.
3. **Interior ball inclusion**: existence of a length-2 word mapping `[a, b]` inside `(a, b)` and uniform inner balls around coded points whose shifted orbits enter it.
4. **Pressure & pointwise dimension**: `sftTopologicalPressure (FullRel ι) (t • φ) = (cifsPressure Φ V t).toReal` (`φ := oneDimGeometricPotential h`), `α₋ ≤ lowerPointwiseDim ν x` (`x : ℝ`), `lowerPointwiseDim ν x ≤ α₊` (`x ∈ h.limitSet`), and empty level sets outside `[α₋, α₊]`.

**Main declarations**

- `Dynamics.IsOneSidedGibbsMeasure.cylinder_quasi_mixing`, `Dynamics.IsOneSidedGibbsMeasure.ergodic`, `Dynamics.IsOneSidedGibbsMeasure.exists_lt_one_cylinder_le`.
- `Dynamics.measurable_codingMap_oneSided`, `Dynamics.isProbabilityMeasure_map_codingMap`, `Dynamics.support_map_codingMap_eq_limitSet`, `Dynamics.noAtoms_map_codingMap`, `Dynamics.map_codingMap_wordMap_intervals`.
- `Dynamics.IsConformalIFS.exists_word_length_two_image_Icc_subset_Ioo`, `Dynamics.IsConformalIFS.exists_ball_subset_wordMap_Ioo_of_shift_mem`.
- `Dynamics.sftTopologicalPressure_smul_oneDimGeometricPotential`, `Dynamics.birkhoffRatioLower_le_lowerPointwiseDim`, `Dynamics.lowerPointwiseDim_le_birkhoffRatioUpper`, `Dynamics.lowerPointwiseDimLevelSet_map_codingMap_eq_empty_of_notMem_Icc`.

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Sinai 1972](https://doi.org/10.1070/rm1972v027n04abeh001383), *Gibbs measures in ergodic theory*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*


### Hausdorff Dimension Formula for Conformal IFS

`PaperLib.Dynamics.ConformalIFS.HausdorffDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/HausdorffDim.lean) · 7 public theorems · 1 definitions · 828 lines

This module proves the Mauldin–Urbański Bowen-type Hausdorff dimension formula for countable conformal iterated function systems (CIFSs) on finite-dimensional real inner product spaces, Moran's dimension equation for similarity CIFSs, and middle-thirds Cantor witnesses.

**Main declarations**

- `Dynamics.IsConformalIFS.dimH_limitSet_eq_sInf_cifsPressure_le_zero`: Mauldin–Urbański Theorem 3.15 (`dimH h.limitSet = inf { t ≥ 0 : P(t) ≤ 0 }`).
- `Dynamics.IsConformalIFS.cifsFinitenessParam_le_dimH`: finiteness parameter bound `cifsFinitenessParam S V ≤ dimH h.limitSet`.
- `Dynamics.IsConformalIFS.cifsPressure_dimH_le_zero`: pressure at `dimH` is nonpositive.
- `Dynamics.IsConformalIFS.cifsPressure_eq_zero_of_lt_dimH`: pressure vanishes at `dimH` whenever `cifsFinitenessParam S V < dimH h.limitSet`.
- `Dynamics.IsConformalIFS.dimH_limitSet_eq_of_similarity_tsum_eq_one`: Moran's equation for similarity CIFSs.
- `Dynamics.dimH_cantor_limitSet_eq`, `Dynamics.dimH_cantor_limitSet_lt_one`: exact dimension and strict-inequality non-vacuity witnesses for the middle-thirds Cantor CIFS.

**Sources**: [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Interval-Attractor Dichotomy and Concrete 1D $C^{1+\alpha}$ CIFS Witnesses

`PaperLib.Dynamics.ConformalIFS.IntervalDichotomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/IntervalDichotomy.lean) · 16 public theorems · 3 definitions · 1,093 lines

The interval-attractor dichotomy for finite-alphabet one-dimensional $C^{1+\alpha}$ conformal iterated function systems on compact intervals $[a, b] \subset \mathbb{R}$, together with concrete affine Cantor, non-affine Cantor, non-affine full-interval, and negative overlapping witnesses.

**Main declarations**

- `Dynamics.IsConformalIFS.cifsPressure_one_le_zero`: pressure at $t = 1$ is non-positive on $[a, b]$.
- `Dynamics.IsConformalIFS.dimH_limitSet_eq_one_iff_cifsPressure_one_eq_zero`: $\dim_H(F) = 1 \iff P(1) = 0$.
- `Dynamics.IsConformalIFS.limitSet_eq_Icc_iff_volume_pos`: $F = [a, b] \iff \mathrm{vol}(F) > 0$.
- `Dynamics.IsConformalIFS.limitSet_eq_Icc_iff_dimH_eq_one`: $F = [a, b] \iff \dim_H(F) = 1$.
- `Dynamics.IsConformalIFS.limitSet_eq_Icc_iff_cifsPressure_one_eq_zero`: $F = [a, b] \iff P(1) = 0$.
- `Dynamics.IsConformalIFS.volume_limitSet_pos_iff_dimH_eq_one`, `Dynamics.IsConformalIFS.volume_limitSet_pos_iff_cifsPressure_one_eq_zero`, `Dynamics.IsConformalIFS.isConnected_limitSet_iff`: full 5-way equivalence including connectedness for nontrivial alphabets.
- `Dynamics.nonAffineCantorMap`, `Dynamics.isOneDimC1AlphaIFS_nonAffineCantor`, `Dynamics.nonAffineCantor_properties`: non-affine Cantor system on $[0, 1]$.
- `Dynamics.nonAffineFullMap`, `Dynamics.isOneDimC1AlphaIFS_nonAffineFull`, `Dynamics.nonAffineFull_properties`: non-affine full-interval system on $[0, 1]$.
- `Dynamics.isOneDimC1AlphaIFS_affineCantor`, `Dynamics.not_isOneDimC1AlphaIFS_overlapping`: affine middle-thirds Cantor witness and overlapping negative witness.

**Sources**: [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### Non-Autonomous Conformal Iterated Function Systems

`PaperLib.Dynamics.ConformalIFS.NonAutonomous.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/NonAutonomous/Basic.lean) · 121 public theorems · 23 definitions · 1,457 lines

Foundational theory of non-autonomous conformal iterated function systems (NCIFSs) on finite-dimensional real inner product spaces, following Rempe-Gillen and Urbański (2016) under standard Lean axioms: time-indexed segment words `SegWord`, word maps `segWordMap`, supremum derivative norms `ncifsDerivSupNorm`, the `IsNonAutonomousCIFS` axioms and convex-seed cone constructor, regularity and bounded distortion properties, uniform bi-Lipschitz distortion bounds on compact subsets of `V`, the symbolic coding map and limit set, seed cylinder diameter bounds, bounded overlap of pairwise prefix-incomparable cutsets, and Cantor / identity non-vacuity witnesses.

**Main declarations**

- `Dynamics.SegWord`, `SegWord.nil`, `SegWord.init`, `SegWord.snoc`, `SegWord.tail`, `SegWord.cons`, `segWordAppend`, `segWordSplit`, `segWordAddEquiv`, `segWordSuccEquiv`, `segWordZeroEquiv`, `segWordOneEquiv`, `segRestrict`, `segWordMap`, `SegWord.IsPrefix`, `SegWord.NotPrefixComparable`.
- `Dynamics.ncifsDerivSupNorm`, `Dynamics.IsNonAutonomousCIFS`, `isNonAutonomousCIFS_iff`, `IsNonAutonomousCIFS.cone_pos_of_convex`, `IsNonAutonomousCIFS.of_convex`.
- `IsNonAutonomousCIFS.segWordMap_injOn_V`, `segWordMap_contDiffOn_V`, `segWordMap_conformalAt_V`, `segWordMap_isOpen_image_of_subset_V`, `segWordMap_osc_pairwise`, `ncifsDerivSupNorm_V_le_mul_X`, `ncifsDerivSupNorm_V_le_pow`, `ncifsDerivSupNorm_bdp_lower`, `ncifsDerivSupNorm_append_le`, `le_ncifsDerivSupNorm_append`.
- `IsNonAutonomousCIFS.exists_dist_bounds_on_compact`, `IsNonAutonomousCIFS.exists_dist_bounds`.
- `IsNonAutonomousCIFS.exists_diam_wordMap_le_pow`, `codingMap`, `continuous_codingMap`, `limitSet`, `limitSet_eq_iUnion_iInter`.
- `IsNonAutonomousCIFS.exists_diam_image_X_bounds`, `exists_bounded_overlap`.
- `Dynamics.isNonAutonomousCIFS_cantor`, `Dynamics.not_isNonAutonomousCIFS_id`.

**Sources**: [Rempe & Urbański 2015](https://doi.org/10.1090/tran/6490), *Non-autonomous conformal iterated function systems and Moran-set constructions*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### Bowen's Formula for Non-Autonomous Conformal Iterated Function Systems

`PaperLib.Dynamics.ConformalIFS.NonAutonomous.Bowen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/NonAutonomous/Bowen.lean) · 12 public theorems · 2 definitions · 1,173 lines

This module establishes Rempe-Gillen and Urbański (2016) Theorem 1.1 (Bowen's formula) for non-autonomous conformal iterated function systems (NCIFSs) under standard Lean axioms:

1. **Unconditional upper bound**: `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_le_ncifsBowenDim` proves `dimH h.limitSet ≤ ncifsBowenDim φ X` for every NCIFS on a nontrivial finite-dimensional real inner product space, without requiring subexponential alphabet growth.
2. **Subexponential lower bound and Bowen's formula**: under `Dynamics.IsSubexponentiallyBounded I`, `Dynamics.IsNonAutonomousCIFS.ncifsBowenDim_le_dimH_limitSet` and `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_eq_ncifsBowenDim` establish `dimH h.limitSet = ncifsBowenDim φ X`, together with the `sSup`/`sInf` characterizations, ambient dimension bound `dimH_limitSet_le_finrank`, and nonnegative-pressure lower bound `ofReal_le_dimH_limitSet_of_nonneg_ncifsLowerPressure`.
3. **Non-vacuity witnesses**: exact Hausdorff dimension `0 < dimH = log 2 / log 3 < 1` of the middle-thirds Cantor non-autonomous limit set (`Dynamics.dimH_limitSet_cantor_eq`, `Dynamics.dimH_limitSet_cantor_lt_one`, `Dynamics.dimH_limitSet_cantor_pos`).

**Main declarations**

- `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_le_ncifsBowenDim`
- `Dynamics.IsNonAutonomousCIFS.ofReal_le_ncifsBowenDim_of_nonneg_ncifsLowerPressure`
- `Dynamics.IsNonAutonomousCIFS.ncifsBowenDim_le_dimH_limitSet`
- `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_eq_ncifsBowenDim`
- `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_eq_ncifsBowenDim_V`
- `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_eq_sSup_pos`
- `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_eq_sInf_lt_zero`
- `Dynamics.IsNonAutonomousCIFS.ofReal_le_dimH_limitSet_of_nonneg_ncifsLowerPressure`
- `Dynamics.IsNonAutonomousCIFS.dimH_limitSet_le_finrank`
- `Dynamics.dimH_limitSet_cantor_eq`, `Dynamics.dimH_limitSet_cantor_lt_one`, `Dynamics.dimH_limitSet_cantor_pos`

**Sources**: [Rempe & Urbański 2015](https://doi.org/10.1090/tran/6490), *Non-autonomous conformal iterated function systems and Moran-set constructions*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


### Lower Topological Pressure and Bowen Dimension for Non-Autonomous Conformal IFS

`PaperLib.Dynamics.ConformalIFS.NonAutonomous.Pressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/NonAutonomous/Pressure.lean) · 39 public theorems · 5 definitions · 913 lines

This module develops level-`len` partition sums, lower topological pressure, the Bowen dimension, the subexponential alphabet growth condition, and concrete non-vacuity witnesses for non-autonomous conformal iterated function systems (NCIFSs), following Rempe-Gillen and Urbański (2016) under standard Lean axioms:

1. **Partition sums**: `Dynamics.ncifsPartition` over `SegWord I m len` in `ℝ≥0∞`, block splitting and product factorizations (`ncifsPartition_append_le`, `le_ncifsPartition_append`, `ncifsPartition_le_prod`, `le_ncifsPartition_prod`), and comparison between `X` and `V`.
2. **Lower topological pressure**: `Dynamics.ncifsLowerPressure` in `EReal`, equality between `X` and `V`, quantitative contraction gap `ncifsLowerPressure_le_add_mul_log`, antitonicity, and Rempe-Gillen–Urbański Lemma 2.6 strict monotonicity dichotomy.
3. **Bowen dimension and subexponential growth**: `Dynamics.ncifsBowenDim`, equivalence of the `≤ 0`, `< 0`, and `0 <` critical characterizations (`ncifsBowenDim_eq_sSup_pos`, `ncifsBowenDim_eq_sInf_lt_zero`), dimension bound `ncifsBowenDim_le_finrank`, and `Dynamics.IsSubexponentiallyBounded`.
4. **Non-vacuity witnesses**: middle-thirds Cantor pressure, Bowen dimension, subexponential growth, and exponential-alphabet / infinite-alphabet negative witnesses.

**Main declarations**

- `Dynamics.ncifsPartition`, `ncifsPartition_def`, `ncifsPartition_zero`, `ncifsPartition_one`: partition sums on segment words in `ℝ≥0∞`.
- `Dynamics.IsNonAutonomousCIFS.ncifsPartition_pos`, `ncifsPartition_lt_top`, `ncifsPartition_X_le_V`, `ncifsPartition_V_le_mul_X`, `ncifsPartition_append_le`, `le_ncifsPartition_append`, `ncifsPartition_le_prod`, `le_ncifsPartition_prod`: positivity, finiteness, seed/ambient comparison, and block multiplicativity.
- `Dynamics.ncifsLowerPressure`, `ncifsLowerPressure_def`, `IsNonAutonomousCIFS.ncifsLowerPressure_X_eq_V`, `ncifsLowerPressure_le_add_mul_log`, `ncifsLowerPressure_antitone`, `ncifsLowerPressure_strict_dichotomy`: lower topological pressure and monotonicity dichotomy.
- `Dynamics.ncifsBowenDim`, `ncifsBowenDim_def`, `IsNonAutonomousCIFS.ncifsBowenDim_X_eq_V`, `ncifsLowerPressure_pos_of_lt_ncifsBowenDim`, `ncifsLowerPressure_neg_of_ncifsBowenDim_lt`, `ncifsBowenDim_eq_sSup_pos`, `ncifsBowenDim_eq_sInf_lt_zero`, `ncifsBowenDim_le_finrank`, `Dynamics.IsSubexponentiallyBounded`: Bowen dimension and subexponential growth condition.
- `Dynamics.ncifsLowerPressure_cantor`, `Dynamics.ncifsBowenDim_cantor`, `Dynamics.isSubexponentiallyBounded_cantor`, `Dynamics.not_isSubexponentiallyBounded_pow`, `Dynamics.not_isSubexponentiallyBounded_nat`: non-vacuity witnesses.

**Sources**: [Rempe & Urbański 2015](https://doi.org/10.1090/tran/6490), *Non-autonomous conformal iterated function systems and Moran-set constructions*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*


### One-Dimensional $C^{1+\alpha}$ Conformal Iterated Function Systems

`PaperLib.Dynamics.ConformalIFS.OneDimCIFS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/OneDimCIFS.lean) · 27 public theorems · 4 definitions · 983 lines

One-dimensional $C^{1+\alpha}$ iterated function systems on compact intervals $[a, b] \subset \mathbb{R}$, realization as conformal iterated function systems (`IsConformalIFS`) on a shrunk open collar $(a - \delta', b + \delta')$, strict monotonicity and cylinder interval structure, left-to-right ordering of cylinders, the one-dimensional geometric potential on the full shift, and Birkhoff-sum comparability of cylinder diameters.

**Main declarations**

- `Dynamics.IsOneDimC1AlphaIFS`, `Dynamics.IsOneDimC1AlphaIFS.exists_isConformalIFS`: 1D $C^{1+\alpha}$ IFS predicate on `[a, b]` and realization as `IsConformalIFS` on an open collar `(a - δ', b + δ')`.
- `Dynamics.IsConformalIFS.lt_of_Icc`, `Dynamics.IsConformalIFS.strictMonoOn_or_strictAntiOn_wordMap`, `Dynamics.IsConformalIFS.wordMap_image_Icc_eq_Icc`, `Dynamics.IsConformalIFS.wordMap_image_Ioo_eq_Ioo`, `Dynamics.IsConformalIFS.sSup_le_sInf_wordMap_of_ordered`: strict monotonicity/antitonicity, interval cylinder images, and left-to-right cylinder ordering.
- `Dynamics.oneDimGeometricPotential`, `Dynamics.oneDimGeometricPotential_neg`, `Dynamics.isOneSidedHolder_oneDimGeometricPotential`, `Dynamics.periodicOneSidedSeq`, `Dynamics.exists_diam_wordMap_Icc_birkhoffSum_bounds`: 1D geometric potential, negativity, one-sided symbolic Hölder regularity, and Birkhoff-sum comparability of cylinder diameters.

**Sources**: [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*


### Topological Pressure and Similarity Specialization for Conformal IFS

`PaperLib.Dynamics.ConformalIFS.Pressure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/Pressure.lean) · 26 public theorems · 8 definitions · 818 lines

This module develops topological pressure, the finiteness parameter, similarity specializations, and concrete non-vacuity witnesses for countable conformal iterated function systems (CIFSs):

1. **Level-$n$ pressure sums**: `Dynamics.cifsPressureSum` (summed over `{w : Word ι // w.length = n}` in `ℝ≥0∞` so divergent series evaluate to `⊤`), antitonicity in `t`, submultiplicativity, BDP supermultiplicativity, positivity, and the `⊤`- and finiteness-propagation dichotomies.
2. **Topological pressure and finiteness parameter**: `Dynamics.cifsPressure` in `EReal`, Fekete convergence `Dynamics.IsConformalIFS.tendsto_cifsPressure`, subadditive upper bound `Dynamics.IsConformalIFS.cifsPressure_le_div`, antitonicity and quantitative contraction gap `Dynamics.IsConformalIFS.cifsPressure_le_add_mul_log`, strict antitonicity where finite, `cifsPressure_lt_top_iff_cifsPressureSum_one_lt_top`, `cifsPressure_lt_zero_iff_summable_word`, and `Dynamics.cifsFinitenessParam`.
3. **Similarity specialization and non-vacuity witnesses**: `Dynamics.IsConformalIFS.cifsPressure_eq_log_tsum_of_similarity`, `Dynamics.IsConformalIFS.cifsPressure_eq_log_tsum_of_similarity_summable`, middle-thirds Cantor witnesses `Dynamics.cifsPressure_cantor`, `Dynamics.cifsPressure_cantor_one_lt_zero`, `Dynamics.not_cifsPressure_cantor_zero_le_zero`, and infinite-alphabet witness `Dynamics.IsConformalIFS.cifsPressure_eq_top_zero_of_infinite`.

**Main declarations**

- `Dynamics.cifsPressureSum`, `Dynamics.cifsPressureSum_def`, `Dynamics.cifsPressureSum_zero`, `Dynamics.cifsPressureSum_one`: level-$n$ pressure sums in `ℝ≥0∞`.
- `Dynamics.IsConformalIFS.cifsPressureSum_antitone_in_t`, `cifsPressureSum_add_le`, `le_cifsPressureSum_add`, `cifsPressureSum_pos`, `cifsPressureSum_eq_top_of_one_eq_top`, `cifsPressureSum_lt_top_of_one_lt_top`: monotonicity, multiplicativity, and `⊤`-dichotomy.
- `Dynamics.cifsPressure`, `Dynamics.cifsPressure_def`, `Dynamics.cifsFinitenessParam`, `Dynamics.cifsFinitenessParam_def`, `Dynamics.cifsFinitenessParam_le_of_pressure_lt_top`: topological pressure in `EReal` and finiteness parameter in `ℝ≥0∞`.
- `Dynamics.IsConformalIFS.tendsto_cifsPressure`, `cifsPressure_le_div`, `cifsPressure_antitone`, `cifsPressure_le_add_mul_log`, `cifsPressure_strictAnti_of_lt_top`, `cifsPressure_lt_top_iff_cifsPressureSum_one_lt_top`, `tsum_cifsPressureSum_lt_top_of_pressure_lt_zero`, `cifsPressure_lt_zero_iff_summable_word`: Fekete convergence, rate of decrease, and word-summability equivalence.
- `Dynamics.IsConformalIFS.cifsPressure_eq_log_tsum_of_similarity`, `cifsPressure_eq_log_tsum_of_similarity_summable`: similarity CIFS pressure formulas.
- `Dynamics.cifsPressure_cantor`, `Dynamics.cifsPressure_cantor_one_lt_zero`, `Dynamics.not_cifsPressure_cantor_zero_le_zero`, `Dynamics.IsConformalIFS.cifsPressure_eq_top_zero_of_infinite`: non-vacuity witnesses.

**Sources**: [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Mauldin & Urbański 1999](https://doi.org/10.1090/s0002-9947-99-02268-0), *Conformal iterated function systems with applications to the geometry of continued fractions*; [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*


### Finite CIFS Refinement (`cifsRefinementCutset`)

`PaperLib.Dynamics.ConformalIFS.Refinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/Refinement.lean) · 23 public theorems · 2 definitions · 783 lines

Finite refinement theory for countable conformal iterated function systems (CIFSs) on finite-dimensional real inner product spaces:

1. **Refinement cutset (`Dynamics.cifsRefinementCutset`)**: finite nonzero words whose derivative supremum norm drops strictly below `lam` while the one-step prefix remains `≥ lam`; prefix-freeness and unique stopping along infinite symbolic sequences.
2. **Structural preservation**: `IsConformalIFS` preservation (under branch Lipschitzness on `V` or `Convex ℝ V`), `limitSet` coincidence (`limitSet_cifsRefinement_eq`), and transfer of uniform distortion, cylinder diameter, bounded overlap, and covering-number scaling bounds.
3. **Selector dimension invariance**: decomposition of the refined selector as a finite union of bi-Lipschitz images of cofinite subsets, yielding invariance of `upperBoxDim`, `assouadDim`, `upperAssouadSpectrum`, `assouadSpectrum`, and `quasiAssouadDim`.
4. **Non-vacuity witnesses**: positive and negative witnesses on the middle-thirds Cantor CIFS.

**Main declarations**

- `Dynamics.cifsRefinementCutset`, `cifsRefinementCutset_def`, `mem_cifsRefinementCutset_iff`, `derivSupNorm_cifsRefinement_lt`: refinement cutset at threshold `lam` and single-letter bound.
- `Dynamics.cifsRefinement_dist_bounds`, `cifsRefinement_diam_image_X_bounds`, `cifsRefinement_coveringNumber_wordMap_bounds`: distortion, diameter, and covering bounds.
- `Dynamics.IsConformalIFS.cifsRefinementCutset_prefixFree`, `existsUnique_prefix_cifsRefinementCutset`, `cifsRefinementCutset_nonempty`: prefix-freeness, unique cutset stopping, and nonemptiness for `lam ∈ (0, 1)`.
- `Dynamics.IsConformalIFS.isConformalIFS_cifsRefinement`, `isConformalIFS_cifsRefinement_of_convex`, `iUnion_iInter_cifsRefinement_eq_limitSet`, `limitSet_cifsRefinement_eq`, `cifsRefinement_bounded_overlap`: CIFS, limit-set, and overlap preservation.
- `Dynamics.IsConformalIFS.range_cifsRefinement_eq_biUnion`, `upperBoxDim_range_cifsRefinement_eq`, `assouadDim_range_cifsRefinement_eq`, `upperAssouadSpectrum_range_cifsRefinement_eq`, `assouadSpectrum_range_cifsRefinement_eq`, `quasiAssouadDim_range_cifsRefinement_eq`: selector decomposition and dimension invariance.
- `Dynamics.cifsRefinementCutset_cantor_half`, `not_mem_cifsRefinementCutset_cantor_nil`, `isConformalIFS_cifsRefinement_cantor`: Cantor CIFS refinement witnesses.

**Sources**: [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Fraser 2020](https://doi.org/10.1017/9781108778459), *Assouad Dimension and Fractal Geometry*; [Mauldin & Urbański 1999](https://doi.org/10.1090/s0002-9947-99-02268-0), *Conformal iterated function systems with applications to the geometry of continued fractions*


### Upper Box Dimension of Conformal IFS Limit Sets

`PaperLib.Dynamics.ConformalIFS.UpperBoxDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/ConformalIFS/UpperBoxDim.lean) · 7 public theorems · 0 definitions · 599 lines

Upper box-counting dimension bounds and the Mauldin--Urbański / Banaji reduction formula for countable conformal iterated function systems (CIFSs) on finite-dimensional real inner product spaces.

**Main declarations**

- `Dynamics.IsConformalIFS.upperBoxDim_limitSet_le_of_tsum_derivSupNorm_lt_top`: upper box dimension covering bound from word-sum convergence and a branch point set.
- `Dynamics.IsConformalIFS.upperBoxDim_limitSet_le_of_cifsPressure_lt_zero`: pressure form of the covering bound via `cifsPressure_lt_zero_iff_summable_word`.
- `Dynamics.IsConformalIFS.upperBoxDim_branchPointSet_le_limitSet`: lower bound `upperBoxDim P ≤ upperBoxDim h.limitSet` for any branch point set `P`.
- `Dynamics.IsConformalIFS.upperBoxDim_limitSet_eq_max_of_forall_lt`, `Dynamics.IsConformalIFS.upperBoxDim_limitSet_eq_max_dimH_upperBoxDim`: Mauldin--Urbański / Banaji formula `upperBoxDim h.limitSet = max (dimH h.limitSet) (upperBoxDim P)`.
- `Dynamics.upperBoxDim_cantor_limitSet_le`, `Dynamics.upperBoxDim_cantor_limitSet_eq`: non-vacuity witnesses on the middle-thirds Cantor CIFS.

**Sources**: [Mauldin & Urbański 1996](https://doi.org/10.1112/plms/s3-73.1.105), *Dimensions and Measures in Infinite Iterated Function Systems*; [Mauldin & Urbański 2003](https://doi.org/10.1017/cbo9780511543050), *Graph Directed Markov Systems*; [Fraser 2020](https://doi.org/10.1017/9781108778459), *Assouad Dimension and Fractal Geometry*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*


