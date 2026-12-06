# Meromorphic

Area `PaperLib.Dynamics.Meromorphic` of DeepMind's PaperLib: 11 modules, 303 public theorems, 35 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaranskiSchubert` | 16 | The Barański–Schubert Full-Dimension Theorem and Sharpness Witnesses |
| `Basic` | 122 | Iteration, Escaping Sets, Singular Values, Class $\mathcal{B}$, and Critical Exponents |
| `Corollaries` | 12 | Escaping-Set Dimension Corollaries, Pole-Infinitude Dichotomy, and McMullen's Theorem |
| `LogarithmicCantor` | 2 | Full Planar Hausdorff Dimension for Finite-Order Logarithmic Tracts |
| `LogarithmicFrostman` | 15 | Frostman Cut Packing, Weak-* Limit Coding, and Antichain Measure Bounds |
| `LogarithmicPacking` | 4 | Logarithmic-Tract Child Disk Packing and Local Bi-Lipschitz Exponential Transfer |
| `LogarithmicTract` | 23 | Logarithmic Tracts, Subharmonic Growth Estimates, and Koebe Bounds in Class $\mathcal{B}$ |
| `LogarithmicTree` | 36 | Branching Word Trees, Univalent Compositions, and Scale Weights on Logarithmic Tracts |
| `OrderBounds` | 21 | Pole Infinitude, Nevanlinna Order, and Bergweiler–Kotus Critical-Exponent Bounds |
| `PoleGeometry` | 26 | Koebe Distortion Geometry, Inverse Branches, and Pole-Series Exponents |
| `PoleTracts` | 26 | Pole Tracts, Half-Plane Continuation, and Rippon–Stallard Exhaustion |

### The Barański–Schubert Full-Dimension Theorem and Sharpness Witnesses

`PaperLib.Dynamics.Meromorphic.BaranskiSchubert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/BaranskiSchubert.lean) · 16 public theorems · 0 definitions · 276 lines

This module proves the Barański–Schubert / Bergweiler–Kotus full-dimension theorem for the escaping set of finite-order transcendental meromorphic functions in the Eremenko–Lyubich class $\mathcal{B}$ admitting $\infty$ as a meromorphic asymptotic value, strictly under standard Lean axioms, together with universal planar dimension upper bounds, the positive base case $z \mapsto 2 z$, and hypothesis-sharpness counterexamples showing that neither `ValueDistribution.IsTranscendental f` nor `Dynamics.IsMeromorphicAsymptoticValue f ∞` can be dropped:

1. **Universal planar upper bounds**: every planar set $s \subseteq \mathbb{C}$, and in particular $\mathcal{I}(f)$, $\mathcal{I}_R(f)$, and $\mathcal{I}(f, U)$, has Hausdorff dimension at most $2$ (`Dynamics.dimH_complex_le_two`, `Dynamics.dimH_meromorphicEscapingSet_le_two`, `Dynamics.dimH_meromorphicEventuallyLargeSet_le_two`, `Dynamics.dimH_meromorphicOrbitInSet_le_two`).
2. **Barański–Schubert full-dimension theorem (`Dynamics.dimH_meromorphicEscapingSet_eq_two_of_asymptoticValue_infty`)**: every transcendental meromorphic function $f \in \mathcal{B}$ of finite Nevanlinna order for which $\infty$ is a meromorphic asymptotic value satisfies $\dim_{\mathrm{H}}(\mathcal{I}(f)) = 2$ (McMullen 1987; Barański 2008; Schubert 2007; Bergweiler–Kotus 2012), deduced by combining `Dynamics.dimH_meromorphicEscapingSet_le_two` with `Dynamics.two_le_dimH_meromorphicEscapingSet_of_logarithmicTract`.
3. **Expanding base-case witness and hypothesis-sharpness counterexamples**:
- For the linear expansion $z \mapsto 2 z$, $\mathcal{I}(z \mapsto 2 z) = \mathbb{C} \setminus \{0\}$ and $\dim_{\mathrm{H}}(\mathcal{I}(z \mapsto 2 z)) = 2$ (`Dynamics.meromorphicEscapingSet_mul_two`, `Dynamics.dimH_meromorphicEscapingSet_mul_two`).
- *Dropping `IsTranscendental`*: $f(z) = z / 2$ has finite Nevanlinna order, belongs to class $\mathcal{B}$, and admits $\infty$ as a meromorphic asymptotic value, yet $\mathcal{I}(z \mapsto z / 2) = \emptyset$ and $\dim_{\mathrm{H}}(\mathcal{I}(z \mapsto z / 2)) = 0$ (`Dynamics.exists_sharpness_drop_isTranscendental`).
- *Dropping `IsMeromorphicAsymptoticValue f ∞`*: $f(z) = (z - 1)^{-1}$ has finite Nevanlinna order and belongs to class $\mathcal{B}$, while $\infty$ is not a meromorphic asymptotic value and $\mathcal{I}(z \mapsto (z - 1)^{-1}) = \emptyset$, so $\dim_{\mathrm{H}}(\mathcal{I}(z \mapsto (z - 1)^{-1})) = 0$ (`Dynamics.exists_sharpness_drop_asymptoticValue_infty`).

**Main declarations**

- `Dynamics.dimH_complex_le_two`, `Dynamics.dimH_meromorphicEscapingSet_le_two`, `Dynamics.dimH_meromorphicEventuallyLargeSet_le_two`, `Dynamics.dimH_meromorphicOrbitInSet_le_two`
- `Dynamics.dimH_meromorphicEscapingSet_eq_two_of_asymptoticValue_infty`
- `Dynamics.meromorphicEscapingSet_mul_two`, `Dynamics.dimH_meromorphicEscapingSet_mul_two`
- `Dynamics.isFiniteNevanlinnaOrder_div_two`, `Dynamics.isMeromorphicAsymptoticValue_div_two_infty`, `Dynamics.meromorphicEscapingSet_div_two`, `Dynamics.dimH_meromorphicEscapingSet_div_two`, `Dynamics.exists_sharpness_drop_isTranscendental`
- `Dynamics.isFiniteNevanlinnaOrder_inv_sub_one`, `Dynamics.meromorphicEscapingSet_inv_sub_one`, `Dynamics.dimH_meromorphicEscapingSet_inv_sub_one`, `Dynamics.exists_sharpness_drop_asymptoticValue_infty`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [McMullen 1987](https://doi.org/10.1090/s0002-9947-1987-0871679-3), *Area and Hausdorff Dimension of Julia Sets of Entire Functions*; [Barański, Karpińska & Zdunik 2008](https://doi.org/10.1093/imrn/rnn141), *Hyperbolic Dimension of Julia Sets of Meromorphic Maps with Logarithmic Tracts*; [Bergweiler & Kotus 2012](https://arxiv.org/abs/0901.3014), *On the Hausdorff dimension of the escaping set of certain meromorphic functions*


### Iteration, Escaping Sets, Singular Values, Class $\mathcal{B}$, and Critical Exponents

`PaperLib.Dynamics.Meromorphic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/Basic.lean) · 122 public theorems · 20 definitions · 1,429 lines

Flags: 3 formalization caveats

This module develops the foundational dynamical objects for transcendental and rational meromorphic maps $f : \mathbb{C} \to \widehat{\mathbb{C}}$ represented on $\mathbb{C}$:

1. Normal-form iteration via `Dynamics.meroEval` (`toMeromorphicNFOn f Set.univ`), infinite pole-free forward orbits `Dynamics.HasInfiniteMeromorphicOrbit`, analyticity of iterates along infinite orbits, and exact bridges to `TauCeti.RiemannSurface.sphereMap`.
2. Escaping sets `Dynamics.meromorphicEscapingSet`, threshold eventually-large sets `Dynamics.meromorphicEventuallyLargeSet` (formulated via `Filter.liminf` in `ℝ≥0∞`), and orbit-restricted escaping sets `Dynamics.meromorphicOrbitInSet`, together with the intersection identities $\bigcap_{R > 0} \mathcal{I}_R(f) = \bigcap_{k \in \mathbb{N}} \mathcal{I}_k(f) = \mathcal{I}(f)$.
3. Finite-value critical points `Dynamics.meromorphicCriticalPoints`, critical values `Dynamics.meromorphicCriticalValues`, asymptotic values in `OnePoint ℂ` `Dynamics.IsMeromorphicAsymptoticValue`, finite asymptotic and singular sets `Dynamics.finiteAsymptoticValues` and `Dynamics.finiteSingularValues`, the Eremenko–Lyubich bounded-type class `Dynamics.InClassB`, and explicit membership/non-membership witnesses (`Complex.exp`, `z ↦ z / 2`, `z ↦ (z - 1)⁻¹`, and `z ↦ Complex.exp z - z`).
4. Pole sets `Dynamics.meromorphicPoles` and `Dynamics.meromorphicPolesLE`, the principal-part pole scale `Dynamics.poleScale` with its limit characterization, cofinite multiplicity upper limits `Dynamics.maxPoleMultiplicityLimsup` and `Dynamics.poleMultiplicityLimsupLE`, and the Bergweiler–Kotus–Mayer–Urbański pole series `Dynamics.poleSeriesSummable` and critical exponents `Dynamics.poleSeriesCriticalExponentOn`, `Dynamics.poleSeriesCriticalExponent`, and `Dynamics.poleSeriesCriticalExponentLE`.

**Main declarations**

- `Dynamics.meroEval`, `Dynamics.HasInfiniteMeromorphicOrbit`, `Dynamics.meroEval_eq_self`, `Dynamics.analyticAt_meroEval`, `Dynamics.sphereMap_eq_infty_iff_poleMultiplicity_pos`, `Dynamics.sphereMap_eq_coe_meroEval`, `Dynamics.meroEval_eq_affineChart_sphereMap`
- `Dynamics.meromorphicEscapingSet`, `Dynamics.meromorphicEventuallyLargeSet`, `Dynamics.meromorphicOrbitInSet`, `Dynamics.biInter_pos_meromorphicEventuallyLargeSet_eq_escapingSet`, `Dynamics.iInter_nat_meromorphicEventuallyLargeSet_eq_escapingSet`
- `Dynamics.meromorphicCriticalPoints`, `Dynamics.meromorphicCriticalValues`, `Dynamics.IsMeromorphicAsymptoticValue`, `Dynamics.finiteAsymptoticValues`, `Dynamics.finiteSingularValues`, `Dynamics.InClassB`, `Dynamics.inClassB_exp`, `Dynamics.inClassB_div_two`, `Dynamics.inClassB_inv_sub_one`, `Dynamics.not_inClassB_exp_sub_id`
- `Dynamics.meromorphicPoles`, `Dynamics.meromorphicPolesLE`, `Dynamics.poleScale`, `Dynamics.maxPoleMultiplicityLimsup`, `Dynamics.poleMultiplicityLimsupLE`, `Dynamics.poleSeriesSummable`, `Dynamics.poleSeriesCriticalExponentOn`, `Dynamics.poleSeriesCriticalExponent`, `Dynamics.poleSeriesCriticalExponentLE`, `Dynamics.not_poleSeriesSummable_of_nonpos`

**Sources**: [Goldberg & Ostrovskii 2008](https://doi.org/10.1090/mmono/236), *Value Distribution of Meromorphic Functions*; [Bergweiler 1993](https://arxiv.org/abs/math/9310226), *Iteration of meromorphic functions*; [Eremenko & Lyubich 1992](https://doi.org/10.5802/aif.1318), *Dynamical properties of some classes of entire functions*; [Mayer & Urbański 2010](https://doi.org/10.1090/s0065-9266-09-00577-8), *Thermodynamical formalism and multifractal analysis for meromorphic functions of finite order*; [Bergweiler & Kotus 2012](https://arxiv.org/abs/0901.3014), *On the Hausdorff dimension of the escaping set of certain meromorphic functions*


### Escaping-Set Dimension Corollaries, Pole-Infinitude Dichotomy, and McMullen's Theorem

`PaperLib.Dynamics.Meromorphic.Corollaries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/Corollaries.lean) · 12 public theorems · 0 definitions · 199 lines

This module derives structural consequences of the Barański–Schubert full-dimension theorem (`Dynamics.dimH_meromorphicEscapingSet_eq_two_of_asymptoticValue_infty`) alongside monotonicity transfers from escaping sets to threshold eventually-large sets, strictly under standard Lean axioms:

1. **Monotonicity transfer to threshold eventually-large sets**: Because $\mathcal{I}(f) \subseteq \mathcal{I}_R(f) \subseteq \mathbb{C}$ for every $R \in \mathbb{R}$, $\dim_{\mathrm{H}}(\mathcal{I}(f)) \le \dim_{\mathrm{H}}(\mathcal{I}_R(f)) \le 2$, so $\dim_{\mathrm{H}}(\mathcal{I}(f)) = 2$ forces $\dim_{\mathrm{H}}(\mathcal{I}_R(f)) = 2$ for all $R \in \mathbb{R}$ (`Dynamics.dimH_meromorphicEventuallyLargeSet_ge_dimH_escapingSet`, `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_dimH_escapingSet_eq_two`, `Dynamics.dimH_meromorphicEventuallyLargeSet_mul_two`).
2. **Consequences of the Barański–Schubert theorem**:
- Full Hausdorff dimension $\dim_{\mathrm{H}}(\mathcal{I}_R(f)) = 2$ at every threshold $R \in \mathbb{R}$ when $\infty$ is a meromorphic asymptotic value (`Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_asymptoticValue_infty`).
- **Asymptotic-value and pole-infinitude dichotomy for $\dim_{\mathrm{H}}(\mathcal{I}(f)) < 2$**: for every transcendental meromorphic function $f \in \mathcal{B}$ of finite Nevanlinna order, $\dim_{\mathrm{H}}(\mathcal{I}(f)) < 2$ rules out $\infty$ as a meromorphic asymptotic value (`Dynamics.not_isMeromorphicAsymptoticValue_infty_of_dimH_lt_two`) and forces $\mathcal{P}(f)$ to be infinite via Iversen's theorem (`Dynamics.infinite_meromorphicPoles_of_dimH_lt_two`).
- **Finite-pole and entire maps in class $\mathcal{B}$**: every transcendental meromorphic function $f \in \mathcal{B}$ of finite Nevanlinna order with finitely many poles — and in particular every transcendental entire function $f \in \mathcal{B}$ of finite Nevanlinna order — satisfies $\dim_{\mathrm{H}}(\mathcal{I}(f)) = \dim_{\mathrm{H}}(\mathcal{I}_R(f)) = 2$ (`Dynamics.dimH_meromorphicEscapingSet_eq_two_of_finite_poles`, `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_finite_poles`, `Dynamics.dimH_meromorphicEscapingSet_eq_two_of_differentiable`, `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_differentiable`).
- **McMullen's theorem for the complex exponential (1987)**: $\dim_{\mathrm{H}}(\mathcal{I}(\exp)) = \dim_{\mathrm{H}}(\mathcal{I}_R(\exp)) = 2$ (`Dynamics.dimH_meromorphicEscapingSet_exp`, `Dynamics.dimH_meromorphicEventuallyLargeSet_exp`).

**Main declarations**

- `Dynamics.dimH_meromorphicEventuallyLargeSet_ge_dimH_escapingSet`, `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_dimH_escapingSet_eq_two`, `Dynamics.dimH_meromorphicEventuallyLargeSet_mul_two`
- `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_asymptoticValue_infty`
- `Dynamics.not_isMeromorphicAsymptoticValue_infty_of_dimH_lt_two`, `Dynamics.infinite_meromorphicPoles_of_dimH_lt_two`
- `Dynamics.dimH_meromorphicEscapingSet_eq_two_of_finite_poles`, `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_finite_poles`, `Dynamics.dimH_meromorphicEscapingSet_eq_two_of_differentiable`, `Dynamics.dimH_meromorphicEventuallyLargeSet_eq_two_of_differentiable`
- `Dynamics.dimH_meromorphicEscapingSet_exp`, `Dynamics.dimH_meromorphicEventuallyLargeSet_exp`

**Sources**: [Zheng 2010](https://doi.org/10.1007/978-3-642-12909-4), *Value Distribution of Meromorphic Functions*; [McMullen 1987](https://doi.org/10.1090/s0002-9947-1987-0871679-3), *Area and Hausdorff Dimension of Julia Sets of Entire Functions*; [Bergweiler & Kotus 2012](https://arxiv.org/abs/0901.3014), *On the Hausdorff dimension of the escaping set of certain meromorphic functions*; [Rempe & Stallard 2009](https://doi.org/10.1090/s0002-9939-09-10104-1), *Hausdorff dimensions of escaping sets of transcendental entire functions*


### Full Planar Hausdorff Dimension for Finite-Order Logarithmic Tracts

`PaperLib.Dynamics.Meromorphic.LogarithmicCantor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/LogarithmicCantor.lean) · 2 public theorems · 0 definitions · 677 lines

This module proves the Barański–Schubert / McMullen escaping-dimension lower bound for finite-order transcendental meromorphic functions in class $\mathcal{B}$ admitting $\infty$ as a meromorphic asymptotic value, strictly under standard Lean axioms: `Dynamics.ofReal_le_dimH_meromorphicEscapingSet_of_logarithmicTract` proves `ENNReal.ofReal t ≤ dimH (meromorphicEscapingSet f)` for every `t < 2`, yielding `2 ≤ dimH (meromorphicEscapingSet f)` (`Dynamics.two_le_dimH_meromorphicEscapingSet_of_logarithmicTract`).

**Main declarations**

- `Dynamics.ofReal_le_dimH_meromorphicEscapingSet_of_logarithmicTract`
- `Dynamics.two_le_dimH_meromorphicEscapingSet_of_logarithmicTract`

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [McMullen 1987](https://doi.org/10.1090/s0002-9947-1987-0871679-3), *Area and Hausdorff Dimension of Julia Sets of Entire Functions*; [Barański, Karpińska & Zdunik 2008](https://doi.org/10.1093/imrn/rnn141), *Hyperbolic Dimension of Julia Sets of Meromorphic Maps with Logarithmic Tracts*; [Bergweiler & Kotus 2012](https://arxiv.org/abs/0901.3014), *On the Hausdorff dimension of the escaping set of certain meromorphic functions*


### Frostman Cut Packing, Weak-* Limit Coding, and Antichain Measure Bounds

`PaperLib.Dynamics.Meromorphic.LogarithmicFrostman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/LogarithmicFrostman.lean) · 15 public theorems · 3 definitions · 994 lines

This module provides the geometric packing, weak-$*$ probability limit, and two-antichain Frostman mass-counting estimates on branching trees of univalent logarithmic branches (`LogarithmicTree`):

1. **Planar area packing and coding convergence**: `Dynamics.LogarithmicTree.disjoint_balls_card_le` (Euclidean area bound for disjoint planar disks), `Dynamics.LogarithmicTree.geometric_limit_estimate` (Cauchy and tail error estimates for `3/2 * (1/4)^n * s_init` steps), `Dynamics.LogarithmicTree.mem_meromorphicEscapingSet_of_orbit_exp` (escaping-set membership from lifted right-half-plane orbits), `Dynamics.LogarithmicTree.measure_clopen_le_of_clusterPt` (clopen mass upper bound under weak-$*$ cluster points), and `Dynamics.LogarithmicTree.measure_finset_sum_apply`.
2. **Tree indexing, strict prefixes, and antichain cut bounds**: `Dynamics.LogarithmicTree.TreeIdx`, `Dynamics.LogarithmicTree.isStrictPrefix`, `Dynamics.LogarithmicTree.parentOf`, `Dynamics.LogarithmicTree.antichain_ball_card_le` (at most `432^2` incomparable nodes meeting a ball of radius `r`), `Dynamics.LogarithmicTree.two_antichain_parents_card_le` (at most `2 * 432^2` parent nodes of cut edges via absence of `3`-chains), `Dynamics.LogarithmicTree.parent_fiber_card_le`, and `Dynamics.LogarithmicTree.parent_fiber_weight_le`.

**Main declarations**

- `Dynamics.LogarithmicTree.TreeIdx`, `Dynamics.LogarithmicTree.isStrictPrefix`, `Dynamics.LogarithmicTree.parentOf`
- `Dynamics.LogarithmicTree.disjoint_balls_card_le`, `Dynamics.LogarithmicTree.geometric_limit_estimate`, `Dynamics.LogarithmicTree.mem_meromorphicEscapingSet_of_orbit_exp`, `Dynamics.LogarithmicTree.measure_clopen_le_of_clusterPt`, `Dynamics.LogarithmicTree.measure_finset_sum_apply`
- `Dynamics.LogarithmicTree.antichain_ball_card_le`, `Dynamics.LogarithmicTree.two_antichain_parents_card_le`, `Dynamics.LogarithmicTree.parent_fiber_card_le`, `Dynamics.LogarithmicTree.parent_fiber_weight_le`

**Sources**: Falconer 2014, *Fractal Geometry: Mathematical Foundations and Applications*; [Barański, Karpińska & Zdunik 2008](https://doi.org/10.1093/imrn/rnn141), *Hyperbolic Dimension of Julia Sets of Meromorphic Maps with Logarithmic Tracts*; [McMullen 1987](https://doi.org/10.1090/s0002-9947-1987-0871679-3), *Area and Hausdorff Dimension of Julia Sets of Entire Functions*


### Logarithmic-Tract Child Disk Packing and Local Bi-Lipschitz Exponential Transfer

`PaperLib.Dynamics.Meromorphic.LogarithmicPacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/LogarithmicPacking.lean) · 4 public theorems · 0 definitions · 1,206 lines

This module develops the geometric ingredients connecting logarithmic-tract coordinates (`G` on a right half-plane `{w : ℂ | a < w.re}` with disjoint `2πi`-translates and two-sided growth bounds) to planar Hausdorff-dimension lower bounds:

1. **Local bi-Lipschitz transfer under `z ↦ z_ref + Complex.exp z`**: on every closed ball `Metric.closedBall c (1 / 8)`, `Complex.exp` is explicitly bi-Lipschitz (injective with linear upper and lower distortion bounds derived via `Real.exp_one_lt_d9` and the complex mean value theorem), yielding `Dynamics.dimH_le_dimH_image_add_exp`: `dimH E ≤ dimH ((fun ζ ↦ z_ref + Complex.exp ζ) '' E)` for every `E : Set ℂ`.
2. **Concentric Koebe bounds and bi-Lipschitz estimates**: uniform `4 / 27` to `12` derivative distortion on `Metric.ball s (s / 4) ⊆ Metric.ball s (s / 2)` for injective analytic maps, inner/outer ball inclusions, interior buffer disks for `closedBall s (s / 8)`, and explicit two-sided bi-Lipschitz bounds `(4 / 75) * ‖deriv F s‖ * ‖z₂ - z₁‖ ≤ ‖F z₂ - F z₁‖ ≤ 12 * ‖deriv F s‖ * ‖z₂ - z₁‖` on `closedBall s (s / 8)`.
3. **Logarithmic-tract child-disk packing (`Dynamics.exists_child_disks_of_logarithmicTract`)**: given `G` analytic on `{w : ℂ | a < w.re}` with disjoint `2πi`-translates, finite-order logarithmic lower bound `log (w.re / C) / A ≤ (G w).re`, Koebe `4(π + 1) / (w.re - a)` derivative bound, and real-ray upper bound, every sufficiently large scale `s ≥ s₀` produces a finite family of child pairs `(s', k)` whose branches `w ↦ G w + k * 2πi` map `Metric.ball (s' : ℂ) (s' / 2)` into `Metric.ball (s : ℂ) (s / 8)` with pairwise disjoint images, cardinality at least `c_card * s ^ 2`, scale growth `2 * s ≤ s'`, and uniform normalized derivative bounds `c_min ≤ s' * ‖deriv G s'‖ ≤ 8 * (Real.pi + 1)`.

**Main declarations**

- `Dynamics.biLipschitzOn_add_exp_closedBall`
- `Dynamics.dimH_le_dimH_image_add_exp`
- `Dynamics.koebe_quarter_concentric_bounds`
- `Dynamics.exists_child_disks_of_logarithmicTract`

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Eremenko & Lyubich 1992](https://doi.org/10.5802/aif.1318), *Dynamical properties of some classes of entire functions*; [Barański, Karpińska & Zdunik 2008](https://doi.org/10.1093/imrn/rnn141), *Hyperbolic Dimension of Julia Sets of Meromorphic Maps with Logarithmic Tracts*; [McMullen 1987](https://doi.org/10.1090/s0002-9947-1987-0871679-3), *Area and Hausdorff Dimension of Julia Sets of Entire Functions*


### Logarithmic Tracts, Subharmonic Growth Estimates, and Koebe Bounds in Class $\mathcal{B}$

`PaperLib.Dynamics.Meromorphic.LogarithmicTract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/LogarithmicTract.lean) · 23 public theorems · 0 definitions · 1,387 lines

This module constructs the Eremenko–Lyubich logarithmic coordinate model over an unbounded pole-free logarithmic tract of a transcendental meromorphic function $f \in \mathcal{B}$ of finite Nevanlinna order admitting $\infty$ as a meromorphic asymptotic value, and derives the two-sided growth and Koebe distortion bounds required for escaping-set dimension estimates:

1. **Shifted maps and unbounded pole-free tracts**: translation invariance of pole multiplicities, normal-form evaluations at non-poles, singular sets, class $\mathcal{B}$, and asymptotic value $\infty$ under $h(z) = f(z) - z_{\mathrm{ref}}$, yielding an unbounded open connected pole-free component $T \subseteq W_h(R_1)$ disjoint from $B(z_{\mathrm{ref}}, \delta)$ (`Dynamics.exists_unbounded_poleFree_tract`).
2. **Injective half-plane uniformization and logarithmic lift**: construction of an analytic right-half-plane parameterization $\varphi$ mapping $H_1 := \{\mathrm{Re}\,w > \log R_1\}$ into $T$ with $h_{\mathrm{nf}}(\varphi(w)) = \mathrm{e}^w$, injectivity via Riemann's removable singularity theorem, the open mapping theorem, and transcendence of $f$ (`Dynamics.exists_injOn_halfPlane_tract_parametrization`), and holomorphic logarithmic lift $G$ with $z_{\mathrm{ref}} + \mathrm{e}^{G(w)} = \varphi(w)$ and $2\pi\mathrm{i}$-translate disjointness (`Dynamics.exists_logarithmicTract_lift`).
3. **Subharmonic Poisson growth lower bound**: global subharmonicity of the tract potential `Dynamics.subharmonicOn_log_norm_tract_indicator`, the planar Poisson average bound `Dynamics.le_mul_circleAverage_of_subharmonicOn_univ`, and the finite-order lower bound $\log(\mathrm{Re}\,w / C) / A \le \mathrm{Re}\,G(w)$ (`Dynamics.exists_re_logarithmicTract_lower_bound`).
4. **Rescaled Koebe distortion and logarithmic-lift upper bounds**: rescaled Koebe $1/4$, derivative distortion, and growth bounds on arbitrary disks `Metric.ball c R`, the upper bound $\|G'(w)\| \le 4(\pi + 1) / (\mathrm{Re}\,w - \log R_1)$ (`Dynamics.norm_deriv_le_of_two_pi_I_disjoint`), the real-ray upper bound (`Dynamics.re_le_add_log_of_norm_deriv_le`, `Dynamics.re_le_add_log_of_two_pi_I_disjoint`), and the combined coordinate theorem `Dynamics.exists_logarithmicTract_coordinates`.

**Main declarations**

- `Dynamics.poleMultiplicity_sub_const`, `Dynamics.meroEval_sub_const`, `Dynamics.meromorphicCriticalPoints_sub_const`, `Dynamics.meromorphicCriticalValues_sub_const`, `Dynamics.finiteAsymptoticValues_sub_const`, `Dynamics.finiteSingularValues_sub_const`, `Dynamics.inClassB_sub_const`, `Dynamics.isMeromorphicAsymptoticValue_sub_const_infty`, `Dynamics.exists_poleMultiplicity_eq_zero`, `Dynamics.exists_unbounded_poleFree_tract`
- `Dynamics.exists_injOn_halfPlane_tract_parametrization`, `Dynamics.exists_logarithmicTract_lift`
- `Dynamics.subharmonicOn_log_norm_tract_indicator`, `Dynamics.le_mul_circleAverage_of_subharmonicOn_univ`, `Dynamics.exists_re_logarithmicTract_lower_bound`
- `Dynamics.ball_subset_image_ball_of_injOn`, `Dynamics.norm_deriv_bounds_on_ball_of_injOn`, `Dynamics.norm_deriv_bounds_on_concentric_ball_of_injOn`, `Dynamics.norm_sub_bounds_on_ball_of_injOn`, `Dynamics.norm_deriv_le_of_two_pi_I_disjoint`, `Dynamics.re_le_add_log_of_norm_deriv_le`, `Dynamics.re_le_add_log_of_two_pi_I_disjoint`, `Dynamics.exists_logarithmicTract_coordinates`

**Sources**: [Goldberg & Ostrovskii 2008](https://doi.org/10.1090/mmono/236), *Value Distribution of Meromorphic Functions*; [Eremenko & Lyubich 1992](https://doi.org/10.5802/aif.1318), *Dynamical properties of some classes of entire functions*; [Barański, Karpińska & Zdunik 2008](https://doi.org/10.1093/imrn/rnn141), *Hyperbolic Dimension of Julia Sets of Meromorphic Maps with Logarithmic Tracts*; [Rempe 2006](https://doi.org/10.1017/s0143385706000435), *Topological dynamics of exponential maps on their escaping sets*


### Branching Word Trees, Univalent Compositions, and Scale Weights on Logarithmic Tracts

`PaperLib.Dynamics.Meromorphic.LogarithmicTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/LogarithmicTree.lean) · 36 public theorems · 9 definitions · 847 lines

Flags: 1 formalization caveat

This module provides the combinatorics and Koebe distortion infrastructure for self-similar branching trees of univalent logarithmic branches built from child-disk packings on a right half-plane:

1. `Dynamics.LogarithmicTree.wordScale`, `Dynamics.LogarithmicTree.validWords`, `Dynamics.LogarithmicTree.truncWord`, and `Dynamics.LogarithmicTree.extWordSeq`: finite valid words of pairs `(s', k) ∈ ℝ × ℤ`, prefix truncation, scale monotonicity, and canonical infinite extensions.
2. `Dynamics.LogarithmicTree.branchMap`, `Dynamics.LogarithmicTree.compMap`, and `Dynamics.LogarithmicTree.scaleRadius`: vertical `2πi`-translate branches, iterated univalent compositions on concentric disks, disjointness of incomparable word images, and two-sided Koebe step bounds (`Dynamics.LogarithmicTree.scaleRadius_step_bounds`).
3. `Dynamics.LogarithmicTree.wordWeight`: uniform-splitting branching weights on valid words with subtree mass conservation (`Dynamics.LogarithmicTree.subtree_sum_wordWeight`) and the upper bound `wordWeight ≤ s_init ^ (-t) * scaleRadius ^ t` (`Dynamics.LogarithmicTree.wordWeight_le_scaleRadius_rpow`).

**Main declarations**

- `Dynamics.LogarithmicTree.wordScale`, `Dynamics.LogarithmicTree.validWords`, `Dynamics.LogarithmicTree.truncWord`, `Dynamics.LogarithmicTree.branchMap`, `Dynamics.LogarithmicTree.compMap`, `Dynamics.LogarithmicTree.scaleRadius`, `Dynamics.LogarithmicTree.wordWeight`, `Dynamics.LogarithmicTree.extUp`, `Dynamics.LogarithmicTree.extWordSeq`
- `Dynamics.LogarithmicTree.subtree_sum_wordWeight`, `Dynamics.LogarithmicTree.sum_validWords_wordWeight_eq_one`
- `Dynamics.LogarithmicTree.compMap_props`, `Dynamics.LogarithmicTree.pairwiseDisjoint_incomparable_images`, `Dynamics.LogarithmicTree.scaleRadius_step_bounds`, `Dynamics.LogarithmicTree.wordWeight_le_scaleRadius_rpow`
- `Dynamics.LogarithmicTree.extWordSeq_mem_validWords`, `Dynamics.LogarithmicTree.extWordSeq_coh`, `Dynamics.LogarithmicTree.extWordSeq_eq_trunc`

**Sources**: Falconer 2014, *Fractal Geometry: Mathematical Foundations and Applications*; [Barański, Karpińska & Zdunik 2008](https://doi.org/10.1093/imrn/rnn141), *Hyperbolic Dimension of Julia Sets of Meromorphic Maps with Logarithmic Tracts*; [McMullen 1987](https://doi.org/10.1090/s0002-9947-1987-0871679-3), *Area and Hausdorff Dimension of Julia Sets of Entire Functions*


### Pole Infinitude, Nevanlinna Order, and Bergweiler–Kotus Critical-Exponent Bounds

`PaperLib.Dynamics.Meromorphic.OrderBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/OrderBounds.lean) · 21 public theorems · 0 definitions · 825 lines

This module connects the pole distribution and pole-series critical exponents of meromorphic maps $f : \mathbb{C} \to \mathbb{C}$ in the Eremenko–Lyubich class $\mathcal{B}$ to Nevanlinna value distribution theory and Nevanlinna order of growth:

1. **Pole infinitude and transcendence**:
- Every meromorphic function on $\mathbb{C}$ with infinitely many poles is transcendental (`Dynamics.isTranscendental_of_infinite_meromorphicPoles`).
- **Iversen's pole-infinitude theorem for class $\mathcal{B}$** (`Dynamics.infinite_meromorphicPoles_of_inClassB_of_not_asymptoticValue_infty`): every transcendental meromorphic function $f \in \mathcal{B}$ for which $\infty$ is not a meromorphic asymptotic value has infinitely many poles; contrapositively, any transcendental $f \in \mathcal{B}$ with finitely many poles — and in particular every transcendental entire function in class $\mathcal{B}$ — admits $\infty$ as a meromorphic asymptotic value (`Dynamics.isMeromorphicAsymptoticValue_infty_of_inClassB_of_finite_poles`, `Dynamics.isMeromorphicAsymptoticValue_infty_of_differentiable_of_inClassB`).
2. **Pole convergence exponent and dyadic-shell summability**:
- Whenever $0 \le \rho < \sigma$ and `ValueDistribution.HasOrderLE f ρ`, both the weighted series $\sum_{a \in \mathcal{P}(f) \setminus \{0\}} m_f(a)\,|a|^{-\sigma}$ and the unweighted series $\sum_{a \in \mathcal{P}(f) \setminus \{0\}} |a|^{-\sigma}$ converge (`Dynamics.summable_poleMultiplicity_mul_norm_rpow_neg_of_hasOrderLE`, `Dynamics.summable_norm_rpow_neg_of_hasOrderLE`).
- Conversely, divergence of $\sum_{a \in \mathcal{P}(f) \setminus \{0\}} |a|^{-\sigma}$ forces `ENNReal.ofReal σ ≤ ValueDistribution.nevanlinnaOrder f` (`Dynamics.le_nevanlinnaOrder_of_not_summable_norm_rpow_neg`), and divergence for all $\sigma > 0$ forces infinite Nevanlinna order (`Dynamics.nevanlinnaOrder_eq_top_of_forall_not_summable_norm_rpow_neg`).
3. **Bergweiler–Kotus critical-exponent inequality**:
- Via Young/Hölder conjugation at $p = 2 / t$, $q = 2 / (2 - t)$ combining the universal class- $\mathcal{B}$ logarithmic area bound `Dynamics.summable_poleScale_div_norm_mul_log_sq` with dyadic-shell pole summability, for every $f \in \mathcal{B}$, $S \subseteq \mathcal{P}(f)$, $\mu \ge 1$, and `HasOrderLE f ρ` ($0 \le \rho$), `Dynamics.poleSeriesSummable f S μ t` holds for every $t > \frac{2 \mu \rho}{2 + \mu \rho}$ (`Dynamics.poleSeriesSummable_of_hasOrderLE`).
- Consequently $\delta(f, S, \mu) \le \frac{2 \mu \rho}{2 + \mu \rho}$ when $S$ is infinite (`Dynamics.poleSeriesCriticalExponentOn_le_of_hasOrderLE`), yielding the Bergweiler–Kotus bounds on $\delta(f)$ and $\delta_M(f)$ both for explicit order bounds $\rho$ and for `(ValueDistribution.nevanlinnaOrder f).toReal` under finite Nevanlinna order.

**Main declarations**

- `Dynamics.isTranscendental_of_infinite_meromorphicPoles`, `Dynamics.infinite_meromorphicPoles_of_inClassB_of_not_asymptoticValue_infty`, `Dynamics.isMeromorphicAsymptoticValue_infty_of_inClassB_of_finite_poles`, `Dynamics.isMeromorphicAsymptoticValue_infty_of_differentiable_of_inClassB`
- `Dynamics.summable_poleMultiplicity_mul_norm_rpow_neg_of_hasOrderLE`, `Dynamics.summable_norm_rpow_neg_of_hasOrderLE`, `Dynamics.le_nevanlinnaOrder_of_not_summable_norm_rpow_neg`, `Dynamics.nevanlinnaOrder_eq_top_of_forall_not_summable_norm_rpow_neg`
- `Dynamics.poleSeriesSummable_of_hasOrderLE`, `Dynamics.poleSeriesCriticalExponentOn_le_of_hasOrderLE`, `Dynamics.poleSeriesCriticalExponent_le_of_hasOrderLE`, `Dynamics.poleSeriesCriticalExponent_le_of_not_asymptoticValue_infty`, `Dynamics.poleSeriesCriticalExponentLE_le_of_hasOrderLE`, `Dynamics.poleSeriesCriticalExponentLE_le_bound_of_hasOrderLE`, `Dynamics.poleSeriesCriticalExponent_le_of_isFiniteNevanlinnaOrder`, `Dynamics.poleSeriesCriticalExponent_le_of_not_asymptoticValue_infty_finiteOrder`, `Dynamics.poleSeriesCriticalExponentLE_le_of_isFiniteNevanlinnaOrder`, `Dynamics.poleSeriesCriticalExponentLE_le_bound_of_isFiniteNevanlinnaOrder`, `Dynamics.poleSeriesCriticalExponent_eq_zero_of_nevanlinnaOrder_eq_zero`, `Dynamics.poleSeriesCriticalExponentLE_eq_zero_of_nevanlinnaOrder_eq_zero`

**Sources**: [Goldberg & Ostrovskii 2008](https://doi.org/10.1090/mmono/236), *Value Distribution of Meromorphic Functions*; [Bergweiler & Kotus 2012](https://arxiv.org/abs/0901.3014), *On the Hausdorff dimension of the escaping set of certain meromorphic functions*; [Mayer & Urbański 2010](https://doi.org/10.1090/s0065-9266-09-00577-8), *Thermodynamical formalism and multifractal analysis for meromorphic functions of finite order*; [Bergweiler 1993](https://arxiv.org/abs/math/9310226), *Iteration of meromorphic functions*


### Koebe Distortion Geometry, Inverse Branches, and Pole-Series Exponents

`PaperLib.Dynamics.Meromorphic.PoleGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/PoleGeometry.lean) · 26 public theorems · 1 definitions · 1,361 lines

This module establishes the quantitative geometric and analytic estimates on pole tracts of functions in the Eremenko–Lyubich class $\mathcal{B}$, culminating in universal $t = 2$ summability and $[0, 2]$ bounds on all pole-series critical exponents:

1. The zero-avoidance threshold `Dynamics.zeroAvoidanceThreshold` ($R_{\mathrm{zero}}$) and Koebe quarter / growth / scale / modulus bounds (`Dynamics.ball_subset_poleTract`, `Dynamics.poleTract_subset_ball`, `Dynamics.poleScale_le_four_mul_norm`, `Dynamics.norm_sub_le_of_mem_poleTract_le`, `Dynamics.norm_mem_poleTract_bounds`, corresponding to Mayer–Urbański Lemma 3.2 and Equations (3.7)–(3.10)).
2. Two-sided forward derivative distortion (`Dynamics.norm_deriv_meroEval_bounds_on_poleTract`) and construction, disjointness, exhaustion, uniqueness, and derivative bounds of the $m_a$ holomorphic inverse branches onto $U_f(a, R) \setminus \{a\}$ over any simply connected open subset $V \subseteq \{|w| > R\}$ (`Dynamics.exists_poleTract_inverse_branches` and `Dynamics.norm_deriv_inverse_branch_bounds`, Mayer–Urbański Equations (3.5), (3.11)–(3.12)).
3. Universal logarithmic area-integral summability `Dynamics.summable_poleScale_div_norm_mul_log_sq` ($\sum_{a \in \mathcal{P}(f) \setminus \{0\}} (\sigma_f(a) / (|a| \log |a|))^2 < \infty$), summability of `Dynamics.poleSeriesSummable` for $t \ge 2$ (`Dynamics.poleSeriesSummable_two`, `Dynamics.poleSeriesSummable_of_two_le`), upward exponent monotonicity (`Dynamics.poleSeriesSummable_mono_exponent`), and the $[0, 2]$ critical-exponent bounds (`Dynamics.poleSeriesCriticalExponentOn_mem_Icc`, `Dynamics.poleSeriesCriticalExponentLE_mem_Icc`, `Dynamics.poleSeriesCriticalExponent_mem_Icc`).

**Main declarations**

- `Dynamics.zeroAvoidanceThreshold`, `Dynamics.zero_notMem_poleTract_zeroAvoidanceThreshold`
- `Dynamics.ball_subset_poleTract`, `Dynamics.poleTract_subset_ball`, `Dynamics.poleScale_le_four_mul_norm`, `Dynamics.norm_sub_le_of_mem_poleTract_le`, `Dynamics.norm_mem_poleTract_bounds`
- `Dynamics.norm_deriv_meroEval_bounds_on_poleTract`, `Dynamics.exists_poleTract_inverse_branches`, `Dynamics.norm_deriv_inverse_branch_bounds`
- `Dynamics.summable_poleScale_div_norm_mul_log_sq`, `Dynamics.poleSeriesSummable_two`, `Dynamics.poleSeriesSummable_of_two_le`, `Dynamics.poleSeriesSummable_mono_exponent`, `Dynamics.poleSeriesCriticalExponentOn_mem_Icc`, `Dynamics.poleSeriesCriticalExponentLE_mem_Icc`, `Dynamics.poleSeriesCriticalExponent_mem_Icc`

**Sources**: [Zheng 2010](https://doi.org/10.1007/978-3-642-12909-4), *Value Distribution of Meromorphic Functions*; [Mayer & Urbański 2010](https://doi.org/10.1090/s0065-9266-09-00577-8), *Thermodynamical formalism and multifractal analysis for meromorphic functions of finite order*; [Bergweiler & Kotus 2012](https://arxiv.org/abs/0901.3014), *On the Hausdorff dimension of the escaping set of certain meromorphic functions*


### Pole Tracts, Half-Plane Continuation, and Rippon–Stallard Exhaustion

`PaperLib.Dynamics.Meromorphic.PoleTracts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Meromorphic/PoleTracts.lean) · 26 public theorems · 2 definitions · 1,453 lines

This module constructs and uniformizes pole tracts of meromorphic functions in the Eremenko–Lyubich class $\mathcal{B}$, and proves the Rippon–Stallard exhaustion of exterior preimages when $\infty$ is not an asymptotic value:

1. Exterior preimages `Dynamics.meroExteriorPreimage` ($W_f(R)$) and pole tracts `Dynamics.poleTract` ($U_f(a, R) = \mathrm{connectedComponentIn}\,W_f(R)\,a$), together with global continuity of `TauCeti.RiemannSurface.sphereMap` and openness of $W_f(R)$ and $U_f(a, R)$.
2. Global analytic continuation of inverse-branch germs across logarithmic left half-planes $H_{R'} = \{\zeta \in \mathbb{C} \mid \mathrm{Re}\,\zeta < -\log R'\}$ (`Dynamics.exists_analyticOnNhd_halfPlane_inverse`) when $R' > 0$ bounds the finite singular set $S_{\mathrm{fin}}(f)$.
3. Biholomorphic uniformization of pole tracts (`Dynamics.exists_poleTract_parametrization` and `Dynamics.exists_poleTract_biholomorphism`, corresponding to Mayer–Urbański Lemma 3.1) for **all** $f \in \mathcal{B}$, together with compactness of $\overline{U_f(a, R)}$, uniqueness of the enclosed pole, simple connectedness, and pairwise disjointness of pole tracts.
4. The Rippon–Stallard pole-tract exhaustion (`Dynamics.meroExteriorPreimage_eq_biUnion_poleTract`, `[RS99a, Lemma 2.1]`): $W_f(R) = \bigcup_{a \in \mathcal{P}(f)} U_f(a, R)$ whenever $f \in \mathcal{B}$ and $\infty$ is not a meromorphic asymptotic value of $f$.

**Main declarations**

- `Dynamics.meroExteriorPreimage`, `Dynamics.poleTract`, `Dynamics.continuous_sphereMap_of_meromorphicOn`, `Dynamics.isOpen_meroExteriorPreimage`, `Dynamics.isOpen_poleTract`
- `Dynamics.exists_analyticOnNhd_halfPlane_inverse`
- `Dynamics.exists_poleTract_parametrization`, `Dynamics.exists_poleTract_biholomorphism`, `Dynamics.isCompact_closure_poleTract`, `Dynamics.isSimplyConnected_poleTract`, `Dynamics.poleTract_inter_meromorphicPoles`, `Dynamics.disjoint_poleTract`
- `Dynamics.meroExteriorPreimage_eq_biUnion_poleTract`

**Sources**: [Milnor 2000](https://doi.org/10.1007/978-3-663-08092-3), *Dynamics in One Complex Variable*; [Rippon & Stallard 1999](https://doi.org/10.1090/s0002-9939-99-04942-4), *Iteration of a class of hyperbolic meromorphic functions*; [Mayer & Urbański 2010](https://doi.org/10.1090/s0065-9266-09-00577-8), *Thermodynamical formalism and multifractal analysis for meromorphic functions of finite order*


