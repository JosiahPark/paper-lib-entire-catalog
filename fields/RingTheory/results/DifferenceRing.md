# Difference Ring

Area `PaperLib.RingTheory.DifferenceRing` of DeepMind's PaperLib: 10 modules, 575 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Ideal` | 88 | Difference Ideals, Reflexive Closures, and Perfect Difference Ideals |
| `NoetherianSimple` | 30 | Structure of Noetherian Inversive Simple Difference Rings |
| `Operator` | 74 | Forward Difference Operators, Shift Ore Algebras, and Sequence Germs |
| `PicardVessiot` | 26 | Difference Picard–Vessiot Rings, Difference Galois Groups, and Existence over $C(x)$ |
| `Polynomial` | 69 | Difference Polynomial Rings, Universal Evaluation, and Bilateral Jet Hulls |
| `PseudoConjugacy` | 12 | Conjugacy and Triple-Product Integrability for Formal Pseudo-Difference Operators |
| `PseudoOperator` | 79 | Formal Pseudo-Difference Operators, Formal Inverses, and Conjugacy Integrability |
| `RittRaudenbush` | 26 | The Ritt–Raudenbush Basis Theorem |
| `Simple` | 55 | Simple Difference Rings, Maximal Difference Ideals, and Polynomial Shifts |
| `WellMixed` | 116 | Well-Mixed Difference Ideals, Prime Representations, and Annihilators |

### Difference Ideals, Reflexive Closures, and Perfect Difference Ideals

`PaperLib.RingTheory.DifferenceRing.Ideal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/Ideal.lean) · 88 public theorems · 9 definitions · 938 lines

This module develops the ideal-theoretic foundations of difference algebra over canonical ring endomorphisms `σ : R →+* R`, covering difference ideals (`Ideal.IsDifference`), difference spans (`Ideal.differenceSpan`), difference submonoids (`Submonoid.IsDifference`), induced endomorphisms on quotients (`Ideal.Quotient.differenceEndo`) and localizations (`Localization.differenceEndo`), reflexive difference ideals (`Ideal.IsReflexiveDifference`), reflexive closures (`Ideal.reflexiveClosure`), extended ideals (`Ideal.inversiveHullIdeal`) in `σ.InversiveHull`, perfect difference ideals (`Ideal.IsPerfectDifference`), and nontrivial separation witnesses on $\mathbb{Q}[X]$ and $\mathbb{Q} \times \mathbb{Q}$.

**Main declarations**

- `Ideal.IsDifference`, `Ideal.differenceSpan`, `Submonoid.IsDifference`: difference ideals, difference span closure operator, and difference multiplicative submonoids.
- `Ideal.Quotient.differenceEndo`, `Localization.differenceEndo`: induced difference endomorphisms on quotient rings and localizations.
- `Ideal.IsReflexiveDifference`, `Ideal.reflexiveClosure`, `Ideal.inversiveHullIdeal`, `Ideal.comap_toInversiveHull_inversiveHullIdeal`, `RingHom.ker_toInversiveHull_eq_reflexiveClosure_bot`: reflexive difference ideals, reflexive closure, inversive hull extension, and contraction/kernel identities.
- `Ideal.IsPerfectDifference`, `Ideal.isPerfectDifference_of_isPrime`, `Ideal.isPerfectDifference_bot_of_injective`, `Ideal.Quotient.isPerfectDifference_bot_differenceEndo_iff`: perfect difference ideals, prime and domain criteria, and quotient characterization.

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Ritt & Raudenbush 1939](https://doi.org/10.1090/s0002-9947-1939-0000605-4), *Ideal Theory and Algebraic Difference Equations*


### Structure of Noetherian Inversive Simple Difference Rings

`PaperLib.RingTheory.DifferenceRing.NoetherianSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/NoetherianSimple.lean) · 30 public theorems · 5 definitions · 788 lines

This module establishes the ascending-chain reflexivity theorem and the complete Chinese Remainder decomposition of commutative Noetherian inversive simple difference rings over canonical ring automorphisms `σ : R ≃+* R`, building on `PaperLib.RingTheory.DifferenceRing.Simple`:

- **Automatic reflexivity in Noetherian inversive difference rings** (`Ideal.IsDifference.isReflexiveDifference_of_isNoetherianRing`, `Ideal.IsDifference.comap_eq_self_of_isNoetherianRing`, `Ideal.IsDifference.map_eq_self_of_isNoetherianRing`): in any commutative Noetherian ring $A$ equipped with a ring automorphism $\alpha : A \simeq+* A$, stabilization of the ascending chain $\alpha^{-k}(J)$ forces every $\alpha$-difference ideal $J \subseteq A$ to satisfy $\alpha^{-1}(J) = J$ and $\alpha(J) = J$.
- **Transitive cyclic orbit on minimal prime ideals** (`RingHom.IsSimpleDifferenceRing.minimalPrimes_finite_and_nonempty`, `RingHom.IsSimpleDifferenceRing.minimalPrimePeriod`, `RingHom.IsSimpleDifferenceRing.minimalPrimeOrbit`, `RingHom.IsSimpleDifferenceRing.minimalPrimeOrbitEquiv`, `RingHom.IsSimpleDifferenceRing.pairwise_isCoprime_minimalPrimeOrbit`): for a commutative Noetherian simple difference ring $(R, \sigma)$ with automorphism $\sigma$, $\mathrm{Min}(R)$ is finite and nonempty, and $\sigma$ acts transitively on $\mathrm{Min}(R)$ with minimal period $m \ge 1$, producing $m$ pairwise distinct and pairwise coprime minimal primes $P_i$ ($i \in \mathbb{Z}/m\mathbb{Z}$) with $P_{i+1} = \sigma^{-1}(P_i)$ and $\bigcap_i P_i = \bot$.
- **Chinese Remainder domain decomposition and $\sigma^m$-simplicity** (`RingHom.IsSimpleDifferenceRing.minimalPrimeQuotientEquiv`, `RingHom.IsSimpleDifferenceRing.isSimple_quotient_minimalPrimeOrbit`, `RingHom.IsSimpleDifferenceRing.exists_minimalPrime_decomposition`): $R$ is canonically isomorphic via $r \mapsto (r + P_i)_i$ to the finite product $\prod_{i \in \mathbb{Z}/m\mathbb{Z}} R / P_i$ of $m$ integral domains, each $P_i$ is $\sigma^m$-reflexive, and each factor $(R / P_i, \overline{\sigma^m})$ is an inversive simple difference integral domain.
- **Concrete examples and counterexamples** (`Pi.minimalPrimePeriod_cyclicShiftEquiv_rat_two`, `Pi.exists_minimalPrime_decomposition_cyclicShiftEquiv_rat_two`, `Ideal.isReflexiveDifference_span_artinSchreier_zmod_two`, `Ideal.noetherian_not_isReflexiveDifference_span_X_sq_polyRatSqEndo`): explicit period-$2$ decomposition of $\mathbb{Q}^{\mathbb{Z}/2\mathbb{Z}}$, Noetherian reflexivity of the proper nonzero Artin--Schreier ideal $(X^2 - X)$ in $(\mathbb{Z}/2\mathbb{Z})[X]$, and failure of Noetherian reflexivity on $\mathbb{Q}[X]$ when the endomorphism $X \mapsto X^2$ is not an automorphism.

**Main declarations**

- `Ideal.IsDifference.isReflexiveDifference_of_isNoetherianRing`, `Ideal.IsDifference.comap_eq_self_of_isNoetherianRing`, `Ideal.IsDifference.map_eq_self_of_isNoetherianRing`: automatic reflexivity and invariance of difference ideals under automorphisms of commutative Noetherian rings.
- `RingHom.IsSimpleDifferenceRing.minimalPrimePeriod`, `RingHom.IsSimpleDifferenceRing.minimalPrimeOrbit`, `RingHom.IsSimpleDifferenceRing.minimalPrimeOrbitEquiv`: minimal prime orbit period $m \ge 1$, cyclic orbit $P : \mathbb{Z}/m\mathbb{Z} \to \mathrm{Ideal}\,R$, and bijection onto `minimalPrimes R`.
- `RingHom.IsSimpleDifferenceRing.minimalPrimeQuotientEquiv`, `RingHom.IsSimpleDifferenceRing.isSimple_quotient_minimalPrimeOrbit`, `RingHom.IsSimpleDifferenceRing.exists_minimalPrime_decomposition`: Chinese Remainder isomorphism onto $m$ integral domains and $\sigma^m$-simplicity of each quotient factor.

**Sources**: [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*


### Forward Difference Operators, Shift Ore Algebras, and Sequence Germs

`PaperLib.RingTheory.DifferenceRing.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/Operator.lean) · 74 public theorems · 13 definitions · 848 lines

This module develops the operator-algebraic and sequence-germ foundations of difference algebra over canonical Mathlib and `TauCeti` carriers:

- **Forward difference skew derivations (`AlgHom.diffLinearMap`, `AlgHom.diffSigmaDerivation`)**: for a `k`-algebra endomorphism $\sigma : R \to R$ of a not-necessarily-commutative ring $R$, the forward difference $\Delta_\sigma(a) = \sigma(a) - a$ is a $k$-linear map and a $\sigma$-derivation (`TauCeti.SigmaDerivation σ`) satisfying the discrete Leibniz identity $\Delta_\sigma(ab) = \sigma(a)\Delta_\sigma(b) + \Delta_\sigma(a)b$ (and its symmetric form $a\Delta_\sigma(b) + \Delta_\sigma(a)\sigma(b)$), with kernel equal to the $\sigma$-fixed locus.
- **Newton forward-difference expansion and binomial inversion (`AlgHom.iterate_apply_eq_sum_diffLinearMap`, `AlgHom.diffLinearMap_pow_apply_eq_sum`)**: evaluating powers in the noncommutative endomorphism algebra $\mathrm{End}_k(R)$ expands $\sigma^n(a) = \sum_{j=0}^n \binom{n}{j} \Delta_\sigma^j(a)$ and inverts via $\Delta_\sigma^n(a) = \sum_{j=0}^n (-1)^{n-j} \binom{n}{j} \sigma^j(a)$.
- **Difference-to-shift Ore isomorphism (`AlgHom.diffOreAlgEquivShiftOre`, `AlgHom.diffOreAlgEquivSkewPolynomial`) and operator representations (`AlgHom.shiftEndAlgHom`, `AlgHom.diffEndAlgHom`, `RingHom.monicShiftOreOp`)**: the variable change $X \mapsto X - 1$ identifies the difference Ore algebra $R[X; \sigma, \Delta_\sigma]$ with the pure shift Ore algebra $R[X; \sigma, 0]$ (and with `SkewPolynomial R`), intertwining their canonical left-operator representations into $\mathrm{End}_k(R)$ and recovering `RingHom.linearDiffKer` over difference fields.
- **Sequence shifts and tail germs (`Pi.seqShiftEndo`, `Filter.Germ.shiftEquiv`, `Pi.seqShiftInversiveHullEquiv`, `Pi.seqShiftInversiveHullEquiv_toRingHom`)**: the unilateral shift $(f_n) \mapsto (f_{n+1})$ on $\mathbb{N} \to R$ is surjective, fails to be injective (hence is non-inversive) whenever $R$ is nontrivial, and has inversive hull canonically isomorphic as a difference ring to the ring of sequence germs `Filter.Germ Filter.atTop R` under the shift automorphism `Filter.Germ.shiftEquiv R`, whose fixed locus consists precisely of eventually constant germs.

**Main declarations**

- `AlgHom.diffLinearMap`, `AlgHom.diffSigmaDerivation`: forward difference linear operator and skew derivation $\Delta_\sigma(a) = \sigma(a) - a$.
- `AlgHom.diffSigmaDerivation_mul`, `AlgHom.diffSigmaDerivation_mul'`, `AlgHom.mem_ker_diffLinearMap_iff`: discrete Leibniz rules and fixed-locus kernel description.
- `AlgHom.iterate_apply_eq_sum_diffLinearMap`, `AlgHom.diffLinearMap_pow_apply_eq_sum`: Newton forward-difference series and alternating binomial inversion.
- `AlgHom.diffOreToShiftOre`, `AlgHom.shiftOreToDiffOre`, `AlgHom.diffOreAlgEquivShiftOre`, `AlgHom.diffOreAlgEquivSkewPolynomial`: $k$-algebra isomorphism $R[X; \sigma, \Delta_\sigma] \simeq_k R[X; \sigma, 0] \simeq_k R[X; \sigma]$.
- `AlgHom.shiftEndAlgHom`, `AlgHom.diffEndAlgHom`, `AlgHom.shiftEndAlgHom_comp_diffOreAlgEquivShiftOre`, `RingHom.toEqLocusFieldAlgHom`, `RingHom.monicShiftOreOp`, `RingHom.ker_shiftEndAlgHom_monicShiftOreOp`: action representations into `Module.End k R` and bridge to `RingHom.linearDiffKer`.
- `Pi.seqShiftEndo`, `Filter.Germ.shiftEquiv`, `Filter.Germ.shiftEquiv_eq_self_iff_isConstant`, `Pi.seqShiftInversiveHullEquiv`: unilateral sequence shift, germ shift automorphism, fixed-locus characterization, and inversive hull identification with `Filter.Germ Filter.atTop R`.

**Sources**: [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*


### Difference Picard–Vessiot Rings, Difference Galois Groups, and Existence over $C(x)$

`PaperLib.RingTheory.DifferenceRing.PicardVessiot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/PicardVessiot.lean) · 26 public theorems · 6 definitions · 719 lines

Flags: **1 megatheorem** (stated, not proved)

This module develops the foundational definitions and structural API for difference Picard--Vessiot theory over commutative difference rings, together with the classical existence criterion of van der Put and Singer over $(C(x), x \mapsto x + 1)$:

- **Constant-preservation and fundamental matrices** (`RingHom.HasNoNewConstants`, `RingHom.IsDifferenceFundamentalMatrix`): predicates asserting that every $\sigma_R$-fixed element of $R$ comes from a $\sigma_F$-fixed constant of $F$, and that an invertible matrix $Z \in \mathrm{GL}_{\iota}(R)$ satisfies $\sigma_R(Z) = A Z$.
- **Difference Picard--Vessiot rings** (`RingHom.IsDifferencePicardVessiotRingFor`): a simple difference $F$-algebra $(R, \sigma_R)$ generated over $F$ by the entries of a fundamental matrix $Z$ and $\det(Z^{-1})$ with no new constants.
- **Difference Galois group and Galois representation** (`RingHom.DifferenceGal`, `RingHom.instGroupDifferenceGal`, `RingHom.differenceGalMatrix`, `RingHom.IsDifferencePicardVessiotRingFor.differenceGalHom`): the group $\mathrm{Aut}_{\sigma}(R/F)$ of $F$-algebra automorphisms of $R$ commuting with $\sigma_R$, and the injective group homomorphism $\tau \mapsto Z^{-1} \tau(Z)$ into $\mathrm{GL}_{\iota}(R)$ whose values are fixed entrywise by $\sigma_R$.
- **Existence criterion of van der Put and Singer** (`RingHom.exists_differencePicardVessiotRingFor_of_no_proper_gauge`): over $K = C(x)$ with $C$ algebraically closed of characteristic zero and $\sigma(f(x)) = f(x + 1)$, a matrix $A \in G(K)$ admits a Picard--Vessiot ring with Galois group $G(C)$ whenever no $K$-gauge transformation $\sigma(B) A B^{-1}$ ($B \in G(K)$) lands in a proper closed subgroup $H(K)$.
- **Base-case and sharpness witnesses under standard Lean axioms** (`RingHom.hasNoNewConstants_ratFunc_translationAut_one`, `RingHom.isDifferencePicardVessiotRingFor_ratFunc_one`, `RingHom.not_exists_surjective_gal_ratFunc_one_glOne`): elementary verification that $(K, \sigma)$ itself is a Picard--Vessiot ring for $A = I_n$ with trivial Galois group and that $A = 1$ fails the no-proper-gauge criterion for $G = \mathrm{GL}_1$ and admits no Picard--Vessiot ring with surjective $\mathrm{GL}_1(C)$ Galois image.

**Megatheorems (literature results taken as axioms)**

- `exists_differencePicardVessiotRingFor_of_no_proper_gauge` — van der Put--Singer Picard--Vessiot Existence Criterion [van der Put & Singer 1997]

**Main declarations**

- `RingHom.HasNoNewConstants`, `RingHom.IsDifferenceFundamentalMatrix`, `RingHom.IsDifferencePicardVessiotRingFor`
- `RingHom.DifferenceGal`, `RingHom.instGroupDifferenceGal`, `RingHom.differenceGalMatrix`, `RingHom.map_differenceGalMatrix_eq_self`, `RingHom.IsDifferencePicardVessiotRingFor.differenceGalHom`, `RingHom.IsDifferencePicardVessiotRingFor.differenceGalHom_injective`
- `RingHom.exists_differencePicardVessiotRingFor_of_no_proper_gauge`
- `RingHom.hasNoNewConstants_ratFunc_translationAut_one`, `RingHom.isDifferencePicardVessiotRingFor_ratFunc_one`, `RingHom.not_exists_surjective_gal_ratFunc_one_glOne`

**Sources**: [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [Di Vizio, Hardouin & Wibmer 2014](https://doi.org/10.1016/j.aim.2014.04.005), *Difference Galois theory of linear differential equations*


### Difference Polynomial Rings, Universal Evaluation, and Bilateral Jet Hulls

`PaperLib.RingTheory.DifferenceRing.Polynomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/Polynomial.lean) · 69 public theorems · 8 definitions · 911 lines

This module formalizes free commutative difference polynomial algebras over canonical ring endomorphisms `σ : R →+* R` on multivariable jet indeterminates `ι × ℕ`, together with universal difference evaluation, vanishing difference ideals, and the bilateral integer-jet inversive hull:

- **Difference polynomial rings and jet shifts (`MvPolynomial.diffX`, `MvPolynomial.differenceEndo`)**: over any commutative semiring `R` with endomorphism `σ : R →+* R` and index type `ι`, `MvPolynomial (ι × ℕ) R` carries the canonical difference endomorphism sending `C r ↦ C (σ r)` and `X (i, n) ↦ X (i, n + 1)`, with primary difference indeterminates `diffX R i = X (i, 0)`.
- **Difference evaluation (`MvPolynomial.differenceEval₂Hom`, `MvPolynomial.differenceAeval`)** and **bilateral jet automorphisms (`MvPolynomial.differenceEquiv`, `MvPolynomial.toBilateralJet`)**: evaluating `X (i, n)` at `(τ^[n]) (x i)` defines canonical ring and `R`-algebra homomorphisms, while adjoining integer-indexed jets `ι × ℤ` over a semiring automorphism `τ : R ≃+* R` equips `MvPolynomial (ι × ℤ) R` with a bilateral shift automorphism extending `differenceEndo`.
- **Iterated shifts, total degree stability, and non-inversiveness**: `(differenceEndo ι σ)^[k]` maps `X (i, n)` to `X (i, n + k)`, preserves multi-index weights so `(differenceEndo ι σ P).totalDegree ≤ P.totalDegree` with equality when `σ` is injective, is injective if and only if `σ` is injective, and fails to be surjective (hence is not inversive) whenever `R` is nontrivial and `ι` is nonempty.
- **Universal property and vanishing difference ideals (`MvPolynomial.existsUnique_difference_ringHom`, `MvPolynomial.existsUnique_difference_algHom`, `MvPolynomial.vanishingDifferenceIdeal`)**: `differenceEval₂Hom` is the unique difference homomorphism extending `f : R →+* S` along `diffX`, and its kernel is a difference ideal, reflexive when `τ` is injective, and prime and perfect over an integral domain `S` with injective `τ`.
- **Bilateral jet inversive hull (`MvPolynomial.differenceInversiveHullEquiv`)**: for any commutative ring `R` and automorphism `τ : R ≃+* R`, universal lifting of `toBilateralJet R ι` establishes a canonical difference-ring isomorphism from `(MvPolynomial.differenceEndo ι (τ : R →+* R)).InversiveHull` onto `MvPolynomial (ι × ℤ) R`, complemented by concrete nontrivial witnesses over `ℚ`.

**Main declarations**

- `MvPolynomial.diffX`, `MvPolynomial.differenceEndo`: primary difference indeterminates `X (i, 0)` and the canonical jet-shifting difference endomorphism on `MvPolynomial (ι × ℕ) R`.
- `MvPolynomial.differenceEval₂Hom`, `MvPolynomial.differenceAeval`: universal difference ring and `R`-algebra evaluation morphisms into `(S, τ)`.
- `MvPolynomial.differenceEquiv`, `MvPolynomial.toBilateralJet`: bilateral jet automorphism on `MvPolynomial (ι × ℤ) R` and injective embedding from `MvPolynomial (ι × ℕ) R`.
- `MvPolynomial.totalDegree_differenceEndo_le`, `MvPolynomial.totalDegree_differenceEndo_of_injective`, `MvPolynomial.injective_differenceEndo_iff`, `MvPolynomial.not_surjective_differenceEndo`, `MvPolynomial.not_isInversive_differenceEndo`: degree stability, injectivity equivalence, and non-inversiveness.
- `MvPolynomial.differenceEval₂Hom_comp_differenceEndo`, `MvPolynomial.existsUnique_difference_ringHom`, `MvPolynomial.existsUnique_difference_algHom`: intertwining and universal properties of difference polynomial rings.
- `MvPolynomial.vanishingDifferenceIdeal`, `MvPolynomial.isDifference_vanishingDifferenceIdeal`, `MvPolynomial.isReflexiveDifference_vanishingDifferenceIdeal`, `MvPolynomial.isPrime_vanishingDifferenceIdeal`, `MvPolynomial.isPerfectDifference_vanishingDifferenceIdeal`: vanishing difference ideals and their position in the reflexive/prime/perfect hierarchy.
- `MvPolynomial.differenceInversiveHullEquiv`, `MvPolynomial.differenceInversiveHullEquiv_inversiveHullAut`: canonical isomorphism identifying the inversive hull of `MvPolynomial (ι × ℕ) R` with `MvPolynomial (ι × ℤ) R`.

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Ritt & Raudenbush 1939](https://doi.org/10.1090/s0002-9947-1939-0000605-4), *Ideal Theory and Algebraic Difference Equations*


### Conjugacy and Triple-Product Integrability for Formal Pseudo-Difference Operators

`PaperLib.RingTheory.DifferenceRing.PseudoConjugacy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/PseudoConjugacy.lean) · 12 public theorems · 1 definitions · 579 lines

Building on the formal Taylor and Laurent pseudo-difference operator rings `DifferenceRing.TaylorDiffOp R σ` and `DifferenceRing.LaurentDiffOp R σ` from `PaperLib.RingTheory.DifferenceRing.PseudoOperator`, this module develops the low-order coefficient extraction, matrix determinant and trace conservation laws, and local 3-term triple-product expansions for operator conjugacy:

- **Formal Taylor conjugacy (`DifferenceRing.TaylorDiffOp`)**:
- `DifferenceRing.TaylorDiffOp.conjugacy_coeff_neg_one`: first-order conjugacy equation $\tau(R_{-1}) = G_0^{-1} R_{-1} \sigma^{-1}(G_0)$ under $G_T \tau(\mathfrak{R}_T) = \mathfrak{R}_T G_T$ when $G_0 \in R^\times$.
- `DifferenceRing.TaylorDiffOp.conjugacy_coeff_zero`: repaired second-order conjugacy equation $\tau(R_0) - G_0^{-1} R_0 G_0 = G_0^{-1} R_{-1} \sigma^{-1}(G_1) - G_0^{-1} G_1 \sigma(G_0^{-1} R_{-1} \sigma^{-1}(G_1)) G_1^{-1} G_0$ when $G_0, G_1 \in R^\times$.
- `DifferenceRing.TaylorDiffOp.det_conjugacy_coeff_neg_one`, `DifferenceRing.TaylorDiffOp.trace_conjugacy_coeff_zero`: determinant and repaired trace conservation identities over any commutative difference ring.
- `DifferenceRing.TaylorDiffOp.localTriple_coeffs`: exact $S^{-3}$, $S^{-2}$, and $S^{-1}$ coefficients of a singular local 3-term triple product $A \mathfrak{R}_T B$.
- **Formal Laurent conjugacy (`DifferenceRing.LaurentDiffOp`)**:
- `DifferenceRing.LaurentDiffOp.conjugacy_coeff_one`, `DifferenceRing.LaurentDiffOp.conjugacy_coeff_zero`: first- and second-order Laurent conjugacy equations under $B_L \tau(\mathfrak{R}_L) = \mathfrak{R}_L B_L$.
- `DifferenceRing.LaurentDiffOp.det_conjugacy_coeff_one`, `DifferenceRing.LaurentDiffOp.trace_conjugacy_coeff_zero`: determinant and trace conservation identities over any commutative difference ring.
- `DifferenceRing.LaurentDiffOp.localTriple_coeffs`: exact $S^3$, $S^2$, and $S^1$ coefficients of a singular local 3-term triple product $A \mathfrak{R}_L B$.

**Main declarations**

- `DifferenceRing.TaylorDiffOp.mul_taylor_order_neg_one_coeffs`, `DifferenceRing.TaylorDiffOp.mul_taylor_conj_order_neg_one_coeffs`
- `DifferenceRing.TaylorDiffOp.conjugacy_coeff_neg_one`, `DifferenceRing.TaylorDiffOp.conjugacy_coeff_zero`
- `DifferenceRing.TaylorDiffOp.det_conjugacy_coeff_neg_one`, `DifferenceRing.TaylorDiffOp.trace_conjugacy_coeff_zero`
- `DifferenceRing.TaylorDiffOp.localTriple_coeffs`
- `DifferenceRing.LaurentDiffOp.conjugacy_coeff_one`, `DifferenceRing.LaurentDiffOp.conjugacy_coeff_zero`
- `DifferenceRing.LaurentDiffOp.det_conjugacy_coeff_one`, `DifferenceRing.LaurentDiffOp.trace_conjugacy_coeff_zero`
- `DifferenceRing.LaurentDiffOp.localTriple_coeffs`

**Sources**: [Dickey 2003](https://doi.org/10.1142/5108), *Soliton Equations and Hamiltonian Systems*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [Kupershmidt 1985](https://openalex.org/W1584393467), *Discrete Lax equations and differential-difference calculus*


### Formal Pseudo-Difference Operators, Formal Inverses, and Conjugacy Integrability

`PaperLib.RingTheory.DifferenceRing.PseudoOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/PseudoOperator.lean) · 79 public theorems · 24 definitions · 1,392 lines

This module develops formal Laurent and Taylor pseudo-difference operator rings over an associative unital difference ring `(R, σ)` equipped with a ring automorphism `σ : R ≃+* R`, together with exact two-sided formal inverses and operator conjugacy integrability identities:

- **Formal Taylor pseudo-difference operators (`DifferenceRing.TaylorDiffOp R σ`)**: formal series $\sum_{n \ge n_0} c_n \mathcal{S}^n$ with support bounded below in `ℤ`, carrying the twisted multiplication $(\sum_i p_i \mathcal{S}^i)(\sum_j q_j \mathcal{S}^j) = \sum_{i, j} p_i \sigma^i(q_j) \mathcal{S}^{i+j}$ and a canonical ring isomorphism `DifferenceRing.TaylorDiffOp.equivSkewLaurentSeries` onto `SkewLaurentSeries R σ`.
- **Formal Laurent pseudo-difference operators (`DifferenceRing.LaurentDiffOp R σ`)**: formal series $\sum_{n \le n_1} c_n \mathcal{S}^n$ with support bounded above in `ℤ`, carrying the same twisted multiplication rule and a canonical degree-reversing ring isomorphism `DifferenceRing.LaurentDiffOp.equivTaylor` onto `DifferenceRing.TaylorDiffOp R σ.symm`.
- **Commuting automorphism action (`DifferenceRing.TaylorDiffOp.mapRingHom`, `DifferenceRing.LaurentDiffOp.mapRingHom`)**: for any ring automorphism `τ : R ≃+* R` commuting with `σ`, termwise application of `τ` defines a ring automorphism on both formal pseudo-difference operator rings.
- **Exact two-sided formal inverses of first-order operators (`firstOrderInv`, `localTwoTermInv_mul`)**: closed-form bilateral inverses for $\mathcal{P} = C(X) + C(Y)\mathcal{S}$ in the Laurent regime ($Y \in R^\times$), the Taylor regime ($X \in R^\times$), and the singular local 2-term regime $H \mathcal{S}^{-1} + Z$, together with explicit low-order product expansions.

**Main declarations**

- `DifferenceRing.TaylorDiffOp`, `DifferenceRing.LaurentDiffOp`: formal Taylor and Laurent pseudo-difference operator rings.
- `DifferenceRing.TaylorDiffOp.equivSkewLaurentSeries`, `DifferenceRing.LaurentDiffOp.equivTaylor`: canonical ring isomorphisms.
- `DifferenceRing.TaylorDiffOp.mapRingHom`, `DifferenceRing.LaurentDiffOp.mapRingHom`: termwise commuting automorphism action.
- `DifferenceRing.LaurentDiffOp.firstOrderInv`, `DifferenceRing.LaurentDiffOp.mul_firstOrderInv`, `DifferenceRing.LaurentDiffOp.firstOrderInv_mul`: exact two-sided formal Laurent inverse of $X + Y \mathcal{S}$.
- `DifferenceRing.TaylorDiffOp.firstOrderInv`, `DifferenceRing.TaylorDiffOp.mul_firstOrderInv`, `DifferenceRing.TaylorDiffOp.firstOrderInv_mul`: exact two-sided formal Taylor inverse of $X + Y \mathcal{S}$.
- `DifferenceRing.LaurentDiffOp.localTwoTermInv_mul`, `DifferenceRing.TaylorDiffOp.localTwoTermInv_mul`: exact two-term singular operator left inverse identities.

**Sources**: [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [Dickey 2003](https://doi.org/10.1142/5108), *Soliton Equations and Hamiltonian Systems*; [Kupershmidt 1985](https://openalex.org/W1584393467), *Discrete Lax equations and differential-difference calculus*; [Jordan 1993](https://doi.org/10.1007/bf03025725), *Primitivity in skew Laurent polynomial rings and related rings*; [Ore 1933](https://doi.org/10.2307/1968173), *Theory of Non-Commutative Polynomials*


### The Ritt–Raudenbush Basis Theorem

`PaperLib.RingTheory.DifferenceRing.RittRaudenbush` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/RittRaudenbush.lean) · 26 public theorems · 12 definitions · 1,455 lines

This module proves the characteristic-free **Ritt–Raudenbush Basis Theorem** and ascending chain condition for perfect difference ideals in multivariable difference polynomial rings `MvPolynomial (ι × ℕ) K` (and their difference quotients) over an arbitrary difference field `(K, σ)` (`[Field K]`, `σ : K →+* K`, without any characteristic-zero or inversiveness assumption):

- **Perfect annihilators and zero-divisor shift invariance** (`Ideal.mul_apply_eq_zero_iff_of_isPerfectDifference_bot`, `Ideal.mul_iterate_eq_zero_iff_of_isPerfectDifference_bot`, `Ideal.isPerfectDifference_annihilator`, `Ideal.isPerfectDifference_annihilator_span_singleton`, `Ideal.eq_zero_of_mul_eq_zero_of_mem_perfectClosure`, `Ideal.mul_eq_zero_of_pow_prod_iterate_mul_eq_zero`): whenever `(⊥ : Ideal S).IsPerfectDifference τ`, zero products are invariant under arbitrary iterates of `τ` (`x * (τ^[k]) y = 0 ↔ x * y = 0`), every ideal annihilator `I.annihilator` is a perfect `τ`-difference ideal, and `e * x = 0` together with `x ∈ Ideal.perfectClosure τ {e}` forces `x = 0`.
- **Abstract equivalence between finite perfect bases, ACC, and surjective transfer** (`Ideal.exists_perfectDifference_chain_stabilizes_of_exists_finset`, `Ideal.wellFoundedGT_isPerfectDifference_iff`, `Ideal.exists_finset_perfectClosure_eq_of_surjective`, `Ideal.wellFoundedGT_isPerfectDifference_of_surjective`): in any commutative semiring `(R, σ)`, every perfect `σ`-difference ideal admits a finite perfect basis if and only if `{P : Ideal R // P.IsPerfectDifference σ}` satisfies `WellFoundedGT`, and both properties descend along surjective intertwined ring homomorphisms.
- **Characteristic-free Ritt–Raudenbush Basis Theorem and ACC** (`MvPolynomial.exists_finset_perfectClosure_eq`, `MvPolynomial.wellFoundedGT_perfectDifference`, `MvPolynomial.instWellFoundedGTPerfectDifference`, `MvPolynomial.exists_perfectDifference_chain_stabilizes`, `Ideal.Quotient.exists_finset_perfectClosure_eq`, `Ideal.Quotient.wellFoundedGT_perfectDifference`, `Ideal.Quotient.instWellFoundedGTPerfectDifference`, `Ideal.Quotient.exists_perfectDifference_chain_stabilizes`): for any field `K`, ring endomorphism `σ : K →+* K`, and finite index type `[Finite ι]`, every perfect difference ideal of `MvPolynomial (ι × ℕ) K` (and of any difference quotient `MvPolynomial (ι × ℕ) K ⧸ I`) equals `Ideal.perfectClosure _ E` for a finite subset `E`, and every ascending chain of perfect difference ideals stabilizes.
- **Sharpness and positive-characteristic witnesses** (`MvPolynomial.span_range_jet_zmod_two_perfect_basis_not_fg`, `MvPolynomial.mem_perfectClosure_frob_sum_zmod_two`, `MvPolynomial.isPerfectDifference_span_range_X_nat_rat`, `MvPolynomial.perfectClosure_finset_ne_span_range_X_nat_rat`, `MvPolynomial.not_wellFoundedGT_perfectDifference_nat_rat`): in positive characteristic (`ZMod 2`), the jet augmentation ideal `(X (0, m) | m : ℕ) ⊆ MvPolynomial (Fin 1 × ℕ) (ZMod 2)` fails ordinary finite generation (`¬ P.FG`) yet equals `perfectClosure _ {X (0, 0)}`; conversely, for infinitely many difference variables (`ι = ℕ`), the prime perfect augmentation ideal `(X (i, j) | i, j : ℕ)` in `MvPolynomial (ℕ × ℕ) ℚ` admits no finite perfect basis, demonstrating sharpness of `[Finite ι]`.

**Main declarations**

- `Ideal.mul_iterate_eq_zero_iff_of_isPerfectDifference_bot`, `Ideal.isPerfectDifference_annihilator`, `Ideal.isPerfectDifference_annihilator_span_singleton`, `Ideal.eq_zero_of_mul_eq_zero_of_mem_perfectClosure`: perfect annihilator criterion.
- `Ideal.wellFoundedGT_isPerfectDifference_iff`, `Ideal.exists_finset_perfectClosure_eq_of_surjective`: equivalence between finite perfect bases and ACC on perfect difference ideals, plus surjective transfer.
- `MvPolynomial.exists_finset_perfectClosure_eq`, `MvPolynomial.wellFoundedGT_perfectDifference`, `MvPolynomial.exists_perfectDifference_chain_stabilizes`: characteristic-free Ritt–Raudenbush Basis Theorem and ACC on `MvPolynomial (ι × ℕ) K`.
- `Ideal.Quotient.exists_finset_perfectClosure_eq`, `Ideal.Quotient.wellFoundedGT_perfectDifference`, `Ideal.Quotient.exists_perfectDifference_chain_stabilizes`: Ritt–Raudenbush theorem on difference quotient algebras.
- `MvPolynomial.span_range_jet_zmod_two_perfect_basis_not_fg`, `MvPolynomial.perfectClosure_finset_ne_span_range_X_nat_rat`, `MvPolynomial.not_wellFoundedGT_perfectDifference_nat_rat`: characteristic-`2` non-Noetherian witness and infinite-variable counterexample.

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Ritt & Raudenbush 1939](https://doi.org/10.1090/s0002-9947-1939-0000605-4), *Ideal Theory and Algebraic Difference Equations*


### Simple Difference Rings, Maximal Difference Ideals, and Polynomial Shifts

`PaperLib.RingTheory.DifferenceRing.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/Simple.lean) · 55 public theorems · 4 definitions · 871 lines

This module develops the foundational theory of simple difference rings, maximal difference ideals, fields of constants, polynomial shift simplicity, Artin--Schreier characteristic-$p$ obstructions, and finite cyclic-shift product rings over canonical ring endomorphisms `σ : R →+* R` and automorphisms `σ : R ≃+* R`:

- **Simple difference rings, maximal difference ideals, and cyclic shifts** (`RingHom.IsSimpleDifferenceRing`, `Ideal.IsMaximalDifference`, `Pi.cyclicShiftEquiv`): simplicity over general associative unital semirings, maximal proper difference ideals, equivalence invariance (`RingEquiv.isSimpleDifferenceRing_iff`, `RingEquiv.isMaximalDifference_comap_iff`), Zorn existence above any proper difference ideal (`Ideal.exists_le_isMaximalDifference`), and the quotient simplicity criterion (`Ideal.Quotient.isSimpleDifferenceRing_differenceEndo_iff`).
- **Automatic injectivity, reducedness, and field of constants** (`RingHom.IsSimpleDifferenceRing.injective`, `RingHom.IsSimpleDifferenceRing.isReduced`, `RingHom.IsSimpleDifferenceRing.isField_eqLocus`): every commutative simple difference ring has injective endomorphism, reflexive difference ideals, trivial nilradical, and a field of $\sigma$-fixed constants `σ.eqLocus (RingHom.id R)`.
- **Polynomial unit shift simplicity, Artin--Schreier obstruction, and cyclic products** (`Polynomial.shiftEquiv`, `Polynomial.isSimpleDifferenceRing_shiftEquiv`, `Polynomial.not_isSimpleDifferenceRing_shiftEquiv_of_charP`, `Pi.isSimpleDifferenceRing_cyclicShiftEquiv`): over a characteristic-zero field $K$, $(K[X], X \mapsto X + 1)$ is an inversive simple difference integral domain even though $K[X]$ is not a field; in prime characteristic $p$, $(X^p - X)$ is a proper nonzero difference ideal obstructing simplicity; and for $n \ge 1$, $(K^{\mathbb{Z}/n\mathbb{Z}}, \tau_{\mathrm{cyc}})$ is Noetherian, inversive, and simple (yet not an integral domain for $n = 2$).

**Main declarations**

- `RingHom.IsSimpleDifferenceRing`, `Ideal.IsMaximalDifference`, `Pi.cyclicShiftEquiv`: simple difference rings, maximal difference ideals, and cyclic-shift automorphisms on `ZMod n → R`.
- `Ideal.exists_le_isMaximalDifference`, `Ideal.exists_isMaximalDifference`, `Ideal.Quotient.isSimpleDifferenceRing_differenceEndo_iff`: Zorn existence of maximal difference ideals and quotient simplicity criterion.
- `RingHom.IsSimpleDifferenceRing.injective`, `RingHom.IsSimpleDifferenceRing.isReflexiveDifference`, `RingHom.IsSimpleDifferenceRing.isReduced`, `RingHom.IsSimpleDifferenceRing.isUnit_of_eq`, `RingHom.IsSimpleDifferenceRing.isField_eqLocus`: structural invariants and constant field of a commutative simple difference ring.
- `Polynomial.shiftEquiv`, `Polynomial.isSimpleDifferenceRing_shiftEquiv`, `Polynomial.not_isSimpleDifferenceRing_shiftEquiv_of_charP`, `Pi.isSimpleDifferenceRing_cyclicShiftEquiv`, `Pi.not_isDomain_zmod_two`: polynomial shift simplicity in characteristic zero, Artin--Schreier obstruction in characteristic $p$, and finite cyclic-shift product simplicity.

**Sources**: [van der Put & Singer 1997](https://doi.org/10.1007/bfb0096118), *Galois Theory of Difference Equations*; [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*


### Well-Mixed Difference Ideals, Prime Representations, and Annihilators

`PaperLib.RingTheory.DifferenceRing.WellMixed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/DifferenceRing/WellMixed.lean) · 116 public theorems · 5 definitions · 1,340 lines

This module develops the ideal-theoretic theory of well-mixed difference ideals and rings over canonical ring endomorphisms `σ : R →+* R`, building on `PaperLib.RingTheory.DifferenceRing.Ideal`:

- **Well-mixed difference ideals and endomorphisms** (`Ideal.IsWellMixedDifference`, `RingHom.IsWellMixedDifference`): difference ideals $I \subseteq R$ satisfying $a b \in I \implies a \sigma(b) \in I$, shifted product stability, lattice and contraction closure, primality sufficiency (`Ideal.isWellMixedDifference_of_isPrime`), and quotient characterizations (`Ideal.Quotient.isWellMixedDifference_bot_differenceEndo_iff`, `Ideal.Quotient.isWellMixedDifference_comap_mk_iff`).
- **Perfectness decomposition** (`Ideal.isPerfectDifference_iff_isRadical_and_isWellMixed_and_isReflexive`): an ideal is a perfect $\sigma$-difference ideal if and only if it is radical, well-mixed $\sigma$-difference, and reflexive $\sigma$-difference.
- **Radical well-mixed closure and perfect closure** (`Ideal.wellMixedClosure`, `Ideal.perfectClosure`): closure APIs, span/difference-span/radical absorption, covariant image bounds, surjective contraction correspondence (`Ideal.comap_wellMixedClosure_of_surjective`, `Ideal.comap_perfectClosure_of_surjective`), directed union stability, and finitarity (`Ideal.wellMixedClosure_eq_biSup_finset`, `Ideal.perfectClosure_eq_biSup_finset`).
- **Hrushovski's prime difference ideal representation** (`Ideal.isDifference_of_mem_minimalPrimes`, `Ideal.IsWellMixedDifference.eq_sInf_isPrime`, `Ideal.wellMixedClosure_eq_sInf_isPrime`): minimal primes over a radical well-mixed difference ideal (and minimal primes of a reduced well-mixed difference ring) are difference ideals, so every radical well-mixed difference ideal is an intersection of prime difference ideals.
- **Reflexive-closure realization and product-intersection laws** (`Ideal.perfectClosure_ideal_eq_reflexiveClosure`, `Ideal.perfectClosure_eq_reflexiveClosure_wellMixedClosure`, `Ideal.wellMixedClosure_inf_eq_image2_mul`, `Ideal.perfectClosure_inf_eq_image2_mul`): `perfectClosure σ U` equals the reflexive closure $\bigsqcup_{m \in \mathbb{N}} \sigma^{-m}(W)$ of `W = wellMixedClosure σ U`, and binary intersections of closures equal closures of products.
- **Annihilators and separation witnesses** (`RingHom.IsWellMixedDifference.isWellMixedDifference_annihilator`, `Ideal.isRadical_annihilator`, `RingHom.IsWellMixedDifference.eq_zero_of_mul_eq_zero_of_mem_wellMixedClosure`, `Ideal.not_isWellMixedDifference_bot_prodComm_rat`, `Ideal.perfectClosure_empty_polyRatEvalZeroEndo`): annihilator ideals in reduced well-mixed difference rings are radical and well-mixed, forcing $x = 0$ whenever $e x = 0$ and $x \in \mathrm{wellMixedClosure}\,\sigma\,\{e\}$, alongside separation witnesses on $\mathbb{Q} \times \mathbb{Q}$ and $\mathbb{Q}[X]$.

**Main declarations**

- `Ideal.IsWellMixedDifference`, `RingHom.IsWellMixedDifference`, `Ideal.isWellMixedDifference_of_isPrime`, `Ideal.isPerfectDifference_iff_isRadical_and_isWellMixed_and_isReflexive`.
- `Ideal.wellMixedClosure`, `Ideal.perfectClosure`, `Ideal.comap_wellMixedClosure_of_surjective`, `Ideal.comap_perfectClosure_of_surjective`, `Ideal.wellMixedClosure_eq_biSup_finset`, `Ideal.perfectClosure_eq_biSup_finset`.
- `Ideal.isDifference_of_mem_minimalPrimes`, `Ideal.IsWellMixedDifference.eq_sInf_isPrime`, `Ideal.wellMixedClosure_eq_sInf_isPrime`, `Ideal.perfectClosure_eq_reflexiveClosure_wellMixedClosure`, `Ideal.wellMixedClosure_inf_eq_image2_mul`, `Ideal.perfectClosure_inf_eq_image2_mul`.
- `RingHom.IsWellMixedDifference.isWellMixedDifference_annihilator`, `RingHom.IsWellMixedDifference.eq_zero_of_mul_eq_zero_of_mem_wellMixedClosure`, `RingHom.polyRatEvalZeroEndo`.

**Sources**: [Levin 2008](https://doi.org/10.1007/978-1-4020-6947-5), *Difference Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Ritt & Raudenbush 1939](https://doi.org/10.1090/s0002-9947-1939-0000605-4), *Ideal Theory and Algebraic Difference Equations*; [Wang 2017](https://doi.org/10.1080/00927872.2017.1392541), *Finite basis for radical well-mixed difference ideals generated by binomials*


