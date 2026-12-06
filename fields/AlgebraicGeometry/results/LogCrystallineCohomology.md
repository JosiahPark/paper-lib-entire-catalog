# Log Crystalline Cohomology

Area `PaperLib.AlgebraicGeometry.LogCrystallineCohomology` of DeepMind's PaperLib: 14 modules, 456 public theorems, 173 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 4 | Exterior-Power Base-Change Helpers for Logarithmic de Rham Complexes |
| `CartierIsomorphism/Complex` | 38 | Coordinate Logarithmic de Rham Complex and Kähler Differential Comparison |
| `CartierIsomorphism/Isomorphism` | 50 | Characteristic-Zero Weight Contraction and Kato's Logarithmic Cartier Isomorphism |
| `DividedPowerEnvelope/Augmentation` | 21 | Sub-Divided-Power Closure and Canonical Augmentation Divided Powers |
| `DividedPowerEnvelope/Envelope` | 36 | Berthelot's Universal Divided Power Envelope |
| `DividedPowerEnvelope/PolynomialModel` | 13 | Polynomial Divided-Power Envelope Model and Boundary Witnesses |
| `ExactLogThickening/ChartedExactification` | 14 | Kato's Charted Exactification Pushout Algebra and Dual-Number Witnesses |
| `ExactLogThickening/Exactification` | 37 | Exact Monoid Homomorphisms and Kato Chart Exactification |
| `ExactLogThickening/Thickening` | 28 | Unit Lifting, Strict Logarithmic Morphisms, and Logarithmic Divided-Power Thickenings |
| `LogBialgebra` | 75 | Charted Logarithmic Divided-Power Envelopes and Logarithmic HPD Bialgebras |
| `LogDifferential/Derivation` | 37 | Relative Logarithmic Derivations and Logification Invariance |
| `LogDifferential/Kaehler` | 44 | Universal Logarithmic Kähler Differentials, Logification Invariance, and Exact Sequences |
| `LogDifferential/MonoidAlgebra` | 9 | Monoid-Algebra Logarithmic Differentials, Free Coordinate Bases, and Hollow Logarithmic Points |
| `PoincareLemma` | 50 | The Divided-Power Koszul–de Rham Complex and Characteristic-Free Poincaré Lemma |

### Exterior-Power Base-Change Helpers for Logarithmic de Rham Complexes

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/Basic.lean) · 4 public theorems · 2 definitions · 128 lines

Shared exterior-power base-change infrastructure used by the divided-power Koszul–de Rham complex and the coordinate logarithmic de Rham complex:

1. **Degree-wise base-change equivalence (`extBaseChangeEquiv`, `coe_extBaseChangeEquiv`)**: identifies `A ⊗[R] ⋀[R]^q M` as an `R`-module with the base-changed homogeneous submodule `((⋀[R]^q M).baseChange A).restrictScalars R` inside `A ⊗[R] ExteriorAlgebra R M`.
2. **Degree-restricted linear lifts (`liftExtDegree`, `baseChange_subtype_liftExtDegree`)**: restricts an `R`-linear endomorphism of `A ⊗[R] ExteriorAlgebra R M` carrying degree `q` into degree `s` to a linear map `(A ⊗[R] ⋀[R]^q M) →ₗ[R] (A ⊗[R] ⋀[R]^s M)`.
3. **Grade involution and degree-zero scalars (`involute_mem_baseChange`, `mem_exteriorPower_zero_algebraMap`)**: evaluates the exterior parity involution on homogeneous base-changed forms of degree `q` as multiplication by `(-1 : R) ^ q`, and identifies elements of `⋀[R]^0 M` with scalar multiples of `1`.

**Main declarations**

- `TauCeti.ExteriorAlgebra.extBaseChangeEquiv`
- `TauCeti.ExteriorAlgebra.coe_extBaseChangeEquiv`
- `TauCeti.ExteriorAlgebra.liftExtDegree`
- `TauCeti.ExteriorAlgebra.baseChange_subtype_liftExtDegree`
- `TauCeti.ExteriorAlgebra.involute_mem_baseChange`
- `TauCeti.ExteriorAlgebra.mem_exteriorPower_zero_algebraMap`

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*


### Coordinate Logarithmic de Rham Complex and Kähler Differential Comparison

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.CartierIsomorphism.Complex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/CartierIsomorphism/Complex.lean) · 38 public theorems · 18 definitions · 680 lines

Weight-graded coordinate logarithmic de Rham complex on `k[ℕ^r]`, its cup product on cohomology, classical polynomial Kähler differential comparison, and weight-zero projection infrastructure:

1. **Coordinate logarithmic de Rham complex**: `logDeRhamDiff k r` on `AddMonoidAlgebra k (Fin r → ℕ) ⊗[k] ExteriorAlgebra k (Fin r → k)` preserves `logWeightSubmodule k r m`, squares to zero, obeys the odd graded Leibniz rule with respect to `logExteriorParityInvolution`, and induces `logDeRhamDegreeDiff`, `logDeRhamWedge`, `logDeRhamCohomology`, and `logDeRhamCupProduct`.
2. **Comparison with classical polynomial Kähler differentials**: along `mvPolyAlgEquiv`, the injective embedding `polyDiffToLogDeRham` sending `dx_i ↦ x_i ⊗ₜ e_i` intertwines `KaehlerDifferential.D` with `logDeRhamDiff`.
3. **Weight-zero projection and active indices**: `logWeightZeroProj` and `logFirstActiveIndex` provide the shared weight-decomposition primitives used for characteristic-zero contraction and Kato's logarithmic Cartier isomorphism.

**Main declarations**

- `AddMonoidAlgebra.logWeightVector`, `AddMonoidAlgebra.logExteriorParityInvolution`, `AddMonoidAlgebra.logWeightSubmodule`, `AddMonoidAlgebra.logDeRhamDiff`, `AddMonoidAlgebra.logDeRhamDegreeDiff`, `AddMonoidAlgebra.logDeRhamWedge`, `AddMonoidAlgebra.logDeRhamExactSubmodule`, `AddMonoidAlgebra.logDeRhamCohomologySubmodule`, `AddMonoidAlgebra.logDeRhamCohomology`, `AddMonoidAlgebra.logDeRhamCohomologyMk`, `AddMonoidAlgebra.logDeRhamCupProduct`
- `AddMonoidAlgebra.mvPolyAlgEquiv`, `AddMonoidAlgebra.polyDiffToLogDeRham`, `AddMonoidAlgebra.polyDiffToLogDeRham_injective`, `AddMonoidAlgebra.polyDiffToLogDeRham_D_eq_logDeRhamDiff`, `AddMonoidAlgebra.logDeRhamDiff_single_tmul_one_eq_sum`
- `AddMonoidAlgebra.logWeightZeroProj`, `AddMonoidAlgebra.logFirstActiveIndex`, `AddMonoidAlgebra.logFirstActiveIndex_ne_zero`, `AddMonoidAlgebra.eq_zero_of_lt_logFirstActiveIndex`

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*; [Illusie 1979](https://doi.org/10.24033/asens.1374), *Complexe de de Rham-Witt et cohomologie cristalline*


### Characteristic-Zero Weight Contraction and Kato's Logarithmic Cartier Isomorphism

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.CartierIsomorphism.Isomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/CartierIsomorphism/Isomorphism.lean) · 50 public theorems · 18 definitions · 885 lines

Characteristic-zero weight contraction and Kato's logarithmic Cartier isomorphism in prime characteristic `p` for the coordinate logarithmic de Rham complex `Ω^•_log(k, r)`:

1. **Characteristic-zero cohomology**: over `[Algebra ℚ k]`, `ratLogHomotopy k r` contracts nonzero weights `m ≠ 0`, yielding `ratLogDeRhamCohomologyEquiv : ⋀[k]^q (Fin r → k) ≃ₗ[k] logDeRhamCohomology k r q` and finite freeness in every degree.
2. **Kato's logarithmic Cartier isomorphism**: over `[CommRing k] [Fact p.Prime]` with `[Algebra (ZMod p) k]`, `d_log ∘ ι_p = 0`, `Π_p ∘ d_log = 0`, `Π_p ∘ ι_p = id`, and `d_log ∘ K_p + K_p ∘ d_log = id - ι_p ∘ Π_p`, giving mutually inverse `k`-linear isomorphisms `inverseCartierEquiv` (`C_log⁻¹`) and `directCartierMap` (`C_log`) compatible with wedge/cup products, `Φ_p`-semilinearity, and `ι_p(dx_i) = x_i^{p-1} dx_i`, with infinite free `k`-bases on `H⁰` and `H¹` for `[Nontrivial k]` and `1 ≤ r`.

**Main declarations**

- `AddMonoidAlgebra.ratLogHomotopy`, `AddMonoidAlgebra.logDeRhamDiff_ratLogHomotopy_add`, `AddMonoidAlgebra.ratLogDeRhamCohomologyEquiv`, `AddMonoidAlgebra.free_and_finite_ratLogDeRhamCohomology`
- `AddMonoidAlgebra.logFrobeniusEndo`, `AddMonoidAlgebra.cartierIncl`, `AddMonoidAlgebra.cartierDegreeIncl`, `AddMonoidAlgebra.cartierProj`, `AddMonoidAlgebra.cartierDegreeProj`, `AddMonoidAlgebra.cartierFirstActiveIndex`, `AddMonoidAlgebra.cartierWeightInv`, `AddMonoidAlgebra.cartierHomotopy`, `AddMonoidAlgebra.cartierDegreeHomotopy`, `AddMonoidAlgebra.inverseCartierEquiv`, `AddMonoidAlgebra.inverseCartierMap`, `AddMonoidAlgebra.directCartierMap`, `AddMonoidAlgebra.inverseCartierMap_wedge`, `AddMonoidAlgebra.cartierIncl_classical_dx`, `AddMonoidAlgebra.cartierIncl_polyDiffToLogDeRham_D_X`, `AddMonoidAlgebra.logDeRhamCohomologyZeroBasis`, `AddMonoidAlgebra.logDeRhamCohomologyOneBasis`, `AddMonoidAlgebra.free_and_infinite_logDeRhamCohomology_zero_and_one`, `AddMonoidAlgebra.inverseCartierMap_x0_dlog_ne_zero`

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Katz 1970](https://doi.org/10.1007/bf02684688), *Nilpotent connections and the monodromy theorem: applications of a result of Turrittin*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*


### Sub-Divided-Power Closure and Canonical Augmentation Divided Powers

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.DividedPowerEnvelope.Augmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/DividedPowerEnvelope/Augmentation.lean) · 21 public theorems · 9 definitions · 632 lines

For any commutative ring `Γ` equipped with a divided-power ideal `(I, hI)` and any ideal `K₀`, this module constructs the minimal sub-divided-power closure `DividedPowers.dpClosureIdeal hI K₀` (`K₀ ⊔ Span_DP(K₀ ⊓ I)`) and the descended divided-power structure `DividedPowers.dpClosureQuotientDividedPowers hI K₀` on `I.map (Ideal.Quotient.mk _)`.

**Main declarations**

- `DividedPowers.dpClosureIdeal`, `DividedPowers.dpClosureIdeal_inf_eq`, `DividedPowers.isSubDPIdeal_dpClosureIdeal_inf`, `DividedPowers.dpClosureIdeal_le`, `DividedPowers.dpClosureIdeal_le_ker`, `DividedPowers.dpClosureQuotientDividedPowers`, `DividedPowers.isDPMorphism_quotient_mk_dpClosureIdeal`, `DividedPowers.dpClosureQuotientDividedPowers_unique`: sub-divided-power closure `K₀ ⊔ Span_DP(K₀ ⊓ I)` of an ideal `K₀` and quotient descent.
- `DividedPowerAlgebra.pow_dp_eq_factorial_mul_uniformBell`, `DividedPowerAlgebra.augmentationDividedPowers`, `DividedPowerAlgebra.augmentationDividedPowers_dp`, `DividedPowerAlgebra.augmentationDividedPowers_dp_one`, `DividedPowerAlgebra.augmentationDividedPowers_embed`, `DividedPowerAlgebra.augmentationDividedPowers_unique`: canonical divided-power structure on `augmentationIdeal R M` and uniqueness from degree-one generator values.
- `DividedPowerAlgebra.augmentationDividedPowers_isDPMorphism_map`, `DividedPowerAlgebra.mapDPMorphism`, `DividedPowerAlgebra.isDPMorphism_lift`, `DividedPowerAlgebra.embed_mem_of_isDPMorphism`, `DividedPowerAlgebra.eq_lift_of_isDPMorphism`, `DividedPowerAlgebra.dpMorphismEquiv`: functoriality of `DividedPowerAlgebra.map` and strong universal equivalence between divided-power `R`-algebra morphisms `Γ_R(M) → C` and `M →ₗ[R] L`.

**Sources**: [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Berthelot 1974](https://doi.org/10.1007/bfb0068636), *Cohomologie Cristalline des Schémas de Caractéristique p > 0*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynômes et lois formelles en théorie des modules*


### Berthelot's Universal Divided Power Envelope

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.DividedPowerEnvelope.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/DividedPowerEnvelope/Envelope.lean) · 36 public theorems · 15 definitions · 604 lines

Building on sub-divided-power closure (`DividedPowers.dpClosureIdeal`) and the canonical divided powers on `DividedPowerAlgebra.augmentationIdeal`, this module constructs Berthelot's universal divided-power envelope `DividedPowers.DPEnvelope hI J` of an ideal `J ⊆ B` relative to a divided-power ring `(A, I, hI)`.

**Main declarations**

- `DividedPowers.dpEnvelopeRelIdeal`, `DividedPowers.envelopeQuotIdeal`, `DividedPowers.DPEnvelope`: generating relation ideal, sub-divided-power quotient ideal, and Berthelot's universal divided-power envelope `D_{B, γ_A}(J)`.
- `DividedPowers.DPEnvelope.mk`, `DividedPowers.DPEnvelope.dpIdeal`, `DividedPowers.DPEnvelope.dividedPowers`, `DividedPowers.DPEnvelope.isDPMorphism_mk`, `DividedPowers.DPEnvelope.isDPMorphism_algebraMap_A`, `DividedPowers.DPEnvelope.dpIdeal_eq_span_dpow`: canonical quotient projection, divided-power ideal, descended divided-power structure, and divided-power generation.
- `DividedPowers.DPEnvelope.quotientDpIdealEquiv`: canonical `B`-algebra isomorphism `(DPEnvelope hI J ⧸ dpIdeal hI J) ≃ₐ[B] (B ⧸ J)`.
- `DividedPowers.DPEnvelope.lift`, `DividedPowers.DPEnvelope.liftEquiv`, `DividedPowers.DPEnvelope.liftAlgHom`: universal property and bundled adjunction equivalence of Berthelot's divided-power envelope.
- `DividedPowers.DPEnvelope.retractionAlgHom`, `DividedPowers.DPEnvelope.injective_algebraMap_of_isDPMorphism`, `DividedPowers.DPEnvelope.equivOfIsDPMorphism`, `DividedPowers.DPEnvelope.equivOfMapEq`, `DividedPowers.DPEnvelope.selfEquiv`: split retraction and idempotence.

**Sources**: [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Berthelot 1974](https://doi.org/10.1007/bfb0068636), *Cohomologie Cristalline des Schémas de Caractéristique p > 0*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynômes et lois formelles en théorie des modules*


### Polynomial Divided-Power Envelope Model and Boundary Witnesses

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.DividedPowerEnvelope.PolynomialModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/DividedPowerEnvelope/PolynomialModel.lean) · 13 public theorems · 3 definitions · 367 lines

For any commutative ring `R`, this module identifies Berthelot's universal divided-power envelope `D_{R[X]}((X))` relative to `(⊥, dividedPowersBot R)` with the rank-`1` divided-power algebra `Γ_R(R)` via the canonical divided-power `R`-algebra isomorphism `DividedPowers.DPEnvelope.polynomialEquiv R`, computes the degree-`d` coordinate of the image of any polynomial `f : R[X]` in `DividedPowerAlgebra.rankOneBasis R`, and establishes concrete injectivity and surjectivity boundary witnesses over `ℤ`, `ZMod p`, and `TrivSqZeroExt (ZMod 2) (ZMod 2)`.

**Main declarations**

- `DividedPowers.DPEnvelope.polynomialToGamma`, `DividedPowers.DPEnvelope.gammaToPolynomial`, `DividedPowers.DPEnvelope.polynomialEquiv`: canonical divided-power `R`-algebra isomorphism `D_{R[X]}((X)) ≃ₐ[R] Γ_R(R)` sending `δ̄_n(ι_{R[X]}(X))` to `dp R n 1`.
- `DividedPowers.DPEnvelope.polynomialEquiv_algebraMap_X`, `DividedPowers.DPEnvelope.polynomialEquiv_mk_dp_X`, `DividedPowers.DPEnvelope.polynomialEquiv_dpow_X`, `DividedPowers.DPEnvelope.polynomialEquiv_symm_dp_one`, `DividedPowers.DPEnvelope.isDPMorphism_polynomialEquiv`, `DividedPowers.DPEnvelope.isDPMorphism_polynomialEquiv_symm`: simp/evaluation API and divided-power morphism compatibility for `polynomialEquiv R`.
- `DividedPowers.DPEnvelope.repr_polynomialEquiv_algebraMap`: coordinate formula `(rankOneBasis R).repr (polynomialEquiv R (algebraMap R[X] _ f)) d = f.coeff d * (d ! : R)`.
- `DividedPowers.not_surjective_algebraMap_dpEnvelope_of_prime_not_isUnit`, `DividedPowers.injective_algebraMap_dpEnvelope_int`, `DividedPowers.not_surjective_algebraMap_dpEnvelope_int`, `DividedPowers.not_injective_algebraMap_dpEnvelope_zmod`, `DividedPowers.not_surjective_algebraMap_dpEnvelope_zmod`, `DividedPowers.not_surjective_algebraMap_trivSqZeroExt_zmod_two`: concrete injectivity, non-surjectivity, and idempotence boundary witnesses over `ℤ`, `ZMod p`, and `TrivSqZeroExt (ZMod 2) (ZMod 2)`.

**Sources**: [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Berthelot 1974](https://doi.org/10.1007/bfb0068636), *Cohomologie Cristalline des Schémas de Caractéristique p > 0*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynômes et lois formelles en théorie des modules*


### Kato's Charted Exactification Pushout Algebra and Dual-Number Witnesses

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.ExactLogThickening.ChartedExactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/ExactLogThickening/ChartedExactification.lean) · 14 public theorems · 10 definitions · 465 lines

This module constructs Kato's charted exactification pushout algebra `MonoidHom.exactifiedChartAlgebra α₀ f` (`C₀ ⊗_{ℤ[P]} ℤ[P^ex]`), its exactified monoid chart `MonoidHom.exactifiedChart`, universal pushout lift `MonoidHom.exactifiedChartLift`, canonical augmentation `MonoidHom.exactifiedChartAugmentation`, and universal bijection `MonoidHom.exactifiedChartUniversalEquiv`, together with concrete dual-number logarithmic divided-power thickening and exact-but-non-strict separation witnesses over `DualNumber ℤ →+* ℤ`.

**Main declarations**

- `MonoidHom.exactifiedChartAlgebra`, `MonoidHom.instCommRingExactifiedChartAlgebra`, `MonoidHom.instAlgebraExactifiedChartAlgebra`, `MonoidHom.instIsScalarTowerExactifiedChartAlgebra`: Kato's charted exactification algebra `C₀ ⊗_{ℤ[P]} ℤ[P^ex]` and its ring and scalar-tower instances.
- `MonoidHom.exactifiedChart`, `MonoidHom.exactifiedChart_toExactification`, `MonoidHom.exactifiedChart_comp_toExactification`: canonical exactified monoid chart `f.exactification →* α₀.exactifiedChartAlgebra f`.
- `MonoidHom.exactifiedChartAlgebra_algHom_ext`, `MonoidHom.exactifiedChartLift`, `MonoidHom.exactifiedChartLift_algebraMap`, `MonoidHom.exactifiedChartLift_comp_toAlgHom`, `MonoidHom.exactifiedChartLift_exactifiedChart`, `MonoidHom.exactifiedChartLift_comp_exactifiedChart`: extensionality and universal pushout lift.
- `MonoidHom.exactifiedChartAugmentation`, `MonoidHom.exactifiedChartAugmentation_algebraMap`, `MonoidHom.exactifiedChartAugmentation_exactifiedChart`, `MonoidHom.exactifiedChartAugmentation_surjective`, `MonoidHom.exactifiedChartUniversalEquiv`, `MonoidHom.map_ker_exactifiedChartAugmentation_le`: canonical augmentation, universal equivalence, and kernel-mapping corollary.
- `DividedPowers.dualNumberIntKerDividedPowers`, `DividedPowers.isLogDPThickening_dualNumber_hollow`, `MonoidHom.isExactHom_and_not_isStrictLogMorphism_dualNumber`, `DividedPowers.not_isLogDPThickening_dualNumber_nonStrict`: nontrivial dual-number logarithmic divided-power thickening witness, exact-vs.-strict separation witness, and negative `IsLogDPThickening` witness.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*; [Tsuji 1999](https://doi.org/10.1023/a:1001020809306), *Poincaré Duality for Logarithmic Crystalline Cohomology*


### Exact Monoid Homomorphisms and Kato Chart Exactification

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.ExactLogThickening.Exactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/ExactLogThickening/Exactification.lean) · 37 public theorems · 8 definitions · 497 lines

This module develops functorial group completions `grothendieckMap`, exact commutative monoid homomorphisms `IsExactHom`, Kato's chart exactification submonoid `exactification`, group-completion invariance `exactificationGrothendieckEquiv`, the universal factorization equivalence `exactifyLiftEquiv`, and Kato's non-exact diagonal witness on `ℕ × ℕ →+ ℕ`.

**Main declarations**

- `MonoidHom.grothendieckMap`, `AddMonoidHom.grothendieckMap`: functorial group-completion homomorphisms `f^gp : M^gp →* N^gp` and `f^gp : P^gp →+ Q^gp`.
- `MonoidHom.IsExactHom`, `AddMonoidHom.IsExactHom`, `AddMonoidHom.isExactHom_toMultiplicative_iff`, `MonoidHom.isExactHom_toAdditive_iff`: exact monoid homomorphisms and multiplicative/additive transport.
- `MonoidHom.exactification`, `AddMonoidHom.exactification`, `MonoidHom.toExactification`, `AddMonoidHom.toExactification`, `MonoidHom.exactification_hom_ext`, `AddMonoidHom.exactification_hom_ext`: Kato's exactification submonoid, canonical map, and homomorphism extensionality into integral monoids.
- `MonoidHom.exactificationGrothendieckEquiv`, `AddMonoidHom.exactificationGrothendieckEquiv`: group-completion invariance `M^gp ≃* (f.exactification)^gp`.
- `MonoidHom.exactifyLift`, `AddMonoidHom.exactifyLift`, `MonoidHom.exactify`, `AddMonoidHom.exactify`, `MonoidHom.isExactHom_exactify`, `AddMonoidHom.isExactHom_exactify`, `MonoidHom.exactifyLiftEquiv`, `AddMonoidHom.exactifyLiftEquiv`: universal factorization of homomorphisms through exact homomorphisms out of integral monoids.
- `AddMonoidHom.not_isExactHom_add_nat`: Kato's non-exact diagonal witness `fst + snd : ℕ × ℕ →+ ℕ`.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*


### Unit Lifting, Strict Logarithmic Morphisms, and Logarithmic Divided-Power Thickenings

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.ExactLogThickening.Thickening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/ExactLogThickening/Thickening.lean) · 28 public theorems · 12 definitions · 606 lines

This module develops unit-lifting along radical and divided-power thickenings, strict morphisms of Kato logarithmic rings, automatic exactness and characteristic-monoid invariance along radical thickenings, and the objects and morphisms of the logarithmic crystalline site `PaperLib.DividedPowers.IsLogDPThickening` and `PaperLib.DividedPowers.LogDPThickeningHom`.

**Main declarations**

- `PaperLib.RingHom.unitsMap_surjective_of_ker_le_jacobson`, `PaperLib.RingHom.oneAddKerSubgroup`, `PaperLib.RingHom.oneAddKerSubgroup_def`, `PaperLib.RingHom.mem_oneAddKerSubgroup_iff`, `PaperLib.RingHom.ker_unitsMap_eq_oneAddKerSubgroup`, `PaperLib.RingHom.ker_le_jacobson_of_pow_eq_bot`, `PaperLib.RingHom.ker_le_jacobson_of_dividedPowers_nsmul_eq_zero`: unit-group surjectivity, kernel identification `1 + ker(q)`, and nilpotence/divided-power Jacobson bridges.
- `PaperLib.MonoidHom.logifyMap`, `PaperLib.MonoidHom.strictLogMap`, `PaperLib.MonoidHom.IsStrictLogMorphism`, `PaperLib.MonoidHom.isStrictLogMorphism_iff_bijective_strictLogMap`, `PaperLib.MonoidHom.isStrictLogMorphism_iff_surjective_and_eq_iff`, `PaperLib.MonoidHom.IsStrictLogMorphism.surjective`, `PaperLib.MonoidHom.IsStrictLogMorphism.eq_iff_exists_ker_unit`, `PaperLib.MonoidHom.IsStrictLogMorphism.isExactHom`, `PaperLib.MonoidHom.IsStrictLogMorphism.characteristicEquiv`, `PaperLib.MonoidHom.isStrictLogMorphism_iff_isExactHom_and_surjective_characteristic`: strict logarithmic morphisms and their radical-thickening characterization, automatic exactness, characteristic monoid isomorphism, and integral converse criterion.
- `PaperLib.DividedPowers.IsLogDPThickening`, `PaperLib.DividedPowers.IsLogDPThickening.isSubDPIdeal_ker`, `PaperLib.DividedPowers.IsLogDPThickening.kerDividedPowers`, `PaperLib.DividedPowers.IsLogDPThickening.isExactHom`, `PaperLib.DividedPowers.IsLogDPThickening.characteristicEquiv`, `PaperLib.DividedPowers.LogDPThickeningHom`, `PaperLib.DividedPowers.LogDPThickeningHom.id`, `PaperLib.DividedPowers.LogDPThickeningHom.comp`: exact logarithmic divided-power thickenings and their morphisms.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*; [Tsuji 1999](https://doi.org/10.1023/a:1001020809306), *Poincaré Duality for Logarithmic Crystalline Cohomology*


### Charted Logarithmic Divided-Power Envelopes and Logarithmic HPD Bialgebras

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.LogBialgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/LogBialgebra.lean) · 75 public theorems · 21 definitions · 1,292 lines

This module formalizes Kato's charted logarithmic divided-power envelope (`LogDPEnvelope`), falling-factorial polynomial and endomorphism calculus (`descPochhammerEndo`, `multiDescPochhammerEndo`), and the universal logarithmic HPD bialgebra (`logComul`, `logBialgebra`) on `DividedPowerAlgebra B (Fin r → B)`.

**Main declarations**

- `DividedPowers.exactifiedChartKer`, `DividedPowers.LogDPEnvelope` (`dpIdeal`, `dividedPowers`, `chart`, `augmentation`, `lift`, `universalEquiv`, `nontrivial_of_surjective`, `nontrivial_int_polynomial`).
- `Nat.logHPDConst`, `Nat.logHPDConst_coassoc`, `descPochhammer_succ_comp_X_add_one`, `descPochhammer_mul_descPochhammer_range`, `descPochhammer_mul_descPochhammer`, `descPochhammer_mul_descPochhammer_sum_range`, `descPochhammer_zmod_prime`.
- `Module.End.descPochhammerEndo`, `Module.End.multiDescPochhammerEndo`.
- `DividedPowerAlgebra.tensorAugIdeal`, `DividedPowerAlgebra.tensorDividedPowers`, `DividedPowerAlgebra.coordDpMonomial`, `DividedPowerAlgebra.dpMonomialBasis`, `DividedPowerAlgebra.logComulGen`, `DividedPowerAlgebra.logComul`, `DividedPowerAlgebra.logBialgebra`.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Berthelot 1974](https://doi.org/10.1007/bfb0068636), *Cohomologie Cristalline des Schémas de Caractéristique p > 0*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*


### Relative Logarithmic Derivations and Logification Invariance

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.LogDifferential.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/LogDifferential/Derivation.lean) · 37 public theorems · 8 definitions · 475 lines

Kato's relative logarithmic derivations `(D, dlog)` over commutative rings and monoids, functoriality of Kato logification, `B`-module structure and pushforward/pullback calculus, comparison with ordinary derivations on trivial logarithmic structures, and Kato logification invariance.

**Main declarations**

- `MonoidHom.Logification.map`: functorial pushforward `α₀.Logification →* β.Logification`.
- `LogDerivation`, `LogDerivation.ext`, `LogDerivation.map_preLog`, `LogDerivation.map_base`, `LogDerivation.dlog_mul`, `LogDerivation.dlog_pow`, `LogDerivation.map_pow`, `LogDerivation.dlog_units_inv`, `LogDerivation.dlog_eq_of_eq_unit`: relative logarithmic derivations `(D, dlog)` and their basic calculus.
- `LogDerivation.compLinearMap`, `LogDerivation.comap`: covariant `B`-linear pushforward and contravariant pullback of relative logarithmic derivations.
- `LogDerivation.trivialLogEquiv`, `LogDerivation.logificationEquiv`: comparison with ordinary `Derivation A B E` on trivial logarithmic structures and invariance under Kato logification.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kato & Nakayama 1999](https://doi.org/10.2996/kmj/1138044041), *Log Betti cohomology, log étale cohomology, and log de Rham cohomology of log schemes over C*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*


### Universal Logarithmic Kähler Differentials, Logification Invariance, and Exact Sequences

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.LogDifferential.Kaehler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/LogDifferential/Kaehler.lean) · 44 public theorems · 18 definitions · 781 lines

Kato's universal `B`-module `Ω¹_{(B, M)/(A, M₀)}` of relative logarithmic Kähler differentials (`LogKaehlerDifferential A B β f₀`), its universal representing isomorphism `liftEquiv`, comparison with ordinary Kähler differentials on trivial logarithmic structures, invariance under Kato logification, the logarithmic first fundamental exact sequence, and the Kato–Nakayama conormal exact sequence with vanishing and quotient isomorphism for log-generated ideals.

**Main declarations**

- `LogKaehlerDifferential.relSubmodule`, `LogKaehlerDifferential`, `LogKaehlerDifferential.mkQ`, `LogKaehlerDifferential.D`, `LogKaehlerDifferential.dlog`, `LogKaehlerDifferential.universal`, `LogKaehlerDifferential.span_range_D_union_dlog`, `LogKaehlerDifferential.hom_ext`: Kato's universal module of relative logarithmic Kähler differentials and generator API.
- `LogKaehlerDifferential.lift`, `LogKaehlerDifferential.liftEquiv`, `LogKaehlerDifferential.liftEquiv_naturality`: universal representing `B`-linear isomorphism `(Ω¹_{(B, M)/(A, M₀)} →ₗ[B] E) ≃ₗ[B] LogDerivation A B β f₀ E`.
- `LogKaehlerDifferential.trivialLogEquiv`, `LogKaehlerDifferential.logificationEquiv`: comparison with ordinary `Ω[B⁄A]` on trivial logarithmic structures and invariance under Kato logification.
- `LogKaehlerDifferential.map`, `LogKaehlerDifferential.mapBaseChange`, `LogKaehlerDifferential.towerProj`, `LogKaehlerDifferential.towerProj_surjective`, `LogKaehlerDifferential.range_mapBaseChange_eq_ker_towerProj`: functoriality and the exact logarithmic first fundamental sequence.
- `LogKaehlerDifferential.conormalMap`, `LogKaehlerDifferential.quotientProj`, `LogKaehlerDifferential.quotientProj_surjective`, `LogKaehlerDifferential.range_conormalMap_eq_ker_quotientProj`, `LogKaehlerDifferential.conormalMap_eq_zero_of_isLogGeneratedIdeal`, `LogKaehlerDifferential.quotientEquivOfIsLogGeneratedIdeal`, `LogKaehlerDifferential.conormalMap_span_X_ne_zero`: the exact Kato–Nakayama conormal sequence, vanishing and quotient isomorphism for log-generated ideals, and a nonzero witness.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kato & Nakayama 1999](https://doi.org/10.2996/kmj/1138044041), *Log Betti cohomology, log étale cohomology, and log de Rham cohomology of log schemes over C*; [Tsuji 1999](https://doi.org/10.1007/s002220050330), *p-adic étale cohomology and crystalline cohomology in the semi-stable reduction case*


### Monoid-Algebra Logarithmic Differentials, Free Coordinate Bases, and Hollow Logarithmic Points

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.LogDifferential.MonoidAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/LogDifferential/MonoidAlgebra.lean) · 9 public theorems · 10 definitions · 482 lines

This module computes the universal module `Ω¹_{(B, M)/(A, M₀)}` of relative logarithmic Kähler differentials on monoid algebras and hollow logarithmic points:

- For any additive monoid homomorphism `ψ : P →+ Q`, the explicit `A[Q]`-linear isomorphism `LogKaehlerDifferential.addMonoidAlgebraEquiv` identifying `Ω¹_{(A[Q], Q)/(A[P], P)}` with `A[Q] ⊗[ℤ] coker(ψ^gp)`.
- Free rank-`r` coordinate bases `LogKaehlerDifferential.coordinateBasis` and `LogKaehlerDifferential.logifiedCoordinateBasis` over `A[ℕ^r]` for both the pre-logarithmic and Kato-logified coordinate charts.
- The hollow logarithmic point isomorphism `LogKaehlerDifferential.hollowPointEquiv`, free basis `LogKaehlerDifferential.hollowPointBasis`, and nontriviality separation `LogKaehlerDifferential.subsingleton_kaehler_and_nontrivial_hollowPoint`.

**Main declarations**

- `LogKaehlerDifferential.addMonoidAlgebraEquiv`, `LogKaehlerDifferential.addMonoidAlgebraEquiv_one_tmul_of`, `LogKaehlerDifferential.addMonoidAlgebraEquiv_symm_dlog`: explicit monoid-algebra cokernel isomorphism `A[Q] ⊗[ℤ] coker(ψ^gp) ≃ₗ[A[Q]] Ω¹_{(A[Q], Q)/(A[P], P)}`.
- `LogKaehlerDifferential.coordinateBasis`, `LogKaehlerDifferential.coordinateBasis_apply`, `LogKaehlerDifferential.instModuleFreeCoordinate`, `LogKaehlerDifferential.logifiedCoordinateBasis`, `LogKaehlerDifferential.logifiedCoordinateBasis_apply`, `LogKaehlerDifferential.instModuleFreeLogifiedCoordinate`: free rank-`r` coordinate bases on `A[ℕ^r]` before and after Kato logification.
- `LogKaehlerDifferential.hollowPointEquiv`, `LogKaehlerDifferential.hollowPointEquiv_single`, `LogKaehlerDifferential.hollowPointEquiv_symm_dlog`, `LogKaehlerDifferential.hollowPointBasis`, `LogKaehlerDifferential.hollowPointBasis_apply`, `LogKaehlerDifferential.instModuleFreeHollowPoint`, `LogKaehlerDifferential.instModuleFiniteHollowPoint`, `LogKaehlerDifferential.nontrivial_hollowPoint`, `LogKaehlerDifferential.subsingleton_kaehler_and_nontrivial_hollowPoint`: hollow logarithmic point differentials, freeness, finiteness, and nontriviality separation from classical `Ω[A⁄A]`.

**Sources**: [Ogus 2018](https://doi.org/10.1017/9781316941614), *Lectures on Logarithmic Algebraic Geometry*; [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Kato 1994](https://doi.org/10.2307/2374941), *Toric Singularities*; [Kato & Nakayama 1999](https://doi.org/10.2996/kmj/1138044041), *Log Betti cohomology, log étale cohomology, and log de Rham cohomology of log schemes over C*


### The Divided-Power Koszul–de Rham Complex and Characteristic-Free Poincaré Lemma

`PaperLib.AlgebraicGeometry.LogCrystallineCohomology.PoincareLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LogCrystallineCohomology/PoincareLemma.lean) · 50 public theorems · 21 definitions · 1,049 lines

In prime characteristic `p`, polynomial de Rham cohomology fails the Poincaré lemma because `d(x_i^p) = p x_i^{p-1} dx_i = 0` obstructs integrating `x_i^{p-1} dx_i`. Replacing polynomials by divided powers restores `d_DP(γ_{n+1}(e_i)) = γ_n(e_i) ⊗ e_i` with unit coefficient `1`, making the divided-power Koszul–de Rham complex acyclic in all positive degrees over every commutative ring.

**Main declarations**

- `DividedPowerAlgebra.dpExteriorParityInvolution`, `DividedPowerAlgebra.dpDeRhamWedge`, `DividedPowerAlgebra.dpDeRhamDiff`, `DividedPowerAlgebra.dpDeRhamDegreeDiff`, `DividedPowerAlgebra.dpDeRhamExactSubmodule`, `DividedPowerAlgebra.dpDeRhamCohomologySubmodule`, `DividedPowerAlgebra.dpDeRhamCohomology`, `DividedPowerAlgebra.dpDeRhamCohomologyMk`.
- `DividedPowerAlgebra.piBasis`, `DividedPowerAlgebra.dpKoszulBasis`, `DividedPowerAlgebra.dpKoszulDegreeBasis`, `DividedPowerAlgebra.dpFirstActiveIndex`, `DividedPowerAlgebra.dpAugmentationProj`, `DividedPowerAlgebra.dpPoincareHomotopy`, `DividedPowerAlgebra.dpPoincareDegreeHomotopy`, `DividedPowerAlgebra.dpDeRhamCohomologyZeroEquiv`, `DividedPowerAlgebra.instSubsingletonDPDeRhamCohomologySucc`.

**Sources**: [Berthelot & Ogus 2015](https://doi.org/10.1515/9781400867318), *Notes on Crystalline Cohomology*; [Berthelot 1974](https://doi.org/10.1007/bfb0068636), *Cohomologie Cristalline des Schémas de Caractéristique p > 0*; [Roby 1963](https://doi.org/10.24033/asens.1124), *Lois polynômes et lois formelles en théorie des modules*


