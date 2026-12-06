# Projection

Area `PaperLib.LinearAlgebra.Projection` of DeepMind's PaperLib: 4 modules, 272 public theorems, 31 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GeneralizedInverseBridge/RangeKernelProjection` | 103 | Range–Kernel Oblique Projections and Generalized Inverses |
| `HalmosTwoSubspaceDrazin/DrazinGroupInverse` | 29 | Drazin Inverse Uniqueness, Fitting Splittings, and Index-1 Group-Inverse Rank Criterion |
| `HalmosTwoSubspaceDrazin/HalmosKatoProjection` | 27 | Halmos Two-Projection Cosine–Sine Decomposition and Kato Similarity Perturbation |
| `PinSpinUnitNormSplitInterop/PinSplittingBridge` | 113 | Clifford Pin/Spin Reflections and Integral Lattice Unit-Norm Orthogonal Splittings |

### Range–Kernel Oblique Projections and Generalized Inverses

`PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.RangeKernelProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projection/GeneralizedInverseBridge/RangeKernelProjection.lean) · 103 public theorems · 9 definitions · 1,213 lines

This module bridges Penrose generalized inverses (`PaperLib.LinearAlgebra.Matrix.GeneralizedInverse`), algebraic Drazin and group inverses (`PaperLib.RingTheory.GeneralizedInverse.Drazin`), and Mathlib's module projection theory (`Mathlib.LinearAlgebra.Projection`). All proofs rely solely on standard Lean axioms.

**Main definitions**

- `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.IsInnerInverse`: operator-level `{1}`-inverse $A \circ G \circ A = A$.
- `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.IsOuterInverse`: operator-level `{2}`-inverse $G \circ A \circ G = G$.
- `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.IsReflexiveInverse`: operator-level `{1,2}`-reflexive inverse $A \circ G \circ A = A \land G \circ A \circ G = G$.
- `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.obliqueProjOfReflexiveInverse` and `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.domainObliqueProjOfReflexiveInverse`: oblique idempotent projections induced by a reflexive `{1,2}`-inverse.
- `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.reflexiveInverseOfComplements`, `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.reflexiveInverseEquivComplements`, and `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.reflexiveInverseEquivObliqueProjs`: prescribed range/kernel constructions and exact bijections with pairs of complements and oblique projections.
- `PaperLib.LinearAlgebra.Projection.GeneralizedInverseBridge.IsDrazinReflexiveInverse`: commuting `{1,2}`-reflexive (group) inverse of an endomorphism.

**Main results**

- Algebraic calculus (`isReflexiveInverse_comm`, zero, `LinearEquiv`, reflexive sandwich reduction, conjugation invariance via `LinearEquiv.arrowCongrAddEquiv`) and the exact matrix bridge `isReflexiveInverse_mulVecLin_iff`.
- Idempotence of $A \circ G$ and $G \circ A$, range/kernel identifications $\mathrm{im}(A \circ G) = \mathrm{im}(A)$, $\ker(A \circ G) = \ker(G)$, $\mathrm{im}(G \circ A) = \mathrm{im}(G)$, $\ker(G \circ A) = \ker(A)$, and direct-sum complement splittings $F = \mathrm{im}(A) \oplus \ker(G)$ and $E = \mathrm{im}(G) \oplus \ker(A)$.
- Group-invertibility complement criterion `isGroupInvertible_iff_isCompl_range_ker`: `IsGroupInvertible A ↔ IsCompl (LinearMap.range A) (LinearMap.ker A)`.
- Index-$k$ Drazin projection characterization `IsDrazinInverseOf.comp_eq_projection_pow` and converse `isDrazinInvertible_iff_exists_isCompl_pow` (for `1 ≤ k`), plus matrix `mulVecLin` bridges.

**Literature-linked results**

- *theorem, exact match* — Characterization of Drazin invertibility via Fitting splitting range(A^k) ⊕ ker(A^k) and group invertibility via index-≤ 1 splitting range(A) ⊕ ker(A). (4 declarations; Drazin 1958; Ben-Israel & Greville 2003)

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Axler 2024](https://doi.org/10.1007/978-3-031-41026-0), *Linear Algebra Done Right*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Drazin Inverse Uniqueness, Fitting Splittings, and Index-1 Group-Inverse Rank Criterion

`PaperLib.LinearAlgebra.Projection.HalmosTwoSubspaceDrazin.DrazinGroupInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projection/HalmosTwoSubspaceDrazin/DrazinGroupInverse.lean) · 29 public theorems · 2 definitions · 582 lines

This module develops the Fitting core–nilpotent decomposition of linear endomorphisms together with Drazin inverse uniqueness and the index-1 group-inverse rank criterion:

1. **Core and nilpotent parts of an endomorphism**: `PaperLib.LinearAlgebra.Projection.corePartEnd` (`A * drazinInverse A * A`) and `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd` (`A - corePartEnd A`), together with their algebraic laws (`corePartEnd_add_nilpotentPartEnd`, `isGroupInvertible_corePartEnd`, `drazinInverse_corePartEnd`, `corePartEnd_mul_nilpotentPartEnd`, `nilpotentPartEnd_mul_corePartEnd`, `isNilpotent_nilpotentPartEnd`) and specializations to group-invertible and nilpotent operators.
2. **Drazin inverse uniqueness and Fitting–core–nilpotent splitting**: existence and uniqueness of `drazinInverse A`, the Fitting splitting `ker (A ^ d) ⊕ range (A ^ d)` with nilpotent kernel restriction and bijective range restriction, and the unique orthogonal core–nilpotent decomposition `A = corePartEnd A + nilpotentPartEnd A` under finite ascent and descent (`drazinInverse_fittingCoreNilpotent_unique_of_ascent_descent`) and over finite-dimensional vector spaces over division rings (`drazinInverse_fittingCoreNilpotent_unique`).
3. **Index-1 group-inverse criteria**: direct-sum complementarity `IsCompl (ker A) (range A)` (`groupInverse_exists_iff_isCompl_ker_range`), the finite-dimensional rank stabilization criterion `finrank K (range A) = finrank K (range (A ^ 2))` (`groupInverse_exists_iff_rankEqRankSq`, `groupInverse_exists_iff_rankEqRankSq_and_isCompl`), and the square-matrix equivalence over arbitrary fields (`groupInverse_exists_matrix_iff_rankEqRankSq`).

**Main definitions**

- `PaperLib.LinearAlgebra.Projection.corePartEnd`: core part `A * drazinInverse A * A` of an endomorphism `A : Module.End R E`.
- `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd`: nilpotent part `A - corePartEnd A` of an endomorphism `A : Module.End R E`.

**Main results**

- `PaperLib.LinearAlgebra.Projection.corePartEnd_def`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_def`, `PaperLib.LinearAlgebra.Projection.corePartEnd_apply`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_apply`, `PaperLib.LinearAlgebra.Projection.corePartEnd_zero`, `PaperLib.LinearAlgebra.Projection.corePartEnd_one`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_zero`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_one`, `PaperLib.LinearAlgebra.Projection.corePartEnd_add_nilpotentPartEnd`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_add_corePartEnd`.
- `PaperLib.LinearAlgebra.Projection.isDrazinInverseOf_corePartEnd_drazinInverse`, `PaperLib.LinearAlgebra.Projection.isGroupInvertible_corePartEnd`, `PaperLib.LinearAlgebra.Projection.drazinInverse_corePartEnd`, `PaperLib.LinearAlgebra.Projection.corePartEnd_corePartEnd`, `PaperLib.LinearAlgebra.Projection.corePartEnd_mul_nilpotentPartEnd`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_mul_corePartEnd`, `PaperLib.LinearAlgebra.Projection.isNilpotent_nilpotentPartEnd`, `PaperLib.LinearAlgebra.Projection.corePartEnd_eq_self_of_isGroupInvertible`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_eq_zero_of_isGroupInvertible`, `PaperLib.LinearAlgebra.Projection.corePartEnd_eq_zero_of_isNilpotent`, `PaperLib.LinearAlgebra.Projection.nilpotentPartEnd_eq_self_of_isNilpotent`, `PaperLib.LinearAlgebra.Projection.eq_corePartEnd_and_nilpotentPartEnd_of_coreNilpotent`, `PaperLib.LinearAlgebra.Projection.existsUnique_coreNilpotent_of_isDrazinInvertible`.
- `PaperLib.LinearAlgebra.Projection.drazinInverse_fittingCoreNilpotent_unique_of_ascent_descent`, `PaperLib.LinearAlgebra.Projection.drazinInverse_fittingCoreNilpotent_unique`: Drazin uniqueness, Fitting splitting, and unique core–nilpotent decomposition.
- `PaperLib.LinearAlgebra.Projection.groupInverse_exists_iff_isCompl_ker_range`, `PaperLib.LinearAlgebra.Projection.groupInverse_exists_iff_rankEqRankSq`, `PaperLib.LinearAlgebra.Projection.groupInverse_exists_iff_rankEqRankSq_and_isCompl`, `PaperLib.LinearAlgebra.Projection.groupInverse_exists_matrix_iff_rankEqRankSq`: operator and matrix group-inverse criteria.

**Sources**: [Ben-Israel & Greville 2003](https://doi.org/10.1007/b97366), *Generalized Inverses: Theory and Applications*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Halmos Two-Projection Cosine–Sine Decomposition and Kato Similarity Perturbation

`PaperLib.LinearAlgebra.Projection.HalmosTwoSubspaceDrazin.HalmosKatoProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projection/HalmosTwoSubspaceDrazin/HalmosKatoProjection.lean) · 27 public theorems · 7 definitions · 1,140 lines

Establishes Halmos's two-projection canonical decomposition and Kato's norm-`< 1` projection similarity and unitary equivalence on normed spaces and Hilbert spaces, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.LinearAlgebra.Projection.halmosSubspace00`, `PaperLib.LinearAlgebra.Projection.halmosSubspace10`, `PaperLib.LinearAlgebra.Projection.halmosSubspace01`, `PaperLib.LinearAlgebra.Projection.halmosSubspace11`: the four trivial intersection subspaces `P.range ⊓ Q.range`, `P.range ⊓ Q.rangeᗮ`, `P.rangeᗮ ⊓ Q.range`, `P.rangeᗮ ⊓ Q.rangeᗮ`.
- `PaperLib.LinearAlgebra.Projection.halmosTrivialSubspace`: the trivial Halmos subspace `(P - Q).ker ⊔ (1 - P - Q).ker`.
- `PaperLib.LinearAlgebra.Projection.halmosGenericSubspace`, `PaperLib.LinearAlgebra.Projection.halmosGenericFactor`: the generic orthogonal complement and cosine–sine factor `P.range ⊓ halmosGenericSubspace P Q`.

**Main results**

- `PaperLib.LinearAlgebra.Projection.ker_sub_eq_sup_halmos00_halmos11`, `PaperLib.LinearAlgebra.Projection.ker_one_sub_sub_eq_sup_halmos10_halmos01`, `PaperLib.LinearAlgebra.Projection.halmosTrivialSubspace_eq_sup_four`: four-summand splitting of `halmosTrivialSubspace P Q`.
- `PaperLib.LinearAlgebra.Projection.halmosTwoProjections_fourSummand_csBlock`: Halmos's four-summand orthogonal splitting and generic cosine–sine block decomposition on `WithLp 2 (↥E₄ × ↥E₄)`.
- `PaperLib.LinearAlgebra.Projection.katoIdempotentPair_isUnit_similar`: algebraic Kato similarity unit `Ring.katoIntertwiner Q P` in any unital ring.
- `PaperLib.LinearAlgebra.Projection.katoProjectionPair_normLtOne_similarIso`, `PaperLib.LinearAlgebra.Projection.katoProjectionPair_rangeKerIso`, `PaperLib.LinearAlgebra.Projection.katoStarProjectionPair_unitaryEquiv`: Kato's `‖P - Q‖ < 1` similarity with Neumann inverse series, Banach range/kernel isomorphisms, and Sz.-Nagy–Kato polar unitary equivalence.

**Sources**: Conway 1990, *A Course in Functional Analysis*


### Clifford Pin/Spin Reflections and Integral Lattice Unit-Norm Orthogonal Splittings

`PaperLib.LinearAlgebra.Projection.PinSpinUnitNormSplitInterop.PinSplittingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Projection/PinSpinUnitNormSplitInterop/PinSplittingBridge.lean) · 113 public theorems · 13 definitions · 1,334 lines

This module builds a bridge between two families of orthogonal decompositions:

1. **Clifford Pin and Spin reflections**: For a quadratic form `Q : QuadraticForm R M` over a commutative ring `R` in which `2` is invertible, any vector `v : M` with `Q v = -1` defines a Pin group generator `pinReflectionGen Q hv` acting on `M` as the orthogonal reflection `pinReflection Q hv`. Averaging the identity with this involution produces complementary orthogonal idempotents `pinLineProj Q hv` (onto `R ∙ v`) and `pinHyperplaneProj Q hv` (onto the polar orthogonal hyperplane `LinearMap.ker (QuadraticMap.polarBilin Q v)`), satisfying the Pythagorean identity and matching Mathlib's `Submodule.projection`. Products of two such generators give elements `spinReflectionPair Q hv hw` of `spinGroup Q`, whose orthogonal action factors as the composition of the two Pin reflections and exhibits the spinorial sign `-1` on orthogonal pairs.
2. **Integral lattice unit-norm orthogonal splittings**: For an integral lattice `L : TauCeti.IntegralLattice V` and a lattice vector `x : L` with unit norm `IsUnit (L.integralForm x x)`, the splitting isometry `L.unitNormSplittingIsometry x hx` induces complementary rational projections `unitNormLineProj L x hx` and `unitNormOrthProj L x hx` that are idempotent, preserve the integral carrier `L.carrier`, satisfy the bilinear Pythagorean law, and factor the lattice determinant, discriminant, rank, and nondegeneracy. Rescaling `L.form.toQuadraticMap` by `-(L.integralForm x x : ℚ)` produces `unitNormQuadratic L x` with norm `-1` on `x`, identifying the Pin line/hyperplane projections with the unit-norm splitting projections and lifting the Clifford Pin reflection to an involutive lattice isometry `unitNormPinReflectionIsometry L x hx`.

**Main definitions**

- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinReflectionGen`: the Pin group generator `ι Q v` for a vector `v` with `Q v = -1`.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinReflection`: the linear involution on `M` induced by `pinReflectionGen`.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinLineProj`, `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinHyperplaneProj`: complementary orthogonal projections associated to a Pin reflection.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.spinReflectionPair`: the Spin group element `ι Q v * ι Q w` for two vectors of norm `-1`.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.unitNormLineProj`, `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.unitNormOrthProj`: orthogonal projections induced by `TauCeti.IntegralLattice.unitNormSplittingIsometry`.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.unitNormQuadratic`: the sign-adjusted rational quadratic form making a unit-norm lattice vector have quadratic value `-1`.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.unitNormPinReflectionIsometry`: the involutive lattice automorphism lifting the Clifford Pin reflection along a unit-norm vector.

**Main results**

- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinToOrthogonal_spinReflection_pair_simp`: the Pin orthogonal action on `spinToPin Q (spinReflectionPair Q hv hw)` factors as the product of the two Pin reflections.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.unitNormSplitting_orthogonalProjection_idemp`: the line projection induced by a unit-norm splitting is idempotent.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.unitNormSplitting_determinant_factor_simp`: the determinant of `L` factors as `L.integralForm x x` times the determinant of the orthogonal complement of `ℤ ∙ x`.
- `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinLineProj_unitNormQuadratic_eq` and `PaperLib.LinearAlgebra.PinLatticeDiscrInterop.pinHyperplaneProj_unitNormQuadratic_eq`: exact identification of the Clifford Pin projections with the lattice unit-norm splitting projections.

**Literature-linked results**

- *theorem, close match* — Orthogonal direct-sum decomposition along a unit-norm lattice vector, nondegeneracy preservation, and commutation of reflections along orthogonal unit-norm vectors. (4 declarations; Lam 2005; Conway & Sloane 1999)

**Sources**: [Lam 2005](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


