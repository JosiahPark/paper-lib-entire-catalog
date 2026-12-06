# Retract Rational

Area `PaperLib.Geometry.RetractRational` of DeepMind's PaperLib: 15 modules, 392 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticChart` | 14 | Analytic Submanifold Charts, Euclidean Density, and Rational Connectedness |
| `ApproximationPillars` | 6 | Real Smooth Compactification, Resolution of Regular Maps, and Curve Approximation Pillars |
| `ApproximationSharpness` | 43 | Compact-Open Regular Approximation, Local Ambient Retractions, and Sharpness Witnesses |
| `CurveIndeterminacy` | 5 | One-Dimensional Real-Analytic Indeterminacy Removal on Nonsingular Curves |
| `CurveJetApprox` | 5 | Linear-Uniformizer Curve Charts, Weighted Jet Interpolation, and Valuation Pole Cancellation |
| `LojasiewiczTube` | 3 | Łojasiewicz Polynomial-Decay Tubes in Zariski-Open Neighborhoods |
| `Nonsingular` | 57 | Coordinate Rings, Stalk Localizations, Nonsingular Points, and Kunz's Criterion |
| `NonsingularProps` | 20 | Nonsingularity of Affine Spaces, Spheres, Products, Components, and Plane Singularities |
| `PreprintHypotheses` | 15 | Conditional Retract Rationality, Relative Regular Approximation, and Curve Approximation |
| `Rationality` | 72 | Biregular Isomorphism, Rationality Classes, Stereographic Spheres, and Separation |
| `RealHironakaCompactification` | 2 | Real Hironaka Smooth Compactification and Resolution of Regular Maps |
| `RegularMap` | 62 | Real Regular Functions, Regular Maps, Single-Fraction Representation, and Gluing |
| `TubularRetraction` | 8 | Real-Analytic Tubular Retractions, Relative Homotopy Stability, and Weierstrass Approximation |
| `Zariski` | 62 | Relative Zariski Topology, Products, and Zariski Irreducibility |
| `ZeroSectionScaling` | 18 | Zero-Section Polynomial Scaling and Gluing Along Irreducible Varieties |

### Analytic Submanifold Charts, Euclidean Density, and Rational Connectedness

`PaperLib.Geometry.RetractRational.AnalyticChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/AnalyticChart.lean) · 14 public theorems · 4 definitions · 1,465 lines

This module develops the local real-analytic geometry and global connectedness properties of nonsingular and retract rational real affine varieties under standard Lean axioms:

1. **Local real-analytic submanifold charts, retractions, and local path-connectedness** (`MvPolynomial.IsNonsingularAt.exists_analytic_submanifold_chart`, `MvPolynomial.IsNonsingularAt.exists_nhds_homeomorph_ball`, `MvPolynomial.IsNonsingularAt.exists_nhds_homeomorph_euclidean_ball`, `MvPolynomial.IsNonsingular.locallyPathConnectedSpace`, `MvPolynomial.IsNonsingular.locallyConnectedSpace`, `MvPolynomial.IsNonsingular.pathConnectedSpace_iff_connectedSpace`): at every nonsingular point `x` of a real algebraic set `Y ⊆ σ → ℝ` of local Krull dimension `d` and codimension `k = |σ| - d`, Kunz's local defining equations and the real-analytic inverse function theorem produce a local `C^ω` diffeomorphism `Φ : Ω ≃ B_1 × B_2` straightening `Y ∩ Ω` to `B_1 × {0}`, a local `C^ω` retraction `ρ : Ω → Y ∩ Ω`, open ball neighborhoods around `x` in `Y`, and `LocallyPathConnectedSpace Y` whenever `Y` is nonsingular.
2. **Euclidean density of nonempty Zariski-open subsets** (`MvPolynomial.IsNonsingular.dense_of_isZariskiOpenIn`, `MvPolynomial.not_dense_zariskiOpenIn_nodalIsolatedCubic`): every nonempty Zariski-open subset `U` of a nonsingular Zariski-irreducible real affine variety `Y` is dense in `Y` for the Euclidean subspace topology (proved via Nakayama's lemma, Taylor-degree vanishing along local analytic charts, and Krull's intersection theorem), whereas dropping `IsNonsingular ℝ Y` fails on the punctured nodal-isolated cubic.
3. **Rational connectedness and path-connectedness of compact retract rational varieties** (`MvPolynomial.IsRetractRational.isRationallyConnected_of_isCompact`, `MvPolynomial.IsRetractRational.pathConnectedSpace_of_isCompact`, `MvPolynomial.IsRetractRational.connectedSpace_of_isCompact`, `MvPolynomial.IsRetractRational.isPathConnected_of_isCompact`, and `kucharz_curveApprox_retractRational_of_isCompact_of_conjecture` in `PaperLib.Geometry.RetractRational`): univariate pole cancellation along affine lines shows that every compact retract rational real affine variety is rationally connected, and every nonempty compact nonsingular retract rational variety is Euclidean path-connected (hence connected) and satisfies uniform curve approximation conditionally on `PaperLib.Geometry.RetractRational.KucharzCurveApproximationConjecture`.

**Main declarations**

- `MvPolynomial.IsNonsingularAt.exists_analytic_submanifold_chart`
- `MvPolynomial.IsNonsingularAt.exists_nhds_homeomorph_ball`
- `MvPolynomial.IsNonsingularAt.exists_nhds_homeomorph_euclidean_ball`
- `MvPolynomial.IsNonsingular.locallyPathConnectedSpace`
- `MvPolynomial.IsNonsingular.locallyConnectedSpace`
- `MvPolynomial.IsNonsingular.pathConnectedSpace_iff_connectedSpace`
- `MvPolynomial.IsNonsingular.dense_of_isZariskiOpenIn`
- `MvPolynomial.not_dense_zariskiOpenIn_nodalIsolatedCubic`
- `MvPolynomial.IsRetractRational.isRationallyConnected_of_isCompact`
- `MvPolynomial.IsRetractRational.pathConnectedSpace_of_isCompact`
- `MvPolynomial.IsRetractRational.connectedSpace_of_isCompact`
- `MvPolynomial.IsRetractRational.isPathConnected_of_isCompact`
- `PaperLib.Geometry.RetractRational.kucharz_curveApprox_retractRational_of_isCompact_of_conjecture`
- `PaperLib.Geometry.RetractRational` compact-open closure corollary (`kucharz_mem_closure_regularMap_retractRational_of_isCompact_of_conjecture`)

**Literature-linked results**

- *theorem, close match* — Proves real-analytic submanifold chart and Euclidean-ball neighborhood homeomorphisms at nonsingular points, Euclidean density of Zariski-open subsets, and rational connectedness of compact retract rational varieties. (12 declarations; Bochnak, Coste & Roy 1998; Mangolte 2020; Banecki 2024)
- *theorem, close match* — Derives conditional compact-open regular closure and uniform curve approximation into compact nonsingular retract rational targets from Kucharz's curve approximation conjecture and rational connectedness of compact retract rational varieties. (2 declarations; Kucharz 2022; Bochnak, Coste & Roy 1998; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Banecki 2024](https://arxiv.org/abs/2411.17892), *Retract rational varieties are uniformly retract rational*; [Kucharz 2022](https://doi.org/10.22199/issn.0717-6279-5278), *Some open questions in real algebraic geometry*


### Real Smooth Compactification, Resolution of Regular Maps, and Curve Approximation Pillars

`PaperLib.Geometry.RetractRational.ApproximationPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/ApproximationPillars.lean) · 6 public theorems · 1 definitions · 1,053 lines

Flags: 4 results depend on megatheorems

Interfaces and pillar theorems for real algebraic resolution of singularities and regular approximation on curves into rational varieties:

1. **Hironaka's real smooth affine compactification** (`MvPolynomial.hironaka_realSmoothCompactification`; Hironaka 1964, *Ann. of Math.* (2) 79, 109–326, Main Theorem I; Bochnak–Coste–Roy 1998, Theorem 3.4.4; Mangolte 2020, Theorem 2.8.3): proved via `RealHironakaCompactification` from the scheme-theoretic characteristic-zero strong resolution pillar `AlgebraicGeometry.hironaka_strongResolution`.
2. **Hironaka's real resolution of indeterminacies of regular maps** (`MvPolynomial.hironaka_realRegularMapResolution`; Hironaka 1964, *Ann. of Math.* (2) 79, 109–326, Main Theorem II; Mangolte 2020, Theorem 2.8.5): proved via `RealHironakaCompactification` from the scheme-theoretic characteristic-zero log resolution pillar `AlgebraicGeometry.hironaka_embeddedLogPrincipalization`.
3. **Bochnak–Kucharz rational curve approximation** (`MvPolynomial.bochnakKucharz_rationalCurveApprox`; Bochnak–Kucharz 1999, *Math. Ann.* 314(4), 601–612, Theorem 1.1): proved under standard Lean axioms via `CurveJetApprox`, establishing that every continuous map from a compact nonsingular real affine curve of local Krull dimension at most `1` into a compact nonsingular rational real affine variety can be uniformly approximated by regular maps.

**Main declarations**

- `MvPolynomial.hironaka_realSmoothCompactification`
- `MvPolynomial.hironaka_realRegularMapResolution`
- `MvPolynomial.bochnakKucharz_rationalCurveApprox`
- `MvPolynomial.IsRetractRational.exists_compact_nonsingular_compactification`
- `MvPolynomial.hironaka_exists_rational_compactification_extension`
- `MvPolynomial.bochnakKucharz_mem_closure_regularMap`

**Literature-linked results**

- *theorem, exact match* — Proves Hironaka's real smooth affine compactification and resolution of indeterminacies of regular maps together with the Bochnak-Kucharz regular approximation theorem for maps from compact nonsingular real curves into rational varieties. (6 declarations; Hironaka 1964; Bochnak & Kucharz 1999; Bochnak, Coste & Roy 1998; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*; [Bochnak & Kucharz 1999](https://doi.org/10.1007/s002080050309), *The Weierstrass approximation theorem for maps between real algebraic varieties*


### Compact-Open Regular Approximation, Local Ambient Retractions, and Sharpness Witnesses

`PaperLib.Geometry.RetractRational.ApproximationSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/ApproximationSharpness.lean) · 43 public theorems · 7 definitions · 1,310 lines

This module develops characterizations under standard Lean axioms, elementary base cases, and hypothesis-sharpness counterexamples for regular approximation and resolution of rational maps into real affine varieties:

1. **Compact-open closure vs uniform convergence on compacta** (`MvPolynomial.mem_closure_regularMap_eqOn_iff`, `MvPolynomial.mem_closure_regularMap_iff`, `MvPolynomial.mem_closure_regularMap_eqOn_iff_of_isCompact`, `MvPolynomial.mem_closure_regularMap_iff_of_isCompact`): equivalence between membership in the compact-open closure of (relative) regular maps in `C(X, Y)` and `ε`-uniform approximation on compact subsets of `X` (or globally on `X` when `X` is compact).
2. **Local ambient Zariski-open retractions from uniform retract rationality** (`MvPolynomial.IsUniformlyRetractRational.exists_ambient_zariskiOpen_retraction`): every point `y₀` of a uniformly retract rational real affine variety `Y ⊆ σ → ℝ` admits a Zariski-open neighborhood `W` in the ambient space `σ → ℝ` and a regular retraction `R : W → Y` fixing `Y ∩ W`.
3. **Elementary affine-space singleton base case** (`MvPolynomial.exists_isRegularMap_homotopic_univ`, `MvPolynomial.isRegularMap_restrict_singleton`, `MvPolynomial.exists_isRegularMap_eq_at_point_dist_lt_univ`, `MvPolynomial.mem_closure_regularMap_singleton_univ`): every continuous map `f : C(X, (Set.univ : Set (Fin m → ℝ)))` is homotopic to a regular map, restricts regularly to every singleton `{x₀.1}`, and lies in the compact-open closure of regular maps matching `f` at `x₀`.
4. **Hypothesis-sharpness counterexamples**:
- Dropping homotopy-to-regular in relative regular approximation fails on the Zariski-irreducible nodal-isolated cubic `MvPolynomial.nodalIsolatedCubic` into `TauCeti.unitSphereLocus 0` (`MvPolynomial.not_mem_closure_regularMap_nodalIsolatedCubic`).
- Dropping regularity of `f|_Z` fails for `u ↦ |u 0|` on `X = Z = TauCeti.unitSphereLocus 1` into `ℝ¹` (`MvPolynomial.not_mem_closure_regularMap_eqOn_abs_unitSphereLocus_one`).
- Dropping compactness of the target `Ybar` in Hironaka's resolution of indeterminacies fails for `x ↦ (x 0)⁻¹` on `{x : Fin 1 → ℝ | x 0 ≠ 0}` into `ℝ¹` (`MvPolynomial.not_exists_compact_extension_inv_punctured_line`).
- Dropping retract rationality of the target in curve approximation fails on the compact nonsingular Zariski-irreducible curve `MvPolynomial.twoOvalQuartic` into `TauCeti.unitSphereLocus 0` (`MvPolynomial.not_exists_isRegularMap_dist_lt_twoOvalQuartic`, `MvPolynomial.not_mem_closure_regularMap_twoOvalQuartic`).

**Main declarations**

- `MvPolynomial.mem_closure_regularMap_eqOn_iff`, `MvPolynomial.mem_closure_regularMap_iff`, `MvPolynomial.mem_closure_regularMap_eqOn_iff_of_isCompact`, `MvPolynomial.mem_closure_regularMap_iff_of_isCompact`
- `MvPolynomial.IsUniformlyRetractRational.exists_ambient_zariskiOpen_retraction`
- `MvPolynomial.exists_isRegularMap_homotopic_univ`, `MvPolynomial.isRegularMap_restrict_singleton`, `MvPolynomial.exists_isRegularMap_eq_at_point_dist_lt_univ`, `MvPolynomial.mem_closure_regularMap_singleton_univ`
- `MvPolynomial.nodalIsolatedCubic`, `MvPolynomial.isAlgebraicSet_nodalIsolatedCubic`, `MvPolynomial.isZariskiIrreducible_nodalIsolatedCubic`, `MvPolynomial.nodalIsolatedCubicIndicator`, `MvPolynomial.not_mem_closure_regularMap_nodalIsolatedCubic`
- `MvPolynomial.not_mem_closure_regularMap_eqOn_abs_unitSphereLocus_one`
- `MvPolynomial.not_exists_compact_extension_inv_punctured_line`
- `MvPolynomial.twoOvalQuartic`, `MvPolynomial.isAlgebraicSet_twoOvalQuartic`, `MvPolynomial.isCompact_twoOvalQuartic`, `MvPolynomial.isZariskiIrreducible_twoOvalQuartic`, `MvPolynomial.isNonsingular_twoOvalQuartic`, `MvPolynomial.localKrullDim_twoOvalQuartic_eq_one`, `MvPolynomial.localKrullDim_twoOvalQuartic_le_one`, `MvPolynomial.twoOvalQuarticSignMap`, `MvPolynomial.not_exists_isRegularMap_dist_lt_twoOvalQuartic`, `MvPolynomial.not_mem_closure_regularMap_twoOvalQuartic`
- `PaperLib.Geometry.RetractRational` sharpness existence witnesses (`exists_isRetractRational_not_isNonsingular_not_isUniformlyRetractRational`, `exists_isRationallyConnected_not_isZariskiIrreducible_not_curveApprox`)

**Literature-linked results**

- *theorem, close match* — Proves equivalence between compact-open closure and uniform convergence on compacta, local ambient Zariski-open retractions for uniformly retract rational varieties, and sharpness obstructions on nodal and two-oval curves. (43 declarations; Bochnak & Kucharz 1999; Banecki 2024; Banecki 2024; Bochnak, Coste & Roy 1998)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Banecki 2024](https://arxiv.org/abs/2408.09233), *Relative Stone-Weierstrass theorem for mappings between varieties*; [Bochnak & Kucharz 1999](https://doi.org/10.1007/s002080050309), *The Weierstrass approximation theorem for maps between real algebraic varieties*; [Banecki 2024](https://arxiv.org/abs/2411.17892), *Retract rational varieties are uniformly retract rational*


### One-Dimensional Real-Analytic Indeterminacy Removal on Nonsingular Curves

`PaperLib.Geometry.RetractRational.CurveIndeterminacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/CurveIndeterminacy.lean) · 5 public theorems · 0 definitions · 1,052 lines

This module proves Euclidean openness/density of Zariski-open preimages and unique continuous extension of compositions `ψ ∘ h` of regular maps `ψ : U → Z` into compact algebraic targets `Z` with real-analytic maps `h : W → Ybar` on nonsingular real affine curves (`localKrullDim ≤ 1`) under standard Lean axioms:

1. **Openness and density of the regular locus** (`MvPolynomial.isOpen_and_dense_preimage_zariskiOpen_curve`, `MvPolynomial.finite_compl_preimage_zariskiOpen_curve`): when `X ⊆ σ → ℝ` is nonsingular with `localKrullDim ℝ X x ≤ 1` everywhere and every Euclidean connected component of `X` meets `{x : X | h x.1 ∈ U}`, the subset `{x : X | h x.1 ∈ U}` is open and dense in `X` (with finite complement when `X` is compact).
2. **Continuous extension across curve indeterminacies** (`MvPolynomial.exists_continuous_extension_regular_comp_analytic_curve`, `MvPolynomial.existsUnique_continuous_extension_regular_comp_analytic_curve`): under the same hypotheses on a compact nonsingular curve `X`, for any regular map `ψ : U → Z` into a compact algebraic set `Z ⊆ ρ → ℝ`, `x ↦ ψ ⟨h x.1, hxU⟩` extends uniquely to a global continuous map `g : C(X, Z)`.
3. **Domain-authentic witness on the unit circle** (`MvPolynomial.existsUnique_continuous_extension_stereo_unitSphereLocus_one`): the rational stereographic round-trip map on `S¹ \ {(1, 0)}` extends uniquely across the north-pole indeterminacy `(1, 0)` to a continuous map `g : C(S¹, S¹)` fixing `(1, 0)`.

**Main declarations**

- `MvPolynomial.isOpen_and_dense_preimage_zariskiOpen_curve`
- `MvPolynomial.finite_compl_preimage_zariskiOpen_curve`
- `MvPolynomial.exists_continuous_extension_regular_comp_analytic_curve`
- `MvPolynomial.existsUnique_continuous_extension_regular_comp_analytic_curve`
- `MvPolynomial.existsUnique_continuous_extension_stereo_unitSphereLocus_one`

**Literature-linked results**

- *theorem, close match* — Proves Euclidean openness/density of Zariski-open preimages and unique continuous/real-analytic extension of regular compositions into compact algebraic targets on nonsingular real affine curves. (5 declarations; Bochnak & Kucharz 1999; Bochnak, Coste & Roy 1998; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Bochnak & Kucharz 1999](https://doi.org/10.1007/s002080050309), *The Weierstrass approximation theorem for maps between real algebraic varieties*


### Linear-Uniformizer Curve Charts, Weighted Jet Interpolation, and Valuation Pole Cancellation

`PaperLib.Geometry.RetractRational.CurveJetApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/CurveJetApprox.lean) · 5 public theorems · 1 definitions · 1,227 lines

Foundational analytic and algebraic results on nonsingular real affine curves (`localKrullDim ≤ 1`) used to prove uniform regular approximation into compact nonsingular rational varieties under standard Lean axioms:

1. **Component-meeting real-analytic Weierstrass approximation** (`MvPolynomial.IsNonsingular.exists_analyticOnNhd_approx_meeting_zariskiOpen`): perturbs any continuous map `g : C(X, Z)` into a compact nonsingular Zariski-irreducible real algebraic set `Z` to a real-analytic map `h` on an ambient open neighborhood `W ⊇ X` within uniform distance `ε` of `g` such that every Euclidean connected component of `X` meets the preimage of a given nonempty Zariski-open subset `U_Z ⊆ Z`.
2. **Affine-linear polynomial uniformizer charts and dimension-0 isolation** (`MvPolynomial.IsNonsingularAt.exists_linear_uniformizer_curve_chart`, `MvPolynomial.IsNonsingularAt.isOpen_singleton_of_localKrullDim_eq_zero`): equips every nonsingular point `p : X` of local Krull dimension `1` with a real-analytic local curve chart `ψ_p` inverted by an affine-linear polynomial `u_p` with quadratic Euclidean comparability, and shows that nonsingular points of local Krull dimension `0` are isolated open singletons in `X`.
3. **Weighted Hermite jet Stone–Weierstrass polynomial interpolation** (`MvPolynomial.IsNonsingular.exists_weighted_jet_polynomial`): approximates any real-analytic scalar function `φ` on `W ⊇ X` by an ambient polynomial `P` whose error on `X` is bounded by a prescribed multiple `δ` of the `M`-th power of the product of squared Euclidean distances to a finite set `S_fin` of dimension-1 nonsingular points.
4. **Coordinate-stalk valuation-ring pole cancellation** (`MvPolynomial.IsNonsingular.isRegularFunction_of_eqOn_div_dense_curve`): uses the discrete valuation / field structure (`ValuationRing`) of the regular local coordinate stalks of dimension `≤ 1` to promote any continuous function `f : X → ℝ` satisfying a polynomial clearing relation `eval x.1 Ψ * f x = eval x.1 Φ` with `Dense {x : X | eval x.1 Ψ ≠ 0}` to a global regular function `IsRegularFunction f`.

**Main declarations**

- `MvPolynomial.IsNonsingular.exists_analyticOnNhd_approx_meeting_zariskiOpen`
- `MvPolynomial.IsNonsingularAt.exists_linear_uniformizer_curve_chart`
- `MvPolynomial.IsNonsingularAt.isOpen_singleton_of_localKrullDim_eq_zero`
- `MvPolynomial.IsNonsingular.exists_weighted_jet_polynomial`
- `MvPolynomial.IsNonsingular.isRegularFunction_of_eqOn_div_dense_curve`

**Literature-linked results**

- *theorem, close match* — Proves component-meeting real-analytic Weierstrass perturbation, affine-linear uniformizer charts, and DVR pole-cancelling polynomial jet interpolation proving Bochnak-Kucharz curve approximation. (5 declarations; Bochnak & Kucharz 1999; Bochnak, Coste & Roy 1998; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Bochnak & Kucharz 1999](https://doi.org/10.1007/s002080050309), *The Weierstrass approximation theorem for maps between real algebraic varieties*


### Łojasiewicz Polynomial-Decay Tubes in Zariski-Open Neighborhoods

`PaperLib.Geometry.RetractRational.LojasiewiczTube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/LojasiewiczTube.lean) · 3 public theorems · 0 definitions · 505 lines

This module establishes quantitative Łojasiewicz polynomial-decay tube inclusions inside Zariski-open neighborhoods `U` of the zero section `Y × {0}` (`MvPolynomial.zeroSection Y n`) in `Y × ℝ^n` (`MvPolynomial.zariskiProd Y Set.univ`) over real affine algebraic sets `Y ⊆ σ → ℝ` under standard Lean axioms:

- **Unpinned polynomial-decay tubes** (`MvPolynomial.exists_lojasiewicz_unpinned_tube`, `MvPolynomial.exists_lojasiewicz_two_add_tube`): existence of `c > 0` and `N ≥ 1` such that `‖v‖ < c (1 + ‖x‖²)⁻ᴺ |q(x)|` implies `(x, v) ∈ U` (and `‖v‖ < (2 + ‖x‖²)⁻ᴺ |q(x)|` with `c = 1`).
- **Origin-pinned polynomial-decay tube** (`MvPolynomial.exists_lojasiewicz_origin_pinned_tube`): existence of `N ≥ 1` such that `‖v‖ < ‖x‖ (1 + ‖x‖²)⁻ᴺ |q(x)|` implies `(x, v) ∈ U`.

**Main declarations**

- `MvPolynomial.exists_lojasiewicz_unpinned_tube`
- `MvPolynomial.exists_lojasiewicz_two_add_tube`
- `MvPolynomial.exists_lojasiewicz_origin_pinned_tube`

**Literature-linked results**

- *theorem, close match* — Proves unpinned and origin-pinned quantitative Lojasiewicz polynomial-decay tube inclusions inside Zariski-open neighborhoods of the zero section Y x {0}. (3 declarations; Bochnak, Coste & Roy 1998; Banecki 2024)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Banecki 2024](https://arxiv.org/abs/2408.09233), *Relative Stone-Weierstrass theorem for mappings between varieties*


### Coordinate Rings, Stalk Localizations, Nonsingular Points, and Kunz's Criterion

`PaperLib.Geometry.RetractRational.Nonsingular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/Nonsingular.lean) · 57 public theorems · 22 definitions · 1,033 lines

Flags: 1 formalization caveat

Affine coordinate rings, stalk localizations of regular functions, nonsingular points of real (and general affine) algebraic sets, Kunz's Jacobian rank criterion, local complete-intersection defining equations, regular stalk functoriality, biregular invariance, and retract permanence, proved under standard Lean axioms.

**Main declarations**

- `MvPolynomial.CoordinateRing`, `MvPolynomial.coordEval`, `MvPolynomial.coordMaximalIdeal`, `MvPolynomial.regularEval`, `MvPolynomial.regularMaximalIdeal`, `MvPolynomial.coordStalk`, `MvPolynomial.regularStalk`, `MvPolynomial.coordStalkEquivRegularStalkOpen`, `MvPolynomial.coordStalkEquivRegularStalk`, `MvPolynomial.IsNonsingularAt`, `MvPolynomial.IsNonsingular`, `MvPolynomial.IsNonsingularOpen`, `MvPolynomial.localKrullDim`, `MvPolynomial.ringKrullDim_coordStalk_eq_localKrullDim`, `MvPolynomial.IsNonsingularAt.isDomain_coordStalk`
- `MvPolynomial.rank_jacobiMatrixAt_add_localKrullDim_le`, `MvPolynomial.isNonsingularAt_iff_rank_jacobiMatrixAt_add_localKrullDim_eq`, `MvPolynomial.IsNonsingularAt.exists_local_defining_eqs`
- `MvPolynomial.regularPullback`, `MvPolynomial.regularStalkPullback`, `MvPolynomial.regularStalkEquivOfBiregular`, `MvPolynomial.isNonsingularAt_iff_of_biregular`, `MvPolynomial.isNonsingular_iff_of_biregular`, `MvPolynomial.localKrullDim_eq_of_biregular`, `MvPolynomial.IsNonsingularOpen.of_retract`, `MvPolynomial.IsNonsingular.of_retract`

**Literature-linked results**

- *theorem, exact match* — Proves Kunz's Jacobian rank criterion for nonsingularity, local complete-intersection defining equations, biregular invariance, and retract permanence of nonsingularity. (57 declarations; Bochnak, Coste & Roy 1998; Kunz 1984; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Kunz 1984](https://doi.org/10.1007/978-1-4612-5290-0), *Introduction to Commutative Algebra and Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*


### Nonsingularity of Affine Spaces, Spheres, Products, Components, and Plane Singularities

`PaperLib.Geometry.RetractRational.NonsingularProps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/NonsingularProps.lean) · 20 public theorems · 2 definitions · 846 lines

Nonsingularity and local Krull dimension of affine spaces, singletons, and real unit spheres, products of Zariski-irreducible and nonsingular sets via the tensor-product decomposition of coordinate rings, pairwise disjointness of Zariski-irreducible components of nonsingular algebraic sets, and plane singularity witnesses (cuspidal cubic and coordinate cross), all proved under standard Lean axioms.

**Main declarations**

- `MvPolynomial.isNonsingularAt_univ`, `MvPolynomial.isNonsingular_univ`, `MvPolynomial.localKrullDim_univ`, `MvPolynomial.isNonsingularAt_singleton`, `MvPolynomial.isNonsingular_singleton`, `MvPolynomial.localKrullDim_singleton`
- `MvPolynomial.isNonsingular_unitSphereLocus`, `MvPolynomial.localKrullDim_unitSphereLocus`
- `MvPolynomial.IsZariskiIrreducible.zariskiProd`, `MvPolynomial.coordinateRingZariskiProdEquiv`, `MvPolynomial.coordinateRingZariskiProdEquiv_mk_rename_inl`, `MvPolynomial.coordinateRingZariskiProdEquiv_mk_rename_inr`, `MvPolynomial.IsNonsingularAt.zariskiProd`, `MvPolynomial.IsNonsingular.zariskiProd`
- `MvPolynomial.not_mem_inter_of_isNonsingularAt_of_isZariskiIrreducible_component`, `MvPolynomial.disjoint_of_isNonsingular_of_isZariskiIrreducible_component`
- `MvPolynomial.not_isNonsingularAt_cusp_zero`, `MvPolynomial.not_isNonsingular_cusp`, `MvPolynomial.isAlgebraicSet_coordCross`, `MvPolynomial.not_isNonsingularAt_coordCross_zero`, `MvPolynomial.not_isNonsingular_coordCross`

**Literature-linked results**

- *theorem, exact match* — Proves nonsingularity and local Krull dimension formulas for affine spaces, singletons, unit spheres, and products, pairwise disjointness of irreducible components of nonsingular sets, and singularity of the cuspidal cubic and coordinate cross. (20 declarations; Bochnak, Coste & Roy 1998; Kunz 1984; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Kunz 1984](https://doi.org/10.1007/978-1-4612-5290-0), *Introduction to Commutative Algebra and Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*


### Conditional Retract Rationality, Relative Regular Approximation, and Curve Approximation

`PaperLib.Geometry.RetractRational.PreprintHypotheses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/PreprintHypotheses.lean) · 15 public theorems · 5 definitions · 577 lines

Flags: states conjecture(s)

This module states, under standard Lean axioms, three open or conditional regularity and approximation properties for real affine varieties in universe-polymorphic form (over arbitrary finite index types `σ`, `τ : Type u`, plus `Fin n` and `ULift` characterizations):

1. **Uniform retract rationality property** (`PaperLib.Geometry.RetractRational.UniformRetractRationalProperty`; unrefereed preprint: Banecki (2024), `arXiv:2411.17892`; cf. Kucharz 2022, Mangolte 2020): every nonsingular retract rational real affine variety `Y ⊆ σ → ℝ` is uniformly retract rational, yielding local ambient Zariski-open regular retractions around every point (`PaperLib.Geometry.RetractRational.exists_ambient_zariskiOpen_retraction_of_property`).
2. **Relative compact-open regular approximation property** (`PaperLib.Geometry.RetractRational.RelativeRegularApproxProperty`; unrefereed preprint: Banecki (2024), `arXiv:2408.09233`; cf. Bochnak–Kucharz 1999, Kucharz 2022): on a real affine variety `X ⊆ σ → ℝ` relative to a compact Zariski-closed subset `Z ⊆ X` into a nonsingular uniformly retract rational target `Y ⊆ τ → ℝ`, every continuous map homotopic to a regular map and regular on `Z` lies in the compact-open closure of regular maps extending its restriction to `Z`, with derived `ε`-uniform bounds on compact subsets and on compact `X` (`PaperLib.Geometry.RetractRational.relativeRegularApprox_of_property`, `PaperLib.Geometry.RetractRational.relativeRegularApprox_retractRational_of_properties`, `PaperLib.Geometry.RetractRational.exists_isRegularMap_eqOn_dist_lt_of_property`, `PaperLib.Geometry.RetractRational.exists_isRegularMap_eqOn_dist_lt_of_properties`, and `PaperLib.Geometry.RetractRational.exists_isRegularMap_eqOn_dist_lt_of_isCompact_of_properties`).
3. **Kucharz's curve approximation conjecture** (`PaperLib.Geometry.RetractRational.KucharzCurveApproximationConjecture`; Kucharz 2022, *Proyecciones* 41(2), 437–448, Question 4): uniform regular approximation and compact-open density for continuous maps from compact nonsingular real affine curves (`localKrullDim ≤ 1`) into nonsingular Zariski-irreducible rationally connected real affine varieties (`PaperLib.Geometry.RetractRational.kucharz_curveApprox_of_conjecture`, `PaperLib.Geometry.RetractRational.kucharz_mem_closure_regularMap_of_conjecture`).

**Main declarations**

- `PaperLib.Geometry.RetractRational.UniformRetractRationalProperty`, `PaperLib.Geometry.RetractRational.uniformRetractRationalProperty_iff`, `PaperLib.Geometry.RetractRational.uniformRetractRationalProperty_iff_fin`, `PaperLib.Geometry.RetractRational.isUniformlyRetractRational_of_property`, `PaperLib.Geometry.RetractRational.exists_ambient_zariskiOpen_retraction_of_property`
- `PaperLib.Geometry.RetractRational.RelativeRegularApproxProperty`, `PaperLib.Geometry.RetractRational.relativeRegularApproxProperty_iff`, `PaperLib.Geometry.RetractRational.relativeRegularApproxProperty_iff_fin`, `PaperLib.Geometry.RetractRational.relativeRegularApprox_of_property`, `PaperLib.Geometry.RetractRational.relativeRegularApprox_retractRational_of_properties`, `PaperLib.Geometry.RetractRational.exists_isRegularMap_eqOn_dist_lt_of_property`, `PaperLib.Geometry.RetractRational.exists_isRegularMap_eqOn_dist_lt_of_properties`, `PaperLib.Geometry.RetractRational.exists_isRegularMap_eqOn_dist_lt_of_isCompact_of_properties`
- `PaperLib.Geometry.RetractRational.KucharzCurveApproximationConjecture`, `PaperLib.Geometry.RetractRational.kucharzCurveApproximationConjecture_iff`, `PaperLib.Geometry.RetractRational.kucharzCurveApproximationConjecture_iff_fin`, `PaperLib.Geometry.RetractRational.kucharz_curveApprox_of_conjecture`, `PaperLib.Geometry.RetractRational.kucharz_mem_closure_regularMap_of_conjecture`

**Literature-linked results**

- *conjecture, exact match* — Formulates Kucharz's open curve approximation conjecture asking whether every continuous map from a compact nonsingular real affine curve into a nonsingular Zariski-irreducible rationally connected real affine variety can be uniformly approximated by regular maps. (1 declaration; Kucharz 2022; Bochnak & Kucharz 1999)
- *theorem, close match* — Proves equivalence between coordinate-free universe-polymorphic formulations and Fin n coordinate formulations, plus cross-universe approximation and local retraction corollaries. (15 declarations; Kucharz 2022; Bochnak & Kucharz 1999; Bochnak, Coste & Roy 1998)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Banecki 2024](https://arxiv.org/abs/2411.17892), *Retract rational varieties are uniformly retract rational*; [Saltman 1984](https://doi.org/10.1007/bf02760515), *Retract rational fields and cyclic Galois extensions*; [Kucharz 2022](https://doi.org/10.22199/issn.0717-6279-5278), *Some open questions in real algebraic geometry*; [Banecki 2024](https://arxiv.org/abs/2408.09233), *Relative Stone-Weierstrass theorem for mappings between varieties*; [Bochnak & Kucharz 1999](https://doi.org/10.1007/s002080050309), *The Weierstrass approximation theorem for maps between real algebraic varieties*


### Biregular Isomorphism, Rationality Classes, Stereographic Spheres, and Separation

`PaperLib.Geometry.RetractRational.Rationality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/Rationality.lean) · 72 public theorems · 6 definitions · 1,328 lines

This module defines biregular isomorphism and the four rationality classes of affine varieties (rational, retract rational, uniformly retract rational, and rationally connected) on subsets of coordinate spaces `σ → K`, and proves automatic irreducibility, hierarchy implications, stereographic sphere models, and zero-sphere / cuspidal cubic separation witnesses, all proved under standard Lean axioms:

1. **Zariski transport and biregular isomorphism** (`MvPolynomial.AreBiregularlyIsomorphic`): equivalence relation, coordinate reindexing (`congr_equiv`), Euclidean homeomorphisms over `T1` topological division rings (`nonempty_homeomorph`), and preservation of Zariski irreducibility.
2. **Rationality classes** (`MvPolynomial.IsRationalVariety`, `MvPolynomial.IsRetractRational`, `MvPolynomial.IsUniformlyRetractRational`, `MvPolynomial.IsRationallyConnected`): biregular invariance on algebraic sets and open-dense biregular permanence for retract rationality.
3. **Irreducibility, hierarchy, affine spaces, spheres, and separation witnesses** (`\label{thm:rr-irreducibility-spheres-cusp}` (a)–(e)): irreducibility over infinite fields, hierarchy implications, affine spaces `univ`, stereographic charts on `TauCeti.unitSphereLocus n` (`1 ≤ n`), zero-sphere `TauCeti.unitSphereLocus 0`, plane cuspidal cubic `{z : Fin 2 → ℝ | z 1 ^ 2 = z 0 ^ 3}`, and `[Nontrivial]` witnesses for all predicates.

**Main declarations**

- `MvPolynomial.AreBiregularlyIsomorphic`, `MvPolynomial.AreBiregularlyIsomorphic.congr_equiv`, `MvPolynomial.AreBiregularlyIsomorphic.nonempty_homeomorph`
- `MvPolynomial.IsRationalVariety`, `MvPolynomial.IsRetractRational`, `MvPolynomial.IsUniformlyRetractRational`, `MvPolynomial.IsRationallyConnected`
- `MvPolynomial.IsRetractRational.of_areBiregularlyIsomorphic_zariskiOpenDense`, `MvPolynomial.IsRetractRational.of_areBiregularlyIsomorphic_zariskiOpen_of_isZariskiIrreducible`
- `MvPolynomial.IsRetractRational.isZariskiIrreducible`, `MvPolynomial.IsRationalVariety.isRetractRational`, `MvPolynomial.IsUniformlyRetractRational.isRetractRational_of_isZariskiIrreducible`
- `MvPolynomial.isRationalVariety_univ`, `MvPolynomial.isRetractRational_univ`, `MvPolynomial.isUniformlyRetractRational_univ`, `MvPolynomial.isRationallyConnected_univ`
- `MvPolynomial.areBiregularlyIsomorphic_unitSphereLocus_sdiff_northPoleVec`, `MvPolynomial.areBiregularlyIsomorphic_unitSphereLocus_sdiff_neg_northPoleVec`, `MvPolynomial.isZariskiIrreducible_unitSphereLocus`, `MvPolynomial.isRationalVariety_unitSphereLocus`, `MvPolynomial.isRetractRational_unitSphereLocus`, `MvPolynomial.isUniformlyRetractRational_unitSphereLocus`, `MvPolynomial.isRationallyConnected_unitSphereLocus`
- `MvPolynomial.isUniformlyRetractRational_unitSphereLocus_zero`, `MvPolynomial.not_isRetractRational_unitSphereLocus_zero`
- `MvPolynomial.isAlgebraicSet_cusp`, `MvPolynomial.isZariskiIrreducible_cusp`, `MvPolynomial.isRationalVariety_cusp`, `MvPolynomial.isRetractRational_cusp`, `MvPolynomial.not_isUniformlyRetractRational_cusp`
- `MvPolynomial.not_areBiregularlyIsomorphic_unitSphereLocus_zero_singleton`, `MvPolynomial.not_isRationallyConnected_setOf_nonneg`
- `PaperLib.Geometry.RetractRational.isUniformlyRetractRational_zariskiProd`
- `PaperLib.Geometry.RetractRational.IsPointwiseRationallyConnected`, `PaperLib.Geometry.RetractRational.isPointwiseRationallyConnected_iff`, `PaperLib.Geometry.RetractRational.IsPointwiseRationallyConnected.isAlgebraicSet`, `PaperLib.Geometry.RetractRational.IsPointwiseRationallyConnected.isRationallyConnected`, `PaperLib.Geometry.RetractRational.IsPointwiseRationallyConnected.of_areBiregularlyIsomorphic`, `PaperLib.Geometry.RetractRational.isPointwiseRationallyConnected_iff_of_areBiregularlyIsomorphic` (see section 6), `PaperLib.Geometry.RetractRational.isPointwiseRationallyConnected_univ`, `PaperLib.Geometry.RetractRational.isPointwiseRationallyConnected_unitSphereLocus`, `PaperLib.Geometry.RetractRational.isRationallyConnected_unitSphereLocus_zero`

**Literature-linked results**

- *theorem, close match* — Proves biregular invariance, Zariski irreducibility over infinite fields, the rationality-class implication hierarchy, uniform retract rationality of positive-dimensional unit spheres via stereographic charts, product permanence, pointwise rational connectedness of affine spaces and all unit spheres, and zero-sphere / cuspidal cubic separations. (72 declarations; Saltman 1984; Kang 2011; Bochnak, Coste & Roy 1998; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Saltman 1984](https://doi.org/10.1007/bf02760515), *Retract rational fields and cyclic Galois extensions*; [Kang 2011](https://doi.org/10.1016/j.jalgebra.2011.10.024), *Retract rational fields*; [Banecki 2024](https://arxiv.org/abs/2411.17892), *Retract rational varieties are uniformly retract rational*; [Kucharz 2022](https://doi.org/10.22199/issn.0717-6279-5278), *Some open questions in real algebraic geometry*


### Real Hironaka Smooth Compactification and Resolution of Regular Maps

`PaperLib.Geometry.RetractRational.RealHironakaCompactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/RealHironakaCompactification.lean) · 2 public theorems · 0 definitions · 912 lines

Flags: 4 results depend on megatheorems

This module derives the real affine smooth compactification theorem and the real resolution of indeterminacies of regular maps as `@[megatheorem_corollary]` consequences of the characteristic-zero scheme-theoretic Hironaka resolution pillars (`AlgebraicGeometry.hironaka_strongResolution` and `AlgebraicGeometry.hironaka_logResolution`), via the projective-matrix affine realization (`PaperLib.Geometry.RealAlgebraic.ProjectiveMatrixModel`), regular chart bridge (`PaperLib.Geometry.RealAlgebraic.AffineRegularChart`), functoriality of real projective regular maps (`PaperLib.Geometry.RealAlgebraic.ProjectiveRegularMap`), and line-bundle effective Cartier division (`PaperLib.AlgebraicGeometry.LineBundle.EffectiveCartierDivision`).

**Main declarations**

- `MvPolynomial.realSmoothCompactification_of_isNonsingular`: every nonsingular Zariski-irreducible real algebraic set embeds biregularly as a nonempty Zariski-open subset of a compact nonsingular Zariski-irreducible real algebraic set in `Fin m → ℝ`.
- `MvPolynomial.realRegularMapResolution_of_isCompact`: every regular map `r : V → Ybar` from a nonempty Zariski-open subset `V ⊆ Fin n → ℝ` into a compact subset `Ybar ⊆ τ → ℝ` resolves through a compact nonsingular rational variety `Z ⊆ Fin m → ℝ` containing a Zariski-open copy `W` biregularly isomorphic to `V`.

**Literature-linked results**

- *theorem, exact match* — Derives real affine smooth compactification and real resolution of indeterminacies of regular maps from characteristic-zero scheme-theoretic Hironaka resolution via real projective matrix models. (2 declarations; Hironaka 1964; Bochnak, Coste & Roy 1998; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Hironaka 1964](https://doi.org/10.2307/1970486), *Resolution of Singularities of an Algebraic Variety Over a Field of Characteristic Zero: I*


### Real Regular Functions, Regular Maps, Single-Fraction Representation, and Gluing

`PaperLib.Geometry.RetractRational.RegularMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/RegularMap.lean) · 62 public theorems · 3 definitions · 834 lines

This module develops regular functions, regular maps, and global single-fraction, extension, and gluing properties on subsets of affine coordinate spaces `σ → K` under standard Lean axioms:

1. **Regular functions and regular maps** (`MvPolynomial.IsRegularFunction`, `MvPolynomial.RegularFunctionRing`, `MvPolynomial.IsRegularMap`): local polynomial-quotient regularity, commutative `K`-algebra structure, Zariski-open cover locality, binary open gluing, and Zariski-density uniqueness (`MvPolynomial.IsRegularMap.eq_of_eqOn_isZariskiDenseIn`).
2. **Global single-fraction representation, extension, gluing, and regularity** (`\label{thm:rr-single-fraction-gluing}`): global sum-of-squares denominator and common-denominator presentations over linearly ordered fields with finitely many variables, global regular extension from algebraic sets, piecewise regular gluing across disjoint algebraic sets, closure under composition, Zariski and Euclidean continuity, real-analyticity on Euclidean-open sets, and non-regularity separation witnesses (`|x₀|` on `ℝ¹` and `|u₀|` on `S¹`).

**Main declarations**

- `MvPolynomial.IsRegularFunction`, `MvPolynomial.RegularFunctionRing`, `MvPolynomial.IsRegularMap`
- `MvPolynomial.IsRegularFunction.exists_eval_div_isSumSq`, `MvPolynomial.isRegularFunction_iff_exists_eval_div`, `MvPolynomial.IsRegularMap.exists_common_denominator`, `MvPolynomial.IsAlgebraicSet.exists_regular_extension_function`, `MvPolynomial.IsAlgebraicSet.exists_regular_extension_map`, `MvPolynomial.IsAlgebraicSet.isRegularMap_piecewise_union_of_disjoint`, `MvPolynomial.IsRegularMap.comp`, `MvPolynomial.IsRegularMap.preimage_isZariskiOpenIn`, `MvPolynomial.IsRegularMap.continuous_zariskiTopology`, `MvPolynomial.IsRegularMap.continuous`, `MvPolynomial.IsRegularFunction.analyticOnNhd`, `MvPolynomial.IsRegularMap.analyticOnNhd`, `MvPolynomial.not_isRegularFunction_abs_fin_one`, `MvPolynomial.not_isRegularFunction_abs_zero_unitSphereLocus_one`

**Literature-linked results**

- *theorem, exact match* — Proves global single-fraction sum-of-squares denominator representations over linearly ordered fields, global extension from algebraic subsets, disjoint algebraic gluing, real-analyticity on open sets, and non-regularity of |x|. (62 declarations; Bochnak, Coste & Roy 1998; Scheiderer 1999; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Scheiderer 1999](https://doi.org/10.1090/s0002-9947-99-02522-2), *Sums of squares of regular functions on real algebraic varieties*


### Real-Analytic Tubular Retractions, Relative Homotopy Stability, and Weierstrass Approximation

`PaperLib.Geometry.RetractRational.TubularRetraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/TubularRetraction.lean) · 8 public theorems · 4 definitions · 961 lines

This module establishes three foundational real-analytic geometric tools on nonsingular real affine algebraic sets under standard Lean axioms:

1. **Real-analytic closest-point tubular retraction** (`MvPolynomial.IsNonsingular.exists_analytic_closest_point_tubular_retraction`, `MvPolynomial.IsNonsingular.exists_analytic_tubular_retraction`): around any subset (in particular any compact subset `K ⊆ Y`) of a nonsingular real algebraic set `Y ⊆ σ → ℝ`, there exist an open neighborhood `Ω ⊆ σ → ℝ` and a real-analytic retraction `πY : (σ → ℝ) → (σ → ℝ)` onto `Y` fixing `Ω ∩ Y` such that `πY z` is the unique Euclidean `L²`-closest point on `Y` to `z` for every `z ∈ Ω`.
2. **Relative homotopy stability** (`MvPolynomial.IsNonsingular.exists_dist_lt_homotopicRel`, `MvPolynomial.IsNonsingular.exists_dist_lt_homotopicRel_of_compactSpace`, `MvPolynomial.IsNonsingular.exists_dist_lt_homotopic`, `MvPolynomial.IsNonsingular.exists_dist_lt_homotopic_of_compactSpace`): any continuous map `f : C(α, Y)` with precompact image into a nonsingular real algebraic set `Y` admits a uniform radius `δ > 0` within which any continuous map `g : C(α, Y)` matching `f` on `S ⊆ α` is homotopic to `f` relative to `S`.
3. **Real-analytic Weierstrass approximation** (`MvPolynomial.IsNonsingular.exists_analyticOnNhd_approx`): every continuous map `f : C(X, Ybar)` from a compact set `X ⊆ σ → ℝ` into a compact nonsingular real algebraic set `Ybar ⊆ τ → ℝ` can be uniformly `ε`-approximated on `X` by a real-analytic map `h : (σ → ℝ) → (τ → ℝ)` defined on an open neighborhood `W` of `X` with `h(W) ⊆ Ybar`.
4. **Domain-authentic witness on the unit circle** (`MvPolynomial.exists_analytic_tubular_retraction_and_approx_unitSphereLocus_one`): explicit real-analytic tubular retraction and real-analytic approximation witness on `TauCeti.unitSphereLocus 1`.

**Main declarations**

- `MvPolynomial.IsNonsingular.exists_analytic_closest_point_tubular_retraction`
- `MvPolynomial.IsNonsingular.exists_analytic_tubular_retraction`
- `MvPolynomial.IsNonsingular.exists_dist_lt_homotopicRel`
- `MvPolynomial.IsNonsingular.exists_dist_lt_homotopicRel_of_compactSpace`
- `MvPolynomial.IsNonsingular.exists_dist_lt_homotopic`
- `MvPolynomial.IsNonsingular.exists_dist_lt_homotopic_of_compactSpace`
- `MvPolynomial.IsNonsingular.exists_analyticOnNhd_approx`
- `MvPolynomial.exists_analytic_tubular_retraction_and_approx_unitSphereLocus_one`

**Literature-linked results**

- *theorem, close match* — Proves existence of real-analytic closest-point tubular retractions onto nonsingular real algebraic sets together with relative homotopy stability and polynomial Weierstrass approximation into tubular targets. (8 declarations; Bochnak, Coste & Roy 1998; Bochnak & Kucharz 1999; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Bochnak & Kucharz 1999](https://doi.org/10.1007/s002080050309), *The Weierstrass approximation theorem for maps between real algebraic varieties*


### Relative Zariski Topology, Products, and Zariski Irreducibility

`PaperLib.Geometry.RetractRational.Zariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/Zariski.lean) · 62 public theorems · 6 definitions · 596 lines

This module develops coordinate-space products and the relative Zariski topology on arbitrary subsets of affine coordinate spaces `σ → K` under standard Lean axioms:

1. **Product subsets of coordinate spaces** (`MvPolynomial.zariskiProd`, `MvPolynomial.zariskiProdHomeomorph`, `MvPolynomial.IsAlgebraicSet.zariskiProd`): identifies `Y × Z` inside `σ ⊕ τ → K` via `Equiv.sumArrowEquivProdArrow`.
2. **Relative Zariski topology and irreducibility** (`MvPolynomial.IsZariskiOpenIn`, `MvPolynomial.IsZariskiClosedIn`, `MvPolynomial.IsZariskiDenseIn`, `MvPolynomial.IsZariskiIrreducible`): lattice, transitivity, subspace-topology, Euclidean-openness, sum-of-squares, prime-ideal, and density characterizations, Zariski irreducibility of affine space `univ` over infinite fields, and `[Nontrivial]` separation witnesses.

**Main declarations**

- `MvPolynomial.zariskiProd`, `MvPolynomial.zariskiProdHomeomorph`, `MvPolynomial.IsAlgebraicSet.zariskiProd`
- `MvPolynomial.IsZariskiOpenIn`, `MvPolynomial.IsZariskiClosedIn`, `MvPolynomial.IsZariskiDenseIn`, `MvPolynomial.IsZariskiIrreducible`
- `MvPolynomial.isZariskiOpenIn_iff_exists_isSumSq_eval_ne_zero`, `MvPolynomial.isZariskiIrreducible_iff_vanishingIdeal_isPrime`, `MvPolynomial.IsZariskiIrreducible.isZariskiDenseIn_of_isZariskiOpenIn`, `MvPolynomial.isZariskiIrreducible_univ`

**Literature-linked results**

- *theorem, exact match* — Proves lattice, subspace, Euclidean-openness, sum-of-squares, and prime-vanishing-ideal characterizations of relative Zariski topology and irreducibility, including irreducibility of affine space over infinite fields. (62 declarations; Bochnak, Coste & Roy 1998; Kunz 1984; Mangolte 2020)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Kunz 1984](https://doi.org/10.1007/978-1-4612-5290-0), *Introduction to Commutative Algebra and Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*


### Zero-Section Polynomial Scaling and Gluing Along Irreducible Varieties

`PaperLib.Geometry.RetractRational.ZeroSectionScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RetractRational/ZeroSectionScaling.lean) · 18 public theorems · 3 definitions · 923 lines

This module develops the zero-section polynomial scaling and gluing principle on product coordinate spaces `Y × ℝ^n` (modeled canonically via `MvPolynomial.zariskiProd Y Set.univ` and `MvPolynomial.zeroSection Y n` inside `σ ⊕ Fin n → ℝ`) under standard Lean axioms:

1. **Zero section of a product space** (`MvPolynomial.zeroSection`, `MvPolynomial.zeroSectionHomeomorph`, `MvPolynomial.IsAlgebraicSet.zeroSection`, `MvPolynomial.isZariskiClosedIn_zeroSection`): coordinate-space model of `Y × {0}` inside `σ ⊕ Fin n → K`, subspace homeomorphism to `Y`, algebraic-set and relative Zariski-closedness properties, regular projections/inclusions, and `[Nontrivial]` separation witnesses.
2. **Polynomial scaling and gluing along a zero section** (`\label{lem:rr-zero-section-scaling}`):
- Scalar zero-section scaling (`MvPolynomial.exists_regular_extension_zeroSection_scaled_function`).
- Vector-valued germ corollary (`MvPolynomial.exists_regular_extension_zeroSection_scaled_map`).
- Sharpness counterexample (`MvPolynomial.not_exists_zeroSection_scaled_extension_inv_one_sub_add`) via `F(y, v) = (1 - y + v)⁻¹` on `ℝ × ℝ` near `(0, 0)`.

**Main declarations**

- `MvPolynomial.zeroSection`, `MvPolynomial.zeroSectionHomeomorph`, `MvPolynomial.IsAlgebraicSet.zeroSection`, `MvPolynomial.isZariskiClosedIn_zeroSection`
- `MvPolynomial.exists_regular_extension_zeroSection_scaled_function`
- `MvPolynomial.exists_regular_extension_zeroSection_scaled_map`
- `MvPolynomial.not_exists_zeroSection_scaled_extension_inv_one_sub_add`

**Literature-linked results**

- *theorem, close match* — Proves scalar and vector-valued polynomial scaling and regular extension across Y x R^n from Zariski-open neighborhoods of the zero section Y x {0}, together with sharpness counterexamples. (18 declarations; Banecki 2024; Bochnak, Coste & Roy 1998)

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Mangolte 2020](https://doi.org/10.1007/978-3-030-43104-4), *Real Algebraic Varieties*; [Banecki 2024](https://arxiv.org/abs/2408.09233), *Relative Stone-Weierstrass theorem for mappings between varieties*


