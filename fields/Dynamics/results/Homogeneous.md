# Homogeneous

Area `PaperLib.Dynamics.Homogeneous` of DeepMind's PaperLib: 33 modules, 844 public theorems, 232 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineLattice/Basic` | 65 | Affine Unimodular Lattices, Haar Probability Measure, Disintegration, and First Moment |
| `AffineLattice/HkzSiegel` | 14 | HKZ Siegel Sets, Covering, and Lattice-Point Counting Bounds |
| `AffineLattice/RogersAthreya` | 16 | Rogers' Second-Moment Identity and Athreya's Avoidance Bound on $Y_d$ |
| `AffineLattice/SiegelHaarBound` | 12 | Haar Integrability on HKZ Siegel Sets and $X_d$ Lattice-Moment Bounds |
| `AffineLattice/SiegelMeanValue` | 7 | Siegel's Mean Value Theorem on $X_d = \mathrm{SL}(d, \mathbb{R}) / \mathrm{SL}(d, \mathbb{Z})$ |
| `AffineLattice/SiegelRowStabilizer` | 12 | Primitive Lattice Vectors and Row-$0$ Stabilizer Quotient |
| `AffineLattice/SiegelTupleIntegrability` | 8 | Fubini--Polar Integrability on Siegel Tuple Sets |
| `AffineSiegelTransform` | 22 | Affine Congruence Quotients, Affine Siegel Transform, and First Moment Formula |
| `AffineSiegelVariance` | 2 | Ghosh–Kelmer–Yu Variance Bound for Affine Lattice Counting |
| `AffineSpecialLinear` | 27 | Affine Special Linear Lie Group, Lattice Structure, and Torus Fiber Descent |
| `AlgRep` | 81 | Algebraic Representations, $T$-Linked Measure-Class Transfer, and Abelian Algebraic Triviality |
| `BananaTrick` | 42 | Planar Lattice Shapes, Modular Curve Projection, and Margulis's Banana Trick |
| `BenoistQuintRigidity` | 12 | Benoist–Quint Stiffness and Sanov Torus Orbit Dichotomy |
| `CircleVolumeDensity` | 3 | Circle Smooth Volume-Density Benchmark and $\mathrm{SL}_3(\mathbb{Z})$ Zimmer Witness |
| `FurstenbergBundle` | 28 | Left Coset Quotients and Twisted Furstenberg Bundles |
| `HorocycleEntropy` | 30 | Horocycle Flows on $\mathrm{SL}(2, \mathbb{R}) / \Gamma$: Ergodicity and Zero Entropy |
| `Mautner` | 72 | Mautner's Phenomenon, Moore's Ergodicity Criterion, and Howe–Moore Mixing |
| `Nilmanifold` | 59 | The Real Heisenberg Nilmanifold, Central Circle Fibration, and Auslander–Green–Hahn Dichotomy |
| `OnePointHorocycle` | 12 | Handel–Kitchens Zero Entropy on One-Point Compactifications of $\mathrm{SL}(2, \mathbb{R})/\Gamma$ |
| `QuotientMeasure` | 68 | Invariant Quotient Measures, Unfolding Integration, and Koopman Unitary Representations |
| `RatnerRigidity` | 10 | Ratner's Measure Classification, Shah's Equidistribution, and Orbit-Closure Rigidity |
| `SLInvariantMeasure` | 9 | Uniqueness of $\mathrm{SL}(d, \mathbb{R})$-Invariant Measures |
| `SLParabolicHaar` | 39 | Unimodularity and Parabolic–Unipotent Haar Decomposition on $\mathrm{SL}(d, \mathbb{R})$ |
| `SanovTorusAction` | 17 | $\mathrm{SL}_n(\mathbb{Z})$ Torus Faithfulness and Sanov Torus Orbits |
| `SanovZariskiDensity` | 11 | Polynomial Zariski Density of Sanov's Thin Subgroup in $\mathrm{SL}_2(\mathbb{R})$ |
| `SiegelMoments` | 13 | Siegel Moments, Shifted Lattice Counting, and Asymptotic Volume Limits |
| `SlnProjectiveSharpness` | 15 | Projective Kernel Sharpness of $\mathrm{SL}_n(\mathbb{Z})$ on $\mathbb{RP}^{n-1}$ |
| `SmoothVolumeDensity` | 5 | Smooth Positive Chart Volume Densities and $C^2$ Action Carriers |
| `SolovaySublevel/Intervals` | 44 | Solovay Interval Partitions, Effective Gaps, and Overlap Estimates |
| `SolovaySublevel/PolynomialSublevel` | 55 | Polynomial Sublevel Sets, Component Counts, and Effective-Gap Coefficient Bounds |
| `StandardSiegelSet` | 8 | Standard HKZ–Siegel Set and Borel Right Fundamental Domain in $\mathrm{SL}(d, \mathbb{R})$ |
| `StationaryRandomWalk` | 18 | Action Convolution and Stationary Probability Measures for Random Walks |
| `ZimmerRigidity` | 8 | Zimmer's Conjecture Rigidity Pillar and Torus Volume-Form Benchmarks |

### Affine Unimodular Lattices, Haar Probability Measure, Disintegration, and First Moment

`PaperLib.Dynamics.Homogeneous.AffineLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/Basic.lean) · 65 public theorems · 16 definitions · 1,476 lines

Flags: 1 formalization caveat

Foundational infrastructure for the space $Y_d = \mathrm{ASL}(d, \mathbb{R}) / \mathrm{ASL}(d, \mathbb{Z})$ of affine unimodular lattices in $\mathbb{R}^d$, its canonical $\mathrm{ASL}(d, \mathbb{R})$-invariant Haar probability measure $\mu_d$, its disintegration over $X_d = \mathrm{SL}(d, \mathbb{R}) / \mathrm{SL}(d, \mathbb{Z})$, and Siegel's affine first-moment formula (including covolume-$\tau$ rescaling).

**Main declarations**

- `PaperLib.Dynamics.AffineSL`, `PaperLib.Dynamics.toProdHomeomorph`, `PaperLib.Dynamics.instGroupAffineSL`, `PaperLib.Dynamics.instIsTopologicalGroupAffineSL`, `PaperLib.Dynamics.instBorelSpaceAffineSL`, `PaperLib.Dynamics.instMulActionAffineSLEuclideanSpace`, `PaperLib.Dynamics.affineLatticeOfElement`: the affine special linear group $\mathrm{ASL}(d, \mathbb{R}) = \mathrm{SL}(d, \mathbb{R}) \ltimes \mathbb{R}^d$ as a Polish locally compact topological Borel group acting on `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.Dynamics.affineSLHaar`, `PaperLib.Dynamics.instIsHaarMeasureAffineSLHaar`, `PaperLib.Dynamics.instIsMulRightInvariantAffineSLHaar`, `PaperLib.Dynamics.isMulRightInvariant_slHaar`: bi-invariant Haar measure on $\mathrm{ASL}(d, \mathbb{R})$ via unimodularity of $\mathrm{SL}(d, \mathbb{R})$.
- `PaperLib.Dynamics.affineSLIntSubgroup`, `PaperLib.Dynamics.discreteTopology_affineSLIntSubgroup`, `PaperLib.Dynamics.isClosed_affineSLIntSubgroup`, `PaperLib.Dynamics.countable_affineSLIntSubgroup`, `PaperLib.Dynamics.affineLatticeOfCoset`, `PaperLib.Dynamics.affineLatticeOfCoset_injective`, `PaperLib.Dynamics.range_affineLatticeOfCoset`: the discrete lattice subgroup $\mathrm{ASL}(d, \mathbb{Z})$ and the injective identification of $Y_d = \mathrm{ASL}(d, \mathbb{R}) / \mathrm{ASL}(d, \mathbb{Z})$ with translates of unimodular lattices.
- `PaperLib.Dynamics.AffineUnimodularSpace`, `PaperLib.Dynamics.slFundDomain`, `PaperLib.Dynamics.affineSLFundamentalDomain`, `PaperLib.Dynamics.isFundamentalDomain_affineSLFundamentalDomain`, `PaperLib.Dynamics.affineUnimodularMeasure`, `PaperLib.Dynamics.eq_affineUnimodularMeasure_of_smulInvariant`: fundamental domains and the unique invariant Borel probability measure $\mu_d$ on $Y_d$.
- `PaperLib.Dynamics.slQuotientProbMeasure`, `PaperLib.Dynamics.projLinearQuotient`, `PaperLib.Dynamics.affineFiberLIntegral`, `PaperLib.Dynamics.lintegral_affineUnimodularMeasure_disintegrate`, `PaperLib.Dynamics.lintegral_affineUnimodularMeasure_eq_lintegral_slQuotient`, `PaperLib.Dynamics.lintegral_encard_affineLattice_inter`, `PaperLib.Dynamics.affineUnimodularMeasure_not_disjoint_le`, `PaperLib.Dynamics.lintegral_encard_scale_affineLattice_inter`, `PaperLib.Dynamics.affineUnimodularMeasure_scale_not_disjoint_le`, `PaperLib.Dynamics.affineUnimodularMeasure_two_hit_unitBall_pos`: disintegration over $X_d$, affine first-moment identity for all $d \in \mathbb{N}$, Markov bounds with covolume-$\tau$ rescaling, and a concrete $d = 2$ hitting-probability witness.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic subgroups of algebraic groups*; [El-Baz, Marklof & Vinogradov 2013](https://doi.org/10.1093/imrn/rnt258), *The distribution of directions in an affine lattice: two-point correlations and mixed moments*


### HKZ Siegel Sets, Covering, and Lattice-Point Counting Bounds

`PaperLib.Dynamics.Homogeneous.AffineLattice.HkzSiegel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/HkzSiegel.lean) · 14 public theorems · 6 definitions · 1,472 lines

This module develops Hermite--Korkine--Zolotareff (HKZ) Siegel reduction in $\mathrm{SL}(d, \mathbb{R})$ and the resulting lattice-point counting estimates in Lean with standard axioms:

1. **HKZ Siegel sets and covering**: `PaperLib.Dynamics.hkzSiegelRightSet d` and `PaperLib.Dynamics.hkzSiegelLeftSet d` refine `Dynamics.siegelRightSet d` and `Dynamics.siegelLeftSet d` with the HKZ Gram--Schmidt norm ratio bound $\|b_k^*\| < 2 \|b_{k+1}^*\|$, are open, and cover $\mathrm{SL}(d, \mathbb{R})$ under $\mathrm{SL}(d, \mathbb{Z})$ for $d \ge 1$.
2. **HKZ lattice-point counting bound**: for $g \in \mathrm{hkzSiegelRightSet}\ d$ and $R \ge 0$, $|(g \mathbb{Z}^d \setminus \{0\}) \cap \overline{B}(0, R)|$ is bounded by $C_d \sum_{m=0}^{d-1} R^{m+1} (\prod_{j=0}^m \|b_j^*\|)^{-1}$ (`PaperLib.Dynamics.hkzSiegel_encard_sdiff_zero_le`), yielding a uniform $R^{-d}$ bound independent of $R \ge 1$ (`PaperLib.Dynamics.hkzSiegel_encard_sdiff_zero_div_rpow_le`).

**Main declarations**

- `PaperLib.Dynamics.hkzSiegelRightSet`, `PaperLib.Dynamics.hkzSiegelLeftSet`, `PaperLib.Dynamics.isOpen_hkzSiegelRightSet`, `PaperLib.Dynamics.isOpen_hkzSiegelLeftSet`, `PaperLib.Dynamics.primIntVectors`, `PaperLib.Dynamics.exists_slInt_mul_mem_hkzSiegelLeftSet`.
- `PaperLib.Dynamics.hkzSiegelConstant`, `PaperLib.Dynamics.hkzSiegel_encard_sdiff_zero_le`, `PaperLib.Dynamics.hkzSiegel_encard_sdiff_zero_div_rpow_le`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic subgroups of algebraic groups*; [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Kleinbock & Margulis 1998](https://doi.org/10.2307/120997), *Flows on homogeneous spaces and Diophantine approximation on manifolds*


### Rogers' Second-Moment Identity and Athreya's Avoidance Bound on $Y_d$

`PaperLib.Dynamics.Homogeneous.AffineLattice.RogersAthreya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/RogersAthreya.lean) · 16 public theorems · 2 definitions · 1,159 lines

This module establishes Rogers' affine second-moment formula on the space $Y_d = \mathrm{ASL}(d, \mathbb{R}) / \mathrm{ASL}(d, \mathbb{Z})$ of affine unimodular lattices in $\mathbb{R}^d$ ($d \ge 2$), together with its Paley--Zygmund / Cauchy--Schwarz avoidance consequences, infinite-volume vanishing, Athreya's strict avoidance inequality, covolume-$\tau$ rescaling, and sharpness witnesses under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Rogers' affine second-moment identity (`2 ≤ d`)**: `PaperLib.Dynamics.lintegral_encard_affineLattice_inter_sq` proves $\int_{Y_d} |\Lambda \cap A|^2 \, d\mu_d(\Lambda) = \mathrm{vol}(A) + \mathrm{vol}(A)^2$ for every measurable set $A \subseteq \mathbb{R}^d$, by expanding the fiberwise lattice-count square over $\mathbb{Z}^d \times \mathbb{Z}^d$, reindexing $(z, w) \mapsto (z, z + u)$, unfolding the $z$-sum over $[0, 1)^d$, splitting $u = 0$ from $u \ne 0$, and applying Siegel's mean value theorem `PaperLib.Dynamics.lintegral_tsum_unimodularLattice_nonzero` and Tonelli.
2. **Cauchy--Schwarz / Paley--Zygmund avoidance bounds (`2 ≤ d`)**: `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_le`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_le_inv`, and `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_eq_zero_of_volume_eq_top` prove $\mu_d(\{\Lambda \mid \Lambda \cap A = \varnothing\}) \le (1 + \mathrm{vol}(A))^{-1}$, vanishing when $\mathrm{vol}(A) = \infty$.
3. **Athreya's strict avoidance bound and covolume-$\tau$ rescaling (`2 ≤ d`)**: `PaperLib.Dynamics.athreya_affineUnimodularMeasure_disjoint_lt`, `PaperLib.Dynamics.athreya_affineUnimodularMeasure_disjoint_lt_inv`, `PaperLib.Dynamics.athreya_scale_affineUnimodularMeasure_disjoint_lt`, `PaperLib.Dynamics.affineUnimodularMeasure_scale_disjoint_le`, and `PaperLib.Dynamics.affineUnimodularMeasure_scale_disjoint_eq_zero_of_volume_eq_top` establish the strict inequality $< (1 + \mathrm{vol}(A))^{-1}$ for $0 < \mathrm{vol}(A) < \infty$ (via $L^1$-translation continuity on $1_A$ and open positivity on $X_d$) and its rescaled covolume-$\tau$ counterpart $< \tau / (\tau + \mathrm{vol}(S))$.
4. **Sharpness counterexamples**: `PaperLib.Dynamics.affineUnimodularMeasure_one_disjoint_Ico_eq_half`, `PaperLib.Dynamics.not_athreya_dim_one`, `PaperLib.Dynamics.not_lintegral_encard_affineLattice_inter_sq_one`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_empty`, `PaperLib.Dynamics.not_athreya_volume_zero`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_univ`, and `PaperLib.Dynamics.not_athreya_volume_top` show that $2 \le d$, $0 < \mathrm{vol}(A)$, and $\mathrm{vol}(A) < \infty$ are each sharp.

**Main declarations**

- `PaperLib.Dynamics.lintegral_encard_affineLattice_inter_sq`.
- `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_le`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_le_inv`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_eq_zero_of_volume_eq_top`.
- `PaperLib.Dynamics.athreya_affineUnimodularMeasure_disjoint_lt`, `PaperLib.Dynamics.athreya_affineUnimodularMeasure_disjoint_lt_inv`, `PaperLib.Dynamics.athreya_scale_affineUnimodularMeasure_disjoint_lt`, `PaperLib.Dynamics.affineUnimodularMeasure_scale_disjoint_le`, `PaperLib.Dynamics.affineUnimodularMeasure_scale_disjoint_eq_zero_of_volume_eq_top`.
- `PaperLib.Dynamics.affineUnimodularMeasure_one_disjoint_Ico_eq_half`, `PaperLib.Dynamics.not_athreya_dim_one`, `PaperLib.Dynamics.not_lintegral_encard_affineLattice_inter_sq_one`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_empty`, `PaperLib.Dynamics.not_athreya_volume_zero`, `PaperLib.Dynamics.affineUnimodularMeasure_disjoint_univ`, `PaperLib.Dynamics.not_athreya_volume_top`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Rogers 1955](https://doi.org/10.1007/bf02392493), *Mean values over the space of lattices*; [Athreya 2015](https://doi.org/10.1090/conm/639/12793), *Random affine lattices*; [El-Baz, Marklof & Vinogradov 2013](https://doi.org/10.1093/imrn/rnt258), *The distribution of directions in an affine lattice: two-point correlations and mixed moments*


### Haar Integrability on HKZ Siegel Sets and $X_d$ Lattice-Moment Bounds

`PaperLib.Dynamics.Homogeneous.AffineLattice.SiegelHaarBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/SiegelHaarBound.lean) · 12 public theorems · 10 definitions · 1,277 lines

Flags: 1 formalization caveat

This module transfers Fubini--polar integrability from `PaperLib.Dynamics.slSiegelTupleSet` to HKZ Siegel sets in $\mathrm{SL}(d, \mathbb{R})$ and establishes finite lattice-point moments and uniform $L^1$ dominating bounds on $X_d = \mathrm{SL}(d, \mathbb{R}) / \mathrm{SL}(d, \mathbb{Z})$ for every $d \ge 2$ under standard Lean axioms:

1. **Cone comparison and transpose invariance**: transfers integrability via `slConeMap` / `slGlPosHaar` to `PaperLib.Dynamics.hkzSiegelLeftSet d` and via matrix transpose invariance of Haar measure to `PaperLib.Dynamics.hkzSiegelRightSet d` (`PaperLib.Dynamics.lintegral_inv_prod_gramSchmidt_hkzSiegelLeftSet_lt_top`, `PaperLib.Dynamics.lintegral_inv_prod_gramSchmidt_hkzSiegelRightSet_lt_top`).
2. **HKZ fundamental domain and $X_d$ moment bounds**: constructs an HKZ Borel fundamental domain `PaperLib.Dynamics.hkzFundDomain d ⊆ PaperLib.Dynamics.hkzSiegelRightSet d`, proves `PaperLib.Dynamics.measurable_encard_unimodularLattice_inter`, `PaperLib.Dynamics.measurable_encard_unimodularLattice_sdiff_zero_inter`, `PaperLib.Dynamics.lintegral_encard_unimodularLattice_closedBall_lt_top`, and constructs the uniform $L^1$ dominating function `PaperLib.Dynamics.hkzDominatingBound d` on $X_d$ for closed balls $\overline{B}(0, n)$.

**Main declarations**

- `PaperLib.Dynamics.lintegral_inv_prod_gramSchmidt_hkzSiegelLeftSet_lt_top`, `PaperLib.Dynamics.lintegral_inv_prod_gramSchmidt_hkzSiegelRightSet_lt_top`.
- `PaperLib.Dynamics.hkzFundDomain`, `PaperLib.Dynamics.measurableSet_hkzFundDomain`, `PaperLib.Dynamics.hkzFundDomain_subset_hkzSiegelRightSet`, `PaperLib.Dynamics.isFundamentalDomain_hkzFundDomain`.
- `PaperLib.Dynamics.measurable_encard_unimodularLattice_inter`, `PaperLib.Dynamics.measurable_encard_unimodularLattice_sdiff_zero_inter`, `PaperLib.Dynamics.lintegral_encard_unimodularLattice_closedBall_lt_top`.
- `PaperLib.Dynamics.hkzDominatingBound`, `PaperLib.Dynamics.integrable_hkzDominatingBound`, `PaperLib.Dynamics.encard_unimodularLattice_sdiff_zero_closedBall_div_le_hkzDominatingBound`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic subgroups of algebraic groups*


### Siegel's Mean Value Theorem on $X_d = \mathrm{SL}(d, \mathbb{R}) / \mathrm{SL}(d, \mathbb{Z})$

`PaperLib.Dynamics.Homogeneous.AffineLattice.SiegelMeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/SiegelMeanValue.lean) · 7 public theorems · 3 definitions · 1,328 lines

This module proves Siegel's Mean Value Theorem on $X_d = \mathrm{SL}(d, \mathbb{R}) / \mathrm{SL}(d, \mathbb{Z})$ for every dimension $d \ge 2$ strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), building on `PaperLib.Dynamics.Homogeneous.AffineLattice.SiegelRowStabilizer` and `PaperLib.Dynamics.Homogeneous.AffineLattice.SiegelHaarBound`:

1. **Weil right-coset uniqueness and $c = 1$ identification**: transfers the primitive-count measure along `PaperLib.Dynamics.rightCosetRowEquiv` to $R_d \backslash \mathrm{SL}(d, \mathbb{R})$, applies `ContRepresentation.hasRightInvariantQuotientMeasure_eq_smul`, sums over $k \in \mathbb{N}_{>0}$, and evaluates the scaling constant $c = 1$ via Dominated Convergence (using `PaperLib.Dynamics.hkzDominatingBound`) and `ZLattice.covolume.tendsto_card_div_pow'`.
2. **Siegel's Mean Value Theorem and sharp dimension witnesses**: proves `PaperLib.Dynamics.lintegral_encard_unimodularLattice_sdiff_zero`, `PaperLib.Dynamics.lintegral_encard_unimodularLattice_inter_of_zero_notMem`, `PaperLib.Dynamics.lintegral_encard_unimodularLattice_nonempty_sdiff_zero`, and `PaperLib.Dynamics.lintegral_tsum_unimodularLattice_nonzero`, together with $d = 2$ positive witnesses (`PaperLib.Dynamics.lintegral_encard_unimodularLattice_two_ball_eq`, `PaperLib.Dynamics.slQuotientProbMeasure_two_hit_halfBall_pos_and_lt_one`) and a $d = 1$ sharpness counterexample (`PaperLib.Dynamics.not_lintegral_encard_unimodularLattice_sdiff_zero_one`).

**Main declarations**

- `PaperLib.Dynamics.lintegral_encard_unimodularLattice_sdiff_zero`, `PaperLib.Dynamics.lintegral_encard_unimodularLattice_inter_of_zero_notMem`, `PaperLib.Dynamics.lintegral_encard_unimodularLattice_nonempty_sdiff_zero`, `PaperLib.Dynamics.lintegral_tsum_unimodularLattice_nonzero`.
- `PaperLib.Dynamics.lintegral_encard_unimodularLattice_two_ball_eq`, `PaperLib.Dynamics.slQuotientProbMeasure_two_hit_halfBall_pos_and_lt_one`, `PaperLib.Dynamics.not_lintegral_encard_unimodularLattice_sdiff_zero_one`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_43), *Sur quelques résultats de Siegel*


### Primitive Lattice Vectors and Row-$0$ Stabilizer Quotient

`PaperLib.Dynamics.Homogeneous.AffineLattice.SiegelRowStabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/SiegelRowStabilizer.lean) · 12 public theorems · 6 definitions · 538 lines

This module develops the primitive-vector geometry and stabilizer coset space needed for Weil's right-coset measure uniqueness in Siegel's Mean Value Theorem:

1. **Primitive integer and unimodular lattice vectors**: defines `PaperLib.Dynamics.primIntVectors`, `PaperLib.Dynamics.unimodularPrimVectorsOfMatrix`, and `PaperLib.Dynamics.unimodularPrimVectorsOfCoset` with left-$\mathrm{SL}(d, \mathbb{R})$ translation equivariance.
2. **Row-$0$ stabilizer subgroup and right-coset homeomorphism**: defines the closed subgroup `PaperLib.Dynamics.rowStabilizerSubgroup d` of matrices fixing row $0$ to $e_0$, constructs the explicit continuous-section homeomorphism `PaperLib.Dynamics.rightCosetRowEquiv` identifying $R_d \backslash \mathrm{SL}(d, \mathbb{R}) \simeq \mathbb{R}^d \setminus \{0\}$ equivariantly with `ContRepresentation.rightCosetMul`, and proves `BorelSpace` for the right-coset quotient.

**Main declarations**

- `PaperLib.Dynamics.primIntVectors`, `PaperLib.Dynamics.unimodularPrimVectorsOfMatrix`, `PaperLib.Dynamics.unimodularPrimVectorsOfCoset`, `PaperLib.Dynamics.zero_notMem_unimodularPrimVectorsOfCoset`, `PaperLib.Dynamics.unimodularPrimVectorsOfCoset_smul`.
- `PaperLib.Dynamics.rowStabilizerSubgroup`, `PaperLib.Dynamics.isClosed_rowStabilizerSubgroup`, `PaperLib.Dynamics.rightCosetRowEquiv`, `PaperLib.Dynamics.rightCosetRowEquiv_mk`, `PaperLib.Dynamics.rightCosetRowEquiv_rightCosetMul`, `PaperLib.Dynamics.borelSpace_rightCoset_rowStabilizer`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_43), *Sur quelques résultats de Siegel*


### Fubini--Polar Integrability on Siegel Tuple Sets

`PaperLib.Dynamics.Homogeneous.AffineLattice.SiegelTupleIntegrability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineLattice/SiegelTupleIntegrability.lean) · 8 public theorems · 1 definitions · 1,004 lines

This module establishes the Gram--Schmidt determinant identity and iterated Fubini--polar integrability of inverse Gram--Schmidt prefix products on the Siegel tuple domain in $(\mathbb{R}^d)^d$ under standard Lean axioms:

1. **Gram--Schmidt determinant identity**: `PaperLib.Dynamics.prod_norm_gramSchmidt_matrixCols_eq_abs_det` proves $\prod_{j=0}^{d-1} \|b_j^*(A)\| = |\det A|$ for every invertible matrix $A \in M_d(\mathbb{R})$, yielding $\prod_{j=0}^{d-1} \|b_j^*(g)\| = 1$ for $g \in \mathrm{SL}(d, \mathbb{R})$.
2. **Polar ball power integral and slice estimate**: combines `TauCeti.lintegral_eq_lintegral_toSphere_lintegral_Ioi` with an orthonormal coordinate splitting to bound the column-$t$ slice integral of $(\prod_{j=0}^t \|b_j^*\|)^{-\alpha}$ by a constant multiple of $(\prod_{j=0}^{t-1} \|b_j^*\|)^{-\alpha (d - t - 1) / (d - t)}$.
3. **Iterated Fubini integrability on Siegel tuples**: integrates backwards via `Measure.volume_preserving_piFinSuccAbove` from $t = r + 1$ to $0$ and forwards via bounded slice volume from $k = r + 1$ to $d$, proving `PaperLib.Dynamics.lintegral_inv_prod_gramSchmidt_slSiegelTupleSet_lt_top` for every $r : \mathrm{Fin}\,d$ with $r + 1 < d$.

**Main declarations**

- `PaperLib.Dynamics.slSiegelTupleSet`, `PaperLib.Dynamics.measurable_gramSchmidt_sl`, `PaperLib.Dynamics.measurableSet_slSiegelTupleSet`, `PaperLib.Dynamics.gramSchmidt_smul_fun`.
- `PaperLib.Dynamics.prod_norm_gramSchmidt_matrixCols_eq_abs_det`, `PaperLib.Dynamics.prod_norm_gramSchmidt_sl_eq_one`, `PaperLib.Dynamics.lintegral_inv_prod_gramSchmidt_slSiegelTupleSet_lt_top`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 2019](https://doi.org/10.1090/ulect/073), *Introduction to Arithmetic Groups*; [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic subgroups of algebraic groups*


### Affine Congruence Quotients, Affine Siegel Transform, and First Moment Formula

`PaperLib.Dynamics.Homogeneous.AffineSiegelTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineSiegelTransform.lean) · 22 public theorems · 11 definitions · 1,384 lines

This module develops the homogeneous dynamics of affine unimodular lattices $g(\mathbb{Z}^d + v/N)$ ($v \in \mathbb{Z}^d$, $N \in \mathbb{N}$), establishing:

1. **Affine congruence stabilizers and invariant quotient probability measures**: `Dynamics.affineCongruenceSubgroup` $\Gamma_{N, v} \le \mathrm{SL}(d, \mathbb{Z}) \le \mathrm{SL}(d, \mathbb{R})$ stabilizing $v \bmod N$, its finite relative index inside $\mathrm{SL}(d, \mathbb{Z})$ for $N \ne 0$, explicit right fundamental domains from finite right-coset tilings, the invariant quotient probability measure `Dynamics.affineQuotientMeasure` $\mu_{N, v}$, almost-everywhere lift properties, and the finite-cover averaging identity for $\mathrm{SL}(d, \mathbb{Z})$-right-invariant observables.
2. **Affine lattice counting measure and Siegel transform**: the counting measure `Dynamics.affineLatticeMeasure` on $\mathbb{R}^d \setminus \{0\}$ associated to each coset $g \Gamma_{N, v}$, its identification with `Dynamics.shiftedLatticeCount`, measurability, left $\mathrm{SL}(d, \mathbb{R})$-equivariance, and the affine Siegel transform `Dynamics.affineSiegelTransform`.
3. **$L^p$ ball-counting moments and Marklof–Strömbergsson first moment formula**: finiteness and dominated-convergence asymptotics of the $p$-th ball-counting moment for $1 \le p < d$, together with the Marklof–Strömbergsson first moment formulas `Dynamics.lintegral_affineLatticeMeasure_eq_volume` and `Dynamics.integral_affineSiegelTransform_eq` for $d \ge 2$ and $N \ne 0$.

**Main declarations**

- `Dynamics.affineCongruenceSubgroup`, `Dynamics.coe_affineCongruenceSubgroup`, `Dynamics.mem_affineCongruenceSubgroup_iff`, `Dynamics.affineCongruenceSubgroup_le_specialLinearIntSubgroup`, `Dynamics.principalCongruenceSubgroupZMod_le_affineCongruence`, `Dynamics.affineCongruenceSubgroup_finiteRelIndex`, `Dynamics.countable_affineCongruenceSubgroup`: affine congruence stabilizer $\Gamma_{N, v}$.
- `Dynamics.affineQuotientMeasure`, `Dynamics.affineQuotientMeasure_eq_quotientProbMeasure`, `Dynamics.isProbabilityMeasure_affineQuotientMeasure`, `Dynamics.smulInvariantMeasure_affineQuotientMeasure`, `Dynamics.ae_sl_of_ae_affineQuotient`, `Dynamics.lintegral_rightInvariant_affineQuotient_eq`: invariant quotient probability measure $\mu_{N, v}$ and finite-cover averaging.
- `Dynamics.affineLatticeMeasure`, `Dynamics.affineLatticeMeasure_mk_apply`, `Dynamics.affineLatticeMeasure_mk_apply_of_notMem`, `Dynamics.measurable_affineLatticeMeasure_apply`, `Dynamics.affineLatticeMeasure_smul`: affine lattice counting measure on $\mathrm{SL}(d, \mathbb{R}) / \Gamma_{N, v}$.
- `Dynamics.affineSiegelTransform`, `Dynamics.affineSiegelTransform_def`, `Dynamics.affineSiegelTransform_mk`, `Dynamics.affineSiegelTransform_indicator_eq`: affine Siegel transform.
- `Dynamics.lintegral_affineLatticeMeasure_ball_pow_lt_top`, `Dynamics.tendsto_lintegral_affineLatticeMeasure_ball_pow_div`: $L^p$ ball-moment finiteness and asymptotic volume ratio for $1 \le p < d$.
- `Dynamics.lintegral_affineLatticeMeasure_eq_volume`, `Dynamics.integral_affineSiegelTransform_eq`: Marklof–Strömbergsson first moment formula for $d \ge 2$ and $N \ne 0$.

**Literature-linked results**

- *theorem, close match* — Finite index of affine congruence subgroups, SL(d, ℝ)-invariant probability measure on the quotient, equivariance of the affine lattice counting measure, and the affine Siegel first-moment formula. (11 declarations; Siegel 1945)

**Sources**: [Siegel 1945](https://doi.org/10.2307/1969027), *A mean value theorem in geometry of numbers*; [Marklof & Strömbergsson 2010](https://doi.org/10.4007/annals.2010.172.1949), *The distribution of free path lengths in the periodic Lorentz gas and related lattice point problems*; [Veech 1998](https://doi.org/10.2307/121033), *Siegel Measures*


### Ghosh–Kelmer–Yu Variance Bound for Affine Lattice Counting

`PaperLib.Dynamics.Homogeneous.AffineSiegelVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineSiegelVariance.lean) · 2 public theorems · 3 definitions · 1,205 lines

This module establishes the linear variance bound of Ghosh–Kelmer–Yu for affine lattice counting on the congruence quotient $\mathrm{SL}(d, \mathbb{R}) / \Gamma_{N, v}$ ($d \ge 3$, $N \ne 0$): for every bounded Borel set $A \subseteq \mathbb{R}^d$ (where $\Lambda_x$ counts affine lattice points in $\mathbb{R}^d \setminus \{0\}$, i.e., in $A \setminus \{0\}$), $$\int_{\mathrm{SL}(d, \mathbb{R}) / \Gamma_{N, v}} \bigl(\Lambda_x(A) - |A|\bigr)^2 \, d\mu_{N, v}(x) \le 8 N^d |A|.$$

**Main results**

- `Dynamics.affineLatticeCount_variance_lintegral_le`: $\mathbb{R}_{\ge 0}^\infty$ Lebesgue integral form of the Ghosh–Kelmer–Yu linear variance bound for $d \ge 3$ and $N \ne 0$.
- `Dynamics.affineLatticeCount_variance_le`: Bochner integral form of the Ghosh–Kelmer–Yu linear variance bound for $d \ge 3$ and $N \ne 0$.

**Literature-linked results**

- *theorem, close match* — Ghosh-Kelmer-Yu linear variance bound (at most 8 N^d |A|) for shifted unimodular lattice-point counts on bounded Borel sets in ℝ^d (d ≥ 3). (2 declarations; Ghosh, Kelmer & Yu 2020)

**Sources**: [Ghosh, Kelmer & Yu 2020](https://doi.org/10.1093/imrn/rnaa206), *Effective Density for Inhomogeneous Quadratic Forms I: Generic Forms and Fixed Shifts*; [Rogers 1955](https://doi.org/10.1007/bf02392493), *Mean values over the space of lattices*; [Athreya & Margulis 2009](https://doi.org/10.3934/jmd.2009.3.359), *Logarithm laws for unipotent flows, I*


### Affine Special Linear Lie Group, Lattice Structure, and Torus Fiber Descent

`PaperLib.Dynamics.Homogeneous.AffineSpecialLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AffineSpecialLinear.lean) · 27 public theorems · 13 definitions · 1,492 lines

This module constructs the affine special linear group $\mathrm{ASL}_d(\mathbb{R}) = \mathrm{SL}_d(\mathbb{R}) \ltimes \mathbb{R}^d$ as a connected finite-dimensional $C^\infty$ real Lie group (via its closed block-matrix embedding into $\mathrm{GL}_{d+1}(\mathbb{R})$), proves that $\mathrm{ASL}_d(\mathbb{Z}) = \mathrm{SL}_d(\mathbb{Z}) \ltimes \mathbb{Z}^d$ is a finite-covolume measure lattice, builds the closed $\mathrm{SL}_d(\mathbb{Z})$-equivariant torus fiber embedding $\mathbb{T}^d \hookrightarrow \mathrm{ASL}_d(\mathbb{R})/\mathrm{ASL}_d(\mathbb{Z})$, and proves the closed-additive-subgroup dichotomy and finite-orbit rational-torsion descent for Zariski-dense subgroups of $\mathrm{SL}_d(\mathbb{Z})$, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Dynamics.BenoistQuint.AffineSL`
- `PaperLib.Dynamics.BenoistQuint.affineSLMatrix`
- `PaperLib.Dynamics.BenoistQuint.affineSLToGL`
- `PaperLib.Dynamics.BenoistQuint.affineSLSubgroup`
- `PaperLib.Dynamics.BenoistQuint.affineSLLieModel`
- `PaperLib.Dynamics.BenoistQuint.affineSLHomeomorphProd`
- `PaperLib.Dynamics.BenoistQuint.affineSLLinearHom`
- `PaperLib.Dynamics.BenoistQuint.affineSLIntSubgroup`
- `PaperLib.Dynamics.BenoistQuint.torusToAffineSLQuotient`

**Main results**

- `PaperLib.Dynamics.BenoistQuint.isClosed_affineSLSubgroup`
- `PaperLib.Dynamics.BenoistQuint.connectedSpace_affineSL`
- `PaperLib.Dynamics.BenoistQuint.continuous_affineSLLinearHom`
- `PaperLib.Dynamics.BenoistQuint.exists_haar_isMeasureLattice_affineSLIntSubgroup`
- `PaperLib.Dynamics.BenoistQuint.isClosedEmbedding_torusToAffineSLQuotient`
- `PaperLib.Dynamics.BenoistQuint.torusToAffineSLQuotient_smul`
- `PaperLib.Dynamics.BenoistQuint.torusToAffineSLQuotient_trans_smul`
- `PaperLib.Dynamics.BenoistQuint.mem_range_torusToAffineSLQuotient_iff`
- `PaperLib.Dynamics.BenoistQuint.eq_top_or_discrete_of_closed_zariskiDense_invariant`
- `PaperLib.Dynamics.BenoistQuint.isRationalTorusPoint_of_finite_orbit_zariskiDense`

**Literature-linked results**

- *theorem, close match* — Proves closed connected Lie group and finite-covolume lattice structure of ASL_d(Z) &lt;= ASL_d(R), closed equivariant torus fiber embedding, closed additive subgroup dichotomy, and finite-orbit rational-torsion descent under standard Lean axioms. (12 declarations; Borel & Harish-Chandra 1962; Benoist & Quint 2011)

**Sources**: [Benoist & Quint 2011](https://doi.org/10.4007/annals.2011.174.2.8), *Mesures stationnaires et fermés invariants des espaces homogènes*; [Benoist & Quint 2013](https://doi.org/10.4007/annals.2013.178.3.5), *Stationary measures and invariant subsets of homogeneous spaces (III)*; [Borel & Harish-Chandra 1962](https://doi.org/10.2307/1970210), *Arithmetic subgroups of algebraic groups*


### Algebraic Representations, $T$-Linked Measure-Class Transfer, and Abelian Algebraic Triviality

`PaperLib.Dynamics.Homogeneous.AlgRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/AlgRep.lean) · 81 public theorems · 21 definitions · 1,493 lines

Foundational measure-theoretic infrastructure for Bader–Furman algebraic representations of nonsingular group actions, measure-class transfer along $T$-linked spaces, enlargement of the linking subgroup, and abelian algebraic triviality under ergodic actions of codimension-$c$ subspaces of a real vector space.

**Main declarations**

- `PaperLib.Dynamics.Homogeneous.IsNonsingularAction`, `PaperLib.Dynamics.Homogeneous.isNonsingularAction_def`, `PaperLib.Dynamics.Homogeneous.isNonsingularAction_iff`, `PaperLib.Dynamics.Homogeneous.IsNonsingularAction.quasiMeasurePreserving`, `PaperLib.Dynamics.Homogeneous.IsNonsingularAction.of_smulInvariantMeasure`, `PaperLib.Dynamics.Homogeneous.IsNonsingularAction.congr_measure`.
- `PaperLib.Dynamics.Homogeneous.AlgRep`, `PaperLib.Dynamics.Homogeneous.AlgRep.ae_map_smul_left_right`, `PaperLib.Dynamics.Homogeneous.AlgRep.const`, `PaperLib.Dynamics.Homogeneous.AlgRep.res`, `PaperLib.Dynamics.Homogeneous.AlgRep.map`, `PaperLib.Dynamics.Homogeneous.AlgRep.ofAbsolutelyContinuous`, `PaperLib.Dynamics.Homogeneous.AlgRep.IsEssentialConst`, `PaperLib.Dynamics.Homogeneous.AlgRepHom`, `PaperLib.Dynamics.Homogeneous.AlgRepHom.id`, `PaperLib.Dynamics.Homogeneous.AlgRepHom.comp`, `PaperLib.Dynamics.Homogeneous.AlgRepHom.res`, `PaperLib.Dynamics.Homogeneous.AlgRep.IsInitial`.
- `PaperLib.Dynamics.Homogeneous.IsTLinked`, `PaperLib.Dynamics.Homogeneous.isTLinked_def`, `PaperLib.Dynamics.Homogeneous.isTLinked_iff`, `PaperLib.Dynamics.Homogeneous.IsTLinked.quasiMeasurePreserving`, `PaperLib.Dynamics.Homogeneous.IsTLinked.mono`, `PaperLib.Dynamics.Homogeneous.IsTLinked.ae_eq_transfer_unique`, `PaperLib.Dynamics.Homogeneous.IsTLinked.transfer`, `PaperLib.Dynamics.Homogeneous.IsTLinked.transferMap`, `PaperLib.Dynamics.Homogeneous.IsTLinked.exists_transfer_fun`, `PaperLib.Dynamics.Homogeneous.IsTLinked.exists_transfer`, `PaperLib.Dynamics.Homogeneous.IsTLinked.exists_transfer_unique`, `PaperLib.Dynamics.Homogeneous.IsTLinked.enlarge`, `PaperLib.Dynamics.Homogeneous.IsTLinked.transfer_res_ae_eq_transfer_enlarge`.
- `PaperLib.Dynamics.Homogeneous.IsNonsingularVAdd`, `PaperLib.Dynamics.Homogeneous.IsErgodicNonsingularVAdd`, `PaperLib.Dynamics.Homogeneous.IsErgodicNonsingularVAdd.of_ergodicVAdd`, `PaperLib.Dynamics.Homogeneous.IsErgodicNonsingularVAdd.of_submodule`, `PaperLib.Dynamics.Homogeneous.IsErgodicNonsingularVAdd.ae_eq_const_of_forall_vadd_ae_eq`, `PaperLib.Dynamics.Homogeneous.eq_zero_of_circle_character_equivariant_vadd`, `PaperLib.Dynamics.Homogeneous.eq_zero_of_codim_ergodic_circle_character_equivariant_vadd`, `PaperLib.Dynamics.Homogeneous.eq_one_and_ae_eq_const_of_hyperplane_ergodic`, `PaperLib.Dynamics.Homogeneous.eq_one_and_ae_eq_const_of_codim_ergodic`, `PaperLib.Dynamics.Homogeneous.eq_one_and_ae_eq_const_of_codim_ergodic_normed`.
- `PaperLib.Dynamics.Homogeneous.MeasEquivH`, `PaperLib.Dynamics.Homogeneous.AlgRep.twist`, `PaperLib.Dynamics.Homogeneous.AlgRep.liftNormalizer`, `PaperLib.Dynamics.Homogeneous.AlgRep.IsInitial.liftNormalizer`, `PaperLib.Dynamics.Homogeneous.AlgRep.IsInitial.liftNormalizer_toFun`, `PaperLib.Dynamics.Homogeneous.AlgRep.IsInitial.liftNormalizer_equivHom_apply_mem`, `PaperLib.Dynamics.Homogeneous.AlgRep.IsInitial.liftNormalizer_unique`.

**Literature-linked results**

- *theorem, close match* — Quasi-measure-preserving properties of nonsingular actions, functoriality of algebraic representations, and existence and uniqueness of normalizer lifts for twist-unique and admissible-initial algebraic representations. (12 declarations; Zimmer 1984)

**Sources**: [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Margulis 1991](https://doi.org/10.1007/978-3-642-51445-6), *Discrete Subgroups of Semisimple Lie Groups*


### Planar Lattice Shapes, Modular Curve Projection, and Margulis's Banana Trick

`PaperLib.Dynamics.Homogeneous.BananaTrick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/BananaTrick.lean) · 42 public theorems · 11 definitions · 1,112 lines

In Lean with standard Lean axioms, this module develops planar lattice shapes in `SL(2, ℝ) ⧸ Dynamics.specialLinearIntSubgroup 2`, their projection to the modular curve `SL(2, ℤ) \ ℍ`, and Margulis's horospherical–diagonal density criterion ("banana trick"): $\mathrm{GL}(2, \mathbb{R})$-equivariance of `gl2ToModularLattice`, intrinsic `planarLatticeShape` with basis independence and homothety characterization, continuous surjection `toModularCurve` with explicit complex coordinates, and density from forward `dilation` invariance plus the unit `sl2UpperHorocycle` segment (with sharpness witnesses).

**Main definitions**

- `Dynamics.gl2PosToSL2`, `Dynamics.gl2ToSL2`, `Dynamics.gl2ToModularLattice`: determinant normalizations of $\mathrm{GL}(2, \mathbb{R})$ into $\mathrm{SL}(2, \mathbb{R})$ and the planar modular quotient `SL(2, ℝ) ⧸ Dynamics.specialLinearIntSubgroup 2`.
- `Dynamics.basisToGL2`, `Dynamics.planarLatticeShape`, `Dynamics.mapPlanarLattice`, `Dynamics.gl2Lattice`: intrinsic shapes of discrete full-rank planar $\mathbb{Z}$-lattices and $\mathrm{GL}(2, \mathbb{R})$ pushforwards.
- `Dynamics.ModularCurveQuot`, `Dynamics.toModularCurve`: the modular curve quotient $\mathrm{SL}(2, \mathbb{Z}) \backslash \mathbb{H}$ and canonical projection from `SL(2, ℝ) ⧸ Dynamics.specialLinearIntSubgroup 2`.

**Main results**

- `Dynamics.gl2ToModularLattice_toGL`, `Dynamics.gl2ToModularLattice_mul_int`, `Dynamics.gl2ToModularLattice_pos_smul`, `Dynamics.gl2ToModularLattice_units_smul`, `Dynamics.gl2ToModularLattice_pos_mul`, `Dynamics.continuous_gl2ToSL2`, `Dynamics.continuous_gl2ToModularLattice`: continuity and $\mathrm{GL}(2, \mathbb{R})$-equivariance of the modular lattice projection.
- `Dynamics.planarLatticeShape_eq_gl2ToModularLattice_basisToGL2`, `Dynamics.planarLatticeShape_mapPlanarLattice`, `Dynamics.planarLatticeShape_gl2Lattice`, `Dynamics.planarLatticeShape_eq_mk_iff`: basis independence, linear image equivariance, and the homothety characterization of planar lattice shapes.
- `Dynamics.toModularCurve_mk`, `Dynamics.continuous_toModularCurve`, `Dynamics.surjective_toModularCurve`, `Dynamics.coe_inv_smul_I`, `Dynamics.re_inv_smul_I`, `Dynamics.im_inv_smul_I`, `Dynamics.normSq_coe_inv_smul_I`: continuity, surjectivity, and explicit complex coordinates for the modular curve projection.
- `Dynamics.dilation_conj_sl2UpperHorocycle`, `Dynamics.eq_univ_of_isClosed_dilation_smul_of_unitInterval_horocycle`, `Dynamics.dense_of_closure_dilation_smul_of_unitInterval_horocycle`, `Dynamics.dense_of_dilation_smul_mem_closure_of_unitInterval_horocycle`, `Dynamics.not_dense_image_unitInterval_sl2UpperHorocycle`, `Dynamics.exists_isClosed_nonempty_dilation_invariant_ne_univ`: Margulis's horospherical–diagonal density criterion and sharpness witnesses for both hypotheses.

**Literature-linked results**

- *theorem, close match* — Continuity and surjectivity of the modular curve projection, geodesic-horocycle conjugation identity, Margulis banana-trick density criterion for forward-dilation-invariant closures containing a unit horocycle segment, and sharpness counterexamples. (11 declarations; Einsiedler & Ward 2010)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Shah 1996](https://doi.org/10.1007/bf02837164), *Limit distributions of expanding translates of certain orbits on homogeneous spaces*


### Benoist–Quint Stiffness and Sanov Torus Orbit Dichotomy

`PaperLib.Dynamics.Homogeneous.BenoistQuintRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/BenoistQuintRigidity.lean) · 12 public theorems · 1 definitions · 1,339 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module formulates the general Benoist–Quint stationary-measure and orbit-closure stiffness pillar for Zariski-dense $\mathrm{SL}_d(\mathbb{R})$-driven random walks on finite-volume homogeneous spaces $G / \Lambda$ of connected finite-dimensional smooth real Lie groups, derives both the $\mathrm{SL}_d(\mathbb{R})/\Lambda$ homogeneous stiffness theorem and the $\mathbb{T}^d = (\mathbb{R}/\mathbb{Z})^d$ torus stiffness theorem as formal corollaries, proves base-case, sharpness, and non-vacuity results strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), and establishes the exact finite/dense orbit dichotomy for Sanov's thin subgroup on $\mathbb{T}^2$:

1. **Base, sharpness, and non-vacuity witnesses** (strictly under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`):
- `infinite_fin_addCircle`: infinitude of $\mathbb{T}^d$ for $d \ge 1$;
- `addHaarProbMeasure_singleton_fin_addCircle`: non-atomicity of Haar measure on $\mathbb{T}^d$;
- `isErgodicStationaryMeasure_dirac_of_fixed`: every Dirac mass at a $G$-fixed point is an extremal ergodic $\mu$-stationary Borel probability measure;
- `benoistQuint_lieGroup_stiffness_trivialHom`: unconditional base case of `benoistQuint_lieGroup_stiffness` for the trivial homomorphism $\rho = 1$;
- `exists_stationary_not_homogeneous_dirac_one`: sharpness witness showing ergodicity cannot be omitted from `benoistQuint_lieGroup_stiffness`;
- `isErgodicStationaryMeasure_thinSanov_dirac_zero`: sharpness witness showing $\delta_0$ on $\mathbb{T}^2$ is ergodic stationary for the symmetric 4-step Sanov walk;
- `thinSanovStationaryWalk`: non-vacuity witness for `StationaryRandomWalk` pairing the symmetric Sanov walk with normalized Haar measure on $\mathbb{T}^2$.
2. **General Benoist–Quint Lie-group stiffness pillar and corollaries**:
- `benoistQuint_lieGroup_stiffness`: stationary-measure and orbit-closure stiffness for $\rho_* \mu_0$ on $G / \Lambda$ for any connected finite-dimensional smooth real Lie group $G$, finite-covolume measure lattice $\Lambda \le G$, and continuous homomorphism $\rho : \mathrm{SL}_d(\mathbb{R}) \to G$ ($d \ge 2$);
- `benoistQuint_homogeneous_stiffness`: corollary for $G = \mathrm{SL}_d(\mathbb{R})$ and $\rho = \mathrm{id}$;
- `benoistQuint_torus_stiffness`: corollary via $G = \mathrm{ASL}_d(\mathbb{R}) = \mathrm{SL}_d(\mathbb{R}) \ltimes \mathbb{R}^d$, $\Lambda = \mathrm{ASL}_d(\mathbb{Z})$, and the closed equivariant torus fiber $\mathbb{T}^d \hookrightarrow G / \Lambda$.
3. **Sanov torus dichotomy**:
- `benoistQuint_thinSanov_torus_dichotomy`: exact finite/dense orbit dichotomy on $\mathbb{T}^2$ for `thinSanovSubgroup` and uniqueness of the non-atomic ergodic stationary Haar measure for `thinSanovStepMeasure`.

**Megatheorems (literature results taken as axioms)**

- `benoistQuint_lieGroup_stiffness` — Benoist–Quint Lie-Group Stationary-Measure and Orbit-Closure Stiffness [Benoist & Quint 2011; Benoist & Quint 2013]

**Main definitions**

- `PaperLib.Dynamics.BenoistQuint.thinSanovStationaryWalk`

**Main results**

- `PaperLib.Dynamics.BenoistQuint.infinite_fin_addCircle`
- `PaperLib.Dynamics.BenoistQuint.addHaarProbMeasure_singleton_fin_addCircle`
- `PaperLib.Dynamics.BenoistQuint.isErgodicStationaryMeasure_dirac_of_fixed`
- `PaperLib.Dynamics.BenoistQuint.benoistQuint_lieGroup_stiffness_trivialHom`
- `PaperLib.Dynamics.BenoistQuint.exists_stationary_not_homogeneous_dirac_one`
- `PaperLib.Dynamics.BenoistQuint.isErgodicStationaryMeasure_thinSanov_dirac_zero`
- `PaperLib.Dynamics.BenoistQuint.dirac_zero_ne_addHaarProbMeasure_torus`
- `PaperLib.Dynamics.BenoistQuint.stepMeasure_thinSanovStationaryWalk`
- `PaperLib.Dynamics.BenoistQuint.stationaryMeasure_thinSanovStationaryWalk`
- `PaperLib.Dynamics.BenoistQuint.benoistQuint_lieGroup_stiffness`
- `PaperLib.Dynamics.BenoistQuint.benoistQuint_homogeneous_stiffness`
- `PaperLib.Dynamics.BenoistQuint.benoistQuint_torus_stiffness`
- `PaperLib.Dynamics.BenoistQuint.benoistQuint_thinSanov_torus_dichotomy`

**Literature-linked results**

- *theorem, exact match* — Axiomatized megatheorem stating Benoist–Quint stationary-measure and orbit-closure stiffness for SL_d(R)-driven Zariski-dense compactly supported random walks on finite-volume quotients G/Lambda of connected finite-dimensional smooth real Lie groups. (1 declaration; Benoist & Quint 2011; Benoist & Quint 2013)
- *theorem, exact match* — Derived as a formal corollary of benoistQuint_lieGroup_stiffness for G = SL_d(R) and rho = id. (1 declaration; Benoist & Quint 2011; Benoist & Quint 2013)
- *theorem, exact match* — Derived as a formal corollary of benoistQuint_lieGroup_stiffness via the affine special linear group ASL_d(R)/ASL_d(Z) and its closed equivariant torus fiber T^d. (1 declaration; Benoist & Quint 2011; Benoist & Quint 2013)
- *theorem, close match* — Standard-axioms base case (trivial homomorphism), ergodicity and non-atomicity sharpness witnesses, torus infinitude and Haar non-atomicity, and the exact finite/dense orbit dichotomy and Haar uniqueness for Sanov's thin subgroup on T^2. (10 declarations; Benoist & Quint 2011; Benoist & Quint 2016)

**Sources**: [Benoist & Quint 2011](https://doi.org/10.4007/annals.2011.174.2.8), *Mesures stationnaires et fermés invariants des espaces homogènes*; [Benoist & Quint 2013](https://doi.org/10.4007/annals.2013.178.3.5), *Stationary measures and invariant subsets of homogeneous spaces (III)*; [Benoist & Quint 2016](https://doi.org/10.1007/978-3-319-47721-3), *Random Walks on Reductive Groups*


### Circle Smooth Volume-Density Benchmark and $\mathrm{SL}_3(\mathbb{Z})$ Zimmer Witness

`PaperLib.Dynamics.Homogeneous.CircleVolumeDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/CircleVolumeDensity.lean) · 3 public theorems · 1 definitions · 223 lines

This module provides concrete positive and negative benchmarks under standard Lean axioms for `PaperLib.Dynamics.Zimmer.HasSmoothPositiveVolumeDensity` on $S^1 = \mathbb{R}/\mathbb{Z}$, together with a compiled non-degenerate joint-hypothesis witness on $S^1 = \mathbb{R}/\mathbb{Z}$ for $\mathrm{SL}_3(\mathbb{Z})$ acting by volume-preserving $C^2$ diffeomorphisms below the Zimmer dimension cutoffs.

**Main definitions**

- `PaperLib.Dynamics.Zimmer.addCircleSmoothVolumeForm`

**Main results**

- `PaperLib.Dynamics.Zimmer.not_hasSmoothPositiveVolumeDensity_dirac`
- `PaperLib.Dynamics.Zimmer.hasSmoothPositiveVolumeDensity_addCircle`

**Sources**: [Brown, Fisher & Hurtado 2020](https://doi.org/10.1007/s00222-020-00962-x), *Zimmer's conjecture for actions of SL(m, Z)*


### Left Coset Quotients and Twisted Furstenberg Bundles

`PaperLib.Dynamics.Homogeneous.FurstenbergBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/FurstenbergBundle.lean) · 28 public theorems · 12 definitions · 835 lines

This module provides the topological, compactness, and Borel-measurability foundations for left coset quotients `Γ₁ \ G` and twisted Furstenberg bundles `Γ₁ \ (G × X)` over general topological groups:

1. **Left coset space `LeftCosetSpace Γ₁ = Γ₁ \ G`**: equipped with its continuous right `G`-action `leftCosetMulRight`, homeomorphism `leftCosetHomeomorphQuotientGroup` to `G ⧸ Γ₁` via inversion, `T2`, locally compact, second-countable topology, and a global Borel section `exists_measurable_section_leftCosetMk` for discrete subgroups of second-countable topological groups.
2. **Twisted Furstenberg bundle `FurstenbergBundle X φ = Γ₁ \ (G × X)`**: associated to a group homomorphism `φ : Γ₁ →* H` and a continuous `H`-action on `X`, equipped with its continuous projection `furstenbergProj φ : FurstenbergBundle X φ → LeftCosetSpace Γ₁`, continuous right `G`-action `furstenbergMulRight φ`, `T2`/locally-compact/second-countable topology, compactness of preimages of compact base sets (`isCompact_preimage_furstenbergProj`), and Borel measurability descent along the quotient map (`measurable_of_comp_furstenbergMk`).

**Main definitions**

- `PaperLib.Dynamics.Homogeneous.LeftCosetSpace`
- `PaperLib.Dynamics.Homogeneous.leftCosetMk`
- `PaperLib.Dynamics.Homogeneous.leftCosetMulRight`
- `PaperLib.Dynamics.Homogeneous.leftCosetHomeomorphQuotientGroup`
- `PaperLib.Dynamics.Homogeneous.FurstenbergBundle`
- `PaperLib.Dynamics.Homogeneous.furstenbergMk`
- `PaperLib.Dynamics.Homogeneous.furstenbergProj`
- `PaperLib.Dynamics.Homogeneous.furstenbergMulRight`

**Main results**

- `PaperLib.Dynamics.Homogeneous.isOpenQuotientMap_leftCosetMk`
- `PaperLib.Dynamics.Homogeneous.continuous_leftCosetMulRight`
- `PaperLib.Dynamics.Homogeneous.t2Space_leftCosetSpace`
- `PaperLib.Dynamics.Homogeneous.exists_measurable_section_leftCosetMk`
- `PaperLib.Dynamics.Homogeneous.isOpenQuotientMap_furstenbergMk`
- `PaperLib.Dynamics.Homogeneous.continuous_furstenbergMulRight`
- `PaperLib.Dynamics.Homogeneous.t2Space_furstenbergBundle`
- `PaperLib.Dynamics.Homogeneous.isCompact_preimage_furstenbergProj`
- `PaperLib.Dynamics.Homogeneous.measurable_of_comp_furstenbergMk`

**Sources**: [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Bekka & Mayer 2000](https://doi.org/10.1017/cbo9780511758898), *Ergodic Theory and Topological Dynamics of Group Actions on Homogeneous Spaces*; [Furstenberg 1973](https://doi.org/10.1090/pspum/026/0352328), *Boundary theory and stochastic processes on homogeneous spaces*; [Furstenberg 1963](https://doi.org/10.2307/1970220), *A Poisson Formula for Semi-Simple Lie Groups*


### Horocycle Flows on $\mathrm{SL}(2, \mathbb{R}) / \Gamma$: Ergodicity and Zero Entropy

`PaperLib.Dynamics.Homogeneous.HorocycleEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/HorocycleEntropy.lean) · 30 public theorems · 4 definitions · 1,409 lines

Under standard Lean axioms, homogeneous dynamics for the upper and lower horocycle flows on left-coset quotients $\mathrm{SL}(2, \mathbb{R}) / \Gamma$:

1. Lower horocycle subgroup `Dynamics.sl2LowerHorocycleSubgroup` and Weyl element `Dynamics.sl2WeylElement` $\in \mathrm{SL}(2, \mathbb{Z})$ intertwining $u^+(s)$, $u^-(s)$, and $g_t$.
2. Unconditional Mautner ergodicity of `sl2LowerHorocycleSubgroup` and `sl2UpperHorocycleSubgroup` for any $\mathrm{SL}(2, \mathbb{R})$-ergodic Borel probability measure and for `QuotientGroup.quotientProbMeasure` on any measure lattice $\Gamma$.
3. Quadratic conjugation shear bound under `Matrix.Norms.Elementwise`, zero Kolmogorov–Sinai entropy (`kolmogorovSinaiEntropy_sl2LowerHorocycle_eq_zero`, `kolmogorovSinaiEntropy_sl2UpperHorocycle_eq_zero`), and zero topological entropy (`akmEntropy_sl2LowerHorocycle_eq_zero`, `akmEntropy_sl2UpperHorocycle_eq_zero`).
4. Concrete Dirac and non-Dirac two-point witnesses on $\mathrm{SL}(2, \mathbb{R}) / \mathrm{SL}(2, \mathbb{Z})$.

**Public declarations** (extracted from source; the module docstring lists none)

`sl2LowerHorocycle_add`, `sl2LowerHorocycleHom`, `sl2LowerHorocycleSubgroup`, `sl2LowerHorocycleSubgroup_def`, `mem_sl2LowerHorocycleSubgroup_iff`, `sl2WeylElement`, `sl2WeylElement_sq`, `sl2WeylElement_mem_specialLinearIntSubgroup`, `sl2WeylElement_conj_sl2UpperHorocycle`, `sl2WeylElement_conj_sl2LowerHorocycle`, `sl2WeylElement_conj_sl2Geodesic`, `ergodicSMul_sl2LowerHorocycleSubgroup_of_ergodicSMul`, `ergodicSMul_sl2UpperHorocycleSubgroup_of_ergodicSMul`, `ergodicSMul_sl2LowerHorocycleSubgroup_quotientProbMeasure`, `ergodicSMul_sl2UpperHorocycleSubgroup_quotientProbMeasure`, `norm_sl2LowerHorocycle_conj_sub_one_le`, `norm_sl2UpperHorocycle_conj_sub_one_le`, `kolmogorovSinaiEntropy_sl2LowerHorocycle_eq_zero`, `kolmogorovSinaiEntropy_sl2UpperHorocycle_eq_zero`, `akmEntropy_sl2LowerHorocycle_eq_zero`, `akmEntropy_sl2UpperHorocycle_eq_zero`, `sl2LowerHorocycle_one_mem_specialLinearIntSubgroup`, `kolmogorovSinaiEntropy_sl2LowerHorocycle_one_dirac_eq_zero`, `exists_nontrivial_twoPoint_kolmogorovSinaiEntropy_sl2LowerHorocycle_eq_zero`

**Literature-linked results**

- *theorem, close match* — Weyl conjugation identities, Mautner ergodicity of upper and lower horocycle flows on SL(2, ℝ)/Γ, and vanishing of both Kolmogorov-Sinai and Adler-Konheim-McAndrew topological entropy. (15 declarations; Einsiedler & Ward 2010)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Bekka & Mayer 2000](https://doi.org/10.1017/cbo9780511758898), *Ergodic Theory and Topological Dynamics of Group Actions on Homogeneous Spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*


### Mautner's Phenomenon, Moore's Ergodicity Criterion, and Howe–Moore Mixing

`PaperLib.Dynamics.Homogeneous.Mautner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/Mautner.lean) · 72 public theorems · 10 definitions · 1,096 lines

Mautner's horospherical propagation phenomenon, planar $\mathrm{SL}(2, \mathbb{R})$ geodesic–horocycle and single-horocycle invariance propagation, vanishing at infinity of unitary matrix coefficients, Moore's subgroup ergodicity criterion, and Howe–Moore strong mixing on probability spaces.

**Main declarations**

- `Dynamics.forwardHorosphericalSubgroup`, `Dynamics.backwardHorosphericalSubgroup`, `Dynamics.mautnerSubgroup`, `ContRepresentation.HasC0MatrixCoeffs`, `ContRepresentation.HasHoweMooreProperty`, `Dynamics.closure_range_sl2Horocycles_eq_top`.
- `Dynamics.sl2Geodesic_zero`, `Dynamics.sl2Geodesic_add`, `Dynamics.sl2UpperHorocycle_add`, `Dynamics.sl2UpperHorocycle_inv`, `Dynamics.continuous_sl2UpperHorocycle`.
- `ContRepresentation.IsUnitary.apply_eq_self_of_mem_mautnerSubgroup_of_smul`, `ContRepresentation.IsUnitary.mautnerClosure_le_stabilizerSubgroup`, `Dynamics.sl2_apply_eq_self_of_sl2Geodesic_smul`, `Dynamics.sl2_apply_eq_self_of_forall_sl2UpperHorocycle_eq`, `Dynamics.sl2_apply_eq_self_of_forall_sl2LowerHorocycle_eq`, `Dynamics.sl2_apply_eq_self_of_tendsto_weak_sl2Geodesic_atTop`, `Dynamics.sl2_apply_eq_self_of_tendsto_weak_sl2Geodesic_atBot`.
- `ContRepresentation.HasHoweMooreProperty.hasC0MatrixCoeffs_koopmanMeanZeroRep`, `ContRepresentation.HasC0MatrixCoeffs.ergodicSMul_subgroup`, `ContRepresentation.HasC0MatrixCoeffs.eq_one_and_ae_eq_const_of_isKoopmanEigenfunction`, `ContRepresentation.HasC0MatrixCoeffs.isStronglyMixing_smul`, `ContRepresentation.hasHoweMooreProperty_of_compactSpace`, `ContRepresentation.not_hasHoweMooreProperty_multiplicative_real`, `ContRepresentation.not_hasC0MatrixCoeffs_trivial_multiplicative_real`, `ContRepresentation.exists_nontrivial_hasHoweMooreProperty`.

**Literature-linked results**

- *theorem, close match* — Mautner subgroup inclusion and closedness, C_0 matrix coefficient decay on mean-zero Koopman representations, Moore's ergodicity criterion for non-precompact subgroups, Howe-Moore strong mixing, and non-abelian sharpness witness. (14 declarations; Howe & Moore 1979)

**Sources**: [Bekka & Mayer 2000](https://doi.org/10.1017/cbo9780511758898), *Ergodic Theory and Topological Dynamics of Group Actions on Homogeneous Spaces*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*; [Mautner 1957](https://doi.org/10.2307/1970054), *Geodesic Flows on Symmetric Riemann Spaces*; [Howe & Moore 1979](https://doi.org/10.1016/0022-1236(79)90078-8), *Asymptotic properties of unitary representations*; [Moore 1966](https://doi.org/10.2307/2373052), *Ergodicity of Flows on Homogeneous Spaces*


### The Real Heisenberg Nilmanifold, Central Circle Fibration, and Auslander–Green–Hahn Dichotomy

`PaperLib.Dynamics.Homogeneous.Nilmanifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/Nilmanifold.lean) · 59 public theorems · 13 definitions · 1,212 lines

Constructs the compact Heisenberg nilmanifold $M_{\mathrm{H}} = H(\mathbb{R})/\Gamma_{\mathrm{H}}$, its bi-invariant Haar measure and covolume-$1$ probability measure via the Malcev cube, its central circle fibration over $(\mathbb{R}/\mathbb{Z})^2$, and the Auslander–Green–Hahn five-way dichotomy.

**Main declarations**

- `TauCeti.HeisenbergGroup.intSubgroup`, `TauCeti.HeisenbergGroup.haarMeasure`, `TauCeti.HeisenbergGroup.HeisenbergNilmanifold`, `TauCeti.HeisenbergGroup.malcevCube`, `TauCeti.HeisenbergGroup.nilmanifoldMeasure`, `TauCeti.HeisenbergGroup.centralShift`, `TauCeti.HeisenbergGroup.projTorus`, `TauCeti.HeisenbergGroup.auslander_green_hahn_tfae`.

**Literature-linked results**

- *theorem, close match* — Closedness and Malcev-cube realization of the Heisenberg nilmanifold measure, strict and unique ergodicity and orbit density for the non-resonant (sqrt(2), sqrt(3)) translation, and resonant failure witnesses. (14 declarations; Auslander, Green & Hahn 1963)

**Sources**: [Auslander, Green & Hahn 1963](https://doi.org/10.1515/9781400882021), *Flows on Homogeneous Spaces*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*


### Handel–Kitchens Zero Entropy on One-Point Compactifications of $\mathrm{SL}(2, \mathbb{R})/\Gamma$

`PaperLib.Dynamics.Homogeneous.OnePointHorocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/OnePointHorocycle.lean) · 12 public theorems · 1 definitions · 394 lines

Continuous extension of left translations by $\mathrm{SL}(2, \mathbb{R})$ on $\mathrm{SL}(2, \mathbb{R}) / \Gamma$ to the Alexandroff one-point compactification `OnePoint (SL(2, ℝ) ⧸ Γ)` fixing `OnePoint.infty`, and pure-proofs under standard Lean axioms of zero Kolmogorov–Sinai entropy and zero Adler–Konheim–McAndrew topological entropy for the extended upper and lower horocycle maps for every closed subgroup $\Gamma \le \mathrm{SL}(2, \mathbb{R})$.

**Main declarations**

- `Dynamics.onePointSl2Action`, `Dynamics.onePointSl2Action_def`, `Dynamics.onePointSl2Action_some`, `Dynamics.onePointSl2Action_infty`, `Dynamics.continuous_onePointSl2Action`, `Dynamics.onePointSl2Action_one`, `Dynamics.onePointSl2Action_mul`.
- `Dynamics.kolmogorovSinaiEntropy_onePointSl2LowerHorocycle_eq_zero`, `Dynamics.kolmogorovSinaiEntropy_onePointSl2UpperHorocycle_eq_zero`.
- `Dynamics.akmEntropy_onePointSl2LowerHorocycle_eq_zero`, `Dynamics.akmEntropy_onePointSl2UpperHorocycle_eq_zero`.
- `Dynamics.akmEntropy_onePointSl2LowerHorocycle_modular_eq_zero`, `Dynamics.exists_nontrivial_mixed_onePointSl2LowerHorocycle_entropy_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Continuity and group-action laws on the one-point compactification and vanishing of Kolmogorov-Sinai and Adler-Konheim-McAndrew topological entropy for extended upper and lower horocycle maps. (9 declarations; Handel, Kitchens & Rudolph 1995)

**Sources**: [Handel, Kitchens & Rudolph 1995](https://doi.org/10.1007/bf02761650), *Metrics and entropy for non-compact spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; Munkres 2000, *Topology*


### Invariant Quotient Measures, Unfolding Integration, and Koopman Unitary Representations

`PaperLib.Dynamics.Homogeneous.QuotientMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/QuotientMeasure.lean) · 68 public theorems · 10 definitions · 996 lines

Flags: 1 formalization caveat

Foundations of homogeneous dynamics on left-coset spaces `G ⧸ Γ` of measurable and topological groups modulo countable subgroups on the canonical quotient `σ`-algebra: quotient and normalized probability measures, coset automorphization, fundamental-domain independence, left `G`-invariance, open positivity, full support, left `G`-ergodicity, Tonelli–Siegel and Bochner unfolding integration (with automatic `AEStronglyMeasurable` descent and a.e. coset norm summability), unitary Koopman representations, strong continuity, `MeasureTheory.meanZeroLp`, subgroup ergodicity criteria, and `[Nontrivial]` witnesses on `Multiplicative ℝ ⧸ intMulSubgroup`.

**Main declarations**

- `QuotientGroup.quotientMeasure`, `QuotientGroup.quotientProbMeasure`, `QuotientGroup.automorphize_mk_eq_tsum_mul`, `QuotientGroup.quotientMeasure_eq`, `QuotientGroup.quotientMeasure_univ_eq_covolume`, `QuotientGroup.quotientProbMeasure_eq`, `QuotientGroup.smulInvariantMeasure_quotientMeasure`, `QuotientGroup.smulInvariantMeasure_quotientProbMeasure`, `QuotientGroup.isProbabilityMeasure_quotientProbMeasure`, `QuotientGroup.isOpenPosMeasure_quotientMeasure`, `QuotientGroup.support_quotientMeasure_eq_univ`, `QuotientGroup.isOpenPosMeasure_quotientProbMeasure`, `QuotientGroup.support_quotientProbMeasure_eq_univ`, `QuotientGroup.ergodicSMul_quotientMeasure`, `QuotientGroup.ergodicSMul_quotientProbMeasure`.
- `QuotientGroup.lintegral_automorphize`, `QuotientGroup.lintegral_automorphize_prob`, `QuotientGroup.aestronglyMeasurable_automorphize`, `QuotientGroup.ae_summable_norm_translate`, `QuotientGroup.ae_summable_translate`, `QuotientGroup.integrable_automorphize`, `QuotientGroup.norm_automorphize_le`, `QuotientGroup.integral_automorphize`, `QuotientGroup.integrable_automorphize_prob`, `QuotientGroup.integral_automorphize_prob`.
- `MeasureTheory.koopmanRep`, `MeasureTheory.isUnitary_koopmanRep`, `MeasureTheory.continuous_koopmanRep_apply`, `MeasureTheory.isJointlyContinuous_koopmanRep`, `MeasureTheory.meanZeroLp`, `MeasureTheory.koopmanMeanZeroRep`, `MeasureTheory.ae_eq_const_of_mem_invariants_koopmanRep`, `MeasureTheory.ergodicSMul_subgroup_tfae`, `MeasureTheory.ergodicSMul_subgroup_iff_forall_ae_eq_const`, `MeasureTheory.ergodicSMul_subgroup_iff_invariants_meanZeroLp_eq_bot`, `QuotientGroup.intMulSubgroup`, `QuotientGroup.mulRealUnitQuotientProb`, `QuotientGroup.ergodicSMul_top_mulRealUnitQuotientProb`, `QuotientGroup.not_ergodicSMul_bot_mulRealUnitQuotientProb`, `MeasureTheory.exists_nontrivial_mem_meanZeroLp_and_not`.

**Literature-linked results**

- *theorem, close match* — Covolume normalization and fundamental-domain independence of quotient measures, coset automorphization, unitarity of the mean-zero Koopman representation, and equivalent L^2 spectral characterizations of subgroup ergodicity. (12 declarations; Bekka & Mayer 2000)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Bekka & Mayer 2000](https://doi.org/10.1017/cbo9780511758898), *Ergodic Theory and Topological Dynamics of Group Actions on Homogeneous Spaces*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### Ratner's Measure Classification, Shah's Equidistribution, and Orbit-Closure Rigidity

`PaperLib.Dynamics.Homogeneous.RatnerRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/RatnerRigidity.lean) · 10 public theorems · 0 definitions · 1,401 lines

Flags: **2 megatheorems** (stated, not proved) · 3 results depend on megatheorems

This pillar module declares Ratner's Measure Classification Theorem and Shah's Multi-Parameter Unipotent Product Equidistribution Theorem on homogeneous spaces $G / \Gamma$ of connected finite-dimensional real Lie groups, deduces Ratner's Topological Orbit-Closure Theorem and its standard `@[megatheorem_corollary]` consequences from them, and proves unconditional base cases, joint-hypothesis non-vacuity, and hypothesis-sharpness theorems under standard Lean axioms:

1. **Ratner's Measure Classification Theorem** (`PaperLib.Dynamics.ratner_measureClassification`; Ratner 1991, *Ann. of Math.* 134, 545–607, Thm. 1): on any coset space $G / \Gamma$ modulo a discrete subgroup $\Gamma \le G$, every Borel probability measure ergodic under an $\mathrm{Ad}$-unipotent-generated subgroup $U \le G$ is the pushforward along `homogeneousOrbitMap` of an $L$-invariant Borel probability measure on a closed orbit $L \cdot g\Gamma$ with $U \le L$ and $\mathrm{supp}(\nu) = L \cdot g\Gamma$.
2. **Shah's Multi-Parameter Unipotent Product Equidistribution Theorem** (`PaperLib.Dynamics.shah_unipotentProductEquidistribution`; Shah 1994, *Duke Math. J.* 75, 711–732, Section 1; generalizing Ratner 1991, *Duke Math. J.* 63, 235–280, Thms. A and B): when $\Gamma \le G$ is a finite-covolume measure lattice and $\varphi_0, \dots, \varphi_{k-1} : \mathbb{R} \to G$ are continuous $\mathrm{Ad}$-unipotent one-parameter subgroups generating $U \le G$, for every $x \in G / \Gamma$ there exist a closed connected subgroup $L \le G$ and a $U$-ergodic, $L$-invariant Borel probability measure $\nu$ with $\overline{U \cdot x} = L \cdot x$ to which the $k$-dimensional box averages of $\psi(\varphi_0(t_0) \cdots \varphi_{k-1}(t_{k-1}) \cdot x)$ converge as $T \to +\infty$ for every bounded continuous observable $\psi \in C_b(G / \Gamma, \mathbb{R})$.
3. **Ratner's Topological Orbit-Closure Theorem** (`PaperLib.Dynamics.ratner_orbitClosure`; Ratner 1991, *Duke Math. J.* 63, 235–280, Thm. A): proved as a `@[megatheorem_corollary]` from `PaperLib.Dynamics.shah_unipotentProductEquidistribution` via Portmanteau zero complement mass, Baire category orbit-inclusion descent, and ascending-chain maximality in the Lie subalgebra lattice of `G`.
4. **Standard corollaries**: homogeneity and `IsRatnerMeasureRigid` / `IsRatnerOrbitClosureRigid` bridges, $L$-invariance and support extraction, homogeneous-measure upgrade of orbit-closure measures via `homogeneousOrbitHomeomorphOfIsClosed`, cocompact stabilizer descent on compact quotients, the maximal-subgroup Hedlund/Oppenheim orbit-closure dichotomy, orbit density in the absence of proper closed invariant-measure orbits, and full $G$-invariance of ergodic measures in the absence of proper closed homogeneous orbits.
5. **Unconditional base cases, joint non-vacuity, and sharpness (standard Lean axioms)**: unconditional verification of all hypotheses and conclusions on the nontrivial circle quotient `Multiplicative ℝ ⧸ QuotientGroup.intMulSubgroup` for `U = ⊤`, trivial-tuple equidistribution base case for arbitrary `k : ℕ`, infinite-covolume sharpness for Shah equidistribution, sharpness showing `IsAdUnipotentOneParamGenerated` cannot be weakened to `IsAdUnipotentGenerated` in `ratner_orbitClosure`, and sharpness showing `ErgodicSMul` cannot be dropped in `ratner_measureClassification`.

**Megatheorems (literature results taken as axioms)**

- `ratner_measureClassification` — Ratner's Measure Classification Theorem [Ratner 1991]
- `shah_unipotentProductEquidistribution` — Shah's Multi-Parameter Unipotent Product Equidistribution Theorem [Shah 1994]

**Main results**

- `PaperLib.Dynamics.ratner_measureClassification`: canonical `megatheorem` for Ratner's measure classification theorem.
- `PaperLib.Dynamics.shah_unipotentProductEquidistribution`: canonical `megatheorem` for Shah's multi-parameter unipotent product equidistribution theorem.
- `PaperLib.Dynamics.ratner_orbitClosure`: `@[megatheorem_corollary]` deducing Ratner's topological orbit-closure theorem from `PaperLib.Dynamics.shah_unipotentProductEquidistribution`.
- `PaperLib.Dynamics.support_eq_orbit_of_smulInvariantMeasure_of_compl_eq_zero`: proved support characterization $\mathrm{supp}(\nu) = L \cdot x$ for $L$-invariant probability measures giving zero mass to $(L \cdot x)^c$ when $L \cdot x$ is closed.
- `PaperLib.Dynamics.smulInvariantMeasure_and_support_eq_orbit_of_ergodic_adUnipotent`: standalone `@[megatheorem_corollary]` extracting the closed subgroup `L ≥ U`, closed orbit `L • gΓ = ν.support`, and `L`-invariance of any `U`-ergodic probability measure `ν`.
- `PaperLib.Dynamics.ratner_measure_and_orbitClosure_corollaries`: cohesive `@[megatheorem_corollary]` exporting homogeneity, `IsRatnerMeasureRigid` (discrete and measure-lattice versions), automatic `G`-invariance in the absence of proper closed homogeneous orbits, `IsRatnerOrbitClosureRigid`, homogeneous-measure upgrade of orbit closures, cocompact stabilizer descent, the maximal-subgroup orbit-closure dichotomy, and the orbit-density criterion.
- `PaperLib.Dynamics.ratner_measureClassification_circle_top`, `PaperLib.Dynamics.ratner_orbitClosure_circle_top`, `PaperLib.Dynamics.shah_unipotentProductEquidistribution_trivial`: unconditional base cases and joint-hypothesis non-vacuity theorems under standard Lean axioms.
- `PaperLib.Dynamics.not_ratner_orbitClosure_of_not_oneParamGenerated`, `PaperLib.Dynamics.not_ratner_measureClassification_of_not_ergodic`, `PaperLib.Dynamics.not_shah_unipotentProductEquidistribution_of_infiniteCovolume`: unconditional hypothesis-sharpness theorems under standard Lean axioms.

**Sources**: [Ratner 1991](https://doi.org/10.2307/2944357), *On Raghunathan's Measure Conjecture*; [Shah 1994](https://doi.org/10.1215/s0012-7094-94-07521-2), *Limit distributions of polynomial trajectories on homogeneous spaces*; [Ratner 1991](https://doi.org/10.1215/s0012-7094-91-06311-8), *Raghunathan's topological conjecture and distributions of unipotent flows*; [Bekka & Mayer 2000](https://doi.org/10.1017/cbo9780511758898), *Ergodic Theory and Topological Dynamics of Group Actions on Homogeneous Spaces*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### Uniqueness of $\mathrm{SL}(d, \mathbb{R})$-Invariant Measures

`PaperLib.Dynamics.Homogeneous.SLInvariantMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SLInvariantMeasure.lean) · 9 public theorems · 11 definitions · 1,146 lines

This module proves uniqueness up to a nonnegative scalar multiple for $\mathrm{SL}(d, \mathbb{R})$-invariant locally finite Borel measures on $\mathbb{R}^d \setminus \{0\}$ ($d \ge 2$) and on the open set of linearly independent pairs in $\mathbb{R}^d \times \mathbb{R}^d$ ($d \ge 3$), using standard Lean axioms and uniqueness of left Haar measure on explicit simply transitive open charts.

**Main declarations**

- `Dynamics.map_mulVec_volume`, `Dynamics.map_mulVec_prod_volume`: $\mathrm{SL}(d, \mathbb{R})$-invariance of Lebesgue measure on $\mathbb{R}^d$ and $\mathbb{R}^d \times \mathbb{R}^d$.
- `Dynamics.slInvariant_measure_eq_smul_volume_punctured`: every locally finite $\mathrm{SL}(d, \mathbb{R})$-invariant Borel measure on $\mathbb{R}^d$ ($d \ge 2$) giving measure zero to $\{0\}$ is a nonnegative scalar multiple of Lebesgue measure.
- `Dynamics.indepPairSet`, `Dynamics.indepPairSet_def`, `Dynamics.mem_indepPairSet_iff`, `Dynamics.linearIndependent_pair_iff_exists_minor_ne_zero`, `Dynamics.isOpen_indepPairSet`, `Dynamics.volume_compl_indepPairSet_eq_zero`: the open set of linearly independent pairs in $\mathbb{R}^d \times \mathbb{R}^d$ and its null complement for $d \ge 2$.
- `Dynamics.slInvariant_measure_eq_smul_volume_indepPairs`: every locally finite $\mathrm{SL}(d, \mathbb{R})$-invariant Borel measure on $\mathbb{R}^d \times \mathbb{R}^d$ ($d \ge 3$) supported on linearly independent pairs is a nonnegative scalar multiple of product Lebesgue measure.

**Literature-linked results**

- *theorem, close match* — SL(d, ℝ)-invariance of Lebesgue measure and uniqueness up to nonnegative scalar multiples for locally finite SL(d, ℝ)-invariant Borel measures on ℝ^d \ {0} (d ≥ 2) and on linearly independent pairs in ℝ^d × ℝ^d (d ≥ 3). (7 declarations; Rogers 1955)

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Rogers 1955](https://doi.org/10.1007/bf02392493), *Mean values over the space of lattices*


### Unimodularity and Parabolic–Unipotent Haar Decomposition on $\mathrm{SL}(d, \mathbb{R})$

`PaperLib.Dynamics.Homogeneous.SLParabolicHaar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SLParabolicHaar.lean) · 39 public theorems · 9 definitions · 842 lines

This module develops unimodularity of $\mathrm{SL}(d, \mathbb{R})$ and the parabolic–unipotent Haar measure decomposition on the big Bruhat open cell of $\mathrm{SL}(m + n, \mathbb{R})$ under standard Lean axioms.

**Main declarations**

- `Dynamics.commutator_slReal_eq_top`: for $d \ge 2$, $\mathrm{SL}(d, \mathbb{R})$ is a perfect group ($[\mathrm{SL}(d, \mathbb{R}), \mathrm{SL}(d, \mathbb{R})] = \mathrm{SL}(d, \mathbb{R})$).
- `Dynamics.isMulRightInvariant_haar_slReal`, `Dynamics.isInvInvariant_haar_slReal`: every left Haar measure on $\mathrm{SL}(d, \mathbb{R})$ is right-invariant and inversion-invariant.
- `Dynamics.blockLowerParabolic`, `Dynamics.blockLowerParabolicAlpha`, `Dynamics.blockLowerParabolicBeta`, `Dynamics.blockLowerParabolicGamma`: the closed block lower-triangular parabolic subgroup $P_{m, n} \le \mathrm{SL}(m + n, \mathbb{R})$ and its block extractors.
- `Dynamics.blockUpperUnipotent`: the upper block-unipotent embedding $\vartheta \mapsto \begin{pmatrix} I_m & \vartheta \\ 0 & I_n \end{pmatrix}$ into $\mathrm{SL}(m + n, \mathbb{R})$.
- `Dynamics.bruhatOpenCell`, `Dynamics.parabolicUnipotentMap`, `Dynamics.parabolicUnipotentHomeomorph`, `Dynamics.isOpenEmbedding_parabolicUnipotentMap`: the open Bruhat cell $\{g \in \mathrm{SL}(m + n, \mathbb{R}) \mid \det g_{11} \ne 0\}$ and its explicit homeomorphism with $P_{m, n} \times \mathbb{R}^{m \times n}$.
- `Dynamics.parabolicUnipotent_haar_decomp`, `Dynamics.ae_parabolic_unipotent_of_ae_sl`: product-measure decomposition of Haar measure on the Bruhat cell via Haar uniqueness and Fubini pullback of almost-everywhere properties.

**Literature-linked results**

- *theorem, close match* — Perfectness and unimodularity of SL(d, ℝ) (d ≥ 2), open embedding of the parabolic-unipotent product onto the big Bruhat cell, and explicit Haar measure factorization with full-measure almost-everywhere descent. (10 declarations; Knapp 1996)

**Sources**: [Knapp 1996](https://doi.org/10.1007/978-1-4757-2453-0), *Lie Groups Beyond an Introduction*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### $\mathrm{SL}_n(\mathbb{Z})$ Torus Faithfulness and Sanov Torus Orbits

`PaperLib.Dynamics.Homogeneous.SanovTorusAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SanovTorusAction.lean) · 17 public theorems · 4 definitions · 438 lines

This module develops the torus action of $\mathrm{SL}_n(\mathbb{Z})$ together with the rational-torsion characterization of finite Sanov orbits and the symmetric 4-step random walk measure on $\mathrm{SL}_2(\mathbb{Z})$, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Higher-rank $\mathrm{SL}_n(\mathbb{Z})$ torus faithfulness**: `slnTorus_smul_apply`, `slnTorusContinuousAddEquiv`, `slnTorusHom`, `map_slnTorusHom_addHaarProbMeasure`, `slnTorusHom_injective`, and `ker_slnTorusHom_eq_bot`.
2. **Sanov torus torsion dichotomy and symmetric walk measure**: `IsRationalTorusPoint`, `finite_orbit_thinSanovSubgroup_iff_isRationalTorusPoint`, `thinSanovStepMeasure`, `supportSubgroup_thinSanovStepMeasure`, and `isCompact_support_thinSanovStepMeasure`.

**Main definitions**

- `PaperLib.Dynamics.BenoistQuint.slnTorusContinuousAddEquiv`
- `PaperLib.Dynamics.BenoistQuint.slnTorusHom`
- `PaperLib.Dynamics.BenoistQuint.IsRationalTorusPoint`
- `PaperLib.Dynamics.BenoistQuint.thinSanovStepMeasure`

**Main results**

- `PaperLib.Dynamics.BenoistQuint.slnTorus_smul_apply`
- `PaperLib.Dynamics.BenoistQuint.map_slnTorusHom_addHaarProbMeasure`
- `PaperLib.Dynamics.BenoistQuint.slnTorusHom_injective`
- `PaperLib.Dynamics.BenoistQuint.finite_orbit_thinSanovSubgroup_iff_isRationalTorusPoint`
- `PaperLib.Dynamics.BenoistQuint.supportSubgroup_thinSanovStepMeasure`
- `PaperLib.Dynamics.BenoistQuint.isCompact_support_thinSanovStepMeasure`

**Sources**: [Benoist & Quint 2011](https://doi.org/10.4007/annals.2011.174.2.8), *Mesures stationnaires et fermés invariants des espaces homogènes*


### Polynomial Zariski Density of Sanov's Thin Subgroup in $\mathrm{SL}_2(\mathbb{R})$

`PaperLib.Dynamics.Homogeneous.SanovZariskiDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SanovZariskiDensity.lean) · 11 public theorems · 7 definitions · 401 lines

This module defines algebraic-geometric polynomial Zariski density in $\mathrm{SL}_d(\mathbb{R})$ (`IsZariskiDenseSL`) and proves under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that Sanov's thin subgroup $\Gamma_{\mathrm{Sanov}} = \langle \begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}, \begin{pmatrix} 1 & 0 \\ 2 & 1 \end{pmatrix} \rangle < \mathrm{SL}_2(\mathbb{Z})$ has Zariski-dense image in $\mathrm{SL}_2(\mathbb{R})$ via three-step Bruhat factorization and univariate root cardinality.

**Main definitions**

- `PaperLib.Dynamics.BenoistQuint.IsZariskiDenseSL`
- `PaperLib.Dynamics.BenoistQuint.slzToSLR`
- `PaperLib.Dynamics.BenoistQuint.thinGenA`
- `PaperLib.Dynamics.BenoistQuint.thinGenB`
- `PaperLib.Dynamics.BenoistQuint.thinSanovSubgroup`

**Main results**

- `PaperLib.Dynamics.BenoistQuint.thinSanovSubgroup_le`
- `PaperLib.Dynamics.BenoistQuint.thinGenA_mul_thinGenB_ne`
- `PaperLib.Dynamics.BenoistQuint.coe_thinGenA_zpow`
- `PaperLib.Dynamics.BenoistQuint.coe_thinGenB_zpow`
- `PaperLib.Dynamics.BenoistQuint.isZariskiDenseSL_thinSanovSubgroup`

**Sources**: [Benoist & Quint 2011](https://doi.org/10.4007/annals.2011.174.2.8), *Mesures stationnaires et fermés invariants des espaces homogènes*


### Siegel Moments, Shifted Lattice Counting, and Asymptotic Volume Limits

`PaperLib.Dynamics.Homogeneous.SiegelMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SiegelMoments.lean) · 13 public theorems · 6 definitions · 1,471 lines

Shifted unimodular lattice-point counting bounds, $L^p$ integrability of the Gram–Schmidt Siegel envelope on `Dynamics.standardSiegelSet d` for $1 \le p < d$, and the asymptotic box-counting volume law for fixed shifted unimodular lattices under standard Lean axioms.

**Main declarations**

- `Dynamics.shiftedLatticeCount`, `Dynamics.shiftedLatticeCount_def`, `Dynamics.shiftedLatticeCount_mono_set`, `Dynamics.measurable_shiftedLatticeCount`, `Dynamics.shiftedLatticeCount_eq_encard`: shifted lattice count and basic API.
- `Dynamics.siegelEnvelope`, `Dynamics.siegelEnvelope_def`, `Dynamics.siegelEnvelope_pos`, `Dynamics.continuous_siegelEnvelope`, `Dynamics.measurable_siegelEnvelope`: Gram–Schmidt Siegel envelope on $\mathrm{SL}(d, \mathbb{R})$.
- `Dynamics.shiftedLatticeCount_ball_le_prod_gso`, `Dynamics.shiftedLatticeCount_ball_le_siegelEnvelope`: uniform triangular ball-counting bounds.
- `Dynamics.measure_standardSiegelSet_lt_top`, `Dynamics.lintegral_siegelEnvelope_pow_lt_top`: Haar finiteness and $L^p$ ($1 \le p < d$) moments via dyadic shells, cone Haar measure, and Abel summation.
- `Dynamics.tendsto_shiftedLatticeCount_ball_div_volume`: asymptotic box-counting limit.

**Literature-linked results**

- *theorem, close match* — Gram-Schmidt envelope bounds for shifted lattice counts in Euclidean balls, finiteness of Haar measure on the standard Siegel set, L^p integrability for 1 ≤ p &lt; d, and the asymptotic ball-counting volume law. (10 declarations; Raghunathan 1972)

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*


### Projective Kernel Sharpness of $\mathrm{SL}_n(\mathbb{Z})$ on $\mathbb{RP}^{n-1}$

`PaperLib.Dynamics.Homogeneous.SlnProjectiveSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SlnProjectiveSharpness.lean) · 15 public theorems · 4 definitions · 334 lines

This module characterizes projectively trivial elements of $\mathrm{SL}_n(\mathbb{Z})$ acting on $\mathbb{R}^n \setminus \{0\}$ (`IsProjectivelyTrivial`), bounds the projective kernel $\{\pm I_n\} \cap \mathrm{SL}_n(\mathbb{Z})$ by cardinality $2$ (`card_slnProjectiveKernel_le_two`), and proves that the quotient $\mathrm{SL}_n(\mathbb{Z}) / \ker_{\mathbb{RP}^{n-1}}$ is infinite for every $n \ge 2$ via upper-right elementary transvections (`infinite_quotient_slnProjectiveKernel`), strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Dynamics.BenoistQuint.IsProjectivelyTrivial`
- `PaperLib.Dynamics.BenoistQuint.slnProjectiveKernel`
- `PaperLib.Dynamics.BenoistQuint.transvectionMat`
- `PaperLib.Dynamics.BenoistQuint.elementaryTransvectionSL`

**Main results**

- `PaperLib.Dynamics.BenoistQuint.isProjectivelyTrivial_iff_forall`
- `PaperLib.Dynamics.BenoistQuint.isProjectivelyTrivial_iff`
- `PaperLib.Dynamics.BenoistQuint.card_slnProjectiveKernel_le_two`
- `PaperLib.Dynamics.BenoistQuint.transvectionMat_apply`
- `PaperLib.Dynamics.BenoistQuint.transvectionMat_mul`
- `PaperLib.Dynamics.BenoistQuint.coe_elementaryTransvectionSL`
- `PaperLib.Dynamics.BenoistQuint.elementaryTransvectionSL_mem_slnProjectiveKernel_iff`
- `PaperLib.Dynamics.BenoistQuint.infinite_quotient_slnProjectiveKernel`

**Sources**: [Brown, Fisher & Hurtado 2020](https://doi.org/10.1007/s00222-020-00962-x), *Zimmer's conjecture for actions of SL(m, Z)*


### Smooth Positive Chart Volume Densities and $C^2$ Action Carriers

`PaperLib.Dynamics.Homogeneous.SmoothVolumeDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SmoothVolumeDensity.lean) · 5 public theorems · 5 definitions · 296 lines

This module develops the smooth ($C^1$) positive chart volume-density interface and bundled $C^2$ group action carriers used in Zimmer rigidity formalizations:

1. **Bundled $C^2$ action carrier**: `HigherRankLatticeAction` packages a group homomorphism into $C^2$ diffeomorphisms of a $C^2$ manifold, alongside the integer dimension thresholds for general and volume-preserving actions.
2. **Smooth ($C^1$) positive chart volume densities**: `HasSmoothPositiveVolumeDensity` and `SmoothVolumeForm`, proving non-atomicity in positive dimension (`HasSmoothPositiveVolumeDensity.measure_singleton_eq_zero`, `SmoothVolumeForm.measure_singleton_eq_zero`) and open-positivity on boundaryless manifolds (`HasSmoothPositiveVolumeDensity.isOpenPosMeasure`, `SmoothVolumeForm.isOpenPosMeasure`).

**Main definitions**

- `PaperLib.Dynamics.Zimmer.HigherRankLatticeAction`
- `PaperLib.Dynamics.Zimmer.HasSmoothPositiveVolumeDensity`
- `PaperLib.Dynamics.Zimmer.SmoothVolumeForm`

**Main results**

- `PaperLib.Dynamics.Zimmer.hasSmoothPositiveVolumeDensity_iff`
- `PaperLib.Dynamics.Zimmer.HasSmoothPositiveVolumeDensity.measure_singleton_eq_zero`
- `PaperLib.Dynamics.Zimmer.HasSmoothPositiveVolumeDensity.isOpenPosMeasure`
- `PaperLib.Dynamics.Zimmer.SmoothVolumeForm.measure_singleton_eq_zero`
- `PaperLib.Dynamics.Zimmer.SmoothVolumeForm.isOpenPosMeasure`

**Sources**: [Brown, Fisher & Hurtado 2020](https://doi.org/10.1007/s00222-020-00962-x), *Zimmer's conjecture for actions of SL(m, Z)*; [Brown, Fisher & Hurtado 2022](https://doi.org/10.4007/annals.2022.196.3.1), *Zimmer's conjecture: Subexponential growth, measure rigidity, and strong property (T)*


### Solovay Interval Partitions, Effective Gaps, and Overlap Estimates

`PaperLib.Dynamics.Homogeneous.SolovaySublevel.Intervals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SolovaySublevel/Intervals.lean) · 44 public theorems · 8 definitions · 1,324 lines

This module develops the combinatorial interval-partition machinery used in quantitative shearing estimates for unipotent flows (Ratner 1979, Solovay's existence of large intervals):

1. **Interval length, distance, and effective gaps**: `intervalLength`, `intervalDist`, `HasEffectiveGap`, `HasNoEffectiveGapFromZero`, `intervalFamilyMeasure`, and `IsDisjointSubintervalFamily`, together with monotonicity under interval containment (`hasNoEffectiveGapFromZero_of_subset`), symmetric gap properties, and geometric span bounds for chains without effective gaps.
2. **Dyadic scale-step and Solovay's existence of large intervals theorem**: for any exponent `ρ > 0`, we define the explicit constant `solovayTheta ρ ∈ (0, 1)` and prove that if a finite family of disjoint good subintervals in `[a, b]` (`b - a > 1`) satisfies pairwise `ρ`-effective gaps, pairwise separation `≥ 1` (or every good interval has length `≥ 1`, or every complementary bad interval has length `≥ 1`), and every good interval has length `≤ (3/4)(b - a)`, then the complement ("bad") measure is at least `solovayTheta ρ * (b - a)`. In contrapositive form, if the good intervals cover measure `> (1 - solovayTheta ρ) * (b - a)`, there exists a good interval of length `> (3/4)(b - a)`.
3. **Subinterval overlap lemmas**: any two subintervals of `[0, L]` (`L > 0`) of length `> (3/4) L` overlap in an interval of length `> (1/2) L`, and any three subintervals of `[0, L]` each of length `> (3/4) L` have triple intersection of length `> (1/4) L` (and `> 0` already for length `> (2/3) L`).

**Main definitions**

- `PaperLib.Dynamics.intervalLength`, `PaperLib.Dynamics.intervalDist`, `PaperLib.Dynamics.intervalFamilyMeasure`, `PaperLib.Dynamics.HasEffectiveGap`, `PaperLib.Dynamics.HasNoEffectiveGapFromZero`, `PaperLib.Dynamics.IsDisjointSubintervalFamily`
- `PaperLib.Dynamics.solovayStepConst`, `PaperLib.Dynamics.solovayTheta`

**Main results**

- `PaperLib.Dynamics.hasEffectiveGap_symm`, `PaperLib.Dynamics.hasNoEffectiveGapFromZero_of_subset`, `PaperLib.Dynamics.bar_l_succ_le_three_mul_rpow_of_no_effective_gap`, `PaperLib.Dynamics.intervalFamilyMeasure_le`
- `PaperLib.Dynamics.solovayTheta_mem_Ioo`, `PaperLib.Dynamics.solovayScaleBadMeasure_step`, `PaperLib.Dynamics.exp_neg_div_le_prod_inv_one_add_geom`
- `PaperLib.Dynamics.solovay_bad_measure_ge`, `PaperLib.Dynamics.solovay_bad_measure_ge_of_good_length_ge_one`, `PaperLib.Dynamics.solovay_partition_bad_measure_ge`, `PaperLib.Dynamics.exists_good_interval_gt_three_fourths`
- `PaperLib.Dynamics.overlapping_subintervals_of_length_gt_three_fourths`, `PaperLib.Dynamics.triple_overlapping_subintervals_of_length_gt_three_fourths`, `PaperLib.Dynamics.triple_overlapping_subintervals_of_length_gt_two_thirds`

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Ratner 1979](https://doi.org/10.1007/bf02761825), *The cartesian square of the horocycle flow is not loosely Bernoulli*; [Ratner 1991](https://doi.org/10.2307/2944357), *On Raghunathan's Measure Conjecture*


### Polynomial Sublevel Sets, Component Counts, and Effective-Gap Coefficient Bounds

`PaperLib.Dynamics.Homogeneous.SolovaySublevel.PolynomialSublevel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/SolovaySublevel/PolynomialSublevel.lean) · 55 public theorems · 10 definitions · 1,405 lines

This module develops the quantitative polynomial sublevel theory paired with Solovay interval partitions (`PaperLib.Dynamics.Homogeneous.SolovaySublevel.Intervals`):

1. **Polynomial sublevel sets and first-interval lower bounds**: `polySublevelThreshold`, `IsInPolySublevel`, and `polyFirstIntervalLowerBound`, together with monotonicity, divergence to $+\infty$ as the maximum coefficient bound tends to $0^+$, and `[Nontrivial]` witnesses.
2. **Sharp connected-component count bounds and degree-1 counterexample**: using the auxiliary derivative polynomial `polySublevelAuxDerivPoly p η = X * p.derivative - C (1 - η) * p` and Rolle/Fermat local-extremum analysis on gaps, we prove:
- `sublevel_interval_count_le_natDegree_of_eta_eq_one`: at constant threshold $\eta = 1$, a polynomial of degree $\le k$ ($k \ge 1$) has at most $m \le k$ separated sublevel intervals;
- `sublevel_interval_count_le_natDegree_add_one`: for $\eta \le 1$ with $\epsilon \le \bar{l}_0^{1-\eta}$, at most $m \le k + 1$ intervals;
- `sublevel_interval_count_le_natDegree_of_eval_zero_eq_zero`: when additionally $p(0) = 0$ and $k \ge 1$, the sharp bound $m \le k$ holds;
- `counterexample_sublevel_two_intervals_deg_one`: machine-checked degree-$1$ counterexample ($k = 1, \eta = 1/2, \epsilon = 1/4, C_0 = 1, p(t) = 1/5 + t$) with $m = 2 = k + 1$ separated intervals $[0, 1/20]$ and $[(3 - \sqrt{5})/10, (3 + \sqrt{5})/10]$.
3. **Weighted Vandermonde system and Lagrange interpolation coefficient bounds**: `polyRescaledAuxFun`, `weightedVandermondeMatrix`, positivity of its determinant (`det_weightedVandermondeMatrix_pos`), the linear system identity (`weightedVandermondeMatrix_mulVec_eq_polyRescaledAuxFun`), equispaced nodes in $[2/3, 1]$ (`lagrangeNode`, `lagrangeCoeffBoundConst`), and explicit polynomial coefficient bounds on $[\frac{2}{3}\bar{l}, \bar{l}]$ and $[0, \bar{l}_1]$.
4. **Effective-gap merging chain**: `solovayPolyExponent`, `solovayPolyCoeffConst`, and `abs_coeff_le_rpow_of_no_effective_gaps`, propagating coefficient decay across consecutive sublevel intervals lacking $\rho$-effective gaps from zero.

**Main definitions**

- `PaperLib.Dynamics.polySublevelThreshold`, `PaperLib.Dynamics.IsInPolySublevel`, `PaperLib.Dynamics.polyFirstIntervalLowerBound`
- `PaperLib.Dynamics.polySublevelAuxDerivPoly`
- `PaperLib.Dynamics.polyRescaledAuxFun`, `PaperLib.Dynamics.weightedVandermondeMatrix`, `PaperLib.Dynamics.lagrangeNode`, `PaperLib.Dynamics.lagrangeCoeffBoundConst`
- `PaperLib.Dynamics.solovayPolyExponent`, `PaperLib.Dynamics.solovayPolyCoeffConst`

**Main results**

- `PaperLib.Dynamics.exists_isInPolySublevel`, `PaperLib.Dynamics.exists_not_isInPolySublevel`, `PaperLib.Dynamics.le_first_interval_of_max_coeff_lt`, `PaperLib.Dynamics.polyFirstIntervalLowerBound_anti`, `PaperLib.Dynamics.tendsto_polyFirstIntervalLowerBound_atTop`
- `PaperLib.Dynamics.sublevel_interval_count_le_natDegree_of_eta_eq_one`, `PaperLib.Dynamics.sublevel_interval_count_le_natDegree_add_one`, `PaperLib.Dynamics.sublevel_interval_count_le_natDegree_of_eval_zero_eq_zero`, `PaperLib.Dynamics.one_twentieth_lt_three_sub_sqrt_five_div_ten`, `PaperLib.Dynamics.counterexample_sublevel_two_intervals_deg_one`
- `PaperLib.Dynamics.weightedVandermondeMatrix_eq_diagonal_mul_vandermonde`, `PaperLib.Dynamics.det_weightedVandermondeMatrix_pos`, `PaperLib.Dynamics.weightedVandermondeMatrix_mulVec_eq_polyRescaledAuxFun`
- `PaperLib.Dynamics.abs_coeff_le_of_eval_le_on_two_thirds_Icc`, `PaperLib.Dynamics.abs_coeff_le_of_sublevel_first_interval`, `PaperLib.Dynamics.abs_coeff_le_rpow_of_sublevel_first_interval`
- `PaperLib.Dynamics.solovayPolyExponent_mem_Ioo`, `PaperLib.Dynamics.tendsto_solovayPolyExponent_nhds_zero`, `PaperLib.Dynamics.abs_coeff_le_rpow_of_no_effective_gaps_step`, `PaperLib.Dynamics.abs_coeff_le_rpow_of_no_effective_gaps`

**Sources**: [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Kleinbock & Margulis 1998](https://doi.org/10.2307/120997), *Flows on homogeneous spaces and Diophantine approximation on manifolds*; [Ratner 1990](https://doi.org/10.1007/bf02391906), *On measure rigidity of unipotent subgroups of semisimple groups*


### Standard HKZ–Siegel Set and Borel Right Fundamental Domain in $\mathrm{SL}(d, \mathbb{R})$

`PaperLib.Dynamics.Homogeneous.StandardSiegelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/StandardSiegelSet.lean) · 8 public theorems · 7 definitions · 977 lines

This module defines the closed standard Siegel (HKZ/Lovász-reduced) set in $\mathrm{SL}(d, \mathbb{R})$ and establishes its basic topological, determinant, covering, and Borel fundamental-domain properties under standard Lean axioms.

**Main declarations**

- `Dynamics.standardSiegelSet`, `Dynamics.standardSiegelSet_def`, `Dynamics.mem_standardSiegelSet_iff`: the standard closed Siegel set in $\mathrm{SL}(d, \mathbb{R})$.
- `Dynamics.isClosed_standardSiegelSet`, `Dynamics.measurableSet_standardSiegelSet`: closedness and Borel measurability of `Dynamics.standardSiegelSet d`.
- `Dynamics.abs_det_eq_prod_norm_gramSchmidt_matrixCols`, `Dynamics.prod_norm_gramSchmidt_matrixCols_eq_one`: Gram–Schmidt determinant identities.
- `Dynamics.exists_mul_slInt_mem_standardSiegelSet`: right HKZ–Siegel covering of $\mathrm{SL}(d, \mathbb{R})$ by `Dynamics.specialLinearIntSubgroup d`.
- `Dynamics.exists_borel_rightFundamentalDomain_subset_standardSiegelSet`: existence of a Borel strict right fundamental domain for $\mathrm{SL}(d, \mathbb{Z})$ contained in `Dynamics.standardSiegelSet d`.

**Literature-linked results**

- *theorem, close match* — Closedness and Borel measurability of the standard Siegel set, Gram-Schmidt determinant product identity, SL(d, ℤ)-covering property, and existence of a Borel right fundamental domain inside the standard Siegel set. (6 declarations; Borel 1969)

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Lenstra, Lenstra & Lovász 1982](https://doi.org/10.1007/bf01457454), *Factoring polynomials with rational coefficients*


### Action Convolution and Stationary Probability Measures for Random Walks

`PaperLib.Dynamics.Homogeneous.StationaryRandomWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/StationaryRandomWalk.lean) · 18 public theorems · 4 definitions · 355 lines

This module develops minimal-hypothesis `[MeasurableSMul₂ G X]` foundations for random-walk action convolution and stationary probability measures on measurable $G$-spaces, building on `ProbabilityTheory.actionConv`, `ProbabilityTheory.IsActionStationary`, and `ProbabilityTheory.prefixProd`, strictly under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Action convolution** $\mu * \nu = (\mu \times \nu)_* ((g, x) \mapsto g \cdot x)$: zero laws (`actionConv_zero_left`, `actionConv_zero_right`), Tonelli evaluation (`actionConv_apply`), right additivity (`actionConv_add_right`), right scalar homogeneity (`actionConv_smul_right`), Dirac unit law (`actionConv_dirac_one`), and probability preservation (`isProbabilityMeasure_actionConv_of_measurableSMul2`).
2. **Stationary and extremal ergodic stationary probability measures**: convexity of the stationary cone (`isActionStationary_convex_combo`, `isProbabilityMeasure_convex_combo`), `supportSubgroup`, invariance-to-stationarity bridges (`isActionStationary_of_smulInvariantMeasure`, `isActionStationary_of_supportSubgroup_invariant`), and extremal ergodicity (`IsErgodicStationaryMeasure`).
3. **Empirical random-walk Cesàro measures and bundled carrier**: `empiricalWalkMeasure`, `empiricalWalkMeasure_apply`, `isProbabilityMeasure_empiricalWalkMeasure`, and `StationaryRandomWalk`.

**Main definitions**

- `PaperLib.Dynamics.BenoistQuint.supportSubgroup`
- `PaperLib.Dynamics.BenoistQuint.IsErgodicStationaryMeasure`
- `PaperLib.Dynamics.BenoistQuint.empiricalWalkMeasure`
- `PaperLib.Dynamics.BenoistQuint.StationaryRandomWalk`

**Main results**

- `PaperLib.Dynamics.BenoistQuint.actionConv_zero_left`
- `PaperLib.Dynamics.BenoistQuint.actionConv_zero_right`
- `PaperLib.Dynamics.BenoistQuint.actionConv_apply`
- `PaperLib.Dynamics.BenoistQuint.actionConv_add_right`
- `PaperLib.Dynamics.BenoistQuint.actionConv_smul_right`
- `PaperLib.Dynamics.BenoistQuint.actionConv_dirac_one`
- `PaperLib.Dynamics.BenoistQuint.isProbabilityMeasure_actionConv_of_measurableSMul2`
- `PaperLib.Dynamics.BenoistQuint.isActionStationary_convex_combo`
- `PaperLib.Dynamics.BenoistQuint.isProbabilityMeasure_convex_combo`
- `PaperLib.Dynamics.BenoistQuint.supportSubgroup_le`
- `PaperLib.Dynamics.BenoistQuint.subset_supportSubgroup`
- `PaperLib.Dynamics.BenoistQuint.isActionStationary_of_smulInvariantMeasure`
- `PaperLib.Dynamics.BenoistQuint.isActionStationary_of_supportSubgroup_invariant`
- `PaperLib.Dynamics.BenoistQuint.isErgodicStationaryMeasure_iff`
- `PaperLib.Dynamics.BenoistQuint.IsErgodicStationaryMeasure.isProbabilityMeasure`
- `PaperLib.Dynamics.BenoistQuint.IsErgodicStationaryMeasure.isActionStationary`
- `PaperLib.Dynamics.BenoistQuint.empiricalWalkMeasure_apply`
- `PaperLib.Dynamics.BenoistQuint.isProbabilityMeasure_empiricalWalkMeasure`

**Sources**: [Benoist & Quint 2011](https://doi.org/10.4007/annals.2011.174.2.8), *Mesures stationnaires et fermés invariants des espaces homogènes*; [Benoist & Quint 2016](https://doi.org/10.1007/978-3-319-47721-3), *Random Walks on Reductive Groups*


### Zimmer's Conjecture Rigidity Pillar and Torus Volume-Form Benchmarks

`PaperLib.Dynamics.Homogeneous.ZimmerRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Homogeneous/ZimmerRigidity.lean) · 8 public theorems · 2 definitions · 563 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

This module establishes torus smooth volume-form benchmarks under standard Lean axioms, the higher-rank $\mathrm{SL}_n(\mathbb{Z})$ torus diffeomorphism action sharpness theorem, and the canonical Brown--Fisher--Hurtado Zimmer finiteness rigidity megatheorem together with its general, volume-preserving, and critical-boundary $\mathrm{SL}_3(\mathbb{Z}) \curvearrowright \mathbb{T}^2$ corollaries:

1. **Product torus smooth volume density and action sharpness** (under standard Lean axioms): `hasSmoothPositiveVolumeDensity_torus` and `torusSmoothVolumeForm` construct the canonical smooth ($C^1$) positive chart volume density ($\rho \equiv 1$) on $\mathbb{T}^n = (\mathbb{R}/\mathbb{Z})^n$; `slnTorusLatticeAction` bundles the $C^2$ diffeomorphism action of $\mathrm{SL}_n(\mathbb{Z})$ on $\mathbb{T}^n$; `not_finite_range_slnTorusLatticeAction` proves infinite image for $n \ge 2$ (witnessing sharpness of `zimmerVolumePreservingCutoff n = n`); and `exists_isOpenPosMeasure_not_hasSmoothPositiveVolumeDensity_addCircle` constructs an open-positive probability measure on $S^1$ with no smooth positive chart volume density.
2. **Brown--Fisher--Hurtado Zimmer finiteness pillar**: `brownFisherHurtado_zimmer_finiteness` states Zimmer's conjecture for cocompact lattices in $\mathrm{SL}_n(\mathbb{R})$ and finite-index subgroups of $\mathrm{SL}_n(\mathbb{Z})$ ($n \ge 3$), accompanied by the general, volume-preserving, and critical-dimension $\mathrm{SL}_3(\mathbb{Z}) \curvearrowright \mathbb{T}^2$ `@[megatheorem_corollary]` theorems.

**Megatheorems (literature results taken as axioms)**

- `brownFisherHurtado_zimmer_finiteness` — Brown--Fisher--Hurtado Zimmer Finiteness Theorem [Brown, Fisher & Hurtado 2022; Brown, Fisher & Hurtado 2020]

**Main definitions**

- `PaperLib.Dynamics.Zimmer.torusSmoothVolumeForm`
- `PaperLib.Dynamics.Zimmer.slnTorusLatticeAction`

**Main results**

- `PaperLib.Dynamics.Zimmer.hasSmoothPositiveVolumeDensity_torus`
- `PaperLib.Dynamics.Zimmer.toMeasure_torusSmoothVolumeForm`
- `PaperLib.Dynamics.Zimmer.toHom_slnTorusLatticeAction`
- `PaperLib.Dynamics.Zimmer.not_finite_range_slnTorusLatticeAction`
- `PaperLib.Dynamics.Zimmer.exists_isOpenPosMeasure_not_hasSmoothPositiveVolumeDensity_addCircle`
- `PaperLib.Dynamics.Zimmer.brownFisherHurtado_zimmer_finiteness`
- `PaperLib.Dynamics.Zimmer.brownFisherHurtado_zimmer_general_finiteness`
- `PaperLib.Dynamics.Zimmer.brownFisherHurtado_zimmer_volume_finiteness`
- `PaperLib.Dynamics.Zimmer.brownFisherHurtado_sl3z_torus2_volume_finite`

**Literature-linked results**

- *theorem, close match* — Torus smooth positive chart volume-density verification, infinite-image sharpness of SL_n(Z) acting on T^n for n >= 2, and circle example separating open-positive probability measures from smooth volume densities (proved under standard Lean axioms). (5 declarations; Brown, Fisher & Hurtado 2020; Brown, Fisher & Hurtado 2022)
- *theorem, exact match* — Axiomatized megatheorem stating the Brown-Fisher-Hurtado Zimmer finiteness rigidity theorem for cocompact lattices in SL_n(R) and finite-index subgroups of SL_n(Z) (n >= 3) in both the general (dim M &lt; n - 1) and volume-preserving (dim M &lt; n) regimes. (1 declaration; Brown, Fisher & Hurtado 2022; Brown, Fisher & Hurtado 2020)
- *theorem, exact match* — General, volume-preserving, and critical-boundary SL_3(Z) -> Diff^2(T^2) Zimmer finiteness corollaries derived from brownFisherHurtado_zimmer_finiteness. (3 declarations; Brown, Fisher & Hurtado 2022; Brown, Fisher & Hurtado 2020)

**Sources**: [Brown, Fisher & Hurtado 2022](https://doi.org/10.4007/annals.2022.196.3.1), *Zimmer's conjecture: Subexponential growth, measure rigidity, and strong property (T)*; [Brown, Fisher & Hurtado 2020](https://doi.org/10.1007/s00222-020-00962-x), *Zimmer's conjecture for actions of SL(m, Z)*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*


