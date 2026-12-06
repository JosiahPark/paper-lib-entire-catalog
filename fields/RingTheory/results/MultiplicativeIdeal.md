# Multiplicative Ideal

Area `PaperLib.RingTheory.MultiplicativeIdeal` of DeepMind's PaperLib: 10 modules, 411 public theorems, 54 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CompleteIntegralClosure` | 30 | Complete Integral Closure, Krull's $v$-Group Theorem, and Archimedean Valuation Domains |
| `DedekindMertens` | 53 | Content Ideal Calculus and Coquand's Constructive Dedekind–Mertens Theorem |
| `DivisorialDomain` | 14 | Divisorial Domains, Uppers to Zero, and UMt-Domains |
| `FiniteConductor` | 14 | Finite Conductor Domains: Ideal-Theoretic Characterizations, Permanence, and Witnesses |
| `Jensen` | 31 | Jensen's Ideal-Lattice Calculus, Gauss–Tsang Content Multiplicativity, and the $t$-Operation |
| `KrullType` | 44 | Rings of Krull Type, Thin Defining Families, and $c$-Ideals |
| `MoriHDomain` | 21 | Mori Domains, H-Domains, $v$-Domains, and DW-Domains |
| `Prufer` | 31 | Prüfer Domains: Ideal Invertibility, Valuation Stalks, Semihereditarity, and Overring Permanence |
| `PruferRing` | 63 | Prüfer Rings, Arithmetical Rings, Finite Conductor Rings, and the Bazzoni–Glaz Conjecture |
| `StarOperation` | 110 | Star Operations, Divisorial Closure, and Star-Invertibility on Fractional Ideals |

### Complete Integral Closure, Krull's $v$-Group Theorem, and Archimedean Valuation Domains

`PaperLib.RingTheory.MultiplicativeIdeal.CompleteIntegralClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/CompleteIntegralClosure.lean) · 30 public theorems · 1 definitions · 901 lines

This module develops the theory of completely integrally closed rings and domains in multiplicative ideal theory, connecting almost integrality (`IsAlmostIntegral`, `completeIntegralClosure`) to divisorial ($v$-) ideal arithmetic, polynomial and overring permanence, and Krull's archimedean valuation theorem:

1. **Completely integrally closed rings (`IsCompletelyIntegrallyClosed`)**: a commutative ring $R$ is completely integrally closed if `completeIntegralClosure R (FractionRing R) = ⊥`, equivalently if every element of any fraction ring $K$ of $R$ that is almost integral over $R$ belongs to the image of `algebraMap R K`.
2. **Ring-theoretic hierarchy and permanence**: every completely integrally closed ring is integrally closed (`IsCompletelyIntegrallyClosed.toIsIntegrallyClosed`), the property is invariant under ring equivalences (`RingEquiv.isCompletelyIntegrallyClosed_iff`), agrees with integral closedness over Noetherian domains (`isCompletelyIntegrallyClosed_iff_isIntegrallyClosed`, covering Dedekind domains via `IsDedekindDomain.toIsCompletelyIntegrallyClosed`), holds for arbitrary (not necessarily Noetherian) unique factorization domains (`UniqueFactorizationMonoid.toIsCompletelyIntegrallyClosed`, covering PIDs and fields), transfers between $R$ and $R[X]$ over any integral domain (`Polynomial.isCompletelyIntegrallyClosed_iff`, `Polynomial.instIsCompletelyIntegrallyClosed`), and is preserved under intersections of completely integrally closed overrings inside a fraction field (`Subalgebra.isCompletelyIntegrallyClosed_of_iInf_eq_bot`).
3. **Krull's $v$-group, self-conductor, and $v$-cancellation characterizations**: over an integral domain $R$ with fraction field $K$, an element $x \in K$ is almost integral over $R$ if and only if $(x) I \le I$ (equivalently $x \in I / I$) for some nonzero fractional ideal $I$; consequently $R$ is completely integrally closed if and only if $I / I = 1$ for every nonzero (or nonzero divisorial) fractional ideal $I$, if and only if every nonzero fractional ideal is $v$-invertible (`(FractionalIdeal.vStarOperation R K).IsStarInvertible I`), if and only if $v$-multiplication is left-cancellative on nonzero fractional ideals (`isCompletelyIntegrallyClosed_iff_vClosure_mul_left_cancel`).
4. **Krull's archimedean valuation theorem and Hahn-series separation witnesses**: a valuation domain $V$ with fraction field $K$ (or valuation ring of integers $\mathcal{O}$ of $v$) is completely integrally closed if and only if its value group is multiplicatively archimedean (`ValuationRing.isCompletelyIntegrallyClosed_iff_mulArchimedean`, `Valuation.Integers.isCompletelyIntegrallyClosed_iff_mulArchimedean`). Consequently, the rank-$1$ dense rational Hahn-series valuation ring `(HahnSeries.valuation ℚ ℚ).integer` is a completely integrally closed Prüfer domain that is not a unique factorization domain, whereas the rank-$2$ lexicographic Hahn-series valuation ring `(HahnSeries.valuation (Lex (ℤ × ℤ)) ℚ).integer` is a nontrivial valuation domain (not a field, and hence Prüfer and integrally closed) whose value group fails to be multiplicatively archimedean and which is not completely integrally closed, witnessed by the monomials `HahnSeries.single (toLex (1, 0)) 1` and `HahnSeries.single (toLex (0, -1)) 1`.

**Main declarations**

- `IsCompletelyIntegrallyClosed`, `isCompletelyIntegrallyClosed_def`, `isCompletelyIntegrallyClosed_iff_fractionRing`, `isCompletelyIntegrallyClosed_iff`, `completeIntegralClosure_eq_bot_iff`, `IsAlmostIntegral.exists_eq_algebraMap`: definition and fraction-ring-independent characterizations of completely integrally closed rings.
- `IsCompletelyIntegrallyClosed.toIsIntegrallyClosed`, `RingEquiv.isCompletelyIntegrallyClosed_iff`, `isCompletelyIntegrallyClosed_iff_isIntegrallyClosed`, `IsDedekindDomain.toIsCompletelyIntegrallyClosed`, `UniqueFactorizationMonoid.toIsCompletelyIntegrallyClosed`, `Polynomial.instIsCompletelyIntegrallyClosed`, `Polynomial.isCompletelyIntegrallyClosed_iff`, `Subalgebra.isCompletelyIntegrallyClosed_of_iInf_eq_bot`: algebraic hierarchy and polynomial / overring-intersection permanence.
- `FractionalIdeal.one_le_div_self`, `FractionalIdeal.inv_mul_inv_eq_inv_div_inv`, `isAlmostIntegral_iff_exists_fractionalIdeal_smul_le`, `isAlmostIntegral_iff_exists_mem_div_self`, `FractionalIdeal.isAlmostIntegral_of_mem_div_self`, `isCompletelyIntegrallyClosed_iff_forall_div_self_eq_one`, `isCompletelyIntegrallyClosed_iff_forall_isDivisorial_div_self_eq_one`, `isCompletelyIntegrallyClosed_iff_forall_isStarInvertible_vStarOperation`, `isCompletelyIntegrallyClosed_iff_vClosure_mul_left_cancel`: fractional-ideal endomorphism characterization of almost integrality and Krull's $v$-group / $v$-cancellation equivalences.
- `Valuation.Integers.isCompletelyIntegrallyClosed_iff_mulArchimedean`, `ValuationRing.isCompletelyIntegrallyClosed_iff_mulArchimedean`, `HahnSeries.isCompletelyIntegrallyClosed_valuation_integer_rat`, `HahnSeries.not_uniqueFactorizationMonoid_valuation_integer_rat`, `HahnSeries.isCompletelyIntegrallyClosed_and_isPruferDomain_and_not_ufd_valuation_integer_rat`, `HahnSeries.not_mulArchimedean_mrange_valuation_lex_int`, `HahnSeries.isAlmostIntegral_single_zero_neg_one_lex_int`, `HahnSeries.single_zero_neg_one_notMem_valuation_integer_lex_int`, `HahnSeries.not_isCompletelyIntegrallyClosed_valuation_integer_lex_int`, `HahnSeries.not_isField_valuation_integer_lex_int`, `HahnSeries.not_mulArchimedean_valueGroup_valuation_integer_lex_int`, `HahnSeries.isPruferDomain_and_not_isCompletelyIntegrallyClosed_valuation_integer_lex_int`: Krull's archimedean valuation theorem and rank-$1$ / rank-$2$ Hahn-series separation witnesses.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Gilmer & Heinzer 1966](https://doi.org/10.1017/s1446788700004304), *On the complete integral closure of an integral domain*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*


### Content Ideal Calculus and Coquand's Constructive Dedekind–Mertens Theorem

`PaperLib.RingTheory.MultiplicativeIdeal.DedekindMertens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/DedekindMertens.lean) · 53 public theorems · 3 definitions · 844 lines

This module develops the calculus of polynomial content ideals (`Polynomial.contentIdeal`), universal binomial and power-sum ideal identities, Coquand's constructive proof of the sharp Dedekind–Mertens theorem over arbitrary commutative rings, multiplicative and fractional-ideal cancellation corollaries for Gauss's content multiplicativity, and the cuspidal subalgebra $\mathbb{Q}[T^2, T^3] \subseteq \mathbb{Q}[T]$ witnessing both non-multiplicativity of content ideals over non-integrally-closed domains and sharpness of the Dedekind–Mertens exponent.

**Main declarations**

- `Ideal.pow_mul_left_cancel`, `Ideal.sup_pow_succ_le`, `Ideal.sup_pow_succ_le_left`, `Ideal.span_pair_mul_span_pair_sq`, `Ideal.mul_left_cancel_of_isUnit_coeIdeal`: iterated left cancellation, supremum power-sum bounds, the universal cubic identity $(a, b)(a^2, b^2) = (a, b)^3$ over commutative semirings, and cancellation of ideals that become units in the total ring of fractions.
- `Polynomial.contentIdeal_le_iff`, `Polynomial.contentIdeal_neg`, `Polynomial.contentIdeal_add_le`, `Polynomial.contentIdeal_sub_le`, `Polynomial.contentIdeal_C_mul`, `Polynomial.contentIdeal_mul_C`, `Polynomial.contentIdeal_X`, `Polynomial.contentIdeal_X_pow`, `Polynomial.contentIdeal_X_pow_mul`, `Polynomial.contentIdeal_mul_X_pow`, `Polynomial.contentIdeal_X_mul`, `Polynomial.contentIdeal_mul_X`, `Polynomial.contentIdeal_monomial_mul`, `Polynomial.contentIdeal_mul_monomial`, `Polynomial.Monic.contentIdeal_eq_top`, `Polynomial.contentIdeal_C_add_C_mul_X_pow`, `Polynomial.contentIdeal_C_add_C_mul_X`, `Polynomial.contentIdeal_C_sub_C_mul_X_pow`, `Polynomial.contentIdeal_C_sub_C_mul_X`, `Polynomial.C_add_C_mul_X_mul_C_sub_C_mul_X`, `Polynomial.contentIdeal_C_add_C_mul_X_mul_C_sub_C_mul_X`: algebraic calculus of `Polynomial.contentIdeal` across semirings, rings, commutative semirings, and commutative rings.
- `Polynomial.contentIdeal_pow_succ_mul_contentIdeal_of_coeff_eq_zero`, `Polynomial.contentIdeal_pow_succ_mul_contentIdeal_of_natDegree_le`, `Polynomial.contentIdeal_pow_succ_mul_contentIdeal`, `Polynomial.contentIdeal_mul_contentIdeal_pow_succ`: Coquand's constructive bounded-degree and sharp `natDegree` Dedekind–Mertens equalities over an arbitrary commutative ring.
- `Polynomial.contentIdeal_mul_of_mul_left_cancel`, `Polynomial.contentIdeal_mul_of_mul_right_cancel`, `Polynomial.contentIdeal_mul_of_isUnit_coeIdeal`, `Polynomial.contentIdeal_mul_of_isUnit_coeIdeal_right`: multiplicativity of content ideals when one factor has a cancellative or fractionally invertible content ideal.
- `Polynomial.cuspSubalgebra`, `Polynomial.cuspSubalgebra_def`, `Polynomial.X_sq_mem_cuspSubalgebra`, `Polynomial.X_cube_mem_cuspSubalgebra`, `Polynomial.X_pow_mem_cuspSubalgebra`, `Polynomial.coeff_one_eq_zero_of_mem_cuspSubalgebra`, `Polynomial.mem_cuspSubalgebra_iff`, `Polynomial.X_notMem_cuspSubalgebra`, `Polynomial.cuspSubalgebra_nontrivial`, `Polynomial.cuspSubalgebra_isDomain`, `Polynomial.not_isIntegrallyClosed_cuspSubalgebra`, `Polynomial.cuspPolyPlus`, `Polynomial.cuspPolyMinus`, `Polynomial.contentIdeal_cuspPolyPlus_mul_cuspPolyMinus`, `Polynomial.contentIdeal_cuspPolyPlus_mul_contentIdeal_cuspPolyMinus`, `Polynomial.contentIdeal_cuspPolyPlus_mul_cuspPolyMinus_lt`, `Polynomial.contentIdeal_cuspPolyPlus_sq_mul_cuspPolyMinus`: the cuspidal subalgebra $\mathbb{Q}[T^2, T^3]$ and linear polynomials witnessing strict content inclusion $c(f g) \subsetneq c(f) c(g)$ and sharpness of Dedekind–Mertens at exponent $1$.

**Sources**: [Coquand & Persson 2001](https://doi.org/10.1016/s0022-4049(99)00095-x), *Valuations and Dedekind's Prague Theorem*; [Northcott 1959](https://doi.org/10.1017/s030500410003406x), *A generalization of a theorem on the content of polynomials*; [Arnold & Gilmer 1970](https://doi.org/10.1090/s0002-9939-1970-0252360-3), *On the Contents of Polynomials*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Anderson & Kang 1996](https://doi.org/10.1006/jabr.1996.0110), *Content Formulas for Polynomials and Power Series and Complete Integral Closure*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Divisorial Domains, Uppers to Zero, and UMt-Domains

`PaperLib.RingTheory.MultiplicativeIdeal.DivisorialDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/DivisorialDomain.lean) · 14 public theorems · 3 definitions · 503 lines

This module introduces divisorial domains (`Ring.IsDivisorialDomain`), uppers to zero in polynomial rings (`Polynomial.IsUpperToZero`), and UMt-domains (`Ring.IsUMtDomain`), together with the polynomial-extension permanence of divisorial ideals and concrete Dedekind/polynomial witnesses:

1. **Divisorial domains (`Ring.IsDivisorialDomain`)**: an integral domain $R$ is a *divisorial domain* if every nonzero fractional ideal $I$ in `FractionRing R` is divisorial (`I⁻¹⁻¹ = I`). We establish fraction-field independence (`Ring.isDivisorialDomain_iff`, `Ring.IsDivisorialDomain.isDivisorial`), the integral-ideal reduction (`Ring.isDivisorialDomain_iff_forall_ideal`), and invariance under ring equivalences (`RingEquiv.isDivisorialDomain_iff`).
2. **Uppers to zero and UMt-domains (`Polynomial.IsUpperToZero`, `Ring.IsUMtDomain`)**: a prime ideal $Q \subset D[X]$ is an *upper to zero* if $Q \ne \bot$ and $Q \cap D = \bot$; an integral domain $R$ is a *UMt-domain* if every upper to zero $Q \subset R[X]$ is a maximal $t$-ideal of $R[X]$ (every proper $t$-closed ideal $P \supseteq Q$ equals $Q$). We prove the fraction-field-independent characterization `Ring.isUMtDomain_iff`.
3. **Polynomial extension of divisorial ideals and witnesses**: if $I \subseteq R$ is a divisorial ideal, then its polynomial extension $I[X] = I.\mathrm{map}\; C \subseteq R[X]$ is divisorial (`FractionalIdeal.isDivisorial_map_polynomial`), and remains proper whenever $I \ne \top$ (`Ideal.map_C_ne_top`). Every Dedekind domain is a divisorial domain (`IsDedekindDomain.toIsDivisorialDomain`), whereas $\mathbb{Z}[X]$ is not a divisorial domain (`Polynomial.not_isDivisorialDomain_int`).

**Main declarations**

- `Ring.IsDivisorialDomain`, `Ring.isDivisorialDomain_def`, `Ring.isDivisorialDomain_iff_fractionRing`, `Ring.isDivisorialDomain_iff`, `Ring.IsDivisorialDomain.isDivisorial`, `Ring.isDivisorialDomain_iff_forall_ideal`, `RingEquiv.isDivisorialDomain_iff`: definition, fraction-field independence, integral-ideal criterion, and ring-equivalence invariance of divisorial domains.
- `Polynomial.IsUpperToZero`, `Polynomial.isUpperToZero_def`, `Polynomial.isUpperToZero_iff`, `Ring.IsUMtDomain`, `Ring.isUMtDomain_def`, `Ring.isUMtDomain_iff_fractionRing`, `Ring.isUMtDomain_iff`: uppers to zero in polynomial domains and UMt-domains.
- `Ideal.map_C_ne_top`, `FractionalIdeal.isDivisorial_map_polynomial`: preservation of properness and divisoriality under polynomial extension `Ideal.map Polynomial.C`.
- `IsDedekindDomain.toIsDivisorialDomain`, `Polynomial.not_isDivisorialDomain_int`: concrete Dedekind-domain and $\mathbb{Z}[X]$ witnesses.

**Sources**: [Houston & Zafrullah 1989](https://doi.org/10.1080/00927878908823829), *On t-invertibility II*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*


### Finite Conductor Domains: Ideal-Theoretic Characterizations, Permanence, and Witnesses

`PaperLib.RingTheory.MultiplicativeIdeal.FiniteConductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/FiniteConductor.lean) · 14 public theorems · 1 definitions · 576 lines

An integral domain $R$ with fraction field $K$ is a *finite conductor domain* (`Ring.IsFiniteConductorDomain R`) if for every pair $x, y \in K$, the intersection of principal $R$-submodules $R x \cap R y$ is a finitely generated $R$-module (McAdam, 1972).

**Main declarations**

- `Ring.IsFiniteConductorDomain`, `Ring.isFiniteConductorDomain_def`, `Ring.isFiniteConductorDomain_iff_fractionRing`, `Ring.isFiniteConductorDomain_iff`, `Ring.isFiniteConductorDomain_iff_ideal_inf_fg`, `Ring.isFiniteConductorDomain_iff_colon_fg`, `RingEquiv.isFiniteConductorDomain_iff`: definition, fraction-field independence, principal-ideal intersection and colon-ideal characterizations, and ring-equivalence invariance.
- `Ring.IsFiniteConductorDomain.of_isCoherentRing`, `Ring.IsFiniteConductorDomain.of_isGCDMonoid`, `Ring.IsFiniteConductorDomain.of_isPruferDomain`, `Ring.IsFiniteConductorDomain.of_isNoetherianRing`, `Ring.IsFiniteConductorDomain.of_isBezout`: coherent, GCD, Prüfer, Noetherian, and Bézout domains are finite conductor domains.
- `Ring.IsFiniteConductorDomain.of_isLocalization`, `Localization.isFiniteConductorDomain_of_le_nonZeroDivisors`: permanence under localization.
- `Ring.isFiniteConductorDomain_int`, `Ring.isFiniteConductorDomain_polynomial_int`, `Ring.not_isFiniteConductorDomain_ratPolyComposite`: positive and negative separation witnesses.

**Sources**: [Zafrullah 1978](https://doi.org/10.1007/bf01310053), *On finite conductor domains*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*


### Jensen's Ideal-Lattice Calculus, Gauss–Tsang Content Multiplicativity, and the $t$-Operation

`PaperLib.RingTheory.MultiplicativeIdeal.Jensen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/Jensen.lean) · 31 public theorems · 1 definitions · 953 lines

Let $R$ be an integral domain with fraction field $K$. This module establishes the ideal-lattice, colon-ideal, polynomial-content, and star-operation characterizations of Prüfer domains due to Jensen (1963), Krull (1936), Gilmer (1967), Tsang (1965), Gilmer–Hoffmann (1975), and Griffin (1967):

1. **Invertible integral ideals**: cleared-denominator criterion $I M = (d)$ ($d \ne 0$), order reflection $I A \le I B \iff A \le B$, intersection distributivity $I (A \sqcap B) = I A \sqcap I B$, and colon-over-sum distributivity under ideal lattice distributivity.
2. **Jensen's lattice, product, colon, and cancellation laws**: equivalence of `IsPruferDomain R` with lattice distributivity of `Ideal R`, $(I \sqcup J)(I \sqcap J) = I J$, global $I (J \sqcap L) = I J \sqcap I L$, comaximality of opposite colon ideals, colon distributivity over sums and finite intersections, and left cancellation of nonzero finitely generated ideals.
3. **Gauss–Tsang–Gilmer–Hoffmann theorem, Krull–Gilmer power sums, Griffin's $t$-criterion, and $\mathbb{Z}[X]$ witnesses**: unconditional equivalence of `IsPruferDomain R` with $c(f g) = c(f) c(g)$; power-sum laws $(I \sqcup J)^n = I^n \sqcup J^n$ and $(a, b)^2 = (a^2, b^2)$ and their converses over integrally closed domains; collapse of finitary star operations and $t$ to $\bot = d$ with Griffin's characterization; and $\mathbb{Z}[X]$ failure witnesses.

**Main declarations**

- `Ideal.isUnit_coeIdeal_iff_exists_mul_eq_span_singleton`, `Ideal.mul_le_mul_iff_of_isUnit_coeIdeal`, `Ideal.mul_inf_of_isUnit_coeIdeal`, `Ideal.sup_colon_of_isUnit_coeIdeal`: cleared-denominator invertibility criterion and order, intersection, and colon calculus for invertible ideals.
- `IsPruferDomain.inf_sup_eq`, `IsPruferDomain.distribLatticeIdeal`, `IsPruferDomain.sup_inf_eq`, `isPruferDomain_iff_inf_sup_eq`, `isPruferDomain_iff_sup_inf_eq`, `IsPruferDomain.sup_mul_inf_eq`, `isPruferDomain_iff_sup_mul_inf_eq`, `IsPruferDomain.mul_inf_eq`, `isPruferDomain_iff_mul_inf_eq`, `isPruferDomain_iff_divColon_sup_eq_top`, `isPruferDomain_iff_fg_colon_sup_eq_top`, `IsPruferDomain.sup_colon_of_fg`, `IsPruferDomain.colon_inf_of_fg`, `IsPruferDomain.mul_left_cancel_of_fg`, `isPruferDomain_iff_fg_mul_left_cancel`: Jensen's ideal-lattice, sum-intersection product, multiplication-intersection, colon, and cancellation characterizations of Prüfer domains.
- `IsPruferDomain.contentIdeal_mul`, `isPruferDomain_iff_forall_contentIdeal_mul`, `IsPruferDomain.sup_pow_eq`, `IsPruferDomain.span_pair_sq_eq`, `isPruferDomain_iff_forall_sup_pow_eq`, `isPruferDomain_iff_forall_span_pair_sq_eq`, `isPruferDomain_iff_forall_mul_mem_span_pair_sq`: unconditional Gauss–Tsang–Gilmer–Hoffmann content multiplicativity theorem and Krull–Gilmer ideal power-sum characterizations.
- `FractionalIdeal.StarOperation.eq_bot_of_isFinitary_of_isPruferDomain`, `FractionalIdeal.tStarOperation_eq_bot_of_isPruferDomain`, `FractionalIdeal.isTClosed_of_isPruferDomain`, `isPruferDomain_iff_tStarOperation_eq_bot_and_forall_fg_isStarInvertible`, `Polynomial.sup_inf_lt_of_intPoly`, `Polynomial.sup_mul_inf_lt_of_intPoly`: triviality of finitary star operations and the $t$-operation over Prüfer domains, Griffin's characterization, and concrete non-Prüfer counterexamples on $\mathbb{Z}[X]$.

**Sources**: [Jensen 1963](https://doi.org/10.7146/math.scand.a-10691), *On Characterizations of Prüfer Rings.*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Arnold & Gilmer 1970](https://doi.org/10.1090/s0002-9939-1970-0252360-3), *On the Contents of Polynomials*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*


### Rings of Krull Type, Thin Defining Families, and $c$-Ideals

`PaperLib.RingTheory.MultiplicativeIdeal.KrullType` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/KrullType.lean) · 44 public theorems · 17 definitions · 1,210 lines

Let $R$ be an integral domain with fraction field $K$. Following Griffin (1968), a **defining family** for $R$ in $K$ is a nonempty family $(\Re_\omega)_{\omega \in \Omega}$ of distinct valuation subrings of $K$ containing $R$ such that:

1. $R = \bigcap_{\omega \in \Omega} \Re_\omega$ inside $K$;
2. each $\omega \in \Omega$ is essential for $R$, meaning $\Re_\omega$ is the localization of $R$ at its center $\wp(\omega) = R \cap \mathfrak{m}_{\Re_\omega}$;
3. the family has finite character: every nonzero $r \in R$ lies in $\wp(\omega)$ for only finitely many $\omega \in \Omega$.

**Main declarations**

- `Ring.DefiningFamily`, `Ring.DefiningFamily.center`, `Ring.DefiningFamily.IsIndependent`, `Ring.DefiningFamily.IsThin`, `Ring.DefiningFamily.IsDiscreteRankOne`: defining families of essential valuation subrings and their independence, thinness, and rank-one discrete conditions.
- `Ring.IsKrullType`, `Ring.IsIndependentKrullType`, `Ring.IsKrullDomain`, `Ring.isKrullType_iff`, `Ring.isIndependentKrullType_iff`, `Ring.isKrullDomain_iff`: rings of Krull type, independent rings of Krull type, and Krull domains, together with fraction-field-independent characterizations.
- `Ring.DefiningFamily.thin`, `Ring.DefiningFamily.thin_isThin`, `Ring.DefiningFamily.thin_isIndependent_of_isIndependent`: existence of the thin defining family $\Omega^t$ of minimal valuation overrings.
- `Ring.DefiningFamily.cClosure`, `Ideal.IsCIdeal`, `FractionalIdeal.cClosure`, `FractionalIdeal.IsCIdeal`: the $c$-closure operator on integral and fractional ideals and its lattice and colon calculus.
- `Ring.DefiningFamily.IsThin.exists_mem_notMem_center`, `Ring.DefiningFamily.IsIndependent.exists_valuation_eq`: Griffin's approximation theorems on finite subsets of a thin independent defining family.

**Sources**: [Griffin 1968](https://doi.org/10.1515/crll.1968.229.1), *Rings of Krull type*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*


### Mori Domains, H-Domains, $v$-Domains, and DW-Domains

`PaperLib.RingTheory.MultiplicativeIdeal.MoriHDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/MoriHDomain.lean) · 21 public theorems · 4 definitions · 1,098 lines

This module develops four classes of integral domains governed by the $v$- and $t$-star operations, together with dimension-one coherence criteria and separation witnesses:

1. **H-domains (`Ring.IsHDomain`)**: every nonzero ideal $I \subseteq R$ with $I^{-1} = R$ contains a finitely generated ideal $L \subseteq I$ with $L^{-1} = R$ (`Ring.isHDomain_iff`).
2. **Mori domains (`Ring.IsMoriDomain`)**: integral domains satisfying the ascending chain condition on integral divisorial ideals (`Ring.isMoriDomain_iff_monotone`, `Ring.isMoriDomain_iff`), implying `Ring.IsHDomain` (`Ring.IsMoriDomain.toIsHDomain`).
3. **$v$-domains (`Ring.IsVDomain`)**: integral domains in which every nonzero finitely generated ideal is $v$-invertible (`Ring.isVDomain_iff`), implying `IsIntegrallyClosed` (`Ring.IsVDomain.toIsIntegrallyClosed`).
4. **DW-domains (`Ring.IsDWDomain`) and polynomial $t$-closure**: integral domains in which every maximal ideal is $t$-closed (`Ring.isDWDomain_iff`, `Ideal.isTClosed_of_isMaximal_of_ringKrullDim_le_one`, `Ring.IsDWDomain.of_ringKrullDim_le_one`), and polynomial extension `FractionalIdeal.isTClosed_map_polynomial`.
5. **Dimension-one coherence criteria and witnesses**: in Krull dimension $\le 1$, coherent H-domains and Mori domains are Noetherian (`Ring.isNoetherianRing_of_isCoherentRing_of_isHDomain`, `Ring.isNoetherianRing_of_isCoherentRing_of_isMoriDomain`), and coherent $v$-domains are Prüfer (`Ring.isPruferDomain_of_isCoherentRing_of_isVDomain`). Witnesses on $\mathbb{Z}$ and `(HahnSeries.valuation ℚ ℚ).integer` separate all classes.

**Public declarations** (extracted from source; the module docstring lists none)

`IsHDomain`, `isHDomain_def`, `isHDomain_iff_fractionRing`, `isHDomain_iff`, `IsMoriDomain`, `isMoriDomain_def`, `isMoriDomain_iff_monotone`, `isMoriDomain_iff`, `IsVDomain`, `isVDomain_def`, `isVDomain_iff`, `IsDWDomain`, `isDWDomain_def`, `isDWDomain_iff`, `Ideal.isTClosed_of_isMaximal_of_ringKrullDim_le_one`, `Ring.IsDWDomain.of_ringKrullDim_le_one`, `FractionalIdeal.isTClosed_map_polynomial`, `isNoetherianRing_of_isCoherentRing_of_isHDomain`, `isNoetherianRing_of_isCoherentRing_of_isMoriDomain`, `isPruferDomain_of_isCoherentRing_of_isVDomain`, `isMoriDomain_int`, `isHDomain_int`, `isVDomain_int`, `isDWDomain_int`, `isDWDomain_and_not_isHDomain_valuation_integer_rat`

**Sources**: [Glaz & Vasconcelos 1977](https://doi.org/10.1007/bf01168220), *Flat ideals II*; [Wang & McCasland 1997](https://doi.org/10.1080/00927879708825920), *On w-modules over strong mori domains*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*


### Prüfer Domains: Ideal Invertibility, Valuation Stalks, Semihereditarity, and Overring Permanence

`PaperLib.RingTheory.MultiplicativeIdeal.Prufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/Prufer.lean) · 31 public theorems · 1 definitions · 970 lines

This module develops the foundational theory of Prüfer domains in multiplicative ideal theory. An integral domain $R$ is a *Prüfer domain* (`IsPruferDomain R`) if every nonzero finitely generated ideal of $R$ is invertible as a fractional ideal in the fraction field of $R$.

**Main declarations**

- `IsPruferDomain`, `isPruferDomain_def`, `isPruferDomain_iff_fractionRing`, `isPruferDomain_iff`, `IsPruferDomain.isUnit_coeIdeal`, `IsPruferDomain.isUnit_fractionalIdeal`, `isPruferDomain_iff_forall_fg_fractionalIdeal`, `RingEquiv.isPruferDomain_iff`: definition, fraction-field-independent characterizations, fractional-ideal invertibility, and ring-equivalence invariance of Prüfer domains.
- `isPruferDomain_iff_span_pair_isUnit`, `IsPruferDomain.valuationRing_atPrime`, `IsPruferDomain.valuationRing_atMaximalSpectrum`, `IsPruferDomain.valuationRing_of_isLocalization_atPrime`, `isPruferDomain_iff_forall_prime_valuationRing`, `isPruferDomain_iff_forall_maximalSpectrum_valuationRing`, `IsPruferDomain.toIsSemihereditary`, `IsPruferDomain.isCoherentRing`, `isPruferDomain_iff_isSemihereditary`: $2$-generated reduction, prime and maximal valuation-stalk criteria, and the Cartan–Eilenberg equivalence with semihereditarity.
- `IsBezout.toIsPruferDomain`, `IsDedekindDomain.toIsPruferDomain`, `IsPruferDomain.toIsIntegrallyClosed`, `isDedekindDomain_iff_isPruferDomain_and_isNoetherianRing`, `valuationRing_iff_isPruferDomain_and_isLocalRing`, `isBezout_iff_isPruferDomain_of_finite_maximalSpectrum`, `isBezout_iff_isPruferDomain_of_dimensionLEOne_of_jacobson_ne_bot`, `isPrincipalIdealRing_iff_isPruferDomain_and_uniqueFactorizationMonoid`: ring-theoretic hierarchy and Bézout/Dedekind/valuation/PID bridges.
- `Subalgebra.isFractionRing_of_isFractionRing`, `Subalgebra.isPruferDomain`, `Subalgebra.isIntegrallyClosed_of_isPruferDomain`, `IsPruferDomain.of_isLocalization`, `Localization.isPruferDomain_of_le_nonZeroDivisors`, `Localization.AtPrime.instIsPruferDomain`: overring and localization permanence of Prüfer domains.
- `Int.isPruferDomain_and_not_isField`, `Polynomial.not_isPruferDomain_int`, `Polynomial.isNoetherianRing_and_ufd_and_integrallyClosed_and_not_isPruferDomain_int`, `HahnSeries.isPruferDomain_valuation_integer_rat`, `HahnSeries.not_isNoetherianRing_valuation_integer_rat`, `HahnSeries.not_isDedekindDomain_valuation_integer_rat`, `HahnSeries.isPruferDomain_and_not_isNoetherianRing_valuation_integer_rat`: concrete positive and negative separation witnesses.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Jensen 1963](https://doi.org/10.7146/math.scand.a-10691), *On Characterizations of Prüfer Rings.*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Prüfer Rings, Arithmetical Rings, Finite Conductor Rings, and the Bazzoni–Glaz Conjecture

`PaperLib.RingTheory.MultiplicativeIdeal.PruferRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/PruferRing.lean) · 63 public theorems · 9 definitions · 1,374 lines

This module develops multiplicative ideal theory for commutative rings possibly possessing zero-divisors, extending `IsPruferDomain` (`PaperLib.RingTheory.MultiplicativeIdeal.Prufer`) and `Ring.IsGaussian` (`PaperLib.RingTheory.Polynomial.Gaussian`) following Fuchs (1949), Jensen (1966), Butts–Smith (1967), Griffin (1969), Huckaba (1988), Glaz (1989, 2000, 2005), Fuchs–Heinzer–Olberding (2005), and Bazzoni–Glaz (2006, 2007).

**Main declarations**

- `Ideal.IsLocallyPrincipal`, `Ideal.IsRegular`, `Ideal.isUnit_coeIdeal_iff_fg_and_isRegular_and_isLocallyPrincipal`, `Ideal.isUnit_coeIdeal_iff_fg_and_isRegular_and_projective`.
- `Ring.IsTotalRingOfQuotients`, `Ring.IsArithmetical`, `Ring.isArithmetical_iff_forall_isMaximal_preValuationRing`, `Ring.isArithmetical_iff_forall_isPrime_preValuationRing`, `Ring.IsArithmetical.toIsGaussian`, `Ring.isArithmetical_iff_forall_isMaximal_infIrred`.
- `Ring.IsPrufer`, `Ring.isPrufer_iff_forall_fg_isRegular_isLocallyPrincipal`, `Ring.isPrufer_iff_forall_fg_isRegular_projective`, `Ring.IsTotalRingOfQuotients.toIsPrufer`, `Ring.IsGaussian.toIsPrufer`, `Ring.isPrufer_iff_isPruferDomain`, `Ring.IsPrufer.of_isLocalization`.
- `Ring.IsFiniteConductor`, `Ring.IsFiniteConductor.of_isCoherentRing`, `Ring.BazzoniGlazConjectureAt`, `Ring.BazzoniGlazConjectureUniv`, `Ring.BazzoniGlazConjecture`, `Ring.bazzoniGlazConjectureAt_rat`, `Ring.bazzoniGlazConjectureAt_int`, `Ring.bazzoniGlazConjectureAt_zmod_four`.

**Sources**: [Griffin 1969](https://doi.org/10.1515/crll.1969.239-240.55), *Prüfer rings with zero divisors*; [Jensen 1966](https://doi.org/10.1007/bf02020446), *Arithmetical rings*; [Bazzoni & Glaz 2007](https://doi.org/10.1016/j.jalgebra.2007.01.004), *Gaussian properties of total rings of quotients*; [Glaz 1989](https://doi.org/10.1007/bfb0084570), *Commutative Coherent Rings*; [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*


### Star Operations, Divisorial Closure, and Star-Invertibility on Fractional Ideals

`PaperLib.RingTheory.MultiplicativeIdeal.StarOperation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/MultiplicativeIdeal/StarOperation.lean) · 110 public theorems · 14 definitions · 1,014 lines

Let $R$ be an integral domain with fraction field $K$. This module develops duals, divisorial ($v$-) closure, bundled Krull–Gilmer star operations, finitary companions and the $t$-operation, and star-invertibility on `FractionalIdeal R⁰ K`, together with divisoriality of coprime two-generated ideals over unique factorization domains and concrete $\mathbb{Z}[X]$ separation witnesses:

1. **Duals, divisorial ($v$-) closure, and divisorial ideals**: nonvanishing of $I^{-1}$ for $I \ne 0$, inflation $I \le (I^{-1})^{-1}$, monotonicity of $I \mapsto (I^{-1})^{-1}$, stabilization $((I^{-1})^{-1})^{-1} = I^{-1}$, principal-scaling inversion $((x) I)^{-1} = (x^{-1}) I^{-1}$, `FractionalIdeal.vClosure`, the principal-overideal intersection formula for $I_v$, and `FractionalIdeal.IsDivisorial`.
2. **Bundled star operations, star calculus, and finitary ($t$-) closure**: `FractionalIdeal.StarOperation R K` extending `ClosureOperator (FractionalIdeal R⁰ K)`, its bounded order between `FractionalIdeal.dStarOperation` ($\bot$) and `FractionalIdeal.vStarOperation` ($\top$), multiplicative/additive/colon/dual star identities, the finitary companion `FractionalIdeal.StarOperation.finitary`, finitariness over Noetherian domains, and `FractionalIdeal.tStarOperation` with `FractionalIdeal.IsTClosed`.
3. **Star-invertibility, UFD coprime closure, and $\mathbb{Z}[X]$ witnesses**: `FractionalIdeal.StarOperation.IsStarInvertible`, finite-generation descent for finitary star operations, triviality of $(a, b)^{-1}$ for relatively prime elements in a UFD, and $(2, X)$ in $\mathbb{Z}[X]$ separating $\bot = d$ from $t$ and invertibility from $t$-invertibility.

**Main declarations**

- `FractionalIdeal.vClosure`, `FractionalIdeal.IsDivisorial`, `FractionalIdeal.mem_vClosure_iff_forall_le_spanSingleton`: divisorial closure and ideals.
- `FractionalIdeal.StarOperation`, `FractionalIdeal.dStarOperation`, `FractionalIdeal.vStarOperation`, `FractionalIdeal.StarOperation.finitary`, `FractionalIdeal.StarOperation.IsFinitary`, `FractionalIdeal.tStarOperation`, `FractionalIdeal.IsTClosed`: bundled star operations, finitary companions, and the $t$-operation.
- `FractionalIdeal.StarOperation.IsStarInvertible`, `FractionalIdeal.coeIdeal_span_pair_inv_eq_one`, `FractionalIdeal.intPolyTwoXIdeal`, `FractionalIdeal.intPolyTwoX`, `FractionalIdeal.instNontrivialStarOperationIntPoly`: star-invertibility, UFD coprime closure, and $\mathbb{Z}[X]$ separation witnesses.

**Sources**: [Gilmer 1968](https://openalex.org/W1551345846), *Multiplicative ideal theory*; [Halter-Koch 1998](https://openalex.org/W1267258532), *Ideal Systems: An Introduction to Multiplicative Ideal Theory*; [Houston & Zafrullah 1989](https://doi.org/10.1080/00927878908823829), *On t-invertibility II*


