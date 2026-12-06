# Manifold Stabilization

Area `PaperLib.Topology.ManifoldStabilization` of DeepMind's PaperLib: 2 modules, 30 public theorems, 3 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MoiseMunkresUniqueness` | 20 | Low-Dimensional Smoothing and Smooth Structure Uniqueness (Radó--Moise--Munkres) |
| `SmoothUniqueness` | 10 | Smooth Existence, Smooth Uniqueness, and Dimension-One Smooth Classification |

### Low-Dimensional Smoothing and Smooth Structure Uniqueness (Radó--Moise--Munkres)

`PaperLib.Topology.ManifoldStabilization.MoiseMunkresUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ManifoldStabilization/MoiseMunkresUniqueness.lean) · 20 public theorems · 1 definitions · 450 lines

Flags: **1 megatheorem** (stated, not proved) · 11 results depend on megatheorems

This module establishes reduction (under standard Lean axioms) of smooth structure uniqueness from connected manifolds to arbitrary (possibly empty or disconnected) manifolds, deduces unconditional smooth structure uniqueness (under standard Lean axioms) in dimensions `n = 0` and `n = 1` (alongside zero-dimensional smooth existence in `SmoothUniqueness`), records `[Nontrivial]` hypothesis-sharpness counterexamples (under standard Lean axioms), and states the canonical published `megatheorem` for the Radó--Moise--Munkres topological smoothing and smooth structure uniqueness theorem in dimensions `n ≤ 3` together with universe-polymorphic `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `moise_munkres_smooth_uniqueness` — Radó--Moise--Munkres low-dimensional smoothing and smooth structure uniqueness (`n ≤ 3`) [Moise 1952; Munkres 1960; Moise 1977; Kirby & Siebenmann 1977]

**Main definitions**

- `PaperLib.Topology.ManifoldStabilization.ConnectedSmoothStructureUniqueness`: smooth structure uniqueness restricted to connected Hausdorff second-countable smooth `n`-manifolds in `Type u`.

**Main results**

- **Connected-component reduction, `n ≤ 1` uniqueness & sharpness (standard Lean axioms)**:
- `PaperLib.Topology.ManifoldStabilization.small_zero_of_secondCountable_chartedSpace_euclidean`: every second-countable topological manifold modelled on `ℝⁿ` is `Small.{0}`.
- `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_of_connected`, `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_iff_connected`: gluing across open connected components showing that smooth structure uniqueness for connected `n`-manifolds is equivalent to `Manifold.SmoothStructureUniqueness.{u} n`.
- `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_one`, `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_le_one`: unconditional smooth structure uniqueness in dimensions `n = 1` and `n ≤ 1`.
- `PaperLib.Topology.ManifoldStabilization.isEmpty_diffeomorph_euclideanSpace_circle_one`, `PaperLib.Topology.ManifoldStabilization.isEmpty_diffeomorph_lensSpace_two_sphere_three`: `[Nontrivial]` sharpness counterexamples showing that dropping `Nonempty (M ≃ₜ N)` refutes smooth diffeomorphism in dimensions `1` and `3`.
- **Published `megatheorem` pillar**:
- `PaperLib.Topology.ManifoldStabilization.moise_munkres_smooth_uniqueness`: for `n ≤ 3`, `Manifold.SmoothStructureExistence.{u} n ∧ Manifold.SmoothStructureUniqueness.{u} n`.
- **`@[megatheorem_corollary]` consequences**:
- `PaperLib.Topology.ManifoldStabilization.smoothStructureExistence_of_le_three`, `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_of_le_three`, `PaperLib.Topology.ManifoldStabilization.smoothStructureExistence_two`, `PaperLib.Topology.ManifoldStabilization.smoothStructureExistence_three`, `PaperLib.Topology.ManifoldStabilization.isSmoothable_of_le_three`, `PaperLib.Topology.ManifoldStabilization.isSmoothable_of_compactSpace_le_three`, `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_two`, `PaperLib.Topology.ManifoldStabilization.smoothStructureUniqueness_three`, `PaperLib.Topology.ManifoldStabilization.nonempty_diffeomorph_of_homeomorph_le_three`, `PaperLib.Topology.ManifoldStabilization.nonempty_diffeomorph_three_of_homeomorph`, `PaperLib.Topology.ManifoldStabilization.nonempty_diffeomorph_prod_real_of_homeomorph_le_three`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem. Rado--Moise--Munkres low-dimensional smoothing and smooth structure uniqueness theorem: in dimensions n &lt;= 3, every Hausdorff second-countable topological n-manifold without boundary admits a compatible C^infinity smooth structure unique up to diffeomorphism. (1 declaration; Moise 1952; Munkres 1960; Moise 1977; Kirby & Siebenmann 1977)
- *theorem, exact match* — Equivalence of global and connected smooth structure uniqueness via open connected-component gluing, unconditional uniqueness for n &lt;= 1, lens-space vs S^3 sharpness witnesses, and existence and uniqueness of smooth structures in dimensions n &lt;= 3. (20 declarations; Moise 1952; Munkres 1960; Moise 1977; Kirby & Siebenmann 1977)

**Sources**: [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Moise 1952](https://doi.org/10.2307/1969769), *Affine Structures in 3-Manifolds: V. The Triangulation Theorem and Hauptvermutung*; [Munkres 1960](https://doi.org/10.2307/1970228), *Obstructions to the Smoothing of Piecewise-Differentiable Homeomorphisms*


### Smooth Existence, Smooth Uniqueness, and Dimension-One Smooth Classification

`PaperLib.Topology.ManifoldStabilization.SmoothUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ManifoldStabilization/SmoothUniqueness.lean) · 10 public theorems · 2 definitions · 318 lines

This module develops reusable infrastructure (under standard Lean axioms) for topological smoothability (`Manifold.SmoothStructureExistence`), smooth structure uniqueness (`Manifold.SmoothStructureUniqueness`), and unconditional smooth classifications in dimensions `n = 0` and `n = 1`:

1. **Smooth existence and smooth uniqueness (`n = 0` base cases)**:
- `Manifold.SmoothStructureExistence` and `Manifold.SmoothStructureUniqueness`: canonical propositions asserting smoothability of Hausdorff second-countable topological `n`-manifolds without boundary and smooth diffeomorphism between homeomorphic Hausdorff second-countable smooth `n`-manifolds without boundary.
- `Manifold.isManifold_zero_of_chartedSpace`, `Manifold.smoothStructureExistence_zero`, and `Manifold.smoothStructureUniqueness_zero`: unconditional smooth existence and smooth uniqueness in dimension `0`.
2. **Dimension-one smooth classification**:
- `Manifold.diffeomorph_of_homeomorph_connected_noncompact_one`, `Manifold.diffeomorph_circle_of_connected_compact_one`, and `Manifold.diffeomorph_of_homeomorph_connected_one`: complete smooth classification and smooth uniqueness for connected Hausdorff second-countable smooth `1`-manifolds.

**Main declarations**

- `Manifold.SmoothStructureExistence`, `Manifold.smoothStructureExistence_def`, `Manifold.smoothStructureExistence_iff`
- `Manifold.SmoothStructureUniqueness`, `Manifold.smoothStructureUniqueness_def`, `Manifold.smoothStructureUniqueness_iff`
- `Manifold.isManifold_zero_of_chartedSpace`, `Manifold.smoothStructureExistence_zero`, `Manifold.smoothStructureUniqueness_zero`
- `Manifold.diffeomorph_of_homeomorph_connected_noncompact_one`, `Manifold.diffeomorph_circle_of_connected_compact_one`, `Manifold.diffeomorph_of_homeomorph_connected_one`

**Literature-linked results**

- *theorem, exact match* — Unconditional smoothability and smooth uniqueness of 0-manifolds, diffeomorphism of connected compact smooth 1-manifolds to Circle and noncompact ones to R, and smooth uniqueness for connected 1-manifolds. (10 declarations; Hirsch 1976; Lee 2012; Moise 1977)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Moise 1977](https://doi.org/10.1007/978-1-4612-9906-6), *Geometric Topology in Dimensions 2 and 3*; [Kirby & Siebenmann 1977](https://doi.org/10.1515/9781400881505), *Foundational Essays on Topological Manifolds, Smoothings, and Triangulations*; [Munkres 1960](https://doi.org/10.2307/1970228), *Obstructions to the Smoothing of Piecewise-Differentiable Homeomorphisms*


