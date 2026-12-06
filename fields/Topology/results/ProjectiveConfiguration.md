# Projective Configuration

Area `PaperLib.Topology.ProjectiveConfiguration` of DeepMind's PaperLib: 3 modules, 99 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Covering` | 43 | Antipodal Sphere Coverings, Co-Orientation Lifting, and Sharpness (under standard Lean axioms) |
| `Defs` | 51 | Linear and Projective Configuration Spaces, Orthant Chambers, and Wall-Crossing Homotopy |
| `Transversality` | 5 | Stratified Wall-Crossing Approximation and Cerf Completeness in Dimension Two |

### Antipodal Sphere Coverings, Co-Orientation Lifting, and Sharpness (under standard Lean axioms)

`PaperLib.Topology.ProjectiveConfiguration.Covering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ProjectiveConfiguration/Covering.lean) · 43 public theorems · 12 definitions · 767 lines

This module establishes the unconditional two-sheeted `ℤˣ`-quotient covering map `sphereToProjectivization : Metric.sphere (0 : W) 1 → ℙ ℝ W` for any real normed vector space `W` (finite- or infinite-dimensional), coordinatewise path and relative homotopy lifting from ordered projective configurations `OrderedConfigurationSpace (ℙ ℝ W) I` to `LinearConfigurationSpace ℝ W I`, the strand monodromy invariant `strandMonodromy : Path L L → I → ℤˣ`, and four standard Lean axioms base-case, dimension-sharpness, endpoint-sharpness, and nontrivial-monodromy results.

**Public declarations** (extracted from source; the module docstring lists none)

`sphereToProjectivization`, `sphereToProjectivization_apply`, `continuous_sphereToProjectivization`, `sphereToProjectivization_neg`, `sphereToProjectivization_smul`, `sphereToProjectivization_eq_iff_eq_or_eq_neg`, `sphereToProjectivization_eq_iff_mem_orbit`, `radialNormalize`, `continuous_radialNormalize`, `sphereToProjectivization_radialNormalize`, `isQuotientMap_sphereToProjectivization`, `isQuotientCoveringMap_sphereToProjectivization`, `isCoveringMap_sphereToProjectivization`, `sphereQuotientToProjectivization`, `sphereQuotientHomeomorphProjectivization`, `sphereQuotientHomeomorphProjectivization_mk`, `SphereLift`, `SphereLift.ext`, `SphereLift.mk_apply`, `SphereLift.proj`, `SphereLift.arbitrary`, `pairwiseLinearIndependent_of_sphereToProjectivization_eq`, `SphereLift.toLinearConfig`, `SphereLift.toLinearConfig_apply`, `SphereLift.toProjectiveConfig_toLinearConfig`, `SphereLift.isGenericLinearConfig_toLinearConfig_iff`, `projectiveCoordMap`, `projectiveCoordMap_apply`, `liftCoordPath`, `liftCoordPath_zero`, `sphereToProjectivization_liftCoordPath`, `eq_liftCoordPath_iff`, `terminalSphereLift`, `terminalSphereLift_apply`, `liftProjectiveConfigPath`, `liftProjectiveConfigPath_apply`, `toProjectiveConfig_liftProjectiveConfigPath_apply`, `terminalSphereLift_refl`, `terminalSphereLift_trans`, `terminalSphereLift_eq_of_homotopic` …

**Sources**: [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; Munkres 2000, *Topology*; [Manturov & Nikonov 2015](https://doi.org/10.1142/s0218216515410096), *On braids and groups Gnk*


### Linear and Projective Configuration Spaces, Orthant Chambers, and Wall-Crossing Homotopy

`PaperLib.Topology.ProjectiveConfiguration.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ProjectiveConfiguration/Defs.lean) · 51 public theorems · 18 definitions · 937 lines

Given a division ring `K`, a left `K`-module `W`, and an indexing type `I`, an ordered projective configuration `L : OrderedConfigurationSpace (ℙ K W) I` lifts to vector tuples in `I → W` whose coordinates are nonzero and pairwise `K`-linearly independent (`LinearConfigurationSpace K W I`). In projective dimension two (`Module.finrank K W = 3`), higher incidences are governed by triples of distinct indices whose coordinates become linearly dependent.

**Main declarations**

- `Topology.IsPairwiseLinearIndependent`, `Topology.LinearConfigurationSpace`, `Topology.LinearConfigurationSpace.toProjectiveConfig`: pairwise linearly independent vector configurations and projection to `OrderedConfigurationSpace (ℙ K W) I`.
- `Topology.IsGenericLinearConfig`, `Topology.IsGenericProjectiveConfig`, `Topology.LinearConfigurationSpace.isGenericProjectiveConfig_toProjectiveConfig_iff`: triple-free generic configurations and lift equivalence.
- `Topology.orthantSet`, `Topology.isOpen_setOf_mem_orthantSet`, `Topology.exists_isOpen_orthantSet_subset`: strict dual orthant chambers and open persistence.
- `Topology.IsGenericSegment`, `Topology.IsElementaryTripleCrossing`, `Topology.WallCrossingPath`, `Topology.WallCrossingPath.toPath`: elementary wall-crossing paths and their underlying continuous paths.
- `Topology.IsDoubleCrossingSquare`, `Topology.IsQuadrupleCrossing`, `Topology.WallCrossingHomotopic`, `Topology.WallCrossingHomotopic.toPath_homotopic`: codimension-two wall-crossing moves and standard Lean axioms relative path-homotopy soundness.

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Manturov & Nikonov 2015](https://doi.org/10.1142/s0218216515410096), *On braids and groups Gnk*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*


### Stratified Wall-Crossing Approximation and Cerf Completeness in Dimension Two

`PaperLib.Topology.ProjectiveConfiguration.Transversality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ProjectiveConfiguration/Transversality.lean) · 5 public theorems · 13 definitions · 1,491 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

When `W` is a three-dimensional real normed vector space (`Module.finrank ℝ W = 3`) and `I` is a finite indexing set, the open linear configuration manifold `LinearConfigurationSpace ℝ W I` carries smooth codimension-one determinantal triple-incidence hypersurfaces `det(α i, α j, α k) = 0` whose codimension-two intersections consist solely of transverse double crossings (`|T₁ ∩ T₂| ≤ 1`) and smooth codimension-two quadruple-incidence submanifolds (`dim span(α i, α j, α k, α l) = 2`), while all higher incidence strata have codimension at least three.

**Megatheorems (literature results taken as axioms)**

- `wallCrossingHomotopic_of_toPath_homotopic` — Cerf wall-crossing completeness in `dim_ℝ W = 3` [Manturov & Nikonov 2015; Cerf 1970]

**Public declarations** (extracted from source; the module docstring lists none)

`WallCrossingPath.castRight`, `WallCrossingPath.toPath_castRight`, `exists_wallCrossingPath_homotopic`, `wallCrossingHomotopic_of_toPath_homotopic`, `wallCrossingHomotopic_iff_toPath_homotopic`, `exists_lifted_wallCrossingPath_of_projectivePath`, `wallCrossingHomotopic_of_projectivePath_homotopic`

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Fadell & Husseini 2001](https://doi.org/10.1007/978-3-642-56446-8), *Geometry and Topology of Configuration Spaces*; [Manturov & Nikonov 2015](https://doi.org/10.1142/s0218216515410096), *On braids and groups Gnk*; [Thom 1954](https://doi.org/10.1007/bf02566923), *Quelques propriétés globales des variétés différentiables*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*


