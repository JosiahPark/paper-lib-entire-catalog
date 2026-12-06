# Algebraic Group

Area `PaperLib.RepresentationTheory.AlgebraicGroup` of DeepMind's PaperLib: 23 modules, 499 public theorems, 303 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BigCellCotangent` | 1 | Cotangent Surjectivity of the Dynamic Big-Cell Multiplication Comorphism |
| `BigCellInjectivity` | 3 | Injectivity of the Dynamic Big-Cell Multiplication Comorphism |
| `BigCellLie` | 2 | Dynamic Big-Cell Lie Algebra Decomposition and Dimension Additivity |
| `BigCellMaps` | 2 | Dynamic Big-Cell Multiplication Comorphism |
| `BorelCovering` | 4 | Borel's Covering Theorem for Connected Smooth Algebraic Groups |
| `BorelOrbit` | 1 | Closed Projective Orbits of Borel Subgroups |
| `CartanSubgroupSolvable` | 9 | Solvability of Groups with a Central Maximal Torus and Regular Cocharacter Centralizers |
| `DiagSchemeCharPointsInterop/SchemePointsBridge` | 57 | Diagonalizable Group Schemes, Scheme-Valued Points, and Cartier Duality |
| `DifferentialTriviality` | 17 | Differential triviality criterion for representations in characteristic zero |
| `DynamicBigCell` | 1 | Dynamic Big-Cell Birationality for Connected Affine Algebraic Groups |
| `FrobeniusDuality` | 71 | Higher Frobenius Kernels, Artin–Schreier Isogeny, and Divided-Power Cartier Self-Duality |
| `KolchinBorelDiagonalizable/KolchinJordanDiagonalizable` | 50 | Kolchin's Theorem, Multiplicative Jordan–Chevalley, and Diagonalizable Groups |
| `NormTorus` | 59 | Norm-One Group Schemes, Quadratic Cayley–Hilbert 90 Parametrization, and Jet Norm Kernels |
| `PrincipalRationalChart` | 2 | Birational Rationality and Principal Rational Charts for Connected Groups |
| `RankZeroUnipotent` | 3 | Rank-Zero Solvability and Cartan Subgroups |
| `RationalChart` | 17 | Dense Rational Charts at the Identity for Connected Algebraic Groups |
| `SemisimpleTorusCover` | 9 | Semisimple Elements Lie in Tori |
| `Similitude` | 84 | Constant-Form Similitude Group Schemes, Multiplier Exactness, and Classical Similitudes |
| `SolvableRationality` | 3 | Birational Rationality of Connected Solvable Algebraic Groups |
| `SolvableTorusCover` | 5 | Semisimple Torus Cover for Connected Solvable Algebraic Groups |
| `SplitReductiveParabolic/ParabolicLeviBruhat` | 61 | Split Reductive Root Data, Parabolic Levi Subsystems, and Bruhat Coset Decomposition |
| `SymmetricPair` | 32 | Group Involutions, Richardson Symmetrization, Descendants, and Fixed Group Schemes |
| `UnipotentExponential` | 6 | Exponential Coordinates for Connected Unipotent Algebraic Groups |

### Cotangent Surjectivity of the Dynamic Big-Cell Multiplication Comorphism

`PaperLib.RepresentationTheory.AlgebraicGroup.BigCellCotangent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/BigCellCotangent.lean) · 1 public theorems · 12 definitions · 308 lines

For a finite-type commutative Hopf algebra `H` over an algebraically closed field `C` and a cocharacter `l : H →ₐc[C] C[T, T⁻¹]`, this module shows that the dynamic big-cell multiplication comorphism `PaperLib.AlgebraicGroup.bigCellMulHom H l : H →ₐ[C] U⁻ ⊗[C] (Z₀ ⊗[C] U⁺)` induces a surjective map on cotangent spaces at the identity.

**Main results**

- `PaperLib.AlgebraicGroup.cotangentMapBigCell_surjective`: surjectivity of the cotangent map induced by `bigCellMulHom` at the augmentation ideal.

**Literature-linked results**

- *theorem, close match* — Surjectivity at the identity cotangent space of the dynamic big-cell multiplication comorphism H → U⁻ ⊗ Z₀ ⊗ U⁺ associated to a cocharacter. (1 declaration; Springer 1998)

**Sources**: [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Injectivity of the Dynamic Big-Cell Multiplication Comorphism

`PaperLib.RepresentationTheory.AlgebraicGroup.BigCellInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/BigCellInjectivity.lean) · 3 public theorems · 5 definitions · 336 lines

For a connected finite-type commutative Hopf algebra `H` over an algebraically closed field `C` of characteristic zero and a cocharacter `l : H →ₐc[C] C[T, T⁻¹]`, the dynamic big-cell multiplication comorphism `PaperLib.AlgebraicGroup.bigCellMulHom H l : H →ₐ[C] U⁻ ⊗[C] (Z₀ ⊗[C] U⁺)` is injective by Nakayama's lemma, Krull's height theorem, and cotangent surjectivity from `PaperLib.RepresentationTheory.AlgebraicGroup.BigCellCotangent`.

**Main results**

- `PaperLib.AlgebraicGroup.bigCell_finiteType`: `U⁻ ⊗[C] (Z₀ ⊗[C] U⁺)` is finite-type over `C`.
- `PaperLib.AlgebraicGroup.bigCell_isDomain`: `H` and `U⁻ ⊗[C] (Z₀ ⊗[C] U⁺)` are integral domains when `H` is connected over an algebraically closed field of characteristic zero.
- `PaperLib.AlgebraicGroup.bigCellMulHom_injective`: injectivity of `bigCellMulHom H l`.

**Literature-linked results**

- *theorem, close match* — Finite-type integral-domain structure of U⁻ ⊗ Z₀ ⊗ U⁺ and injectivity of the dynamic big-cell multiplication comorphism for connected algebraic groups in characteristic zero. (3 declarations; Milne 2017)

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


### Dynamic Big-Cell Lie Algebra Decomposition and Dimension Additivity

`PaperLib.RepresentationTheory.AlgebraicGroup.BigCellLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/BigCellLie.lean) · 2 public theorems · 8 definitions · 269 lines

For a finite-type commutative Hopf algebra `H` over an algebraically closed field `C` and a cocharacter `l : H →ₐc[C] C[T, T⁻¹]`, this module identifies the Lie subalgebras of the three dynamic big-cell factors `U⁻`, `Z₀`, and `U⁺` with the negative, zero, and positive adjoint weight spaces of `l`, proving direct-sum disjointness and Lie dimension additivity.

**Main results**

- `PaperLib.AlgebraicGroup.finrank_bigCell_eq_finrank_lie`: sum of the Lie dimensions of `U⁻`, `Z₀`, and `U⁺` equals `dim_C Lie(H)`.
- `PaperLib.AlgebraicGroup.eq_zero_of_add_mem_bigCell_lieSubalgebras`: direct-sum disjointness of the Lie subalgebras of `U⁻`, `Z₀`, and `U⁺` inside `Lie(H)`.

**Literature-linked results**

- *theorem, close match* — Adjoint weight-space decomposition Lie(G) = Lie(U⁻) ⊕ Lie(Z₀) ⊕ Lie(U⁺) and Lie-algebra dimension additivity for a cocharacter. (2 declarations; Conrad, Gabber & Prasad 2010)

**Sources**: [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Dynamic Big-Cell Multiplication Comorphism

`PaperLib.RepresentationTheory.AlgebraicGroup.BigCellMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/BigCellMaps.lean) · 2 public theorems · 8 definitions · 170 lines

For a finite-type commutative Hopf algebra `H` over an algebraically closed field `C` and a cocharacter `l : H →ₐc[C] C[T, T⁻¹]`, this module defines the dynamic big-cell multiplication comorphism `PaperLib.AlgebraicGroup.bigCellMulHom H l : H →ₐ[C] U⁻ ⊗[C] (Z₀ ⊗[C] U⁺)` and establishes counit compatibility.

**Main definitions**

- `PaperLib.AlgebraicGroup.bigCellMulHom`: the multiplication comorphism `H →ₐ[C] U⁻ ⊗[C] (Z₀ ⊗[C] U⁺)` associated to a cocharacter `l`.

**Main results**

- `PaperLib.AlgebraicGroup.bigCellMulHom_def`: definitional expansion of `bigCellMulHom`.
- `PaperLib.AlgebraicGroup.counitAlgHom_comp_bigCellMulHom`: counit compatibility `ε_B ∘ bigCellMulHom = ε_H`.

**Literature-linked results**

- *theorem, close match* — Definitional expansion and identity-point (counit) compatibility of the dynamic big-cell multiplication comorphism. (2 declarations; Conrad, Gabber & Prasad 2010)

**Sources**: [Conrad, Gabber & Prasad 2010](https://doi.org/10.1017/cbo9780511661143), *Pseudo-reductive Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Borel's Covering Theorem for Connected Smooth Algebraic Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.BorelCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/BorelCovering.lean) · 4 public theorems · 10 definitions · 1,386 lines

For a smooth connected affine algebraic group `G = Spec H` over an algebraically closed field `k`, this module proves two closely related structural results for a subgroup `B` containing the identity component of the centralizer of a diagonalizable subgroup `T = D(X)` with integral coordinate ring `k[X]`:

1. **Dominance of conjugation** (`AlgebraicGroup.conjugationQuotientAlgHom_injective_of_le_centralizer`): if `B` is smooth and contains the identity component of the centralizer of `T`, then the coordinate comorphism `H →ₐ[k] H ⊗[k] (H ⧸ B)` of the conjugation map `G × B → G`, `(x, b) ↦ x b x⁻¹`, is injective. The proof chooses a regular rational point `t ∈ T(k)` on which every nontrivial adjoint weight is non-unit, translates the conjugation map so that `(1, t)` becomes `(1, 1)`, shows surjectivity of the induced pullback map on derivations via the adjoint weight decomposition, and applies the smooth cotangent injectivity criterion.
2. **Borel covering theorem** (`AlgebraicGroup.exists_conjugate_mem_isBorelOverAlgClosed_of_le_centralizer`): if `B` is a Borel subgroup containing the identity component of the centralizer of `T`, then every rational point `g ∈ G(k)` is conjugate in `G(k)` into `B(k)`. Combining the closed projective orbit `G / B` from `AlgebraicGroup.exists_closed_projectiveOrbit_of_isBorelOverAlgClosed` with the proper incidence projection of `{(y, g) ∈ Y × G | g · y = y}` shows that the union of conjugates of `B` is Zariski-closed in `G`; dominance forces it to be all of `G`, and lifting closed points extracts a rational conjugating element.

**Main Results**

- `AlgebraicGroup.conjugationQuotientAlgHom`
- `AlgebraicGroup.conjugationQuotientAlgHom_injective_of_le_centralizer`
- `AlgebraicGroup.exists_conjugate_mem_isBorelOverAlgClosed_of_le_centralizer`

**Literature-linked results**

- *theorem, exact match* — Dominance of conjugation from a subgroup containing the identity component of a torus centralizer and Borel's theorem that conjugates of a Borel subgroup cover G(k). (2 declarations; Borel 1991)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Closed Projective Orbits of Borel Subgroups

`PaperLib.RepresentationTheory.AlgebraicGroup.BorelOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/BorelOrbit.lean) · 1 public theorems · 12 definitions · 1,363 lines

For a smooth affine algebraic group over an algebraically closed field `k`, represented by a finite-type commutative Hopf algebra `H`, and a Borel subgroup cut out by a Hopf ideal `B`, we construct a finite-dimensional `H`-comodule `N` and a unimodular vector `u : N` whose projective orbit is closed in projective space and whose rational-point stabilizer is exactly `B(k)`.

**Main Results**

- `AlgebraicGroup.exists_closed_projectiveOrbit_of_isBorelOverAlgClosed`: existence of a finite-dimensional representation and unimodular vector whose projective orbit is closed with exact rational stabilizer `B(k)`.

**Literature-linked results**

- *theorem, exact match* — Chevalley's realization of a Borel subgroup as the exact stabilizer of a line in a projective representation with closed projective orbit G/B. (1 declaration; Borel 1991)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Solvability of Groups with a Central Maximal Torus and Regular Cocharacter Centralizers

`PaperLib.RepresentationTheory.AlgebraicGroup.CartanSubgroupSolvable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/CartanSubgroupSolvable.lean) · 9 public theorems · 5 definitions · 1,263 lines

Under standard Lean axioms, this module establishes the central maximal torus solvability criterion and constructs regular cocharacters with solvable connected dynamic Levi subgroups.

**Main results**

- `PaperLib.AlgebraicGroup.weylRatio_sl2Std_apply_basis`: diagonal action of `weylRatio` on `V(m)`.
- `PaperLib.AlgebraicGroup.weylRatio_mul`: multiplicativity of `weylRatio` in `c : Aˣ`.
- `PaperLib.AlgebraicGroup.isSolvable_lieAlgebra_of_central_maximalTorus` and `PaperLib.AlgebraicGroup.geometricallySolvablePoints_of_central_maximalTorus`: connected `CharZero` groups over an algebraically closed field with a central maximal torus are solvable.
- `PaperLib.AlgebraicGroup.exists_regular_cocharacter_of_connected`: existence of a cocharacter whose connected centralizer is geometrically solvable.
- `PaperLib.AlgebraicGroup.not_isSolvable_lieAlgebra_sl2`, `PaperLib.AlgebraicGroup.exists_regular_cocharacter_sl2`, `PaperLib.AlgebraicGroup.isSolvable_lieAlgebra_gm`, `PaperLib.AlgebraicGroup.geometricallySolvablePoints_gm`: concrete applications on `SL₂` and `𝔾ₘ`.

**Literature-linked results**

- *theorem, exact match* — Solvability of connected algebraic groups with central maximal torus and existence of regular cocharacters with solvable connected centralizers (Cartan subgroups). (3 declarations; Borel 1991)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Diagonalizable Group Schemes, Scheme-Valued Points, and Cartier Duality

`PaperLib.RepresentationTheory.AlgebraicGroup.DiagSchemeCharPointsInterop.SchemePointsBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/DiagSchemeCharPointsInterop/SchemePointsBridge.lean) · 57 public theorems · 19 definitions · 1,206 lines

This module bridges the contravariant diagonalizable group-scheme functor `D(-)`, its relative Hopf-spectrum presentation, and its functor of `A`-valued points valued in multiplicative character groups `G →* Aˣ`.

**Main results**

- `Algebra.DiagGroupPartialActInterop.schemeFunctorPointsMulEquiv`: multiplicative equivalence between `A`-valued points of `(schemeFunctor R).obj G` and characters `G.unop →* Aˣ`.
- `Algebra.DiagGroupPartialActInterop.groupSchemeMap_contravariant_hom_simp`: contravariant evaluation formula for `groupSchemeMap` on scheme-valued points.
- `Algebra.DiagGroupPartialActInterop.schemeFunctorIsoHopfSpec_points_compat`: compatibility of `schemeFunctorIsoHopfSpec` with `mapMulEquivOfPresentation` and `groupSchemePointsMulEquiv`.
- `Algebra.DiagGroupPartialActInterop.schemePointsCharDualGroupNatIso` and `Algebra.DiagGroupPartialActInterop.schemePointsAlgNatIso`: natural isomorphisms of `CommGrpCat`-valued functors in both the character group and the test `R`-algebra.
- `Algebra.DiagGroupPartialActInterop.schemePointsMulEquiv_charDual_naturality`: simultaneous bifunctorial naturality square in both `f : G ⟶ H` and `phi : A →ₐ[R] B`.
- `Algebra.DiagGroupPartialActInterop.cartierCharacterOfSchemeHom`: Cartier duality bijection between diagonalizable group-scheme morphisms and character-group homomorphisms over a connected base `PrimeSpectrum R`.
- `Algebra.DiagGroupPartialActInterop.multiplicativeGroupScheme_pointsUnits_equiv`: scheme-valued points of `𝔾ₘ` identified multiplicatively with `Aˣ`, compatible with `laurentEvalEquiv`, characters, cocharacters, and integer power endomorphisms.
- `Algebra.DiagGroupPartialActInterop.muCharacterGroup`, `muGroupScheme`, and `muGroupSchemePointsEquiv`: cyclic group schemes `μₙ = D(ℤ/nℤ)`, their closed immersions into `𝔾ₘ`, annihilation by the `n`-th power map, triviality at `n = 1`, and concrete non-degeneracy witnesses over `ℚ` and `ZMod 7`.
- All proofs use standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Functorial Cartier duality between diagonalizable group schemes and abstract abelian character groups, with explicit point identifications for 𝔾_m and μ_n. (4 declarations; Waterhouse 1979)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Demazure & Grothendieck 1970](https://doi.org/10.1007/bfb0058993), *Propriétés Générales des Schémas en Groupes*


### Differential triviality criterion for representations in characteristic zero

`PaperLib.RepresentationTheory.AlgebraicGroup.DifferentialTriviality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/DifferentialTriviality.lean) · 17 public theorems · 1 definitions · 520 lines

Over a field `k` of characteristic zero, a finite-dimensional representation (right comodule `V`) of a geometrically connected finite-type affine algebraic group `H : FiniteTypeCommHopfAlgCat k` is trivial (`‹Comodule k H V› = Comodule.trivial`) if and only if its differentiated Lie algebra representation `TauCeti.Comodule.differential` vanishes.

**Main results**

- `PaperLib.Comodule.differential_eq_zero_of_eq_trivial`: a trivial comodule has zero differential.
- `PaperLib.Comodule.isTrivial_lieModule_iff_differential_eq_zero`: triviality of the induced `LieModule` structure via `LieRingModule.compLieHom` is equivalent to `differential = 0`.
- `PaperLib.Comodule.baseChange_trivial`, `PaperLib.Comodule.eq_trivial_of_baseChange_eq_trivial`, `PaperLib.Comodule.baseChange_eq_trivial_iff`: base change preserves and reflects triviality of comodules over a field.
- `PaperLib.Comodule.differential_baseChange_mapValue`, `PaperLib.Comodule.differential_baseChange_eq_zero_iff`: compatibility of `differential` with base change of scalars.
- `PaperLib.Comodule.eq_trivial_of_differential_eq_zero_of_isAlgClosed`, `PaperLib.Comodule.differential_eq_zero_iff_eq_trivial_of_isAlgClosed`: algebraically closed characteristic-zero differential triviality criterion.
- `PaperLib.Comodule.differential_eq_zero_iff_eq_trivial`, `PaperLib.Comodule.isTrivial_lieModule_iff_eq_trivial`, `PaperLib.Comodule.not_isTrivial_lieModule_of_ne_trivial`: general characteristic-zero criterion for geometrically connected finite-type affine algebraic groups.
- `PaperLib.Comodule.differential_eq_zero_iff_eq_trivial_of_semisimple`, `PaperLib.Comodule.not_isTrivial_lieModule_of_ne_trivial_of_semisimple`: specialization to semisimple groups.
- `PaperLib.Comodule.standardComodule_sl2_rat_ne_trivial`, `PaperLib.Comodule.differential_standardComodule_sl2_rat_ne_zero`, `PaperLib.Comodule.not_isTrivial_lieModule_standardComodule_sl2_rat`: concrete nontrivial witness on the standard representation of `SL₂` over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Characteristic-zero triviality criterion: a finite-dimensional representation of a geometrically connected affine algebraic group is trivial iff its differentiated Lie-algebra representation vanishes. (6 declarations; Milne 2017; Waterhouse 1979; Jantzen 2007)

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Dynamic Big-Cell Birationality for Connected Affine Algebraic Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.DynamicBigCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/DynamicBigCell.lean) · 1 public theorems · 11 definitions · 373 lines

For a connected finite-type commutative Hopf algebra `H` over an algebraically closed field `C` of characteristic zero and a cocharacter `l : H →ₐc[C] C[T, T⁻¹]`, the dynamic big-cell multiplication morphism induces a `C`-algebra isomorphism on fraction fields `Frac(H) ≃ₐ[C] Frac(U⁻ ⊗[C] (Z₀ ⊗[C] U⁺))`.

**Main results**

- `PaperLib.AlgebraicGroup.dynamicBigCell_fractionRing_algEquiv`: dynamic big-cell birationality `FractionRing H ≃ₐ[C] FractionRing (U⁻ ⊗[C] (Z₀ ⊗[C] U⁺))`.

**Literature-linked results**

- *theorem, exact match* — Birational equivalence Frac(H) ≃ Frac(U⁻ ⊗ Z₀ ⊗ U⁺) induced by the dynamic big-cell multiplication morphism of a connected affine algebraic group. (1 declaration; Springer 1998)

**Sources**: [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Higher Frobenius Kernels, Artin–Schreier Isogeny, and Divided-Power Cartier Self-Duality

`PaperLib.RepresentationTheory.AlgebraicGroup.FrobeniusDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/FrobeniusDuality.lean) · 71 public theorems · 34 definitions · 1,128 lines

Over a commutative ring `R` of prime characteristic `p`, this module develops higher Frobenius kernels `α_{p^r}`, the Artin–Schreier isogeny and its constant cyclic kernel `(ℤ/pℤ)_R`, the divided-power Cartier self-duality of `α_p`, and the pairwise bialgebra non-isomorphism of `α_p`, `μ_p`, and `(ℤ/pℤ)_R` (contrasted with `𝒪(α_2) ≃ₐ[R] 𝒪(μ_2)` at `p = 2`).

**Main definitions**

- `PaperLib.AdditiveGroup.iteratedFrobeniusBialgHom`, `PaperLib.AdditiveGroup.iteratedFrobeniusEnd`: iterated Frobenius bialgebra and functor-of-points endomorphisms on `𝔾ₐ`.
- `PaperLib.AlphaPow.hopfIdeal`, `PaperLib.AlphaPow.CoordinateRing`, `PaperLib.AlphaPow.pPowNilpotent`, `PaperLib.AlphaPow.pointsMulEquiv`, `PaperLib.AlphaPow.inclusion`, `PaperLib.AlphaPow.transitionBialgHom`, `PaperLib.AlphaPow.frobeniusTowerHom`: higher Frobenius kernels `α_{p^r}` and their Frobenius exact tower.
- `PaperLib.ArtinSchreier.artinSchreierBialgHom`, `PaperLib.ArtinSchreier.artinSchreierEnd`, `PaperLib.ArtinSchreier.hopfIdeal`, `PaperLib.ArtinSchreier.CoordinateRing`, `PaperLib.ArtinSchreier.coordFunc`, `PaperLib.ArtinSchreier.lagrangeIdempotent`, `PaperLib.ArtinSchreier.coordBialgEquiv`: Artin–Schreier isogeny and identification of its kernel with `(ℤ/pℤ)_R`.
- `PaperLib.AlphaP.adjoinRootEquiv`, `PaperLib.AlphaP.gen`, `PaperLib.AlphaP.basis`, `PaperLib.AlphaP.dualBasis`, `PaperLib.AlphaP.dualGen`, `PaperLib.AlphaP.selfDualBialgEquiv`, `PaperLib.AlphaP.finiteLocallyFreeHopfAlg`, `PaperLib.AlphaP.finiteLocallyFreeGroupScheme`, `PaperLib.AlphaP.cartierDualIso`, `PaperLib.AlphaP.alphaTwoAlgEquivMuTwo`: divided-power basis, Cartier self-duality of `α_p`, and the characteristic-`2` algebra isomorphism `𝒪(α_2) ≃ₐ[R] 𝒪(μ_2)`.

**Main results**

- `PaperLib.AdditiveGroup.comul_ι_pow_pow`, `PaperLib.AdditiveGroup.counit_ι_pow_pow`, `PaperLib.AdditiveGroup.coe_iteratedFrobeniusBialgHom`: primitivity and iterate properties of iterated Frobenius.
- `PaperLib.AlphaPow.range_inclusion`, `PaperLib.AlphaPow.transitionBialgHom_surjective`, `PaperLib.AlphaPow.ker_frobeniusTowerHom_eq`, `PaperLib.AlphaPow.exists_mem_pPowNilpotent_two_notMem_one`: functor-of-points exactness and strictness of the `α_{p^r}` tower.
- `PaperLib.ArtinSchreier.coordBialgEquiv_gen`, `PaperLib.ArtinSchreier.coordBialgEquiv_symm_delta`, `PaperLib.ArtinSchreier.setOf_pow_sub_self_eq_zero_of_isDomain`: Artin–Schreier kernel equivalence and integral-domain root characterization.
- `PaperLib.AlphaP.ofConv_dualGen_pow_apply`, `PaperLib.AlphaP.dualGen_pow_eq_zero`: divided-power convolution multiplication in `𝒪(α_p)^∨`.
- `PaperLib.AlgebraicGroup.eq_zero_of_comul_eq_prim_monoidAlgebra`, `PaperLib.AlphaP.not_nonempty_bialgEquiv_muP`, `PaperLib.AlphaP.not_nonempty_algEquiv_constant`, `PaperLib.AlphaP.not_nonempty_bialgEquiv_constant`, `PaperLib.RootsOfUnityGroup.not_nonempty_algEquiv_constant`, `PaperLib.RootsOfUnityGroup.not_nonempty_bialgEquiv_constant`: pairwise non-isomorphism of the rank-`p` group schemes `α_p`, `μ_p`, and `(ℤ/pℤ)_R`.

**Literature-linked results**

- *theorem, exact match* — Higher Frobenius kernels α_{p^r}, Artin-Schreier endomorphism and cyclic kernel (ℤ/pℤ)_R, and divided-power Cartier self-duality of α_p. (7 declarations; Waterhouse 1979; Jantzen 2007)
- *theorem, exact match* — Pairwise bialgebra non-isomorphism of the three order-p group schemes α_p, μ_p, and (ℤ/pℤ)_R alongside the ring isomorphism 𝒪(α₂) ≃ 𝒪(μ₂) in characteristic 2. (6 declarations; Waterhouse 1979; Jantzen 2007)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Kolchin's Theorem, Multiplicative Jordan–Chevalley, and Diagonalizable Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.KolchinBorelDiagonalizable.KolchinJordanDiagonalizable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/KolchinBorelDiagonalizable/KolchinJordanDiagonalizable.lean) · 50 public theorems · 12 definitions · 1,389 lines

This module develops three foundational pillars of linear algebraic groups and their rational representations:

1. **Kolchin's Theorem (`kolchinTheorem_unipotentGroup_commonFixVec`)**: Over any field `k`, every subgroup `U ≤ GL(V)` consisting of unipotent automorphisms of a nonzero finite-dimensional `k`-vector space `V` fixes a nonzero vector `v ≠ 0`. We also establish the trace-zero annihilation identity `Tr((u - 1) ∘ x) = 0` for `x` in the `k`-span or `k`-subalgebra generated by `U`, the `Representation k G V` formulations (`kolchinTheorem_representation_commonFixVec`, `kolchinTheorem_representation_fixedLine`), the existence of a `U`-stable complete flag on which `U` acts trivially on successive quotients, and simultaneous unitriangularization (existence of a basis in which every `u ∈ U` is upper-triangular with diagonal entries `1`, equivalently `u - 1` is strictly upper-triangular), and conjugation invariance (`isUnipotent_subgroup_conj_iff`).
2. **Multiplicative Jordan–Chevalley Decomposition (`jordanChevalley_multiplicative_semisimpleUnip`)**: Over any perfect field `k`, every linear automorphism `g ∈ GL(V)` of a finite-dimensional `k`-vector space factors uniquely as `g = g_s * g_u` with `g_s` semisimple, `g_u` unipotent, and `g_s` commuting with `g_u`. Moreover, both `g_s` and `g_u` lie in the `k`-subalgebra `k[g] ⊆ End_k(V)` generated by `g`. We also prove intertwining functoriality (`jordanChevalley_intertwining`), conjugation equivariance, preservation of `g`-invariant subspaces, multiplicativity on commuting pairs, compatibility with inverses and powers, and the characterizations `IsSemisimple g ↔ g_u = 1` and `IsUnipotent g ↔ g_s = 1`.
3. **Representations of Diagonalizable Algebraic Groups (`diagonalizableRep_weightSpace_directSum`)**: For any commutative semiring `k`, any index type `X`, and any right `k[X]`-comodule `V`, the weight spaces `V_x` form an internal direct sum decomposition of `V`. We construct the explicit equivalence `monoidAlgebraComoduleEquivGrading` between `k[X]`-comodule structures and `X`-gradings of `V`, the morphism equivalence characterizing comodule homomorphisms as weight-preserving linear maps, finiteness of weight support in finite dimensions, tensor-product weight addition, and simultaneous diagonalizability and semisimplicity of every point action `D(X)(K) ≃* (X →* Kˣ)`.
4. **Concrete Non-Vacuity Witnesses**: Explicit standard-axiom witnesses for a `2 × 2` unipotent upper-triangular shear subgroup of `GL(k × k)`, the `2 × 2` rational Jordan block `[[2, 1], [0, 2]]` with `g_s = 2·I` and `g_u = [[1, 1/2], [0, 1]]`, and a `𝔾ₘ = D(ℤ)` comodule on `ℚ × ℚ` with weights `0` and `1`.

**Public declarations** (extracted from source; the module docstring lists none)

`kolchinTheorem_representation_commonFixVec`, `kolchinTheorem_representation_fixedLine`, `kolchinTheorem_unipotentGroup_commonFixVec`, `kolchinTheorem_unipotentGroup_fixedLine`, `trace_sub_one_eq_zero_of_isUnipotent`, `trace_eq_finrank_of_isUnipotent`, `det_eq_one_of_isUnipotent`, `trace_sub_one_comp_eq_zero_of_mem_span`, `trace_sub_one_comp_eq_zero_of_mem_adjoin`, `kolchinTheorem_exists_completeFlag`, `kolchinTheorem_exists_unitriangularBasis`, `isUnipotent_subgroup_conj_iff`, `coe_unipotentPart_mem_adjoin`, `jordanChevalley_multiplicative_semisimpleUnip`, `jordanChevalley_multiplicative_unique_and_adjoin`, `jordanChevalley_intertwining`, `semisimplePart_conj`, `unipotentPart_conj`, `semisimplePart_mem_of_mem_invariant`, `unipotentPart_mem_of_mem_invariant`, `jordanChevalley_mul_of_commute`, `semisimplePart_inv`, `unipotentPart_inv`, `semisimplePart_pow`, `unipotentPart_pow`, `isSemisimple_iff_unipotentPart_eq_one`, `isUnipotent_iff_semisimplePart_eq_one`, `isSemisimple_iff_semisimplePart_eq`, `isUnipotent_iff_unipotentPart_eq`, `diagonalizableRep_weightSpace_directSum`, `monoidAlgebraComoduleEquivGrading`, `monoidAlgebraComoduleEquivGrading_apply_coe`, `monoidAlgebraComoduleEquivGrading_symm_apply`, `weightSpace_monoidAlgebraComoduleEquivGrading_symm`, `coact_monoidAlgebraComoduleEquivGrading_symm_of_mem`, `comoduleHomEquivMapWeightSpace`, `comoduleHomEquivMapWeightSpace_apply_coe`, `comoduleHomEquivMapWeightSpace_symm_apply_toLinearMap`, `exists_comoduleHom_iff_map_weightSpace_le`, `diagonalizableRep_finite_weightSupport` …

**Literature-linked results**

- *theorem, exact match* — Kolchin's theorem: every unipotent subgroup of GL(V) over an arbitrary field fixes a nonzero vector and admits a simultaneously unitriangularizable basis. (4 declarations; Kolchin 1948)
- *theorem, exact match* — Multiplicative Jordan–Chevalley decomposition g = g_s g_u over perfect fields and simultaneous weight-space diagonalization of rational representations of diagonalizable groups. (5 declarations; Borel 1991)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Kolchin 1948](https://doi.org/10.2307/1969111), *Algebraic Matric Groups and the Picard-Vessiot Theory of Homogeneous Linear Ordinary Differential Equations*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Norm-One Group Schemes, Quadratic Cayley–Hilbert 90 Parametrization, and Jet Norm Kernels

`PaperLib.RepresentationTheory.AlgebraicGroup.NormTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/NormTorus.lean) · 59 public theorems · 19 definitions · 920 lines

Let `k` be a commutative ring and `k'` a commutative `k`-algebra that is free and finitely generated as a `k`-module of rank `d = Module.finrank k k'`. Building on `TauCeti.Algebra.AlgebraicGroup.NormTorus.Basic`, this module promotes `TauCeti.NormTorus.normHom` to a `k`-bialgebra morphism, constructs the norm-one affine group scheme `R^{(1)}_{k'/k} 𝔾ₘ` and its functor-of-points isomorphism, and develops the quadratic Cayley stereographic parametrization, quadratic Hilbert's Theorem 90, hyperbolic splitting, and dual-number jet norm kernel decomposition.

**Main definitions**

- `PaperLib.NormTorus.normCoordHom`, `PaperLib.NormTorus.normBialgHom`: `CommHopfAlgCat` morphism and `k`-bialgebra homomorphism enhancing `TauCeti.NormTorus.normHom`.
- `PaperLib.NormTorus.normOneHopfIdeal`, `PaperLib.NormTorus.normOneCoordHopfAlgebra`, `PaperLib.NormTorus.normOneGroupScheme`, `PaperLib.NormTorus.normOneGroupSchemeι`: kernel Hopf ideal, coordinate Hopf algebra, and closed subgroup scheme representing `R^{(1)}_{k'/k} 𝔾ₘ`.
- `PaperLib.NormTorus.normOnePointsMulEquiv`: natural group isomorphism `WithConv (normOneCoordHopfAlgebra k k' →ₐ[k] R) ≃* normOne k k' R`.
- `PaperLib.NormTorus.quadraticNormOne`, `PaperLib.NormTorus.quadraticTensorAlgEquiv`, `PaperLib.NormTorus.normOneQuadraticMulEquiv`: scalar extension and norm-one unit group for `QuadraticAlgebra k d 0`.
- `PaperLib.NormTorus.cayleyElem`, `PaperLib.NormTorus.cayleyUnit`, `PaperLib.NormTorus.cayleyParamEquiv`: stereographic Cayley elements, units, and birational chart bijection when `IsUnit (2 : R)`.
- `PaperLib.NormTorus.hyperbolicSplitMulEquiv`: hyperbolic splitting `quadraticNormOne (c ^ 2) ≃* Rˣ`.
- `PaperLib.NormTorus.dualNumberTensorAlgEquiv`, `PaperLib.NormTorus.normOneDualNumberMulEquiv`, `PaperLib.NormTorus.unipotentEmbed`: dual-number scalar extension, norm-kernel decomposition, and unipotent additive embedding.

**Main results**

- `PaperLib.NormTorus.normBialgHom_toAlgHom`, `PaperLib.NormTorus.pointsMulEquiv_comp_normBialgHom`, `PaperLib.NormTorus.isPullback_normOneGroupScheme`, `PaperLib.NormTorus.normOnePointsMulEquiv_mapValue`: bialgebra compatibility, pullback kernel property, and functoriality of `R^{(1)}_{k'/k} 𝔾ₘ`.
- `PaperLib.NormTorus.comap_unitsMap_includeRight_normOne`, `PaperLib.NormTorus.preimage_unitsMap_includeRight_normOne`: diagonal preimage `rootsOfUnity d R`.
- `PaperLib.NormTorus.coe_norm_quadraticAlgebra`, `PaperLib.NormTorus.norm_cayleyElem`, `PaperLib.NormTorus.one_sub_mul_sq_mul_one_add_re`, `PaperLib.NormTorus.cayleyElem_im_mul_inv`: quadratic norm compatibility and Cayley identities.
- `PaperLib.NormTorus.quadratic_hilbert90`, `PaperLib.NormTorus.norm_neg_one_quadratic_zero`, `PaperLib.NormTorus.not_exists_star_mul_inv_eq_neg_one`: quadratic Hilbert's Theorem 90 and its sharp failure at `d = 0`.
- `PaperLib.NormTorus.coe_norm_dualNumber`, `PaperLib.NormTorus.norm_dualNumber_comp_units`, `PaperLib.NormTorus.unipotentEmbed_injective`, `PaperLib.NormTorus.unipotentEmbed_rat_zpow_eq_one_iff`, `PaperLib.NormTorus.card_rootsOfUnity_two_rat`: dual-number norm formula and infinite-order unipotent witness over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Norm-one affine group scheme of a finite free commutative algebra, functor of points, quadratic Cayley/Hilbert-90 parametrization, hyperbolic splitting, and dual-number jet kernel. (9 declarations; Waterhouse 1979; Milne 2017)
- *theorem, exact match* — Pullback kernel property of the norm-one group scheme, functorial point identification, and unipotent embedding on dual-number jet norm kernels. (4 declarations; Waterhouse 1979; Milne 2017)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Birational Rationality and Principal Rational Charts for Connected Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.PrincipalRationalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/PrincipalRationalChart.lean) · 2 public theorems · 10 definitions · 564 lines

For a connected finite-type commutative Hopf algebra `H` over an algebraically closed field `C` of characteristic zero, dynamic big-cell birationality combined with unipotent exponential coordinates and solvable rationality produces `Frac(H) ≃ₐ[C] Frac(C[T₀, …, T_{d-1}])` (`d = dim_C Lie(H)`), which shrinks and translates to a principal rational chart at the identity.

**Main results**

- `PaperLib.AlgebraicGroup.connected_fractionRing_algEquiv_mvPolynomial`: `C`-algebra isomorphism `Frac(H) ≃ₐ[C] Frac(C[T₀, …, T_{d-1}])`.
- `PaperLib.AlgebraicGroup.exists_principal_chart_at_counit_of_fractionRing_algEquiv`: translation and denominator-clearing reduction from a fraction-field isomorphism to a principal chart at `ε`.

**Literature-linked results**

- *theorem, close match* — Unirationality/rationality Frac(H) ≃ C(T₀, …, T_{d-1}) and existence of a principal rational chart at the identity of a connected linear algebraic group over an algebraically closed field of characteristic zero. (2 declarations; van der Put & Singer 1997)

**Sources**: [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Rank-Zero Solvability and Cartan Subgroups

`PaperLib.RepresentationTheory.AlgebraicGroup.RankZeroUnipotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/RankZeroUnipotent.lean) · 3 public theorems · 7 definitions · 1,393 lines

Over an algebraically closed field `k` of arbitrary characteristic, a smooth connected affine algebraic group with no nontrivial closed torus subgroup is solvable, the identity component of the centralizer of a maximal torus is solvable (the Cartan subgroup theorem), and every smooth affine algebraic group possesses a maximal torus whose centralizer identity component is contained in a Borel subgroup.

**Main results**

- `AlgebraicGroup.isSolvable_of_forall_torus_eq_augmentation`: a smooth connected affine algebraic group over an algebraically closed field whose only torus closed subgroup is the identity is solvable.
- `AlgebraicGroup.isSolvable_centralizer_identityComponent_of_isMaximalTorus`: the identity component of the centralizer of a maximal torus in a smooth affine algebraic group over an algebraically closed field is solvable.
- `AlgebraicGroup.exists_isBorelOverAlgClosed_le_centralizer_identityComponent`: every smooth affine algebraic group over an algebraically closed field admits a maximal torus whose centralizer identity component lies inside a Borel subgroup.

**Literature-linked results**

- *theorem, exact match* — Solvability (and hence unipotence) of smooth connected affine algebraic groups of reductive rank zero, solvability of Cartan subgroups Z_G(T)°, and containment in a Borel subgroup. (3 declarations; Borel 1991)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


### Dense Rational Charts at the Identity for Connected Algebraic Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.RationalChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/RationalChart.lean) · 17 public theorems · 11 definitions · 881 lines

This module formalizes dense rational charts at the identity of an affine algebraic group over a field `C`, represented by a finite-type commutative Hopf algebra `H` over `C`. A dense rational chart at the identity consists of:

1. a regular function `f ∈ H` nonvanishing at the identity (`IsUnit (Coalgebra.counit f)`) whose localization map `H → H_f` is injective (so `Spec H_f ↪ Spec H` is schematically dense);
2. a polynomial `q ∈ C[T₀, …, T_{d-1}]` in `d = dim_C Lie(H)` variables with `q(0)` a unit; and
3. a `C`-algebra isomorphism `φ : H_f ≃ₐ[C] C[T]_q` sending the identity point `ε : H_f → C` to evaluation at the origin `0 : C^d`.

**Main Declarations**

- `AlgebraicGroup.evalZeroLoc`: evaluation at `0` on `C[T₀, …, T_{n-1}]_q`.
- `AlgebraicGroup.counitLoc`: the counit extended to `H_f`.
- `AlgebraicGroup.HasDenseRationalChartAtIdentity`: existence of a dense rational chart at `1_G`.
- `AlgebraicGroup.chartPartialDerivation`: pulls back `∂/∂T_j|_0` along a rational chart.
- `AlgebraicGroup.linearIndependent_chartPartialDerivation` and `AlgebraicGroup.chartLieBasis`: the chart partial derivatives form a basis of the tangent Lie algebra `Lie(H)`.
- `AlgebraicGroup.conormalSubspace_eq_bot_of_chartPartialDerivation_vanish` and `AlgebraicGroup.hopfIdeal_eq_bot_of_chartPartialDerivation_vanish`: a closed subgroup whose defining Hopf ideal is killed by all chart partial derivatives has zero conormal space, and is trivial when smooth and connected.
- `AlgebraicGroup.hasDenseRationalChartAtIdentity_of_connected`: every connected affine algebraic group over an algebraically closed field of characteristic zero admits a dense rational chart at the identity (Chevalley, 1954, Cor. 2; Borel, 1991, §14.14; Springer, 1998, Thm. 8.3.6 & Cor. 8.5.4; Milne, 2017, Thm. 21.84 & Cor. 21.85).
- `AlgebraicGroup.hasDenseRationalChartAtIdentity_gl` (`_glOne`): standard-axioms `GL_n` cases.
- `AlgebraicGroup.not_hasDenseRationalChartAtIdentity_muTwo`: standard-axioms sharpness counterexample showing that connectedness cannot be dropped (`μ₂` in characteristic zero).

**Literature-linked results**

- *theorem, close match* — Rationality of connected linear algebraic groups in characteristic zero and tangent-space determination via coordinate derivations on a dense rational chart. (4 declarations; Chevalley 1954)

**Sources**: [Chevalley 1954](https://doi.org/10.2969/jmsj/00630303), *On algebraic group varieties*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Semisimple Elements Lie in Tori

`PaperLib.RepresentationTheory.AlgebraicGroup.SemisimpleTorusCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/SemisimpleTorusCover.lean) · 9 public theorems · 6 definitions · 463 lines

This module proves Milne's theorem that in a smooth connected affine algebraic group over an algebraically closed field, every semisimple rational point lies in a torus, together with base-case and sharpness results under standard Lean axioms:

- `AlgebraicGroup.exists_torus_quotientPointsSubgroup_mem_of_isSemisimplePoint`: every semisimple `k`-point of a smooth connected finite-type affine group scheme over an algebraically closed field `k` belongs to the `k`-points subgroup of a torus closed subgroup (Milne, *Algebraic Groups*, 2017, Corollary 17.36).
- `AlgebraicGroup.splitTorusCommHopfAlgProperty_generalLinear_one`, `AlgebraicGroup.torusCommHopfAlgProperty_generalLinear_one`, `AlgebraicGroup.torusCommHopfAlgProperty_quotient_bot_generalLinear_one`, `AlgebraicGroup.exists_torus_quotientPointsSubgroup_mem_generalLinear_one`: the rank-one general linear group `GL₁` is itself a split torus (hence a torus), so every `k`-point of `GL₁` unconditionally lies in the torus subgroup cut out by the zero Hopf ideal `⊥`.
- `AlgebraicGroup.mu2FiniteTypeHopfAlg`, `AlgebraicGroup.mu2NegOnePoint`, `AlgebraicGroup.smoothCommHopfAlgProperty_mu2`, `AlgebraicGroup.not_connectedSpace_primeSpectrum_mu2`, `AlgebraicGroup.isSemisimplePoint_mu2NegOnePoint`, `AlgebraicGroup.not_exists_torus_quotientPointsSubgroup_mem_mu2NegOnePoint`: over an algebraically closed field of characteristic zero, `μ₂` is smooth and its point `-1` is semisimple, yet `μ₂` is disconnected and `-1` lies in no torus closed subgroup of `μ₂` (showing that the connectedness hypothesis in Milne's theorem cannot be dropped).

**Main declarations**

- `AlgebraicGroup.exists_torus_quotientPointsSubgroup_mem_of_isSemisimplePoint`: Milne's torus-covering theorem for semisimple points.
- `AlgebraicGroup.splitTorusCommHopfAlgProperty_generalLinear_one`, `AlgebraicGroup.torusCommHopfAlgProperty_generalLinear_one`, `AlgebraicGroup.torusCommHopfAlgProperty_quotient_bot_generalLinear_one`, `AlgebraicGroup.exists_torus_quotientPointsSubgroup_mem_generalLinear_one`: rank-one `GL₁` base case.
- `AlgebraicGroup.mu2FiniteTypeHopfAlg`, `AlgebraicGroup.mu2NegOnePoint`, `AlgebraicGroup.smoothCommHopfAlgProperty_mu2`, `AlgebraicGroup.not_connectedSpace_primeSpectrum_mu2`, `AlgebraicGroup.isSemisimplePoint_mu2NegOnePoint`, `AlgebraicGroup.not_exists_torus_quotientPointsSubgroup_mem_mu2NegOnePoint`: `μ₂` sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Every semisimple rational point of a smooth connected affine algebraic group over an algebraically closed field lies in a closed torus subgroup (Milne, Corollary 17.36). (1 declaration; Milne 2017)
- *theorem, close match* — Sharpness witness on the disconnected group scheme μ₂ showing connectedness is essential for semisimple elements to lie in tori. (3 declarations; Milne 2017)

**Sources**: [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Constant-Form Similitude Group Schemes, Multiplier Exactness, and Classical Similitudes

`PaperLib.RepresentationTheory.AlgebraicGroup.Similitude` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/Similitude.lean) · 84 public theorems · 37 definitions · 1,131 lines

For a commutative ring $R$, $n \in \mathbb{N}$, and $C \in M_n(R)$ (covering $n = 0$ and trivial rings without nondegeneracy assumptions), we construct $\mathrm{GSim}_{n,R}(C) \hookrightarrow \mathrm{GL}_{n,R} \times_{\mathrm{Spec}(R)} \mathbb{G}_{m,R}$, prove its functor of points, multiplier character, isometric kernel, and $(\det g)^2 = \mu^n$, and contrast $\mathrm{GSp}_{2m}$ Lagrangian splitting with $\mathrm{GO}_n(\mathbb{R})$ multiplier positivity.

**Main definitions**

- `PaperLib.ConstantForm.similitudeSubgroup`, `PaperLib.ConstantForm.mapSimilitudeSubgroup`: constant-form similitude subgroup $\mathrm{GSim}_n(C)(A) \le \mathrm{GL}_n(A) \times A^\times$ and its covariant functoriality along $R$-algebra homomorphisms.
- `PaperLib.ConstantForm.ambientCoordHopfAlgebra`, `PaperLib.ConstantForm.ambientGenericMatrix`, `PaperLib.ConstantForm.ambientMultiplierT`, `PaperLib.ConstantForm.similitudeRelationMatrix`, `PaperLib.ConstantForm.similitudeHopfIdeal`, `PaperLib.ConstantForm.similitudeCoordHopfAlgebra`, `PaperLib.ConstantForm.similitudeCoordMap`, `PaperLib.ConstantForm.similitudeGroupScheme`: ambient product Hopf algebra, similitude relation matrix, Hopf ideal $I_C$, quotient coordinate Hopf algebra, and affine group scheme $\mathrm{GSim}_{n,R}(C)$.
- `PaperLib.ConstantForm.multiplierBialgHom`, `PaperLib.ConstantForm.multiplierCoordHom`, `PaperLib.ConstantForm.multiplierHom`, `PaperLib.ConstantForm.isometricSubgroup`: multiplier character morphism and constant-form isometric subgroup.
- `PaperLib.GeneralSymplectic.similitudeSubgroup`, `PaperLib.GeneralSymplectic.coordinateHopfAlgebra`, `PaperLib.GeneralSymplectic.groupScheme`, `PaperLib.GeneralSymplectic.diagonalSplitting`: general symplectic similitude group scheme $\mathrm{GSp}_{2m,R}$ and Lagrangian diagonal splitting.
- `PaperLib.GeneralOrthogonal.similitudeSubgroup`, `PaperLib.GeneralOrthogonal.coordinateHopfAlgebra`, `PaperLib.GeneralOrthogonal.groupScheme`: general orthogonal similitude group scheme $\mathrm{GO}_{n,R}$.

**Main results**

- `PaperLib.ConstantForm.counit_similitudeRelationMatrix`, `PaperLib.ConstantForm.similitudeRelationMatrix_map_comul`, `PaperLib.ConstantForm.similitudeRelationMatrix_map_antipode`: Hopf-ideal closure framing identities for the similitude relation matrix $\mathcal{R}_C$.
- `PaperLib.ConstantForm.similitudeHopfIdeal_toIdeal_le_ker_iff`, `PaperLib.ConstantForm.similitudePointsMulEquiv`, `PaperLib.ConstantForm.similitudePointsMulEquiv_mapValue`, `PaperLib.ConstantForm.fst_injective_of_isUnit_entry`: universal functor-of-points isomorphism, naturality, and matrix faithfulness when $C$ has a unit entry.
- `PaperLib.ConstantForm.pointsMulEquiv_comp_multiplierBialgHom`, `PaperLib.ConstantForm.kerMultiplierMulEquiv`, `PaperLib.ConstantForm.constantFormPointsMulEquiv`, `PaperLib.ConstantForm.det_sq_eq_multiplier_pow`: multiplier compatibility, isometric kernel identification, and $(\det g)^2 = \mu^n$.
- `PaperLib.GeneralSymplectic.surjective_multiplierHom`, `PaperLib.GeneralSymplectic.neg_one_mem_range_multiplierHom_real`, `PaperLib.GeneralOrthogonal.multiplier_pos_real`, `PaperLib.GeneralOrthogonal.range_multiplierHom_real`, `PaperLib.GeneralOrthogonal.neg_one_notMem_range_multiplierHom_real`, `PaperLib.GeneralOrthogonal.not_surjective_multiplierHom_real`, `PaperLib.GeneralOrthogonal.neg_one_symplectic_vs_orthogonal_real`: split surjectivity of the $\mathrm{GSp}_{2m}$ multiplier versus real positivity of the $\mathrm{GO}_n(\mathbb{R})$ multiplier, contrast at $-1$, and rational witnesses.

**Literature-linked results**

- *theorem, exact match* — Constant-form similitude group scheme GSim_{n,R}(C), multiplier character, isometric kernel identification, and general symplectic/orthogonal specializations. (9 declarations; Waterhouse 1979; Milne 2017)
- *theorem, exact match* — Surjectivity of the symplectic similitude multiplier versus positivity/non-surjectivity of the real orthogonal multiplier character. (5 declarations; Waterhouse 1979; Milne 2017)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


### Birational Rationality of Connected Solvable Algebraic Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.SolvableRationality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/SolvableRationality.lean) · 3 public theorems · 15 definitions · 1,494 lines

Over an algebraically closed field $C$ of characteristic zero, every connected solvable affine algebraic group of finite type has function field purely transcendental over $C$ of transcendence degree equal to the dimension of its Lie algebra. Equivalently, its coordinate Hopf algebra $H$ has fraction field $C$-algebra isomorphic to $\mathrm{Frac}(C[X_1, \dots, X_d])$, where $d = \dim_C \mathrm{Lie}(H)$.

**Main results**

- `PaperLib.AlgebraicGroup.fractionRing_algEquiv_polynomial_kerSubalgebra_of_isLocallyNilpotent`
- `PaperLib.AlgebraicGroup.solvable_fractionRing_algEquiv_mvPolynomial`
- `PaperLib.AlgebraicGroup.exists_nonabelian_connected_solvable_rational`

**Literature-linked results**

- *theorem, exact match* — Slice theorem for nonzero locally nilpotent derivations in characteristic zero yielding Frac(A) ≃ Frac(ker(D)[X]). (1 declaration; Freudenburg 2017)
- *theorem, exact match* — Rosenlicht's rationality theorem: every connected solvable affine algebraic group over an algebraically closed field (here in characteristic zero) has purely transcendental function field. (2 declarations; Rosenlicht 1956)

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Rosenlicht 1956](https://doi.org/10.2307/2372523), *Some Basic Theorems on Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


### Semisimple Torus Cover for Connected Solvable Algebraic Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.SolvableTorusCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/SolvableTorusCover.lean) · 5 public theorems · 2 definitions · 1,395 lines

Over an algebraically closed field `k` of arbitrary characteristic, every semisimple rational point of a smooth connected solvable affine algebraic group `B` lies in a closed torus subgroup of `B`.

**Main results**

- `AlgebraicGroup.groupLikeSpannedProperty_quotient_vanishingIdeal_zpowers`: the Zariski closure of the cyclic subgroup generated by a semisimple rational point is diagonalizable.
- `AlgebraicGroup.exists_diagonalizable_surjection_of_isSemisimplePoint`: realizes that closure explicitly as the kernel of a surjection onto a finitely generated group algebra.
- `AlgebraicGroup.surjective_mapDomain_of_faithfullyFlat`: faithfully flat morphisms of affine algebraic groups of finite type over an algebraically closed field induce surjections on rational points.
- `AlgebraicGroup.surjective_derivationComp_coinvariantsι`: the quotient of a smooth affine algebraic group by a smooth normal closed subgroup induces a surjection on Lie algebras.
- `AlgebraicGroup.exists_torus_quotientPointsSubgroup_mem_of_isSolvable`: every semisimple rational point of a smooth connected solvable affine algebraic group over an algebraically closed field lies in a closed torus subgroup.

**Literature-linked results**

- *theorem, exact match* — Diagonalizability of the Zariski closure of a cyclic subgroup generated by a semisimple element and containment of every semisimple point of a connected solvable algebraic group in a torus. (4 declarations; Borel 1991)

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*


### Split Reductive Root Data, Parabolic Levi Subsystems, and Bruhat Coset Decomposition

`PaperLib.RepresentationTheory.AlgebraicGroup.SplitReductiveParabolic.ParabolicLeviBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/SplitReductiveParabolic/ParabolicLeviBruhat.lean) · 61 public theorems · 28 definitions · 1,402 lines

This module builds a Demazure–SGA3 foundation for based split reductive root data `(X, Φ, X^∨, Φ^∨)` with base `Δ`, standard parabolic subsets `I ⊆ Δ`, Levi root subsystems `Φ_I`, closed unipotent radical root sets `Φ⁺ \ Φ_I`, minimal-length parabolic Weyl representatives `W^I` with unique length-additive factorization `W = W^I · W_I`, Richardson and parabolic Bruhat intervals, and Chevalley group parabolic/Levi/unipotent subgroups over arbitrary commutative base rings. All results are proved under standard Lean axioms.

**Main declarations**

- `RepresentationTheory.SplitReductiveFrobSplit.SplitReductiveRootDatumPkg`, `dual`, `ofDynkinType`, `glCoordinatePkg`: Demazure–SGA3 split reductive root data `(X, Φ, Y, Φ^∨)`.
- `RepresentationTheory.SplitReductiveFrobSplit.parabolicLeviRoots`, `parabolicUnipotentRoots`, `parabolicLeviPkg`, `parabolicSubset_leviUnipotent_rootPartition`: Levi subsystem `Φ_I`, closed unipotent radical roots `Φ⁺ \ Φ_I`, and Levi subdatum.
- `RepresentationTheory.SplitReductiveFrobSplit.parabolicWeylSubgroup`, `parabolicMinimalCosetReps`, `parabolicBruhatInterval`, `parabolicBruhat_minimalCoset_lengthDecomp`: minimal coset reps `W^I`, factorization `W = W^I · W_I`, and Richardson intervals.
- `RepresentationTheory.SplitReductiveFrobSplit.chevalleyParabolicSubgroup`, `chevalleyLeviSubgroup`, `chevalleyUnipotentRadical`, `chevalley_field_parabolic_bruhat_partition`, `sl3Parabolic_rootPartition_witness`: Chevalley subgroups over any commutative ring `A`, field Bruhat partition, and `SL_3`/`GL_3` witnesses.

**Literature-linked results**

- *theorem, exact match* — Levi/unipotent root partition, length-additive factorization W = W^I · W_I, Levi–unipotent generation of parabolic subgroups, and the parabolic Bruhat coset decomposition. (4 declarations; Demazure & Grothendieck 1970)

**Sources**: [Demazure & Grothendieck 1970](https://doi.org/10.1007/bfb0059027), *Structure des Schémas en Groupes Réductifs*; [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*


### Group Involutions, Richardson Symmetrization, Descendants, and Fixed Group Schemes

`PaperLib.RepresentationTheory.AlgebraicGroup.SymmetricPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/SymmetricPair.lean) · 32 public theorems · 14 definitions · 458 lines

Let $G$ be a group equipped with an involutive automorphism $\theta \in \mathrm{Aut}(G)$ ($\theta^2 = 1$). The fixed subgroup $G^\theta = \{g \in G \mid \theta(g) = g\}$ forms a symmetric subgroup of $G$, and Richardson's symmetrization map $s_\theta : G \to G$, $s_\theta(g) = g^{-1}\,\theta(g)$, embeds the right coset space $G^\theta \backslash G$ injectively into the $\theta$-anti-fixed locus $\{x \in G \mid \theta(x) = x^{-1}\}$ while intertwining right multiplication on $G^\theta \backslash G$ with $\theta$-twisted conjugation $x \mapsto g^{-1}\,x\,\theta(g)$.

**Main definitions**

- `PaperLib.MulAut.IsInvolution`, `PaperLib.MulAut.fixedPointSubgroup`, `PaperLib.MulAut.symmetrization`, `PaperLib.MulAut.rightTwistedConj`: group involutions, symmetric fixed subgroups $G^\theta$, Richardson symmetrization $g \mapsto g^{-1}\theta(g)$, and $\theta$-twisted right conjugation.
- `PaperLib.MulAut.descendantInvolution`, `PaperLib.MulAut.IsInvolution.centralizerInvolution`: descendant twisted automorphism $\theta_s = \mathrm{conj}(s) \circ \theta$ and restricted involution on the centralizer $Z_G(s)$.
- `PaperLib.MulAut.antiFixedSubgroup`, `PaperLib.MulAut.symmetrizationHom`: commutative torus anti-fixed subgroup $T^{-\theta}$ and symmetrization homomorphism $t \mapsto t^{-1}\theta(t)$.
- `PaperLib.FiniteTypeCommHopfAlgCat.fixedSubgroupHopfIdeal`, `PaperLib.FiniteTypeCommHopfAlgCat.fixedSubgroupCoordAlg`, `PaperLib.FiniteTypeCommHopfAlgCat.fixedSubgroupCoordMap`, `PaperLib.FiniteTypeCommHopfAlgCat.liftFixedSubgroupCoordAlg`, `PaperLib.FiniteTypeCommHopfAlgCat.fixedIdentityComponentCoordAlg`, `PaperLib.FiniteTypeCommHopfAlgCat.fixedIdentityComponentCoordMap`: scheme-theoretic fixed subgroup $G^\theta$ and identity component $(G^\theta)^\circ$.

**Main results**

- `PaperLib.MulAut.symmetrization_eq_iff`, `PaperLib.MulAut.IsInvolution.theta_symmetrization`, `PaperLib.MulAut.IsInvolution.conj_mem_fixedPointSubgroup_iff_of_centralizer`, `PaperLib.MulAut.IsInvolution.symmetrization_mul_centralizer`: coset injectivity of symmetrization, $\theta$-stability of centralizers $Z_G(s)$ for $\theta(s) = s^{-1}$, injectivity of the descendant coset map, and exact commutativity of the descendant symmetrization square $s_\theta(x z) = s_{\theta|_{G_s}}(z) \cdot s_\theta(x)$.
- `PaperLib.MulAut.ker_symmetrizationHom`, `PaperLib.MulAut.sq_mem_range_symmetrizationHom`: kernel and image properties of $t \mapsto t^{-1}\theta(t)$ on an abelian group.
- `PaperLib.FiniteTypeCommHopfAlgCat.comp_fixedSubgroupCoordMap`, `PaperLib.FiniteTypeCommHopfAlgCat.fixedSubgroupCoordMap_comp_lift`, `PaperLib.FiniteTypeCommHopfAlgCat.liftFixedSubgroupCoordAlg_unique`: universal coequalizer property of the fixed subgroup coordinate Hopf algebra.

**Literature-linked results**

- *theorem, exact match* — Group involutions, fixed-point subgroups, Richardson's symmetrization map s_θ(g) = g⁻¹ θ(g), twisted conjugation, and coordinate Hopf algebras of G^θ and (G^θ)⁰. (9 declarations; Richardson 1982; Springer 1998)
- *theorem, exact match* — Coset-fiber characterization of Richardson symmetrization, twisted-conjugation equivariance, and universal quotient property of the fixed-point group scheme G^θ. (6 declarations; Richardson 1982; Springer 1998)

**Sources**: [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Richardson 1982](https://doi.org/10.1007/bf01389396), *Orbits, invariants, and representations associated to involutions of reductive groups*


### Exponential Coordinates for Connected Unipotent Algebraic Groups

`PaperLib.RepresentationTheory.AlgebraicGroup.UnipotentExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/AlgebraicGroup/UnipotentExponential.lean) · 6 public theorems · 17 definitions · 965 lines

In characteristic zero, every connected unipotent affine algebraic group over an algebraically closed field `C` is isomorphic as an affine scheme to affine space `𝔸ᵈ` of dimension `d = dim_C Lie(U)`. Equivalently, its coordinate Hopf algebra `U` is isomorphic as a `C`-algebra to the polynomial ring `C[T₀, …, T_{d-1}]`, sending the counit to evaluation at `0`.

**Main definitions**

- `PaperLib.AlgebraicGroup.unipotentCoordinateAlgEquiv`: for a connected unipotent affine group over an algebraically closed field of characteristic zero, an explicit `C`-algebra isomorphism `U ≃ₐ[C] MvPolynomial (Fin d) C` with `d = dim_C Lie(U)`.
- `PaperLib.AlgebraicGroup.unipotentFractionRingAlgEquiv`: the induced `C`-algebra isomorphism on fraction fields `FractionRing U ≃ₐ[C] FractionRing (MvPolynomial (Fin d) C)`.
- `PaperLib.AlgebraicGroup.unipotentLocalizationAwayOneAlgEquiv`: localization-at-`1` coordinate isomorphism `U_1 ≃ₐ[C] C[T₀, …, T_{d-1}]_1`.

**Main results**

- `PaperLib.AlgebraicGroup.isDomain_of_charZero_of_connected`: a connected finite-type commutative Hopf algebra over a field of characteristic zero is an integral domain.
- `PaperLib.AlgebraicGroup.eval_zero_unipotentCoordinateAlgEquiv`: the coordinate isomorphism sends the counit to evaluation at `0`.
- `PaperLib.AlgebraicGroup.unipotentFractionRingAlgEquiv_algebraMap` and `PaperLib.AlgebraicGroup.unipotentLocalizationAwayOneAlgEquiv_algebraMap`: compatibility with the canonical embeddings.
- `PaperLib.AlgebraicGroup.exists_localizationAwayOne_chart_of_unipotent`: global chart data at `1`.
- `PaperLib.AlgebraicGroup.exists_nonabelian_connected_unipotent`: existence of a three-dimensional non-abelian connected unipotent group (`U₃`).

**Literature-linked results**

- *theorem, exact match* — Isomorphism of connected characteristic-zero unipotent algebraic groups with affine space 𝔸^d preserving the identity section. (3 declarations; Hochschild 1981)

**Sources**: [Hochschild 1981](https://doi.org/10.1007/978-1-4613-8114-3), *Basic Theory of Algebraic Groups and Lie Algebras*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*


