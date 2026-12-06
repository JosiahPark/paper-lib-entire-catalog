# Etale

Area `PaperLib.RingTheory.Etale` of DeepMind's PaperLib: 11 modules, 614 public theorems, 128 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DifferentialOperator` | 61 | Grothendieck Differential Operators along Unramified and Étale Algebras |
| `Discriminant` | 48 | Sylvester Resultant Identities and Dedekind Discriminant Ramification |
| `Frobenius` | 86 | Frobenius Twists, Iterated Relative Frobenius, and the Grothendieck–Radu–André Criterion |
| `GaloisNormalBasis` | 35 | Galois Extensions of Rings, Permanence, Semilocal Normal Bases, and Resolvents |
| `HigherDerivation` | 33 | Higher Derivations on Étale Algebras and Monogenic Extensions |
| `Infinitesimal` | 74 | Infinitesimal Lifting, Adic Completions, Retracts, and Nilpotent Invariance |
| `PrimeValuation` | 22 | Unramified Prime Valuation Non-Power and Non-Square Criteria |
| `Separable` | 69 | Commutative Separable Algebras, Separability Idempotents, and the Trace--Casimir Formula |
| `SeparableExtension` | 109 | Separable, Quasi-Separable, Weakly Separable, and Weakly Quasi-Separable Ring Extensions |
| `SeparableRoot` | 46 | Separable Roots, Infinitesimal Rigidity, and Monogenic Unramified Algebras |
| `WeilRestriction` | 31 | Coordinate-Fiber Decompositions and Geometric Splitting of Weil Restrictions |

### Grothendieck Differential Operators along Unramified and Étale Algebras

`PaperLib.RingTheory.Etale.DifferentialOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/DifferentialOperator.lean) · 61 public theorems · 18 definitions · 998 lines

Let $R \to A \to B$ be a scalar tower of commutative rings and let $M, N$ be $B$-modules with compatible $A$- and $R$-actions. Building on `TauCeti.smulCommutator`, `TauCeti.differentialOperators`, `Derivation.extendOfFormallyEtale`, `DifferentialOperator.zeroEquiv`, and `Algebra.FormallyEtale.surjectiveLift`, this module proves order collapse along formally unramified algebras and bijective extension of $m$-th order differential operators along formally étale algebras without finiteness or Noetherian hypotheses:

- compatible left module structures `DifferentialOperator.instModuleDifferentialOperators` on `differentialOperators R B M N m`, `DifferentialOperator.zeroLinearEquiv`, and the $A$-linear tower restriction map `DifferentialOperator.towerRestrict`;
- `DifferentialOperator.pointwiseDerivation`, collapse of positive orders `DifferentialOperator.differentialOperators_eq_zero_of_formallyUnramified`, the $B$-linear `DifferentialOperator.collapseEquiv`, and `DifferentialOperator.formallyUnramified_tfae`;
- `DifferentialOperator.towerRestrict_injective`, `Derivation.restrictOfFormallyEtaleEquiv`, and bijective jet-section extension `DifferentialOperator.extendOfFormallyEtale` / `DifferentialOperator.towerRestrictEquiv` along formally étale extensions;
- filtered endomorphism lifting `DifferentialOperator.liftEndOfFormallyEtale` / `DifferentialOperator.liftEndLinearMap` preserving identities, composition, and Lie brackets, plus `[Nontrivial]` higher-order ($m = 2$) positive and negative sharpness witnesses.

**Main declarations**

- `DifferentialOperator.smul_mem_of_smulCommClass`, `DifferentialOperator.instModuleDifferentialOperators`, `DifferentialOperator.zeroLinearEquiv`, `DifferentialOperator.comp_algebraMap_mem`, `DifferentialOperator.towerRestrict`.
- `DifferentialOperator.pointwiseDerivation`, `DifferentialOperator.differentialOperators_eq_zero_of_formallyUnramified`, `DifferentialOperator.collapseEquiv`, `DifferentialOperator.formallyUnramified_tfae`, `DifferentialOperator.formallyUnramified_iff_differentialOperators_one_kaehler_eq_zero`, `DifferentialOperator.formallyUnramified_iff_forall_differentialOperators_kaehler_eq_zero`.
- `DifferentialOperator.ext_of_formallyUnramified`, `DifferentialOperator.towerRestrict_injective`, `Derivation.restrictOfFormallyEtaleEquiv`, `DifferentialOperator.extendOfFormallyEtale`, `DifferentialOperator.towerRestrict_bijective`, `DifferentialOperator.towerRestrictEquiv`, `DifferentialOperator.existsUnique_mem_differentialOperators_algebraMap_eq`.
- `DifferentialOperator.liftEndOfFormallyEtale`, `DifferentialOperator.liftEndLinearMap`, `DifferentialOperator.liftEndOfFormallyEtale_id`, `DifferentialOperator.coe_liftEndOfFormallyEtale_comp`, `DifferentialOperator.coe_liftEndOfFormallyEtale_lie`.
- `DifferentialOperator.nontrivial_localizationAway_X_intPolynomial`, `DifferentialOperator.bijective_towerRestrictEquiv_two_localizationAway_X_intPolynomial`, `DifferentialOperator.liftEnd_secondDerivative_localizationAway_X_notMem_one`, `DifferentialOperator.differentialOperators_one_ne_zero_intPolynomial`, `DifferentialOperator.not_injective_towerRestrict_one_intPolynomial`, `DifferentialOperator.not_surjective_towerRestrict_one_ratPolynomial_aeval_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves collapse of relative differential operators to order zero for formally unramified algebras and composition/Lie-bracket compatibility of étale differential-operator lifting. (4 declarations; Grothendieck & Dieudonné 1967; Matsumura 1987)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Coutinho 1995](https://doi.org/10.1017/cbo9780511623653), *A Primer of Algebraic D-Modules*


### Sylvester Resultant Identities and Dedekind Discriminant Ramification

`PaperLib.RingTheory.Etale.Discriminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/Discriminant.lean) · 48 public theorems · 1 definitions · 658 lines

This module develops Sylvester resultant and polynomial discriminant criteria for separability, non-monic monogenic standard étaleness, formal unramifiedness, and Dedekind structure of subalgebras generated by roots of a polynomial over an arbitrary commutative base ring:

1. **Unit-Rescaling of Monogenic Quotients (`AdjoinRoot.equivMulCUnit`)**: Multiplying $g \in A[X]$ on the right by a constant unit $u \in A^\times$ preserves $(g)$ and induces an explicit $A$-algebra isomorphism $A[X]/(g) \simeq_A A[X]/(g \cdot u)$ transporting `Algebra.IsStandardEtale`, `Algebra.Etale`, `Algebra.FormallyUnramified`, and `Algebra.Unramified`.
2. **Sylvester Resultant-Discriminant Criterion and Non-Monic Monogenic Étaleness**: For $f \in R[X]$ with $0 < \deg f$, $f'(\beta)$ divides $\mathrm{Res}_{d, d-1}(f, f')$ at every root $\beta$ of $f$, and $\mathrm{Res}_{d, d-1}(f, f')$ maps to a unit in $A$ iff both $\ell(f)$ and $\mathrm{discr}(f)$ map to units in $A$. When $\ell(f)$ maps to a unit in $A$, unit discriminant in $A$ is equivalent to separability of $f_A \in A[X]$ and, via rescaling to `Polynomial.Monic.isStandardEtale_adjoinRoot`, to (standard) étaleness of `AdjoinRoot f_A`.
3. **Scalar-Tower Root Subalgebras and Dedekind Ramification**: In a scalar tower $R \to A \to L$ where $\ell(f)$ and $\mathrm{discr}(f)$ map to units in $A$, any root set $S \subseteq L$ of $f$ generates an integral, formally unramified $A$-subalgebra $A[S]$ preserving proper ideals under `[FaithfulSMul A L]`. For finite $S$, $A[S]$ is unramified and module-finite over $A$, maximal ideals extend to radical ideals, and over a Dedekind domain $A$ inside a domain $L$, $A[S]$ is a Dedekind domain and integrally closed.

**Main declarations**

- `AdjoinRoot.equivMulCUnit`, `AdjoinRoot.equivMulCUnit_mk`, `AdjoinRoot.equivMulCUnit_root`, `AdjoinRoot.isStandardEtale_mul_C_unit_iff`, `AdjoinRoot.etale_mul_C_unit_iff`: explicit $A$-algebra isomorphism $A[X]/(g) \simeq_A A[X]/(g \cdot u)$ and invariance of étale properties.
- `Polynomial.aeval_derivative_dvd_resultant`, `Polynomial.isUnit_algebraMap_resultant_deriv_iff`, `Polynomial.isUnit_algebraMap_resultant_deriv`: resultant divisibility and unit characterization.
- `Polynomial.separable_map_iff_isUnit_discr`, `Polynomial.separable_map_of_isUnit_leadingCoeff_of_isUnit_discr`, `Polynomial.isStandardEtale_adjoinRoot_map_of_isUnit_leadingCoeff_of_isUnit_discr`, `Polynomial.etale_adjoinRoot_map_of_isUnit_leadingCoeff_of_isUnit_discr`, `Polynomial.etale_adjoinRoot_map_iff_isUnit_discr`: non-monic separability and monogenic (standard) étaleness criteria over $A$.
- `Polynomial.isIntegral_of_aeval_eq_zero_of_isUnit_leadingCoeff`, `Polynomial.isUnit_aeval_derivative_of_aeval_eq_zero`: integrality and unit derivative at roots.
- `Polynomial.formallyUnramified_adjoin_of_forall_aeval_eq_zero`, `Polynomial.unramified_adjoin_of_finite_of_forall_aeval_eq_zero`, `Polynomial.moduleFinite_adjoin_of_finite_of_forall_aeval_eq_zero`, `Polynomial.isRadical_map_adjoin_of_finite_of_forall_aeval_eq_zero`, `Polynomial.isDedekindDomain_adjoin_of_finite_of_forall_aeval_eq_zero`, `Polynomial.isIntegrallyClosed_adjoin_finset_of_forall_aeval_eq_zero`: unramified and Dedekind properties of $A[S]$.
- `Polynomial.discr_two_mul_X_sq_sub_one`, `Polynomial.etale_adjoinRoot_two_mul_X_sq_sub_one_away_two`, `Polynomial.not_etale_adjoinRoot_three_mul_X_sq_sub_two_away_three`: non-monic witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Sylvester resultant-derivative divisibility and establishes that AdjoinRoot f is étale over R for unit-leading-coefficient polynomials iff Disc(f) is a unit in R. (4 declarations; Raynaud 1970; Neukirch 1999; Lang 2002)

**Sources**: [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Frobenius Twists, Iterated Relative Frobenius, and the Grothendieck–Radu–André Criterion

`PaperLib.RingTheory.Etale.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/Frobenius.lean) · 86 public theorems · 17 definitions · 988 lines

For a commutative semiring `R` of exponential characteristic `p`, `n : ℕ`, and a commutative `R`-algebra `S`, base-changing `S` along `iterateFrobenius R p n` yields the `n`-th Frobenius twist `Algebra.FrobeniusTwist R p n S` (`S^{(p^n)} := R ⊗_{R_{[p^n]}} S`), the iterated relative Frobenius `Algebra.iterRelFrobenius R p n S : FrobeniusTwist R p n S →ₐ[R] S` (`r ⊗ s ↦ r • s ^ p ^ n`, with `n = 1` giving `Algebra.relFrobenius R p S`), and the right companion map `Algebra.frobeniusTwistRightHom R p n S` (`s ↦ 1 ⊗ s`). We prove functoriality, degenerate equivalences at `n = 0` and `p = 1`, `iterateFrobenius` intertwining, the Zariski homeomorphism `Algebra.iterRelFrobeniusPrimeHomeomorph`, derivation vanishing in prime characteristic, the Grothendieck–Radu–André isomorphism for étale algebras and localizations, the Radu–André `List.TFAE` criterion, and `[Nontrivial]` sharpness witnesses over `ZMod 2`.

**Main declarations**

- `Algebra.FrobeniusRing`, `Algebra.toFrobeniusRing`, `Algebra.ofFrobeniusRing`, `Algebra.FrobeniusTwist`, `Algebra.FrobeniusTwist.tmul`, `Algebra.FrobeniusTwist.liftAddHom`: diamond-free base copy `R_{[p^n]}` and `n`-th Frobenius twist `R ⊗[FrobeniusRing R p n] S`.
- `Algebra.iterRelFrobenius`, `Algebra.relFrobenius`, `Algebra.frobeniusTwistRightHom`, `Algebra.FrobeniusTwist.map`, `Algebra.FrobeniusTwist.congr`, `Algebra.frobeniusTwistZeroEquiv`, `Algebra.frobeniusTwistOneCharEquiv`, `Algebra.iterRelFrobeniusPrimeHomeomorph`: relative Frobenii, functoriality, degenerate equivalences, and Zariski homeomorphism on `PrimeSpectrum`.
- `Algebra.derivation_apply_iterRelFrobenius_eq_zero`, `Algebra.formallyUnramified_of_iterRelFrobenius_surjective`, `Algebra.Etale.bijective_iterRelFrobenius`, `Algebra.Etale.iterRelFrobeniusEquiv`, `Algebra.Etale.relFrobeniusEquiv`, `IsLocalization.bijective_iterRelFrobenius`, `IsLocalization.iterRelFrobeniusEquiv`, `Algebra.tfae_etale_relFrobenius`: derivation vanishing, Grothendieck–Radu–André isomorphisms, and Radu–André `List.TFAE` criterion.
- `Algebra.bijective_relFrobenius_zmod_two_prod`, `Algebra.bijective_relFrobenius_localizationAway_X_zmod_two`, `Algebra.not_surjective_relFrobenius_polynomial_zmod_two`, `Algebra.not_injective_relFrobenius_dualNumber_zmod_two`, `Algebra.not_surjective_relFrobenius_dualNumber_zmod_two`: `[Nontrivial]` sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Demonstrates failure of relative Frobenius surjectivity on smooth polynomial rings and injectivity on ramified dual numbers in characteristic p. (4 declarations; Matsumura 1987; Grothendieck 2003)

**Sources**: [Grothendieck 2003](https://openalex.org/W103812594), *Revêtements étales et groupe fondamental, (SGA1) : séminaire de géométrie algébrique, du Bois Marie, 1960-61*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Galois Extensions of Rings, Permanence, Semilocal Normal Bases, and Resolvents

`PaperLib.RingTheory.Etale.GaloisNormalBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/GaloisNormalBasis.lean) · 35 public theorems · 10 definitions · 1,186 lines

This module develops Chase--Harrison--Rosenberg Galois theory for commutative rings on top of `TauCeti.Algebra.IsFiniteEtaleTorsor`, together with Mazur's resolvent criterion for normal basis generators:

1. **Torsor characterization and rank**: equivalence between `TauCeti.Algebra.IsFiniteEtaleTorsor` and the Chase--Harrison--Rosenberg conditions (`FaithfulSMul`, `Algebra.IsInvariant`, and bijectivity of `TauCeti.MulSemiringAction.tensorToPi`), with projectivity and rank `Nat.card G`.
2. **Normal basis generators and group-algebra evaluation**: `Algebra.IsNormalBasisGenerator`, its `Module.Basis`, base-change and equivariant transport lemmas, and the equivalences with bijectivity of `Algebra.groupAlgebraEval` and `Algebra.groupFunEval`.
3. **Subgroup and quotient permanence (Chase--Harrison--Rosenberg Theorem 2.2)**: `S` is a finite étale `H`-torsor over `FixedPoints.subalgebra R S H` for every subgroup `H ≤ G`, and `FixedPoints.subalgebra R S H` is a finite étale `(G ⧸ H)`-torsor over `R` when `H ⊴ G`.
4. **Semilocal normal basis theorem (Chase--Harrison--Rosenberg Theorem 4.2(c))**: every finite étale `G`-torsor over a semilocal commutative ring admits a normal basis generator.
5. **Resolvent criterion (Mazur 2001, Proposition 1)**: `x : S` is a normal basis generator of a finite étale `G`-torsor `S` over `R` if and only if `Algebra.resolvent G S x = ∑ g : G, MonoidAlgebra.single g⁻¹ (g • x)` is a unit in `MonoidAlgebra S G`.
6. **Non-vacuity and separation witnesses**: explicit witnesses on the trivial torsor `G → R` and on `R × R` / `ZMod 3 × ZMod 3` under the swap action of `Multiplicative (ZMod 2)`.

**Main declarations**

- `Algebra.isFiniteEtaleTorsor_iff_isInvariant_and_bijective_tensorToPi`, `Algebra.projective_of_isFiniteEtaleTorsor`, `Algebra.finrank_eq_card_of_isFiniteEtaleTorsor`, `Algebra.rank_eq_card_of_isFiniteEtaleTorsor`.
- `Algebra.IsNormalBasisGenerator`, `Algebra.IsNormalBasisGenerator.basis`, `Algebra.groupAlgebraEval`, `Algebra.isNormalBasisGenerator_iff_bijective_groupAlgebraEval`, `Algebra.groupFunEval`, `Algebra.isNormalBasisGenerator_iff_bijective_groupFunEval`.
- `Algebra.isFiniteEtaleTorsor_fixedPoints`, `Algebra.isFiniteEtaleTorsor_quotient_fixedPoints`.
- `Algebra.exists_normalBasis_of_field`, `Algebra.exists_normalBasis_of_finite_maximals`.
- `Algebra.resolvent`, `Algebra.coeff_resolvent`, `Algebra.isNormalBasisGenerator_iff_isUnit_resolvent`.
- `Algebra.isNormalBasisGenerator_pi_single_one`, `Algebra.prodSwapMulSemiringAction`, `Algebra.isFiniteEtaleTorsor_prodSwap`, `Algebra.isNormalBasisGenerator_zmod3_prod_one_zero`, `Algebra.not_isNormalBasisGenerator_zmod3_prod_one_two`.

**Literature-linked results**

- *theorem, exact match* — Proves the Chase-Harrison-Rosenberg characterization and projectivity of Galois ring extensions, existence of normal bases over semilocal rings, and the unit-resolvent criterion. (4 declarations; DeMeyer & Ingraham 1971; DeMeyer 1966)

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [DeMeyer 1966](https://doi.org/10.1215/ijm/1256055110), *Galois theory in separable algebras over commutative rings*; [Grothendieck 2003](https://openalex.org/W103812594), *Revêtements étales et groupe fondamental, (SGA1) : séminaire de géométrie algébrique, du Bois Marie, 1960-61*


### Higher Derivations on Étale Algebras and Monogenic Extensions

`PaperLib.RingTheory.Etale.HigherDerivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/HigherDerivation.lean) · 33 public theorems · 14 definitions · 1,384 lines

This module develops Taylor-series morphisms for Hasse--Schmidt higher derivations, idempotent annihilation, and unique extension and iterativity persistence along formally étale and separable monogenic extensions.

**Main declarations**

- `Algebra.HigherDerivation.taylorAlgHom`, `Algebra.HigherDerivation.ofPowerSeriesAlgHom`, `Algebra.HigherDerivation.comulSeriesAlgHom`, `Algebra.HigherDerivation.isIterative_ofPowerSeriesAlgHom_iff`
- `Algebra.HigherDerivation.IsNormalized.apply_eq_zero_of_isIdempotentElem`, `Algebra.HigherDerivation.IsNormalized.apply_isIdempotentElem_mul`, `Algebra.HigherDerivation.IsNormalized.apply_pow_char_pow_eq_zero`, `Algebra.HigherDerivation.IsTruncatedIterative`, `Algebra.HigherDerivation.IsIterative.isTruncatedIterative_prime_pow`
- `Algebra.HigherDerivation.intertwine_of_formallyUnramified`, `Algebra.HigherDerivation.eq_of_formallyUnramified`, `Algebra.HigherDerivation.extendOfFormallyEtale`, `Algebra.HigherDerivation.extendOfFormallyEtale_algebraMap`, `Algebra.HigherDerivation.eq_extendOfFormallyEtale`, `Algebra.HigherDerivation.IsIterative.extendOfFormallyEtale`
- `Algebra.HigherDerivation.extendAdjoinRoot`, `Algebra.HigherDerivation.extendAdjoinRoot_succ_root`, `Algebra.HigherDerivation.eq_extendAdjoinRoot`, `Algebra.HigherDerivation.IsIterative.extendAdjoinRoot`

**Literature-linked results**

- *theorem, exact match* — Proves the bijection between Hasse-Schmidt higher derivations and formal power-series homomorphisms and persistence of iterativity under unique extension to formally étale algebras (Matsumura, Theorem 27.2). (4 declarations; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*


### Infinitesimal Lifting, Adic Completions, Retracts, and Nilpotent Invariance

`PaperLib.RingTheory.Etale.Infinitesimal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/Infinitesimal.lean) · 74 public theorems · 9 definitions · 796 lines

Let $R$ be a commutative ring. This module extends unique infinitesimal lifting for formally unramified and formally étale $R$-algebras (`Algebra.FormallyUnramified`, `Algebra.FormallyEtale`) from square-zero ideals to arbitrary nilpotent ideals, surjective $R$-algebra homomorphisms with nilpotent kernels, $I$-adic completions (`AdicCompletion`), and $I$-adically Hausdorff or complete targets (`IsHausdorff`, `IsAdicComplete`). It further proves permanence of formal unramifiedness, formal étaleness, finite type, finite presentation, unramifiedness, smoothness, and étaleness under $R$-algebra retracts, establishes Henselianity of locally nilpotent ideals (`I ≤ nilradical R`) without Noetherian or bounded-exponent assumptions, deduces Grothendieck's topological invariance of `CommAlgCat.FiniteEtale` modulo locally nilpotent ideals, and exhibits concrete `[Nontrivial]` higher-order lifting and class-separation witnesses.

**Main declarations**

- **Nilpotent thickenings**: `Algebra.FormallyEtale.comp_bijective_of_isNilpotent`, `Algebra.FormallyEtale.lift`, `Algebra.FormallyEtale.lift_def`, `Algebra.FormallyEtale.lift_unique`, `Algebra.FormallyEtale.eq_lift_iff`, `Algebra.FormallyEtale.quotientLiftEquiv`, `Algebra.FormallyEtale.quotientLiftEquiv_def`, `Algebra.FormallyEtale.lift_comp_algHom`, `Algebra.FormallyEtale.algHom_comp_lift`, `Algebra.FormallyEtale.comp_bijective_of_surjective_of_isNilpotent`, `Algebra.FormallyEtale.surjectiveLift`, `Algebra.FormallyEtale.surjectiveLift_def`, `Algebra.FormallyEtale.surjectiveLift_unique`, `Algebra.FormallyEtale.eq_surjectiveLift_iff`, `Algebra.FormallyEtale.surjectiveLiftEquiv`, `Algebra.FormallyEtale.surjectiveLiftEquiv_def`, `Algebra.FormallyEtale.iff_comp_bijective_of_isNilpotent`.
- **Adic completions and Hausdorff targets**: `Algebra.FormallyUnramified.adicCompletionEvalOneₐ_comp_injective`, `Algebra.FormallyUnramified.ext_adicCompletion`, `Algebra.FormallyUnramified.mkₐ_comp_injective_of_isHausdorff`, `Algebra.FormallyUnramified.ext_of_isHausdorff`, `Algebra.FormallyEtale.adicCompletionEvalOneₐ_comp_bijective`, `Algebra.FormallyEtale.adicCompletionLift`, `Algebra.FormallyEtale.adicCompletionLift_def`, `Algebra.FormallyEtale.adicCompletionLift_unique`, `Algebra.FormallyEtale.eq_adicCompletionLift_iff`, `Algebra.FormallyEtale.adicCompletionLiftEquiv`, `Algebra.FormallyEtale.adicCompletionLiftEquiv_def`, `Algebra.FormallyEtale.mkₐ_comp_bijective_of_isAdicComplete`, `Algebra.FormallyEtale.isAdicCompleteLift`, `Algebra.FormallyEtale.isAdicCompleteLift_def`, `Algebra.FormallyEtale.isAdicCompleteLift_unique`, `Algebra.FormallyEtale.eq_isAdicCompleteLift_iff`, `Algebra.FormallyEtale.isAdicCompleteLiftEquiv`, `Algebra.FormallyEtale.isAdicCompleteLiftEquiv_def`, `Algebra.FormallyEtale.kerProjSection`, `Algebra.FormallyEtale.kerProjSection_def`, `Algebra.FormallyEtale.kerProjSection_unique`, `Algebra.FormallyEtale.eq_kerProjSection_iff`, `Algebra.FormallyEtale.existsUnique_kerProj_comp_eq_id`.
- **Retract permanence**: `Algebra.FormallyUnramified.of_retract`, `Algebra.FormallyEtale.of_retract`, `Algebra.FiniteType.ker_fg_of_retract`, `Algebra.FiniteType.of_retract`, `Algebra.FinitePresentation.of_retract`, `Algebra.Unramified.of_retract`, `Algebra.Smooth.of_retract`, `Algebra.Etale.of_retract`.
- **Locally nilpotent Henselianity and `CommAlgCat.FiniteEtale` invariance**: `Ideal.henselianRing_nilradical`, `Ideal.henselianRing_of_le_nilradical`, `Ideal.henselianRing_of_forall_isNilpotent`, `CommAlgCat.FiniteEtale.isEquivalence_baseChange_quotient_of_le_nilradical`, `CommAlgCat.FiniteEtale.isEquivalence_baseChange_quotient_of_forall_isNilpotent`, `CommAlgCat.FiniteEtale.isEquivalence_baseChange_quotient_nilradical`, `CommAlgCat.FiniteEtale.isEquivalence_baseChange_of_surjective_of_ker_le_nilradical`.
- **Non-vacuity and sharpness witnesses**: `Algebra.FormallyEtale.zmodEight_span_two_pow_two_ne_bot`, `Algebra.FormallyEtale.zmodEight_span_two_pow_three_eq_bot`, `Algebra.FormallyEtale.nontrivial_quotient_zmodEight_span_two`, `Algebra.FormallyEtale.existsUnique_lift_localizationAway_three_zmodEight`, `Algebra.FormallyEtale.formallySmooth_and_not_formallyEtale_polynomial_rat`, `Algebra.FormallyEtale.nontrivial_quotient_polynomial_span_X_rat`, `Algebra.FormallyEtale.formallyUnramified_and_not_formallyEtale_quotient_span_X_rat`, `Algebra.FormallyEtale.formallyUnramified_and_not_formallyEtale_rat_of_aeval_zero`.

**Literature-linked results**

- *theorem, exact match* — Proves unique lifting across nilpotent thickenings and Grothendieck's topological invariance equivalence FinEt(R) ≌ FinEt(S) for surjective morphisms with nilpotent kernel. (3 declarations; Grothendieck & Dieudonné 1967; Grothendieck 2003)

**Sources**: [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique. IV: Étude locale des schémas et des morphismes de schémas (Quatrième partie)*; [Grothendieck 2003](https://openalex.org/W103812594), *Revêtements étales et groupe fondamental, (SGA1) : séminaire de géométrie algébrique, du Bois Marie, 1960-61*; [Raynaud 1970](https://doi.org/10.1007/bfb0069571), *Anneaux locaux henséliens*


### Unramified Prime Valuation Non-Power and Non-Square Criteria

`PaperLib.RingTheory.Etale.PrimeValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/PrimeValuation.lean) · 22 public theorems · 0 definitions · 571 lines

This module assembles the Dedekind discriminant ramification theory of `PaperLib.RingTheory.Etale.Discriminant` and the integrally closed power-descent and radical principal ideal criteria of `PaperLib.RingTheory.IntegralClosure.SquareDescent` to establish characteristic-free unramified prime non-power theorems over Dedekind domains and $p$-adic valuation non-square theorems over $\mathbb{Q}$:

1. **Unramified Prime Element Non-Power Criterion over Dedekind Domains**: In any scalar tower $D \to K \to L$ where $D$ is a Dedekind domain with fraction field $K$ and $L / K$ is a field extension, if $f \in D[X]$ satisfies $0 < \deg f$ and $\pi \in D$ is a prime element dividing neither $\ell(f)$ nor $\mathrm{discr}(f)$, localizing $D$ at $\mathfrak{p} = (\pi)$ inside $K$ produces a local Dedekind subalgebra $A = D_{\mathfrak{p}} \subseteq K$ over which $\ell(f)$ and $\mathrm{discr}(f)$ become units while $(\pi) A[S]$ remains proper and radical. Consequently, for every integer $n \ge 2$, every $k \in \mathbb{N}$, and every $m \in D$ with $\pi \nmid m$, the image of $\pi^{n k + 1} m$ is not an $n$-th power in $K[S]$ for finite root sets $S \subseteq L$, nor in any intermediate field $E \le K(S)$ for arbitrary root sets $S \subseteq L$.
2. **Unramified Prime Valuation Non-Square Theorem over $\mathbb{Q}$ and Sharpness Witnesses**: Every integer $c \in \mathbb{Z}$ with odd $p$-adic valuation $v_p(c)$ factors as $c = p^{2 k + 1} m$ with $p \nmid m$, so at any prime $p$ dividing neither $\ell(f)$ nor $\mathrm{discr}(f)$ for $f \in \mathbb{Z}[X]$ ($0 < \deg f$), $c$ is not a square in $\mathbb{Q}[S]$ (for finite $S$) or in any intermediate field $E \le \mathbb{Q}(S)$ (for arbitrary $S$). For $f(X) = X^2 + 1$ with $\mathrm{discr}(f) = -4$, the unramified prime $3$ is neither a square nor a cube in $\mathbb{Q}(i) \subseteq \mathbb{C}$; conversely, for $g(X) = X^2 - 2$ with $\mathrm{discr}(g) = 8$, the ramified prime $2$ divides $\mathrm{discr}(g)$ and becomes a square in the field extension $\mathbb{Q}[X] / (X^2 - 2)$.

**Main results**

- `PaperLib.Polynomial.not_exists_pow_eq_prime_pow_mul_adjoin_of_finite_of_not_dvd_discr`, `PaperLib.Polynomial.not_exists_pow_eq_prime_pow_mul_adjoin_finset_of_not_dvd_discr`, `PaperLib.Polynomial.not_isSquare_prime_mul_adjoin_finset_of_not_dvd_discr_of_isDedekindDomain`, `PaperLib.Polynomial.not_isSquare_prime_pow_odd_mul_adjoin_finset_of_not_dvd_discr`: non-$n$-th-power and non-square criteria in finite root subalgebras $K[S]$ over a Dedekind domain $D$.
- `PaperLib.Polynomial.not_exists_pow_eq_prime_pow_mul_of_not_dvd_discr`, `PaperLib.Polynomial.not_exists_pow_eq_prime_pow_mul_intermediateFieldAdjoin_of_not_dvd_discr`, `PaperLib.Polynomial.not_isSquare_prime_pow_odd_mul_of_not_dvd_discr`, `PaperLib.Polynomial.not_isSquare_prime_pow_odd_mul_intermediateFieldAdjoin_of_not_dvd_discr`: non-$n$-th-power and non-square criteria in intermediate fields $E \le K(S)$ for arbitrary root sets $S \subseteq L$ over a Dedekind domain $D$.
- `PaperLib.Int.exists_eq_pow_odd_mul_of_odd_padicValInt`: odd $p$-adic valuation factorization $c = p^{2 k + 1} m$ with $p \nmid m$.
- `PaperLib.Polynomial.not_isSquare_prime_mul_adjoin_finset_of_not_dvd_discr`, `PaperLib.Polynomial.not_isSquare_intCast_adjoin_finset_of_odd_padicValInt_of_not_dvd_discr`, `PaperLib.Polynomial.not_isSquare_intCast_intermediateFieldAdjoin_finset_of_odd_padicValInt`, `PaperLib.Polynomial.not_isSquare_intCast_of_odd_padicValInt_of_not_dvd_discr`, and in `PaperLib.Polynomial`, `not_isSquare_intCast_intermediateFieldAdjoin_of_odd_padicValInt_of_not_dvd_discr`: unramified prime valuation non-square criteria over $\mathbb{Q}$.
- `PaperLib.Polynomial.discr_X_sq_add_one`, `PaperLib.Polynomial.not_isSquare_three_gaussianRat`, `PaperLib.Polynomial.not_exists_cube_eq_three_gaussianRat`, `PaperLib.Polynomial.discr_X_sq_sub_two`, `PaperLib.Polynomial.irreducible_X_sq_sub_two_rat`, `PaperLib.Polynomial.isSquare_two_adjoinRoot_X_sq_sub_two`, `PaperLib.Polynomial.dvd_discr_and_isSquare_two_adjoinRoot_X_sq_sub_two`, `PaperLib.Polynomial.exists_field_isSquare_two_of_ramified_X_sq_sub_two`: Gaussian rational non-square and non-cube evaluations at $p = 3$ and ramified prime sharpness for $X^2 - 2$ at $p = 2$.

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A classical introduction to modern number theory*


### Commutative Separable Algebras, Separability Idempotents, and the Trace--Casimir Formula

`PaperLib.RingTheory.Etale.Separable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/Separable.lean) · 69 public theorems · 11 definitions · 988 lines

Auslander--Goldman separable algebras and separability idempotents over commutative semirings and rings, Villamayor--Zelinsky automatic module-finiteness, the five-way finite projective étale equivalence, the characteristic-free trace-dual Casimir formula, and sharpness witnesses.

**Main declarations**

- `Algebra.IsSeparabilityIdempotent`, `Algebra.IsSeparableAlgebra`, `Algebra.separabilityIdempotent`
- `Algebra.IsSeparabilityIdempotent.eq`, `Algebra.lmulLinear`, `Algebra.lmulSection`
- `Algebra.tfae_isSeparableAlgebra`, `Algebra.isSeparableAlgebra_iff_formallyUnramified`
- `Algebra.IsSeparableAlgebra.finite_of_projective`, `Algebra.tfae_etale_of_finite_of_projective`, `Algebra.isSymmetricFrobeniusFunctional_projectiveTrace`, `Algebra.projectiveTraceDualEquiv`
- `Module.Basis.etaleTraceDualBasis`, `Module.Basis.etaleCasimir`, `Module.Basis.sum_mul_etaleTraceDualBasis`, `Module.Basis.isSeparabilityIdempotent_etaleCasimir`
- `Algebra.isSeparableAlgebra_int_rat_and_not_finiteType`, `GaussianInt.not_etale_int`, `Algebra.not_isSeparableAlgebra_rat_polynomial`

**Literature-linked results**

- *theorem, exact match* — Proves uniqueness of the commutative separability idempotent, the trace-Casimir identity identifying ∑ b_i ⊗ b_i^* with the separability idempotent, and non-finiteness of ℚ over ℤ despite separability. (3 declarations; Auslander & Goldman 1960; DeMeyer & Ingraham 1971)

**Sources**: [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Auslander & Goldman 1960](https://doi.org/10.1090/s0002-9947-1960-0121392-6), *The Brauer Group of a Commutative Ring*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


### Separable, Quasi-Separable, Weakly Separable, and Weakly Quasi-Separable Ring Extensions

`PaperLib.RingTheory.Etale.SeparableExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/SeparableExtension.lean) · 109 public theorems · 24 definitions · 1,389 lines

Foundational theory of separable noncommutative ring extensions `ι : B →+* A` (Hirata--Sugano), quasi-separable, weakly separable, and weakly quasi-separable extensions (Hamaguchi--Nakajima), Elliger's derivation characterization of separability, the commutative bridge to `Algebra.IsSeparableAlgebra` and `Derivation`, Yamanaka's Casimir non-zero-divisor criterion, group-ring extensions `B[G]`, and separation witnesses.

**Main declarations**

- `PaperLib.RingExtension.centralizerSubring`, `PaperLib.RingExtension.BimoduleDerivation`, `PaperLib.RingExtension.BDerivation`, `PaperLib.RingExtension.bDerivationEquivBimodule`
- `PaperLib.RingExtension.LeftScalar`, `PaperLib.RingExtension.ExtTensor`, `PaperLib.RingExtension.extMul`, `PaperLib.RingExtension.IsSeparabilityElement`, `PaperLib.RingExtension.IsSeparable`, `PaperLib.RingExtension.IsQuasiSeparable`, `PaperLib.RingExtension.IsWeaklySeparable`, `PaperLib.RingExtension.IsWeaklyQuasiSeparable`
- `PaperLib.RingExtension.isSeparable_iff_forall_bimoduleDerivation_isInner`, `PaperLib.RingExtension.IsSeparable.isWeaklySeparable`, `PaperLib.RingExtension.IsQuasiSeparable.isWeaklyQuasiSeparable`
- `PaperLib.RingExtension.bDerivationEquivDerivation`, `PaperLib.RingExtension.extTensorEquivTensorProduct`, `PaperLib.RingExtension.isSeparable_algebraMap_iff`, `PaperLib.RingExtension.isWeaklySeparable_algebraMap_iff`, `PaperLib.RingExtension.isWeaklyQuasiSeparable_algebraMap_iff`, `PaperLib.RingExtension.isWeaklySeparable_iff_isWeaklyQuasiSeparable`, `PaperLib.RingExtension.isWeaklySeparable_of_casimir_nonZeroDivisor`
- `PaperLib.RingExtension.isSeparable_monoidAlgebra_of_isUnit_card`, `PaperLib.RingExtension.centralizerSubring_monoidAlgebra_eq_center`, `PaperLib.RingExtension.bDerivation_eq_zero_of_monoidAlgebra_mem_nonZeroDivisors`, `PaperLib.RingExtension.isWeaklySeparable_monoidAlgebra_of_mem_nonZeroDivisors`, `PaperLib.RingExtension.natCast_mem_nonZeroDivisors_monoidAlgebra_of_mem`, `PaperLib.RingExtension.isWeaklySeparable_monoidAlgebra_int_zmodTwo`, `PaperLib.RingExtension.not_isSeparable_monoidAlgebra_int_zmodTwo`, `PaperLib.RingExtension.not_isWeaklySeparable_polynomial_int`

**Sources**: [Hirata & Sugano 1966](https://doi.org/10.2969/jmsj/01840360), *On semisimple extensions and separable extensions over non commutative rings*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*; [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*


### Separable Roots, Infinitesimal Rigidity, and Monogenic Unramified Algebras

`PaperLib.RingTheory.Etale.SeparableRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/SeparableRoot.lean) · 46 public theorems · 2 definitions · 651 lines

This module develops separable roots `PaperLib.Polynomial.IsSeparableRoot`, separable generating sets `PaperLib.Algebra.IsSeparableGeneratingSet`, multiplicative factor decompositions, second-order Taylor remainders, nilpotent infinitesimal rigidity, the non-monic five-way unramified equivalence for monogenic quotients `AdjoinRoot f`, and multi-generator subalgebra unramifiedness.

**Main definitions**

- `PaperLib.Polynomial.IsSeparableRoot`: predicate asserting that `aeval β f = 0` and `aeval β f.derivative` is a unit in `B`.
- `PaperLib.Algebra.IsSeparableGeneratingSet`: predicate asserting that every generator in `S : Set L` is a separable root of some polynomial in `R[X]` intrinsically inside `Algebra.adjoin R S`.

**Main results**

- `PaperLib.Polynomial.IsSeparableRoot.map_algHom`, `PaperLib.Polynomial.isSeparableRoot_algEquiv_iff`, `PaperLib.Polynomial.isSeparableRoot_map_algebraMap_iff`, `PaperLib.Polynomial.IsSeparableRoot.of_subalgebra_le`: functoriality and base change of separable roots.
- `PaperLib.Algebra.isSeparableGeneratingSet_empty`, `PaperLib.Algebra.isSeparableGeneratingSet_singleton_algebraMap`, `PaperLib.Algebra.isSeparableGeneratingSet_of_subset_range_algebraMap`, `PaperLib.Algebra.IsSeparableGeneratingSet.union`, `PaperLib.Algebra.isSeparableGeneratingSet_iUnion`, `PaperLib.Algebra.IsSeparableGeneratingSet.image_algEquiv`, `PaperLib.Algebra.isSeparableGeneratingSet_image_algEquiv_iff`: closure and invariance of separable generating sets.
- `PaperLib.Polynomial.isSeparableRoot_mul_iff_of_aeval_eq_zero`, `PaperLib.Polynomial.IsSeparableRoot.of_dvd`: factor decompositions and divisor descent.
- `PaperLib.Polynomial.exists_aeval_add_eq_add_mul_add_mul_sq`, `PaperLib.Polynomial.IsSeparableRoot.eq_of_aeval_eq_zero_of_isNilpotent_sub`, `PaperLib.Polynomial.IsSeparableRoot.eq_of_aeval_eq_zero_of_sq_sub_eq_zero`: second-order Taylor remainder and nilpotent infinitesimal rigidity.
- `PaperLib.AdjoinRoot.isSeparableRoot_root_iff`, `PaperLib.AdjoinRoot.formallyUnramified_iff`, `PaperLib.AdjoinRoot.unramified_iff`, `PaperLib.Polynomial.formallyUnramified_adjoinRoot_iff_separable`, `PaperLib.Polynomial.unramified_adjoinRoot_iff_separable`, `PaperLib.Polynomial.adjoinRoot_unramified_tfae`: non-monic five-way unramified equivalence for monogenic quotients `AdjoinRoot f`.
- `PaperLib.Algebra.IsSeparableGeneratingSet.formallyUnramified_adjoin`, `PaperLib.Algebra.IsSeparableGeneratingSet.unramified_adjoin_of_finite`, `PaperLib.Polynomial.Separable.formallyUnramified_adjoin_of_forall_aeval_eq_zero`, `PaperLib.Polynomial.Separable.unramified_adjoin_of_finite_of_forall_aeval_eq_zero`: multi-generator unramifiedness of adjoined subalgebras.
- `PaperLib.AdjoinRoot.unramified_X_sq_sub_X_int`, `PaperLib.Algebra.isSeparableGeneratingSet_prod_int`, `PaperLib.AdjoinRoot.not_formallyUnramified_X_sq_int`, `PaperLib.AdjoinRoot.not_formallyUnramified_X_sq_add_one_int`, `PaperLib.Polynomial.not_isSeparableRoot_X_sq_zero_int`, `PaperLib.Algebra.not_isSeparableGeneratingSet_dualNumber_eps_int`: separating witnesses over `ℤ`.

**Sources**: [Iversen 2006](https://doi.org/10.1007/bfb0060790), *Generic Local Structure of the Morphisms in Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Coordinate-Fiber Decompositions and Geometric Splitting of Weil Restrictions

`PaperLib.RingTheory.Etale.WeilRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Etale/WeilRestriction.lean) · 31 public theorems · 22 definitions · 1,190 lines

This module establishes coordinate-fiber decompositions of Weil restrictions along split finite algebras `e : B ≃ₐ[A] (ι → A)` and coordinate-algebra geometric splitting over separably closed fields `Ω / K`, proved unconditionally under standard Lean axioms:

- Coordinate fibers `PaperLib.WeilRestriction.SplitFiber e C i := C ⧸ splitFiberIdeal e C i`, finite presentation over `A`, `B`-algebra product decomposition `C ≃ₐ[B] ∀ i : ι, PaperLib.WeilRestriction.SplitFiber e C i` (`PaperLib.WeilRestriction.splitFiberPiAlgEquiv`), and functorial `A`-algebra isomorphism `WeilRestriction A B C ≃ₐ[A] ⨂[A] i : ι, PaperLib.WeilRestriction.SplitFiber e C i`.
- For finite étale `B / K` and separably closed `Ω / K`, coordinate-algebra geometric splitting `Ω ⊗[K] WeilRestriction K B (B ⊗[K] D) ≃ₐ[Ω] ⨂[Ω] (_ : B →ₐ[K] Ω), (Ω ⊗[K] D)` and `Ω ⊗[K] WeilRestriction K B C ≃ₐ[Ω] ⨂[Ω] (τ : B →ₐ[K] Ω), GeometricConjugateFiber K B C Ω τ`, identifying `PaperLib.WeilRestriction.geometricConjugateIdeal K B C Ω τ` with the extended kernel of `ω ⊗ₜ b ↦ ω * τ b` and upgrading `TauCeti.Algebra.WeilRestriction.splittingEquiv` from `Ω`-points to `Ω`-algebras.

**Main definitions**

- `PaperLib.WeilRestriction.splitFiberIdeal`, `PaperLib.WeilRestriction.SplitFiber`, `PaperLib.WeilRestriction.splitFiberPiAlgEquiv`, `PaperLib.WeilRestriction.splitFiberMap`, `PaperLib.WeilRestriction.splitFiberHomEquiv`, `PaperLib.WeilRestriction.splitBaseAlgEquiv`: coordinate fiber ideals, coordinate fiber algebras, `B`-algebra product decomposition, and split-base tensor isomorphism for Weil restrictions.
- `PaperLib.WeilRestriction.geometricConjugateIdeal`, `PaperLib.WeilRestriction.GeometricConjugateFiber`, `PaperLib.WeilRestriction.geometricConjugateFiberHomEquiv`, `PaperLib.WeilRestriction.geometricSplittingTensorAlgEquiv`, `PaperLib.WeilRestriction.geometricSplittingAlgEquiv`: geometric conjugate ideals and fibers over `Ω`, scalar-extension splitting, and general coordinate-algebra geometric splitting over separably closed fields.

**Main results**

- `PaperLib.WeilRestriction.splitFiberIdeal_def`, `PaperLib.WeilRestriction.splitFiberIdeal_eq_span`, `PaperLib.WeilRestriction.fg_splitFiberIdeal`, `PaperLib.WeilRestriction.splitFiberPiAlgEquiv_apply`, `PaperLib.WeilRestriction.splitFiberPiAlgEquiv_symm_single`, `PaperLib.WeilRestriction.splitFiberMap_mk`, `PaperLib.WeilRestriction.smul_splitFiber_eq`, `PaperLib.WeilRestriction.instFinitePresentationSplitFiber`, `PaperLib.WeilRestriction.finitePresentation_splitFiber`, `PaperLib.WeilRestriction.splitFiberHomEquiv_apply`, `PaperLib.WeilRestriction.splitFiberHomEquiv_symm_mk`: principal-ideal generation, finite presentation, scalar action, and `T`-point formulas for coordinate fibers.
- `PaperLib.WeilRestriction.splitBaseAlgEquiv_symm_def`, `PaperLib.WeilRestriction.productMap_homEquiv_comp_splitBaseAlgEquiv`, `PaperLib.WeilRestriction.splitBaseAlgEquiv_symm_singleAlgHom`, `PaperLib.WeilRestriction.splitBaseAlgEquiv_symm_singleAlgHom_mk`, `PaperLib.WeilRestriction.splitBaseAlgEquiv_naturality`: inverse, `T`-point, single-factor, and naturality formulas for `PaperLib.WeilRestriction.splitBaseAlgEquiv`.
- `PaperLib.WeilRestriction.productMap_tensorHomEquiv_comp_geometricSplittingTensorAlgEquiv`, `PaperLib.WeilRestriction.geometricSplittingTensorAlgEquiv_symm_singleAlgHom`, `PaperLib.WeilRestriction.geometricConjugateIdeal_def`, `PaperLib.WeilRestriction.geometricConjugateIdeal_eq_map_ker`, `PaperLib.WeilRestriction.geometricConjugateFiberHomEquiv_apply`, `PaperLib.WeilRestriction.geometricConjugateFiberHomEquiv_symm_mk_tmul`, `PaperLib.WeilRestriction.productMap_homEquiv_comp_geometricSplittingAlgEquiv`, `PaperLib.WeilRestriction.splittingEquiv_comp_geometricSplittingAlgEquiv`, `PaperLib.WeilRestriction.geometricSplittingAlgEquiv_symm_singleAlgHom_mk`, `PaperLib.WeilRestriction.geometricSplittingAlgEquiv_symm_singleAlgHom`: `T`-point, inverse single-factor, kernel-extension, and `Ω`-point recovery identities for geometric splitting.
- `PaperLib.WeilRestriction.nontrivial_splitFiber_fin_two_polynomial_int`, `PaperLib.WeilRestriction.splitFiberIdeal_fin_two_polynomial_int_ne_bot`, `PaperLib.WeilRestriction.splitFiberIdeal_fin_two_polynomial_int_ne_top`, `PaperLib.WeilRestriction.splitFiberIdeal_fin_two_polynomial_int_zero_ne_one`, `PaperLib.WeilRestriction.nontrivial_geometricConjugateFiber_fin_two_polynomial_rat`, `PaperLib.WeilRestriction.geometricConjugateIdeal_fin_two_polynomial_rat_zero_ne_one`: `[Nontrivial]` and ideal distinctness/properness witnesses over `ℤ` and `ℚ` / `AlgebraicClosure ℚ`.

**Literature-linked results**

- *theorem, exact match* — Proves finite presentation of coordinate fibers and naturality of the split-base and geometric-splitting decompositions of Weil restrictions. (3 declarations; Bosch, Lütkebohmert & Raynaud 1990)

**Sources**: [Bosch, Lütkebohmert & Raynaud 1990](https://doi.org/10.1007/978-3-642-51438-8), *Néron Models*; [DeMeyer & Ingraham 1971](https://doi.org/10.1007/bfb0061226), *Separable Algebras Over Commutative Rings*


