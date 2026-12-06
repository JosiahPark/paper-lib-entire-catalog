# Locally Finite Derivation

Area `PaperLib.RingTheory.LocallyFiniteDerivation` of DeepMind's PaperLib: 8 modules, 144 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 51 | Locally Finite and Semisimple Derivations and Automorphisms |
| `Exp` | 23 | The Exponential Map of Locally Finite Derivations over `ℂ` |
| `Isotropy` | 10 | Isotropy Subgroups of Derivations and Algebra Automorphisms |
| `Jordan` | 28 | Additive Jordan–Chevalley Decomposition for Locally Finite Derivations |
| `JordanAut` | 18 | Multiplicative Jordan–Chevalley Decomposition for Locally Finite Automorphisms |
| `NontrivialIsotropy` | 7 | Taylor Exponentials, Eigenspace Characters, and Nontrivial Isotropy |
| `Plane` | 2 | Classification of Locally Finite Plane Derivations |
| `PlaneAut` | 5 | Classification and Linearization of Locally Finite Plane Automorphisms |

### Locally Finite and Semisimple Derivations and Automorphisms

`PaperLib.RingTheory.LocallyFiniteDerivation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/Basic.lean) · 51 public theorems · 9 definitions · 1,360 lines

This module introduces locally finite and semisimple derivations and algebra automorphisms, their orbit submodules, monic-polynomial annihilator characterizations, generator criteria, and conjugation invariance, together with concrete witnesses on `ℚ[X]`:

1. **Endomorphism orbit submodules (`Module.End.orbitSubmodule`)**: finite-generation criteria via monic annihilating polynomials, stability under scalar multiples, commuting sums and products (over Noetherian rings), and subspace eigenvector descent.
2. **Locally finite and semisimple derivations (`Derivation.orbitSubmodule`, `Derivation.IsLocallyFinite`, `Derivation.IsSemisimple`)**: monic-polynomial criterion, inclusions from local nilpotency and semisimplicity, scalar/commuting-sum/conjugation closure, algebra-generator criteria, and finite-dimensional subspace characterization over algebraically closed fields.
3. **Locally finite, semisimple, and unipotent automorphisms (`AlgEquiv.IsLocallyFinite`, `AlgEquiv.IsSemisimple`, `AlgEquiv.IsUnipotent`)**: monic-polynomial criterion, inverse stability over fields, generator criteria, and conjugation invariance.
4. **Non-vacuity and sharpness witnesses**: `Polynomial.derivative'` (locally nilpotent hence locally finite), `X • derivative'` (semisimple hence locally finite), and `X ^ 2 • derivative'` (not locally finite) on `ℚ[X]`.

**Main declarations**

- `Module.End.orbitSubmodule`, `Module.End.finite_orbitSubmodule_iff_exists_monic_aeval_eq_zero`, `Derivation.orbitSubmodule`, `Derivation.IsLocallyFinite`, `Derivation.isLocallyFinite_iff`, `Derivation.isLocallyFinite_iff_exists_monic_aeval_eq_zero`, `Derivation.IsLocallyNilpotent.isLocallyFinite`, `Derivation.IsLocallyFinite.smul`, `Derivation.IsLocallyFinite.add_of_commute`, `Derivation.isLocallyFinite_conjAlgEquiv_iff`, `Derivation.isLocallyFinite_of_adjoin_eq_top`.
- `Derivation.IsSemisimple`, `Derivation.isSemisimple_iff`, `Derivation.IsSemisimple.isLocallyFinite`, `Derivation.isSemisimple_conjAlgEquiv_iff`, `Derivation.isSemisimple_iff_isLocallyFinite_and_forall_submodule`, `Derivation.isSemisimple_of_adjoin_eq_top`.
- `AlgEquiv.orbitSubmodule`, `AlgEquiv.IsLocallyFinite`, `AlgEquiv.IsSemisimple`, `AlgEquiv.IsUnipotent`, `AlgEquiv.isLocallyFinite_iff_exists_monic_aeval_eq_zero`, `AlgEquiv.IsLocallyFinite.inv`, `AlgEquiv.isLocallyFinite_of_adjoin_eq_top`, `AlgEquiv.isLocallyFinite_conj_iff`.

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Furter & Maubach 2007](https://doi.org/10.1016/j.jpaa.2007.02.005), *Locally finite polynomial endomorphisms*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### The Exponential Map of Locally Finite Derivations over `ℂ`

`PaperLib.RingTheory.LocallyFiniteDerivation.Exp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/Exp.lean) · 23 public theorems · 7 definitions · 1,413 lines

For any commutative `ℂ`-algebra `A` and locally finite `ℂ`-derivation `D : Derivation ℂ A A`, this module constructs the analytic exponential automorphism `D.exp hD : A ≃ₐ[ℂ] A` by exponentiating restrictions of `D` to finite-dimensional `D`-stable subspaces via `NormedSpace.exp`:

1. **Finite-dimensional exponential naturality**: via `LinearEquiv.ofFinrankEq` into `Fin d → ℂ` and `NormedSpace.exp` on continuous endomorphisms, every linear map intertwining two operators on finite-dimensional `ℂ`-vector spaces intertwines their exponentials, yielding independence of subspace choice and multiplicativity via Kronecker sums on tensor products.
2. **Algebraic properties and Jordan compatibility**: `exp(0) = 1`, `exp(D₁ + D₂) = exp(D₁) * exp(D₂)` for commuting derivations, `exp(-D) = exp(D)⁻¹`, `exp(n • D) = exp(D)^n`, conjugation equivariance, agreement with `D.taylorExpAlgEquiv` on locally nilpotent derivations, eigenvalue action `exp(D)(v) = Complex.exp μ • v`, and compatibility with the global additive and multiplicative Jordan–Chevalley decompositions (`(exp D)_s = exp(D_s)`, `(exp D)_u = exp(D_n)`).
3. **Isotropy comparisons**: `D.isotropySubgroup ≤ (D.exp hD).isotropySubgroup`, commutation criterion, equality for locally nilpotent derivations, spectral injectivity criterion, kernel exponential subgroup, and a strict containment example `D.isotropySubgroup < (D.exp hD).isotropySubgroup` for `2πi X ∂_X` on `ℂ[X_0, X_1]`.

**Main declarations**

- `Derivation.IsLocallyFinite.neg`, `Derivation.exp`, `Derivation.exp_zero`, `Derivation.exp_add_of_lie_eq_zero`, `Derivation.exp_neg`, `Derivation.exp_nsmul`, `Derivation.exp_zsmul`, `Derivation.exp_conjAlgEquiv`, `Derivation.isLocallyFinite_exp`, `Derivation.isotropySubgroup_le_isotropySubgroup_exp`, `Derivation.exp_apply_of_mem_eigenspace`, `Derivation.exp_eq_taylorExpAlgEquiv`, `Derivation.isSemisimple_exp_lfSemisimplePart`, `Derivation.isUnipotent_exp_lfNilpotentPart`, `Derivation.lfSemisimplePart_exp`, `Derivation.lfUnipotentPart_exp`.
- `Derivation.mem_isotropySubgroup_exp_of_lie_eq_zero`, `Derivation.lie_eq_zero_of_isLocallyNilpotent_of_mem_isotropySubgroup_exp`, `Derivation.isotropySubgroup_exp_eq_of_isLocallyNilpotent`, `Derivation.isotropySubgroup_exp_eq_of_hasEigenvalue_mem`, `Derivation.isotropySubgroup_exp_eq_of_injOn`, `Derivation.kerExpSubgroup`, `Derivation.kerExpSubgroup_le_isotropySubgroup`.
- `MvPolynomial.isotropySubgroup_lt_isotropySubgroup_exp_witness`.

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*


### Isotropy Subgroups of Derivations and Algebra Automorphisms

`PaperLib.RingTheory.LocallyFiniteDerivation.Isotropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/Isotropy.lean) · 10 public theorems · 2 definitions · 148 lines

This module defines the isotropy (stabilizer / centralizer) subgroups of derivations and algebra automorphisms inside `A ≃ₐ[R] A`, characterizes membership via pointwise commutation and linear composition, establishes exact conjugation transport formulas, and records non-triviality witnesses on `ℚ[X]`.

**Main declarations**

- `Derivation.isotropySubgroup`, `Derivation.isotropySubgroup_def`, `Derivation.mem_isotropySubgroup_iff`, `Derivation.mem_isotropySubgroup_iff_commute`, `Derivation.mem_isotropySubgroup_iff_comp`, `Derivation.isotropySubgroup_conjAlgEquiv`.
- `AlgEquiv.isotropySubgroup`, `AlgEquiv.isotropySubgroup_def`, `AlgEquiv.mem_isotropySubgroup_iff`, `AlgEquiv.mem_isotropySubgroup_iff_conj`, `AlgEquiv.mem_isotropySubgroup_iff_apply`, `AlgEquiv.isotropySubgroup_conj`.

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*


### Additive Jordan–Chevalley Decomposition for Locally Finite Derivations

`PaperLib.RingTheory.LocallyFiniteDerivation.Jordan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/Jordan.lean) · 28 public theorems · 4 definitions · 776 lines

This module constructs the canonical global additive Jordan–Chevalley decomposition `D = D.lfSemisimplePart hD + D.lfNilpotentPart hD` of a locally finite derivation `D` on a commutative algebra `A` over a perfect field `K`:

1. **Shared finite-dimensional stability helpers (`Module.End`)**: finite-dimensional nilpotence descent, joint stable finite-dimensional subspaces for commuting locally finite / locally nilpotent endomorphisms, and finite-dimensional stable envelopes.
2. **Locally semisimple actions (`Derivation.IsLocallySemisimple`)**: characterization via restrictions to finite-dimensional stable subspaces and equivalence with global semisimplicity over algebraically closed fields.
3. **Canonical additive Jordan–Chevalley parts (`Derivation.lfSemisimplePart`, `Derivation.lfNilpotentPart`)**: global derivation axioms via Kronecker sums on tensor products, local nilpotence of `D_n`, local (and over `IsAlgClosed K`, global) semisimplicity of `D_s`, Lie commutation `⁅D_s, D_n⁆ = 0`, uniqueness, conjugation equivariance, and isotropy containment.
4. **Non-vacuity witness**: `X_0 ∂_0 + ∂_1` on `ℚ[X_0, X_1]` decomposes into nonzero semisimple `X_0 ∂_0` and nonzero locally nilpotent `∂_1`.

**Main declarations**

- `Module.End.isNilpotent_restrict_of_forall_pow_eq_zero`, `Module.End.exists_joint_stable_finite_submodule`, `Module.End.exists_finite_stable_sup`.
- `Derivation.IsLocallySemisimple`, `Derivation.isLocallySemisimple_def`, `Derivation.IsSemisimple.isLocallySemisimple`, `Derivation.isLocallySemisimple_iff_isSemisimple`.
- `Derivation.lfSemisimplePart`, `Derivation.lfNilpotentPart`, `Derivation.lfSemisimplePart_add_lfNilpotentPart`, `Derivation.lfSemisimplePart_apply_eq_restrict`, `Derivation.lfNilpotentPart_apply_eq_restrict`, `Derivation.isLocallyNilpotent_lfNilpotentPart`, `Derivation.isLocallySemisimple_lfSemisimplePart`, `Derivation.isSemisimple_lfSemisimplePart_of_isAlgClosed`, `Derivation.lie_lfSemisimplePart_lfNilpotentPart`, `Derivation.eq_lfSemisimplePart_and_lfNilpotentPart`, `Derivation.commutes_lfSemisimplePart_and_lfNilpotentPart`, `Derivation.lfSemisimplePart_conjAlgEquiv`, `Derivation.lfNilpotentPart_conjAlgEquiv`, `Derivation.isotropySubgroup_le_isotropySubgroup_lfSemisimplePart`, `Derivation.isotropySubgroup_le_isotropySubgroup_lfNilpotentPart`.
- `MvPolynomial.lfSemisimplePart_and_lfNilpotentPart_witness`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms and the Jacobian Conjecture*


### Multiplicative Jordan–Chevalley Decomposition for Locally Finite Automorphisms

`PaperLib.RingTheory.LocallyFiniteDerivation.JordanAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/JordanAut.lean) · 18 public theorems · 6 definitions · 565 lines

This module constructs the canonical global multiplicative Jordan–Chevalley decomposition `φ = φ.lfSemisimplePart hφ * φ.lfUnipotentPart hφ` of a locally finite `K`-algebra automorphism `φ` on a commutative `K`-algebra `A` over a perfect field `K`:

1. **Locally semisimple automorphisms (`AlgEquiv.IsLocallySemisimple`)**: characterization via restrictions to finite-dimensional `φ`-stable subspaces and equivalence with global semisimplicity over algebraically closed fields.
2. **Canonical multiplicative Jordan–Chevalley factors (`AlgEquiv.lfSemisimplePart`, `AlgEquiv.lfUnipotentPart`)**: compatible assembly of `LinearMap.GeneralLinearGroup` Jordan factors across finite-dimensional stable subspaces, multiplicativity via tensor products, unipotence of `φ_u`, local (and over `IsAlgClosed K`, global) semisimplicity of `φ_s`, commutativity, uniqueness, conjugation equivariance, and isotropy containment.

**Main declarations**

- `AlgEquiv.IsLocallySemisimple`, `AlgEquiv.isLocallySemisimple_def`, `AlgEquiv.IsSemisimple.isLocallySemisimple`, `AlgEquiv.isLocallySemisimple_iff_isSemisimple`.
- `AlgEquiv.lfSemisimplePart`, `AlgEquiv.lfUnipotentPart`, `AlgEquiv.lfSemisimplePart_mul_lfUnipotentPart`, `AlgEquiv.lfUnipotentPart_mul_lfSemisimplePart`, `AlgEquiv.commute_lfSemisimplePart_lfUnipotentPart`, `AlgEquiv.isUnipotent_lfUnipotentPart`, `AlgEquiv.isLocallySemisimple_lfSemisimplePart`, `AlgEquiv.isSemisimple_lfSemisimplePart_of_isAlgClosed`, `AlgEquiv.eq_lfSemisimplePart_and_lfUnipotentPart`, `AlgEquiv.lfSemisimplePart_conj`, `AlgEquiv.lfUnipotentPart_conj`, `AlgEquiv.isotropySubgroup_le_isotropySubgroup_lfSemisimplePart`, `AlgEquiv.isotropySubgroup_le_isotropySubgroup_lfUnipotentPart`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Furter & Maubach 2007](https://doi.org/10.1016/j.jpaa.2007.02.005), *Locally finite polynomial endomorphisms*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms and the Jacobian Conjecture*


### Taylor Exponentials, Eigenspace Characters, and Nontrivial Isotropy

`PaperLib.RingTheory.LocallyFiniteDerivation.NontrivialIsotropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/NontrivialIsotropy.lean) · 7 public theorems · 2 definitions · 502 lines

This module constructs:

1. **`Derivation.taylorExpAlgEquiv`**: the Taylor exponential of a locally nilpotent derivation on a commutative `ℚ`-algebra `A`, bundled as a unipotent `R`-algebra automorphism preserving centralizer/isotropy symmetry.
2. **`Derivation.eigenspaceScaleAlgEquiv`**: `K`-algebra automorphisms induced by multiplicative characters `χ : M → Kˣ` on a derivation `D` whose `M`-indexed eigenspaces span `A`, lying automatically in `D.isotropySubgroup`.
3. **`Derivation.exists_ne_one_mem_isotropySubgroup_of_finiteType`**: every nonzero locally finite derivation on a finitely generated commutative algebra over an algebraically closed field of characteristic zero has a nontrivial isotropy subgroup.

**Main declarations**

- `Derivation.taylorExpAlgEquiv`, `Derivation.taylorExpAlgEquiv_apply_eq_sum`, `Derivation.taylorExpAlgEquiv_apply_eq_zero`, `Derivation.isUnipotent_taylorExpAlgEquiv`, `Derivation.mem_isotropySubgroup_taylorExpAlgEquiv`.
- `Derivation.eigenspaceScaleAlgEquiv`, `Derivation.eigenspaceScaleAlgEquiv_apply_of_mem`, `Derivation.eigenspaceScaleAlgEquiv_mem_isotropySubgroup`.
- `Derivation.exists_ne_one_mem_isotropySubgroup_of_finiteType`.

**Sources**: [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms and the Jacobian Conjecture*


### Classification of Locally Finite Plane Derivations

`PaperLib.RingTheory.LocallyFiniteDerivation.Plane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/Plane.lean) · 2 public theorems · 1 definitions · 1,414 lines

Over an algebraically closed field `K` of characteristic zero, this module establishes van den Essen's classification of nonzero locally finite `K`-derivations on `K[X_0, X_1]` (`Derivation.isLocallyFinite_plane_classification`) alongside diagonalization of semisimple plane derivations (`Derivation.IsSemisimple.exists_conjAlgEquiv_diag`):

1. **Diagonalization of semisimple derivations**: using an injective prime character `χ : M → Kˣ` on the finitely generated torsion-free `ℤ`-module `M ⊂ K` spanned by eigenvalues on generators, the scaling automorphism `D.eigenspaceScaleAlgEquiv` is semisimple, linearizes via `AlgEquiv.IsSemisimple.exists_conj_eq_diag`, and forces the conjugate derivation to map `X_0 ↦ α X_0` and `X_1 ↦ β X_1`.
2. **Monomial weight analysis for commuting locally nilpotent parts**: decomposing `D = D_s + D_n` and linearizing `D_s = α X_0 ∂_0 + β X_1 ∂_1` forces `[D_s, D_n] = 0`, constraining all monomials in `D_n(X_0)` and `D_n(X_1)` by `i α + j β = α` and `i α + j β = β`. Analyzing degenerate (`α = 0`/`β = 0`), negative-rational (`p α + q β = 0`), scalar (`α = β`), and positive-integer resonant (`β = m α`, `m ≥ 2`) cases yields the four normal forms.

**Main declarations**

- `Derivation.IsSemisimple.exists_conjAlgEquiv_diag`.
- `Derivation.isLocallyFinite_plane_classification`.

**Sources**: [van den Essen, Wright & Zhao 2011](https://doi.org/10.1016/j.jpaa.2010.12.002), *Images of locally finite derivations of polynomial algebras in two variables*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms and the Jacobian Conjecture*; [Freudenburg 2017](https://doi.org/10.1007/978-3-662-55350-3), *Algebraic Theory of Locally Nilpotent Derivations*


### Classification and Linearization of Locally Finite Plane Automorphisms

`PaperLib.RingTheory.LocallyFiniteDerivation.PlaneAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/LocallyFiniteDerivation/PlaneAut.lean) · 5 public theorems · 2 definitions · 962 lines

Over an algebraically closed field `K` of characteristic zero, this module classifies locally finite `K`-algebra automorphisms of the bivariate polynomial algebra `K[X_0, X_1]` up to conjugation (`AlgEquiv.isLocallyFinite_plane_classification`) and deduces Furter–Maubach's semisimple linearization theorem (`AlgEquiv.IsSemisimple.exists_conj_eq_diag`):

1. **Tame Jung dichotomy exclusion**: every locally finite automorphism has bounded `X_0`-orbit degrees, so Jung's amalgamated-product dichotomy (`PlaneAutomorphism.exists_conj_mem_or_exp_growth`) conjugates it into the affine or Jonquières subgroup; over `IsAlgClosed K`, every affine plane automorphism conjugates into the Jonquières subgroup by upper-triangularizing its linear part.
2. **Jonquières canonical form reduction**: eliminating translations and non-resonant univariate monomials splits into triangular translations `(X_0, X_1 + f(X_0))`, non-fixed shift-scalings `(X_0 + 1, μ X_1)`, non-root-of-unity resonant shears `(β X_0, β^m X_1 + β^m X_0^m)` (`m ≥ 2`), root-of-unity resonant shears `(ζ X_0, ζ^m X_1 + X_0^m g(X_0^d))`, and linear normal forms `(μ_1 X_0, μ_2 X_1)` or `(μ(X_0 + X_1), μ X_1)`.
3. **Semisimple linearization**: every finite-dimensional invariant subspace of a semisimple plane automorphism carries a semisimple restriction, ruling out every non-diagonal normal form and conjugating every semisimple automorphism to `MvPolynomial.diagAut μ₁ μ₂`.

**Main declarations**

- `MvPolynomial.diagAut`, `MvPolynomial.diagAut_X_zero`, `MvPolynomial.diagAut_X_one`, `MvPolynomial.diagAut_symm`.
- `AlgEquiv.isLocallyFinite_plane_classification`.
- `AlgEquiv.IsSemisimple.exists_conj_eq_diag`.

**Sources**: [Furter & Maubach 2007](https://doi.org/10.1016/j.jpaa.2007.02.005), *Locally finite polynomial endomorphisms*; [Jung 1942](https://doi.org/10.1515/crll.1942.184.161), *Über ganze birationale Transformationen der Ebene*; [van den Essen 2000](https://doi.org/10.1007/978-3-0348-8440-2), *Polynomial Automorphisms and the Jacobian Conjecture*


