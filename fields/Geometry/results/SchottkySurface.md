# Schottky Surface

Area `PaperLib.Geometry.SchottkySurface` of DeepMind's PaperLib: 10 modules, 527 public theorems, 166 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BowenSeriesCoding` | 54 | Bowen–Series Boundary Coding, Poincaré Geodesics, and Tile Crossing |
| `ChasPhillipsBound` | 16 | Chas–Phillips Self-Intersection Bound on the Once-Punctured Torus |
| `CyclicLifts` | 34 | Circular Order Compatibility, Cyclic Lifts, and Geometric Self-Intersection Quotient |
| `PairStepForest` | 43 | Pair-Step Forest Euler Characteristic and the Diop–Gaye Bound |
| `PantsWitness` | 13 | Odd-Length Pair-of-Pants Sharpness Witness for the Diop–Gaye Bound |
| `SchottkyHalfSpace` | 92 | Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc |
| `SchottkyUniformization` | 75 | Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels |
| `SymbolicCoding` | 108 | Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces |
| `SystoleSpectrum` | 76 | Discrete Length Spectra and $k$-Systole Self-Intersection Framework |
| `TorusOpenChain` | 16 | Mod-2 Telescoping Parity and Open-Chain Insertion on the Once-Punctured Torus |

### Bowen–Series Boundary Coding, Poincaré Geodesics, and Tile Crossing

`PaperLib.Geometry.SchottkySurface.BowenSeriesCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/BowenSeriesCoding.lean) · 54 public theorems · 14 definitions · 1,442 lines

Bowen–Series boundary bijection $\psi : W^+ \simeq \Lambda$, Beltrami–Klein chord characterization of Poincaré geodesics between ideal endpoints, sharp origin-tile crossing theorem, and bi-infinite tile-crossing coding with shift equivariance on rank-2 Schottky surfaces.

**Main declarations**

- `orbitPointSet`, `limitSet`, `boundaryMap`, `prefixWord`, `prefixElem`, `IsSchottkyPair.bowenSeriesMap`, `IsSchottkyPair.tendsto_bowenSeriesMap`, `IsSchottkyPair.bowenSeriesMap_mem_fordBoundaryArc`, `IsSchottkyPair.bowenSeriesMap_consWord`, `IsSchottkyPair.bowenSeriesMap_injective`, `IsSchottkyPair.bowenSeriesMap_surjective_limitSet`, `IsSchottkyPair.bowenSeriesEquiv`.
- `poincareGeodesic`, `poincareGeodesic_symm`, `image_poincareGeodesic`, `mem_poincareGeodesic_iff_exists_klein`, `poincareGeodesic_nonempty_of_ne`, `poincareGeodesic_eq_iff`, `IsSchottkyPair.poincareGeodesic_inter_fundamentalDomain_nonempty_iff`, `IsSchottkyPair.exists_poincareGeodesic_inter_fundamentalDomain_eq_one`, `geodesicCoding`, `tilePrefixElem`, `IsSchottkyPair.poincareGeodesic_inter_tile_nonempty`, `IsSchottkyPair.exists_shiftInt_eq_of_image_poincareGeodesic`, `IsSchottkyPair.exists_shiftInt_or_revBi_of_image_poincareGeodesic`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.BowenSeriesCoding (Bowen–Series Boundary Coding, Poincaré Geodesics, and Tile Crossing). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.BowenSeriesCoding (Bowen–Series Boundary Coding, Poincaré Geodesics, and Tile Crossing). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.BowenSeriesCoding (Bowen–Series Boundary Coding, Poincaré Geodesics, and Tile Crossing). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.BowenSeriesCoding (Bowen–Series Boundary Coding, Poincaré Geodesics, and Tile Crossing). (9 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*


### Chas–Phillips Self-Intersection Bound on the Once-Punctured Torus

`PaperLib.Geometry.SchottkySurface.ChasPhillipsBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/ChasPhillipsBound.lean) · 16 public theorems · 7 definitions · 720 lines

Combinatorial proof of the Chas–Phillips sharp upper bound on the self-intersection number of a primitive closed geodesic on a once-punctured torus (`SymbolicCoding.torusOrder`), together with the family of sharpness witnesses $a^p b^q$.

**Main declarations**

- `wordSelfIntersection_torusOrder_le_even`, `wordSelfIntersection_torusOrder_le_odd`, `curveSelfIntersection_torusOrder_le_even`, `curveSelfIntersection_torusOrder_le_odd`, `curveSelfIntersection_chas_phillips`, `torusWitnessWord`, `torusWitnessCurve`, `wordSelfIntersection_torusWitnessWord`, `curveSelfIntersection_torusWitnessCurve`, `exists_chas_phillips_sharp_even`, `exists_chas_phillips_sharp_odd`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.ChasPhillipsBound (Chas–Phillips Self-Intersection Bound on the Once-Punctured Torus). (15 declarations; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.ChasPhillipsBound (Chas–Phillips Self-Intersection Bound on the Once-Punctured Torus). (1 declaration; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*


### Circular Order Compatibility, Cyclic Lifts, and Geometric Self-Intersection Quotient

`PaperLib.Geometry.SchottkySurface.CyclicLifts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/CyclicLifts.lean) · 34 public theorems · 17 definitions · 1,407 lines

Completes Section `\label{sec:bowen-series-coding}` of `SchottkySurface.tex`: counterclockwise cyclic order on `Circle`, Beltrami–Klein chord intersection criterion, Schottky boundary order compatibility with the Birman–Series order (Theorem `\label{thm:bowen-series-bijection-and-crossing}`(d)), cyclic lifts crossing the fundamental domain, and the geometric lift-intersection quotient identity $\#(I_\gamma / {\sim}) = i_\tau(\gamma)$ (Proposition `\label{prop:cyclic-lifts-and-quotient-count}`).

**Main declarations**

- `IsCircleCCW`, `isCircleCCW_boundaryMap_iff`, `poincareGeodesic_inter_nonempty_iff`.
- `IsFin4CCW`, `IsBoundaryOrder`, `isBoundaryOrder_rotOrder`, `orderedPantsA/B`, `orderedTorusA/B`, `IsSchottkyPair.exists_rotOrder_eq_of_isBoundaryOrder`, `not_isBoundaryOrder_torus_of_pants`, `IsSchottkyPair.isCircleCCW_bowenSeriesMap_iff`, `IsSchottkyPair.poincareGeodesic_inter_iff_isChordLinking`.
- `cyclicLiftGeodesic`, `cyclicLiftAxes`, `cyclicLiftGeodesic_inter_fundamentalDomain_nonempty`, `image_cyclicLiftGeodesic_inter_fundamentalDomain_iff`, `cyclicLiftGeodesic_injective`, `natCard_cyclicLiftAxes`.
- `cyclicLiftIntersections`, `cyclicLiftOrbitRel`, `cyclicLiftOrbitSetoid`, `exists_rep_inter_fundamentalDomain`, `schottkySelfIntersection`, `schottkySelfIntersection_eq_wordSelfIntersection`, `schottkySelfIntersection_eq_curveSelfIntersection`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.CyclicLifts (Circular Order Compatibility, Cyclic Lifts, and Geometric Self-Intersection Quotient). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.CyclicLifts (Circular Order Compatibility, Cyclic Lifts, and Geometric Self-Intersection Quotient). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.CyclicLifts (Circular Order Compatibility, Cyclic Lifts, and Geometric Self-Intersection Quotient). (4 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*


### Pair-Step Forest Euler Characteristic and the Diop–Gaye Bound

`PaperLib.Geometry.SchottkySurface.PairStepForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/PairStepForest.lean) · 43 public theorems · 13 definitions · 1,294 lines

Forest Euler characteristic of the deck-transformation equivalence relation `pairStep` on unordered pairs of distinct lifts of a nonempty cyclically reduced primitive word in `FreeGroup (Fin 2)` and sharp Diop–Gaye quadratic self-intersection upper bounds.

**Main declarations**

- `SymbolicCoding.letterCountA`, `SymbolicCoding.letterCountB`, `SymbolicCoding.letterCountA_add_letterCountB`: generator counts of `0` ($a^{\pm 1}$) and `1` ($b^{\pm 1}$) in a signed word, with `@[simp]` evaluation and `Finset.card` equivalences.
- `SymbolicCoding.pairStepGraph`, `SymbolicCoding.isAcyclic_pairStepGraph`, `SymbolicCoding.ncard_edgeSet_pairStepGraph`, `SymbolicCoding.card_pairEquiv_quotient`: undirected simple graph of `pairStep`, proof that it has no self-loops, no duplicate edges, and no cycles, and Euler characteristic count $V - E = n_a n_b$ for the `pairEquiv` quotient.
- `SymbolicCoding.wordSelfIntersection_le_length_mul_pred_div_two`, `SymbolicCoding.curveSelfIntersection_le_combinatorialLength_mul_pred_div_two`, `SymbolicCoding.wordSelfIntersection_le_mul_counts`, `SymbolicCoding.wordSelfIntersection_le_sq_div_four`, `SymbolicCoding.curveSelfIntersection_le_diop_gaye`, `SymbolicCoding.curveSelfIntersection_le_diop_gaye_even`, `SymbolicCoding.curveSelfIntersection_le_diop_gaye_odd`: universal $\binom{L}{2}$ bound and primitive $n_a n_b \le \lfloor L^2 / 4 \rfloor$ Diop–Gaye bounds.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.PairStepForest (Pair-Step Forest Euler Characteristic and the Diop–Gaye Bound). (15 declarations; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.PairStepForest (Pair-Step Forest Euler Characteristic and the Diop–Gaye Bound). (15 declarations; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.PairStepForest (Pair-Step Forest Euler Characteristic and the Diop–Gaye Bound). (13 declarations; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*


### Odd-Length Pair-of-Pants Sharpness Witness for the Diop–Gaye Bound

`PaperLib.Geometry.SchottkySurface.PantsWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/PantsWitness.lean) · 13 public theorems · 4 definitions · 578 lines

Explicit family of primitive odd-length closed curves $w_n = a (a \bar{b})^n$ in `FreeGroup (Fin 2)` realizing equality in the odd-length Diop–Gaye self-intersection bound on a pair of pants (`SymbolicCoding.pantsOrder`): $L(w_n) = 2n + 1$, $(k_a, k_b) = (n + 1, n)$, and $i_{\tau_{\mathrm{pants}}}([w_n]) = n^2 + n = (L(w_n)^2 - 1) / 4$.

**Main declarations**

- `SymbolicCoding.pantsWitnessWord`, `SymbolicCoding.pantsWitnessWord_def`, `SymbolicCoding.length_pantsWitnessWord`, `SymbolicCoding.pantsWitnessWord_ne_nil`, `SymbolicCoding.letterCountA_pantsWitnessWord`, `SymbolicCoding.letterCountB_pantsWitnessWord`, `SymbolicCoding.isCyclicallyReduced_pantsWitnessWord`, `SymbolicCoding.not_isProperPower_pantsWitnessWord`: the signed word $w_n = a (a \bar{b})^n$, its length $2n + 1$, generator counts $(n + 1, n)$, cyclic reducedness, and primitivity.
- `SymbolicCoding.pantsWitnessCurve`, `SymbolicCoding.pantsWitnessCurve_def`, `SymbolicCoding.isPrimitiveCurve_pantsWitnessCurve`, `SymbolicCoding.combinatorialLength_pantsWitnessCurve`: the corresponding primitive unoriented curve class $\gamma_n = [w_n] \in \mathcal{C}(F_2)$ of combinatorial length $2n + 1$.
- `SymbolicCoding.wordSelfIntersection_pantsWitnessWord`, `SymbolicCoding.curveSelfIntersection_pantsWitnessCurve`, `SymbolicCoding.exists_diop_gaye_sharp_odd`: exact self-intersection count $n^2 + n$ under `SymbolicCoding.pantsOrder` and sharpness of the odd-length Diop–Gaye bound.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.PantsWitness (Odd-Length Pair-of-Pants Sharpness Witness for the Diop–Gaye Bound). (13 declarations; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*


### Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc

`PaperLib.Geometry.SchottkySurface.SchottkyHalfSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/SchottkyHalfSpace.lean) · 92 public theorems · 21 definitions · 1,199 lines

Flags: 3 formalization caveats

Geometric foundation of rank-2 Schottky groups directly on `TauCeti.PoincareDisc` (no proxy structures or oracle predicates): perpendicular bisector half-spaces $D(h), D^\circ(h)$, Euclidean Ford disks orthogonal to the unit circle, holomorphic automorphisms (`IsHolomorphicAuto`), continuous Möbius extensions (`moebiusExtend`) with exact reciprocity and contraction bounds, `IsSchottkyPair` dynamics (freeness via ping-pong, nested Ford disk contraction, orbit discreteness, tiling, open-tile disjointness, tile adjacency, purely hyperbolic action), and canonical torus, pants, and negative witnesses.

**Main declarations**

- `origin`, `bisectorHalfSpace`, `openBisectorHalfSpace`, `mapsTo_bisectorHalfSpace`, `mapsTo_openBisectorHalfSpace`, `mem_bisectorHalfSpace_iff_euclidean`, `mem_openBisectorHalfSpace_iff_euclidean`, `fordCenter`, `fordRadius`, `fordClosedDisk`, `fordBoundaryArc`, `fordCenter_sq_sub_fordRadius_sq`, `norm_one_sub_conj_eq_mul_dist_fordCenter`, `mem_bisectorHalfSpace_iff_mem_fordClosedDisk`, `mem_openBisectorHalfSpace_iff_mem_fordBall`, `exists_mem_fordClosedDisk_inter_sphere`.
- `IsHolomorphicAuto`, `moebiusFormula`, `moebiusExtend`, `moebiusExtend_mul`, `norm_one_sub_conj_moebiusExtend_mul`, `moebiusExtend_mem_fordClosedDisk`, `norm_moebiusExtend_sub_eq`, `moebiusExtend_contraction_of_dist_ge`.
- `genEquiv`, `schottkyHom`, `IsSchottkyPair`, `fundamentalDomain`, `openFundamentalDomain`, `IsSchottkyPair.exists_contraction_factor`, `IsSchottkyPair.schottkyHom_injective`, `IsSchottkyPair.mapsTo_nested_fordClosedDisk`, `IsSchottkyPair.contraction_nested_fordClosedDisk`, `IsSchottkyPair.orbit_dist_sphere_le`, `IsSchottkyPair.finite_orbit_ball`, `IsSchottkyPair.iUnion_fundamentalDomain`, `IsSchottkyPair.disjoint_openFundamentalDomain`, `IsSchottkyPair.adjacent_tiles_iff`, `IsSchottkyPair.purelyHyperbolic`, `canonicalTorusA`, `canonicalTorusB`, `isSchottkyPair_canonicalTorus`, `canonicalPantsA`, `canonicalPantsB`, `isSchottkyPair_canonicalPants`, `not_isSchottkyPair_refl`, `not_isSchottkyPair_self`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyHalfSpace (Rank-2 Schottky Half-Spaces, Ford Disks, and Fundamental Domains on the Poincaré Disc). (2 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Maskit 1987](https://doi.org/10.1007/978-3-642-61590-0), *Kleinian Groups*; [Bers 1975](https://doi.org/10.1016/0001-8708(75)90117-6), *Automorphic forms for Schottky groups*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*; [Basmajian 1993](https://doi.org/10.2307/2375068), *The Orthogonal Spectrum of a Hyperbolic Manifold*


### Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels

`PaperLib.Geometry.SchottkySurface.SchottkyUniformization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/SchottkyUniformization.lean) · 75 public theorems · 17 definitions · 741 lines

Flags: 4 formalization caveats

This module formalizes normalized loxodromic Möbius generators in $\mathrm{SL}(2, \mathbb{C})$, their conjugation to dilation maps $w \mapsto \lambda w$, their fractional linear actions and complex derivatives, the Schottky isometric disk and boundary-circle correspondence, and the rational Ahlfors--Bers kernel.

**Main declarations**

- `Schottky.LoxodromicGenerator`, `Schottky.LoxodromicGenerator.swap`: parameter data $(a, b, \lambda, \sqrt{\lambda})$ with $a \ne b$ and $0 < \|\lambda\| < 1$, and fixed-point swap.
- `Schottky.conjMobius`, `Schottky.conjMobiusInv`, `Schottky.scaledMap`: conjugating Möbius map $\varsigma_{a, b}(w) = (bw + a)/(w + 1)$, its inverse, and dilation $w \mapsto \lambda w$.
- `Schottky.loxodromicLowerLeft`, `Schottky.loxodromicMatrix`, `Schottky.mobiusMap`, `Schottky.loxodromicMap`, `Schottky.loxodromicMap_crossRatio`, `Schottky.hasDerivAt_loxodromicMap`, `Schottky.deriv_loxodromicMap`: $\mathrm{SL}(2, \mathbb{C})$ realization, cross-ratio equation, and derivative formulas.
- `Schottky.schottkyOpenDisk`, `Schottky.schottkyClosedDisk`, `Schottky.schottkyCircle`, `Schottky.schottkyRepellingDisk`, `Schottky.schottkyRepellingClosedDisk`: Schottky isometric disks, boundary circles, disjointness, and mapping theorems.
- `Schottky.bersKernel`, `Schottky.bersKernel_eq_div`, `Schottky.bersKernel_zero`, `Schottky.bersKernel_one`: Ahlfors--Bers rational kernel and partial-fraction identity.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyUniformization (Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyUniformization (Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyUniformization (Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyUniformization (Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SchottkyUniformization (Schottky Uniformization: Loxodromic Generators, Isometric Disks, and Bers Kernels). (15 declarations; Bers 1975; Bowen & Series 1979; Basmajian 1993)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Maskit 1987](https://doi.org/10.1007/978-3-642-61590-0), *Kleinian Groups*; [Bers 1975](https://doi.org/10.1016/0001-8708(75)90117-6), *Automorphic forms for Schottky groups*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*; [Basmajian 1993](https://doi.org/10.2307/2375068), *The Orthogonal Spectrum of a Hyperbolic Manifold*


### Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces

`PaperLib.Geometry.SchottkySurface.SymbolicCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/SymbolicCoding.lean) · 108 public theorems · 44 definitions · 1,247 lines

Flags: 1 formalization caveat

Combinatorial symbolic coding, Birman–Series circular order, chord linking, unoriented curve classes, and self-intersection quotient for closed curves on rank-2 Schottky surfaces, modeled on `FreeGroup (Fin 2)` with signed alphabet `Fin 2 × Bool` and `FreeGroup.SignedGen.bar`.

**Main declarations**

- `genA`, `genABar`, `genB`, `genBBar`, `invWord`, `isCyclicallyReduced_invWord`, `isCyclicallyReduced_iff_forall_fin`, `finNext`, `finPrev`, `InfiniteReducedWord`, `BiInfiniteReducedWord`, `consWord`, `shiftInt`, `shift`, `revBi`, `posRay`, `negRay`, `splice`, `no_rev_shift_eq`, `periodicBiWord`, `periodicRay`, `periodicBackRay`, `not_isProperPower_mk_iff_minimal_period`, `pantsOrder`, `torusOrder`, `rotOrder`, `revOrder`, `cyclicRank`, `birmanSeriesLt`, `IsCyclicThreeLt`, `IsChordLinking`, `isChordLinking_shift_step`, `isChordLinking_shift_rev_step`, `conjOrInvRel`, `conjOrInvSetoid`, `UnorientedCurve`, `mkCurve`, `IsPrimitiveCurve`, `combinatorialLength`, `DistinctPair`, `liftWord`, `pairStep`, `pairEquiv`, `pairEquivSetoid`, `isLinkingPair`, `isLinkingClass`, `wordSelfIntersection`, `curveSelfIntersection`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (15 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SymbolicCoding (Symbolic Coding, Birman–Series Order, and Self-Intersection on Rank-2 Schottky Surfaces). (3 declarations; Bowen & Series 1979; Birman & Series 1985; Chas & Phillips 2010)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*


### Discrete Length Spectra and $k$-Systole Self-Intersection Framework

`PaperLib.Geometry.SchottkySurface.SystoleSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/SystoleSpectrum.lean) · 76 public theorems · 8 definitions · 667 lines

Flags: 3 formalization caveats

General metric-independent $k$-systole framework over an arbitrary index type `Γ : Type*` with length function `len : Γ → ℝ` (or combinatorial length `len : Γ → ℕ`) and self-intersection count `selfInt : Γ → ℕ`. For `k : ℕ`, we define $\mathcal{G}_{\ge k} = \{\gamma : k \le \mathrm{selfInt}(\gamma)\}$, the $k$-systole length $s_k = \inf(\mathrm{len}''\mathcal{G}_{\ge k})$, the $k$-systole predicate and set `kSystoles`, and the maximal self-intersection number $I_k$ of $k$-systoles.

**Main declarations**

- `SystoleSpectrum.curvesWithSelfIntGe`, `SystoleSpectrum.IsDiscreteLengthSpectrum`
- `SystoleSpectrum.kSystoleLength`, `SystoleSpectrum.IsKSystole`, `SystoleSpectrum.kSystoles`
- `SystoleSpectrum.maxKSystoleSelfIntersection`
- `SystoleSpectrum.exists_isKSystole_of_isDiscrete`, `SystoleSpectrum.isKSystole_iff_len_eq_kSystoleLength`
- `SystoleSpectrum.kSystoleLength_le_of_le_selfInt`, `SystoleSpectrum.kSystoleLength_mono`
- `SystoleSpectrum.kSystoles_finite`, `SystoleSpectrum.kSystoles_nonempty`, `SystoleSpectrum.bddAbove_selfInt_kSystoles`
- `SystoleSpectrum.exists_isKSystole_selfInt_eq_max`, `SystoleSpectrum.le_maxKSystoleSelfIntersection_of_isKSystole`, `SystoleSpectrum.le_maxKSystoleSelfIntersection`, `SystoleSpectrum.maxKSystoleSelfIntersection_le_of_forall`, `SystoleSpectrum.maxKSystoleSelfIntersection_eq_of_isKSystole`
- `SystoleSpectrum.kSystoleLength_eq_of_le_max`, `SystoleSpectrum.maxKSystoleSelfIntersection_eq_of_le_max`
- `SystoleSpectrum.IsDiscreteNatLength`, `SystoleSpectrum.natKSystoleLength`, `SystoleSpectrum.natKSystoleLength_cast_eq`, `SystoleSpectrum.isKSystole_nat_iff`
- `SystoleSpectrum.kSystoleLength_congr_of_surjective`, `SystoleSpectrum.maxKSystoleSelfIntersection_congr_of_surjective`, `SystoleSpectrum.kSystoleLength_subtype_eq`, `SystoleSpectrum.maxKSystoleSelfIntersection_subtype_eq`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SystoleSpectrum (Discrete Length Spectra and k-Systole Self-Intersection Framework). (15 declarations; Adams 1998; Basmajian 1993; Buser & Sarnak 1994; Birman & Series 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SystoleSpectrum (Discrete Length Spectra and k-Systole Self-Intersection Framework). (15 declarations; Adams 1998; Basmajian 1993; Buser & Sarnak 1994; Birman & Series 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SystoleSpectrum (Discrete Length Spectra and k-Systole Self-Intersection Framework). (15 declarations; Adams 1998; Basmajian 1993; Buser & Sarnak 1994; Birman & Series 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SystoleSpectrum (Discrete Length Spectra and k-Systole Self-Intersection Framework). (15 declarations; Adams 1998; Basmajian 1993; Buser & Sarnak 1994; Birman & Series 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SystoleSpectrum (Discrete Length Spectra and k-Systole Self-Intersection Framework). (15 declarations; Adams 1998; Basmajian 1993; Buser & Sarnak 1994; Birman & Series 1985)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.SystoleSpectrum (Discrete Length Spectra and k-Systole Self-Intersection Framework). (1 declaration; Adams 1998; Basmajian 1993; Buser & Sarnak 1994; Birman & Series 1985)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Adams 1998](https://doi.org/10.1512/iumj.1998.47.1506), *Maximal cusps, collars, and systoles in hyperbolic surfaces*; [Basmajian 1993](https://doi.org/10.2307/2375068), *The Orthogonal Spectrum of a Hyperbolic Manifold*; [Buser & Sarnak 1994](https://doi.org/10.1007/bf01232233), *On the period matrix of a Riemann surface of large genus*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*


### Mod-2 Telescoping Parity and Open-Chain Insertion on the Once-Punctured Torus

`PaperLib.Geometry.SchottkySurface.TorusOpenChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/SchottkySurface/TorusOpenChain.lean) · 16 public theorems · 21 definitions · 1,480 lines

Occurrence ranks, fundamental-domain boundary positions, mod-2 oriented-chain telescoping parity inequality, and open-chain insertion induction for words starting with `genABar` and ending with `genBBar` on the once-punctured torus (`SymbolicCoding.torusOrder`).

**Main declarations**

- `idRankA`, `idRankB`, `idRankA_lt_letterCountA`, `idRankB_lt_letterCountB`, `idRankA_injOn`, `idRankB_injOn`, `chordCrossings`, `wordSelfIntersection_torusOrder_le_chordCrossings`, `chordCrossings_idRank_le_of_ends`, `wordSelfIntersection_torusOrder_le_prod_of_ends`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.TorusOpenChain (Mod-2 Telescoping Parity and Open-Chain Insertion on the Once-Punctured Torus). (15 declarations; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)
- *theorem, close match* — Proved geometric theorems, structural identities, and bounds in SchottkySurface.TorusOpenChain (Mod-2 Telescoping Parity and Open-Chain Insertion on the Once-Punctured Torus). (1 declaration; Chas & Phillips 2010; Birman & Series 1985; Bowen & Series 1979)

**Sources**: [Buser 2010](https://doi.org/10.1007/978-0-8176-4992-0), *Geometry and Spectra of Compact Riemann Surfaces*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Chas & Phillips 2010](https://doi.org/10.1080/10586458.2010.10129073), *Self-Intersection Numbers of Curves on the Punctured Torus*; [Birman & Series 1985](https://doi.org/10.1016/0040-9383(85)90056-4), *Geodesics with bounded intersection number on surfaces are sparsely distributed*; [Bowen & Series 1979](https://doi.org/10.1007/bf02684772), *Markov maps associated with Fuchsian groups*


