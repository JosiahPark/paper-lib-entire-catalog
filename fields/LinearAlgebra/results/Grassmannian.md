# Grassmannian

Area `PaperLib.LinearAlgebra.Grassmannian` of DeepMind's PaperLib: 25 modules, 1,315 public theorems, 217 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Affine` | 73 | Affine Grassmannians and Affine Coset Projections |
| `AffineCounting` | 23 | Enumeration of Finite Linear and Affine Grassmannians, Transversality, and Coset Compressions |
| `Basic` | 78 | The Subspace Grassmannian, Dimension Duality, and Canonical Bridges |
| `ChartRank` | 34 | Grassmannian Standard Charts, Invariant Basis Number, and Hom-Module Ranks |
| `Decomposable` | 48 | Decomposable Exterior Vectors, Wedge Annihilators, and Grassmannian Hyperplane Sections |
| `FiniteCard` | 52 | Gaussian-Binomial Cardinality and Incidence Enumeration on Finite Grassmannians |
| `Graph` | 52 | Grassmann Graphs, Subspace Intervals, Lines, and Maximal Cliques |
| `Lagrangian` | 91 | Conformal Bilinear Maps, Lagrangian Grassmannians, and Conformal Symplectic Bases |
| `OpenTorus` | 68 | Plücker Equivalence, the Open Torus Grassmannian, and $\mathrm{Gr}(3, 6)$ Syzygies |
| `PluckerChart` | 56 | Plücker Affine Charts, Normalized Orbit Representatives, and Row-Span Parametrizations |
| `PluckerDuality` | 55 | Orthogonal Complement Grassmannians and Signed Plücker Duality |
| `PluckerEquivariance` | 77 | Maximal Plücker Minors, Chart Loci, and Signed Permutation Equivariance |
| `SchubertDecomposable` | 37 | Schubert Hyperplanes, Block Decompositions, and Schubert Decomposability |
| `SchubertLowerBound` | 15 | Non-Vanishing Lower Bound for Exterior Forms on Schubert Varieties |
| `SchubertSection` | 12 | Maximum Hyperplane Sections of Schubert Varieties over Finite Fields |
| `SchubertSectionFibers` | 38 | Flag-Restriction, Affine Fiber Lift, and Counting Helpers for Schubert Sections |
| `SchubertVariety` | 66 | Coordinate-Free Plücker Embedding, Schubert Cells, and Schubert Subvarieties |
| `TorusInvariantBasis` | 11 | Generators, Pure Transcendence, and Transcendence Degree of Grassmannian Torus Invariants |
| `TorusInvariants` | 26 | Diagonal Torus Rational Invariants and Chart Cross-Ratios on the Grassmannian |
| `TotallyNonneg` | 83 | The Totally Nonnegative Grassmannian and Postnikov's Boundary-Measurement Chart Map |
| `TotallyReal` | 78 | Totally Real Grassmannians, Operator Cayley--Souriau Formulas, Symplectic Forms, and Loop Parity |
| `TotallyRealChart` | 58 | Graphical Charts and Operator Slope Criteria for Maximal Totally Real Submodules |
| `TotallyRealConjugation` | 64 | Operator Conjugation, Real-Invariance Criteria, and the Relative Souriau Operator |
| `TotallyRealExtension` | 28 | Canonical Quotient Reduction, Division-Ring Excess Bounds, Maximal Extension, and Duals |
| `TotallyRealReflection` | 92 | Antilinear Transport, Totally Real Reflections, and Intrinsic Conjugation |

### Affine Grassmannians and Affine Coset Projections

`PaperLib.LinearAlgebra.Grassmannian.Affine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/Affine.lean) · 73 public theorems · 17 definitions · 874 lines

This module develops the affine Grassmannian $\mathrm{Gr}^{\mathrm{aff}}_K(k, P)$ of $k$-dimensional affine subspaces of an affine space $P$ modeled on a $K$-vector space $V$ over a division ring $K$, together with affine coset projections $\pi_U^*(x) = x +_P U$:

- The predicate `AffineSubspace.IsAffinePlane` characterizing nonempty affine subspaces whose direction submodule is finite-dimensional of rank $k$ (`Submodule.IsGrassmannianSubspace`).
- The affine Grassmannian `AffineGrassmannian K k P`, equipped with `SetLike`, `CoeOut`, `@[ext]` extensionality, the direction projection `AffineGrassmannian.direction : Grassmannian K k V`, basepoint construction `AffineGrassmannian.mk'`, functorial pushforward along injective affine maps (`AffineGrassmannian.map`, `AffineGrassmannian.mapEquiv`), products of affine planes (`AffineGrassmannian.prod`), parallelism (`AffineGrassmannian.Parallel`), finiteness over finite division rings, and prime-power point counts.
- Coset projection maps `AffineSubspace.cosetMap` and `Grassmannian.cosetMap`, coset images `AffineSubspace.cosetImage` and `Grassmannian.cosetImage`, fiber cardinality bounds, and exact coset-image cardinality formulas for affine subspaces and linear submodules over finite division rings.

**Main declarations**

- `AffineSubspace.IsAffinePlane`, `AffineSubspace.isAffinePlane_def`, `AffineSubspace.isAffinePlane_iff`, `AffineSubspace.isAffinePlane_singleton`, `AffineSubspace.not_isAffinePlane_bot`, `AffineSubspace.isAffinePlane_mk'`.
- `LinearAlgebra.AffineGrassmannian`, `LinearAlgebra.AffineGrassmannian.subspace`, `LinearAlgebra.AffineGrassmannian.direction`, `LinearAlgebra.AffineGrassmannian.mk'`, `LinearAlgebra.AffineGrassmannian.ofPoint`, `LinearAlgebra.AffineGrassmannian.ofFinrankEq`, `LinearAlgebra.AffineGrassmannian.toAffineSubspace`, `LinearAlgebra.AffineGrassmannian.map`, `LinearAlgebra.AffineGrassmannian.mapEquiv`, `LinearAlgebra.AffineGrassmannian.prod`, `LinearAlgebra.AffineGrassmannian.Parallel`, `LinearAlgebra.AffineGrassmannian.parallel_iff_direction_eq`, `LinearAlgebra.AffineGrassmannian.natCard_carrier_eq_pow`, `LinearAlgebra.AffineGrassmannian.ncard_carrier_eq_pow`.
- `AffineSubspace.cosetMap`, `AffineSubspace.cosetImage`, `AffineSubspace.ncard_le_ncard_cosetImage_mul_pow`, `AffineSubspace.ncard_cosetImage_of_affineSubspace`, `AffineSubspace.ncard_cosetImage_submodule`.
- `Grassmannian.cosetMap`, `Grassmannian.cosetImage`, `Grassmannian.ncard_cosetImage_eq`, `Grassmannian.ncard_cosetImage_submodule`, `Grassmannian.ncard_cosetImage_of_affineSubspace`, `Grassmannian.ncard_cosetImage_submodule_le_iff`.

**Sources**: [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Pankov 2010](https://doi.org/10.1142/7844), *Grassmannians of Classical Buildings*


### Enumeration of Finite Linear and Affine Grassmannians, Transversality, and Coset Compressions

`PaperLib.LinearAlgebra.Grassmannian.AffineCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/AffineCounting.lean) · 23 public theorems · 4 definitions · 831 lines

This module establishes exact and asymptotic counting results for finite linear and affine Grassmannians over a finite division ring $K$ of cardinality $q = |K|$ and an $n$-dimensional left $K$-vector space $V$ (with an affine space $P$ modeled on $V$). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- Finiteness and exact Gaussian $q$-binomial cardinalities of $\mathrm{Gr}_K(k, V)$ and $\mathrm{Gr}^{\mathrm{aff}}_K(k, P)$, together with uniform two-sided exponential bounds $q^{k(n - k)} \le |\mathrm{Gr}_K(k, V)| \le C_q q^{k(n - k)} \le e^2 q^{k(n - k)}$ and $q^{(k + 1)(n - k)} \le |\mathrm{Gr}^{\mathrm{aff}}_K(k, P)| \le C_q q^{(k + 1)(n - k)} \le e^2 q^{(k + 1)(n - k)}$.
- Exact $\binom{n - r}{k - r}_q$ counts of $k$-dimensional linear subspaces containing a fixed $r$-dimensional subspace and of affine $k$-planes containing a fixed affine $r$-plane.
- Intrinsic direction characterization and exact enumeration of affine $k$-planes intersecting a fixed affine $l$-plane transversely in an $(l + k - n)$-plane (for $l + k \ge n$), yielding the uniform lower bound $q^{(k + 1)(n - k)}$.
- Two-sided cardinality bounds for the family of $(n - k)$-dimensional linear subspaces $U$ whose affine coset projection $\pi_U^*(W)$ on a fixed $m$-dimensional subspace $W \le V$ has size at most $q^l$: $q^{k(n - k) - (k - l)(m - l)} \le |\mathcal{C}| \le (n + 1) C_q^2 q^{k(n - k) - (k - l)(m - l)}$.
- Concrete finite-field benchmark evaluations on $\mathbb{F}_2^2$ and $\mathbb{F}_2^3$.

**Main definitions**

- `PaperLib.LinearAlgebra.AffineGrassmannian.equivSigmaDirection`: partitioning $\mathrm{Gr}^{\mathrm{aff}}_K(k, P)$ by its direction in $\mathrm{Gr}_K(k, V)$.
- `PaperLib.LinearAlgebra.AffineGrassmannian.equivFiberOverDirection`: canonical bijection between the fiber of affine $k$-planes with direction $U$ and the quotient vector space $V / U$.

**Main results**

- `PaperLib.Grassmannian.instFinite`, `PaperLib.Grassmannian.natCard_eq_qBinom'`, `PaperLib.Grassmannian.pow_le_natCard`, `PaperLib.Grassmannian.natCard_le_qBinomConst_mul_pow`, `PaperLib.Grassmannian.natCard_le_exp_two_mul_pow`, `PaperLib.Grassmannian.natCard_contains_eq`.
- `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_fiber_direction_eq`, `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_eq_pow_mul_qBinom`, `PaperLib.LinearAlgebra.AffineGrassmannian.pow_le_natCard`, `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_le_qBinomConst_mul_pow`, `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_le_exp_two_mul_pow`, `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_contains_eq`.
- `PaperLib.LinearAlgebra.AffineGrassmannian.isAffinePlane_inf_iff_finrank_inf_eq`, `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_transverse_inf_eq`, `PaperLib.LinearAlgebra.AffineGrassmannian.pow_le_natCard_transverse_inf`.
- `PaperLib.Grassmannian.pow_le_natCard_cosetImage_le`, `PaperLib.Grassmannian.natCard_cosetImage_le_le_qBinomConst`, `PaperLib.Grassmannian.natCard_cosetImage_le_le`.
- `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_zmod_two_fin_two_one`, `PaperLib.LinearAlgebra.AffineGrassmannian.natCard_transverse_zmod_two_fin_two`, `PaperLib.Grassmannian.natCard_cosetImage_zmod_two_fin_three`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*; [Pankov 2010](https://doi.org/10.1142/7844), *Grassmannians of Classical Buildings*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### The Subspace Grassmannian, Dimension Duality, and Canonical Bridges

`PaperLib.LinearAlgebra.Grassmannian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/Basic.lean) · 78 public theorems · 13 definitions · 726 lines

Flags: 1 formalization caveat

This module develops the Grassmannian dimension formula $d_{\mathrm{Gr}}(k, n) = k(n - k)$ over $\mathbb{N}$ and $\mathbb{Z}$, proves its Grassmannian duality symmetry and incidence fiber identities, constructs the subspace Grassmannian $\mathrm{Gr}_K(k, V)$ of $k$-dimensional subspaces of a $K$-module $V$ over a division ring $K$ together with its universal quotient bundle fiber $V / U$ and functorial pushforwards along injective linear maps, and establishes the canonical equivalences with projective space $\mathbb{P}(V)$, with Mathlib's quotient-rank `Module.Grassmannian` of quotient rank $\dim_F W - k$, and with Layer 2's coordinate-space Grassmannian `TauCeti.finiteGrassmannian`.

**Main declarations**

- `grassmannianDim`, `grassmannianDimInt`: the dimension formula $k(n - k)$ of $\mathrm{Gr}(k, n)$ over $\mathbb{N}$ and $\mathbb{Z}$, together with duality symmetry (`grassmannianDim_sub`, `grassmannianDim_eq_sub`, `grassmannianDimInt_sub`), incidence fiber identities, and classical values (`grassmannianDim_two_four`, `grassmannianDim_three_six`).
- `Submodule.IsGrassmannianSubspace`, `Grassmannian`, `Grassmannian.quotientFiber`, `Grassmannian.map`, `Grassmannian.mapEquiv`: the predicate characterizing finite-dimensional $k$-dimensional subspaces of $V$, the vector-space Grassmannian $\mathrm{Gr}_K(k, V)$, its universal quotient bundle fiber $V / U$, and functorial pushforwards along injective linear maps and linear equivalences.
- `Grassmannian.equivProjectivization`, `Grassmannian.equivModuleGrassmannian`, `Grassmannian.equivFiniteGrassmannian`: canonical equivalences $\mathrm{Gr}_K(1, V) \simeq \mathbb{P}(V)$, $\mathrm{Gr}_F(k, W) \simeq \mathrm{Module.Grassmannian}\,F\,W\,(\dim_F W - k)$, and $\mathrm{Gr}_F(r, F^N) \simeq \mathrm{TauCeti.finiteGrassmannian}\,F\,r\,N$.

**Sources**: [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Grassmannian Standard Charts, Invariant Basis Number, and Hom-Module Ranks

`PaperLib.LinearAlgebra.Grassmannian.ChartRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/ChartRank.lean) · 34 public theorems · 7 definitions · 654 lines

Let `R` be a commutative ring, let `M`, `M'`, and `M''` be `R`-modules, and let `A` be a commutative `R`-algebra. Extending the projective-complement splitting and linear-transport interface of `GrassmannianChartProjectiveQuotientBridge`, this module establishes the invariant-basis-number (IBN) rank theory of Grassmannian standard charts under standard Lean axioms:

1. **IBN rank invariance on standard charts**: for every chart point `N : Module.Grassmannian.chart R x`, both the quotient `M ⧸ N.1.toSubmodule` and the chart span `Submodule.span R (Set.range x)` are free of rank `k` whenever `InvariantBasisNumber R` holds (`moduleFree_chart_quotient`, `moduleFree_chart_span`, `finrank_chart_quotient`, `finrank_chart_span`). Any `R`-linear isomorphism between chart quotients forces equality of chart ranks (`chart_rank_eq_of_quotient_equiv`, `chart_rank_eq_of_submodule_eq`, `grassmannianChart_rank_ibn_invariant`), and when `M` is finite we obtain `k ≤ Module.finrank R M` (`le_finrank_of_mem_chart`) as well as the complementary rank identity `Module.finrank R N.1.toSubmodule + k = Module.finrank R M` (`finrank_chart_sub_add_eq`, `finrank_chart_sub_eq_sub`).
2. **Basis charts (`chartBasisEquiv`), graph-vector bases, and complementary free rank**: given a split basis `b : Module.Basis (ι ⊕ Fin k) R M` and a matrix `Φ : Matrix ι (Fin k) A`, the graph vectors `chartGraphVector b Φ` form an `A`-basis of `((chartBasisEquiv b A).symm Φ).1` (`linearIndependent_chartGraphVector`, `chartGraphBasis`). Every point `N` in the basis chart has a free complementary submodule (`moduleFree_chart_of_basis`), finite when `[Finite ι]` (`moduleFinite_chart_of_basis`), of rank `Fintype.card ι` (`finrank_chart_sub_of_basis`, `finrank_chart_sub_add_of_basis`).
3. **`mapLinearEquiv_trans` compatibility with chart-coordinate hom-module ranks and example**: for `e : M ≃ₗ[R] M'` and `e' : M' ≃ₗ[R] M''`, we construct the induced submodule, quotient, and hom-module equivalences `mapLinearEquivSubmoduleEquiv`, `mapLinearEquivQuotientEquiv`, `mapLinearEquivHomQuotientEquiv`, and `mapLinearEquivHomFinEquiv`, prove compatibility with `Module.Grassmannian.mapLinearEquiv_trans`, compute the basis-chart hom-module ranks `Fintype.card ι * k`, and exhibit a non-degenerate integral example in `Fin 4 → ℤ` with `k = 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`moduleFree_chart_quotient`, `moduleFree_chart_span`, `finrank_chart_quotient`, `finrank_chart_span`, `chart_rank_eq_of_quotient_equiv`, `chart_rank_eq_of_submodule_eq`, `grassmannianChart_rank_ibn_invariant`, `le_finrank_of_mem_chart`, `finrank_chart_sub_add_eq`, `finrank_chart_sub_eq_sub`, `linearIndependent_chartGraphVector`, `chartGraphBasis`, `chartGraphBasis_apply`, `moduleFree_chartBasisEquiv_symm`, `moduleFree_chart_of_basis`, `moduleFinite_chart_of_basis`, `finrank_chart_sub_of_basis`, `finrank_baseChange_of_basis`, `finrank_chart_sub_add_of_basis`, `mapLinearEquivSubmoduleEquiv`, `mapLinearEquivSubmoduleEquiv_apply`, `mapLinearEquivSubmoduleEquiv_symm_apply`, `mapLinearEquivSubmoduleEquiv_refl`, `mapLinearEquivSubmoduleEquiv_trans`, `mapLinearEquivQuotientEquiv`, `mapLinearEquivQuotientEquiv_mk`, `mapLinearEquivQuotientEquiv_refl`, `mapLinearEquivQuotientEquiv_trans`, `mapLinearEquivHomQuotientEquiv`, `mapLinearEquivHomQuotientEquiv_apply`, `mapLinearEquivHomFinEquiv`, `mapLinearEquivHomFinEquiv_apply`, `finrank_chartHomQuotient_mapLinearEquiv`, `finrank_chartHomQuotient_mapLinearEquiv_trans`, `finrank_chartHomFin_mapLinearEquiv_trans`, `moduleFree_chartHomQuotient_of_basis`, `finrank_chartHomFin_of_basis`, `finrank_chartHomQuotient_of_basis`, `finrank_chartHomQuotient_mapLinearEquiv_trans_of_basis`

**Sources**: [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Decomposable Exterior Vectors, Wedge Annihilators, and Grassmannian Hyperplane Sections

`PaperLib.LinearAlgebra.Grassmannian.Decomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/Decomposable.lean) · 48 public theorems · 8 definitions · 1,386 lines

This module develops the multilinear algebra of decomposable exterior vectors, their linear annihilator subspaces, Grassmannian wedge-annihilation incidence, and finite-field hyperplane intersection bounds under standard Lean axioms:

1. **Wedge annihilators and decomposable vectors (`exteriorPower.annihilatorSubspace`, `exteriorPower.IsDecomposable`)**: for an exterior vector $z \in \bigwedge^p_K V$ over a field $K$, its annihilator subspace is $\mathrm{Ann}(z) = \{x \in V \mid z \wedge x = 0\} \le V$, and $z$ is decomposable if $z \ne 0$ and $z = w_0 \wedge \dots \wedge w_{p - 1}$ for some $w : \mathrm{Fin}\,p \to V$. For a pure wedge of linearly independent vectors, $\mathrm{Ann}(w_0 \wedge \dots \wedge w_{p - 1}) = \mathrm{span}_K\{w_0, \dots, w_{p - 1}\}$ has dimension $p$.
2. **Marcus's dimension bound and decomposability criteria**: for every nonzero $z \in \bigwedge^p_K V$ on a finite-dimensional $K$-vector space $V$, $\dim_K \mathrm{Ann}(z) \le p$ (`exteriorPower.finrank_annihilatorSubspace_le`), and for $1 \le p$, $z$ is decomposable if and only if $\dim_K \mathrm{Ann}(z) = p$ (`exteriorPower.isDecomposable_iff_finrank_annihilatorSubspace_eq`). Consequently, in codimension one ($\dim_K V = p + 1$ with $1 \le p$), every nonzero $p$-vector is decomposable (`exteriorPower.isDecomposable_of_finrank_eq_succ`).
3. **Grassmannian wedge-annihilation incidence (`Grassmannian.WedgeAnnihilates`)**: an $\ell$-plane $L \in \mathrm{Gr}_K(\ell, V)$ is wedge-annihilated by $z \in \bigwedge^p_K V$ if $z \wedge (v_0 \wedge \dots \wedge v_{\ell - 1}) = 0$ for every spanning $\ell$-tuple $v$ of $L$ (equivalently, for any single basis of $L$, or via `exteriorPower.wedgePairing` in complementary degree $p + \ell = \dim_K V$). When $z$ is decomposable, $z$ wedge-annihilates $L$ if and only if $L \cap \mathrm{Ann}(z) \ne \{0\}$ (`Grassmannian.wedgeAnnihilates_iff_not_disjoint`).
4. **Nogin's Grassmannian hyperplane bound over finite fields**: over a finite field $K$ of size $q$ with $1 \le \ell < \dim_K V$ and $p + \ell = \dim_K V$, every nonzero $z \in \bigwedge^p_K V$ fails to wedge-annihilate at least $q^{\ell p}$ points of $\mathrm{Gr}_K(\ell, V)$ (`Grassmannian.card_not_wedgeAnnihilates_ge`), equivalently wedge-annihilates at most $|\mathrm{Gr}_K(\ell, V)| - q^{\ell p}$ points (`Grassmannian.card_wedgeAnnihilates_le`), with equality if and only if $z$ is decomposable (`Grassmannian.card_not_wedgeAnnihilates_eq_iff_isDecomposable`, `Grassmannian.card_wedgeAnnihilates_eq_iff_isDecomposable`). Concrete positive and negative witnesses are exhibited on $\bigwedge^2 \mathbb{F}_2^4$.

**Main declarations**

- `exteriorPower.annihilatorSubspace`, `exteriorPower.IsDecomposable`, `exteriorPower.annihilatorSubspace_ιMulti_eq_span`, `exteriorPower.finrank_annihilatorSubspace_of_isDecomposable`
- `exteriorPower.finrank_annihilatorSubspace_le`, `exteriorPower.isDecomposable_iff_finrank_annihilatorSubspace_eq`, `exteriorPower.isDecomposable_of_finrank_eq_succ`
- `Grassmannian.WedgeAnnihilates`, `Grassmannian.wedgeAnnihilates_iff_of_basis`, `Grassmannian.wedgeAnnihilates_iff_not_disjoint`, `Grassmannian.wedgeAnnihilates_iff_wedgePairing_eq_zero_of_basis`, `Grassmannian.wedgeAnnihilates_toPerfPair_symm_iff_of_basis`
- `Grassmannian.card_not_wedgeAnnihilates_ge`, `Grassmannian.card_wedgeAnnihilates_le`, `Grassmannian.card_not_wedgeAnnihilates_eq_iff_isDecomposable`, `Grassmannian.card_wedgeAnnihilates_eq_iff_isDecomposable`
- `exteriorPower.stdDecomposable24`, `exteriorPower.stdIndecomposable24`, `Grassmannian.card_not_wedgeAnnihilates_stdDecomposable24_zmod_two`, `Grassmannian.card_not_wedgeAnnihilates_stdIndecomposable24_zmod_two_gt`

**Sources**: [Marcus 1973](https://openalex.org/W1543073047), *Finite dimensional multilinear algebra*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Nogin 2012](https://doi.org/10.1515/9783110811056.145), *Codes associated to Grassmannians*


### Gaussian-Binomial Cardinality and Incidence Enumeration on Finite Grassmannians

`PaperLib.LinearAlgebra.Grassmannian.FiniteCard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/FiniteCard.lean) · 52 public theorems · 8 definitions · 911 lines

Over a finite division ring or finite field $K$ of cardinality $q = \mathrm{Nat.card}\,K$, this module establishes finiteness and exact Gaussian-binomial cardinality formulas for the subspace Grassmannian $\mathrm{Gr}_K(k, V)$, subspace and quotient containment fibers, two-step nested Grassmannian flags, vanishing and non-vanishing linear functionals and dual pairs on $\mathrm{Module.Dual}\,K\,V$, and projective subspaces and hyperplanes of $\mathbb{P}_K(V)$ subject to point-incidence constraints, under standard Lean axioms.

**Main declarations**

- **Finiteness, submodule equivalence, and Gaussian-binomial cardinality** (`Grassmannian`): `Grassmannian.instFinite`, `Grassmannian.instFiniteOfFiniteDimensional`, `Grassmannian.isEmpty_of_finrank_lt`, `Grassmannian.nonempty_iff`, `Grassmannian.equivSubmoduleFinrankEq`, `Grassmannian.natCard_eq_qBinom`, `Grassmannian.card_eq_qBinom`, `Grassmannian.natCard_succ_mul_pow_sub_one`, `Grassmannian.natCard_sub_finrank`.
- **Containment fibers and nested flag enumeration** (`Grassmannian`): `Grassmannian.subtypeLeEquiv`, `Grassmannian.quotientGeEquiv`, `Grassmannian.natCard_le_submodule`, `Grassmannian.natCard_submodule_le`, `Grassmannian.natCard_flag_le`, `Grassmannian.natCard_flag_le_swap`, `Grassmannian.natCard_flag_le_eq_mul_sub`.
- **Linear-functional and dual-pair non-vanishing counts** (`Grassmannian`): `Grassmannian.finrank_inf_ker_of_not_le`, `Grassmannian.natCard_dual_ker_ge`, `Grassmannian.natCard_dual_forall_eq_zero`, `Grassmannian.natCard_dual_not_ker_ge`, `Grassmannian.natCard_dual_not_forall_eq_zero`, `Grassmannian.natCard_dual_pair_not_ker_ge`, `Grassmannian.natCard_dual_ker_ge_submodule`, `Grassmannian.natCard_dual_not_ker_ge_submodule`, `Grassmannian.natCard_dual_pair_not_ker_ge_submodule`.
- **Projective subspace and hyperplane incidence counts** (`Projectivization.Subspace`): `Projectivization.Subspace.mem_iff_submodule_le`, `Projectivization.Subspace.equivGrassmannian`, `Projectivization.Subspace.natCard_of_finrank_eq`, `Projectivization.Subspace.natCard_of_finrank_eq_and_le`, `Projectivization.Subspace.natCard_of_le_and_finrank_eq`, `Projectivization.Subspace.natCard_hyperplanes`, `Projectivization.Subspace.natCard_hyperplanes_mem`, `Projectivization.Subspace.natCard_hyperplanes_notMem`, `Projectivization.Subspace.natCard_hyperplanes_mem_pair`, `Projectivization.Subspace.natCard_hyperplanes_mem_and_notMem`.
- **Finite-field witnesses over $\mathbb{F}_2$ and $\mathbb{F}_3$**: `Grassmannian.natCard_two_fin_four_zmod_two`, `Grassmannian.natCard_flag_two_one_fin_three_zmod_two`, `Grassmannian.natCard_two_fin_four_zmod_three`, `Grassmannian.natCard_dual_pair_coordPlane_fin_three_zmod_three`, `Projectivization.Subspace.natCard_hyperplanes_fin_four_zmod_two`, `Projectivization.Subspace.natCard_hyperplanes_mem_pair_fin_four_zmod_two`, `Projectivization.Subspace.natCard_hyperplanes_fin_three_zmod_three`, `Projectivization.Subspace.natCard_hyperplanes_mem_fin_three_zmod_three`, `Projectivization.Subspace.natCard_hyperplanes_mem_pair_fin_three_zmod_three`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics, Volume 1*; [Pankov 2010](https://doi.org/10.1142/7844), *Grassmannians of Classical Buildings*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### Grassmann Graphs, Subspace Intervals, Lines, and Maximal Cliques

`PaperLib.LinearAlgebra.Grassmannian.Graph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/Graph.lean) · 52 public theorems · 8 definitions · 989 lines

This module constructs the Grassmann graph $\Gamma_k(V)$ (`Grassmannian.grassmannGraph`) on the subspace Grassmannian $\mathrm{Gr}_K(k, V)$ over an arbitrary division ring $K$, develops the geometry and Gaussian $q$-binomial enumeration of subspace intervals, stars, tops, and Grassmann lines, and proves Chow's classification of the maximal cliques of $\Gamma_k(V)$ in the non-degenerate range $1 < k < \dim_K V - 1$ together with concrete geometric witnesses on $\mathrm{Gr}_{\mathbb{F}_2}(2, \mathbb{F}_2^4)$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Grassmannian.grassmannGraph`, `Grassmannian.grassmannGraphMapIso`: the Grassmann graph on $\mathrm{Gr}_K(k, V)$ and graph isomorphisms induced by $K$-linear equivalences.
- `Grassmannian.interval`, `Grassmannian.starSet`, `Grassmannian.topSet`, `Grassmannian.IsLine`: subspace intervals, stars, tops, and Grassmann lines.

**Main results**

- `Grassmannian.grassmannGraph_adj`, `Grassmannian.grassmannGraph_adj_iff_ne_and_finrank_inf_eq`, `Grassmannian.grassmannGraph_adj_iff_finrank_sup_eq`, `Grassmannian.grassmannGraph_zero_eq_top`, `Grassmannian.grassmannGraph_one_eq_top`, `Grassmannian.grassmannGraph_finrank_sub_one_eq_top`, `Grassmannian.preconnected_grassmannGraph`, `Grassmannian.connected_grassmannGraph`: adjacency criteria, completeness in degenerate ranks, and connectedness of $\Gamma_k(V)$.
- `Grassmannian.exists_ne_mem_of_isLine`, `Grassmannian.interval_eq_interval_iff_of_line`, `Grassmannian.nonempty_starSet_inter_topSet_iff_le`, `Grassmannian.nonempty_starSet_inter_topSet_iff_isLine`: line incidence geometry.
- `Grassmannian.natCard_grassmannian`, `Grassmannian.natCard_interval`, `Grassmannian.natCard_starSet`, `Grassmannian.natCard_topSet`, `Grassmannian.natCard_of_isLine`, `Grassmannian.natCard_of_isLine_eq_card_add_one`: Gaussian $q$-binomial cardinalities over finite division rings.
- `Grassmannian.isClique_starSet`, `Grassmannian.isClique_topSet`, `Grassmannian.subsingleton_starSet_inter_starSet`, `Grassmannian.starSet_eq_starSet_iff`, `Grassmannian.subsingleton_topSet_inter_topSet`, `Grassmannian.topSet_eq_topSet_iff`, `Grassmannian.subset_starSet_or_topSet`, `Grassmannian.maximal_isClique_starSet`, `Grassmannian.maximal_isClique_topSet`, `Grassmannian.maximal_isClique_grassmannGraph_iff`, `Grassmannian.grassmannGraph_zmod_two_fin_four_ne_top`, `Grassmannian.exists_maximal_starSet_ne_topSet_zmod_two_fin_four`: cliques, Chow's maximal clique classification for $1 < k < \dim_K V - 1$, and $\mathbb{F}_2^4$ witnesses.

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Pankov 2010](https://doi.org/10.1142/7844), *Grassmannians of Classical Buildings*; [Chow 1949](https://doi.org/10.2307/1969351), *On the Geometry of Algebraic Homogeneous Spaces*


### Conformal Bilinear Maps, Lagrangian Grassmannians, and Conformal Symplectic Bases

`PaperLib.LinearAlgebra.Grassmannian.Lagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/Lagrangian.lean) · 91 public theorems · 12 definitions · 989 lines

This module develops coordinate-free conformal linear maps between bilinear spaces, transverse pairs of Lagrangian submodules, the bundled Lagrangian Grassmannian `LagrangianGrassmannian ω` with its group actions and transitive symplectic symmetry over fields, and conformal symplectic bases adapted to transverse Lagrangian decompositions, building directly on `CotangentLagrangian`, `Similitude`, and `TauCeti.LinearAlgebra.BilinearForm.Isometry`.

**Main declarations**

- `LinearMap.BilinForm.IsConformalMap`, `LinearMap.BilinForm.isConformalMap_self_iff`, `LinearMap.BilinForm.IsConformalMap.map_orthogonal`, `LinearMap.BilinForm.IsConformalMap.isLagrangian_map_iff`, `LinearMap.BilinForm.orthogonal_units_smul`: heterogeneous conformal linear maps, bridge to `IsSimilitudeWith`, multiplier uniqueness, and orthogonal/Lagrangian invariance.
- `LinearMap.BilinForm.AreTransverseLagrangians`, `LinearMap.BilinForm.areTransverseLagrangians_cotangent`, `LinearMap.BilinForm.areTransverseLagrangians_iff_disjoint`, `LinearMap.BilinForm.exists_areTransverseLagrangians`, `LinearMap.BilinForm.transversePairingEquiv`, `LinearMap.BilinForm.transverseCotangentEquiv`: transverse Lagrangians, cotangent splitting, complement existence, and `L₁ × L₁* ≃ₗ[F] V`.
- `LagrangianGrassmannian`, `LagrangianGrassmannian.conformalRescaleEquiv`, `LagrangianGrassmannian.conformalMapEquiv`, `LagrangianGrassmannian.cotangentZeroPoint`, `LagrangianGrassmannian.cotangentFiberPoint`, `LagrangianGrassmannian.exists_mem_isometryGroup_map_lagrangian_eq`, `LagrangianGrassmannian.isPretransitive_isometryGroup_lagrangianGrassmannian`, `LagrangianGrassmannian.isPretransitive_similitudeAutSubgroup_lagrangianGrassmannian`: bundled Lagrangian Grassmannian, conformal equivalences, group actions, basepoints, and transitivity.
- `LinearMap.BilinForm.IsConformalSymplecticBasis`, `LinearMap.BilinForm.isConformalSymplecticBasis_iff_toMatrix_eq`, `LinearMap.BilinForm.transverseCSBasis`, `LinearMap.BilinForm.exists_conformalSymplecticBasis_of_transverse`: conformal symplectic bases, Gram-matrix characterization via `Matrix.J`, adapted transverse basis construction, and witnesses.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*


### Plücker Equivalence, the Open Torus Grassmannian, and $\mathrm{Gr}(3, 6)$ Syzygies

`PaperLib.LinearAlgebra.Grassmannian.OpenTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/OpenTorus.lean) · 68 public theorems · 12 definitions · 939 lines

This module develops Plücker equivalence modulo `Module.Grassmannian.pluckerIdealOfRank`, proves minor-evaluation invariance and non-cancelling binomial valuation formulas for arbitrary additive valuations, establishes homogeneous projective equivariance of `Matrix.pluckerEval` under left row operations, constructs the matrix and subspace open torus Grassmannian loci `Matrix.InOpenTorusPlucker` and `Grassmannian.InOpenTorus` together with Vandermonde characteristic-zero non-vacuity and coordinate-subspace non-tautology witnesses, and specializes the quadratic Plücker relations to three-term exchange trinomials, double-trinomial binomial syzygies, and the degree-$4$ Cox–Nagata binomial equivalences on $\mathrm{Gr}(3, 6)$.

**Main declarations**

- `Module.Grassmannian.IsPluckerEquiv`, `Module.Grassmannian.IsPluckerEquiv.pluckerEval_eq`, `Module.Grassmannian.IsPluckerEquiv.addValuation_pluckerEval_eq`, `Module.Grassmannian.IsPluckerEquiv.addValuation_pluckerEval_eq_min_of_sub`: Plücker equivalence modulo `Module.Grassmannian.pluckerIdealOfRank`, ring congruence laws, signed permutation invariance `Module.Grassmannian.isPluckerEquiv_pluckerPermAlgHom_iff`, and non-cancelling binomial valuation formulas.
- `Matrix.pluckerEval_mul_of_isHomogeneous`, `Grassmannian.exists_matrix_rowSpan_eq`, `Matrix.exists_generalLinearGroup_mul_eq_of_rowSpan_eq`, `Matrix.pluckerEval_eq_zero_iff_of_rowSpan_eq`: projective determinant scaling of homogeneous Plücker polynomials and row-span invariance of homogeneous vanishing over a field.
- `Matrix.InOpenTorusPlucker`, `Grassmannian.InOpenTorus`, `Matrix.vandermondePowerMatrix`, `Matrix.inOpenTorusPlucker_vandermondePowerMatrix`, `Grassmannian.exists_inOpenTorus_of_charZero`, `Grassmannian.exists_not_inOpenTorus`: the matrix and subspace open torus Grassmannian loci $\mathrm{Gr}_0(d, n)$, basis-independent subspace characterization, and Vandermonde / coordinate-plane witnesses.
- `Fin.snocTwo`, `Fin.snocThree`, `Module.Grassmannian.pluckerTrinomial`, `Module.Grassmannian.pluckerQuadric_snoc_snocThree`, `Ideal.binomial_sub_mem_of_trinomial_left`, `Ideal.binomial_sub_mem_of_trinomial_right`: three-term Plücker exchange trinomials and abstract double-trinomial binomial syzygies.
- `Module.Grassmannian.card_powersetCard_three_six`, `Module.Grassmannian.pluckerVar36`, `Module.Grassmannian.pluckerTrinomial36`, `Module.Grassmannian.coxNagataBinomial36`, `Module.Grassmannian.coxNagataBinomial36Alt1`, `Module.Grassmannian.coxNagataBinomial36Alt2`, `Module.Grassmannian.isPluckerEquiv_coxNagataBinomial36_first`, `Module.Grassmannian.isPluckerEquiv_coxNagataBinomial36_second`, `Module.Grassmannian.exists_isPluckerEquiv_coxNagata36_int`, `Module.Grassmannian.exists_not_isPluckerEquiv_36_int`: $\mathrm{Gr}(3, 6)$ trinomials, Cox–Nagata degree-$4$ binomial equivalences, and integer separation witnesses.

**Sources**: [Sturmfels 1993](https://doi.org/10.1007/978-3-7091-4368-1), *Algorithms in Invariant Theory*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Gelfand, Goresky, MacPherson & Serganova 1987](https://doi.org/10.1016/0001-8708(87)90059-4), *Combinatorial geometries, convex polyhedra, and Schubert cells*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### Plücker Affine Charts, Normalized Orbit Representatives, and Row-Span Parametrizations

`PaperLib.LinearAlgebra.Grassmannian.PluckerChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/PluckerChart.lean) · 56 public theorems · 9 definitions · 662 lines

Flags: 1 formalization caveat

This module develops normalized Plücker chart representatives `Matrix.IsPluckerNormalized`, block affine chart lifts `Matrix.pluckerChartLift` and complementary coordinate projections `Matrix.pluckerChartCoords` on decomposed column sets `κ ⊕ τ`, the normalization operator `Matrix.pluckerNormalize` and uniqueness of normalized representatives in each left `Matrix.GeneralLinearGroup` orbit on `Matrix.InPluckerChart`, the linear equivalence `Matrix.affineSpaceLinearEquiv` identifying `k × (n - k)` chart matrices with `R^(k(n - k))` of rank `grassmannianDim k n`, the row-span chart map `Matrix.pluckerChartRowSpan` into `Grassmannian K k (ν → K)` together with its bridge to Layer 2's coordinate graph `TauCeti.finiteGrassmannian.graph`, and concrete `2 × 4` integer witnesses.

**Main declarations**

- `Matrix.IsPluckerNormalized`, `Matrix.pluckerChartLift`, `Matrix.pluckerChartCoords`, `Matrix.pluckerChartEquiv`: `I`-normalized matrices with `I`-th Plücker submatrix equal to `1`, block chart lifts `[1 | W]`, complementary coordinate projections, and their equivalence with unconstrained `κ × τ` matrices.
- `Matrix.pluckerNormalize`, `Matrix.existsUnique_isPluckerNormalized_in_glOrbit`: normalization `(A.pluckerSubmatrix I)⁻¹ * A` on `Matrix.InPluckerChart I`, left `GL_κ(R)` invariance, and existence and uniqueness of an `I`-normalized representative in every left `GL_κ(R)`-orbit.
- `Matrix.affineSpaceLinearEquiv`, `Matrix.finrank_fin_sub_eq_grassmannianDim`: canonical `R`-linear isomorphism `Matrix (Fin k) (Fin (n - k)) R ≃ₗ[R] (Fin (grassmannianDim k n) → R)` and rank formula `grassmannianDim k n`.
- `Matrix.eq_of_isPluckerNormalized_of_rowSpan_le`, `Matrix.InPluckerChart.toGrassmannian`, `Matrix.pluckerChartRowSpan`, `Matrix.pluckerChartRowSpan_injective_on_isPluckerNormalized`, `Matrix.pluckerChartRowSpan_pluckerChartLift_eq_graph`, `Matrix.InPluckerChart.toGrassmannian_eq_graph`: row-span rigidity of normalized matrices, the Grassmannian row-span chart map, `GL_k(K)` invariance, injectivity on normalized representatives, and compatibility with `TauCeti.finiteGrassmannian.graph`.
- `pluckerWitnessMatrix24`, `exists_isPluckerNormalized_int`, `exists_not_isPluckerNormalized_int`: concrete `2 × 4` integer witnesses for chart membership and normalization.

**Sources**: [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Lakshmibai & Brown 2015](https://doi.org/10.1007/978-1-4939-3082-1), *The Grassmannian Variety*


### Orthogonal Complement Grassmannians and Signed Plücker Duality

`PaperLib.LinearAlgebra.Grassmannian.PluckerDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/PluckerDuality.lean) · 55 public theorems · 11 definitions · 946 lines

This module develops dot-product orthogonal complement duality between complementary Grassmannians $\mathrm{Gr}_K(p, K^\iota)$ and $\mathrm{Gr}_K(q, K^\iota)$ ($p + q = |\iota|$) over an arbitrary field $K$ (including positive characteristic), refines complementary Plücker minor duality to the exact unshuffle sign $\varepsilon(t^c) = \mathrm{sign}(t^c) \in \{\pm 1\}$, constructs the homogeneous dual Plücker polynomial isomorphism $\Phi_{p, q}$ and proves homogeneous evaluation scaling and open-torus Grassmannian invariance $\mathrm{Gr}_0(p, n) \leftrightarrow \mathrm{Gr}_0(q, n)$, and provides an explicit rational Vandermonde / second-difference witness on $\mathrm{Gr}(2, 5) \leftrightarrow \mathrm{Gr}(3, 5)$ demonstrating sharpness of the unshuffle sign against both unsigned and naive intersection-cardinality sign rules.

**Main declarations**

- `Set.powersetCard.le_val_ofFinEmbEquiv_symm`, `Set.powersetCard.sign_eq_neg_one_pow_sum_sub`, `Set.powersetCard.sign_compl_eq`: strict-monotonicity bound $r \le i_r$, inversion-difference unshuffle sign formula on $\mathrm{Fin}\,n$, and $\varepsilon(t^c) = (-1)^{p q} \varepsilon(t)$.
- `Matrix.dotOrthogonal_injective`, `Matrix.dotOrthogonal_inj`, `Matrix.dotOrthogonal_eq_iff`, `Submodule.IsGrassmannianSubspace.dotOrthogonal`, `Grassmannian.dotOrthogonal`, `Grassmannian.dotOrthogonalEquiv`, `Grassmannian.dotOrthogonalSub`, `Grassmannian.dotOrthogonalSubEquiv`, `Grassmannian.rowSpan_eq_dotOrthogonal_iff_mul_transpose_eq_zero`: characteristic-free orthogonal Grassmannian involution $\mathrm{Gr}_K(p, K^\iota) \simeq \mathrm{Gr}_K(q, K^\iota)$ and row-span criterion $A B^{\mathsf{T}} = 0$.
- `TauCeti.det_sumElim_single_eq_sign_compl_mul_plucker_compl`, `TauCeti.exists_plucker_eq_mul_sign_compl_plucker_compl`, `TauCeti.exists_plucker_eq_mul_sign_plucker_compl`, `TauCeti.plucker_eq_zero_iff_plucker_compl_eq_zero`, `TauCeti.plucker_mul_sign_compl_plucker_compl_eq`, `TauCeti.plucker_div_plucker_eq_sign_compl_mul_div`, `Matrix.exists_plucker_row_eq_mul_sign_compl_of_mul_transpose_eq_zero`: deterministic stacked basis determinant, signed complementary Plücker minor duality, and projective Plücker ratios.
- `Module.Grassmannian.pluckerDualAlgEquiv`, `MvPolynomial.IsHomogeneous.pluckerDualAlgEquiv`, `Matrix.pluckerEval_eq_pow_mul_pluckerDualAlgEquiv_of_isHomogeneous`, `Matrix.inOpenTorusPlucker_iff_of_mul_transpose_eq_zero`, `Grassmannian.inOpenTorus_dotOrthogonal_iff`, `Grassmannian.inOpenTorus_dotOrthogonalSub_iff`: dual Plücker algebra isomorphism, homogeneous evaluation scaling, and open-torus duality.
- `Matrix.vandermondeDual25`, `Grassmannian.vandermonde25`, `Matrix.inOpenTorusPlucker_vandermondeDual25`, `Matrix.not_exists_plucker_vandermondeDual25_eq_mul_plucker_compl`, `Matrix.not_exists_plucker_vandermondeDual25_eq_inter_sign_mul_plucker_compl`: rational open-torus witness on $\mathrm{Gr}(2, 5) \leftrightarrow \mathrm{Gr}(3, 5)$ and sign-sharpness disproofs.

**Sources**: [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Fulton 1997](https://openalex.org/W1553824818), *Young tableaux with applications to representation theory and geometry*; [Sturmfels 1993](https://doi.org/10.1007/978-3-7091-4368-1), *Algorithms in Invariant Theory*


### Maximal Plücker Minors, Chart Loci, and Signed Permutation Equivariance

`PaperLib.LinearAlgebra.Grassmannian.PluckerEquivariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/PluckerEquivariance.lean) · 77 public theorems · 11 definitions · 900 lines

This module develops column-indexed maximal Plücker submatrices and minors over arbitrary commutative rings, bridges them to `TauCeti.plucker` and the Cauchy–Binet determinant expansion, establishes row-span invariance and the standard Plücker chart locus `Matrix.InPluckerChart`, packages the rank-uniform universal Plücker ideal `Module.Grassmannian.pluckerIdealOfRank`, the homogeneous Plücker coordinate ring `Module.Grassmannian.PluckerCoordRing`, and universal minor evaluation `Matrix.pluckerEval`, and constructs the signed symmetric group action of `Equiv.Perm ι` on `Set.powersetCard ι d`, Plücker polynomial rings, and the Plücker coordinate quotient over any linearly ordered index type `ι`.

**Main declarations**

- `Matrix.pluckerSubmatrix`, `Matrix.pluckerMinor`, `Matrix.pluckerMinor_ofFinEmbEquiv_symm`, `Matrix.det_mul_eq_sum_pluckerMinor`: column submatrices `A.submatrix id I`, maximal Plücker minors `(A.pluckerSubmatrix I).det`, alternating column-permutation symmetry `Matrix.pluckerMinor_comp_perm`, left row-operation equivariance `Matrix.pluckerMinor_mul`, agreement with `TauCeti.plucker`, and the Cauchy–Binet expansion.
- `Matrix.rowSpan_mul_le`, `Matrix.rowSpan_mul_eq`, `Matrix.InPluckerChart`, `Matrix.InPluckerChart.linearIndependent_rows`: row-span invariance under invertible left factors, the standard unit-minor chart locus, and linear independence of rows on any Plücker chart.
- `Module.Grassmannian.pluckerIdealOfRank`, `Module.Grassmannian.PluckerCoordRing`, `Matrix.pluckerEval`, `Matrix.pluckerCoordEval`: the rank-uniform Plücker ideal, homogeneous Plücker coordinate algebra, polynomial minor evaluation, and descended coordinate-ring evaluation.
- `Set.powersetCard.instSMulPerm`, `Set.powersetCard.instMulActionPerm`, `Set.powersetCard.permSign`, `Module.Grassmannian.pluckerPermAlgHom`, `Module.Grassmannian.pluckerPermAlgEquiv`, `Module.Grassmannian.pluckerCoordPermAlgEquiv`: the left `Equiv.Perm ι` action on `Set.powersetCard ι d`, its sorting sign cocycle, signed equivariant polynomial automorphisms, Plücker ideal invariance, and descended automorphisms on `Module.Grassmannian.PluckerCoordRing`.
- `Matrix.exists_inPluckerChart_and_not_inPluckerChart_int`, `Set.powersetCard.exists_permSign_eq_one_and_neg_one`: concrete integer chart and sorting-sign witnesses.

**Sources**: [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Fulton 1997](https://openalex.org/W1553824818), *Young tableaux with applications to representation theory and geometry*; [Sturmfels 1993](https://doi.org/10.1007/978-3-7091-4368-1), *Algorithms in Invariant Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Schubert Hyperplanes, Block Decompositions, and Schubert Decomposability

`PaperLib.LinearAlgebra.Grassmannian.SchubertDecomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/SchubertDecomposable.lean) · 37 public theorems · 11 definitions · 1,460 lines

This module develops consecutive block-end decompositions of Schubert indices, Schubert hyperplanes in ambient Pl\"ucker space, exterior wedge hyperplanes, Schubert decomposability of exterior vectors and hyperplanes (Ghorpade–Singh Definition 2.1), and ambient flag truncation invariance to the terminal Schubert flag step under standard Lean axioms.

**Main declarations**

- **Consecutive block ends**: `Grassmannian.schubertBlockEnds`, `Grassmannian.schubertBlockEnds_eq_empty_iff`, `Grassmannian.schubertFullBlockEnds`, `Grassmannian.schubertBlockEnds_consecutive_sub`, `Grassmannian.exists_unique_schubertBlockEnd_decomp`.
- **Schubert hyperplanes and wedge hyperplanes**: `Grassmannian.IsSchubertHyperplane`, `Grassmannian.isSchubertHyperplane_iff_covBy_submodule`, `Grassmannian.dualAnnihilatorHyperplane`, `Grassmannian.isSchubertHyperplane_iff_exists_dual`, `Grassmannian.isSchubertHyperplane_inf_of_isCoatom`, `Grassmannian.wedgeHyperplane`, `Grassmannian.isSchubertHyperplane_iff_exists_wedgeHyperplane`.
- **Schubert decomposability and truncation**: `Grassmannian.IsSchubertDecomposableElem`, `Grassmannian.IsSchubertDecomposableHyperplane`, `Grassmannian.isSchubertDecomposableHyperplane_iff_exists_wedgeHyperplane`, `Grassmannian.isSchubertDecomposableHyperplane_independent_vol`, `Grassmannian.truncatedFlagBasis`, `Grassmannian.truncatedSchubertIndex`, `Grassmannian.isSchubertDecomposableHyperplane_truncated_iff`.

**Sources**: [Ghorpade & Singh 2018](https://doi.org/10.1016/j.ffa.2017.08.014), *Minimum distance and the minimum weight codewords of Schubert codes*; [Ghorpade & Tsfasman 2005](https://doi.org/10.1016/j.ffa.2004.09.002), *Schubert varieties, linear codes and enumerative combinatorics*; [Lakshmibai & Brown 2015](https://doi.org/10.1007/978-1-4939-3082-1), *The Grassmannian Variety*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### Non-Vanishing Lower Bound for Exterior Forms on Schubert Varieties

`PaperLib.LinearAlgebra.Grassmannian.SchubertLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/SchubertLowerBound.lean) · 15 public theorems · 0 definitions · 600 lines

This module proves the Xiang / Ghorpade–Singh lower bound on the non-vanishing locus of an exterior `(m - ℓ)`-form on a Schubert variety `Ω_α(b) ⊆ Gr_K(ℓ, V)` over a finite field `K` (Xiang 2008, Theorem 2; Ghorpade–Singh 2018, Theorem 3.6), together with the partition and flag-chain helpers used in the inductive analysis of Schubert hyperplane sections, all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `Grassmannian.card_not_wedgeAnnihilates_schubertSubvariety_ge`: if `z : ⋀^(m - ℓ) V` does not wedge-annihilate all of `Ω_α(b)`, then at least `|K|^(schubertDim α)` planes in `Ω_α(b)` are not wedge-annihilated by `z`.

**Sources**: [Xiang 2008](https://doi.org/10.1109/tit.2007.911283), *On the Minimum Distance Conjecture for Schubert Codes*; [Ghorpade & Singh 2018](https://doi.org/10.1016/j.ffa.2017.08.014), *Minimum distance and the minimum weight codewords of Schubert codes*; [Lakshmibai & Brown 2015](https://doi.org/10.1007/978-1-4939-3082-1), *The Grassmannian Variety*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### Maximum Hyperplane Sections of Schubert Varieties over Finite Fields

`PaperLib.LinearAlgebra.Grassmannian.SchubertSection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/SchubertSection.lean) · 12 public theorems · 1 definitions · 1,200 lines

This module proves the sharp upper bound on hyperplane sections of Schubert varieties in the Plücker-embedded Grassmannian $\mathrm{Gr}_K(\ell, V)$ over a finite field $K$ (Xiang 2008, Theorem 2; Ghorpade–Singh 2018, Theorem 3.6) together with the characterization of Schubert decomposable hyperplanes among decomposable sections (Ghorpade–Singh 2018, Theorems 5.3 and 5.5), all under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- **Schubert decomposable characterization**: `Grassmannian.card_not_wedgeAnnihilates_schubertSubvariety_eq_of_isSchubertDecomposableElem`, `Grassmannian.isSchubertDecomposableElem_of_card_not_wedgeAnnihilates_eq`, `Grassmannian.card_not_wedgeAnnihilates_schubertSubvariety_eq_iff_isSchubertDecomposableElem`.
- **Hyperplane sections and maximum section**: `Grassmannian.maxSchubertHyperplaneSection`, `Grassmannian.maxSchubertHyperplaneSection_def`, `Grassmannian.card_schubertHyperplane_le`, `Grassmannian.exists_schubertDecomposableHyperplane`, `Grassmannian.card_schubertHyperplane_of_isSchubertDecomposableHyperplane`, `Grassmannian.isSchubertDecomposableElem_of_card_schubertHyperplane_eq`, `Grassmannian.isSchubertDecomposableHyperplane_of_isDecomposable_and_card_eq`, `Grassmannian.maxSchubertHyperplaneSection_eq`, `Grassmannian.maxSchubertHyperplaneSection_eq_of_basis`.
- **Concrete finite-field witness**: `Grassmannian.maxSchubertHyperplaneSection_schubertDivisorIndex24_zmod2`.

**Sources**: [Xiang 2008](https://doi.org/10.1109/tit.2007.911283), *On the Minimum Distance Conjecture for Schubert Codes*; [Ghorpade & Singh 2018](https://doi.org/10.1016/j.ffa.2017.08.014), *Minimum distance and the minimum weight codewords of Schubert codes*; [Ghorpade & Tsfasman 2005](https://doi.org/10.1016/j.ffa.2004.09.002), *Schubert varieties, linear codes and enumerative combinatorics*; [Lakshmibai & Brown 2015](https://doi.org/10.1007/978-1-4939-3082-1), *The Grassmannian Variety*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### Flag-Restriction, Affine Fiber Lift, and Counting Helpers for Schubert Sections

`PaperLib.LinearAlgebra.Grassmannian.SchubertSectionFibers` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/SchubertSectionFibers.lean) · 38 public theorems · 7 definitions · 1,426 lines

This module develops the coordinate-flag restriction, exterior-pairing descent, affine fiber parametrization, and finite-field subspace counting infrastructure used to analyze hyperplane sections of Schubert varieties in $\mathrm{Gr}_K(\ell, V)$, all under standard Lean axioms.

**Main declarations**

- **Volume and exterior-pairing descent**: `Grassmannian.canonicalVolume`, `Grassmannian.canonicalVolume_def`, `Grassmannian.exists_wedgeAnnihilates_map_iff`, `Grassmannian.exists_decomposable_with_annihilator`.
- **Initial hyperplane flag and index reductions**: `Grassmannian.schubertIndex_eq_top_of_blockEnds_empty`, `Grassmannian.tail_val_of_gt_maxBlockEnd`, `Grassmannian.initFlagBasis`, `Grassmannian.initFlagBasis_def`, `Grassmannian.coe_initFlagBasis`, `Grassmannian.flag_initFlagBasis_map`, `Grassmannian.mem_initFlag_iff_repr_last_eq_zero`, `Grassmannian.hyperplaneProj`, `Grassmannian.hyperplaneProj_def`, `Grassmannian.coe_hyperplaneProj`, `Grassmannian.dropTailIndex`, `Grassmannian.dropTailIndex_def`, `Grassmannian.dropTailIndex_val_of_le`, `Grassmannian.dropTailIndex_val_of_not_le`, `Grassmannian.initIndex`, `Grassmannian.initIndex_def`, `Grassmannian.initIndex_val`, `Grassmannian.schubertDim_eq_dropTail_add`, `Grassmannian.schubertDim_eq_init_add`.
- **Schubert subvariety membership under hyperplane restriction**: `Grassmannian.mem_schubertSubvariety_iff_le_maxBlockEnd`, `Grassmannian.mem_schubertSubvariety_dropTail_iff`, `Grassmannian.mem_schubertSubvariety_init_iff`, `Grassmannian.mem_schubertSubvariety_dropTail_of_init_le`, `Grassmannian.mem_schubertSubvariety_iff_comap_init`.
- **Affine quotient fiber lift and linear hyperplane analysis**: `Grassmannian.fiberLift`, `Grassmannian.fiberLift_def`, `Grassmannian.fiberLift_submodule`, `Grassmannian.fiberLift_eq_of_sub_mem`, `Grassmannian.fiberLift_not_le_initFlag`, `Grassmannian.fiberLift_comap_initFlag`, `Grassmannian.fiberLiftEquiv`, `Grassmannian.fiberLiftEquiv_def`, `Grassmannian.fiberLiftEquiv_mk`, `Grassmannian.fiber_linear_analysis`.
- **Finite-field counting and containment fiber bounds**: `Grassmannian.natCard_module_eq_pow_finrank`, `Grassmannian.linearMap_surjective_of_ne_zero`, `Grassmannian.card_affine_ne_zero_of_ne_zero`, `Grassmannian.card_extensions_not_le_ker`, `Grassmannian.natCard_prod_subtype_eq_sum_left`, `Grassmannian.natCard_prod_subtype_eq_sum_right`, `Grassmannian.card_init_le_of_mem_dropTail`.

**Sources**: [Xiang 2008](https://doi.org/10.1109/tit.2007.911283), *On the Minimum Distance Conjecture for Schubert Codes*; [Ghorpade & Singh 2018](https://doi.org/10.1016/j.ffa.2017.08.014), *Minimum distance and the minimum weight codewords of Schubert codes*; [Lakshmibai & Brown 2015](https://doi.org/10.1007/978-1-4939-3082-1), *The Grassmannian Variety*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*


### Coordinate-Free Plücker Embedding, Schubert Cells, and Schubert Subvarieties

`PaperLib.LinearAlgebra.Grassmannian.SchubertVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/SchubertVariety.lean) · 66 public theorems · 11 definitions · 936 lines

This module develops the coordinate-free Plücker embedding of the subspace Grassmannian $\mathrm{Gr}_K(\ell, V)$ into $\mathbb{P}(\bigwedge^\ell V)$ over a field $K$, the coordinatewise Bruhat partial order and Schubert dimension formula on $\mathrm{Fin}\,\ell \hookrightarrow_o \mathrm{Fin}\,m$, the reduced-echelon Schubert cell decomposition relative to an ordered basis $b : \mathrm{Basis}\,(\mathrm{Fin}\,m)\,K\,V$, and the theory of Schubert subvarieties as linear sections of the Plücker-embedded Grassmannian under standard Lean axioms.

**Main declarations**

- **Coordinate-free Plücker embedding**: `Grassmannian.pluckerEmbedding`, `Grassmannian.pluckerEmbedding_eq_mk_of_basis`, `Grassmannian.pluckerEmbedding_eq_mk_of_span`, `Grassmannian.pluckerEmbedding_injective`, `Grassmannian.pluckerEmbedding_map`, `Grassmannian.pluckerEmbedding_mapEquiv`, `Grassmannian.repr_exteriorPower_ιMulti_eq_plucker`.
- **Bruhat order and Schubert dimension**: `Grassmannian.schubertDim`, `Grassmannian.schubertDim_mono`, `Grassmannian.schubertDim_strictMono`, `Grassmannian.schubertDim_eq_sum_add_one_sub`, `Grassmannian.topSchubertIndex`, `Grassmannian.schubertDim_topSchubertIndex`.
- **Schubert cells and Plücker triangularity**: `Grassmannian.schubertCell`, `Grassmannian.schubertIndex`, `Grassmannian.disjoint_schubertCell`, `Grassmannian.iUnion_schubertCell`, `Grassmannian.mem_schubertCell_iff_finrank_inf_flag`, `Grassmannian.finrank_inf_flag_succ_of_mem_schubertCell`, `Grassmannian.schubertCellEquiv`, `Grassmannian.natCard_schubertCell`, `Grassmannian.repr_exteriorPower_flagEchelon_self`, `Grassmannian.repr_exteriorPower_flagEchelon_eq_zero_of_not_le`.
- **Schubert subvarieties and Plücker linear sections**: `Grassmannian.schubertSubvariety`, `Grassmannian.mem_schubertSubvariety_iff_finrank_inf_flag`, `Grassmannian.submodule_le_flag_of_mem_schubertSubvariety`, `Grassmannian.pluckerSchubertSubspace`, `Grassmannian.finrank_pluckerSchubertSubspace`, `Grassmannian.mem_pluckerSchubertSubspace_iff_repr_eq_zero`, `Grassmannian.mem_schubertSubvariety_iff_pluckerEmbedding`, `Grassmannian.coordSubspace`, `Grassmannian.eq_zero_on_pluckerSchubertSubspace_of_schubertSubvariety`, `Grassmannian.projectivizationSpan_pluckerEmbedding_schubertSubvariety`, `Grassmannian.natCard_schubertSubvariety`.
- **Concrete finite-field benchmarks**: `Grassmannian.schubertDivisorIndex24`, `Grassmannian.natCard_schubertSubvariety_schubertDivisorIndex24_zmod2`, `Grassmannian.coordSubspace_mem_schubertSubvariety_schubertDivisorIndex24_zmod2`, `Grassmannian.coordSubspace_top_notMem_schubertSubvariety_schubertDivisorIndex24_zmod2`.

**Sources**: [Lakshmibai & Brown 2015](https://doi.org/10.1007/978-1-4939-3082-1), *The Grassmannian Variety*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry*; [Fulton 1997](https://openalex.org/W1553824818), *Young tableaux with applications to representation theory and geometry*; [Bernstein, Gelfand & Gelfand 1973](https://doi.org/10.1070/rm1973v028n03abeh001557), *Schubert cells and cohomology of the spaces G/P*; [Ghorpade & Tsfasman 2005](https://doi.org/10.1016/j.ffa.2004.09.002), *Schubert varieties, linear codes and enumerative combinatorics*


### Generators, Pure Transcendence, and Transcendence Degree of Grassmannian Torus Invariants

`PaperLib.LinearAlgebra.Grassmannian.TorusInvariantBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TorusInvariantBasis.lean) · 11 public theorems · 5 definitions · 1,490 lines

This module proves the main structural theorems for the diagonal-torus invariant function field `Module.Grassmannian.pluckerTorusInvariantField K ι k` over any infinite field `K`:

1. **Multivariate torus invariance**: over an infinite field `K`, any rational function in `FractionRing (MvPolynomial ι K)` invariant under diagonal unit scalings supported on a finite subset `s : Finset ι` lies in the subfield generated by the variables outside `s`.
2. **Generators, pure transcendence, and transcendence degree**: for `1 ≤ k < Fintype.card ι`, `pluckerTorusInvariantField K ι k` is generated over `K` by the affine chart cross-ratios `pluckerChartCrossRatio K J₀ s₀ q₀` (whose interior subset is algebraically independent) and by the invariant Laurent monomials of any `ℤ`-spanning family or `ℤ`-basis of `Matrix.subsetIncidenceLeftKer k ι`. For every `k : ℕ`, the extension is purely transcendental of transcendence degree $(k - 1)(|\iota| - k - 1) = k(|\iota| - k) - |\iota| + 1$.
3. **Sharpness witnesses**: over `ZMod 2` for `(k, n) = (1, 2)`, the torus acts trivially and `pluckerTorusInvariantField (ZMod 2) (Fin 2) 1 = ⊤` has transcendence degree `1 ≠ 0`; over `ℚ` for `(k, n) = (2, 4)`, the `ℤ`-basis `{v₁ + v₂, v₁}` yields a maximal algebraically independent singleton `{g₁}` of `{g₁, g₂}` with `g₂ ∉ ℚ⟮g₁⟯`.

**Main declarations**

- `Module.Grassmannian.pluckerTorusInvariantField_eq_adjoin_crossRatio`, `Module.Grassmannian.algebraicIndependent_pluckerChartCrossRatio_interior`
- `Module.Grassmannian.isPurelyTranscendental_pluckerTorusInvariantField`, `Module.Grassmannian.trdeg_pluckerTorusInvariantField`, `Module.Grassmannian.trdeg_pluckerTorusInvariantField_int`
- `Module.Grassmannian.pluckerTorusInvariantField_eq_adjoin_leftKer`, `Module.Grassmannian.pluckerTorusInvariantField_eq_adjoin_span`, `Module.Grassmannian.pluckerTorusInvariantField_eq_adjoin_basis`, `Module.Grassmannian.isTranscendenceBasis_of_maximal_algebraicIndependent_invariants`
- `Module.Grassmannian.pluckerTorusInvariantField_zmodTwo_eq_top`, `Module.Grassmannian.not_mem_adjoin_sum_witness24Vec`
- -:
- Section `\label{sec:la-grassmannian-torus-basis}` (standard torus invariant theory of Grassmannians via affine charts; cf. V. L. Popov and E. B. Vinberg, *Invariant Theory*, Algebraic Geometry IV, Springer, 1994, and B. Sturmfels, *Algorithms in Invariant Theory*, 2nd ed., Springer, 2008):
- Theorem `\label{thm:la-grass-torus-invariants}`: `pluckerTorusInvariantField_eq_adjoin_crossRatio`, `algebraicIndependent_pluckerChartCrossRatio_interior`, `isPurelyTranscendental_pluckerTorusInvariantField`, `trdeg_pluckerTorusInvariantField`, `trdeg_pluckerTorusInvariantField_int`, `pluckerTorusInvariantField_eq_adjoin_leftKer`, `pluckerTorusInvariantField_eq_adjoin_span`, `pluckerTorusInvariantField_eq_adjoin_basis`, `isTranscendenceBasis_of_maximal_algebraicIndependent_invariants`.
- Proposition `\label{prop:la-grass-torus-sharpness}`: `pluckerTorusInvariantField_zmodTwo_eq_top`, `not_mem_adjoin_sum_witness24Vec`.

**Sources**: [Kapranov 1993](https://doi.org/10.1090/advsov/016.2/02), *Chow quotients of Grassmannians. I*; [Gelfand, Goresky, MacPherson & Serganova 1987](https://doi.org/10.1016/0001-8708(87)90059-4), *Combinatorial geometries, convex polyhedra, and Schubert cells*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Sturmfels 1993](https://doi.org/10.1007/978-3-7091-4368-1), *Algorithms in Invariant Theory*


### Diagonal Torus Rational Invariants and Chart Cross-Ratios on the Grassmannian

`PaperLib.LinearAlgebra.Grassmannian.TorusInvariants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TorusInvariants.lean) · 26 public theorems · 4 definitions · 695 lines

Flags: 1 formalization caveat

This module defines the field of diagonal-torus rational invariants $K(\mathrm{Gr}(k, \iota))^{T}$ inside `PluckerFunctionField K ι k`, constructs the Laurent Plücker monomials attached to integer weight vectors, and relates affine chart cross-ratios to exchange vectors in the subset-incidence left kernel:

1. **Torus-invariant subfield and Laurent Plücker monomials**:
- `Module.Grassmannian.pluckerTorusInvariantField K ι k`: the intermediate field of `↥(PluckerFunctionField K ι k)` fixed pointwise by `diagFunctionAlgEquiv K d` for all `d : ι → Kˣ`.
- `Module.Grassmannian.laurentPluckerMonomial K v`: the Laurent monomial $\prod_{I} p_I^{v_I}$ in `↥(PluckerConeField K ι k)` for `v : Set.powersetCard ι k → ℤ`, which lies in `pluckerTorusInvariantField K ι k` whenever `1 ≤ k` and `v` lies in the subset-incidence left kernel `Matrix.subsetIncidenceLeftKer k ι`.
2. **Chart cross-ratios and exchange vectors**:
- `Module.Grassmannian.pluckerChartCrossRatio K J₀ s₀ q₀ p`: the affine chart cross-ratio $(y_{s, q} y_{s_0, q_0}) / (y_{s, q_0} y_{s_0, q})$, shown to equal $\pm 1$ times the Laurent monomial of an explicit exchange vector in `Matrix.subsetIncidenceLeftKer k ι`.
- Explicit formulas `Module.Grassmannian.laurentPluckerMonomialInField_witness24Vec1` and `Module.Grassmannian.laurentPluckerMonomialInField_witness24Vec2` on $\mathrm{Gr}(2, 4)$.

**Main declarations**

- `Module.Grassmannian.pluckerTorusInvariantField`, `Module.Grassmannian.mem_pluckerTorusInvariantField_iff`
- `Module.Grassmannian.laurentPluckerMonomial`, `Module.Grassmannian.laurentPluckerMonomialInField`, `Module.Grassmannian.laurentPluckerMonomialInField_mem_torusInvariantField`
- `Module.Grassmannian.diagFunctionAlgEquiv_pluckerChartRatio`, `Module.Grassmannian.pluckerChartCrossRatio`, `Module.Grassmannian.pluckerChartCrossRatio_eq_sign_smul_laurent`, `Module.Grassmannian.pluckerChartCrossRatio_mem_torusInvariantField`
- `Module.Grassmannian.laurentPluckerMonomialInField_witness24Vec1`, `Module.Grassmannian.laurentPluckerMonomialInField_witness24Vec2`
- -:
- Section `\label{sec:la-grassmannian-torus-invariants}` (standard torus invariant theory of Grassmannians via Plücker coordinates and affine charts; cf. V. L. Popov and E. B. Vinberg, *Invariant Theory*, Algebraic Geometry IV, Springer, 1994, and B. Sturmfels, *Algorithms in Invariant Theory*, 2nd ed., Springer, 2008):
- Definition `\label{def:la-grass-torus-inv-field}`: `pluckerTorusInvariantField`, `laurentPluckerMonomial`, `laurentPluckerMonomialInField`.
- Lemma `\label{lem:la-grass-torus-cross-ratio}`: `diagFunctionAlgEquiv_pluckerChartRatio`, `pluckerChartCrossRatio`, `exchangeVector_chart_mem_leftKer`, `pluckerChartCrossRatio_eq_sign_smul_laurent`, `pluckerChartCrossRatio_mem_torusInvariantField`, `laurentPluckerMonomialInField_witness24Vec1`, `laurentPluckerMonomialInField_witness24Vec2`.

**Sources**: [Kapranov 1993](https://doi.org/10.1090/advsov/016.2/02), *Chow quotients of Grassmannians. I*; [Gelfand, Goresky, MacPherson & Serganova 1987](https://doi.org/10.1016/0001-8708(87)90059-4), *Combinatorial geometries, convex polyhedra, and Schubert cells*; [Dolgachev 2003](https://doi.org/10.1017/cbo9780511615436), *Lectures on Invariant Theory*; [Sturmfels 1993](https://doi.org/10.1007/978-3-7091-4368-1), *Algorithms in Invariant Theory*


### The Totally Nonnegative Grassmannian and Postnikov's Boundary-Measurement Chart Map

`PaperLib.LinearAlgebra.Grassmannian.TotallyNonneg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TotallyNonneg.lean) · 83 public theorems · 19 definitions · 1,357 lines

This module develops the Plücker-nonnegative matrix locus `Matrix.IsPluckerNonneg`, projective Plücker sign-coherence `Matrix.IsPluckerSignCoherent`, the subspace totally nonnegative Grassmannian `Grassmannian.IsTotallyNonneg` and `Grassmannian.TotallyNonnegGrassmannian` over linearly ordered fields, and Postnikov's top-cell boundary-measurement chart map $\psi(A) = (\mathrm{Id}_n \mid \omega_0 D_n A)$ (`Matrix.postnikovMatrix`, `Matrix.postnikovGrassmannian`), proved unconditionally under standard Lean axioms.

**Main declarations**

- `Matrix.IsPluckerNonneg`, `Matrix.IsPluckerSignCoherent`, `Matrix.IsPluckerNonneg.mul_of_det_nonneg`, `Matrix.isPluckerNonneg_mul_iff_of_det_pos`, `Matrix.isPluckerSignCoherent_iff_exists_generalLinearGroup_mul`: Plücker-nonnegative matrices, projective Plücker sign-coherence, and left $\mathrm{GL}_k$ scaling laws.
- `Grassmannian.IsTotallyNonneg`, `Grassmannian.TotallyNonnegGrassmannian`, `Grassmannian.isTotallyNonneg_iff_pluckerMinor_sign`, `Matrix.IsPluckerNonneg.isTotallyNonneg_toGrassmannian`: the subspace totally nonnegative Grassmannian $\mathrm{Gr}^{\ge 0}(k, \iota)$ and its basis-independent sign characterization.
- `Matrix.longestPermMatrix`, `Matrix.postnikovMatrix`, `Matrix.det_longestPermMatrix`, `Matrix.det_submatrix_rev_left`, `Matrix.det_altSignDiag`, `Matrix.postnikovMatrix_eq_pluckerChartLift`, `Matrix.inPluckerChart_postnikovMatrix`, `Matrix.postnikovMatrix_injective`: the longest permutation matrix $\omega_0$, determinant and row-scaling identities for the alternating sign diagonal $D_n$ (`Matrix.altSignDiag` from `PaperLib.LinearAlgebra.Matrix.PascalMatrix`), and Postnikov's block chart lift $\psi(A) = (\mathrm{Id}_n \mid \omega_0 D_n A)$.
- `Matrix.postnikovColFinset`, `Matrix.postnikovRevFinset`, `Matrix.postnikovLeftOmitted`, `Matrix.postnikovRightSelected`, `Matrix.pluckerMinor_postnikovMatrix_postnikovColFinset`, `Matrix.pluckerMinor_postnikovMatrix`: exact maximal-minor identity between $\psi(A)$ and $A$ over an arbitrary commutative ring.
- `Matrix.isPluckerNonneg_postnikovMatrix_iff`, `Matrix.postnikovGrassmannian`, `Matrix.postnikovGrassmannian_injective`, `Matrix.isTotallyNonneg_postnikovGrassmannian_iff`, `Grassmannian.postnikovPositiveWitness24`, `Grassmannian.not_isTotallyNonneg_postnikovGrassmannian_indefiniteSym2`: equivalence between total nonnegativity of $A$ and Plücker-nonnegativity of $\psi(A)$ and concrete separation witnesses in $\mathrm{Gr}(2, 4)$ over $\mathbb{R}$.

**Sources**: [Postnikov 2006](https://doi.org/10.48550/arxiv.math/0609764), *Total positivity, Grassmannians, and networks*; [Kodama & Williams 2014](https://doi.org/10.1007/s00222-014-0506-3), *KP solitons and total positivity for the Grassmannian*; [Lusztig 1998](https://doi.org/10.1090/s1088-4165-98-00046-6), *Total positivity in partial flag manifolds*; [Fulton 1997](https://openalex.org/W1553824818), *Young tableaux with applications to representation theory and geometry*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Totally Real Grassmannians, Operator Cayley--Souriau Formulas, Symplectic Forms, and Loop Parity

`PaperLib.LinearAlgebra.Grassmannian.TotallyReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TotallyReal.lean) · 78 public theorems · 14 definitions · 1,160 lines

This module organizes maximal totally real submodules into `PaperLib.TotallyRealGrassmannian J`, proves the conjugation-commutation stabilizer criteria, constructs the stabilizer isomorphism and coset equivalence, develops the complexified slope and operator Cayley--Souriau calculus on graphical submodules `PaperLib.Submodule.graphSubmodule J L₀ T` (from `PaperLib.LinearAlgebra.Grassmannian.TotallyRealChart`), constructs the compatible alternating 2-form cutting out isotropic graphs by operator symmetry, and proves McDuff--Salamon's loop orientability parity law. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.IsMaximalTotallyReal.complexExtend`, `PaperLib.IsMaximalTotallyReal.complexExtendAlgHom`, `PaperLib.IsMaximalTotallyReal.complexExtendEquiv`: canonical complexification of real endomorphisms (as an injective unital `ℝ`-algebra homomorphism) and automorphisms along `L₀`.
- `PaperLib.TotallyRealGrassmannian`, `PaperLib.TotallyRealGrassmannian.congrEquiv`, `PaperLib.TotallyRealGrassmannian.stabilizerMulEquiv`, `PaperLib.TotallyRealGrassmannian.quotientStabilizerEquiv`: the totally real Grassmannian, functoriality over semirings, stabilizer isomorphism, and homogeneous coset bijection.
- `PaperLib.IsMaximalTotallyReal.graphMaximalEquiv`, `PaperLib.IsMaximalTotallyReal.cayleyEquiv`, `PaperLib.IsMaximalTotallyReal.cayleySubEquiv`: graphical Cayley chart and complexified Cayley automorphisms `id ± i • T_ℂ`.
- `PaperLib.IsMaximalTotallyReal.compatibleSymplecticForm`: the compatible alternating `J`-invariant 2-form `ω_g(v, w) = g'(J v, w)`.
- `PaperLib.TotallyRealLoop.frameMonodromy`, `PaperLib.TotallyRealLoop.IsOrientable`: endpoint real frame monodromy and real orientability of closed loops of maximal totally real subspaces.

**Main results**

- `PaperLib.IsMaximalTotallyReal.complexExtend_injective`, `PaperLib.IsMaximalTotallyReal.complexExtend_comp_conjugation`, `PaperLib.IsMaximalTotallyReal.conjEnd_complexExtend`: injectivity of `complexExtend` and commutation with intrinsic conjugation.
- `PaperLib.TotallyRealGrassmannian.mem_stabilizer_iff_commute_conjugation`, `PaperLib.TotallyRealGrassmannian.mem_stabilizer_iff_conjEnd_eq_self`, `PaperLib.TotallyRealGrassmannian.instNontrivialComplex`: conjugation-commutation stabilizer criteria and nontriviality of the complex totally real Grassmannian.
- `PaperLib.IsMaximalTotallyReal.bijective_id_add_I_smul_and_sub_iff`, `PaperLib.IsMaximalTotallyReal.tfae_isMaximalTotallyReal_graphSubmodule`, `PaperLib.IsMaximalTotallyReal.mutualReflection_graphSubmodule`, `PaperLib.IsMaximalTotallyReal.conjugation_graphSubmodule`, `PaperLib.IsMaximalTotallyReal.maslovPhase_graphSubmodule`, `PaperLib.IsMaximalTotallyReal.maslovPhase_graphSubmodule_eq_det_div_det`: four-way automorphism equivalence, operator Cayley--Souriau formulas, and Cayley Maslov phase.
- `PaperLib.IsMaximalTotallyReal.compatibleSymplecticForm_eq_sub`, `PaperLib.IsMaximalTotallyReal.isAlt_compatibleSymplecticForm`, `PaperLib.IsMaximalTotallyReal.orthogonal_compatibleSymplecticForm`, `PaperLib.IsMaximalTotallyReal.compatibleSymplecticForm_graphSubmodule_eq_zero_iff`: projection-difference formula, alternating property in every characteristic, Lagrangian basepoints, and symmetric-operator graphs.
- `PaperLib.TotallyRealLoop.det_frameMonodromy`, `PaperLib.TotallyRealLoop.isOrientable_iff_even_maslovIndex`, `PaperLib.TotallyRealLoop.not_isOrientable_rotation_span_one`, `PaperLib.TotallyRealLoop.isOrientable_rotationZPow_two_span_one`: loop monodromy determinant sign identity, McDuff--Salamon parity law, and circle-loop witnesses.

**Sources**: [McDuff & Salamon 2017](https://doi.org/10.1093/oso/9780198794899.001.0001), *Introduction to Symplectic Topology*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*


### Graphical Charts and Operator Slope Criteria for Maximal Totally Real Submodules

`PaperLib.LinearAlgebra.Grassmannian.TotallyRealChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TotallyRealChart.lean) · 58 public theorems · 8 definitions · 1,080 lines

Given an `R`-module `E` equipped with an `R`-linear endomorphism `J : E →ₗ[R] E`, a submodule `L₀ ≤ E`, and an `R`-linear endomorphism `T : Module.End R L₀`, the graphical inclusion `PaperLib.Submodule.graphIncl J L₀ T : L₀ →ₗ[R] E` sends `x ↦ (x : E) + J (T x : E)`, with range the graphical submodule `PaperLib.Submodule.graphSubmodule J L₀ T ≤ E`. When `L₀` is maximal totally real (`E = L₀ ⊕ J(L₀)`), `PaperLib.Submodule.graphSubmodule J L₀ T` is unconditionally complementary to the vertical fiber `L₀.map J`. When moreover `J ∘ₗ J = -id`, this establishes an exact bijection `PaperLib.IsMaximalTotallyReal.graphChartEquiv hL₀ hJ` between `Module.End R L₀` and `{L : Submodule R E // IsCompl L (L₀.map J)}` with inverse given by the graphical slope `PaperLib.IsMaximalTotallyReal.graphSlope hL₀`.

**Main definitions**

- `PaperLib.Submodule.graphIncl`: computable graphical inclusion `x ↦ (x : E) + J (T x : E)`.
- `PaperLib.Submodule.graphSubmodule`: computable graphical submodule `range (PaperLib.Submodule.graphIncl J L₀ T)`.
- `PaperLib.IsMaximalTotallyReal.graphSlope`: graphical slope `-P_{L₀} ∘ J ∘ Q_L|_{L₀}` of a submodule `L` complementary to `L₀.map J`.
- `PaperLib.IsMaximalTotallyReal.graphLinearEquiv`: linear equivalence `L₀ ≃ₗ[R] PaperLib.Submodule.graphSubmodule J L₀ T`.
- `PaperLib.IsMaximalTotallyReal.graphChartEquiv`: exact equivalence between `Module.End R L₀` and `{L : Submodule R E // IsCompl L (L₀.map J)}` under `J ∘ₗ J = -id`.
- `PaperLib.IsMaximalTotallyReal.prodLinearEquiv`: direct-sum linear equivalence `(L₀ × L₀) ≃ₗ[R] E` sending `(u, v) ↦ (u : E) + J (v : E)` under `J ∘ₗ J = -id`.
- `PaperLib.IsMaximalTotallyReal.graphDoubledBlock`: the `2 × 2` block endomorphism `(x, y) ↦ (x - T y, T x + y)` on `L₀ × L₀`.
- `PaperLib.prodTopBotSkewSwapSlope`: skew-swap slope on `(M × M) × (M × M)` with `id + T₀² = 0`.

**Main results**

- `PaperLib.IsMaximalTotallyReal.isCompl_graphSubmodule_map`: complementarity of `PaperLib.Submodule.graphSubmodule J L₀ T` and `L₀.map J`.
- `PaperLib.IsMaximalTotallyReal.graphSlope_graphSubmodule`, `PaperLib.IsMaximalTotallyReal.graphSubmodule_graphSlope`: mutual inverse laws for the graphical chart bijection under `J ∘ₗ J = -id`.
- `PaperLib.IsMaximalTotallyReal.graphSubmodule_inf_self`, `PaperLib.IsMaximalTotallyReal.disjoint_graphSubmodule_self_iff`, `PaperLib.IsMaximalTotallyReal.codisjoint_graphSubmodule_self_iff`, `PaperLib.IsMaximalTotallyReal.isCompl_graphSubmodule_self_iff`, `PaperLib.IsMaximalTotallyReal.isCompl_graphSubmodule_self_iff_isUnit`: intersection and transversality of `PaperLib.Submodule.graphSubmodule J L₀ T` with `L₀` via `T`.
- `PaperLib.IsMaximalTotallyReal.isTotallyReal_graphSubmodule_iff`, `PaperLib.IsMaximalTotallyReal.graphSubmodule_sup_map_eq_top_iff`, `PaperLib.IsMaximalTotallyReal.isMaximalTotallyReal_graphSubmodule_iff`, `PaperLib.IsMaximalTotallyReal.isMaximalTotallyReal_graphSubmodule_iff_isUnit`: criteria for total reality, `J`-genericity, and maximal total reality via `1 + T²`.
- `PaperLib.not_isTotallyReal_graphSubmodule_prodTopBotSkewSwapSlope_real`: non-tautology counterexample on `(ℝ × ℝ) × (ℝ × ℝ)` where `PaperLib.Submodule.graphSubmodule J L₀ T₀` is complementary to `L₀.map J` yet `J`-invariant and not totally real.
- `PaperLib.isUnit_one_add_sq_of_posDef_of_isSelfAdjoint`, `PaperLib.IsMaximalTotallyReal.isMaximalTotallyReal_graphSubmodule_of_posDef_of_isSelfAdjoint`, `PaperLib.isMaximalTotallyReal_graphSubmodule_id_skewSwap_real`: positive-definite self-adjoint sufficiency over ordered fields and active maximal totally real witness on `ℝ × ℝ`.

**Sources**: [McDuff & Salamon 1995](https://doi.org/10.1093/oso/9780198511779.001.0001), *Introduction to Symplectic Topology*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Robbin & Salamon 1993](https://doi.org/10.1016/0040-9383(93)90052-w), *The Maslov index for paths*


### Operator Conjugation, Real-Invariance Criteria, and the Relative Souriau Operator

`PaperLib.LinearAlgebra.Grassmannian.TotallyRealConjugation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TotallyRealConjugation.lean) · 64 public theorems · 5 definitions · 836 lines

Building on the intrinsic complex conjugation `PaperLib.IsMaximalTotallyReal.conjugation` from `PaperLib.LinearAlgebra.Grassmannian.TotallyRealReflection`, this module develops:

1. **Operator conjugation, real-invariance criteria, trace, and determinant** (`PaperLib.IsMaximalTotallyReal.conjEnd`, `PaperLib.IsMaximalTotallyReal.conjEndEquiv`, `PaperLib.IsMaximalTotallyReal.conjAut`): conjugating a `ℂ`-linear endomorphism `f` by `σ_L` to `f^{σ_L} = σ_L ∘ f ∘ σ_L`, the characterization `f(L) ⊆ L ↔ f ∘ σ_L = σ_L ∘ f ↔ f^{σ_L} = f`, real restriction of trace `tr_ℂ(f) = tr_ℝ(f|_L)`, complex conjugation of trace and determinant under `conjEnd`, and positive/negative `ℂ`-linear invariance witnesses on `ℂ × ℂ`.
2. **Relative Souriau / mutual reflection operator and Maslov determinant formula** (`PaperLib.IsMaximalTotallyReal.mutualReflection`): the coordinate-free complex-linear automorphism `W(L₀, L₁) = σ_{L₁} ∘ σ_{L₀}`, its groupoid/cocycle calculus, `GL_ℂ(E)`-equivariance `W(A L₀, A L₁) = A ∘ W(L₀, L₁) ∘ A⁻¹`, homogeneous formula `W(L₀, A L₀) = A ∘ (A^{σ_{L₀}})⁻¹`, characterizations of `W(L₀, L₁) = ±id` and pointwise `±1`-fixed vectors in `L₀`, exact `±1`-eigenspace and transversality criteria in arbitrary dimension, the frame-free Maslov phase determinant formula `det_ℂ W(L₀, L₁) = ρ(L₀, L₁)`, and concrete real-line witnesses in `ℂ`.

**Main definitions**

- `PaperLib.IsMaximalTotallyReal.conjEnd`, `PaperLib.IsMaximalTotallyReal.conjEndEquiv`, `PaperLib.IsMaximalTotallyReal.conjAut`: conjugation `f ↦ σ_L ∘ f ∘ σ_L` on `E →ₗ[ℂ] E` and `E ≃ₗ[ℂ] E`.
- `PaperLib.IsMaximalTotallyReal.mutualReflection`: the coordinate-free relative Souriau operator `W(L₀, L₁) = σ_{L₁} ∘ σ_{L₀} : E ≃ₗ[ℂ] E`.

**Main results**

- `PaperLib.IsMaximalTotallyReal.mapsTo_iff_commute_conjugation`, `PaperLib.IsMaximalTotallyReal.mapsTo_iff_conjEnd_eq_self`, `PaperLib.IsMaximalTotallyReal.mapsTo_map_I_of_mapsTo`, `PaperLib.IsMaximalTotallyReal.trace_eq_trace_restrict`, `PaperLib.IsMaximalTotallyReal.trace_conjEnd`, `PaperLib.IsMaximalTotallyReal.det_conjEnd`, `PaperLib.exists_complexEnd_mapsTo_and_not_mapsTo_prod`: real-invariance criteria, trace/det conjugation, and `ℂ × ℂ` invariance witnesses.
- `PaperLib.IsMaximalTotallyReal.conjugation_map_linearEquiv`, `PaperLib.IsMaximalTotallyReal.mutualReflection_map_linearEquiv`, `PaperLib.IsMaximalTotallyReal.mutualReflection_map_self`, `PaperLib.IsMaximalTotallyReal.mutualReflection_eq_refl_iff`, `PaperLib.IsMaximalTotallyReal.toLinearMap_mutualReflection_eq_neg_id_iff`, `PaperLib.IsMaximalTotallyReal.mutualReflection_apply_eq_self_iff_of_mem`, `PaperLib.IsMaximalTotallyReal.mutualReflection_apply_eq_neg_iff_of_mem`: relative Souriau operator and full algebraic calculus.
- `PaperLib.IsMaximalTotallyReal.ker_mutualReflection_sub_id`, `PaperLib.IsMaximalTotallyReal.ker_mutualReflection_add_id`, `PaperLib.IsMaximalTotallyReal.rank_inf_eq_rank_ker_mutualReflection_sub_id`, `PaperLib.IsMaximalTotallyReal.det_mutualReflection`, `PaperLib.maslovPhase_span_one_span_I`, `PaperLib.maslovPhase_span_one_span_one_add_I`: eigenspace transversality, dimension equality, frame-free Maslov phase determinant identity, and concrete real-line witnesses in `ℂ`.

**Sources**: [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Lion & Vergne 1980](https://doi.org/10.1007/978-1-4684-9154-8), *The Weil representation, Maslov index and Theta series*; [McDuff & Salamon 1995](https://doi.org/10.1093/oso/9780198511779.001.0001), *Introduction to Symplectic Topology*; [Arnol'd 1967](https://doi.org/10.1007/bf01075861), *Characteristic class entering in quantization conditions*


### Canonical Quotient Reduction, Division-Ring Excess Bounds, Maximal Extension, and Duals

`PaperLib.LinearAlgebra.Grassmannian.TotallyRealExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TotallyRealExtension.lean) · 28 public theorems · 3 definitions · 672 lines

This module extends `TauCeti.LinearAlgebra.TotallyReal` and `PaperLib.LinearAlgebra.Submodule.CauchyRiemannSubspace` with canonical quotient total-reality reduction over arbitrary rings, Grassmann--Wells excess dimension bounds over division rings when `J|_W` is injective, arbitrary-dimension maximal totally real extensions, real-valued complex dual subspaces with Maslov phase inversion, and an integral rank-`2` separation witness showing that half-rank total reality does not imply maximal total reality over `ℤ`:

1. **Canonical quotient and restriction descent (`PaperLib.Submodule.complexCore`, `PaperLib.Submodule.complexHull`)**: Over a ring `R` with `J ∘ₗ J = -LinearMap.id`, `J` descends to quotients and restricts to `J`-invariant submodules preserving `J² = -id`, and the quotient image `W.map (PaperLib.Submodule.complexCore J W).mkQ` is totally real in `E ⧸ PaperLib.Submodule.complexCore J W` (complementing the subquotient edge reduction `S_J(W) / H_J(W)` in `PaperLib.LinearAlgebra.Submodule.CauchyRiemannEdge`).
2. **Division-ring Grassmann--Wells excess bounds**: Over a division ring `D` on a finite-dimensional `D`-vector space `E` when `J.domRestrict W` is injective (without requiring `J² = -id` or global invertibility of `J`), `finrank D (PaperLib.Submodule.complexCore J W) + finrank D (PaperLib.Submodule.complexHull J W) = 2 * finrank D W` and `2 * finrank D W ≤ finrank D (PaperLib.Submodule.complexCore J W) + finrank D E`, with equality iff `PaperLib.Submodule.IsGenericSubspace J W` (complementing `TauCeti.IsTotallyReal.two_mul_finrank_le` and `TauCeti.IsTotallyReal.isMaximalTotallyReal_iff_two_mul_finrank_eq` from `TauCeti.LinearAlgebra.TotallyReal.Finrank`).
3. **Arbitrary-dimension maximal extension, dual real subspaces, and Maslov phase inversion**: For any `ℂ`-basis `b` of `E`, `Submodule.span ℝ (Set.range b)` is maximal totally real; every totally real subspace `L ⊆ E` extends to a maximal totally real subspace `M ⊆ E` with `M ⊓ (Submodule.span ℂ (L : Set E)).restrictScalars ℝ = L`; for maximal totally real `L ⊆ E`, `PaperLib.Submodule.dualRealSubspace L` is isomorphic via `PaperLib.IsMaximalTotallyReal.dualRealSubspaceEquiv hL` to `Module.Dual ℝ L` and is maximal totally real in `Module.Dual ℂ E`, inverting (and conjugating) `maslovPhase` when `FiniteDimensional ℂ E`.
4. **Integral half-rank separation on `ℤ × ℤ`**: For `(LinearEquiv.skewSwap ℤ ℤ ℤ).toLinearMap`, `ℤ × ℤ` is not totally real, and the diagonal `{(x, x)}` is free of half ambient rank (`finrank = 1`) and totally real yet omits `(1, 0)` from its complex hull (`Even (p.1 + p.2)`) and is not maximal totally real.

**Main definitions**

- `PaperLib.Submodule.dualRealSubspace`: the real-valued dual `ℝ`-subspace `{α ∈ Module.Dual ℂ E | ∀ x ∈ L, (α x).im = 0}`.
- `PaperLib.IsMaximalTotallyReal.dualRealSubspaceEquiv`: canonical `ℝ`-linear isomorphism `PaperLib.Submodule.dualRealSubspace L ≃ₗ[ℝ] Module.Dual ℝ L`.

**Main results**

- `PaperLib.LinearEquiv.skewSwap_toLinearMap_comp_self`: over any ring `R`, `LinearEquiv.skewSwap R E E` satisfies `skewSwap ∘ₗ skewSwap = -LinearMap.id`.
- `PaperLib.Submodule.mapQ_comp_self_eq_neg_id`, `PaperLib.LinearMap.restrict_comp_self_eq_neg_id`, `PaperLib.LinearMap.injective_of_comp_self_eq_neg_id`, `PaperLib.Submodule.isTotallyReal_map_mkQ_complexCore`, `PaperLib.Submodule.restrict_complexHull_comp_self_eq_neg_id`: quotient/restriction descent and ambient quotient total-reality reduction under `J ∘ₗ J = -LinearMap.id`.
- `PaperLib.Submodule.finrank_complexCore_add_finrank_complexHull`, `PaperLib.Submodule.two_mul_finrank_le_finrank_complexCore_add_finrank`, `PaperLib.Submodule.two_mul_finrank_eq_finrank_complexCore_add_finrank_iff`: division-ring Grassmann--Wells dimension identities and equality characterizations under `Function.Injective (J.domRestrict W)`.
- `PaperLib.Module.Basis.isMaximalTotallyReal_span_real`, `PaperLib.IsTotallyReal.exists_isMaximalTotallyReal_le`, `PaperLib.IsMaximalTotallyReal.isMaximalTotallyReal_dualRealSubspace`, `PaperLib.IsMaximalTotallyReal.maslovPhase_dualRealSubspace`, `PaperLib.IsMaximalTotallyReal.maslovPhase_dualRealSubspace_eq_conj`: real spans of complex bases, arbitrary-dimension maximal totally real extensions, real-valued dual subspaces, and dual Maslov phase inversion.
- `PaperLib.Submodule.not_isTotallyReal_top_skewSwap_int`, `PaperLib.Submodule.free_range_diag_int`, `PaperLib.Submodule.finrank_range_diag_int`, `PaperLib.Submodule.two_mul_finrank_range_diag_int_eq`, `PaperLib.Submodule.isTotallyReal_range_diag_skewSwap_int`, `PaperLib.Submodule.mem_complexHull_range_diag_skewSwap_int_iff`, `PaperLib.Submodule.one_zero_notMem_complexHull_range_diag_skewSwap_int`, `PaperLib.Submodule.not_isMaximalTotallyReal_range_diag_skewSwap_int`: integral half-rank separation witness on `ℤ × ℤ`.

**Sources**: [Wells 2008](https://doi.org/10.1007/978-0-387-73892-5), *Differential Analysis on Complex Manifolds*; [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*; [Arnol'd 1967](https://doi.org/10.1007/bf01075861), *Characteristic class entering in quantization conditions*


### Antilinear Transport, Totally Real Reflections, and Intrinsic Conjugation

`PaperLib.LinearAlgebra.Grassmannian.TotallyRealReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Grassmannian/TotallyRealReflection.lean) · 92 public theorems · 9 definitions · 1,003 lines

This module develops antilinear transport of totally real submodules, `J`-anti-commuting linear involutions and their `±1`-eigenspaces, canonical algebraic `J`-reflections across maximal totally real submodules over arbitrary rings and their exact bijection away from characteristic `2`, and the intrinsic conjugate-linear involution associated to a maximal totally real subspace of a complex vector space (with antilinear Maslov phase conjugation).

**Main definitions**

- `PaperLib.IsAntiCommutingInvolution`: predicate `τ ∘ₗ τ = id ∧ τ ∘ₗ J = -(J ∘ₗ τ)` for `J`-anti-commuting linear involutions.
- `PaperLib.negEigenspace`: the `-1`-eigenspace `ker (τ + id)` of an `R`-linear endomorphism `τ` (pairing with `LinearMap.fixedSubmodule τ` for the `+1`-eigenspace).
- `PaperLib.IsMaximalTotallyReal.reflection`, `PaperLib.IsMaximalTotallyReal.reflectionEquiv`: canonical algebraic `J`-reflection `2 P_L - id` across a maximal totally real submodule `L` over an arbitrary ring `R`.
- `PaperLib.maximalTotallyRealEquivReflection`: bijection between maximal totally real submodules and `J`-anti-commuting linear involutions when `[Ring R] [Invertible (2 : R)]`.
- `PaperLib.IsMaximalTotallyReal.conjugation`, `PaperLib.IsMaximalTotallyReal.conjugationEquiv`: intrinsic presentation-free conjugate-linear involution `σ_L` attached to a maximal totally real subspace `L` of a complex vector space.
- `PaperLib.maximalTotallyRealEquivConjugation`: bijection between maximal totally real `ℝ`-subspaces of a complex vector space and conjugate-linear involutions.

**Main results**

- `PaperLib.IsTotallyReal.map_of_antilinear`, `PaperLib.IsMaximalTotallyReal.map_of_antilinear`, `PaperLib.LinearEquiv.isMaximalTotallyReal_map_iff_of_antilinear`: antilinear transport.
- `PaperLib.IsMaximalTotallyReal.isAntiCommutingInvolution_reflection`, `PaperLib.IsMaximalTotallyReal.eq_reflection_of_antiComm_of_mem`, `PaperLib.IsMaximalTotallyReal.fixedSubmodule_reflection`, `PaperLib.IsMaximalTotallyReal.negEigenspace_reflection`, `PaperLib.IsAntiCommutingInvolution.isCompl_fixedSubmodule_negEigenspace`, `PaperLib.IsAntiCommutingInvolution.isMaximalTotallyReal_fixedSubmodule`: algebraic `J`-reflection properties and eigenspace bijection away from characteristic `2`, together with `ℤ × ℤ` and `ZMod 2 × ZMod 2` sharpness witnesses.
- `PaperLib.isTotallyReal_realPoints`, `PaperLib.isMaximalTotallyReal_realPoints`, `PaperLib.IsMaximalTotallyReal.realPoints_conjugation`, `PaperLib.IsMaximalTotallyReal.conjugation_unique`, `PaperLib.IsMaximalTotallyReal.map_semilinearEquiv`, `PaperLib.IsMaximalTotallyReal.conjugation_map_semilinearEquiv`, `PaperLib.IsMaximalTotallyReal.maslovPhase_map_semilinearEquiv`: intrinsic complex conjugation, bijection with conjugate-linear involutions, and antilinear Maslov phase conjugation.

**Sources**: [McDuff & Salamon 1995](https://doi.org/10.1093/oso/9780198511779.001.0001), *Introduction to Symplectic Topology*; [de Gosson 2006](https://doi.org/10.1007/3-7643-7575-2), *Symplectic Geometry and Quantum Mechanics*


