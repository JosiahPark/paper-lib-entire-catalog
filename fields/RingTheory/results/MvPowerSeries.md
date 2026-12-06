# Mv Power Series

Area `PaperLib.RingTheory.MvPowerSeries` of DeepMind's PaperLib: 21 modules, 1,066 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineLagrangeInversion` | 20 | Affine-Linear Multivariate Lagrange Inversion |
| `Binomial` | 41 | Characteristic-Free Multivariate Binomial Power Series and Discrete Infinite Summability |
| `ContinuedFraction` | 66 | Formal Generalized Continued Fractions in Multivariate Power Series Rings |
| `CoordAuto` | 117 | Formal Coordinate Automorphism Group and Total-Degree Truncation Calculus |
| `DFinite` | 46 | Multivariate D-Finite Formal Power Series |
| `Derivation` | 38 | Formal Derivations, the Multivariate Euler Operator, and the Formal Poincaré Lemma |
| `DifferentialOperator` | 54 | Differential Operators and Hasse PBW Basis on Formal Power Series |
| `ExpLog` | 63 | Algebraic Formal Taylor Expansion and Multivariate Exponential-Logarithm Calculus |
| `Flatness` | 18 | Flatness, Adic Completeness, and Product-Tensor Injectivity for Power Series |
| `FormalVectorField` | 71 | Multivariate Formal Vector Fields and Formal Singular Foliations |
| `HilbertSeries` | 27 | Multigraded Hilbert–Serre Theorem and Monoid-Module Hilbert Series |
| `Ideal` | 46 | Jacobson Radical, Extended Ideals, Nilradicals, and Flatness for Multivariate Power Series |
| `InverseFunction` | 63 | Multivariate Formal Inverse and Implicit Function Theorems |
| `JetGroup` | 79 | Congruence Subgroups, Finite-Order Jet Groups, and Abelian Quotients |
| `Module` | 96 | Module-Valued Multivariate Power Series, Convolution Action, and Pair Substitution |
| `ProperTransform` | 57 | Coordinate Blowups and Proper Transforms for Multivariate Power Series |
| `Rational` | 48 | Rational Multivariate Formal Power Series |
| `RowDifferentialLagrange` | 12 | Row-Differential Operators and Normalized Lagrange Determinant Formula |
| `SquareFreeMonomial` | 29 | Square-Free Monomial Ideals in Multivariate Formal Power Series Rings |
| `WeylDifferentialOperator` | 42 | Partial-Derivative PBW Basis and Simplicity of Formal Differential Operators |
| `ZariskiDensity` | 33 | Zariski Density for Multivariate Power Series and Reduced Integral Extensions |

### Affine-Linear Multivariate Lagrange Inversion

`PaperLib.RingTheory.MvPowerSeries.AffineLagrangeInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/AffineLagrangeInversion.lean) · 20 public theorems · 16 definitions · 1,218 lines

This module formalizes Laurent constant-term extraction, multivariate polynomial embeddings into Laurent polynomials, and the affine-linear multivariate Lagrange inversion theorem for formal power series over `AddMonoidAlgebra R (Fin m → ℤ)`.

**Main declarations**

- `MvPowerSeries.laurentConstCoeff`: `R`-linear constant-term extraction `[z^0]` on `AddMonoidAlgebra R (Fin m → ℤ)`.
- `MvPowerSeries.mvSeriesLaurentConstCoeff`, `MvPowerSeries.powerSeriesLaurentConstCoeff`: coefficientwise Laurent constant-term extraction on multivariate and univariate formal power series.
- `MvPowerSeries.mvPolyToLaurent`: canonical `R`-algebra embedding of `MvPolynomial (Fin m) R` into `AddMonoidAlgebra R (Fin m → ℤ)`.
- `MvPowerSeries.laurentLift`: coefficientwise inclusion of `MvPowerSeries τ R` into `MvPowerSeries τ (AddMonoidAlgebra R (Fin m → ℤ))`.
- `MvPowerSeries.rowRatio`, `MvPowerSeries.isUnit_one_sub_rowRatio`, `MvPowerSeries.isUnit_det_one_sub`: row ratios and invertibility criteria for `1 - U` and `1 - rowRatio U v i`.
- `MvPowerSeries.affineLagrangeInversion`: for a matrix `U` and vector `v` of formal power series with zero constant coefficients, every monomial in the unique solution `y = (1 - U)⁻¹ *ᵥ v` of `y = U *ᵥ y + v` equals the Laurent constant term `[z^0]` of `z^a * det(1 - U) * ∏ i, (1 - rowRatio U v i)⁻¹`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves invertibility of `1 - rowRatio` and its Jacobian determinant together with the affine multivariable Lagrange inversion identity. (3 declarations; Gessel 1987; Gessel 2016; Stanley 1999)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Gessel 1987](https://doi.org/10.1016/0097-3165(87)90013-6), *A combinatorial proof of the multivariable Lagrange inversion formula*; [Gessel 2016](https://doi.org/10.1016/j.jcta.2016.06.018), *Lagrange inversion*


### Characteristic-Free Multivariate Binomial Power Series and Discrete Infinite Summability

`PaperLib.RingTheory.MvPowerSeries.Binomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/Binomial.lean) · 41 public theorems · 2 definitions · 768 lines

This module develops the characteristic-free formal binomial power series `(1 + f) ^ r` for multivariate formal power series `f : MvPowerSeries σ A` over an `R`-algebra `A`, where `R` is a commutative binomial ring (`BinomialRing R`, in particular `R = ℤ` for any commutative ring `A` with zero `ℚ`-algebra requirement), together with its canonical principal unit lift, `zpow` characterization, algebraic coefficient formulas, naturality, agreement with `formalBinom` over `ℚ`-algebras, and infinite series / double-series convergence in `WithPiTopology`:

1. **Characteristic-free formal binomial series (`MvPowerSeries.binomialPow`)**: defined over any commutative binomial ring `R`, commutative `R`-algebra `A`, and arbitrary variable index set `σ` by substituting `f` into `PowerSeries.binomialSeries A r`. Satisfies the addition-to-product law `binomialPow (r + s) f = binomialPow r f * binomialPow s f`, natural-power law `binomialPow (n : R) f = (1 + f) ^ n`, explicit coefficient expansions (`coeff_binomialPow`, `coeff_binomialPow_eq_sum_range`), formal substitution and homomorphism naturality (`subst_binomialPow`, `map_binomialPow`, `map_int_binomialPow`), and exact agreement `binomialPow r f = formalBinom (algebraMap R A r) f` over commutative `ℚ`-algebras (with same-ring corollary `binomialPow_eq_formalBinom_self`).
2. **Canonical principal unit lift and integer-power bridge (`MvPowerSeries.binomialUnit`, `MvPowerSeries.coe_zpow_eq_binomialPow`)**: for `constantCoeff f = 0`, `binomialPow r f` and `binomialPow (-r) f` assemble into an explicit principal unit `binomialUnit r hf`, and every unit `u : (MvPowerSeries σ A)ˣ` with `(u : MvPowerSeries σ A) = 1 + f` satisfies `((u ^ m : (MvPowerSeries σ A)ˣ) : MvPowerSeries σ A) = binomialPow m f` for all `m : ℤ`.
3. **Discrete `WithPiTopology` infinite series and double-series summability (`MvPowerSeries.WithPiTopology.hasSum_binomialPow`, `MvPowerSeries.WithPiTopology.tsum_binomialPow`, `MvPowerSeries.WithPiTopology.summable_iff_finite_support_coeff`, `MvPowerSeries.WithPiTopology.hasSum_iff_finsum_coeff`, `MvPowerSeries.WithPiTopology.hasSum_sigma_of_finite_coeff_support`, `MvPowerSeries.WithPiTopology.hasSum_prod_of_summable`)**: topological series expansion `∑' m : ℕ, Ring.choose r m • f ^ m = binomialPow r f` for `constantCoeff f = 0`, finite-support characterization of `Summable` and `HasSum` over discrete cancellative coefficient semirings (in particular over any discrete ring, such as `ℤ` or `ℕ`), and Fubini reassembly of sigma- and product-indexed double series under coefficientwise finite support.
4. **Concrete `ℤ`-coefficient witnesses**: non-polynomiality of `binomialPow (-1 : ℤ) (X 0)` in `MvPowerSeries (Fin 2) ℤ`, inverse relation for `1 + X 0 + X 1`, and explicit degree-`3` negative-binomial coefficient computation `-12`.

**Main declarations**

- `PowerSeries.binomialSeries_one`: `(1 + X) ^ (1 : R) = 1 + X` as a formal binomial power series over any commutative binomial ring `R`.
- `MvPowerSeries.binomialPow`: characteristic-free formal binomial power series `(1 + f) ^ r` in `MvPowerSeries σ A`.
- `MvPowerSeries.binomialPow_add_of_isNilpotent`, `MvPowerSeries.binomialPow_add`, `MvPowerSeries.binomialPow_natCast_of_isNilpotent`, `MvPowerSeries.binomialPow_natCast`: exponent-addition and natural-number power laws for `binomialPow`.
- `MvPowerSeries.binomialUnit`, `MvPowerSeries.coe_zpow_eq_binomialPow`: canonical lift of `binomialPow r f` to `(MvPowerSeries σ A)ˣ` (lying in `principalUnitSubgroup σ A`) and identification of unit integer powers `(1 + f) ^ m` (`m : ℤ`) with `binomialPow m f`.
- `MvPowerSeries.coeff_binomialPow`, `MvPowerSeries.coeff_binomialPow_eq_sum_range`, `MvPowerSeries.subst_binomialPow`, `MvPowerSeries.map_binomialPow`, `MvPowerSeries.map_int_binomialPow`, `MvPowerSeries.binomialPow_eq_formalBinom`, `MvPowerSeries.binomialPow_eq_formalBinom_self`: coefficient formulas, substitution and ring-homomorphism naturality, and compatibility with `formalBinom`.
- `MvPowerSeries.WithPiTopology.summable_iff_finite_support_coeff`, `MvPowerSeries.WithPiTopology.hasSum_iff_finsum_coeff`, `MvPowerSeries.WithPiTopology.hasSum_binomialPow`, `MvPowerSeries.WithPiTopology.tsum_binomialPow`, `MvPowerSeries.WithPiTopology.hasSum_sigma_of_finite_coeff_support`, `MvPowerSeries.WithPiTopology.hasSum_prod_of_summable`: discrete `WithPiTopology` summability criteria, infinite binomial series expansion, and double-series flattening theorems.
- `MvPowerSeries.binomialPow_neg_one_X0_add_X1_mul`, `MvPowerSeries.coeff_binomialPow_neg_two_X0_add_X1`, `MvPowerSeries.binomialPow_neg_one_X0_notMem_range_coe`: concrete `ℤ`-coefficient witnesses on `MvPowerSeries (Fin 2) ℤ`.

**Literature-linked results**

- *theorem, exact match* — Proves exponent additivity, invertibility, coefficient formulas, substitution compatibility, agreement with `exp(α log(1+f))`, and coefficientwise summability of formal binomial powers. (8 declarations; Bourbaki 2003; Stanley 1997)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Formal Generalized Continued Fractions in Multivariate Power Series Rings

`PaperLib.RingTheory.MvPowerSeries.ContinuedFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/ContinuedFraction.lean) · 66 public theorems · 1 definitions · 1,214 lines

This module develops formal generalized continued fractions $$a_0 + \frac{b_0}{a_1 + \frac{b_1}{a_2 + \cdots}}$$ in multivariate formal power series rings `MvPowerSeries σ A` over arbitrary index types `σ` and commutative rings `A` (and commutative semirings where appropriate), reusing the general tail, convergent, and continuant API (`PowerSeries.cfTail`, `PowerSeries.cfConv`, `PowerSeries.cfNum`, `PowerSeries.cfDen`, `PowerSeries.cfNumInt`, `PowerSeries.cfDenInt`) from `PaperLib.RingTheory.PowerSeries.ContinuedFraction`.

**Main declarations**

- `MvPowerSeries.isUnit_cfTail`, `MvPowerSeries.isUnit_cfConv`, `MvPowerSeries.isUnit_cfNum`, `MvPowerSeries.isUnit_cfDen`, `MvPowerSeries.isUnit_tail_cfNumInt_add`, `MvPowerSeries.isUnit_tail_cfDenInt_add`, `MvPowerSeries.isUnit_tail_cfNum_add`, `MvPowerSeries.isUnit_tail_cfDen_add`: unit preservation in `MvPowerSeries σ A`.
- `MvPowerSeries.cfTail_eq_mul_inv`, `MvPowerSeries.cfTail_succ_succ_eq_mul_inv`, `MvPowerSeries.cfConv_eq_cfNum_mul_inv_cfDen`, `MvPowerSeries.cfConv_succ_sub_cfConv`: continuant quotient formulas and Euler--Wallis convergent differences.
- `MvPowerSeries.le_weightedOrder_cfTail_sub_of_le_weightedOrder`, `MvPowerSeries.le_weightedOrder_cfTail_sub`, `MvPowerSeries.coeff_cfTail_eq_of_lt_weight`, `MvPowerSeries.le_weightedOrder_cfConv_sub`, `MvPowerSeries.coeff_cfConv_eq_of_lt_weight`, `MvPowerSeries.le_order_cfTail_sub_of_le_order`, `MvPowerSeries.le_order_cfTail_sub`, `MvPowerSeries.coeff_cfTail_eq_of_lt_degree`, `MvPowerSeries.le_order_cfConv_sub`, `MvPowerSeries.coeff_cfConv_eq_of_lt_degree`: weighted-order and total-order stabilization.
- `MvPowerSeries.cfLimit`, `MvPowerSeries.cfLimit_def`, `MvPowerSeries.coeff_cfLimit`, `MvPowerSeries.constantCoeff_cfLimit`, `MvPowerSeries.isUnit_cfLimit`, `MvPowerSeries.le_weightedOrder_cfLimit_sub_cfConv`, `MvPowerSeries.le_order_cfLimit_sub_cfConv`, `MvPowerSeries.coeff_cfLimit_eq_coeff_cfConv`, `MvPowerSeries.le_weightedOrder_cfLimit_sub_cfTail`, `MvPowerSeries.le_order_cfLimit_sub_cfTail`, `MvPowerSeries.coeff_cfLimit_eq_coeff_cfTail`: multivariate formal continued-fraction limit and order-`r` approximation.
- `MvPowerSeries.cfLimit_eq_add_mul_inv`, `MvPowerSeries.cfLimit_eq_cfTail_cfLimit_shift`, `MvPowerSeries.eq_cfLimit_of_shift`, `MvPowerSeries.eq_cfLimit_shift_of_shift`, `MvPowerSeries.cfLimit_unique`, `MvPowerSeries.eq_cfLimit_const_of_eq_add_mul_inv`: shift equation and tail-sequence uniqueness.
- `MvPowerSeries.map_cfTail`, `MvPowerSeries.map_cfConv`, `MvPowerSeries.map_cfLimit`, `MvPowerSeries.rename_cfTail`, `MvPowerSeries.rename_cfConv`, `MvPowerSeries.rename_cfLimit`, `MvPowerSeries.subst_cfTail`, `MvPowerSeries.subst_cfConv`, `MvPowerSeries.subst_cfLimit`, `MvPowerSeries.toMvPowerSeries_cfTail`, `MvPowerSeries.toMvPowerSeries_cfConv`, `MvPowerSeries.toMvPowerSeries_cfLimit`: functoriality and univariate embedding bridge.

**Literature-linked results**

- *theorem, exact match* — Proves numerator-denominator representations of convergents, weighted-order stabilization, fixed-point uniqueness, substitution naturality of `cfLimit`, and an oscillation sharpness witness. (9 declarations; Flajolet 1980; Stanley 1999; Balser 2000)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Salomaa & Soittola 1978](https://doi.org/10.1007/978-1-4612-6264-0), *Automata-Theoretic Aspects of Formal Power Series*; [Balser 2000](https://doi.org/10.1007/b97608), *Formal Power Series and Linear Systems of Meromorphic Ordinary Differential Equations*; [Flajolet 1980](https://doi.org/10.1016/0012-365x(80)90050-3), *Combinatorial aspects of continued fractions*


### Formal Coordinate Automorphism Group and Total-Degree Truncation Calculus

`PaperLib.RingTheory.MvPowerSeries.CoordAuto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/CoordAuto.lean) · 117 public theorems · 10 definitions · 1,360 lines

Building on `PaperLib.RingTheory.MvPowerSeries.InverseFunction`, this module formalizes the group structure on multivariate formal coordinate automorphisms `MvPowerSeries.CoordAuto σ R` over a commutative ring `R`, its canonical homomorphisms to `GL σ R`, `R`-algebra automorphisms of `MvPowerSeries σ R`, and base-change rings, together with the total-degree truncation calculus and sharpness counterexamples.

**Main declarations**

- `MvPowerSeries.substComp_linearFamily_left`, `MvPowerSeries.isFormalCoordAuto_linearFamily`, `MvPowerSeries.formalCoordInv_linearFamily`, `MvPowerSeries.IsFormalCoordAuto.formalCoordInv`, `MvPowerSeries.formalCoordInv_formalCoordInv`, `MvPowerSeries.formalCoordInv_substComp`: raw-family algebraic laws for linear preconditioning and compositional inversion.
- `MvPowerSeries.CoordAuto`, `MvPowerSeries.CoordAuto.instGroup`: the bundled group of formal coordinate automorphisms under `substComp`, `X`, and compositional inversion (`[Finite σ]`).
- `MvPowerSeries.CoordAuto.jacobianHom`, `MvPowerSeries.CoordAuto.linearSection`: split surjective Jacobian homomorphism into `Matrix.GeneralLinearGroup σ R` and its linear section.
- `MvPowerSeries.CoordAuto.substAlgEquiv`, `MvPowerSeries.CoordAuto.algEquivHom`: contravariant substitution `R`-algebra equivalence and covariant injective group homomorphism.
- `MvPowerSeries.map_substComp`, `MvPowerSeries.CoordAuto.baseChangeHom`: functorial coefficientwise base change along ring homomorphisms `R →+* S` compatible with `jacobianHom`.
- `MvPowerSeries.truncTotalFamily`, `MvPowerSeries.homogCompFamily`, `MvPowerSeries.constFamily`: total-degree truncation `φ_{\le m}`, degree-`d` homogeneous part `φ_{[d]}`, and constant part.
- `MvPowerSeries.truncTotalFamily_eq_iff_le_order`, `MvPowerSeries.add_substComp`, `MvPowerSeries.isHomogeneous_one_substComp_add`, `MvPowerSeries.truncTotalFamily_homogCompFamily_substComp`, `MvPowerSeries.truncTotalFamily_substComp_eq_sum`, `MvPowerSeries.truncTotalFamily_substComp_eq_truncTotalFamily`, `MvPowerSeries.truncTotalFamily_substComp_succ`, `MvPowerSeries.homogCompFamily_succ_substComp`, `MvPowerSeries.truncTotalFamily_eq_truncTotalFamily_formalCoordInv`, `MvPowerSeries.truncTotalFamily_substComp_symm`, `MvPowerSeries.homogCompFamily_succ_substComp_comm`: truncation calculus and uniqueness.
- `MvPowerSeries.cutoff_sharpness_zero`, `MvPowerSeries.cutoff_sharpness_nonconstant`: sharpness witnesses at `k = 0` over nontrivial rings and for nilpotent constant terms.

**Literature-linked results**

- *theorem, broader than source* — Proves the split exact sequence via `jacobianHom` and `linearSection`, faithfulness of `algEquivHom`, compatibility of composition with total-degree truncation, and leading-term commutativity. (8 declarations; Bourbaki 2003; Brent & Kung 1978; Buchstaber & Shokurov 1978)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Brent & Kung 1978](https://doi.org/10.1145/322092.322099), *Fast Algorithms for Manipulating Formal Power Series*; [Buchstaber & Shokurov 1978](https://doi.org/10.1007/bf01681427), *The Landweber–Novikov algebra and formal vector fields on the line*


### Multivariate D-Finite Formal Power Series

`PaperLib.RingTheory.MvPowerSeries.DFinite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/DFinite.lean) · 46 public theorems · 4 definitions · 1,236 lines

This module develops the theory of multivariate D-finite (holonomic) formal power series `f : MvPowerSeries σ K` over a field extension `k → K`, reusing `MvPowerSeries.iteratedPderiv` from `PaperLib.RingTheory.RegularLocalRing.Valabrega` and bridging to univariate D-finiteness (`PowerSeries.IsDFinite`) for `[Unique σ]`.

**Main declarations**

- `MvPowerSeries.polyMap`, `MvPowerSeries.polyMap_def`, `MvPowerSeries.polyMap_apply`, `MvPowerSeries.polyMap_eq_algebraMap`, `MvPowerSeries.polyMap_mul_eq_smul`, `MvPowerSeries.polyMap_injective`, `MvPowerSeries.pderiv_polyMap`, `MvPowerSeries.pderiv_smul_poly`: canonical polynomial inclusion `MvPolynomial σ k →+* MvPowerSeries σ K` and its partial-derivative Leibniz rule.
- `MvPowerSeries.pderiv_iteratedPderiv`, `MvPowerSeries.iteratedPderiv_pderiv`, `MvPowerSeries.iteratedPderiv_neg`: helper identities for `MvPowerSeries.iteratedPderiv`.
- `MvPowerSeries.IsDFinite`, `MvPowerSeries.isDFinite_def`: multivariate D-finiteness over `k`.
- `MvPowerSeries.fractionRingMap`, `MvPowerSeries.fractionRingMap_algebraMap`, `MvPowerSeries.isDFinite_iff_finite_span_fractionRing`: fraction-field characterization over `FractionRing (MvPolynomial σ k)`.
- `MvPowerSeries.IsDFinite.exists_pde`, `MvPowerSeries.isDFinite_iff_forall_exists_pde`, `MvPowerSeries.isDFinite_iff_forall_exists_pos_order_pde`: coordinate partial differential equation characterization over `[Finite σ]`.
- `MvPowerSeries.isDFinite_mvPolynomial`, `MvPowerSeries.isDFinite_polyMap`, `MvPowerSeries.isDFinite_zero`, `MvPowerSeries.isDFinite_one`, `MvPowerSeries.isDFinite_C`, `MvPowerSeries.isDFinite_X`, `MvPowerSeries.isDFinite_monomial`, `MvPowerSeries.isDFinite_of_mul_eq_polyMap`, `MvPowerSeries.isDFinite_of_isRational`: polynomial and rational examples.
- `MvPowerSeries.IsDFinite.pderiv`, `MvPowerSeries.IsDFinite.iteratedPderiv`, `MvPowerSeries.IsDFinite.add`, `MvPowerSeries.IsDFinite.neg`, `MvPowerSeries.IsDFinite.sub`, `MvPowerSeries.IsDFinite.smul`, `MvPowerSeries.IsDFinite.smul_mvPolynomial`, `MvPowerSeries.IsDFinite.mul`, `MvPowerSeries.IsDFinite.pow`, `MvPowerSeries.isDFinite_sum`, `MvPowerSeries.isDFinite_prod`, `MvPowerSeries.IsDFinite.tower_top`: closure under partial derivatives, ring operations, scalars, and base-field extensions.
- `MvPowerSeries.uniqueAlgEquiv_pderiv`, `MvPowerSeries.uniqueAlgEquiv_iterate_pderiv`, `MvPowerSeries.uniqueAlgEquiv_smul_poly`, `MvPowerSeries.isDFinite_uniqueAlgEquiv_iff`: univariate equivalence for `[Unique σ]`.
- `MvPowerSeries.isDFinite_geomMonomial`, `MvPowerSeries.isDFinite_geomMonomial_fin2_diag`, `MvPowerSeries.superExpMvSeries`, `MvPowerSeries.superExpMvSeries_def`, `MvPowerSeries.coeff_superExpMvSeries`, `MvPowerSeries.not_isDFinite_superExpMvSeries`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence between finite-dimensional derivative span and linear PDE annihilation in each variable, closure of D-finite series under algebra operations and differentiation, rationality inclusion, and non-D-finiteness of `superExpMvSeries`. (9 declarations; Stanley 1980; Lipshitz 1988; Lipshitz 1989)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Stanley 1980](https://doi.org/10.1016/s0195-6698(80)80051-5), *Differentiably Finite Power Series*; [Lipshitz 1988](https://doi.org/10.1016/0021-8693(88)90166-4), *The diagonal of a D-finite power series is D-finite*; [Lipshitz 1989](https://doi.org/10.1016/0021-8693(89)90222-6), *D-finite power series*


### Formal Derivations, the Multivariate Euler Operator, and the Formal Poincaré Lemma

`PaperLib.RingTheory.MvPowerSeries.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/Derivation.lean) · 38 public theorems · 7 definitions · 794 lines

Let `R` be a commutative ring or semiring and `σ` an index set of commuting formal variables for the multivariate formal power series algebra `MvPowerSeries σ R`. Unlike the polynomial ring `MvPolynomial σ R`, `MvPowerSeries σ R` is not generated as an `R`-algebra by the indeterminates `(X i)_{i ∈ σ}` once `R` is nontrivial and `σ` is nonempty. Nevertheless, when `σ` is finite and the target `MvPowerSeries σ R`-module `M` is Hausdorff for the topology generated by `MvPowerSeries.varsIdeal σ R`, total-degree polynomial truncation (`MvPowerSeries.truncTotal`) and the Leibniz ideal-power bound (`Derivation.apply_mem_pow_smul_top_of_mem_pow_succ`) force every `R`-derivation `D : Derivation R (MvPowerSeries σ R) M` to be uniquely determined by `(D (X i))_i`, without imposing any topological continuity assumption on `D` in advance.

**Main declarations**

- `MvPowerSeries.varsIdeal`, `MvPowerSeries.X_mem_varsIdeal`, `MvPowerSeries.coeff_eq_zero_of_mem_varsIdeal_pow`: the ideal of variables `(X i : i ∈ σ)` and vanishing of coefficients of total degree `< n` on its `n`-th power.
- `MvPowerSeries.mkDerivation`, `MvPowerSeries.mkDerivation_apply`, `MvPowerSeries.mkDerivation_X`: the `MvPowerSeries σ R`-linear map `(σ → M) →ₗ Derivation` sending `m` to `f ↦ ∑ i, pderiv i f • m i`.
- `MvPowerSeries.eulerDerivation`, `MvPowerSeries.coeff_eulerDerivation`, `MvPowerSeries.eulerDerivation_X`, `MvPowerSeries.eulerDerivation_C`, `MvPowerSeries.eulerDerivation_monomial`: the multivariate Euler derivation multiplying each `d`-th coefficient by `d.degree`, over any commutative semiring `R` and arbitrary `σ`.
- `MvPowerSeries.IsClosedOneForm`, `MvPowerSeries.radialPrimitive`, `MvPowerSeries.coeff_radialPrimitive`, `MvPowerSeries.constantCoeff_radialPrimitive`: curl-free formal `1`-forms (`∂_j g_i = ∂_i g_j`) and the radial formal primitive `Π(g)` over `ℚ`-algebras.
- `MvPowerSeries.derivation_coe_mvPolynomial`, `MvPowerSeries.sub_truncTotal_mem_varsIdeal_pow`, `MvPowerSeries.derivation_apply_sub_sum_pderiv_smul_mem`: the polynomial chain rule, total-degree truncation remainder in `varsIdeal σ R ^ n`, and adic approximation of arbitrary derivations.
- `MvPowerSeries.derivation_apply_eq_sum_pderiv_smul`, `MvPowerSeries.derivation_ext`, `MvPowerSeries.mkDerivationEquiv`, `MvPowerSeries.isHausdorff_varsIdeal_self`, `MvPowerSeries.pderivBasis`: classification of derivations into `varsIdeal`-adically Hausdorff modules and the free `MvPowerSeries σ R`-basis `(pderiv i)_{i ∈ σ}` of self-derivations.
- `MvPowerSeries.eulerDerivation_eq_sum_X_smul_pderiv`, `MvPowerSeries.eulerDerivation_of_isHomogeneous`, `MvPowerSeries.eulerDerivation_eq_nsmul_iff_isHomogeneous`: coordinate expansion `E = ∑ i, X i ∂_i` and characterization of homogeneous series of degree `p` as `p`-eigenvectors of `E`.
- `MvPowerSeries.pderiv_eulerDerivation`, `MvPowerSeries.eulerDerivation_radialPrimitive`, `MvPowerSeries.pderiv_radialPrimitive_of_isClosedOneForm`, `MvPowerSeries.isClosedOneForm_tfae`, `MvPowerSeries.existsUnique_constantCoeff_eq_zero_and_pderiv_eq`: the formal Poincaré lemma for `1`-forms over commutative `ℚ`-algebras, with positive and negative witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proves the partial-derivative expansion and free-module basis for derivations on `MvPowerSeries`, Euler's homogeneity characterization, and the formal Poincaré lemma via radial integration. (7 declarations; Matsumura 1987; Eisenbud 1995; Bourbaki 2003)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*


### Differential Operators and Hasse PBW Basis on Formal Power Series

`PaperLib.RingTheory.MvPowerSeries.DifferentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/DifferentialOperator.lean) · 54 public theorems · 10 definitions · 803 lines

Let `R` be a commutative ring and `A` a commutative `R`-algebra. Inside `Module.End R A`, we study `DifferentialOperator.derivationMulSubalgebra R A` (generated by left multiplications and `R`-derivations) alongside `DifferentialOperator.endSubalgebra R A`, together with the canonical embeddings `lsmulAlgHom` / `lsmulEndSubalgebraAlgHom` and compatible left module structures. For `A = MvPowerSeries σ R` on finite `σ`, we prove Grothendieck's characteristic-free Hasse PBW theorem (`hasseDiffOp`, `mem_differentialOperators_iff_exists_hasseDiffOp`, `hasseDiffOpEquiv`).

**Main declarations**

- `DifferentialOperator.derivationMulSubalgebra`, `DifferentialOperator.lsmulAlgHom`, `DifferentialOperator.lsmulEndSubalgebraAlgHom`, `DifferentialOperator.IsCompatibleModule`, `DifferentialOperator.IsCompatibleEndModule`, `DifferentialOperator.restrictModule`, `DifferentialOperator.restrictEndModule`.
- `MvPowerSeries.smulCommutator_X_hasseDeriv`, `MvPowerSeries.iterSmulCommutatorX`, `MvPowerSeries.hasseDeriv_mem_differentialOperators`, `MvPowerSeries.hasseDiffOp`, `MvPowerSeries.hasseDiffOp_injective`, `MvPowerSeries.mem_differentialOperators_zero_of_forall_smulCommutator_X_eq_zero`, `MvPowerSeries.existsUnique_hasseDiffOp_of_mem_differentialOperators`, `MvPowerSeries.mem_differentialOperators_iff_exists_hasseDiffOp`, `MvPowerSeries.hasseDiffOpEquiv`.

**Literature-linked results**

- *theorem, exact match* — Proves that Grothendieck differential operators on `MvPowerSeries` in arbitrary characteristic are uniquely represented as finite linear combinations of Hasse–Schmidt divided-power derivatives. (7 declarations; Smith & Van Den Bergh 1997; Narváez Macarro 2009; Björk 1979)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Smith & Van Den Bergh 1997](https://doi.org/10.1112/s0024611597000257), *Simplicity of Rings of Differential Operators in Prime Characteristic*; [Narváez Macarro 2009](https://doi.org/10.5802/aif.2513), *Hasse–Schmidt derivations, divided powers and differential smoothness*


### Algebraic Formal Taylor Expansion and Multivariate Exponential-Logarithm Calculus

`PaperLib.RingTheory.MvPowerSeries.ExpLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/ExpLog.lean) · 63 public theorems · 6 definitions · 799 lines

This module develops the characteristic-free formal Taylor expansion of multivariate formal power series via Hasse derivatives over arbitrary commutative rings and arbitrary variable index types, followed by the multivariate formal exponential, logarithm, principal unit isomorphism, coordinate partial differential equations, and formal binomial power calculus over commutative `ℚ`-algebras:

1. **Characteristic-free formal Taylor expansion (`MvPowerSeries.taylorSubst`, `MvPowerSeries.hasSubst_taylorSubst`, `MvPowerSeries.coeff_subst_taylorSubst`, `MvPowerSeries.coeff_sumAlgEquiv_subst_taylorSubst`)**: over any commutative ring `R` and any (not necessarily finite) index set `σ`, the diagonal-translation family `taylorSubst σ R : i ↦ X (Sum.inl i) + X (Sum.inr i)` in `MvPowerSeries (σ ⊕ σ) R` satisfies `MvPowerSeries.HasSubst` unconditionally and expands every `f : MvPowerSeries σ R` as `coeff (a.sumElim b) (subst (taylorSubst σ R) f) = coeff a (hasseDeriv b f)`, equivalently identifying the `b`-th outer coefficient under `MvPowerSeries.sumAlgEquiv` with `hasseDeriv b f`.
2. **Multivariate formal exponential, logarithm, principal units, and formal binomial series (`MvPowerSeries.formalExp`, `MvPowerSeries.formalLog`, `MvPowerSeries.principalUnitSubgroup`, `MvPowerSeries.formalBinom`)**: defined over any commutative `ℚ`-algebra `A` and any index type `σ` via univariate `PowerSeries.subst` into `PowerSeries.exp A` and `PowerSeries.log A`, together with the multiplicative subgroup `principalUnitSubgroup σ A ≤ (MvPowerSeries σ A)ˣ` of units with constant coefficient `1` (bridged to `TauCeti`'s `Ideal.principalUnitGroup`) and the formal binomial series `(1 + f) ^ a := formalExp (a • formalLog (1 + f))`.
3. **Mutual inverses, group isomorphism, differential equations, and formal binomial laws (`MvPowerSeries.formalLog_formalExp`, `MvPowerSeries.formalExp_formalLog`, `MvPowerSeries.formalExp_add`, `MvPowerSeries.formalLog_mul`, `MvPowerSeries.formalExpMulEquiv`, `MvPowerSeries.pderiv_formalExp`, `MvPowerSeries.mul_pderiv_formalLog`, `MvPowerSeries.formalBinom_add`, `MvPowerSeries.formalBinom_mul`, `MvPowerSeries.formalBinom_natCast`, `MvPowerSeries.one_add_mul_pderiv_formalBinom`)**: inverse identities and addition-to-multiplication functional equations (both for nilpotent perturbations and in `@[simp]` constant-free / principal-unit normal form), the canonical group isomorphism `Multiplicative (RingHom.ker constantCoeff) ≃* principalUnitSubgroup σ A`, coordinate partial differential identities via `PowerSeries.pderiv_subst`, algebraic laws of `formalBinom`, and nontrivial witnesses including the non-polynomial formal square root `(1 + X₀ + X₁) ^ (1 / 2)` in `MvPowerSeries (Fin 2) ℚ`.

**Main declarations**

- `MvPowerSeries.taylorSubst`: the diagonal-translation family `i ↦ X (Sum.inl i) + X (Sum.inr i)` in `MvPowerSeries (σ ⊕ σ) R`.
- `MvPowerSeries.hasSubst_taylorSubst`: unconditional substitutability of `taylorSubst σ R` for arbitrary index type `σ`.
- `MvPowerSeries.coeff_subst_taylorSubst`, `MvPowerSeries.coeff_subst_taylorSubst_eq_prod_choose_mul`, `MvPowerSeries.coeff_sumAlgEquiv_subst_taylorSubst`: formal Taylor coefficient formulas in terms of multivariate Hasse derivatives `MvPowerSeries.hasseDeriv`.
- `MvPowerSeries.formalExp`, `MvPowerSeries.formalLog`, `MvPowerSeries.formalBinom`: multivariate formal exponential, logarithm, and binomial power series over a commutative `ℚ`-algebra.
- `MvPowerSeries.principalUnitSubgroup`: the subgroup of `(MvPowerSeries σ A)ˣ` consisting of units with constant coefficient `1`.
- `MvPowerSeries.formalExpMulEquiv`: the canonical multiplicative group isomorphism between `Multiplicative (RingHom.ker constantCoeff)` and `principalUnitSubgroup σ A`.
- `MvPowerSeries.pderiv_formalExp`, `MvPowerSeries.mul_pderiv_formalLog`, `MvPowerSeries.one_add_mul_pderiv_formalBinom`: coordinate partial differential equations for the formal exponential, logarithm, and binomial power series.
- `MvPowerSeries.formalBinom_half_X_add_X_sq`, `MvPowerSeries.formalBinom_half_X_add_X_notMem_range_coe`: concrete witness exhibiting a genuine non-polynomial formal power series square root of `1 + X 0 + X 1` over `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Proves mutual inversion and homomorphic laws of `formalExp` and `formalLog`, their partial-derivative differential equations, Taylor-shift binomial coefficients, and identities for `formalBinom`. (10 declarations; Bourbaki 2003; Stanley 1999)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Flatness, Adic Completeness, and Product-Tensor Injectivity for Power Series

`PaperLib.RingTheory.MvPowerSeries.Flatness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/Flatness.lean) · 18 public theorems · 2 definitions · 893 lines

This module develops regularity of coordinate sequences, flatness of finite-variable multivariate formal power series extensions under arbitrary field extensions, cofinal adic completeness transfer, flatness of arbitrary products over Noetherian rings and of degree-wise finitely supported families, and injectivity of the canonical product-tensor map `Module.tensorPiMap` for `MvPowerSeries σ K` over `MvPowerSeries σ F`:

1. **Regular coordinate sequences and field-extension flatness**: every coordinate variable `MvPowerSeries.X i` is regular on `MvPowerSeries σ R` (`MvPowerSeries.isSMulRegular_X`), the finite list `List.ofFn (MvPowerSeries.X : Fin n → MvPowerSeries (Fin n) R)` is weakly regular (`MvPowerSeries.isWeaklyRegular_listOfFn_X`), and the local criterion for flatness along regular sequences implies `Module.Flat (MvPowerSeries σ F) (MvPowerSeries σ K)` for any field extension `K / F` and finite `σ` (`MvPowerSeries.flat_of_field_extension`).
2. **Ideal powers, homogeneous components, and adic completeness**: over finite `σ`, membership in `(X_i : i ∈ σ)^d` and `maximalIdeal (MvPowerSeries σ F)^d` is characterized by total-degree vanishing (`MvPowerSeries.mem_span_range_X_pow_iff`, `MvPowerSeries.mem_maximalIdeal_pow_iff_homogeneousComponent`), `MvPowerSeries σ F` is `maximalIdeal`-adically complete (`MvPowerSeries.isAdicComplete_maximalIdeal_of_field`), and `IsAdicComplete` transfers along cofinal ideals `I^k ≤ J ≤ I` (`IsAdicComplete.of_pow_le_of_le`).
3. **Products over Noetherian rings**: over any commutative Noetherian ring `R`, every direct product `Λ → R` is flat (`Module.Flat.pi_of_isNoetherianRing`) and satisfies injectivity of `Module.tensorPiMap (R := R) (Λ → R) Q` (`Module.tensorPiMap_injective_of_pi_of_isNoetherianRing`).
4. **Degree-wise finitely supported families and field-extension Mittag-Leffler injectivity**: families `(f_λ)_{λ ∈ Λ}` in `Λ → MvPowerSeries σ R` whose degree-`d` homogeneous components vanish for all but finitely many `λ` form an `MvPowerSeries σ R`-submodule `MvPowerSeries.degreeWiseFinSuppSubmodule Λ σ R`, which over `[Field F] [Finite σ]` coincides with `(∀ d, {λ | f λ ∉ 𝔪^d}.Finite)`. The quotient `(Λ → MvPowerSeries σ F) ⧸ degreeWiseFinSuppSubmodule Λ σ F` is flat (`MvPowerSeries.flat_quotient_degreeWiseFinSuppSubmodule`), whence `Module.tensorPiMap` is injective for `degreeWiseFinSuppSubmodule Λ σ F` (`MvPowerSeries.tensorPiMap_injective_degreeWiseFinSuppSubmodule`). Identifying `MvPowerSeries σ K` with `degreeWiseFinSuppSubmodule Λ σ F` via an `F`-basis of `K` (`MvPowerSeries.fieldExtensionLinearEquivDegreeWiseFinSupp`) establishes injectivity of `Module.tensorPiMap (R := MvPowerSeries σ F) (MvPowerSeries σ K) Q` for every field extension `K / F` (`MvPowerSeries.tensorPiMap_injective_of_field_extension`).

**Main declarations**

- `MvPowerSeries.isSMulRegular_X`, `MvPowerSeries.isWeaklyRegular_listOfFn_X`, `MvPowerSeries.flat_of_field_extension`
- `MvPowerSeries.mem_span_range_X_pow_iff`, `MvPowerSeries.mem_maximalIdeal_pow_iff_homogeneousComponent`, `MvPowerSeries.isAdicComplete_maximalIdeal_of_field`, `IsAdicComplete.of_pow_le_of_le`
- `Module.Flat.pi_of_isNoetherianRing`, `Module.tensorPiMap_injective_of_pi_of_isNoetherianRing`
- `MvPowerSeries.degreeWiseFinSuppSubmodule`, `MvPowerSeries.degreeWiseFinSuppSubmodule_def`, `MvPowerSeries.mem_degreeWiseFinSuppSubmodule_iff`, `MvPowerSeries.mem_degreeWiseFinSuppSubmodule_iff_maximalIdeal`, `MvPowerSeries.flat_quotient_degreeWiseFinSuppSubmodule`, `MvPowerSeries.tensorPiMap_injective_degreeWiseFinSuppSubmodule`, `MvPowerSeries.fieldExtensionLinearEquivDegreeWiseFinSupp`, `MvPowerSeries.fieldExtensionLinearEquivDegreeWiseFinSupp_def`, `MvPowerSeries.coeff_fieldExtensionLinearEquivDegreeWiseFinSupp_apply`, `MvPowerSeries.coeff_fieldExtensionLinearEquivDegreeWiseFinSupp_symm_apply`, `MvPowerSeries.tensorPiMap_injective_of_field_extension`

**Literature-linked results**

- *theorem, exact match* — Proves regularity of the coordinate sequence, adic completeness of `K[[X]]`, Chase's flatness theorem for products of flat modules over Noetherian rings, and flatness/tensor-product injectivity for field extensions of power series rings. (8 declarations; Chase 1960; Matsumura 1987; Bourbaki 1989)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Chase 1960](https://doi.org/10.1090/s0002-9947-1960-0120260-3), *Direct Products of Modules*


### Multivariate Formal Vector Fields and Formal Singular Foliations

`PaperLib.RingTheory.MvPowerSeries.FormalVectorField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/FormalVectorField.lean) · 71 public theorems · 25 definitions · 1,088 lines

This module develops the theory of multivariate formal vector fields over a commutative ring `R`, their vanishing-order filtration, the pushforward action of formal coordinate automorphisms `MvPowerSeries.CoordAuto σ R`, and formal singular foliations at the origin.

**Main declarations**

- `MvPowerSeries.FormalVectorField`: formal vector fields as `R`-derivations of `MvPowerSeries σ R`, with Leibniz bracket identities `MvPowerSeries.FormalVectorField.lie_smul_right` and `MvPowerSeries.FormalVectorField.lie_smul_left`.
- `MvPowerSeries.FormalVectorField.vanishingSubmodule`, `MvPowerSeries.FormalVectorField.vanishingLieSubalgebra`, `MvPowerSeries.FormalVectorField.vanishingLieIdeal`, `MvPowerSeries.FormalVectorField.linearPart`: vanishing-order filtration by `k : ℕ`, compatibility with the Lie bracket and powers of `MvPowerSeries.varsIdeal`, and the linear-part homomorphism with kernel equal to order-`2` vanishing vector fields.
- `MvPowerSeries.CoordAuto.pushforwardDeriv`: covariant `R`-Lie-algebra equivalence action of `MvPowerSeries.CoordAuto σ R` on `MvPowerSeries.FormalVectorField σ R`, preserving the vanishing-order filtration for every `k ≥ 1`.
- `MvPowerSeries.FormalSingularFoliation`: finitely generated involutive `MvPowerSeries σ R`- submodules of vector fields vanishing at the origin, together with their vanishing filtration, quadratic vanishing predicate `IsQuadraticallyVanishing`, infinitesimal symmetry Lie algebra `infSym`, outer symmetry quotient `outLieAlgebra`, symmetry group `symGroup`, and formal isomorphism relation `IsIsomorphic`.
- Canonical examples and positive/negative witnesses: `bot`, `allVanishing`, `ofPrincipal`, `concentricCircles`, and `spiral`.

**Literature-linked results**

- *theorem, broader than source* — Proves the Leibniz Lie-bracket formula, compatibility of the vanishing filtration under Lie brackets and pushforwards, kernel characterization of `linearPart`, and infinitesimal symmetry witnesses for concentric-circle foliations. (8 declarations; Goncharova 1973; Buchstaber & Shokurov 1978; Androulidakis & Skandalis 2009)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Goncharova 1973](https://doi.org/10.1007/bf01078879), *The cohomologies of Lie algebras of formal vector fields on the line*; [Buchstaber & Shokurov 1978](https://doi.org/10.1007/bf01681427), *The Landweber–Novikov algebra and formal vector fields on the line*; [Androulidakis & Skandalis 2009](https://doi.org/10.1515/crelle.2009.001), *The holonomy groupoid of a singular foliation*


### Multigraded Hilbert–Serre Theorem and Monoid-Module Hilbert Series

`PaperLib.RingTheory.MvPowerSeries.HilbertSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/HilbertSeries.lean) · 27 public theorems · 10 definitions · 1,449 lines

Flags: 3 formalization caveats

This module establishes the multigraded Hilbert–Serre rationality theorem for finitely generated modules over polynomial rings graded by `ι →₀ ℕ`, together with its specialization to finitely generated submodules of `(ι →₀ ℕ) × X` under finitely generated monoid actions (building on the componentwise product actions and `SubAddAction` closure API in `PaperLib.Algebra.Group.MonoidModule.Basic`):

- **General multigraded Hilbert–Serre theorem over `ℚ`**: Given `r : ℕ`, nonzero degree shifts `a : Fin r → (ι →₀ ℕ)`, an `MvPolynomial (Fin r) ℚ`-module `W` with `Module.Finite` and an internal direct-sum decomposition `DirectSum.IsInternal Wdeg` (`Wdeg : (ι →₀ ℕ) → Submodule ℚ W`) for which each `X j` shifts degree by `+ a j`:
- every homogeneous piece `Wdeg e` is finite-dimensional over `ℚ` (`MvPowerSeries.module_finite_gradedComponent`);
- by induction on `r` using the kernel and cokernel of multiplication by `X_r` and `MvPolynomial.isNoetherianRing`, the Hilbert series `MvPowerSeries.directSumHilbertSeries Wdeg` satisfies `(∏ j : Fin r, (1 - MvPolynomial.monomial (a j) 1)) * directSumHilbertSeries Wdeg = P` for some `P : MvPolynomial ι ℚ` (`MvPowerSeries.hilbert_serre`), whence it is rational (`MvPowerSeries.isRational_hilbertSeries_of_directSum`).
- **Monoid-module multigraded Hilbert–Serre theorem**: Given an additive action of a commutative monoid `M` on `X`, a finite set `N' ⊆ ((ι →₀ ℕ) × M)` with `∀ p ∈ N', p.1 ≠ 0`, and a finitely generated `SubAddAction (AddSubmonoid.closure N') ((ι →₀ ℕ) × X)` `Y`:
- every graded fiber `MvPowerSeries.gradedFiber Y e := {x : X | (e, x) ∈ Y}` is finite (`MvPowerSeries.finite_gradedFiber`);
- constructing `W := ↥Y →₀ ℚ` with the monoid action of `MvPolynomial (Fin r) ℚ` and lifting the rational numerator back from `ℚ` to `ℤ` yields `MvPowerSeries.exists_mul_prod_one_sub_monomial_eq_hilbertSeries`, `MvPowerSeries.isRational_hilbertSeries`, and `MvPowerSeries.isRational_hilbertSeries_rat`.
- **Finite-coordinate wrapper and witnesses**: Specialization to `(Fin d → ℕ) × M` (`MvPowerSeries.gradedFiberFin`, `MvPowerSeries.hilbertSeriesFin`, `MvPowerSeries.isRational_hilbertSeriesFin`, `MvPowerSeries.isRational_hilbertSeriesFin_of_pos`), together with a nontrivial positive witness (`(n + 1)`-coefficient series `(1 - X 0)⁻¹ ^ 2`) and negative sharpness witnesses for the `p.1 ≠ 0` and `0 < d` hypotheses.

**Main declarations**

- `MvPowerSeries.directSumHilbertSeries`, `MvPowerSeries.directSumHilbertSeries_def`, `MvPowerSeries.coeff_directSumHilbertSeries`, `MvPowerSeries.module_finite_gradedComponent`, `MvPowerSeries.hilbert_serre`, `MvPowerSeries.isRational_hilbertSeries_of_directSum`
- `MvPowerSeries.gradedFiber`, `MvPowerSeries.gradedFiber_def`, `MvPowerSeries.mem_gradedFiber_iff`, `MvPowerSeries.finite_gradedFiber`, `MvPowerSeries.hilbertSeries`, `MvPowerSeries.hilbertSeries_def`, `MvPowerSeries.coeff_hilbertSeries`, `MvPowerSeries.map_intCast_hilbertSeries`, `MvPowerSeries.exists_mul_prod_one_sub_monomial_eq_hilbertSeries`, `MvPowerSeries.isRational_hilbertSeries`, `MvPowerSeries.isRational_hilbertSeries_rat`
- `MvPowerSeries.gradedFiberFin`, `MvPowerSeries.gradedFiberFin_def`, `MvPowerSeries.mem_gradedFiberFin_iff`, `MvPowerSeries.hilbertSeriesFin`, `MvPowerSeries.hilbertSeriesFin_def`, `MvPowerSeries.coeff_hilbertSeriesFin`, `MvPowerSeries.finite_gradedFiberFin`, `MvPowerSeries.exists_mul_prod_one_sub_monomial_eq_hilbertSeriesFin`, `MvPowerSeries.isRational_hilbertSeriesFin`, `MvPowerSeries.isRational_hilbertSeriesFin_of_pos`
- `MvPowerSeries.witnessSubAddAction`, `MvPowerSeries.natCard_gradedFiber_witnessSubAddAction`, `MvPowerSeries.isRational_hilbertSeries_witnessSubAddAction`, `MvPowerSeries.sharpnessZeroDegSubAddAction`, `MvPowerSeries.infinite_gradedFiber_sharpnessZeroDeg`, `MvPowerSeries.sharpnessDimZeroSubAddAction`, `MvPowerSeries.infinite_gradedFiberFin_sharpnessDimZero`

**Literature-linked results**

- *theorem, exact match* — Proves the multigraded Hilbert–Serre theorem, rationality of Hilbert series for finitely generated graded modules and monoid actions, and sharpness witnesses when positive-degree hypotheses are dropped. (8 declarations; Bruns & Herzog 1998; Stanley 1997; Atiyah & Macdonald 1969)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Fröberg 1985](https://doi.org/10.7146/math.scand.a-12092), *An inequality for Hilbert series of graded algebras*


### Jacobson Radical, Extended Ideals, Nilradicals, and Flatness for Multivariate Power Series

`PaperLib.RingTheory.MvPowerSeries.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/Ideal.lean) · 46 public theorems · 7 definitions · 927 lines

For an index type `σ` and a coefficient semiring or ring `R`, this module establishes the ideal-theoretic and homological foundations of `MvPowerSeries σ R`:

- **Noncommutative ring structure and Jacobson radical**: canonical opposite-ring and matrix-ring isomorphisms (`MvPowerSeries.mulOppositeRingEquiv`, `MvPowerSeries.matrixRingEquiv`), coefficientwise centers (`MvPowerSeries.mem_subsemiringCenter_iff`, `MvPowerSeries.mem_subringCenter_iff`), and the exact preimage formula `Ring.jacobson (MvPowerSeries σ R) = (Ring.jacobson R).comap constantCoeff` over arbitrary rings.
- **Extended ideals, quotients, and prime elements**: Cauchy ideal-product bounds, contraction `(I.map C).comap C = I`, the explicit `R`-algebra isomorphism `(MvPowerSeries σ R ⧸ I.map C) ≃ₐ[R] MvPowerSeries σ (R ⧸ I)` for finitely generated `I`, prime extension `MvPowerSeries.isPrime_map_C_of_fg`, and `MvPowerSeries.prime_C_iff`.
- **Fields' nilradical theorem and Nagata's counterexample**: nilpotence of coefficients, Fields' characterization over Noetherian rings (`nilradical (MvPowerSeries σ R) = (nilradical R).map C`), and Nagata's non-nilpotent series `MvPowerSeries.nagataNilSeries` with square-zero coefficients.
- **Flatness, faithful flatness, and infinite variables**: flatness over `MvPolynomial σ R`, faithful flatness over Noetherian `R` (without locality), failure of faithful flatness over `MvPolynomial σ R`, and non-finite generation of `ker constantCoeff` when `σ` is infinite.

**Main declarations**

- `MvPowerSeries.mulOppositeRingEquiv`, `MvPowerSeries.matrixRingEquiv`, `MvPowerSeries.mem_subsemiringCenter_iff`, `MvPowerSeries.mem_subringCenter_iff`
- `MvPowerSeries.mem_jacobson_iff_constantCoeff`, `MvPowerSeries.jacobson_eq_comap_constantCoeff`, `MvPowerSeries.jacobson_eq_ker_constantCoeff_iff`
- `MvPowerSeries.coeff_mul_mem_ideal_mul_ideal_of_le`, `MvPowerSeries.coeff_mul_mem_ideal_mul_ideal`, `MvPowerSeries.coeff_pow_mem_ideal_pow`, `MvPowerSeries.comap_C_map_C`, `MvPowerSeries.quotientMapCAlgEquiv`, `MvPowerSeries.isPrime_map_C_of_fg`, `MvPowerSeries.prime_C_iff`
- `MvPowerSeries.coeff_isNilpotent_of_isNilpotent`, `MvPowerSeries.isNilpotent_of_fg_le_nilradical`, `MvPowerSeries.isNilpotent_iff_forall_coeff_isNilpotent`, `MvPowerSeries.mem_nilradical_iff_forall_coeff`, `MvPowerSeries.nilradical_eq_map_C`
- `MvPowerSeries.nagataNilIdeal`, `MvPowerSeries.NagataNilRing`, `MvPowerSeries.nagataNilSeries`, `MvPowerSeries.coeff_nagataNilSeries_sq`, `MvPowerSeries.nagataNilSeries_pow_ne_zero`, `MvPowerSeries.not_isNilpotent_nagataNilSeries`
- `MvPowerSeries.flat_mvPolynomial`, `MvPowerSeries.flat_of_isNoetherianRing`, `MvPowerSeries.faithfullyFlat_of_isNoetherianRing`, `MvPowerSeries.not_faithfullyFlat_mvPolynomial`
- `MvPowerSeries.not_fg_ker_constantCoeff_of_infinite`, `MvPowerSeries.not_isNoetherianRing_of_infinite`

**Literature-linked results**

- *theorem, exact match* — Proves the Jacobson radical and nilradical characterizations of `R[[X]]`, preservation of finitely generated prime ideals, Nagata's counterexample without Noetherianness, and failure of Noetherianness for infinitely many variables. (9 declarations; Matsumura 1987; Atiyah & Macdonald 1969; Bourbaki 1989; Jacobson 1956)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Multivariate Formal Inverse and Implicit Function Theorems

`PaperLib.RingTheory.MvPowerSeries.InverseFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/InverseFunction.lean) · 63 public theorems · 14 definitions · 1,000 lines

Following Bourbaki (*Algebra II*, Chapter IV, §4, nos. 7–8), we develop the differential and compositional calculus of formal power series families over an arbitrary commutative ring `R`, culminating in the multivariate formal inverse function theorem, the characterization of substitution `R`-algebra automorphisms of `MvPowerSeries σ R`, and the multivariate formal implicit function theorem.

**Main declarations**

- `MvPowerSeries.originJacobian`, `MvPowerSeries.substComp`, `MvPowerSeries.IsFormalCoordAuto`: origin Jacobian matrix `J(f)_{i, j} = coeff₀(∂_j f_i) = coeff_{e_j}(f_i)`, compositional substitution of power series families, and formal coordinate automorphisms.
- `MvPowerSeries.originJacobian_X`, `MvPowerSeries.linearFamily`, `MvPowerSeries.homogeneousComponent_one_eq_linearFamily`, `MvPowerSeries.originJacobian_substComp`: linear series families `L_A`, degree-`1` homogeneous part `L_{J(f)}`, and the matrix chain rule `J(f ∘_subst g) = J(f) * J(g)`.
- `MvPowerSeries.formalCoordInv`, `MvPowerSeries.formalCoordAlgEquiv`, `MvPowerSeries.isFormalCoordAuto_iff_isUnit_det`, `MvPowerSeries.isFormalCoordAuto_tfae`: successive-approximation compositional inverse, substitution `R`-algebra automorphism, and four-way `List.TFAE` formal inverse function theorem.
- `MvPowerSeries.shearQuadAuto`, `MvPowerSeries.not_exists_coe_eq_formalCoordInv_shearQuadAuto`, `MvPowerSeries.not_isFormalCoordAuto_two_mul_X_int`: non-polynomial inverse of `X_{i₀} + X_{i₀}^2` over nontrivial `R` and failure of `IsFormalCoordAuto` for `2 X` over `ℤ`.
- `MvPowerSeries.verticalOriginJacobian`, `MvPowerSeries.horizontalOriginJacobian`, `MvPowerSeries.implicitSolution`, `MvPowerSeries.existsUnique_implicitSolution`, `MvPowerSeries.originJacobian_implicitSolution`: multivariate formal implicit function theorem and origin Jacobian formula `J(g) = -J_Y(F)⁻¹ * J_X(F)`.

**Literature-linked results**

- *theorem, exact match* — Proves the chain rule for origin Jacobians, the formal inverse function theorem (invertibility iff `det(originJacobian)` is a unit), and existence and uniqueness of formal implicit solutions. (8 declarations; Bourbaki 2003; Brent & Kung 1978; Matsumura 1987)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Brent & Kung 1978](https://doi.org/10.1145/322092.322099), *Fast Algorithms for Manipulating Formal Power Series*


### Congruence Subgroups, Finite-Order Jet Groups, and Abelian Quotients

`PaperLib.RingTheory.MvPowerSeries.JetGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/JetGroup.lean) · 79 public theorems · 26 definitions · 1,447 lines

Building on `PaperLib.RingTheory.MvPowerSeries.CoordAuto`, this module formalizes the congruence filtration on `MvPowerSeries.CoordAuto σ R`, the finite-order jet groups `G_k(σ, R) = CoordAuto σ R ⧸ K_k(σ, R)`, their polynomial truncation realizations and affine Krull dimensions, the projective limit isomorphism onto `TauCeti.completedGroup`, the commutator filtration, the abelian structure of `G_{k, m}(σ, R)` for `1 ≤ m ≤ k ≤ 2 * m`, and the sharpness witness at `(k, m) = (3, 1)`.

**Main declarations**

- `MvPowerSeries.CoordAuto.congruenceSubgroup`: the normal `k`-th congruence subgroup `K_k(σ, R)` of automorphisms tangent to the identity to order `k`.
- `MvPowerSeries.CoordAuto.JetGroup`, `MvPowerSeries.CoordAuto.jetMk`, `MvPowerSeries.CoordAuto.jetProj`, `MvPowerSeries.CoordAuto.relCongruenceKernel`: the `k`-th formal jet group `G_k(σ, R)`, truncation projections `π_{k, m}`, and relative congruence kernels `G_{k, m}(σ, R)`.
- `MvPowerSeries.CoordAuto.jetGroupOneEquivGL`: canonical isomorphism `G_1(σ, R) ≃* GL σ R`.
- `MvPowerSeries.CoordAuto.jetTruncSpace`, `MvPowerSeries.CoordAuto.jetPolySet`, `MvPowerSeries.CoordAuto.jetGroupEquivJetPoly`, `MvPowerSeries.CoordAuto.universalOriginJacobianDet`, `MvPowerSeries.CoordAuto.ringKrullDim_jetPolyCoordRing`: polynomial truncation realization `G_k(σ, R) ≃ P_k(σ, R)` and the affine Krull dimension of `K[V_k(σ, K)]_{\det J}`.
- `MvPowerSeries.CoordAuto.jetGroupTower`, `MvPowerSeries.CoordAuto.coordAutoEquivCompletedGroup`: projective limit isomorphism `CoordAuto σ R ≃* TauCeti.completedGroup (jetGroupTower σ R)`.
- `MvPowerSeries.CoordAuto.commutator_congruenceSubgroup_le`, `MvPowerSeries.CoordAuto.isMulCommutative_relCongruenceKernel`, `MvPowerSeries.CoordAuto.truncTotalFamily_mul_of_mem_congruenceSubgroup`, `MvPowerSeries.CoordAuto.truncTotalFamily_pow_of_mem_congruenceSubgroup`, `MvPowerSeries.CoordAuto.relCongruenceKernelEquivDirectSum`, `MvPowerSeries.CoordAuto.relCongruenceKernelEquivHomog`: commutator filtration, power linearity, and additive direct-sum identification of `G_{k, m}(σ, R)` for `1 ≤ m ≤ k ≤ 2 * m`.
- `MvPowerSeries.CoordAuto.shearProd`, `MvPowerSeries.CoordAuto.shearSq`, `MvPowerSeries.CoordAuto.not_commute_relCongruenceKernel_three_one`, `MvPowerSeries.CoordAuto.not_isMulCommutative_relCongruenceKernel_three_one`: sharpness witness showing non-abelianness of `G_{3, 1}(σ, R)` whenever `2 ≤ Nat.card σ` and `R` is nontrivial.

**Literature-linked results**

- *theorem, broader than source* — Proves separatedness of the congruence filtration, dimension formulas for jet spaces, surjectivity of the jet tower, commutator inclusions `[G_m, G_n] ≤ G_{m+n}`, abelianness of consecutive kernels, and non-abelianness for step size 2. (8 declarations; Bourbaki 2003; Buchstaber & Shokurov 1978; Goncharova 1973)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Buchstaber & Shokurov 1978](https://doi.org/10.1007/bf01681427), *The Landweber–Novikov algebra and formal vector fields on the line*; [Goncharova 1973](https://doi.org/10.1007/bf01078879), *The cohomologies of Lie algebras of formal vector fields on the line*


### Module-Valued Multivariate Power Series, Convolution Action, and Pair Substitution

`PaperLib.RingTheory.MvPowerSeries.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/Module.lean) · 96 public theorems · 11 definitions · 1,178 lines

This module develops coefficientwise operator liftings, scalar power-series convolution actions, series-linear operator extensions, and two-variable coordinate substitution on multivariate formal power series `MvPowerSeries σ M := (σ →₀ ℕ) → M`:

1. **Module-valued coefficients and single monomials**: for any semiring `R` and `R`-module `M`, `MvPowerSeries.moduleCoeff R e : MvPowerSeries σ M →ₗ[R] M` extracts the `e`-th coefficient, and `MvPowerSeries.moduleSingle R e : M →ₗ[R] MvPowerSeries σ M` embeds `M` at exponent `e` (agreeing with `MvPowerSeries.coeff` and `MvPowerSeries.monomial` when `M = R`).
2. **Coefficientwise lifting of linear and bilinear maps**: for `f : M →ₗ[R] N`, `MvPowerSeries.liftLinear f : MvPowerSeries σ M →ₗ[R] MvPowerSeries σ N` applies `f` at every multi-index `e : σ →₀ ℕ` (upgrading to `MvPowerSeries.liftLinearEquiv` for `M ≃ₗ[R] N`, and agreeing with `MvPowerSeries.map` on `R`-algebra homomorphisms). Over a commutative semiring `R`, any `R`-bilinear pairing `B : M →ₗ[R] N →ₗ[R] P` lifts via antidiagonal convolution to `MvPowerSeries.liftBilinear B`, specializing to multiplication `F * G` at `LinearMap.mul R A` and obeying heterogeneous and homogeneous associativity.
3. **Scalar power series convolution action (`seriesSMul`)**: defining `MvPowerSeries.seriesSMul := liftBilinear (LinearMap.lsmul R M)` equips `MvPowerSeries σ M` with an explicit bilinear action of `MvPowerSeries σ R` (without registering a global `Module` instance, avoiding any typeclass diamond when `M = R` or `M = A`), commuting with `liftLinear` and agreeing with `MvPowerSeries.map (algebraMap R A) a * F` on `R`-algebras `A`. The constant-term embedding `MvPowerSeries.toMvPowerSeriesConst R := moduleSingle R 0` relates constants to shifts.
4. **Series-linear operator extensions (`liftSeriesLinear`)**: any `R`-linear map `T : M →ₗ[R] MvPowerSeries σ N` extends uniquely to a `seriesSMul`-linear operator `MvPowerSeries.liftSeriesLinear T : MvPowerSeries σ M →ₗ[R] MvPowerSeries σ N` satisfying `liftSeriesLinear T (moduleSingle R 0 m) = T m`, `liftSeriesLinear T (seriesSMul a F) = seriesSMul a (liftSeriesLinear T F)`, and the Kleisli-style composition law `(liftSeriesLinear U).comp (liftSeriesLinear T) =` `liftSeriesLinear ((liftSeriesLinear U).comp T)`.
5. **Two-variable coordinate substitution (`substPair`)**: over a commutative ring `K`, `MvPowerSeries.hasSubst_X_pair` and `MvPowerSeries.substPair f i j` specialize two-variable power series `f : MvPowerSeries (Fin 2) K` at `(X i, X j)`, identifying `substPair` with `MvPowerSeries.rename ![i, j]` and computing its exact coefficients when `i ≠ j` (`MvPowerSeries.coeff_substPair_of_ne`), with concrete infinite-series and diagonal sharpness witnesses over `ℚ` and `ℤ`.

**Main declarations**

- `MvPowerSeries.moduleCoeff`, `MvPowerSeries.moduleSingle`, `MvPowerSeries.ext_moduleCoeff`, `MvPowerSeries.moduleCoeff_eq_coeff`, `MvPowerSeries.moduleSingle_eq_monomial`.
- `MvPowerSeries.liftLinear`, `MvPowerSeries.liftLinearEquiv`, `MvPowerSeries.liftLinear_algHom_toLinearMap`, `MvPowerSeries.liftBilinear`, `MvPowerSeries.liftBilinear_assoc_of_assoc`, `MvPowerSeries.liftBilinear_mul`.
- `MvPowerSeries.seriesSMul`, `MvPowerSeries.seriesSMul_mul`, `MvPowerSeries.seriesSMul_eq_mul`, `MvPowerSeries.seriesSMul_eq_mul_self`, `MvPowerSeries.liftLinear_seriesSMul`, `MvPowerSeries.toMvPowerSeriesConst`.
- `MvPowerSeries.liftSeriesLinear`, `MvPowerSeries.liftSeriesLinear_moduleSingle`, `MvPowerSeries.liftSeriesLinear_seriesSMul`, `MvPowerSeries.liftSeriesLinear_comp`, `MvPowerSeries.liftSeriesLinear_eq_liftLinear`.
- `MvPowerSeries.hasSubst_X_pair`, `MvPowerSeries.substPair`, `MvPowerSeries.substPair_eq_rename`, `MvPowerSeries.coeff_substPair_of_ne`.
- `MvPowerSeries.exists_infinite_series_liftSeriesLinear_seriesSMul_witness`, `MvPowerSeries.substPair_eval_witness`, `MvPowerSeries.substPair_diag_sharpness_witness`.

**Literature-linked results**

- *theorem, broader than source* — Proves functoriality, associativity of Cauchy-product bilinear lifts, module-action compatibility of `liftSeriesLinear`, multiplicativity of `substPair`, and sharpness witnesses. (9 declarations; Bourbaki 2003; Bourbaki 1989)

**Sources**: [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Coordinate Blowups and Proper Transforms for Multivariate Power Series

`PaperLib.RingTheory.MvPowerSeries.ProperTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/ProperTransform.lean) · 57 public theorems · 6 definitions · 1,037 lines

This module develops the formal coordinate blowup chart homomorphisms and proper transforms of multivariate formal power series `MvPowerSeries σ R` over arbitrary index types `σ` and semirings (specialized to rings/fields where appropriate), building on the total-degree order API of `Mathlib.RingTheory.MvPowerSeries.Order` and `TauCeti.RingTheory.MvPowerSeries.Order`.

**Main declarations**

- `MvPowerSeries.order_eq_zero_iff_constantCoeff_ne_zero`, `MvPowerSeries.order_eq_degree_iff_minimal`, `MvPowerSeries.exists_coeff_ne_zero_and_degree_eq_toNat`
- `MvPowerSeries.blowupExp`, `MvPowerSeries.blowupExp_apply`, `MvPowerSeries.blowupExp_injective`, `MvPowerSeries.mem_range_blowupExp_iff`
- `MvPowerSeries.coordBlowupHom`, `MvPowerSeries.coeff_coordBlowupHom`, `MvPowerSeries.coeff_coordBlowupHom_eq_sum`, `MvPowerSeries.coeff_coordBlowupHom_blowupExp`, `MvPowerSeries.coordBlowupHom_C`, `MvPowerSeries.coordBlowupHom_X_self`, `MvPowerSeries.coordBlowupHom_X_of_ne`, `MvPowerSeries.coordBlowupHom_X`, `MvPowerSeries.coordBlowupHom_monomial`, `MvPowerSeries.injective_coordBlowupHom`, `MvPowerSeries.coordBlowupHom_inj`, `MvPowerSeries.coordBlowupHom_eq_zero_iff`, `MvPowerSeries.coordBlowupAlgHom`, `MvPowerSeries.coordBlowupHom_eq_subst`
- `MvPowerSeries.properTransform`, `MvPowerSeries.properTransform_def`, `MvPowerSeries.coeff_properTransform`, `MvPowerSeries.properTransform_monomial_degree`, `MvPowerSeries.X_pow_mul_properTransform_eq_coordBlowupHom`, `MvPowerSeries.properTransform_mul`, `MvPowerSeries.properTransform_ne_zero`, `MvPowerSeries.coeff_update_zero_properTransform`, `MvPowerSeries.properTransform_order_le_sub`, `MvPowerSeries.properTransform_order_lt`, `MvPowerSeries.not_X_dvd_properTransform`
- `MvPowerSeries.iteratedCoordBlowupHom`, `MvPowerSeries.injective_iteratedCoordBlowupHom`, `MvPowerSeries.iteratedProperTransform`, `MvPowerSeries.iteratedProperTransform_ne_zero`, `MvPowerSeries.exists_monomial_mul_iteratedProperTransform_eq`, `MvPowerSeries.exists_properTransform_constantCoeff_ne_zero`, `MvPowerSeries.exists_properTransform_isUnit`
- `MvPowerSeries.properTransform_X_mul_X_int`, `MvPowerSeries.properTransform_X_mul_X_order_lt_int`, `MvPowerSeries.iteratedProperTransform_X_mul_X_int`, `MvPowerSeries.properTransform_X_one_along_zero_int`, `MvPowerSeries.iteratedProperTransform_zero_int`

**Literature-linked results**

- *theorem, broader than source* — Proves injectivity of coordinate blowups, factorization `X_i^d * properTransform = coordBlowupHom`, multiplicativity and order-drop bounds for proper transforms, and monomialization to a unit under iterated coordinate blowups. (8 declarations; Eisenbud 1995; Matsumura 1987; Grothendieck & Dieudonné 1971)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Rational Multivariate Formal Power Series

`PaperLib.RingTheory.MvPowerSeries.Rational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/Rational.lean) · 48 public theorems · 4 definitions · 621 lines

This module defines and develops the basic algebra of rational multivariate formal power series `MvPowerSeries σ R` over commutative semirings, commutative rings, and fields, together with geometric series for nonzero multi-indices and univariate specializations.

**Main declarations**

- `MvPowerSeries.IsRational`, `MvPowerSeries.isRational_def`, `MvPowerSeries.IsRational.exists_constantCoeff_ne_zero`, `MvPowerSeries.IsRational.exists_ne_zero`, `MvPowerSeries.isRational_iff_exists_isUnit`, `MvPowerSeries.isRational_iff_exists_constantCoeff_ne_zero`
- `MvPowerSeries.isRational_mvPolynomial`, `MvPowerSeries.isRational_zero`, `MvPowerSeries.isRational_one`, `MvPowerSeries.isRational_C`, `MvPowerSeries.isRational_X`, `MvPowerSeries.isRational_monomial`, `MvPowerSeries.IsRational.add`, `MvPowerSeries.IsRational.mul`, `MvPowerSeries.IsRational.smul`, `MvPowerSeries.IsRational.pow`, `MvPowerSeries.isRational_sum`, `MvPowerSeries.isRational_prod`, `MvPowerSeries.IsRational.neg`, `MvPowerSeries.IsRational.sub`, `MvPowerSeries.IsRational.invOfUnit`, `MvPowerSeries.IsRational.inv`, `MvPowerSeries.IsRational.map`, `MvPowerSeries.IsRational.rename`, `MvPowerSeries.IsRational.renameEquiv`
- `MvPowerSeries.geomMonomial`, `MvPowerSeries.geomMonomial_def`, `MvPowerSeries.coeff_geomMonomial`, `MvPowerSeries.one_sub_monomial_mul_geomMonomial`, `MvPowerSeries.isRational_geomMonomial`
- `MvPowerSeries.uniqueAlgEquiv`, `MvPowerSeries.coeff_uniqueAlgEquiv`, `MvPowerSeries.coeff_uniqueAlgEquiv_symm`, `MvPowerSeries.uniqueAlgEquiv_C`, `MvPowerSeries.uniqueAlgEquiv_X`, `MvPowerSeries.uniqueAlgEquiv_monomial`, `MvPowerSeries.constantCoeff_uniqueAlgEquiv`, `MvPowerSeries.uniqueAlgEquiv_coe`, `MvPowerSeries.IsRational.toPowerSeries`, `MvPowerSeries.IsRational.toPowerSeries_ne_zero`
- `MvPowerSeries.diagPowerSeries`, `MvPowerSeries.diagPowerSeries_def`, `MvPowerSeries.diagPowerSeries_C`, `MvPowerSeries.diagPowerSeries_X`, `MvPowerSeries.diagPowerSeries_monomial`, `MvPowerSeries.constantCoeff_diagPowerSeries`, `MvPowerSeries.diagPowerSeries_coe`, `MvPowerSeries.coeff_diagPowerSeries`, `MvPowerSeries.coeff_diagPowerSeries_eq_sum_finsuppAntidiag`, `MvPowerSeries.IsRational.diagPowerSeries`, `MvPowerSeries.IsRational.diagPowerSeries_ne_zero`

**Literature-linked results**

- *theorem, exact match* — Proves characterizations of rational power series via unit/nonzero-constant denominators, ring and inversion closure, rationality of geometric series, and rationality of bivariate diagonals. (9 declarations; Stanley 1999; Salomaa & Soittola 1978; Lipshitz 1988)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Salomaa & Soittola 1978](https://doi.org/10.1007/978-1-4612-6264-0), *Automata-Theoretic Aspects of Formal Power Series*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Lipshitz 1988](https://doi.org/10.1016/0021-8693(88)90166-4), *The diagonal of a D-finite power series is D-finite*


### Row-Differential Operators and Normalized Lagrange Determinant Formula

`PaperLib.RingTheory.MvPowerSeries.RowDifferentialLagrange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/RowDifferentialLagrange.lean) · 12 public theorems · 7 definitions · 1,367 lines

Building on `PaperLib.RingTheory.MvPowerSeries.AffineLagrangeInversion`, this module defines constant-coefficient differential operators `MvPowerSeries.rowDiffOp` acting row-by-row on the matrix-entry indeterminates of `MvPolynomial (Fin m × Fin (m + 1)) K`, establishes their commutativity and multiplicative properties, and proves the normalized `[z^0]` determinant formula `MvPowerSeries.rowDiffOp_affineLagrange`.

**Main declarations**

- `MvPowerSeries.pderiv_toLinearMap_commute`, `MvPowerSeries.pderiv_pow_pairwise`: pairwise commutativity of partial derivatives and their powers as `K`-linear endomorphisms.
- `MvPowerSeries.rowDiffOp`, `MvPowerSeries.rowDiffOp_def`, `MvPowerSeries.rowDiffOp_zero`, `MvPowerSeries.rowDiffOp_monomial`, `MvPowerSeries.rowDiffOp_add`, `MvPowerSeries.rowDiffOp_smul`, `MvPowerSeries.rowDiffOp_one`, `MvPowerSeries.rowDiffOp_comm`, `MvPowerSeries.rowDiffOp_mul`, `MvPowerSeries.rowDiffOp_pow`: constant-coefficient row-differential operators and their algebra homomorphism and commutativity laws.
- `MvPowerSeries.rowDiffOp_affineLagrange`: normalized `[z^0]` determinant formula obtained by applying homogeneous row-differential operators `rowDiffOp i (F i)` to the universal affine-linear Lagrange inversion identity.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Proves commutativity and multiplicativity of `rowDiffOp` and the row-differential formulation of affine multivariable Lagrange inversion. (5 declarations; Gessel 1987; Gessel 2016; Stanley 1999)

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics, Volume 2*; [Bourbaki 2003](https://doi.org/10.1007/978-3-642-61698-3), *Algebra II*; [Gessel 1987](https://doi.org/10.1016/0097-3165(87)90013-6), *A combinatorial proof of the multivariable Lagrange inversion formula*; [Gessel 2016](https://doi.org/10.1016/j.jcta.2016.06.018), *Lagrange inversion*


### Square-Free Monomial Ideals in Multivariate Formal Power Series Rings

`PaperLib.RingTheory.MvPowerSeries.SquareFreeMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/SquareFreeMonomial.lean) · 29 public theorems · 4 definitions · 543 lines

This module develops the theory of finitely generated monomial ideals and square-free monomial ideals in the multivariate formal power series ring `MvPowerSeries σ R` over an arbitrary index type `σ` and a commutative ring `R`:

- **Square-free exponents and finite subset indicators**: `MvPowerSeries.IsSquarefreeExponent` characterizes multi-indices `d : σ →₀ ℕ` with `d i ≤ 1` for all `i`, closed under order downward (`IsSquarefreeExponent.mono`) and satisfying `d ≤ n • α → d ≤ α` (`IsSquarefreeExponent.le_of_le_nsmul`). For finite variable subsets `s : Finset σ`, `MvPowerSeries.finsetIndicatorExponent s` encodes the indicator exponent `∑ i ∈ s, Finsupp.single i 1`, realizing the square-free monomial `∏ i ∈ s, X i` (`MvPowerSeries.monomial_finsetIndicatorExponent_eq_prod`).
- **Coefficientwise membership in finitely generated monomial ideals**: For a finite set `S : Finset (σ →₀ ℕ)`, `MvPowerSeries.monomialIdealOfFinset R S` is the ideal generated by `{monomial d 1 | d ∈ S}`. Unlike infinite-support ideals, membership in `monomialIdealOfFinset R S` is characterized purely coefficientwise: `f ∈ monomialIdealOfFinset R S` if and only if every multi-index `α` with `coeff α f ≠ 0` dominates some `d ∈ S` (`MvPowerSeries.mem_monomialIdealOfFinset_iff`).
- **Radicality of square-free monomial ideals and reduced quotients**: Over any reduced commutative ring `R` (`[CommRing R] [IsReduced R]`), if every generator exponent `d ∈ S` is square-free, then `monomialIdealOfFinset R S` is a radical ideal (`MvPowerSeries.isRadical_monomialIdealOfFinset`) and the quotient `MvPowerSeries σ R ⧸ monomialIdealOfFinset R S` is a reduced ring (`MvPowerSeries.isReduced_quotient_monomialIdealOfFinset`).
- **Non-vacuity and sharpness witnesses**: Over `[Nontrivial R]`, we exhibit reduced quotients for principal and two-variable square-free monomial ideals (`(X ())` and `(X 0 * X 1)`) as well as sharpness counterexamples showing that non-square-free exponents (`(X () ^ 2)`) and non-reduced coefficient rings (`r ≠ 0` with `r ^ 2 = 0`) both break radicality and reducedness.

**Main declarations**

- `MvPowerSeries.IsSquarefreeExponent`, `MvPowerSeries.isSquarefreeExponent_def`, `MvPowerSeries.isSquarefreeExponent_iff`, `MvPowerSeries.isSquarefreeExponent_zero`, `MvPowerSeries.isSquarefreeExponent_single`, `MvPowerSeries.IsSquarefreeExponent.mono`, `MvPowerSeries.IsSquarefreeExponent.le_of_le_nsmul`
- `MvPowerSeries.finsetIndicatorExponent`, `MvPowerSeries.finsetIndicatorExponent_def`, `MvPowerSeries.finsetIndicatorExponent_apply`, `MvPowerSeries.finsetIndicatorExponent_empty`, `MvPowerSeries.finsetIndicatorExponent_singleton`, `MvPowerSeries.isSquarefreeExponent_finsetIndicatorExponent`, `MvPowerSeries.IsSquarefreeExponent.eq_finsetIndicatorExponent`, `MvPowerSeries.finsetIndicatorExponent_le_iff`, `MvPowerSeries.monomial_finsetIndicatorExponent_eq_prod`
- `MvPowerSeries.monomialIdealOfFinset`, `MvPowerSeries.monomialIdealOfFinset_def`, `MvPowerSeries.monomialIdealOfFinset_empty`, `MvPowerSeries.monomial_mem_monomialIdealOfFinset_of_mem`, `MvPowerSeries.monomialIdealOfFinset_mono`, `MvPowerSeries.monomialIdealOfFinset_union`, `MvPowerSeries.mem_monomialIdealOfFinset_iff`, `MvPowerSeries.monomial_mem_monomialIdealOfFinset_iff`
- `MvPowerSeries.isRadical_monomialIdealOfFinset`, `MvPowerSeries.isReduced_quotient_monomialIdealOfFinset`
- `MvPowerSeries.isRadical_monomialIdealOfFinset_unit_singleton`, `MvPowerSeries.isReduced_quotient_monomialIdealOfFinset_unit_singleton`, `MvPowerSeries.isReduced_quotient_monomialIdealOfFinset_fin2_prod`, `MvPowerSeries.not_isRadical_monomialIdealOfFinset_unit_sq`, `MvPowerSeries.not_isReduced_quotient_monomialIdealOfFinset_unit_sq`, `MvPowerSeries.not_isReduced_quotient_monomialIdealOfFinset_of_sq_zero`

**Literature-linked results**

- *theorem, exact match* — Proves membership criteria for finitely generated monomial ideals in `MvPowerSeries`, radicality and quotient reducedness for squarefree generators over reduced rings, and sharpness counterexamples for squares. (6 declarations; Herzog & Hibi 2010; Bruns & Herzog 1998)

**Sources**: [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Partial-Derivative PBW Basis and Simplicity of Formal Differential Operators

`PaperLib.RingTheory.MvPowerSeries.WeylDifferentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/WeylDifferentialOperator.lean) · 42 public theorems · 7 definitions · 907 lines

Building on the characteristic-free Hasse PBW basis on `MvPowerSeries σ R`, this module develops the characteristic-zero partial-derivative PBW calculus (`pderivMonomial`, `weylDiffOp`, `weylDiffOpEquiv`), proves `derivationMulSubalgebra = endSubalgebra` over commutative `ℚ`-algebras and characteristic-zero fields on finite variable sets `σ`, and establishes simplicity (`IsSimpleRing`) over characteristic-zero fields together with positive-characteristic (`ZMod 2`) and integral (`ℤ`) sharpness counterexamples.

**Main declarations**

- `MvPowerSeries.commute_pderiv`, `MvPowerSeries.pderivMonomial`, `MvPowerSeries.weylDiffOp`, `MvPowerSeries.smulCommutator_X_weylDiffOp`, `MvPowerSeries.weylDiffOp_injective`, `MvPowerSeries.range_weylDiffOp`, `MvPowerSeries.symbolFactorialMap`, `MvPowerSeries.symbolFactorialEquiv`, `MvPowerSeries.existsUnique_weylDiffOp_of_mem_differentialOperators`, `MvPowerSeries.mem_differentialOperators_iff_exists_weylDiffOp`, `MvPowerSeries.weylDiffOpEquiv`, `MvPowerSeries.derivationMulSubalgebra_eq_endSubalgebra_of_ratAlgebra`, `MvPowerSeries.derivationMulSubalgebra_eq_endSubalgebra`.
- `MvPowerSeries.instIsSimpleRingEndSubalgebra`, `MvPowerSeries.instIsSimpleRingDerivationMulSubalgebra`, `MvPowerSeries.derivationMulSubalgebra_lt_endSubalgebra_zmod_two`, `MvPowerSeries.not_isSimpleRing_derivationMulSubalgebra_zmod_two`, `MvPowerSeries.not_isSimpleRing_endSubalgebra_int`, `MvPowerSeries.not_isSimpleRing_derivationMulSubalgebra_int`.

**Literature-linked results**

- *theorem, exact match* — Proves factorial comparison with Hasse–Schmidt derivatives, equality of the derivation-generated algebra with all Grothendieck differential operators over `ℚ`-algebras, and strict inclusion / non-simplicity in characteristic `2` and over `ℤ`. (7 declarations; Björk 1979; Smith & Van Den Bergh 1997; Narváez Macarro 2009)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*; [Smith & Van Den Bergh 1997](https://doi.org/10.1112/s0024611597000257), *Simplicity of Rings of Differential Operators in Prime Characteristic*; [Narváez Macarro 2009](https://doi.org/10.5802/aif.2513), *Hasse–Schmidt derivations, divided powers and differential smoothness*


### Zariski Density for Multivariate Power Series and Reduced Integral Extensions

`PaperLib.RingTheory.MvPowerSeries.ZariskiDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MvPowerSeries/ZariskiDensity.lean) · 33 public theorems · 5 definitions · 798 lines

This module develops Zariski density theorems for one- and two-variable formal power series rings over the `p`-adic integers `ℤ_[p]`, together with general commutative-algebra lifting, reducedness, and diagonal-embedding criteria for integral algebras over arbitrary domains:

- **One-variable `p`-adic evaluation and Weierstrass identity principle**: For a prime `p` and `a ∈ IsLocalRing.maximalIdeal ℤ_[p]`, we construct the continuous `ℤ_[p]`-algebra evaluation homomorphism `PowerSeries.evalAtPadic` sending `X ↦ a` (built directly on Mathlib's `PowerSeries.aeval` and `TauCeti.Huber.PadicInt.isAdic_maximalIdeal`). Via Weierstrass preparation with a uniformiser power (`TauCeti.RingTheory.PowerSeries.Weierstrass`), every nonzero `f : PowerSeries ℤ_[p]` has only finitely many zeros in `IsLocalRing.maximalIdeal ℤ_[p]` (`PowerSeries.finite_zeros_in_maximalIdeal_padicInt`), and consequently does not vanish identically on any infinite subset of the maximal ideal (`PowerSeries.exists_evalAtPadic_ne_zero_of_infinite`).
- **Two-variable `p`-adic evaluation and triangular Zariski density**: For `a₁, a₂ ∈ IsLocalRing.maximalIdeal ℤ_[p]`, we define the continuous `ℤ_[p]`-algebra evaluation homomorphism `MvPowerSeries.evalAtPadicPair : MvPowerSeries (Fin 2) ℤ_[p] →ₐ[ℤ_[p]] ℤ_[p]` sending `X 0 ↦ a₁` and `X 1 ↦ a₂`, together with its prime kernel `MvPowerSeries.evalPairPrime`. For any weight set `W : Set (ℕ × ℕ)` whose second-coordinate fibers are infinite for infinitely many `k₂` (verified in particular for tempered arithmetic progressions `{(k₁, k₂) | k₁ > k₂ > 3 ∧ k₁ ≡ a [MOD m] ∧ k₂ ≡ b [MOD m]}` with `m ≥ 1`) and any `u : ℤ_[p]` with `u - 1 ∈ IsLocalRing.maximalIdeal ℤ_[p]` and injective powers `k ↦ u ^ k` (verified for `u = 1 + (p : ℤ_[p])`), every nonzero `f : MvPowerSeries (Fin 2) ℤ_[p]` avoids `evalPairPrime (u ^ k₁ - 1) (u ^ k₂ - 1)` for some `(k₁, k₂) ∈ W` (`MvPowerSeries.exists_evalAtPadicPair_ne_zero_of_infinite_fibers`), yielding `⨅ w ∈ W, evalPairPrime ... = ⊥` (`MvPowerSeries.iInf_evalPairPrime_eq_bot`). We also record the sharpness counterexample at `θ = 0` showing that the nonzeroness hypothesis cannot be omitted.
- **Lifting Zariski density, reducedness, and diagonal embeddings**: Over an arbitrary commutative integral domain `Λ` and a reduced integral `Λ`-algebra `R` whose minimal primes contract to `⊥` in `Λ`, any Zariski-dense set `S : Set (Ideal Λ)` of prime ideals (meaning `⨅ P ∈ S, P = ⊥`) lifts to a Zariski-dense set `{𝔭 : Ideal R | 𝔭.IsPrime ∧ 𝔭.comap (algebraMap Λ R) ∈ S}` in `R` (`Ideal.exists_prime_notMem_of_iInf_eq_bot`, `Ideal.iInf_primes_over_eq_bot`), with an immediate injectivity criterion for the diagonal map `R →+* ∀ 𝔭 : S_R, R ⧸ 𝔭.1` (`Ideal.piQuotientMk_injective_of_iInf_eq_bot`). Finally, if a ring `R` embeds into `Matrix ι ι Λ` (or `Module.End Λ F` for a finite free `Λ`-module `F`) and its reduction modulo each `P ∈ S` has trivial nilradical, then `R` is reduced (`Matrix.isReduced_of_forall_isNilpotent_map_eq_zero`, `Module.End.isReduced_of_forall_isNilpotent_map_eq_zero`).

**Main declarations**

- `PowerSeries.evalAtPadic`, `PowerSeries.evalAtPadic_def`, `PowerSeries.evalAtPadic_X`, `PowerSeries.evalAtPadic_C`, `PowerSeries.evalAtPadic_coe`, `PowerSeries.continuous_evalAtPadic`, `PowerSeries.finite_zeros_in_maximalIdeal_padicInt`, `PowerSeries.exists_evalAtPadic_ne_zero_of_infinite`
- `MvPowerSeries.evalAtPadicPair`, `MvPowerSeries.evalAtPadicPair_def`, `MvPowerSeries.evalAtPadicPair_X_zero`, `MvPowerSeries.evalAtPadicPair_X_one`, `MvPowerSeries.evalAtPadicPair_C`, `MvPowerSeries.continuous_evalAtPadicPair`, `MvPowerSeries.evalPairPrime`, `MvPowerSeries.evalPairPrime_def`, `MvPowerSeries.mem_evalPairPrime_iff`, `MvPowerSeries.isPrime_evalPairPrime`, `MvPowerSeries.pow_injective_one_add_prime_padicInt`, `MvPowerSeries.pow_sub_one_mem_maximalIdeal_padicInt`, `MvPowerSeries.temperedWeightSet`, `MvPowerSeries.infinite_fibers_temperedWeightSet`, `MvPowerSeries.exists_evalAtPadicPair_ne_zero_of_infinite_fibers`, `MvPowerSeries.iInf_evalPairPrime_eq_bot`, `MvPowerSeries.iInf_evalPairPrime_tempered_eq_bot`, `MvPowerSeries.zero_mem_every_prime`
- `Ideal.iInf_eq_bot_iff_forall_ne_zero_exists_notMem`, `Ideal.exists_prime_notMem_of_iInf_eq_bot`, `Ideal.iInf_primes_over_eq_bot`, `Ideal.piQuotientMk_injective_of_iInf_eq_bot`, `Matrix.isReduced_of_forall_isNilpotent_map_eq_zero`, `Matrix.isReduced_of_forall_isReduced_range_map`, `Module.End.isReduced_of_forall_isNilpotent_map_eq_zero`

**Literature-linked results**

- *theorem, broader than source* — Proves finiteness of zeros of nonzero `ℤ_p[[T]]` series in `pℤ_p`, Zariski density (zero intersection) of evaluation primes along tempered weight sets, and reducedness criteria from families of specializations. (8 declarations; Neukirch 1999; Matsumura 1987; Eisenbud 1995)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


