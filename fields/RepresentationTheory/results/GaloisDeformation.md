# Galois Deformation

Area `PaperLib.RepresentationTheory.GaloisDeformation` of DeepMind's PaperLib: 4 modules, 242 public theorems, 39 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryDuality` | 31 | Borel–Serre Boundary Exactness, Eisenstein Cohomology, and Lagrangian Duality |
| `InfinitesimalLift` | 59 | Infinitesimal Matrix Deformations and Adjoint One-Cocycles |
| `MazurTangent` | 70 | Polarized Matrix Submodules, Tangent Excess, and Mazur Reduced Tangent Spaces |
| `Modularity` | 82 | Hasse–Weil Newform Elimination, Level Lowering, and Jacquet–Langlands Transfer |

### Borel–Serre Boundary Exactness, Eisenstein Cohomology, and Lagrangian Duality

`PaperLib.RepresentationTheory.GaloisDeformation.BoundaryDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisDeformation/BoundaryDuality.lean) · 31 public theorems · 3 definitions · 508 lines

This module develops the linear-algebraic and cohomological framework of the Borel–Serre boundary exact sequence, Hecke-invariant inner and Eisenstein cohomology submodules, right orthogonal complements under bilinear pairings, Lagrangian submodules, and the Poincaré–Lefschetz boundary Lagrangian theorem:

1. **Borel–Serre boundary exactness and Hecke invariance**: the exactness predicate `Function.IsBoundaryExact` on a boundary triple $(\iota_q, r_q, \delta_q)$, kernel-range identities identifying $\mathrm{im}(\iota_q) = \ker(r_q)$ (inner cohomology) and $\mathrm{im}(r_q) = \ker(\delta_q)$ (Eisenstein cohomology), stability of $\ker(r_q)$ and $\mathrm{im}(r_q)$ under intertwined endomorphisms $r_q \circ T = T_{\mathrm{bd}} \circ r_q$, and the finite-dimensional dimension decomposition $\dim_K H = \dim_K \mathrm{im}(\iota_q) + \dim_K \ker(\delta_q)$.
2. **Right orthogonal complements and perfect pairings**: characterization of `Submodule.orthogonalBilin` via `Submodule.dualRestrict` and `Submodule.dualAnnihilator`, equivalence of `LinearMap.IsPerfPair` with bijectivity of `LinearMap.flip` when the left carrier is finite-dimensional over a field, and the orthogonal rank-nullity identities $\dim_K E + \dim_K E^{\perp_B} = \dim_K W$ and $\dim_K E + \dim_K E^{\perp_B} = \dim_K V$.
3. **Lagrangian submodules, the symplectic plane, and Poincaré–Lefschetz boundary duality**: the self-orthogonality predicate `LinearMap.IsLagrangian`, the half-dimension law $2 \dim_K L = \dim_K V$, the standard symplectic plane pairing `LinearMap.symplecticPlane` on $R \times R$ with its `LinearMap.IsPerfPair` instance and Lagrangian coordinate axes, and the Poincaré–Lefschetz criterion showing that $\mathrm{im}(r_q)$ is Lagrangian whenever $(r_q, \delta_q)$ is exact and $B_{\mathrm{bd}}(r_q(x), z) = B_{\mathrm{PL}}(\delta_q(z), x)$ for a left-separating pairing $B_{\mathrm{PL}}$.

**Main declarations**

- `Function.IsBoundaryExact`: exactness of $(\iota_q, r_q)$ and $(r_q, \delta_q)$, with `Function.isBoundaryExact_iff`, `Function.IsBoundaryExact.exact_left`, `Function.IsBoundaryExact.exact_right`, `Function.IsBoundaryExact.range_eq_ker`, `Function.IsBoundaryExact.range_right_eq_ker`, `Function.IsBoundaryExact.comp_left_eq_zero`, `Function.IsBoundaryExact.comp_right_eq_zero`, `Function.IsBoundaryExact.iff_of_ladder_linearEquiv`, `Function.IsBoundaryExact.finrank_eq_finrank_range_add_finrank_ker`, `Function.isBoundaryExact_inl_snd`, and `Function.not_isBoundaryExact_id`.
- `LinearMap.map_ker_le_ker_of_comp_eq`, `LinearMap.map_range_le_range_of_comp_eq`: invariance of inner ($\ker r_q$) and Eisenstein ($\mathrm{im}\, r_q$) cohomology submodules under intertwined Hecke endomorphisms $r_q \circ T = T_{\mathrm{bd}} \circ r_q$.
- `Submodule.orthogonalBilin_eq_ker_dualRestrict_comp_flip`, `LinearMap.isPerfPair_iff_bijective_flip`, `Submodule.finrank_add_finrank_orthogonalBilin_of_surjective_flip`, `Submodule.finrank_add_finrank_orthogonalBilin`: dual-annihilator characterizations and rank-nullity formulas for `Submodule.orthogonalBilin`.
- `LinearMap.IsLagrangian`: Lagrangian submodule predicate $L^{\perp_B} = L$, with `LinearMap.isLagrangian_iff`, `LinearMap.IsLagrangian.orthogonalBilin_eq`, `LinearMap.IsLagrangian.apply_eq_zero`, `LinearMap.isLagrangian_compl₁₂_iff`, `LinearMap.IsLagrangian.two_mul_finrank`, and `LinearMap.IsLagrangian.two_mul_finrank_of_bijective_flip`.
- `LinearMap.symplecticPlane`: standard alternating bilinear form on $R \times R$, with `LinearMap.symplecticPlane_apply`, `LinearMap.instIsPerfPairSymplecticPlane`, `LinearMap.isLagrangian_symplecticPlane_ker_snd`, `LinearMap.isLagrangian_symplecticPlane_ker_fst`, `LinearMap.not_isLagrangian_symplecticPlane_bot`, and `LinearMap.not_isLagrangian_symplecticPlane_top`.
- `LinearMap.isLagrangian_range_of_exact_of_adjoint`, `LinearMap.two_mul_finrank_range_of_exact_of_adjoint`, `LinearMap.isLagrangian_symplecticPlane_range_inl`: Poincaré–Lefschetz boundary Lagrangian theorem, half-dimension corollary, and symplectic plane realization.

**Literature-linked results**

- *theorem, close match* — Hecke stability of inner (`ker r_q`) and Eisenstein (`im r_q`) cohomology, orthogonal rank-nullity under perfect pairings, half-dimension law `2 dim L = dim V`, and Poincaré–Lefschetz boundary Lagrangian theorem. (32 declarations; Borel & Serre 1973; Harder 1987; Lang 2002)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Harder 1987](https://doi.org/10.1007/bf01404673), *Eisenstein cohomology of arithmetic groups. The case GL2*


### Infinitesimal Matrix Deformations and Adjoint One-Cocycles

`PaperLib.RepresentationTheory.GaloisDeformation.InfinitesimalLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisDeformation/InfinitesimalLift.lean) · 59 public theorems · 8 definitions · 765 lines

Over a commutative ring $R$ with dual-number ring $R[\varepsilon] = R \oplus \varepsilon R$ (`DualNumber R`, satisfying $\varepsilon^2 = 0$), this module develops Mazur's first-order matrix deformation calculus on $\mathrm{GL}_n(R[\varepsilon])$. We construct the homomorphic embedding $X \mapsto U_\varepsilon(X) = I_n + \varepsilon X$ onto the augmentation kernel $\ker(\mathrm{GL}_n(\mathrm{fst}))$, prove the first-order Jacobi determinant identity $\det(I_n + \varepsilon X) = 1 + \varepsilon\,\mathrm{tr}(X)$ and bilinear-form congruence expansion $(I_n + \varepsilon X)^T \mathrm{inl}(C) (I_n + \varepsilon X) = \mathrm{inl}(C) + \varepsilon(X^T C + C X)$, and establish the explicit bijection between infinitesimal lifts of a residual monoid representation $\bar{\rho} : G \to \mathrm{GL}_n(R)$ and twisted adjoint $1$-cocycles $c : G \to M_n(R)$, together with the equivalence between kernel conjugation and adjoint cohomology, the trace-zero determinant-preservation criterion, and non-vacuous positive and negative witnesses over nontrivial commutative rings.

**Main declarations**

- `Matrix.GeneralLinearGroup.oneAddEps`: the infinitesimal matrix unit $U_\varepsilon(X) = I_n + \varepsilon X \in \mathrm{GL}_n(R[\varepsilon])$ with inverse $I_n - \varepsilon X$, together with `Matrix.GeneralLinearGroup.val_oneAddEps`, `Matrix.GeneralLinearGroup.val_inv_oneAddEps`, `Matrix.GeneralLinearGroup.oneAddEps_zero`, `Matrix.GeneralLinearGroup.oneAddEps_add`, `Matrix.GeneralLinearGroup.oneAddEps_neg`, `Matrix.GeneralLinearGroup.oneAddEps_injective`, `Matrix.GeneralLinearGroup.map_fstHom_oneAddEps`, `Matrix.GeneralLinearGroup.map_fstHom_eq_one_iff_eq_oneAddEps`, and `Matrix.GeneralLinearGroup.mem_ker_map_fstHom_iff`.
- `Matrix.GeneralLinearGroup.det_oneAddEps`, `Matrix.GeneralLinearGroup.det_oneAddEps_eq_one_iff`: first-order Jacobi determinant identity $\det(I_n + \varepsilon X) = 1 + \varepsilon\,\mathrm{tr}(X)$ and unit-determinant criterion $\det(I_n + \varepsilon X) = 1 \iff \mathrm{tr}(X) = 0$.
- `Matrix.GeneralLinearGroup.transpose_oneAddEps_mul_inl_mul`, `Matrix.GeneralLinearGroup.transpose_oneAddEps_mul_inl_mul_eq_iff`: first-order bilinear-form congruence identity and Lie-algebra invariance criterion $X^T C + C X = 0$.
- `Matrix.GeneralLinearGroup.IsInfinitesimalLift`, `Matrix.GeneralLinearGroup.IsAdjointCocycle`, `Matrix.GeneralLinearGroup.AreAdjointCohomologous`: predicates for infinitesimal lifts, adjoint $1$-cocycles, and adjoint cohomology, with `@[simp, grind =]` `_iff` lemmas and `Matrix.GeneralLinearGroup.IsAdjointCocycle.map_one`.
- `Matrix.GeneralLinearGroup.infinitesimalLiftRaw`, `Matrix.GeneralLinearGroup.infinitesimalLiftRaw_mul_iff`, `Matrix.GeneralLinearGroup.infinitesimalLiftOfCocycle`, `Matrix.GeneralLinearGroup.adjointCocycleOfLift`, `Matrix.GeneralLinearGroup.infinitesimalLiftEquivAdjointCocycle`: Mazur's explicit bijection between infinitesimal lifts of $\bar{\rho}$ and adjoint $1$-cocycles for $\bar{\rho}$.
- `Matrix.GeneralLinearGroup.conj_oneAddEps_infinitesimalLiftOfCocycle_eq_iff`, `Matrix.GeneralLinearGroup.exists_conj_oneAddEps_infinitesimalLiftOfCocycle_iff`, `Matrix.GeneralLinearGroup.exists_ker_conj_infinitesimalLiftOfCocycle_iff`, `Matrix.GeneralLinearGroup.forall_det_infinitesimalLiftOfCocycle_eq_inl_iff`: strict equivalence versus adjoint coboundaries and trace-zero determinant preservation.
- `Matrix.GeneralLinearGroup.isAdjointCocycle_zsmul_one`, `Matrix.GeneralLinearGroup.exists_isAdjointCocycle_multiplicative_int_ne_zero`, `Matrix.GeneralLinearGroup.not_isAdjointCocycle_const_one`, `Matrix.GeneralLinearGroup.not_areAdjointCohomologous_zsmul_one_zero`: positive and negative witnesses on `Multiplicative ℤ`.

**Literature-linked results**

- *theorem, exact match* — First-order Jacobi formula `det(I_n + ε X) = 1 + ε tr(X)`, bijection between `GL_n(R[ε])`-lifts of `ρ̄` and `Z¹(G, Ad ρ̄)`, equivalence of kernel conjugation with adjoint cohomology, and trace-zero determinant criterion. (59 declarations; Mazur 1989; Cornell, Silverman & Stevens 1997)

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*


### Polarized Matrix Submodules, Tangent Excess, and Mazur Reduced Tangent Spaces

`PaperLib.RepresentationTheory.GaloisDeformation.MazurTangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisDeformation/MazurTangent.lean) · 70 public theorems · 11 definitions · 852 lines

Flags: 1 formalization caveat

This module develops the linear-algebraic and local-algebraic foundations of Mazur's presentation theory for Galois deformation rings and the Clozel–Harris–Taylor theory of odd polarized Galois deformations:

1. **Symplectic $\mathrm{GL}_2$ conjugation and bilinear matrix submodules**: the standard $2 \times 2$ alternating matrix `Matrix.symplecticFinTwo` ($J_2 \in \mathrm{GL}_2(A)$), the universal identity $M^T J_2 M = (\det M) J_2$ and scalar-multiplier characterization, the symmetric and skew-symmetric matrix submodules `Matrix.symmSubmodule` and `Matrix.skewSymmSubmodule` at natural index and coefficient generality, upper-triangular and strictly upper-triangular coordinate equivalences over arbitrary linear orders (reusing `Matrix.ofStrictUpper` from `TauCeti`), bridges to `selfAdjointMatricesSubmodule` and `skewAdjointMatricesSubmodule`, free finite-rank formulas, and the transpose-involution direct sum $\mathfrak{so}_n(A) \times \mathrm{Sym}_n(A) \simeq_A M_n(A)$ when $2 \in A^\times$.
2. **Clozel–Harris–Taylor odd polarized tangent excess**: the quantity `Matrix.polarizedTangentExcess` ($d \cdot m(m + 1) / 2 = d \cdot \binom{m + 1}{2}$) and Euler characteristic identities expressing the odd polarized tangent dimension $h^1$ in terms of the obstruction dimension $h^2$ and the symmetric matrix rank.
3. **Mazur reduced tangent spaces, cotangent presentations, and Artinian local algebras**: the reduced tangent module `Ideal.ReducedTangent` ($\mathrm{Hom}_k(I / I^2, k)$), contravariant pullbacks `Ideal.reducedTangentPullback`, cotangent surjectivity and relation-kernel formulas for surjective presentations, dual pullback injectivity onto the relation dual annihilator, Mazur's generator lower bound, and functorial specialization to morphisms in `TauCeti.Deformation.ArtinLocalAlg`.

**Main declarations**

- `Matrix.symplecticFinTwo`, `Matrix.symplecticFinTwoGL`, `Matrix.transpose_mul_symplecticFinTwo_mul`, `Matrix.transpose_mul_symplecticFinTwo_mul_eq_smul_iff`, `Matrix.transpose_mul_symplecticFinTwo_mul_eq_self_iff`
- `Matrix.symmSubmodule`, `Matrix.symmUpperLinearEquiv`, `Matrix.finrank_symmSubmodule_fin`, `Matrix.finrank_symmSubmodule_fin_eq_choose`
- `Matrix.skewSymmSubmodule`, `Matrix.skewSymmStrictUpperLinearEquiv`, `Matrix.finrank_skewSymmSubmodule_fin`, `Matrix.finrank_skewSymmSubmodule_fin_eq_choose`
- `Matrix.symmSubmodule_eq_selfAdjointMatricesSubmodule_one`, `Matrix.skewSymmSubmodule_eq_skewAdjointMatricesSubmodule_one`, `Matrix.isCompl_skewSymmSubmodule_symmSubmodule`, `Matrix.skewSymmProdSymmLinearEquiv`, `Matrix.finrank_skewSymmSubmodule_add_finrank_symmSubmodule`
- `Matrix.polarizedTangentExcess`, `Matrix.polarizedTangentExcess_eq_mul_choose`, `Matrix.polarizedTangentExcess_eq_mul_finrank_symmSubmodule`, `Matrix.oddPolarizedTangent_eq_add_mul_finrank`, `Matrix.oddPolarizedTangent_eq_add_excess`, `Matrix.polarizedTangentExcess_le_of_euler`
- `Ideal.ReducedTangent`, `Ideal.reducedTangentPullback`, `Ideal.mapCotangent_surjective_of_surjective`, `Ideal.ker_mapCotangent_eq_of_surjective`, `Ideal.reducedTangentPullback_injective_of_surjective`, `Ideal.range_reducedTangentPullback_eq_dualAnnihilator`, `Ideal.finrank_reducedTangent`, `Ideal.finrank_cotangent_eq_add_finrank_ker`, `Ideal.finrank_reducedTangent_le_finrank_cotangent`, `Ideal.polarizedTangentExcess_le_finrank_cotangent`
- `TauCeti.Deformation.ArtinLocalAlg.comap_maximalIdeal_hom`, `TauCeti.Deformation.ArtinLocalAlg.reducedTangentPullbackHom`, `TauCeti.Deformation.ArtinLocalAlg.reducedTangentPullbackHom_injective_of_surjective`

**Literature-linked results**

- *theorem, close match* — Universal identity `Mᵀ J₂ M = (det M) J₂`, decomposition `so_n(A) × Sym_n(A) ≃ M_n(A)` (`2 ∈ A^×`), odd polarized Euler-characteristic tangent bound, and injectivity of reduced tangent pullback under surjections. (72 declarations; Mazur 1989; Clozel, Harris & Taylor 2008; Lang 2002)

**Sources**: [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Atiyah & Macdonald 1969, *Introduction to Commutative Algebra*; [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*


### Hasse–Weil Newform Elimination, Level Lowering, and Jacquet–Langlands Transfer

`PaperLib.RepresentationTheory.GaloisDeformation.Modularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GaloisDeformation/Modularity.lean) · 82 public theorems · 17 definitions · 812 lines

Flags: 1 formalization caveat

This module develops local arithmetic elimination criteria, level-lowering conductor exponents, Eichler–Shimura residue point-count identities, coordinate-sum augmentation splittings, and Hecke-equivariant Jacquet–Langlands embeddings used in modularity-lifting and Diophantine obstruction arguments over number fields:

1. **Hasse–Weil trace sets and newform norm-divisibility elimination**: the finite Hasse–Weil trace set $\mathcal{A}(N_q, t)$ (`WeierstrassCurve.hasseWeilTraceSet`), bridges from `WeierstrassCurve.frobeniusTrace` and rational point subgroups on elliptic curves over finite fields, the newform norm-bounding element $B_{N_q, t}(a_{\mathfrak{f}})$ (`WeierstrassCurve.newformBoundElem`), its Bianchi specialization at $t = 4$ (`WeierstrassCurve.bianchiNewformBoundElem`), `WeierstrassCurve.newformBoundIdeal`, and single-prime elimination of `WeierstrassCurve.IsResidualModularCongruent`.
2. **Level-lowering exponents and Eichler–Shimura Frobenius polynomials**: local level-lowering divisor and lowered level exponents (`WeierstrassCurve.levelLoweringDivisorExp`, `WeierstrassCurve.loweredLevelExp`), `WeierstrassCurve.IsLevelLoweringAbove`, the reversed Frobenius polynomial `WeierstrassCurve.frobeniusRevCharPoly`, and Eichler–Shimura point-count relations (`WeierstrassCurve.HasEichlerShimuraEllipticPointCount`, `WeierstrassCurve.HasEichlerShimuraFakeEllipticPointCount`).
3. **Coordinate-sum augmentation splitting, simultaneous eigenvectors, and Jacquet–Langlands transfer**: difference-basis spanning and constant-line complementation for `(Pi.basisFun K α).sumCoords` (`Submodule.ker_sumCoords_basisFun_eq_span`, `Submodule.isCompl_span_one_ker_sumCoords`), simultaneous eigenvectors (`LinearMap.IsSimultaneousEigenvector`), Jacquet–Langlands embeddings (`LinearMap.IsJacquetLanglandsEmbedding`), and induced bilinear theta pairings (`LinearMap.jacquetLanglandsThetaPairing`, `LinearMap.bilinear_pi_apply_eq_sum`).

**Main declarations**

- `WeierstrassCurve.hasseWeilTraceSet`, `WeierstrassCurve.frobeniusTrace_mem_hasseWeilTraceSet`, `WeierstrassCurve.frobeniusTrace_mem_hasseWeilTraceSet_of_subgroup`: finite Hasse–Weil trace set and bridges from `TauCeti`'s `WeierstrassCurve.frobeniusTrace` and `WeierstrassCurve.pointCount`.
- `WeierstrassCurve.newformBoundElem`, `WeierstrassCurve.bianchiNewformBoundElem`, `WeierstrassCurve.newformBoundIdeal`, `WeierstrassCurve.IsResidualModularCongruent`, `WeierstrassCurve.not_isResidualModularCongruent_of_not_dvd_normBound`, `WeierstrassCurve.not_isResidualModularCongruent_bianchi_of_not_dvd`.
- `WeierstrassCurve.levelLoweringDivisorExp`, `WeierstrassCurve.loweredLevelExp`, `WeierstrassCurve.IsLevelLoweringAbove`, `WeierstrassCurve.frobeniusRevCharPoly`, `WeierstrassCurve.HasEichlerShimuraEllipticPointCount`, `WeierstrassCurve.HasEichlerShimuraFakeEllipticPointCount`.
- `Submodule.ker_sumCoords_basisFun_eq_span`, `Submodule.isCompl_span_one_ker_sumCoords`, `LinearMap.IsSimultaneousEigenvector`, `LinearMap.IsJacquetLanglandsEmbedding`, `LinearMap.IsJacquetLanglandsEmbedding.equiv`, `LinearMap.jacquetLanglandsThetaPairing`, `LinearMap.bilinear_pi_apply_eq_sum`.

**Literature-linked results**

- *theorem, close match* — Hasse–Weil trace bounds, single-prime elimination of residual modular congruences, Eichler–Shimura point-count identities `N_q + 1 - a_q` and `(N_q + 1 - a_q)²` (fake elliptic surfaces), and simultaneous eigenvector transfer. (82 declarations; Silverman 2009; Diamond & Shurman 2005; Cornell, Silverman & Stevens 1997; Jacquet & Langlands 1970)

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Silverman 2009](https://doi.org/10.1007/978-0-387-09494-6), *The Arithmetic of Elliptic Curves*; [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Jacquet & Langlands 1970](https://doi.org/10.1007/bfb0058988), *Automorphic Forms on GL (2)*


