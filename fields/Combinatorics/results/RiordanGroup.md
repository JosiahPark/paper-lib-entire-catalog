# Riordan Group

Area `PaperLib.Combinatorics.RiordanGroup` of DeepMind's PaperLib: 7 modules, 507 public theorems, 92 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Aerated` | 58 | Matrix Representation, Semidirect Decomposition, and Aerated Appell Subgroup |
| `Basic` | 33 | Proper Riordan Arrays and the Riordan Group |
| `Bisection` | 137 | Order Filtrations, Coefficient Bisections, and Generalized Riordan Arrays |
| `Exponential` | 89 | Exponential Riordan Arrays, Conjugate Sheffer Sequences, and Classical Examples |
| `Sequences` | 31 | $A$-Sequences and $Z$-Sequences of Proper Riordan Arrays |
| `Sprugnoli` | 103 | The Sprugnoli Group, Horizontal Aerations, and Fundamental Theorem of Sprugnoli Arrays |
| `Subgroups` | 56 | Subgroups of the Riordan Group and the Unit Shift `divXUnit` |

### Matrix Representation, Semidirect Decomposition, and Aerated Appell Subgroup

`PaperLib.Combinatorics.RiordanGroup.Aerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Aerated.lean) · 58 public theorems · 14 definitions · 639 lines

This module connects the bundled `RiordanArray R` group (`PaperLib.Combinatorics.RiordanGroup`) to the lower-triangular infinite matrix algebra `Matrix.LowerTriangularInf R`, bivariate and row-sum generating functions, the explicit semidirect product decomposition `RiordanArray R ≃* R⟦X⟧ˣ ⋊[lagrangeAction] (TauCeti.FormalCoordinate R)ᵐᵒᵖ`, and Barry's aerated Appell subgroup `{(g(X^2), X) : g ∈ R⟦X⟧ˣ}`.

**Main declarations**

- `RiordanArray.entry_eq_riordanCoeff`, `RiordanArray.isProperRiordanPair`, `RiordanArray.ofProperPair`: bridge to `PaperLib.PowerSeries.riordanCoeff` and `PowerSeries.orderSet`.
- `RiordanArray.act`, `RiordanArray.actLinearMap`, `RiordanArray.instDistribMulAction`, `RiordanArray.actLinearEquiv`: `R`-linear distributive group action of `RiordanArray R` on `R⟦X⟧`.
- `RiordanArray.toLowerTriangular`, `RiordanArray.toLowerTriangularHom`, `RiordanArray.toLowerTriangular_injective`, `RiordanArray.truncGLHom`, `RiordanArray.forall_riordanTrunc_eq_iff`: faithful representations into `Matrix.LowerTriangularInf R` and `Matrix.GeneralLinearGroup (Fin N) R`.
- `RiordanArray.bivGenFun_entry`, `RiordanArray.rowSumSeries_entry`: rational bivariate and row-sum generating series of `D.entry`.
- `RiordanArray.appellSubgroup_normal`, `RiordanArray.appellSubgroup_sup_lagrangeSubgroup`, `RiordanArray.appellSubgroup_isComplement'`, `RiordanArray.lagrangeAction`, `RiordanArray.equivSemidirectProduct`: normal complement and semidirect product isomorphism.
- `RiordanArray.appell`, `RiordanArray.aeratedAppell`, `RiordanArray.aeratedAppellSubgroup`, `RiordanArray.aeratedAppellSubgroup_le_appellSubgroup`, `RiordanArray.aeratedAppellSubgroup_le_checkerboardSubgroup`, `RiordanArray.aeratedAppellSubgroup_eq_appell_inf_checkerboard`, `RiordanArray.unitsEquivAeratedAppell`: Appell and aerated Appell constructors and subgroup isomorphism `R⟦X⟧ˣ ≃* aeratedAppellSubgroup R`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Jean-Louis & Nkwanta 2012](https://doi.org/10.1016/j.laa.2012.10.027), *Some algebraic structure of the Riordan group*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*


### Proper Riordan Arrays and the Riordan Group

`PaperLib.Combinatorics.RiordanGroup.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Basic.lean) · 33 public theorems · 8 definitions · 485 lines

This module defines proper Riordan arrays over an arbitrary commutative ring `R` using `TauCeti.FormalCoordinate R` as the formal power series coordinate carrier, establishes the infinite lower-triangular matrix representation and the Fundamental Theorem of Riordan Arrays (FTRA), constructs the Riordan group `Group (RiordanArray R)`, and develops the basic structural homomorphisms and scalar center.

**Main declarations**

- `RiordanArray`: the structure of proper Riordan arrays `(d, h)` over a commutative ring `R`.
- `RiordanArray.dUnit`, `RiordanArray.val_dUnit`: the invertible series corresponding to `D.d`.
- `RiordanArray.entry`, `RiordanArray.entry_eq_zero_of_lt`, `RiordanArray.entry_diag`, `RiordanArray.entry_zero_col`, `RiordanArray.ext_entry`: the infinite lower-triangular matrix entries `[X^n](d * h^k)` and entrywise extensionality.
- `RiordanArray.ftra_coeff`: the Fundamental Theorem of Riordan Arrays, `∑ k ∈ Finset.range (n + 1), D.entry n k * coeff k f = coeff n (D.d * f.subst D.h.toPowerSeries)`.
- `RiordanArray.instGroup`, `RiordanArray.d_one`, `RiordanArray.h_one`, `RiordanArray.d_mul`, `RiordanArray.h_mul`, `RiordanArray.d_inv`, `RiordanArray.h_inv`, `RiordanArray.entry_one`, `RiordanArray.entry_mul`, `RiordanArray.entry_mul_Icc`: the Riordan group structure and matrix multiplication law.
- `RiordanArray.hHom`, `RiordanArray.constantCoeffHom`, `RiordanArray.scalarArray`, `RiordanArray.scalarArrayHom`, `RiordanArray.scalarArray_mem_center`, `RiordanArray.center_eq_range_scalarArrayHom`: structural homomorphisms, base change `RiordanArray.map`, and the scalar center.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*


### Order Filtrations, Coefficient Bisections, and Generalized Riordan Arrays

`PaperLib.Combinatorics.RiordanGroup.Bisection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Bisection.lean) · 137 public theorems · 18 definitions · 1,165 lines

Formal power series and lower-triangular infinite matrix infrastructure underlying the Riordan and Sprugnoli groups over a commutative ring `R`:

1. **Order filtrations and shifts**: `PowerSeries.orderSet R r` (`\mathcal{F}_r(R)`), `R`-linear shifts `PowerSeries.shiftBy k` (agreeing with `PaperLib.PowerSeries.shiftX` at `k = 1`), and monomial factorizations `PowerSeries.orderSetEquiv`.
2. **Formal substitution and `TauCeti.FormalCoordinate`**: substitution properties when `f(0) = 0`, compositional invertibility characterization of `PowerSeries.orderSet R 1`, and the equivalence `PowerSeries.formalCoordinateEquivOrderSetOne` with `TauCeti.FormalCoordinate R`.
3. **Coefficient bisections**: `PowerSeries.evenBisect`, `PowerSeries.oddBisect`, `PowerSeries.oddOrderOneSet R`, `PowerSeries.bisectLinearEquiv`, parity and product formulas via `PowerSeries.expand 2`, and `PowerSeries.rescale (-1)` Graeffe identities.
4. **Lower-triangular infinite matrices and Riordan arrays**: the `R`-algebra `Matrix.LowerTriangularInf R` with principal truncations `Matrix.LowerTriangularInf.truncAlgHom`, bivariate generating series `PowerSeries.bivGenFun`, generalized and stretched Riordan arrays via `PaperLib.PowerSeries.riordanCoeff`, and rational bivariate and row-sum generating function formulas.

**Main declarations**

- `PowerSeries.orderSet`, `PowerSeries.shiftBy`, `PowerSeries.orderSetEquiv`, `PowerSeries.existsUnique_eq_X_pow_mul_of_mem_orderSet`, `TauCeti.FormalCoordinate.toPowerSeries_mem_orderSet_one`, `PowerSeries.formalCoordinateEquivOrderSetOne`.
- `PowerSeries.evenBisect`, `PowerSeries.oddBisect`, `PowerSeries.oddOrderOneSet`, `PowerSeries.bisectLinearEquiv`, `PowerSeries.evenBisect_mul`, `PowerSeries.oddBisect_mul`, `PowerSeries.mul_rescale_neg_one`.
- `Matrix.LowerTriangularInf`, `Matrix.LowerTriangularInf.truncAlgHom`, `Matrix.LowerTriangularInf.ext_of_trunc`.
- `PowerSeries.bivX`, `PowerSeries.bivY`, `PowerSeries.bivGenFun`, `PowerSeries.riordanTrunc`, `PowerSeries.IsProperRiordanPair`, `PowerSeries.IsStretchedRiordanPair`, `PowerSeries.bivGenFun_riordanCoeff`, `PowerSeries.riordanLowerTriangular`, `PowerSeries.rowSumSeries`, `PowerSeries.rowSumSeries_riordanCoeff`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*; [Jean-Louis & Nkwanta 2012](https://doi.org/10.1016/j.laa.2012.10.027), *Some algebraic structure of the Riordan group*


### Exponential Riordan Arrays, Conjugate Sheffer Sequences, and Classical Examples

`PaperLib.Combinatorics.RiordanGroup.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Exponential.lean) · 89 public theorems · 12 definitions · 975 lines

This module develops the theory of proper **exponential Riordan arrays** over a commutative `ℚ`-algebra `R` under standard Lean axioms. Given a formal power series `d(X) ∈ R⟦X⟧` with invertible constant coefficient and a formal coordinate `h(X) = h₁ X + h₂ X² + ⋯` (`h₁ ∈ Rˣ`), the exponential Riordan array `[d, h]` represents the infinite lower-triangular matrix whose `(n, k)`-entry extracts the exponential generating coefficient `[Xⁿ / n!](d(X) · h(X)^k / k!)`: `entry D n k = (n ! : R) * (1 / k !) * coeff n (d * h ^ k)`.

**Main declarations**

- `Combinatorics.egfCoeff`: exponential generating function coefficient `[Xⁿ / n!] f(X)`, together with linearity, monomial, `PowerSeries.mk`, `PowerSeries.exp`, extensionality, and binomial convolution (`Combinatorics.egfCoeff_mul`) identities.
- `Combinatorics.umbralComp`: umbral composition `(P n).sum fun k a ↦ C a * Q k` of polynomial sequences, forming a monoid with identity `fun n ↦ X ^ n`.
- `Combinatorics.ExponentialRiordanArray`: proper exponential Riordan arrays `[d, h]` over a commutative `ℚ`-algebra `R`, conversions `toRiordanArray` / `ofRiordanArray`, matrix entries `entry`, lower triangularity, diagonal and zeroth-column formulas, and `ext_entry`.
- `Combinatorics.ExponentialRiordanArray.ftra_egf`, `Combinatorics.ExponentialRiordanArray.ftra_seq`: the Fundamental Theorem of Exponential Riordan Arrays in power-series and sequence forms.
- `Combinatorics.ExponentialRiordanArray.instGroup`, `Combinatorics.ExponentialRiordanArray.equivRiordanArray`, `Combinatorics.ExponentialRiordanArray.entry_one`, `Combinatorics.ExponentialRiordanArray.entry_mul`, `Combinatorics.ExponentialRiordanArray.entry_mul_Icc`: the exponential Riordan group structure, its isomorphism with `RiordanArray R`, and matrix multiplication laws.
- `Combinatorics.ExponentialRiordanArray.conjSheffer`, `Combinatorics.ExponentialRiordanArray.eval_conjSheffer_eq_egfCoeff`, `Combinatorics.ExponentialRiordanArray.conjSheffer_eq_shefferSeq`, `Combinatorics.ExponentialRiordanArray.isShefferSequence_conjSheffer`, `Combinatorics.ExponentialRiordanArray.conjSheffer_one`, `Combinatorics.ExponentialRiordanArray.conjSheffer_mul`: conjugate Sheffer row polynomials, Sheffer characterization for `(D⁻¹.d, D⁻¹.h)`, and the umbral group homomorphism law.
- `Combinatorics.ExponentialRiordanArray.pascal`, `Combinatorics.ExponentialRiordanArray.signedPascal`, `Combinatorics.ExponentialRiordanArray.laguerre`: classical Pascal `[e^X, X]`, signed Pascal `[e^X, -X]`, and Laguerre `[(1 - X)⁻¹, -X(1 - X)⁻¹]` exponential Riordan arrays, closed-form entries, Laguerre polynomial connection, and involution identities.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [He, Hsu & Shiue 2007](https://doi.org/10.1016/j.dam.2007.04.006), *The Sheffer group and the Riordan group*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*


### $A$-Sequences and $Z$-Sequences of Proper Riordan Arrays

`PaperLib.Combinatorics.RiordanGroup.Sequences` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Sequences.lean) · 31 public theorems · 4 definitions · 558 lines

This module develops the Rogers--Merlini--Sprugnoli $A$-sequence and $Z$-sequence theory for proper Riordan arrays over an arbitrary commutative ring `R`.

**Main declarations**

- `TauCeti.FormalCoordinate.aSeries`, `TauCeti.FormalCoordinate.constantCoeff_aSeries`, `TauCeti.FormalCoordinate.isUnit_constantCoeff_aSeries`, `TauCeti.FormalCoordinate.toPowerSeries_inv_mul_aSeries`, `TauCeti.FormalCoordinate.X_mul_aSeries_subst`, `TauCeti.FormalCoordinate.aSeries_one`, `TauCeti.FormalCoordinate.aSeries_mul`, `TauCeti.FormalCoordinate.aSeries_unique_of_subst`, `TauCeti.FormalCoordinate.ofASeriesEquiv`: the $A$-series $z / \bar h(z)$, its functional equation, composition law, uniqueness, and bijection with units-constant power series.
- `RiordanArray.aSeq_recurrence`, `RiordanArray.aSeries_unique_of_recurrence`: the $A$-sequence recurrence for `D.entry (n + 1) (k + 1)` and its uniqueness.
- `RiordanArray.zSeries`, `RiordanArray.X_mul_d_mul_zSeries_subst`, `RiordanArray.d_eq_C_mul_inv_one_sub_X_mul_zSeries`, `RiordanArray.zSeries_one`, `RiordanArray.zSeries_mul`, `RiordanArray.zSeq_recurrence`, `RiordanArray.zSeries_unique_of_recurrence`: the $Z$-series, closed form of $d(X)$, zeroth-column recurrence, and uniqueness.
- `RiordanArray.ofAZSequences`, `RiordanArray.entry_eq_of_recurrence`: construction from `(d₀, A, Z)` and characterization of lower-triangular arrays satisfying the $A$- and $Z$-recurrences.
- `RiordanArray.aSeries_pascalArray`, `RiordanArray.zSeries_pascalArray`: explicit evaluation $A = 1 + X$ and $Z = 1$ on `pascalArray`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Merlini, Rogers, Sprugnoli & Verri 1997](https://doi.org/10.4153/cjm-1997-015-x), *On Some Alternative Characterizations of Riordan Arrays*; [Rogers 1978](https://doi.org/10.1016/0012-365x(78)90063-8), *Pascal triangles, Catalan numbers and renewal arrays*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*


### The Sprugnoli Group, Horizontal Aerations, and Fundamental Theorem of Sprugnoli Arrays

`PaperLib.Combinatorics.RiordanGroup.Sprugnoli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Sprugnoli.lean) · 103 public theorems · 18 definitions · 1,161 lines

Barry's Sprugnoli arrays and the Sprugnoli group over any commutative ring `R`:

1. **Sprugnoli triples, arrays, and horizontal aerations**: `PowerSeries.SprugnoliGroup R` (`\mathcal{S}(R) = \mathcal{F}_0(R) × \mathcal{F}_1(R) × \mathcal{F}_1^{\mathrm{odd}}(R)`), `PowerSeries.sprugnoliArray`, `PowerSeries.sprugnoliTrunc`, `PowerSeries.horizAerateEven`, and `PowerSeries.horizAerateOdd`.
2. **Stretched Riordan decomposition, lower-triangularity, and generating series**: aerated stretched Riordan decomposition, lower-triangularity (`PowerSeries.sprugnoliLowerTriangular`), unit diagonal formulas, and rational bivariate and row-sum generating function identities.
3. **Fundamental Theorem of Sprugnoli Arrays**: `PowerSeries.sprugnoliAct`, finite coefficient-sum identity `PowerSeries.sum_sprugnoliArray_mul_coeff`, `R`-linearity, and `expand 2` multipliers.
4. **The Sprugnoli group, explicit inverse, odd square-root bridge, and Appell embedding**: group structure on `PowerSeries.SprugnoliGroup R`, faithful matrix representations into `Matrix.LowerTriangularInf R` and `Matrix.GeneralLinearGroup (Fin N) R`, distributive action on `R⟦X⟧`, Barry's odd-square-root inverse bridge via `PowerSeries.posSqrt`, and the faithful Appell embedding `PowerSeries.SprugnoliGroup.unitsToSprugnoliHom` and `RiordanArray` bridges.

**Main declarations**

- `PowerSeries.SprugnoliGroup`, `PowerSeries.sprugnoliArray`, `PowerSeries.sprugnoliTrunc`, `PowerSeries.horizAerateEven`, `PowerSeries.horizAerateOdd`, `PowerSeries.horizAerateEvenTrunc`, `PowerSeries.horizAerateOddTrunc`, `PowerSeries.sprugnoliLowerTriangular`.
- `PowerSeries.sprugnoliArray_eq_horizAerateEven_add_horizAerateOdd`, `PowerSeries.bivGenFun_sprugnoliArray`, `PowerSeries.rowSumSeries_sprugnoliArray`, `PowerSeries.sprugnoliAct`, `PowerSeries.sum_sprugnoliArray_mul_coeff`, `PowerSeries.sprugnoliActLinearMap`, `PowerSeries.sprugnoliAct_mul_expand_two`.
- `PowerSeries.SprugnoliGroup.toLowerTriangularHom`, `PowerSeries.SprugnoliGroup.truncGLHom`, `PowerSeries.SprugnoliGroup.invCore`, `PowerSeries.SprugnoliGroup.inv_eq_invCore_mul_appell`, `PowerSeries.exists_oddOrderOneSet_sq_eq_X_mul`, `PowerSeries.expand_two_substInv_evenBisect_eq_sq`, `PowerSeries.SprugnoliGroup.inv_eq_of_sq_eq_X_mul_f₂`, `PowerSeries.SprugnoliGroup.appell`, `PowerSeries.SprugnoliGroup.unitsToSprugnoliHom`, `PowerSeries.SprugnoliGroup.appell_toLowerTriangular_eq_riordanArray`, `PowerSeries.SprugnoliGroup.one_toLowerTriangular_eq_aeratedAppell`, `PowerSeries.SprugnoliGroup.appell_expand_two_toLowerTriangular_eq`.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Sprugnoli 1994](https://doi.org/10.1016/0012-365x(92)00570-h), *Riordan arrays and combinatorial sums*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Jean-Louis & Nkwanta 2012](https://doi.org/10.1016/j.laa.2012.10.027), *Some algebraic structure of the Riordan group*


### Subgroups of the Riordan Group and the Unit Shift `divXUnit`

`PaperLib.Combinatorics.RiordanGroup.Subgroups` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RiordanGroup/Subgroups.lean) · 56 public theorems · 18 definitions · 909 lines

This module constructs the unit quotient `TauCeti.FormalCoordinate.divXUnit φ` (representing `φ(X) / X` as a unit of `R⟦X⟧`), defines the six classical subgroups of `RiordanArray R` together with the double Appell and normalized subgroups, establishes group isomorphisms onto the Appell, Lagrange, Bell, hitting-time, and derivative subgroups, characterizes the checkerboard subgroup as the centralizer of `(1, -X)` and by parity of coefficients/entries when `2` is regular, and constructs concrete nontrivial witnesses over `ℤ` (including `RiordanArray.pascalArray`).

**Main declarations**

- `TauCeti.FormalCoordinate.divXUnit`, `TauCeti.FormalCoordinate.X_mul_divXUnit`, `TauCeti.FormalCoordinate.constantCoeff_divXUnit`, `TauCeti.FormalCoordinate.divXUnit_one`, `TauCeti.FormalCoordinate.divXUnit_mul`: the unit `φ(X) / X ∈ R⟦X⟧ˣ` for a formal coordinate `φ`.
- `RiordanArray.appellSubgroup`, `RiordanArray.appellMulEquiv`: the Appell subgroup `{D | D.h = 1}` and isomorphism `R⟦X⟧ˣ ≃* appellSubgroup R`.
- `RiordanArray.lagrangeSubgroup`, `RiordanArray.lagrangeMulEquiv`: the Lagrange (associated) subgroup `{D | D.d = 1}` and isomorphism `(TauCeti.FormalCoordinate R)ᵐᵒᵖ ≃* lagrangeSubgroup R`.
- `RiordanArray.bellSubgroup`, `RiordanArray.bellMulEquiv`: the Bell (renewal) subgroup `{D | D.h.toPowerSeries = X * D.d}` and isomorphism `(TauCeti.FormalCoordinate R)ᵐᵒᵖ ≃* bellSubgroup R`.
- `RiordanArray.hittingTimeSubgroup`, `RiordanArray.hittingTimeMulEquiv`: the hitting-time subgroup `{D | D.d * D.h.toPowerSeries = X * d⁄dX D.h.toPowerSeries}` and isomorphism onto it.
- `RiordanArray.derivativeSubgroup`, `RiordanArray.derivativeMulEquiv`: the derivative subgroup `{D | D.d = d⁄dX D.h.toPowerSeries}` and isomorphism onto it.
- `RiordanArray.checkerboardSubgroup`, `RiordanArray.checkerboardSubgroup_eq_centralizer_negX`, `RiordanArray.mem_checkerboardSubgroup_iff_coeff`, `RiordanArray.mem_checkerboardSubgroup_iff_entry`: the checkerboard subgroup, its centralizer identity with `(1, -X)`, and its parity characterization when `IsRegular (2 : R)`.
- `RiordanArray.doubleAppellSubgroup`, `RiordanArray.normalizedSubgroup`: the double Appell subgroup `{D | D.h = 1 ∨ D.h = homothety (-1)}` and the normalized subgroup `{D | constantCoeff D.d = 1}`.
- `RiordanArray.pascalArray`, `RiordanArray.entry_pascalArray`, `RiordanArray.allOnesArray`, `RiordanArray.derivativePascalArray`, `RiordanArray.evenCheckerboardArray`: concrete nontrivial witnesses over `ℤ` separating the subgroups.

**Sources**: [Shapiro, Sprugnoli, Barry et al. 2022](https://doi.org/10.1007/978-3-030-94151-2), *The Riordan Group and Applications*; [Wilf 1990](https://doi.org/10.1016/c2013-0-11714-x), *Generatingfunctionology*; [Shapiro, Getu, Woan & Woodson 1991](https://doi.org/10.1016/0166-218x(91)90088-e), *The Riordan group*; [Jean-Louis & Nkwanta 2012](https://doi.org/10.1016/j.laa.2012.10.027), *Some algebraic structure of the Riordan group*; [Rogers 1978](https://doi.org/10.1016/0012-365x(78)90063-8), *Pascal triangles, Catalan numbers and renewal arrays*


