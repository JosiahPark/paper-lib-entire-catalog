# Rational Map

Area `PaperLib.Dynamics.RationalMap` of DeepMind's PaperLib: 5 modules, 245 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HolomorphicIndexFatouShish/HolomorphicIndexFormula` | 42 | Projective Holomorphic Fixed-Point Formula, Fatou Bounds, and Explicit Multiplier Spectra |
| `MultiplierDegree/CriticalBasin` | 38 | Fixed Points, Critical Points, Riemann–Hurwitz, and Local Attracting Basins |
| `MultiplierDegree/PeriodicMultiplier` | 77 | Rational Self-Maps on the Projective Line: Degree, Chart Derivatives, and Multipliers |
| `SidePairingPolygonInterop/SidePairingCycle` | 64 | Hyperbolic Polygon Side Pairings, Vertex-Cycle Partitions, and Parabolic Cusp Collar Annuli |
| `UnitDiscResidueDynInterop/DiscResidueBridge` | 24 | Unit-Disc Cauchy–Riemann Adjoint Pairings and Rational Fixed-Point Residues |

### Projective Holomorphic Fixed-Point Formula, Fatou Bounds, and Explicit Multiplier Spectra

`PaperLib.Dynamics.RationalMap.HolomorphicIndexFatouShish.HolomorphicIndexFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalMap/HolomorphicIndexFatouShish/HolomorphicIndexFormula.lean) · 42 public theorems · 6 definitions · 1,429 lines

Flags: 1 formalization caveat

This module develops the global projective holomorphic fixed-point formula on $\mathbb{P}^1(\mathbb{C})$ for rational maps of arbitrary multiplicity, Fatou's fixed-point bounds, periodic-point counting with multiplicity, and explicit multiplier spectra for power, Chebyshev, and Lattès rational maps, under standard Lean axioms.

**Main results**

- `PaperLib.Dynamics.MooreMyhillFatouBowen.ratHolomorphicIndex` and `ratHolomorphicIndex_conjugateGL`: projective holomorphic fixed-point index on `PaperLib.Dynamics.RationalSelfMap ℂ` with Möbius invariance.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.rationalMap_holomorphicFixedPoint_sumEqOne`: global residue sum $\sum_{z \in \mathrm{Fix}(\varphi)} \iota(\varphi, z) = 1$ on $\mathbb{P}^1(\mathbb{C})$.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.rationalMap_nonrepellingFixedPoint_exists`, `rationalMap_repellingOrParabolicOneFixedPoint_exists`, and `rationalMap_not_all_attracting`: Fatou's fixed-point bounds plus the strictly repelling sharpness witness `lattesTwoRatMap ℂ`.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.periodicPoints_card_with_multiplicity`: exact $d^n + 1$ periodic-point count with multiplicity over algebraically closed fields.
- `PaperLib.Dynamics.MooreMyhillFatouBowen.lattesChebyshev_multiplierSpectrum_explicit`: explicit periodic multiplier spectra for `powerRatMap`, `chebyshevRatMap`, `lattesTwoRatMap`, and `ellipticLattesRatMap`.

**Literature-linked results**

- *theorem, exact match* — Concrete power, Chebyshev, and Lattès rational self-maps of ℙ¹(ℂ) and their evaluation/iteration formulas. (22 declarations; Milnor 2006; Beardon 1991; Silverman 2007)
- *theorem, exact match* — Holomorphic fixed-point index ratHolomorphicIndex, GL₂ conjugacy invariance, fixed-point index sum formula ∑ ι(z) = 1, existence of nonrepelling and repelling/parabolic fixed points, and periodic-point multiplicity counts. (20 declarations; Milnor 2006; Beardon 1991; Fatou 1919; Fatou 1920)

**Sources**: Milnor 2006, *Dynamics in One Complex Variable*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Fatou 1919](https://doi.org/10.24033/bsmf.998), *Sur les équations fonctionnelles*; [Fatou 1920](https://doi.org/10.24033/bsmf.1008), *Sur les équations fonctionnelles*; [Shishikura 1987](https://doi.org/10.24033/asens.1522), *On the quasiconformal surgery of rational functions*


### Fixed Points, Critical Points, Riemann–Hurwitz, and Local Attracting Basins

`PaperLib.Dynamics.RationalMap.MultiplierDegree.CriticalBasin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalMap/MultiplierDegree/CriticalBasin.lean) · 38 public theorems · 9 definitions · 913 lines

This module develops projective fixed-point and critical-point multiplicity theory and quantitative local attracting basins for non-constant rational self-maps on $\mathbb{P}^1(K)$, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.RationalSelfMap.fixPoly`, `PaperLib.Dynamics.RationalSelfMap.fixPolyAtInfty`, `PaperLib.Dynamics.RationalSelfMap.fixMultiplicityAtInfty`: finite and inversion-chart fixed-point polynomials and projective fixed-point multiplicity at `∞`.
- `PaperLib.Dynamics.RationalSelfMap.critPolyAtInfty`, `PaperLib.Dynamics.RationalSelfMap.critMultiplicityAtInfty`, `PaperLib.Dynamics.RationalSelfMap.critMultiplicity`: inversion-chart critical polynomial and projective critical-point multiplicity on `OnePoint K`.
- `PaperLib.Dynamics.inversionGL`: the coordinate-inversion matrix in `GL (Fin 2) K`.
- `PaperLib.Dynamics.squaringRatMap`, `PaperLib.Dynamics.joukowskyRatMap`: the degree-$2$ squaring and Joukowsky rational self-maps.

**Main results**

- `PaperLib.Dynamics.RationalSelfMap.card_fixedPoints_with_multiplicity`, `PaperLib.Dynamics.RationalSelfMap.sum_fixedPoints_rootMultiplicity`: Beardon's exact `φ.deg + 1` fixed-point count with multiplicity over algebraically closed fields.
- `PaperLib.Dynamics.RationalSelfMap.critMultiplicity_conjugateGL_inversionGL`, `PaperLib.Dynamics.RationalSelfMap.wronskianPoly_ne_zero`, `PaperLib.Dynamics.RationalSelfMap.riemannHurwitz_criticalPointCount`, `PaperLib.Dynamics.RationalSelfMap.sum_criticalPoints_rootMultiplicity`: inversion-chart invariance, Wronskian nonvanishing, and the Riemann–Hurwitz `2 * φ.deg - 2` critical-point count in characteristic zero.
- `PaperLib.Dynamics.RationalSelfMap.hasDerivAt_evalFinite`, `PaperLib.Dynamics.RationalSelfMap.isAttractingFixedPt_evalFinite`, `PaperLib.Dynamics.RationalSelfMap.isSuperattractingFixedPt_evalFinite`, `PaperLib.Dynamics.RationalSelfMap.exists_linearAttractingBasin`, `PaperLib.Dynamics.RationalSelfMap.exists_quadraticSuperattractingBasin`, `PaperLib.Dynamics.RationalSelfMap.exists_periodicAttractingBasin`: complex differentiability and quantitative local linear, quadratic superattracting, and periodic attracting basins over `ℂ`.

**Literature-linked results**

- *theorem, exact match* — Fixed-point polynomials, fixed-point multiplicity at ∞, and Beardon's exact deg(φ) + 1 fixed-point count with multiplicity. (11 declarations; Beardon 1991; Milnor 2006; Silverman 2007)
- *theorem, exact match* — Critical-point multiplicities at finite points and ∞, Wronskian nonvanishing, inversion conjugacy, and the Riemann–Hurwitz 2d − 2 critical-point count. (16 declarations; Beardon 1991; Milnor 2006; Carleson & Gamelin 1993)
- *theorem, exact match* — Attracting and superattracting fixed points, local derivatives/basins, and squaring/Joukowsky rational-map witnesses. (11 declarations; Beardon 1991; Milnor 2006; Fatou 1919)

**Sources**: [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; Milnor 2006, *Dynamics in One Complex Variable*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Fatou 1919](https://doi.org/10.24033/bsmf.998), *Sur les équations fonctionnelles*


### Rational Self-Maps on the Projective Line: Degree, Chart Derivatives, and Multipliers

`PaperLib.Dynamics.RationalMap.MultiplierDegree.PeriodicMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalMap/MultiplierDegree/PeriodicMultiplier.lean) · 77 public theorems · 18 definitions · 1,402 lines

Flags: 1 formalization caveat

This module develops non-constant rational self-maps `φ = P / Q : ℙ¹(K) → ℙ¹(K)` over a field `K` using `OnePoint K` and `OnePoint.instMulActionPGL` from `Mathlib`/`TauCeti`, `Polynomial.wronskian`, and `Polynomial.reflect`, proved under standard Lean axioms:

- `PaperLib.Dynamics.RationalSelfMap` and `evalOnePoint` / `evalProjective`, intertwined by `OnePoint.equivProjectivization`.
- `PaperLib.Dynamics.rationalDegree_comp_eq_mul` and `PaperLib.Dynamics.RationalSelfMap.comp_evalOnePoint` via `PaperLib.Dynamics.homSubst`.
- `PaperLib.Dynamics.RationalSelfMap.chartDeriv` and `PaperLib.Dynamics.RationalSelfMap.chartDeriv_comp`: two-chart Wronskian derivative satisfying the global chain rule everywhere on `OnePoint K`.
- `PaperLib.Dynamics.periodicMultiplier_conjugacyInvariant` and `PaperLib.Dynamics.RationalSelfMap.periodicMultiplier_pglInvariant`: `GL₂(K)` and `PGL₂(K)` invariance of periodic cycle multipliers on `OnePoint K`.

**Main declarations**

- `PaperLib.Dynamics.RationalSelfMap`, `PaperLib.Dynamics.homEval`, `PaperLib.Dynamics.homSubst`, `PaperLib.Dynamics.rationalDegree_comp_eq_mul`, `PaperLib.Dynamics.RationalSelfMap.comp_evalOnePoint`, `PaperLib.Dynamics.RationalSelfMap.id`, `PaperLib.Dynamics.RationalSelfMap.inv`, `PaperLib.Dynamics.RationalSelfMap.ofGL`, `PaperLib.Dynamics.RationalSelfMap.iterate`
- `PaperLib.Dynamics.wronskian_reflect_eq`, `PaperLib.Dynamics.wronskian_homSubst_eq`, `PaperLib.Dynamics.RationalSelfMap.wronskianPoly`, `PaperLib.Dynamics.RationalSelfMap.wronskianPoly_coeff_top`, `PaperLib.Dynamics.RationalSelfMap.chartDeriv`, `PaperLib.Dynamics.RationalSelfMap.chartDeriv_comp`
- `PaperLib.Dynamics.RationalSelfMap.cycleMultiplier`, `PaperLib.Dynamics.RationalSelfMap.cycleMultiplier_eq_chartDeriv_iterate`, `PaperLib.Dynamics.RationalSelfMap.cycleMultiplier_evalOnePoint`, `PaperLib.Dynamics.periodicMultiplier_conjugacyInvariant`, `PaperLib.Dynamics.RationalSelfMap.periodicMultiplier_pglInvariant`

**Literature-linked results**

- *theorem, exact match* — Wronskian polynomials, coordinate chart derivatives on ℙ¹, periodic-cycle multipliers, and GL₂ Möbius conjugacy invariance. (29 declarations; Beardon 1991; Milnor 2006; Carleson & Gamelin 1993)
- *theorem, exact match* — RationalSelfMap coprime polynomial pairs, degree, finite/OnePoint/projective evaluation, scalar normalization, Möbius maps, composition, and iteration. (48 declarations; Beardon 1991; Milnor 2006; Silverman 2007)

**Sources**: [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*; Milnor 2006, *Dynamics in One Complex Variable*; [Carleson & Gamelin 1993](https://doi.org/10.1007/978-1-4612-4364-9), *Complex Dynamics*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*


### Hyperbolic Polygon Side Pairings, Vertex-Cycle Partitions, and Parabolic Cusp Collar Annuli

`PaperLib.Dynamics.RationalMap.SidePairingPolygonInterop.SidePairingCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalMap/SidePairingPolygonInterop/SidePairingCycle.lean) · 64 public theorems · 6 definitions · 1,066 lines

This module establishes the geometric and conformal interoperability bridge between convex hyperbolic polygons with ideal vertices (`TauCeti.UpperHalfPlane.ConvexPolygon`), their Poincaré side pairings and vertex-cycle decompositions (`TauCeti.UpperHalfPlane.ConvexPolygon.SidePairing`), parabolic-cusp local horodisc tilings (`ParabolicCycle`, `HorodiscChart`), punctured-sphere cylindrical end lifts (`TauCeti.ThricePuncturedSphere.Puncture.cylindricalEndLift`), and conformal annulus rigidity and Grötzsch distortion (`Complex.IsConformalAnnulus`, `Complex.ringModulus`, `Complex.IsEssentialSubannulus`).

**Main declarations**

- `PaperLib.Analysis.PolygonAnnulusHardyInterop.convexPolygon_sideGeodesic_halfPlaneInter`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.convexPolygon_smul_equivariant`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.convexPolygon_rotate_invariant`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.convexPolygon_geodesicConvex`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.convexPolygon_isCompact_iff_forall_isLeft`: half-plane intersection, interior/frontier/side characterization, `PSL(2, ℝ)` equivariance, cyclic relabelling invariance, geodesic convexity, and finite/ideal vertex characterizations of convex hyperbolic polygons.
- `PaperLib.Analysis.PolygonAnnulusHardyInterop.partialCycleMap_iterate_cycleFixed_simp`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.cycleMap_iterate_next_conj`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.cycleMap_conj_of_mem_cycle`: simp-safe cycle fixed-point identities and cycle-map conjugacy along partial cycle products.
- `PaperLib.Analysis.PolygonAnnulusHardyInterop.sidePairing_cycleLength_orbitPartition`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.sidePairing_sum_orbitPartition`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.sidePairing_cycleLength_dvd_of_iterate_eq`: finiteness, orbit invariance, disjoint orbit partition by `cycleRepresentatives` summing to `n`, orbit-sum identities, and period divisibility.
- `PaperLib.Analysis.PolygonAnnulusHardyInterop.horoballBand`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.cuspQuotientExp`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.cuspCollarAnnulus`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.cuspCollarAnnulus_eq_openAnnulusAt`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.ringModulus_cuspCollarAnnulus`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.isEssentialSubannulus_cuspCollarAnnulus`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.image_cylindricalEndLift_eq_openAnnulusAt`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.parabolicCusp_collarAnnulus_compatible`: horoball bands, parabolic quotient exponential projection, exact conformal collar annulus identification and ring modulus `(y₂ - y₁) / w`, Grötzsch superadditivity, cylindrical-end equivalence (`cuspCollar_isBiholomorphicEquiv_cylindricalEndLift_iff`), and compatibility with parabolic vertex cycles and Poincaré tiling charts.
- `PaperLib.Analysis.PolygonAnnulusHardyInterop.cuspCollarAnnulus_degenerate_of_le`, `PaperLib.Analysis.PolygonAnnulusHardyInterop.cuspCollarAnnulus_degenerate_of_width_zero`: degenerate threshold sharpness lemmas for height collapse and zero period.

**Literature-linked results**

- *theorem, exact match* — Convex hyperbolic polygons, geodesic side half-planes, angle sums, compact cores minus horodiscs, cusp collar annuli, and degenerate threshold sharpness. (43 declarations; Beardon 1983; Ratcliffe 2006)
- *theorem, exact match* — Poincaré side-pairing vertex cycles, cycle transformations, orbit partitions, cycle angle sums, and elliptic/parabolic vertex-cycle classification. (21 declarations; Maskit 1971; Beardon 1983; Ratcliffe 2006)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Ratcliffe 2006](https://doi.org/10.1007/978-0-387-47322-2), *Foundations of Hyperbolic Manifolds*; [Maskit 1971](https://doi.org/10.1016/s0001-8708(71)80003-8), *On Poincaré's theorem for fundamental polygons*


### Unit-Disc Cauchy–Riemann Adjoint Pairings and Rational Fixed-Point Residues

`PaperLib.Dynamics.RationalMap.UnitDiscResidueDynInterop.DiscResidueBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/RationalMap/UnitDiscResidueDynInterop/DiscResidueBridge.lean) · 24 public theorems · 1 definitions · 730 lines

This module bridges the Fredholm adjoint pairing for the Cauchy–Riemann operator on the unit disc (`TauCeti.unitDiscCauchyRiemannData`, `TauCeti.unitDiscAdjointPairing`, `TauCeti.unitDiscCauchyRiemannRange`) with meromorphic contour residues (`TauCeti.Contour.residue`) and fixed-point holomorphic index theory for holomorphic and rational self-maps of the unit disc. All results are proved under standard Lean axioms.

**Main results**

- `PaperLib.Analysis.DiscResidueTorusFourInterop.holomorphicDiscData`: embeds any `C²` function on the closed unit disc into `TauCeti.unitDiscCauchyRiemannData`.
- `PaperLib.Analysis.DiscResidueTorusFourInterop.unitDiscAdjointPairing_holomorphicEval` and `PaperLib.Analysis.DiscResidueTorusFourInterop.unitDiscAdjointPairing_holomorphic_eq_residue`: evaluates the adjoint pairing against any holomorphic disc datum via Green's formula and Cauchy's integral formula, identifying it with `π * (residue (fun z ↦ z⁻¹ * (v z * F z)) 0).re`.
- `PaperLib.Analysis.DiscResidueTorusFourInterop.unitDiscAdjointPairing_holomorphicOrthog`: any holomorphic disc datum vanishing at the origin is orthogonal to the entire adjoint kernel for every winding index `k : ℤ`, hence lies in `TauCeti.unitDiscCauchyRiemannRange k`.
- `PaperLib.Analysis.DiscResidueTorusFourInterop.residue_analyticPerturbation_invariant`: adding an analytic perturbation near a point leaves `TauCeti.Contour.residue` invariant.
- `PaperLib.Analysis.DiscResidueTorusFourInterop.fixedPointResidue_eval` and `PaperLib.Analysis.DiscResidueTorusFourInterop.rationalFixedPoint_multiplierResidue_simp`: computes the holomorphic fixed-point index residue `residue (fun z ↦ (z - f z)⁻¹) z₀ = (1 - deriv f z₀)⁻¹` and its explicit rational-function quotient formula.
- `PaperLib.Analysis.DiscResidueTorusFourInterop.unitDiscHolomorphic_fixedPointResidue_re_ge_half` and `unitDiscHolomorphic_fixedPointResidue_re_gt_half_of_not_injOn`: via Schwarz–Pick derivative bounds, every disc-preserving holomorphic map with non-unit multiplier at an interior fixed point has residue real part at least `1 / 2`, and strictly greater than `1 / 2` whenever the map is non-injective on the unit disc.
- `PaperLib.Analysis.DiscResidueTorusFourInterop.unitDiscRational_fixedPoint_discData_orthog`: links the fixed-point discrepancy `z ↦ z - p(z)/q(z)` to `unitDiscCauchyRiemannRange` and provides the corresponding fixed-point residue lower bound.

**Literature-linked results**

- *theorem, exact match* — Unit-disc Cauchy–Riemann adjoint pairing, holomorphic evaluation via residues, and Wirtinger derivative orthogonality. (10 declarations; Conway 1978; Rudin 1987; Pommerenke 1992)
- *theorem, exact match* — Fixed-point residues, invariance under analytic perturbations, Schwarz–Pick derivative bound |f'(z₀)| ≤ 1, and Re(1/(1−λ)) ≥ 1/2 inequality. (14 declarations; Milnor 2006; Beardon 1991; Conway 1978)

**Sources**: [Conway 1978](https://doi.org/10.1007/978-1-4612-6313-5), *Functions of One Complex Variable I*; Milnor 2006, *Dynamics in One Complex Variable*; Rudin 1987, *Real and Complex Analysis*; [Pommerenke 1992](https://doi.org/10.1007/978-3-662-02770-7), *Boundary Behaviour of Conformal Maps*; [Beardon 1991](https://doi.org/10.1007/978-1-4612-4422-6), *Iteration of Rational Functions: Complex Analytic Dynamical Systems*


