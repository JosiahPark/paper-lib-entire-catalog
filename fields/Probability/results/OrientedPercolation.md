# Oriented Percolation

Area `PaperLib.Probability.OrientedPercolation` of DeepMind's PaperLib: 3 modules, 146 public theorems, 32 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 57 | Oriented Percolation: Quadrant Correspondence, Box Symmetries, Base Cases, and Sharpness |
| `Defs` | 85 | Oriented Percolation on the Even Space-Time Lattice: Sites, Boxes, and Time-Layer Defects |
| `Pillars` | 4 | Published Pillars: Critical Oriented Box Crossings and Geometric-Defect Oriented Bond Percolation |

### Oriented Percolation: Quadrant Correspondence, Box Symmetries, Base Cases, and Sharpness

`PaperLib.Probability.OrientedPercolation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OrientedPercolation/Basic.lean) · 57 public theorems · 7 definitions · 1,401 lines

Standard-axiom structural theory, symmetry laws, base cases, and hypothesis-sharpness counterexamples for oriented site and bond percolation on $\widetilde{\mathbb{Z}}^2_+$, proved in Lean with standard axioms:

1. **$\pi / 4$-rotation correspondence and critical probability equivalence**: the injective cone embedding `ProbabilityTheory.quadToEvenSite` sending $(a, b) \in \mathbb{N}^2$ to $(a - b, a + b) \in \widetilde{\mathbb{Z}}^2_+$, the survival identity `ProbabilityTheory.orientedTheta_eq_mul_orientedSiteHomTheta` ($\theta_{\mathrm{op}}(p) = p\,\widetilde{\theta}_{\mathrm{site}}(p)$), equality of critical probabilities `ProbabilityTheory.orientedSiteCritProb_eq_orientedCritProb`, critical unit parameter `ProbabilityTheory.orientedSiteCritUnit`, and subcritical/supercritical characterization.
2. **Parallelogram boxes and crossing events**: unconditional finiteness `ProbabilityTheory.finite_parallelogramBox`, cylinder measurability and `IsUpperSet` monotonicity of crossing events, integer-height slice characterization, spatial reflection duality swapping `leftCrossEvent` and `rightCrossEvent`, and `shiftEvenSite` translation invariance.
3. **Base cases, König ray characterization, and hypothesis-sharpness counterexamples**:
- Measurability of infinite bond-ray events and of the quenched survival functional $\zeta \mapsto \mathbb{P}_p^\zeta(0 \to \infty)$;
- **Base case 1** (`ProbabilityTheory.quenchedDefectBondMeasure_zero_pos_of_sq_gt_crit`, `ProbabilityTheory.quenchedDefectBondMeasure_zero_pos_of_le`): positive bond survival for $\zeta \equiv 0$ when $p^2 > \widetilde{p}_c^{\mathrm{site}}$ (in particular $p \ge 2047 / 2048$);
- **Sharpness 1** (`ProbabilityTheory.quenchedDefectBondMeasure_real_ray_eq_zero_of_lt_half`): vanishing quenched bond survival for every $p < 1 / 2$ and every environment $\zeta$, certifying that large-$p$ cannot be dropped in geometric-defect bond survival;
- **Base case 2** (`ProbabilityTheory.bernoulliHomMeasure_one_vertCrossEvent_parallelogramBox_eq_one`): unit vertical crossing probability at $p = 1$ for every box of width $a \ge 2$ and integer height $c \ge 1$;
- **Sharpness 2** (`ProbabilityTheory.tendsto_bernoulliHomMeasure_vertCrossEvent_zero_of_lt_half`): exponential decay to $0$ of $n \times 3n$ vertical crossing probabilities whenever $p < 1 / 2$, certifying that criticality $p = \widetilde{p}_c^{\mathrm{site}}$ cannot be dropped in critical box-crossing lower bounds.

**Main declarations**

- `ProbabilityTheory.quadToEvenSite`, `ProbabilityTheory.EvenForwardCone`, `ProbabilityTheory.orientedTheta_eq_mul_orientedSiteHomTheta`, `ProbabilityTheory.orientedSiteCritProb_eq_orientedCritProb`, `ProbabilityTheory.half_le_orientedSiteCritProb`, `ProbabilityTheory.orientedSiteCritProb_lt_one`, `ProbabilityTheory.orientedSiteCritUnit`, `ProbabilityTheory.orientedSiteHomTheta_eq_zero_of_lt`, `ProbabilityTheory.orientedSiteHomTheta_pos_of_gt`.
- `ProbabilityTheory.finite_parallelogramBox`, `ProbabilityTheory.measurableSet_boxCrossEvent_of_finite`, `ProbabilityTheory.isUpperSet_boxCrossEvent`, `ProbabilityTheory.image_reflectEvenSite_parallelogramBox`, `ProbabilityTheory.image_shiftEvenSite_parallelogramBox`, `ProbabilityTheory.bernoulliHomMeasure_real_leftCrossEvent_reflectEvenSite`, `ProbabilityTheory.bernoulliHomMeasure_real_vertCrossEvent_shiftEvenSite`.
- `ProbabilityTheory.measurableSet_hasInfiniteOrientedBondRay`, `ProbabilityTheory.measurable_quenchedDefectBondMeasure_real_ray`, `ProbabilityTheory.quenchedDefectBondMeasure_zero_pos_of_sq_gt_crit`, `ProbabilityTheory.quenchedDefectBondMeasure_zero_pos_of_le`, `ProbabilityTheory.quenchedDefectBondMeasure_real_ray_eq_zero_of_lt_half`, `ProbabilityTheory.bernoulliHomMeasure_one_vertCrossEvent_parallelogramBox_eq_one`, `ProbabilityTheory.tendsto_bernoulliHomMeasure_vertCrossEvent_zero_of_lt_half`.

**Sources**: [Durrett 1984](https://doi.org/10.1214/aop/1176993140), *Oriented Percolation in Two Dimensions*; [Seymour & Welsh 1978](https://doi.org/10.1016/s0167-5060(08)70509-0), *Percolation Probabilities on the Square Lattice*; [Russo 1981](https://doi.org/10.1007/bf00535742), *On the critical percolation probabilities*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Bollobás & Riordan 2006](https://doi.org/10.1017/cbo9781139167383), *Percolation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Oriented Percolation on the Even Space-Time Lattice: Sites, Boxes, and Time-Layer Defects

`PaperLib.Probability.OrientedPercolation.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OrientedPercolation/Defs.lean) · 85 public theorems · 25 definitions · 774 lines

Foundational definitions and basic structural properties for two-dimensional oriented site and bond percolation on the rotated even space-time half-plane $\widetilde{\mathbb{Z}}^2_+ = \{(x, n) \in \mathbb{Z} \times \mathbb{N} \mid x + n \text{ even}\}$:

1. **Even space-time lattice and symmetries**: `ProbabilityTheory.EvenLatticeSite`, the space-time origin `ProbabilityTheory.originEvenSite`, spatial reflection `ProbabilityTheory.reflectEvenSite` (`ProbabilityTheory.reflectEvenSiteEquiv`), parity-preserving space-time shifts `ProbabilityTheory.shiftEvenSite`, and unit oriented steps `ProbabilityTheory.EvenOrientedStep`.
2. **Oriented site paths, clusters, and critical probability**: inductive open site paths `ProbabilityTheory.HasOrientedSitePath` and box-restricted open site paths `ProbabilityTheory.HasOrientedSitePathIn` (following the standard convention that the starting site need not be open while every strictly subsequent visited site is open), forward clusters `ProbabilityTheory.orientedSiteCluster`, homogeneous survival probability `ProbabilityTheory.orientedSiteHomTheta`, and critical probability `ProbabilityTheory.orientedSiteCritProb`.
3. **Parallelogram boxes and crossing events**: half-open real-parametrized boxes `ProbabilityTheory.parallelogramBox`, extremal slice boundaries `ProbabilityTheory.bottomBoundary`, `ProbabilityTheory.topBoundary`, `ProbabilityTheory.leftBoundary`, `ProbabilityTheory.rightBoundary`, and crossing events `ProbabilityTheory.boxCrossEvent`, `ProbabilityTheory.vertCrossEvent`, `ProbabilityTheory.rightCrossEvent`, `ProbabilityTheory.leftCrossEvent`.
4. **Oriented bond percolation with geometric time-layer defects**: directed step targets `ProbabilityTheory.stepTarget`, infinite open bond rays `ProbabilityTheory.HasInfiniteOrientedBondRay`, geometric defect law `ProbabilityTheory.geometricDefectPMF` and i.i.d. environment measure `ProbabilityTheory.geometricDefectMeasure`, and quenched defect bond law `ProbabilityTheory.quenchedDefectBondMeasure`.

**Main declarations**

- `ProbabilityTheory.EvenLatticeSite`, `ProbabilityTheory.originEvenSite`, `ProbabilityTheory.reflectEvenSite`, `ProbabilityTheory.reflectEvenSiteEquiv`, `ProbabilityTheory.shiftEvenSite`, `ProbabilityTheory.EvenOrientedStep`.
- `ProbabilityTheory.HasOrientedSitePath`, `ProbabilityTheory.HasOrientedSitePathIn`, `ProbabilityTheory.orientedSiteCluster`, `ProbabilityTheory.orientedSiteHomTheta`, `ProbabilityTheory.orientedSiteCritProb`.
- `ProbabilityTheory.parallelogramBox`, `ProbabilityTheory.bottomBoundary`, `ProbabilityTheory.topBoundary`, `ProbabilityTheory.leftBoundary`, `ProbabilityTheory.rightBoundary`, `ProbabilityTheory.boxCrossEvent`, `ProbabilityTheory.vertCrossEvent`, `ProbabilityTheory.rightCrossEvent`, `ProbabilityTheory.leftCrossEvent`.
- `ProbabilityTheory.stepTarget`, `ProbabilityTheory.HasInfiniteOrientedBondRay`, `ProbabilityTheory.geometricDefectPMF`, `ProbabilityTheory.geometricDefectMeasure`, `ProbabilityTheory.quenchedDefectBondMeasure`.

**Sources**: [Durrett 1984](https://doi.org/10.1214/aop/1176993140), *Oriented Percolation in Two Dimensions*; [Seymour & Welsh 1978](https://doi.org/10.1016/s0167-5060(08)70509-0), *Percolation Probabilities on the Square Lattice*; [Russo 1981](https://doi.org/10.1007/bf00535742), *On the critical percolation probabilities*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Bollobás & Riordan 2006](https://doi.org/10.1017/cbo9781139167383), *Percolation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Published Pillars: Critical Oriented Box Crossings and Geometric-Defect Oriented Bond Percolation

`PaperLib.Probability.OrientedPercolation.Pillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OrientedPercolation/Pillars.lean) · 4 public theorems · 0 definitions · 246 lines

Flags: **2 megatheorems** (stated, not proved) · 4 results depend on megatheorems

This module states two peer-reviewed probability-theory pillars on the rotated even space-time lattice $\widetilde{\mathbb{Z}}^2_+$ (`ProbabilityTheory.EvenLatticeSite`) as universally sound `PaperLib` megatheorems on canonical Bernoulli and geometric-defect carriers, together with their `@[megatheorem_corollary]` consequences:

1. **Critical oriented site percolation box-crossing property**: `ProbabilityTheory.duminilCopin_tassion_teixeira_critical_box_crossing` (Duminil-Copin, Tassion & Teixeira 2018), establishing uniform Russo–Seymour–Welsh crossing probability lower bounds at criticality $p = \widetilde{p}_c^{\mathrm{site}}$ across vertical $w_n \times 3n$ and rightward/ leftward $3 w_n \times n$ parallelogram boxes at scales $\varepsilon n^{2/5} \le w_n \le n^{1 - \varepsilon}$.
2. **Quenched survival of oriented bond percolation with i.i.d. geometric time-layer defects**: `ProbabilityTheory.hilario_sa_sanchis_teixeira_geometric_defects` (Hilário, Sá, Sanchis & Teixeira 2026), establishing almost-sure quenched survival from the origin under i.i.d. $\mathrm{Geom}(1 - \theta)$ layer defects when $\theta \in (0, c]$ and $p \in [1 - c, 1]$.
3. **Ergonomic `@[megatheorem_corollary]` consequences**:
- `ProbabilityTheory.duminilCopin_tassion_teixeira_origin`: critical box-crossing bounds anchored at the space-time origin $(0, 0)$;
- `ProbabilityTheory.duminilCopin_tassion_teixeira_inhomogeneous_ge`: box-crossing lower bounds under any inhomogeneous site density profile $q \ge \widetilde{p}_c^{\mathrm{site}}$ via monotone Bernoulli coupling;
- `ProbabilityTheory.duminilCopin_tassion_teixeira_ge_crit`: homogeneous supercritical and critical box-crossing lower bounds for all $p \ge \widetilde{p}_c^{\mathrm{site}}$;
- `ProbabilityTheory.hilario_sa_sanchis_teixeira_integral_pos`: strict positivity of the annealed survival probability $\int \mathbb{P}_p^\zeta(0 \to \infty)\, \mathrm{d}\nu_\theta(\zeta) > 0$.

**Megatheorems (literature results taken as axioms)**

- `duminilCopin_tassion_teixeira_critical_box_crossing` — Critical Box-Crossing Property for Two-Dimensional Oriented Site Percolation [Durrett 1984; Seymour & Welsh 1978; Russo 1981]
- `hilario_sa_sanchis_teixeira_geometric_defects` — Quenched Survival of Oriented Bond Percolation with Geometric Time-Layer Defects [Hilário, Sá, Sanchis & Teixeira 2026; Hilário, Sá, Sanchis & Teixeira 2023; Durrett 1984]

**Main declarations**

- Megatheorems: `ProbabilityTheory.duminilCopin_tassion_teixeira_critical_box_crossing`, `ProbabilityTheory.hilario_sa_sanchis_teixeira_geometric_defects`.
- Corollaries: `ProbabilityTheory.duminilCopin_tassion_teixeira_origin`, `ProbabilityTheory.duminilCopin_tassion_teixeira_inhomogeneous_ge`, `ProbabilityTheory.duminilCopin_tassion_teixeira_ge_crit`, `ProbabilityTheory.hilario_sa_sanchis_teixeira_integral_pos`.

**Literature-linked results**

- *theorem, close match* — Axiomatized megatheorem stating uniform Russo-Seymour-Welsh critical box-crossing probability lower bounds for two-dimensional oriented site percolation on the even space-time lattice. (1 declaration; Durrett 1984; Seymour & Welsh 1978; Russo 1981)
- *theorem, exact match* — Axiomatized megatheorem of Hilario, Sa, Sanchis, and Teixeira establishing almost-sure quenched percolation survival on stretched lattices with geometric time-layer defects. (1 declaration; Hilário, Sá, Sanchis & Teixeira 2026; Hilário, Sá, Sanchis & Teixeira 2023; Durrett 1984)

**Sources**: [Hilário, Sá, Sanchis & Teixeira 2026](https://doi.org/10.1007/s00440-026-01470-4), *Percolation on stretched lattices: a static renormalization approach*; [Hilário, Sá, Sanchis & Teixeira 2023](https://doi.org/10.1214/22-aap1887), *Phase transition for percolation on a randomly stretched square lattice*; [Durrett 1984](https://doi.org/10.1214/aop/1176993140), *Oriented Percolation in Two Dimensions*; [Seymour & Welsh 1978](https://doi.org/10.1016/s0167-5060(08)70509-0), *Percolation Probabilities on the Square Lattice*; [Russo 1981](https://doi.org/10.1007/bf00535742), *On the critical percolation probabilities*; [Grimmett 1999](https://doi.org/10.1007/978-3-662-03981-6), *Percolation*; [Bollobás & Riordan 2006](https://doi.org/10.1017/cbo9781139167383), *Percolation*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


