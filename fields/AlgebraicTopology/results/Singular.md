# Singular

Area `PaperLib.AlgebraicTopology.Singular` of DeepMind's PaperLib: 37 modules, 936 public theorems, 331 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompactSupport/EulerChar` | 14 | Compactly supported Euler characteristic |
| `CompactSupport/FirstCoordStratum` | 10 | First-coordinate stratification of symmetric powers `Sym (ℝ × Y) j` |
| `CompactSupport/Macdonald` | 2 | Macdonald's formula for compactly supported Euler characteristics of symmetric powers |
| `CompactSupport/Semialgebraic` | 28 | Locally closed semialgebraic spaces and compactly supported Euler characteristic |
| `CompactSupport/SimplicialComplement` | 17 | Compactly supported cohomology of complements of subcomplexes |
| `CompactSupport/SymmetricPower` | 14 | Symmetric powers of locally closed semialgebraic spaces and scissor series |
| `CoveringVolume/LocalTransfer` | 1 | Local Excision Identification of the Singular Covering Transfer |
| `CoveringVolume/Multiplicity` | 8 | Proper Mapping-Degree Inequality and Covering Multiplicativity of Simplicial Volume |
| `CoveringVolume/Pullback` | 5 | Pullback and Open-Cover Gluing of Homological Orientations |
| `DiscreteCubicalHomology/Basic` | 75 | Graph Maps, Singular Cubes, Degeneracy, and Hyperoctahedral Symmetry |
| `DiscreteCubicalHomology/Homology` | 68 | Cubical Chains, Boundaries, and Homology |
| `ExcisiveMayerVietoris` | 15 | Excisive Small-Chain Approximation and Excisive Mayer–Vietoris Sequences |
| `FiltrationMorse/Basic` | 46 | Morse Polynomial Dominance and Truncated Singular Poincaré Polynomials |
| `FiltrationMorse/Filtration` | 25 | Strong Morse Polynomial Inequalities and Lacunary Equality for Filtrations |
| `FiltrationMorse/Witnesses` | 16 | Concrete Witnesses for Strong Morse Inequalities and Lacunary Equality |
| `HomologySeminorm` | 20 | Singular Homology $\ell^1$-Seminorm, Degree-Zero Evaluation, and Covering Transfer |
| `LocallyFiniteSingular` | 13 | Locally Finite Singular Chains and Homology |
| `LocallySymmetricVolume` | 12 | Simplicial Volume of Closed Locally Symmetric Spaces of Non-Compact Type |
| `ManifoldTopHomology/Basic` | 17 | Top Singular Homology of Topological and Smooth Manifolds |
| `ManifoldTopHomology/ModTwo` | 11 | Mod-Two Top Singular Homology and Vanishing on Proper Open Subsets |
| `ModTwoDegree` | 34 | Mod-Two Fundamental Class and Mod-Two Topological Degree of Closed Manifolds |
| `PontryaginAlgebra/Basic` | 30 | Graded Pontryagin Homology Structure and Unitality |
| `PontryaginAlgebra/Discrete` | 13 | Discrete Monoid Pontryagin Algebras and Separation Witnesses |
| `PontryaginAlgebra/Exterior` | 39 | Pontryagin Algebra API, Koszul Commutativity, and Torus Exterior Isomorphism |
| `SimplicialVolume` | 13 | Exact Simplicial Volume Evaluations: $0$-Manifolds, Spheres, and Tori |
| `SingularHomology/MooreSpace` | 42 | Moore Complexes, Cohomology Duals, and Non-Naturality of Universal Coefficient Splittings |
| `SingularHomology/RelativeUniversalCoefficient` | 34 | The Universal Coefficient Theorem for Relative Singular Homology |
| `SteenrodHomology` | 18 | Regular Maps, Regular Cycles, and Steenrod Homology |
| `SteenrodHomology/LimitDuality` | 61 | Module Inverse Limits, Hom–Colimit Duality, and Exact Diagram Chasing |
| `SteenrodHomologyMaps` | 18 | Regular Homology Invariance and Reductions for Steenrod Homology |
| `SubcomplexSmallChains` | 13 | Small Chains for Affinely Stable Subcomplexes |
| `Transfer` | 55 | Singular Homology Transfer, Maschke Splitting, and Quotient Covering Invariants |
| `WangSequence/Betti` | 32 | Wang Short Exact Splitting, Betti Numbers, and Euler Characteristic |
| `WangSequence/Cohomology` | 20 | Cohomological Wang Sequence, Bijectivity, and Sharpness for Mapping Tori |
| `WangSequence/MappingCone` | 2 | Wang Chain Mapping-Cone Quasi-Isomorphism |
| `WangSequence/MappingTorusWang` | 58 | Wang Sequence, Monodromy Fixed-Coinvariant Exact Bridge, and JSJ Torus Bundles |
| `WangSequence/Symmetry` | 37 | Conjugacy Symmetries and Surface Witnesses for Mapping Tori |

### Compactly supported Euler characteristic

`PaperLib.AlgebraicTopology.Singular.CompactSupport.EulerChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CompactSupport/EulerChar.lean) · 14 public theorems · 9 definitions · 740 lines

This file defines cohomological tameness (`PaperLib.TopCat.IsCohomologicallyTame`) and the compactly supported Euler characteristic (`PaperLib.TopCat.compactSupportEulerChar`) using rational singular cohomology with compact supports `H^k_c(X; ℚ)` (`TopCat.compactSupportCohomology`).

**Main definitions**

- `PaperLib.TopCat.IsCohomologicallyTame`: predicate asserting that `H^k_c(X; ℚ)` is finite-dimensional in every degree and eventually zero.
- `PaperLib.TopCat.compactSupportEulerChar`: alternating sum of rational compactly supported Betti numbers.
- `PaperLib.Homeomorph.compactSupportCohomologyIso`: isomorphism on compactly supported cohomology induced by a homeomorphism.
- `PaperLib.TopCat.compactSupportCohomologySumEquiv`: product decomposition of compactly supported cohomology on disjoint unions `X ⊕ Y`.

**Main results**

- `PaperLib.TopCat.isCohomologicallyTame_def` and `PaperLib.TopCat.compactSupportEulerChar_def`: unfolding lemmas.
- `PaperLib.TopCat.isCohomologicallyTame_of_isEmpty`, `PaperLib.TopCat.compactSupportEulerChar_of_isEmpty`, `PaperLib.TopCat.isCohomologicallyTame_of_unique`, `PaperLib.TopCat.compactSupportEulerChar_of_unique`: base cases for empty and one-point spaces.
- `PaperLib.Homeomorph.isCohomologicallyTame_iff` and `PaperLib.Homeomorph.compactSupportEulerChar_eq`: invariance under homeomorphisms.
- `PaperLib.TopCat.isCohomologicallyTame_of_compactSpace_of_finiteCWType` and `PaperLib.TopCat.compactSupportEulerChar_eq_eulerChar`: comparison with `TauCeti.eulerChar` on compact spaces of finite CW type.
- `PaperLib.TopCat.compactSupportCohomologySumEquiv_apply`, `PaperLib.TopCat.IsCohomologicallyTame.sum`, and `PaperLib.TopCat.compactSupportEulerChar_sum`: additivity for disjoint unions `X ⊕ Y`.
- `PaperLib.TopCat.compactSupportEulerChar_prod_of_compactSpace`: multiplicativity on compact spaces of finite CW type.

**Sources**: [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*; Hatcher 2002, *Algebraic topology*


### First-coordinate stratification of symmetric powers `Sym (ℝ × Y) j`

`PaperLib.AlgebraicTopology.Singular.CompactSupport.FirstCoordStratum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CompactSupport/FirstCoordStratum.lean) · 10 public theorems · 9 definitions · 1,151 lines

This module constructs the stratification of `Sym (ℝ × Y) j` by the number `k` of distinct first coordinates (`PaperLib.TopCat.fstCardFilter Y j k`) and proves that each stratum difference `fstCardFilter Y j (r + 1) \ fstCardFilter Y j r` decomposes as the disjoint union over compositions `m : PaperLib.TopCat.SymComp j (r + 1)` of products `{t : Fin (r + 1) → ℝ // StrictMono t} × (∀ i : Fin (r + 1), Sym Y (m.val i))`, yielding the stratum compactly supported Euler characteristic formula.

**Main definitions**

- `PaperLib.TopCat.SymComp`: positive compositions of `j` into `k` parts.
- `PaperLib.TopCat.strictMonoFinHomeomorph`: homeomorphism from strictly increasing `(r + 1)`-tuples of real numbers to `Fin (r + 1) → ℝ` via consecutive logarithmic differences.
- `PaperLib.TopCat.fstCardFilter`: closed filtration of `Sym (ℝ × Y) j` by distinct first-coordinate count.

**Main results**

- `PaperLib.TopCat.strictMonoFinHomeomorph_apply`: evaluation formula for `PaperLib.TopCat.strictMonoFinHomeomorph`.
- `PaperLib.TopCat.isClosed_fstCardFilter`, `PaperLib.TopCat.fstCardFilter_zero`, `PaperLib.TopCat.fstCardFilter_self`, `PaperLib.TopCat.fstCardFilter_mono`: closedness and endpoint properties of the first-coordinate filtration.
- `PaperLib.TopCat.isLocallyClosedSemialgebraic_pi_sym`, `PaperLib.TopCat.compactSupportEulerChar_pi_sym`: semialgebraicity and Euler characteristic of finite products of symmetric powers.
- `PaperLib.TopCat.compactSupportEulerChar_sdiff_fstCardFilter`: `χ_c(fstCardFilter Y j (r + 1) \ fstCardFilter Y j r)` as a signed sum over `SymComp j (r + 1)`.

**Sources**: [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincaré polynomial of a symmetric product*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and o-Minimal Structures*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*


### Macdonald's formula for compactly supported Euler characteristics of symmetric powers

`PaperLib.AlgebraicTopology.Singular.CompactSupport.Macdonald` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CompactSupport/Macdonald.lean) · 2 public theorems · 0 definitions · 518 lines

For every locally closed semialgebraic space `X` (`PaperLib.TopCat.IsLocallyClosedSemialgebraic X`), this module proves **Macdonald's formula** for the compactly supported Euler characteristics of its symmetric powers `Sym X m`, combining the product relation `symEulerSeries Y * symEulerSeries (ℝ × Y) = 1` from `PaperLib.AlgebraicTopology.Singular.CompactSupport.FirstCoordStratum` with triangulation (`PaperLib.TopCat.powerSeries_sym_of_pi_real`).

**Main results**

- `PaperLib.TopCat.powerSeries_compactSupportEulerChar_sym`: `symEulerSeries X = PowerSeries.invOneSubPowBinomial (compactSupportEulerChar X)` in `ℤ⟦X⟧`.
- `PaperLib.TopCat.compactSupportEulerChar_sym`: `compactSupportEulerChar (Sym X m) = Ring.multichoose (compactSupportEulerChar X) m`.

**Sources**: [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincaré polynomial of a symmetric product*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and o-Minimal Structures*


### Locally closed semialgebraic spaces and compactly supported Euler characteristic

`PaperLib.AlgebraicTopology.Singular.CompactSupport.Semialgebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CompactSupport/Semialgebraic.lean) · 28 public theorems · 14 definitions · 1,368 lines

A topological space `X` is **locally closed semialgebraic** (`PaperLib.TopCat.IsLocallyClosedSemialgebraic X`) if it is homeomorphic to a difference `S \ T` of a compact semialgebraic subset `S ⊆ (Fin n → ℝ)` and a closed semialgebraic subset `T ⊆ S`.

**Main definitions**

- `PaperLib.TopCat.IsLocallyClosedSemialgebraic`: predicate asserting `X ≃ₜ ↥(S \ T)` for compact semialgebraic `S ⊆ (Fin n → ℝ)` and closed semialgebraic `T ⊆ S`.

**Main results**

- `PaperLib.TopCat.isLocallyClosedSemialgebraic_def`, `PaperLib.Homeomorph.isLocallyClosedSemialgebraic_iff`, `PaperLib.TopCat.IsLocallyClosedSemialgebraic.of_homeomorph`, `PaperLib.TopCat.IsLocallyClosedSemialgebraic.t2Space`, `PaperLib.TopCat.IsLocallyClosedSemialgebraic.finiteCWType`: definition, homeomorphism invariance, Hausdorff property, and finite CW type in the compact case.
- `PaperLib.TopCat.IsLocallyClosedSemialgebraic.isCohomologicallyTame`: every locally closed semialgebraic space is cohomologically tame.
- `PaperLib.TopCat.compactSupportEulerChar_diff_eq_add` and `PaperLib.TopCat.compactSupportEulerChar_eq_add_of_isClosed_semialgebraic`: scissor additivity.
- `PaperLib.TopCat.IsLocallyClosedSemialgebraic.sum`, `PaperLib.TopCat.compactSupportEulerChar_sum_of_isLocallyClosedSemialgebraic`, `PaperLib.TopCat.IsLocallyClosedSemialgebraic.prod`, and `PaperLib.TopCat.IsLocallyClosedSemialgebraic.compactSupportEulerChar_prod`: closure under sums and products and additivity/multiplicativity of `χ_c`.
- `PaperLib.TopCat.isLocallyClosedSemialgebraic_real`, `PaperLib.TopCat.compactSupportEulerChar_real`, `PaperLib.TopCat.isLocallyClosedSemialgebraic_complex`, `PaperLib.TopCat.compactSupportEulerChar_complex`, `PaperLib.TopCat.isLocallyClosedSemialgebraic_pi_real`, `PaperLib.TopCat.compactSupportEulerChar_pi_real`, `PaperLib.TopCat.isLocallyClosedSemialgebraic_pi_complex`, `PaperLib.TopCat.compactSupportEulerChar_pi_complex`, `PaperLib.TopCat.isLocallyClosedSemialgebraic_projectivization_real`, `PaperLib.TopCat.compactSupportEulerChar_projectivization_real`, `PaperLib.TopCat.isLocallyClosedSemialgebraic_projectivization_complex`, `PaperLib.TopCat.compactSupportEulerChar_projectivization_complex`: affine and projective spaces.

**Sources**: [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and o-Minimal Structures*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties*


### Compactly supported cohomology of complements of subcomplexes

`PaperLib.AlgebraicTopology.Singular.CompactSupport.SimplicialComplement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CompactSupport/SimplicialComplement.lean) · 17 public theorems · 13 definitions · 1,089 lines

Let `K : AbstractSimplicialComplex ι` have finitely many faces and let `P : PreAbstractSimplicialComplex ι` be a precomplex (for instance, a subcomplex of `K`). The polyhedron `A := {y : Realization K | y.1.support ∈ P}` is closed in the compact Hausdorff realization `Realization K`, so its complement `U := {y : Realization K | y.1.support ∉ P}` is open.

**Main definitions**

- `PaperLib.AbstractSimplicialComplex.complementInclusion`: the open inclusion of the complement `{y : Realization K | y.1.support ∉ P}` into `Realization K`.
- `PaperLib.AbstractSimplicialComplex.compactSupportCohomologyComplementMap` and `PaperLib.AbstractSimplicialComplex.compactSupportCohomologyComplementIso`: canonical comparison morphism and isomorphism `Hⁿ_c(U) ≅ Hⁿ(Realization K, A)`.

**Main results**

- `PaperLib.AbstractSimplicialComplex.isClosed_setOf_support_mem_realization` and `PaperLib.AbstractSimplicialComplex.isOpen_setOf_support_notMem_realization`: closedness of the subpolyhedron and openness of its complement.
- `PaperLib.AbstractSimplicialComplex.isIso_compactSupportCohomologyComplementMap`: the comparison morphism `Hⁿ_c(U) ⟶ Hⁿ(Realization K, A)` is an isomorphism when `K` has finitely many faces.
- `PaperLib.AbstractSimplicialComplex.finite_compactSupportCohomology_complement`, `PaperLib.AbstractSimplicialComplex.eventually_isZero_compactSupportCohomology_complement`, and `PaperLib.AbstractSimplicialComplex.finsum_finrank_compactSupportCohomology_complement`: finiteness, high-degree vanishing, and Euler--Poincaré formula over a field.
- `PaperLib.AbstractSimplicialComplex.finsum_face_notMem_eq_add_of_le`, `PaperLib.AbstractSimplicialComplex.finite_compactSupportCohomology_diff`, `PaperLib.AbstractSimplicialComplex.eventually_isZero_compactSupportCohomology_diff`, `PaperLib.AbstractSimplicialComplex.finsum_finrank_compactSupportCohomology_diff`, and `PaperLib.AbstractSimplicialComplex.finsum_finrank_compactSupportCohomology_compl_eq_add_of_le`: locally closed stratum finiteness, vanishing, Euler--Poincaré formula, and scissor additivity for nested precomplexes `Q ≤ P`.

**Sources**: [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Iversen 1986](https://doi.org/10.1007/978-3-642-82783-9), *Cohomology of Sheaves*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; Hatcher 2002, *Algebraic topology*


### Symmetric powers of locally closed semialgebraic spaces and scissor series

`PaperLib.AlgebraicTopology.Singular.CompactSupport.SymmetricPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CompactSupport/SymmetricPower.lean) · 14 public theorems · 12 definitions · 1,421 lines

For every locally closed semialgebraic space `X` and `m : ℕ`, the `m`-th symmetric power `Sym X m` is locally closed semialgebraic (`PaperLib.TopCat.IsLocallyClosedSemialgebraic.sym`), hence cohomologically tame (`PaperLib.TopCat.IsLocallyClosedSemialgebraic.isCohomologicallyTame_sym`).

**Main definitions**

- `PaperLib.Homeomorph.symCongr`: functorial action of homeomorphisms on symmetric powers.
- `PaperLib.TopCat.symEulerSeries`: formal generating series `∑ m, χ_c(Sym X m) X^m` in `ℤ⟦X⟧`.

**Main results**

- `PaperLib.Homeomorph.symCongr_apply`, `PaperLib.Homeomorph.symCongr_symm_apply`: evaluation identities for the functorial action of homeomorphisms on symmetric powers.
- `PaperLib.TopCat.symModel`: orbit-quotient semialgebraic model for `Sym ↥(S \ T) m`.
- `PaperLib.TopCat.IsLocallyClosedSemialgebraic.sym`: closure of locally closed semialgebraic spaces under symmetric powers `Sym X m`.
- `PaperLib.TopCat.IsLocallyClosedSemialgebraic.isCohomologicallyTame_sym`: cohomological tameness of `Sym X m`.
- `PaperLib.TopCat.coeff_symEulerSeries`, `PaperLib.TopCat.compactSupportEulerChar_sym_zero`, `PaperLib.TopCat.powerSeries_sym_of_isEmpty`: coefficients and base cases of `PaperLib.TopCat.symEulerSeries`.
- `PaperLib.TopCat.compactSupportEulerChar_sdiff_of_isClosed_semialgebraic`: scissor additivity for nested closed semialgebraic subsets.
- `PaperLib.TopCat.powerSeries_sym_eq_mul_of_isClosed_semialgebraic`, `PaperLib.TopCat.powerSeries_sym_of_isClosed_and_compl`, `PaperLib.TopCat.powerSeries_sym_compl_of_isClosed`, `PaperLib.TopCat.powerSeries_sym_isClosed_of_compl`: closed–open scissor convolution for symmetric powers.
- `PaperLib.TopCat.powerSeries_sym_of_pi_real`: triangulation reduction to Euclidean spaces `Fin d → ℝ`.

**Sources**: [Macdonald 1962](https://doi.org/10.1017/s0305004100040573), *The Poincaré polynomial of a symmetric product*; [Bochnak, Coste & Roy 1998](https://doi.org/10.1007/978-3-662-03718-8), *Real Algebraic Geometry*; [Dold & Thom 1958](https://doi.org/10.2307/1970005), *Quasifaserungen und unendliche symmetrische Produkte*; [van den Dries 1998](https://doi.org/10.1017/cbo9780511525919), *Tame Topology and o-Minimal Structures*


### Local Excision Identification of the Singular Covering Transfer

`PaperLib.AlgebraicTopology.Singular.CoveringVolume.LocalTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CoveringVolume/LocalTransfer.lean) · 1 public theorems · 0 definitions · 739 lines

This file establishes the local excision identity for the singular homology transfer of a finite-fiber covering map $p \colon M \to N$ between $T_1$ topological spaces: at every point $x \in M$, there exists an evenly covered open sheet $U \ni x$ mapped by $p$ as an open embedding into $N$ such that restricting $\tau_{p, n}(\gamma)$ to the local homology group $H_n(M, M \setminus \{x\}; \mathbb{Z})$ equals the excision pushforward of $(p|_U)_*^{-1}(\gamma|_{p(x)})$.

**Main declarations**

- `TauCeti.HomologicalOrientation.exists_open_transfer_singularHomologyπ_eq`: local excision identification of the singular homology transfer at a point along a finite-fiber covering map.

**Literature-linked results**

- *theorem, close match* — Local excision identification of the finite-sheeted covering singular homology transfer at a point. (1 declaration; Gromov 1982)

**Sources**: [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Proper Mapping-Degree Inequality and Covering Multiplicativity of Simplicial Volume

`PaperLib.AlgebraicTopology.Singular.CoveringVolume.Multiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CoveringVolume/Multiplicity.lean) · 8 public theorems · 0 definitions · 271 lines

This file establishes Gromov's mapping-degree inequality, bounded-degree rigidity, fundamental-class transfer identities, and finite-sheeted covering multiplicativity for the simplicial volume of compact Hausdorff oriented topological manifolds without boundary:

1. **Proper mapping-degree inequality and bounded-degree rigidity**: for compact Hausdorff oriented $n$-manifolds $(M, o)$ and $(N, o')$ with $N$ connected and any continuous map $f \colon M \to N$, $|\mathrm{deg}_{o, o'}(f)| \cdot \|N\| \le \|M\|$. Consequently, if $M$ is connected and $\|M\| > 0$, then $|\mathrm{deg}_{o, o}(f)| \le 1$ for every continuous self-map $f \colon M \to M$, and contrapositively any self-map with $|\mathrm{deg}_{o, o}(f)| > 1$ forces $\|M\| = 0$.
2. **Fundamental-class transfer**: for a finite-fiber covering map $p \colon M \to N$ between compact Hausdorff oriented $n$-manifolds with local index $+1$ everywhere, the singular homology transfer sends $[N]_{\mathbb{Z}} \mapsto [M]_{\mathbb{Z}}$ and $[N]_{\mathbb{R}} \mapsto [M]_{\mathbb{R}}$.
3. **Finite-sheeted covering multiplicativity**: for any $d$-sheeted covering map $p \colon M \to N$ between compact Hausdorff oriented $n$-manifolds with local index $+1$ everywhere, $\|M\| = d \cdot \|N\|$ for all $d \in \mathbb{N}$. When $M$ is connected, $\|M\| = d \cdot \|N\|$ holds for any $d$-sheeted covering map and any orientations $o, o'$.

**Main declarations**

- `TauCeti.HomologicalOrientation.abs_degree_mul_simplicialVolume_le`: proper mapping-degree inequality $|\mathrm{deg}_{o, o'}(f)| \cdot \|N\| \le \|M\|$.
- `TauCeti.HomologicalOrientation.abs_degree_le_one_of_simplicialVolume_pos`, `TauCeti.HomologicalOrientation.simplicialVolume_eq_zero_of_one_lt_abs_degree`, and `TauCeti.HomologicalOrientation.simplicialVolume_eq_zero_of_exists_one_lt_abs_degree`: bounded-degree rigidity and vanishing under self-maps of absolute degree $> 1$.
- `TauCeti.HomologicalOrientation.homologyMap_singularTransfer_fundamentalClass` and `TauCeti.HomologicalOrientation.homologyMap_singularTransfer_realFundamentalClass`: integral and real fundamental-class transfer identities $\tau_{p, n}([N]) = [M]$.
- `TauCeti.HomologicalOrientation.simplicialVolume_eq_mul_of_localIndex_eq_one` and `TauCeti.HomologicalOrientation.simplicialVolume_eq_mul_of_isCoveringMap`: multiplicativity of simplicial volume under $d$-sheeted coverings.

**Literature-linked results**

- *theorem, exact match* — Gromov's mapping-degree inequality |deg(f)| * ||N|| &lt;= ||M||, self-map degree rigidity, and finite-sheeted covering multiplicativity ||M|| = d ||N||. (7 declarations; Gromov 1982)

**Sources**: [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Pullback and Open-Cover Gluing of Homological Orientations

`PaperLib.AlgebraicTopology.Singular.CoveringVolume.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/CoveringVolume/Pullback.lean) · 5 public theorems · 3 definitions · 422 lines

This file develops local homology transport along open embeddings between Hausdorff topological manifolds modeled on distinct equal-dimensional real normed spaces, open-cover gluing of homological orientations, and orientation pullback along open embeddings and local homeomorphisms:

1. **Equal-dimension local homology transport**: any open embedding $j \colon M \to N$ between Hausdorff topological manifolds modeled on finite-dimensional real normed spaces $E$ and $F$ with $\dim_{\mathbb{R}} E = \dim_{\mathbb{R}} F$ intertwines local homology transport along paths (`TauCeti.localHomologyTransport_comp_localHomologyIsoOfIsOpenEmbedding_hom_of_finrank_eq`).
2. **Open-cover gluing**: `TauCeti.HomologicalOrientation.ofOpenCover` glues a family of homological orientations over an open cover agreeing with a pointwise local-orientation assignment via fundamental-groupoid generation.
3. **Orientation pullback and unit local index**: `comapOfIsOpenEmbedding` and `comapOfIsLocalHomeomorph` pull back homological orientations along open embeddings and local homeomorphisms between equal-dimensional Hausdorff manifolds, realizing local index $+1$ everywhere (`localIndex_comapOfIsLocalHomeomorph`).

**Main declarations**

- `TauCeti.localHomologyTransport_comp_localHomologyIsoOfIsOpenEmbedding_hom_of_finrank_eq`: naturality of local homology transport along an open embedding between manifolds of equal dimension.
- `TauCeti.HomologicalOrientation.ofOpenCover` and `TauCeti.HomologicalOrientation.ofOpenCover_apply`: gluing of homological orientations over an open cover.
- `TauCeti.HomologicalOrientation.comapOfIsOpenEmbedding` and `TauCeti.HomologicalOrientation.comapOfIsOpenEmbedding_apply`: orientation pullback along an open embedding between equal-dimensional Hausdorff manifolds.
- `TauCeti.HomologicalOrientation.comapOfIsLocalHomeomorph`, `TauCeti.HomologicalOrientation.comapOfIsLocalHomeomorph_apply_of_isOpenEmbedding`, and `TauCeti.HomologicalOrientation.localIndex_comapOfIsLocalHomeomorph`: orientation pullback along a local homeomorphism and verification that the local index equals $+1$ at every point.

**Literature-linked results**

- *theorem, exact match* — Naturality of local homology transport along open embeddings and unit local index of pulled-back orientations. (2 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*


### Graph Maps, Singular Cubes, Degeneracy, and Hyperoctahedral Symmetry

`PaperLib.AlgebraicTopology.Singular.DiscreteCubicalHomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/DiscreteCubicalHomology/Basic.lean) · 75 public theorems · 15 definitions · 798 lines

This module develops foundational infrastructure for discrete cubical homology on simple graphs:

1. **Non-expansive graph maps (`PaperLib.SimpleGraph.GraphMap`)**: vertex maps collapsing or preserving edges (`H.Adj (f u) (f v) ∨ f u = f v`), with `DFunLike`, identity, composition, constant maps, embedding of `SimpleGraph.Hom`, finiteness, and decidable equality.
2. **Singular cubes and faces (`PaperLib.SimpleGraph.SingularCube`)**: graph maps from the $d$-dimensional hypercube graph $Q_d = \mathrm{hypercubeGraph}\,d$, cubical face embeddings `cubeFaceHom` and face operators `SingularCube.face` satisfying the cubical face-commutation identity `face_face_of_le`, and support predicates `IsSupportedBy`.
3. **Cubical degeneracy (`PaperLib.SimpleGraph.SingularCube.IsDegenerate`)**: coordinate-independence degeneracy, decidability, zero-dimensional nondegeneracy, characterization in terms of coinciding opposite faces, preservation under non-collapsing faces and postcomposition, and nondegeneracy of injective cubes.
4. **Hyperoctahedral cube symmetries (`PaperLib.SignedPerm`)**: the left `MulAction` of `SignedPerm d` on `Fin d → Bool`, hypercube graph automorphisms `toHypercubeIso`, induced left action on `SingularCube G d` preserving support and degeneracy, the signed-permutation determinant sign homomorphism `detSign`, and canonical generators `axisFlip`, `coordSwap`, and `quarterTurn`.

**Main definitions**

- `PaperLib.SimpleGraph.GraphMap`, `PaperLib.SimpleGraph.GraphMap.id`, `PaperLib.SimpleGraph.GraphMap.comp`, `PaperLib.SimpleGraph.GraphMap.const`, `PaperLib.SimpleGraph.GraphMap.ofHom`.
- `PaperLib.SimpleGraph.cubeFaceHom`, `PaperLib.SimpleGraph.SingularCube`, `PaperLib.SimpleGraph.SingularCube.face`, `PaperLib.SimpleGraph.SingularCube.IsSupportedBy`, `PaperLib.SimpleGraph.SingularCube.IsDegenerate`.
- `PaperLib.SignedPerm.instMulActionBool`, `PaperLib.SignedPerm.toHypercubeIso`, `PaperLib.SignedPerm.instMulActionSingularCube`, `PaperLib.SignedPerm.detSign`, `PaperLib.SignedPerm.axisFlip`, `PaperLib.SignedPerm.coordSwap`, `PaperLib.SignedPerm.quarterTurn`.

**Main results**

- `PaperLib.SimpleGraph.GraphMap.map_adj_or_eq`, `PaperLib.SimpleGraph.GraphMap.map_refl_adj`, `PaperLib.SimpleGraph.GraphMap.comp_face`, `PaperLib.SimpleGraph.SingularCube.face_face_of_le`, `PaperLib.SimpleGraph.SingularCube.range_face_subset`, `PaperLib.SimpleGraph.SingularCube.IsSupportedBy.injective_of_equiv`.
- `PaperLib.SimpleGraph.SingularCube.not_isDegenerate_zero`, `PaperLib.SimpleGraph.SingularCube.isDegenerate_succ_iff_exists_face_eq`, `PaperLib.SimpleGraph.SingularCube.IsDegenerate.face`, `PaperLib.SimpleGraph.GraphMap.IsDegenerate.comp`, `PaperLib.SimpleGraph.SingularCube.not_isDegenerate_of_injective`.
- `PaperLib.SimpleGraph.GraphMap.comp_smul`, `PaperLib.SimpleGraph.SingularCube.IsSupportedBy.smul`, `PaperLib.SimpleGraph.SingularCube.isDegenerate_smul_iff`, `PaperLib.SignedPerm.detSign_axisFlip`, `PaperLib.SignedPerm.detSign_coordSwap`, `PaperLib.SignedPerm.quarterTurn_pow_four`, `PaperLib.SignedPerm.detSign_quarterTurn`.

**Sources**: [Barcelo, Capraro & White 2014](https://doi.org/10.1112/blms/bdu043), *Discrete homology theory for metric spaces*; [Babson, Barcelo, de Longueville & Laubenbacher 2006](https://doi.org/10.1007/s10801-006-9100-0), *Homotopy theory of graphs*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*


### Cubical Chains, Boundaries, and Homology

`PaperLib.AlgebraicTopology.Singular.DiscreteCubicalHomology.Homology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/DiscreteCubicalHomology/Homology.lean) · 68 public theorems · 16 definitions · 1,011 lines

Flags: 1 formalization caveat

This module builds discrete cubical homology on simple graphs atop `PaperLib.SimpleGraph.GraphMap`, `PaperLib.SimpleGraph.SingularCube`, `PaperLib.SimpleGraph.SingularCube.face`, and `PaperLib.SimpleGraph.SingularCube.IsDegenerate`:

1. **Raw cubical chains and boundaries (`PaperLib.SimpleGraph.RawCubicalChain`, `PaperLib.SimpleGraph.rawCubicalBoundary`)**: free abelian groups on singular $d$-cubes, the alternating signed-face boundary operator $\partial_d$, and the chain-complex identity $\partial_d \circ \partial_{d+1} = 0$.
2. **Degenerate subcomplex and normalized cubical chains (`PaperLib.SimpleGraph.degenerateSubmodule`, `PaperLib.SimpleGraph.CubicalChain`, `PaperLib.SimpleGraph.cubicalBoundary`)**: the submodule generated by degenerate $d$-cubes, invariance under $\partial_d$, the quotient chain group $C_d(G)$, the induced boundary $\partial_d : C_d(G) \to C_{d-1}(G)$ with $\partial_d \circ \partial_{d+1} = 0$, the direct linear equivalence `cubicalChainEquivNondegenerate` with free chains on nondegenerate $d$-cubes, and the coordinate functional `cubicalChainCoeff`.
3. **Cubical homology and functoriality (`PaperLib.SimpleGraph.CubicalHomology`, `PaperLib.SimpleGraph.GraphMap.mapCubicalHomology`)**: cycle and boundary submodules, the integral homology module $H_d(G) = Z_d(G) / B_d(G)$, induced maps for non-expansive graph maps preserving identities and composition, and concrete examples (under standard Lean axioms) on `⊥ : SimpleGraph (Fin 2)` and `hypercubeGraph 2`.

**Main definitions**

- `PaperLib.SimpleGraph.RawCubicalChain`, `PaperLib.SimpleGraph.rawCubicalBoundary`, `PaperLib.SimpleGraph.degenerateSubmodule`, `PaperLib.SimpleGraph.CubicalChain`, `PaperLib.SimpleGraph.cubicalChainMk`, `PaperLib.SimpleGraph.cubicalChainSingle`, `PaperLib.SimpleGraph.cubicalBoundary`, `PaperLib.SimpleGraph.cubicalChainEquivNondegenerate`, `PaperLib.SimpleGraph.cubicalChainCoeff`, `PaperLib.SimpleGraph.cubicalCycleSubmodule`, `PaperLib.SimpleGraph.cubicalBoundarySubmodule`, `PaperLib.SimpleGraph.CubicalHomology`, `PaperLib.SimpleGraph.cubicalHomologyMk`.
- `PaperLib.SimpleGraph.GraphMap.mapRawCubicalChain`, `PaperLib.SimpleGraph.GraphMap.mapCubicalChain`, `PaperLib.SimpleGraph.GraphMap.mapCubicalHomology`.

**Main results**

- `PaperLib.SimpleGraph.rawCubicalBoundary_zero`, `PaperLib.SimpleGraph.rawCubicalBoundary_succ_single`, `PaperLib.SimpleGraph.rawCubicalBoundary_comp_rawCubicalBoundary`, `PaperLib.SimpleGraph.mem_degenerateSubmodule_iff`, `PaperLib.SimpleGraph.single_mem_degenerateSubmodule_of_isDegenerate`, `PaperLib.SimpleGraph.map_degenerateSubmodule_le`.
- `PaperLib.SimpleGraph.cubicalChainMk_single`, `PaperLib.SimpleGraph.cubicalChainSingle_eq_zero_of_isDegenerate`, `PaperLib.SimpleGraph.cubicalBoundary_zero`, `PaperLib.SimpleGraph.cubicalBoundary_cubicalChainMk`, `PaperLib.SimpleGraph.cubicalBoundary_cubicalChainSingle`, `PaperLib.SimpleGraph.cubicalBoundary_comp_cubicalBoundary`.
- `PaperLib.SimpleGraph.cubicalChainCoeff_eq_zero_of_isDegenerate`, `PaperLib.SimpleGraph.cubicalChainCoeff_cubicalChainSingle_self`, `PaperLib.SimpleGraph.cubicalChainCoeff_cubicalChainSingle_of_ne`, `PaperLib.SimpleGraph.cubicalChain_ext_iff`, `PaperLib.SimpleGraph.cubicalChainCoeff_cubicalChainMk`.
- `PaperLib.SimpleGraph.cubicalBoundarySubmodule_le_cubicalCycleSubmodule`, `PaperLib.SimpleGraph.cubicalHomologyMk_eq_zero_iff`, `PaperLib.SimpleGraph.GraphMap.mapCubicalBoundary`, `PaperLib.SimpleGraph.cubicalBoundary_one_eq_zero_of_eq_bot`.

**Sources**: [Barcelo, Capraro & White 2014](https://doi.org/10.1112/blms/bdu043), *Discrete homology theory for metric spaces*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


### Excisive Small-Chain Approximation and Excisive Mayer–Vietoris Sequences

`PaperLib.AlgebraicTopology.Singular.ExcisiveMayerVietoris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/ExcisiveMayerVietoris.lean) · 15 public theorems · 11 definitions · 603 lines

This module extends (under standard Lean axioms) the singular small-chain barycentric-subdivision homology isomorphism and the Mayer–Vietoris long exact sequence from open covers to arbitrary excisive covers `U : ι → Set X` whose interiors cover `X` (`⋃ i, interior (U i) = Set.univ`), and in particular to pairs of subsets `A, B : Set X` satisfying `interior A ∪ interior B = Set.univ`.

**Main definitions**

- `TopCat.excisiveSmallSingularRetraction`: retraction of the singular chain complex of `X` onto the subcomplex of chains subordinate to an excisive cover `U`.
- `TopCat.excisiveSmallSingularChainHomotopyEquiv`: chain homotopy equivalence between chains subordinate to an excisive cover `U` and the full singular chain complex of `X`.
- `TopCat.excisiveSmallSingularHomologyIso`: homology isomorphism induced by the small-chain inclusion for an excisive cover `U`.
- `TopCat.excisiveMayerVietorisδ`: connecting morphism `Hₙ(X) ⟶ Hₘ(A ∩ B)` (`m + 1 = n`) for an excisive pair `A, B : Set X` with `interior A ∪ interior B = Set.univ`.
- `TopCat.excisiveMayerVietorisIso`: direct-sum homology isomorphism `H_k(A ∩ B) ≅ H_k(A) ⊞ H_k(B)` when `H_{k+1}(X)` and `H_k(X)` vanish.

**Main results**

- `TopCat.isIso_homologyMap_smallSingularChainι_of_interior_cover`: the small-chain inclusion for an excisive cover `U` induces an isomorphism on homology in every degree.
- `TopCat.excisiveMayerVietoris_exact₁`, `TopCat.excisiveMayerVietoris_exact₂`, `TopCat.excisiveMayerVietoris_exact₃`, `TopCat.epi_excisiveMayerVietorisFromBiprod_zero`: long exact Mayer–Vietoris sequence and degree-zero epimorphism for an excisive pair `(A, B)`.
- `TopCat.isIso_mayerVietorisToBiprod_of_interior_cover`, `TopCat.mayerVietorisToBiprod_inclusion_naturality`: direct-sum criterion and naturality under subspace inclusions `A₁ ⊆ A₂` and `B₁ ⊆ B₂`.

**Literature-linked results**

- *theorem, exact match* — Small-chain homology isomorphism and Mayer-Vietoris long exact sequence for subsets whose interiors cover X. (6 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Morse Polynomial Dominance and Truncated Singular Poincaré Polynomials

`PaperLib.AlgebraicTopology.Singular.FiltrationMorse.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/FiltrationMorse/Basic.lean) · 46 public theorems · 3 definitions · 492 lines

This module introduces integer polynomial dominance modulo `(1 + X)` (`Polynomial.MorseLe`) and degree-`m` truncated relative and absolute singular Poincaré polynomials (`TopPair.truncatedPoincarePoly` and `TopCat.truncatedPoincarePoly`) with coefficients in a vector space `V` over a division ring `k`.

**Main declarations**

- `Polynomial.MorseLe`, `Polynomial.morseLe_def`, `Polynomial.morseLe_iff`.
- `Polynomial.MorseLe.refl`, `Polynomial.MorseLe.trans`, `Polynomial.MorseLe.antisymm`, `Polynomial.MorseLe.add`, `Polynomial.MorseLe.aeval_real_le`, `Polynomial.MorseLe.eval_one_le`, `Polynomial.MorseLe.eval_neg_one_eq`, `Polynomial.MorseLe.eq_iff_eval_one_eq`, `Polynomial.sum_range_neg_one_pow_mul_coeff_sub_eq`, `Polynomial.MorseLe.sum_range_neg_one_pow_mul_coeff_le`, `Polynomial.MorseLe.coeff_le`, `Polynomial.not_morseLe_zero_one_add_X_pow_three`, `Polynomial.hasNonnegCoeffs_and_eval_neg_one_eq_and_not_morseLe`.
- `TopPair.truncatedPoincarePoly`, `TopPair.coeff_truncatedPoincarePoly`, `TopPair.hasNonnegCoeffs_truncatedPoincarePoly`, `TopPair.coeff_truncatedPoincarePoly_eq_rank`, `TopPair.truncatedPoincarePoly_congr_of_iso`, `TopPair.eval_neg_one_truncatedPoincarePoly`, `TopPair.eval_one_truncatedPoincarePoly`, `TopPair.truncatedPoincarePoly_eq_of_isZero`.
- `TopCat.truncatedPoincarePoly`, `TopCat.coeff_truncatedPoincarePoly`, `TopCat.hasNonnegCoeffs_truncatedPoincarePoly`, `TopCat.truncatedPoincarePoly_ofTopCat`, `TopCat.truncatedPoincarePoly_incl`, `TopCat.truncatedPoincarePoly_ofSubset_empty`, `TopCat.truncatedPoincarePoly_ofInclusion_empty`, `TopCat.coeff_truncatedPoincarePoly_self`, `TopCat.truncatedPoincarePoly_self_eq_sum_bettiNumber`, `TopCat.coeff_truncatedPoincarePoly_self_eq_rank`.

**Literature-linked results**

- *theorem, close match* — Partial-order laws, Euler specialization at -1, alternating partial-sum (strong) bounds, and coefficientwise (weak) bounds for Morse polynomials. (8 declarations; Bott 1988)

**Sources**: [Bott 1988](https://doi.org/10.1007/bf02698544), *Morse theory indomitable*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Strong Morse Polynomial Inequalities and Lacunary Equality for Filtrations

`PaperLib.AlgebraicTopology.Singular.FiltrationMorse.Filtration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/FiltrationMorse/Filtration.lean) · 25 public theorems · 2 definitions · 472 lines

Building on `PaperLib.AlgebraicTopology.Singular.FiltrationMorse.Basic` and `TauCeti.AlgebraicTopology.Singular.Triple.Finrank`, this module proves the exact polynomial remainder identities and strong Morse inequalities along topological triples and finite monotone subspace filtrations, together with lacunary equality criteria.

**Main declarations**

- `TauCeti.TopTriple.connectingRankPoly`, `TauCeti.TopTriple.coeff_connectingRankPoly`, `TauCeti.TopTriple.hasNonnegCoeffs_connectingRankPoly`, `TauCeti.TopTriple.truncatedPoincarePoly_innerPair_add_outerPair_sub_totalPair`, `TauCeti.TopTriple.truncatedPoincarePoly_innerPair_add_outerPair_sub_totalPair_of_range_eq_bot`, `TauCeti.TopTriple.morseLe_truncatedPoincarePoly_totalPair_of_range_eq_bot`, `TauCeti.TopTriple.morseLe_truncatedPoincarePoly_totalPair_of_isZero_outerPair`, `TauCeti.TopTriple.morseLe_truncatedPoincarePoly_totalPair_of_isZero_innerPair`.
- `TauCeti.filtrationConnectingRankPoly`, `TauCeti.coeff_filtrationConnectingRankPoly`, `TauCeti.hasNonnegCoeffs_filtrationConnectingRankPoly`, `TauCeti.sum_truncatedPoincarePoly_sub_eq_filtrationConnectingRankPoly`, `TauCeti.morseLe_truncatedPoincarePoly_of_monotone`, `TauCeti.morseLe_truncatedPoincarePoly_of_monotone_of_gt`, `TauCeti.isZero_singularHomology_ofInclusion_of_monotone`, `TauCeti.filtrationConnectingRankPoly_eq_zero_of_isZero`, `TauCeti.truncatedPoincarePoly_eq_sum_of_isZero`, `TauCeti.filtrationConnectingRankPoly_eq_zero_of_odd_isZero`, `TauCeti.truncatedPoincarePoly_eq_sum_of_odd_isZero`, `TauCeti.filtrationConnectingRankPoly_eq_zero_of_even_isZero`, `TauCeti.truncatedPoincarePoly_eq_sum_of_even_isZero`.

**Literature-linked results**

- *theorem, exact match* — Strong Morse polynomial inequalities for finite monotone filtrations and odd/even-degree lacunary Morse equality theorems. (6 declarations; Bott 1988)

**Sources**: [Bott 1988](https://doi.org/10.1007/bf02698544), *Morse theory indomitable*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Concrete Witnesses for Strong Morse Inequalities and Lacunary Equality

`PaperLib.AlgebraicTopology.Singular.FiltrationMorse.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/FiltrationMorse/Witnesses.lean) · 16 public theorems · 6 definitions · 344 lines

Building on `PaperLib.AlgebraicTopology.Singular.FiltrationMorse.Filtration` and `TauCeti.AlgebraicTopology.Singular.DiskSphere`, this module provides two geometric witnesses over `ℚ` separating strict Morse dominance from lacunary Morse equality:

1. **Strict Morse dominance (`Q = 1 ≠ 0`) on `(∅ ⊆ ∂D^1 ⊆ D^1)`**: `P_1(∂D^1, ∅; ℚ) = 2`, `P_1(D^1, ∂D^1; ℚ) = X`, `P_1(D^1, ∅; ℚ) = 1`, and `Q_{T, 1} = 1 ≠ 0`.
2. **Lacunary Morse equality (`Q = 0`) on `(∅ ⊆ {x₀} ⊆ S^2)`**: `P_2({x₀}, ∅; ℚ) = 1`, `P_2(S^2, {x₀}; ℚ) = X ^ 2`, `P_2(S^2, ∅; ℚ) = 1 + X ^ 2`, and `Q_{T, 2} = 0`.

**Main declarations**

- `Singular.Witnesses.diskOneBoundarySet`, `Singular.Witnesses.diskOneBoundaryTriple`, `Singular.Witnesses.truncatedPoincarePoly_innerPair_diskOneBoundaryTriple`, `Singular.Witnesses.truncatedPoincarePoly_outerPair_diskOneBoundaryTriple`, `Singular.Witnesses.truncatedPoincarePoly_totalPair_diskOneBoundaryTriple`, `Singular.Witnesses.connectingRankPoly_diskOneBoundaryTriple_one`, `Singular.Witnesses.strict_morseLe_diskOneBoundaryTriple`.
- `Singular.Witnesses.sphereTwoSingletonTriple`, `Singular.Witnesses.truncatedPoincarePoly_innerPair_sphereTwoSingletonTriple`, `Singular.Witnesses.truncatedPoincarePoly_outerPair_sphereTwoSingletonTriple`, `Singular.Witnesses.truncatedPoincarePoly_totalPair_sphereTwoSingletonTriple`, `Singular.Witnesses.lacunary_eq_sphereTwoSingletonTriple`.

**Literature-linked results**

- *theorem, close match* — Concrete rational witnesses separating strict Morse dominance on (empty, dD^1, D^1) from lacunary Morse equality on (empty, {x0}, S^2). (3 declarations; Bott 1988)

**Sources**: [Bott 1988](https://doi.org/10.1007/bf02698544), *Morse theory indomitable*; Hatcher 2002, *Algebraic topology*


### Singular Homology $\ell^1$-Seminorm, Degree-Zero Evaluation, and Covering Transfer

`PaperLib.AlgebraicTopology.Singular.HomologySeminorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/HomologySeminorm.lean) · 20 public theorems · 2 definitions · 613 lines

This file develops Gromov's singular $\ell^1$-seminorm on singular homology $H_n(X; V)$ with coefficients in a seminormed abelian group $V$ carrying a left $k$-module structure.

**Main declarations**

- `TopCat.singularHomologyL1Seminorm`: Gromov's singular $\ell^1$-seminorm on $H_n(X; V)$.
- `ContinuousMap.HomotopyEquiv.singularHomologyL1Seminorm_map` and `Homeomorph.singularHomologyL1Seminorm_map`: isometric invariance under homotopy equivalences and homeomorphisms.
- `TopCat.singularHomology₀LinearEquivFinsupp`: $k$-linear equivalence identifying $H_0(X; V)$ with finitely supported functions `ZerothHomotopy X →₀ V` on path components for any left $k$-module $V$.
- `TopCat.singularHomologyL1Seminorm_zero_eq_sum`: exact degree-zero evaluation $\|\alpha\|_{1, X} = \sum_{C \in \pi_0(X)} \|\varepsilon_C(\alpha)\|$.
- `IsCoveringMap.chainL1Norm_singularTransfer_f`, `IsCoveringMap.singularHomologyL1Seminorm_singularTransfer_le`, and `IsCoveringMap.singularHomologyL1Seminorm_singularTransfer`: $d$-sheeted covering transfer multiplicativity on chains and rational normed homology.

**Literature-linked results**

- *theorem, exact match* — Functorial contraction, homotopy invariance, exact H_0 evaluation, and finite-covering transfer multiplicativity of the singular l^1-seminorm. (8 declarations; Gromov 1982)

**Sources**: [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Locally Finite Singular Chains and Homology

`PaperLib.AlgebraicTopology.Singular.LocallyFiniteSingular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/LocallyFiniteSingular.lean) · 13 public theorems · 9 definitions · 502 lines

This module develops locally finite singular chains and locally finite singular homology $H_n^{\mathrm{LF}}(X; R)$ on arbitrary topological spaces over arbitrary rings, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Locally finite singular chains** (`AlgebraicTopology.LocallyFiniteSingularChain`): unrestricted coefficient functions `C(StdSimplex ℝ (Fin (n + 1)), X) → R` whose support meets every compact subset $K \subseteq X$ in only finitely many singular simplices, equipped with `AddCommGroup` and `Module R` structures.
2. **Alternating boundary and homology** (`AlgebraicTopology.locallyFiniteSingularBoundary`, `AlgebraicTopology.LocallyFiniteSingularHomology`): well-defined alternating face boundary satisfying $\partial_n \circ \partial_{n+1} = 0$, vanishing on empty spaces, and explicit degree-$0$ identification $H_0^{\mathrm{LF}}(\mathrm{PUnit}; R) \simeq_R R$.

**Main definitions**

- `AlgebraicTopology.SingularSimplex`, `AlgebraicTopology.singularFaceMap`: continuous singular $n$-simplices and their codimension-one face maps.
- `AlgebraicTopology.LocallyFiniteSingularChain`: the $R$-module $C_n^{\mathrm{LF}}(X; R)$ of locally finite singular $n$-chains.
- `AlgebraicTopology.locallyFiniteSingularBoundary`: the alternating face boundary operator $\partial_n \colon C_{n+1}^{\mathrm{LF}}(X; R) \to C_n^{\mathrm{LF}}(X; R)$.
- `AlgebraicTopology.locallyFiniteSingularCycles`, `AlgebraicTopology.locallyFiniteSingularBoundaries`, `AlgebraicTopology.LocallyFiniteSingularHomology`: locally finite cycles, boundaries, and homology $H_n^{\mathrm{LF}}(X; R)$.
- `AlgebraicTopology.locallyFiniteSingularHomologyZeroLinearEquivPUnit`: the canonical $R$-linear isomorphism $H_0^{\mathrm{LF}}(\mathrm{PUnit}; R) \simeq_R R$.

**Main results**

- `AlgebraicTopology.locallyFiniteSingularBoundary_comp_locallyFiniteSingularBoundary`: the chain complex identity $\partial_n \circ \partial_{n+1} = 0$.
- `AlgebraicTopology.subsingleton_locallyFiniteSingularHomology_of_isEmpty`: vanishing of locally finite singular homology on empty spaces in all degrees.

**Literature-linked results**

- *theorem, exact match* — Boundary square-zero identity and empty-space vanishing for locally finite singular homology. (2 declarations; Bredon 1993)

**Sources**: [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Simplicial Volume of Closed Locally Symmetric Spaces of Non-Compact Type

`PaperLib.AlgebraicTopology.Singular.LocallySymmetricVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/LocallySymmetricVolume.lean) · 12 public theorems · 0 definitions · 877 lines

Flags: **1 megatheorem** (stated, not proved) · 5 results depend on megatheorems

This module establishes the curvature-transfer infrastructure for locally symmetric Riemannian manifolds, their products, and `(Isom X, X)`-quotients, and formalizes the **Lafont–Schmidt (2006) Simplicial Volume Positivity Theorem** as a single general published `megatheorem` in all dimensions `n ≥ 2`, together with its `(Isom X, X)`-quotient corollaries and private standard-Lean-axioms sharpness witnesses.

**Megatheorems (literature results taken as axioms)**

- `lafontSchmidt06_simplicialVolume_pos_of_locallySymmetric` — Lafont–Schmidt Simplicial Volume Positivity Theorem [Lafont & Schmidt 2006]

**Main definitions and results**

- `PaperLib.AlgebraicTopology.Singular.mfderiv_derivCurvatureTensor_of_isLocalRiemannianIsometry`: naturality of the covariant derivative `∇R` of the Riemann curvature tensor under local Riemannian isometries.
- `PaperLib.AlgebraicTopology.Singular.hasParallelCurvature_leviCivitaConnection_prod`, `sectionalCurvature_leviCivitaConnection_prod_le_zero`, `ricciTensor_leviCivitaConnection_prod_neg`: preservation of local symmetry (`∇R = 0`), non-positive sectional curvature (`K ≤ 0`), and strictly negative Ricci curvature (`Ric < 0`) under Riemannian products.
- `PaperLib.AlgebraicTopology.Singular.hasParallelCurvature_contMDiffChartRiemannianMetric`, `sectionalCurvature_contMDiffChartRiemannianMetric_le_zero`, `ricciTensor_contMDiffChartRiemannianMetric_neg`: transfer of local symmetry, `K ≤ 0`, and `Ric < 0` from a Riemannian model space `X` to any `(Isom X, X)`-manifold.
- `PaperLib.AlgebraicTopology.Singular.exists_homologicalOrientation_of_homeomorph`: transport of a homological orientation and preservation of simplicial volume across a homeomorphism between manifolds modeled on equal-dimension finite-dimensional real normed spaces.
- `PaperLib.AlgebraicTopology.Singular.lafontSchmidt06_simplicialVolume_pos_of_locallySymmetric`: **Lafont–Schmidt (2006, Main Theorem)** — every closed, connected, oriented smooth Riemannian manifold `(M, g)` of dimension `n ≥ 2` with parallel curvature tensor (`∇R = 0`), non-positive sectional curvature (`K ≤ 0`), and strictly negative Ricci curvature (`Ric < 0`) has strictly positive simplicial volume `0 < ‖M‖`.
- `PaperLib.AlgebraicTopology.Singular.simplicialVolume_pos_of_isomQuotient_locallySymmetric`, `simplicialVolume_pos_of_isomQuotient_locallySymmetric_prod`, `simplicialVolume_pos_of_isomQuotient_upperHalfSpace`, `simplicialVolume_pos_of_isomQuotient_upperHalfSpace_prod`: quotient corollaries deriving `0 < ‖M‖` for closed connected oriented manifolds homeomorphic to free, properly discontinuous isometric quotients of locally symmetric non-compact-type models, real hyperbolic spaces, and their Riemannian products.

**Literature-linked results**

- *theorem, close match* — Axiomatized as a PaperLib megatheorem (Lafont and Schmidt 2006, Acta Math. 197, no. 1, 129-143, Main Theorem, doi:10.1007/s11511-006-0009-1, MR2285319). Every closed connected oriented smooth Riemannian manifold of dimension n >= 2 with parallel curvature tensor, non-positive sectional curvature, and strictly negative Ricci curvature has strictly positive simplicial volume. (1 declaration; Lafont & Schmidt 2006)
- *theorem, related* — Proved megatheorem corollaries of lafontSchmidt06_simplicialVolume_pos_of_locallySymmetric for closed connected oriented manifolds homeomorphic to free, properly discontinuous isometric quotients of locally symmetric non-compact-type models, real hyperbolic spaces, and their Riemannian products. (4 declarations; Lafont & Schmidt 2006; Gromov 1982; Frigerio 2017)

**Sources**: [Lafont & Schmidt 2006](https://doi.org/10.1007/s11511-006-0009-1), *Simplicial volume of closed locally symmetric spaces of non-compact type*; [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Top Singular Homology of Topological and Smooth Manifolds

`PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/ManifoldTopHomology/Basic.lean) · 17 public theorems · 7 definitions · 1,329 lines

This module characterizes compactness and orientability of connected Hausdorff boundaryless manifolds via their top-dimensional singular homology, completing the homological classification beyond the compact oriented fundamental-class theory in `TauCeti`.

**Main definitions**

- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.Manifold.Orientation.` `ofHomologicalOrientation` and `...Manifold.Orientation.toHomologicalOrientationEquiv`: bijection between smooth and homological orientations in positive dimension.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.homotopyEquivProdReal`: canonical homotopy equivalence `X ≃ₕ X × ℝ`.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `singularHomologyIsoOfProdRealHomotopyEquiv`: singular homology isomorphism induced by a homotopy equivalence `M × ℝ ≃ₕ N × ℝ`.

**Main results**

- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.isZero_singularHomology_of_gt`: singular homology `Hₖ(M; N)` of a Hausdorff topological `n`-manifold vanishes for all `k > n`, without compactness or connectedness hypotheses.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `isZero_singularHomology_of_not_compactSpace`: top singular homology `Hₙ(M; N)` of a connected noncompact Hausdorff topological `n`-manifold vanishes for any module of coefficients.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `compactSpace_of_not_isZero_singularHomology`: a connected Hausdorff topological `n`-manifold with nonvanishing top singular homology is compact.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `nonempty_homologicalOrientation_of_not_isZero_singularHomology`: a compact connected Hausdorff topological `n`-manifold with `Hₙ(M; ℤ) ≠ 0` admits a homological orientation.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.orientable_of_homologicalOrientation` and `...orientable_iff_nonempty_homologicalOrientation`: equivalence between smooth and homological orientability for boundaryless `C¹` manifolds.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `compactSpace_and_orientable_iff_not_isZero_singularHomology` and `...compactSpace_and_orientable_iff_nonempty_singularHomologyIso`: a connected Hausdorff boundaryless `C¹` `n`-manifold `M` is compact and orientable iff `Hₙ(M; ℤ) ≠ 0` iff `Hₙ(M; ℤ) ≅ ℤ`.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `compactSpace_and_orientable_of_prod_real_homotopyEquiv` and `...compactSpace_and_orientable_of_prod_real_homeomorph`: if `M × ℝ ≃ₕ N × ℝ` (or `M × ℝ ≃ₜ N × ℝ`) with `N` a closed orientable `n`-manifold, then `M` is also compact and orientable.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Mod-Two Top Singular Homology and Vanishing on Proper Open Subsets

`PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.ModTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/ManifoldTopHomology/ModTwo.lean) · 11 public theorems · 2 definitions · 559 lines

This module develops two complementary facts about the top-dimensional singular homology of compact connected topological manifolds without any orientability assumption:

1. **Mod-two top homology of closed connected manifolds**: over `ZMod 2`, every automorphism of a one-dimensional `ZMod 2`-vector space is the identity. Consequently, path transport in the local homology system `x ↦ Hₙ(M, M ∖ {x}; ZMod 2)` is trivial on loops at every point, so global restriction `Hₙ(M; ZMod 2) ⟶ Hₙ(M, M ∖ {x}; ZMod 2) ≅ ZMod 2` is an isomorphism in every dimension `n : ℕ`. In particular, `Hₙ(M; ZMod 2)` is nonzero and contains a unique nonzero element, the canonical mod-two fundamental class.
2. **Vanishing on proper open subsets**: if `U` is a proper open subset of a compact connected Hausdorff topological `n`-manifold `M`, then every connected component of `U` is a connected noncompact `n`-manifold and hence has vanishing `n`-th singular homology for arbitrary module coefficients `N`. By compact support of singular homology and Mayer–Vietoris for finite disjoint unions of open components, `Hₙ(U; N) = 0` even when `U` has infinitely many connected components.
3. **Embedded submanifold corollaries**: specialized statements for compact connected `C^r` embedded submanifolds `M ⊆ X` of Hausdorff charted manifolds, using their induced manifold structure `Manifold.IsEmbeddedSubmanifold.exists_inducedManifold`.

**Main definitions**

- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `singularHomologyModTwoIsoOfCompactConnected`: `Hₙ(M; ZMod 2) ≅ ZMod 2` for any compact connected Hausdorff topological `n`-manifold `M`, without orientability.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.modTwoFundamentalClass`: the canonical (unique) nonzero class in `Hₙ(M; ZMod 2)`.

**Main results**

- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `not_isZero_singularHomologyModTwo_of_compactConnected`: `Hₙ(M; ZMod 2) ≠ 0` for any compact connected Hausdorff topological `n`-manifold `M`.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.modTwoFundamentalClass_def`, `...singularHomologyModTwoIsoOfCompactConnected_hom_modTwoFundamentalClass`, `...modTwoFundamentalClass_ne_zero`, and `...eq_modTwoFundamentalClass_of_ne_zero`: characterization and uniqueness of the canonical mod-two fundamental class.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `isZero_singularHomology_of_isOpen_ssubset` and `...isZero_singularHomologyModTwo_of_isOpen_ssubset`: `Hₙ(U; N) = 0` (and in particular `Hₙ(U; ZMod 2) = 0`) for any proper open subset `U ≠ Set.univ` of a connected Hausdorff topological `n`-manifold `M`.
- `PaperLib.AlgebraicTopology.Singular.ManifoldTopHomology.` `not_isZero_singularHomologyModTwo_of_isEmbeddedSubmanifold`, `...isZero_singularHomology_of_isOpen_ssubset_isEmbeddedSubmanifold`, `...isZero_singularHomologyModTwo_of_isOpen_ssubset_isEmbeddedSubmanifold`, and `...isZero_singularHomologyModTwo_of_inter_isOpen_isEmbeddedSubmanifold`: corollaries for compact connected `C^r` embedded submanifolds of Hausdorff manifolds.

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Dold 1995](https://doi.org/10.1007/978-3-642-67821-9), *Lectures on Algebraic Topology*


### Mod-Two Fundamental Class and Mod-Two Topological Degree of Closed Manifolds

`PaperLib.AlgebraicTopology.Singular.ModTwoDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/ModTwoDegree.lean) · 34 public theorems · 7 definitions · 725 lines

Flags: 1 formalization caveat

For a Hausdorff topological `n`-manifold `M` without boundary modelled on a real normed space `E` with `Module.finrank ℝ E = n`, every linear automorphism of a one-dimensional `ZMod 2`-vector space fixes its unique nonzero element. Consequently, path transport in the local homology system `x ↦ Hₙ(M, M ∖ {x}; ZMod 2)` preserves the unique nonzero local generator without any orientability assumption on `M`. All definitions and theorems in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.localHomologySingletonModTwoIso`: chart isomorphism `Hₙ(M, M ∖ {x}; ULift (ZMod 2)) ≅ ULift (ZMod 2)` at `x : M`.
- `PaperLib.AlgebraicTopology.modTwoLocalGenerator`: the canonical nonzero local homology class in `Hₙ(M, M ∖ {x}; ULift (ZMod 2))`.
- `PaperLib.AlgebraicTopology.modTwoFundamentalClass`: the mod-two fundamental class `[M]₂` of a compact Hausdorff `n`-manifold `M`.
- `PaperLib.AlgebraicTopology.modTwoFundamentalClassEquiv`: the `ZMod 2`-linear equivalence `ZMod 2 ≃ₗ[ZMod 2] Hₙ(M; ULift (ZMod 2))` for compact connected `n`-manifolds `M`.
- `PaperLib.AlgebraicTopology.mapModTwoFundamentalClass`: pushforward `f_* [M]₂` along a continuous map `f : C(M, X)`.
- `PaperLib.AlgebraicTopology.modTwoDegree`: the mod-two topological degree `deg₂(f) ∈ ZMod 2` for `f : C(M, N)` between compact Hausdorff `n`-manifolds (totalized to `0` when `N` is disconnected or empty).

**Main results**

- `PaperLib.AlgebraicTopology.eq_modTwoLocalGenerator_iff_ne_zero`, `PaperLib.AlgebraicTopology.localHomologyTransport_modTwoLocalGenerator`: uniqueness of the nonzero mod-two local generator and invariance under `TauCeti.localHomologyTransport`.
- `PaperLib.AlgebraicTopology.localHomologyRestriction_singularHomologyπ_modTwoFundamentalClass`, `PaperLib.AlgebraicTopology.eq_modTwoFundamentalClass`, `PaperLib.AlgebraicTopology.modTwoFundamentalClass_ne_zero`, `PaperLib.AlgebraicTopology.eq_modTwoFundamentalClass_of_ne_zero`: existence, uniqueness, and nonvanishing of the mod-two fundamental class.
- `PaperLib.AlgebraicTopology.map_modTwoFundamentalClass_eq_modTwoDegree_smul`, `PaperLib.AlgebraicTopology.modTwoDegree_eq_iff`, `PaperLib.AlgebraicTopology.modTwoDegree_id`, `PaperLib.AlgebraicTopology.modTwoDegree_comp`, `PaperLib.AlgebraicTopology.modTwoDegree_eq_of_homotopic`, `PaperLib.AlgebraicTopology.modTwoDegree_homeomorph`, `PaperLib.AlgebraicTopology.bijective_singularHomologyMap_iff_modTwoDegree_eq_one`: homological characterization, functoriality, homotopy invariance, and homology-isomorphism detection for `modTwoDegree`.
- `PaperLib.AlgebraicTopology.modTwoDegree_eq_zero_of_notMem_range`, `PaperLib.AlgebraicTopology.surjective_of_modTwoDegree_ne_zero`, `PaperLib.AlgebraicTopology.modTwoDegree_const_of_pos`, `PaperLib.AlgebraicTopology.modTwoDegree_of_finrank_eq_zero`: surjectivity for nonzero mod-two degree, vanishing on constant maps in positive dimension, and unit degree in dimension zero.
- `PaperLib.AlgebraicTopology.modTwoDegree_id_circle`, `PaperLib.AlgebraicTopology.modTwoDegree_const_circle`, `PaperLib.AlgebraicTopology.isEmpty_homologicalOrientation_projectivization_two`, `PaperLib.AlgebraicTopology.modTwoDegree_id_projectivization_two`, `PaperLib.AlgebraicTopology.exists_chartedSpace_realProjectiveSpace_two_modTwoDegree_id_eq_one`: orientable and non-orientable closed-manifold witnesses on `Circle`, `ℙ ℝ (Fin 3 → ℝ)`, and `TauCeti.RealProjectiveSpace 2`.

**Literature-linked results**

- *theorem, exact match* — Transport invariance of mod-2 local generators, surjectivity for nonzero mod-2 degree, and non-orientability witness RP^2. (6 declarations; Dold 1972)

**Sources**: [Dold 1972](https://doi.org/10.1007/978-3-662-00756-3), *Lectures on Algebraic Topology*; Hatcher 2002, *Algebraic topology*


### Graded Pontryagin Homology Structure and Unitality

`PaperLib.AlgebraicTopology.Singular.PontryaginAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/PontryaginAlgebra/Basic.lean) · 30 public theorems · 4 definitions · 546 lines

For a monoid object `G` in `TopCat` and a commutative ring `k`, the Eilenberg–Zilber singular homology cross product followed by multiplication in `G` equips the external direct sum `⨁ n : ℕ, PontryaginHomology k G n` with an associative, unital, `ℕ`-graded `k`-algebra structure.

**Main declarations**

- `TopCat.pontryaginUnit`, `TopCat.pontryaginUnit_def`, `TopCat.singularHomologyFunctor_map_pontryaginUnit`
- `TopCat.pontryaginMul_zero_left`, `TopCat.pontryaginMul_zero_right`, `TopCat.pontryaginMul_singularHomology₀Section`, `TopCat.pontryaginMultilinear_succ_apply`
- `TopCat.PontryaginHomology`, `TopCat.PontryaginHomology.linearEquiv`, `TopCat.PontryaginHomology.map`
- `TopCat.PontryaginHomology.instGOne`, `TopCat.PontryaginHomology.instGMul`, `TopCat.PontryaginHomology.instGMonoid`, `TopCat.PontryaginHomology.instGRing`, `TopCat.PontryaginHomology.instGAlgebra`

**Literature-linked results**

- *theorem, exact match* — Naturality of the Pontryagin unit and unitality/recurrence identities for the graded Pontryagin homology ring. (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Discrete Monoid Pontryagin Algebras and Separation Witnesses

`PaperLib.AlgebraicTopology.Singular.PontryaginAlgebra.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/PontryaginAlgebra/Discrete.lean) · 13 public theorems · 6 definitions · 459 lines

Building on `PaperLib.AlgebraicTopology.Singular.PontryaginAlgebra.Exterior`, this module identifies the graded Pontryagin homology algebra of a discrete topological monoid with its monoid algebra and establishes separation and non-vacuity witnesses for graded commutativity and the universal exterior-algebra homomorphism. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicTopology.Singular.discreteMonoidToPontryaginMonoidHom`: vertex-class monoid homomorphism `Γ →* H_•(Γ; k)` sending `g` to `ι₀([g])`.
- `PaperLib.AlgebraicTopology.Singular.discreteMonoidToPontryaginAlgHom`: induced unital `k`-algebra homomorphism `MonoidAlgebra k Γ →ₐ[k] H_•(Γ; k)`.
- `PaperLib.AlgebraicTopology.Singular.discreteMonoidPontryaginAlgEquiv`: canonical unital `k`-algebra isomorphism `MonoidAlgebra k Γ ≃ₐ[k] H_•(Γ; k)` for discrete `Γ`.
- `PaperLib.AlgebraicTopology.Singular.intAddMonObj`: additive monoid object structure on `TopCat.of ℤ`.

**Main results**

- `PaperLib.AlgebraicTopology.Singular.discreteMonoidToPontryaginMonoidHom_apply`, `PaperLib.AlgebraicTopology.Singular.discreteMonoidToPontryaginAlgHom_single`, `PaperLib.AlgebraicTopology.Singular.bijective_discreteMonoidToPontryaginAlgHom`, `PaperLib.AlgebraicTopology.Singular.discreteMonoidPontryaginAlgEquiv_apply`, `PaperLib.AlgebraicTopology.Singular.discreteMonoidPontryaginAlgEquiv_single`, `PaperLib.AlgebraicTopology.Singular.discreteMonoidPontryaginAlgEquiv_symm_lof_zero`: evaluation and bijectivity of the discrete monoid Pontryagin algebra map.
- `PaperLib.AlgebraicTopology.Singular.exists_mul_ne_mul_pontryaginHomology_perm_fin_three`: non-commutativity of the graded Pontryagin ring `H_•(S₃; ℤ)`.
- `PaperLib.AlgebraicTopology.Singular.exists_deg_one_mul_ne_zero_and_anticomm_torus_fin_two`: existence of anticommuting degree-`1` classes on `T²` over `ℤ` with nonzero product.
- `PaperLib.AlgebraicTopology.Singular.not_surjective_pontryaginExteriorAlgHom_of_discrete`, `PaperLib.AlgebraicTopology.Singular.not_surjective_pontryaginExteriorAlgHom_multiplicative_int`, `PaperLib.AlgebraicTopology.Singular.not_surjective_pontryaginExteriorAlgHom_mul_int`, `PaperLib.AlgebraicTopology.Singular.intAddIsCommMonObj`, `PaperLib.AlgebraicTopology.Singular.not_surjective_pontryaginExteriorAlgHom_int`: non-surjectivity of `TopCat.pontryaginExteriorAlgHom` on nontrivial discrete commutative monoids, including `Multiplicative ℤ`, multiplicative `(ℤ, ·, 1)`, and additive `(ℤ, +, 0)`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Pontryagin Algebra API, Koszul Commutativity, and Torus Exterior Isomorphism

`PaperLib.AlgebraicTopology.Singular.PontryaginAlgebra.Exterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/PontryaginAlgebra/Exterior.lean) · 39 public theorems · 6 definitions · 503 lines

Building on `PaperLib.AlgebraicTopology.Singular.PontryaginAlgebra.Basic` and `TauCeti.AlgebraicTopology.Singular.Torus.Exterior`, this module establishes the algebra API, Koszul graded commutativity, universal exterior-algebra homomorphism, and torus Pontryagin algebra isomorphism:

1. **Graded algebra API and functoriality**: homogeneous inclusions `TopCat.pontryaginLof`, `@[simp]` product `TopCat.pontryaginLof_mul_pontryaginLof`, unit `TopCat.one_def`, nontriviality `TopCat.instNontrivialPontryaginAlgebra`, and functorial `k`-algebra maps `TopCat.pontryaginLinearMap`, `TopCat.pontryaginAlgHom`, and `TopCat.pontryaginAlgEquivOfIso`.
2. **Koszul graded commutativity and odd-degree nilpotence**: for `[IsCommMonObj G]`, Koszul graded commutativity `TopCat.pontryaginLof_mul_comm`, centrality of even-degree classes (`TopCat.mul_comm_of_even`, `TopCat.pontryaginLof_mem_center_of_even`), unconditional degree-`1` square-zero vanishing `TopCat.pontryaginLof_one_sq`, `2`-torsion of odd-degree squares `TopCat.two_nsmul_pontryaginLof_odd_sq`, and odd-degree square vanishing without nontrivial `2`-torsion in `H_{4m+2}(G; k)` (in particular when `IsUnit (2 : k)`).
3. **Universal exterior-algebra homomorphism and torus algebra isomorphism**: `TopCat.pontryaginExteriorAlgHom` (`ExteriorAlgebra k (PontryaginHomology k G 1) →ₐ[k] H_•`), uniqueness, compatibility on pure wedges and `⋀[k]^n` with `TopCat.pontryaginExteriorPower`, naturality, bijectivity on finite tori `T^ι = TopCat.of (ι → ULift.{u} Circle)`, and the unital `k`-algebra isomorphism `TauCeti.torusPontryaginAlgEquiv`.

**Main declarations**

- `TopCat.pontryaginLof`, `TopCat.pontryaginLof_mul_pontryaginLof`, `TopCat.one_def`, `TopCat.pontryaginLinearMap`, `TopCat.pontryaginAlgHom`, `TopCat.pontryaginAlgHom_id`, `TopCat.pontryaginAlgHom_comp`, `TopCat.pontryaginAlgEquivOfIso`
- `TopCat.pontryaginLof_mul_comm`, `TopCat.mul_comm_of_even`, `TopCat.pontryaginLof_mem_center_of_even`, `TopCat.pontryaginLof_one_sq`, `TopCat.two_nsmul_pontryaginLof_odd_sq`, `TopCat.pontryaginLof_odd_sq_eq_zero_of_eq_zero_of_two_nsmul`, `TopCat.pontryaginLof_odd_sq_eq_zero_of_isUnit_two`
- `TopCat.pontryaginExteriorAlgHom`, `TopCat.pontryaginExteriorAlgHom_unique`, `TopCat.pontryaginExteriorAlgHom_ιMulti`, `TopCat.pontryaginExteriorAlgHom_coe_exteriorPower`, `TopCat.pontryaginExteriorAlgHom_naturality`, `TauCeti.bijective_pontryaginExteriorAlgHom_torus`, `TauCeti.torusPontryaginAlgEquiv`

**Literature-linked results**

- *theorem, exact match* — Koszul graded commutativity, odd-degree square-zero/2-torsion laws, and exterior-algebra identification H_*(T^iota; k) ≅ Lambda_k(H_1(T^iota; k)). (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Exact Simplicial Volume Evaluations: $0$-Manifolds, Spheres, and Tori

`PaperLib.AlgebraicTopology.Singular.SimplicialVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SimplicialVolume.lean) · 13 public theorems · 5 definitions · 921 lines

This file establishes exact evaluations of Gromov's simplicial volume together with explicit `TauCeti.HomologicalOrientation` witnesses across compact $0$-manifolds, positive-dimensional spheres, and positive-dimensional tori:

1. **Compact $0$-manifolds and $S^0$**: every Hausdorff $0$-manifold $D$ (modeled on a $0$-dimensional real normed space $E$) carries the discrete topology, is finite when compact, admits a canonical homological orientation `ofFinrankEqZero`, and satisfies $\|D\| = |D|$ for every homological orientation $o$. Specializing to $S^0 \subseteq \mathbb{R}$ gives the explicit non-vanishing witness $\|S^0\| = 2 > 0$.
2. **Positive-dimensional spheres ($n \ge 1$)**: for every $m \in \mathbb{N}$ and any real normed space $F$ of dimension $(m + 1) + 1$, the unit sphere $S^{m + 1} = \mathrm{sphere}(0, 1) \subseteq F$ admits homological orientations (`euclideanSphereHomologicalOrientation` on Euclidean spheres, transported to general normed spheres) and satisfies $\|S^{m + 1}\| = 0$ via a continuous self-map of homological degree $2$.
3. **Positive-dimensional tori ($n \ge 1$)**: for every $m \in \mathbb{N}$ and nonzero periods $p_0, \dots, p_m \in \mathbb{R} \setminus \{0\}$, descending the orientation of $\mathbb{R}^{m + 1}$ along the universal covering $\mathbb{R}^{m + 1} \to \prod_{i = 0}^m (\mathbb{R} / p_i \mathbb{Z})$ equips the $(m + 1)$-torus with a homological orientation, and the $2$-sheeted self-covering doubling the first coordinate forces $\|\prod_{i = 0}^m (\mathbb{R} / p_i \mathbb{Z})\| = 0$.

**Main declarations**

- `TauCeti.HomologicalOrientation.ofFinrankEqZero`, `TauCeti.HomologicalOrientation.discreteTopology_of_finrank_eq_zero`, `TauCeti.HomologicalOrientation.finite_of_finrank_eq_zero`, and `TauCeti.HomologicalOrientation.simplicialVolume_of_finrank_eq_zero`: discrete topology, finiteness, canonical orientation, and exact evaluation $\|D\| = |D|$ in dimension $0$.
- `TauCeti.HomologicalOrientation.sphereZeroHomologicalOrientation`, `TauCeti.HomologicalOrientation.simplicialVolume_sphere_zero`, and `TauCeti.HomologicalOrientation.simplicialVolume_sphere_zero_pos`: $\|S^0\| = 2 > 0$.
- `TauCeti.HomologicalOrientation.euclideanSphereHomologicalOrientation`, `TauCeti.HomologicalOrientation.nonempty_homologicalOrientation_sphere_succ`, and `TauCeti.HomologicalOrientation.simplicialVolume_sphere_succ`: orientation witnesses and vanishing $\|S^{m + 1}\| = 0$ for positive-dimensional spheres.
- `AddCircle.compactSpaceOfNeZero`, `TauCeti.HomologicalOrientation.nonempty_homologicalOrientation_pi_addCircle`, `TauCeti.HomologicalOrientation.exists_chartedSpace_homologicalOrientation_pi_addCircle_of_pos`, and `TauCeti.HomologicalOrientation.simplicialVolume_pi_addCircle_succ`: compactness, orientation witnesses, and vanishing $\|T^{m + 1}\| = 0$ for positive-dimensional tori.

**Literature-linked results**

- *theorem, exact match* — Exact simplicial volume evaluations: ||D|| = |D| for compact 0-manifolds (||S^0|| = 2), ||S^n|| = 0 and ||T^n|| = 0 for all n >= 1. (5 declarations; Gromov 1982)

**Sources**: [Gromov 1982](https://doi.org/10.5802/pmihes.3), *Volume and bounded cohomology*; [Frigerio 2017](https://doi.org/10.1090/surv/227), *Bounded Cohomology of Discrete Groups*


### Moore Complexes, Cohomology Duals, and Non-Naturality of Universal Coefficient Splittings

`PaperLib.AlgebraicTopology.Singular.SingularHomology.MooreSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SingularHomology/MooreSpace.lean) · 42 public theorems · 23 definitions · 1,128 lines

For a nonzero integer $m$ and a degree $n \in \mathbb{Z}$, a cellular *Moore complex* $M(\mathbb{Z}/m\mathbb{Z}, n)$ is a two-term complex of free $\mathbb{Z}$-modules concentrated in degrees $n$ and $n + 1$ with boundary map $d_{n+1} = m \cdot \mathrm{id}_{\mathbb{Z}}$. Topologically, for $n \ge 1$ and $m \ge 2$, this models the reduced cellular chain complex of the Moore space obtained from $S^n$ by attaching an $(n+1)$-cell via a degree-$m$ map $S^n \to S^n$, sitting in the cofiber sequence $S^n \xrightarrow{\iota} M(\mathbb{Z}/m\mathbb{Z}, n) \xrightarrow{q} S^{n+1}$.

**Main definitions**

- `PaperLib.HomologicalComplex.sphereObj`, `PaperLib.HomologicalComplex.mooreObj`: degreewise objects of $\mathbb{Z}$-graded reduced sphere and Moore complexes.
- `PaperLib.HomologicalComplex.sphereChainComplex`, `PaperLib.HomologicalComplex.mooreChainComplex`, `PaperLib.HomologicalComplex.mooreIncl`, `PaperLib.HomologicalComplex.mooreQuot`: canonical $\mathbb{Z}$-graded sphere and Moore chain complexes and maps.
- `PaperLib.HomologicalComplex.sphereCochainComplex`, `PaperLib.HomologicalComplex.mooreCochainComplex`, `PaperLib.HomologicalComplex.mooreQuotDual`, `PaperLib.HomologicalComplex.mooreInclDual`: explicit $\mathbb{Z}$-graded sphere and Moore cochain complexes and maps defined directly by degreewise formulas modeling the $\mathrm{Hom}_{\mathbb{Z}}(-, \mathbb{Z})$ duals.
- `PaperLib.HomologicalComplex.mooreChainComplexHomologyIso`, `PaperLib.HomologicalComplex.mooreCochainComplexHomologyIso`: explicit identifications $H_n(M(\mathbb{Z}/m\mathbb{Z}, n)) \cong \mathbb{Z}/m\mathbb{Z}$ and $H^{n+1}(M(\mathbb{Z}/m\mathbb{Z}, n)) \cong \mathbb{Z}/m\mathbb{Z}$.
- `PaperLib.HomologicalComplex.sphereNatObj`, `PaperLib.HomologicalComplex.mooreNatObj`, `PaperLib.HomologicalComplex.sphereNatChainComplex`, `PaperLib.HomologicalComplex.mooreNatChainComplex`, `PaperLib.HomologicalComplex.mooreNatQuot`: canonical $\mathbb{N}$-graded sphere and Moore chain complexes and quotient chain map.

**Main results**

- `PaperLib.HomologicalComplex.splitting_not_natural_of_outer_zero`: general categorical obstruction showing that a short-complex morphism with vanishing outer components and nonzero middle component obstructs naturality of both retractions and sections of any splittings.
- `PaperLib.HomologicalComplex.moore_homology_cohomology_and_uct_nonnaturality`, `PaperLib.HomologicalComplex.moore_homology_cohomology_and_uct_nonnaturality_of_two_le`: general homology, cohomology, and cohomology UCT non-naturality theorems for cellular Moore triples.
- `PaperLib.HomologicalComplex.isZero_mooreChainComplex_homology_of_ne`, `PaperLib.HomologicalComplex.isZero_mooreCochainComplex_homology_of_ne`: vanishing of homology and cohomology of canonical Moore complexes outside the nontrivial degree.
- `PaperLib.HomologicalComplex.mooreChainComplex_homology_cohomology_and_uct_nonnaturality`, `PaperLib.HomologicalComplex.rp2_mooreChainComplex_uct_nonnaturality`: concrete instantiations for all nonzero non-units $m \in \mathbb{Z}$ and the $\mathbb{R}\mathrm{P}^2$ specialization $m = 2, n = 1$.
- `PaperLib.HomologicalComplex.isZero_mooreChainComplex_one_homology`, `PaperLib.HomologicalComplex.isZero_mooreCochainComplex_one_homology`, `PaperLib.HomologicalComplex.homologyMap_mooreQuotDual_one`, `PaperLib.HomologicalComplex.homologyMap_mooreIncl_one`: acyclicity and vanishing at $m = 1$, showing sharpness of the non-unit hypothesis.
- `PaperLib.HomologicalComplex.homologyMap_mooreNatQuot_eq_zero`, `PaperLib.HomologicalComplex.homologyMap_mooreNatQuot_tensor_ne_zero`, `PaperLib.HomologicalComplex.chainUniversalCoefficientSplitting_not_natural`: non-naturality of the retraction, section, and direct-sum decomposition of `chainUniversalCoefficientShortComplex` with $\mathbb{Z}/m\mathbb{Z}$ coefficients.

**Literature-linked results**

- *theorem, exact match* — Non-naturality of the Universal Coefficient Theorem splittings for cohomology and homology witnessed by Moore complexes M(Z/mZ, n). (6 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### The Universal Coefficient Theorem for Relative Singular Homology

`PaperLib.AlgebraicTopology.Singular.SingularHomology.RelativeUniversalCoefficient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SingularHomology/RelativeUniversalCoefficient.lean) · 34 public theorems · 15 definitions · 937 lines

Relative simplicial and singular chain complexes are cokernels of monomorphic subcomplex inclusions, so any additive functor `F : C ⥤ D` preserving coproducts and cokernels commutes canonically with relative chain complexes (`PaperLib.SSetPair.chainComplexObjMapIso`). Composing the algebraic chain universal coefficient comparison and `Tor_1` maps (`PaperLib.AlgebraicTopology.SingularHomology.ChainUniversalCoefficient`) with `C_•(Y, B; R) ⊗_k M ≅ C_•(Y, B; R ⊗_k M)` yields the **Universal Coefficient Theorem for relative singular homology** (`TopPair`) over a commutative ring `k`, proved under standard Lean axioms:

1. **Degree zero** (`PaperLib.TopPair.isIso_relSingularUniversalCoefficientMap_zero`, `PaperLib.TopPair.relSingularUniversalCoefficientZeroIso`, `PaperLib.TopPair.isIso_relSingularUniversalCoefficientUnitMap_zero`): for every topological pair `P = (Y, B)` and all `k`-modules `R` and `M`, `κ_0(P; R, M) : H_0(Y, B; R) ⊗_k M ⟶ H_0(Y, B; R ⊗_k M)` is a `k`-linear isomorphism, natural in `P`, `R`, and `M`.
2. **Hereditary coefficient rings** (`PaperLib.TopPair.relSingularUniversalCoefficientShortComplex_shortExact`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitShortComplex_shortExact`, `PaperLib.TopPair.relSingularUniversalCoefficientSplitting`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitSplitting`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitBiprodIso`): when every `k`-module has projective dimension at most `1`, for every projective `k`-module `R` (and specialized at `R = k` via the left unitor `k ⊗_k M ≅ M`) there is a split short exact sequence `0 ⟶ H_{m+1}(Y, B; k) ⊗_k M ⟶ H_{m+1}(Y, B; M) ⟶ Tor_1^k(M, H_m(Y, B; k)) ⟶ 0`, natural in morphisms of topological pairs and `k`-linear maps of coefficients.

**Main definitions**

- `PaperLib.SSetPair.chainComplexObjMapIso`: canonical chain isomorphism `F(C_•(Q; R)) ≅ C_•(Q; F(R))` for an additive functor `F` preserving coproducts and cokernels.
- `PaperLib.TopPair.relSingularUniversalCoefficientMap`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitMap`: relative singular universal coefficient comparison maps and their unit specializations at `R = k`.
- `PaperLib.TopPair.relSingularUniversalCoefficientZeroIso`: bundled degree-zero isomorphism `H_0(Y, B; R) ⊗_k M ≅ H_0(Y, B; R ⊗_k M)`.
- `PaperLib.TopPair.relSingularUniversalCoefficientToTor`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitToTor`: relative singular `Tor_1` projections over hereditary commutative rings.
- `PaperLib.TopPair.relSingularUniversalCoefficientShortComplex`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitShortComplex`, `PaperLib.TopPair.relSingularUniversalCoefficientShortComplexMap`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitShortComplexMap`: relative universal coefficient short complexes and their naturality morphisms in pairs and coefficients.
- `PaperLib.TopPair.relSingularUniversalCoefficientSplitting`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitSplitting`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitBiprodIso`: splittings and direct-sum decompositions over hereditary commutative rings.

**Main results**

- `PaperLib.SSetPair.map_chainComplexPi_comp_chainComplexObjMapIso_hom`, `PaperLib.SSetPair.chainComplexPi_comp_chainComplexObjMapIso_inv`, `PaperLib.SSetPair.chainComplexObjMapIso_hom_naturality`, `PaperLib.SSetPair.chainComplexObjMapIso_inv_naturality`, `PaperLib.SSetPair.chainComplexTensorRightIso_hom_coeff_naturality`, `PaperLib.SSetPair.chainComplexTensorRightIso_inv_coeff_naturality`: compatibility with quotient projections, pair naturality, and bifunctorial coefficient naturality for relative simplicial chains.
- `PaperLib.TopPair.singularHomologyMap_comp_coeffMap`: commutation of pair maps and coefficient maps in relative singular homology.
- `PaperLib.TopPair.relSingularUniversalCoefficientMap_naturality`, `PaperLib.TopPair.relSingularUniversalCoefficientMap_coeff_naturality`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitMap_naturality`: naturality of the relative comparison maps in pairs and coefficients.
- `PaperLib.TopPair.isIso_relSingularUniversalCoefficientMap_zero`, `PaperLib.TopPair.isIso_relSingularUniversalCoefficientUnitMap_zero`: unconditional degree-zero isomorphisms.
- `PaperLib.TopPair.projective_singularChainComplex_X`: projectivity of relative singular chain modules for projective coefficients.
- `PaperLib.TopPair.relSingularUniversalCoefficientShortComplex_shortExact`, `PaperLib.TopPair.isSplitMono_relSingularUniversalCoefficientMap`, `PaperLib.TopPair.relSingularUniversalCoefficientUnitShortComplex_shortExact`, `PaperLib.TopPair.isSplitMono_relSingularUniversalCoefficientUnitMap`: short exactness and split monomorphism theorems over hereditary commutative rings.

**Sources**: [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; Hatcher 2002, *Algebraic topology*


### Regular Maps, Regular Cycles, and Steenrod Homology

`PaperLib.AlgebraicTopology.Singular.SteenrodHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SteenrodHomology.lean) · 18 public theorems · 33 definitions · 1,493 lines

This module develops Steenrod homology $\tilde{H}_n^{\mathrm{st}}(X; R)$ on pseudometric spaces following Steenrod (1940) and Ferry (1995) under standard Lean axioms:

1. **Regular vertex maps and regular cycles** (`AbstractSimplicialComplex.IsRegularVertexMap`, `Metric.RegularChain`, `Metric.RegularCycle`): locally finite abstract simplicial complexes equipped with vertex maps $f : V \to X$ whose simplices have asymptotically vanishing diameter and locally finite oriented chains/cycles over a ring $R$.
2. **Regular homology and reduced Steenrod homology** (`Metric.RegularCycle.IsRegularlyHomologous`, `Metric.RegularCycleHomology`, `Metric.ReducedSteenrodHomology`): quotient $R$-module $\tilde{H}_n^{\mathrm{st}}(X; R) = H_{n+1}^{\mathrm{reg}}(X; R)$ with single-cycle representability, functoriality under uniformly continuous maps, equivariant $R[G]$-module structure under isometric group actions, vanishing of unshifted $H_0^{\mathrm{reg}}(X; R)$ via infinite ray forests, and nontriviality of $\tilde{H}_0^{\mathrm{st}}(S^0; R)$ on the two-point unit $0$-sphere $S^0 \subseteq \mathbb{R}$.

**Main definitions**

- `AbstractSimplicialComplex.IsRegularVertexMap`, `Metric.RegularChain`, `Metric.RegularCycle`, `Metric.disjointUnionComplex`, `Metric.RegularCycle.IsRegularlyHomologous`, `Metric.RegularCycleHomology`, `Metric.ReducedSteenrodHomology`, `Metric.RegularCycle.mapUniform`, `Metric.RegularCycleHomology.mapUniformContinuous`, `Metric.reducedSteenrodHomologyModuleOfUniformSMul`, `Metric.reducedSteenrodHomologyModuleMonoidAlgebra`.

**Main results**

- `Metric.isLocallyFinite_disjointUnionComplex`, `Metric.isRegularVertexMap_disjointUnionComplex`, `Metric.RegularCycleHomology.mapUniformContinuous_homologyClass`, `Metric.reducedSteenrodHomologyModuleOfUniformSMul_single_smul`, `Metric.subsingleton_regularCycleHomology_zero`, `Metric.subsingleton_reducedSteenrodHomology_of_isEmpty`, `Metric.nontrivial_reducedSteenrodHomology_sphere_zero`.

**Literature-linked results**

- *theorem, close match* — Uniformly continuous functoriality, single-cycle representability, vanishing of unshifted H_0^reg, and nontriviality of H~_0^st(S^0; R). (4 declarations; Ferry 1995)

**Sources**: [Steenrod 1940](https://doi.org/10.2307/1968863), *Regular Cycles of Compact Metric Spaces*; [Ferry 1995](https://doi.org/10.1017/cbo9780511629365.006), *Remarks on Steenrod homology*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Module Inverse Limits, Hom–Colimit Duality, and Exact Diagram Chasing

`PaperLib.AlgebraicTopology.Singular.SteenrodHomology.LimitDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SteenrodHomology/LimitDuality.lean) · 61 public theorems · 19 definitions · 925 lines

This module develops the reusable algebraic infrastructure for inverse limits of modules over arbitrary preorders, direct cocones, Rotman's Hom–colimit duality isomorphism $\mathrm{Hom}_R(\varinjlim_i A_i, G) \simeq_R \varprojlim_i \mathrm{Hom}_R(A_i, G)$, short exact sequences of linear maps, and the general Four and Five Lemmas for $R$-modules.

**Main definitions**

- **Inverse limits of $R$-modules**: `PaperLib.AlgebraicTopology.InverseLimit`, `PaperLib.AlgebraicTopology.inverseLimitMk`, `PaperLib.AlgebraicTopology.inverseLimitProj`, `PaperLib.AlgebraicTopology.InverseLimit.lift`, `PaperLib.AlgebraicTopology.InverseLimit.map`, `PaperLib.AlgebraicTopology.InverseLimit.equivOfEquiv`.
- **Direct cocones and Hom–colimit duality**: `PaperLib.AlgebraicTopology.dualTransition`, `PaperLib.AlgebraicTopology.DirectCocone`, `PaperLib.AlgebraicTopology.directCoconeLinearEquivInverseLimit`, `PaperLib.AlgebraicTopology.IsDirectColimitOn`, `PaperLib.AlgebraicTopology.IsDirectColimitOn.desc`, `PaperLib.AlgebraicTopology.IsDirectColimitOn.homLinearEquivInverseLimit`.
- **Short exact sequences and equivalences**: `PaperLib.AlgebraicTopology.IsShortExact`, `PaperLib.AlgebraicTopology.linearEquivOfExactZero`, `PaperLib.AlgebraicTopology.linearEquivOfExactSubsingleton`, `PaperLib.AlgebraicTopology.IsShortExact.linearEquivOfSubsingletonLeft`, `PaperLib.AlgebraicTopology.IsShortExact.linearEquivOfSubsingletonRight`, `PaperLib.AlgebraicTopology.IsShortExact.linearEquivOfZeroLeft`, `PaperLib.AlgebraicTopology.fiveLemmaLinearEquiv`.

**Main results**

- **Inverse limit universal property**: `PaperLib.AlgebraicTopology.mem_inverseLimit_iff`, `PaperLib.AlgebraicTopology.inverseLimit_ext`, `PaperLib.AlgebraicTopology.transition_inverseLimitProj`, `PaperLib.AlgebraicTopology.InverseLimit.inverseLimitProj_comp_lift`, `PaperLib.AlgebraicTopology.InverseLimit.eq_lift_of_proj_comp`.
- **Rotman's Hom–colimit duality**: `PaperLib.AlgebraicTopology.IsDirectColimitOn.of_linearEquiv_colim`, `PaperLib.AlgebraicTopology.IsDirectColimitOn.of_linearEquiv_target`, `PaperLib.AlgebraicTopology.IsDirectColimitOn.desc_comp_colimMap`, `PaperLib.AlgebraicTopology.IsDirectColimitOn.hom_ext`.
- **Exact sequence algebra and the Four and Five Lemmas**: `PaperLib.AlgebraicTopology.injective_of_exact_of_eq_zero`, `PaperLib.AlgebraicTopology.injective_of_exact_of_subsingleton`, `PaperLib.AlgebraicTopology.surjective_of_exact_of_eq_zero`, `PaperLib.AlgebraicTopology.surjective_of_exact_of_subsingleton`, `PaperLib.AlgebraicTopology.bijective_of_exact_of_eq_zero`, `PaperLib.AlgebraicTopology.bijective_of_exact_of_subsingleton`, `PaperLib.AlgebraicTopology.eq_zero_of_exact_of_flanking_zero`, `PaperLib.AlgebraicTopology.subsingleton_of_exact_of_flanking_subsingleton`, `PaperLib.AlgebraicTopology.isShortExact_iff`, `PaperLib.AlgebraicTopology.fourLemma_injective`, `PaperLib.AlgebraicTopology.fourLemma_surjective`, `PaperLib.AlgebraicTopology.fiveLemma_bijective`.

**Literature-linked results**

- *theorem, exact match* — Explicit inverse limits, direct colimit duality Hom(colim A_i, G) ≃ lim Hom(A_i, G), short exact sequences, and the Five Lemma isomorphism. (7 declarations; Rotman 2008; Weibel 1994)
- *theorem, exact match* — Universal properties of inverse limits and direct colimits alongside the Four and Five Lemmas. (5 declarations; Rotman 2008; Eilenberg & Steenrod 1952)

**Sources**: [Rotman 2008](https://doi.org/10.1007/b98977), *An Introduction to Homological Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Regular Homology Invariance and Reductions for Steenrod Homology

`PaperLib.AlgebraicTopology.Singular.SteenrodHomologyMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SteenrodHomologyMaps.lean) · 18 public theorems · 9 definitions · 1,277 lines

This module establishes core invariance and reduction theorems for regular cycles in Steenrod homology (`_root_.Metric.RegularCycle`, `_root_.Metric.RegularCycle.IsRegularlyHomologous`) over arbitrary rings and pseudometric/metric spaces under standard Lean axioms:

1. **Asymptotically close regular maps** (`PaperLib.Metric.RegularCycle.isRegularlyHomologous_of_asymptoticallyClose`): two regular vertex maps `f₁, f₂ : V → X` with `dist (f₁ v) (f₂ v) → 0` off finite sets induce regularly homologous cycles from the same locally finite cycle `z`.
2. **Additivity on a shared complex** (`PaperLib.Metric.RegularCycle.isRegularlyHomologous_add_sameComplex`): summing two cycles on a shared complex `K` is regularly homologous to their disjoint-union sum `addCycle`.
3. **Proper simplicial mapping cylinder** (`PaperLib.Metric.isRegularVertexMap_comp_of_isProperVertexMap`, `PaperLib.Metric.RegularCycle.isRegularlyHomologous_of_properMap`): pushing a locally finite cycle forward along a proper simplicial map preserves regular homology class.
4. **Non-constant connected-component restriction** (`PaperLib.Metric.simplicialAdj`, `PaperLib.Metric.sameSimplicialComponent`, `PaperLib.Metric.nonConstComponentPred`, `PaperLib.Metric.inducedSubcomplex`, `PaperLib.Metric.countable_nonConstComponent`, `PaperLib.Metric.restrictChain`, `PaperLib.Metric.locallyFiniteBoundary_restrictChain`, `PaperLib.Metric.RegularCycle.restrictNonConst`, `PaperLib.Metric.RegularCycle.isRegularlyHomologous_restrictNonConst`): on a metric space, every regular cycle is regularly homologous to its restriction to connected components on which the vertex map is non-constant, and that restricted complex has a countable vertex set.

**Main definitions**

- `PaperLib.Metric.simplicialAdj`, `PaperLib.Metric.sameSimplicialComponent`, `PaperLib.Metric.nonConstComponentPred`, `PaperLib.Metric.inducedSubcomplex`, `PaperLib.Metric.restrictChain`, `PaperLib.Metric.RegularCycle.restrictNonConst`: simplicial connected components, non-constant component restriction, and induced subcomplex chain maps.

**Main results**

- `PaperLib.Metric.RegularCycle.isRegularlyHomologous_of_asymptoticallyClose`: invariance of regular homology under asymptotically close regular maps.
- `PaperLib.Metric.RegularCycle.isRegularlyHomologous_add_sameComplex`: additivity of regular cycles on a shared complex.
- `PaperLib.Metric.isRegularVertexMap_comp_of_isProperVertexMap`, `PaperLib.Metric.RegularCycle.isRegularlyHomologous_of_properMap`: proper simplicial mapping cylinder invariance.
- `PaperLib.Metric.countable_nonConstComponent`, `PaperLib.Metric.locallyFiniteBoundary_restrictChain`, `PaperLib.Metric.RegularCycle.isRegularlyHomologous_restrictNonConst`: countable non-constant component reduction on metric spaces.

**Literature-linked results**

- *theorem, exact match* — Invariance of regular homology classes under asymptotically close regular vertex maps, shared-complex addition, and proper simplicial maps. (3 declarations; Steenrod 1940)
- *theorem, close match* — Reduction of regular cycles in metric spaces to countably supported non-constant connected components. (3 declarations; Bestvina 1996)

**Sources**: [Steenrod 1940](https://doi.org/10.2307/1968863), *Regular Cycles of Compact Metric Spaces*; [Bestvina 1996](https://doi.org/10.1307/mmj/1029005393), *Local homology properties of boundaries of groups*; [Eilenberg & Steenrod 1952](https://doi.org/10.1515/9781400877492), *Foundations of Algebraic Topology*


### Small Chains for Affinely Stable Subcomplexes

`PaperLib.AlgebraicTopology.Singular.SubcomplexSmallChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/SubcomplexSmallChains.lean) · 13 public theorems · 11 definitions · 672 lines

Let `X` be a topological space, `U` an open cover of `X`, and `S` an affinely stable subcomplex (`SSet.Subcomplex.IsAffineStable`) of the singular simplicial set `TopCat.toSSet.obj X`. This module constructs the small-chain deformation retraction and homology/cohomology quasi-isomorphisms from the chain complex of `S` onto the chain complex of the subcomplex `S ⊓ X.smallSingularSubcomplex U` of simplices of `S` subordinate to `U`.

**Main declarations**

- `SSet.Subcomplex.IsAffineStable.inf`, `SSet.Subcomplex.instIsAffineStableInf`, `SSet.Subcomplex.IsAffineStable.inf_smallSingularSubcomplex`
- `SSet.Subcomplex.subcomplexSmallApprox`, `SSet.Subcomplex.subcomplexSmallApproxHomotopy`
- `SSet.Subcomplex.homOfLE_comp_subcomplexSmallApprox`
- `SSet.Subcomplex.subcomplexSmallRetraction`, `SSet.Subcomplex.subcomplexSmallRetraction_comp_homOfLE`, `SSet.Subcomplex.homOfLE_comp_subcomplexSmallRetraction`
- `SSet.Subcomplex.subcomplexSmallChainHomotopyEquiv`, `SSet.Subcomplex.subcomplexSmallChainHomotopyEquiv_hom`, `SSet.Subcomplex.subcomplexSmallChainHomotopyEquiv_inv`
- `SSet.Subcomplex.subcomplexSmallHomologyIso`, `SSet.Subcomplex.subcomplexSmallHomologyIso_hom`, `SSet.Subcomplex.subcomplexSmallHomologyIso_inv`, `SSet.Subcomplex.isIso_homologyMap_inf_smallSingularSubcomplex_homOfLE`, `SSet.Subcomplex.quasiIso_chainComplexMap_inf_smallSingularSubcomplex_homOfLE`
- `SSet.Subcomplex.subcomplexSmallCohomologyIso`, `SSet.Subcomplex.subcomplexSmallCohomologyIso_hom`, `SSet.Subcomplex.quasiIso_cochainComplexMap_inf_smallSingularSubcomplex_homOfLE`

**Literature-linked results**

- *theorem, close match* — Barycentric-subdivision small-chain quasi-isomorphisms on homology and cohomology restricted to affinely stable singular subcomplexes. (4 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


### Singular Homology Transfer, Maschke Splitting, and Quotient Covering Invariants

`PaperLib.AlgebraicTopology.Singular.Transfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/Transfer.lean) · 55 public theorems · 13 definitions · 975 lines

Building on `TauCeti.AlgebraicTopology.Singular.Transfer`, `Coinvariants`, and `Invariants`, this module develops degree-wise singular homology transfer `H_n(B; R) ⟶ H_n(E; R)` for finite-fiber covering maps `p : E ⟶ B`, normalized transfer sections when `d • 𝟙 R` is invertible, identity and tower functoriality, Cartesian pullback base change on chains and homology, deck invariance and torsion/norm annihilation, Maschke kernel-sequence splittings and binary biproducts `H_n(E; R) ≅ H_n(B; R) ⊞ kernel p_*`, division-ring Betti monotonicity `b_n(B; K) ≤ b_n(E; K)`, explicit `G`-invariant submodule equivalences `H_n(B; M) ≃ₗ[k] H_n(E; M)^G` with idempotent Reynolds projections, and two-sheeted sphere/circle quotient covering witnesses.

**Main declarations**

- `IsCoveringMap.singularHomologyTransfer`, `IsCoveringMap.normalizedSingularHomologyTransfer`
- `IsCoveringMap.singularTransfer_id`, `IsCoveringMap.singularHomologyTransfer_id`, `IsCoveringMap.singularHomologyTransfer_comp`, `IsCoveringMap.singularTransfer_pullback`, `IsCoveringMap.singularHomologyTransfer_pullback`
- `IsCoveringMap.singularHomologyTransfer_comp_map_of_comp_eq`, `IsCoveringMap.singularHomologyTransfer_comp_map`, `IsCoveringMap.nsmul_eq_zero_of_mem_ker_singularHomologyTransfer`, `IsQuotientCoveringMap.map_comp_singularHomologyTransfer`, `IsQuotientCoveringMap.sum_deck_eq_zero_of_mem_ker_singularHomologyMap`
- `IsCoveringMap.normalizedSingularHomologyTransfer_comp_map`, `IsCoveringMap.isSplitMono_singularHomologyTransfer`, `IsCoveringMap.isSplitEpi_singularHomologyMap`, `IsCoveringMap.singularHomologyKernelSplitting`, `IsCoveringMap.singularHomologySplittingIso`, `IsCoveringMap.bettiNumber_le_of_ne_zero`
- `IsQuotientCoveringMap.singularHomologyInvariantSubmodule`, `IsQuotientCoveringMap.singularHomologyInvariantLinearEquiv`, `IsQuotientCoveringMap.reynoldsHomologyProj`, `IsQuotientCoveringMap.range_reynoldsHomologyProj`, `IsQuotientCoveringMap.ker_reynoldsHomologyProj`
- `TauCeti.RealProjectiveSpace.bettiNumber_rat_two_lt_sphere`, `TauCeti.bettiNumber_rat_circle_one`, `TauCeti.not_surjective_singularHomologyMap_circle_sq_int`

**Literature-linked results**

- *theorem, exact match* — Functoriality, base change, p_* ∘ tau = d, Maschke splitting, Betti monotonicity, and deck-invariant identification for finite covering transfers. (8 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Wang Short Exact Splitting, Betti Numbers, and Euler Characteristic

`PaperLib.AlgebraicTopology.Singular.WangSequence.Betti` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/WangSequence/Betti.lean) · 32 public theorems · 6 definitions · 520 lines

This module develops the algebraic Wang short exact decomposition of mapping-torus homology over an arbitrary ring `k`, direct-sum splitting over any division ring `K`, singular Betti-number formulas for `TauCeti.MappingTorus φ`, and vanishing of the alternating Betti Euler sum.

**Main declarations**

- `TauCeti.MappingTorus.ker_homologyMap_fibreInclusionChainMap_ring`, `TauCeti.MappingTorus.range_homologyMap_fibreInclusionChainMap_ring`, `TauCeti.MappingTorus.range_wangδ_eq_ker`, `TauCeti.MappingTorus.wangCokernelZeroLinearEquiv`, `TauCeti.MappingTorus.wangCokernelInclusion`, `TauCeti.MappingTorus.wangδToKer`, `TauCeti.MappingTorus.wangShortComplex`, `TauCeti.MappingTorus.wangShortComplex_shortExact`, `TauCeti.MappingTorus.wangSuccLinearEquiv`: degree-zero coinvariants, higher Wang short exact sequences over any ring `k`, and direct-sum splitting over any division ring `K`.
- `TauCeti.MappingTorus.finite_homology_zero`, `TauCeti.MappingTorus.bettiNumber_zero`, `TauCeti.MappingTorus.finite_homology_succ`, `TauCeti.MappingTorus.bettiNumber_succ`, `TauCeti.MappingTorus.bettiNumber_zero_of_monodromy_eq_id`, `TauCeti.MappingTorus.bettiNumber_succ_of_monodromy_eq_id`, `TauCeti.MappingTorus.homologyMap_monodromyChainMap_of_homotopic_id`, `TauCeti.MappingTorus.bettiNumber_zero_of_homotopic_id`, `TauCeti.MappingTorus.bettiNumber_succ_of_homotopic_id`, `TauCeti.MappingTorus.isZero_homology_of_gt`, `TauCeti.MappingTorus.alternating_sum_bettiNumber_eq_zero`, `TauCeti.MappingTorus.finsum_alternating_bettiNumber_eq_zero`: Betti formulas and vanishing of the homological Euler characteristic.

**Literature-linked results**

- *theorem, close match* — Exactness of the Wang short exact sequence for fiber bundles over S^1 (mapping tori), Betti-number formulas, and vanishing Euler characteristic. (5 declarations; Wang 1949)

**Sources**: [Wang 1949](https://doi.org/10.1215/s0012-7094-49-01603-8), *The homology groups of the fibre bundles over a sphere*; Hatcher 2002, *Algebraic topology*


### Cohomological Wang Sequence, Bijectivity, and Sharpness for Mapping Tori

`PaperLib.AlgebraicTopology.Singular.WangSequence.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/WangSequence/Cohomology.lean) · 20 public theorems · 10 definitions · 666 lines

This module develops the cohomological Wang exact sequence of a mapping torus `TauCeti.MappingTorus φ` for an arbitrary topological space `F` and homeomorphism `φ : F ≃ₜ F`, establishes bijectivity of `𝟙 - φ^*` on positive-degree and reduced integral singular cohomology when `F` is path-connected and `M_φ` has the integral cohomology of a circle, and proves sharpness of the path-connectedness hypothesis on the discrete two-point swap `boolSwap`.

**Main definitions**

- `PaperLib.MappingTorus.cylinderCohomologyIso`: cylinder homotopy isomorphism `H^q(F; R, k, M) ≅ H^q(F × ℝ; R, k, M)`.
- `PaperLib.MappingTorus.cohomologicalWangIncl`: fiber-inclusion pullback `i^* : H^q(M_φ; R, k, M) ⟶ H^q(F; R, k, M)`.
- `PaperLib.MappingTorus.cohomologicalWangEndo`: monodromy variation endomorphism `𝟙 - φ^* : H^q(F; R, k, M) ⟶ H^q(F; R, k, M)`.
- `PaperLib.MappingTorus.cohomologicalWangδ`: connecting coboundary `δ^q : H^q(F; R, k, M) ⟶ H^{q+1}(M_φ; R, k, M)` of the infinite cyclic cover.
- `PaperLib.MappingTorus.boolSwap`: the swap homeomorphism `τ(b) = !b` on discrete `Bool`.

**Main results**

- `PaperLib.MappingTorus.mono_cohomologicalWangIncl_zero`, `PaperLib.MappingTorus.cohomologicalWangIncl_comp_endo`, `PaperLib.MappingTorus.cohomologicalWangEndo_comp_δ`, `PaperLib.MappingTorus.cohomologicalWangδ_comp_incl`, `PaperLib.MappingTorus.cohomologicalWang_exact₁`, `PaperLib.MappingTorus.cohomologicalWang_exact₂`, `PaperLib.MappingTorus.cohomologicalWang_exact₃`, `PaperLib.MappingTorus.id_sub_singularCohomologyMap_zero_eq_zero`: exactness of the cohomological Wang sequence and vanishing of `𝟙 - φ^*` in degree `0` on path-connected fibers.
- `PaperLib.MappingTorus.isAddTorsionFree_singularCohomology_one_uliftInt`, `PaperLib.MappingTorus.singularCohomology_zero_iso_of_pathConnectedSpace`, `PaperLib.MappingTorus.isIso_id_sub_singularCohomologyMap_of_mappingTorus`, `PaperLib.MappingTorus.isIso_id_sub_reducedSingularCohomologyMap_of_mappingTorus`: torsion-freeness of `H^1(F; ℤ)` and bijectivity of `𝟙 - φ^*` on `H^q(F; ℤ)` (`q ≥ 1`) and `H̃^q(F; ℤ)` (`q ≥ 0`) for path-connected fibers over circle-cohomology mapping tori.
- `PaperLib.MappingTorus.not_pathConnectedSpace_bool`, `PaperLib.MappingTorus.singularCohomology_zero_mappingTorus_boolSwap`, `PaperLib.MappingTorus.singularCohomology_one_mappingTorus_boolSwap`, `PaperLib.MappingTorus.isZero_singularCohomology_mappingTorus_boolSwap_of_ge_two`, `PaperLib.MappingTorus.not_isIso_id_sub_reducedSingularCohomologyMap_boolSwap_zero`: sharpness of the path-connectedness hypothesis on `boolSwap`.

**Literature-linked results**

- *theorem, related* — Cohomological Wang operators and exact sequence 0 → H⁰(M_φ) → H⁰(F) →^{id - φ^*} H⁰(F) →^δ H¹(M_φ) → ⋯ of a mapping torus M_φ. (12 declarations; Wang 1949; Hatcher 2002)
- *theorem, close match* — Torsion-freeness of H¹(F; ℤ) and bijectivity of id - φ^* on positive-degree and reduced integral singular cohomology when F is path-connected and M_φ has circle cohomology. (4 declarations; Milnor 1969)
- *theorem, related* — Sharpness witness showing that path-connectedness of F cannot be omitted: the discrete two-point swap boolSwap has circle cohomology for M_{boolSwap} while id - boolSwap^* on H̃⁰(Bool; ℤ) is multiplication by 2. (6 declarations; Hatcher 2002)

**Sources**: [Wang 1949](https://doi.org/10.1215/s0012-7094-49-01603-8), *The homology groups of the fibre bundles over a sphere*; Hatcher 2002, *Algebraic topology*; [Milnor 1969](https://doi.org/10.1515/9781400881819), *Singular Points of Complex Hypersurfaces*


### Wang Chain Mapping-Cone Quasi-Isomorphism

`PaperLib.AlgebraicTopology.Singular.WangSequence.MappingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/WangSequence/MappingCone.lean) · 2 public theorems · 12 definitions · 595 lines

This module proves that the canonical chain morphism `TauCeti.MappingTorus.wangMappingConeMap φ R` from the algebraic mapping cone of `𝟙 - φ_*` on `C_•(F; R)` to the singular chain complex `C_•(TauCeti.MappingTorus φ; R)` is a quasi-isomorphism for every topological space `F`, homeomorphism `φ : F ≃ₜ F`, and coefficient object `R` in an abelian category `A` with small coproducts.

**Main results**

- `PaperLib.MappingTorus.quasiIso_wangMappingConeMap`: `TauCeti.MappingTorus.wangMappingConeMap φ R` is a quasi-isomorphism.
- `PaperLib.MappingTorus.instQuasiIsoWangMappingConeMap`: scoped typeclass instance registering `TauCeti.MappingTorus.wangMappingConeMap φ R` as a quasi-isomorphism.
- `PaperLib.MappingTorus.isIso_homologyMap_wangMappingConeMap`: in every degree `n : ℕ`, `TauCeti.MappingTorus.wangMappingConeMap φ R` induces an isomorphism on homology.

**Sources**: Hatcher 2002, *Algebraic topology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Wang Sequence, Monodromy Fixed-Coinvariant Exact Bridge, and JSJ Torus Bundles

`PaperLib.AlgebraicTopology.Singular.WangSequence.MappingTorusWang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/WangSequence/MappingTorusWang.lean) · 58 public theorems · 14 definitions · 1,184 lines

This module develops an algebraic-topological bridge between the Wang sequence of a mapping torus `TauCeti.MappingTorus φ`, semiconjugacy naturality of the Wang connecting morphism `wangδ` and fiber inclusion `wangInclusion`, the monodromy-fixed submodule paired with `Betti`'s coinvariant-to-invariant short exact sequence over arbitrary rings, and explicit homology calculations for torus-fibered mapping tori `Circle × Circle ≃ₜ Circle × Circle` induced by `GL (Fin 2) ℤ` and `TauCeti.torusGluing`, including Sol/Anosov and Nil/Dehn-twist JSJ torus-bundle witnesses.

**Main declarations**

- `wangInclusion_eq_homologyMap_fibreInclusionChainMap`: equality between `wangInclusion` and `homologyMap (fibreInclusionChainMap φ R)`, together with `monodromy_comp_wangInclusion`, `wangInclusion_comp_wangδ`, `wang_exact_shortComplex`, `coverChainMap_eq_cylinder_comp_wangInclusion`, and `singularChainHomotopy_homologyMap_eq`.
- `PaperLib.AlgebraicTopology.MappingTorusWang.wangδ_naturality_semiconj`, `PaperLib.AlgebraicTopology.MappingTorusWang.wangInclusion_naturality_semiconj`, `PaperLib.AlgebraicTopology.MappingTorusWang.wangEndomorphism_naturality_semiconj`, `PaperLib.AlgebraicTopology.MappingTorusWang.monodromy_naturality_semiconj`, `PaperLib.AlgebraicTopology.MappingTorusWang.wangMappingConeMap_homologyMap_naturality`: naturality of the Wang sequence under continuous maps `g : C(F, G)` satisfying `Function.Semiconj g φ ψ`.
- `PaperLib.AlgebraicTopology.MappingTorusWang.monodromyFixed`, `PaperLib.AlgebraicTopology.MappingTorusWang.wangCokernelInclusion_mk_eq_wangInclusion`, `PaperLib.AlgebraicTopology.MappingTorusWang.monodromyFixed_wangCokernel_exact`: characterization of monodromy-fixed fiber homology and exactness of `Betti`'s coinvariant-to-invariant short exact sequence over any ring `k`, together with `wangCokernelEquiv` compatibility over a commutative ring and `Mono`/`Epi`/`IsIso` criteria for `wangInclusion`.
- `PaperLib.AlgebraicTopology.MappingTorusWang.torusHomeomorphMonodromyFixedEquiv`, `PaperLib.AlgebraicTopology.MappingTorusWang.torusHomeomorphWangCokernelEquiv`, `PaperLib.AlgebraicTopology.MappingTorusWang.torusGluingMonodromyFixedEquiv`: explicit identification of monodromy invariants and Wang coinvariants for `GL (Fin 2) ℤ` and `TauCeti.torusGluing` actions on `Circle × Circle`.
- Concrete Sol/Anosov (`!![2, 1; 1, 1]`) and Nil/Dehn-twist (`!![1, 2; 0, 1]`) JSJ torus-bundle witnesses.

**Literature-linked results**

- *theorem, broader than source* — Wang exact sequence ⋯ → H_n(F) →^{id - φ_*} H_n(F) →^{i_*} H_n(M_φ) →^{∂} H_{n-1}(F) → ⋯ of a mapping torus M_φ, naturality under semiconjugacies, and induced coinvariant-to-invariant short exact sequence. (8 declarations; Wang 1949)
- *theorem, related* — Homology invariants, monodromy-fixed/cokernel lattices, determinant torsion count |det(I - A)|, and explicit Anosov (Sol) and Dehn-twist (Nil) GL₂(ℤ) torus-bundle witnesses. (7 declarations; Scott 1983)

**Sources**: [Wang 1949](https://doi.org/10.1215/s0012-7094-49-01603-8), *The homology groups of the fibre bundles over a sphere*; [Scott 1983](https://doi.org/10.1112/blms/15.5.401), *The Geometries of 3-Manifolds*; Hatcher 2002, *Algebraic topology*


### Conjugacy Symmetries and Surface Witnesses for Mapping Tori

`PaperLib.AlgebraicTopology.Singular.WangSequence.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Singular/WangSequence/Symmetry.lean) · 37 public theorems · 5 definitions · 511 lines

This module establishes conjugacy and circle orientation-reversal symmetries for mapping tori `TauCeti.MappingTorus φ` on spaces, singular homology, and Betti numbers, together with concrete two-torus and `TauCeti.KleinBottle` Betti-number and Euler-sum witnesses over `ℚ` and `ZMod 2`.

**Main declarations**

- `TauCeti.MappingTorus.semiconjHomeomorph`, `TauCeti.MappingTorus.semiconjSingularHomologyIso`, `TauCeti.MappingTorus.wangInclusion_comp_semiconjSingularHomologyIso_hom`, `TauCeti.MappingTorus.conjSingularHomologyIso`, `TauCeti.MappingTorus.wangInclusion_comp_conjSingularHomologyIso_hom`, `TauCeti.MappingTorus.invSingularHomologyIso`, `TauCeti.MappingTorus.wangInclusion_comp_invSingularHomologyIso_hom`, `TauCeti.MappingTorus.bettiNumber_eq_of_semiconj`, `TauCeti.MappingTorus.bettiNumber_conj`, `TauCeti.MappingTorus.bettiNumber_inv`: conjugacy and orientation-reversal symmetries.
- `TauCeti.MappingTorus.homologyMap_monodromyChainMap_circleInvHomeomorph`, `TauCeti.MappingTorus.bettiNumber_refl_circle_zero`, `TauCeti.MappingTorus.bettiNumber_refl_circle_one`, `TauCeti.MappingTorus.bettiNumber_refl_circle_two`, `TauCeti.MappingTorus.alternating_sum_bettiNumber_refl_circle`, `TauCeti.MappingTorus.bettiNumber_rat_kleinBottle_zero`, `TauCeti.MappingTorus.bettiNumber_rat_kleinBottle_one`, `TauCeti.MappingTorus.bettiNumber_rat_kleinBottle_two`, `TauCeti.MappingTorus.alternating_sum_bettiNumber_rat_kleinBottle`, `TauCeti.MappingTorus.bettiNumber_zmod_two_kleinBottle_zero`, `TauCeti.MappingTorus.bettiNumber_zmod_two_kleinBottle_one`, `TauCeti.MappingTorus.bettiNumber_zmod_two_kleinBottle_two`, `TauCeti.MappingTorus.alternating_sum_bettiNumber_zmod_two_kleinBottle`: two-torus and `TauCeti.KleinBottle` witnesses over `ℚ` and `ZMod 2`.

**Literature-linked results**

- *theorem, close match* — Conjugacy and orientation-reversal invariance of mapping-torus Betti numbers and explicit Klein bottle homology over Q and Z/2Z. (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*


