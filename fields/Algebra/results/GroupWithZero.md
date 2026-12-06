# Group With Zero

Area `PaperLib.Algebra.GroupWithZero` of DeepMind's PaperLib: 8 modules, 277 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Action` | 9 | Actions of Groups with Zero, Regular Scalars, and Unit-Orbit Decompositions |
| `Divisibility` | 16 | Divisibility-Reflecting Homomorphisms and `NeZero` Factorizations |
| `GLSemiringMatrixInterop/BooleanMatrixSupport` | 53 | Localized Generic Matrices, Boolean Support Homomorphisms, and Idempotent Matrix Semirings |
| `Hom` | 13 | Reduced Monoids with Zero, Multiplicative Maps, and Indicator Families |
| `Range` | 19 | Canonical factorization and fraction calculus for `ValueGroup₀` |
| `SLMatrixCoalgebraInterop/MatrixCoalgebraBridge` | 71 | Bridge Between Matrix Coalgebras, Divided Power Coalgebras, and `SLₙ` Coordinate Hopf Algebras |
| `SubcomodPartialCoactInterop/PartialCoactionBridge` | 73 | Interoperability Bridge: Subcomodule Pullbacks, Partial Coactions, Duality, and Group-With-Zero |
| `Units` | 23 | Units, Two-Element Classification, Cancellation Equivalences, and Mixed Powers |

### Actions of Groups with Zero, Regular Scalars, and Unit-Orbit Decompositions

`PaperLib.Algebra.GroupWithZero.Action` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/Action.lean) · 9 public theorems · 0 definitions · 197 lines

Zero-divisor-free scalar multiplication and regularity characterizations for `MulActionWithZero` of a group with zero on a pointed type (without requiring addition on the target), decomposition of `G₀`-orbits into `{0}` and `G₀ˣ`-orbits, and scalar-division rescaling identities extending `TauCeti.div_mul_smul_smul_cancel_left`. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.GroupWithZero.instNoZeroSMulDivisorsOfMulActionWithZero`: scoped `NoZeroSMulDivisors` instance for any `MulActionWithZero` of a group with zero on a pointed type.
- `PaperLib.MulActionWithZero.smul_eq_zero_iff`: `a • x = 0 ↔ a = 0 ∨ x = 0` for a `MulActionWithZero` of a group with zero.
- `PaperLib.MulActionWithZero.isSMulRegular_iff_ne_zero`: on a nontrivial pointed type, `IsSMulRegular M a ↔ a ≠ 0`.
- `PaperLib.MulActionWithZero.orbitRel_units_iff`: characterization of the `G₀ˣ`-orbit equivalence relation by nonzero scalar multiples.
- `PaperLib.MulActionWithZero.orbit_zero`, `PaperLib.MulActionWithZero.orbit_units_zero`, `PaperLib.MulActionWithZero.zero_mem_orbit_units_iff`: orbit characterizations of the basepoint `0`.
- `PaperLib.MulActionWithZero.orbit_eq_insert_zero_orbit_units`: decomposition `MulAction.orbit G₀ x = insert 0 (MulAction.orbit G₀ˣ x)`.
- `PaperLib.MulAction.div_mul_smul_inv_smul_cancel`, `PaperLib.MulAction.div_mul_smul_smul_cancel_right`: scalar-division rescaling identities valid even when the denominator is `0`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued scoped instance in `PaperLib.Algebra.GroupWithZero.Action` covering actions of groups with zero on pointed sets, zero-divisor-free scalar multiplication, decomposition of G_0-orbits into {0} and unit orbits, and scalar-division rescaling. (10 declarations; Bourbaki 1998; Clifford & Preston 1964; Golan 1999)

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Clifford & Preston 1964](https://openalex.org/W1585649433), *The Algebraic Theory of Semigroups*; [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*


### Divisibility-Reflecting Homomorphisms and `NeZero` Factorizations

`PaperLib.Algebra.GroupWithZero.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/Divisibility.lean) · 16 public theorems · 1 definitions · 305 lines

This module introduces the `Prop`-valued mixin `PaperLib.IsDvdReflecting` for maps reflecting the divisibility relation (`f x ∣ f y → x ∣ y`) and establishes pullback theorems for `Prime`, `Irreducible`, `DvdNotUnit`, and `Associated` along divisibility-reflecting homomorphisms, together with factor-wise `NeZero` propagation in `MulZeroClass`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.IsDvdReflecting`: `Prop`-valued typeclass on `FunLike` maps satisfying `f x ∣ f y → x ∣ y`.

**Main results**

- `PaperLib.isDvdReflecting_iff`: characterization of `PaperLib.IsDvdReflecting f` via `∀ ⦃x y⦄, f x ∣ f y → x ∣ y`.
- `PaperLib.IsDvdReflecting.map_dvd_iff`, `PaperLib.isDvdReflecting_iff_map_dvd_iff`: under `[PaperLib.IsDvdReflecting f]`, a multiplicative homomorphism satisfies `f x ∣ f y ↔ x ∣ y`, characterizing `PaperLib.IsDvdReflecting f`.
- `PaperLib.MonoidHom.instIsDvdReflectingId`, `PaperLib.MonoidWithZeroHom.instIsDvdReflectingId`: identity homomorphisms reflect divisibility.
- `PaperLib.IsDvdReflecting.comp`, `PaperLib.MonoidHom.instIsDvdReflectingComp`, `PaperLib.MonoidWithZeroHom.instIsDvdReflectingComp`: closure of divisibility reflection under pointwise agreement and composition.
- `PaperLib.IsDvdReflecting.instIsDvdReflectingOfMulEquivClass`: multiplicative equivalences reflect divisibility.
- `PaperLib.GroupWithZero.instIsDvdReflectingOfMonoidWithZeroHomClass`: every `MonoidWithZeroHomClass` between `GroupWithZero`s reflects divisibility.
- `PaperLib.IsDvdReflecting.toIsLocalHom`: on a Dedekind-finite monoid, a divisibility-reflecting monoid homomorphism is a local homomorphism (`IsLocalHom`).
- `PaperLib.Prime.of_map_of_dvd`, `PaperLib.Prime.of_isDvdReflecting`: primality pulls back along pointwise or global divisibility reflection.
- `PaperLib.Irreducible.of_isDvdReflecting`: irreducibility pulls back along divisibility reflection on a left-cancellative commutative monoid with zero.
- `PaperLib.DvdNotUnit.of_map_of_dvd`, `PaperLib.IsDvdReflecting.map_dvdNotUnit_iff`: pullback and equivalence for strict divisibility `DvdNotUnit`.
- `PaperLib.Associated.of_map_of_dvd`, `PaperLib.IsDvdReflecting.map_associated_iff`: pullback along any map and equivalence for `Associated` on a left-cancellative monoid with zero.
- `PaperLib.NeZero.of_mul_left`, `PaperLib.NeZero.of_mul_right`, `PaperLib.NeZero.of_mul_dvd_left`, `PaperLib.NeZero.of_mul_dvd_right`: factor-wise `NeZero` propagation from nonzero products and multiples.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*


### Localized Generic Matrices, Boolean Support Homomorphisms, and Idempotent Matrix Semirings

`PaperLib.Algebra.GroupWithZero.GLSemiringMatrixInterop.BooleanMatrixSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/GLSemiringMatrixInterop/BooleanMatrixSupport.lean) · 53 public theorems · 11 definitions · 953 lines

This module connects the localized general linear generic matrix `TauCeti.GeneralLinear.localizedGenericMatrix R n` and Borel weight filtrations `TauCeti.GeneralLinear.UpperTriangular.weights n` with additively idempotent matrix semirings (`AddIdempSemiring.matrixMul`, `AddIdempSemiring.D2`, `Matrix.constMat`, `AddIdempSemiring.IsAbsorbingTop`), the Boolean semifield (`BoolSemifield`, `BoolSemifield.ofZeroSumFreeDomain`), and tropical matrices (`MinTropical (WithTop α)`), proved entirely under standard Lean axioms.

**Main definitions**

- `PaperLib.Algebra.GLHopfParabolicInterop.supportD2`, `PaperLib.Algebra.GLHopfParabolicInterop.supportD2Hom`, `PaperLib.Algebra.GLHopfParabolicInterop.supportMatrix`: entrywise support maps into the two-element distributive lattice `AddIdempSemiring.D2`.
- `PaperLib.Algebra.GLHopfParabolicInterop.boolSemifieldAddIdempSemiring`, `PaperLib.Algebra.GLHopfParabolicInterop.boolSemifieldEquivD2`, `PaperLib.Algebra.GLHopfParabolicInterop.supportSemiringHom`, `PaperLib.Algebra.GLHopfParabolicInterop.matrixSupportSemiringHom`: canonical isomorphism `BoolSemifield ≃[addIdempSemiring] D2` and Boolean matrix support homomorphisms.
- `PaperLib.Algebra.GLHopfParabolicInterop.minTropicalAddIdempSemiring`: explicit `AddIdempSemiring` structure on `MinTropical (WithTop α)`.
- `PaperLib.Algebra.GLHopfParabolicInterop.IsWeightBlockTriangularAt`, `PaperLib.Algebra.GLHopfParabolicInterop.IsWeightBlockTriangular`, `PaperLib.Algebra.GLHopfParabolicInterop.IsWeightBlockDiagonal`: weight-block triangular and diagonal matrix predicates.

**Main results**

- `PaperLib.Algebra.GLHopfParabolicInterop.supportMatrix_mul_natLE`, `PaperLib.Algebra.GLHopfParabolicInterop.supportMatrix_mul_eq`, `PaperLib.Algebra.GLHopfParabolicInterop.minTropical_matrixMul_eq_mul`: universal `natLE` submultiplicativity over arbitrary semirings, exact preservation on zero-sum-free domains, and tropical matrix multiplication compatibility.
- `PaperLib.Algebra.GLHopfParabolicInterop.localizedGenericMatrix_apply_ne_zero`, `PaperLib.Algebra.GLHopfParabolicInterop.supportMatrix_localizedGenericMatrix`, `PaperLib.Algebra.GLHopfParabolicInterop.localizedGenericMatrix_supportSemiringHom`, `PaperLib.Algebra.GLHopfParabolicInterop.exists_perm_supportD2_of_isUnit_det`, `PaperLib.Algebra.GLHopfParabolicInterop.supportMatrix_mul_inv_natLE`, `PaperLib.Algebra.GLHopfParabolicInterop.boolMatrix_isUnit_exists_perm`: nonvanishing and Boolean support of `localizedGenericMatrix R n`, determinant-inverted support bounds via `natLE`, and characterization of invertible Boolean matrices as permutation matrices.
- `PaperLib.Algebra.GLHopfParabolicInterop.upperTriangular_idempMatrix_closure`, `PaperLib.Algebra.GLHopfParabolicInterop.supportMatrix_upperTriangular_closure`: additive-idempotent matrix closure laws matching `TauCeti.GeneralLinear.UpperTriangular.weights`.
- `PaperLib.Algebra.GLHopfParabolicInterop.constMat_idempMul_absorption`, `PaperLib.Algebra.GLHopfParabolicInterop.d2_constMat_one_mul_of_col_ne_zero`, `PaperLib.Algebra.GLHopfParabolicInterop.d2_mul_constMat_one_of_row_ne_zero`, `PaperLib.Algebra.GLHopfParabolicInterop.constMat_idempMul_localizedGenericMatrix`: `IsAbsorbingTop` and `D2` constant-matrix absorption laws for `localizedGenericMatrix` and its inverse.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GroupWithZero.GLSemiringMatrixInterop.BooleanMatrixSupport` covering bridges connecting localized general-linear generic matrices and Borel weight filtrations with additively idempotent matrix semirings, Boolean support homomorphisms, and tropical matrix transport. (53 declarations; Golan 1999; Kim 1982; Waterhouse 1979)

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Kim 1982](https://openalex.org/W1512832987), *Boolean Matrix Theory and Applications*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*


### Reduced Monoids with Zero, Multiplicative Maps, and Indicator Families

`PaperLib.Algebra.GroupWithZero.Hom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/Hom.lean) · 13 public theorems · 1 definitions · 290 lines

This module develops characterizations of reduced commutative monoids with zero, congruence of integer powers modulo multiplicative order in groups with zero, the three-way classification and homomorphism promotion of multiplicative maps into left-cancellative magmas with zero and one, the kernel-triviality criterion for injectivity of `MonoidWithZeroHom`s out of groups with zero, and commutation laws for zero-extended indicator families and their powers. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.MonoidWithZeroHom.ofMulHom`: promotes a non-constant-`0`, non-constant-`1` `MulHom` into a left-cancellative `MulZeroOneClass` to a `MonoidWithZeroHom`.

**Main results**

- `PaperLib.CommMonoidWithZero.isReduced_iff_forall_mul_pow_eq_zero`: characterization of `IsReduced M` by power cancellation in annihilation relations `a * b ^ k = 0 → a * b = 0`.
- `PaperLib.CommMonoidWithZero.pow_mul_pow_eq_zero_iff`: in a reduced commutative monoid with zero, `a ^ m * b ^ n = 0 ↔ a * b = 0` for `m ≠ 0` and `n ≠ 0`.
- `PaperLib.GroupWithZero.zpow_eq_zpow_of_modEq_orderOf`: congruence modulo `orderOf a` implies equality of integer powers `a ^ l = a ^ m` in any group with zero.
- `PaperLib.MulHomClass.map_zero_eq_zero_or_one`: a multiplicative map from a `MulZeroClass` into a left-cancellative `MulZeroOneClass` sends `0` to `0` or `1`.
- `PaperLib.MulHomClass.forall_apply_eq_one_of_map_zero_eq_one`: a multiplicative map from a `MulZeroClass` into a `MulOneClass` sending `0` to `1` is identically `1`.
- `PaperLib.MulHomClass.trichotomy_of_mulZeroOne`: a multiplicative map between `MulZeroOneClass`es with left-cancellative codomain is identically `0`, identically `1`, or preserves both `0` and `1`.
- `PaperLib.MonoidWithZeroHom.ofMulHom_def`, `PaperLib.MonoidWithZeroHom.ofMulHom_apply`, `PaperLib.MonoidWithZeroHom.coe_ofMulHom`, `PaperLib.MonoidWithZeroHom.toMulHom_ofMulHom`: structural, evaluation, and coercion lemmas for `PaperLib.MonoidWithZeroHom.ofMulHom`.
- `PaperLib.MonoidWithZeroHomClass.injective_iff_map_eq_one`: a `MonoidWithZeroHomClass` map from a `GroupWithZero` into a `MonoidWithZero` is injective iff its `1`-fiber is `{1}`.
- `PaperLib.Set.commute_indicator_of_commute`: zero-extended indicator families of families commuting on their supports commute everywhere.
- `PaperLib.Set.Pairwise.pairwise_commute_indicator_pow`: powers of a zero-extended indicator family of a pairwise commuting family in a monoid with zero commute pairwise everywhere.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Canonical factorization and fraction calculus for `ValueGroup₀`

`PaperLib.Algebra.GroupWithZero.Range` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/Range.lean) · 19 public theorems · 1 definitions · 249 lines

For a monoid-with-zero homomorphism `f : A →*₀ B` into a group with zero, Mathlib constructs the subgroup `f.valueGroup ≤ Bˣ` and its zero-adjoined group `ValueGroup₀ f = WithZero f.valueGroup` together with `ValueGroup₀.restrict₀ f : A →*₀ ValueGroup₀ f` and `ValueGroup₀.embedding : ValueGroup₀ f →*₀ B`. Building on `TauCeti`'s `ValueGroup₀.embedding_coe`, this module establishes the canonical `MonoidWithZeroHom` factorization, universal subgroup bound, multiplicative isomorphism `A ≃* ValueGroup₀ f` for injective homomorphisms out of a group with zero, and the unconditional fraction calculus for `ValueGroup₀.mk f r s` when `B` is commutative.

**Main declarations**

- `MonoidWithZeroHom.ValueGroup₀.embedding_comp_restrict₀`: bundled factorization `ValueGroup₀.embedding.comp (ValueGroup₀.restrict₀ f) = f`.
- `MonoidWithZeroHom.ValueGroup₀.embedding_eq_one_iff`: `ValueGroup₀.embedding x = 1 ↔ x = 1`.
- `MonoidWithZeroHom.valueGroup_le_iff`: universal property `f.valueGroup ≤ S` iff every nonzero image `Units.mk0 (f a) ha` lies in `S`.
- `MonoidWithZeroHom.ValueGroup₀.equivOfInjective`: multiplicative equivalence `A ≃* ValueGroup₀ f` induced by an injective `f : A →*₀ B` between groups with zero.
- `MonoidWithZeroHom.ValueGroup₀.equivOfInjective_def`: unfolding equation for `equivOfInjective`.
- `MonoidWithZeroHom.ValueGroup₀.equivOfInjective_apply`: evaluation of `equivOfInjective` as `ValueGroup₀.restrict₀ f`.
- `MonoidWithZeroHom.ValueGroup₀.coe_equivOfInjective`: coercion of `equivOfInjective` to `A →*₀ ValueGroup₀ f` equals `ValueGroup₀.restrict₀ f`.
- `MonoidWithZeroHom.ValueGroup₀.embedding_equivOfInjective`: `embedding (equivOfInjective hf a) = f a`.
- `MonoidWithZeroHom.ValueGroup₀.apply_equivOfInjective_symm`: `f ((equivOfInjective hf).symm x) = ValueGroup₀.embedding x`.
- `MonoidWithZeroHom.ValueGroup₀.embedding_mk`: unconditional evaluation `ValueGroup₀.embedding (ValueGroup₀.mk f r s) = f s / f r`.
- `MonoidWithZeroHom.ValueGroup₀.mk_eq_zero_iff`: `ValueGroup₀.mk f r s = 0 ↔ f r = 0 ∨ f s = 0`.
- `MonoidWithZeroHom.ValueGroup₀.mk_one_one`: `ValueGroup₀.mk f 1 1 = 1`.
- `MonoidWithZeroHom.ValueGroup₀.restrict₀_eq_mk`: `ValueGroup₀.restrict₀ f a = ValueGroup₀.mk f 1 a`.
- `MonoidWithZeroHom.ValueGroup₀.mk_mul_mk`: multiplication law for `ValueGroup₀.mk`.
- `MonoidWithZeroHom.ValueGroup₀.inv_mk`: inversion law `(ValueGroup₀.mk f r s)⁻¹ = ValueGroup₀.mk f s r`.
- `MonoidWithZeroHom.ValueGroup₀.mk_div_mk`: division law for `ValueGroup₀.mk`.
- `MonoidWithZeroHom.ValueGroup₀.mk_pow`: natural-power law for `ValueGroup₀.mk`.
- `MonoidWithZeroHom.ValueGroup₀.mk_mul_cancel_left`: cancellation of a nonzero left factor in `ValueGroup₀.mk`.
- `MonoidWithZeroHom.ValueGroup₀.mk_self`: `ValueGroup₀.mk f c c = 1` when `f c ≠ 0`.
- `MonoidWithZeroHom.ValueGroup₀.embedding_mk_intCast_witness`: `[Nontrivial]` non-vacuity witness evaluating `ValueGroup₀.mk` along `(Int.castRingHom ℚ).toMonoidWithZeroHom : ℤ →*₀ ℚ`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GroupWithZero.Range` covering universal factorization and ratio calculus for Mathlib's zero-adjoined value group ValueGroup_0 f of a monoid-with-zero homomorphism into a group with zero. (19 declarations; Bourbaki 1989; Bourbaki 1998)

**Sources**: Bourbaki 1989, *Commutative Algebra. Chapters 1--7*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Bridge Between Matrix Coalgebras, Divided Power Coalgebras, and `SLₙ` Coordinate Hopf Algebras

`PaperLib.Algebra.GroupWithZero.SLMatrixCoalgebraInterop.MatrixCoalgebraBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/SLMatrixCoalgebraInterop/MatrixCoalgebraBridge.lean) · 71 public theorems · 14 definitions · 1,288 lines

This module builds the canonical coalgebraic and convolution-dual bridges connecting the matrix coalgebra `Coalgebra.MatrixCoalgebra (Fin n) R` and divided power coalgebra `Coalgebra.DividedPower R` with the coordinate Hopf algebras of `GLₙ`, `SLₙ`, the upper-triangular subgroup of `SLₙ`, and the standard Borel subgroup `B₂ ⊂ SL₂`. All results hold under standard Lean axioms.

**Main declarations**

- **Coalgebra morphisms into coordinate Hopf algebras**:
- `Algebra.SLHopfBicrossedInterop.matrixCoalgebraToGLCoordinate`: canonical coalgebra homomorphism `M_n^c(R) →ₗc[R] O(GLₙ)` sending $e_{i, j} \mapsto X_{i, j}$.
- `Algebra.SLHopfBicrossedInterop.matrixCoalgebraToSLCoordinate`: canonical coalgebra homomorphism `M_n^c(R) →ₗc[R] O(SLₙ)`, with `matrixCoalgebra_toSLCoordinate_counit_simp` identifying its counit with `Matrix.trace`.
- `Algebra.SLHopfBicrossedInterop.matrixCoalgebraToSLUpperTriangularCoordinate` and `Algebra.SLHopfBicrossedInterop.matrixCoalgebraToSLBorelCoordinate`: canonical coalgebra homomorphisms into the upper-triangular and `SL₂` Borel coordinate Hopf algebras, annihilating strictly lower-triangular matrix units.
- **Convolution-dual matrix pairings and the `SLₙ` determinant identity**:
- `Algebra.SLHopfBicrossedInterop.slPointToMatrixConvDual` and `Algebra.SLHopfBicrossedInterop.slMatrixCoalgebraGroupToConvDual`: multiplicative monoid homomorphisms from `O(SLₙ)`-points and `SL(n, R)` into `TauCeti.ConvolutionDual R (MatrixCoalgebra (Fin n) R)`, compatible with `Coalgebra.MatrixCoalgebra.convDualAlgEquiv` and `TauCeti.SpecialLinear.pointsMulEquiv`.
- `Algebra.SLHopfBicrossedInterop.matrixCoalgebra_stdBasis_slCoordinate_det` and `Algebra.SLHopfBicrossedInterop.matrixCoalgebra_stdBasis_slDetPairing`: the determinant-one identity both in `O(SLₙ)` and on arbitrary `A`-points.
- `Algebra.SLHopfBicrossedInterop.slBorelPointToMatrixConvDual`: Borel convolution-dual pairing with vanishing `(1, 0)`-entry and determinant `1`.
- **Upper-triangular subcoalgebra and matrix-to-divided-power bridge**:
- `Algebra.SLHopfBicrossedInterop.upperTriangularSubcoalgebraCarrier` and `Algebra.SLHopfBicrossedInterop.upperTriangularSubcoalgebraCarrier_not_comul_closed`: the upper-triangular submodule of `M_n^c(R)` together with the proof that for `n ≥ 2` and nontrivial `R` it is not closed under comultiplication in `M_n^c(R)`.
- `Algebra.SLHopfBicrossedInterop.matrixCoalgebraStrictlyLowerCoideal`: the strictly lower-triangular coideal of `M_n^c(R)` annihilated by both the upper-triangular coordinate map and the divided-power map.
- `Algebra.SLHopfBicrossedInterop.upperTriangularSubcoalgebra`: the genuine upper-triangular subcoalgebra inside the coordinate Hopf algebra of the upper-triangular subgroup of `SLₙ` (in particular inside `O(B₂)` for `n = 2`), with exact comultiplication $\Delta(u_{i, j}) = \sum_{i \le k \le j} u_{i, k} \otimes u_{k, j}$, together with injectivity of `matrixCoalgebraToSLBorelCoordinate` on the upper-triangular submodule over any commutative ring `R`.
- `Algebra.SLHopfBicrossedInterop.matrixCoalgebraToDividedPower` and `Algebra.SLHopfBicrossedInterop.dividedPowerToToeplitzAlgHom`: the Toeplitz coalgebra homomorphism `M_n^c(R) →ₗc[R] Γ_R(x)` onto `truncSubcoalgebra R (n - 1)` whose convolution dual maps a power series $F \in R[[X]]$ to the upper-triangular Toeplitz matrix $(i, j) \mapsto [i \le j]\, \mathrm{coeff}_{j - i}(F)$, matching unipotent transvections in `SL2Borel` on $1 + b X$ (in particular $1 + X \mapsto \begin{pmatrix} 1 & 1 \\ 0 & 1 \end{pmatrix} \in B_2(\mathbb{Z})$).

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GroupWithZero.SLMatrixCoalgebraInterop.MatrixCoalgebraBridge` covering coalgebraic and convolution-dual bridges connecting matrix coalgebras and divided power coalgebras with the coordinate Hopf algebras of GL_n, SL_n, and upper-triangular Borel subgroups. (71 declarations; Waterhouse 1979; Montgomery 1993; Kassel 1995)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*


### Interoperability Bridge: Subcomodule Pullbacks, Partial Coactions, Duality, and Group-With-Zero

`PaperLib.Algebra.GroupWithZero.SubcomodPartialCoactInterop.PartialCoactionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/SubcomodPartialCoactInterop/PartialCoactionBridge.lean) · 73 public theorems · 14 definitions · 1,336 lines

This module connects `TauCeti.Subcomodule.comap` and `TauCeti.Comodule.Hom` with partial, symmetric partial, and global right coactions of a bialgebra (`Bialgebra.IsPartialCoaction`, `Bialgebra.IsSymmetricPartialCoaction`, `Bialgebra.IsGlobalCoaction`) and finite projective action–coaction duality (`Bialgebra.partialActionOfCoaction`). All results are proved under standard Lean axioms.

**Main declarations**

- **Global coactions as symmetric partial coactions & equivariant morphisms**:
- `globalCoaction_isSymmetricPartialCoaction`, `globalCoaction_iff_partialCoaction_unital`: bridging global and symmetric partial coactions and unitality.
- `IsCoactionEquivariant`, `comoduleHomOfEquivariant`: algebra homomorphisms equivariant with respect to candidate right coactions and their lift to `TauCeti.Comodule.Hom`.
- **`TauCeti.Subcomodule.comap` Galois adjunction & Noetherian finiteness**:
- `subcomodule_comap_galoisAdjunction_simp`, `subcomodule_comap_finite_of_noetherian`.
- **Coaction-stable subalgebras & pullback stability**:
- `IsCoactionStableSubalgebra`, `isCoactionStableSubalgebra_comap`: flatness-based pullback stability along equivariant algebra homomorphisms via `Module.Flat.rTensor_exact`.
- `restrictPartialCoact`, `isPartialCoaction_restrict`, `isSymmetricPartialCoaction_restrict`, `isGlobalCoaction_restrict`, `isPartialCoaction_restrict_comap`, `isSymmetricPartialCoaction_restrict_comap`, `isGlobalCoaction_restrict_comap`, `isPartialAction_dual_restrict_comap`: restriction of partial/global coactions to stable subalgebras and pulled-back subalgebras, plus finite projective dual partial actions.
- **Central group-like idempotent projections & pointed group-with-zero homomorphisms**:
- `IsCentralGroupLikeIdempotent`, `zeroGroupLikeIdemp`, `groupLikeIdempProj`, `projectPartialCoact`, `isPartialCoaction_projectPartialCoact`, `isSymmetricPartialCoaction_projectPartialCoact`, `isGlobalCoaction_projectPartialCoact_iff`.
- `groupWithZeroTwoElemHom`, `groupWithZeroTwoElemBialgHom`: canonical two-element group-with-zero projection and monoid-algebra bialgebra pushforward.
- **Non-degenerate witnesses**:
- `groupLikeTwoElem_partialCoact_witness`: over `ℚ` and `WithZero Unit`, explicit separation of symmetric partial coactions from global coactions and non-partial zero maps, finite dual partial action transfer, and nontrivial `Subalgebra.comap` restriction.

**Main sections**

- Section 1 (global/partial coactions, equivariant lifts, comap adjunction): `\label{thm:spcb-global-comap}`.
- Section 2 (stable subalgebras, pullback restriction, dual transfer): `\label{thm:spcb-restrict-comap}`.
- Section 3 (central group-like idempotents, group-with-zero projection, witness): `\label{thm:spcb-idemp-witness}`.

**Literature-linked results**

- *theorem, close match* — Proves the theorems, lemmas, and Prop-valued instances in `PaperLib.Algebra.GroupWithZero.SubcomodPartialCoactInterop.PartialCoactionBridge` covering interoperability bridges connecting subcomodule pullbacks and comodule morphisms with partial, symmetric partial, and global right bialgebra coactions and group-with-zero projections. (73 declarations; Caenepeel & Janssen 2008; Montgomery 1993; Kassel 1995)

**Sources**: [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Caenepeel & Janssen 2008](https://doi.org/10.1080/00927870802110334), *Partial (Co)Actions of Hopf Algebras and Partial Hopf-Galois Theory*


### Units, Two-Element Classification, Cancellation Equivalences, and Mixed Powers

`PaperLib.Algebra.GroupWithZero.Units` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/GroupWithZero/Units.lean) · 23 public theorems · 1 definitions · 299 lines

Structural characterizations of the unit group `G₀ˣ` of a group with zero `G₀`, canonical multiplicative isomorphism `G₀ ≃* WithZero Unit` in the trivial-unit case, exact necessary and sufficient conditions for division-multiplication cancellation in the presence of zero, and mixed natural/inverse power identities in integer exponents. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.GroupWithZero.mulEquivWithZeroUnit`: canonical multiplicative equivalence `G₀ ≃* WithZero Unit` when `Subsingleton G₀ˣ`, sending `0` to `0` and nonzero elements to `1`.

**Main results**

- `PaperLib.GroupWithZero.subsingleton_units_iff_forall_eq_zero_or_one`, `PaperLib.GroupWithZero.subsingleton_units_iff_natCard_eq_two`: `Subsingleton G₀ˣ` iff every element of `G₀` is `0` or `1`, iff `Nat.card G₀ = 2`.
- `PaperLib.GroupWithZero.nontrivial_units_iff_exists_ne_zero_ne_one`, `PaperLib.GroupWithZero.nontrivial_units_iff_two_lt_natCard`: dual characterizations of `Nontrivial G₀ˣ`.
- `PaperLib.GroupWithZero.mul_comm_of_subsingleton_units`: multiplication on `G₀` is commutative whenever `Subsingleton G₀ˣ`.
- `PaperLib.GroupWithZero.div_mul_cancel_iff_imp`, `PaperLib.GroupWithZero.div_mul_cancel_iff_dvd`, `PaperLib.GroupWithZero.mul_div_cancel_iff_imp`, `PaperLib.GroupWithZero.div_mul_div_cancel_iff_imp`, `PaperLib.GroupWithZero.div_div_div_cancel_right_iff_imp`, `PaperLib.CommGroupWithZero.div_div_cancel_of_imp`, `PaperLib.CommGroupWithZero.div_div_cancel_iff_imp`: exact implication guards for totalized division cancellation.
- `PaperLib.GroupWithZero.pow_mul_inv_pow_eq_zpow_sub₀`, `PaperLib.GroupWithZero.inv_pow_mul_pow_eq_zpow_sub₀`, `PaperLib.GroupWithZero.inv_pow_mul_pow_eq_zpow₀`: mixed natural and inverse power identities in integer exponents.

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


