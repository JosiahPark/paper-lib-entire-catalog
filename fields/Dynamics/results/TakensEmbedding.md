# Takens Embedding

Area `PaperLib.Dynamics.TakensEmbedding` of DeepMind's PaperLib: 11 modules, 82 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 25 | Delay-Coordinate Maps, Zero-Dimensional Genericity, and Dimension Sharpness |
| `EmbeddingDensity` | 1 | Density of Delay-Coordinate Smooth Embeddings Near Immersions |
| `ImmersionDensity` | 1 | Density of Delay-Coordinate Immersions |
| `LinearAlgebra` | 7 | Linear Algebra and Perturbation Lemmas for Takens' Embedding Theorem |
| `LocalPerturbation` | 6 | Local $C^2$ perturbations on manifolds |
| `Openness` | 11 | Continuity, Openness, and Monotonicity of Delay-Coordinate Embeddings |
| `PeriodicOpenness` | 8 | Linear Perturbation Rays and Openness of Periodic-Point Loci |
| `PeriodicOrbit` | 13 | Minimal Periodic Orbits and Elementary Periodic Points |
| `PeriodicPerturbation` | 1 | Density of Diffeomorphisms with Elementary Periodic Points |
| `Sard` | 2 | Regular Values and Dimension-Drop Sard Lemmas |
| `Takens` | 7 | Takens' Delay-Coordinate Embedding Theorem and Standard Corollaries |

### Delay-Coordinate Maps, Zero-Dimensional Genericity, and Dimension Sharpness

`PaperLib.Dynamics.TakensEmbedding.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/Basic.lean) · 25 public theorems · 4 definitions · 525 lines

Foundational definitions and unconditional properties under standard Lean axioms for delay-coordinate observation maps on dynamical systems, accompanying.

**Main declarations**

- `Dynamics.delayCoordinateMap`: the $n$-step delay-coordinate map $x \mapsto (i \mapsto g(\varphi^i(x)))$.
- `Dynamics.euclideanDelayCoordinateMap`: the $n$-step Euclidean delay-coordinate map into `EuclideanSpace ℝ (Fin n)`.
- `Dynamics.delayCoordinateContMDiffMap`, `Dynamics.euclideanDelayCoordinateContMDiffMap`: bundled $C^k$ delay-coordinate maps.
- `Dynamics.isSmoothEmbedding_euclideanDelayCoordinateMap_iff`: equivalence between `Manifold.IsSmoothEmbedding` for product and Euclidean targets.
- `Dynamics.takens_delayCoordinateMap_isOpen_and_dense_of_finrank_zero`: unconditional openness and density of the Takens embedding locus in dimension $0$ for $n \ge 1$, proved under standard Lean axioms.
- `Dynamics.not_isSmoothEmbedding_delayCoordinateMap_zero`: non-embeddability for $n = 0$ on any nontrivial domain.
- `Dynamics.not_isSmoothEmbedding_delayCoordinateMap_one_sphere`, `Dynamics.not_dense_takens_delayCoordinateMap_one_sphere`: total failure of $1$-step delay embeddings on the unit circle $S^1 \subset \mathbb{R}^2$, proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Smoothness of delay-coordinate maps, zero-dimensional base case, and non-embeddability of S^1 in dimension 1 showing the 2d+1 threshold cannot be trivially lowered. (6 declarations; Takens 1981; Sauer, Yorke & Casdagli 1991; Noakes 1991)

**Sources**: [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*


### Density of Delay-Coordinate Smooth Embeddings Near Immersions

`PaperLib.Dynamics.TakensEmbedding.EmbeddingDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/EmbeddingDensity.lean) · 1 public theorems · 0 definitions · 756 lines

Given a compact Hausdorff smooth manifold $M$ of dimension $d = \dim_{\mathbb{R}} E$ and a $C^2$ diffeomorphism $\varphi \colon M \to M$ whose periodic points of period at most $4d$ are elementary, any $C^2$ observable $g_0 \colon M \to \mathbb{R}$ whose $(2d+1)$-step delay-coordinate map is a $C^2$ immersion can be approximated arbitrarily closely in the weak Whitney $C^2$ topology by an observable $g$ whose $(2d+1)$-step delay-coordinate map is a $C^2$ smooth embedding.

**Main declarations**

- `Dynamics.exists_isSmoothEmbedding_delayCoordinateMap_near_of_isImmersion`: density of $C^2$ observables yielding a $(2d+1)$-step delay-coordinate smooth embedding near any observable whose delay-coordinate map is already a $C^2$ immersion, for a fixed $C^2$ diffeomorphism with elementary periodic points of period at most $4d$.

**Literature-linked results**

- *theorem, exact match* — Injectivity-perturbation step of Takens' theorem: every C^2 delay-coordinate immersion with m ≥ 2d + 1 on a compact d-manifold can be C^2-perturbed in the observable g to a smooth embedding. (1 declaration; Takens 1981; Noakes 1991; Sauer, Yorke & Casdagli 1991; Whitney 1936)

**Sources**: [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*; [Whitney 1936](https://doi.org/10.2307/1968482), *Differentiable Manifolds*


### Density of Delay-Coordinate Immersions

`PaperLib.Dynamics.TakensEmbedding.ImmersionDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/ImmersionDensity.lean) · 1 public theorems · 4 definitions · 1,108 lines

This module proves the immersion-density half of Takens' embedding theorem under standard Lean axioms, accompanying (`\label{sec:takens-immersion-density}`).

**Main declarations**

- `Dynamics.dense_setOf_isImmersion_delayCoordinateMap_of_hasElementaryPeriodicPoints`: density in the weak Whitney $C^2$ topology of observables yielding a $C^2$ delay-coordinate immersion into $\mathbb{R}^{2d + 1}$ for a fixed $C^2$ diffeomorphism with $2d$-elementary periodic points.

**Literature-linked results**

- *theorem, exact match* — Immersion-density step of Takens' theorem: for fixed φ with elementary low-period orbits and m ≥ 2d + 1, observables g whose delay map is an immersion are C^2-dense. (1 declaration; Takens 1981; Noakes 1991; Stark, Broomhead, Davies & Huke 1997; Stark 1999)

**Sources**: [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*; [Stark, Broomhead, Davies & Huke 1997](https://doi.org/10.1016/s0362-546x(96)00149-6), *Takens embedding theorems for forced and stochastic systems*; [Stark 1999](https://doi.org/10.1007/s003329900072), *Delay Embeddings for Forced Systems. I. Deterministic Forcing*


### Linear Algebra and Perturbation Lemmas for Takens' Embedding Theorem

`PaperLib.Dynamics.TakensEmbedding.LinearAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/LinearAlgebra.lean) · 7 public theorems · 2 definitions · 1,130 lines

Finite-dimensional real linear algebra, polynomial perturbation, cyclic covector, and shift-difference surjectivity lemmas supporting Takens' delay-coordinate embedding theorem, accompanying (`\label{sec:takens-linear-algebra}`).

**Main declarations**

- `Dynamics.IsElementaryEnd`: predicate for a continuous real endomorphism whose first `N` iterates have no eigenvalue `1` and whose characteristic polynomial is separable.
- `Dynamics.isElementaryEnd_conj`: conjugation invariance of `Dynamics.IsElementaryEnd`.
- `Dynamics.isOpen_setOf_isElementaryEnd`: openness of the elementary endomorphism locus.
- `Dynamics.exists_small_linear_perturbation_isElementaryEnd`: density of elementary multiplicative perturbations of an invertible endomorphism.
- `Dynamics.exists_cyclic_covector_of_separable_charpoly`: existence of a cyclic covector for an endomorphism with separable characteristic polynomial.
- `Dynamics.exists_periodic_orbit_jet_perturbation`: simultaneous small perturbation of covectors along a periodic orbit making all shifted delay-jet maps injective.
- `Dynamics.exists_rightInverse_shiftDiff`: explicit linear right inverse for the finite shift-difference operator on `ℝⁿ`.

**Literature-linked results**

- *theorem, close match* — Openness and density of N-elementary endomorphisms, existence of cyclic covectors for separable operators, and periodic-orbit jet perturbation lemma. (5 declarations; Takens 1981; Noakes 1991; Stark 1999)

**Sources**: [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*; [Stark 1999](https://doi.org/10.1007/s003329900072), *Delay Embeddings for Forced Systems. I. Deterministic Forcing*


### Local $C^2$ perturbations on manifolds

`PaperLib.Dynamics.TakensEmbedding.LocalPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/LocalPerturbation.lean) · 6 public theorems · 0 definitions · 422 lines

This module provides chart-supported $C^2$ diffeomorphism perturbation families and scalar $C^2$ function perturbation families on a Hausdorff boundaryless $C^\infty$ manifold $M$ modelled on a finite-dimensional real normed space $E$, with continuity in the weak Whitney $C^2$ topology (`Diffeomorph.weakWhitneyTopology` and `ContMDiffMap.manifoldWeakWhitneyTopology`), proved under standard Lean axioms.

**Main results**

- `Dynamics.exists_chart_translation_diffeomorph_family`: a weak-Whitney continuous family of compactly supported $C^2$ diffeomorphisms of a compact manifold translating a small coordinate ball near a given point.
- `Dynamics.exists_chart_linear_diffeomorph_family`: a weak-Whitney continuous one-parameter family of compactly supported $C^2$ diffeomorphisms fixing a point $x$ and realizing a prescribed first-order linear perturbation of the differential at $x$ in chart coordinates.
- `Dynamics.exists_contMDiffMap_zero_mfderiv_eq`: a $C^2$ real-valued function supported in a prescribed neighbourhood of $x$, vanishing at $x$, with prescribed manifold derivative at $x$.
- `Dynamics.exists_contMDiffMap_one_on_compact`: a $C^2$ cutoff function equal to $1$ on a compact set and vanishing outside an open neighbourhood.
- `Dynamics.exists_contMDiffMap_chartCoord_on_compact`: a $C^2$ function agreeing with a linear functional of chart coordinates on a compact subset of a chart domain and vanishing outside a prescribed open subset of the chart.
- `Dynamics.continuous_linearCombination_contMDiffMap`: weak-Whitney continuity of finite affine combinations of $C^2$ real-valued functions on $M$.

**Literature-linked results**

- *theorem, close match* — Local smooth chart diffeomorphism perturbation families and compactly supported C^2 observable bump constructions. (6 declarations; Hirsch 1976; Palis & de Melo 1982; Takens 1981; Noakes 1991)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Palis & de Melo 1982](https://doi.org/10.1007/978-1-4612-5703-5), *Geometric Theory of Dynamical Systems*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*


### Continuity, Openness, and Monotonicity of Delay-Coordinate Embeddings

`PaperLib.Dynamics.TakensEmbedding.Openness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/Openness.lean) · 11 public theorems · 2 definitions · 415 lines

This module establishes foundational Whitney-topology continuity, openness, and delay-length monotonicity properties for delay-coordinate maps on manifolds, proved unconditionally under standard Lean axioms and accompanying.

**Main declarations**

- `Dynamics.continuous_delayCoordinateContMDiffMap_contMDiffMap`: joint weak Whitney continuity of `delayCoordinateContMDiffMap` on `C^k⟮I, M; I, M⟯ × C^k⟮I, M; 𝓘(𝕜, V), V⟯`.
- `Dynamics.continuous_delayCoordinateContMDiffMap`: joint weak Whitney continuity of `(φ, g) ↦ delayCoordinateContMDiffMap m φ.toContMDiffMap g` on `(M ≃ₘ^k⟮𝓘(ℝ, E), 𝓘(ℝ, E)⟯ M) × C^k⟮𝓘(ℝ, E), M; 𝓘(ℝ, ℝ), ℝ⟯`.
- `Dynamics.continuous_delayCoordinateContMDiffMap_of_fixed`: weak Whitney continuity in the observable `g` for fixed `φ`.
- `Dynamics.isOpen_setOf_isSmoothEmbedding_delayCoordinateMap`, `Dynamics.isOpen_setOf_isSmoothEmbedding_delayCoordinateMap_fixed`: openness of the $C^k$ delay-coordinate smooth-embedding locus ($k \ge 1$, $M$ compact).
- `Dynamics.isOpen_setOf_isImmersion_delayCoordinateMap`, `Dynamics.isOpen_setOf_isImmersion_delayCoordinateMap_fixed`: openness of the $C^k$ delay-coordinate immersion locus ($k \ge 1$, $M$ compact).
- `Dynamics.isOpen_setOf_injective_on_compact_delayCoordinateMap`: openness in $g$ of separation of all pairs in a compact subset $K \subseteq M \times M$ for fixed $\varphi$.
- `Dynamics.isOpen_setOf_mfderiv_injective_on_compact_delayCoordinateMap`: openness in $g$ of injectivity of the manifold differential along a compact subset $K \subseteq M$ for fixed $\varphi$ ($k \ge 1$, $E$ finite-dimensional).
- `Dynamics.isImmersion_delayCoordinateMap_of_le`, `Dynamics.isSmoothEmbedding_delayCoordinateMap_of_le`: monotonicity of delay-coordinate immersions and smooth embeddings in the window length $m \le n$.

**Literature-linked results**

- *theorem, exact match* — Openness of smooth embeddings and immersions in the Whitney C^2 topology applied to delay-coordinate maps (Hirsch 1976, Ch. 2; Takens 1981). (7 declarations; Hirsch 1976; Takens 1981; Noakes 1991)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*


### Linear Perturbation Rays and Openness of Periodic-Point Loci

`PaperLib.Dynamics.TakensEmbedding.PeriodicOpenness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/PeriodicOpenness.lean) · 8 public theorems · 1 definitions · 632 lines

This module provides the linear perturbation ray for $N$-elementary endomorphisms and the weak Whitney $C^2$ continuity, compact-set openness, and local persistence estimates for fixed points of iterates of $C^2$ diffeomorphisms on a Hausdorff boundaryless $C^\infty$ manifold $M$ modelled on a finite-dimensional real normed space $E$. All results are proved unconditionally under standard Lean axioms and accompany (`\label{sec:takens-periodic-openness}`).

**Main declarations**

- `Dynamics.exists_linear_perturbation_ray_isElementaryEnd`: given a bijective linear endomorphism $A$ of $E$ and $N \in \mathbb{N}$, there exist $L \in \mathrm{End}(E)$ and $t_0 > 0$ such that $(\mathrm{id} + t L) \circ A$ is $N$-elementary for all $t \in (0, t_0)$.
- `Dynamics.continuous_diffeomorph_trans`: joint weak Whitney $C^2$ continuity of diffeomorphism composition $(\varphi, \psi) \mapsto \psi \circ \varphi$.
- `Dynamics.isOpen_setOf_mapsTo_on_compact`: openness in $\mathrm{Diff}^2(M)$ of mapping a compact subset $D \subseteq M$ into an open subset $V \subseteq M$ under $\varphi^k$.
- `Dynamics.isOpen_setOf_no_fixed_on_compact`: openness in $\mathrm{Diff}^2(M)$ of having no fixed points of $\varphi^k$ on a compact set $K \subseteq M$.
- `Dynamics.bijective_fderiv_extChartAt_sub_id_iff`: chart-coordinate conjugation characterization of nondegeneracy of a fixed point.
- `Dynamics.isOpen_setOf_fixed_nondegenerate_on_compact`: openness in $\mathrm{Diff}^2(M)$ of nondegeneracy of all fixed points of $\varphi^k$ lying in a compact set $D \subseteq M$.
- `Dynamics.exists_mem_nhds_uniform_unique_fixed`: uniform local uniqueness of fixed points of $\varphi^k$ near a nondegenerate fixed point of $\varphi_0^k$.
- `Dynamics.exists_mem_nhds_fixed_eq_of_nondegenerate`: on a compact manifold $M$, a $C^2$-nearby diffeomorphism preserving all fixed points of $\varphi_0^k$ introduces no new fixed points when all fixed points of $\varphi_0^k$ are nondegenerate.

**Literature-linked results**

- *theorem, close match* — Openness and local persistence/uniqueness of nondegenerate periodic points in Diff^2(M) (Kupka–Smale openness step). (7 declarations; Palis & de Melo 1982; Peixoto 1967; Smale 1967; Takens 1981)

**Sources**: [Palis & de Melo 1982](https://doi.org/10.1007/978-1-4612-5703-5), *Geometric Theory of Dynamical Systems*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Peixoto 1967](https://doi.org/10.1016/0022-0396(67)90026-5), *On an approximation theorem of Kupka and Smale*; [Smale 1967](https://doi.org/10.1090/s0002-9904-1967-11798-1), *Differentiable dynamical systems*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*


### Minimal Periodic Orbits and Elementary Periodic Points

`PaperLib.Dynamics.TakensEmbedding.PeriodicOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/PeriodicOrbit.lean) · 13 public theorems · 3 definitions · 364 lines

This module defines minimal periodic points and `N`-elementary periodic points for $C^2$ diffeomorphisms of a compact Hausdorff boundaryless smooth manifold $M$, together with orbit invariance, iterate-differential identities, and finiteness of the low-period locus, accompanying (`\label{sec:takens-periodic-orbit}`).

**Main declarations**

- `Dynamics.IsMinimalPeriodicPoint`: predicate asserting that `x` has minimal period `p ≥ 1` under a self-map `φ`.
- `Dynamics.mfderivEnd`: the manifold derivative of a self-map `f : M → M` at `x : M`, viewed as a continuous linear endomorphism `E →L[ℝ] E` of the model space `E`.
- `Dynamics.HasElementaryPeriodicPoints`: predicate asserting that every minimal periodic point `x` of period `1 ≤ p ≤ N` of a $C^2$ diffeomorphism `φ` has `N`-elementary return differential `mfderivEnd (φ^[p]) x`.
- `Dynamics.mfderivEnd_iterate_add`, `Dynamics.mfderivEnd_iterate_mul_of_fixed`, `Dynamics.bijective_mfderivEnd_iterate`: manifold chain-rule identities for iterates of $C^2$ diffeomorphisms.
- `Dynamics.finite_setOf_fixed_of_bijective_mfderivEnd_sub_id`: finiteness of the fixed-point set of a $C^2$ self-map of a compact manifold whose fixed points are all nondegenerate.
- `Dynamics.HasElementaryPeriodicPoints.finite_periodicPoints`: finiteness of the set of all periodic points of period at most `N` for a diffeomorphism with `N`-elementary periodic points.

**Literature-linked results**

- *theorem, close match* — Chain-rule identities for iterate differentials and compactness-driven finiteness of low-period orbits under nondegeneracy. (6 declarations; Palis & de Melo 1982; Smale 1967; Takens 1981)

**Sources**: [Palis & de Melo 1982](https://doi.org/10.1007/978-1-4612-5703-5), *Geometric Theory of Dynamical Systems*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Smale 1967](https://doi.org/10.1090/s0002-9904-1967-11798-1), *Differentiable dynamical systems*


### Density of Diffeomorphisms with Elementary Periodic Points

`PaperLib.Dynamics.TakensEmbedding.PeriodicPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/PeriodicPerturbation.lean) · 1 public theorems · 1 definitions · 1,068 lines

This module proves that on a compact Hausdorff boundaryless $C^\infty$ manifold $M$ modelled on a finite-dimensional real normed space $E$, the set of $C^2$ diffeomorphisms having $N$-elementary periodic points is dense in $\mathrm{Diff}^2(M)$ for the weak Whitney $C^2$ topology, proved unconditionally under standard Lean axioms and accompanying (`\label{sec:takens-periodic-perturbation}`).

**Main declarations**

- `Dynamics.dense_hasElementaryPeriodicPoints`: density in $\mathrm{Diff}^2(M)$ of the set of $C^2$ diffeomorphisms with $N$-elementary periodic points.

**Literature-linked results**

- *theorem, exact match* — Kupka–Smale periodic-orbit perturbation density step in Diff^2(M) ensuring elementary periodic points of period &lt;= N. (1 declaration; Peixoto 1967; Smale 1967; Palis & de Melo 1982; Takens 1981)

**Sources**: [Palis & de Melo 1982](https://doi.org/10.1007/978-1-4612-5703-5), *Geometric Theory of Dynamical Systems*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Peixoto 1967](https://doi.org/10.1016/0022-0396(67)90026-5), *On an approximation theorem of Kupka and Smale*; [Smale 1967](https://doi.org/10.1090/s0002-9904-1967-11798-1), *Differentiable dynamical systems*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*


### Regular Values and Dimension-Drop Sard Lemmas

`PaperLib.Dynamics.TakensEmbedding.Sard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/Sard.lean) · 2 public theorems · 0 definitions · 164 lines

This module proves two unconditional finite-dimensional Sard-type lemmas under standard Lean axioms for Fréchet differentiable maps between finite-dimensional real normed vector spaces, accompanying.

**Main declarations**

- `Dynamics.exists_regular_value_norm_lt`: equal-dimension Sard regular-value selection on an open subset of any finite-dimensional real normed vector space `E`, yielding arbitrarily small regular values `y` whose preimages all have bijective Fréchet derivative.
- `Dynamics.exists_notMem_image_of_finrank_lt`: dimension-drop Sard lemma showing that for any Fréchet differentiable map `f : E → F` on an open set `U ⊆ E` with `Module.finrank ℝ E < Module.finrank ℝ F`, the image `f '' U` avoids arbitrarily small vectors in `F`.

**Literature-linked results**

- *theorem, exact match* — Sard's (1942) theorem consequences: existence of arbitrarily small regular values for equal-dimension differentiable maps and arbitrarily small omitted values when domain dimension &lt; codomain dimension. (2 declarations; Sard 1942; Hirsch 1976; Golubitsky & Guillemin 1973)

**Sources**: [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Golubitsky & Guillemin 1973](https://doi.org/10.1007/978-1-4615-7904-5), *Stable Mappings and Their Singularities*; [Sard 1942](https://doi.org/10.1090/s0002-9904-1942-07811-6), *The measure of the critical values of differentiable maps*


### Takens' Delay-Coordinate Embedding Theorem and Standard Corollaries

`PaperLib.Dynamics.TakensEmbedding.Takens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/TakensEmbedding/Takens.lean) · 7 public theorems · 0 definitions · 179 lines

Unconditional proof under standard Lean axioms of Floris Takens' delay-coordinate embedding theorem on compact Hausdorff boundaryless smooth manifolds, together with its standard consequences for openness, density, Euclidean targets, and existence of bundled $C^2$ smooth embeddings.

**Main declarations**

- `Dynamics.takens_delayCoordinateMap_isOpen_and_dense`: openness and density of the $C^2$ delay-coordinate smooth-embedding locus in `(M ≃ₘ^2⟮𝓘(ℝ, E), 𝓘(ℝ, E)⟯ M) × C^2⟮𝓘(ℝ, E), M; 𝓘(ℝ, ℝ), ℝ⟯` whenever `2 * Module.finrank ℝ E + 1 ≤ n`.
- `Dynamics.isOpen_takens_delayCoordinateMap`: openness projection.
- `Dynamics.dense_takens_delayCoordinateMap`: density projection.
- `Dynamics.takens_euclideanDelayCoordinateMap_isOpen_and_dense`: openness and density for `Dynamics.euclideanDelayCoordinateMap` into `EuclideanSpace ℝ (Fin n)`.
- `Dynamics.exists_takens_delayCoordinateMap_isSmoothEmbedding`: existence of $(\varphi, g)$ whose $n$-step delay-coordinate map is a $C^2$ smooth embedding.
- `Dynamics.exists_takens_smoothEmbedding`, `Dynamics.exists_takens_euclideanSmoothEmbedding`: existence of bundled `TauCeti.SmoothEmbedding` witnesses into `Fin n → ℝ` and `EuclideanSpace ℝ (Fin n)`.

**Literature-linked results**

- *theorem, exact match* — Main Takens (1981) delay-coordinate embedding theorem (openness, density, and existence of smooth C^2 embeddings into ℝ^n for n >= 2d + 1, also recovering Whitney's 2d + 1 embedding bound). (7 declarations; Takens 1981; Sauer, Yorke & Casdagli 1991; Noakes 1991; Stark, Broomhead, Davies & Huke 1997)

**Sources**: [Rand & Young 1981](https://doi.org/10.1007/bfb0091903), *Dynamical Systems and Turbulence, Warwick 1980*; [Guckenheimer & Holmes 1983](https://doi.org/10.1007/978-1-4612-1140-2), *Nonlinear Oscillations, Dynamical Systems, and Bifurcations of Vector Fields*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Takens 1981](https://doi.org/10.1007/bfb0091924), *Detecting strange attractors in turbulence*; [Sauer, Yorke & Casdagli 1991](https://doi.org/10.1007/bf01053745), *Embedology*; [Noakes 1991](https://doi.org/10.1142/s0218127491000634), *The Takens Embedding Theorem*; [Stark, Broomhead, Davies & Huke 1997](https://doi.org/10.1016/s0362-546x(96)00149-6), *Takens embedding theorems for forced and stochastic systems*; [Stark 1999](https://doi.org/10.1007/s003329900072), *Delay Embeddings for Forced Systems. I. Deterministic Forcing*; [Stark, Broomhead, Davies & Huke 2003](https://doi.org/10.1007/s00332-003-0534-4), *Delay Embeddings for Forced Systems. II. Stochastic Forcing*; [Whitney 1936](https://doi.org/10.2307/1968482), *Differentiable Manifolds*


