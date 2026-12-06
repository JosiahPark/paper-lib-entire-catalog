# Point Plane Incidence

Area `PaperLib.Combinatorics.PointPlaneIncidence` of DeepMind's PaperLib: 19 modules, 440 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveEnergy` | 29 | Projective Cartesian Collinearity and Roche-Newton–Rudnev–Shkredov Additive Energy Bounds |
| `AffineChart` | 29 | Standard Affine Chart Embeddings, Collinearity Preservation, and Cartesian Boxes |
| `AffineIncidence` | 47 | Dual Projective Rudnev Bounds and Affine Three-Dimensional Point–Plane Incidences |
| `Basic` | 84 | Projective Point–Hyperplane Incidences, Collinearity Multiplicity, and Rudnev Partitioning |
| `BertiniSlice` | 3 | Bertini Plane Sections and Line-Surface Intersection Bounds |
| `BivariateShift` | 20 | Homogeneous Polynomial Spaces and Bivariate Shift Growth |
| `FormalGraph` | 30 | Truncated Formal Graph Expansion and Coordinate Normalization for Surfaces in `ℙ³` |
| `GenericPencil` | 24 | Plane Restriction and Generic Pencil Irreducibility over `K(λ)` |
| `GraphForms` | 12 | Local Graph Taylor Relations for Surface Forms in `ℙ³` |
| `HilbertDavis` | 11 | Projective Hilbert Functions of Finite Point Sets and Davis's Lemma |
| `KleinProjection` | 10 | Klein–Stereographic Line Projection and Balanced Reduction for Rudnev's Theorem |
| `LineHilbert` | 1 | Hilbert Function Bound for Skew Line Families on an Irreducible Surface |
| `LineSurface` | 22 | Lines on Projective Surfaces in `ℙ³(K)` |
| `PickBerwald` | 2 | Pick–Berwald / Salmon–Cayley Vanishing and Degree `≥ 3` Line Incidences |
| `RudnevProof` | 1 | Proof of Rudnev's Point–Plane Incidence Theorem |
| `SumProduct` | 35 | Roche-Newton–Rudnev–Shkredov Sum–Product and Three-Variable Expander Bounds |
| `SurfaceCovariance` | 10 | `GL₄`-Covariance of Surface Fundamental Forms and Divisibility |
| `SurfaceForms` | 69 | Fundamental Forms, Minors, and `GL₄`-Covariance on Surfaces in `ℙ³` |
| `SurfaceIncidence` | 1 | Line–Line Incidences on Irreducible Surfaces of Degree `≥ 3` |

### Projective Cartesian Collinearity and Roche-Newton–Rudnev–Shkredov Additive Energy Bounds

`PaperLib.Combinatorics.PointPlaneIncidence.AdditiveEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/AdditiveEnergy.lean) · 29 public theorems · 1 definitions · 885 lines

This module establishes sharp collinearity multiplicity bounds for embedded Cartesian boxes in projective space over arbitrary division rings and derives the Roche-Newton–Rudnev–Shkredov additive energy upper bounds from Rudnev-type three-dimensional point–plane incidence bounds, together with uniform positive-characteristic, prime-field, and characteristic-zero corollaries and the `Z = {0}` non-degeneracy counterexample:

1. **Projective collinearity multiplicity of embedded Cartesian boxes**: over any division ring `K`, pulling back collinear subsets along `Projectivization.affineChartEmbedding K i` and `Projectivization.tupleChartEmbedding K i` bounds `Projectivization.maxCollinear` on `(Fintype.piFinset A).map (affineChartEmbedding K i)` (for `1 ≤ n`) by `Finset.univ.sup fun j ↦ #(A j)` and on `(A ×ˢ B ×ˢ C).map (tupleChartEmbedding K i)` by `max (#A) (max (#B) (#C))`, with exact equality whenever all factor finsets are nonempty.
2. **Point–plane incidence encoding of additive energy**: over any field `F` with `(0 : F) ∉ Y`, embedding `Y⁻¹ ×ˢ X ×ˢ (Y * Z)` in chart `0` and `(-X) ×ˢ (Y * Z) ×ˢ (-Y⁻¹)` in chart `2` preserves the common cardinality `#X * #Y * #(Y * Z)` and injects `Y × Y × E⁺(X, Z)` into incident point–plane pairs, giving `#Y ^ 2 * X.addEnergy Z ≤ hyperplaneIncidences P Q`.
3. **Roche-Newton–Rudnev–Shkredov additive energy bounds (`Finset.rnrsEnergyConst`)**: conditional on `Projectivization.RudnevPointPlaneBound F p C_rud` under `#X * #Y * #(Y * Z) ≤ C₀ * p ^ 2`, the unrestricted-`Z` bound with `M₃ = max (#X) (max (#Y) (#(Y * Z)))` holds whenever `(Y.erase 0).Nonempty`, and when `∃ z ∈ Z, z ≠ 0` right-multiplication injectivity collapses `M₃` to `M = max (#X) (#(Y * Z))`, yielding both the sharp `rnrsEnergyConst` bound and the `2 * rnrsEnergyConst` bound under `Y.Nonempty` and `#Y ≤ 2 * #(Y.erase 0)`, accompanied by an unconditional rational active witness.
4. **Uniform `ZMod p` corollaries and `Z = {0}` sharpness**: specializing `Projectivization.RudnevPointPlaneMegatheorem.{0}` yields uniform prime-field additive energy bounds over `ZMod p`, while for any `C > 0` and sufficiently large prime `p`, the triple `X = {0, 1}`, `Y = univ.erase 0`, `Z = {0}` in `ZMod p` has `X.addEnergy Z = 2` and violates the `max (#X) (#(Y * Z))` bound, demonstrating sharpness of `∃ z ∈ Z, z ≠ 0`.
5. **Unconditional Roche-Newton–Rudnev–Shkredov energy corollaries (`@[megatheorem_corollary]`)**: combining the conditional energy bounds with `Projectivization.rudnevPointPlaneMegatheorem` and `Projectivization.exists_uniform_pointPlaneBound_charZero` establishes uniform additive energy bounds across arbitrary positive-characteristic fields, prime fields `ZMod p`, and characteristic-zero fields (without cardinality cutoff).

**Main declarations**

- `Projectivization.maxCollinear_map_affineChartEmbedding_piFinset_le`, `Projectivization.maxCollinear_map_affineChartEmbedding_piFinset_eq`, `Projectivization.maxCollinear_product_map_tupleChartEmbedding_le`, `Projectivization.maxCollinear_product_map_tupleChartEmbedding_eq`: projective collinearity multiplicity upper bounds and exact nonempty-box equalities in standard affine charts.
- `Finset.card_inv_product_mul_map_tupleChartEmbedding`, `Finset.card_neg_product_mul_neg_inv_map_tupleChartEmbedding`, `Finset.card_sq_mul_addEnergy_le_hyperplaneIncidences`: cardinality identities and injective point–plane incidence encoding of `#Y ^ 2 * X.addEnergy Z`.
- `Finset.rnrsEnergyConst`, `Finset.rnrsEnergyConst_def`, `Finset.rnrsEnergyConst_eq_mul`, `Finset.rnrsEnergyConst_pos`, `Finset.addEnergy_le_of_rudnevPointPlaneBound_max_three`, `Finset.addEnergy_le_of_rudnevPointPlaneBound_of_exists_ne_zero`, `Finset.addEnergy_le_of_rudnevPointPlaneBound`, `Finset.exists_active_witness_addEnergy_le_of_rudnevPointPlaneBound_rat`: scaling constant API, Roche-Newton–Rudnev–Shkredov additive energy bounds, and unconditional active rational witness.
- `Finset.exists_const_addEnergy_le_max_three_of_rudnevPointPlaneMegatheorem`, `Finset.exists_const_addEnergy_le_of_rudnevPointPlaneMegatheorem`: uniform `ZMod p` additive energy corollaries conditional on `Projectivization.RudnevPointPlaneMegatheorem.{0}`.
- `Finset.addEnergy_pair_zero_one_singleton_zero_zmod_gt`, `Finset.exists_prime_zmod_counterexample_addEnergy_zero`: explicit prime-field `Z = {0}` sharpness construction and existential counterexample.
- `Finset.exists_const_addEnergy_le_max_three_charP`, `Finset.exists_const_addEnergy_le_charP`, `Finset.exists_const_addEnergy_le_max_three_zmod`, `Finset.exists_const_addEnergy_le_zmod`, `Finset.exists_const_addEnergy_le_max_three_charZero`, `Finset.exists_const_addEnergy_le_charZero`: canonical `@[megatheorem_corollary]` Roche-Newton–Rudnev–Shkredov additive energy bounds over positive-characteristic fields, prime fields `ZMod p`, and characteristic-zero fields.

**Literature-linked results**

- *theorem, exact match* — Collinearity bounds on projectively embedded Cartesian boxes and Roche-Newton-Rudnev-Shkredov additive energy bounds derived from Rudnev's point-plane incidence theorem. (29 declarations; Roche-Newton, Rudnev & Shkredov 2016; Rudnev 2017; Elekes 1997)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Roche-Newton, Rudnev & Shkredov 2016](https://doi.org/10.1016/j.aim.2016.02.019), *New sum-product type estimates over finite fields*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*


### Standard Affine Chart Embeddings, Collinearity Preservation, and Cartesian Boxes

`PaperLib.Combinatorics.PointPlaneIncidence.AffineChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/AffineChart.lean) · 29 public theorems · 4 definitions · 629 lines

This module develops standard affine chart embeddings of coordinate spaces into projective space over arbitrary division rings and fields, dot-product incidence formulas in standard affine charts, the exact equivalence between projective collinearity and affine collinearity in every chart and dimension, and sharp cardinality bounds for collinear subsets of finite Cartesian boxes:

1. **Standard affine chart embeddings**: `Projectivization.affineChartEmbedding K i` embeds `Fin n → K` into `ℙ K (Fin (n + 1) → K)` over any division ring `K` by inserting `1` in the `i`-th homogeneous coordinate, agreeing over fields with `(Projectivization.affineChart i).symm` and mapping onto `Projectivization.affineOpen i`. For `n = 3`, `Projectivization.tupleChartEmbedding K i` specializes this embedding to `K × K × K` in `ℙ K (Fin 4 → K)`.
2. **Dot-product incidence formulas in charts**: over any field `F`, projective orthogonality `Projectivization.orthogonal` between `affineChartEmbedding F i x` and `affineChartEmbedding F j y` reduces to vanishing of the homogeneous dot product, yielding explicit affine point-plane incidence equations in charts `(0, 2)` and `(0, 3)` of `ℙ F (Fin 4 → F)`.
3. **Projective and affine collinearity equivalence**: over any division ring `K`, a subset `S₀ ⊆ Fin n → K` (respectively `S₀ ⊆ K × K × K`) is affinely collinear (`Collinear K S₀`) if and only if its image under `affineChartEmbedding K i` (respectively `tupleChartEmbedding K i`) is projectively collinear (`Projectivization.IsCollinear`), accompanied by nontrivial positive and negative rational witnesses.
4. **Collinear subsets of finite Cartesian boxes**: over any division ring `K`, any affinely collinear finite subset `L₀` of a Cartesian box `Fintype.piFinset A` over a nonempty finite index type has cardinality at most `Finset.univ.sup fun j ↦ #(A j)`; in `K × K × K`, any collinear subset of `A ×ˢ B ×ˢ C` has cardinality at most `max (#A) (max (#B) (#C))`, and this bound is attained along each coordinate axis whenever the remaining factors are nonempty.

**Main declarations**

- `Projectivization.affineChartEmbedding`, `Projectivization.affineChartEmbedding_def`, `Projectivization.affineChartEmbedding_apply`, `Projectivization.affineChartEmbedding_eq_affineChart_symm`, `Projectivization.mem_affineOpen_affineChartEmbedding`, `Projectivization.affineChart_affineChartEmbedding`, `Projectivization.affineChartEmbedding_affineChart`, `Projectivization.range_affineChartEmbedding`, `Projectivization.affineChartEmbedding_zero`: bundled standard affine chart embeddings `(Fin n → K) ↪ ℙ K (Fin (n + 1) → K)` and chart API.
- `Projectivization.tupleChartEmbedding`, `Projectivization.tupleChartEmbedding_def`, `Projectivization.tupleChartEmbedding_apply`, `Projectivization.mem_affineOpen_tupleChartEmbedding`, `Projectivization.range_tupleChartEmbedding`, `Projectivization.card_product_map_tupleChartEmbedding`: triple affine chart embeddings `(K × K × K) ↪ ℙ K (Fin 4 → K)` and Cartesian-product cardinality preservation.
- `Projectivization.orthogonal_affineChartEmbedding_iff`, `Projectivization.orthogonal_tupleChartEmbedding_zero_two_iff`, `Projectivization.orthogonal_tupleChartEmbedding_zero_three_iff`, `Projectivization.exists_orthogonal_tupleChartEmbedding_zero_two_rat`, `Projectivization.exists_not_orthogonal_tupleChartEmbedding_zero_two_rat`: dot-product incidence criteria in standard affine charts and rational witnesses.
- `Projectivization.isCollinear_image_affineChartEmbedding_iff`, `Projectivization.isCollinear_image_tupleChartEmbedding_iff`, `Projectivization.exists_collinear_fin_two_rat`, `Projectivization.exists_not_collinear_fin_two_rat`, `Projectivization.exists_collinear_triple_rat`, `Projectivization.exists_not_collinear_triple_rat`: exact equivalence between projective collinearity in charts and affine collinearity, with rational witnesses.
- `Collinear.card_le_sup_of_subset_piFinset`, `Collinear.card_le_max_of_subset_product`, `exists_collinear_subset_product_card_eq_left`, `exists_collinear_subset_product_card_eq_mid`, `exists_collinear_subset_product_card_eq_right`: sharp cardinality bounds for collinear subsets of finite Cartesian boxes over arbitrary division rings.

**Literature-linked results**

- *theorem, close match* — Dot-product incidence characterizations in affine charts, equivalence of affine and projective collinearity, and maximum collinearity on 3D Cartesian product boxes. (29 declarations; Guth 2016; Rudnev 2017; Roche-Newton, Rudnev & Shkredov 2016)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Roche-Newton, Rudnev & Shkredov 2016](https://doi.org/10.1016/j.aim.2016.02.019), *New sum-product type estimates over finite fields*


### Dual Projective Rudnev Bounds and Affine Three-Dimensional Point–Plane Incidences

`PaperLib.Combinatorics.PointPlaneIncidence.AffineIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/AffineIncidence.lean) · 47 public theorems · 5 definitions · 666 lines

Flags: 2 formalization caveats

This module extends `PaperLib.Combinatorics.PointPlaneIncidence.Basic` and `PaperLib.Combinatorics.PointPlaneIncidence.AffineChart` with:

1. **Dual and symmetric projective Rudnev bounds**: projective duality (`Projectivization.hyperplaneIncidences_comm`) yields `#Q ≤ #P` dual bounds and symmetric bounds combining `maxCollinear P * #Q + maxCollinear Q * #P`, both conditionally (in Lean with standard axioms) and unconditionally (`@[megatheorem_corollary]`) over characteristic-zero fields, positive-characteristic fields, and prime fields `ZMod p`.
2. **Affine 3D collinearity multiplicity and point–plane incidences**: over a division ring `K`, `Projectivization.affineMaxCollinear` measures the maximum affinely collinear subset of `P : Finset (K × K × K)`, coincides with `maxCollinear` in every standard affine chart `Projectivization.tupleChartEmbedding K i`, and satisfies sharp Cartesian-box bounds on `A ×ˢ B ×ˢ C`. Over a field `F`, `Projectivization.affinePlaneIncidences P Q` counts affine incidences `z = a * x + b * y + c`, matches projective `hyperplaneIncidences` via `Projectivization.affinePointEmbed` and `Projectivization.affinePlaneEmbed`, and is witnessed on `ℚ × ℚ × ℚ` with both positive and zero incidence counts.
3. **Affine 3D Rudnev incidence theorems**: conditional (under standard Lean axioms) and unconditional (`@[megatheorem_corollary]`) affine three-dimensional point–plane incidence bounds for general point sets and Cartesian boxes `A ×ˢ B ×ˢ C` in characteristic zero, positive characteristic, and `ZMod p`.

**Main declarations**

- Dual and symmetric projective Rudnev bounds (`RudnevPointPlaneBound.apply_dual`, `PointPlaneBound.apply_dual`, `hyperplaneIncidences_le_of_rudnevPointPlaneBound_dual_symmetric`, `hyperplaneIncidences_le_of_pointPlaneBound_symmetric`) and their `@[megatheorem_corollary]` consequences in characteristic zero, positive characteristic, and `ZMod p`.
- Affine 3D collinearity multiplicity (`affineMaxCollinear`), chart equivalence (`affineMaxCollinear_eq_maxCollinear_tupleChartEmbedding`), and Cartesian-box bounds (`affineMaxCollinear_product_le`, `affineMaxCollinear_product_eq`).
- Affine 3D point–plane incidences (`affinePlaneIncidences`), projective chart bridge (`affinePointEmbed`, `affinePlaneEmbed`, `orthogonal_affinePointEmbed_affinePlaneEmbed_iff`, `maxCollinear_map_affinePointEmbed`, `affinePlaneIncidences_eq_hyperplaneIncidences`), and nontrivial rational witness (`exists_affinePlaneIncidences_pos_and_zero_rat`).
- Conditional and unconditional (`@[megatheorem_corollary]`) affine 3D Rudnev point–plane incidence bounds for general sets and Cartesian boxes `A ×ˢ B ×ˢ C`.

**Literature-linked results**

- *theorem, close match* — Projective-duality symmetric Rudnev point-plane bounds and affine 3D point-plane incidence bounds over characteristic-zero fields, positive-characteristic fields, and ZMod p. (47 declarations; Rudnev 2017; Kollár 2014; Guth 2016)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Projective Point–Hyperplane Incidences, Collinearity Multiplicity, and Rudnev Partitioning

`PaperLib.Combinatorics.PointPlaneIncidence.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/Basic.lean) · 84 public theorems · 8 definitions · 1,135 lines

Flags: 1 formalization caveat

This module develops combinatorial point–hyperplane incidence geometry in projective spaces over arbitrary fields and division rings, together with the predicate hierarchy, quantitative partitioning reductions, and canonical `megatheorem` for Rudnev's three-dimensional point–plane incidence theorem:

1. **Point–hyperplane incidence degree and total incidences (`Projectivization.incidentDegree`, `Projectivization.hyperplaneIncidences`)**: defined without `[DecidableEq]` via `Set.ncard` and `Projectivization.orthogonal`, with `Finset.filter` characterizations under decidability, projective duality (`Projectivization.hyperplaneIncidences_comm`), fiber double counting (`Projectivization.sum_incidentDegree_left`, `Projectivization.sum_incidentDegree_right`), disjoint-union additivity, union subadditivity, and witnesses on `ℙ ℚ (Fin 2 → ℚ)`.
2. **Collinearity multiplicity (`Projectivization.maxCollinear`)**: maximum cardinality of a collinear subset `L ⊆ P` in `ℙ K V` over a division ring `K`, guarded against `sSup` junk values via nonemptiness and `#P` upper bounds, with attainment (`Projectivization.exists_subset_isCollinear_card_eq`), full-collinearity characterization (`Projectivization.maxCollinear_eq_card_iff`), linear-equivalence invariance (`Projectivization.maxCollinear_map_linearEquiv`), and witnesses on `ℙ ℚ (Fin 3 → ℚ)`.
3. **Rudnev point–plane predicates and partitioning (`Projectivization.PointPlaneBound`, `Projectivization.RudnevPointPlaneBound`, `Projectivization.RudnevUniformPointPlaneBound`, `Projectivization.RudnevPointPlaneMegatheorem`, `Projectivization.rudnevPartitionConst`)**: global and characteristic-cutoff (`#P ≤ p ^ 2`) bounds on `ℙ F (Fin 4 → F)`, dual-pencil sharpness and `1 / 2 ≤ C_rud` lower bounds, symmetric `min (#P) (#Q) ≤ p ^ 2` partitioning, and `#P ≤ C₀ * p ^ 2` partitioning with scaling constant `2 * C_rud * (C₀ + 1)`.
4. **Canonical Rudnev megatheorem and consequences (`Projectivization.rudnev_point_plane_incidence`, `Projectivization.exists_uniform_pointPlaneBound_charZero`, `Projectivization.exists_pointPlaneBound_of_charZero`, `Projectivization.rudnevPointPlaneMegatheorem`, `Projectivization.exists_rudnevPointPlaneBound_of_charP`, `Projectivization.exists_const_hyperplaneIncidences_le_of_charZero`, `Projectivization.exists_const_hyperplaneIncidences_le_of_card_le_mul_sq`)**: canonical `megatheorem` declaration of Rudnev's 2018 3D point–plane incidence theorem together with `@[megatheorem_corollary]` consequences for characteristic zero, `#P ≤ p ^ 2` cutoff upgrade, and unrestricted-ratio / `#P ≤ C₀ * p ^ 2` partitioning.

**Main declarations**

- `Projectivization.incidentDegree`, `Projectivization.incidentDegree_eq_card_filter`, `Projectivization.incidentDegree_le_card`, `Projectivization.incidentDegree_mono`, `Projectivization.incidentDegree_disjUnion`.
- `Projectivization.hyperplaneIncidences`, `Projectivization.hyperplaneIncidences_eq_card_filter`, `Projectivization.hyperplaneIncidences_comm`, `Projectivization.sum_incidentDegree_left`, `Projectivization.sum_incidentDegree_right`, `Projectivization.hyperplaneIncidences_mono`, `Projectivization.hyperplaneIncidences_le_card_mul_card`, `Projectivization.hyperplaneIncidences_disjUnion_left`, `Projectivization.hyperplaneIncidences_disjUnion_right`, `Projectivization.hyperplaneIncidences_union_left_le`, `Projectivization.hyperplaneIncidences_union_right_le`.
- `Projectivization.IsCollinear.image_map`, `Projectivization.maxCollinear`, `Projectivization.maxCollinear_le_iff`, `Projectivization.card_le_maxCollinear`, `Projectivization.exists_subset_isCollinear_card_eq`, `Projectivization.maxCollinear_pair`, `Projectivization.one_le_maxCollinear`, `Projectivization.two_le_maxCollinear`, `Projectivization.maxCollinear_le_card`, `Projectivization.maxCollinear_eq_card_iff`, `Projectivization.maxCollinear_mono`, `Projectivization.maxCollinear_map_linearEquiv`.
- `Projectivization.PointPlaneBound`, `Projectivization.RudnevPointPlaneBound`, `Projectivization.RudnevUniformPointPlaneBound`, `Projectivization.RudnevPointPlaneMegatheorem`, `Projectivization.RudnevPointPlaneBound.one_half_le`, `Projectivization.PointPlaneBound.one_half_le`, `Projectivization.rudnevPointPlaneBound_max_one`, `Projectivization.pointPlaneBound_of_finite`, `Projectivization.hyperplaneIncidences_dual_lines_eq_maxCollinear_mul_card`.
- `Projectivization.hyperplaneIncidences_le_of_rudnevPointPlaneBound_of_min_card_le`, `Projectivization.rudnevPartitionConst`, `Projectivization.hyperplaneIncidences_le_of_rudnevPointPlaneBound_of_card_le_mul_sq`.
- `Projectivization.rudnev_point_plane_incidence`, `Projectivization.exists_uniform_pointPlaneBound_charZero`, `Projectivization.exists_pointPlaneBound_of_charZero`, `Projectivization.rudnevPointPlaneMegatheorem`, `Projectivization.exists_rudnevPointPlaneBound_of_charP`, `Projectivization.exists_const_hyperplaneIncidences_le_of_charZero`, `Projectivization.exists_const_hyperplaneIncidences_le_of_card_le_mul_sq`.

**Literature-linked results**

- *theorem, close match* — Duality, Cauchy-Schwarz K_{2,2}-free incidence bounds, characteristic-cutoff partitioning reductions, and point-plane incidence bounds across characteristic zero and positive characteristic. (84 declarations; Guth 2016; Kollár 2014; Elekes 1997)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*


### Bertini Plane Sections and Line-Surface Intersection Bounds

`PaperLib.Combinatorics.PointPlaneIncidence.BertiniSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/BertiniSlice.lean) · 3 public theorems · 1 definitions · 1,416 lines

This module completes the Bertini irreducibility theorem for generic plane sections of an irreducible projective surface `V(g) ⊂ ℙ³(K)` of degree `e ≥ 1` over an algebraically closed field `K` (with `char K = 0` or `e < char K`), and deduces the projective Bézout bound on the number of lines contained in the intersection of two surfaces `V(g) ∩ V(h)` when `g ∤ h`.

**Main results**

- `Projectivization.isAbsolutelyIrreducible_pencilRatFunc`: the generic pencil section `pencilRatFunc g₁ ∈ K(λ)[X₀, X₁, X₂]` is absolutely irreducible.
- `Projectivization.exists_bertini_plane_section`: existence of an invertible linear coordinate change `N ∈ GL₄(K)` whose plane section `y₃ = 0` preserves irreducibility of `g`, preserves non-divisibility `¬ g ∣ h`, and avoids any prescribed finite set of nonzero vectors `V_bad`.
- `Projectivization.card_lines_on_surface_inter_le`: if `g` is irreducible homogeneous of degree `e ≥ 1` (`p = 0 ∨ e < p`), `h` is homogeneous of degree `d_h`, and `¬ g ∣ h`, then at most `e * d_h` lines in `ℙ³(K)` lie in `V(g) ∩ V(h)`.

**Literature-linked results**

- *theorem, close match* — Irreducibility of generic plane sections of irreducible surfaces in P^3 and Bezout-type upper bounds on lines on a surface meeting an external line. (3 declarations; Kollár 2014; Rudnev 2017; Griffiths & Harris 1994)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Homogeneous Polynomial Spaces and Bivariate Shift Growth

`PaperLib.Combinatorics.PointPlaneIncidence.BivariateShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/BivariateShift.lean) · 20 public theorems · 6 definitions · 793 lines

This module develops basic dimension formulas for spaces of homogeneous polynomials `homSub n K r`, the coordinate-dropping exact sequence (`dropLastHom` and `mulLastHom`), and the bivariate shift-growth theorem: a nonzero subspace `J ≤ homSub 2 K j` whose shift `X₀ · J + X₁ · J` has dimension `dim J + 1` admits a nonzero homogeneous common divisor of degree `(j + 1) - dim J`.

**Public declarations** (extracted from source; the module docstring lists none)

`homSub`, `dropLast`, `dropLastHom`, `mulLastHom`, `mulVar2`, `shiftSum`, `exists_common_divisor_bivariate`

**Literature-linked results**

- *theorem, close match* — Exactness of coordinate-dropping sequences on homogeneous polynomials and bivariate shift-growth / common-factor criteria. (20 declarations; Guth 2016; Kollár 2014; Rudnev 2017)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*


### Truncated Formal Graph Expansion and Coordinate Normalization for Surfaces in `ℙ³`

`PaperLib.Combinatorics.PointPlaneIncidence.FormalGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/FormalGraph.lean) · 30 public theorems · 5 definitions · 990 lines

This module provides the local power-series (truncated polynomial) machinery used in the Pick–Berwald theorem on irreducible surfaces `V(g) ⊂ ℙ³(K)`:

1. `EqMod N` congruence on `K[x, y]` modulo total degree `> N`, `evalZ`, and Hensel existence and uniqueness (`exists_henselGraph`, `eqMod_of_evalZ_eqMod_zero`).
2. Coordinate normalization at a smooth point (`normMat`), scalar rescaling of `g`, and the unified shear transformation (`shearMat`, `shear_graph_eqMod`).

**Public declarations** (extracted from source; the module docstring lists none)

`EqMod`, `trunc`, `evalZ`, `exists_henselGraph`, `eqMod_of_evalZ_eqMod_zero`, `normMat`, `shearMat`, `shear_graph_eqMod`

**Literature-linked results**

- *theorem, close match* — Truncated ring-congruence identities, formal implicit-function expansion at smooth surface points, and shear normalization preserving tangent-plane coordinates. (30 declarations; Rudnev 2017; Kollár 2014)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


### Plane Restriction and Generic Pencil Irreducibility over `K(λ)`

`PaperLib.Combinatorics.PointPlaneIncidence.GenericPencil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/GenericPencil.lean) · 24 public theorems · 10 definitions · 1,285 lines

This file provides the plane-restriction homomorphism `planeRestrict` (`X 3 ↦ 0`), generic linear coordinate changes making a degree-`e` irreducible surface separable along the base axis, and the irreducibility and non-divisibility of the generic pencil section `pencilRatFunc g` in `K(λ)[X₀, X₁, X₂]`.

**Main declarations**

- `Projectivization.planeRestrict`: restriction `X 3 ↦ 0` from `K[X₀, X₁, X₂, X₃]` to `K[X₀, X₁, X₂]`.
- `Projectivization.exists_generic_coord_change`: generic `M ∈ GL₄(K)` avoiding `V_bad` with separable base-line restriction.
- `Projectivization.pencilPoly`, `Projectivization.pencilRatFunc`, `Projectivization.shearMatrix`: the generic pencil `X 3 ↦ λ · X 2`.
- `Projectivization.irreducible_pencilRatFunc`, `Projectivization.not_dvd_pencilRatFunc`: irreducibility and non-divisibility over `RatFunc K`.

**Literature-linked results**

- *theorem, close match* — Generic coordinate-change separability and irreducibility of the generic plane-section pencil over the rational function field K(lambda). (24 declarations; Kollár 2014; Rudnev 2017)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*


### Local Graph Taylor Relations for Surface Forms in `ℙ³`

`PaperLib.Combinatorics.PointPlaneIncidence.GraphForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/GraphForms.lean) · 12 public theorems · 9 definitions · 1,132 lines

This module links the second- and third-order surface forms `surfP2 g`, `surfP3 g`, and the `2 × 2` minors `surfMinor0`–`surfMinor3` evaluated on the formal graph `(x, y, f(x, y), 1)` to the explicit bivariate Taylor differential operators `graphQ20`–`graphQ03` applied to `f`.

**Public declarations** (extracted from source; the module docstring lists none)

`shiftA`, `graphQ20`, `graphQ11`, `graphQ02`, `graphQ30`, `graphQ21`, `graphQ12`, `graphQ03`, `graph_surfP2_surfP3_eqMod`, `graph_surfABC_imp_Q2_eqMod_zero`, `graph_surfMinors_imp_eqMod_zero`

**Literature-linked results**

- *theorem, close match* — Formal Taylor identities relating vanishing of surface fundamental forms and 2x2 minors along a local graph (x, y, f(x, y), 1) to differential equations on f. (12 declarations; Rudnev 2017; Kollár 2014)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


### Projective Hilbert Functions of Finite Point Sets and Davis's Lemma

`PaperLib.Combinatorics.PointPlaneIncidence.HilbertDavis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/HilbertDavis.lean) · 11 public theorems · 8 definitions · 1,492 lines

This module develops the homogeneous vanishing ideal `ptIdeal`, projective Hilbert function `hilbPt`, and first-difference Hilbert sequence `deltaPt` for finite point sets `S ⊂ ℙ(K^n)` over an arbitrary field `K`, together with Davis's lemma for finite point sets in `ℙ²(K)`:

- `PaperLib.Projectivization.ptIdeal`, `PaperLib.Projectivization.hilbPt`, `PaperLib.Projectivization.deltaPt`: degree-`r` vanishing ideal, Hilbert function, and first difference for `S : Finset (ℙ K (Fin n → K))`.
- `PaperLib.Projectivization.hilbPt_le_card`, `PaperLib.Projectivization.hilbPt_eq_card_of_ge`, `PaperLib.Projectivization.hilbPt_mono`, `PaperLib.Projectivization.sum_deltaPt_eq_hilbPt`: cardinality bound, projective Lagrange interpolation, monotonicity over arbitrary fields, and telescoping difference sum.
- `PaperLib.Projectivization.deltaPt_succ_le_of_lt`, `PaperLib.Projectivization.deltaPt_eq_zero_imp_hilbPt_eq_card`, `PaperLib.Projectivization.deltaPt_le_of_vanishes_hom`: planar Hilbert-difference descent, early stabilization, and degree bound on hypersurfaces.
- `PaperLib.Projectivization.davis_common_factor`: Davis's common-divisor lemma over algebraically closed fields.

**Public declarations** (extracted from source; the module docstring lists none)

`ptIdeal`, `hilbPt`, `deltaPt`

**Literature-linked results**

- *theorem, close match* — Cardinality bound, Lagrange stabilization, monotonicity, telescoping identity, planar Hilbert-difference descent, hypersurface degree bound, and Davis's common-divisor lemma. (10 declarations; Kollár 2014; Rudnev 2017)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*


### Klein–Stereographic Line Projection and Balanced Reduction for Rudnev's Theorem

`PaperLib.Combinatorics.PointPlaneIncidence.KleinProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/KleinProjection.lean) · 10 public theorems · 12 definitions · 1,250 lines

This module provides the geometric reduction of three-dimensional projective point–plane incidences to bipartite intersections between two families of pairwise-skew lines in `ℙ³(K)` over an algebraically closed field `K`, together with the balanced and large-characteristic partitioning reduction.

**Main declarations**

- `Projectivization.ProjLine`, `Projectivization.ProjLine.Meets`, `Projectivization.ProjLine.ofBasis`, `Projectivization.ProjLine.meets_ofBasis_iff`: projective lines in `ℙ³(K)` represented as 2-dimensional subspaces of `Fin 4 → K` and determinantal intersection criterion.
- `Projectivization.exists_skew_projLines_of_point_plane`: over any infinite field `K`, generic `GL₄(K)` coordinate change followed by the Klein quadric hyperplane section `{p₀₁ + p₂₃ = 0}` and stereographic projection produces pairwise-skew line families `𝒜, ℬ` in `ℙ³(K)` preserving incidences and common-neighbor collinearity bounds.
- `Projectivization.rudnev_of_balanced_skew_lines`: reduces Rudnev's point–plane incidence theorem over arbitrary fields `F` of characteristic `p` with `#P ≤ #Q` and `p ≠ 0 → #P < p ^ 2` to the balanced (`#ℬ ≤ #𝒜`), algebraically closed, large-characteristic (`p = 0 ∨ M₀ * #𝒜 < p ^ 2`) skew-line intersection bound.

**Literature-linked results**

- *theorem, exact match* — Klein-quadric stereographic reduction of 3D projective point-plane incidences to bipartite intersections between two families of pairwise-skew lines in P^3. (10 declarations; Rudnev 2017; Guth 2016)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*


### Hilbert Function Bound for Skew Line Families on an Irreducible Surface

`PaperLib.Combinatorics.PointPlaneIncidence.LineHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/LineHilbert.lean) · 1 public theorems · 2 definitions · 925 lines

This module proves the Hilbert-function and Davis's-lemma incidence bound `Projectivization.card_meets_hilbert_davis_le` for two pairwise skew finite families `𝒜, ℬ` of projective lines lying on an irreducible homogeneous surface `V(g) ⊂ ℙ³(K)` of degree `e ≥ 1` (with `p = 0 ∨ e < p`):

**Public declarations** (extracted from source; the module docstring lists none)

`card_meets_hilbert_davis_le`

**Literature-linked results**

- *theorem, close match* — Hilbert-function upper bound on incidences between two finite families of pairwise-skew projective lines lying on an irreducible surface in P^3. (1 declaration; Rudnev 2017; Kollár 2014)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


### Lines on Projective Surfaces in `ℙ³(K)`

`PaperLib.Combinatorics.PointPlaneIncidence.LineSurface` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/LineSurface.lean) · 22 public theorems · 5 definitions · 1,487 lines

This module develops the foundational interface between projective lines (`Projectivization.ProjLine`) and homogeneous polynomials in `MvPolynomial (Fin 4) K`:

- `Projectivization.ProjLine.exists_basis`, `Projectivization.ProjLine.mapEquiv`, `Projectivization.exists_linearEquiv_skew_lines`: basis extraction and `GL₄(K)` action on lines.
- `Projectivization.VanishesOnLine` and `Projectivization.linePoly`: line vanishing and univariate restriction `p(T) = f(u + T v)`.
- `Projectivization.card_meets_of_not_vanishesOnLine_le`: a line not lying on a degree-`D` surface meets at most `D` pairwise-skew lines contained in the surface.
- `Projectivization.exists_homogeneous_vanishesOnLine`: parameter counting produces a nonzero homogeneous polynomial of degree `D` vanishing on a finite set `ℒ` of lines whenever `6 * #ℒ < (D + 3) * (D + 2)`.
- `Projectivization.exists_irreducible_factors_of_isHomogeneous`: factorization of a nonzero homogeneous polynomial into pairwise non-dividing irreducible homogeneous factors of total degree `≤ D`, covering every line in its zero locus.
- `Projectivization.card_meets_deg_one_le` and `Projectivization.card_meets_deg_two_le`: incidence bounds for pairwise-skew line families on planes (`deg = 1`) and irreducible quadrics (`deg = 2`).

**Public declarations** (extracted from source; the module docstring lists none)

`ProjLine.exists_basis`, `ProjLine.mapEquiv`, `VanishesOnLine`, `exists_linearEquiv_skew_lines`, `linePoly`, `card_meets_of_not_vanishesOnLine_le`, `six_mul_finrank_homogeneousSubmodule_fin4`, `exists_homogeneous_vanishesOnLine`, `exists_irreducible_factors_of_isHomogeneous`, `card_meets_deg_one_le`, `card_meets_deg_two_le`

**Literature-linked results**

- *theorem, close match* — Parameter-counting construction of low-degree surfaces containing lines, irreducible homogeneous factorization, and skew-line intersection bounds on planes and quadrics. (22 declarations; Rudnev 2017; Kollár 2014; Hartshorne 1977)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Pick–Berwald / Salmon–Cayley Vanishing and Degree `≥ 3` Line Incidences

`PaperLib.Combinatorics.PointPlaneIncidence.PickBerwald` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/PickBerwald.lean) · 2 public theorems · 1 definitions · 1,385 lines

This module establishes the Pick–Berwald / Salmon–Cayley non-vanishing theorems on irreducible surfaces `V(g) ⊂ ℙ³(K)` of degree `e` over an algebraically closed field `K` of characteristic `p`:

- `Projectivization.not_dvd_surfABC_of_irreducible`: for `2 ≤ e` and `p = 0 ∨ e < p`, `g` cannot simultaneously divide `surfA g`, `surfB g`, and `surfC g` (otherwise `X₂ ∣ g`).
- `Projectivization.not_dvd_surfMinors_of_irreducible`: for `3 ≤ e` and `p = 0 ∨ 10 * e < p`, if `¬ g ∣ surfDisc g`, then `g` cannot simultaneously divide all four cubic–quadratic minors `surfMinor0 g`–`surfMinor3 g` (otherwise `g` is a smooth quadric up to `GL₄(K)`).

**Public declarations** (extracted from source; the module docstring lists none)

`not_dvd_surfABC_of_irreducible`, `not_dvd_surfMinors_of_irreducible`

**Literature-linked results**

- *theorem, close match* — Pick-Berwald / Salmon-Cayley non-divisibility theorems for second- and third-order fundamental forms and minors on non-quadric irreducible surfaces in P^3. (2 declarations; Rudnev 2017; Kollár 2014)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


### Proof of Rudnev's Point–Plane Incidence Theorem

`PaperLib.Combinatorics.PointPlaneIncidence.RudnevProof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/RudnevProof.lean) · 1 public theorems · 0 definitions · 390 lines

This module proves the balanced bipartite skew-line incidence theorem over algebraically closed fields of large characteristic (`card_meets_balanced_skew_lines_le`) by combining:

- parameter counting (`LineSurface.exists_homogeneous_vanishesOnLine`),
- irreducible homogeneous factorization (`LineSurface.exists_irreducible_factors_of_isHomogeneous`),
- cross-component and pairwise-intersection line bounds (`LineSurface.card_meets_of_not_vanishesOnLine_le`, `BertiniSlice.card_lines_on_surface_inter_le`),
- the degree `1`, degree `2`, and degree `≥ 3` irreducible surface bounds (`LineSurface.card_meets_deg_one_le`, `LineSurface.card_meets_deg_two_le`, `SurfaceIncidence.card_meets_deg_ge_three_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`rudnev_point_plane_incidence_orthogonal`

**Literature-linked results**

- *theorem, exact match* — Proof of Rudnev's three-dimensional projective point-plane incidence bound over fields of zero or large positive characteristic via skew-line incidences on algebraic surfaces. (1 declaration; Rudnev 2017; Kollár 2014)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


### Roche-Newton–Rudnev–Shkredov Sum–Product and Three-Variable Expander Bounds

`PaperLib.Combinatorics.PointPlaneIncidence.SumProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/SumProduct.lean) · 35 public theorems · 1 definitions · 780 lines

This module derives sum–product, difference–product, and three-variable expander bounds from Rudnev's three-dimensional point–plane incidence theorem and the Roche-Newton–Rudnev–Shkredov additive energy estimates, together with prime-field cutoff sharpness counterexamples:

1. **Self-energy and conditional sum–product bounds**: right negation preserves additive energy, giving `#X ^ 2 * #Z ^ 2 ≤ #(X - Z) * X.addEnergy Z`. Under `Projectivization.RudnevPointPlaneBound F p C_rud`, specializing `X = Y = Z = A` collapses the collinearity term via `#(A * A) ≤ #A ^ 2`, yielding self-energy, cube, and `6 / 5` sum–product and difference–product bounds under `#A ^ 8 ≤ p ^ 5`.
2. **Unconditional sum–product corollaries (`@[megatheorem_corollary]`)**: uniform self-energy, sum–product, and difference–product bounds in characteristic zero, positive characteristic, and `ZMod p`.
3. **Three-variable expander `A * B + C` and incidence bijection**: `Finset.mulAddEnergy A B C` satisfies Cauchy–Schwarz against `#(A * B + C)` and equals the projective point–plane incidence count between `(A ×ˢ C ×ˢ (-B)).map (tupleChartEmbedding F 0)` and `((-C) ×ˢ B ×ˢ A).map (tupleChartEmbedding F 2)`, giving conditional and unconditional `√(#A * #B * #C)` and `#A ^ (3 / 2)` expander bounds and the unrestricted `ZMod p` bound `c * min ((#A) ^ (3 / 2)) p ≤ #(A * A + A)`.
4. **Positive-characteristic cutoff sharpness**: `A = Finset.univ` in `ZMod p` refutes both unrestricted `6 / 5` sum–product and `3 / 2` three-variable expander bounds.

**Main declarations**

- `Finset.addEnergy_neg_right`, `Finset.le_card_sub_mul_addEnergy`, `Finset.addEnergy_self_le_of_rudnevPointPlaneBound`, `Finset.card_cube_le_card_add_mul_card_mul_rpow_of_rudnevPointPlaneBound`, `Finset.card_cube_le_card_sub_mul_card_mul_rpow_of_rudnevPointPlaneBound`, `Finset.rpow_six_fifths_le_max_card_add_card_mul_of_rudnevPointPlaneBound`, `Finset.rpow_six_fifths_le_max_card_sub_card_mul_of_rudnevPointPlaneBound`.
- `Finset.exists_const_addEnergy_self_le_charZero`, `Finset.exists_const_addEnergy_self_le_charP`, `Finset.exists_const_addEnergy_self_le_zmod`, `Finset.exists_const_sum_product_charZero`, `Finset.exists_const_diff_product_charZero`, `Finset.exists_const_sum_product_charP`, `Finset.exists_const_diff_product_charP`, `Finset.exists_const_sum_product_zmod`, `Finset.exists_const_diff_product_zmod`.
- `Finset.mulAddEnergy`, `Finset.mulAddEnergy_def`, `Finset.mulAddEnergy_eq_card_filter`, `Finset.mulAddEnergy_empty_left`, `Finset.mulAddEnergy_empty_mid`, `Finset.mulAddEnergy_empty_right`, `Finset.le_mulAddEnergy`, `Finset.mulAddEnergy_pos`, `Finset.sq_card_mul_le_card_mul_add_mul_mulAddEnergy`, `Finset.mulAddEnergy_eq_hyperplaneIncidences`, `Finset.exists_mulAddEnergy_pos_rat`.
- `Finset.sqrt_mul_le_card_mul_add_of_rudnevPointPlaneBound`, `Finset.rpow_three_halves_le_card_mul_add_self_of_rudnevPointPlaneBound`, `Finset.exists_const_card_mul_add_ge_charZero`, `Finset.exists_const_card_mul_add_ge_charP`, `Finset.exists_const_card_mul_add_ge_zmod`, `Finset.exists_const_card_mul_add_self_ge_charZero`, `Finset.exists_const_card_mul_add_self_ge_charP`, `Finset.exists_const_card_mul_add_self_ge_zmod`.
- `Finset.exists_prime_counterexample_sum_product_zmod`, `Finset.exists_prime_counterexample_mul_add_self_zmod`.

**Literature-linked results**

- *theorem, exact match* — Roche-Newton-Rudnev-Shkredov 6/5 sum-product and difference-product bounds and three-variable A * B + C expander lower bounds derived from Rudnev's incidence theorem. (35 declarations; Roche-Newton, Rudnev & Shkredov 2016; Rudnev 2017; Elekes 1997)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Roche-Newton, Rudnev & Shkredov 2016](https://doi.org/10.1016/j.aim.2016.02.019), *New sum-product type estimates over finite fields*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Elekes 1997](https://doi.org/10.4064/aa-81-4-365-367), *On the number of sums and products*


### `GL₄`-Covariance of Surface Fundamental Forms and Divisibility

`PaperLib.Combinatorics.PointPlaneIncidence.SurfaceCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/SurfaceCovariance.lean) · 10 public theorems · 3 definitions · 904 lines

This module proves that for an irreducible homogeneous surface `V(g) ⊂ ℙ³(K)` of degree `e` over an algebraically closed field `K` (with `∂₂ g ≠ 0`) and any invertible linear change of coordinates `T ∈ GL₄(K)` sending `g` to `g' := linearSubst T g`:

- `dvd_surfDisc_linearSubst`: `g ∣ surfDisc g → g' ∣ surfDisc g'`.
- `dvd_surfABC_linearSubst`: `(g ∣ surfA g ∧ g ∣ surfB g ∧ g ∣ surfC g) →` `g' ∣ surfA g' ∧ g' ∣ surfB g' ∧ g' ∣ surfC g'`.
- `dvd_surfMinors_linearSubst`: `(g ∣ surfMinor0 g ∧ ... ∧ g ∣ surfMinor3 g) →` `g' ∣ surfMinor0 g' ∧ ... ∧ g' ∣ surfMinor3 g'`.

**Public declarations** (extracted from source; the module docstring lists none)

`linearSubstAlgEquiv`, `surfForms_linearSubst_at_point`, `dvd_surfDisc_linearSubst`, `dvd_surfABC_linearSubst`, `dvd_surfMinors_linearSubst`

**Literature-linked results**

- *theorem, close match* — GL_4-covariance of irreducibility, quadratic discriminants, and divisibility of surface fundamental forms and minors in P^3. (10 declarations; Rudnev 2017; Kollár 2014)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


### Fundamental Forms, Minors, and `GL₄`-Covariance on Surfaces in `ℙ³`

`PaperLib.Combinatorics.PointPlaneIncidence.SurfaceForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/SurfaceForms.lean) · 69 public theorems · 25 definitions · 1,490 lines

This module provides algebraic hypersurface and surface differential-form machinery used for irreducible surfaces `V(g) ⊂ ℙ³(K)` of degree `e ≥ 3`:

1. `vanishes_on_zeroSet_imp_dvd_fin`, `exists_zero_and_ne_zero_fin` (and their `ℙ³` specializations `vanishes_on_zeroSet_imp_dvd` and `exists_zero_and_ne_zero`): Nullstellensatz for an irreducible homogeneous hypersurface in `ℙⁿ` over an algebraically closed field, together with Euler's identity (`sum_X_mul_pderiv_eq`) and nonvanishing partial derivatives (`exists_pderiv_ne_zero_of_cast_ne_zero`, `exists_pderiv_ne_zero`).
2. `quadDisc`, `minor0`–`minor3`: explicit polynomial formulas for the discriminant of a binary quadratic form and the four `3 × 3` Sylvester-type minors characterizing when a binary cubic form is divisible by a binary quadratic form.
3. `taylorMap`, `surfA`–`surfD3`, `surfDisc`, `surfMinor0`–`surfMinor3`: the tangent-space second and third fundamental forms of `V(g)`, their homogeneity degrees, vanishing at intersections of pairs of lines on `V(g)`, and `GL₄`-invariance of divisibility by `g`.

**Public declarations** (extracted from source; the module docstring lists none)

`vanishes_on_zeroSet_imp_dvd`, `exists_zero_and_ne_zero`, `quadDisc`, `minor0`, `minor1`, `minor2`, `minor3`, `lineTaylor`, `tanVec1`, `tanVec2`, `taylorMap`, `m2`, `surfP2`, `surfP3`, `surfA`, `surfB`, `surfC`, `surfD0`, `surfD1`, `surfD2`, `surfD3`, `surfDisc`, `surfMinor0`, `surfMinor1`, `surfMinor2`, `surfMinor3`, `surfMinors_eval_zero_of_meets`, `surfABC_eval_zero_of_meets_of_disc_zero`

**Literature-linked results**

- *theorem, close match* — Euler homogeneity identity, irreducible hypersurface Nullstellensatz divisibility, and vanishing of surface minors at points incident to multiple surface lines. (69 declarations; Rudnev 2017; Kollár 2014; Hartshorne 1977)

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Line–Line Incidences on Irreducible Surfaces of Degree `≥ 3`

`PaperLib.Combinatorics.PointPlaneIncidence.SurfaceIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PointPlaneIncidence/SurfaceIncidence.lean) · 1 public theorems · 0 definitions · 531 lines

This module combines the Pick–Berwald / Salmon–Cayley non-vanishing theorems (`PickBerwald.not_dvd_surfABC_of_irreducible`, `PickBerwald.not_dvd_surfMinors_of_irreducible`) with `BertiniSlice.card_lines_on_surface_inter_le` and `LineHilbert.card_meets_hilbert_davis_le` to prove `Projectivization.card_meets_deg_ge_three_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`card_meets_deg_ge_three_le`

**Literature-linked results**

- *theorem, exact match* — Bipartite intersection bound for two families of pairwise-skew lines contained in an irreducible surface of degree >= 3 in P^3. (1 declaration; Rudnev 2017; Kollár 2014)

**Sources**: [Guth 2016](https://doi.org/10.1090/ulect/064), *Polynomial Methods in Combinatorics*; [Rudnev 2017](https://doi.org/10.1007/s00493-016-3329-6), *On the Number of Incidences Between Points and Planes in Three Dimensions*; [Kollár 2014](https://doi.org/10.1016/j.aim.2014.11.014), *Szemerédi–Trotter-type theorems in dimension 3*


