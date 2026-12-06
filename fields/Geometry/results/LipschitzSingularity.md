# Lipschitz Singularity

Area `PaperLib.Geometry.LipschitzSingularity` of DeepMind's PaperLib: 2 modules, 128 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArcTangency` | 72 | Inner Extended Distance, Lipschitz Normal Embedding, and Arc Tangency Orders |
| `PolarTangentCone` | 56 | Polar Coordinates, Strict Transforms, and Whitney Tangent Cones |

### Inner Extended Distance, Lipschitz Normal Embedding, and Arc Tangency Orders

`PaperLib.Geometry.LipschitzSingularity.ArcTangency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LipschitzSingularity/ArcTangency.lean) · 72 public theorems · 10 definitions · 933 lines

Flags: 1 formalization caveat

In the Lipschitz geometry of singularities, an embedded subset `X` of a real normed space (or, more generally, an extended pseudometric space) carries two natural distances: the ambient (outer) extended distance `edist`, and the inner extended distance `innerEDistOn X` obtained as the infimum of lengths of continuous paths staying inside `X` (defined directly via `TauCeti.intrinsicEDist` on the subtype `X`). A subset `X` is *Lipschitz normally embedded* (LNE) if `innerEDistOn X` is bounded above by a constant multiple of `edist` on `X`.

**Main declarations**

- `LipschitzSingularity.innerEDistOn`: inner extended distance on a subset `X` via `TauCeti.intrinsicEDist`, returning `⊤` outside `X × X`.
- `LipschitzSingularity.IsLipschitzNormallyEmbedded`: Lipschitz normal embedding predicate comparing `innerEDistOn X` against `edist` on `X`, together with `LipschitzSingularity.isLipschitzNormallyEmbedded_iff_two_sided`, `LipschitzSingularity.isLipschitzNormallyEmbedded_iff_biLipschitzWith_id`, `Convex.innerEDistOn_eq_edist`, and `Convex.isLipschitzNormallyEmbedded`.
- `LipschitzSingularity.orderAtZero`: asymptotic vanishing order in `EReal` along `𝓝[>] (0 : ℝ)`, with `LipschitzSingularity.coe_le_orderAtZero_of_eventually_le`, `LipschitzSingularity.orderAtZero_le_coe_of_eventually_ge`, `LipschitzSingularity.orderAtZero_anti`, `LipschitzSingularity.orderAtZero_const_mul`, `LipschitzSingularity.orderAtZero_eq_of_biLipschitz_eventually`, `LipschitzSingularity.min_le_orderAtZero_add`, and `LipschitzSingularity.orderAtZero_ofReal_rpow`.
- `LipschitzSingularity.IsNormArcIn`, `LipschitzSingularity.outerTord`, `LipschitzSingularity.innerTord`, `LipschitzSingularity.arcDiam`, `LipschitzSingularity.arcSetTord`, and `LipschitzSingularity.hausdorffArcDist`.
- `LipschitzSingularity.innerTord_eq_outerTord_of_isLNE`, `LipschitzSingularity.outerTord_comp_of_biLipschitzOnWith`, `LipschitzSingularity.hausdorffArcDist_triangle`, `LipschitzSingularity.hausdorffArcDist_eq_of_le`, `LipschitzSingularity.tendsto_unit_eq_of_one_lt_outerTord`, and `LipschitzSingularity.leading_coord_eq_of_lt_outerTord`.
- `LipschitzSingularity.isLipschitzNormallyEmbedded_univ_euclideanTwo`, `LipschitzSingularity.not_isLipschitzNormallyEmbedded_pair_euclideanTwo`, `LipschitzSingularity.outerTord_orthogonal_rays_euclideanTwo`, and `LipschitzSingularity.outerTord_ray_parabolicNormArc_euclideanTwo`.

**Literature-linked results**

- *theorem, exact match* — Ambient inner extended distance, Lipschitz normal embedding predicate, norm-parametrized arcs, and inner/outer tangency orders. (8 declarations; Birbrair & Mostowski 2000; Birbrair & Mendes 2018; Sampaio 2015)
- *theorem, exact match* — Bi-Lipschitz equivalence characterization of LNE sets, convexity sufficiency, and equality of inner and outer tangency orders. (6 declarations; Birbrair & Mostowski 2000; Birbrair & Mendes 2018; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Gromov 2007](https://doi.org/10.1007/978-0-8176-4583-0), *Metric Structures for Riemannian and Non-Riemannian Spaces*; [Birbrair & Mostowski 2000](https://doi.org/10.1307/mmj/1030374672), *Normal embeddings of semialgebraic sets*; [Birbrair & Mendes 2018](https://doi.org/10.1007/978-3-319-73639-6_19), *Arc Criterion of Normal Embedding*; [Sampaio 2015](https://doi.org/10.1007/s00029-015-0195-9), *Bi-Lipschitz homeomorphic subanalytic sets have bi-Lipschitz homeomorphic tangent cones*


### Polar Coordinates, Strict Transforms, and Whitney Tangent Cones

`PaperLib.Geometry.LipschitzSingularity.PolarTangentCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/LipschitzSingularity/PolarTangentCone.lean) · 56 public theorems · 10 definitions · 939 lines

Polar-coordinate geometry and positive (Whitney $C_3$ / Bouligand) tangent cone identities at the origin of real normed spaces, together with tangent-cone computations for perturbed weighted-homogeneous orbits on `EuclideanSpace 𝕜 (Fin N)` over any `[RCLike 𝕜]`.

**Main declarations**

- `LipschitzSingularity.germLink`, `LipschitzSingularity.polarMap`, `LipschitzSingularity.radialCone`, `LipschitzSingularity.polarStrictTransform`, `LipschitzSingularity.zeroRadiusLink`: spherical links, polar coordinate map, radial cones, polar strict transforms, and zero-radius links `Link₀[X]` with closedness, compactness under `[ProperSpace E]`, monotonicity, union compatibility, and `zeroRadiusLink_radialCone`.
- `LipschitzSingularity.posTangentConeAt_zero_mono`, `LipschitzSingularity.posTangentConeAt_zero_union`, `LipschitzSingularity.mem_posTangentConeAt_zero_iff_mem_zeroRadiusLink`, `LipschitzSingularity.posTangentConeAt_zero_sdiff_zero_eq`, `LipschitzSingularity.zero_mem_closure_sdiff_iff_zeroRadiusLink_nonempty`, `LipschitzSingularity.posTangentConeAt_zero_eq_radialCone_zeroRadiusLink`, `LipschitzSingularity.zeroRadiusLink_posTangentConeAt_zero`, `LipschitzSingularity.posTangentConeAt_zero_idempotent`, `LipschitzSingularity.posTangentConeAt_zero_radialCone`: polar characterization and idempotence of `posTangentConeAt X 0`.
- `LipschitzSingularity.weightedScale`, `LipschitzSingularity.coordTruncProj`, `LipschitzSingularity.perturbedWeightedOrbit`, `LipschitzSingularity.posTangentConeAt_zero_perturbedWeightedOrbit`, `LipschitzSingularity.exists_posTangentConeAt_zero_perturbedWeightedOrbit`, `LipschitzSingularity.posTangentConeAt_zero_perturbedWeightedOrbit_subset_halfPlane`: weighted scaling, coordinate truncation, and exact tangent cones of perturbed weighted-homogeneous orbits.
- `LipschitzSingularity.betaHorn`, `LipschitzSingularity.posTangentConeAt_zero_betaHorn`, `LipschitzSingularity.unitCone3D`, `LipschitzSingularity.posTangentConeAt_zero_unitCone3D`: concrete `EuclideanSpace ℝ (Fin 3)` witnesses (`β`-horns and the standard 3D circular cone).

**Literature-linked results**

- *theorem, exact match* — Germ links, spherical polar blow-up map, radial cones, polar strict transforms, zero-radius links, and weighted orbits. (7 declarations; Whitney 1965; Sampaio 2015; Birbrair, Fernandes, Lê & Sampaio 2015)
- *theorem, exact match* — Idempotence of Whitney tangent cones and explicit tangent cone calculations for weighted orbits, beta-horns, and 3D cones. (7 declarations; Whitney 1965; Sampaio 2015; Łojasiewicz 1991)

**Sources**: [Łojasiewicz 1991](https://doi.org/10.1007/978-3-0348-7617-9), *Introduction to Complex Analytic Geometry*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Whitney 1965](https://doi.org/10.2307/1970400), *Tangents to an Analytic Variety*; [Sampaio 2015](https://doi.org/10.1007/s00029-015-0195-9), *Bi-Lipschitz homeomorphic subanalytic sets have bi-Lipschitz homeomorphic tangent cones*; [Birbrair, Fernandes, Lê & Sampaio 2015](https://doi.org/10.1090/proc/12783), *Lipschitz regular complex algebraic sets are smooth*


