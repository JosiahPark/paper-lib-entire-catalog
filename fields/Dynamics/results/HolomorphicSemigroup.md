# Holomorphic Semigroup

Area `PaperLib.Dynamics.HolomorphicSemigroup` of DeepMind's PaperLib: 17 modules, 405 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BerksonPorta` | 7 | General Berkson–Porta Characterization of Infinitesimal Generators on the Unit Disc |
| `BoundaryFixedPoints` | 10 | Boundary Fixed Points, Regular Backward Orbits, and Inscribed Horizontal Strips |
| `CaratheodoryKoenigsTopology` | 2 | Carathéodory Plane Topology of Hyperbolic Koenigs Domains |
| `CompleteFrequencies` | 7 | Complete Exponential Frequencies on Koenigs Domains: Slit Strip Geometry |
| `CompleteFrequenciesBase` | 31 | Complete Exponential Frequencies on Koenigs Domains: Definitions and Hardy Pullback Bridge |
| `CompleteFrequenciesCaratheodory` | 4 | Complete Exponential Frequencies on Carathéodory Koenigs Domains |
| `CompleteFrequenciesStrip` | 9 | Unconditional Complete Frequencies on Horizontal Strips |
| `DefiningFunction` | 16 | Defining Functions of Koenigs Domains |
| `Filtration` | 37 | Generator Filtrations and Totally Extremal Nets on the Unit Disc |
| `FiniteShift` | 21 | Horodisks and Semigroups of Finite Shift |
| `FiniteShiftSpeed` | 2 | Logarithmic Total Speed for Finite-Shift Semigroups |
| `Generator` | 78 | One-Parameter Holomorphic Semigroups and Infinitesimal Generators on the Unit Disc |
| `Koenigs` | 31 | Koenigs Functions and Koenigs Domains of Non-Elliptic Holomorphic Semigroups |
| `KoenigsClassification` | 20 | Geometric Classification of Non-Elliptic Semigroups via Koenigs Domains |
| `SectorArguments` | 55 | Inner and Outer Sectorial Arguments of Koenigs Domains |
| `SpectralValue` | 9 | Spectral Value and Total Speed of Non-Elliptic Semigroups |
| `Squeezing` | 66 | Exponentially Squeezing Semigroups and Sectorial Analytic Extensions |

### General Berkson–Porta Characterization of Infinitesimal Generators on the Unit Disc

`PaperLib.Dynamics.HolomorphicSemigroup.BerksonPorta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/BerksonPorta.lean) · 7 public theorems · 0 definitions · 1,368 lines

This module establishes the full unrestricted Berkson–Porta characterization on `Metric.ball (0 : ℂ) 1` for arbitrary holomorphic functions `f` and arbitrary Denjoy–Wolff points `τ ∈ Metric.closedBall (0 : ℂ) 1` (both interior `‖τ‖ < 1` and boundary `‖τ‖ = 1`, including degenerate purely imaginary Carathéodory factors and the identically zero generator), together with Wolff's horocycle lemma and an explicit counterexample showing that uniqueness of `τ` fails at `f ≡ 0`.

**Main declarations**

- `Complex.isInfinitesimalGenerator_zero`, `Complex.hasBerksonPortaRepr_zero`, `Complex.not_unique_tau_hasBerksonPortaRepr_zero`: zero-generator witness and refutation of unqualified Denjoy–Wolff uniqueness at `f ≡ 0`.
- `Complex.exists_mem_sphere_re_cayley_le_of_no_fixedPt`: Wolff's lemma for fixed-point-free holomorphic self-maps of `Metric.ball (0 : ℂ) 1`.
- `Complex.IsInfinitesimalGenerator.exists_hasBerksonPortaRepr`, `Complex.HasBerksonPortaRepr.isInfinitesimalGenerator`, `Complex.isInfinitesimalGenerator_iff_exists_hasBerksonPortaRepr`: full bidirectional Berkson–Porta characterization of infinitesimal generators on `Metric.ball (0 : ℂ) 1`.

**Literature-linked results**

- *theorem, close match* — Unrestricted Berkson-Porta equivalence for infinitesimal generators on the open unit disc, Wolff horocycle boundary criterion, and non-uniqueness of the Denjoy-Wolff parameter at the zero generator. (7 declarations; Berkson & Porta 1978)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Shoikhet 2001](https://doi.org/10.1007/978-94-015-9632-9), *Semigroups in Geometrical Function Theory*; [Berkson & Porta 1978](https://doi.org/10.1307/mmj/1029002009), *Semigroups of analytic functions and composition operators*


### Boundary Fixed Points, Regular Backward Orbits, and Inscribed Horizontal Strips

`PaperLib.Dynamics.HolomorphicSemigroup.BoundaryFixedPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/BoundaryFixedPoints.lean) · 10 public theorems · 2 definitions · 1,467 lines

This module develops the theory of boundary fixed points and repelling fixed points for continuous one-parameter holomorphic semigroups on `Metric.ball (0 : ℂ) 1` (Bracci–Contreras–Díaz-Madrigal 2020, Chapter 13):

1. **Boundary Fixed Points and Repelling Fixed Points**:
- `Complex.IsBoundaryFixedPt φ σ`: `φ` is a holomorphic semigroup, `‖σ‖ = 1`, and `φ t` has nontangential limit `σ` at `σ` for all `t ≥ 0`.
- `Complex.IsRepellingFixedPt φ σ`: `IsBoundaryFixedPt φ σ` and `φ 1` has finite angular derivative `c > 1` at `σ`.
- `Complex.IsNonEllipticSemigroup.denjoyWolffPt_isBoundaryFixedPt`, `Complex.IsNonEllipticSemigroup.not_isRepellingFixedPt_denjoyWolffPt`, and `Complex.IsRepellingFixedPt.ne_denjoyWolffPt`.
- Concrete positive and negative witnesses via the conjugated hyperbolic scaling group `t ↦ cayleyUHPToDisk (exp t * cayleyDiskToUHP ·)` and `expNegSemigroup`.
2. **Poggi-Corradini Regular Backward Orbit**:
- `Complex.exists_backwardOrbit_of_hasAngularDerivAt_gt_one`: every holomorphic self-map `f` of `Metric.ball (0 : ℂ) 1` with angular derivative `c > 1` at a boundary fixed point `σ` admits a backward orbit `(z n)` in `ball 0 1` with bounded hyperbolic step `TauCeti.hyperbolicDist (z n) (z (n + 1)) ≤ M` and `z n → σ`.
3. **Repelling Fixed Points Force an Inscribed Horizontal Strip**:
- `Complex.IsRepellingFixedPt.exists_strip_subset_koenigsDomain`: if a non-elliptic semigroup `φ` has a repelling fixed point `σ`, then its Koenigs domain `koenigsDomain φ` contains a full horizontal strip `{w : ℂ | y₁ < w.im ∧ w.im < y₂}` with `y₁ < y₂`.

**Main declarations**

- `Complex.IsBoundaryFixedPt`, `Complex.isBoundaryFixedPt_def`, `Complex.isBoundaryFixedPt_iff`
- `Complex.IsRepellingFixedPt`, `Complex.isRepellingFixedPt_def`, `Complex.isRepellingFixedPt_iff`
- `Complex.IsNonEllipticSemigroup.denjoyWolffPt_isBoundaryFixedPt`, `Complex.IsNonEllipticSemigroup.not_isRepellingFixedPt_denjoyWolffPt`, `Complex.IsRepellingFixedPt.ne_denjoyWolffPt`
- `Complex.exists_isRepellingFixedPt_and_not_isBoundaryFixedPt`
- `Complex.exists_backwardOrbit_of_hasAngularDerivAt_gt_one`
- `Complex.IsRepellingFixedPt.exists_strip_subset_koenigsDomain`

**Literature-linked results**

- *theorem, close match* — Boundary fixed point properties of the Denjoy-Wolff point, distinction from repelling fixed points, existence of regular backward orbits, and inscribed horizontal strips inside the Koenigs domain. (6 declarations; Contreras & Díaz-Madrigal 2005)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Contreras & Díaz-Madrigal 2005](https://doi.org/10.2140/pjm.2005.222.253), *Analytic flows on the unit disk: angular derivatives and boundary fixed points*


### Carathéodory Plane Topology of Hyperbolic Koenigs Domains

`PaperLib.Dynamics.HolomorphicSemigroup.CaratheodoryKoenigsTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/CaratheodoryKoenigsTopology.lean) · 2 public theorems · 1 definitions · 1,134 lines

This module establishes the planar topological reduction required for unconditional weak-star completeness of bounded exponential frequencies on Carathéodory Koenigs domains with bounded imaginary projection (Bracci–Gallardo-Gutiérrez–Yakubovich, *J. Eur. Math. Soc.*, 2024):

1. **Affine Rescaling into a Sub-Strip (`exists_affine_koenigsDomain_subset_piDivFour`)**: any Koenigs domain `Ω ⊆ ℂ` with bounded `koenigsImRange Ω`, `interior (closure Ω) = Ω`, and `HasAtMostTwoComplComponents (closure Ω)` affinely rescales onto a Koenigs domain `Ω₀ ⊆ {w : ℂ | |w.im| ≤ π / 4}` preserving `interior (closure Ω₀) = Ω₀` and `HasAtMostTwoComplComponents (closure Ω₀)`.
2. **Disk Carathéodory Geometry (`caratheodory_tanhHalf_domain_properties`)**: mapping `Ω₀ ⊆ {w : ℂ | |w.im| ≤ π / 4}` by `Complex.tanhHalf` produces a simply connected Carathéodory subdomain `D = tanhHalf '' Ω₀ ⊆ ball 0 1` satisfying `interior (closure D) = D`, `closure D ⊆ ball 0 1 ∪ {1, -1}`, `IsConnected (closure D)ᶜ`, and `TauCeti.filledHull (closure D) = closure D`. The proof analyzes the components of `(closure Ω₀)ᶜ` meeting `{π/4 < Im w}` and `{Im w < -π/4}`, using either the two-component dichotomy or a contour winding-number obstruction preventing `Ω₀` from extending to `Re w = -∞`.

**Main declarations**

- `Complex.exists_affine_koenigsDomain_subset_piDivFour`
- `Complex.caratheodory_tanhHalf_domain_properties`

**Literature-linked results**

- *theorem, close match* — Affine rescaling of Carathéodory Koenigs domains with bounded imaginary projection into a canonical sub-strip and Carathéodory disc-domain properties under the hyperbolic tangent conformal map. (2 declarations; Pommerenke 1992)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Complete Exponential Frequencies on Koenigs Domains: Slit Strip Geometry

`PaperLib.Dynamics.HolomorphicSemigroup.CompleteFrequencies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/CompleteFrequencies.lean) · 7 public theorems · 1 definitions · 233 lines

This module studies the slit horizontal strip `Complex.slitLogKoenigsDomain` in connection with the Carathéodory regularity hypothesis `interior (closure Ω) = Ω` in the complete-frequencies theory for Koenigs domains developed in `PaperLib.Dynamics.HolomorphicSemigroup.CompleteFrequenciesBase` and `PaperLib.Dynamics.HolomorphicSemigroup.CompleteFrequenciesStrip`.

**Main declarations**

- `Complex.slitLogKoenigsDomain`: the slit horizontal strip.
- `Complex.slitLogKoenigsDomain_isKoenigsDomain`: `slitLogKoenigsDomain` is a Koenigs domain.
- `Complex.slitLogKoenigsDomain_bdd_koenigsImRange`: boundedness of its imaginary projection.
- `Complex.closure_slitLogKoenigsDomain_eq`: its closure is `{w : ℂ | |w.im| ≤ Real.pi / 2}`.
- `Complex.slitLogKoenigsDomain_sharpness_geometry`: its closure has at most two complement components, yet `interior (closure slitLogKoenigsDomain) ≠ slitLogKoenigsDomain`.
- `Complex.mem_koenigsBoundedExpSet_slitLogKoenigsDomain_iff`: membership in `koenigsBoundedExpSet slitLogKoenigsDomain` is equivalent to `lam.re = 0`.

**Literature-linked results**

- *theorem, close match* — Verification that the slit horizontal strip is a Koenigs domain with bounded imaginary projection whose closure recovers the full strip, characterizing its bounded exponential frequencies. (5 declarations; Garnett 2007)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*


### Complete Exponential Frequencies on Koenigs Domains: Definitions and Hardy Pullback Bridge

`PaperLib.Dynamics.HolomorphicSemigroup.CompleteFrequenciesBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/CompleteFrequenciesBase.lean) · 31 public theorems · 7 definitions · 973 lines

This module establishes the foundational definitions and Hardy-space pullback bridge for weak-star complete exponential frequencies on Koenigs domains, following Bracci, Gallardo-Gutiérrez, and Yakubovich (*J. Eur. Math. Soc.*, 2024):

1. **Geometric & Frequency Predicates (in Lean with standard axioms)**: `Complex.IsHorizontalStrip`, `Complex.ContainsHorizontalStrip`, `Complex.HasAtMostTwoComplComponents`, `Complex.koenigsBoundedExpSet`, `Complex.DiskHardySpace.ofBoundedHolomorphic`, and `Complex.HasWeakStarCompleteFrequencies`.
2. **Hardy Pullback Density Bridge (in Lean with standard axioms)**: `Complex.HasWeakStarCompleteFrequencies.dense_span_exp_diskHardySpace` (`1 ≤ p < ∞`), proved via M. Riesz Cauchy duality (`1 < p < ∞`) and the contractive `H^2 ↪ H^1` inclusion (`p = 1`).
3. **Cesàro Logarithmic Half-Strip Base Case (in Lean with standard axioms)**: `Complex.dense_span_exp_neg_log_one_sub_diskHardySpace` for `h(z) = -Complex.log (1 - z)`.

**Main declarations**

- `Complex.IsHorizontalStrip`, `Complex.ContainsHorizontalStrip`, `Complex.HasAtMostTwoComplComponents`, `Complex.koenigsBoundedExpSet`, `Complex.DiskHardySpace.ofBoundedHolomorphic`, `Complex.HasWeakStarCompleteFrequencies`
- `Complex.boundaryLp_ofBoundedHolomorphic_ae_eq`, `Complex.tendsto_integral_mul_radial_ofBoundedHolomorphic`, `Complex.boundaryPairing_eq_zero_of_setIntegral_eq`, `Complex.HasWeakStarCompleteFrequencies.dense_span_exp_diskHardySpace`
- `Complex.dense_span_exp_neg_log_one_sub_diskHardySpace`

**Literature-linked results**

- *theorem, close match* — Radial boundary-value theory for bounded holomorphic embeddings into Hardy space and the pullback density bridge from weak-star complete exponential frequencies to norm density in H^p. (12 declarations; Garnett 2007)

**Sources**: [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*; Rudin 1987, *Real and Complex Analysis*; [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*


### Complete Exponential Frequencies on Carathéodory Koenigs Domains

`PaperLib.Dynamics.HolomorphicSemigroup.CompleteFrequenciesCaratheodory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/CompleteFrequenciesCaratheodory.lean) · 4 public theorems · 0 definitions · 1,281 lines

This module proves unconditionally in Lean with standard axioms that every Carathéodory Koenigs domain `Ω ⊆ ℂ` (`interior (closure Ω) = Ω`) with bounded imaginary projection and at most two complementary components in `closure Ωᶜ` satisfies `Complex.HasWeakStarCompleteFrequencies Ω` (Bracci–Gallardo-Gutiérrez–Yakubovich, *J. Eur. Math. Soc.*, 2024, Theorem 1.1) and hence norm-density of bounded exponential pullbacks in `Complex.DiskHardySpace p` (`1 ≤ p < ∞`):

1. **Bounded Pointwise Weak-Star Convergence (`Complex.tendsto_boundaryPairing_of_uniform_bdd_of_tendsto_pointwise`)**: uniformly bounded holomorphic functions on `Metric.ball (0 : ℂ) 1` converging pointwise on the disc converge in the weak-star pairing against every `ψ ∈ L^1(𝕋)`, proved via Fejér–Cesàro `L^1` approximation and Cauchy-integral convergence of Taylor coefficients.
2. **Carathéodory–Farrell Bounded Pointwise Polynomial Approximation (`Complex.caratheodory_farrell_polynomial_approx`)**: for every bounded, nonempty, open, simply connected Carathéodory domain `D ⊆ ℂ` with `interior (closure D) = D` and connected `(closure D)ᶜ`, every bounded holomorphic function on `D` is the pointwise limit on `D` of a uniformly bounded sequence of complex polynomials, proved via decreasing simply connected outer neighborhoods `D_n ⊇ closure D`, Montel + Hurwitz subsequential convergence of normalized Riemann maps, and Runge polynomial approximation.
3. **Complete Frequencies on Carathéodory Koenigs Domains (`Complex.IsKoenigsDomain.hasWeakStarCompleteFrequencies_of_bdd_im`, `Complex.IsKoenigsDomain.dense_span_exp_diskHardySpace_of_bdd_im`)**: combines affine sub-strip rescaling (`Complex.exists_affine_koenigsDomain_subset_piDivFour`), the horizontal-strip resolvent annihilation `Complex.boundaryPairing_sechMulTanhHalfPow_eq_zero`, Carathéodory–Farrell polynomial approximation on `tanhHalf '' Ω₀`, and Hardy pullback duality.

**Main declarations**

- `Complex.tendsto_boundaryPairing_of_uniform_bdd_of_tendsto_pointwise`
- `Complex.caratheodory_farrell_polynomial_approx`
- `Complex.IsKoenigsDomain.hasWeakStarCompleteFrequencies_of_bdd_im`
- `Complex.IsKoenigsDomain.dense_span_exp_diskHardySpace_of_bdd_im`

**Literature-linked results**

- *theorem, close match* — Weak-star convergence of uniformly bounded pointwise-convergent holomorphic functions, Carathéodory-Farrell bounded polynomial approximation, and completeness and Hardy-space density of exponential frequencies on Carathéodory Koenigs domains with bounded imaginary projection. (4 declarations; Farrell 1934)

**Sources**: [Conway 1995](https://doi.org/10.1007/978-1-4612-0817-4), *Functions of One Complex Variable II*; [Rubel & Shields 1964](https://doi.org/10.1007/bf02391768), *Bounded approximation by polynomials*; [Farrell 1934](https://doi.org/10.1090/s0002-9904-1934-06002-6), *On approximation to an analytic function by polynomials*


### Unconditional Complete Frequencies on Horizontal Strips

`PaperLib.Dynamics.HolomorphicSemigroup.CompleteFrequenciesStrip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/CompleteFrequenciesStrip.lean) · 9 public theorems · 2 definitions · 1,401 lines

This module proves, in Lean with standard axioms, that every open horizontal strip `Ω = {w : ℂ | a < w.im ∧ w.im < b}` (`a < b`) satisfies `Complex.HasWeakStarCompleteFrequencies Ω` and hence `Complex.IsHorizontalStrip.dense_span_exp_diskHardySpace` (`1 ≤ p < ∞`).

**Main declarations**

- `Complex.tanhHalf`, `Complex.artanhLog`, `Complex.differentiableOn_tanhHalf_wide`, `Complex.bijOn_tanhHalf_canonStrip`, `Complex.norm_sechEps_bounds`
- `Complex.boundaryPairing_sechMulTanhHalfPow_eq_zero`, `Complex.boundaryPairing_eq_zero_of_ann_mobius_powers`
- `Complex.IsHorizontalStrip.hasWeakStarCompleteFrequencies`, `Complex.IsHorizontalStrip.dense_span_exp_diskHardySpace`

**Literature-linked results**

- *theorem, close match* — Conformal bijection of the canonical strip onto the unit disc, damped sech-weighted Cauchy integral annihilation, and unconditional weak-star frequency completeness and H^p density on open horizontal strips. (7 declarations; Garnett 2007)

**Sources**: Rudin 1987, *Real and Complex Analysis*; [Garnett 2007](https://doi.org/10.1007/0-387-49763-3), *Bounded Analytic Functions*


### Defining Functions of Koenigs Domains

`PaperLib.Dynamics.HolomorphicSemigroup.DefiningFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/DefiningFunction.lean) · 16 public theorems · 3 definitions · 422 lines

This module develops the defining-function parameterization of Koenigs domains, establishing three core results:

1. **Imaginary Projection & Defining Function**: for any subset `Ω ⊆ ℂ`, its imaginary projection `koenigsImRange Ω = Complex.im '' Ω` and defining function `definingFun Ω y = sInf ((fun x : ℝ ↦ (x : ℂ)) '' {x : ℝ | (x : ℂ) + (y : ℂ) * I ∈ Ω})` in `EReal` (`[-∞, +∞]`).
2. **Properties on Koenigs Domains**: for any `IsKoenigsDomain Ω`, `koenigsImRange Ω` is a nonempty open connected interval `I ⊆ ℝ`, `definingFun Ω y < ⊤` on `I` (`= ⊤` outside `I`), `UpperSemicontinuousOn (definingFun Ω) (koenigsImRange Ω)`, `definingFun Ω` is not identically `⊥` when `koenigsImRange Ω = univ`, and `w ∈ Ω ↔ w.im ∈ koenigsImRange Ω ∧ definingFun Ω w.im < (w.re : EReal)`.
3. **Defining-Function Converse**: for any nonempty open connected interval `I ⊆ ℝ` and upper semicontinuous function `ψ : ℝ → EReal` on `I` with `ψ y < ⊤` on `I` and `¬ (I = univ ∧ ∀ y, ψ y = ⊥)`, the epigraph `domainOfDefiningFun I ψ = {w : ℂ | w.im ∈ I ∧ ψ w.im < (w.re : EReal)}` is a Koenigs domain (`IsKoenigsDomain (domainOfDefiningFun I ψ)`) whose imaginary range is `I` and whose defining function agrees with `ψ` on `I`.

**Main declarations**

- `Complex.koenigsImRange`, `Complex.definingFun`, `Complex.domainOfDefiningFun`
- `Complex.IsKoenigsDomain.isOpen_koenigsImRange`, `Complex.IsKoenigsDomain.ordConnected_koenigsImRange`
- `Complex.IsKoenigsDomain.definingFun_lt_top`, `Complex.IsKoenigsDomain.mem_iff_definingFun_lt`, `Complex.IsKoenigsDomain.upperSemicontinuousOn_definingFun`
- `Complex.isKoenigsDomain_domainOfDefiningFun`, `Complex.koenigsImRange_domainOfDefiningFun`, `Complex.definingFun_domainOfDefiningFun`

**Literature-linked results**

- *theorem, close match* — Bijective correspondence between Koenigs domains and upper semicontinuous EReal defining functions on open real intervals, together with the right half-plane model. (11 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Abate 1989](https://openalex.org/W1592478351), *Iteration Theory of Holomorphic Maps on Taut Manifolds*


### Generator Filtrations and Totally Extremal Nets on the Unit Disc

`PaperLib.Dynamics.HolomorphicSemigroup.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/Filtration.lean) · 37 public theorems · 6 definitions · 549 lines

This module develops filtrations of the normalized infinitesimal generator class $\mathcal{G}_0$ on `Metric.ball (0 : ℂ) 1`, strict filtrations via nonempty filtration boundaries, `EReal`-guarded totally extremal functions and nets, the Lindelöf subordination criterion for total extremality via the harmonic minimum principle, and concrete quadratic generator family witnesses.

**Main declarations**

- `Complex.IsGeneratorFiltration`, `Complex.IsStrictGeneratorFiltration`, `Complex.filtrationBoundary`, `Complex.isStrictGeneratorFiltration_of_filtrationBoundary_nonempty`: connected monotone families inside $\mathcal{G}_0$, filtration boundaries, and the boundary criterion for strict filtrations.
- `Complex.IsTotallyExtremalFor`, `Complex.AdmitsTotallyExtremalNet`, `Complex.IsTotallyExtremalFor.csInf_sphere_le`, `Complex.IsTotallyExtremalFor.csInf_sphere_div_le`: `EReal`-guarded directional lower-bound extremality on spheres `Metric.sphere 0 r` ($0 \le r < 1$) and the full open unit disc ($r = 1$), together with real-valued sphere specializations.
- `Complex.csInf_re_mul_dslope_sphere_le_of_isSubordinate`, `Complex.isTotallyExtremalFor_of_forall_isSubordinate`: subordination-based directional infimum comparison on circles and the general subordination criterion for total extremality.
- `Complex.quadGeneratorFamily`, `Complex.isStrictGeneratorFiltration_quadGeneratorFamily`, `Complex.isTotallyExtremalFor_quadGeneratorFamily`, `Complex.admitsTotallyExtremalNet_quadGeneratorFamily`: quadratic generator family furnishing domain-authentic positive and negative witnesses.

**Literature-linked results**

- *theorem, close match* — Boundary criterion for strict generator filtrations and total extremality and counterexample witnesses for the quadratic and constant generator families. (12 declarations; Elin & Shoikhet 2010)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Elin & Shoikhet 2010](https://doi.org/10.1007/978-3-0346-0509-0), *Linearization Models for Complex Dynamical Systems: Topics in Univalent Functions, Functional Equations and Semigroup Theory*


### Horodisks and Semigroups of Finite Shift

`PaperLib.Dynamics.HolomorphicSemigroup.FiniteShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/FiniteShift.lean) · 21 public theorems · 5 definitions · 1,455 lines

This module develops the theory of horodisks in the unit disk, semigroups of finite and infinite shift, basepoint invariance, the parabolic positive-hyperbolic-step consequence, and full-angle inscribed sectors. The logarithmic total speed theorem and concrete witnesses are proved in `PaperLib.Dynamics.HolomorphicSemigroup.FiniteShiftSpeed`.

**Main definitions**

- `Complex.horodisk τ R`: the open horodisk `{z ∈ Metric.ball (0 : ℂ) 1 | ‖τ - z‖ ^ 2 / (1 - ‖z‖ ^ 2) < R}` tangent to the unit circle at `τ`.
- `Complex.IsFiniteShiftSemigroup φ`: `φ` is a non-elliptic holomorphic semigroup for which some orbit `t ↦ φ t z` (`t ≥ 0`) never intersects some horodisk `horodisk (denjoyWolffPt φ) R` (`R > 0`).
- `Complex.IsInfiniteShiftSemigroup φ`: `φ` is a non-elliptic holomorphic semigroup for which every orbit intersects every horodisk centered at `denjoyWolffPt φ`.

**Main theorems**

- `Complex.IsFiniteShiftSemigroup.forall_exists_horodisk_disjoint`: basepoint invariance of finite shift.
- `Complex.IsFiniteShiftSemigroup.isParabolicPHS`: every finite-shift semigroup is parabolic of positive hyperbolic step.
- `Complex.IsFiniteShiftSemigroup.exists_translate_openAngleSector_subset_of_bddBelow`, `Complex.IsFiniteShiftSemigroup.innerArg_eq_pi`, and `Complex.IsFiniteShiftSemigroup.outerArg_eq_pi`: if `φ` is of finite shift with `BddBelow (koenigsImRange (koenigsDomain φ))`, then `koenigsDomain φ` contains translates of every sector `openAngleSector 0 θ` (`θ ∈ (0, π)`), and `innerArg = outerArg = π`.

**Literature-linked results**

- *theorem, close match* — Cayley-transform horodisk identities, basepoint invariance of finite shift, implication that finite-shift semigroups are parabolic of positive hyperbolic step, and full-angle inner and outer sectorial arguments. (14 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Abate 1989](https://openalex.org/W1592478351), *Iteration Theory of Holomorphic Maps on Taut Manifolds*


### Logarithmic Total Speed for Finite-Shift Semigroups

`PaperLib.Dynamics.HolomorphicSemigroup.FiniteShiftSpeed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/FiniteShiftSpeed.lean) · 2 public theorems · 0 definitions · 931 lines

This module proves the logarithmic asymptotic total speed theorem for holomorphic semigroups of finite shift: for every finite-shift semigroup `φ` on the unit disk and every `z ∈ Metric.ball (0 : ℂ) 1`, `Tendsto (fun t ↦ TauCeti.hyperbolicDist z (φ t z) / Real.log t) atTop (𝓝 1)`. It also provides concrete positive and negative witnesses for `IsFiniteShiftSemigroup` and `IsInfiniteShiftSemigroup`.

**Main theorems**

- `Complex.IsFiniteShiftSemigroup.tendsto_hyperbolicDist_div_log`: for every finite-shift semigroup `φ` and every `z ∈ Metric.ball (0 : ℂ) 1`, `Tendsto (fun t ↦ TauCeti.hyperbolicDist z (φ t z) / Real.log t) atTop (𝓝 1)`.
- `Complex.exists_finiteShift_and_infiniteShift_semigroups`: existence of concrete finite-shift and infinite-shift semigroups on `Metric.ball (0 : ℂ) 1`.

**Literature-linked results**

- *theorem, close match* — Logarithmic asymptotic total hyperbolic speed law for finite-shift holomorphic semigroups and concrete witnesses separating finite-shift and infinite-shift semigroups. (2 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Abate 1989](https://openalex.org/W1592478351), *Iteration Theory of Holomorphic Maps on Taut Manifolds*


### One-Parameter Holomorphic Semigroups and Infinitesimal Generators on the Unit Disc

`PaperLib.Dynamics.HolomorphicSemigroup.Generator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/Generator.lean) · 78 public theorems · 8 definitions · 1,289 lines

This module develops continuous one-parameter holomorphic semigroups on `Metric.ball (0 : ℂ) 1` and their infinitesimal generators: semigroup and generator predicates with uniqueness and equilibrium invariance, the Berkson–Porta representation and its full uniqueness at interior and boundary Denjoy–Wolff points, the normalized generator class $\mathcal{G}_0$, and the starlike Koenigs linearizer with the canonical ODE-constructed semigroup and `List.TFAE` characterization of $\mathcal{G}_0$.

**Main declarations**

- `Complex.IsHolomorphicSemigroup`, `Complex.IsInfinitesimalGeneratorOf`, `Complex.IsInfinitesimalGenerator`, `Complex.IsInfinitesimalGeneratorOf.eqOn`, `Complex.IsInfinitesimalGeneratorOf.apply_eq_of_map_eq_zero`, `Complex.expNegSemigroup`: holomorphic semigroups, infinitesimal generators, uniqueness, equilibrium invariance, and positive/negative witnesses.
- `Complex.HasBerksonPortaRepr`, `Complex.HasBerksonPortaRepr.tau_eq_of_ne_zero`, `Complex.HasBerksonPortaRepr.eqOn_of_ne_zero`: the Berkson–Porta factorization and full uniqueness on `Metric.closedBall 0 1` whenever `f` is not identically zero on `Metric.ball 0 1`.
- `Complex.IsNormalizedGenerator`, `Complex.isNormalizedGenerator_iff_re_div_pos`, `Complex.isNormalizedGenerator_iff_hasBerksonPortaRepr_zero`: the normalized generator class $\mathcal{G}_0$ and its Carathéodory / Berkson–Porta characterizations.
- `Complex.starlikeLinearizer`, `Complex.mul_deriv_starlikeLinearizer_eq`, `Complex.exists_rotated_ode_flow_of_re_exp_mul_nonneg`, `Complex.injOn_starlikeLinearizer`, `Complex.exp_neg_mul_starlikeLinearizer_mem_image`, `Complex.semigroupOfCaratheodory`, `Complex.isHolomorphicSemigroup_semigroupOfCaratheodory`, `Complex.IsNormalizedGenerator.isInfinitesimalGeneratorOf_semigroupOfCaratheodory`, `Complex.eq_semigroupOfCaratheodory_of_isInfinitesimalGeneratorOf`, `Complex.isNormalizedGenerator_iff_exists_semigroup`, `Complex.isNormalizedGenerator_tfae`: starlike Koenigs linearization, rotated ODE flows, univalence and sector invariance, canonical semigroup construction and uniqueness, and the `List.TFAE` characterization of $\mathcal{G}_0$.

**Literature-linked results**

- *theorem, close match* — Foundational semigroup regularity, uniqueness of generated semigroups, starlike linearization, and equivalent characterizations of normalized infinitesimal generators. (13 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Shoikhet 2001](https://doi.org/10.1007/978-94-015-9632-9), *Semigroups in Geometrical Function Theory*; [Berkson & Porta 1978](https://doi.org/10.1307/mmj/1029002009), *Semigroups of analytic functions and composition operators*


### Koenigs Functions and Koenigs Domains of Non-Elliptic Holomorphic Semigroups

`PaperLib.Dynamics.HolomorphicSemigroup.Koenigs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/Koenigs.lean) · 31 public theorems · 8 definitions · 1,394 lines

Flags: 2 formalization caveats

This module develops the Berkson–Porta generator existence theorem for general continuous one-parameter holomorphic semigroups on `Metric.ball (0 : ℂ) 1` together with Koenigs linearization and the Riemann-mapping characterization of Koenigs domains for non-elliptic semigroups:

1. **Generator Existence, Univalence & Velocity Bridge**: every `IsHolomorphicSemigroup φ` admits an infinitesimal generator `f` (`IsInfinitesimalGeneratorOf f φ`, Berkson–Porta 1978), equivalently a holomorphic velocity `G = -f` (`HasHolomorphicVelocity φ G`, $\partial_t \varphi_t = G \circ \varphi_t$), and every `φ t` (`t ≥ 0`) is univalent on `Metric.ball (0 : ℂ) 1`.
2. **Non-Elliptic Semigroups, Koenigs Functions & Koenigs Domains**: `IsNonEllipticSemigroup φ`, boundary Denjoy–Wolff point `denjoyWolffPt φ`, existence and additive-constant uniqueness of the Koenigs function `koenigsMap φ` (`h (φ t z) = h z + t`), and characterization of `IsKoenigsDomain Ω` (open, nonempty, simply connected, proper in `ℂ`, starlike at `+∞`) together with the Riemann-mapping converse `IsKoenigsDomain.exists_semigroup`.

**Main declarations**

- `Complex.IsHolomorphicSemigroup.exists_isInfinitesimalGeneratorOf`, `Complex.HasHolomorphicVelocity`, `Complex.semigroupVelocity`, `Complex.IsHolomorphicSemigroup.injOn`, `Complex.IsNonEllipticSemigroup`
- `Complex.denjoyWolffPt`, `Complex.IsKoenigsMap`, `Complex.koenigsMap`, `Complex.IsKoenigsMap.exists_add_const_of_isNonEllipticSemigroup`, `Complex.koenigsDomain`, `Complex.IsKoenigsDomain`, `Complex.IsKoenigsDomain.exists_semigroup_of_mem`, `Complex.IsKoenigsDomain.exists_semigroup`

**Literature-linked results**

- *theorem, close match* — Existence of infinitesimal generators and univalence of holomorphic semigroups on the unit disc, boundary Denjoy-Wolff representation for non-elliptic semigroups, and existence, additive uniqueness, and realizability of Koenigs maps and Koenigs domains. (14 declarations; Berkson & Porta 1978)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Cowen 1981](https://doi.org/10.1090/s0002-9947-1981-0607108-9), *Iteration and the Solution of Functional Equations for Functions Analytic in the Unit Disk*; [Berkson & Porta 1978](https://doi.org/10.1307/mmj/1029002009), *Semigroups of analytic functions and composition operators*


### Geometric Classification of Non-Elliptic Semigroups via Koenigs Domains

`PaperLib.Dynamics.HolomorphicSemigroup.KoenigsClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/KoenigsClassification.lean) · 20 public theorems · 5 definitions · 829 lines

This module develops Section 5 of the Koenigs domain theory for non-elliptic holomorphic semigroups on `Metric.ball (0 : ℂ) 1` (Bracci–Contreras–Díaz-Madrigal 2020, Chapters 8–9; Betsakos–Karamanlis 2025, `sec:prereq`):

1. **Hyperbolic vs Parabolic Trichotomy & Automorphism Groups**:
- `IsHyperbolicSemigroup φ` (`0 < spectralValue φ`) vs `IsParabolicSemigroup φ` (`spectralValue φ = 0`).
- `IsSemigroupGroup φ` (every `φ t` is a bijection of `ball 0 1`) holds iff `koenigsDomain φ` is invariant under backward horizontal translations `w ↦ w - (t : ℂ)` for all `t ≥ 0`.
2. **Parabolic Positive vs Zero Hyperbolic Step (`IsParabolicPHS` vs `IsParabolic0HS`)**:
- `IsParabolicPHS φ`: parabolic and `koenigsImRange (koenigsDomain φ)` is bounded below or bounded above (contained in a horizontal half-plane).
- `IsParabolic0HS φ`: parabolic and `koenigsImRange (koenigsDomain φ) = univ` (contained in a horizontal slit plane, `IsParabolic0HS.imRange_eq_univ_and_exists_slit`).
3. **Minimal Horizontal Strip Theorem**:
- Two-sided spectral bounds via logarithmic half-strip embeddings and exponential-Cayley strip projections (`spectralValue_le_pi_div_of_Icc_subset`, `pi_div_le_spectralValue_of_subset_strip`).
- `IsNonEllipticSemigroup.isHyperbolic_iff_bdd_koenigsImRange`: `φ` is hyperbolic if and only if `koenigsImRange (koenigsDomain φ)` is bounded below and bounded above.
- `IsHyperbolicSemigroup.koenigsImRange_width_eq`: for hyperbolic `φ`, `koenigsImRange (koenigsDomain φ) = Ioo (sInf ...) (sSup ...)` of width `sSup - sInf = Real.pi / spectralValue φ`.

**Main declarations**

- `Complex.IsHyperbolicSemigroup`, `Complex.IsParabolicSemigroup`, `Complex.IsNonEllipticSemigroup.hyperbolic_or_parabolic`
- `Complex.IsSemigroupGroup`, `Complex.IsNonEllipticSemigroup.isSemigroupGroup_iff_sub_mem`
- `Complex.IsParabolicPHS`, `Complex.IsParabolic0HS`, `Complex.IsParabolic0HS.imRange_eq_univ_and_exists_slit`
- `Complex.IsNonEllipticSemigroup.isHyperbolic_iff_bdd_koenigsImRange`, `Complex.IsHyperbolicSemigroup.koenigsImRange_width_eq`
- `Complex.exists_hyperbolic_and_parabolic_semigroups`

**Literature-linked results**

- *theorem, close match* — Hyperbolic-parabolic trichotomy, backward-translation characterization of automorphism groups, strip-width bounds for the spectral value, and exact width formula for hyperbolic Koenigs domains. (9 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Contreras & Díaz-Madrigal 2005](https://doi.org/10.2140/pjm.2005.222.253), *Analytic flows on the unit disk: angular derivatives and boundary fixed points*


### Inner and Outer Sectorial Arguments of Koenigs Domains

`PaperLib.Dynamics.HolomorphicSemigroup.SectorArguments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/SectorArguments.lean) · 55 public theorems · 8 definitions · 788 lines

Flags: 3 formalization caveats

This module develops the sectorial geometry and inner/outer angular invariants of planar domains starlike at infinity (Kourou–Theodosiadis–Zarvalis 2025, Section 3; Betsakos–Karamanlis 2025, `eq:inner argument`–`eq:lower outer argument`), building directly on the canonical angular sectors `Complex.openAngleSector`, `Complex.closedAngleSector`, `Complex.halfOpenAngleSectorLeft`, and `Complex.halfOpenAngleSectorRight` from `PaperLib.Analysis.Complex.ConformalGreen`:

1. **PHS Inner and Outer Sectorial Arguments**:
- `innerArg Ω := sSup ({0} ∪ {θ ∈ Ioc 0 π | ∃ q : ℂ, (q + ·) '' openAngleSector 0 θ ⊆ Ω})`
- `outerArg Ω := sInf {θ ∈ Ioc 0 π | ∃ q : ℂ, Ω ⊆ (q + ·) '' openAngleSector 0 θ}`
- Ordering `0 ≤ innerArg Ω ≤ outerArg Ω ≤ π` for domains contained in an upper half-plane `q₀ + openAngleSector 0 π` with `Ω.Nonempty`, existence of inscribed sectors for all `θ ∈ Ioo 0 (innerArg Ω)` and circumscribed sectors for all `θ ∈ Ioo (outerArg Ω) π`, translation invariance, monotonicity, and exact evaluation on `openAngleSector 0 α` (`0 < α ≤ π`).
2. **0HS Lower, Upper, and Total Sectorial Arguments**:
- Using `Ω⁻ = Ω ∩ openAngleSector (-π) 0` and `Ω⁺ = Ω ∩ openAngleSector 0 π`: `lowerInnerArg Ω`, `lowerOuterArg Ω`, `upperInnerArg Ω`, `upperOuterArg Ω`, `totalInnerArg Ω := lowerInnerArg Ω + upperInnerArg Ω`, and `totalOuterArg Ω := lowerOuterArg Ω + upperOuterArg Ω`.
- Ordering `0 ≤ lowerInnerArg Ω ≤ lowerOuterArg Ω ≤ π`, `0 ≤ upperInnerArg Ω ≤ upperOuterArg Ω ≤ π`, `0 ≤ totalInnerArg Ω ≤ totalOuterArg Ω ≤ 2 * π`, inscribed/circumscribed sector extraction, and exact evaluation on `openAngleSector (-α) β` (`0 < α ≤ π`, `0 < β ≤ π`).

**Main declarations**

- `Complex.innerArg`, `Complex.outerArg`, `Complex.innerArg_nonneg`, `Complex.innerArg_le_pi`, `Complex.outerArg_nonneg`, `Complex.outerArg_le_pi`, `Complex.innerArg_le_outerArg`, `Complex.exists_translate_openAngleSector_subset_of_lt_innerArg`, `Complex.exists_subset_translate_openAngleSector_of_outerArg_lt`, `Complex.innerArg_openAngleSector`, `Complex.outerArg_openAngleSector`
- `Complex.lowerInnerArg`, `Complex.lowerOuterArg`, `Complex.upperInnerArg`, `Complex.upperOuterArg`, `Complex.totalInnerArg`, `Complex.totalOuterArg`, `Complex.lowerInnerArg_le_lowerOuterArg`, `Complex.upperInnerArg_le_upperOuterArg`, `Complex.totalInnerArg_le_totalOuterArg`, `Complex.exists_translate_openAngleSector_subset_of_lt_lowerInnerArg`, `Complex.exists_subset_translate_openAngleSector_of_lowerOuterArg_lt`, `Complex.exists_translate_openAngleSector_subset_of_lt_upperInnerArg`, `Complex.exists_subset_translate_openAngleSector_of_upperOuterArg_lt`, `Complex.lowerInnerArg_openAngleSector`, `Complex.lowerOuterArg_openAngleSector`, `Complex.upperInnerArg_openAngleSector`, `Complex.upperOuterArg_openAngleSector`, `Complex.totalInnerArg_openAngleSector`, `Complex.totalOuterArg_openAngleSector`

**Literature-linked results**

- *theorem, close match* — Bounds, monotonicity, inner-outer ordering inequalities, extremal sector extraction, and exact evaluation on canonical angular sectors. (17 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*


### Spectral Value and Total Speed of Non-Elliptic Semigroups

`PaperLib.Dynamics.HolomorphicSemigroup.SpectralValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/SpectralValue.lean) · 9 public theorems · 1 definitions · 926 lines

Flags: 1 formalization caveat

This module develops Section 4 of the Koenigs domain theory for non-elliptic holomorphic semigroups on `Metric.ball (0 : ℂ) 1` (Bracci–Contreras–Díaz-Madrigal 2020, Chapters 8–9; Betsakos–Karamanlis 2025, `sec:prereq`):

1. **Julia's Horocycle Monotonicity & Continuous-Time Denjoy–Wolff Convergence**:
- Strict absence of interior fixed points (`IsNonEllipticSemigroup.apply_ne_self`).
- Monotonicity of `t ↦ ((denjoyWolffPt φ + φ t z) / (denjoyWolffPt φ - φ t z)).re` via the identity `d/dt C(φ_t(z)) = 2 q(φ_t(z))`.
- Locally uniform convergence `φ t → denjoyWolffPt φ` on `ball 0 1` as `t → +∞`.
2. **Angular Derivative Chain Rule, Spectral Value, and Semigroup Cocycle**:
- General chain rule `HasAngularDerivAt.comp` for holomorphic self-maps of `ball 0 1`.
- Spectral value `spectralValue φ ≥ 0` and exact angular derivative formula `HasAngularDerivAt (φ t) (denjoyWolffPt φ) (denjoyWolffPt φ) (Real.exp (-spectralValue φ * t))` for all `t ≥ 0`.
3. **Total Speed Theorem**:
- `TauCeti.hyperbolicDist z (φ t z) / t → spectralValue φ / 2` as `t → +∞` for every `z ∈ ball 0 1`.

**Main declarations**

- `Complex.spectralValue`, `Complex.spectralValue_def`, `Complex.spectralValue_nonneg`
- `Complex.HasAngularDerivAt.comp`
- `Complex.IsNonEllipticSemigroup.re_cayley_denjoyWolffPt_mono`
- `Complex.IsNonEllipticSemigroup.tendstoLocallyUniformlyOn_denjoyWolffPt`, `Complex.IsNonEllipticSemigroup.tendsto_denjoyWolffPt`
- `Complex.IsNonEllipticSemigroup.hasAngularDerivAt_denjoyWolffPt`
- `Complex.IsNonEllipticSemigroup.tendsto_hyperbolicDist_div`

**Literature-linked results**

- *theorem, close match* — Absence of interior fixed points, horocycle monotonicity, locally uniform convergence to the Denjoy-Wolff point, angular-derivative chain rule and exponential cocycle, and linear total hyperbolic speed governed by the spectral value. (8 declarations; Bracci, Contreras & Díaz-Madrigal 2020)

**Sources**: [Bracci, Contreras & Díaz-Madrigal 2020](https://doi.org/10.1007/978-3-030-36782-4), *Continuous Semigroups of Holomorphic Self-maps of the Unit Disc*; [Abate 1989](https://openalex.org/W1592478351), *Iteration Theory of Holomorphic Maps on Taut Manifolds*


### Exponentially Squeezing Semigroups and Sectorial Analytic Extensions

`PaperLib.Dynamics.HolomorphicSemigroup.Squeezing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HolomorphicSemigroup/Squeezing.lean) · 66 public theorems · 7 definitions · 1,002 lines

Flags: 3 formalization caveats

This module develops quantitative squeezing and sectorial analyticity criteria for continuous one-parameter holomorphic semigroups on `Metric.ball (0 : ℂ) 1`: exponentially squeezing semigroups and their generator characterization via `Re(dslope f 0 z)`, function and class squeezing ratios $K(f)$ and $K(\mathcal{F})$ with sharpness, open complex sectors, sectorial analytic extensions, the Elin–Shoikhet–Tarkhanov characterization of sectorial extendability via `|(dslope f 0 z).arg|`, and the class argument supremum constant $B(\mathcal{F})$ with maximality of the extension angle.

**Main declarations**

- `Complex.IsExponentiallySqueezing`, `Complex.isExponentiallySqueezing_iff_re_dslope_ge`, `Complex.isExponentiallySqueezing_iff_re_div_ge`, `Complex.isExponentiallySqueezing_tfae`.
- `Complex.functionSqueezingConstant`, `Complex.squeezingConstant`, `Complex.isExponentiallySqueezing_iff_le_functionSqueezingConstant`, `Complex.isExponentiallySqueezing_squeezingConstant_of_mem`, `Complex.exists_not_isExponentiallySqueezing_of_squeezingConstant_lt`.
- `Complex.openSector`, `Complex.isOpen_openSector`, `Complex.isConnected_openSector`, `Complex.convex_openSector`, `Complex.HasSectorAnalyticExtension`, `Complex.sectorFlowOfCaratheodory`.
- `Complex.hasSectorAnalyticExtension_semigroupOfCaratheodory_iff`, `Complex.hasSectorAnalyticExtension_iff_abs_arg_dslope_le`, `Complex.hasSectorAnalyticExtension_iff_abs_arg_div_le`, `Complex.hasSectorAnalyticExtension_tfae`, `Complex.exists_isInfinitesimalGeneratorOf_hasSectorAnalyticExtension_not_abs_arg_div_le`.
- `Complex.argSupConstant`, `Complex.hasSectorAnalyticExtension_of_argSupConstant_lt_one`, `Complex.exists_not_hasSectorAnalyticExtension_of_gt`.

**Literature-linked results**

- *theorem, close match* — Equivalent generator characterizations of exponential squeezing and sectorial analytic extension, sharpness of the squeezing and argument supremum constants, and maximality of the extension sector angle. (14 declarations; Elin & Shoikhet 2010)

**Sources**: [Elin & Shoikhet 2010](https://doi.org/10.1007/978-3-0346-0509-0), *Linearization Models for Complex Dynamical Systems: Topics in Univalent Functions, Functional Equations and Semigroup Theory*; [Shoikhet 2001](https://doi.org/10.1007/978-94-015-9632-9), *Semigroups in Geometrical Function Theory*


