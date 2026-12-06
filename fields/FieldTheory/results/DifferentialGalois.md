# Differential Galois

Area `PaperLib.FieldTheory.DifferentialGalois` of DeepMind's PaperLib: 23 modules, 466 public theorems, 129 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AutonomousConstant` | 4 | Rosenlicht's Autonomous Constant Criterion |
| `AutonomousDerivation` | 34 | Autonomous Rational Function Derivations and Constant-Subfield Rationality |
| `ConstantBaseChange` | 4 | Constant Base Change and Specialization for Differential Fields |
| `ConstantRelations` | 13 | Algebraic Relations Among Constants and Derivation Extensions in Characteristic Zero |
| `CyclicVector` | 32 | The Cyclic Vector Theorem for Linear Differential Systems |
| `DifferentialClosure/Algebraic` | 29 | Differential Algebraicity and Differentially Algebraic Subfields |
| `DifferentialClosure/Basic` | 32 | Differential Polynomials and Blum's Axioms for Differentially Closed Fields |
| `DifferentialClosure/Existence` | 4 | Existence of Differentially Closed Extensions in Characteristic Zero |
| `DifferentialClosure/OneStepBlum` | 2 | One-Step Generic Blum Differential Field Extension |
| `ElementaryExtension` | 68 | Elementary Differential Extensions and Kolchin--Ostrowski Simplicity Criteria |
| `KolchinExponential` | 4 | Kolchin's Algebraic Dependence Theorem for Exponential Elements |
| `LiouvilleDescent` | 2 | Logarithmic and Exponential Single-Step Liouville Descent |
| `LiouvilleIntegration` | 29 | Elementary Differential Extensions and Algebraic Liouville Descent |
| `LiouvilleTheorem` | 3 | Rosenlicht--Liouville Integration Theorem |
| `LiouvilleWitnesses` | 3 | Elementary Integrability Witnesses over $\overline{\mathbb{Q}}(X)$ |
| `Liouvillian` | 30 | Liouvillian Differential Extensions and Upper-Triangular Differential Systems |
| `PicardVessiot` | 19 | Picard--Vessiot Extensions, Faithful Matrix Representations, and Uniqueness |
| `RationalDifferential` | 5 | Rational Function Differential Extensions, Riccati Equations, and Cross-Ratio Constants |
| `Simple` | 12 | Constant Subrings, Conjugation, Linear Disjointness, and Constant Rigidity |
| `SkewExponentialDescent` | 1 | Logarithmic-Derivative Descent for Autonomous Skew-Exponential Extensions |
| `System` | 60 | Linear Differential Systems, Fundamental Matrices, Gauge Transforms, and Companion Operators |
| `UniversalCoordinate` | 49 | Universal Matrix Differential Coordinate Algebras and Picard--Vessiot Foundations |
| `UniversalExtension` | 27 | Finitely Generated and Universal Differential Field Extensions |

### Rosenlicht's Autonomous Constant Criterion

`PaperLib.FieldTheory.DifferentialGalois.AutonomousConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/AutonomousConstant.lean) · 4 public theorems · 0 definitions · 1,093 lines

This module establishes Rosenlicht's one-variable autonomous constant criterion over an algebraically closed constant field `C` of characteristic zero, together with characteristic-zero obstruction and characteristic-two sharpness theorems:

1. **Rosenlicht's one-variable autonomous constant criterion** (`Derivation.exists_inv_eq_deriv_or_logDeriv_of_mem_constantSubfield`): if `(M, D_M) ⊆ (E, D_E)` are differential fields extending `(C, 0)`, `f : RatFunc C` (`f ≠ 0`), and `x : E` is transcendental over `M` with `D_E x = f(x)`, then the existence of a `D_E`-constant `w ∈ M⟮x⟯ \ M` forces either `f⁻¹ = RatFunc.deriv u` for some `u : RatFunc C`, or `f⁻¹ = (RatFunc.C c / u) * RatFunc.deriv u` for some `c : C` (`c ≠ 0`) and `u : RatFunc C` (`u ≠ 0`).
2. **Obstruction and characteristic-sharpness theorems** (`Derivation.not_inv_eq_deriv_or_logDeriv_X_div_X_add_one`, `Derivation.mem_bot_of_deriv_X_div_X_add_one_const`, `Derivation.charTwo_counterexample_inv_eq_deriv_or_logDeriv`): `f = X / (X + 1)` violates both branches of Rosenlicht's disjunction in characteristic zero (so `x' = x / (x + 1)` admits no new constants in `M⟮x⟯`), whereas over `AlgebraicClosure (ZMod 2)` the autonomous equation `x' = x⁻¹` admits the nonconstant invariant `x²` while `f⁻¹ = X` violates both branches.

**Main results**

- `Derivation.exists_inv_eq_deriv_or_logDeriv_of_mem_constantSubfield`: Rosenlicht's exact or logarithmic-derivative criterion for autonomous rational differential equations in characteristic zero.
- `Derivation.not_inv_eq_deriv_or_logDeriv_X_div_X_add_one`: obstruction showing `X / (X + 1)` lies in neither branch of Rosenlicht's disjunction in characteristic zero.
- `Derivation.mem_bot_of_deriv_X_div_X_add_one_const`: non-existence of new constants for `x' = x / (x + 1)` in characteristic zero.
- `Derivation.charTwo_counterexample_inv_eq_deriv_or_logDeriv`: characteristic-two counterexample showing the `[CharZero C]` hypothesis is sharp.

**Sources**: [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Autonomous Rational Function Derivations and Constant-Subfield Rationality

`PaperLib.FieldTheory.DifferentialGalois.AutonomousDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/AutonomousDerivation.lean) · 34 public theorems · 7 definitions · 640 lines

This module provides reusable differential-algebraic infrastructure for autonomous rational function derivations `x' = f(x)`, field-homomorphism pushforwards on `RatFunc`, logarithmic derivatives, linear factorization over algebraically closed fields, and genus-zero constant-subfield rationality:

1. **Field-homomorphism pushforward and factorization on `RatFunc`** (`RatFunc.mapFieldHom`, `RatFunc.deriv_mapFieldHom`, `RatFunc.eq_C_of_mapFieldHom_eq_C`, `RatFunc.exists_linear_factorization`): compatibility of `RatFunc.mapRingHom` with numerator/denominator extraction, rational differentiation, and linear factorization into `(X - C γ) ^ k γ` over algebraically closed fields.
2. **Restricted and algebraic derivations** (`Derivation.toConstDerivation`, `Derivation.derivation_eq_zero_of_isAlgebraic`, `Derivation.algHom_commutes_of_isAlgebraic`): restricting a `k`-derivation killed on a subring `C` to `Derivation C R R`, vanishing on algebraic extensions of characteristic-zero fields, and commutation with `L`-algebra maps.
3. **Autonomous rational function derivations and transcendental evaluation** (`Derivation.ratFuncXDeriv`, `Derivation.apply_eq_mul_deriv_of_derivation`, `Derivation.autonRatFuncDeriv`, `Derivation.evalTranscendentalHom`, `Derivation.apply_evalTranscendentalHom`): derivations on `RatFunc K` sending `X ↦ F_rhs`, compatibility with base change and constant-coefficient rational functions, and evaluation along a transcendental generator `M(x) ≃ₐ[M] RatFunc M`.
4. **Logarithmic derivatives and genus-zero constant-subfield descent** (`Derivation.logDeriv_mul`, `Derivation.logDeriv_prod`, `Derivation.logDeriv_pow`, `Derivation.logDeriv_zpow`, `Derivation.constantSubfieldRingHom`, `Derivation.constantSubfieldAlgebra`, `Derivation.isDifferentialIntermediateField_adjoin`, `Derivation.constantSubfield_algEquiv_ratFunc_of_adjoin_eq_top`): product/power logarithmic derivative rules and rationality `D_F.constantSubfield ≃ₐ[D_M.constantSubfield] RatFunc _` when `F ≃ₐ[M] RatFunc M` is generated over an algebraically closed differential field `M` of characteristic zero by `D_F`-constants.

**Main declarations**

- `RatFunc.mapFieldHom`, `RatFunc.num_mapFieldHom`, `RatFunc.denom_mapFieldHom`, `RatFunc.mapFieldHom_algebraMap`, `RatFunc.mapFieldHom_C`, `RatFunc.mapFieldHom_X`, `RatFunc.mapFieldHom_comp`, `RatFunc.mapFieldHom_id`, `RatFunc.deriv_mapFieldHom`, `RatFunc.eq_C_of_mapFieldHom_eq_C`, `RatFunc.X_sub_C_ne_zero`, `RatFunc.exists_linear_factorization`
- `Derivation.toConstDerivation`, `Derivation.toConstDerivation_apply`, `Derivation.derivation_eq_zero_of_isAlgebraic`, `Derivation.algHom_commutes_of_isAlgebraic`
- `Derivation.ratFuncXDeriv`, `Derivation.ratFuncXDeriv_eq_deriv`, `Derivation.apply_eq_mul_deriv_of_derivation`, `Derivation.autonRatFuncDeriv`, `Derivation.autonRatFuncDeriv_def`, `Derivation.autonRatFuncDeriv_apply`, `Derivation.autonRatFuncDeriv_C`, `Derivation.autonRatFuncDeriv_extends`, `Derivation.autonRatFuncDeriv_X`, `Derivation.autonRatFuncDeriv_mapFieldHom`, `Derivation.autonRatFuncDeriv_of_const_coeffs`
- `Derivation.evalTranscendentalHom`, `Derivation.evalTranscendentalHom_def`, `Derivation.evalTranscendentalHom_algebraMap`, `Derivation.evalTranscendentalHom_eq_div`, `Derivation.evalTranscendentalHom_mapFieldHom`, `Derivation.apply_evalTranscendentalHom`
- `Derivation.logDeriv_mul`, `Derivation.logDeriv_prod`, `Derivation.logDeriv_pow`, `Derivation.logDeriv_zpow`
- `Derivation.constantSubfieldRingHom`, `Derivation.constantSubfieldAlgebra`, `Derivation.isDifferentialIntermediateField_adjoin`, `Derivation.constantSubfield_algEquiv_ratFunc_of_adjoin_eq_top`

**Sources**: [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*; Kolchin 1973, *Differential Algebra and Algebraic Groups*; [Rosenlicht 1974](https://doi.org/10.2140/pjm.1974.52.529), *The nonminimality of the differential closure*


### Constant Base Change and Specialization for Differential Fields

`PaperLib.FieldTheory.DifferentialGalois.ConstantBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/ConstantBaseChange.lean) · 4 public theorems · 2 definitions · 904 lines

This module develops constant base change `(L ⊗[C_F] F, id_L ⊗ D_F)` for a differential field `(F, D_F)` with constant subfield `C_F = D_F.constantSubfield` and a field extension `L / C_F`:

- `Derivation.tensorLeftDeriv`, `Derivation.tensorLeftDeriv_tmul`: the induced `L`-derivation `id_L ⊗ D_F` on `L ⊗[C_F] F`.
- `Derivation.isSimpleDifferentialRing_tensorLeftDeriv`: `(L ⊗[C_F] F, id_L ⊗ D_F)` is a simple differential ring.
- `Derivation.constantSubfield_tensorLeftDeriv_frac`: the constant subfield of `Frac(L ⊗[C_F] F)` equals the image of `L`.
- `Derivation.exists_logDeriv_of_frac_tensor`: Hilbert Nullstellensatz specialization of a logarithmic-derivative decomposition from `Frac(L ⊗[C_F] F)` back down to `F` when `C_F` is algebraically closed.

**Public declarations** (extracted from source; the module docstring lists none)

`tensorLeftDeriv`, `tensorLeftDeriv_tmul`, `isSimpleDifferentialRing_tensorLeftDeriv`, `constantSubfield_tensorLeftDeriv_frac`, `exists_logDeriv_of_frac_tensor`

**Literature-linked results**

- *theorem, close match* — Simplicity of the constant base-change differential ring L ⊗_{C_F} F and identification of the constants of Frac(L ⊗_{C_F} F) with L. (3 declarations; van der Put & Singer 2003; Kolchin 1973)
- *theorem, close match* — Hilbert Nullstellensatz specialization of a logarithmic-derivative decomposition from Frac(L ⊗_{C_F} F) down to F when C_F is algebraically closed. (1 declaration; Rosenlicht 1972)

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; Kolchin 1973, *Differential Algebra and Algebraic Groups*; [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*


### Algebraic Relations Among Constants and Derivation Extensions in Characteristic Zero

`PaperLib.FieldTheory.DifferentialGalois.ConstantRelations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/ConstantRelations.lean) · 13 public theorems · 5 definitions · 806 lines

This module establishes four foundational results in differential algebra:

1. **Kolchin's constant-ideal lemma** (`Derivation.exists_mvPolynomial_constantSubfield_aeval_eq_zero`, `Derivation.exists_transcendental_constantSubfield_of_aeval_constants_eq_zero`): if a nonzero multivariate polynomial over a differential field `(L, D_L)` vanishes at a tuple of constants in a differential extension `(E, D_E)`, scaling a chosen nonzero coefficient to `1` and applying `MvPolynomial.coeffDerivation` produces a nonzero polynomial over `D_L.constantSubfield` vanishing at those constants. Consequently, when the constants are algebraically independent over a subfield `M` of `L`, `D_L.constantSubfield` contains an element transcendental over `M`.
2. **Constant-generation descent** (`Derivation.adjoin_constantSubfield_eq_top_of_le_adjoin_constants`): if `(E, D_E)` is a differential intermediate field between `(M, D_M)` and `(F, D_F)` contained in `M(C)` for a set `C` of constants of `F`, then `E` is generated over `M` by `D_E.constantSubfield`.
3. **Algebraic closedness of constant subfields in characteristic zero** (`Derivation.isAlgClosed_iInf_constantSubfield`, `Derivation.isAlgClosed_constantSubfield`): if `M` is an algebraically closed field of characteristic zero, then the constant subfield `D_M.constantSubfield` of any derivation `D_M` on `M` (and more generally the common constant subfield `⨅ i, (D i).constantSubfield` of any family of derivations) is algebraically closed.
4. **Unique extension of derivations to algebraic field extensions in characteristic zero** (`Derivation.extendOfIsAlgebraic`, `Derivation.extendOfIsAlgebraic_apply`, `Derivation.extendOfIsAlgebraic_eq_zero`, `Derivation.extendOfIsAlgebraic_lie`, `Derivation.extendOfIsAlgebraicLieHom`): over a characteristic-zero field `K`, every `k`-derivation `D_K` extends uniquely to any algebraic field extension `L / K` via the minimal-polynomial formula `D_L(x) = -(D_K.polyMapCoeffs (minpoly K x))(x) / (minpoly K x)'(x)`, assembling into a `k`-Lie algebra homomorphism `Derivation k K K →ₗ⁅k⁆ Derivation k L L`.

**Main declarations**

- `Derivation.exists_mvPolynomial_constantSubfield_aeval_eq_zero`
- `Derivation.exists_transcendental_constantSubfield_of_aeval_constants_eq_zero`
- `Derivation.adjoin_constantSubfield_eq_top_of_le_adjoin_constants`
- `Derivation.isAlgClosed_iInf_constantSubfield`, `Derivation.isAlgClosed_constantSubfield`
- `Derivation.extendOfIsAlgebraic`, `Derivation.extendOfIsAlgebraic_apply`, `Derivation.extendOfIsAlgebraic_algebraMap`, `Derivation.extendOfIsAlgebraic_unique`, `Derivation.extendOfIsAlgebraic_eq_zero`, `Derivation.extendOfIsAlgebraic_add`, `Derivation.extendOfIsAlgebraic_smul`, `Derivation.extendOfIsAlgebraic_lie`, `Derivation.extendOfIsAlgebraicLieHom`, `Derivation.extendOfIsAlgebraicLieHom_apply`

**Literature-linked results**

- *theorem, exact match* — Kolchin's constant-ideal lemma: an algebraic relation over L among constants implies a nontrivial polynomial relation with coefficients in C_L. (2 declarations; Kolchin 1948)
- *theorem, exact match* — Constant-generation descent: a differential intermediate field contained in M(C) for constants C is generated over M by its own constants. (1 declaration; Kolchin 1973)
- *theorem, close match* — Algebraic closedness of the constant subfield of an algebraically closed char-0 differential field and unique extension of derivations (preserving Lie brackets) to algebraic extensions. (4 declarations; Kolchin 1973)

**Sources**: Kolchin 1973, *Differential Algebra and Algebraic Groups*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Kolchin 1948](https://doi.org/10.2307/1969111), *Algebraic Matric Groups and the Picard-Vessiot Theory of Homogeneous Linear Ordinary Differential Equations*


### The Cyclic Vector Theorem for Linear Differential Systems

`PaperLib.FieldTheory.DifferentialGalois.CyclicVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/CyclicVector.lean) · 32 public theorems · 3 definitions · 1,187 lines

This file establishes the cyclic vector theorem (in Deligne's polynomial-perturbation form) for first-order linear differential systems over differential fields of characteristic zero with infinitely many constants and an element of derivative `1`, together with the resulting gauge equivalence to a differential companion matrix `Derivation.diffCompanion`.

**Main definitions**

- `Derivation.rowOp`: the twisted row-vector differential operator `v ↦ (j ↦ D (v j) + ∑ i, v i * A i j)` dual to the column-vector system `D Y = A Y`.
- `Derivation.cyclicMatrix`: the `N × N` matrix whose `i`-th row is `(D.rowOp B)^[i] v`.

**Main results**

- `Derivation.iterate_dotProduct_of_isVecSolution` and `Derivation.iterate_map_dotProduct_of_isVecSolution`: iterated derivatives of linear forms `v ⬝ᵥ Y` along solutions of `D Y = A Y`.
- `Derivation.exists_minimal_rowOp_relation`: every row vector satisfies a minimal linear differential relation of order at most `N`.
- `Derivation.exists_cyclicVector`: Deligne's cyclic vector theorem for `D` with `D t = 1` over a characteristic-zero differential field with infinite constant field.
- `Derivation.cyclicVector_of_mul_derivation` and `Derivation.exists_cyclicVector_euler`: preservation of cyclic vectors under nonzero rescaling `D' = u • D`, yielding cyclic vectors for Euler-type derivations `t • D`.
- `Derivation.isUnit_cyclicMatrix`, `Derivation.exists_gaugeEquiv_diffCompanion`, and `Derivation.isVecSolution_mulVec_of_gaugeEquiv`: gauge equivalence of any system admitting a cyclic vector to a companion system `Derivation.diffCompanion a`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Cyclic Vector Theorem (Deligne's polynomial-perturbation proof) and resulting invertible gauge equivalence of a first-order linear differential system to companion form. (5 declarations; Deligne 1970; van der Put & Singer 2003)

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Equations Différentielles à Points Singuliers Réguliers*


### Differential Algebraicity and Differentially Algebraic Subfields

`PaperLib.FieldTheory.DifferentialGalois.DifferentialClosure.Algebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/DifferentialClosure/Algebraic.lean) · 29 public theorems · 6 definitions · 1,043 lines

This module develops differential algebraicity in characteristic zero and the differentially algebraic subfield inside differentially closed extensions:

1. **Differential algebraicity and finite transcendence degree** (`PaperLib.Derivation.IsDiffAlgebraic`, `PaperLib.Derivation.isDiffAlgebraic_iff_finite_trdeg`): chain-rule / minimal-polynomial characterization showing that `a : K` is differentially algebraic over `(F, D_F)` if and only if the differential subfield generated by `a` over `F` has finite transcendence degree over `F`.
2. **Field closure and transitivity** (`PaperLib.Derivation.isDiffAlgebraic_add`, `PaperLib.Derivation.isDiffAlgebraic_sub`, `PaperLib.Derivation.isDiffAlgebraic_mul`, `PaperLib.Derivation.isDiffAlgebraic_inv`, `PaperLib.Derivation.isDiffAlgebraic_deriv`, `PaperLib.Derivation.isDiffAlgebraic_trans`, `PaperLib.Derivation.diffAlgebraicSubfield`): closure of differentially algebraic elements under field operations and derivations, transitivity along towers of differential fields, and the differentially algebraic subfield with its restricted derivation.
3. **Differentially algebraic subfields of differentially closed fields** (`PaperLib.Derivation.isDifferentiallyClosed_diffAlgebraicSubfield`, `PaperLib.Derivation.isDiffAlgebraic_diffAlgebraicSubfield`, `PaperLib.Derivation.hasNoNewConstants_diffAlgebraicSubfield`, `PaperLib.Derivation.IsDifferentiallyClosed.isAlgClosed_constantSubfield_of_hasNoNewConstants`): proof that inside any characteristic-zero differentially closed extension `(M, D_M)` of `(F, D_F)`, the maximal differentially algebraic intermediate field `PaperLib.Derivation.diffAlgebraicSubfield F D_M h_ext` (equipped with its restricted derivation) is itself differentially closed and preserves any no-new-constants property, together with the fact that admitting a differentially closed extension with no new constants forces `D_F.constantSubfield` to be algebraically closed.

**Main declarations**

- `PaperLib.Derivation.IsDiffAlgebraic`, `PaperLib.Derivation.isDiffAlgebraic_def`, `PaperLib.Derivation.isDiffAlgebraic_iff_exists_aeval`, `PaperLib.Derivation.isDiffAlgebraic_algebraMap`, `PaperLib.Derivation.isDiffAlgebraic_zero`, `PaperLib.Derivation.isDiffAlgebraic_one`, `PaperLib.Derivation.isDiffAlgebraic_of_isAlgebraic`, `PaperLib.Derivation.isDiffAlgebraic_map_iff`, `PaperLib.Derivation.isDiffAlgebraic_neg`, `PaperLib.Derivation.isDiffAlgebraic_iff_finite_trdeg`, `PaperLib.Derivation.isDiffAlgebraic_deriv`, `PaperLib.Derivation.isDiffAlgebraic_inv`, `PaperLib.Derivation.isDiffAlgebraic_add`, `PaperLib.Derivation.isDiffAlgebraic_sub`, `PaperLib.Derivation.isDiffAlgebraic_mul`, `PaperLib.Derivation.isDiffAlgebraic_trans`, `PaperLib.Derivation.isDiffAlgebraic_trans_of_derivation`.
- `PaperLib.Derivation.subfield`, `PaperLib.Derivation.coe_subfield_apply`, `PaperLib.Derivation.diffAlgebraicSubfield`, `PaperLib.Derivation.diffAlgebraicSubfield_def`, `PaperLib.Derivation.mem_diffAlgebraicSubfield_iff`, `PaperLib.Derivation.apply_mem_diffAlgebraicSubfield`, `PaperLib.Derivation.algebraMap_mem_diffAlgebraicSubfield`, `PaperLib.Derivation.diffAlgebraicSubfieldDerivation`, `PaperLib.Derivation.coe_diffAlgebraicSubfieldDerivation`, `PaperLib.Derivation.diffAlgebraicSubfield_maximal`, `PaperLib.Derivation.isAlgClosed_diffAlgebraicSubfield`, `PaperLib.Derivation.mem_diffAlgebraicSubfield_of_isDiffAlgebraic`, `PaperLib.Derivation.isDifferentiallyClosed_diffAlgebraicSubfield`, `PaperLib.Derivation.isDiffAlgebraic_diffAlgebraicSubfield`, `PaperLib.Derivation.hasNoNewConstants_diffAlgebraicSubfield`, `PaperLib.Derivation.IsDifferentiallyClosed.isAlgClosed_constantSubfield_of_hasNoNewConstants`.

**Literature-linked results**

- *theorem, exact match* — Maximal differentially algebraic subfield inside a differentially closed extension, constant preservation, and necessity of algebraically closed constants for constant-preserving differentially closed extensions. (7 declarations; Kolchin 1973; Wood 1976)

**Sources**: Kolchin 1973, *Differential Algebra and Algebraic Groups*; [Marker, Messmer & Pillay 2005](https://doi.org/10.1201/9781439864418-8), *Model Theory of Differential Fields*; [Wood 1976](https://doi.org/10.1007/bf02757008), *The model theory of differential fields revisited*


### Differential Polynomials and Blum's Axioms for Differentially Closed Fields

`PaperLib.FieldTheory.DifferentialGalois.DifferentialClosure.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/DifferentialClosure/Basic.lean) · 32 public theorems · 3 definitions · 776 lines

This module develops differential polynomial evaluation, the separant chain-rule identity, and Blum's axioms for differentially closed fields:

1. **Differential polynomial evaluation** (`PaperLib.Derivation.evalDiffPoly`): evaluation of `P : MvPolynomial (Fin n) K` at `a : K` via jet iterates `i ↦ D^[i.1] a`, algebraic evaluation lemmas, naturality along differential ring homomorphisms (`PaperLib.Derivation.evalDiffPoly_map`), specialization from univariate polynomials (`PaperLib.Derivation.evalDiffPoly_toUnivariate_zero`), and the chain-rule separant decomposition (`PaperLib.Derivation.apply_evalDiffPoly`, `PaperLib.Derivation.not_dvd_pderiv_last`).
2. **Blum's differential closure axioms** (`PaperLib.Derivation.IsDifferentiallyClosed`): equivalence with general non-divisibility (`PaperLib.Derivation.IsDifferentiallyClosed.exists_root_of_not_dvd`, `PaperLib.Derivation.IsDifferentiallyClosed.exists_root_of_not_dvd_factor`, `PaperLib.Derivation.isDifferentiallyClosed_iff_not_dvd_factor`), algebraic closedness of `K` and of its constant subfield (`PaperLib.Derivation.IsDifferentiallyClosed.isAlgClosed`, `PaperLib.Derivation.IsDifferentiallyClosed.isAlgClosed_constantSubfield`), solvability of additive (`D a = b`), logarithmic (`D a = f * a` with `a ≠ 0`), and higher-order homogeneous linear differential equations, invariance under differential algebra equivalences (`PaperLib.Derivation.IsDifferentiallyClosed.iff_of_algEquiv`), and concrete negative witnesses on `(ℚ, 0)` and `(AlgebraicClosure ℚ, 0)`.

**Main declarations**

- `PaperLib.Derivation.evalDiffPoly`, `PaperLib.Derivation.evalDiffPoly_def`, `PaperLib.Derivation.evalDiffPoly_C`, `PaperLib.Derivation.evalDiffPoly_X`, `PaperLib.Derivation.evalDiffPoly_zero`, `PaperLib.Derivation.evalDiffPoly_one`, `PaperLib.Derivation.evalDiffPoly_add`, `PaperLib.Derivation.evalDiffPoly_sub`, `PaperLib.Derivation.evalDiffPoly_neg`, `PaperLib.Derivation.evalDiffPoly_mul`, `PaperLib.Derivation.evalDiffPoly_smul`, `PaperLib.Derivation.evalDiffPoly_pow`, `PaperLib.Derivation.evalDiffPoly_sum`, `PaperLib.Derivation.evalDiffPoly_prod`, `PaperLib.Derivation.evalDiffPoly_map`, `PaperLib.Derivation.evalDiffPoly_map_algebraMap`, `PaperLib.Derivation.evalDiffPoly_toUnivariate_zero`, `PaperLib.Derivation.evalDiffPoly_eq_eval_finSuccEquiv'`.
- `PaperLib.Derivation.apply_evalDiffPoly`, `PaperLib.Derivation.pderiv_last_ne_zero`, `PaperLib.Derivation.natDegree_pderiv_last`, `PaperLib.Derivation.not_dvd_pderiv_last`.
- `PaperLib.Derivation.IsDifferentiallyClosed`, `PaperLib.Derivation.IsDifferentiallyClosed.exists_root_of_not_dvd`, `PaperLib.Derivation.IsDifferentiallyClosed.exists_root_of_not_dvd_factor`, `PaperLib.Derivation.isDifferentiallyClosed_iff_not_dvd_factor`, `PaperLib.Derivation.IsDifferentiallyClosed.isAlgClosed`, `PaperLib.Derivation.IsDifferentiallyClosed.isAlgClosed_constantSubfield`, `PaperLib.Derivation.IsDifferentiallyClosed.exists_deriv_eq`, `PaperLib.Derivation.IsDifferentiallyClosed.exists_ne_zero_deriv_eq_mul`, `PaperLib.Derivation.IsDifferentiallyClosed.exists_ne_zero_of_linear`, `PaperLib.Derivation.IsDifferentiallyClosed.iff_of_algEquiv`.
- `PaperLib.Derivation.not_isDifferentiallyClosed_zero_rat`, `PaperLib.Derivation.not_isDifferentiallyClosed_zero_algClosure_rat`.

**Sources**: [Marker, Messmer & Pillay 2005](https://doi.org/10.1201/9781439864418-8), *Model Theory of Differential Fields*; [Wood 1976](https://doi.org/10.1007/bf02757008), *The model theory of differential fields revisited*; [Pierce & Pillay 1998](https://doi.org/10.1006/jabr.1997.7359), *A Note on the Axioms for Differentially Closed Fields of Characteristic Zero*


### Existence of Differentially Closed Extensions in Characteristic Zero

`PaperLib.FieldTheory.DifferentialGalois.DifferentialClosure.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/DifferentialClosure/Existence.lean) · 4 public theorems · 19 definitions · 1,396 lines

This module proves the constructive existence of differentially closed extensions (and differentially algebraic, constant-preserving differentially closed extensions) for differential fields in characteristic zero:

1. **One-step generic Blum extension** (`PaperLib.Derivation.exists_oneStep_blum_extension`): given a characteristic-zero differential field `(K, D)` and an irreducible Blum pair `(P, Q)` of order `n` over `K`, constructs a differential field extension `(L, D_L)` in the same universe via localization away from `S_P * Q`, quotienting by the differential ideal `(P)` and a maximal differential ideal, and passing to the fraction field, such that `(P, Q)` has a root in `L` and no new constants are introduced whenever `D.constantSubfield` is algebraically closed.
2. **Transfinite Blum step** (`PaperLib.Derivation.exists_transfinite_blum_step`): via a maximal partial chain (`zorn_le_nonempty`) and directed colimits (`DirectLimit`) over all Blum pairs over `(K, D)`, constructs a single differential field extension `(K₁, D₁)` solving every Blum pair over `K` and introducing no new constants whenever `D.constantSubfield` is algebraically closed.
3. **Countable $\omega$-colimit and differentially algebraic differentially closed extensions** (`PaperLib.Derivation.exists_isDifferentiallyClosed_extension`, `PaperLib.Derivation.exists_diffAlgebraic_isDifferentiallyClosed_extension`, `PaperLib.RatFunc.exists_diffAlgebraic_isDifferentiallyClosed_extension`): iterating the transfinite Blum step over `ℕ` and taking the directed colimit yields a differentially closed extension `(M, D_M)` (preserving constants whenever `D_F.constantSubfield` is algebraically closed), whose differentially algebraic subfield `PaperLib.Derivation.diffAlgebraicSubfield F D_M h_ext` is differentially closed and differentially algebraic over `(F, D_F)`.

**Main declarations**

- `PaperLib.Derivation.exists_transfinite_blum_step`: transfinite extension solving all Blum pairs over `(K, D)`.
- `PaperLib.Derivation.exists_isDifferentiallyClosed_extension`: differentially closed extension of any characteristic-zero differential field (preserving constants when `D.constantSubfield` is algebraically closed).
- `PaperLib.Derivation.exists_diffAlgebraic_isDifferentiallyClosed_extension`: existence of a differentially algebraic, differentially closed extension `(K, D_K)` for any characteristic-zero differential field `(F, D_F)` (preserving constants when `D_F.constantSubfield` is algebraically closed).
- `PaperLib.RatFunc.exists_diffAlgebraic_isDifferentiallyClosed_extension`: differentially algebraic, differentially closed extension with no new constants of the rational function field `(RatFunc C, RatFunc.derivation C)` over any algebraically closed field `C` of characteristic zero.

**Literature-linked results**

- *theorem, exact match* — Existence of differentially closed extensions and differentially algebraic, constant-preserving differentially closed extensions for char-0 differential fields. (4 declarations; Wood 1976; Marker, Messmer & Pillay 2005)

**Sources**: [Wood 1976](https://doi.org/10.1007/bf02757008), *The model theory of differential fields revisited*; [Marker, Messmer & Pillay 2005](https://doi.org/10.1201/9781439864418-8), *Model Theory of Differential Fields*


### One-Step Generic Blum Differential Field Extension

`PaperLib.FieldTheory.DifferentialGalois.DifferentialClosure.OneStepBlum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/DifferentialClosure/OneStepBlum.lean) · 2 public theorems · 2 definitions · 807 lines

This module establishes the foundational one-step differential field extension for Kolchin's existence theorem in characteristic zero:

1. **Generic Blum derivation** (`PaperLib.Derivation.genericBlumBaseDerivation`): given a differential field `(K, D)` and an irreducible differential polynomial `P` of order `n` over `K` with separant `S = ∂P/∂y_n` and nonzero differential polynomial `Q` of strictly lower order in `y_n`, endows the localization `K{y}_{S * Q}` with the unique derivation shifting `y_k ↦ y_{k+1}` for `k < n` and `y_n ↦ -(R_P / S)` so that `D(P) = 0`.
2. **One-step generic Blum extension** (`PaperLib.Derivation.exists_oneStep_blum_extension`): quotienting `K{y}_{S * Q}` by the differential ideal `(P)` and a maximal differential ideal and passing to the fraction field produces a differential field extension `(L, D_L)` in the same universe admitting a root `a : L` with `evalDiffPoly D_L P a = 0` and `evalDiffPoly D_L Q a ≠ 0`, and introducing no new constants whenever `D.constantSubfield` is algebraically closed.
3. **Pushing Blum pairs across extensions** (`PaperLib.Derivation.exists_blumPair_of_extension`): given an irreducible Blum pair `(P, Q)` over `K` and an extension `K →+* K₀` in characteristic zero, extracts a squarefree irreducible factor `F` of the base-changed polynomial `P₀` together with a coprime remainder `Q_F` satisfying `L_F ^ k * Q₀ = A_F * F + Q_F` and `ord_{y_n}(Q_F) < ord_{y_n}(F)`.

**Main declarations**

- `PaperLib.Derivation.exists_oneStep_blum_extension`: one-step generic Blum differential field extension.
- `PaperLib.Derivation.exists_blumPair_of_extension`: reduction of a Blum pair `(P, Q)` over a field extension in characteristic zero.

**Literature-linked results**

- *theorem, exact match* — One-step constant-preserving generic Blum extension adjoining a root of an irreducible differential polynomial P not annihilating lower-order Q. (2 declarations; Wood 1976; Kolchin 1974)

**Sources**: [Wood 1976](https://doi.org/10.1007/bf02757008), *The model theory of differential fields revisited*; [Marker, Messmer & Pillay 2005](https://doi.org/10.1201/9781439864418-8), *Model Theory of Differential Fields*; [Kolchin 1974](https://doi.org/10.1016/s0001-8708(74)80001-0), *Constrained extensions of differential fields*


### Elementary Differential Extensions and Kolchin--Ostrowski Simplicity Criteria

`PaperLib.FieldTheory.DifferentialGalois.ElementaryExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/ElementaryExtension.lean) · 68 public theorems · 15 definitions · 1,101 lines

Elementary primitive polynomial and exponential Laurent differential extensions over commutative differential algebras and differential fields: Kolchin--Ostrowski simplicity and no-new-constants criteria, additive and multiplicative differential automorphism group isomorphisms, and fundamental-matrix realizations over `RatFunc F`.

**Main declarations**

- `Derivation.polyMapCoeffs`, `Derivation.apply_aeval_eq_polyMapCoeffs`, `Derivation.primPolyDerivation`, `Derivation.expPolyDerivation`, `Derivation.expLaurentDerivation`, `Derivation.toLaurent_expPolyDerivation`, `Derivation.primRatFuncDerivation`, `Derivation.expRatFuncDerivation`.
- `Derivation.primTransAlgEquiv`, `Derivation.commute_primTransAlgEquiv`, `Derivation.primPoly_tfae`, `Derivation.primPoly_aut_iff`, `Derivation.primDiffAutAddEquiv`, `Derivation.primRatFunc_no_new_constants`, `Derivation.primRatFuncCoeffMat`, `Derivation.primRatFuncFundMat`, `Derivation.isFundamentalMatrix_primRatFuncFundMat`: primitive simplicity criterion, additive isomorphism onto `diffGal F (primPolyDerivation D_F a)`, and `2 × 2` fundamental matrix on `RatFunc F`.
- `Derivation.expScaleAlgEquiv`, `Derivation.commute_expScaleAlgEquiv`, `Derivation.expLaurent_tfae`, `Derivation.not_isSimpleDifferentialRing_expLaurent_charP`, `Derivation.expLaurent_aut_iff`, `Derivation.expDiffAutMulEquiv`, `Derivation.laurentToRatFunc`, `Derivation.expRatFuncDerivation_laurentToRatFunc`, `Derivation.expRatFunc_no_new_constants`, `Derivation.expRatFuncCoeffMat`, `Derivation.expRatFuncFundMat`, `Derivation.isFundamentalMatrix_expRatFuncFundMat`: exponential Laurent simplicity criterion, prime-characteristic failure, multiplicative isomorphism onto `diffGal F (expLaurentDerivation D_F a)`, and `1 × 1` fundamental matrix.
- `Derivation.ratFunc_inv_X_not_mem_range_deriv`, `Derivation.isSimpleDifferentialRing_log_ratFunc`, `Derivation.ratFunc_exp_one_no_log_deriv`, `Derivation.isSimpleDifferentialRing_exp_ratFunc`, `Derivation.not_isSimpleDifferentialRing_primPoly_zero`, `Derivation.not_isSimpleDifferentialRing_expLaurent_zero`.

**Literature-linked results**

- *theorem, close match* — Simplicity, no-new-constants criteria, and additive/multiplicative differential Galois group isomorphisms for simple primitive and exponential extensions. (6 declarations; Magid 1994; van der Put & Singer 2003)

**Sources**: [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*; [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*


### Kolchin's Algebraic Dependence Theorem for Exponential Elements

`PaperLib.FieldTheory.DifferentialGalois.KolchinExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/KolchinExponential.lean) · 4 public theorems · 0 definitions · 698 lines

This module proves Kolchin's multiplicative characterization of algebraic dependence for families of exponential elements whose logarithmic derivatives belong to a differential base field `B`, together with an integral-domain units formulation and private separation witnesses. All results are proved unconditionally under standard Lean axioms:

1. **Integral-domain and units formulation**: over a differential field `(B, D_B)` and an integral-domain differential algebra `(R, D_R)` extending `D_B` in which proportional derivatives `D_R x * y = x * D_R y` (`y ≠ 0`) force `x = algebraMap B R b * y` for some `b : B`, a finite family `f : ι → Rˣ` with `D_R (f i) = algebraMap B R b_i * f i` is algebraically dependent over `B` if and only if some nontrivial integer-exponent power product `∏ i, f i ^ a i` lies in `Set.range (algebraMap B R)`.
2. **Differential-field formulation**: for a differential field extension `(E, D_E)` of `(B, D_B)` whose constants lie in `Set.range (algebraMap B E)` and nonzero elements `f : ι → E` with logarithmic derivatives in `B`, algebraic dependence of `f` over `B` is equivalent to the existence of `a : ι → ℤ`, `a ≠ 0`, such that `∏ i, f i ^ a i ∈ Set.range (algebraMap B E)`.
3. **Private positive and hypothesis-sharpness witnesses**:
- Over `B = RatFunc ℚ`, both the strict exponential field extension `(RatFunc (RatFunc ℚ), expRatFuncDerivation D_B 1)` (`f = ![X, X ^ 2]` dependent, `![X]` algebraically independent) and the non-field Laurent domain `((RatFunc ℚ)[T;T⁻¹], expLaurentDerivation D_B 1)` (`![T 1, T 2]` dependent) satisfy every hypothesis and illustrate both theorems.
- Over `B = ℚ`, `E = ℝ`, with zero derivations and `f 0 = 1 + √2`, every hypothesis except constant exhaustion holds and `f` is algebraically dependent over `ℚ`, yet `(1 + √2) ^ a ∉ Set.range (algebraMap ℚ ℝ)` for every `a ≠ 0`, demonstrating sharpness of the constant hypothesis.

**Main results**

- `PaperLib.Derivation.not_algebraicIndependent_iff_exists_prod_zpow_mem_range_of_units`, `PaperLib.Derivation.algebraicIndependent_iff_forall_prod_zpow_notMem_range_of_units`
- `PaperLib.Derivation.not_algebraicIndependent_iff_exists_prod_zpow_mem_range`, `PaperLib.Derivation.algebraicIndependent_iff_forall_prod_zpow_notMem_range`

**Literature-linked results**

- *theorem, exact match* — Kolchin's theorem: exponential elements with logarithmic derivatives in B are algebraically dependent over B iff a nontrivial integer power product lies in B. (4 declarations; Kolchin 1968)

**Sources**: [Kolchin 1968](https://doi.org/10.2307/2373294), *Algebraic Groups and Algebraic Dependence*; Kolchin 1973, *Differential Algebra and Algebraic Groups*


### Logarithmic and Exponential Single-Step Liouville Descent

`PaperLib.FieldTheory.DifferentialGalois.LiouvilleDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/LiouvilleDescent.lean) · 2 public theorems · 1 definitions · 977 lines

This module proves single-step logarithmic and exponential Liouville descent over differential fields of characteristic zero with an algebraically closed constant subfield.

**Main declarations**

- `Derivation.descent_logarithmic`: single-step logarithmic Liouville descent along `D_E t = u⁻¹ * D_F u`.
- `Derivation.descent_exponential`: single-step exponential Liouville descent along `t⁻¹ * D_E t = D_F u`.

**Literature-linked results**

- *theorem, exact match* — Single-step logarithmic and exponential Liouville descent lemmas for elementary differential extensions. (2 declarations; Rosenlicht 1968; Rosenlicht 1972)

**Sources**: [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*; [Bronstein 2005](https://doi.org/10.1007/b138171), *Symbolic Integration I*; [Rosenlicht 1968](https://doi.org/10.2140/pjm.1968.24.153), *Liouville’s theorem on functions with elementary integrals*


### Elementary Differential Extensions and Algebraic Liouville Descent

`PaperLib.FieldTheory.DifferentialGalois.LiouvilleIntegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/LiouvilleIntegration.lean) · 29 public theorems · 6 definitions · 1,146 lines

This module develops logarithmic and exponential elementary differential steps, general elementary differential field extensions, elementary integrability and its algebraic closure properties (including additive closure in arbitrary characteristic), constant-field algebraic rigidity, logarithmic-derivative trace/norm formulas, and algebraic single-step Liouville descent in characteristic zero (Liouville 1835; Rosenlicht 1968, 1976; Bronstein, Section 5.1 and Theorem 5.5.2).

**Main declarations**

- `Derivation.IsLogarithmicElemOver`, `Derivation.isLogarithmicElemOver_def`, `Derivation.isLogarithmicElemOver_iff`, `Derivation.IsLogarithmicElemOver.isPrimitiveElemOver`: logarithmic elementary step predicate `D_E t = u⁻¹ * D_F u` (`u ≠ 0` in `F`).
- `Derivation.IsExponentialOfDerivOver`, `Derivation.isExponentialOfDerivOver_def`, `Derivation.isExponentialOfDerivOver_iff`, `Derivation.IsExponentialOfDerivOver.isExponentialElemOver`: exponential elementary step predicate `t ≠ 0 ∧ t⁻¹ * D_E t = D_F u` (`u ∈ F`).
- `Derivation.IsRischElementaryStepOver`, `Derivation.isRischElementaryStepOver_def`, `Derivation.isRischElementaryStepOver_iff`, `Derivation.IsRischElementaryStepOver.isElementaryStepOver`, `Derivation.isDifferential_adjoin_of_isRischElementaryStep`: Risch elementary step predicate (algebraic, logarithmic, or exponential) and differential closure under adjunction.
- `Derivation.IsElementaryExtension`, `Derivation.isElementaryExtension_def`, `Derivation.isElementaryExtension_iff`, `Derivation.IsElementaryExtension.refl`, `Derivation.IsElementaryExtension.of_single_step`, `Derivation.IsElementaryExtension.isLiouvillianExtension`: elementary differential extension towers (without forbidding new constants).
- `Derivation.HasElementaryIntegral`, `Derivation.hasElementaryIntegral_def`, `Derivation.hasElementaryIntegral_iff_exists`, `Derivation.HasElementaryIntegral.of_isElementaryExtension`, `Derivation.HasElementaryIntegral.zero`, `Derivation.HasElementaryIntegral.of_mem_range`, `Derivation.HasElementaryIntegral.neg`, `Derivation.HasElementaryIntegral.const_smul`, `Derivation.HasElementaryIntegral.add`, `Derivation.HasElementaryIntegral.sub`: elementary integrability predicate, linearity closure, and universe-polymorphic invariance.
- `Derivation.isIntegrallyClosedIn_constantSubfield`, `Derivation.hasNoNewConstants_of_isAlgebraic`, `Derivation.log_deriv_finset_prod`, `Derivation.algHom_comm_derivation`, `Derivation.descent_algebraic`: constant-subfield integral closure in characteristic zero, no-new-constants persistence under algebraic extensions, logarithmic derivative of a finite product, derivation-embedding equivariance, and single-step algebraic Liouville descent.

**Literature-linked results**

- *theorem, exact match* — Single-step algebraic Liouville descent along a finite extension in characteristic zero. (1 declaration; Rosenlicht 1968; Rosenlicht 1976)

**Sources**: [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*; [Bronstein 2005](https://doi.org/10.1007/b138171), *Symbolic Integration I*; [Rosenlicht 1968](https://doi.org/10.2140/pjm.1968.24.153), *Liouville’s theorem on functions with elementary integrals*; [Rosenlicht 1976](https://doi.org/10.2140/pjm.1976.65.485), *On Liouville’s theory of elementary functions*


### Rosenlicht--Liouville Integration Theorem

`PaperLib.FieldTheory.DifferentialGalois.LiouvilleTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/LiouvilleTheorem.lean) · 3 public theorems · 0 definitions · 1,003 lines

This module proves, under standard Lean axioms, the Rosenlicht--Liouville theorem on integration in finite terms over characteristic-zero differential fields with an algebraically closed constant subfield, both under `HasNoNewConstants` and unconditionally (via base change to the algebraic closure of the extension's constant subfield and specialization by Hilbert's Nullstellensatz), together with the full equivalence characterizing `Derivation.HasElementaryIntegral`.

**Main results**

- `Derivation.liouville_elementary_integration_of_hasNoNewConstants`: Rosenlicht--Liouville integration theorem assuming `HasNoNewConstants D_F D_E`.
- `Derivation.liouville_elementary_integration`: universe-polymorphic Rosenlicht--Liouville theorem without `HasNoNewConstants`, via algebraic closure and Nullstellensatz specialization.
- `Derivation.hasElementaryIntegral_iff`: full equivalence between `HasElementaryIntegral D_F f` and `f = D_F v + ∑ i, c_i * (D_F u_i / u_i)`.

**Literature-linked results**

- *theorem, exact match* — Rosenlicht–Liouville integration theorem characterizing elementary integrability as f = D(v) + ∑ c_i (D(u_i)/u_i) with constants c_i. (3 declarations; Rosenlicht 1968; Rosenlicht 1972; Rosenlicht 1976)

**Sources**: [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*; [Bronstein 2005](https://doi.org/10.1007/b138171), *Symbolic Integration I*; [Rosenlicht 1968](https://doi.org/10.2140/pjm.1968.24.153), *Liouville’s theorem on functions with elementary integrals*; [Rosenlicht 1976](https://doi.org/10.2140/pjm.1976.65.485), *On Liouville’s theory of elementary functions*


### Elementary Integrability Witnesses over $\overline{\mathbb{Q}}(X)$

`PaperLib.FieldTheory.DifferentialGalois.LiouvilleWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/LiouvilleWitnesses.lean) · 3 public theorems · 0 definitions · 1,034 lines

This module applies the Rosenlicht--Liouville integration theorem to concrete differential rational function fields over `AlgebraicClosure ℚ`:

- `Derivation.not_ratFunc_inv_X_mem_range_algClosRat`: `X⁻¹` does not lie in the image of `d/dX` on `RatFunc (AlgebraicClosure ℚ)`.
- `Derivation.hasElementaryIntegral_ratFunc_inv_X`: `X⁻¹` admits an elementary integral over `(RatFunc (AlgebraicClosure ℚ), d/dX)`.
- `Derivation.not_hasElementaryIntegral_exp_X_sq`: `T` (modeling `e^{X^2}`) has no elementary integral in the exponential extension `(RatFunc (RatFunc (AlgebraicClosure ℚ)), expRatFuncDerivation (2 * X))`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_ratFunc_inv_X_mem_range_algClosRat`, `hasElementaryIntegral_ratFunc_inv_X`, `not_hasElementaryIntegral_exp_X_sq`

**Literature-linked results**

- *theorem, exact match* — Classical witnesses of Liouville's theorem: 1/X has an elementary (logarithmic) but not rational integral, while e^{X²} has no elementary integral. (3 declarations; Rosenlicht 1972)

**Sources**: [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*; [Bronstein 2005](https://doi.org/10.1007/b138171), *Symbolic Integration I*


### Liouvillian Differential Extensions and Upper-Triangular Differential Systems

`PaperLib.FieldTheory.DifferentialGalois.Liouvillian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/Liouvillian.lean) · 30 public theorems · 7 definitions · 822 lines

This module defines differential intermediate fields, primitive and exponential elements, and Liouvillian differential field extensions, proves that simple primitive and exponential rational function extensions are simultaneously Liouvillian and Picard--Vessiot extensions, establishes that upper-triangular and diagonal fundamental solution matrices yield solvable and commutative differential Galois groups `Derivation.diffGal` via `Derivation.diffGalToGL`, constructs explicit Liouvillian towers for upper-triangular differential systems by diagonal-exponential and superdiagonal-gap gauge decomposition, and provides concrete `[Nontrivial]` positive and negative witnesses over `ℚ` and `RatFunc ℚ`.

**Main declarations**

- `IntermediateField.IsDifferentialIntermediateField`, `IntermediateField.IsDifferentialIntermediateField.restrictDerivation`, `IntermediateField.isDifferentialIntermediateField_top`, `IntermediateField.isDifferentialIntermediateField_bot`: differential intermediate fields and restricted derivations.
- `Derivation.IsPrimitiveElemOver`, `Derivation.IsExponentialElemOver`, `Derivation.IsElementaryStepOver`, `Derivation.isDifferential_adjoin_of_isSeparable`, `Derivation.isDifferential_adjoin_of_isPrimitive`, `Derivation.isDifferential_adjoin_of_isExponential`, `Derivation.isDifferential_adjoin_of_isElementaryStep`, `Derivation.IsLiouvillianExtension`, `Derivation.IsLiouvillianExtension.refl`, `Derivation.IsLiouvillianExtension.of_single_step`: elementary Liouvillian steps, differential closure under elementary adjunctions, and Liouvillian extension towers.
- `Derivation.isLiouvillianExtension_primRatFunc`, `Derivation.isPicardVessiotExtensionFor_primRatFunc`, `Derivation.isPicardVessiotExtension_primRatFunc`, `Derivation.isLiouvillianExtension_expRatFunc`, `Derivation.isPicardVessiotExtensionFor_expRatFunc`, `Derivation.isPicardVessiotExtension_expRatFunc`: simultaneous Liouvillian and Picard--Vessiot realizations of simple primitive and exponential rational-function extensions.
- `Derivation.diag_ne_zero_and_deriv_of_upperTriangular`, `Derivation.diffGalToGL_mem_upperTriangular`, `Derivation.isSolvable_diffGal_of_upperTriangular`, `Derivation.diffGalToGL_mem_diagonalTorus`, `Derivation.mul_comm_diffGal_of_diagonalTorus`, `Derivation.isLiouvillianExtension_of_upperTriangular`, `Derivation.IsPicardVessiotExtensionFor.isLiouvillianExtension_of_upperTriangular`: diagonal exponentials, Borel and torus `diffGalToGL` images, solvability and commutativity of `diffGal`, and Liouvillian tower construction for upper-triangular systems.
- `Derivation.isLiouvillianExtension_log_ratFunc`, `Derivation.isLiouvillianExtension_exp_ratFunc`, `Derivation.not_isLiouvillianExtension_rat_zero`: concrete `[Nontrivial]` witnesses over `ℚ` and `RatFunc ℚ`.

**Literature-linked results**

- *theorem, close match* — Upper-triangular fundamental matrices yield solvable differential Galois groups and explicit Liouvillian towers. (4 declarations; van der Put & Singer 2003; Kolchin 1948)

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*; [Kolchin 1948](https://doi.org/10.2307/1969111), *Algebraic Matric Groups and the Picard-Vessiot Theory of Homogeneous Linear Ordinary Differential Equations*


### Picard--Vessiot Extensions, Faithful Matrix Representations, and Uniqueness

`PaperLib.FieldTheory.DifferentialGalois.PicardVessiot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/PicardVessiot.lean) · 19 public theorems · 2 definitions · 878 lines

This module proves the existence, faithful matrix Galois representation, fraction-field lifting, and uniqueness up to differential `F`-algebra isomorphism of Picard--Vessiot rings and field extensions over a differential field `(F, D_F)`.

**Main declarations**

- `Derivation.exists_isMaximalDifferential_univSystemDerivation`, `Derivation.isPicardVessiotRing_quotient_of_isMaximalDifferential`, `Derivation.IsPicardVessiotRingFor.fractionRing`, `Derivation.IsPicardVessiotRing.fractionRing`, `Derivation.exists_isPicardVessiotRing_and_extension`: maximal differential ideals in `CoordinateRing F n`, Noetherian domain Picard--Vessiot quotients, and fraction-field extensions.
- `Derivation.existsUnique_const_gl_of_mem_diffGal`, `Derivation.diffGalToGL`, `Derivation.diffGalToGL_def`, `Derivation.map_fundamentalMatrix_eq_mul_diffGalToGL`, `Derivation.diffGalToGL_mul_const`, `Derivation.diffGalToGL_injective`, `Derivation.diffGalToGL_injective_of_field`: faithful matrix representation $\mathrm{Gal}_\partial(R/F) \hookrightarrow \mathrm{GL}_\iota(C_F)$ and conjugacy.
- `Derivation.diffGalFractionLift`, `Derivation.diffGalFractionLift_def`, `Derivation.diffGalFractionLift_algebraMap`, `Derivation.diffGalFractionLift_unique`, `Derivation.diffGalFractionLift_injective`: lifting differential automorphisms uniquely to fraction fields.
- `Derivation.exists_isDifferentialAlgEquiv_of_isPicardVessiotRing`, `Derivation.exists_isDifferentialAlgEquiv_of_isPicardVessiotExtension`: uniqueness of Picard--Vessiot rings and extensions up to differential `F`-algebra isomorphism.
- `Derivation.isPicardVessiotExtension_ratFunc`, `Derivation.not_isPicardVessiotExtension_ratFunc_one`: `[Nontrivial]` witnesses on `RatFunc ℚ`.

**Literature-linked results**

- *theorem, exact match* — Existence of Picard–Vessiot rings and field extensions over char-0 differential fields with algebraically closed constants via maximal differential ideals. (2 declarations; van der Put & Singer 2003; Kolchin 1948)
- *theorem, exact match* — Faithful matrix representation Gal_∂(R/F) ↪ GL_n(C_F) of the differential Galois group with respect to a fundamental solution matrix. (3 declarations; van der Put & Singer 2003; Magid 1994)
- *theorem, exact match* — Uniqueness of Picard–Vessiot rings and Picard–Vessiot field extensions up to differential F-algebra isomorphism. (2 declarations; van der Put & Singer 2003; Kolchin 1948)

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*; [Kolchin 1948](https://doi.org/10.2307/1969111), *Algebraic Matric Groups and the Picard-Vessiot Theory of Homogeneous Linear Ordinary Differential Equations*


### Rational Function Differential Extensions, Riccati Equations, and Cross-Ratio Constants

`PaperLib.FieldTheory.DifferentialGalois.RationalDifferential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/RationalDifferential.lean) · 5 public theorems · 0 definitions · 445 lines

This module develops three core differential-algebraic tools for one-variable rational function fields:

1. **Magid's exponential-extension constant lemma (`Derivation.exists_deriv_eq_nsmul_mul_of_mem_constantSubfield_expRatFunc`)**: over a differential field `(E, D_E)`, if a transcendental extension `F = E(y)` with `D_F(y) = x y` (`x ∈ E`) contains a constant outside `E`, then `E` contains a nonzero element `z` satisfying `D_E(z) = n x z` for some positive integer `n > 0` (Magid 1994, Example 1.11).
2. **Riccati characterization of linear-fractional constants (`Derivation.eq_riccati_of_mobius_const`, `Derivation.ratFunc_eq_quadratic_of_aeval_eq_quadratic`)**: if `x` is transcendental over a differential field `(M, D_M)` and a non-degenerate Möbius transformation `(α x + β) / (γ x + δ)` (`α δ - β γ ≠ 0`) is a constant, then `x' = a₂ x² + a₁ x + a₀` with `a₀, a₁, a₂ ∈ M`; moreover, if `x' = f(x)` for a rational function `f ∈ K(X)` over a subfield `K ⊆ M`, then `a₀, a₁, a₂ ∈ K` and `f(X) = a₂ X² + a₁ X + a₀`.
3. **Cross-ratio constancy for Riccati equations (`Derivation.riccati_crossRatio_deriv_eq_zero`, `Derivation.mem_adjoin_of_riccati_crossRatio`)**: any four pairwise distinct solutions `x, x₁, x₂, x₃` of a Riccati equation `z' = a₂ z² + a₁ z + a₀` have constant cross-ratio `c = ((x - x₂)(x₃ - x₁)) / ((x - x₁)(x₃ - x₂))`, and `x ∈ K(x₁, x₂, x₃, c)`.

**Main declarations**

- `Derivation.exists_deriv_eq_nsmul_mul_of_mem_constantSubfield_expRatFunc`
- `Derivation.eq_riccati_of_mobius_const`
- `Derivation.ratFunc_eq_quadratic_of_aeval_eq_quadratic`
- `Derivation.riccati_crossRatio_deriv_eq_zero`
- `Derivation.mem_adjoin_of_riccati_crossRatio`

**Literature-linked results**

- *theorem, exact match* — Magid's exponential-extension constant lemma: a new constant in E(y) with y' = xy implies existence of nonzero z ∈ E with z' = nxz for some n > 0. (1 declaration; Magid 1994)
- *theorem, close match* — Riccati characterization of Möbius-transformation constants and cross-ratio constancy for four distinct solutions of a Riccati equation. (3 declarations; Rosenlicht 1974; Kolchin 1973)

**Sources**: [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*; Kolchin 1973, *Differential Algebra and Algebraic Groups*; [Rosenlicht 1974](https://doi.org/10.2140/pjm.1974.52.529), *The nonminimality of the differential closure*


### Constant Subrings, Conjugation, Linear Disjointness, and Constant Rigidity

`PaperLib.FieldTheory.DifferentialGalois.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/Simple.lean) · 12 public theorems · 6 definitions · 369 lines

Constant-field and differential-algebra infrastructure building on `PaperLib.RingTheory.Derivation.Simple`: viewing a derivation as a derivation over its constant subring, conjugating derivations along algebra isomorphisms, simplicity of differential fields, linear disjointness of constants over a differential base field, generic-freeness constant rigidity (Seidenberg's no-new-constants theorem for finitely generated simple differential domains over an algebraically closed constant field), and the polynomial constant subring characterization.

**Main declarations**

- `Derivation.toConstantSubring`, `Derivation.conjAlgEquiv`, `Derivation.isSimpleDifferentialRing_of_field`.
- `Derivation.constantRingHom`, `Derivation.constantAlgebra`, `Derivation.constantToRingLinearMap`, `Derivation.constantTensorMul`, `Derivation.linearIndependent_constants_of_extends`, `Derivation.constantTensorMul_injective`.
- `Derivation.IsSimpleDifferentialRing.mem_range_constantSubfield_of_finiteType`.
- `Polynomial.constantSubring_derivative'`.

**Literature-linked results**

- *theorem, exact match* — Linear disjointness of constants of a differential extension over the base differential field. (2 declarations; Kolchin 1973; van der Put & Singer 2003)
- *theorem, close match* — Constant rigidity (no new constants) for finitely generated simple differential integral domains over an algebraically closed constant subfield. (1 declaration; Seidenberg 1967; van der Put & Singer 2003)

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*; Kolchin 1973, *Differential Algebra and Algebraic Groups*; [Seidenberg 1967](https://doi.org/10.2307/2373093), *Differential Ideals in Rings of Finitely Generated Type*


### Logarithmic-Derivative Descent for Autonomous Skew-Exponential Extensions

`PaperLib.FieldTheory.DifferentialGalois.SkewExponentialDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/SkewExponentialDescent.lean) · 1 public theorems · 1 definitions · 1,068 lines

This module establishes the logarithmic-derivative descent theorem for autonomous skew-exponential differential systems `x' = f(x)`, `y' = g(x) y` over an algebraically closed constant field `C` of characteristic zero (`Derivation.exists_ratFunc_logDeriv_of_deriv_eq_nsmul_mul`):

**Main results**

- `Derivation.exists_ratFunc_logDeriv_of_deriv_eq_nsmul_mul`: logarithmic-derivative descent for autonomous skew-exponential differential extensions over an algebraically closed field of characteristic zero.

**Literature-linked results**

- *theorem, close match* — Logarithmic-derivative descent theorem for autonomous skew-exponential extensions over an algebraically closed constant field of characteristic zero. (1 declaration; Rosenlicht 1974)

**Sources**: [Rosenlicht 1974](https://doi.org/10.2140/pjm.1974.52.529), *The nonminimality of the differential closure*; [Rosenlicht 1972](https://doi.org/10.2307/2318066), *Integration in finite terms*


### Linear Differential Systems, Fundamental Matrices, Gauge Transforms, and Companion Operators

`PaperLib.FieldTheory.DifferentialGalois.System` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/System.lean) · 60 public theorems · 14 definitions · 926 lines

This module develops the algebraic theory of homogeneous first-order matrix differential systems $D(y) = A y$, fundamental solution matrices in $\mathrm{GL}_n(R)$, the Abel--Liouville trace formula, constant-ratio rigidity, gauge transformations, dimension bounds over differential fields, and companion-matrix equivalence for monic $n$-th order scalar linear differential operators.

**Main declarations**

- `Derivation.mapVec`, `Derivation.mapVec_smul_ring`, `Derivation.mapVec_mulVec`: entrywise action of a derivation on vectors $y : \iota \to R$ and its Leibniz rules.
- `Derivation.IsVecSolution`, `Derivation.solutionSubmodule`, `Derivation.IsMatrixSolution`, `Derivation.isMatrixSolution_iff_cols`, `Derivation.IsFundamentalMatrix`: vector and matrix solutions and fundamental solution matrices in $\mathrm{GL}_\iota(R)$.
- `Derivation.leibniz_det_of_isMatrixSolution`, `Derivation.map_generalLinearGroup_inv`, `Derivation.IsFundamentalMatrix.map_inv`, `Derivation.IsFundamentalMatrix.det_eq_zero_iff_trace_eq_zero`: Abel--Liouville determinant identity $D(\det Z) = \mathrm{tr}(A) \det Z$ and inverse matrix derivative formula.
- `Derivation.IsFundamentalMatrix.solutionLinearEquiv`, `Derivation.IsFundamentalMatrix.free_solutionSubmodule`, `Derivation.IsFundamentalMatrix.finite_solutionSubmodule`, `Derivation.IsFundamentalMatrix.finrank_solutionSubmodule`, `Derivation.IsFundamentalMatrix.existsUnique_const_matrix_mul_eq`, `Derivation.IsFundamentalMatrix.existsUnique_const_gl_mul_eq`: solution module isomorphism $(\iota \to C) \simeq_C \mathrm{Sol}_D(A, R)$ and constant-ratio rigidity.
- `Derivation.gaugeTransform`, `Derivation.gaugeTransform_one`, `Derivation.gaugeTransform_mul`, `Derivation.gaugeSolutionLinearEquiv`, `Derivation.isFundamentalMatrix_gaugeTransform_iff`: gauge transform $A^{[P]} = P^{-1} A P - P^{-1} D(P)$, cocycle laws, and covariance.
- `Derivation.linearIndependent_of_solutionSubmodule`, `Derivation.finiteDimensional_solutionSubmodule`, `Derivation.finrank_solutionSubmodule_le`, `Derivation.finrank_solutionSubmodule_eq_iff_exists_isFundamentalMatrix`: linear disjointness and sharp dimension bound $\dim_C \mathrm{Sol}_D(A, E) \le |\iota|$ over differential fields.
- `Derivation.scalarDiffOp`, `Derivation.jetVec`, `Derivation.diffCompanion`, `Derivation.trace_diffCompanion`, `Derivation.jetSolutionLinearEquiv`, `Derivation.isMatrixSolution_wronskianMatrix_of_mem_ker_scalarDiffOp`, `Derivation.apply_wronskian_of_mem_ker_scalarDiffOp`: scalar $n$-th order differential operators, companion-matrix equivalence, and scalar Wronskian Abel--Liouville identity.
- `Derivation.nilpotentCoeffMat`, `Derivation.nilpotentFundMat`, `Derivation.isFundamentalMatrix_nilpotentFundMat`, `Derivation.solutionSubmodule_one_eq_bot`, `Derivation.not_exists_isFundamentalMatrix_one`: concrete $2 \times 2$ witnesses over $\mathbb{Q}[X]$.

**Literature-linked results**

- *theorem, exact match* — Abel–Liouville determinant-trace identity D(det Z) = tr(A) det(Z) for matrix solutions of Z' = AZ. (2 declarations; van der Put & Singer 2003)
- *theorem, exact match* — Solution-space dimension bound dim_C(Sol(A)) ≤ n and constant-matrix ratio rigidity between fundamental solution matrices. (4 declarations; van der Put & Singer 2003; Magid 1994)
- *theorem, exact match* — Companion-matrix equivalence and Wronskian derivative formula for monic scalar linear differential operators. (4 declarations; van der Put & Singer 2003)

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*


### Universal Matrix Differential Coordinate Algebras and Picard--Vessiot Foundations

`PaperLib.FieldTheory.DifferentialGalois.UniversalCoordinate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/UniversalCoordinate.lean) · 49 public theorems · 17 definitions · 888 lines

This module constructs the universal matrix differential coordinate algebra on `TauCeti.GeneralLinear.CoordinateRing F n` over a differential ring or field `(F, D_F)`, proves its universal bijection with fundamental solution matrices in `GL (Fin n) R`, defines differential `F`-algebra morphisms, differential Galois groups, and Picard--Vessiot rings and field extensions, constructs the tensor-product derivation on `R₁ ⊗[F] R₂`, and provides concrete `[Nontrivial]` positive and negative witnesses over `ℚ` and `ℚ[X]`.

**Main declarations**

- `Derivation.apply_mvPolynomial_aeval`: multivariate polynomial evaluation chain rule expressed via `MvPolynomial.coeffDerivation` and `MvPolynomial.pderiv`.
- `Derivation.IsDifferentialAlgHom`, `Derivation.IsDifferentialAlgHom.isFundamentalMatrix_map`, `Derivation.IsDifferentialAlgEquiv`, `Derivation.isDifferentialAlgEquiv_iff_conjAlgEquiv_eq`, `Derivation.diffGal`: differential `F`-algebra homomorphisms, equivalences, conjugation characterization, fundamental-matrix transport, and differential Galois groups.
- `Derivation.polySystemDerivation`, `Derivation.univSystemDerivation`, `Derivation.univFundamentalMatrix`, `Derivation.isFundamentalMatrix_univFundamentalMatrix`, `Derivation.adjoin_univFundamentalMatrix`, `Derivation.coordRingLift`, `Derivation.fundamentalMatrixOfAlgHom`, `Derivation.isDifferentialAlgHom_iff_isFundamentalMatrix`, `Derivation.diffAlgHomEquivFundamentalMatrix`, `Derivation.instNontrivialCoordinateRing`: universal system derivation on `TauCeti.GeneralLinear.CoordinateRing F n` and its universal bijection with fundamental solution matrices.
- `Derivation.HasNoNewConstants`, `Derivation.toBaseConstantSubfield`, `Derivation.isFundamentalMatrix_toConstantSubring_iff`, `Derivation.isFundamentalMatrix_toBaseConstantSubfield_iff`, `Derivation.IsPicardVessiotRingFor`, `Derivation.IsPicardVessiotRing`, `Derivation.IsPicardVessiotExtensionFor`, `Derivation.IsPicardVessiotExtension`: no-new-constants condition and Picard--Vessiot ring and field extension predicates.
- `Derivation.tensorDerivation`, `Derivation.tensorDerivation_tmul`, `Derivation.tensorDerivation_algebraMap_left`, `Derivation.tensorDerivation_algebraMap_right`, `Derivation.tensorDerivation_extends`: tensor-product derivation `D₁ ⊗ id + id ⊗ D₂` on `R₁ ⊗[F] R₂`.
- `Derivation.ratNilpotentMat`, `Derivation.isPicardVessiotRingFor_rat_polynomial`, `Derivation.isPicardVessiotRing_rat_polynomial`, `Derivation.not_isPicardVessiotRing_rat_one`, `Derivation.algEquivAevalXAddC_one_mem_diffGal`, `Derivation.algEquivAevalNegX_notMem_diffGal`: concrete `[Nontrivial]` witnesses over `ℚ` and `ℚ[X]`.

**Sources**: [van der Put & Singer 2003](https://doi.org/10.1007/978-3-642-55750-7), *Galois Theory of Linear Differential Equations*; [Magid 1994](https://doi.org/10.1090/ulect/007), *Lectures on Differential Galois Theory*


### Finitely Generated and Universal Differential Field Extensions

`PaperLib.FieldTheory.DifferentialGalois.UniversalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/DifferentialGalois/UniversalExtension.lean) · 27 public theorems · 13 definitions · 1,239 lines

This module develops Kolchin's theory of finitely generated differential field extensions, differential field amalgamation, and universal differential field extensions in characteristic zero (Kolchin 1973, Chapter III, §7, p. 133). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Derivation.diffAdjoin`: the differential intermediate field `K⟨S⟩ ⊆ U` generated over `K` by all higher `D_U`-iterates of elements of `S`.
- `Derivation.IsDiffFinitelyGenerated`: predicate asserting that `(U, D_U)` is generated as a differential field over `K` by a finite subset.
- `Derivation.IsUniversalDiffExtension`: Kolchin's universality predicate for `(U, D_U)` over `(K, D_K)` in a fixed universe `u`.
- `Derivation.mvRatFuncODESystemDeriv`: canonical `k`-derivation on the multivariate rational function field `FractionRing (MvPolynomial ι F)` extending `D_F` and sending `X i ↦ f i`.

**Main results**

- `Derivation.isDifferentialIntermediateField_diffAdjoin`, `Derivation.diffAdjoin_le_iff`, `Derivation.isDiffFinitelyGenerated_diffAdjoin`, `Derivation.IsDiffFinitelyGenerated.trans`: differential closure, Galois connection, finite generation of differential adjunctions, and tower transitivity.
- `Derivation.IsUniversalDiffExtension.exists_diffAlgHom`: universe-polymorphic universal embedding property for finitely generated differential extensions.
- `Derivation.exists_amalgamate_diffField`: binary amalgamation of differential field extensions in characteristic zero via maximal differential ideals in tensor products.
- `Derivation.exists_isUniversalDiffExtension`: Kolchin's existence theorem for universal differential field extensions in characteristic zero via countable direct limits.
- `Derivation.isDiffFinitelyGenerated_mvRatFuncODESystemDeriv`, `Derivation.IsUniversalDiffExtension.exists_algIndep_mvRatFuncODESystem_solution`, `Derivation.IsUniversalDiffExtension.isAlgClosed`: finite differential generation of rational ODE systems, existence of algebraically independent generic ODE solutions, and algebraic closedness of characteristic-zero universal differential extensions.
- `Derivation.exists_isUniversalDiffExtension_rat_witness`, `Derivation.not_isUniversalDiffExtension_rat_zero`: concrete positive and negative witnesses over `(ℚ, 0)`.

**Sources**: Kolchin 1973, *Differential Algebra and Algebraic Groups*


