# Asymptotic Rigidity — Trofimov – ZelmanovBurnside

Area `PaperLib.GroupTheory.AsymptoticRigidity` of DeepMind's PaperLib: 119 modules, 3,040 public theorems, 714 definitions. This file is part 2 of 2 (16 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Trofimov/CompactLinear` | 6 | Weakly Polynomial Unitary Groups and Normal Cyclic Quotients |
| `Trofimov/Descent` | 1 | Inductive Descent Proof of Trofimov's Vertex-Transitive Polynomial Growth Theorem |
| `Trofimov/DiscretePoincare` | 11 | Geodesic Lists and Discrete $(2, 2)$-Poincaré Inequality |
| `Trofimov/HarmonicExistence` | 1 | Existence of Non-Constant Lipschitz Harmonic Functions |
| `Trofimov/HarmonicKleiner` | 1 | Kleiner's Finite-Dimensionality Theorem for Lipschitz Harmonic Functions |
| `Trofimov/HarmonicRep` | 17 | Harmonic Representation and Stabilizer-Quotient Volume Bounds |
| `Trofimov/HarmonicSpace` | 22 | Space of Lipschitz Harmonic Functions, Caccioppoli, and Simultaneous Diagonalization |
| `Trofimov/LazyWalk` | 20 | Lazy Random Walk, Følner Balls, and Almost-Harmonic Unit-Energy Functions |
| `Trofimov/PowerGraph` | 10 | Orbit Power Graphs, Layer Degree Drop, and Quasi-Isometry Bridge |
| `Trofimov/SemidirectNilpotent` | 1 | Virtual Nilpotency of Weakly Polynomial Cyclic Extensions |
| `Trofimov/Unimodularity` | 23 | Unimodularity, Mass-Transport, and Orbit Averaging |
| `Trofimov/WeylOrthogonal` | 20 | Weyl Orthogonalization and Frobenius Commutator Cancellation |
| `Trofimov/WolfEigenvalue` | 10 | Semidirect Cyclic Extensions of Virtually Nilpotent Groups and Maximal Finite-Orbit Subgroups |
| `TrofimovGrowth` | 11 | Trofimov's Vertex-Transitive Polynomial Growth Theorem and Coarse Low-Degree Trichotomy |
| `WallspaceHaagerup` | 104 | Spaces with Walls with Betwixting, the Haagerup Property, and Kazhdan Rigidity |
| `ZelmanovBurnside` | 11 | Zelmanov's Solution of the Restricted Burnside Problem |

### Weakly Polynomial Unitary Groups and Normal Cyclic Quotients

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.CompactLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/CompactLinear.lean) · 6 public theorems · 1 definitions · 1,413 lines

Pure-proof under standard Lean axioms that weakly polynomial subgroups of `U(r)` are virtually abelian (via grid covering, tripling scales, Ruzsa covering, and Hermitian `A + i B` splitting), together with the extraction of a normal finite-index subgroup `H₀ ◁ H` surjecting onto `Multiplicative ℤ` with vertex stabilizer in the kernel.

**Public declarations** (extracted from source; the module docstring lists none)

`unitaryGridBound`, `unitaryGridBound_zero`, `exists_tripling_scale_of_hasWeaklyPolynomialGrowthSet`, `exists_weaklyPolynomial_of_finiteIndex`, `exists_weaklyPolynomial_of_surjective`, `isVirtuallyAbelian_of_unitary_weaklyPolynomial`, `exists_normal_finiteIndex_surj_int`

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for normal abelian/cyclic quotients for weakly polynomial subgroups with precompact unitary representations. (3 declarations; Trofimov 1985)
- *theorem, close match* — Main theorems and bounds for normal abelian/cyclic quotients for weakly polynomial subgroups with precompact unitary representations. (3 declarations; Wolf 1968)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*


### Inductive Descent Proof of Trofimov's Vertex-Transitive Polynomial Growth Theorem

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/Descent.lean) · 1 public theorems · 1 definitions · 637 lines

Under standard Lean axioms, induction on the weakly polynomial volume-growth exponent `d : ℕ` proving `SimpleGraph.trofimov_polynomialGrowth_proof`:

- Base case `d = 0`: weakly polynomial volume growth of degree `0` forces `V` to be finite, where `K = ⊤` satisfies all conclusions trivially.
- Inductive step `d → d + 1` (for infinite `V`):
1. `SimpleGraph.exists_normal_finiteIndex_surj_int` extracts a normal finite-index subgroup `H₀ ◁ H` and a surjective homomorphism `ψ : H₀ →* Multiplicative ℤ` vanishing on `H₀ ∩ stabilizer H x₀`.
2. `SimpleGraph.exists_connected_orbitPowGraph_ker` and `SimpleGraph.hasWeaklyPolynomialVolumeGrowth_ker_degree_drop` descend to a connected orbit power graph `G_N` on `V_N = ker(ψ) • x₀` of weakly polynomial growth degree `d`.
3. The induction hypothesis yields a normal finite-orbit subgroup `K_N ◁ N := ker(ψ)` with finitely generated virtually nilpotent quotient `N ⧸ K_N`, upgraded by `exists_maximal_normal_finite_orbit_subgroup` to a maximal `H₀`-normal finite-orbit subgroup `K_max ◁ H₀` with `K_N ≤ K_max ≤ N`.
4. On the connected finite-index orbit power graph `G₀` on `V₀ = H₀ • x₀`, the kernel of the induced action lies inside `K_max`, transferring weakly polynomial growth to `H₀ ⧸ K_max`. Applying `isVirtuallyNilpotent_of_normal_virtuallyNilpotent_cyclicQuotient` to the cyclic extension `1 → N / K_max → H₀ / K_max → ℤ → 1` proves `H₀ ⧸ K_max` is virtually nilpotent.
5. Passing to the normal core `K := (K_max.map H₀.subtype).normalCore ◁ H` preserves finite orbits, virtual nilpotency of `H ⧸ K`, and finiteness of stabilizer images in `H ⧸ K`.
6. `SimpleGraph.hasVirtuallyNilpotentQuotient_of_finite_orbit_and_stabilizer_image` upgrades the inductive conclusion to `G.HasVirtuallyNilpotentQuotient H`.

**Public declarations** (extracted from source; the module docstring lists none)

`trofimov_polynomialGrowth_proof`

**Literature-linked results**

- *theorem, exact match* — Main theorems and bounds for inductive degree-drop descent proof of Trofimov's theorem on vertex-transitive graphs of polynomial growth. (1 declaration; Trofimov 1985)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*


### Geodesic Lists and Discrete $(2, 2)$-Poincaré Inequality

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.DiscretePoincare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/DiscretePoincare.lean) · 11 public theorems · 2 definitions · 575 lines

Under standard Lean axioms, geodesic averaging and discrete $(2, 2)$-Poincaré inequality on metric balls of unimodular vertex-transitive graphs, built on top of `PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.Unimodularity`.

**Main declarations**

- `SimpleGraph.IsGeodesicList`, `SimpleGraph.geoFinset`: finite nonempty `H`-equivariant family of all geodesic vertex lists between two vertices of a connected bounded-degree graph.
- `SimpleGraph.poincare_vertexMetricBall_of_isUnimodular`: uniform discrete $(2, 2)$-Poincaré inequality on closed metric balls `B(x₀, R)` with edge energy supported strictly inside `B(x₀, 2R)`.

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for geodesic path averaging and the discrete (2, 2)-Poincaré inequality on vertex-transitive graphs. (5 declarations; Shalom & Tao 2010)
- *theorem, close match* — Main theorems and bounds for geodesic path averaging and the discrete (2, 2)-Poincaré inequality on vertex-transitive graphs. (6 declarations; Ozawa 2018)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*; [Ozawa 2018](https://doi.org/10.24033/asens.2360), *A functional analysis proof of Gromov's polynomial growth theorem*


### Existence of Non-Constant Lipschitz Harmonic Functions

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.HarmonicExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/HarmonicExistence.lean) · 1 public theorems · 3 definitions · 1,146 lines

Construction (under standard Lean axioms) of a non-constant Lipschitz harmonic function on any infinite connected locally finite vertex-transitive graph `G` with weakly polynomial volume growth, via unimodular kernel averaging and Tychonoff compactness (no countability or diagonal extraction required).

**Main declarations**

- `SimpleGraph.exists_nonconst_lipschitzHarmonic_of_weaklyPolynomial`: on any infinite connected locally finite graph `G` with a vertex-transitive automorphism subgroup `H ≤ (G ≃g G)` and weakly polynomial volume growth, there exists a non-constant `f : LipschitzHarmonic G`.

**Literature-linked results**

- *theorem, exact match* — Main theorems and bounds for existence of nonconstant Lipschitz harmonic functions on infinite vertex-transitive polynomial-growth graphs. (1 declaration; Shalom & Tao 2010)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*


### Kleiner's Finite-Dimensionality Theorem for Lipschitz Harmonic Functions

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.HarmonicKleiner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/HarmonicKleiner.lean) · 1 public theorems · 0 definitions · 1,288 lines

Pure-proof under standard Lean axioms of Kleiner's theorem showing that on a connected, locally finite, vertex-transitive graph with weakly polynomial volume growth, the space `SimpleGraph.LipschitzHarmonic G` of Lipschitz harmonic functions is finite-dimensional over `ℝ`.

**Main declarations**

- `SimpleGraph.finite_lipschitzHarmonic_of_weaklyPolynomial`: Kleiner's theorem showing `Module.Finite ℝ (LipschitzHarmonic G)` under weakly polynomial volume growth.

**Literature-linked results**

- *theorem, exact match* — Main theorems and bounds for finite-dimensionality of the space of Lipschitz harmonic functions on graphs of polynomial volume growth. (1 declaration; Colding & Minicozzi 1997)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Colding & Minicozzi 1997](https://doi.org/10.2307/2952459), *Harmonic Functions on Manifolds*


### Harmonic Representation and Stabilizer-Quotient Volume Bounds

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.HarmonicRep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/HarmonicRep.lean) · 17 public theorems · 4 definitions · 727 lines

Construction (under standard Lean axioms) of the linear representation of a vertex-transitive automorphism subgroup `H ≤ (G ≃g G)` on the finite-dimensional space `LipschitzHarmonic G` and its normed quotient `HarmonicQuot G := LipschitzHarmonic G ⧸ constHarmonicSubmodule G`, finiteness of vertex stabilizer images, general finite-generation and weakly-polynomial growth transfer to quotients with finite stabilizer images, and realization as a norm-preserving matrix representation.

**Main declarations**

- `SimpleGraph.HarmonicQuot`, `SimpleGraph.tildeRho`, `SimpleGraph.rho`, `SimpleGraph.quotLipNorm`: harmonic representations and invariant quotient Lipschitz norm.
- `SimpleGraph.finite_tildeRho_stabilizer`, `SimpleGraph.finite_rho_stabilizer`: finiteness of vertex stabilizer images on Lipschitz harmonic functions.
- `SimpleGraph.exists_isFiniteSymmGenSet_range_of_finite_stabilizer_image`, `SimpleGraph.exists_isFiniteSymmGenSet_weaklyPolynomial_of_finite_stabilizer_image`, `SimpleGraph.fg_range_of_finiteIndex_ker_stabilizer`: general transfer of finite generation and weakly polynomial growth from a vertex-transitive graph action to group homomorphic images.
- `SimpleGraph.exists_matrix_rep_of_weaklyPolynomial`: norm-preserving real matrix representation of `H` on `ℝ^r` (`r ≥ 1`) with the same kernel as `rho`.

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for finite-dimensional quotient representation on Lipschitz harmonic functions modulo constants and kernel-orbit volume bounds. (5 declarations; Shalom & Tao 2010)
- *theorem, close match* — Main theorems and bounds for finite-dimensional quotient representation on Lipschitz harmonic functions modulo constants and kernel-orbit volume bounds. (6 declarations; Tessera & Tointon 2021)
- *theorem, close match* — Main theorems and bounds for finite-dimensional quotient representation on Lipschitz harmonic functions modulo constants and kernel-orbit volume bounds. (6 declarations; Trofimov 1985)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*; [Tessera & Tointon 2021](https://doi.org/10.1007/s00493-020-4295-6), *A Finitary Structure Theorem for Vertex-Transitive Graphs of Polynomial Growth*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*


### Space of Lipschitz Harmonic Functions, Caccioppoli, and Simultaneous Diagonalization

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.HarmonicSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/HarmonicSpace.lean) · 22 public theorems · 5 definitions · 643 lines

Flags: 1 formalization caveat

Under standard Lean axioms, definition of the space `SimpleGraph.LipschitzHarmonic G` of Lipschitz harmonic functions on a connected locally finite vertex-transitive graph `G`, its $H$-invariant Lipschitz seminorm, the discrete Caccioppoli inequality, and simultaneous congruence diagonalization of two real symmetric positive-definite matrices.

**Main declarations**

- `SimpleGraph.IsHarmonic`, `SimpleGraph.IsLipschitzFunc`, `SimpleGraph.LipschitzHarmonic`, `SimpleGraph.constHarmonicSubmodule`, `SimpleGraph.lipSeminorm`.
- `SimpleGraph.caccioppoli_harmonic`: discrete Caccioppoli energy bound on `B(x₀, 2R)` controlled by `B(x₀, 4R)`.
- `SimpleGraph.exists_simultaneous_diag_posDef`: simultaneous congruence diagonalization of two real symmetric positive-definite matrices.

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for space of Lipschitz harmonic functions on graphs, discrete Caccioppoli inequality, and simultaneous commuting diagonalization. (11 declarations; Colding & Minicozzi 1997)
- *theorem, close match* — Main theorems and bounds for space of Lipschitz harmonic functions on graphs, discrete Caccioppoli inequality, and simultaneous commuting diagonalization. (11 declarations; Shalom & Tao 2010)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*; [Colding & Minicozzi 1997](https://doi.org/10.2307/2952459), *Harmonic Functions on Manifolds*


### Lazy Random Walk, Følner Balls, and Almost-Harmonic Unit-Energy Functions

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.LazyWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/LazyWalk.lean) · 20 public theorems · 3 definitions · 1,043 lines

Flags: 1 formalization caveat

Under standard Lean axioms, discrete lazy random walk `P` and Laplacian `I - P` on a connected locally finite vertex-transitive infinite graph `G` with weakly polynomial volume growth, proving the existence of finitely supported unit-Dirichlet-energy functions with arbitrarily small `‖(I - P) g‖₂²`.

**Main declarations**

- `SimpleGraph.lazyStep`, `SimpleGraph.laplacianStep`, `SimpleGraph.dirichletEnergy`.
- `SimpleGraph.exists_almost_harmonic_unit_energy`: for every `δ > 0`, there exist `M : ℕ` and `g : V → ℝ` supported in `ballFinset hΔ M x₀` with unit Dirichlet energy on `ballFinset hΔ (M + 1) x₀` and `∑ x ∈ ballFinset hΔ (M + 1) x₀, (laplacianStep G D g x) ^ 2 < δ`.

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for lazy simple random walks, Følner doubling balls, and almost-harmonic unit-energy functions. (9 declarations; Shalom & Tao 2010)
- *theorem, close match* — Main theorems and bounds for lazy simple random walks, Følner doubling balls, and almost-harmonic unit-energy functions. (10 declarations; Ozawa 2018)

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*; [Ozawa 2018](https://doi.org/10.24033/asens.2360), *A functional analysis proof of Gromov's polynomial growth theorem*


### Orbit Power Graphs, Layer Degree Drop, and Quasi-Isometry Bridge

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.PowerGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/PowerGraph.lean) · 10 public theorems · 3 definitions · 1,218 lines

Under standard Lean axioms, geometric engine for the inductive descent of Trofimov's theorem:

1. **Quasi-isometry bridge** (`SimpleGraph.hasVirtuallyNilpotentQuotient_of_finite_orbit_and_stabilizer_image`): upgrades a finite-orbit normal subgroup `K ◁ H` with virtually nilpotent quotient `H ⧸ K` and finite stabilizer images `π(H_x)` to `G.HasVirtuallyNilpotentQuotient H`.
2. **Orbit power graphs** (`SimpleGraph.orbitPowGraph`, `SimpleGraph.orbitPowGraphIsoHom`): locally finite `R`-step graphs on invariant vertex subsets `A ⊆ V` with induced automorphism homomorphism and connectivity for finite-index orbits `V₀ = H₀ • x₀`.
3. **Layer degree drop** (`SimpleGraph.hasWeaklyPolynomialVolumeGrowth_ker_degree_drop`): disjoint `t^j`-translates of `V_N = ker(ψ) • x₀` lower the weakly polynomial volume growth exponent from `d + 1` to `d` on `orbitPowGraph G V_N R`.
4. **Power-graph connectivity stabilization** (`SimpleGraph.exists_connected_orbitPowGraph_ker`): weakly polynomial volume growth forces the ascending chain of reachability subgroups `N_R(R_m) ≤ ker(ψ)` to stabilize, yielding a connected orbit power graph on `V_N`.

**Public declarations** (extracted from source; the module docstring lists none)

`hasVirtuallyNilpotentQuotient_of_finite_orbit_and_stabilizer_image`, `orbitPowGraph`, `orbitPowGraph_adj`, `locallyFiniteOrbitPowGraph`, `dist_le_mul_length_of_orbitPowGraph_walk`, `ncard_vertexMetricBall_orbitPowGraph_le`, `orbitPowGraphIsoHom`, `orbitPowGraphIsoHom_apply`, `isPretransitive_orbitPowGraphIsoHom_range`, `hasWeaklyPolynomialVolumeGrowth_orbitPowGraph`, `exists_connected_orbitPowGraph_of_finiteIndex`, `hasWeaklyPolynomialVolumeGrowth_ker_degree_drop`, `exists_connected_orbitPowGraph_ker`

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for orbit power graphs, polynomial growth degree drop across quotient layers, and quasi-isometry bridges. (5 declarations; Trofimov 1985)
- *theorem, close match* — Main theorems and bounds for orbit power graphs, polynomial growth degree drop across quotient layers, and quasi-isometry bridges. (5 declarations; Tessera & Tointon 2021)

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*; [Tessera & Tointon 2021](https://doi.org/10.1007/s00493-020-4295-6), *A Finitary Structure Theorem for Vertex-Transitive Graphs of Polynomial Growth*


### Virtual Nilpotency of Weakly Polynomial Cyclic Extensions

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.SemidirectNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/SemidirectNilpotent.lean) · 1 public theorems · 3 definitions · 898 lines

Pure-proof under standard Lean axioms that a finitely generated group `Γ` of weakly polynomial growth fitting into a short exact sequence `1 → N → Γ → ℤ → 1` with `N` finitely generated and virtually nilpotent is itself virtually nilpotent.

**Public declarations** (extracted from source; the module docstring lists none)

`isVirtuallyNilpotent_of_normal_virtuallyNilpotent_cyclicQuotient`

**Literature-linked results**

- *theorem, exact match* — Main theorems and bounds for virtual nilpotency of finitely generated cyclic extensions with weakly polynomial growth. (1 declaration; Wolf 1968)

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*


### Unimodularity, Mass-Transport, and Orbit Averaging

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.Unimodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/Unimodularity.lean) · 23 public theorems · 6 definitions · 1,068 lines

Flags: 1 formalization caveat

Under standard Lean axioms, unimodularity and finite orbit-averaging foundations for Trofimov's vertex-transitive polynomial growth theorem:

1. **Stabilizer-orbit cardinality & modular homomorphism**: finiteness and positivity of `SimpleGraph.stabilizerOrbitCard H x y`, the three-point cocycle identity, multiplicativity of the modular ratio `SimpleGraph.modularRatio H x₀`, and unimodularity (`SimpleGraph.isUnimodular_of_hasWeaklyPolynomialVolumeGrowth`) for every transitive automorphism subgroup of a connected locally finite graph with weakly polynomial volume growth.
2. **Finite unimodular mass-transport & pair-orbit averaging**: the exact finite-sum mass-transport principle (`SimpleGraph.massTransport_eq_of_isUnimodular`) and the basepoint-independent pair orbit-averaging identity (`SimpleGraph.unimodular_pair_orbit_avg_eq`) used to build positive-semidefinite $H$-invariant kernels without Haar measure.

**Main declarations**

- `SimpleGraph.ballFinset`, `SimpleGraph.stabilizerOrbitCard`, `SimpleGraph.modularRatio`, `SimpleGraph.IsUnimodularAction`, `SimpleGraph.isUnimodular_of_hasWeaklyPolynomialVolumeGrowth`.
- `SimpleGraph.stabOrbitFinset`, `SimpleGraph.tupleOrbitFinset`, `SimpleGraph.massTransport_eq_of_isUnimodular`, `SimpleGraph.orbit_avg_comp_eq`, `SimpleGraph.unimodular_pair_orbit_avg_eq`.

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for mass-transport principle, unimodularity of polynomial-growth automorphism subgroups, and finite-orbit averaging. (7 declarations; Soardi & Woess 1990)
- *theorem, close match* — Main theorems and bounds for mass-transport principle, unimodularity of polynomial-growth automorphism subgroups, and finite-orbit averaging. (8 declarations; Benjamini, Lyons, Peres & Schramm 1999)
- *theorem, close match* — Main theorems and bounds for mass-transport principle, unimodularity of polynomial-growth automorphism subgroups, and finite-orbit averaging. (8 declarations; Trofimov 1985)

**Sources**: [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Soardi & Woess 1990](https://doi.org/10.1007/bf02571256), *Amenability, unimodularity, and the spectral radius of random walks on infinite graphs*; [Benjamini, Lyons, Peres & Schramm 1999](https://doi.org/10.1007/s000390050080), *Group-invariant Percolation on Graphs*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*


### Weyl Orthogonalization and Frobenius Commutator Cancellation

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.WeylOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/WeylOrthogonal.lean) · 20 public theorems · 3 definitions · 792 lines

standard Lean axioms Weyl orthogonalization of norm-preserving real matrix representations via Haar averaging on the compact isometry group `NormIsom N`, together with the Frobenius norm calculus and non-spectral commutator-cancellation lemma in `U(r)`.

**Public declarations** (extracted from source; the module docstring lists none)

`RealNorm`, `NormIsom`, `normIsom_det_ne_zero`, `exists_normIsom_inv_matrix`, `exists_unitary_conj_of_norm_preserving`, `frobNorm`, `frobNorm_zero`, `frobNorm_nonneg`, `frobNorm_sq`, `frobNorm_eq_zero_iff`, `frobNorm_sq_eq_re_trace`, `frobNorm_conjTranspose`, `frobNorm_neg`, `frobNorm_nsmul`, `frobNorm_unitary_mul`, `frobNorm_mul_unitary`, `frobNorm_add_le`, `frobNorm_sub_le`, `frobNorm_mul_le`, `frobNorm_unitary_inv_sub_one`, `frobNorm_unitary_mul_sub_one`, `frobNorm_unitary_commutator_le`, `unitary_commutator_eq_one_of_commute_of_frobNorm_lt`

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for Weyl invariant inner-product orthogonalization for precompact linear actions and Frobenius commutator trace bounds. (10 declarations; Shalom & Tao 2010)
- *theorem, close match* — Main theorems and bounds for Weyl invariant inner-product orthogonalization for precompact linear actions and Frobenius commutator trace bounds. (10 declarations; Ozawa 2018)

**Sources**: [Hofmann & Morris 2006](https://doi.org/10.1515/9783110199772), *The Structure of Compact Groups*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*; [Shalom & Tao 2010](https://doi.org/10.1007/s00039-010-0096-1), *A Finitary Version of Gromov’s Polynomial Growth Theorem*; [Ozawa 2018](https://doi.org/10.24033/asens.2360), *A functional analysis proof of Gromov's polynomial growth theorem*


### Semidirect Cyclic Extensions of Virtually Nilpotent Groups and Maximal Finite-Orbit Subgroups

`PaperLib.GroupTheory.AsymptoticRigidity.Trofimov.WolfEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/Trofimov/WolfEigenvalue.lean) · 10 public theorems · 0 definitions · 830 lines

Under standard Lean axioms, algebraic pillars for the inductive descent of Trofimov's theorem:

1. Closure properties of `Group.IsVirtuallyNilpotent` (finite groups, finite-index overgroups, injections, surjections, finite products).
2. Existence of a maximal normal subgroup of `N ◁ H₀` with finite vertex orbits on `V`, which is automatically normal in `H₀` (via the Noetherian subgroup lattice of finitely generated virtually nilpotent groups).
3. Virtual nilpotency of weakly polynomial extensions `1 → N → Γ → ℤ → 1` with `N` finitely generated virtually nilpotent (Wolf's exponential-growth eigenvalue bound on lower central factors, Kronecker's theorem on algebraic integers, unipotent power reduction).

**Public declarations** (extracted from source; the module docstring lists none)

`isVirtuallyNilpotent_of_finite`, `isVirtuallyNilpotent_of_finiteIndex_subgroup`, `isVirtuallyNilpotent_of_injective`, `isVirtuallyNilpotent_of_surjective`, `isVirtuallyNilpotent_pi`, `mem_sup_of_normal`, `exists_maximal_normal_finite_orbit_subgroup`, `exists_unipotent_pow_of_roots_norm_le_one`, `matrix_pow_sub_one_pow_eq_zero_of_dvd`, `norm_le_one_of_root_charpoly_of_weaklyPolynomial`

**Literature-linked results**

- *theorem, close match* — Main theorems and bounds for root-of-unity eigenvalue rigidity for cyclic extensions of virtually nilpotent groups and maximal finite-orbit normal subgroups. (5 declarations; Wolf 1968)
- *theorem, close match* — Main theorems and bounds for root-of-unity eigenvalue rigidity for cyclic extensions of virtually nilpotent groups and maximal finite-orbit normal subgroups. (5 declarations; Trofimov 1985)

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*


### Trofimov's Vertex-Transitive Polynomial Growth Theorem and Coarse Low-Degree Trichotomy

`PaperLib.GroupTheory.AsymptoticRigidity.TrofimovGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/TrofimovGrowth.lean) · 11 public theorems · 1 definitions · 317 lines

Flags: 1 result depend on megatheorems

This module declares the canonical megatheorem pillar for Trofimov's (1985) polynomial volume growth theorem on connected locally finite vertex-transitive graphs (`SimpleGraph.trofimov_polynomialGrowth`), proves the (under standard Lean axioms) unconditional implication from Trofimov's theorem to Gromov's polynomial growth theorem (`Group.gromovPolynomialGrowth_of_trofimovPolynomialGrowth`), and derives its unconditional `@[megatheorem_corollary]` consequences:

1. **Three-way Trofimov equivalence (`List.TFAE`)** between `SimpleGraph.HasPolynomialVolumeGrowth`, `SimpleGraph.HasWeaklyPolynomialVolumeGrowth`, and `SimpleGraph.HasVirtuallyNilpotentQuotient H` for any vertex-transitive subgroup `H ≤ (G ≃g G)`.
2. **Quasi-isometric realization** of any connected locally finite vertex-transitive graph of (weakly) polynomial volume growth by the Cayley graph `SimpleGraph.mulCayley S` of a finitely generated virtually nilpotent group.
3. **Exact integer polynomial volume-growth degree** $D \ge 1$ with uniform two-sided ball bounds $c_1 n^D \le |B_G(n, x)| \le c_2 n^D$ (combining Trofimov's theorem with the (Lean with standard axioms) Bass–Guivarc'h theorem).
4. **Coarse low-degree quasi-isometry trichotomy** ($D = 1$ quasi-isometric to $\mathbb{Z}$, $D = 2$ quasi-isometric to $\mathbb{Z}^2$, or $D \ge 3$ with uniform cubic lower bound $c n^3 \le |B_G(n, x)|$).

**Main declarations**

- `SimpleGraph.TrofimovPolynomialGrowth`, `SimpleGraph.trofimovPolynomialGrowth_iff`: `Prop` packaging and unfolding characterization of Trofimov's theorem.
- `Group.gromovPolynomialGrowth_of_trofimovPolynomialGrowth`: proved under standard Lean axioms, recovery of `Group.GromovPolynomialGrowth` from `SimpleGraph.TrofimovPolynomialGrowth`.
- `SimpleGraph.trofimov_polynomialGrowth`: canonical `megatheorem` pillar (Trofimov 1985).
- `SimpleGraph.trofimovPolynomialGrowth`, `SimpleGraph.trofimov_polynomialVolumeGrowth_tfae`, `SimpleGraph.hasPolynomialVolumeGrowth_iff_hasWeaklyPolynomialVolumeGrowth`, `SimpleGraph.hasPolynomialVolumeGrowth_iff_hasVirtuallyNilpotentQuotient`: unconditional `@[megatheorem_corollary]` equivalences.
- `SimpleGraph.exists_quasiIsometry_mulCayley_of_weaklyPolynomial`, `SimpleGraph.exists_quasiIsometry_mulCayley_of_polynomial`: bidirectional quasi-isometry to a virtually nilpotent Cayley graph.
- `SimpleGraph.exists_polynomialVolumeGrowthDegree`, `SimpleGraph.trofimov_low_degree_trichotomy`: exact integer volume-growth exponent $D \ge 1$ and coarse low-degree trichotomy.

**Sources**: [Druţu & Kapovich 2018](https://doi.org/10.1090/coll/063), *Geometric Group Theory*; [Trofimov 1985](https://doi.org/10.1070/sm1985v051n02abeh002866), *GRAPHS WITH POLYNOMIAL GROWTH*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### Spaces with Walls with Betwixting, the Haagerup Property, and Kazhdan Rigidity

`PaperLib.GroupTheory.AsymptoticRigidity.WallspaceHaagerup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/WallspaceHaagerup.lean) · 104 public theorems · 29 definitions · 1,177 lines

Haglund–Paulin–Robertson–Steger–Arzhantseva–Osajda spaces with walls with betwixting, open-halfspace $\ell^2$-feature embeddings and $1$-cocycles, Schoenberg's Gaussian kernel criterion for `TauCeti.HasHaagerupProperty`, Serre's Property $(\mathrm{FH})$ (with the Bruhat–Tits circumcenter equivalence), and subgroup rigidity against Property $(\mathrm{FH})$ and Kazhdan's Property $(\mathrm{T})$.

**Main declarations**

- `Group.IsLinearIsometricCocycle`, `Group.IsProperCocycle`, `Group.hasHaagerupProperty_of_proper_cocycle`, `MulEquiv.hasHaagerupProperty_iff`, `Group.HasPropertyFH`, `Group.exists_fixedPoint_iff_isBounded_range`, `Group.hasPropertyFH_iff_isBounded_range`, `Group.finite_subgroup_of_proper_cocycle_of_hasPropertyFH`, `Group.finite_subgroup_of_hasHaagerupProperty_of_relativePropertyT_top`.
- `Wallspace.HalfspacePair`, `Wallspace.HalfspacePair.IsWall`, `Wallspace.HalfspacePair.IsGenuinePartition`, `Wallspace.HalfspacePair.openLeft`, `Wallspace.HalfspacePair.openRight`, `Wallspace.HalfspacePair.SeparatesPoints`, `Wallspace.HalfspacePair.BetwixtsPoint`, `Wallspace.IndexedWallspace`, `Wallspace.IndexedWallspace.IsWallspace`, `Wallspace.wallSeparationCount`, `Wallspace.wallOpenHalfspace`, `Wallspace.wallHalfspaceInd`, `Wallspace.wallDiffFun`, `Wallspace.finite_support_wallDiffFun`, `Wallspace.memℓp_wallDiffFun`, `Wallspace.wallFeatureVec`, `Wallspace.two_mul_wallSeparationCount_le_norm_sub_wallFeatureVec_sq`, `Wallspace.norm_sub_wallFeatureVec_sq_le`, `Wallspace.norm_sub_wallFeatureVec_sq_eq_of_not_betwixtsPoint`, `Wallspace.isConditionallyNegDef_wallSeparationCount`.
- `Wallspace.IsEquivariantWallspaceAction`, `Wallspace.wallLpRep`, `Wallspace.wallCocycle`, `Wallspace.isLinearIsometricCocycle_wallCocycle`, `Wallspace.IsWallProperAt`, `Wallspace.IsWallProperAction`, `Wallspace.isProperCocycle_wallCocycle`, `Wallspace.hasHaagerupProperty_of_wallProperAt`, `Wallspace.IsWallProperAction.hasHaagerupProperty`, `Wallspace.intCutWallspace`, `Wallspace.wallSeparationCount_intCutWallspace`, `Wallspace.isEquivariantWallspaceAction_multiplicative_int_intCutWallspace`, `Wallspace.isWallProperAction_multiplicative_int_intCutWallspace`, `Wallspace.norm_wallCocycle_intCutWallspace_sq`, `Wallspace.not_isWallProperAt_trivial_intCutWallspace`, `Wallspace.not_isWallProperAction_trivial_intCutWallspace`, `Wallspace.not_isEquivariantWallspaceAction_shift_trivIdx_intCutWallspace`, `Group.not_isLinearIsometricCocycle_sq_int`, `Group.not_isProperCocycle_zero_int`, `Wallspace.not_isWall_omittingZero_int`, `Wallspace.not_isGenuinePartition_overlapping_int`, `Wallspace.not_isWallspace_const_intCutWall`.

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Cherix, Cowling, Jolissaint et al. 2001](https://doi.org/10.1007/978-3-0348-8237-8), *Groups with the Haagerup Property: Gromov's a-T-menability*; [Nica 2004](https://doi.org/10.2140/agt.2004.4.297), *Cubulating spaces with walls*


### Zelmanov's Solution of the Restricted Burnside Problem

`PaperLib.GroupTheory.AsymptoticRigidity.ZelmanovBurnside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/ZelmanovBurnside.lean) · 11 public theorems · 0 definitions · 241 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

This module records Zelmanov's solution of the Restricted Burnside Problem (`Group.zelmanov_finite_restrictedBurnsideQuotient`, proved by Zel'manov in 1990–1991 following the Hall–Higman prime-power reduction and Kostrikin's theorem for prime exponents) on the canonical universal restricted Burnside quotient `Group.RestrictedBurnsideQuotient`, together with its `@[megatheorem_corollary]` consequences for uniform finite-quotient bounds and residually finite bounded-exponent groups (depending on `Group.zelmanov_finite_restrictedBurnsideQuotient.megatheoremAx`), as well as base-case witnesses, conditional reduction criteria, and hypothesis-sharpness counterexamples proved under standard Lean axioms.

**Megatheorems (literature results taken as axioms)**

- `zelmanov_finite_restrictedBurnsideQuotient` — Zelmanov's Solution of the Restricted Burnside Problem [Zel'manov 1991; Zel'manov 1992; Hall & Higman 1956; Vaughan-Lee 1993]

**Main declarations**

- `Group.finite_of_zelmanovRestrictedBurnside_of_residuallyFinite`: conditional criterion under standard Lean axioms showing that `Group.ZelmanovRestrictedBurnside` implies finiteness of every residually finite group generated by at most $m$ elements of exponent dividing $n$.
- `Group.zelmanov_residuallyFinite_exponent_two`, `Group.zelmanov_residuallyFinite_rank_one`: unconditional base cases under standard Lean axioms for exponent $2$ (arbitrary rank $m$) and rank $1$ (arbitrary exponent $n \ge 1$).
- `Group.zelmanov_sharpness_residuallyFinite_torsion_free`, `Group.zelmanov_sharpness_infinitely_generated_exponent_two`: hypothesis-sharpness counterexamples under standard Lean axioms (`Multiplicative ℤ` when bounded exponent is dropped, and `ℕ → Multiplicative (ZMod 2)` when finite generation is dropped).
- `Group.zelmanov_finite_restrictedBurnsideQuotient`: Zelmanov's Restricted Burnside `megatheorem` asserting finiteness of $B_0(m, n)$ for all $m, n \ge 1$.
- `Group.zelmanovRestrictedBurnside`, `Group.exists_natCard_le_of_isGeneratedByAtMost_of_hasExponentDividing`, `Group.finiteIndex_burnsideResidualKernel`, `Group.finite_of_residuallyFinite_of_isGeneratedByAtMost_of_hasExponentDividing`, `Group.finite_of_residuallyFinite_of_fg_of_hasExponentDividing`, `Group.finite_of_residuallyFinite_of_fg_of_forall_pow_eq_one`: `@[megatheorem_corollary]` consequences across arbitrary group universes derived from `Group.zelmanov_finite_restrictedBurnsideQuotient.megatheoremAx`.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Zel'manov 1991](https://doi.org/10.1070/im1991v036n01abeh001946), *Solution of the restricted Burnside problem for groups of odd exponent*; [Zel'manov 1992](https://doi.org/10.1070/sm1992v072n02abeh001272), *A solution of the restricted Burnside problem for 2-groups*; [Hall & Higman 1956](https://doi.org/10.1112/plms/s3-6.1.1), *On the p-Length of p-Soluble Groups and Reduction Theorems for Burnside's Problem*; [Vaughan-Lee 1993](https://doi.org/10.1093/oso/9780198537861.001.0001), *The Restricted Burnside Problem*


