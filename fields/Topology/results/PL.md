# PL

Area `PaperLib.Topology.PL` of DeepMind's PaperLib: 7 modules, 282 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Algebra` | 50 | Vector-Space Calculus and Finite Coordinate Products of Piecewise-Linear Maps |
| `Gluing` | 23 | Polyhedral and Open-Cover Gluing and Strict Hierarchy Witnesses for PL Maps |
| `Homeomorph` | 68 | Piecewise-Linear Equivalences Between Subsets and Automatic Inverse Regularity |
| `Interval` | 29 | Piecewise-Linear Curves, Interval Subdivisions, and Polygonal Interpolation |
| `Lattice` | 71 | Lattice Calculus of Real-Valued Piecewise-Affine and Piecewise-Linear Functionals |
| `Lipschitz` | 28 | Sharp Lipschitz Bounds and Conical Directional Derivatives of Piecewise-Linear Maps |
| `MaxMin` | 13 | Max–Min Representation of Real-Valued Piecewise-Affine Maps |

### Vector-Space Calculus and Finite Coordinate Products of Piecewise-Linear Maps

`PaperLib.Topology.PL.Algebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/Algebra.lean) · 50 public theorems · 6 definitions · 537 lines

Because continuous affine maps into a topological additive group form an additive group (and an `ℝ`-vector space under continuous constant scalar multiplication), refining finite polyhedral covers by pairwise intersections closes piecewise-affine maps (`TauCeti.IsPiecewiseAffineOn`), piecewise-linear maps (`TauCeti.IsPLOn`), and piecewise-linear germs (`TauCeti.IsPLWithinAt`) under pointwise addition, negation, subtraction, finite sums, and constant real scalar multiplication. Intersecting covers across a finite coordinate index type likewise characterizes piecewise-affine maps, piecewise-linear maps, and piecewise-linear germs into dependent finite products `∀ i, F i` componentwise.

**Main declarations**

- `TauCeti.isPiecewiseAffineOn_empty`, `TauCeti.isPLOn_empty`, `TauCeti.isPLWithinAt_empty`, `TauCeti.isPiecewiseAffineOn_singleton`, `TauCeti.isPLOn_singleton`: every map is piecewise affine and piecewise linear on `∅` and on `{x}`, and piecewise linear within `∅` at `x`.
- `TauCeti.isPiecewiseAffineOn_const`, `TauCeti.isPLOn_const`, `TauCeti.isPLWithinAt_const`, `TauCeti.isPiecewiseAffineOn_zero`, `TauCeti.isPLOn_zero`, `TauCeti.isPLWithinAt_zero`: constant and zero maps are piecewise affine, piecewise linear, and piecewise linear at a point.
- `ContinuousLinearMap.isPiecewiseAffineOn`, `ContinuousLinearMap.isPLOn`, `ContinuousLinearMap.isPLWithinAt`: continuous linear maps are piecewise affine, piecewise linear, and piecewise linear at a point.
- `TauCeti.IsPLWithinAt.prodMk`, `TauCeti.isPLWithinAt_prod_iff`, `TauCeti.IsPLWithinAt.prodMap`: pairing, product characterization, and Cartesian products of piecewise-linear germs, complementing `TauCeti.Topology.PL.Product`.
- `TauCeti.IsPiecewiseAffineOn.add`, `TauCeti.IsPiecewiseAffineOn.neg`, `TauCeti.IsPiecewiseAffineOn.sub`, `TauCeti.IsPiecewiseAffineOn.const_smul`, `TauCeti.IsPiecewiseAffineOn.sum`, `TauCeti.IsPLOn.add`, `TauCeti.IsPLOn.neg`, `TauCeti.IsPLOn.sub`, `TauCeti.IsPLOn.const_smul`, `TauCeti.IsPLOn.sum`, `TauCeti.IsPLWithinAt.add`, `TauCeti.IsPLWithinAt.neg`, `TauCeti.IsPLWithinAt.sub`, `TauCeti.IsPLWithinAt.const_smul`, `TauCeti.IsPLWithinAt.sum`: pointwise group and scalar operations on piecewise-affine maps, piecewise-linear maps, and piecewise-linear germs.
- `TauCeti.piecewiseAffineOnAddSubgroup`, `TauCeti.piecewiseAffineOnSubmodule`, `TauCeti.plOnAddSubgroup`, `TauCeti.plOnSubmodule`, `TauCeti.plWithinAtAddSubgroup`, `TauCeti.plWithinAtSubmodule`: bundled additive subgroups and `ℝ`-submodules of `E → F`.
- `TauCeti.IsPiecewiseAffineOn.eval`, `TauCeti.IsPLOn.eval`, `TauCeti.IsPLWithinAt.eval`, `TauCeti.isPiecewiseAffineOn_pi_iff`, `TauCeti.isPLOn_pi_iff`, `TauCeti.isPLWithinAt_pi_iff`: coordinate projections and componentwise characterizations into dependent finite products.

**Literature-linked results**

- *theorem, exact match* — Proves closure of piecewise-affine and piecewise-linear maps and germs under addition, negation, finite sums, and scalar multiplication, together with componentwise equivalence into finite products. (10 declarations; Scholtes 2012; Rourke & Sanderson 1972)

**Sources**: [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*


### Polyhedral and Open-Cover Gluing and Strict Hierarchy Witnesses for PL Maps

`PaperLib.Topology.PL.Gluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/Gluing.lean) · 23 public theorems · 1 definitions · 415 lines

Refining finite polyhedral decompositions along a finite cover of convex polyhedra glues piecewise-affine maps across binary and finite polyhedral covers. Localizing finiteness along a domain `s` via closedness of convex polyhedra upgrades this pasting principle to an equivalence for piecewise-linear maps across locally finite polyhedral covers (and, by locality of `IsPLOn`, across arbitrary open covers). Finally, three explicit real-line witnesses establish the strict inclusions between continuous affine maps, globally piecewise-affine maps, globally piecewise-linear maps, and continuous maps on `ℝ`.

**Main declarations**

- `TauCeti.isPiecewiseAffineOn_of_finite_isConvexPolyhedron_cover`, `TauCeti.isPiecewiseAffineOn_iff_of_finite_isConvexPolyhedron_cover`: gluing and characterization of piecewise-affine maps across finite covers by convex polyhedra.
- `TauCeti.isPiecewiseAffineOn_of_union_isConvexPolyhedron`, `TauCeti.IsPiecewiseAffineOn.union_of_isConvexPolyhedron`, `TauCeti.isPiecewiseAffineOn_union_iff_of_isConvexPolyhedron`, `TauCeti.IsPiecewiseAffineOn.piecewise_of_isConvexPolyhedron`: binary polyhedral-cover and `Set.piecewise` gluing for piecewise-affine maps.
- `TauCeti.isPLOn_iff_of_locallyFinite_isConvexPolyhedron`, `LocallyFinite.isPLOn_iff_of_isConvexPolyhedron`, `TauCeti.isPLOn_inter_union_iff_of_isConvexPolyhedron`, `TauCeti.isPLOn_union_iff_of_isConvexPolyhedron`: characterization of piecewise-linear maps across locally finite and binary polyhedral covers.
- `TauCeti.isPLOn_iff_of_isOpen_cover`, `TauCeti.isPLOn_union_iff_of_isOpen`: characterization of piecewise-linear maps across arbitrary open covers and binary open unions.
- `TauCeti.isPiecewiseAffineOn_abs_univ`, `TauCeti.exists_isPiecewiseAffineOn_not_affine_real`: `x ↦ |x|` is globally piecewise affine on `ℝ` yet agrees with no continuous affine map.
- `TauCeti.not_isPLWithinAt_sq_zero`, `TauCeti.not_isPLOn_sq_univ`, `TauCeti.exists_continuous_not_isPLOn_real`: `x ↦ x ^ 2` is continuous on `ℝ` yet neither piecewise linear on `ℝ` nor piecewise linear within `ℝ` at `0`.
- `TauCeti.natSlopeRamp`, `TauCeti.isPLOn_natSlopeRamp_univ`, `TauCeti.not_isPiecewiseAffineOn_natSlopeRamp_univ`, `TauCeti.exists_isPLOn_not_isPiecewiseAffineOn_real`: explicit ramp map with integer breakpoints and unboundedly growing slopes that is globally piecewise linear on `ℝ` yet not globally piecewise affine on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves polyhedral-cover and open-cover gluing equivalences for piecewise-affine and piecewise-linear maps and establishes strictness of the hierarchy affine subseteq piecewise-affine subseteq PL subseteq continuous on R. (7 declarations; Rourke & Sanderson 1972; Scholtes 2012)

**Sources**: [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*


### Piecewise-Linear Equivalences Between Subsets and Automatic Inverse Regularity

`PaperLib.Topology.PL.Homeomorph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/Homeomorph.lean) · 68 public theorems · 13 definitions · 827 lines

This module bundles piecewise-linear equivalences `PiecewiseLinear.PLEquivOn s t` between subsets `s ⊆ E` and `t ⊆ F` of real topological vector spaces together with the symmetric relation `PiecewiseLinear.PLEquivOn.IsPLHomeomorphic s t`. Every `PiecewiseLinear.PLEquivOn s t` carries ambient forward and inverse maps that restrict to mutual bijections between `s` and `t`, are piecewise linear on `s` and `t`, and canonically induce a subspace homeomorphism `s ≃ₜ t`.

**Main declarations**

- `PiecewiseLinear.PLEquivOn`: bundled piecewise-linear equivalence between `s : Set E` and `t : Set F`, with `CoeFun`, `@[ext]`, `refl`, `symm`, `trans`, `congr`, `prodMap`, `bijOn`, `injOn`, `surjOn`, `image_eq`, `symm_image_eq`, `continuousOn`, `toHomeomorph`, and `isConnected_iff`.
- `PiecewiseLinear.PLEquivOn.IsPLHomeomorphic`, `PiecewiseLinear.PLEquivOn.isPLHomeomorphic_def`, `PiecewiseLinear.PLEquivOn.isPLHomeomorphic_iff`, `PiecewiseLinear.PLEquivOn.isPLHomeomorphic_iff_exists`: PL homeomorphism relation `Nonempty (PiecewiseLinear.PLEquivOn s t)` and its equivalence-relation, product, homeomorphism, and connectedness-transfer laws (`PiecewiseLinear.PLEquivOn.IsPLHomeomorphic.*`).
- `ContinuousLinearEquiv.toPLEquivOn`, `ContinuousLinearEquiv.toPLEquivOn_def`, `ContinuousLinearEquiv.toPLEquivOn_apply`, `ContinuousLinearEquiv.toPLEquivOn_symm_apply`, `PiecewiseLinear.PLEquivOn.orthantBoundaryPLEquivOn`, `PiecewiseLinear.PLEquivOn.orthantHalfSpacePLEquivOn`: canonical `PiecewiseLinear.PLEquivOn` bridges from continuous linear equivalences, orthant boundary projection/lift, and solid orthant half-space flattening.
- `PiecewiseLinear.PLEquivOn.rightInvOn_of_image_eq_of_leftInvOn`, `PiecewiseLinear.PLEquivOn.IsPLOn.isCompact_of_image_eq`, `PiecewiseLinear.PLEquivOn.continuousOn_inv_of_isCompact_isPLOn`, `PiecewiseLinear.PLEquivOn.isPLOn_inv_of_isCompact_isConvexPolyhedron`, `PiecewiseLinear.PLEquivOn.isPiecewiseAffineOn_inv_of_isCompact_isConvexPolyhedron`, `PiecewiseLinear.PLEquivOn.ofIsCompactIsConvexPolyhedron`: automatic compactness, right-inverse law, continuity, piecewise linearity, and piecewise affineness of left inverses on compact convex polyhedra in finite-dimensional real normed spaces.
- `PiecewiseLinear.PLEquivOn.isPLHomeomorphic_Icc_neg_one_one_Icc_neg_one_two`, `PiecewiseLinear.PLEquivOn.not_isPLHomeomorphic_Icc_zero_one_pair`: nontrivial positive and negative witnesses on `ℝ` exhibiting a non-affine PL equivalence `[-1, 1] ≃ [-1, 2]` and topological obstruction `¬ PiecewiseLinear.PLEquivOn.IsPLHomeomorphic [0, 1] {0, 1}`.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence-relation closure of PL homeomorphisms and proves that any injective piecewise-linear map on a compact convex polyhedron in finite dimensions automatically has a continuous piecewise-affine inverse on its image. (4 declarations; Rourke & Sanderson 1972; Scholtes 2012)

**Sources**: [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*


### Piecewise-Linear Curves, Interval Subdivisions, and Polygonal Interpolation

`PaperLib.Topology.PL.Interval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/Interval.lean) · 29 public theorems · 2 definitions · 488 lines

Flags: 2 formalization caveats

Convex polyhedral intervals on `ℝ`, equivalence of piecewise linearity, piecewise affineness, and finite interval subdivisions for maps `g : ℝ → F` on compact real intervals `[a, b]`, and polygonal secant affine interpolation along strictly monotone node sequences.

**Main declarations**

- `TauCeti.isConvexPolyhedron_Iic`, `TauCeti.isConvexPolyhedron_Ici`, `TauCeti.isConvexPolyhedron_Icc`, `TauCeti.isConvexPolyhedron_singleton_real`
- `TauCeti.eq_Icc_sInf_sSup_of_isCompact_convex`, `TauCeti.sInf_le_sSup_of_isCompact_nonempty`
- `TauCeti.isPLOn_Icc_iff_isPiecewiseAffineOn`, `TauCeti.isPiecewiseAffineOn_Icc_of_isIntervalSubdivision`, `TauCeti.IsPiecewiseAffineOn.exists_strictIntervalSubdivision_eqOn`, `TauCeti.IsPiecewiseAffineOn.exists_intervalSubdivision_eqOn`, `TauCeti.isPLOn_Icc_iff_exists_isIntervalSubdivision`, `TauCeti.isPLOn_Icc_iff_exists_isStrictIntervalSubdivision`, `TauCeti.isPLOn_Icc_tfae`
- `TauCeti.secantAffineMap`, `TauCeti.secantAffineMap_def`, `TauCeti.secantAffineMap_apply`, `TauCeti.secantAffineMap_apply_castSucc`, `TauCeti.secantAffineMap_apply_succ`, `TauCeti.secantAffineMap_apply_lineMap`
- `TauCeti.polygonalInterp`, `TauCeti.polygonalInterp_def`, `TauCeti.polygonalInterp_of_le_first`, `TauCeti.polygonalInterp_of_last_le`, `TauCeti.polygonalInterp_eq_secantAffineMap`, `TauCeti.polygonalInterp_node`, `TauCeti.polygonalInterp_lineMap`, `TauCeti.image_polygonalInterp_Icc`, `TauCeti.isPiecewiseAffineOn_polygonalInterp`, `TauCeti.isPLOn_polygonalInterp`, `TauCeti.continuous_polygonalInterp`
- `TauCeti.exists_polygonalInterp_tent_not_affine`

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of piecewise linearity, piecewise affineness, and finite interval subdivisions on compact intervals [a,b] subseteq R, and establishes continuity and global piecewise affineness of polygonal secant interpolants. (7 declarations; Rourke & Sanderson 1972; Scholtes 2012)

**Sources**: [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*


### Lattice Calculus of Real-Valued Piecewise-Affine and Piecewise-Linear Functionals

`PaperLib.Topology.PL.Lattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/Lattice.lean) · 71 public theorems · 2 definitions · 731 lines

For a nonempty finite family of continuous affine functionals `f : ι → (E →ᴬ[ℝ] ℝ)` on a real topological vector space `E`, the dominance cells `Finset.supCell` and minimality cells `Finset.infCell` are convex polyhedra covering `E` on which the pointwise finite supremum and infimum agree with the active functional. Consequently, finite suprema and infima of continuous affine functionals are globally piecewise affine on `E`.

**Main declarations**

- `Finset.isPiecewiseAffineOn_infAffine`: global piecewise affineness of a nonempty finite infimum of continuous affine functionals on `Set.univ`.
- `Finset.supCell`, `Finset.supCell_def`, `Finset.mem_supCell_iff`, `Finset.supCell_eq_infCell_neg`, `Finset.isConvexPolyhedron_supCell`, `Finset.subset_iUnion_supCell`, `Finset.supAffine_eq_of_mem_supCell`, `Finset.isPiecewiseAffineOn_supAffine`, `Finset.isPLOn_supAffine`: polyhedral dominance cells and global piecewise affineness / piecewise linearity of nonempty finite suprema of continuous affine functionals.
- `TauCeti.isPiecewiseAffineOn_min_prod`, `TauCeti.isPLOn_min_prod`, `TauCeti.isPiecewiseAffineOn_max_prod`, `TauCeti.isPLOn_max_prod`, `TauCeti.isPiecewiseAffineOn_posPart`, `TauCeti.isPLOn_posPart`, `TauCeti.isPiecewiseAffineOn_negPart`, `TauCeti.isPLOn_negPart`, `TauCeti.isPiecewiseAffineOn_clamp_univ`, `TauCeti.isPLOn_clamp`, `TauCeti.isPiecewiseAffineOn_coe_projIcc`, `TauCeti.isPLOn_coe_projIcc`: universal piecewise affine lattice operations on `ℝ × ℝ` and `ℝ`.
- `TauCeti.IsPiecewiseAffineOn.inf`, `TauCeti.IsPiecewiseAffineOn.inf'`, `TauCeti.IsPiecewiseAffineOn.sup`, `TauCeti.IsPiecewiseAffineOn.sup'`, `TauCeti.IsPiecewiseAffineOn.abs`, `TauCeti.IsPiecewiseAffineOn.posPart`, `TauCeti.IsPiecewiseAffineOn.posPart'`, `TauCeti.IsPiecewiseAffineOn.negPart`, `TauCeti.IsPiecewiseAffineOn.negPart'`, `TauCeti.IsPiecewiseAffineOn.clamp`, `TauCeti.IsPiecewiseAffineOn.coe_projIcc`: pointwise lattice closure for `TauCeti.IsPiecewiseAffineOn`.
- `TauCeti.IsPLOn.inf`, `TauCeti.IsPLOn.inf'`, `TauCeti.IsPLOn.sup`, `TauCeti.IsPLOn.sup'`, `TauCeti.IsPLOn.abs`, `TauCeti.IsPLOn.posPart`, `TauCeti.IsPLOn.posPart'`, `TauCeti.IsPLOn.negPart`, `TauCeti.IsPLOn.negPart'`, `TauCeti.IsPLOn.clamp`, `TauCeti.IsPLOn.coe_projIcc`: pointwise lattice closure for `TauCeti.IsPLOn`.
- `TauCeti.IsPLWithinAt.inf`, `TauCeti.IsPLWithinAt.inf'`, `TauCeti.IsPLWithinAt.sup`, `TauCeti.IsPLWithinAt.sup'`, `TauCeti.IsPLWithinAt.abs`, `TauCeti.IsPLWithinAt.posPart`, `TauCeti.IsPLWithinAt.posPart'`, `TauCeti.IsPLWithinAt.negPart`, `TauCeti.IsPLWithinAt.negPart'`, `TauCeti.IsPLWithinAt.clamp`, `TauCeti.IsPLWithinAt.coe_projIcc`: pointwise lattice closure for `TauCeti.IsPLWithinAt`.
- `TauCeti.IsPiecewiseAffineOn.finsetInf'`, `TauCeti.IsPiecewiseAffineOn.finsetSup'`, `TauCeti.IsPLOn.finsetInf'`, `TauCeti.IsPLOn.finsetSup'`, `TauCeti.IsPLWithinAt.finsetInf'`, `TauCeti.IsPLWithinAt.finsetSup'`: closure under nonempty finite `Finset.inf'` and `Finset.sup'`.
- `TauCeti.isPiecewiseAffineOn_max_abs_prod_univ`, `TauCeti.not_exists_continuousAffineMap_eq_max_abs_prod`, `TauCeti.exists_isPiecewiseAffineOn_max_abs_prod_not_affine`, `TauCeti.exists_continuousAffineMap_eq_coe_projIcc_iff`, `TauCeti.dyadicTangentAffine`, `TauCeti.bddAbove_range_dyadicTangentAffine`, `TauCeti.not_isPLWithinAt_sSup_dyadicTangentAffine_zero`, `TauCeti.not_isPLOn_sSup_dyadicTangentAffine_univ`, `TauCeti.exists_countable_affine_sSup_not_isPLOn`: non-vacuity and sharpness witnesses on `ℝ × ℝ` and `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves closure of piecewise-affine and piecewise-linear real-valued maps under binary lattice operations, absolute value, clamping, and nonempty finite suprema/infima, and shows countable bounded affine suprema can fail to be PL. (10 declarations; Scholtes 2012; Ovchinnikov 2000)

**Sources**: [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*; [Ovchinnikov 2000](https://doi.org/10.48550/arxiv.math/0009026), *Max-Min Representation of Piecewise Linear Functions*


### Sharp Lipschitz Bounds and Conical Directional Derivatives of Piecewise-Linear Maps

`PaperLib.Topology.PL.Lipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/Lipschitz.lean) · 28 public theorems · 1 definitions · 414 lines

Between real normed spaces `E` and `F`, `TauCeti.IsPiecewiseAffineOn.exists_lipschitzOnWith` bounds the Lipschitz constant of a piecewise-affine map on a convex domain by the sum of operator norms of its affine pieces. This module sharpens the constant to the finite supremum `I.sup fun i ↦ ‖(A i).contLinear‖₊` of the active linear parts across closed or polyhedral covers, derives local Lipschitz regularity on convex domains and interior points together with global Lipschitz and uniform continuity on compact convex subsets of arbitrary finite-dimensional real normed spaces, and develops the canonical conical germ `TauCeti.IsPLWithinAt.conicalGerm` of a piecewise-linear map at an interior point (uniqueness among positively homogeneous germs, exact ray formula, one-sided directional derivative along `𝓝[>] 0`, and characterization of locally affine germs).

**Main declarations**

- `TauCeti.lipschitzOnWith_sup_of_isClosed_cover`, `TauCeti.lipschitzOnWith_sup_of_isConvexPolyhedron_cover`, `TauCeti.lipschitzOnWith_univ_sup_of_isConvexPolyhedron_cover`: sharp max-norm `LipschitzOnWith` bounds on a convex set covered by finitely many closed sets or convex polyhedra.
- `TauCeti.IsPLOn.exists_mem_nhdsWithin_lipschitzOnWith`, `TauCeti.IsPLOn.locallyLipschitzOn`, `TauCeti.IsPLWithinAt.exists_mem_nhds_lipschitzOnWith`, `TauCeti.IsPLOn.locallyLipschitz`: local Lipschitz regularity of piecewise-linear maps on convex domains and around interior points.
- `TauCeti.IsPLOn.exists_lipschitzOnWith_of_isCompact_of_finiteDimensional`, `TauCeti.IsPLOn.uniformContinuousOn_of_isCompact_of_finiteDimensional`: global Lipschitz and uniform continuity on compact convex subsets of finite-dimensional real normed spaces.
- `TauCeti.eq_of_positivelyHomogeneous_of_eventually_eq_add`, `TauCeti.IsPLWithinAt.existsUnique_positivelyHomogeneous_eventually_eq_add`: uniqueness of positively homogeneous first-order germs.
- `TauCeti.IsPLWithinAt.conicalGerm`, `TauCeti.IsPLWithinAt.conicalGerm_def`, `TauCeti.IsPLWithinAt.isPiecewiseAffineOn_conicalGerm`, `TauCeti.IsPLWithinAt.isPLOn_conicalGerm`, `TauCeti.IsPLWithinAt.continuous_conicalGerm`, `TauCeti.IsPLWithinAt.conicalGerm_smul`, `TauCeti.IsPLWithinAt.conicalGerm_zero`, `TauCeti.IsPLWithinAt.eventually_eq_add_conicalGerm`, `TauCeti.IsPLWithinAt.conicalGerm_eq_iff`, `TauCeti.IsPLWithinAt.conicalGerm_congr`, `TauCeti.IsPLWithinAt.injective_conicalGerm`: canonical conical germ of a PL map at an interior point and its uniqueness, congruence, and injectivity properties.
- `TauCeti.IsPLWithinAt.exists_pos_forall_Ico_apply_add_smul`, `TauCeti.IsPLWithinAt.eventuallyEq_nhdsGT_inv_smul_sub`, `TauCeti.IsPLWithinAt.tendsto_nhdsGT_inv_smul_sub`, `TauCeti.IsPLWithinAt.exists_eventuallyEq_continuousAffineMap_iff_conicalGerm_linear`: exact positive-ray formula, right-hand directional difference quotient limit, and equivalence between locally affine germs and continuous linear conical germs.
- `TauCeti.lipschitzOnWith_one_abs_univ`, `TauCeti.conicalGerm_abs_zero`, `TauCeti.not_exists_continuousLinearMap_eq_conicalGerm_abs_zero`: concrete examples on `ℝ` for `abs`, illustrating sharp `1`-Lipschitz gluing and a non-linear conical germ at `0`.

**Literature-linked results**

- *theorem, exact match* — Proves the sharp max-norm Lipschitz bound across closed/polyhedral covers on convex sets, global Lipschitz regularity on compact convex subsets in finite dimensions, uniqueness of the conical germ, and exactness of the conical germ as the one-sided directional derivative. (7 declarations; Scholtes 2012)

**Sources**: [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Rourke & Sanderson 1972](https://doi.org/10.1007/978-3-642-81735-9), *Introduction to Piecewise-Linear Topology*


### Max–Min Representation of Real-Valued Piecewise-Affine Maps

`PaperLib.Topology.PL.MaxMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/PL/MaxMin.lean) · 13 public theorems · 1 definitions · 438 lines

On a nonempty convex subset `V` of any real topological vector space `E`, every real-valued map `f : E → ℝ` admitting a finite polyhedral piecewise-affine cover can be written globally on `V` as a finite maximum of finite minima (and dually as a finite minimum of finite maxima) of continuous affine functionals chosen directly from the original cover (Ovchinnikov, *Beiträge zur Algebra und Geometrie* 43(1), 2002, 297–302). Because every constituent functional comes from the given cover, its continuous linear part (and, in one dimension, its slope) lies in the set of linear parts of the pieces in the cover.

**Main declarations**

- `ContinuousAffineMap.exists_max_min_of_polyhedral_cover`, `ContinuousAffineMap.exists_min_max_of_polyhedral_cover`: Ovchinnikov's max–min and min–max normal-form representations on nonempty convex sets `V ⊆ E`, selecting indices directly from a finite polyhedral cover.
- `ContinuousAffineMap.isPiecewiseAffineOn_of_max_min_affine`, `ContinuousAffineMap.exists_max_min_affine_eqOn_of_isPiecewiseAffineOn`, `ContinuousAffineMap.isPiecewiseAffineOn_iff_exists_max_min_affine`, `ContinuousAffineMap.isPiecewiseAffineOn_univ_iff_exists_max_min_affine`: characterization of `TauCeti.IsPiecewiseAffineOn` on nonempty convex subsets of `E` (and on `Set.univ`) via finite max–min combinations of continuous affine functionals.
- `ContinuousAffineMap.exists_max_min_real_of_polyhedral_cover`, `ContinuousAffineMap.exists_max_min_real_with_slopes_of_intervalSubdivision`, `ContinuousAffineMap.exists_max_min_real_eqOn_of_isPiecewiseAffineOn`: one-dimensional real max–min representations preserving constituent slopes on nonempty convex subsets of `ℝ` and on subdivided compact intervals `[p, q]`.
- `ContinuousAffineMap.continuous_natSlopeRamp`, `ContinuousAffineMap.not_exists_max_min_affine_natSlopeRamp`, `ContinuousAffineMap.not_exists_max_min_real_natSlopeRamp`, `ContinuousAffineMap.exists_isPLOn_continuous_not_max_min_affine`: sharpness witnesses on `ℝ`.

**Literature-linked results**

- *theorem, exact match* — Proves Ovchinnikov's theorem that a real-valued map on a nonempty convex subset of a real topological vector space is piecewise affine iff it is a finite maximum of finite minima of continuous affine functionals chosen from its cover. (6 declarations; Ovchinnikov 2000; Scholtes 2012)

**Sources**: [Scholtes 2012](https://doi.org/10.1007/978-1-4614-4340-7), *Introduction to Piecewise Differentiable Equations*; [Ovchinnikov 2000](https://doi.org/10.48550/arxiv.math/0009026), *Max-Min Representation of Piecewise Linear Functions*


