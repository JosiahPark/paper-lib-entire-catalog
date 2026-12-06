# D Modules

Area `PaperLib.AlgebraicGeometry.DModules` of DeepMind's PaperLib: 24 modules, 791 public theorems, 235 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BernsteinFiltration/Basic` | 13 | The Multivariate Bernstein Filtration and Commutator Degree Drop |
| `BernsteinFiltration/Graded` | 17 | PBW Bases, Associated Graded Polynomial Isomorphism, and Krull Dimension |
| `BernsteinFiltration/Inequality` | 19 | Bernstein Module Filtrations, Joseph's Lemma, and Bernstein's Inequality |
| `BernsteinSato/Existence` | 16 | Existence, Uniqueness, and Explicit Examples of the Bernstein–Sato Polynomial |
| `BernsteinSato/Local` | 39 | Local Bernstein–Sato Ideals, Coordinate Invariance, and Homogeneous Origin Theorem |
| `BernsteinSato/LocalSlice` | 11 | Smooth-Slice and Localized Triangular Shear Invariance for Local Bernstein–Sato Ideals |
| `BernsteinSato/Meromorphic` | 74 | Bi-Twisted Localized `D`-Modules and Parametric Meromorphic Modules |
| `BernsteinSato/MeromorphicExistence` | 25 | Meromorphic Bernstein–Sato Structural Properties and Explicit Computations |
| `BernsteinSato/MeromorphicIdeal` | 42 | Meromorphic Bernstein–Sato Ideals and Unconditional Existence |
| `BernsteinSato/ParametricHolonomic` | 42 | Parametric `f^s`-Modules and Holonomicity of Localized and Parametric `D`-Modules |
| `BernsteinSato/Smooth` | 62 | Coordinate-Free Bernstein–Sato Ideals and Functoriality |
| `BernsteinSato/SymmetricDet` | 7 | Kimura's Theorem for the Bernstein–Sato Polynomial of Generic Symmetric Determinants |
| `BernsteinSato/SymmetricDet/CayleyCapelli` | 42 | The Cayley–Capelli Identity and Upper Divisibility for Generic Symmetric Determinants |
| `BernsteinSato/TwistedLoc` | 53 | Weyl Algebra Scalar Base Change, Localization Modules, and Twisted Logarithmic Modules |
| `Connection` | 41 | Flat Lie–Rinehart Connections, Filtered Enveloping Algebras, and Differential Operators |
| `GoodFiltration/Basic` | 55 | Filtered Modules, Associated Graded Modules, and Functorial Filtrations |
| `GoodFiltration/CharacteristicRadical` | 7 | Characteristic Radical Invariance and Short-Exact Dimension Additivity |
| `GoodFiltration/Equivalence` | 21 | Stepwise Characterization, Bounded Equivalence, and Exactness of Good Filtrations |
| `Holonomic/Basic` | 16 | Hilbert–Bernstein Polynomials, Bernstein Multiplicity, and Holonomic Definitions |
| `Holonomic/FiniteLength` | 7 | Finite Length and Abelian Closure of Holonomic Modules over the Weyl Algebra |
| `Holonomic/Multiplicity` | 18 | Multiplicity Invariance, Exactness, and the Canonical Holonomic Polynomial Module |
| `MatrixSystem` | 45 | Solution Iteration Matrices and Denominator-Cleared Fuchsian Systems |
| `PCurvature` | 48 | Logarithmic Euler Powers and $p$-Curvature of Matrix Connections |
| `ResiduePairing` | 71 | Sesquilinear Polynomial Pairings, Weight-`n` Residue Descent, and Euler–Lefschetz Constancy |

### The Multivariate Bernstein Filtration and Commutator Degree Drop

`PaperLib.AlgebraicGeometry.DModules.BernsteinFiltration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinFiltration/Basic.lean) · 13 public theorems · 1 definitions · 394 lines

This module defines the multivariate Bernstein filtration `WeylAlgebra.bernsteinFiltration k σ` on `WeylAlgebra k σ` (`ℬ_m = (1 ⊔ span (generators k σ)) ^ m`), proves its generator-power characterization, ring-filtration structure, and exhaustivity over any commutative ring `k`, and establishes the commutator degree drop by `2` (`WeylAlgebra.lie_mem_bernsteinFiltration_sub_two`, `WeylAlgebra.hasCommutatorDegree_bernsteinFiltration`), making the Bernstein filtration an almost-commutative filtration whose associated graded ring is commutative.

**Main declarations**

- `WeylAlgebra.bernsteinFiltration`, `WeylAlgebra.bernsteinFiltration_def`, `WeylAlgebra.XMonomial_mul_DMonomial_mem_bernsteinFiltration`, `WeylAlgebra.X_mem_bernsteinFiltration_one`, `WeylAlgebra.D_mem_bernsteinFiltration_one`, `WeylAlgebra.bernsteinFiltration_mono`, `WeylAlgebra.monotone_bernsteinFiltration`, `WeylAlgebra.bernsteinFiltration_zero`, `WeylAlgebra.bernsteinFiltration_one`, `WeylAlgebra.bernsteinFiltration_eq_pow_generators`, `WeylAlgebra.bernsteinFiltration_mul_le`: multivariate Bernstein filtration and generator-power characterization.
- `WeylAlgebra.instGradedOneBernsteinFiltration`, `WeylAlgebra.instGradedMulBernsteinFiltration`, `WeylAlgebra.instGradedMonoidBernsteinFiltration`, `WeylAlgebra.instIsRingFiltrationBernsteinFiltration`, `WeylAlgebra.instIsExhaustiveBernsteinFiltration`: graded-monoid, ring-filtration, and exhaustivity instances.
- `WeylAlgebra.lie_eq_zero_of_bernsteinFiltration`, `WeylAlgebra.lie_mem_bernsteinFiltration_sub_two`, `WeylAlgebra.hasCommutatorDegree_bernsteinFiltration`, `WeylAlgebra.instIsAlmostCommutativeBernsteinFiltration`: commutator degree drop by `2` and almost-commutativity of the Bernstein filtration.

**Literature-linked results**

- *theorem, exact match* — Proves generator-power generation, ring-filtration multiplicativity, and the commutator degree drop [B_p, B_q] ⊆ B_{p+q-2} making the Bernstein filtration almost-commutative. (4 declarations; Bernstein 1971; Björk 1979; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### PBW Bases, Associated Graded Polynomial Isomorphism, and Krull Dimension

`PaperLib.AlgebraicGeometry.DModules.BernsteinFiltration.Graded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinFiltration/Graded.lean) · 17 public theorems · 6 definitions · 637 lines

This module constructs the characteristic-zero PBW basis `WeylAlgebra.pbwBasis` and filtered PBW basis `WeylAlgebra.bernsteinFiltrationBasis` of `bernsteinFiltration K σ m` with stars-and-bars dimension `(2 * card σ + m).choose m`, proves the graded polynomial isomorphism `WeylAlgebra.associatedGradedBernsteinEquiv` between `MvPolynomial (σ ⊕ σ) K` and `Algebra.Filtration.AssociatedGraded (bernsteinFiltration K σ)`, deduces that `WeylAlgebra K σ` is an integral domain and left/right Noetherian, and computes the Krull dimension `2 * Fintype.card σ` of the associated graded ring over a characteristic-zero field.

**Main declarations**

- `WeylAlgebra.associatedGradedBernsteinAlgHom`, `WeylAlgebra.associatedGradedBernsteinAlgHom_def`, `WeylAlgebra.associatedGradedBernsteinAlgHom_bijective`, `WeylAlgebra.associatedGradedBernsteinEquiv`, `WeylAlgebra.associatedGradedBernsteinEquiv_def`, `WeylAlgebra.map_homogeneousSubmodule_associatedGradedBernsteinEquiv`: canonical graded polynomial algebra isomorphism onto `AssociatedGraded (bernsteinFiltration K σ)`.
- `WeylAlgebra.mvPolySumLinearEquiv`, `WeylAlgebra.pbwBasis`, `WeylAlgebra.bernsteinFiltrationBasis`, `WeylAlgebra.bernsteinIndexEquivSym`, `WeylAlgebra.card_bernsteinIndex`, `WeylAlgebra.finrank_bernsteinFiltration`, `WeylAlgebra.finrank_bernsteinFiltration_symm`: characteristic-zero PBW bases and binomial dimension formulas.
- `WeylAlgebra.instIsDomainAssociatedGradedBernstein`, `WeylAlgebra.instIsDomain`, `WeylAlgebra.instIsNoetherianRingAssociatedGradedBernstein`, `WeylAlgebra.instIsNoetherianRing`, `WeylAlgebra.instIsNoetherianRingMulOpposite`, `WeylAlgebra.ringKrullDim_associatedGradedBernstein`: domain, left/right Noetherianity, and Krull dimension `2 * Fintype.card σ`.

**Literature-linked results**

- *theorem, exact match* — Proves the binomial dimension formula dim_K B_m = C(2n + m, m), bijectivity of the symbol isomorphism onto MvPolynomial (σ ⊕ σ) K, and Krull dimension 2n of gr^B. (3 declarations; Bernstein 1971; Björk 1979; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### Bernstein Module Filtrations, Joseph's Lemma, and Bernstein's Inequality

`PaperLib.AlgebraicGeometry.DModules.BernsteinFiltration.Inequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinFiltration/Inequality.lean) · 19 public theorems · 7 definitions · 423 lines

This module defines Bernstein module filtrations `WeylAlgebra.IsBernsteinFiltration` on left `WeylAlgebra k σ`-modules (and their equivalence with `IsModuleFiltration`), proves Joseph's injectivity lemma (`WeylAlgebra.josephMap_injective`) and Bernstein's polynomial growth exponent inequality (`WeylAlgebra.bernstein_inequality_growth`) in characteristic zero, and constructs the positive-characteristic counterexample `WeylAlgebra.CharPTruncatedPoly` over `ZMod p`.

**Main declarations**

- `WeylAlgebra.prevMod`, `WeylAlgebra.IsBernsteinFiltration`, `WeylAlgebra.isBernsteinFiltration_iff_isModuleFiltration`, `WeylAlgebra.IsBernsteinFiltration.of_generators`, `WeylAlgebra.not_isBernsteinFiltration_const_one`: module filtrations compatible with the multivariate Bernstein filtration and a `[Nontrivial k]` negative witness.
- `WeylAlgebra.josephMap`, `WeylAlgebra.josephMap_injective`, `WeylAlgebra.choose_le_finrank_mul_finrank`, `WeylAlgebra.choose_le_finrank_sq`, `WeylAlgebra.pow_le_factorial_mul_choose`, `WeylAlgebra.bernstein_inequality_growth`: Joseph's injectivity lemma and Bernstein's growth exponent inequality.
- `WeylAlgebra.CharPTruncatedPoly`, `WeylAlgebra.charPTruncatedMulX`, `WeylAlgebra.charPTruncatedDeriv`, `WeylAlgebra.isWeylPair_charPTruncated`, `WeylAlgebra.charPTruncatedEndAlgHom`, `WeylAlgebra.finrank_charPTruncatedPoly`, `WeylAlgebra.charP_counterexample_bernstein_inequality`: positive-characteristic failure of Bernstein's inequality over `ZMod p`.

**Literature-linked results**

- *theorem, exact match* — Proves Joseph's injectivity lemma, Bernstein's characteristic-zero growth inequality dim_K Γ_k ≥ c k^n, and failure of Bernstein's inequality in positive characteristic. (4 declarations; Bernstein 1971; Bernstein 1972; Björk 1979)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*


### Existence, Uniqueness, and Explicit Examples of the Bernstein–Sato Polynomial

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/Existence.lean) · 16 public theorems · 3 definitions · 518 lines

This module proves Bernstein's existence theorem (`WeylAlgebra.bernsteinSatoIdeal_ne_bot`) in characteristic zero from Artinianity of `ParametricFsModule K σ f`, establishes the unit dichotomy (`WeylAlgebra.bernsteinSatoIdeal_eq_top_iff_isUnit`, `WeylAlgebra.bernsteinSatoIdeal_ne_top_iff`) via specialization at `s = -1`, derives monicity, generation, divisibility, and uniqueness of `WeylAlgebra.bernsteinSatoPolynomial`, and computes explicit functional identities and Bernstein–Sato polynomials for nonzero constants, coordinate variables, and coordinate powers.

**Main declarations**

- `WeylAlgebra.bernsteinSatoIdeal_ne_bot`: nonvanishing of `bernsteinSatoIdeal K σ f` in characteristic zero.
- `WeylAlgebra.bernsteinSatoIdeal_eq_top_iff_isUnit`, `WeylAlgebra.bernsteinSatoIdeal_ne_top_iff`: unit dichotomy and properness criterion via specialization at `s = -1`.
- `WeylAlgebra.monic_bernsteinSatoPolynomial`, `WeylAlgebra.bernsteinSatoPolynomial_ne_zero`, `WeylAlgebra.span_bernsteinSatoPolynomial`, `WeylAlgebra.bernsteinSatoPolynomial_mem_bernsteinSatoIdeal`, `WeylAlgebra.bernsteinSatoPolynomial_dvd_iff`, `WeylAlgebra.eq_bernsteinSatoPolynomial_of_monic_of_span`: monicity, ideal generation, divisibility characterization, and uniqueness of `bernsteinSatoPolynomial K σ f`.
- `WeylAlgebra.D_smul_fsShiftGen_X`, `WeylAlgebra.D_pow_smul_fsShiftGen_X_pow`, `WeylAlgebra.bernsteinSatoPolynomial_C`, `WeylAlgebra.bernsteinSatoPolynomial_X`, `WeylAlgebra.eval_neg_one_bernsteinSatoPolynomial_X`, `WeylAlgebra.bernsteinSatoPolynomial_X_pow_dvd`, `WeylAlgebra.exists_nontrivial_bernsteinSatoIdeal_mem_and_notMem`: explicit identities, Bernstein–Sato computations, and a concrete nontrivial witness.

**Literature-linked results**

- *theorem, exact match* — Proves Bernstein's existence theorem (b_f(s) ≠ 0 in characteristic zero), unit characterization of b_f = 1, monic generation, and explicit monomial b-function formulas. (6 declarations; Bernstein 1972; Kashiwara 1976; Björk 1979)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*


### Local Bernstein–Sato Ideals, Coordinate Invariance, and Homogeneous Origin Theorem

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.Local` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/Local.lean) · 39 public theorems · 6 definitions · 974 lines

Flags: 1 formalization caveat

This module develops the pointwise local Bernstein–Sato ideal `WeylAlgebra.localBernsteinSatoIdeal` and local Bernstein–Sato polynomial `WeylAlgebra.localBernsteinSatoPolynomial` of `f : MvPolynomial σ K` at `x : σ → K`, proving containment of `bernsteinSatoIdeal`, nonvanishing in characteristic zero, monicity/uniqueness, global divisibility, the pointwise nonvanishing dichotomy, `(X + 1)` divisibility, reindexing/scalar/translation/linear coordinate invariance, and equality with the global Bernstein–Sato ideal/polynomial at `0` for homogeneous polynomials.

**Main declarations**

- `WeylAlgebra.localBernsteinSatoIdeal`, `WeylAlgebra.localBernsteinSatoPolynomial`, `WeylAlgebra.mem_localBernsteinSatoIdeal_iff`, `WeylAlgebra.mem_localBernsteinSatoIdeal_poly_iff`, `WeylAlgebra.bernsteinSatoIdeal_le_localBernsteinSatoIdeal`, `WeylAlgebra.localBernsteinSatoIdeal_ne_bot`, `WeylAlgebra.monic_localBernsteinSatoPolynomial`, `WeylAlgebra.span_localBernsteinSatoPolynomial`, `WeylAlgebra.localBernsteinSatoPolynomial_dvd_iff`, `WeylAlgebra.localBernsteinSatoPolynomial_dvd_bernsteinSatoPolynomial`.
- `WeylAlgebra.localBernsteinSatoIdeal_eq_top_iff`, `WeylAlgebra.localBernsteinSatoPolynomial_eq_one_iff`, `WeylAlgebra.X_add_one_dvd_of_mem_localBernsteinSatoIdeal`, `WeylAlgebra.localBernsteinSatoPolynomial_X`, `WeylAlgebra.exists_nontrivial_localBernsteinSatoPolynomial_witness`.
- `WeylAlgebra.localBernsteinSatoIdeal_rename`, `WeylAlgebra.localBernsteinSatoIdeal_smul`, `WeylAlgebra.translatePolyAlgHom`, `WeylAlgebra.localBernsteinSatoIdeal_translate`, `WeylAlgebra.linCoordAlgHom`, `WeylAlgebra.localBernsteinSatoIdeal_linCoord`, `WeylAlgebra.localBernsteinSatoIdeal_zero_of_isHomogeneous`, `WeylAlgebra.localBernsteinSatoPolynomial_zero_of_isHomogeneous`.

**Literature-linked results**

- *theorem, close match* — Proves local b-function existence, divisibility of the global b-function, divisibility by s + 1 at zeros of f, affine coordinate invariance, and equality b_{f,0} = b_f for homogeneous polynomials. (5 declarations; Kashiwara 1976; Yano 1978; Bahloul & Ôaku 2009)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*; [Yano 1978](https://doi.org/10.2977/prims/1195189282), *On the Theory of b-Functions*; [Bahloul & Ôaku 2009](https://doi.org/10.1016/j.jsc.2009.06.004), *Local Bernstein–Sato ideals: Algorithm and examples*


### Smooth-Slice and Localized Triangular Shear Invariance for Local Bernstein–Sato Ideals

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.LocalSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/LocalSlice.lean) · 11 public theorems · 15 definitions · 1,473 lines

This module proves invariance of the pointwise local Bernstein–Sato ideal `WeylAlgebra.localBernsteinSatoIdeal` and polynomial `WeylAlgebra.localBernsteinSatoPolynomial` under localized triangular shears along a smooth base `Localization.Away h`, establishing part (5) of the local Bernstein–Sato theorem:

- **Pointwise evaluation on `Localization.Away h`**: `WeylAlgebra.evalAway` lifts `MvPolynomial.eval y₀` to a `K`-algebra homomorphism `Localization.Away h →ₐ[K] K` whenever `MvPolynomial.eval y₀ h ≠ 0`.
- **Localized triangular shear**: given `h : MvPolynomial τ K` and `θ : σ → Localization.Away h`, `WeylAlgebra.localizedShearAlgHom h θ` is the `K`-algebra homomorphism `MvPolynomial (τ ⊕ σ) K →ₐ[K] MvPolynomial σ (Localization.Away h)` sending `X (Sum.inl i) ↦ C (algebraMap _ _ (X i))` and `X (Sum.inr a) ↦ X a + C (θ a)`.
- **Smooth-slice and localized-shear invariance**: whenever `MvPolynomial.eval y₀ h ≠ 0`, `u : (Localization.Away h)ˣ`, and `localizedShearAlgHom h θ F = C (u : _) * map (algebraMap K _) f`, setting `x₀ := Sum.elim y₀ (fun a ↦ s₀ a + evalAway y₀ hy₀ (θ a))`, we prove `localBernsteinSatoIdeal K (τ ⊕ σ) F x₀ = localBernsteinSatoIdeal K σ f s₀` and `localBernsteinSatoPolynomial K (τ ⊕ σ) F x₀ = localBernsteinSatoPolynomial K σ f s₀`, together with the product specialization `F = rename Sum.inl h * rename Sum.inr f` (`θ = 0`).

**Main declarations**

- `WeylAlgebra.evalAway`, `WeylAlgebra.evalAway_def`, `WeylAlgebra.evalAway_algebraMap`.
- `WeylAlgebra.localizedShearAlgHom`, `WeylAlgebra.localizedShearAlgHom_def`, `WeylAlgebra.localizedShearAlgHom_X_inl`, `WeylAlgebra.localizedShearAlgHom_X_inr`, `WeylAlgebra.eval_evalAway_localizedShearAlgHom`.
- `WeylAlgebra.localBernsteinSatoIdeal_localizedShear`, `WeylAlgebra.localBernsteinSatoPolynomial_localizedShear`, `WeylAlgebra.localBernsteinSatoIdeal_mul_smooth`, `WeylAlgebra.localBernsteinSatoPolynomial_mul_smooth`, `WeylAlgebra.exists_nontrivial_localBernsteinSato_localizedShear_witness`.

**Literature-linked results**

- *theorem, close match* — Proves invariance of the local Bernstein–Sato ideal and polynomial under localized triangular shears and multiplication by nonvanishing smooth factors. (4 declarations; Kashiwara 1976; Yano 1978; Bahloul & Ôaku 2009)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Yano 1978](https://doi.org/10.2977/prims/1195189282), *On the Theory of b-Functions*; [Bahloul & Ôaku 2009](https://doi.org/10.1016/j.jsc.2009.06.004), *Local Bernstein–Sato ideals: Algorithm and examples*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*


### Bi-Twisted Localized `D`-Modules and Parametric Meromorphic Modules

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.Meromorphic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/Meromorphic.lean) · 74 public theorems · 29 definitions · 1,284 lines

This module develops rank-one bi-twisted localized `D`-modules `WeylAlgebra.BiTwistedLoc S σ s₁ s₂ f g` over `Localization.Away (f * g)` modeling `u · f^{s₁} g^{s₂}` with logarithmic connection `∇_i = ∂_i + s₁ (∂_i f / f) + s₂ (∂_i g / g)`, scalar functoriality, congruence, factor-swap, unit-reduction, exponent-shift equivalences (`f^k`, `g^{-k}`, `(f / g)^k`), common-factor localization maps, the pole-order holonomic filtration `biTwistedPoleFiltration`, and the parametric meromorphic `D`-module `WeylAlgebra.ParametricMeromorphicModule K σ α f g` modeling `f^s g^{-(s + α)}` over `WeylAlgebra (RatFunc K) σ` with its generators and finiteness properties.

**Main declarations**

- `WeylAlgebra.BiTwistedLoc`, `WeylAlgebra.biLogDeriv₁`, `WeylAlgebra.biLogDeriv₂`, `WeylAlgebra.biTwistedConn`, `WeylAlgebra.isWeylPair_biTwisted`, `WeylAlgebra.toBiTwistedLocEndAlgHom`, `WeylAlgebra.biTwistedLocZeroLinearEquiv`.
- `WeylAlgebra.BiTwistedLoc.mapScalars`, `WeylAlgebra.BiTwistedLoc.mapScalars_weylSMul`, `WeylAlgebra.BiTwistedLoc.mapScalars_injective`, `WeylAlgebra.BiTwistedLoc.congr`, `WeylAlgebra.BiTwistedLoc.swapLinearEquiv`, `WeylAlgebra.BiTwistedLoc.unitRightLinearEquiv`, `WeylAlgebra.BiTwistedLoc.shiftFLinearEquiv`, `WeylAlgebra.BiTwistedLoc.shiftGInvLinearEquiv`, `WeylAlgebra.BiTwistedLoc.shiftRatioLinearEquiv`, `WeylAlgebra.BiTwistedLoc.commonFactorMap`.
- `WeylAlgebra.biTwistedPoleFiltration`, `WeylAlgebra.isBernsteinFiltration_biTwistedPoleFiltration`, `WeylAlgebra.iSup_biTwistedPoleFiltration_eq_top`, `WeylAlgebra.isHolonomic_biTwistedLoc`.
- `WeylAlgebra.ParametricMeromorphicModule`, `WeylAlgebra.meroGen`, `WeylAlgebra.meroFGen`, `WeylAlgebra.meroFPowGen`, `WeylAlgebra.meroGPowGen`, `WeylAlgebra.meroRatioGen`, `WeylAlgebra.meroRatioPowGen`, `WeylAlgebra.isHolonomic_parametricMeromorphicModule`, `WeylAlgebra.isNoetherian_parametricMeromorphicModule`, `WeylAlgebra.isArtinian_parametricMeromorphicModule`, `WeylAlgebra.moduleFinite_parametricMeromorphicModule`, `WeylAlgebra.nontrivial_parametricMeromorphicModule`.

**Literature-linked results**

- *theorem, close match* — Proves holonomicity and finite length (simultaneous Noetherianity and Artinianity) of parametric meromorphic Weyl modules in characteristic zero. (4 declarations; Bernstein 1972; Kashiwara 1976; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*; [Mebkhout & Narváez-Macarro 1991](https://doi.org/10.24033/asens.1627), *La théorie du polynôme de Bernstein-Sato pour les algèbres de Tate et de Dwork-Monsky-Washnitzer*


### Meromorphic Bernstein–Sato Structural Properties and Explicit Computations

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.MeromorphicExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/MeromorphicExistence.lean) · 25 public theorems · 13 definitions · 1,379 lines

Structural properties and explicit computations for `WeylAlgebra.meromorphicBSIdeal`, `WeylAlgebra.meromorphicRatioBSIdeal`, and `WeylAlgebra.takeuchiMeromorphicBSIdeal` from `PaperLib.AlgebraicGeometry.DModules.BernsteinSato.MeromorphicIdeal`:

- **Unit reductions**: when `IsUnit g`, both `meromorphicBSIdeal` and `meromorphicRatioBSIdeal` equal `bernsteinSatoIdeal`; when `IsUnit f`, `meromorphicBSIdeal` is `⊤`.
- **Univariate coprime existence**: for `[Subsingleton σ]` and `IsRelPrime f g` in characteristic zero, both `meromorphicBSIdeal` and `meromorphicRatioBSIdeal` are nonzero.
- **Specialization at `s = -1`**: if `f ≠ 0`, `g ≠ 0`, and `∀ k, ¬ f ∣ g ^ k`, then every `b ∈ meromorphicBSIdeal K σ α f g` vanishes at `-1` (`X + 1 ∣ meromorphicBSPolynomial`).
- **Separated variables**: `bernsteinSatoIdeal K σ₁ f` embeds into `meromorphicBSIdeal K (σ₁ ⊕ σ₂) α (rename Sum.inl f) (rename Sum.inr g)`, with equality whenever `g` has a nonvanishing point (in particular `g ≠ 0` over `[Infinite K]`).
- **Explicit witnesses**: `b^0_{x_i / x_j}(s) = s + 1` (`i ≠ j`), `ℐ^1_{x_i / x_i} = ⊥`, and `ℐ_{f / f, α} = ℐ_{f / f, α}^{\mathrm{mero}} = ⊤`.

**Main declarations**

- `WeylAlgebra.meromorphicBSIdeal_of_isUnit_right`, `WeylAlgebra.meromorphicBSPolynomial_of_isUnit_right`, `WeylAlgebra.meromorphicRatioBSIdeal_of_isUnit_right`, `WeylAlgebra.meromorphicRatioBSPolynomial_of_isUnit_right`, `WeylAlgebra.meromorphicBSIdeal_of_isUnit_left`, `WeylAlgebra.meromorphicBSPolynomial_of_isUnit_left`, `WeylAlgebra.meromorphicBSIdeal_one_left`, `WeylAlgebra.meromorphicBSPolynomial_one_left`, `WeylAlgebra.meromorphicBSIdeal_ne_bot_of_isRelPrime`, `WeylAlgebra.meromorphicRatioBSIdeal_ne_bot_of_isRelPrime`.
- `WeylAlgebra.exists_mul_eq_eval_neg_one_smul_pow_of_mem_meromorphicBSIdeal`, `WeylAlgebra.eval_neg_one_eq_zero_of_mem_meromorphicBSIdeal`, `WeylAlgebra.X_add_one_dvd_of_mem_meromorphicBSIdeal`, `WeylAlgebra.X_add_one_dvd_meromorphicBSPolynomial`, `WeylAlgebra.eval_neg_one_eq_zero_of_isCoprime`.
- `WeylAlgebra.bernsteinSatoIdeal_le_meromorphicBSIdeal_separated`, `WeylAlgebra.meromorphicBSPolynomial_separated_dvd_bernsteinSatoPolynomial`, `WeylAlgebra.meromorphicBSIdeal_separated_eq_of_eval_ne_zero`, `WeylAlgebra.meromorphicBSIdeal_separated_eq`, `WeylAlgebra.meromorphicBSPolynomial_separated_eq`.
- `WeylAlgebra.meromorphicBSPolynomial_X_ne`, `WeylAlgebra.meromorphicBSIdeal_X_self_one_eq_bot`, `WeylAlgebra.meromorphicRatioBSIdeal_self_eq_top`, `WeylAlgebra.takeuchiMeromorphicBSIdeal_self_eq_top`, `WeylAlgebra.exists_nontrivial_meromorphicBS_witnesses`.

**Literature-linked results**

- *theorem, close match* — Establishes unit reductions to classical b-functions, coprime nonvanishing, s + 1 divisibility, separated-variable product identities, and common-factor vanishing. (5 declarations; Bernstein 1972; Kashiwara 1976; Yano 1978)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*; [Yano 1978](https://doi.org/10.2977/prims/1195189282), *On the Theory of b-Functions*


### Meromorphic Bernstein–Sato Ideals and Unconditional Existence

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.MeromorphicIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/MeromorphicIdeal.lean) · 42 public theorems · 8 definitions · 862 lines

Flags: 2 formalization caveats

This module defines the global meromorphic Bernstein–Sato ideal `WeylAlgebra.meromorphicBSIdeal`, the ratio meromorphic ideal `WeylAlgebra.meromorphicRatioBSIdeal`, and Takeuchi's higher-order meromorphic Bernstein–Sato ideal `WeylAlgebra.takeuchiMeromorphicBSIdeal` together with their normalized monic generators (`WeylAlgebra.meromorphicBSPolynomial`, `WeylAlgebra.meromorphicRatioBSPolynomial`, `WeylAlgebra.takeuchiMeromorphicBSPolynomial`).

**Main declarations**

- `WeylAlgebra.meromorphicBSIdeal`, `WeylAlgebra.meromorphicRatioBSIdeal`, `WeylAlgebra.takeuchiMeromorphicBSIdeal`, `WeylAlgebra.meromorphicBSPolynomial`, `WeylAlgebra.meromorphicRatioBSPolynomial`, `WeylAlgebra.takeuchiMeromorphicBSPolynomial`, together with `_def`, `mem_*_iff`, `span_*`, `*_dvd_iff`, `monic_*`, and uniqueness lemmas.
- `WeylAlgebra.meromorphicBSIdeal_le_meromorphicRatioBSIdeal`, `WeylAlgebra.meromorphicRatioBSIdeal_le_takeuchiMeromorphicBSIdeal`, `WeylAlgebra.meromorphicBSIdeal_shift_le_meromorphicRatioBSIdeal`, and the corresponding polynomial divisibilities.
- `WeylAlgebra.takeuchiMeromorphicBSIdeal_ne_bot`, `WeylAlgebra.exists_gPow_functional_equation_of_mem_takeuchi`, `WeylAlgebra.exists_gPow_functional_equation`, `WeylAlgebra.meromorphicBSIdeal_ne_bot_of_isCoprime`, `WeylAlgebra.meromorphicRatioBSIdeal_ne_bot_of_isCoprime`.

**Literature-linked results**

- *theorem, close match* — Proves unconditional nonvanishing of higher-order meromorphic Bernstein–Sato ideals via Artinianity of ParametricMeromorphicModule and coprime monicity. (4 declarations; Bernstein 1972; Kashiwara 1976; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*; [Bahloul & Ôaku 2009](https://doi.org/10.1016/j.jsc.2009.06.004), *Local Bernstein–Sato ideals: Algorithm and examples*


### Parametric `f^s`-Modules and Holonomicity of Localized and Parametric `D`-Modules

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.ParametricHolonomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/ParametricHolonomic.lean) · 42 public theorems · 14 definitions · 565 lines

Flags: 1 formalization caveat

This module defines the parametric `f^s`-module `WeylAlgebra.ParametricFsModule K σ f` over `WeylAlgebra (RatFunc K) σ`, its generators `fsGen`, `fsShiftGen`, `fsPowGen`, the parametric operator subalgebra `WeylAlgebra.parametricSubalgebra`, the Bernstein–Sato ideal `WeylAlgebra.bernsteinSatoIdeal`, and the Bernstein–Sato polynomial `WeylAlgebra.bernsteinSatoPolynomial`, and establishes pole-order holonomic filtrations and holonomicity (hence Noetherianity, Artinianity, and finite generation in characteristic zero) for `TwistedLoc F σ s f`, `Localization.Away f`, and `ParametricFsModule K σ f`.

**Main declarations**

- `WeylAlgebra.ParametricFsModule`, `WeylAlgebra.fsGen`, `WeylAlgebra.fsShiftGen`, `WeylAlgebra.fsPowGen`, `WeylAlgebra.ofMvPolynomialX_map_smul_fsPowGen`: parametric `f^s`-module and its power generators.
- `WeylAlgebra.polyToRatFuncWeylAlgHom`, `WeylAlgebra.parametricSubalgebra`, `WeylAlgebra.parametricSubalgebra_eq_adjoin`, `WeylAlgebra.bernsteinSatoIdeal`, `WeylAlgebra.bernsteinSatoPolynomial`: parametric operator subalgebra, Bernstein–Sato ideal, and Bernstein–Sato polynomial.
- `WeylAlgebra.isHolonomic_twistedLoc`, `WeylAlgebra.locPoleFiltration`, `WeylAlgebra.isHolonomicFiltration_locPoleFiltration`, `WeylAlgebra.isHolonomic_localizationAway`, `WeylAlgebra.isNoetherian_localizationAway`, `WeylAlgebra.isArtinian_localizationAway`, `WeylAlgebra.moduleFinite_localizationAway`: pole-order holonomic filtration and finiteness properties for `Localization.Away f`.
- `WeylAlgebra.parametricPoleFiltration`, `WeylAlgebra.isHolonomicFiltration_parametricPoleFiltration`, `WeylAlgebra.isHolonomic_parametricFsModule`, `WeylAlgebra.isNoetherian_parametricFsModule`, `WeylAlgebra.isArtinian_parametricFsModule`, `WeylAlgebra.moduleFinite_parametricFsModule`: pole-order holonomic filtration and finiteness properties for `ParametricFsModule K σ f`.

**Literature-linked results**

- *theorem, exact match* — Proves Bernstein's key holonomicity and Artinian finite-length theorem for K(s)[x, f⁻¹] f^s over WeylAlgebra (RatFunc K) σ. (4 declarations; Bernstein 1972; Björk 1979; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*


### Coordinate-Free Bernstein–Sato Ideals and Functoriality

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.Smooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/Smooth.lean) · 62 public theorems · 15 definitions · 1,438 lines

Flags: 2 formalization caveats

This module develops the coordinate-free Bernstein–Sato ideal and polynomial using `DifferentialOperator.derivationMulSubalgebra` and `DifferentialOperator.evalBaseScalar`, proves functoriality along formally étale morphisms, localization, algebra isomorphisms, and base change, and establishes finite basic-open descent and scheme-level gluing over Noetherian base rings.

**Main declarations**

- `DifferentialOperator.evalBaseScalar`, `DifferentialOperator.evalBaseScalar_eq_sum`, `DifferentialOperator.evalBaseScalar_map_smul`, `DifferentialOperator.map_evalBaseScalar`, `DifferentialOperator.evalBaseScalar_map_baseChange`: scalar evaluation API for operator polynomials.
- `DifferentialOperator.endSubalgebraEtaleAlgHom`, `DifferentialOperator.derivationMulSubalgebraEtaleAlgHom`, `DifferentialOperator.derivationMulSubalgebraEquiv`, `DifferentialOperator.derivationMulSubalgebraBaseChangeAlgHom`: formally étale lifting, isomorphism transport, and base change of `derivationMulSubalgebra`.
- `DifferentialOperator.bernsteinSatoIdeal`, `DifferentialOperator.bernsteinSatoPolynomial`: coordinate-free Bernstein–Sato ideal and monic polynomial over commutative algebras, with unit/zero boundary behavior, étale/localization/base-change functoriality, and finite basic-open descent (`DifferentialOperator.mem_bernsteinSatoIdeal_of_localizationAway`).
- `AlgebraicGeometry.Scheme.bernsteinSatoIdeal`, `AlgebraicGeometry.Scheme.bernsteinSatoPolynomial`, `AlgebraicGeometry.Scheme.bernsteinSatoIdeal_eq_of_isAffine`, `AlgebraicGeometry.Scheme.bernsteinSatoIdeal_eq_iInf_of_iSup_eq_top`: scheme-level Bernstein–Sato ideal and monic polynomial, affine compatibility, and open-cover intersection formula.

**Literature-linked results**

- *theorem, close match* — Establishes formally étale functoriality, affine Spec compatibility, and open-cover intersection gluing of scheme-level Bernstein–Sato ideals. (4 declarations; Kashiwara 1976; Hotta, Takeuchi & Tanisaki 2007; Mebkhout & Narváez-Macarro 1991)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Kashiwara 1976](https://doi.org/10.1007/bf01390168), *B-functions and holonomic systems*; [Mebkhout & Narváez-Macarro 1991](https://doi.org/10.24033/asens.1627), *La théorie du polynôme de Bernstein-Sato pour les algèbres de Tate et de Dwork-Monsky-Washnitzer*


### Kimura's Theorem for the Bernstein–Sato Polynomial of Generic Symmetric Determinants

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.SymmetricDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/SymmetricDet.lean) · 7 public theorems · 23 definitions · 1,477 lines

This module completes the proof of Kimura's theorem over every characteristic-zero field `K`: for every `n : ℕ`, the Bernstein–Sato polynomial of the determinant `WeylAlgebra.genericSymDet K n` of the generic `n × n` symmetric matrix in `MvPolynomial (Sym2 (Fin n)) K` equals

**Main declarations**

- `WeylAlgebra.symDetBPoly_dvd_of_mem_bernsteinSatoIdeal`: lower divisibility — every polynomial in `bernsteinSatoIdeal K (Sym2 (Fin n)) (genericSymDet K n)` is divisible by `symDetBPoly K n`.
- `WeylAlgebra.bernsteinSatoIdeal_genericSymDet`: exact ideal identity `bernsteinSatoIdeal K (Sym2 (Fin n)) (genericSymDet K n) = Ideal.span {symDetBPoly K n}`.
- `WeylAlgebra.bernsteinSatoPolynomial_genericSymDet`: **Kimura's theorem** — `bernsteinSatoPolynomial K (Sym2 (Fin n)) (genericSymDet K n) = symDetBPoly K n`.
- `WeylAlgebra.bernsteinSatoPolynomial_genericSymDet_zero`, `WeylAlgebra.bernsteinSatoPolynomial_genericSymDet_one`, `WeylAlgebra.bernsteinSatoPolynomial_genericSymDet_two`: explicit specializations for `n = 0, 1, 2`.
- `WeylAlgebra.exists_nontrivial_bernsteinSatoIdeal_genericSymDet_mem_and_notMem`: explicit membership and non-membership example over `ℚ` for `n = 2`.

**Literature-linked results**

- *theorem, exact match* — Proves Sato–Shintani–Kimura's theorem that the Bernstein–Sato polynomial of the generic n × n symmetric determinant equals ∏_{j=0}^{n-1} (s + (j + 2)/2). (4 declarations; Sato & Kimura 1977; Sato & Shintani 1974; Howe & Umeda 1991)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Sato & Kimura 1977](https://doi.org/10.1017/s0027763000017633), *A classification of irreducible prehomogeneous vector spaces and their relative invariants*; [Sato & Shintani 1974](https://doi.org/10.2307/1970844), *On Zeta Functions Associated with Prehomogeneous Vector Spaces*; [Howe & Umeda 1991](https://doi.org/10.1007/bf01459261), *The Capelli identity, the double commutant theorem, and multiplicity-free actions*


### The Cayley–Capelli Identity and Upper Divisibility for Generic Symmetric Determinants

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.SymmetricDet.CayleyCapelli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/SymmetricDet/CayleyCapelli.lean) · 42 public theorems · 11 definitions · 1,477 lines

This module introduces the generic `n × n` symmetric matrix `WeylAlgebra.genericSymMatrix` over `MvPolynomial (Sym2 (Fin n)) R`, its determinant `WeylAlgebra.genericSymDet`, the symmetric Cayley–Capelli differential operator `WeylAlgebra.symDiffDet` in `WeylAlgebra K (Sym2 (Fin n))`, and the target Bernstein–Sato polynomial `WeylAlgebra.symDetBPoly K n`. By induction on `n` via bordered determinant expansion and matrix-congruence invariance, we establish the polynomial Cayley–Capelli identity

**Main declarations**

- `WeylAlgebra.genericSymMatrix`, `WeylAlgebra.genericSymDet`, `WeylAlgebra.genericSymMatrix_isSymm`, `WeylAlgebra.genericSymDet_zero`, `WeylAlgebra.genericSymDet_one`, `WeylAlgebra.genericSymDet_two`, `WeylAlgebra.genericSymDet_ne_zero`, `WeylAlgebra.aeval_genericSymDet`, `WeylAlgebra.eval_genericSymDet`: canonical generic symmetric matrix and determinant on `Sym2 (Fin n)`.
- `WeylAlgebra.ofMvPolynomialD`, `WeylAlgebra.symDiffMatrix`, `WeylAlgebra.symDiffDet`, `WeylAlgebra.symDiffDet_eq_sum`, `WeylAlgebra.symDiffDet_mem_parametricSubalgebra`: commutative differential polynomial embedding and the Cayley–Capelli differential determinant operator.
- `WeylAlgebra.symDetBPoly`, `WeylAlgebra.symDetBPoly_eq_prod_Icc`, `WeylAlgebra.monic_symDetBPoly`, `WeylAlgebra.natDegree_symDetBPoly`, `WeylAlgebra.eval_symDetBPoly_eq_zero_iff`: target monic `b`-function polynomial `∏_{j=1}^n (s + (j + 1) / 2)`.
- `WeylAlgebra.symDiffDet_smul_genericSymDet_pow`, `WeylAlgebra.mapScalars_smul_fsShiftGen_eq_of_forall_nat`, `WeylAlgebra.symDiffDet_smul_fsShiftGen_genericSymDet`, `WeylAlgebra.symDetBPoly_mem_bernsteinSatoIdeal`, `WeylAlgebra.bernsteinSatoPolynomial_genericSymDet_dvd`: polynomial and parametric Cayley–Capelli identities and upper divisibility of the Bernstein–Sato polynomial.

**Literature-linked results**

- *theorem, exact match* — Proves the symmetric Cayley–Capelli identity det(∂) det(X)^m = ∏_{j=0}^{n-1} (m - 1 + (j + 2)/2) det(X)^{m-1} and deduces upper divisibility of b_{det X}(s). (4 declarations; Howe & Umeda 1991; Sato & Kimura 1977; Sato & Shintani 1974)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Howe & Umeda 1991](https://doi.org/10.1007/bf01459261), *The Capelli identity, the double commutant theorem, and multiplicity-free actions*; [Sato & Kimura 1977](https://doi.org/10.1017/s0027763000017633), *A classification of irreducible prehomogeneous vector spaces and their relative invariants*; [Sato & Shintani 1974](https://doi.org/10.2307/1970844), *On Zeta Functions Associated with Prehomogeneous Vector Spaces*


### Weyl Algebra Scalar Base Change, Localization Modules, and Twisted Logarithmic Modules

`PaperLib.AlgebraicGeometry.DModules.BernsteinSato.TwistedLoc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/BernsteinSato/TwistedLoc.lean) · 53 public theorems · 14 definitions · 728 lines

This module develops functorial scalar base change for Weyl algebras (`WeylAlgebra.mapScalars`, `WeylAlgebra.mapScalarsAlgHom`), the left `WeylAlgebra R σ`-module structure on the localization `Localization.Away f` via extended partial derivations (`WeylAlgebra.locPderiv`), and rank-one twisted logarithmic `D`-modules `WeylAlgebra.TwistedLoc S σ s f` modeling `u · f^s` with logarithmic connection `∇_i = ∂_i + s (∂_i f / f)`, together with scalar-change functoriality, congruence, and power-shift linear equivalences.

**Main declarations**

- `WeylAlgebra.mapScalarsAlgHom`, `WeylAlgebra.mapScalars`, `WeylAlgebra.mapScalars_comp`: functorial base change of Weyl algebras along ring homomorphisms.
- `WeylAlgebra.locPderiv`, `WeylAlgebra.locPderiv_mk'_pow`, `WeylAlgebra.isWeylPair_localizationAway`, `WeylAlgebra.toLocalizationEndAlgHom`, `WeylAlgebra.instModuleLocalizationAway`, `WeylAlgebra.mvPolyToLocalizationLinearMap`: canonical left `WeylAlgebra R σ`-module structure on `Localization.Away f`.
- `WeylAlgebra.TwistedLoc`, `WeylAlgebra.logDeriv`, `WeylAlgebra.twistedMulX`, `WeylAlgebra.twistedConn`, `WeylAlgebra.isWeylPair_twisted`, `WeylAlgebra.toTwistedLocEndAlgHom`, `WeylAlgebra.instModuleWeylAlgebraTwistedLoc`, `WeylAlgebra.twistedLocZeroLinearEquiv`: rank-one twisted logarithmic `D`-module `u · f^s`.
- `WeylAlgebra.TwistedLoc.mapScalars`, `WeylAlgebra.TwistedLoc.mapScalars_weylSMul`, `WeylAlgebra.TwistedLoc.congr`, `WeylAlgebra.TwistedLoc.congr_algebraMap`, `WeylAlgebra.TwistedLoc.congr_mapScalars_pow`, `WeylAlgebra.TwistedLoc.shiftPowLinearEquiv`: functoriality, congruence, and integer-shift equivalences on `TwistedLoc`.

**Literature-linked results**

- *theorem, close match* — Establishes Weyl commutation relations for twisted logarithmic connections and integer exponent-shift isomorphisms f^k : TwistedLoc(s) ≃ TwistedLoc(s - k). (4 declarations; Bernstein 1972; Björk 1979; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*


### Flat Lie–Rinehart Connections, Filtered Enveloping Algebras, and Differential Operators

`PaperLib.AlgebraicGeometry.DModules.Connection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/Connection.lean) · 41 public theorems · 14 definitions · 860 lines

Building on `PaperLib.Algebra.LieRinehartAlgebra.Connection` and `PaperLib.Algebra.LieRinehartAlgebra.EnvelopingAlgebra`, this module connects covariant connections along a Lie–Rinehart `R`-algebra `(A, L)` and Rinehart's universal enveloping algebra `EnvelopingAlgebra R A L` to Grothendieck differential operators (`TauCeti.differentialOperators`), filtered-algebra theory (`PaperLib.RingTheory.FilteredAlgebra.Basic`), and the multivariate polynomial Weyl algebra (`WeylAlgebra k σ`).

**Main declarations**

- `LieRinehartAlgebra.Connection.smulCommutator_eq`, `LieRinehartAlgebra.Connection.mem_differentialOperators_one`, `LieRinehartAlgebra.Connection.IsHorizontalMap`, `LieRinehartAlgebra.Connection.horizontalSubmodule`, `LieRinehartAlgebra.flatConnectionEquivIsModule`, `LieRinehartAlgebra.invariantSubalgebra`.
- `LieRinehartAlgebra.EnvelopingAlgebra.moduleActionEquivFlatConnection`, `LieRinehartAlgebra.EnvelopingAlgebra.instGradedMonoidOrderFiltration`, `LieRinehartAlgebra.EnvelopingAlgebra.instIsRingFiltrationOrderFiltration`, `LieRinehartAlgebra.EnvelopingAlgebra.instIsExhaustiveOrderFiltration`, `LieRinehartAlgebra.EnvelopingAlgebra.hasCommutatorDegree_orderFiltration`, `LieRinehartAlgebra.EnvelopingAlgebra.instIsAlmostCommutativeOrderFiltration`, `LieRinehartAlgebra.EnvelopingAlgebra.toEndAlgHom`, `LieRinehartAlgebra.EnvelopingAlgebra.toEndAlgHom_mem_differentialOperators`.
- `LieRinehartAlgebra.pderivBasis`, `LieRinehartAlgebra.envelopingMvPolynomialEquivWeylAlgebra`, `LieRinehartAlgebra.nonFlatMvPolynomialConnection`, `LieRinehartAlgebra.exists_isFlat_and_not_isFlat_mvPolynomial`, `LieRinehartAlgebra.exists_isHorizontalMap_and_not_isHorizontalMap_mvPolynomial`, `LieRinehartAlgebra.hasseDeriv_two_notMem_range_toEndAlgHom_zmod_two`.

**Literature-linked results**

- *theorem, close match* — Proves that covariant derivatives are order-1 Grothendieck differential operators, almost-commutativity of Rinehart's order filtration, and the characteristic-2 Hasse–Schmidt separation from derivation-generated operators. (4 declarations; Rinehart 1963; Grothendieck & Dieudonné 1971; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Rinehart 1963](https://doi.org/10.1090/s0002-9947-1963-0154906-3), *Differential Forms on General Commutative Algebras*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Filtered Modules, Associated Graded Modules, and Functorial Filtrations

`PaperLib.AlgebraicGeometry.DModules.GoodFiltration.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/GoodFiltration/Basic.lean) · 55 public theorems · 19 definitions · 745 lines

For an increasing `ℕ`-indexed `R`-algebra filtration `F : ℕ → Submodule R A` (`[IsRingFiltration F (prev F)]`), this module establishes the foundational API for filtered `A`-modules `(M, Γ)`:

- Graded module pieces `GradedModulePiece Γ n`, associated graded modules `AssociatedGradedModule Γ`, principal symbols `modulePrincipalSymbol Γ n`, homogeneous module symbols `moduleSymbol Γ n`, exhaustivity (`IsExhaustiveModule`), shifted filtrations (`shiftModuleFiltration`), and bounded domination/equivalence (`IsModuleFiltrationDominated`, `AreBoundedlyEquivalent`).
- The canonical `Module (AssociatedGraded F) (AssociatedGradedModule Γ)` action (`gradedModuleSMul`, `gradedModuleAction`, `instModuleAssociatedGradedModule`) with `symbol_smul_moduleSymbol` and `smul_moduleSymbol_apply_add`.
- Good module filtrations (`IsGoodModuleFiltration`), filtered `A`-linear maps (`IsFilteredLinearMap`) with induced graded homomorphisms (`mapGradedModulePiece`, `mapAssociatedGradedModule`), and induced pullback/pushforward/subspace/quotient filtrations (`pullbackModuleFiltration`, `pushforwardModuleFiltration`, `subspaceFiltration`, `quotientFiltration`).

**Main declarations**

- `Algebra.Filtration.modulePrev`, `Algebra.Filtration.GradedModulePiece`, `Algebra.Filtration.AssociatedGradedModule`, `Algebra.Filtration.modulePrincipalSymbol`, `Algebra.Filtration.moduleSymbol`, `Algebra.Filtration.moduleSymbol_congr_deg`, `Algebra.Filtration.IsExhaustiveModule`, `Algebra.Filtration.isModuleFiltration`, `Algebra.Filtration.gradedModuleSMul`, `Algebra.Filtration.symbol_smul_moduleSymbol`, `Algebra.Filtration.smul_moduleSymbol_apply_add`.
- `Algebra.Filtration.shiftModuleFiltration`, `Algebra.Filtration.IsModuleFiltrationDominated`, `Algebra.Filtration.AreBoundedlyEquivalent`, `Algebra.Filtration.IsGoodModuleFiltration`, `Algebra.Filtration.IsFilteredLinearMap`, `Algebra.Filtration.mapAssociatedGradedModule`, `Algebra.Filtration.pullbackModuleFiltration`, `Algebra.Filtration.pushforwardModuleFiltration`, `Algebra.Filtration.subspaceFiltration`, `Algebra.Filtration.quotientFiltration`.

**Literature-linked results**

- *theorem, exact match* — Establishes equivalence relations for bounded filtration dominance and functoriality of associated graded module maps. (4 declarations; Hotta, Takeuchi & Tanisaki 2007; Björk 1979)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Characteristic Radical Invariance and Short-Exact Dimension Additivity

`PaperLib.AlgebraicGeometry.DModules.GoodFiltration.CharacteristicRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/GoodFiltration/CharacteristicRadical.lean) · 7 public theorems · 1 definitions · 309 lines

For an almost-commutative filtered `R`-algebra `(A, F)` (`[IsAlmostCommutative F]`) and a filtered `A`-module `(M, Γ)`, this module defines the characteristic radical ideal `characteristicRadical F Γ = √(Ann_{gr^F A}(gr^Γ M))` and proves:

- Filtration-independence of `characteristicRadical F Γ` across any two good `F`-module filtrations on `M` (`characteristicRadical_eq_of_isGoodModuleFiltration`).
- Identification and filtration-independence of `Module.supportDim` of `AssociatedGradedModule Γ` (`supportDim_associatedGradedModule_eq_ringKrullDim_quotient`, `supportDim_associatedGradedModule_eq_of_isGoodModuleFiltration`).
- Short-exact intersection identity for `characteristicRadical` and maximum formula for `Module.supportDim` over left Noetherian `AssociatedGraded F` (`characteristicRadical_eq_inf_of_shortExact`, `supportDim_associatedGradedModule_of_shortExact`).

**Main declarations**

- `Algebra.Filtration.characteristicRadical`, `Algebra.Filtration.characteristicRadical_eq_of_isGoodModuleFiltration`, `Algebra.Filtration.supportDim_associatedGradedModule_eq_ringKrullDim_quotient`, `Algebra.Filtration.supportDim_associatedGradedModule_eq_of_isGoodModuleFiltration`, `Algebra.Filtration.characteristicRadical_eq_inf_of_shortExact`, `Algebra.Filtration.supportDim_associatedGradedModule_of_shortExact`.

**Literature-linked results**

- *theorem, exact match* — Proves independence of the characteristic radical and support Krull dimension from the choice of good filtration and radical-intersection/dimension behavior in short exact sequences. (4 declarations; Hotta, Takeuchi & Tanisaki 2007; Björk 1979; Bernstein 1971)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### Stepwise Characterization, Bounded Equivalence, and Exactness of Good Filtrations

`PaperLib.AlgebraicGeometry.DModules.GoodFiltration.Equivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/GoodFiltration/Equivalence.lean) · 21 public theorems · 1 definitions · 658 lines

Building on `PaperLib.AlgebraicGeometry.DModules.GoodFiltration.Basic`, this module establishes the main structural equivalences for good module filtrations `IsGoodModuleFiltration F Γ`:

- Homogeneous generation of finitely generated associated graded modules (`exists_homogeneous_generators_of_finite`) and the stepwise finite-generator equivalence (`isGoodModuleFiltration_iff_exists_generators`).
- Existence of good filtrations precisely on finitely generated `A`-modules via the standard generator filtration (`stdModuleFiltration`, `isGoodModuleFiltration_stdModuleFiltration`, `exists_isGoodModuleFiltration_iff_moduleFinite`).
- Bounded domination (`exists_le_shift_of_isGoodModuleFiltration`) and mutual bounded equivalence (`areBoundedlyEquivalent_of_isGoodModuleFiltration`) of any two good filtrations.
- Submodule/quotient permanence (`isGoodModuleFiltration_pullback_of_injective`, `isGoodModuleFiltration_pushforward_of_surjective`) and associated-graded exactness (`exact_mapAssociatedGradedModule_pullback_pushforward`), together with positive and negative filtration witnesses on `R[X]`.

**Main declarations**

- `Algebra.Filtration.exists_homogeneous_generators_of_finite`, `Algebra.Filtration.isGoodModuleFiltration_iff_exists_generators`, `Algebra.Filtration.moduleFinite_of_isGoodModuleFiltration`, `Algebra.Filtration.stdModuleFiltration`, `Algebra.Filtration.isGoodModuleFiltration_stdModuleFiltration`, `Algebra.Filtration.exists_isGoodModuleFiltration_iff_moduleFinite`, `Algebra.Filtration.exists_le_shift_of_isGoodModuleFiltration`, `Algebra.Filtration.areBoundedlyEquivalent_of_isGoodModuleFiltration`, `Algebra.Filtration.isGoodModuleFiltration_pullback_of_injective`, `Algebra.Filtration.isGoodModuleFiltration_pushforward_of_surjective`, `Algebra.Filtration.exact_mapAssociatedGradedModule_pullback_pushforward`, `Algebra.Filtration.isGoodModuleFiltration_stdModuleFiltration_polynomial_one`, `Algebra.Filtration.not_isGoodModuleFiltration_const_top_polynomial`, `Algebra.Filtration.not_areBoundedlyEquivalent_std_const_top_polynomial`.

**Literature-linked results**

- *theorem, exact match* — Proves that finitely generated modules over Noetherian filtered rings admit good filtrations, any two good filtrations are boundedly equivalent, and subspaces/quotients inherit good filtrations. (6 declarations; Hotta, Takeuchi & Tanisaki 2007; Björk 1979)

**Sources**: [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*


### Hilbert–Bernstein Polynomials, Bernstein Multiplicity, and Holonomic Definitions

`PaperLib.AlgebraicGeometry.DModules.Holonomic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/Holonomic/Basic.lean) · 16 public theorems · 5 definitions · 380 lines

This module introduces Hilbert–Bernstein polynomials (`WeylAlgebra.HasHilbertBernsteinPoly`), proves uniqueness and the polynomial-degree Bernstein inequality `Fintype.card σ ≤ χ.natDegree ≤ 2 * Fintype.card σ` in characteristic zero, and defines the Bernstein multiplicity (`WeylAlgebra.bernsteinMultiplicity`), holonomic filtrations (`WeylAlgebra.IsHolonomicFiltration`), and holonomic left `WeylAlgebra K σ`-modules (`WeylAlgebra.IsHolonomic`).

**Main declarations**

- `WeylAlgebra.HasHilbertBernsteinPoly`, `WeylAlgebra.hasHilbertBernsteinPoly_def`, `WeylAlgebra.hasHilbertBernsteinPoly_iff`, `WeylAlgebra.HasHilbertBernsteinPoly.unique`: Hilbert–Bernstein polynomials attached to `K`-filtrations and their uniqueness.
- `WeylAlgebra.leadingCoeff_pos_of_eventually_nonneg`, `WeylAlgebra.stdGenEval`, `WeylAlgebra.stdGenEval_apply`, `WeylAlgebra.range_stdGenEval`: positivity of leading coefficients for eventually nonnegative rational polynomials and evaluation of `bernsteinFiltration K σ k`-tuples on finite generator families.
- `WeylAlgebra.HasHilbertBernsteinPoly.bernstein_inequality`, `WeylAlgebra.HasHilbertBernsteinPoly.natDegree_le_two_mul_card`: Bernstein's polynomial degree inequality `card σ ≤ χ.natDegree ≤ 2 * card σ`.
- `WeylAlgebra.bernsteinMultiplicity`, `WeylAlgebra.bernsteinMultiplicity_def`, `WeylAlgebra.bernsteinMultiplicity_zero`, `WeylAlgebra.bernsteinMultiplicity_add`, `WeylAlgebra.bernsteinMultiplicity_eq_zero_of_natDegree_lt`: Bernstein multiplicity `n! * χ.coeff n` and basic algebraic properties.
- `WeylAlgebra.IsHolonomicFiltration`, `WeylAlgebra.isHolonomicFiltration_def`, `WeylAlgebra.isHolonomicFiltration_iff`, `WeylAlgebra.IsHolonomic`, `WeylAlgebra.isHolonomic_def`, `WeylAlgebra.isHolonomic_iff`: holonomic filtrations and holonomic left `WeylAlgebra K σ`-modules.

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness of the Hilbert–Bernstein polynomial and Bernstein's inequality n ≤ deg χ ≤ 2n for nonzero Weyl-algebra modules in characteristic zero. (3 declarations; Bernstein 1971; Bernstein 1972; Björk 1979)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*


### Finite Length and Abelian Closure of Holonomic Modules over the Weyl Algebra

`PaperLib.AlgebraicGeometry.DModules.Holonomic.FiniteLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/Holonomic/FiniteLength.lean) · 7 public theorems · 0 definitions · 557 lines

This module establishes the quantitative submodule chain-length bound `r ^ 2 ≤ 9 ^ card σ * (2 * card σ).factorial * C ^ 2` for holonomic filtrations over `WeylAlgebra K σ` in characteristic zero, deduces simultaneous Noetherianity, Artinianity (finite length), and finite generation (`IsHolonomic.isNoetherian`, `IsHolonomic.isArtinian`, `IsHolonomic.moduleFinite`), and proves full abelian two-out-of-three closure under submodules, quotients, and extensions (`IsHolonomic.of_injective`, `IsHolonomic.of_surjective`, `isHolonomic_iff_of_shortExact`).

**Main declarations**

- `WeylAlgebra.strictMono_chain_bound_of_isHolonomicFiltration`: quantitative bound on the length of any strictly ascending chain of `WeylAlgebra K σ`-submodules in a module with a holonomic filtration.
- `WeylAlgebra.IsHolonomic.isNoetherian`, `WeylAlgebra.IsHolonomic.isArtinian`, `WeylAlgebra.IsHolonomic.moduleFinite`: Noetherian, Artinian (finite length), and finitely generated properties of holonomic modules.
- `WeylAlgebra.IsHolonomic.of_injective`, `WeylAlgebra.IsHolonomic.of_surjective`, `WeylAlgebra.isHolonomic_iff_of_shortExact`: closure of holonomic modules under submodules, quotients, and extensions in short exact sequences.

**Literature-linked results**

- *theorem, exact match* — Proves Bernstein's chain-length bound, deducing that holonomic Weyl-algebra modules have finite length (Noetherian and Artinian) and form a Serre subcategory closed under extensions. (5 declarations; Bernstein 1971; Bernstein 1972; Björk 1979; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*; [Bernstein 1972](https://doi.org/10.1007/bf01077645), *The analytic continuation of generalized functions with respect to a parameter*


### Multiplicity Invariance, Exactness, and the Canonical Holonomic Polynomial Module

`PaperLib.AlgebraicGeometry.DModules.Holonomic.Multiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/Holonomic/Multiplicity.lean) · 18 public theorems · 0 definitions · 574 lines

This module develops invariance of Bernstein multiplicity across boundedly equivalent filtrations (`WeylAlgebra.bernsteinMultiplicity_eq_of_boundedly_equivalent`), integrality and positivity via forward differences (`WeylAlgebra.exists_nat_bernsteinMultiplicity`, `WeylAlgebra.exists_pos_nat_bernsteinMultiplicity`), and exactness and additivity along strictly filtered short exact sequences (`WeylAlgebra.finrank_eq_add_of_strict_shortExact`, `WeylAlgebra.hasHilbertBernsteinPoly_of_strict_shortExact_left_right`, `WeylAlgebra.hasHilbertBernsteinPoly_of_strict_shortExact_mid_left`, `WeylAlgebra.hasHilbertBernsteinPoly_of_strict_shortExact_mid_right`, `WeylAlgebra.bernsteinMultiplicity_add_of_strict_shortExact`). It concludes with the canonical left `WeylAlgebra K σ`-module structure on `MvPolynomial σ K`, proving its simplicity in characteristic zero and multiplicity-`1` holonomicity, contrasted with the non-holonomicity of `WeylAlgebra K σ` as a left module over itself when `[Nonempty σ]`.

**Main declarations**

- `WeylAlgebra.bernsteinMultiplicity_eq_of_boundedly_equivalent`, `WeylAlgebra.exists_nat_bernsteinMultiplicity`, `WeylAlgebra.exists_pos_nat_bernsteinMultiplicity`: multiplicity invariance across boundedly equivalent filtrations, integrality, and strict positivity for nontrivial modules.
- `WeylAlgebra.finrank_eq_add_of_strict_shortExact`, `WeylAlgebra.hasHilbertBernsteinPoly_of_strict_shortExact_left_right`, `WeylAlgebra.hasHilbertBernsteinPoly_of_strict_shortExact_mid_left`, `WeylAlgebra.hasHilbertBernsteinPoly_of_strict_shortExact_mid_right`, `WeylAlgebra.bernsteinMultiplicity_add_of_strict_shortExact`: Hilbert–Bernstein polynomial two-out-of-three exactness and Bernstein multiplicity additivity along strictly filtered short exact sequences.
- `WeylAlgebra.instSMulMvPolynomial`, `WeylAlgebra.instModuleMvPolynomial`, `WeylAlgebra.instIsScalarTowerMvPolynomial`, `WeylAlgebra.X_smul_mvPolynomial`, `WeylAlgebra.D_smul_mvPolynomial`, `WeylAlgebra.ofMvPolynomialX_smul`: canonical left `WeylAlgebra`-module structure on `MvPolynomial σ k`.
- `WeylAlgebra.isBernsteinFiltration_restrictTotalDegree`, `WeylAlgebra.iSup_restrictTotalDegree_eq_top`, `WeylAlgebra.bernsteinMultiplicity_preHilbertPoly`, `WeylAlgebra.instIsSimpleModuleMvPolynomial`, `WeylAlgebra.hasHilbertBernsteinPoly_restrictTotalDegree`, `WeylAlgebra.isHolonomicFiltration_restrictTotalDegree`, `WeylAlgebra.isHolonomic_mvPolynomial`, `WeylAlgebra.not_isHolonomic_self`: simplicity and multiplicity-`1` holonomicity of `MvPolynomial σ K` contrasted with non-holonomicity of `WeylAlgebra K σ` when `[Nonempty σ]`.

**Literature-linked results**

- *theorem, exact match* — Proves filtration invariance, positive integrality, and short-exact additivity of Bernstein multiplicity, holonomicity of K[x_1, ..., x_n], and non-holonomicity of the free rank-1 Weyl module. (5 declarations; Bernstein 1971; Björk 1979; Hotta, Takeuchi & Tanisaki 2007)

**Sources**: [Björk 1979](https://doi.org/10.1016/s0924-6509(08)x7036-9), *Rings of Differential Operators*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Bernstein 1971](https://doi.org/10.1007/bf01076413), *Modules over a ring of differential operators. Study of the fundamental solutions of equations with constant coefficients*


### Solution Iteration Matrices and Denominator-Cleared Fuchsian Systems

`PaperLib.AlgebraicGeometry.DModules.MatrixSystem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/MatrixSystem.lean) · 45 public theorems · 11 definitions · 804 lines

Given a commutative algebra derivation `D : Derivation R₀ R R` and a system matrix `A : Matrix ι ι R`, differentiating the matrix differential equation `Y' = A * Y` repeatedly yields `(Y)^((n)) = Mₙ * Y`, where `Mₙ = MatrixConnection.solIterMatrix D A n` satisfies `M₀ = 1` and `Mₙ₊₁ = D(Mₙ) + Mₙ * A`. This module develops the algebraic, duality, denominator-clearing, and rational-function specialization theory of `solIterMatrix`:

1. **Solution iteration matrices and fundamental-matrix differentiation**:
- `MatrixConnection.solIterMatrix`: recursive matrix sequence `M₀ = 1`, `Mₙ₊₁ = Mₙ.map D + Mₙ * A`, with explicit low-order formulas at `n = 0, 1, 2, 3` and ring-hom compatibility `MatrixConnection.solIterMatrix_map`.
- `MatrixConnection.iterate_map_mul_of_map_eq`: for any `Y : Matrix ι κ R` satisfying `Y.map D = A * Y`, `(fun M ↦ M.map D)^[n] Y = solIterMatrix D A n * Y` for all `n : ℕ`.
2. **Transpose duality with covariant-derivative iteration**:
- `MatrixConnection.solIterMatrix_eq_transpose_iterMatrix`, `MatrixConnection.iterMatrix_eq_transpose_solIterMatrix`, and `MatrixConnection.solIterMatrix_transpose`: `solIterMatrix D A n = (iterMatrix D Aᵀ n)ᵀ` and its dual forms.
3. **Denominator-cleared solution iteration matrices**:
- `MatrixConnection.clearedSolIterMatrix`: recursive sequence `C₀ = 1`, `Cₙ₊₁ = q • Cₙ.map D - (n : R) • D q • Cₙ + Cₙ * B`.
- `MatrixConnection.pow_smul_solIterMatrix_eq_map`: whenever `φ : R →+* K` intertwines `D_R` and `D_K`, and `φ q • A = B.map φ`, `(φ q ^ n) • solIterMatrix D_K A n = (Cₙ).map φ`.
4. **Rational-function and three-pole Fuchsian specializations**:
- `MatrixConnection.pow_smul_solIterMatrix_ratFunc`, `MatrixConnection.pow_smul_solIterMatrix_ratFunc_self`, `MatrixConnection.threePoleDenom`, `MatrixConnection.threePoleClearedMatrix`, `MatrixConnection.threePoleFuchsianMatrix`, `MatrixConnection.threePoleFuchsian_pow_smul_solIterMatrix`, and `MatrixConnection.threePoleFuchsian_int_ratFunc`: denominator clearing for `Polynomial R` embedding into `RatFunc F`, showing that `(z * (z - 1) * (z - t))^n • Mₙ` of a three-pole Fuchsian system over `ℤ →+* ℚ` lands in polynomial matrices over `ℤ[X]`.
5. **Non-degenerate `2 × 2` witnesses**:
- `MatrixConnection.noncommPolyMatrixA`: non-commuting `2 × 2` matrix over `ℚ[X]` witnessing `solIterMatrix D A 3 ≠ iterMatrix D A 3`.
- `MatrixConnection.upperPolyA` / `MatrixConnection.upperPolyY`: explicit nontrivial matrix ODE `Y' = A * Y` over `ℤ[X]` verifying second-order iteration `Y'' = M₂ * Y ≠ 0`.
- `MatrixConnection.fuchsianExampleB₀`, `fuchsianExampleB₁`, `fuchsianExampleB₂`: explicit denominator-cleared three-pole Fuchsian computation over `ℤ[X] →+* RatFunc ℚ`.

**Main declarations**

- `MatrixConnection.solIterMatrix`, `MatrixConnection.solIterMatrix_def`, `MatrixConnection.solIterMatrix_zero`, `MatrixConnection.solIterMatrix_succ`, `MatrixConnection.solIterMatrix_one`, `MatrixConnection.solIterMatrix_two`, `MatrixConnection.solIterMatrix_three`, `MatrixConnection.iterate_map_mul_of_map_eq`, `MatrixConnection.solIterMatrix_map`.
- `MatrixConnection.solIterMatrix_eq_transpose_iterMatrix`, `MatrixConnection.iterMatrix_eq_transpose_solIterMatrix`, `MatrixConnection.solIterMatrix_transpose`.
- `MatrixConnection.clearedSolIterMatrix`, `MatrixConnection.clearedSolIterMatrix_def`, `MatrixConnection.clearedSolIterMatrix_zero`, `MatrixConnection.clearedSolIterMatrix_succ`, `MatrixConnection.clearedSolIterMatrix_one`, `MatrixConnection.clearedSolIterMatrix_two`, `MatrixConnection.pow_smul_solIterMatrix_eq_map`.
- `MatrixConnection.pow_smul_solIterMatrix_ratFunc`, `MatrixConnection.pow_smul_solIterMatrix_ratFunc_self`, `MatrixConnection.threePoleDenom`, `MatrixConnection.threePoleDenom_def`, `MatrixConnection.threePoleDenom_eval`, `MatrixConnection.threePoleClearedMatrix`, `MatrixConnection.threePoleClearedMatrix_def`, `MatrixConnection.threePoleClearedMatrix_apply`, `MatrixConnection.threePoleFuchsianMatrix`, `MatrixConnection.threePoleFuchsianMatrix_def`, `MatrixConnection.threePoleFuchsianMatrix_apply`, `MatrixConnection.threePoleFuchsian_pow_smul_solIterMatrix`, `MatrixConnection.threePoleFuchsian_int_ratFunc`.
- `MatrixConnection.noncommPolyMatrixA`, `MatrixConnection.noncommPolyMatrixA_def`, `MatrixConnection.noncommPolyMatrixA_apply`, `MatrixConnection.noncommPolyMatrixA_noncommute`, `MatrixConnection.solIterMatrix_noncommPolyMatrixA_three`, `MatrixConnection.solIterMatrix_noncommPolyMatrixA_three_ne_iterMatrix`, `MatrixConnection.upperPolyA`, `MatrixConnection.upperPolyA_def`, `MatrixConnection.upperPolyA_apply`, `MatrixConnection.upperPolyY`, `MatrixConnection.upperPolyY_def`, `MatrixConnection.upperPolyY_apply`, `MatrixConnection.upperPolyY_map_eq`, `MatrixConnection.upperPolyY_iterate_two_ne_zero`, `MatrixConnection.fuchsianExampleB₀`, `MatrixConnection.fuchsianExampleB₀_def`, `MatrixConnection.fuchsianExampleB₀_apply`, `MatrixConnection.fuchsianExampleB₁`, `MatrixConnection.fuchsianExampleB₁_def`, `MatrixConnection.fuchsianExampleB₁_apply`, `MatrixConnection.fuchsianExampleB₂`, `MatrixConnection.fuchsianExampleB₂_def`, `MatrixConnection.fuchsianExampleB₂_apply`, `MatrixConnection.fuchsianExample_cleared_two`.

**Literature-linked results**

- *theorem, close match* — Proves denominator-clearing polynomiality recurrences for rational-function and three-pole Fuchsian matrix differential systems. (4 declarations; Deligne 1970; Katz 1970)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*


### Logarithmic Euler Powers and $p$-Curvature of Matrix Connections

`PaperLib.AlgebraicGeometry.DModules.PCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/PCurvature.lean) · 48 public theorems · 7 definitions · 953 lines

This module develops the universal Weyl–Stirling Euler power identity, positive-characteristic matrix connections $\nabla = D + B$ and their $p$-curvature endomorphisms, explicit matrix formulas for $p$-curvature, and concrete `[Nontrivial]` witnesses and sharpness counterexamples:

1. **Stirling prime divisibility and universal Weyl–Stirling Euler identity**:
- `Nat.Prime.stirlingSecond_one` and `Nat.Prime.dvd_stirlingSecond`: for any prime $p$ and $1 < k < p$, $p \mid S(p, k)$, while $S(p, 1) = 1$ and $S(p, p) = 1$ (`Nat.stirlingSecond_self`).
- `Ring.nabla_mul_pow_eq_of_weyl`, `Ring.mul_pow_eq_sum_stirlingSecond`, and `Ring.mul_pow_eq_sum_stirlingSecond_Icc`: for any associative semiring $A$ and elements $z, \nabla \in A$ satisfying $\nabla z = z \nabla + 1$, $(z \nabla)^n = \sum_{k=0}^n S(n, k) z^k \nabla^k$.
- `Ring.exists_mul_pow_prime_sub_eq_nsmul` and `Ring.mul_pow_prime_sub_eq`: in any associative ring $A$, $(z \nabla)^p - z \nabla - z^p \nabla^p = p \cdot C$ for an explicit $C \in A$, and hence $(z \nabla)^p - z \nabla = z^p \nabla^p$ whenever `[CharP A p]`.
2. **Matrix connections $\nabla = D + B$ and $p$-curvature**:
- `MatrixConnection.covDeriv`: for a derivation $D : \mathrm{Der}_{R_0}(R, R)$ and connection matrix $B \in M_\iota(R)$, defines $\nabla(v) = D(v) + B v$ as an $R_0$-linear endomorphism of $\iota \to R$, with Leibniz rule `MatrixConnection.covDeriv_smul`, Weyl commutator identity `MatrixConnection.covDeriv_comp_lsmul` (and `MatrixConnection.covDeriv_comp_mulLeft`), and prime Euler congruence `MatrixConnection.exists_euler_pow_prime_sub_eq_nsmul` / `MatrixConnection.euler_pow_prime_sub_eq`.
- `MatrixConnection.pow_covDeriv_smul`, `MatrixConnection.pCurvature`, `MatrixConnection.pCurvature_smul`, `MatrixConnection.pCurvature_smul_of_iterate_eq_zero`, and `MatrixConnection.pCurvatureLinear`: iterated Leibniz formula, $p$-curvature operator $\nabla^p$, and $R$-linearity whenever $D^p = 0$.
- `Polynomial.iterate_derivative_char_eq_zero`, `RatFunc.derivation_apply`, `RatFunc.iterate_deriv_char_eq_zero`, and `RatFunc.iterate_derivation_char_eq_zero`: vanishing of the $p$-th iterate for formal differentiation on $k[X]$ and $k(X)$ in characteristic $p$.
- `MatrixConnection.iterMatrix`, `MatrixConnection.pCurvatureMatrix`, `MatrixConnection.pow_covDeriv_single`, `MatrixConnection.pCurvature_eq_mulVec`, `MatrixConnection.pCurvatureLinear_eq_mulVecLin`, `MatrixConnection.pCurvatureMatrix_two`, and `MatrixConnection.pCurvatureMatrix_three`: recursive matrix representation $\nabla^p(v) = M_p v$ when $D^p = 0$, together with explicit $p = 2$ ($B' + B^2$) and $p = 3$ ($B'' + B' B + 2 B B' + B^3$) formulas.
3. **Concrete `[Nontrivial]` witnesses and sharpness counterexamples**:
- `MatrixConnection.zmodThreeMatrixB`, `MatrixConnection.zmodThreeMatrixB_noncommute`, `MatrixConnection.zmodThree_euler_pow_three`, and `MatrixConnection.pCurvatureMatrix_zmodThreeMatrixB`: non-commuting $2 \times 2$ matrix connection over $(\mathbb{Z}/3\mathbb{Z})[X]$.
- `MatrixConnection.not_linear_pCurvature_eulerDerivation_zmodTwo`: failure of $R$-linearity of $\nabla^2$ for the Euler derivation $X \frac{d}{dX}$ over $(\mathbb{Z}/2\mathbb{Z})[X]$ where $D^2 \neq 0$.
- `MatrixConnection.noncommNilpotentM`, `MatrixConnection.noncommNilpotentM_commutator_ne_zero`, `MatrixConnection.map_exp_noncommNilpotentM_ne_mul`, `MatrixConnection.deriv_mul_exp_ne_exp_mul_deriv`, and `MatrixConnection.conj_euler_ne_twisted_euler_noncommNilpotentM`: explicit $2 \times 2$ nilpotent matrix counterexample over $\mathbb{Q}[X]$ showing why non-commutation $[A, \int A] \neq 0$ breaks $\exp(-\int A) (z D)^n \exp(\int A) = (\nabla^L)^n$.

**Main declarations**

- `Nat.Prime.stirlingSecond_one`, `Nat.Prime.dvd_stirlingSecond`
- `Ring.nabla_mul_pow_eq_of_weyl`, `Ring.mul_pow_eq_sum_stirlingSecond`, `Ring.mul_pow_eq_sum_stirlingSecond_Icc`, `Ring.exists_mul_pow_prime_sub_eq_nsmul`, `Ring.mul_pow_prime_sub_eq`
- `MatrixConnection.covDeriv`, `MatrixConnection.covDeriv_def`, `MatrixConnection.covDeriv_apply`, `MatrixConnection.covDeriv_smul`, `MatrixConnection.covDeriv_comp_lsmul`, `MatrixConnection.covDeriv_comp_mulLeft`, `MatrixConnection.exists_euler_pow_prime_sub_eq_nsmul`, `MatrixConnection.euler_pow_prime_sub_eq`, `MatrixConnection.pow_covDeriv_smul`, `MatrixConnection.pCurvature`, `MatrixConnection.pCurvature_def`, `MatrixConnection.pCurvature_apply`, `MatrixConnection.pCurvature_smul`, `MatrixConnection.pCurvature_smul_of_iterate_eq_zero`, `MatrixConnection.pCurvatureLinear`
- `Polynomial.iterate_derivative_char_eq_zero`, `RatFunc.derivation_apply`, `RatFunc.iterate_deriv_char_eq_zero`, `RatFunc.iterate_derivation_char_eq_zero`
- `MatrixConnection.iterMatrix`, `MatrixConnection.iterMatrix_zero`, `MatrixConnection.iterMatrix_succ`, `MatrixConnection.iterMatrix_one`, `MatrixConnection.iterMatrix_two`, `MatrixConnection.iterMatrix_three`, `MatrixConnection.pow_covDeriv_single`, `MatrixConnection.pCurvatureMatrix`, `MatrixConnection.pCurvatureMatrix_def`, `MatrixConnection.pCurvatureMatrix_two`, `MatrixConnection.pCurvatureMatrix_three`, `MatrixConnection.pCurvature_eq_mulVec`, `MatrixConnection.pCurvatureLinear_eq_mulVecLin`
- `MatrixConnection.zmodThreeMatrixB`, `MatrixConnection.zmodThreeMatrixB_noncommute`, `MatrixConnection.zmodThree_euler_pow_three`, `MatrixConnection.pCurvatureMatrix_zmodThreeMatrixB`, `MatrixConnection.pCurvatureMatrix_zmodThreeMatrixB_ne_zero`, `MatrixConnection.pCurvature_zmodThreeMatrixB_apply`, `MatrixConnection.not_linear_pCurvature_eulerDerivation_zmodTwo`, `MatrixConnection.noncommNilpotentM`, `MatrixConnection.noncommNilpotentM_sq`, `MatrixConnection.exp_noncommNilpotentM`, `MatrixConnection.exp_neg_noncommNilpotentM`, `MatrixConnection.noncommNilpotentM_commutator_ne_zero`, `MatrixConnection.map_exp_noncommNilpotentM_ne_mul`, `MatrixConnection.deriv_mul_exp_ne_exp_mul_deriv`, `MatrixConnection.conj_euler_ne_twisted_euler_noncommNilpotentM`

**Literature-linked results**

- *theorem, exact match* — Proves the Weyl–Stirling Euler power identity and R-linearity of Katz's p-curvature when D^p = 0 in characteristic p. (4 declarations; Katz 1970)

**Sources**: [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*


### Sesquilinear Polynomial Pairings, Weight-`n` Residue Descent, and Euler–Lefschetz Constancy

`PaperLib.AlgebraicGeometry.DModules.ResiduePairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DModules/ResiduePairing.lean) · 71 public theorems · 12 definitions · 1,296 lines

Develops algebraic pairing infrastructure for meromorphic/polynomial flat connections over `K[X]`: the polynomial sign involution `z ↦ -z`, signed-symmetric `σ`-sesquilinear pairings, weight-`n` residue descent to the central fiber `M ⧸ (X) • M`, polynomial Euler ODE rigidity, Hard Lefschetz primitive generation, and the graded Euler–Lefschetz pairing constancy, orthogonality, and Poincaré proportionality theorem.

**Main declarations**

- `Algebra.DModules.zSignInvolution`, `Algebra.DModules.coeff_zSignInvolution`, `Algebra.DModules.zSignInvolution_derivative`, `Algebra.DModules.X_mul_derivative_zSignInvolution`, `Algebra.DModules.X_sq_mul_derivative_zSignInvolution`: polynomial sign involution `X ↦ -X`.
- `Algebra.DModules.IsSignedSymm`, `Algebra.DModules.IsNonDegeneratePairing`, `Algebra.DModules.pullbackPairing`: signed-symmetric and non-degenerate `σ`-sesquilinear forms.
- `Algebra.DModules.residuePairing`, `Algebra.DModules.divXPowPairing`, `Algebra.DModules.fiberResiduePairing`, `Algebra.DModules.injective_fiberResiduePairing_of_isNonDegenerate`, `Algebra.DModules.bijective_fiberResiduePairing_of_isNonDegenerate`, `Algebra.DModules.isNonDegeneratePairing_of_constant_bijective`: weight-`n` residue descent and non-degeneracy transfer.
- `Algebra.DModules.coeff_X_mul_derivative`, `Algebra.DModules.eq_C_mul_X_pow_and_eq_zero_of_euler_eq`, `Algebra.DModules.eq_zero_of_X_pow_dvd_C_mul_X_pow_of_lt`: polynomial Euler ODE rigidity.
- `GradedAlgebra.exists_mul_eq_of_lt_two_mul`, `GradedAlgebra.surjective_lefschetzPredMap_of_lt_two_mul`, `GradedAlgebra.mem_iSup_pow_mul_kahlerPrimitive`, `GradedAlgebra.eq_iSup_pow_mul_kahlerPrimitive`, `GradedAlgebra.bijective_deg_of_satisfiesPoincareDuality`: Hard Lefschetz primitive generation.
- `Algebra.DModules.eq_C_mul_X_pow_and_mul_left_eq_mul_right`, `Algebra.DModules.eq_zero_of_add_lt`, `Algebra.DModules.eq_zero_of_lt_add`, `Algebra.DModules.eq_C_mul_X_pow_top`, `Algebra.DModules.eq_C_mul_X_pow_of_gradedAlgebra`, `Algebra.DModules.existsUnique_residue_eq_mul_poincare`, `Algebra.DModules.existsUnique_eq_C_mul_poincare_mul_X_pow`: graded Euler–Lefschetz constancy, orthogonality, and unique Poincaré proportionality.
- `Algebra.DModules.monomialSesquilinearPairing`, `Algebra.DModules.truncPolyResiduePairing`, `Algebra.DModules.constDegZeroPairing`, `Algebra.DModules.topDegQuadPairing`: `[Nontrivial]` witnesses and hypothesis-sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Proves signed symmetry and central-fiber descent of weight-n residue pairings together with graded Euler–Lefschetz constancy properties. (4 declarations; Hertling 2002; Saito 1989)

**Sources**: [Hertling 2002](https://doi.org/10.1017/cbo9780511543104), *Frobenius Manifolds and Moduli Spaces for Singularities*; [Hotta, Takeuchi & Tanisaki 2007](https://doi.org/10.1007/978-0-8176-4523-6), *D-Modules, Perverse Sheaves, and Representation Theory*; [Deligne 1970](https://doi.org/10.1007/bfb0061194), *Équations Différentielles à Points Singuliers Réguliers*; [Saito 1989](https://doi.org/10.5802/aif.1157), *On the structure of Brieskorn lattice*


