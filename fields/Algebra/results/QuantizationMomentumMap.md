# Quantization Momentum Map

Area `PaperLib.Algebra.QuantizationMomentumMap` of DeepMind's PaperLib: 9 modules, 493 public theorems, 116 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 52 | Quantum Momentum Maps, Enveloping Lifts, and Invariant Centers |
| `Cocycle` | 62 | Scaled Quantum Momentum Maps, Central Cocycles, and Uniqueness |
| `EnvelopingAlgebra` | 25 | The Universal Enveloping Algebra of a Poisson Algebra |
| `FormalStar` | 110 | Formal Star Products and Saturated Deformation Subalgebras |
| `NaturalLimit` | 62 | Natural Maps, Parameter Saturation, and Semiclassical Ideal Pushforwards |
| `PoissonAlgebra` | 75 | Algebraic Poisson Algebras, Classical Comomentum Maps, and the Lie-Poisson Algebra |
| `Reduction` | 39 | Quantum Hamiltonian Reduction and Endomorphism Duality |
| `SemiclassicalLimit` | 47 | Semiclassical Limits and PBW Deformation Quantization |
| `StrictStarProduct` | 21 | Formal and Strict Holomorphic Star Products in Deformation Quantization |

### Quantum Momentum Maps, Enveloping Lifts, and Invariant Centers

`PaperLib.Algebra.QuantizationMomentumMap.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/Basic.lean) · 52 public theorems · 8 definitions · 711 lines

Given a Lie algebra `L` over a commutative ring `R`, a unital associative `R`-algebra `A`, and a Lie algebra homomorphism `ρ : L →ₗ⁅R⁆ TauCeti.derivationLieAlgebra R A` acting on `A` by `R`-derivations, a **quantum momentum map** for `ρ` is a Lie algebra homomorphism `Φ : L →ₗ⁅R⁆ A` (where `A` carries the commutator Lie bracket `⁅a, b⁆ = a * b - b * a`) whose adjoint commutators reproduce the derivations `ρ x`: `∀ (x : L) (a : A), Φ x * a - a * Φ x = (ρ x : Module.End R A) a`, equivalently `(TauCeti.innerDerivation R).comp Φ = ρ`.

**Main declarations**

- `LieHom.IsQuantumMomentumMap`: predicate stating that `Φ : L →ₗ⁅R⁆ A` implements the derivation action `ρ : L →ₗ⁅R⁆ TauCeti.derivationLieAlgebra R A` by inner derivations.
- `LieHom.derivationInvariants`: the `R`-subalgebra `A^L` of elements annihilated by `ρ x` for all `x : L`.
- `LieHom.derivationProd`: componentwise derivation action of `L` on `A × B`.
- `LieHom.IsQuantumMomentumMap.eq_zero_of_commRing`, `LieHom.exists_isQuantumMomentumMap_commRing_iff`: vanishing obstruction for quantum momentum maps into commutative `R`-algebras.
- `LieHom.polynomialDerivativeAction`, `LieHom.matrixDiagZeroLieHom`: canonical `R`-derivation action `r ↦ r (d/dX)` on `Polynomial R` admitting no quantum momentum map, and canonical top-left diagonal Lie homomorphism `R →ₗ⁅R⁆ Matrix (Fin 2) (Fin 2) R` realizing a nonzero inner derivation action over any `[Nontrivial R]`.
- `AlgHom.IsEnvelopingMomentumMap`: predicate stating that `F : UniversalEnvelopingAlgebra R L →ₐ[R] A` restricts along `UniversalEnvelopingAlgebra.ι R` to a quantum momentum map for `ρ`.
- `AlgHom.IsEnvelopingMomentumMap.harishChandraCenterHom`: canonical `R`-algebra homomorphism `Subalgebra.center R (UniversalEnvelopingAlgebra R L) →ₐ[R] Subalgebra.center R ρ.derivationInvariants`.

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Xu 1998](https://doi.org/10.1007/s002200050446), *Fedosov *-Products and Quantum Momentum Maps*; [Gutt & Rawnsley 2003](https://doi.org/10.1023/b:math.0000017717.51035.f1), *Natural Star Products on Symplectic Manifolds and Quantum Moment Maps*; [Müller-Bahns & Neumaier 2003](https://doi.org/10.1016/j.geomphys.2003.10.003), *Some remarks on G-invariant Fedosov star products and quantum momentum mappings*


### Scaled Quantum Momentum Maps, Central Cocycles, and Uniqueness

`PaperLib.Algebra.QuantizationMomentumMap.Cocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/Cocycle.lean) · 62 public theorems · 11 definitions · 923 lines

In physical and geometric quantization, commutators of quantum observables carry a deformation scalar `ħ : R`, and an `R`-linear generator map `Φ : L →ₗ[R] A` satisfying the infinitesimal innerness law `Φ x * a - a * Φ x = ħ • (ρ x : Module.End R A) a` need not preserve Lie brackets on the nose. Its failure to be an `ħ`-scaled Lie homomorphism is measured by the `R`-bilinear momentum cocycle `LinearMap.scaledMomentumCocycle ħ Φ x y = (Φ x * Φ y - Φ y * Φ x) - ħ • Φ ⁅x, y⁆`.

**Main declarations**

- `LinearMap.IsScaledWeakQuantumMomentumMap`, `LinearMap.IsWeakQuantumMomentumMap`, `LinearMap.IsScaledQuantumMomentumMap`: `ħ`-scaled weak, unscaled weak, and `ħ`-scaled quantum momentum map predicates for `Φ : L →ₗ[R] A`.
- `LinearMap.scaledMomentumCocycle`, `LinearMap.momentumCocycle`: `R`-bilinear `ħ`-scaled and unscaled quantum momentum cocycles `L →ₗ[R] L →ₗ[R] A`.
- `LinearMap.IsScaledQuantumMomentumMap.toLieHom`, `LinearMap.IsScaledQuantumMomentumMap.unscaleUnits`: specialization at `ħ = 1` and rescaling by units `u : Rˣ` to genuine `LieHom.IsQuantumMomentumMap`s.
- `LinearMap.IsScaledWeakQuantumMomentumMap.scaledMomentumCocycle_mem_center`, `LinearMap.IsScaledWeakQuantumMomentumMap.smul_scaledMomentumCocycle_jacobi`, `LinearMap.IsWeakQuantumMomentumMap.momentumCocycle_jacobi`: unconditional centrality and the cyclic Chevalley-Eilenberg `2`-cocycle identity.
- `LieHom.addCentral`, `LieHom.IsQuantumMomentumMap.eq_on_derivedSeries_one`, `LieHom.IsQuantumMomentumMap.unique_of_derivedSeries_one_eq_top`: central-character classification and uniqueness on perfect Lie algebras (`LieAlgebra.derivedSeries R L 1 = ⊤`).
- `LieHom.FirstWeylAlgebra`, `LieHom.weylWeakMomentumMap`, `LieHom.weylTranslationAction`, `LieHom.not_exists_isQuantumMomentumMap_weylTranslationAction`: the first Weyl algebra `W₁(R)` and its central-cocycle obstruction to quantum momentum maps.

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Woodhouse 1992](https://doi.org/10.1093/oso/9780198536734.001.0001), *Geometric Quantization*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Xu 1998](https://doi.org/10.1007/s002200050446), *Fedosov *-Products and Quantum Momentum Maps*; [Gutt & Rawnsley 2003](https://doi.org/10.1023/b:math.0000017717.51035.f1), *Natural Star Products on Symplectic Manifolds and Quantum Moment Maps*; [Müller-Bahns & Neumaier 2004](https://doi.org/10.1007/s11005-004-0614-x), *Invariant Star Products of Wick Type: Classification and Quantum Momentum Mappings*; [Hamachi 2002](https://doi.org/10.1142/s0129055x02001314), *Quantum moment maps and invariants for G-invariant star products*


### The Universal Enveloping Algebra of a Poisson Algebra

`PaperLib.Algebra.QuantizationMomentumMap.EnvelopingAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/EnvelopingAlgebra.lean) · 25 public theorems · 18 definitions · 1,116 lines

Given a commutative ring `R` and an algebraic Poisson `R`-algebra `(P, B)`, the universal enveloping algebra `Poisson.EnvelopingAlgebra R B` (denoted $U(P)$ in the literature on Poisson representations and quantization) is the associative unital `R`-algebra generated by two copies `mulMap a` ($m(a)$) and `hamMap a` ($h(a)$) of `P`, subject to `R`-linearity and the relations

**Main declarations**

- `Poisson.EnvelopingPair`, `Poisson.EnvelopingPair.ext`, `Poisson.EnvelopingPair.ham_one`: compatible pairs `(mul, ham)` of `R`-linear maps from `(P, B)` into an associative `R`-algebra.
- `Poisson.EnvelopingAlgebra`, `Poisson.EnvelopingAlgebra.Rel`, `Poisson.EnvelopingAlgebra.mulMap`, `Poisson.EnvelopingAlgebra.hamMap`, `Poisson.EnvelopingAlgebra.canonicalPair`: the universal enveloping algebra of `(P, B)` and its canonical generators.
- `Poisson.EnvelopingAlgebra.liftEquiv`, `Poisson.EnvelopingAlgebra.hom_ext`, `Poisson.EnvelopingAlgebra.induction`: universal property, extensionality, and structural induction.
- `Poisson.EnvelopingAlgebra.map`, `Poisson.EnvelopingAlgebra.map_id`, `Poisson.EnvelopingAlgebra.map_comp`: covariant functoriality along Poisson algebra morphisms.
- `Poisson.EnvelopingAlgebra.actionHom`, `Poisson.EnvelopingAlgebra.commRingOfZero`: regular representation on `(P, B)` and commutativity for the zero Poisson bracket.
- `Poisson.EnvelopingAlgebra.hamWord`, `Poisson.EnvelopingAlgebra.span_mulMap_hamWord`, `Poisson.EnvelopingAlgebra.linearIndependent_hamWord`, `Poisson.EnvelopingAlgebra.freePoissonOneEquiv`: Poincare-Birkhoff-Witt basis for `FreePoissonAlgebra R X` and isomorphism `U(P_R({*})) ≃ₐ[R] R[X_0, X_1]`.

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Oh 1999](https://doi.org/10.1080/00927879908826556), *Poisson enveloping algebras*; [Umirbaev 2012](https://doi.org/10.1016/j.jalgebra.2012.01.003), *Universal enveloping algebras and universal derivations of Poisson algebras*; [Oh, Park & Shin 2002](https://doi.org/10.1081/agb-120014673), *A Poincaré–Birkhoff–Witt theorem for Poisson enveloping algebras*; [Lü, Wang & Zhuang 2015](https://doi.org/10.1016/j.jalgebra.2014.12.010), *Universal enveloping algebras of Poisson Hopf algebras*; [Lambre, Ospel & Vanhaecke 2017](https://doi.org/10.1016/j.jalgebra.2017.05.001), *Poisson enveloping algebras and the Poincaré–Birkhoff–Witt theorem*


### Formal Star Products and Saturated Deformation Subalgebras

`PaperLib.Algebra.QuantizationMomentumMap.FormalStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/FormalStar.lean) · 110 public theorems · 18 definitions · 1,393 lines

Given a commutative `R`-algebra `P` and `R`-bilinear cochains `c : ℕ → P →ₗ[R] P →ₗ[R] P`, `c` defines a normalized associative formal star product on `FormalStarSeries c` (wrapping Mathlib's `PowerSeries P`) whenever `c 0 = LinearMap.mul R P`, higher cochains `c (m + 1)` vanish on `1`, and Gerstenhaber's associativity identities hold at every order `n`.

**Main declarations**

- `LinearMap.IsStarProductCoeffs`, `LinearMap.IsBidifferentialStarProduct`: normalized associative and bidifferential star-product cochain predicates.
- `FormalStarSeries`: nominal wrapper around `PowerSeries P` carrying the star-product `Ring`, `Algebra R`, and `Algebra R[X]` instances under `[Fact (LinearMap.IsStarProductCoeffs c)]`.
- `FormalStarSeries.formalParam`, `FormalStarSeries.constLinear`, `FormalStarSeries.evalZero`, `FormalStarSeries.starPoissonBracket`: parameter, constant-series map, `ħ = 0` specialization, and skew-symmetrized first-order bracket.
- `FormalStarSeries.isCentralRegularQuantization_evalZero`, `FormalStarSeries.isUnit_sub_param_of_isUnit`: semiclassical limit and scalar-shift units.
- `FormalStarSeries.IsParamSaturated`, `FormalStarSeries.restrictEvalZero`, `FormalStarSeries.ker_restrictEvalZero_eq_asIdeal_iff`, `FormalStarSeries.isCentralRegularQuantization_restrictEvalZero_iff`, `FormalStarSeries.quotLiftEvalZero_bijective_iff`, `FormalStarSeries.quotEquivOfIsParamSaturated`, `FormalStarSeries.ne_top_of_not_isUnit_sub_param`: `ħ`-saturation equivalence and proper-subalgebra criterion for `R[X]`-subalgebras.
- `LinearMap.classicalStarCoeffs`, `LinearMap.projectionStarCoeffs`, `FormalStarSeries.subdiagSubalgebra`: positive and separating `[Nontrivial R]` witnesses.

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Bayen, Flato, Fronsdal et al. 1978](https://doi.org/10.1016/0003-4916(78)90224-5), *Deformation theory and quantization. I. Deformations of symplectic structures*; [Kontsevich 2003](https://doi.org/10.1023/b:math.0000027508.00421.bf), *Deformation Quantization of Poisson Manifolds*; [Fedosov 1994](https://doi.org/10.4310/jdg/1214455536), *A simple geometrical construction of deformation quantization*; [Bayen, Flato, Fronsdal et al. 1978](https://doi.org/10.1016/0003-4916(78)90225-7), *Deformation theory and quantization. II. Physical applications*; [Cattaneo, Felder & Tomassini 2002](https://doi.org/10.1215/s0012-7094-02-11524-5), *From local to global deformation quantization of Poisson manifolds*; [Bertelson, Bieliavsky & Gutt 1998](https://doi.org/10.1023/a:1007598606137), *Parametrizing Equivalence Classes of Invariant Star Products*


### Natural Maps, Parameter Saturation, and Semiclassical Ideal Pushforwards

`PaperLib.Algebra.QuantizationMomentumMap.NaturalLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/NaturalLimit.lean) · 62 public theorems · 15 definitions · 983 lines

This module develops quotient, saturation, and natural specialization infrastructure for semiclassical limits of deformations (`[Oh12]`, `arXiv:1607.03322` §1):

1. **Two-sided quotient algebra maps and central-regular quotients**: `TwoSidedIdeal.Quotient.mkAlgHom` lifts `mkRingHom` to `A →ₐ[R] A ⧸ I` with kernel `ker_mkAlgHom`, `commRingOfCommutatorMem` gives `A ⧸ I` a diamond-free `CommRing` structure when commutators lie in `I`, and `AlgHom.isCentralRegularQuantization_of_ker_eq_span` builds `AlgHom.IsCentralRegularQuantization`.
2. **Parameter saturation and Oh's ideal pushforward**: `TwoSidedIdeal.IsParamSaturated I ħ` states `∀ c, ħ * c ∈ I → c ∈ I`, with lattice/morphism closure (`isParamSaturated_comap_of_isUnit`, `isParamSaturated_of_isUnit_image`), and `AlgHom.IsCentralRegularQuantization.map_isPoissonIdeal` pushes `ħ`-saturated ideals to Poisson ideals under `hπ.semiclassicalPoissonBracket`.
3. **Oh's natural maps and Laurent-basis injectivity**: For `π_fam : (μ : ι) → A →ₐ[R₀] F μ` and `π₁ : A →ₐ[R₀] P`, we construct `Algebra.prodSpec` (`γ`), `Algebra.specLimitMap` (`Γ`), and `Algebra.hatSpecLimitMap` (`\widehat{Γ}`), prove Poisson-ideal pushforward (`hatSpecLimitMap_map_isPoissonIdeal`), and deduce joint injectivity (`pi_injective_of_laurentBasis`, `prodSpec_injective_of_laurentBasis`) via `RingHom.laurent_eval₂_family_injective`.
4. **`[Nontrivial R]` positive and negative saturation witnesses**: On `ReesDiffOre R g = (R[t])[f][e; id, t * g ∂/∂f]` specializing modulo `t` to `R[f][e]`, `g = f` exhibits a proper nonzero `t`-saturated ideal mapping to a proper nonzero Poisson ideal over `[Nontrivial R]`, while `g = 1` shows `TwoSidedIdeal.span {e ^ 2, t * e}` is not `t`-saturated and maps to `Ideal.span {e ^ 2}`, failing to be Poisson when `(2 : R) ≠ 0`.

**Main declarations**

- `TwoSidedIdeal.Quotient.mkAlgHom`, `TwoSidedIdeal.Quotient.commRingOfCommutatorMem`, `TwoSidedIdeal.asIdeal_span_singleton_of_mem_center`, `AlgHom.isCentralRegularQuantization_of_ker_eq_span`, `AlgHom.isCentralRegularQuantization_mkAlgHom_span`.
- `TwoSidedIdeal.IsParamSaturated`, `TwoSidedIdeal.isParamSaturated_comap_of_isUnit`, `TwoSidedIdeal.isParamSaturated_of_isUnit_image`, `AlgHom.IsCentralRegularQuantization.mem_map_iff_of_surjective`, `AlgHom.IsCentralRegularQuantization.map_isPoissonIdeal`.
- `Algebra.prodSpec`, `Algebra.specLimitMap`, `Algebra.hatSpecLimitMap`, `Algebra.hatSpecLimitMap_map_isPoissonIdeal`, `Algebra.hatSpecLimitMap_map_isPoissonIdeal_of_lift`, `Algebra.pi_injective_of_laurentBasis`, `Algebra.prodSpec_injective_of_laurentBasis`, `Algebra.prodSpec_injective_of_laurentBasis_semilinear`.
- `Algebra.ReesDiffOre`, `Algebra.reesDiffSpecializationZero`, `Algebra.isCentralRegularQuantization_reesDiffSpecializationZero`, `Algebra.exists_isParamSaturated_map_isPoissonIdeal_nontrivial`, `Algebra.not_isParamSaturated_span_weyl_sq_param`, `Algebra.not_isPoissonIdeal_map_span_weyl_sq_param`, `Algebra.not_isPoissonIdeal_map_span_weyl_sq_param_rat`.

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Cohn 2003](https://doi.org/10.1007/978-0-85729-428-9), *Basic Algebra: Groups, Rings and Fields*; [Oh 1999](https://doi.org/10.1080/00927879908826556), *Poisson enveloping algebras*; [Gutt & Rawnsley 2003](https://doi.org/10.1023/b:math.0000017717.51035.f1), *Natural Star Products on Symplectic Manifolds and Quantum Moment Maps*; [Shepler & Witherspoon 2014](https://doi.org/10.1090/s0002-9947-2014-06118-7), *A Poincaré-Birkhoff-Witt theorem for quadratic algebras with group actions*; [Oh, Park & Shin 2002](https://doi.org/10.1081/agb-120014673), *A Poincaré–Birkhoff–Witt theorem for Poisson enveloping algebras*


### Algebraic Poisson Algebras, Classical Comomentum Maps, and the Lie-Poisson Algebra

`PaperLib.Algebra.QuantizationMomentumMap.PoissonAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/PoissonAlgebra.lean) · 75 public theorems · 17 definitions · 971 lines

To avoid `Bracket` diamonds with `Ring.instBracket` (`⁅f, g⁆ = 0` on commutative rings) while working over arbitrary commutative rings `R` (including characteristic `2`), an algebraic Poisson bracket on a commutative `R`-algebra `P` is modeled as `B : P →ₗ[R] P →ₗ[R] P` satisfying `LinearMap.IsPoissonBracket` (alternating diagonal, Jacobi identity, and right Leibniz rule).

**Main declarations**

- `LinearMap.IsPoissonBracket`, `LinearMap.IsPoissonBracket.hamiltonianDerivation`, `LinearMap.IsPoissonBracket.commutator_hamiltonianDerivation`, `LinearMap.IsPoissonBracket.poissonCenter`, `LinearMap.IsPoissonBracket.poissonCenter_toSubmodule_eq_ker`: Poisson brackets, Hamiltonian derivations, and the Poisson center as `LinearMap.ker`.
- `LinearMap.IsPoissonAlgHom`, `LinearMap.IsPoissonIdeal`, `LinearMap.IsPoissonBracket.quotient`, `LinearMap.IsPoissonBracket.eq_quotient_iff_isPoissonAlgHom_mkₐ`: Poisson morphisms, Poisson ideals, and unique quotient Poisson brackets.
- `LinearMap.IsCoisotropicIdeal`, `LinearMap.IsPoissonBracket.poissonIdealizer`, `LinearMap.IsPoissonBracket.restrictIdealizer`, `LinearMap.IsPoissonBracket.coisotropicReduction`: coisotropic ideals, Poisson idealizers, and algebraic Marsden-Weinstein-Meyer coisotropic reduction.
- `LinearMap.IsClassicalComomentumMap`, `LinearMap.IsPoissonBracket.comomentAction`, `LinearMap.IsClassicalComomentumMap.isCoisotropicIdeal_span_range`, `LinearMap.IsClassicalComomentumMap.mem_poissonIdealizer_span_range_iff`: classical comomentum maps, induced Hamiltonian Lie actions, and comomentum-ideal reduction criteria.
- `SymmetricAlgebra.liePoissonBracket`, `SymmetricAlgebra.isPoissonBracket_liePoissonBracket`, `SymmetricAlgebra.eq_liePoissonBracket_of_ι_ι`, `SymmetricAlgebra.isClassicalComomentumMap_ι`: the Lie-Poisson bracket on `SymmetricAlgebra R L`, uniqueness, and comomentum property of `ι`.

**Sources**: [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Vaisman 1994](https://doi.org/10.1007/978-3-0348-8495-2), *Lectures on the Geometry of Poisson Manifolds*; [Libermann & Marle 1987](https://doi.org/10.1007/978-94-009-3807-6), *Symplectic Geometry and Analytical Mechanics*; [Cannas da Silva 2008](https://doi.org/10.1007/978-3-540-45330-7), *Lectures on Symplectic Geometry*; [Abraham & Marsden 2008](https://doi.org/10.1090/chel/364), *Foundations of Mechanics*; [Marsden & Weinstein 1974](https://doi.org/10.1016/0034-4877(74)90021-4), *Reduction of symplectic manifolds with symmetry*


### Quantum Hamiltonian Reduction and Endomorphism Duality

`PaperLib.Algebra.QuantizationMomentumMap.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/Reduction.lean) · 39 public theorems · 12 definitions · 769 lines

Given a Lie algebra `L` over a commutative ring `R`, an associative unital `R`-algebra `A`, a derivation action `ρ : L →ₗ⁅R⁆ TauCeti.derivationLieAlgebra R A`, a quantum momentum map `Φ : L →ₗ⁅R⁆ A` for `ρ`, and a Lie algebra character `χ : LieAlgebra.LieCharacter R L`, algebraic quantum Hamiltonian reduction replaces the vanishing locus of `Φ - χ` by the left ideal `Φ.momentumLeftIdeal χ = Ideal.span (Set.range (Φ.shiftCharacter χ))`, passes to its idealizer subalgebra `Φ.momentumIdealizer χ`, and forms the associative unital quotient `R`-algebra `Φ.QuantumReduction χ = Φ.momentumIdealizer χ ⧸ Φ.momentumReductionIdeal χ`.

**Main declarations**

- `LieHom.shiftCharacter`, `LieHom.IsQuantumMomentumMap.shiftCharacter`: character-shifted Lie homomorphism `x ↦ Φ x - algebraMap R A (χ x)` preserving the quantum momentum map property.
- `LieHom.momentumLeftIdeal`, `LieHom.momentumIdealizer`, `LieHom.momentumReductionIdeal`: quantum momentum left ideal `J_χ`, momentum idealizer subalgebra `N_A(J_χ)`, and two-sided trace ideal inside `N_A(J_χ)`.
- `LieHom.IsQuantumMomentumMap.apply_mem_momentumLeftIdeal`, `LieHom.mem_momentumIdealizer_iff_shiftCharacter_mul_mem`, `LieHom.IsQuantumMomentumMap.mem_momentumIdealizer_iff_apply_mem`: derivation stability of `J_χ` and the three-way characterization of `N_A(J_χ)`.
- `LieHom.QuantumReduction`, `LieHom.quantumReductionMk`: quantum Hamiltonian reduction `R`-algebra `N_A(J_χ) ⧸ J_χ` and its quotient `R`-algebra homomorphism.
- `LieHom.momentumIdealizerToEndMulOpAlgHom`, `LieHom.quantumReductionEndMulOpAlgEquiv`: opposite endomorphism duality `Φ.QuantumReduction χ ≃ₐ[R] (Module.End A (A ⧸ Φ.momentumLeftIdeal χ))ᵐᵒᵖ`.
- `LieHom.IsQuantumMomentumMap.quantumKirwanHom`, `LieHom.lift_sub_algebraMap_lift_mem_momentumLeftIdeal`, `LieHom.IsQuantumMomentumMap.quantumKirwanHom_harishChandra`: quantum Kirwan homomorphism, universal enveloping congruence modulo `J_χ`, and central character specialization.
- `LieHom.matrixBottomRightUnit`, `LieHom.matrixBottomRightReduced`: bottom-right matrix unit witness on `Matrix (Fin 2) (Fin 2) R` for `LieHom.matrixDiagZeroLieHom` realizing strict inclusions `⊥ < J_0 < N_A(J_0) < ⊤`, nontriviality of `QuantumReduction`, and an explicit nonzero reduced idempotent over any `[Nontrivial R]`.

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Abraham & Marsden 2008](https://doi.org/10.1090/chel/364), *Foundations of Mechanics*; [Libermann & Marle 1987](https://doi.org/10.1007/978-94-009-3807-6), *Symplectic Geometry and Analytical Mechanics*; [Marsden & Weinstein 1974](https://doi.org/10.1016/0034-4877(74)90021-4), *Reduction of symplectic manifolds with symmetry*; [Xu 1998](https://doi.org/10.1007/s002200050446), *Fedosov *-Products and Quantum Momentum Maps*; [Kowalzig, Neumaier & Pflaum 2005](https://doi.org/10.1007/s00023-005-0215-y), *Phase Space Reduction of Star Products on Cotangent Bundles*; [Hamachi 2002](https://doi.org/10.1142/s0129055x02001314), *Quantum moment maps and invariants for G-invariant star products*; [Gutt & Rawnsley 2003](https://doi.org/10.1023/b:math.0000017717.51035.f1), *Natural Star Products on Symplectic Manifolds and Quantum Moment Maps*


### Semiclassical Limits and PBW Deformation Quantization

`PaperLib.Algebra.QuantizationMomentumMap.SemiclassicalLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/SemiclassicalLimit.lean) · 47 public theorems · 13 definitions · 913 lines

Given a unital associative `R`-algebra `A`, a commutative `R`-algebra `P`, a central regular deformation parameter `ħ ∈ Subalgebra.center R A` whose left multiplication `x ↦ ħ * x` is injective, and a surjective `R`-algebra homomorphism `π : A →ₐ[R] P` with kernel `RingHom.ker (π : A →+* P) = Ideal.span {ħ}`, Dirac's correspondence principle constructs a canonical algebraic Poisson bracket on `P` by dividing associative commutators `a * b - b * a` by `ħ` in `A` and reducing modulo `ħ`, while descending `ħ`-scaled quantum momentum maps to classical comomentum maps on `P`.

**Main declarations**

- `AlgHom.IsCentralRegularQuantization`: predicate stating that `ħ` is central and left-regular in `A` and `π : A →ₐ[R] P` is surjective with kernel `Ideal.span {ħ}`.
- `AlgHom.IsCentralRegularQuantization.commutatorDiv`: the unique `R`-bilinear exact commutator quotient `δ_ħ : A →ₗ[R] A →ₗ[R] A` satisfying `ħ * δ_ħ a b = a * b - b * a`.
- `LinearMap.IsElementScaledQuantumMomentumMap`: predicate for an `R`-linear map `Φ : L →ₗ[R] A` to be an `ħ`-scaled quantum momentum map for `ρ : L →ₗ⁅R⁆ TauCeti.derivationLieAlgebra R A`.
- `AlgHom.IsCentralRegularQuantization.semiclassicalPoissonBracket`: the Dirac-Poisson bracket on `P` characterized by `{π a, π b}_ħ = π (δ_ħ a b)`.
- `AlgHom.IsCentralRegularQuantization.semiclassicalAction`: descended Lie algebra action `L →ₗ⁅R⁆ Derivation R P P` of an `ħ`-annihilating derivation action on `A`.
- `AlgHom.IsCentralRegularQuantization.isClassicalComomentumMap_semiclassical`: semiclassical descent of an `ħ`-scaled quantum momentum map `Φ` to a classical comomentum map `π ∘ Φ`.
- `TauCeti.UniversalEnvelopingAlgebra.reesAdjointAction`: coefficientwise adjoint derivation action of `L` on `TauCeti.UniversalEnvelopingAlgebra.reesAlgebra R L`.
- `TauCeti.UniversalEnvelopingAlgebra.isElementScaledQuantumMomentumMap_reesGenerator`: the PBW Rees generator map `reesGenerator R L` is a `reesParameter R L`-scaled quantum momentum map.
- `TauCeti.UniversalEnvelopingAlgebra.isCentralRegularQuantization_reesSpecializationZero`, `semiclassicalPoissonBracket_reesSpecializationZero_eq_liePoissonBracket`, `semiclassicalAction_reesSpecializationZero_eq_lieModuleDerivation`: PBW semiclassical recovery of the Lie-Poisson algebra on `SymmetricAlgebra R L`.

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Laurent-Gengoux, Pichereau & Vanhaecke 2012](https://doi.org/10.1007/978-3-642-31090-4), *Poisson Structures*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Bayen, Flato, Fronsdal et al. 1978](https://doi.org/10.1016/0003-4916(78)90224-5), *Deformation theory and quantization. I. Deformations of symplectic structures*; [Oh, Park & Shin 2002](https://doi.org/10.1081/agb-120014673), *A Poincaré–Birkhoff–Witt theorem for Poisson enveloping algebras*; [Shepler & Witherspoon 2014](https://doi.org/10.1090/s0002-9947-2014-06118-7), *A Poincaré-Birkhoff-Witt theorem for quadratic algebras with group actions*; [Lambre, Ospel & Vanhaecke 2017](https://doi.org/10.1016/j.jalgebra.2017.05.001), *Poisson enveloping algebras and the Poincaré–Birkhoff–Witt theorem*


### Formal and Strict Holomorphic Star Products in Deformation Quantization

`PaperLib.Algebra.QuantizationMomentumMap.StrictStarProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/QuantizationMomentumMap/StrictStarProduct.lean) · 21 public theorems · 4 definitions · 264 lines

This module connects formal star products over Poisson algebras (`FormalStarSeries`) with analytic / strict holomorphic deformation quantization over locally convex and topological algebras:

- `DeformationQuantization.IsFormalStarProduct`: formal star product coefficients $(C_n)_{n \ge 0}$ quantizing a Poisson algebra $(P, \{\cdot, \cdot\})$ via $C_0(f, g) = f g$, unitality of $1$, formal associativity, and semiclassical commutator $C_1(f, g) - C_1(g, f) = \{f, g\}$.
- `DeformationQuantization.IsDeformationDomain`: connected nonempty open parameter domains $\mathfrak{D} \subseteq \mathbb{C}$ admitting $0$ as a punctured accumulation point (`AccPt 0`), including $\mathbb{C}$ itself, open disks $B_r(0)$, and punctured open neighborhoods of $0$.
- `DeformationQuantization.StrictStarProduct`: strict deformation quantizations $(\mathcal{A}, \star_\hbar)_{\hbar \in \mathfrak{D}}$ of a topological Poisson $\mathbb{C}$-algebra $(\mathcal{A}, \{\cdot, \cdot\})$, requiring continuous associative products $\star_\hbar$ with shared unit $1$, locally convex Fréchet holomorphy of $\hbar \mapsto f \star_\hbar g$ on $\mathfrak{D}$, classical limit $f \star_\hbar g \to f \cdot g$, and TVS $\hbar$-derivative of the commutator tending to $i \{f, g\}$ as $\hbar \to 0$ within $\mathfrak{D} \setminus \{0\}$.
- Uniqueness and evaluation at $\hbar = 0 \in \mathfrak{D}$ in Hausdorff topological algebras, scalar linearity of $\star_\hbar$, and the canonical classical strict star product witness when $\{\cdot, \cdot\} = 0$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsFormalStarProduct`, `isFormalStarProduct_def`, `isFormalStarProduct_iff`, `IsFormalStarProduct.isPoissonBracket`, `IsFormalStarProduct.isStarProductCoeffs`, `IsFormalStarProduct.classical_limit`, `IsFormalStarProduct.semiclassical_limit`, `IsFormalStarProduct.starPoissonBracket_eq`, `isFormalStarProduct_classical_zero`, `IsDeformationDomain`, `isDeformationDomain_def`, `isDeformationDomain_iff`, `IsDeformationDomain.isOpen`, `IsDeformationDomain.accPt_zero`, `IsDeformationDomain.nhdsWithin_diff_zero_neBot`, `accPt_zero_of_isOpen_mem`, `isDeformationDomain_univ`, `isDeformationDomain_ball_zero`, `StrictStarProduct`, `algebraMap_star`, `star_algebraMap`, `star_zero_eq_mul`, `commutatorDeriv_zero_eq`, `classicalStrictStarProduct`, `classicalStrictStarProduct_star_apply`

**Sources**: [Waldmann 2007](https://doi.org/10.1007/978-3-540-72518-3), *Poisson-Geometrie und Deformationsquantisierung*; [Woodhouse 1992](https://doi.org/10.1093/oso/9780198536734.001.0001), *Geometric Quantization*; [Bieliavsky & Maeda 2002](https://doi.org/10.1023/a:1022211827438), *Convergent Star Product Algebras on ‘ax+b’*; [Soloviev 2013](https://doi.org/10.1063/1.4815996), *Algebras with convergent star products and their representations in Hilbert spaces*; [Schötz & Waldmann 2017](https://doi.org/10.1016/j.jfa.2017.09.012), *Convergent star products for projective limits of Hilbert spaces*; [Kraus, Roth, Schötz & Waldmann 2019](https://doi.org/10.1016/j.jfa.2019.02.011), *A convergent star product on the Poincaré disc*; [Heins, Roth & Waldmann 2022](https://doi.org/10.1007/s00208-022-02384-x), *Convergent star products on cotangent bundles of Lie groups*


