# Unique Factorization Domain

Area `PaperLib.RingTheory.UniqueFactorizationDomain` of DeepMind's PaperLib: 11 modules, 503 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FinitaryIdeal` | 57 | Divisorial and Finitary Ideal Characterizations of GCD and Unique Factorization Domains |
| `FiniteFactorization/AscentQuestion` | 8 | Open Ascent Questions for Finite Factorization Monoid Algebras and Puiseux Algebras |
| `FiniteFactorization/Basic` | 46 | Idf-Monoids, Element-Level Finite Factorization, and Finite Factorization Domains |
| `FiniteFactorization/MonoidAlgebra` | 30 | Finite Factorization in Torsion-Free Monoid Domains and Affine Monoid Domains |
| `HeightOneFitting` | 3 | Height-One Length Criteria for Characteristic and Initial Fitting Ideals |
| `KaplanskyNagataUFD/KaplanskyNagataUFD` | 48 | Kaplansky's UFD Criterion, ACCP-Euclid Factorization, and Quadratic-Cone Nagata Sharpness |
| `MatrixEndomorphism` | 38 | Endomorphisms of Matrix Rings over Unique Factorization Domains |
| `Nagata` | 49 | Saturated Prime Submonoids, Nagata's Localization Criterion, and Laurent Algebras |
| `Powerful` | 70 | Powerful Elements, Exact Powers, Radical Bounds, and Polynomial Squarefreeness Criteria |
| `PrincipalIdealGcd` | 26 | Principal Ideal Characterizations of GCD and ACCP Domains and Square-Free Core Uniqueness |
| `Retract` | 128 | Multiplicative Retracts, Costa–Samuel Descent, and Converse Gauss Equivalences |

### Divisorial and Finitary Ideal Characterizations of GCD and Unique Factorization Domains

`PaperLib.RingTheory.UniqueFactorizationDomain.FinitaryIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/FinitaryIdeal.lean) · 57 public theorems · 3 definitions · 1,027 lines

Let $R$ be an integral domain with fraction field $K$. Without Noetherian or Krull altitude hypotheses, divisorial closure $I \mapsto I_v = (I^{-1})^{-1}$ alone does not detect ascending chains of principal ideals; replacing $I_v$ by its finitary companion $I_t$ yields both the Jaffard–Gilmer characterization of GCD domains and the Kang–Zafrullah characterization of unique factorization domains. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Ideal.disjointTClosedSet`: the poset of $t$-closed integral ideals disjoint from a multiplicative submonoid $S \subseteq R$.
- `PaperLib.HahnSeries.supportOrderSet`: the set of finite support orders of nonzero elements of a fractional ideal over `(HahnSeries.valuation ℝ ℚ).integer`.
- `PaperLib.HahnSeries.dyadicMonomial`: the dyadic monomial $t^{1/2^n}$ in `(HahnSeries.valuation ℝ ℚ).integer`.

**Main results**

- `PaperLib.FractionalIdeal.tStarOperation_spanSingleton_mul`, `PaperLib.FractionalIdeal.coeIdeal_isPrincipal_iff`, `PaperLib.FractionalIdeal.isDivisorial_spanSingleton_mul_iff`, `PaperLib.FractionalIdeal.isTClosed_coeIdeal_sSup`, `PaperLib.FractionalIdeal.isTClosed_spanSingleton_mul_iff`, `PaperLib.FractionalIdeal.forall_isDivisorial_isPrincipal_iff`, `PaperLib.FractionalIdeal.forall_isTClosed_isPrincipal_iff`.
- `PaperLib.FractionalIdeal.vClosure_coeIdeal_span_finset_eq_span_gcd`, `PaperLib.FractionalIdeal.vClosure_coeIdeal_span_pair_eq_span_gcd`, `PaperLib.IsGCDMonoid.tfae_vClosure_isPrincipal`: Jaffard–Gilmer divisorial GCD characterization.
- `PaperLib.Ideal.exists_le_maximal_disjointTClosedSet`, `PaperLib.Ideal.isPrime_of_maximal_disjointTClosedSet`: maximal disjoint $t$-ideals are prime.
- `PaperLib.UniqueFactorizationMonoid.tfae_isTClosed_isPrincipal`, `PaperLib.UniqueFactorizationMonoid.iff_forall_isPrime_isTClosed_isPrincipal`, `PaperLib.UniqueFactorizationMonoid.iff_forall_ideal_isDivisorial_isPrincipal`: Kang–Zafrullah finitary and divisorial UFD characterizations.
- `PaperLib.HahnSeries.vClosure_eq_spanSingleton_single_sInf`, `PaperLib.HahnSeries.isPrincipal_of_isDivisorial_valuation_integer_real`, `PaperLib.HahnSeries.isTClosed_maximalIdeal_valuation_integer_real`, `PaperLib.HahnSeries.vClosure_maximalIdeal_valuation_integer_real`, `PaperLib.HahnSeries.not_wfDvdMonoid_valuation_integer_real`, `PaperLib.HahnSeries.not_uniqueFactorizationMonoid_valuation_integer_real`: real-exponent Hahn-series separation witness.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Malik, Mott & Zafrullah 1988](https://doi.org/10.1080/00927878808823566), *On t-invertibility*


### Open Ascent Questions for Finite Factorization Monoid Algebras and Puiseux Algebras

`PaperLib.RingTheory.UniqueFactorizationDomain.FiniteFactorization.AscentQuestion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/FiniteFactorization/AscentQuestion.lean) · 8 public theorems · 2 definitions · 141 lines

Flags: states conjecture(s)

Formalizes the open finite factorization domain (FFD) ascent questions for monoid algebras over fields and Puiseux algebras (Kim 2001; Gotti 2022, Question 4.9), together with conditional domain ascent reductions, unconditional affine base cases, and hypothesis-sharpness results.

**Main definitions**

- `PaperLib.FiniteFactorization.MonoidAlgebraFFDOpenQuestion`: open question asking whether `K[S]` is an FFD for every field `K` and every reduced cancellative torsion-free finite factorization monoid `S`.
- `PaperLib.FiniteFactorization.PuiseuxAlgebraFFDOpenQuestion`: Puiseux specialization asking whether `K[S]` is an FFD for every field `K` and every finite factorization Puiseux monoid `S ≤ ℚ≥0`.

**Main results**

- `PaperLib.FiniteFactorization.puiseuxAlgebraFFDOpenQuestion_of_monoidAlgebraFFDOpenQuestion` and `PaperLib.FiniteFactorization.domain_monoidAlgebra_ffd_of_monoidAlgebraFFDOpenQuestion`: conditional reductions to `MonoidAlgebraFFDOpenQuestion` via Kim's fraction-field ascent theorem.
- `PaperLib.FiniteFactorization.isFiniteFactorizationMonoid_puiseux_affine`, `PaperLib.FiniteFactorization.not_isFiniteFactorizationMonoid_field_nnrat`, and the hypothesis-sharpness theorems for non-FFM exponent monoids and non-FFD coefficient domains.

**Literature-linked results**

- *conjecture, exact match* — Isolated open ascent question asking whether the monoid algebra K[M] over a field K is a finite factorization domain whenever M is a reduced torsion-free cancellative FFM. (1 declaration; Kim 2001)
- *conjecture, close match* — Isolated open ascent question asking whether the Puiseux algebra K[M] over a field K is a finite factorization domain whenever M is a finite factorization Puiseux monoid. (1 declaration; Chapman, Gotti & Gotti 2019)
- *theorem, close match* — Proves the implication from the general monoid-algebra FFD question to Puiseux algebras and domain coefficients, the unconditional affine Puiseux base case, and necessity of the FFM hypotheses. (6 declarations; Kim 2001)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Kim 2001](https://doi.org/10.1081/agb-100002153), *Factorization in monoid domains*; [Chapman, Gotti & Gotti 2019](https://doi.org/10.1080/00927872.2019.1646269), *Factorization invariants of Puiseux monoids generated by geometric sequences*


### Idf-Monoids, Element-Level Finite Factorization, and Finite Factorization Domains

`PaperLib.RingTheory.UniqueFactorizationDomain.FiniteFactorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/FiniteFactorization/Basic.lean) · 46 public theorems · 5 definitions · 1,036 lines

Foundational arithmetic theory of irreducible-divisor-finite (idf) monoids (Grams–Warner 1975), element-level finite factorization, and finite factorization monoids with zero and finite factorization domains (Anderson–Anderson–Zafrullah 1990), building on `PaperLib.RingTheory.DedekindDomain.HalfFactorial`:

1. **Idf-monoids (`IsIdfMonoid`)**: commutative monoids with zero where every nonzero nonunit has finitely many irreducible associate-class divisors, with `MulEquiv` and `RingEquiv` invariance.
2. **Element-level finite factorization (`HasFiniteFactorization`)**: elements admitting finitely many multisets of nonunit associate classes with product `Associates.mk x`, failure at $0$, unit/irreducible bases, associate invariance, and `MulEquiv`/`RingEquiv` invariance.
3. **Cancellative element characterization**: equivalence of `HasFiniteFactorization x` with $x \neq 0$ and finiteness of `{a : Associates M₀ | a ∣ Associates.mk x}`, pairwise non-associate finiteness and sequence criteria, and atomicity of divisors.
4. **Finite factorization monoids and AAZ equivalence (`IsFiniteFactorizationMonoid`)**: `IsAtomicMonoid` + `IsIdfMonoid`, Dickson's-lemma (`Pi.wellQuasiOrderedLE`) equivalences (`isFiniteFactorizationMonoid_tfae`), and BFM/UFM hierarchy instances.
5. **Integral-domain separation witnesses**: `intPlusXGaussianIntPoly` ($\mathbb{Z} + X\mathbb{Z}[i][X]$, FFD not UFD) and `ratPlusXGaussianRatPoly` ($\mathbb{Q} + X\mathbb{Q}(i)[X]$, BFD not idf/FFD).

**Main definitions**

- `PaperLib.FiniteFactorization.IsIdfMonoid`: irreducible-divisor-finite (idf) monoids.
- `PaperLib.FiniteFactorization.HasFiniteFactorization`: element-level finite factorization.
- `PaperLib.FiniteFactorization.IsFiniteFactorizationMonoid`: finite factorization monoids/domains.
- `PaperLib.FiniteFactorization.intPlusXGaussianIntPoly`, `PaperLib.FiniteFactorization.ratPlusXGaussianRatPoly`: separation witness subrings.

**Main results**

- `PaperLib.FiniteFactorization.isIdfMonoid_iff`, `PaperLib.FiniteFactorization.IsIdfMonoid.finite_irreducible_divisors_of_ne_zero`, `PaperLib.MulEquiv.isIdfMonoid_iff`, `PaperLib.RingEquiv.isIdfMonoid_iff`: idf-monoids and permanence.
- `PaperLib.FiniteFactorization.hasFiniteFactorization_def`, `PaperLib.FiniteFactorization.hasFiniteFactorization_iff`, `PaperLib.FiniteFactorization.not_hasFiniteFactorization_zero`, `PaperLib.FiniteFactorization.HasFiniteFactorization.ne_zero`, `PaperLib.IsUnit.hasFiniteFactorization`, `PaperLib.Irreducible.hasFiniteFactorization`, `PaperLib.Associated.hasFiniteFactorization_iff`, `PaperLib.MulEquiv.hasFiniteFactorization_iff`, `PaperLib.RingEquiv.hasFiniteFactorization_iff`: element-level finite factorization.
- `PaperLib.FiniteFactorization.hasFiniteFactorization_iff_ne_zero_and_finite_divisors`, `PaperLib.FiniteFactorization.hasFiniteFactorization_iff_finite_divisors`, `PaperLib.FiniteFactorization.HasFiniteFactorization.finite_of_pairwise_not_associated`, `PaperLib.FiniteFactorization.HasFiniteFactorization.finite_index_of_not_associated`, `PaperLib.FiniteFactorization.hasFiniteFactorization_of_forall_dvd_finite`, `PaperLib.FiniteFactorization.HasFiniteFactorization.isAtomicElement_of_dvd`: cancellative element characterization and divisor atomicity.
- `PaperLib.FiniteFactorization.isFiniteFactorizationMonoid_iff`, `PaperLib.FiniteFactorization.isFiniteFactorizationMonoid_iff_finite_divisors`, `PaperLib.FiniteFactorization.isFiniteFactorizationMonoid_tfae`, `PaperLib.FiniteFactorization.IsFiniteFactorizationMonoid.instIsBoundedFactorizationMonoid`, `PaperLib.UniqueFactorizationMonoid.instIsFiniteFactorizationMonoid`: AAZ equivalences and hierarchy.

**Literature-linked results**

- *theorem, exact match* — Proves the equivalence between finite factorizations and finitely many non-associate divisors, and gives separating witnesses between UFD, FFD, BFD, and idf. (6 declarations; Anderson, Anderson & Zafrullah 1990)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Grams & Warner 1975](https://doi.org/10.1215/s0012-7094-75-04225-8), *Irreducible divisors in domains of finite character*; [Anderson & Mullins 1996](https://doi.org/10.1090/s0002-9939-96-03284-4), *Finite factorization domains*


### Finite Factorization in Torsion-Free Monoid Domains and Affine Monoid Domains

`PaperLib.RingTheory.UniqueFactorizationDomain.FiniteFactorization.MonoidAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/FiniteFactorization/MonoidAlgebra.lean) · 30 public theorems · 3 definitions · 949 lines

This module develops the finite factorization theory of monoid domains `AddMonoidAlgebra D M` over an integral domain `D` and a cancellative torsion-free commutative additive monoid `M`:

1. **Units and monomial factorizations in torsion-free monoid domains**: characterizes units of `AddMonoidAlgebra D M` as monomials `single m u` with `u : Dˣ` and `m : AddUnits M`, specializing on pointed monoids (`[Subsingleton (AddUnits M)]`) to constant units `single 0 u` (`PaperLib.AddMonoidAlgebra.unitsSingleZeroEquiv : (AddMonoidAlgebra D M)ˣ ≃* Dˣ`), proves monomial factorization rigidity (`PaperLib.AddMonoidAlgebra.eq_single_of_mul_eq_single`), and establishes associate, divisibility, and irreducibility reflection along the scalar and monomial embeddings.
2. **Kim's descent and fraction-field ascent theorems**: proves that `IsFiniteFactorizationMonoid (AddMonoidAlgebra D M)` descends to both `IsFiniteFactorizationMonoid D` and `IsFiniteFactorizationAddMonoid M`, ascends from `IsFiniteFactorizationMonoid D` and `IsFiniteFactorizationMonoid (AddMonoidAlgebra K M)` (where `K` is a fraction field of `D`), and yields the Anderson--Anderson--Zafrullah polynomial ascent equivalence `PaperLib.Polynomial.isFiniteFactorizationMonoid_iff`.
3. **Anderson--Gotti theorem for pointed affine monoid domains**: realizes the multivariate Laurent polynomial algebra `AddMonoidAlgebra R (Fin r → ℤ)` as the localization of `MvPolynomial (Fin r) R` at the submonoid generated by the coordinate variables `MvPolynomial.X` (`PaperLib.MvPolynomial.isLocalization_closure_range_X_pi_int`), deduces `PaperLib.AddMonoidAlgebra.uniqueFactorizationMonoid_pi_int`, proves that `AddMonoidAlgebra D M` is an FFD for every FFD `D` and pointed affine additive monoid `M` (`PaperLib.AddMonoidAlgebra.isFiniteFactorizationMonoid_of_isAffineAddMonoid`, `PaperLib.AddMonoidAlgebra.instIsFiniteFactorizationMonoidOfIsAffineAddMonoid`), and records concrete benchmark witnesses (`AddMonoidAlgebra ℚ AffineAddMonoid.cuspSubmonoid`, `AddMonoidAlgebra ℤ AffineAddMonoid.cuspSubmonoid`, and `AddMonoidAlgebra ℚ ℚ≥0`).

**Main definitions**

- `PaperLib.AddMonoidAlgebra.unitsSingleZeroEquiv`: unit group isomorphism `(AddMonoidAlgebra D M)ˣ ≃* Dˣ` for pointed cancellative torsion-free `M`.
- `PaperLib.MvPolynomial.finsuppNatToPiInt`, `PaperLib.MvPolynomial.toPiIntAlgHom`: embedding of multivariate polynomials into integer-lattice Laurent polynomial algebras.

**Main results**

- `PaperLib.AddMonoidAlgebra.isUnit_iff_exists_single_units`, `PaperLib.AddMonoidAlgebra.isUnit_iff_exists_single_zero`, `PaperLib.AddMonoidAlgebra.eq_single_of_mul_eq_single`, `PaperLib.AddMonoidAlgebra.associated_single_zero_iff`, `PaperLib.AddMonoidAlgebra.associated_single_one_iff`, `PaperLib.AddMonoidAlgebra.single_zero_dvd_single_zero_iff`, `PaperLib.AddMonoidAlgebra.irreducible_single_zero_iff`: units, monomial factorization rigidity, and scalar/monomial reflection in torsion-free monoid domains.
- `PaperLib.AddMonoidAlgebra.isFiniteFactorizationMonoid_coeff_of_monoidAlgebra`, `PaperLib.AddMonoidAlgebra.isFiniteFactorizationAddMonoid_of_monoidAlgebra`, `PaperLib.AddMonoidAlgebra.isFiniteFactorizationMonoid_of_fractionRing`, `PaperLib.Polynomial.isFiniteFactorizationMonoid_iff`, `PaperLib.Polynomial.instIsFiniteFactorizationMonoid`: Kim's descent/ascent and AAZ polynomial ascent.
- `PaperLib.MvPolynomial.isLocalization_closure_range_X_pi_int`, `PaperLib.AddMonoidAlgebra.uniqueFactorizationMonoid_pi_int`, `PaperLib.AddMonoidAlgebra.uniqueFactorizationMonoid_pi_int_of_finite`, `PaperLib.AddMonoidAlgebra.isFiniteFactorizationMonoid_of_isAffineAddMonoid`, `PaperLib.AddMonoidAlgebra.instIsFiniteFactorizationMonoidOfIsAffineAddMonoid`, `PaperLib.MvPolynomial.isFiniteFactorizationMonoid_iff`: Laurent localization factoriality and the Anderson--Gotti theorem.
- `PaperLib.AddMonoidAlgebra.isFiniteFactorizationMonoid_rat_cuspSubmonoid`, `PaperLib.AddMonoidAlgebra.not_uniqueFactorizationMonoid_rat_cuspSubmonoid`, `PaperLib.AddMonoidAlgebra.isFiniteFactorizationMonoid_int_cuspSubmonoid`, `PaperLib.AddMonoidAlgebra.not_isFiniteFactorizationMonoid_rat_nnrat`: non-UFD pointed affine FFD witnesses and non-finitely-generated failure witness.

**Literature-linked results**

- *theorem, exact match* — Proves that D is a finite factorization domain if and only if D[X] (and D[X_i]) is a finite factorization domain. (2 declarations; Anderson, Anderson & Zafrullah 1990)
- *theorem, exact match* — Characterizes units in torsion-free monoid domains, proves descent of the FFD property to coefficients and exponent monoids, and establishes FFD ascent for affine monoid domains. (6 declarations; Kim 2001)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Anderson, Anderson & Zafrullah 1990](https://doi.org/10.1016/0022-4049(90)90074-r), *Factorization in integral domains*; [Kim 2001](https://doi.org/10.1081/agb-100002153), *Factorization in monoid domains*


### Height-One Length Criteria for Characteristic and Initial Fitting Ideals

`PaperLib.RingTheory.UniqueFactorizationDomain.HeightOneFitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/HeightOneFitting.lean) · 3 public theorems · 0 definitions · 139 lines

This module develops height-one local-length and surjective-quotient criteria for bounding the characteristic ideal `TauCeti.Iwasawa.charIdeal` and initial Fitting ideal `TauCeti.fittingIdeal` of a finitely generated torsion module over a Noetherian unique factorization domain by a nonzero principal ideal `(f)`. All declarations are proved under standard Lean axioms.

**Main results (in `namespace PaperLib.UniqueFactorizationDomain`)**

- `fittingIdeal_zero_le_span_of_forall_heightOne_length`: over a Noetherian UFD `Λ`, if `heightOneOrder 𝔭.asIdeal f ≤ Module.length Λ_𝔭 X_𝔭` at every height-one prime `𝔭` containing `f ≠ 0`, then `charIdeal Λ X ≤ Ideal.span {f}` and `fittingIdeal Λ X 0 ≤ Ideal.span {f}`.
- `heightOneOrder_le_length_of_surjective_atPrime`: over a Noetherian integrally closed domain `Λ`, at a height-one prime `𝔭` and nonzero `f`, producing for every uniformizer of `Λ_𝔭` a surjective `Λ_𝔭`-linear quotient `X_𝔭 ↠ D` of length at least `((heightOneOrder 𝔭.asIdeal f).toNat : ℕ∞)` implies `heightOneOrder 𝔭.asIdeal f ≤ Module.length Λ_𝔭 X_𝔭`.
- `charIdeal_and_fittingIdeal_zero_le_span_of_forall_heightOne_surjective`: global combination deducing `charIdeal Λ X ≤ Ideal.span {f}` and `fittingIdeal Λ X 0 ≤ Ideal.span {f}` from height-one surjective localized quotients at all height-one primes containing `f`.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Kaplansky's UFD Criterion, ACCP-Euclid Factorization, and Quadratic-Cone Nagata Sharpness

`PaperLib.RingTheory.UniqueFactorizationDomain.KaplanskyNagataUFD.KaplanskyNagataUFD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/KaplanskyNagataUFD/KaplanskyNagataUFD.lean) · 48 public theorems · 15 definitions · 1,381 lines

This self-contained module develops four complementary pillars of unique factorization theory under standard Lean axioms in `PaperLib.Ideal`, `PaperLib.WfDvdMonoid`, `PaperLib.UniqueFactorizationMonoid`, `PaperLib.Polynomial`, `PaperLib.LaurentPolynomial`, and `PaperLib.RingTheory.QuadraticCone` namespaces:

1. **Kaplansky's UFD Criterion**: Using Zorn's lemma on ideals disjoint from a multiplicative submonoid (`PaperLib.Ideal.kaplansky_maximal_disjoint_isPrime`, `PaperLib.Ideal.kaplansky_exists_maximal_disjoint_isPrime`), we prove `PaperLib.UniqueFactorizationMonoid.kaplansky_iff_nonzeroPrime_contains_prime`: an integral domain $R$ is a unique factorization domain if and only if every nonzero prime ideal of $R$ contains a prime element.
2. **ACCP + Euclid Characterizations of UFDs**: We prove that a cancellative commutative monoid with zero is a `UniqueFactorizationMonoid` if and only if it satisfies `WfDvdMonoid` (or existence of irreducible factorizations) together with Euclid's property (`Irreducible p → Prime p`), as well as the principal-ideal ascending-chain formulations (`{I : Ideal R | I.IsPrincipal}.WellFoundedOn (· > ·)` and `¬ ∃ f : ℕ → Ideal R, StrictMono f ∧ ∀ n, (f n).IsPrincipal`), and show that every nonzero prime ideal in a `WfDvdMonoid` ring contains an irreducible element.
3. **Principal-Ideal ACCP Formulations of Nagata's Localization Theorem**: Proving Nagata's localization equivalence directly for submonoids $S \le \mathrm{Submonoid.closure}\;\{x : R \mid \mathrm{IsUnit}\;x \lor \mathrm{Prime}\;x\}$ in ACCP integral domains, we establish principal-ideal ACCP and no-strict-ascending-chain versions of Nagata's criterion for submonoids generated by units and primes, closures of prime subsets, and single-prime localizations away from a prime element.
4. **Laurent Transfer and the Quadratic Cone Sharpness Family**:
- Transfer of factoriality along `X` in `R[X]` for ACCP domains (`PaperLib.Polynomial.uniqueFactorizationMonoid_iff_laurentPolynomial_of_wfDvd`), witnessed on `LaurentPolynomial ℤ` (`PaperLib.LaurentPolynomial.int_uniqueFactorizationMonoid`).
- The parameterized quadratic cone quotient `QuadConeRing k n := k[X, Y, Z] / (X Y - Z^n)` over any field `k`: isomorphic to `k[X, Y]` (hence a UFD with prime `quadConeX k 1`) when `n = 1`, while for `n ≥ 2` it is a Noetherian integral domain in which `quadConeX k n` is irreducible yet non-prime and `Localization.Away (quadConeX k n) ≃ₐ[k] LaurentPolynomial (Polynomial k)` (with explicit `quadConeAwayXEquivLaurent_algebraMap` and generator evaluation API) is a UFD, demonstrating that the primality hypothesis in Nagata's theorem cannot be weakened to irreducibility.

**Main declarations**

- **Kaplansky's criterion**: `PaperLib.Ideal.kaplansky_maximal_disjoint_isPrime`, `PaperLib.Ideal.kaplansky_exists_maximal_disjoint_isPrime`, `PaperLib.UniqueFactorizationMonoid.kaplansky_iff_nonzeroPrime_contains_prime`.
- **ACCP + Euclid equivalences**: `PaperLib.WfDvdMonoid.exists_irreducible_factors`, `PaperLib.UniqueFactorizationMonoid.wfDvdMonoid_iff_wellFoundedOn_isPrincipal`, `PaperLib.UniqueFactorizationMonoid.wfDvdMonoid_iff_not_exists_strictMono_isPrincipal`, `PaperLib.UniqueFactorizationMonoid.iff_wfDvd_and_irreducible_imp_prime`, `PaperLib.UniqueFactorizationMonoid.iff_principalACCP_and_irreducible_imp_prime`, `PaperLib.UniqueFactorizationMonoid.iff_noStrictAscChainPrincipal_and_irreducible_imp_prime`, `PaperLib.UniqueFactorizationMonoid.iff_exists_irreducible_factors_and_irreducible_imp_prime`, `PaperLib.WfDvdMonoid.nonzeroPrime_contains_irreducible`.
- **Nagata localization variants** (in `PaperLib.UniqueFactorizationMonoid`): `nagata_iff_of_le_primeUnitClosure`, `nagata_principalACCP_of_isLocalization_of_le_primeUnitSubmonoid`, `nagata_principalACCP_iff_isLocalization_of_le_primeUnitSubmonoid`, `nagata_principalACCP_iff_isLocalization_closure_of_prime`, `nagata_principalACCP_iff_isLocalization_away_of_prime`, `nagata_noStrictAscChainPrincipal_iff_isLocalization_away_of_prime`.
- **Laurent transfer & quadratic cone**: `PaperLib.Polynomial.uniqueFactorizationMonoid_iff_laurentPolynomial_of_wfDvd`, `PaperLib.LaurentPolynomial.int_uniqueFactorizationMonoid`, `PaperLib.RingTheory.QuadraticCone.QuadConeRing`, `PaperLib.RingTheory.QuadraticCone.quadConeX`, `PaperLib.RingTheory.QuadraticCone.quadConeY`, `PaperLib.RingTheory.QuadraticCone.quadConeZ`, `PaperLib.RingTheory.QuadraticCone.quadConeOneEquivMvPolynomial`, `PaperLib.RingTheory.QuadraticCone.quadConeToLaurent`, `PaperLib.RingTheory.QuadraticCone.quadConeAwayXEquivLaurent`, `PaperLib.RingTheory.QuadraticCone.quadConeAwayXEquivLaurent_algebraMap`, `PaperLib.RingTheory.QuadraticCone.not_uniqueFactorizationMonoid_quadConeRing`, `PaperLib.RingTheory.QuadraticCone.uniqueFactorizationMonoid_away_quadConeX`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Samuel & Murthy 1964](https://openalex.org/W579432059), *Lectures on unique factorization domains*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Nagata 1956](https://doi.org/10.1215/kjm/1250777137), *A treatise on the 14-th problem of Hilbert*


### Endomorphisms of Matrix Rings over Unique Factorization Domains

`PaperLib.RingTheory.UniqueFactorizationDomain.MatrixEndomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/MatrixEndomorphism.lean) · 38 public theorems · 9 definitions · 1,095 lines

Over a unique factorization domain $R$ (and more generally any GCD domain $R$) and for any finite index type $m$ (including $m = \emptyset$), every unital ring endomorphism $\varphi : \mathrm{M}_m(R) \to \mathrm{M}_m(R)$ decomposes as entrywise application of a scalar ring endomorphism $\varphi_c : R \to R$ followed by inner conjugation by an invertible matrix $G \in \mathrm{GL}_m(R)$: $$\varphi(A) = G \cdot A.\mathrm{map}(\varphi_c) \cdot G^{-1}.$$ When $m$ is nonempty, $\varphi_c$ is uniquely determined and $G$ is uniquely determined up to multiplication by scalar units $u \in R^\times$ (projective uniqueness in $\mathrm{PGL}_m(R)$), and for every $m$ the trace satisfies $\mathrm{tr}(\varphi(A)) = \varphi_c(\mathrm{tr}(A))$.

**Main declarations**

- `PaperLib.Matrix.trace_units_conj_map`, `PaperLib.Matrix.trace_eq_of_units_conj_map`: trace equivariance $\mathrm{tr}(G \cdot A.\mathrm{map}(\varphi_c) \cdot G^{-1}) = \varphi_c(\mathrm{tr}(A))$ over any commutative ring.
- `PaperLib.Matrix.units_eq_scalar_mul_iff_val_eq_smul`, `PaperLib.Matrix.ringHom_eq_of_units_conj_map_eq`, `PaperLib.Matrix.exists_units_smul_of_units_conj_map_eq`, `PaperLib.Matrix.units_conj_map_eq_iff`, `PaperLib.Matrix.units_conj_map_eq_iff_units_scalar`: uniqueness of $\varphi_c$, projective uniqueness of $G$ up to $R^\times$, and exact `iff` characterization for equality of conjugated entrywise endomorphisms when $m$ is nonempty.
- `PaperLib.Matrix.exists_ringHom_conj_of_conj_single`, `PaperLib.Matrix.exists_primitive_fixed_vec_of_isGCDMonoid`: centralizer extraction of $\varphi_c$ from conjugated matrix units over any commutative ring, and existence of a primitive fixed vector in $R^m$ for any nonzero idempotent matrix over a GCD domain.
- `PaperLib.Matrix.exists_units_ringHom_conj_of_isGCDMonoid`, `PaperLib.Matrix.exists_units_ringHom_conj_of_uniqueFactorizationMonoid`: inner-entrywise decomposition of every ring endomorphism of $\mathrm{M}_m(R)$ over GCD domains and unique factorization domains for arbitrary finite index types $m$.
- `PaperLib.Matrix.map_algHom_map_algebraMap`, `PaperLib.Matrix.map_algHom_eq_self_of_mem_range`, `PaperLib.Matrix.exists_units_algHom_conj_of_isGCDMonoid`, `PaperLib.Matrix.exists_units_algHom_conj_of_uniqueFactorizationMonoid`: $k$-algebra refinement and pure inner conjugation on $k$-rational matrices.
- `PaperLib.Module.End.exists_units_algHom_conj_of_isGCDMonoid`, `PaperLib.Module.End.exists_units_algHom_conj_of_uniqueFactorizationMonoid`: finite-free module endomorphism bridge via `LinearMap.toMatrixAlgEquiv` with scalar-action, $k$-rational conjugation, and `LinearMap.trace` compatibility.
- `PaperLib.Matrix.polyShiftRingHom`, `PaperLib.Matrix.polyShearUnit`, `PaperLib.Matrix.polyShearShiftEnd`, `PaperLib.Matrix.exists_nontrivial_units_ringHom_conj_polynomial_int`: explicit nontrivial non-scalar, non-identity witness over $\mathbb{Z}[X]$.
- `PaperLib.Zsqrtd.isDomain_of_neg`, `PaperLib.Zsqrtd.instIsDomainNegFive`, `PaperLib.Matrix.zsqrtdNegFiveMatrixUnit`, `PaperLib.Matrix.zsqrtdNegFiveMatAlgEquiv`, `PaperLib.Matrix.not_exists_units_ringHom_conj_zsqrtdNegFive`, `PaperLib.Zsqrtd.not_isGCDMonoid_neg_five`, `PaperLib.Zsqrtd.not_uniqueFactorizationMonoid_neg_five`: explicit $\mathbb{Z}[\sqrt{-5}]$-algebra automorphism of $\mathrm{M}_2(\mathbb{Z}[\sqrt{-5}])$ refuting inner-entrywise decomposition when the UFD/GCD hypothesis is dropped.

**Sources**: [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Isaacs 1980](https://doi.org/10.1016/0024-3795(80)90221-9), *Automorphisms of matrix algebras over commutative rings*


### Saturated Prime Submonoids, Nagata's Localization Criterion, and Laurent Algebras

`PaperLib.RingTheory.UniqueFactorizationDomain.Nagata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/Nagata.lean) · 49 public theorems · 12 definitions · 989 lines

While unique factorization always ascends from a commutative monoid with zero $M$ to any localization $S^{-1} M$, converse descent fails in general because every integral domain embeds into its fraction field. In 1957, Nagata proved that if $M$ is cancellative with well-founded strict divisibility (`WfDvdMonoid M`) and $S \subseteq \mathcal{P}(M)$ is contained in the multiplicatively saturated submonoid generated by units and prime elements, then unique factorization descends from $S^{-1} M$ to $M$ without any Noetherian hypothesis.

**Main declarations**

- **Unit-and-prime submonoid & saturation**: `PaperLib.Submonoid.primeUnitSubmonoid`, `PaperLib.Submonoid.mem_primeUnitSubmonoid_iff_exists_multiset`, `PaperLib.Submonoid.mulSaturated_primeUnitSubmonoid`, `PaperLib.SaturatedSubmonoid.primeUnit`, `PaperLib.Submonoid.saturation_le_primeUnitSubmonoid_iff`, `PaperLib.UniqueFactorizationMonoid.iff_forall_ne_zero_mem_primeUnitSubmonoid`, `PaperLib.Submonoid.coe_primeUnitSubmonoid_eq_compl_zero_iff`.
- **Irreducible preservation & prime lifting**: `PaperLib.Irreducible.mem_primeUnitSubmonoid_iff`, `PaperLib.Submonoid.LocalizationMap.irreducible_map_of_le_primeUnitSubmonoid`, `PaperLib.Submonoid.LocalizationMap.not_prime_map_of_le_primeUnitSubmonoid`.
- **Nagata's localization criterion**: `PaperLib.Submonoid.LocalizationMap.uniqueFactorizationMonoid_iff_of_le_primeUnitSubmonoid`, `PaperLib.UniqueFactorizationMonoid.iff_isLocalization_of_le_primeUnitSubmonoid`, `PaperLib.UniqueFactorizationMonoid.iff_isLocalization_closure_of_prime`, `PaperLib.UniqueFactorizationMonoid.iff_isLocalization_away_of_prime`, `PaperLib.UniqueFactorizationMonoid.iff_isLocalization_away_prod_of_prime`.
- **Laurent & torus group algebras**: `PaperLib.LaurentPolynomial.uniqueFactorizationMonoid_iff`, `PaperLib.LaurentPolynomial.wfDvdMonoid_iff`, `PaperLib.AddMonoidAlgebra.uniqueFactorizationMonoid_finsupp_int_iff`.
- **Lexicographic cone counterexample**: `PaperLib.AddSubmonoid.lexPosCone`, `PaperLib.AddMonoidAlgebra.LexPosConeRat`, `PaperLib.AddMonoidAlgebra.isUnit_lexPosConeRat_iff`, `PaperLib.AddMonoidAlgebra.prime_lexPosConeY`, `PaperLib.AddMonoidAlgebra.lexPosConeQuotEquiv`, `PaperLib.AddMonoidAlgebra.lexPosConeAwayEquivNatInt`, `PaperLib.AddMonoidAlgebra.lexPosConeAwayEquivLaurent`, `PaperLib.AddMonoidAlgebra.uniqueFactorizationMonoid_away_lexPosConeY`, `PaperLib.AddMonoidAlgebra.not_wfDvdMonoid_lexPosConeRat`, `PaperLib.AddMonoidAlgebra.not_uniqueFactorizationMonoid_lexPosConeRat`.

**Sources**: [Samuel & Murthy 1964](https://openalex.org/W579432059), *Lectures on unique factorization domains*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Nagata 1956](https://doi.org/10.1215/kjm/1250777137), *A treatise on the 14-th problem of Hilbert*


### Powerful Elements, Exact Powers, Radical Bounds, and Polynomial Squarefreeness Criteria

`PaperLib.RingTheory.UniqueFactorizationDomain.Powerful` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/Powerful.lean) · 70 public theorems · 3 definitions · 867 lines

This module develops the theory of powerful elements (`PaperLib.Monoid.IsPowerful`), exact $j$-th powers (`PaperLib.Monoid.IsPower`), and perfect powers (`PaperLib.Monoid.IsPerfectPower`) across monoids with zero, unique factorization monoids, univariate polynomial rings over a field, and natural numbers:

1. **Powerful elements in monoids with zero**:
- `PaperLib.Monoid.IsPowerful`, definitional unfolding (`PaperLib.Monoid.isPowerful_def`), `@[grind =]` equivalence (`PaperLib.Monoid.isPowerful_iff`), nonzeroness and zero exclusion (`PaperLib.Monoid.IsPowerful.ne_zero`, `PaperLib.Monoid.not_isPowerful_zero`), units (`PaperLib.IsUnit.isPowerful`, `PaperLib.Monoid.isPowerful_one`), associate invariance (`PaperLib.Associated.isPowerful_iff`), closure under products and powers in cancellation-free decomposition monoids without zero divisors (`PaperLib.Monoid.IsPowerful.mul`, `PaperLib.Monoid.isPowerful_pow_of_ne_zero`, `PaperLib.Monoid.IsPowerful.pow`), and incompatibility with squarefreeness and irreducibility (`PaperLib.Squarefree.isUnit_of_isPowerful`, `PaperLib.Monoid.IsPowerful.not_squarefree_of_not_isUnit`, `PaperLib.Monoid.IsPowerful.not_irreducible`).
2. **Multiplicity, normalized factors, coprime splitting, radical divisibility, and Golomb–Erdős**:
- Multiplicity and normalized-factor characterizations (`PaperLib.Monoid.isPowerful_iff_two_le_emultiplicity`, `PaperLib.Monoid.isPowerful_iff_two_le_count_normalizedFactors`), splitting across relatively prime factors (`PaperLib.Monoid.isPowerful_mul_iff_of_isRelPrime`), radical-square divisibility (`PaperLib.UniqueFactorizationMonoid.radical_sq_dvd_of_isPowerful`, `PaperLib.UniqueFactorizationMonoid.isPowerful_iff_radical_sq_dvd`), and the Golomb–Erdős square-times-cube decomposition `a = x ^ 2 * y ^ 3` with squarefree $y$ (`PaperLib.Monoid.IsPowerful.exists_sq_mul_cube_and_squarefree`, `PaperLib.Monoid.IsPowerful.exists_sq_mul_cube`).
3. **Exact powers and perfect powers**:
- `PaperLib.Monoid.IsPower` and `PaperLib.Monoid.IsPerfectPower`, their `_def` and `@[grind =]` `_iff` lemmas, equivalence with `IsSquare` at exponent $2$ (`PaperLib.Monoid.isSquare_iff_isPower_two`), algebraic closure and exponent divisibility (`PaperLib.Monoid.IsPower.mul`, `PaperLib.Monoid.IsPower.pow`, `PaperLib.Monoid.IsPower.of_dvd`), the implications to `PaperLib.Monoid.IsPerfectPower` and `PaperLib.Monoid.IsPowerful` (`PaperLib.Monoid.IsPower.isPerfectPower`, `PaperLib.Monoid.IsPower.isPowerful`, `PaperLib.Monoid.IsPerfectPower.isPowerful`), multiplicity divisibility (`PaperLib.Monoid.IsPower.dvd_emultiplicity`, `PaperLib.Monoid.IsPower.dvd_multiplicity`), and coprime factor descent over $\mathbb{N}$ (`PaperLib.Nat.IsPower.of_mul_left_of_coprime`, `PaperLib.Nat.IsPower.of_mul_right_of_coprime`).
4. **Polynomial rings over a field**:
- Characterization on constants (`PaperLib.Polynomial.isPowerful_C_iff`), obstructions from squarefree positive-degree polynomials (`PaperLib.Polynomial.not_isPowerful_of_squarefree_of_natDegree_pos`, `PaperLib.Polynomial.not_isPower_of_squarefree_of_natDegree_pos`, `PaperLib.Polynomial.not_isPerfectPower_of_squarefree_of_natDegree_pos`), exponent divisibility and exact characterizations on powers and coprime power products (`PaperLib.Polynomial.dvd_of_isPower_pow_mul`, `PaperLib.Polynomial.isPower_pow_mul_of_dvd`, `PaperLib.Polynomial.isPower_pow_of_squarefree_iff`, `PaperLib.Polynomial.isPowerful_pow_iff`, `PaperLib.Polynomial.isPowerful_pow_mul_iff`, `PaperLib.Polynomial.isPowerful_pow_mul_iff_of_one_le`).
5. **Natural numbers, radical inequality, and concrete witnesses**:
- Prime characterization (`PaperLib.Nat.isPowerful_iff`), radical-square divisibility and square-root bound (`PaperLib.Nat.radical_sq_dvd_of_isPowerful`, `PaperLib.Nat.isPowerful_iff_radical_sq_dvd`, `PaperLib.Nat.radical_le_sqrt_of_isPowerful`), and concrete witnesses over $\mathbb{N}$, $\mathbb{F}_5[X]$, $\mathbb{Q}[X]$, and $\mathbb{F}_2[X]$, including witnesses separating `PaperLib.Monoid.IsPowerful` from `PaperLib.Monoid.IsPerfectPower` ($72 \in \mathbb{N}$ and $X^2(X + 1)^3 \in \mathbb{Q}[X]$).

**Main declarations**

- `PaperLib.Monoid.IsPowerful`, `PaperLib.Monoid.isPowerful_def`, `PaperLib.Monoid.isPowerful_iff`, `PaperLib.Monoid.IsPowerful.ne_zero`, `PaperLib.Monoid.not_isPowerful_zero`, `PaperLib.IsUnit.isPowerful`, `PaperLib.Monoid.isPowerful_one`, `PaperLib.Associated.isPowerful_iff`, `PaperLib.Monoid.IsPowerful.mul`, `PaperLib.Monoid.isPowerful_pow_of_ne_zero`, `PaperLib.Monoid.IsPowerful.pow`, `PaperLib.Squarefree.isUnit_of_isPowerful`, `PaperLib.Monoid.IsPowerful.not_squarefree_of_not_isUnit`, `PaperLib.Monoid.IsPowerful.not_irreducible`: powerful elements in monoids with zero.
- `PaperLib.Monoid.isPowerful_iff_two_le_emultiplicity`, `PaperLib.Monoid.isPowerful_iff_two_le_count_normalizedFactors`, `PaperLib.Monoid.isPowerful_mul_iff_of_isRelPrime`, `PaperLib.UniqueFactorizationMonoid.radical_sq_dvd_of_isPowerful`, `PaperLib.UniqueFactorizationMonoid.isPowerful_iff_radical_sq_dvd`, `PaperLib.Monoid.IsPowerful.exists_sq_mul_cube_and_squarefree`, `PaperLib.Monoid.IsPowerful.exists_sq_mul_cube`: multiplicity, normalized-factor, coprime-factorization, radical-square, and Golomb–Erdős theorems.
- `PaperLib.Monoid.IsPower`, `PaperLib.Monoid.isPower_def`, `PaperLib.Monoid.isPower_iff`, `PaperLib.Monoid.IsPerfectPower`, `PaperLib.Monoid.isPerfectPower_def`, `PaperLib.Monoid.isPerfectPower_iff`, `PaperLib.Monoid.isSquare_iff_isPower_two`, `PaperLib.Monoid.IsPower.isPerfectPower`, `PaperLib.Monoid.IsPower.isPowerful`, `PaperLib.Monoid.IsPerfectPower.isPowerful`, `PaperLib.Monoid.IsPower.dvd_emultiplicity`, `PaperLib.Monoid.IsPower.dvd_multiplicity`, `PaperLib.Nat.IsPower.of_mul_left_of_coprime`, `PaperLib.Nat.IsPower.of_mul_right_of_coprime`: exact $j$-th powers and perfect powers.
- `PaperLib.Polynomial.isPowerful_C_iff`, `PaperLib.Polynomial.not_isPowerful_of_squarefree_of_natDegree_pos`, `PaperLib.Polynomial.not_isPower_of_squarefree_of_natDegree_pos`, `PaperLib.Polynomial.not_isPerfectPower_of_squarefree_of_natDegree_pos`, `PaperLib.Polynomial.dvd_of_isPower_pow_mul`, `PaperLib.Polynomial.isPower_pow_mul_of_dvd`, `PaperLib.Polynomial.isPower_pow_of_squarefree_iff`, `PaperLib.Polynomial.isPowerful_pow_iff`, `PaperLib.Polynomial.isPowerful_pow_mul_iff`, `PaperLib.Polynomial.isPowerful_pow_mul_iff_of_one_le`: powerful and perfect-power criteria for polynomials over a field.
- `PaperLib.Nat.isPowerful_iff`, `PaperLib.Nat.radical_sq_dvd_of_isPowerful`, `PaperLib.Nat.isPowerful_iff_radical_sq_dvd`, `PaperLib.Nat.radical_le_sqrt_of_isPowerful`: natural-number criteria and radical bounds.
- `PaperLib.Nat.isPowerful_one`, `PaperLib.Nat.isPowerful_four`, `PaperLib.Nat.isPowerful_eight`, `PaperLib.Nat.isPowerful_nine`, `PaperLib.Nat.isPowerful_seventyTwo`, `PaperLib.Nat.not_isPerfectPower_seventyTwo`, `PaperLib.Nat.not_isPowerful_six`, `PaperLib.Nat.not_isPowerful_zero`, `PaperLib.Polynomial.not_isPowerful_X_sq_sub_one`, `PaperLib.Polynomial.isPowerful_X_sq_zmod_five`, `PaperLib.Polynomial.not_isPowerful_X_sq_sub_one_zmod_five`, `PaperLib.Polynomial.isPowerful_X_sq_rat`, `PaperLib.Polynomial.not_isPowerful_X_sq_sub_one_rat`, `PaperLib.Polynomial.isPowerful_X_sq_mul_X_add_one_cube_rat`, `PaperLib.Polynomial.not_isPerfectPower_X_sq_mul_X_add_one_cube_rat`, `PaperLib.Polynomial.isPowerful_X_sq_sub_one_zmod_two`: concrete positive, negative, and separation witnesses.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Golomb 1970](https://doi.org/10.1080/00029890.1970.11992598), *Powerful Numbers*


### Principal Ideal Characterizations of GCD and ACCP Domains and Square-Free Core Uniqueness

`PaperLib.RingTheory.UniqueFactorizationDomain.PrincipalIdealGcd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/PrincipalIdealGcd.lean) · 26 public theorems · 0 definitions · 712 lines

This module develops ideal-theoretic and divisibility foundations connecting GCD monoids, well-founded strict divisibility (ACCP), square-times-squarefree factorizations, Boolean minterm refinements of finite square-free families, and uniqueness of square parts and square-free cores:

1. **Principal-ideal intersection characterization of GCD semirings and domains (Cohn)**: $(a) \cap (b) = (\mathrm{lcm}(a, b))$ in any commutative semiring with a `GCDMonoid` structure, the 5-way equivalence uniting `IsGCDMonoid`, `Nonempty (NormalizedGCDMonoid R)`, principality of pairwise intersections of principal ideals, principality of $(a) \cap (b)$, and existence of least common multiples, plus the induced `DecompositionMonoid` constructor.
2. **Principal-ideal ACCP characterization of `WfDvdMonoid`**: $(x) \subsetneq (y) \iff y \mid_{\mathrm{strict}} x$ in any cancellative commutative semiring, and the 4-way equivalence uniting `WfDvdMonoid R`, well-foundedness of reverse inclusion on principal ideals, absence of strictly ascending sequences of principal ideals, and absence of strictly ascending sequences of singleton-generated ideals.
3. **Square-times-squarefree decomposition in `WfDvdMonoid`**: strict divisibility of both the square root and the cofactor in a non-unit square factorization of a nonzero element, and existence of $a = b^2 c$ with $c$ square-free (and $b$ a non-unit when $a$ is not square-free) in any `[CommMonoidWithZero M] [WfDvdMonoid M]`.
4. **Boolean minterm refinement of finite square-free families in GCD monoids**: every finite family $(s_i)_{i \in I}$ of square-free elements in an `[IsGCDMonoid M]` refines to a pairwise relatively prime family $(t_J)_{\emptyset \neq J \subseteq I}$ of square-free elements such that $s_i \sim \prod_{i \in J \subseteq I} t_J$ for all $i \in I$.
5. **Square-part and square-free core uniqueness in GCD monoids**: from $b^2 c = d^2 e$ with $c, e$ square-free in `[CommMonoidWithZero M] [IsGCDMonoid M]`, $b$ and $d$ are unconditionally associated, and $c$ and $e$ are associated whenever $b \neq 0$.
6. **Concrete non-vacuity and sharpness witnesses**: sharpness of $b \neq 0$ over $\mathbb{Z}$ via $0^2 \cdot 2 = 0^2 \cdot 3$, non-Bézout principal-ideal intersection $(2) \cap (X) = (2 X)$ with $(2, X)$ non-principal over $\mathbb{Z}[X]$, and concrete square-free core uniqueness and minterm refinement witnesses over $\mathbb{Z}[X]$.

**Main declarations**

- `PaperLib.Ideal.span_singleton_inf_span_singleton_eq_span_lcm`, `PaperLib.isGCDMonoid_iff_isPrincipal_inf`, `PaperLib.isGCDMonoid_iff_span_singleton_inf_isPrincipal`, `PaperLib.isGCDMonoid_principalIdeal_tfae`, `PaperLib.DecompositionMonoid.of_isPrincipal_inf`: Cohn's principal-ideal intersection characterization of GCD semirings and domains.
- `PaperLib.Ideal.span_singleton_lt_span_singleton_iff`, `PaperLib.wfDvdMonoid_iff_wellFoundedOn_isPrincipal`, `PaperLib.wfDvdMonoid_iff_not_exists_strictMono_isPrincipal`, `PaperLib.wfDvdMonoid_iff_not_exists_strictMono_span_singleton`, `PaperLib.wfDvdMonoid_principalIdeal_tfae`: principal-ideal ACCP characterizations of `WfDvdMonoid`.
- `PaperLib.dvdNotUnit_left_of_sq_mul_ne_zero`, `PaperLib.dvdNotUnit_right_of_sq_mul_ne_zero`, `PaperLib.WfDvdMonoid.exists_sq_mul_squarefree`, `PaperLib.WfDvdMonoid.exists_sq_mul_squarefree_of_not_squarefree`: square-times-squarefree decomposition under well-founded strict divisibility.
- `PaperLib.IsGCDMonoid.exists_squarefree_minterm_family`: Boolean minterm refinement of finite square-free families in GCD monoids.
- `PaperLib.IsGCDMonoid.associated_left_of_sq_mul_eq_sq_mul`, `PaperLib.IsGCDMonoid.associated_right_of_sq_mul_eq_sq_mul`, `PaperLib.IsGCDMonoid.eq_zero_or_associated_of_sq_mul_eq_sq_mul`: square-part and square-free core uniqueness in GCD monoids.
- `PaperLib.Int.squarefree_two`, `PaperLib.Int.squarefree_three`, `PaperLib.Int.not_associated_two_three`, `PaperLib.Int.exists_sq_mul_eq_sq_mul_not_associated`, `PaperLib.Polynomial.span_C_two_inf_span_X_int`, `PaperLib.Polynomial.not_isPrincipal_span_C_two_X_int`, `PaperLib.Polynomial.associated_C_two_X_neg_C_two_X_of_sq_mul`, `PaperLib.Polynomial.exists_squarefree_minterm_pair_int`: concrete sharpness and non-Bézout witnesses.

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Cohn 1968](https://doi.org/10.1017/s0305004100042791), *Bezout rings and their subrings*


### Multiplicative Retracts, Costa–Samuel Descent, and Converse Gauss Equivalences

`PaperLib.RingTheory.UniqueFactorizationDomain.Retract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/UniqueFactorizationDomain/Retract.lean) · 128 public theorems · 6 definitions · 945 lines

A homomorphism $f : M \to N$ of multiplicative monoids (or monoids with zero, semirings, or algebras) is a *retract inclusion* when there exists a homomorphism $g : N \to M$ satisfying $g(f(x)) = x$ for every $x \in M$ (`Function.LeftInverse g f`). Every augmented $R$-algebra $\pi : A \to_R R$ canonically retracts $\mathrm{algebraMap}\;R\;A$ via `π.commutes`.

**Main declarations**

- **Retract divisibility reflection**: `PaperLib.Function.LeftInverse.map_eq_zero_iff`, `PaperLib.Function.LeftInverse.nontrivial_iff`, `PaperLib.Function.LeftInverse.isUnit_iff`, `PaperLib.Function.LeftInverse.dvd_iff`, `PaperLib.Function.LeftInverse.associated_iff`, `PaperLib.Function.LeftInverse.dvdNotUnit`, `PaperLib.Function.LeftInverse.dvdNotUnit_of_map`, `PaperLib.Function.LeftInverse.dvdNotUnit_iff`, `PaperLib.Function.LeftInverse.isRelPrime_of_map`, `PaperLib.Function.LeftInverse.squarefree_of_map`, `PaperLib.Function.LeftInverse.irreducible_of_map`, `PaperLib.Function.LeftInverse.prime_of_map`, plus `PaperLib.RingHom.*_of_retract` and `PaperLib.AlgHom` bridges (`PaperLib.AlgHom.leftInverse_algebraMap`, `PaperLib.AlgHom.algebraMap_eq_zero_iff`, `PaperLib.AlgHom.nontrivial_iff_of_retract`, `PaperLib.AlgHom.dvdNotUnit_algebraMap_iff`).
- **Costa–Samuel retract descent**: `PaperLib.Function.LeftInverse.noZeroDivisors`, `PaperLib.Function.LeftInverse.isCancelMulZero`, `PaperLib.Function.LeftInverse.wfDvdMonoid`, `PaperLib.Function.LeftInverse.isPrimal`, `PaperLib.Function.LeftInverse.decompositionMonoid`, `PaperLib.Function.LeftInverse.dvd_and_dvd_iff_dvd_map`, `PaperLib.Function.LeftInverse.gcdMonoid`, `PaperLib.Function.LeftInverse.isGCDMonoid`, `PaperLib.Function.LeftInverse.uniqueFactorizationMonoid`, `PaperLib.Function.LeftInverse.isDomain`, `PaperLib.RingHom.*_of_retract`, and `PaperLib.AlgHom.*_of_retract`.
- **Converse Gauss & monoid-algebra descent**: `PaperLib.Polynomial.wfDvdMonoid_iff`, `PaperLib.Polynomial.uniqueFactorizationMonoid_iff`, `PaperLib.MvPolynomial.constantCoeffAlgHom`, `PaperLib.MvPolynomial.uniqueFactorizationMonoid_iff`, `PaperLib.MonoidAlgebra.augmentationAlgHom`, `PaperLib.AddMonoidAlgebra.augmentationAlgHom`, and retract descent for `NoZeroDivisors`, `IsCancelMulZero`, `WfDvdMonoid`, `DecompositionMonoid`, `IsGCDMonoid`, and `UniqueFactorizationMonoid`.
- **Sharpness & separation witnesses**: `PaperLib.Polynomial.retractSectionPoly`, `PaperLib.Polynomial.retractProjPoly`, `PaperLib.Polynomial.not_irreducible_retractSectionPoly_X_add_one`, `PaperLib.Polynomial.not_prime_retractSectionPoly_X_add_one`, `PaperLib.Polynomial.uniqueFactorizationMonoid_int`, `PaperLib.Polynomial.wfDvdMonoid_quadraticAlgebra_sqrtNegFive`, `PaperLib.Polynomial.not_decompositionMonoid_quadraticAlgebra_sqrtNegFive`, `PaperLib.Polynomial.not_isGCDMonoid_quadraticAlgebra_sqrtNegFive`, and `PaperLib.Polynomial.not_uniqueFactorizationMonoid_quadraticAlgebra_sqrtNegFive`.

**Sources**: [Samuel & Murthy 1964](https://openalex.org/W579432059), *Lectures on unique factorization domains*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Costa 1977](https://doi.org/10.1016/0021-8693(77)90197-1), *Retracts of polynomial rings*


