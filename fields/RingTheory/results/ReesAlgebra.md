# Rees Algebra

Area `PaperLib.RingTheory.ReesAlgebra` of DeepMind's PaperLib: 18 modules, 839 public theorems, 232 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AssociatedGraded` | 50 | Associated Graded Isomorphism, Fiber Cones, and Analytic Spread of Rees Algebras |
| `Basic` | 89 | Functoriality, Specializations, Veronese Subalgebras, and Permanence of Rees Algebras |
| `BrodmannStability` | 22 | Brodmann's Asymptotic Stability Theorem for Associated Primes of Ideal Powers |
| `Deformation` | 33 | Universal `T⁻¹`-Deformation of the Extended Rees Algebra |
| `Dilatation/Basic` | 51 | Multi-Centered Dilatations of Commutative Rings |
| `Dilatation/Universal` | 13 | Universal Property, Reindexing, and Two-Stage Decomposition of Dilatations |
| `EdgeIdealRees` | 60 | Toric and Rees Defining Ideals of Graph Edge Ideals |
| `Elimination` | 37 | Domain Torsion, Elimination Ideals, and Gröbner Presentations of Rees Algebras |
| `Extended` | 57 | The Extended Rees Algebra, Internal `ℤ`-Grading, and Ordinary Rees Embedding |
| `FiberCone` | 28 | Northcott–Rees Module Finiteness, Fiber-Cone Dimension Invariance, and Analytic Spread Witnesses |
| `IntersectionAlgebra/Basic` | 64 | Intersection Algebra of Two Ideals |
| `IntersectionAlgebra/Classical` | 13 | Classical Geometric Overlaps for Monomial Intersection Algebras |
| `IntersectionAlgebra/Monomial` | 31 | Monomial Intersection Algebras, Exponent Submonoids, and Real Cones |
| `JacobianDual` | 71 | Jacobian Duals, Taylor Presentations, and Binomial Minors |
| `LinearType` | 71 | Symmetric Presentations and Ideals of Linear Type |
| `Multigraded` | 91 | The Multigraded Rees Algebra, `(ι →₀ ℕ)`- and `(ι →₀ ℤ)`-Gradings, and Functoriality |
| `RegularSequence` | 49 | Regular Sequences of Length at Most Two and Linear-Type Witnesses |
| `Villarreal` | 9 | Villarreal's Presentation Theorem for Edge Toric and Rees Defining Ideals |

### Associated Graded Isomorphism, Fiber Cones, and Analytic Spread of Rees Algebras

`PaperLib.RingTheory.ReesAlgebra.AssociatedGraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/AssociatedGraded.lean) · 50 public theorems · 14 definitions · 775 lines

For ideals `I` and `J` of a commutative ring `R`, this module characterizes the extended scalar ideal `J.map (algebraMap R (reesAlgebra I))` coefficientwise inside `reesAlgebra I`, constructs the canonical surjective `R`-algebra projection `reesAlgebra.toAssociatedGraded I` onto `Ideal.AssociatedGraded I` with kernel `I.map (algebraMap R (reesAlgebra I))`, and establishes the associated graded and fiber-cone quotient and base-change isomorphisms together with finite-type and Noetherian permanence. Over a local ring `R`, it defines the special fiber ring `Ideal.SpecialFiberRing I` and the analytic spread `Ideal.analyticSpread I`, proving `(⊥ : Ideal R).analyticSpread = 0`.

**Main declarations**

- `reesAlgebra.mem_map_algebraMap_iff`, `reesAlgebra.monomial_mem_map_algebraMap_iff`, `reesAlgebra.monomialDegreeOne_mem_map_algebraMap_iff`, `reesAlgebra.algebraMap_mem_map_algebraMap_iff`: coefficient characterization of extended scalar ideals `J.map (algebraMap R (reesAlgebra I))`.
- `reesAlgebra.toAssociatedGraded`, `reesAlgebra.associatedGraded_map_comp_toAssociatedGraded`, `reesAlgebra.toAssociatedGraded_surjective`, `reesAlgebra.ker_toAssociatedGraded`: surjective `R`-algebra projection onto `I.AssociatedGraded`, functoriality, and kernel identification.
- `reesAlgebra.quotientMapIdealEquivAssociatedGraded`, `reesAlgebra.quotientMapIdealQuotEquivAssociatedGraded`, `reesAlgebra.tensorQuotientEquivAssociatedGraded`, `Ideal.AssociatedGraded.finiteType_quotient_of_fg`, `Ideal.AssociatedGraded.isNoetherianRing_of_fg`: associated graded quotient and base-change isomorphisms, finite-type generation over `R ⧸ I`, and Noetherianity.
- `reesAlgebra.FiberCone`, `reesAlgebra.FiberCone.mk`, `reesAlgebra.FiberCone.quotientEquiv`, `reesAlgebra.tensorQuotientEquivFiberCone`, `reesAlgebra.fiberConeSelfEquivAssociatedGraded`, `reesAlgebra.FiberCone.finiteType_of_fg`, `reesAlgebra.FiberCone.isNoetherianRing_of_fg`, `reesAlgebra.FiberCone.mapOfLe`, `reesAlgebra.fiberConeBotEquiv`, `Ideal.SpecialFiberRing`, `Ideal.analyticSpread`, `Ideal.analyticSpread_bot`: fiber cones modulo `J`, functoriality along subideals, special fiber rings over local rings, and analytic spread.

**Literature-linked results**

- *theorem, close match* — Noetherian/finite-type structure of the special fiber ring of a finitely generated ideal over a local ring and Northcott–Rees analytic spread (3 declarations; Northcott & Rees 1954)
- *theorem, exact match* — Canonical isomorphism R[IT]/IR[IT] ≃ gr_I(R) and Noetherian inheritance of associated graded rings (3 declarations; Bruns & Herzog 1998)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*


### Functoriality, Specializations, Veronese Subalgebras, and Permanence of Rees Algebras

`PaperLib.RingTheory.ReesAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Basic.lean) · 89 public theorems · 18 definitions · 960 lines

For an ideal `I` of a commutative ring `R`, Mathlib defines the Rees algebra `reesAlgebra I` as the `R`-subalgebra of `R[X]` consisting of polynomials whose `n`-th coefficient lies in `I ^ n`, and `TauCeti.RingTheory.ReesAlgebra.Grading` equips it with its internal `ℕ`-grading `reesAlgebra.grade I`. This module establishes:

1. **Boundary and lattice laws**: `reesAlgebra_bot`, `reesAlgebra.botEquiv`, `reesAlgebra_top`, `reesAlgebra.topEquiv`, monotonicity (`reesAlgebra.mono`, `reesAlgebra.inclusionAlgHom`), intersection laws (`reesAlgebra.le_inf`, `reesAlgebra.inf_eq_iff`, `reesAlgebra.inf_eq_of_isCoprime`), and the non-coprime strict containment witness in `MvPolynomial (Fin 2) ℤ`.
2. **Graded functoriality**: `reesAlgebra.mapRingHom`, `reesAlgebra.mapGradedRingHom`, `reesAlgebra.mapAlgHom`, identity and composition laws, injectivity and surjectivity criteria, `reesAlgebra.equivOfRingEquiv`, and `reesAlgebra.congr`.
3. **Scalar specializations**: `reesAlgebra.eval`, `reesAlgebra.evalZero` with kernel equal to `(HomogeneousIdeal.irrelevant (reesAlgebra.grade I)).toIdeal` inducing `reesAlgebra.quotientIrrelevantEquiv`, and `reesAlgebra.evalOne` mapping the irrelevant ideal onto `I`.
4. **Veronese subalgebras and permanence**: `reesAlgebra.veroneseSubalgebra`, `reesAlgebra.veroneseExpand`, `reesAlgebra.veroneseEquiv`, permanence equivalences `nontrivial_reesAlgebra_iff`, `isReduced_reesAlgebra_iff`, and `isDomain_reesAlgebra_iff`, unit characterization `isUnit_reesAlgebra_iff` and `reesAlgebra.unitsEquiv` over integral domains, and `[Nontrivial]` witnesses over `ℤ` and `ZMod 4`.

**Main declarations**

- `reesAlgebra_bot`, `reesAlgebra.botEquiv`, `reesAlgebra_top`, `reesAlgebra.topEquiv`, `reesAlgebra.mono`, `reesAlgebra.inclusionAlgHom`, `reesAlgebra.le_inf`, `reesAlgebra.inf_eq_iff`, `reesAlgebra.inf_eq_of_isCoprime`, `reesAlgebra.reesAlgebra_inf_lt_mvPolynomial`, `reesAlgebra.exists_reesAlgebra_inf_lt`.
- `reesAlgebra.map_mem_reesAlgebra`, `reesAlgebra.mapRingHom`, `reesAlgebra.mapGradedRingHom`, `reesAlgebra.mapAlgHom`, `reesAlgebra.mapRingHom_mem_grade`, `reesAlgebra.mapRingHom_id`, `reesAlgebra.mapRingHom_comp`, `reesAlgebra.mapRingHom_injective`, `reesAlgebra.mapRingHom_surjective`, `reesAlgebra.equivOfRingEquiv`, `reesAlgebra.congr`.
- `reesAlgebra.eval`, `reesAlgebra.evalZero`, `reesAlgebra.ker_evalZero_eq_irrelevant`, `reesAlgebra.quotientIrrelevantEquiv`, `reesAlgebra.evalOne`, `reesAlgebra.map_evalOne_irrelevant`.
- `reesAlgebra.veroneseSubalgebra`, `reesAlgebra.expand_mem_reesAlgebra`, `reesAlgebra.veroneseExpand`, `reesAlgebra.veroneseEquiv`, `reesAlgebra.instNontrivial`, `reesAlgebra.instIsReduced`, `reesAlgebra.instIsDomain`, `nontrivial_reesAlgebra_iff`, `isReduced_reesAlgebra_iff`, `isDomain_reesAlgebra_iff`, `isUnit_reesAlgebra_iff`, `reesAlgebra.unitsEquiv`.

**Literature-linked results**

- *theorem, exact match* — Reducedness, domain inheritance, coprime ideal intersection, Veronese identification, and unit characterization of Rees algebras (6 declarations; Huneke & Swanson 2006)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*


### Brodmann's Asymptotic Stability Theorem for Associated Primes of Ideal Powers

`PaperLib.RingTheory.ReesAlgebra.BrodmannStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/BrodmannStability.lean) · 22 public theorems · 3 definitions · 934 lines

For an ideal `I` of a commutative Noetherian ring `R`, Brodmann's theorem (1979) establishes that the sets `associatedPrimes R (R ⧸ I ^ t)` stabilize for all sufficiently large `t : ℕ`.

**Main declarations**

- `Ideal.associatedPrimes_gradedPiece_subset_pow_succ`, `Ideal.associatedPrimes_pow_succ_subset_union`: exact-sequence bounds for `associatedPrimes R (R ⧸ I ^ (n + 1))`.
- `Ideal.associatedPrimes_associatedGraded_finite`, `Ideal.finite_iUnion_associatedPrimes_gradedPiece`: finiteness of associated primes of `I.AssociatedGraded` and of all graded pieces `I.GradedPiece n`.
- `Ideal.associatedPrimes_gradedPiece_eventually_subset_succ`, `Ideal.associatedPrimes_gradedPiece_eventually_eq`: eventual monotonicity and stabilization of `associatedPrimes R (I.GradedPiece n)`.
- `Ideal.brodmann_associatedPrimes_pow_eventually_eq`: Brodmann's asymptotic stability theorem for `associatedPrimes R (R ⧸ I ^ t)`.
- `Ideal.assocPrimesStabilityIndex`, `Ideal.assocPrimesStabilityIndex_def`, `Ideal.associatedPrimes_pow_eq_assocPrimesStabilityIndex`, `Ideal.assocPrimesStabilityIndex_le_iff`, `Ideal.assocPrimesStabilityIndex_le`, `Ideal.succ_le_assocPrimesStabilityIndex_of_associatedPrimes_pow_ne`, `Ideal.assocPrimesStabilityIndex_top`, `Ideal.one_le_assocPrimesStabilityIndex_of_ne_top`, `Ideal.assocPrimesStabilityIndex_eq_zero_iff`, `Ideal.assocPrimesStabilityIndex_bot_of_isDomain`, `Ideal.IsMaximal.assocPrimesStabilityIndex_eq_one`: stability index and API.
- `Ideal.assocPrimesStabilityIndex_bot_int`, `Ideal.triangleEdgeIdeal`, `Ideal.triangleEdgeIdeal_def`, `Ideal.idealOfVars_notMem_associatedPrimes_triangleEdgeIdeal`, `Ideal.idealOfVars_mem_associatedPrimes_triangleEdgeIdeal_sq`, `Ideal.two_le_assocPrimesStabilityIndex_triangleEdgeIdeal`: concrete witnesses over `ℤ` and `ℚ[X₀, X₁, X₂]`.

**Literature-linked results**

- *theorem, exact match* — Brodmann's theorem: Ass(I^n/I^{n+1}) and Ass(R/I^n) stabilize for all sufficiently large n over a Noetherian ring (6 declarations; Brodmann 1979)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Brodmann 1979](https://doi.org/10.2307/2042097), *Asymptotic stability of Ass(M/I^n M)*


### Universal `T⁻¹`-Deformation of the Extended Rees Algebra

`PaperLib.RingTheory.ReesAlgebra.Deformation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Deformation.lean) · 33 public theorems · 5 definitions · 639 lines

For an ideal `I` of a commutative semiring (or commutative ring) `R`, the extended Rees algebra `extendedReesAlgebra I = R[I T, T⁻¹]` with inverse deformation parameter `u := invParam I = T⁻¹` organizes the `I`-adic filtration and degeneration to `I.AssociatedGraded = gr_I(R)` into a one-parameter family:

1. Multiplication by `u` is regular on `extendedReesAlgebra I`, membership in `(u)^k` is characterized coefficientwise by `coeff (m - k) ∈ I ^ m` for all `m : ℕ`, and contracting `(u)^k` along `algebraMap R (extendedReesAlgebra I)` recovers `I ^ k`.
2. Over a commutative ring `R`, sending negative powers of `T` to `0` and `a Tⁿ` (`n : ℕ`) to its degree-`n` class in `I.AssociatedGraded` defines a surjective `R`-algebra homomorphism `extendedReesAlgebra.toAssociatedGraded I` with kernel `(u)`, inducing the special-fiber isomorphism `(extendedReesAlgebra I ⧸ (u)) ≃ₐ[R] I.AssociatedGraded`.
3. Over a commutative ring `R`, evaluation at `T = 1` defines a surjective `R`-algebra homomorphism `extendedReesAlgebra.evalOne I : extendedReesAlgebra I →ₐ[R] R` with kernel `(u - 1)`, inducing the generic-fiber isomorphism `(extendedReesAlgebra I ⧸ (u - 1)) ≃ₐ[R] R`.
4. Inverting `u` exhibits `R[T;T⁻¹]` as `IsLocalization.Away (invParam I) R[T;T⁻¹]`.

**Main declarations**

- `extendedReesAlgebra.isRegular_invParam`, `extendedReesAlgebra.isSMulRegular_invParam`, `extendedReesAlgebra.mem_span_invParam_pow_iff`, `extendedReesAlgebra.mem_span_pow_invParam_iff`, `extendedReesAlgebra.mem_span_invParam_iff`, `extendedReesAlgebra.algebraMap_mem_span_invParam_pow_iff`, `extendedReesAlgebra.comap_algebraMap_span_invParam_pow`: regularity of `T⁻¹`, exact coefficient characterization of `(T⁻¹)^k`, and scalar contraction `(T⁻¹)^k ∩ R = I^k`.
- `extendedReesAlgebra.isLocalization_away_invParam`: `R[T;T⁻¹]` is the localization of `extendedReesAlgebra I` away from `invParam I`.
- `extendedReesAlgebra.toAssociatedGraded`, `extendedReesAlgebra.toAssociatedGraded_toExtended`, `extendedReesAlgebra.toAssociatedGraded_comp_toExtended`, `extendedReesAlgebra.toAssociatedGraded_surjective`, `extendedReesAlgebra.ker_toAssociatedGraded`, `extendedReesAlgebra.quotientInvParamEquivAssociatedGraded`: special fiber `gr_I(R)` at `T⁻¹ = 0`.
- `extendedReesAlgebra.evalOne`, `extendedReesAlgebra.evalOne_toExtended`, `extendedReesAlgebra.evalOne_comp_toExtended`, `extendedReesAlgebra.evalOne_surjective`, `extendedReesAlgebra.ker_evalOne`, `extendedReesAlgebra.quotientInvParamSubOneEquiv`: generic fiber `R` at `T = 1`, together with concrete `ℤ` deformation witnesses at `I = Ideal.span {2}`.

**Literature-linked results**

- *theorem, exact match* — Regularity of u = T⁻¹, filtration recovery (u^n) ∩ R = I^n, Laurent localization away from u, and special/generic fiber exactness (5 declarations; Fulton 1998)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*


### Multi-Centered Dilatations of Commutative Rings

`PaperLib.RingTheory.ReesAlgebra.Dilatation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Dilatation/Basic.lean) · 51 public theorems · 13 definitions · 777 lines

Given a commutative semiring `A` and a multicenter `M = {(M_i, a_i)}_{i ∈ I}` consisting of an index type `I`, a family of ideals `M_i ≤ A`, and a family of elements `a_i ∈ A`, the multi-centered dilatation `A[M]` is the universal `A`-algebra in which each `a_i` becomes a non-zero-divisor and each extended ideal `M_i A[M]` becomes contained in `a_i A[M]`.

**Main declarations**

- `PaperLib.RingTheory.Multicenter`: bundled multicenter `(index, ideal, elem)` over a commutative semiring `A`.
- `PaperLib.RingTheory.Multicenter.largeIdeal`, `PaperLib.RingTheory.Multicenter.familyPow`, `PaperLib.RingTheory.Multicenter.prodLargeIdealPower`: enlarged ideals `M_i + (a_i)`, denominator multi-powers `a^ν`, and ideal products `L^ν`, with `@[simp]` evaluation lemmas and additive and multiplicative closure lemmas.
- `PaperLib.RingTheory.Multicenter.PreDil`, `PaperLib.RingTheory.Multicenter.dilRel`, `PaperLib.RingTheory.Multicenter.dilSetoid`, `PaperLib.RingTheory.Multicenter.Dilatation`: pre-dilatation representatives, equivalence relation, setoid, and quotient dilatation `A[M]`.
- `PaperLib.RingTheory.Multicenter.instCommSemiringDilatation`, `PaperLib.RingTheory.Multicenter.instCommRingDilatation`, `PaperLib.RingTheory.Multicenter.instAlgebraDilatation`: commutative semiring, commutative ring, and `A`-algebra structures on `M.Dilatation`.
- `PaperLib.RingTheory.Multicenter.Dilatation.frac`, `PaperLib.RingTheory.Multicenter.Dilatation.fracSingle`, `PaperLib.RingTheory.Multicenter.Dilatation.induction_on`: fraction constructors and induction principle.
- `PaperLib.RingTheory.Multicenter.Dilatation.algebraMap_familyPow_mul_frac`, `PaperLib.RingTheory.Multicenter.Dilatation.algebraMap_elem_pow_mul_frac`, `PaperLib.RingTheory.Multicenter.Dilatation.algebraMap_elem_mul_fracSingle`, `PaperLib.RingTheory.Multicenter.Dilatation.map_ideal_le_span_elem`, `PaperLib.RingTheory.Multicenter.Dilatation.nonZeroDivisor_algebraMap_elem`, `PaperLib.RingTheory.Multicenter.Dilatation.nonZeroDivisor_algebraMap_familyPow`, `PaperLib.RingTheory.Multicenter.Dilatation.algebraMap_mem_nonZeroDivisors_of_mem_nonZeroDivisors` — fundamental fraction identities, ideal divisibility, and non-zero-divisor properties.
- `PaperLib.RingTheory.intPolynomialTwoXMulticenter`, `PaperLib.RingTheory.intPolynomialTwoXGenerator`: concrete non-vacuity and proper-overring non-localization witnesses on `ℤ[X]` with `M = (X)` and `a = 2`.

**Literature-linked results**

- *theorem, close match* — Establishes the multi-centered dilatation equivalence relation and proves injectivity of the base algebra map when center denominators are non-zero-divisors. (3 declarations; Mayeux 2024; Bosch, Lütkebohmert & Raynaud 1990)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Mayeux 2024](https://doi.org/10.1007/s00031-024-09894-9), *Multi-centered Dilatations, Congruent Isomorphisms and Rost Double Deformation Space*


### Universal Property, Reindexing, and Two-Stage Decomposition of Dilatations

`PaperLib.RingTheory.ReesAlgebra.Dilatation.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Dilatation/Universal.lean) · 13 public theorems · 8 definitions · 493 lines

This module develops the categorical and functorial properties of multi-centered dilatations over a commutative ring `A`:

1. **Universal property**: `PaperLib.RingTheory.Multicenter.Dilatation.desc`, `@[simp] desc_frac`, `desc_fracSingle`, `@[ext] algHom_ext`, `algHom_eq_desc`, and `existsUnique_algHom`.
2. **Canonical set-indexed reindexing**: `PaperLib.RingTheory.Multicenter.reindex` (collapsing duplicate center pairs onto `Set.range (fun i ↦ (M.ideal i, M.elem i))`) and `PaperLib.RingTheory.Multicenter.Dilatation.reindexAlgEquiv : (M.reindex).Dilatation ≃ₐ[A] M.Dilatation`.
3. **Two-stage decomposition**: `PaperLib.RingTheory.Multicenter.restrict M K`, `PaperLib.RingTheory.Multicenter.complement M K`, `PaperLib.RingTheory.Multicenter.Dilatation.restrictToDilatation M K`, `PaperLib.RingTheory.Multicenter.Dilatation.twoStageAlgHom`, `PaperLib.RingTheory.Multicenter.Dilatation.twoStageAlgHom_unique`, `PaperLib.RingTheory.Multicenter.Dilatation.twoStageAlgEquiv : (M.complement K).Dilatation ≃ₐ[(M.restrict K).Dilatation] M.Dilatation`, and `PaperLib.RingTheory.Multicenter.Dilatation.existsUnique_twoStageAlgEquiv`.

**Public declarations** (extracted from source; the module docstring lists none)

`desc`, `desc_frac`, `desc_fracSingle`, `algHom_ext`, `algHom_eq_desc`, `existsUnique_algHom`, `reindex`, `reindex_ideal`, `reindex_elem`, `reindexAlgEquiv`, `restrict`, `restrict_ideal`, `restrict_elem`, `complement`, `complement_ideal`, `complement_elem`, `restrictToDilatation`, `twoStageAlgHom`, `twoStageAlgHom_unique`, `twoStageAlgEquiv`, `existsUnique_twoStageAlgEquiv`

**Literature-linked results**

- *theorem, exact match* — Proves the universal property and unique two-stage decomposition isomorphism for multi-centered dilatations. (4 declarations; Mayeux 2024; Bosch, Lütkebohmert & Raynaud 1990)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Mayeux 2024](https://doi.org/10.1007/s00031-024-09894-9), *Multi-centered Dilatations, Congruent Isomorphisms and Rost Double Deformation Space*


### Toric and Rees Defining Ideals of Graph Edge Ideals

`PaperLib.RingTheory.ReesAlgebra.EdgeIdealRees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/EdgeIdealRees.lean) · 60 public theorems · 20 definitions · 958 lines

This module develops the binomial and linear-syzygy presentation theory of toric and Rees defining ideals of graph edge ideals `G.edgeIdeal k` over an arbitrary commutative ring `k` and simple graph `G : SimpleGraph V`:

1. **Edge exponent vectors, edge monomials, toric ideals, and Rees defining ideals**: `SimpleGraph.edgeSym2Exponent`, `SimpleGraph.edgeSym2Monomial`, `SimpleGraph.edgeExponent`, the canonical identification `SimpleGraph.span_range_edgeSym2Monomial_eq_edgeIdeal` with `SimpleGraph.edgeIdeal`, `SimpleGraph.edgeToricHom`, `SimpleGraph.edgeToricIdeal` (defined via `TauCeti.toricIdeal k G.edgeExponent`), `SimpleGraph.edgeReesHom` (defined via `reesAlgebra.mvPolynomialSumEval`), `SimpleGraph.edgeReesDefiningIdeal`, the quotient presentation `SimpleGraph.quotientEdgeReesDefiningIdealEquiv`, and the contraction identity `SimpleGraph.comap_rename_inr_edgeReesDefiningIdeal`.
2. **Even closed walk binomials and linear Taylor syzygy ideals**: `SimpleGraph.EvenClosedWalk.oddMonomial`, `SimpleGraph.EvenClosedWalk.evenMonomial`, `SimpleGraph.EvenClosedWalk.binomial`, `SimpleGraph.EvenClosedWalk.reesBinomial`, `SimpleGraph.evenWalkBinomialIdeal`, `SimpleGraph.primitiveEvenWalkBinomialIdeal`, `SimpleGraph.adjacentEdgeSyzygy`, `SimpleGraph.adjacentEdgeSyzygyIdeal`, `SimpleGraph.taylorSyzygy`, `SimpleGraph.taylorSyzygyIdeal`, walk-symmetry identities, telescoping colon-ideal membership, and walk-splicing reduction to primitive walks of half-length `t ≥ 2` (with Villarreal's full presentation theorems proved in `PaperLib.RingTheory.ReesAlgebra.Villarreal`).

**Main declarations**

- `SimpleGraph.edgeSym2Exponent`, `SimpleGraph.edgeSym2Monomial`, `SimpleGraph.edgeExponent`, `SimpleGraph.span_range_edgeSym2Monomial_eq_edgeIdeal`, `SimpleGraph.edgeToricHom`, `SimpleGraph.edgeToricIdeal`, `SimpleGraph.edgeReesHom`, `SimpleGraph.edgeReesDefiningIdeal`, `SimpleGraph.quotientEdgeReesDefiningIdealEquiv`, `SimpleGraph.comap_rename_inr_edgeReesDefiningIdeal`.
- `SimpleGraph.EvenClosedWalk.oddMonomial`, `SimpleGraph.EvenClosedWalk.evenMonomial`, `SimpleGraph.EvenClosedWalk.binomial`, `SimpleGraph.EvenClosedWalk.reesBinomial`, `SimpleGraph.evenWalkBinomialIdeal`, `SimpleGraph.primitiveEvenWalkBinomialIdeal`, `SimpleGraph.adjacentEdgeSyzygy`, `SimpleGraph.adjacentEdgeSyzygyIdeal`, `SimpleGraph.taylorSyzygy`, `SimpleGraph.taylorSyzygyIdeal`, `SimpleGraph.EvenClosedWalk.prod_X_mul_reesBinomial_mem_adjacentEdgeSyzygyIdeal`, `SimpleGraph.evenWalkBinomialIdeal_eq_primitiveEvenWalkBinomialIdeal`.

**Literature-linked results**

- *theorem, exact match* — Even-walk binomial and Taylor-syzygy containment and chord/splicing reduction to primitive even closed walks in Rees algebras of edge ideals (6 declarations; Villarreal 1995)
- *theorem, close match* — Primitive even-walk binomial splicing identity for toric ideals of graphs (1 declaration; Ohsugi & Hibi 1999)

**Sources**: [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 1995](https://doi.org/10.1080/00927879508825412), *Rees algebras of edge ideals*; [Ohsugi & Hibi 1999](https://doi.org/10.1006/jabr.1999.7918), *Toric Ideals Generated by Quadratic Binomials*


### Domain Torsion, Elimination Ideals, and Gröbner Presentations of Rees Algebras

`PaperLib.RingTheory.ReesAlgebra.Elimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Elimination.lean) · 37 public theorems · 15 definitions · 799 lines

This module establishes:

1. **Power-annihilation and domain torsion characterization**: over any commutative ring `R`, every `z ∈ reesAlgebra.torsionIdeal I` is annihilated by a power of every `a ∈ I` (`exists_pow_smul_eq_zero_of_mem_torsionIdeal`). Over an integral domain `R`, `torsionIdeal I` equals the `R`-torsion submodule `Submodule.torsion R (SymmetricAlgebra R I)` (`mem_torsionIdeal_iff_exists_smul_eq_zero`, `torsionIdeal_restrictScalars_eq_torsion`), with non-domain sharpness witnesses over `ZMod 4` and a domain witness on the Veronese ideal.
2. **Universal Rees presentation and elimination ideal theorem**: `quotientKerMvPolynomialEvalEquiv`, `eliminationIdeal`, `eliminationEval`, `ker_eliminationEval`, `comap_rename_some_eliminationIdeal`, and `quotientEliminationComapEquiv` unconditionally over any commutative ring `R`.
3. **Flattened polynomial-ring Rees presentation, Gröbner elimination, and linear type**: for `R = MvPolynomial σ K`, `mvPolynomialSumEval`, `quotientKerMvPolynomialSumEvalEquiv`, `sumEliminationIdeal`, `comap_rename_some_sumEliminationIdeal`, `quotientSumEliminationComapEquiv`, `isGroebnerBasis_ker_mvPolynomialSumEval_of_optionLex`, `ker_mvPolynomialSumEval_eq_span_of_optionLex`, `sumLinearSyzygyIdeal`, and `isLinearType_iff_ker_mvPolynomialSumEval_eq`.

**Main declarations**

- `reesAlgebra.exists_pow_smul_eq_zero_of_mem_torsionIdeal`, `reesAlgebra.mem_torsionIdeal_iff_exists_smul_eq_zero`, `reesAlgebra.torsionIdeal_restrictScalars_eq_torsion`, `reesAlgebra.not_mem_torsionIdeal_algebraMap_two_zmod_four`, `reesAlgebra.torsionIdeal_zmodFourTwo_ne_torsion`, `reesAlgebra.exists_ne_zero_mem_torsionIdeal_and_smul_eq_zero_domain`.
- `reesAlgebra.quotientKerMvPolynomialEvalEquiv`, `reesAlgebra.eliminationIdeal`, `reesAlgebra.eliminationEval`, `reesAlgebra.ker_eliminationEval`, `reesAlgebra.comap_rename_some_eliminationIdeal`, `reesAlgebra.quotientEliminationComapEquiv`.
- `reesAlgebra.mvPolynomialSumEval`, `reesAlgebra.mvPolynomialSumEval_surjective`, `reesAlgebra.quotientKerMvPolynomialSumEvalEquiv`, `reesAlgebra.sumEliminationIdeal`, `reesAlgebra.comap_rename_some_sumEliminationIdeal`, `reesAlgebra.quotientSumEliminationComapEquiv`, `reesAlgebra.isGroebnerBasis_ker_mvPolynomialSumEval_of_optionLex`, `reesAlgebra.ker_mvPolynomialSumEval_eq_span_of_optionLex`, `reesAlgebra.sumLinearSyzygyIdeal`, `reesAlgebra.isLinearType_iff_ker_mvPolynomialSumEval_eq`.

**Literature-linked results**

- *theorem, exact match* — Elimination-ideal and Option.Lex Gröbner-basis computation of the defining equations of Rees algebras and linear-type syzygy characterization (6 declarations; Vasconcelos 1991)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Vasconcelos 1991](https://doi.org/10.1515/crll.1991.418.189), *On the equations of Rees algebras.*


### The Extended Rees Algebra, Internal `ℤ`-Grading, and Ordinary Rees Embedding

`PaperLib.RingTheory.ReesAlgebra.Extended` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Extended.lean) · 57 public theorems · 11 definitions · 739 lines

For a commutative semiring (or commutative ring) `R` and an ideal `I : Ideal R`, adjoining the inverse deformation parameter `u := T⁻¹` inside the Laurent polynomial algebra `R[T;T⁻¹]` cuts out the `ℤ`-graded extended Rees algebra `extendedReesAlgebra I = R[I T, T⁻¹]`, whose degree-`n` piece consists of the Laurent monomials `a Tⁿ` with `a ∈ I.extendedReesPiece n` (`I ^ n` for `n ≥ 0` and `⊤` for `n < 0`). This module constructs `extendedReesAlgebra I`, equips it with its internal `ℤ`-grading, proves algebra generation and finite-type / Noetherian permanence, and embeds the ordinary Rees algebra `reesAlgebra I` onto the nonnegative-degree subalgebra.

**Main declarations**

- `Ideal.extendedReesPiece`, `Ideal.extendedReesPiece_mul_le`, `Ideal.instGradedMonoidExtendedReesPiece`: the `ℤ`-indexed extended power ideals `I ^ n` (`n ≥ 0`) and `⊤` (`n < 0`) forming a multiplicative `ℤ`-graded family.
- `extendedReesAlgebra`, `mem_extendedReesAlgebra_iff`, `mem_extendedReesAlgebra_iff_nat`, `extendedReesAlgebra.algebraMap_apply`, `extendedReesAlgebra.invParam`, `extendedReesAlgebra.single`, `extendedReesAlgebra.monomialDegreeOne`: the extended Rees subalgebra of `R[T;T⁻¹]`, its inverse parameter `T⁻¹`, and its homogeneous Laurent monomials.
- `extendedReesAlgebra.grade`, `extendedReesAlgebra.isInternal_grade`, `extendedReesAlgebra.gradedAlgebra`: the internal `ℤ`-grading of `extendedReesAlgebra I`.
- `adjoin_invParam_union_eq_extendedReesAlgebra`, `adjoin_invParam_union_ideal_eq_extendedReesAlgebra`, `extendedReesAlgebra.fg`, `extendedReesAlgebra.finiteType_of_fg`, `reesAlgebra.toExtended`, `reesAlgebra.range_toExtended`, `reesAlgebra.equivNonnegExtended`: algebra generation, finite type and Noetherian permanence, the Rees embedding onto `extendedReesAlgebra.nonnegSubalgebra`, and concrete `ℤ` witnesses at `I = Ideal.span {(2 : ℤ)}`.

**Literature-linked results**

- *theorem, exact match* — Internal ℤ-grading, finite generation over R by T⁻¹ and IT when I is finitely generated, and embedding of the ordinary Rees algebra (5 declarations; Huneke & Swanson 2006)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*


### Northcott–Rees Module Finiteness, Fiber-Cone Dimension Invariance, and Analytic Spread Witnesses

`PaperLib.RingTheory.ReesAlgebra.FiberCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/FiberCone.lean) · 28 public theorems · 3 definitions · 817 lines

Building on `PaperLib.RingTheory.ReesAlgebra.AssociatedGraded` and `PaperLib.RingTheory.Filtration.HilbertCoeff`, this module proves both directions of the Northcott–Rees module-finiteness criterion relating reductions `K.IsReductionOn I R` to module finiteness of `reesAlgebra I` over `reesAlgebra K` along `reesAlgebra.inclusionAlgHom`. From this it deduces module finiteness, integrality, nilpotency of the kernel, and Krull dimension invariance of the induced fiber-cone homomorphism `reesAlgebra.FiberCone.mapOfLe`, yielding invariance of `Ideal.analyticSpread` along reductions over local rings. Finally, it constructs explicit `[Nontrivial]` witnesses over `ZMod (2 ^ 3)` (non-injective special-fiber reduction map with analytic spread `0`) and over the discrete valuation ring `Localization.AtPrime (Ideal.span {Polynomial.X})` (special fiber ring isomorphic to `K[X]` with analytic spread `1`).

**Main declarations**

- `reesAlgebra.isReductionOn_of_finite`, `Ideal.IsReductionOn.finite_inclusionAlgHom`, `Ideal.IsReductionOn.isIntegral_inclusionAlgHom`, `reesAlgebra.finite_inclusionAlgHom_iff_isReductionOn`: Northcott–Rees module-finiteness criterion and integrality of `reesAlgebra I` over `reesAlgebra K`.
- `Ideal.IsReductionOn.moduleFinite_fiberCone_range`, `Ideal.IsReductionOn.finite_fiberCone_mapOfLe`, `Ideal.IsReductionOn.isIntegral_fiberCone_range`, `Ideal.IsReductionOn.isIntegral_fiberCone_mapOfLe`, `Ideal.IsReductionOn.ker_fiberCone_mapOfLe_le_nilradical`, `Ideal.IsReductionOn.ringKrullDim_fiberCone_eq`, `Ideal.IsReductionOn.analyticSpread_eq`, `Ideal.analyticSpread_eq_zero_of_pow_eq_bot`: fiber-cone finiteness, integrality, nilpotent kernel, and Krull dimension / analytic spread invariance along reductions.
- `Ideal.maximalIdeal_zmod_two_cube`, `Ideal.span_four_lt_span_two_zmod_two_cube`, `Ideal.isReductionOn_span_four_span_two_zmod_two_cube`, `Ideal.zmodTwoCubeSpecialFiberNilpotent`, `Ideal.zmodTwoCubeSpecialFiberNilpotent_ne_zero`, `Ideal.mapOfLe_zmodTwoCubeSpecialFiberNilpotent`, `Ideal.zmodTwoCubeSpecialFiberNilpotent_sq`, `Ideal.not_injective_mapOfLe_specialFiberRing_zmod_two_cube`, `Ideal.analyticSpread_span_two_zmod_two_cube`, `Ideal.analyticSpread_span_four_zmod_two_cube`: Artinian local witness over `ZMod (2 ^ 3)`.
- `Polynomial.instIsPrimeSpanX`, `Ideal.specialFiberRingMaximalLocalizationSpanXRingEquiv`, `Ideal.analyticSpread_maximalIdeal_localization_span_X`, `Ideal.analyticSpread_maximalIdeal_localization_span_X_rat`: discrete valuation ring witness over `K[X]_{(X)}` and `ℚ[X]_{(X)}` with positive analytic spread `1`.

**Literature-linked results**

- *theorem, exact match* — Northcott–Rees theorem: J ⊆ I is a reduction iff R[IT] is module-finite over R[JT], inducing a finite integral fiber-cone morphism with nilpotent kernel and equal analytic spread ℓ(J) = ℓ(I) (8 declarations; Northcott & Rees 1954)

**Sources**: [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Northcott & Rees 1954](https://doi.org/10.1017/s0305004100029194), *Reductions of ideals in local rings*


### Intersection Algebra of Two Ideals

`PaperLib.RingTheory.ReesAlgebra.IntersectionAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/IntersectionAlgebra/Basic.lean) · 64 public theorems · 18 definitions · 1,014 lines

For a commutative semiring `R` and ideals `I, J : Ideal R`, the **intersection algebra** `ℬ_R(I, J) = ⨁_{r, s ∈ ℕ} (I ^ r ⊓ J ^ s) U ^ r V ^ s` is realized as an `R`-subalgebra of `MvPolynomial (Fin 2) R` (`U = MvPolynomial.X 0`, `V = MvPolynomial.X 1`), following Fields (2002), Malec (2014), Enescu–Malec (2014), and Enescu–Spiroff (2018).

**Main declarations**

- `PaperLib.Ideal.intersectionAlgebra`, `PaperLib.Ideal.intersectionAlgebra_def`, `PaperLib.Ideal.mem_intersectionAlgebra_iff`, `PaperLib.Ideal.mem_intersectionAlgebra_iff_support`, `PaperLib.Ideal.monomial_mem_intersectionAlgebra_iff`, `PaperLib.Ideal.C_mem_intersectionAlgebra`, `PaperLib.Ideal.intersectionAlgebra_algebraMap_apply`, `PaperLib.Ideal.intersectionAlgebra_as_sum_support`.
- `PaperLib.Ideal.intersectionAlgebraPiece`, `PaperLib.Ideal.mem_intersectionAlgebraPiece_iff`, `PaperLib.Ideal.intersectionAlgebraPieceEquiv`, `PaperLib.Ideal.isInternal_intersectionAlgebraPiece`, `PaperLib.Ideal.instGradedAlgebraIntersectionAlgebra`, `PaperLib.Ideal.coe_decompose_intersectionAlgebraPiece`.
- `PaperLib.Ideal.intersectionAlgebra_mono`, `PaperLib.Ideal.intersectionAlgebraSymmAlgEquiv`, `PaperLib.Ideal.intersectionAlgebra_top_top`, `PaperLib.Ideal.intersectionAlgebraTopTopEquiv`, `PaperLib.Ideal.intersectionAlgebra_bot_left`, `PaperLib.Ideal.intersectionAlgebra_bot_right`, `PaperLib.Ideal.intersectionAlgebra_bot_bot`, `PaperLib.Ideal.intersectionAlgebraBotBotEquiv`.
- `PaperLib.Ideal.instNontrivialIntersectionAlgebra`, `PaperLib.Ideal.nontrivial_intersectionAlgebra_iff`, `PaperLib.Ideal.instIsDomainIntersectionAlgebra`, `PaperLib.Ideal.isDomain_intersectionAlgebra_iff`, `PaperLib.Ideal.instIsReducedIntersectionAlgebra`, `PaperLib.Ideal.isReduced_intersectionAlgebra_iff`, `PaperLib.Ideal.expChar_intersectionAlgebra`.
- `PaperLib.Ideal.intersectionAlgebraMap`, `PaperLib.Ideal.intersectionAlgebraEquivOfRingEquiv`, `PaperLib.Ideal.intersectionAlgebraAlgEquivOfAlgEquiv`.
- `PaperLib.Ideal.intersectionAlgebraEvalZeroHom`, `PaperLib.Ideal.intersectionAlgebraEvalZeroAlgHom`, `PaperLib.Ideal.intersectionAlgebraAugIdeal`, `PaperLib.Ideal.mem_intersectionAlgebraAugIdeal_iff`, `PaperLib.Ideal.intersectionAlgebraQuotientAugIdealEquiv`, `PaperLib.Ideal.isMaximal_intersectionAlgebraAugIdeal`, `PaperLib.Ideal.isMaximal_intersectionAlgebraAugIdeal_iff`, `PaperLib.Ideal.intersectionAlgebraHomogeneousIdeal`, `PaperLib.Ideal.mem_intersectionAlgebraHomogeneousIdeal_iff`, `PaperLib.Ideal.intersectionAlgebraQuotientHomogeneousIdealEquiv`, `PaperLib.Ideal.isMaximal_intersectionAlgebraHomogeneousIdeal`.

**Sources**: [Fields 2002](https://doi.org/10.1006/jabr.2001.9020), *Lengths of Tors Determined by Killing Powers of Ideals in a Local Ring*; [Malec 2014](https://doi.org/10.1080/00927872.2013.804528), *On the Intersection Algebra of Principal Ideals*; [Enescu & Malec 2014](https://doi.org/10.1142/s021949881550108x), *Intersection algebras for principal monomial ideals in polynomial rings*; [Enescu & Spiroff 2018](https://doi.org/10.1142/s0218196719500036), *Computing the invariants of intersection algebras of principal monomial ideals*


### Classical Geometric Overlaps for Monomial Intersection Algebras

`PaperLib.RingTheory.ReesAlgebra.IntersectionAlgebra.Classical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/IntersectionAlgebra/Classical.lean) · 13 public theorems · 11 definitions · 807 lines

For a commutative semiring `k` and univariate polynomial ring `R = MvPolynomial (Fin 1) k`, this module establishes the two classical toric overlaps of monomial intersection algebras:

1. **Segre product** (Watanabe 2000, §3): `ℬ_{k[x]}((x), (x))` is canonically isomorphic over `k` to the Segre coordinate subalgebra `MvPolynomial.segreSubalgebra k (Fin 2) (Fin 2)` of `ℙ¹ × ℙ¹ ↪ ℙ³`, matching the four Segre generators `u_i v_j` (`i, j ∈ {0, 1}`) with `x U ^ i V ^ j`, preserving constant terms, and identifying `PaperLib.Ideal.intersectionAlgebraHomogeneousIdeal` with `MvPolynomial.SegreSubalgebra.maxIdeal k (Fin 2) (Fin 2)`.
2. **Rational normal scroll** (Watanabe–Yoshida 2005, Example 3.5): for every integer `a₁ ≥ 1`, `ℬ_{k[x]}((x ^ a₁), (x))` is canonically isomorphic over `k` to the rational normal scroll subalgebra `k[T, x T, x y T, y T, x⁻¹ y T, ..., x ^ (-(a₁ - 1)) y T]` inside `AddMonoidAlgebra k (Fin 3 → ℤ)` via the unimodular lattice automorphism `(r, s, z) ↦ (s - (a₁ - 1) r, r, z - (a₁ - 1) r)`.

**Main declarations**

- `PaperLib.MvPolynomial.segreIntersectionAlgEquiv`, `PaperLib.MvPolynomial.segreIntersectionAlgEquiv_symm_gen`, `PaperLib.MvPolynomial.constantCoeff_segreIntersectionAlgEquiv`, `PaperLib.MvPolynomial.map_segreIntersectionAlgEquiv_homogeneousIdeal`.
- `PaperLib.MvPolynomial.rationalNormalScrollSubmonoid`, `PaperLib.MvPolynomial.rationalNormalScrollSubmonoid_def`, `PaperLib.MvPolynomial.mem_rationalNormalScrollSubmonoid_iff`, `PaperLib.MvPolynomial.rationalNormalScrollSubmonoidEquiv`, `PaperLib.MvPolynomial.rationalNormalScrollSubalgebra`, `PaperLib.MvPolynomial.rationalNormalScrollSubalgebra_def`, `PaperLib.MvPolynomial.mem_rationalNormalScrollSubalgebra_iff`, `PaperLib.MvPolynomial.rationalNormalScrollAlgEquiv`, `PaperLib.MvPolynomial.rationalNormalScrollAlgEquiv_single`, `PaperLib.MvPolynomial.rationalNormalScrollAlgEquiv_apply_X`, `PaperLib.MvPolynomial.rationalNormalScrollAlgEquiv_apply_XV`, `PaperLib.MvPolynomial.rationalNormalScrollAlgEquiv_apply_degU_one`.

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Monomial Intersection Algebras, Exponent Submonoids, and Real Cones

`PaperLib.RingTheory.ReesAlgebra.IntersectionAlgebra.Monomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/IntersectionAlgebra/Monomial.lean) · 31 public theorems · 14 definitions · 1,014 lines

For a commutative semiring `k` and exponent tuples `a, b : Fin n → ℕ`, this module develops the monomial theory of the intersection algebra `ℬ_R(I, J) = PaperLib.Ideal.intersectionAlgebra (finMonomialIdeal k a) (finMonomialIdeal k b)` of two principal monomial ideals `I = (x ^ a)` and `J = (x ^ b)` in `R = MvPolynomial (Fin n) k`.

**Main declarations**

- `PaperLib.MvPolynomial.finMonomialIdeal`, `PaperLib.MvPolynomial.finMonomialIdeal_def`, `PaperLib.MvPolynomial.mem_finMonomialIdeal_pow_iff`, `PaperLib.MvPolynomial.mem_finMonomialIdeal_pow_iff_support`, `PaperLib.MvPolynomial.monomial_mem_finMonomialIdeal_pow_of_le`, `PaperLib.MvPolynomial.monomial_mem_finMonomialIdeal_pow_iff`, `PaperLib.MvPolynomial.monomial_mem_finMonomialIdeal_pow_iff'`, `PaperLib.MvPolynomial.mem_finMonomialIntersectionAlgebra_iff`.
- `PaperLib.MvPolynomial.monomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.monomialIntersectionSubmonoid_def`, `PaperLib.MvPolynomial.mem_monomialIntersectionSubmonoid_iff`, `PaperLib.MvPolynomial.coord_nonneg_of_mem_monomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.subsingleton_addUnits_monomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.fg_monomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.instAddMonoidFGMonomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.instIsAffineAddMonoidMonomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.isFullRank_monomialIntersectionSubmonoid`, `PaperLib.MvPolynomial.closure_monomialIntersectionSubmonoid_eq_top`, `PaperLib.MvPolynomial.nsmulSaturated_monomialIntersectionSubmonoid`.
- `PaperLib.MvPolynomial.monomialIntersectionRealCone`, `PaperLib.MvPolynomial.monomialIntersectionRealCone_def`, `PaperLib.MvPolynomial.mem_monomialIntersectionRealCone_iff`, `PaperLib.MvPolynomial.coord_nonneg_of_mem_monomialIntersectionRealCone`, `PaperLib.MvPolynomial.hull_monomialIntersectionSubmonoid_eq_realCone`, `PaperLib.MvPolynomial.mem_monomialIntersectionSubmonoid_iff_mem_realCone`, `PaperLib.MvPolynomial.mem_monomialIntersectionSubmonoid_iff_mem_hull`.
- `PaperLib.MvPolynomial.monomialIntersectionVec`, `PaperLib.MvPolynomial.finMonomialIntersectionAlgEquiv`, `PaperLib.MvPolynomial.finMonomialIntersectionAlgEquiv_def`, `PaperLib.MvPolynomial.finMonomialIntersectionAlgEquiv_coeff`, `PaperLib.MvPolynomial.finMonomialIntersectionAlgEquiv_single`, `PaperLib.MvPolynomial.finMonomialIntersectionAlgEquiv_symm_single`, `PaperLib.MvPolynomial.finMonomialIntersectionAlgEquiv_apply_zero`, `PaperLib.MvPolynomial.mem_map_finMonomialIntersectionAlgEquiv_homogeneousIdeal_iff`.

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Bruns & Gubeladze 2009](https://doi.org/10.1007/b105283), *Polytopes, Rings, and K-Theory*; [Cox, Little & Schenck 2011](https://doi.org/10.1090/gsm/124), *Toric Varieties*; [Fulton 1993](https://doi.org/10.1515/9781400882526), *Introduction to Toric Varieties (AM-131)*


### Jacobian Duals, Taylor Presentations, and Binomial Minors

`PaperLib.RingTheory.ReesAlgebra.JacobianDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/JacobianDual.lean) · 71 public theorems · 20 definitions · 1,079 lines

Flags: 1 formalization caveat

This module develops reusable commutative-algebraic infrastructure for Jacobian duals of presentation matrices, Taylor resolutions of monomial ideals, determinantal ideals of matrices over polynomial rings, binomial polynomials, and cyclic bidiagonal determinants:

1. **Jacobian duals and reduction modulo the base maximal ideal**: `reesAlgebra.reesVarRow`, `reesAlgebra.baseVarRow`, `reesAlgebra.IsJacobianDual`, `reesAlgebra.linearPresentationMatrix`, `reesAlgebra.jacobianDualMatrix`, `reesAlgebra.reducedJacobianDualMatrix`, `reesAlgebra.modMaximalIdealHom`, and the uniqueness theorem `reesAlgebra.IsJacobianDual.map_modMaximalIdealHom_eq` showing that the reduced Jacobian dual `B.map modMaximalIdealHom` depends only on the presentation matrix `φ`.
2. **Taylor resolution cofactors and presentation columns**: `MvPolynomial.taylorLcm`, `MvPolynomial.taylorCofactor`, `MvPolynomial.taylorPresentationCol`, and the syzygy identity `MvPolynomial.sum_taylorPresentationCol_mul_monomial_eq_zero` together with membership in `RingHom.ker (reesAlgebra.mvPolynomialSumEval ...)`.
3. **Matrix minors, determinantal ideals, determinantal rank, and binomials**: `Matrix.tMinors`, `Matrix.determinantalIdeal`, `Matrix.determinantalRank`, `MvPolynomial.IsMonomialPoly`, `MvPolynomial.IsBinomial`, `MvPolynomial.IsSquareFreeCoprimeBinomial`, `MvPolynomial.binomialPart`, zero-row/column invariance of determinantal ideals, and the determinant of a cyclic bidiagonal matrix `Matrix.det_cyclicBidiagonalMatrix`.
4. **Domain-authentic witnesses**: explicit nontriviality and sharpness witnesses on `Fin 2` over nontrivial commutative rings.

**Main declarations**

- `reesAlgebra.reesVarRow`, `reesAlgebra.baseVarRow`, `reesAlgebra.IsJacobianDual`, `reesAlgebra.linearPresentationMatrix`, `reesAlgebra.jacobianDualMatrix`, `reesAlgebra.reducedJacobianDualMatrix`, `reesAlgebra.modMaximalIdealHom`, `reesAlgebra.IsJacobianDual.map_modMaximalIdealHom_eq`.
- `MvPolynomial.taylorLcm`, `MvPolynomial.taylorCofactor`, `MvPolynomial.taylorPresentationCol`, `MvPolynomial.sum_taylorPresentationCol_mul_monomial_eq_zero`, `MvPolynomial.sum_taylorPresentationCol_mul_X_mem_ker_mvPolynomialSumEval`.
- `Matrix.tMinors`, `Matrix.determinantalIdeal`, `Matrix.determinantalRank`, `Matrix.determinantalIdeal_submatrix_of_zero_cols`, `Matrix.determinantalIdeal_submatrix_of_zero_rows`, `Matrix.cyclicBidiagonalMatrix`, `Matrix.det_cyclicBidiagonalMatrix`.
- `MvPolynomial.IsMonomialPoly`, `MvPolynomial.IsBinomial`, `MvPolynomial.IsSquareFreeCoprimeBinomial`, `MvPolynomial.binomialPart`.

**Literature-linked results**

- *theorem, close match* — Existence, uniqueness modulo the base variables, Rees-kernel containment, and determinantal rank properties of Jacobian duals (4 declarations; Simis, Ulrich & Vasconcelos 2003)
- *theorem, close match* — Taylor linear syzygy equations and cyclic bidiagonal determinant ∏ a_j - ∏ b_j (3 declarations; Morey & Ulrich 1996)

**Sources**: [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Vasconcelos 1991](https://doi.org/10.1515/crll.1991.418.189), *On the equations of Rees algebras.*; [Simis, Ulrich & Vasconcelos 2003](https://doi.org/10.1112/s0024611502014144), *Rees Algebras of Modules*; [Morey & Ulrich 1996](https://doi.org/10.1090/s0002-9939-96-03470-3), *Rees algebras of ideals with low codimension*


### Symmetric Presentations and Ideals of Linear Type

`PaperLib.RingTheory.ReesAlgebra.LinearType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/LinearType.lean) · 71 public theorems · 21 definitions · 949 lines

Viewing an ideal `I` of a commutative ring `R` as an `R`-module, the universal property of `SymmetricAlgebra R I` yields a canonical `ℕ`-graded `R`-algebra surjection onto `reesAlgebra I`. An ideal `I` is *of linear type* (`Ideal.IsLinearType I`) if this homomorphism is injective (equivalently, bijective). This module establishes:

1. **Canonical symmetric-to-Rees presentation and ideals of linear type**: `reesAlgebra.powEquivGrade`, `reesAlgebra.gradeOneEquiv`, `reesAlgebra.degreeOneToGrade`, `reesAlgebra.degreeOneLinearMap`, `reesAlgebra.fromSymmetricAlgebra`, `reesAlgebra.fromSymmetricAlgebraGraded`, `reesAlgebra.torsionIdeal`, `Ideal.IsLinearType`, and `reesAlgebra.equivOfIsLinearType`.
2. **Low-degree bijectivity and Micali's polynomial linear-syzygy criterion**: surjectivity of `reesAlgebra.fromSymmetricAlgebra`, low-degree `R`-linear isomorphisms `reesAlgebra.fromSymmetricAlgebraGradeZeroEquiv` and `reesAlgebra.fromSymmetricAlgebraGradeOneEquiv`, vanishing of degree-`0` and degree-`1` homogeneous projections on `reesAlgebra.torsionIdeal`, polynomial evaluation `reesAlgebra.mvPolynomialEval`, the linear-syzygy ideal `reesAlgebra.linearSyzygyIdeal`, `(MvPolynomial Λ R ⧸ linearSyzygyIdeal s hs) ≃ₐ[R] SymmetricAlgebra R I`, and Micali's criterion `Ideal.isLinearType_iff_ker_mvPolynomialEval_eq_linearSyzygyIdeal`.
3. **Flat ascent, faithfully flat descent, and localness**: `Ideal.IsLinearType.map_of_flat`, `Ideal.IsLinearType.of_faithfullyFlat`, `Ideal.isLinearType_map_iff_of_faithfullyFlat`, `Ideal.isLinearType_iff_forall_isPrime_localization`, and `Ideal.isLinearType_iff_forall_isMaximal_localization`.

**Main declarations**

- `reesAlgebra.powEquivGrade`, `reesAlgebra.gradeOneEquiv`, `reesAlgebra.degreeOneToGrade`, `reesAlgebra.degreeOneLinearMap`, `reesAlgebra.fromSymmetricAlgebra`, `reesAlgebra.fromSymmetricAlgebraGraded`, `reesAlgebra.torsionIdeal`.
- `Ideal.IsLinearType`, `Ideal.isLinearType_iff`, `Ideal.isLinearType_iff_bijective`, `Ideal.isLinearType_iff_torsionIdeal_eq_bot`, `Ideal.isLinearType_iff_isSymmetricAlgebra`, `reesAlgebra.equivOfIsLinearType`.
- `reesAlgebra.fromSymmetricAlgebra_surjective`, `reesAlgebra.fromSymmetricAlgebraGrade`, `reesAlgebra.fromSymmetricAlgebraGradeZeroEquiv`, `reesAlgebra.fromSymmetricAlgebraGradeOneEquiv`, `reesAlgebra.decompose_torsionIdeal_zero`, `reesAlgebra.decompose_torsionIdeal_one`.
- `reesAlgebra.mvPolynomialEval`, `reesAlgebra.linearSyzygyIdeal`, `reesAlgebra.mvPolynomialToSymmetric`, `reesAlgebra.quotientLinearSyzygyEquiv`, `Ideal.isLinearType_iff_ker_mvPolynomialEval_eq_linearSyzygyIdeal`.
- `Ideal.IsLinearType.map_of_flat`, `Ideal.IsLinearType.of_faithfullyFlat`, `Ideal.isLinearType_map_iff_of_faithfullyFlat`, `Ideal.isLinearType_iff_forall_isPrime_localization`, `Ideal.isLinearType_iff_forall_isMaximal_localization`.

**Literature-linked results**

- *theorem, exact match* — Micali's characterization of ideals of linear type: Sym_R(I) ≃ R[IT] iff the graded kernel vanishes, low-degree isomorphisms in degrees 0 and 1, and equality of Rees defining equations with linear syzygies (6 declarations; Micali 1964)
- *theorem, exact match* — Flat base change, faithfully flat descent, and prime/maximal localization characterization of ideals of linear type (4 declarations; Herzog, Simis & Vasconcelos 1984)

**Sources**: [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Micali 1964](https://doi.org/10.5802/aif.173), *Sur les algèbres universelles*; [Herzog, Simis & Vasconcelos 1984](https://doi.org/10.1090/s0002-9947-1984-0737891-6), *On the Arithmetic and Homology of Algebras of Linear Type*


### The Multigraded Rees Algebra, `(ι →₀ ℕ)`- and `(ι →₀ ℤ)`-Gradings, and Functoriality

`PaperLib.RingTheory.ReesAlgebra.Multigraded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Multigraded.lean) · 91 public theorems · 24 definitions · 1,068 lines

Flags: 2 formalization caveats

Given a commutative semiring (or ring) `R` and an indexed family of ideals `L : ι → Ideal R`, the multigraded Rees algebra `Ideal.multiReesAlgebra L` is the `R`-subalgebra of `MvPolynomial ι R` consisting of polynomials whose `ν`-th coefficient (`ν : ι →₀ ℕ`) lies in `Ideal.multiReesAlgebra.idealPow L ν = ∏ i ∈ ν.support, L i ^ ν i`.

**Main definitions**

- `Ideal.multiReesAlgebra.idealPow`: multi-ideal power `∏ i ∈ ν.support, L i ^ ν i`.
- `Ideal.multiReesAlgebra`: the multigraded Rees `R`-subalgebra of `MvPolynomial ι R`.
- `Ideal.multiReesAlgebra.single`, `Ideal.multiReesAlgebra.monomialDegOne`: homogeneous monomial elements `r X^ν` and degree-one generators `r Xᵢ`.
- `Ideal.multiReesAlgebra.grade`, `Ideal.multiReesAlgebra.gradedAlgebra`, `Ideal.multiReesAlgebra.gradeZeroEquiv`: natural `(ι →₀ ℕ)`-grading and degree-zero equivalence with `R`.
- `Ideal.multiReesAlgebra.intGrading`, `Ideal.multiReesAlgebra.intGradedAlgebra`, `Ideal.multiReesAlgebra.intGradingZeroEquiv`: extended `(ι →₀ ℤ)`-grading supported on the nonnegative orthant and degree-zero equivalence with `R`.
- `Ideal.multiReesAlgebra.inclusionAlgHom`, `Ideal.multiReesAlgebra.congr`, `Ideal.multiReesAlgebra.mapRingHom`, `Ideal.multiReesAlgebra.mapGradedRingHom`, `Ideal.multiReesAlgebra.mapGradeGradedRingHom`, `Ideal.multiReesAlgebra.mapAlgHom`, `Ideal.multiReesAlgebra.mapGradedAlgHom`, `Ideal.multiReesAlgebra.mapGradeGradedAlgHom`: functorial homomorphisms along ideal inclusions, ring homomorphisms, and algebra maps.

**Main results**

- `Ideal.multiReesAlgebra.idealPow_add`, `Ideal.multiReesAlgebra.idealPow_mono`, `Ideal.multiReesAlgebra.idealPow_map`: multiplicativity, monotonicity, and ideal-extension compatibility of multi-ideal powers.
- `Ideal.multiReesAlgebra.isInternal_grade`, `Ideal.multiReesAlgebra.isInternal_intGrading`: internal direct-sum decompositions for the `(ι →₀ ℕ)`- and `(ι →₀ ℤ)`-gradings.
- `Ideal.multiReesAlgebra.fromZeroRingHom_comp_intGradingZeroEquiv_symm`, `Ideal.multiReesAlgebra.fromZeroRingHom_comp_gradeZeroEquiv_symm`: compatibility of the degree-zero isomorphisms with `HomogeneousLocalization.fromZeroRingHom`.
- `Ideal.multiReesAlgebra.congr_comp_mapRingHom_id`, `Ideal.multiReesAlgebra.congr_comp_mapRingHom_comp` (and graded variants): functorial identity and composition laws.
- `Ideal.multiReesAlgebra.algebraMap_mem_nonZeroDivisors`, `Ideal.multiReesAlgebra.algebraMap_homogeneousLocalization_mem_nonZeroDivisors`, `Ideal.multiReesAlgebra.algebraMap_homogeneousLocalization_grade_mem_nonZeroDivisors`: preservation of non-zero-divisors in `Ideal.multiReesAlgebra L` and in arbitrary homogeneous localizations.

**Literature-linked results**

- *theorem, close match* — Internal multigrading and non-zero-divisor base embedding on homogeneous localizations of multi-Rees algebras (3 declarations; Conca & De Negri 1999)

**Sources**: [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Huneke & Swanson 2006](https://openalex.org/W584788542), *Integral closure of ideals, rings, and modules*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Conca & De Negri 1999](https://doi.org/10.1006/jabr.1998.7740), *M-Sequences, Graph Ideals, and Ladder Ideals of Linear Type*


### Regular Sequences of Length at Most Two and Linear-Type Witnesses

`PaperLib.RingTheory.ReesAlgebra.RegularSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/RegularSequence.lean) · 49 public theorems · 12 definitions · 958 lines

This module establishes the explicit Rees presentations and linear-type permanence of the zero ideal, regular principal ideals, and length-`2` regular sequences over arbitrary commutative rings, followed by domain-authentic `[Nontrivial]` positive and negative witnesses for `Ideal.IsLinearType`:

1. **Zero ideal, regular principal ideals, and length-`2` regular sequences**:
- `Ideal.instIsLinearTypeBot`: `(⊥ : Ideal R)` is of linear type.
- `reesAlgebra.polynomialEvalSpanSingleton`, `Ideal.isLinearType_span_singleton_of_mul_injective`, and `reesAlgebra.polynomialEquivOfMulInjective`: if `(a * · : R → R)` is injective, then `Ideal.span {a}` is of linear type and `R[X] ≃ₐ[R] reesAlgebra (Ideal.span {a})`.
- `reesAlgebra.pairEval`, `reesAlgebra.koszulLinearForm`, `reesAlgebra.ker_pairEval_eq_span_koszulLinearForm`, `reesAlgebra.quotientKoszulEquiv`, and `Ideal.isLinearType_span_pair_of_regular`: Koszul Rees presentation and linear type for any length-`2` regular sequence `(a, b)` in `R`.
2. **Positive and negative `[Nontrivial]` witnesses**:
- Positive witnesses: `Ideal.isLinearType_span_two_int` (`(Ideal.span {(2 : ℤ)}).IsLinearType`), `Ideal.isLinearType_span_X_pair_mvPolynomial` (`(Ideal.span {X 0, X 1} : Ideal (MvPolynomial (Fin 2) ℤ)).IsLinearType`), and `Ideal.exists_isLinearType_int`.
- Torsion obstruction in `ZMod 4`: `reesAlgebra.linearSyzygyIdeal_zmodFourTwo_eq_span`, `reesAlgebra.X_sq_mem_ker_zmodFourTwo`, `reesAlgebra.X_sq_notMem_linearSyzygyIdeal_zmodFourTwo`, `Ideal.not_isLinearType_span_two_zmod_four`, and `Ideal.exists_not_isLinearType_zmod_four`.
- Quadratic Veronese obstruction in `MvPolynomial (Fin 2) ℤ`: `reesAlgebra.veroneseIdeal_eq_span_pair_sq`, `reesAlgebra.veroneseQuadric_mem_ker`, `reesAlgebra.veroneseQuadric_notMem_linearSyzygyIdeal`, `Ideal.not_isLinearType_veronese_mvPolynomial`, and `Ideal.exists_not_isLinearType_domain`.

**Main declarations**

- `Ideal.instIsLinearTypeBot`.
- `reesAlgebra.polynomialEvalSpanSingleton`, `reesAlgebra.ker_polynomialEvalSpanSingleton`, `Ideal.isLinearType_span_singleton_of_mul_injective`, `reesAlgebra.polynomialEquivOfMulInjective`.
- `reesAlgebra.pairGenerator`, `reesAlgebra.pairEval`, `reesAlgebra.koszulLinearForm`, `reesAlgebra.ker_pairEval_eq_span_koszulLinearForm`, `reesAlgebra.quotientKoszulEquiv`, `Ideal.isLinearType_span_pair_of_regular`.
- `Ideal.isLinearType_span_two_int`, `Ideal.isLinearType_span_X_pair_mvPolynomial`, `Ideal.exists_isLinearType_int`.
- `reesAlgebra.linearSyzygyIdeal_zmodFourTwo_eq_span`, `reesAlgebra.X_sq_mem_ker_zmodFourTwo`, `reesAlgebra.X_sq_notMem_linearSyzygyIdeal_zmodFourTwo`, `Ideal.not_isLinearType_span_two_zmod_four`, `Ideal.exists_not_isLinearType_zmod_four`.
- `reesAlgebra.veroneseGenerators`, `reesAlgebra.veroneseIdeal`, `reesAlgebra.veroneseIdeal_eq_span`, `reesAlgebra.veroneseIdeal_eq_span_pair_sq`, `reesAlgebra.veroneseQuadric`, `reesAlgebra.veroneseQuadric_mem_ker`, `reesAlgebra.veroneseQuadric_notMem_linearSyzygyIdeal`, `Ideal.not_isLinearType_veronese_mvPolynomial`, `Ideal.exists_not_isLinearType_domain`.

**Literature-linked results**

- *theorem, exact match* — Micali's theorem for non-zero-divisors and 2-element regular sequences: ker(R[X₀,X₁] → R[(a,b)T]) = (bX₀ - aX₁) and (a,b) is of linear type (4 declarations; Micali 1964)
- *theorem, close match* — Quadratic Plücker/Veronese relation T₀T₂ - T₁² witnessing that (x², xy, y²) ⊆ ℚ[x,y] is not of linear type (3 declarations; Bruns, Conca & Römer 2010)

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Vasconcelos 1994](https://doi.org/10.1017/cbo9780511574726), *Arithmetic of Blowup Algebras*; [Micali 1964](https://doi.org/10.5802/aif.173), *Sur les algèbres universelles*; [Bruns, Conca & Römer 2010](https://doi.org/10.1007/s00208-010-0616-1), *Koszul homology and syzygies of Veronese subalgebras*


### Villarreal's Presentation Theorem for Edge Toric and Rees Defining Ideals

`PaperLib.RingTheory.ReesAlgebra.Villarreal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/ReesAlgebra/Villarreal.lean) · 9 public theorems · 2 definitions · 1,262 lines

This module proves Villarreal's unconditional binomial and linear-syzygy presentation theorems for graph edge ideals `G.edgeIdeal k` over an arbitrary commutative ring `k` and simple graph `G : SimpleGraph V`:

1. **Alternating walk extraction and Villarreal's toric ideal theorem**: every pure binomial `T^β - T^γ` with equal vertex-incidence multidegree belongs to `G.evenWalkBinomialIdeal k`, yielding `SimpleGraph.edgeToricIdeal_eq_evenWalkBinomialIdeal` and `SimpleGraph.edgeToricIdeal_eq_primitiveEvenWalkBinomialIdeal`.
2. **Multidegree fiber decomposition and Villarreal's Rees defining ideal theorem**: using the `(V →₀ ℕ) × ℕ` Rees multidegree and pairwise Taylor syzygy reductions, `SimpleGraph.edgeReesDefiningIdeal_eq_taylorSyzygyIdeal_sup_map_evenWalkBinomialIdeal` and `SimpleGraph.edgeReesDefiningIdeal_eq_taylorSyzygyIdeal_sup_map_primitiveEvenWalkBinomialIdeal`.
3. **Boundary cases and nontriviality examples**: edgeless vanishing (`SimpleGraph.edgeToricIdeal_bot`, `SimpleGraph.edgeReesDefiningIdeal_bot`) and nontriviality on `K_4` (`SimpleGraph.fourCycle_binomial_ne_zero`, `SimpleGraph.edgeToricIdeal_top_fin_four_ne_bot`, `SimpleGraph.edgeToricIdeal_top_fin_four_ne_top`).

**Main declarations**

- `SimpleGraph.edgeToricIdeal_eq_evenWalkBinomialIdeal`, `SimpleGraph.edgeToricIdeal_eq_primitiveEvenWalkBinomialIdeal`.
- `SimpleGraph.edgeReesDefiningIdeal_eq_taylorSyzygyIdeal_sup_map_evenWalkBinomialIdeal`, `SimpleGraph.edgeReesDefiningIdeal_eq_taylorSyzygyIdeal_sup_map_primitiveEvenWalkBinomialIdeal`.
- `SimpleGraph.edgeToricIdeal_bot`, `SimpleGraph.edgeReesDefiningIdeal_bot`, `SimpleGraph.fourCycle_binomial_ne_zero`, `SimpleGraph.edgeToricIdeal_top_fin_four_ne_bot`, `SimpleGraph.edgeToricIdeal_top_fin_four_ne_top`.

**Literature-linked results**

- *theorem, exact match* — Villarreal's theorem (Theorem 3.1): the Rees defining ideal of an edge ideal I(G) is generated by Taylor linear syzygies together with (primitive) even closed walk binomials (4 declarations; Villarreal 1995)
- *theorem, close match* — Even-cycle quadratic binomial relations in the toric ideal of the complete graph K₄ (2 declarations; Simis, Vasconcelos & Villarreal 1994)

**Sources**: [Villarreal 2000](https://doi.org/10.1201/9780824746193), *Monomial Algebras*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Villarreal 1995](https://doi.org/10.1080/00927879508825412), *Rees algebras of edge ideals*; [Simis, Vasconcelos & Villarreal 1994](https://doi.org/10.1006/jabr.1994.1192), *On the Ideal Theory of Graphs*


