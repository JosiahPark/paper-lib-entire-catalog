# Submodule

Area `PaperLib.RingTheory.Submodule` of DeepMind's PaperLib: 14 modules, 587 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cancellation` | 8 | Cancellation Modules and El-Bast–Smith Theorems for Multiplication Modules |
| `ColonLocalization` | 18 | Fraction Membership and Colon Ideals under Module Localization |
| `Comultiplication` | 17 | Comultiplication Modules, Double Annihilator Condition, and Essential Submodules |
| `EssentialSocle` | 32 | Singular Submodule Equivalences, Quotient Essentiality, Idempotents, and Essential Socle |
| `FreePrime` | 53 | Prime, Maximal, and Hyperplane Submodules of Free Modules $R^n$ |
| `Localization` | 36 | Localization, Contraction, and Poset Correspondences for Primary, Prime, and Semiprime Submodules |
| `MinimalGenerators` | 39 | Inclusion-Minimal Generating Sets of Submodules and Ideals |
| `Multiplication` | 68 | Multiplication Modules, Submodule Products, and Valuation Modules |
| `NoncommPrime` | 50 | Noncommutative Prime Submodules, One-Sided Prime Ideals, and Prime Modules |
| `Primary` | 73 | Primary Submodules, the Prime–Primary–Semiprime Hierarchy, and Separating `ℤ`-Witnesses |
| `Prime` | 77 | Colon Ideals, Prime, Semiprime, and Weakly Primary Submodules |
| `PrimeRadical` | 26 | Prime Radical Lattice Identities, Transfer Laws, and Multiplication Colon Formulas |
| `Superfluous` | 24 | Relative Superfluity, Completely Irreducible Submodules, and Prime Modules |
| `TwoAbsorbing` | 66 | 2-Absorbing Ideals and Submodules |

### Cancellation Modules and El-Bast–Smith Theorems for Multiplication Modules

`PaperLib.RingTheory.Submodule.Cancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Cancellation.lean) · 8 public theorems · 1 definitions · 264 lines

Building on `PaperLib.RingTheory.Submodule.Multiplication` (`Module.IsMultiplication`) and `PaperLib.RingTheory.Submodule.Superfluous` (`Module.IsPrime`), this module develops cancellation modules and El-Bast–Smith's structural theorems over commutative semirings and rings:

1. **Cancellation modules** (`Module.IsCancellation`): `R`-modules `M` for which `I • (⊤ : Submodule R M) = J • (⊤ : Submodule R M)` implies `I = J` for all ideals `I, J`.
2. **El-Bast–Smith direct summand annihilator theorem** (`Submodule.annihilator_sup_eq_top_of_isCompl_of_isMultiplication`): if `M = N ⊕ K` is a multiplication module with `N, K` finitely generated, then `N.annihilator ⊔ K.annihilator = ⊤`.
3. **El-Bast–Smith cancellation theorem**: every finitely generated faithful multiplication module over a commutative ring satisfies `I • ⊤ ≤ J • ⊤ → I ≤ J` (`Module.IsMultiplication.le_of_smul_top_le_of_finite_of_faithfulSMul`) and is therefore a cancellation module (`Module.IsMultiplication.isCancellation_of_finite_of_faithfulSMul`).
4. **Domain prime-module theorem**: every nontrivial faithful multiplication module over an integral domain is a prime module (`Module.IsPrime.of_isMultiplication_of_faithfulSMul_of_isDomain`).

**Main declarations**

- `Module.IsCancellation`, `Module.isCancellation_def`, `Module.isCancellation_iff`.
- `Submodule.annihilator_sup_eq_top_of_isCompl_of_isMultiplication`.
- `Module.IsMultiplication.le_of_smul_top_le_of_finite_of_faithfulSMul`, `Module.IsMultiplication.isCancellation_of_finite_of_faithfulSMul`.
- `Module.IsPrime.of_isMultiplication_of_faithfulSMul_of_isDomain`.
- `Module.isCancellation_int`, `Module.not_isCancellation_zmod_two`.

**Literature-linked results**

- *theorem, exact match* — Comaximality of direct-summand annihilators in finitely generated multiplication modules and El-Bast--Smith theorem that every finitely generated faithful multiplication module is a cancellation module. (8 declarations; El-Bast & Smith 1988; Smith 1988; Barnard 1981)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [El-Bast & Smith 1988](https://doi.org/10.1080/00927878808823601), *Multiplication modules*; [Smith 1988](https://doi.org/10.1007/bf01187738), *Some remarks on multiplication modules*; [Barnard 1981](https://doi.org/10.1016/0021-8693(81)90112-5), *Multiplication modules*


### Fraction Membership and Colon Ideals under Module Localization

`PaperLib.RingTheory.Submodule.ColonLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/ColonLocalization.lean) · 18 public theorems · 0 definitions · 312 lines

This module develops fraction and image membership criteria for localized submodules `Submodule.localized'`, compatibility of ideal radicals and full-module colon ideals `(P.colon Set.univ)` with ring and module localization (including equality for finitely generated modules), colon ideals of contracted submodules along localization maps, disjointness criteria from the localizing submonoid, and concrete non-vacuity witnesses on `ℤ` localized at powers of `3`.

**Main declarations**

- `Ideal.disjoint_radical_iff`: `I.radical` is disjoint from a submonoid `U` if and only if `I` is disjoint from `U`.
- `Submodule.localized'_radical_eq`: localizing `I.radical` along `Algebra.linearMap R S` commutes with `Ideal.radical`.
- `Submodule.mk'_mem_localized'_of_mem`, `Submodule.apply_mem_localized'_of_mem`, `Submodule.mk'_mem_localized'_iff`, `Submodule.apply_mem_localized'_iff`, `Submodule.localized'_eq_top_iff`: fraction membership, image membership, and `⊤`-characterization for `P.localized' S U f`.
- `Submodule.localized'_colon_univ_le`, `Submodule.colon_univ_localized'`, `Submodule.localized'_radical_colon_univ_le`, `Submodule.radical_colon_univ_localized'`: comparison and `[Module.Finite R M]` commutation of `(P.colon Set.univ)` and its radical with localization.
- `Submodule.disjoint_colon_univ_of_localized'_ne_top`, `Submodule.localized'_ne_top_iff_disjoint_colon_univ_of_finite`: disjointness of `P.colon Set.univ` from `U` when `P.localized' S U f ≠ ⊤`, and equivalence under `[Module.Finite R M]`.
- `Submodule.colon_univ_comap_restrictScalars`, `Submodule.radical_colon_univ_comap_restrictScalars`, `Submodule.disjoint_colon_univ_comap_restrictScalars_of_ne_top`: colon ideal, radical, and submonoid-disjointness identities for contractions `(Q'.restrictScalars R).comap f`.
- `Submodule.localized_span_two_powers_three_ne_top`, `Submodule.localized_span_three_powers_three_eq_top`: concrete `ℤ`-witnesses localized at `Submonoid.powers (3 : ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Commutation of Ideal.radical with ring localization, inclusion and finite-generation equality S^{-1}(N :_R M) = (S^{-1} N :_{S^{-1} R} S^{-1} M), and disjointness criteria for proper localized submodules. (18 declarations; Matsumura 1987; Atiyah & Macdonald 1969; Bourbaki 1989; Lu 1984)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lu 1984](https://openalex.org/W218555916), *Prime Submodules of Modules*


### Comultiplication Modules, Double Annihilator Condition, and Essential Submodules

`PaperLib.RingTheory.Submodule.Comultiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Comultiplication.lean) · 17 public theorems · 4 definitions · 300 lines

This module develops the annihilator submodule Galois correspondence, comultiplication modules (`Module.IsComultiplication`), the double annihilator condition (`Module.SatisfiesDoubleAnnihilator`), strong comultiplication modules (`Module.IsStrongComultiplication`), and Wang–Liu's essentiality theorem (`Module.IsStrongComultiplication.isEssential_of_isSuperfluous_annihilator`): in a strong comultiplication module, every submodule whose annihilator is superfluous in `R` is essential in `M`.

**Main declarations**

- `Submodule.annihilatorSubmodule`, `Submodule.annihilatorSubmodule_def`, `Submodule.mem_annihilatorSubmodule_iff`, `Submodule.annihilatorSubmodule_top`, `Submodule.annihilatorSubmodule_bot`, `Submodule.annihilatorSubmodule_sup`, `Submodule.annihilatorSubmodule_le_annihilatorSubmodule`, `Submodule.le_annihilatorSubmodule_annihilator`, `Submodule.le_annihilator_annihilatorSubmodule`.
- `Module.IsComultiplication`, `Module.isComultiplication_def`, `Module.isComultiplication_iff`, `Module.IsComultiplication.eq_annihilatorSubmodule_annihilator`, `Module.SatisfiesDoubleAnnihilator`, `Module.satisfiesDoubleAnnihilator_def`, `Module.satisfiesDoubleAnnihilator_iff`, `Module.IsStrongComultiplication`, `Module.isStrongComultiplication_iff`, `Module.IsStrongComultiplication.isEssential_of_isSuperfluous_annihilator`.
- `Module.isStrongComultiplication_zmod_four`, `Module.not_isComultiplication_int`: concrete `[Nontrivial]` positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Order-reversing Galois connection between ideals and submodules via annihilators, characterization N = (0 :_M Ann_R(N)) of comultiplication modules, and essentiality of submodules with superfluous annihilators. (17 declarations; Ansari-Toroghy & Farshadifar 2007; Anderson & Fuller 1992; Lam 1999)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Ansari-Toroghy & Farshadifar 2007](https://doi.org/10.11650/twjm/1500404812), *The dual notion of multiplication modules*


### Singular Submodule Equivalences, Quotient Essentiality, Idempotents, and Essential Socle

`PaperLib.RingTheory.Submodule.EssentialSocle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/EssentialSocle.lean) · 32 public theorems · 1 definitions · 491 lines

Let `R` be a semiring or associative unital ring and let `M` be a left `R`-module. Building on `Module.singularSubmodule` and `Module.IsNonsingular` from `PaperLib.RingTheory.OreLocalization.NonsingularModule.Singular`, together with `TauCeti.IsEssential` from `TauCeti.Algebra.Module.Submodule.Essential` and `TauCeti.socle` from `PaperLib.RingTheory.SimpleModule.Socle`, this module establishes functoriality and quotient criteria for singular submodules (`Module.singularSubmodule R M = ⊤`), vanishing of singular idempotents, finite-infimum and colon-ideal preservation of essentiality, and the essential-infimum and cyclic-submodule characterizations of the module socle:

- **Functorial equivalences and full-singularity closure**: every `R`-linear equivalence `e : M ≃ₗ[R] N` maps `Module.singularSubmodule R M` onto `Module.singularSubmodule R N` (`LinearEquiv.map_singularSubmodule`) and induces `LinearEquiv.singularSubmoduleEquiv`; full singularity (`Module.singularSubmodule R M = ⊤`) is characterized elementwise (`Module.singularSubmodule_eq_top_iff`) and passes along injective and surjective linear maps, submodules, quotients, and linear equivalences.
- **Quotient essentiality, nonsingularity over domains, and singular idempotents**: for a left ideal `I : Ideal R`, `TauCeti.IsEssential I ↔ Module.singularSubmodule R (R ⧸ I) = ⊤` (`Ideal.isEssential_iff_singularSubmodule_quotient_eq_top`); nonsingular modules admit no nonzero submodules with top singular submodule (`Module.IsNonsingular.singularSubmodule_ne_top_of_ne_bot`); torsion-free modules over domains are nonsingular (`Module.isNonsingular_of_isTorsionFree`); and every idempotent in the left or right singular ideal vanishes (`IsIdempotentElem.eq_zero_of_mem_singularSubmodule`, `IsIdempotentElem.eq_zero_of_mem_singularSubmodule_mulOpposite`).
- **Finite intersections, colon ideals, and essential socles**: `TauCeti.IsEssential` is closed under `Finset.inf`, finite `iInf`/`biInf`, singleton colons `N.colon {m}`, and—over finitely generated modules `[Module.Finite R M]`—full colons `N.colon Set.univ` (`Submodule.isEssential_finsetInf`, `Submodule.isEssential_colon_univ`), is characterized by nontrivial intersection with nonzero cyclic submodules (`Submodule.isEssential_iff_forall_span_singleton_inter_ne_bot`), and satisfies `TauCeti.socle R M = sInf {E : Submodule R M | TauCeti.IsEssential E}` (`Module.socle_eq_sInf_isEssential`) and the cyclic simple-submodule criterion for essential socles (`Module.isEssential_socle_iff_forall_span_singleton_exists_simple`).

**Main declarations**

- `LinearEquiv.map_singularSubmodule`, `LinearEquiv.singularSubmoduleEquiv`: preservation of `Module.singularSubmodule` and induced `R`-linear equivalence along `M ≃ₗ[R] N`.
- `Module.singularSubmodule_eq_top_iff`, `Module.singularSubmodule_eq_top_of_injective`, `Submodule.singularSubmodule_eq_top`, `Module.singularSubmodule_eq_top_of_surjective`, `Submodule.Quotient.singularSubmodule_eq_top`, `LinearEquiv.singularSubmodule_eq_top_iff`: elementwise and functorial closure properties of `Module.singularSubmodule R M = ⊤`.
- `Ideal.singularSubmodule_quotient_eq_top_of_isEssential`, `Ideal.isEssential_iff_singularSubmodule_quotient_eq_top`, `Module.singularSubmodule_int_zmod_eq_top`: characterization of essential left ideals `I : Ideal R` via `Module.singularSubmodule R (R ⧸ I) = ⊤` and torsion witness `ZMod n` over `ℤ`.
- `Module.IsNonsingular.singularSubmodule_ne_top_of_ne_bot`, `Module.IsNonsingular.singularSubmodule_ne_top`, `Module.isNonsingular_of_isTorsionFree`, `IsIdempotentElem.eq_zero_of_mem_singularSubmodule`, `IsIdempotentElem.eq_zero_of_mem_singularSubmodule_mulOpposite`: disjointness between nonsingular and nonzero fully singular modules, torsion-free nonsingularity, and vanishing of singular idempotents.
- `Submodule.isEssential_finsetInf`, `Submodule.isEssential_finsetInf_iff`, `Submodule.isEssential_iInf_of_finite`, `Submodule.isEssential_iInf_iff_of_finite`, `Submodule.isEssential_biInf_iff_of_finite`, `Submodule.isEssential_colon_singleton`, `Submodule.isEssential_colon_univ`: finite-infimum and colon-ideal preservation of essentiality.
- `Submodule.isEssential_iff_forall_span_singleton_inter_ne_bot`, `Module.socle_eq_sInf_isEssential`, `Module.isEssential_socle_iff_forall_span_singleton_exists_simple`: cyclic essentiality criterion, infimum-of-essentials formula for `TauCeti.socle`, and cyclic essential-socle characterization.

**Literature-linked results**

- *theorem, exact match* — Preservation of singularSubmodule under linear equivalences, full-singularity quotient criteria, vanishing of singular idempotents, colon-ideal essentiality, and Beidar--Kasch equality soc(M) = inf {E &lt;= M | E essential}. (32 declarations; Goldie 1964; Lam 1999; Anderson & Fuller 1992; Stenström 1975)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Goldie 1964](https://doi.org/10.1016/0021-8693(64)90023-7), *Torsion-free modules and rings*


### Prime, Maximal, and Hyperplane Submodules of Free Modules $R^n$

`PaperLib.RingTheory.Submodule.FreePrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/FreePrime.lean) · 53 public theorems · 9 definitions · 1,368 lines

This module develops the explicit theory of prime submodules, maximal submodules, and hyperplane submodules in finitely generated free modules $\iota \to R$, over noncommutative rings where applicable and over commutative rings and Jacobson/polynomial rings:

- **Hyperplane submodules `Submodule.rowHyperplane`**: for an ideal $\mathfrak{a} \le R$ and a weight vector $u : \iota \to R$, the left submodule $C_{\mathfrak{a}, u} = \{r : \iota \to R \mid \sum_i r_i u_i \in \mathfrak{a}\}$ over any semiring $R$, together with its colon ideal $(C_{\mathfrak{p}, u} : R^\iota) = \mathfrak{p}$ and primality when $\mathfrak{p}$ is prime and $u \notin \mathfrak{p}^\iota$.
- **Prime saturation `Submodule.primeSaturation` and classification of $\mathfrak{p}$-prime submodules**: for a proper prime ideal $\mathfrak{p}$ of a commutative ring $R$ with field of fractions $k = \mathrm{Frac}(R / \mathfrak{p})$ and canonical map `Submodule.piPrimeFractionMap p ι : (ι → R) →ₛₗ[primeFractionRingHom p] (ι → k)`, an explicit order isomorphism `Submodule.primeSubmoduleOrderIsoSubspace` between $\mathfrak{p}$-prime submodules of $\iota \to R$ and proper $k$-subspaces of $\iota \to k$ (`Finite ι`), the saturation formula `Submodule.comap_span_image_piPrimeFractionMap`, and the characterization of $K(N, \mathfrak{p})$ as the infimum (and, when proper, the least element) of all $\mathfrak{p}$-prime submodules containing $N$.
- **Maximal $\mathfrak{p}$-prime submodules, general coatoms, and Jacobson rings**: the hyperplane characterizations `Submodule.maximal_isPrime_colon_univ_iff_eq_rowHyperplane` and `Submodule.isCoatom_iff_exists_rowHyperplane` (the latter valid over arbitrary associative rings $R$), together with `Submodule.eq_sInf_maximal_isPrime_colon_univ` and `Submodule.IsPrime.eq_sInf_isCoatom_of_isJacobsonRing`.
- **Affine polynomial rings and quotients over algebraically closed fields**: `MvPolynomial.rowEvaluationSubmodule` and `MvPolynomial.quotientRowEvaluationSubmodule`, explicit evaluation descriptions of coatoms and prime-as-coatom-intersection theorems in $\iota \to k[X_\sigma]$ and $\iota \to (k[X_\sigma] / J)$.

**Main declarations**

- `Submodule.rowHyperplane`, `Submodule.mem_rowHyperplane`, `Submodule.ideal_smul_top_eq_pi_univ`, `Submodule.rowHyperplane_colon_univ_eq`, `Submodule.isPrime_rowHyperplane`.
- `Submodule.primeFractionRingHom`, `Submodule.piPrimeFractionMap`, `Submodule.primeSaturation`, `Submodule.mem_primeSaturation`, `Submodule.comap_span_image_piPrimeFractionMap`, `Submodule.primeSubmoduleOrderIsoSubspace`, `Submodule.primeSaturation_eq_sInf`, `Submodule.isLeast_primeSaturation`.
- `Submodule.maximal_isPrime_colon_univ_iff_eq_rowHyperplane`, `Submodule.eq_sInf_maximal_isPrime_colon_univ`, `Submodule.isCoatom_iff_exists_rowHyperplane`, `Submodule.IsPrime.eq_sInf_isCoatom_of_isJacobsonRing`.
- `MvPolynomial.rowEvaluationSubmodule`, `MvPolynomial.isCoatom_rowEvaluationSubmodule`, `Submodule.isCoatom_mvPolynomial_iff_exists_rowEvaluationSubmodule`, `Submodule.IsPrime.eq_sInf_isCoatom_mvPolynomial`, `MvPolynomial.quotientEvalRingHom`, `MvPolynomial.quotientRowEvaluationSubmodule`, `MvPolynomial.isCoatom_quotient_iff`.
- `Submodule.exists_isPrime_fin_two_int`, `Submodule.exists_primeSaturation_eq_top_int`.

**Literature-linked results**

- *theorem, exact match* — Primality of rowHyperplane(p, u) when u notin p^n, order isomorphism between p-prime submodules of R^n and proper subspaces of k(p)^n, and maximal-submodule correspondence over Jacobson rings. (53 declarations; Lu 1984; Matsumura 1987; Eisenbud 1995; Lam 1999)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lu 1984](https://openalex.org/W218555916), *Prime Submodules of Modules*


### Localization, Contraction, and Poset Correspondences for Primary, Prime, and Semiprime Submodules

`PaperLib.RingTheory.Submodule.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Localization.lean) · 36 public theorems · 2 definitions · 681 lines

For a module `M` over a commutative semiring `R`, a multiplicative submonoid `U : Submonoid R`, a ring localization `S` of `R` at `U`, and a module localization map `f : M →ₗ[R] N` at `U`, this module establishes the saturation, localization, contraction, and inclusion-preserving poset order isomorphism theorems for primary submodules (`Submodule.IsPrimary`), prime submodules (`Submodule.IsPrime`), and semiprime submodules (`Submodule.IsSemiprime`).

**Main declarations**

- `Submodule.localized'_comap_restrictScalars`: localizing the contraction `(Q'.restrictScalars R).comap f` recovers `Q'`.
- `Submodule.IsPrimary.mk'_mem_localized'_iff`, `Submodule.IsPrimary.apply_mem_localized'_iff`, `Submodule.IsPrimary.comap_restrictScalars_localized'_eq`: `U`-saturation of primary submodules whose radical colon ideal is disjoint from `U`.
- `Submodule.IsPrimary.localized'_ne_top_of_disjoint_radical_colon_univ`, `Submodule.IsPrimary.localized'_ne_top_iff_disjoint_radical_colon_univ`, `Submodule.IsPrimary.localized'_ne_top_iff_disjoint_colon_univ`, `Submodule.IsPrimary.isPrimary_localized'`, `Submodule.IsPrimary.radical_colon_univ_localized'_eq`: properness criteria, primary preservation, and finiteness-free radical-colon commutation under localization.
- `Submodule.IsPrimary.comap_restrictScalars`, `Submodule.IsPrimary.disjoint_radical_colon_univ_comap_restrictScalars`, `Submodule.primaryLocalizedOrderIso`: contraction of primary submodules and canonical poset order isomorphism between primary submodules of `M` with radical colon disjoint from `U` and primary submodules of `N`.
- `Submodule.IsPrime.mk'_mem_localized'_iff`, `Submodule.IsPrime.apply_mem_localized'_iff`, `Submodule.IsPrime.comap_restrictScalars_localized'_eq`, `Submodule.IsPrime.localized'_ne_top_iff_disjoint_colon_univ`, `Submodule.IsPrime.isPrime_localized'`, `Submodule.IsPrime.colon_univ_localized'_eq`, `Submodule.IsPrime.comap_restrictScalars`, `Submodule.IsPrime.disjoint_colon_univ_comap_restrictScalars`, `Submodule.primeLocalizedOrderIso`: saturation, localization, finiteness-free colon commutation, contraction, and poset order isomorphism for prime submodules.
- `Submodule.IsSemiprime.comap_restrictScalars`, `Submodule.IsSemiprime.disjoint_colon_univ_comap_restrictScalars`, `Submodule.IsSemiprime.isSemiprime_localized'_of_ne_top`, `Submodule.IsSemiprime.isSemiprime_localized'_iff_ne_top`, `Submodule.IsSemiprime.isSemiprime_localized'_iff_disjoint_colon_univ`: contraction and localization laws for semiprime submodules.
- `Submodule.isPrimary_localized_span_four_powers_three`, `Submodule.isPrime_localized_span_two_powers_three`, `Submodule.localized_span_two_powers_three_ne_bot`, `Submodule.localized_span_two_powers_two_eq_top`, `Submodule.not_isPrime_localized_span_two_powers_two`, `Submodule.not_isPrimary_localized_span_four_powers_two`: concrete primary, prime, non-collapse, and collapse sharpness witnesses in `ℤ` localized at `Submonoid.powers (3 : ℤ)` and `Submonoid.powers (2 : ℤ)`.

**Literature-linked results**

- *theorem, exact match* — Exact saturation equality S^{-1} N cap M = N and radical-colon commutation for U-disjoint primary and prime submodules, inducing inclusion-preserving bijections across module localization. (36 declarations; Lu 1984; Matsumura 1987; Atiyah & Macdonald 1969; Bourbaki 1989)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lu 1984](https://openalex.org/W218555916), *Prime Submodules of Modules*


### Inclusion-Minimal Generating Sets of Submodules and Ideals

`PaperLib.RingTheory.Submodule.MinimalGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/MinimalGenerators.lean) · 39 public theorems · 2 definitions · 775 lines

This module develops reusable infrastructure for inclusion-minimal (irredundant) generating sets of submodules over semirings and ideals in rings, establishing proper-subset characterizations, invariance under linear and ring equivalences, finiteness over finitely generated and Noetherian modules, finite minimal extraction, span-rank bounds, linear independence over base fields, submodule/linear-map/ring-homomorphism separation criteria, minimal generation of the unit ideal by dual products of pairwise coprime non-units, and irreducible-divisor factorizations over principal ideal domains. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Submodule.IsMinimalGeneratingSet`: predicate stating that no `x ∈ S` lies in `Submodule.span R (S \ {x})`.
- `PaperLib.Submodule.IsMinimalGeneratingSetFor`: predicate stating that `Submodule.span R S = p` and `S` is an inclusion-minimal generating set over `R`.

**Main results**

- `PaperLib.Submodule.isMinimalGeneratingSet_iff`, `PaperLib.Submodule.isMinimalGeneratingSet_iff_forall_ssubset`, `PaperLib.Submodule.isMinimalGeneratingSet_iff_forall_subset_span_eq`: proper-subset and subset-rigidity characterizations of inclusion-minimal generating sets.
- `PaperLib.Submodule.isMinimalGeneratingSetFor_iff`, `PaperLib.Submodule.IsMinimalGeneratingSetFor.span_eq`, `PaperLib.Submodule.IsMinimalGeneratingSetFor.isMinimalGeneratingSet`: basic projections for minimal generating sets of a given submodule.
- `PaperLib.Submodule.isMinimalGeneratingSet_empty`, `PaperLib.Submodule.IsMinimalGeneratingSet.zero_notMem`, `PaperLib.Submodule.isMinimalGeneratingSet_singleton_iff`, `PaperLib.Submodule.IsMinimalGeneratingSet.subset`: structural properties of minimal generating sets.
- `PaperLib.Submodule.IsMinimalGeneratingSet.image_linearEquiv`, `PaperLib.Submodule.isMinimalGeneratingSet_image_linearEquiv_iff`, `PaperLib.Submodule.IsMinimalGeneratingSet.image_ringEquiv`, `PaperLib.Submodule.isMinimalGeneratingSet_image_ringEquiv_iff`: invariance under linear equivalences and ring isomorphisms.
- `PaperLib.Submodule.IsMinimalGeneratingSet.finite_of_fg`, `PaperLib.Submodule.IsMinimalGeneratingSet.finite_of_isNoetherian`, `PaperLib.Submodule.FG.exists_finset_subset_isMinimalGeneratingSetFor`, `PaperLib.Submodule.IsMinimalGeneratingSetFor.spanRank_le_card`, `PaperLib.Submodule.IsMinimalGeneratingSetFor.spanFinrank_le_ncard`: finiteness, minimal finite extraction from spanning sets, and span-rank comparison bounds.
- `PaperLib.LinearIndepOn.isMinimalGeneratingSet`, `PaperLib.Submodule.IsMinimalGeneratingSet.linearIndepOn`: sufficiency of linear independence over nontrivial semirings, and `K`-linear independence of minimal ideal generating sets in any `K`-algebra over a field `K`.
- `PaperLib.Submodule.isMinimalGeneratingSet_image_of_exists_submodule`, `PaperLib.Submodule.isMinimalGeneratingSet_range_of_exists_submodule`, `PaperLib.Submodule.isMinimalGeneratingSet_finsetImage_of_exists_submodule`, `PaperLib.Submodule.isMinimalGeneratingSet_image_of_exists_linearMap`, `PaperLib.Submodule.isMinimalGeneratingSet_range_of_exists_linearMap`, `PaperLib.Submodule.isMinimalGeneratingSet_finsetImage_of_exists_linearMap`, `PaperLib.Ideal.isMinimalGeneratingSet_image_of_exists_ringHom`, `PaperLib.Ideal.isMinimalGeneratingSet_range_of_exists_ringHom`, `PaperLib.Ideal.isMinimalGeneratingSet_finsetImage_of_exists_ringHom`: submodule, linear-map, and ring-homomorphism separation criteria.
- `PaperLib.Submodule.isMinimalGeneratingSetFor_top_pair_two_three_int`, `PaperLib.Submodule.not_isMinimalGeneratingSet_one_two_int`, `PaperLib.Submodule.spanFinrank_lt_ncard_pair_two_three_int`, `PaperLib.Submodule.linearIndepOn_one_X_rat`, `PaperLib.Submodule.not_isMinimalGeneratingSet_one_X_rat`, `PaperLib.Submodule.linearIndepOn_and_not_isMinimalGeneratingSet_one_X_rat`: separation examples on `{2, 3}, {1, 2} ⊂ ℤ` and `{1, X} ⊂ ℚ[X]`.
- `PaperLib.Ideal.isMinimalGeneratingSetFor_top_image_prod_erase_of_pairwise_isCoprime`, `PaperLib.Ideal.isMinimalGeneratingSetFor_top_finsetImage_prod_erase_of_pairwise_isCoprime`: dual products of pairwise coprime non-units minimally generate the unit ideal `⊤`.
- `PaperLib.Ideal.exists_irreducible_divisors_of_isMinimalGeneratingSet`: over a PID, any finite inclusion-minimal ideal generating set of cardinality `≥ 2` factors through a nonzero generator with unit-ideal cofactors separated by pairwise non-associated irreducibles.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Multiplication Modules, Submodule Products, and Valuation Modules

`PaperLib.RingTheory.Submodule.Multiplication` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Multiplication.lean) · 68 public theorems · 5 definitions · 968 lines

Over a commutative semiring $R$, an $R$-module $M$ is a *multiplication module* (`Module.IsMultiplication`) if every submodule $F \le M$ has the form $I \cdot \top$ for an ideal $I$ of $R$, and a *valuation module* (`Module.IsValuation`) if its submodules are totally ordered by inclusion. We develop local cyclicity, $(I \cdot \top :_R M) = I \sqcup \mathrm{Ann}_R(M)$, submodule products and powers (`Submodule.mulSubmodule`, `Submodule.powSubmodule`), prime radicals (`Submodule.primeRadical`), and 2-absorbing classifications over valuation rings and modules.

**Main declarations**

- `Module.IsMultiplication`, `Module.isMultiplication_iff`, `Submodule.colon_univ_smul_top_eq`, `Module.isMultiplication_iff_colon_univ_smul_top`, `Module.instIsMultiplicationSelf`, `Module.instIsMultiplicationOfSubsingleton`, `Module.IsMultiplication.of_isPrincipal_top`, `Module.IsMultiplication.of_surjective`, `Module.IsMultiplication.of_linearEquiv`, `Submodule.Quotient.instIsMultiplication`, `Module.IsMultiplication.of_isLocalizedModule`, `LocalizedModule.instIsMultiplication`.
- `Module.IsMultiplication.isPrincipal_top_of_isLocalRing`, `Module.IsMultiplication.finite_of_isLocalRing`, `Submodule.colon_univ_smul_top_of_isMultiplication`, `Submodule.colon_univ_smul_top_eq_self`, `Submodule.colon_univ_smul_top_of_faithful`, `Submodule.isPrime_iff_isPrime_colon_univ`, `Submodule.isPrimary_iff_isPrimary_colon_univ`, `Submodule.isTwoAbsorbing_iff_isTwoAbsorbing_colon_univ`, `Submodule.isTwoAbsorbing_smul_top_iff`, `Submodule.isTwoAbsorbing_smul_top_of_isTwoAbsorbing`.
- `Submodule.mulSubmodule`, `Submodule.smul_top_mulSubmodule_smul_top`, `Submodule.mulSubmodule_assoc`, `Submodule.colon_univ_mulSubmodule`, `Submodule.powSubmodule`, `Submodule.powSubmodule_succ`, `Submodule.colon_univ_powSubmodule`, `Submodule.primeRadical`, `Submodule.primeRadical_eq_of_isPrime`, `Submodule.primeRadical_eq_radical_colon_univ_smul_top`, `Submodule.colon_univ_primeRadical`.
- `Module.IsValuation`, `Module.isValuation_iff_span_singleton_le_total`, `ValuationRing.instIsValuationSelf`, `Module.IsValuation.of_surjective`, `Module.IsValuation.of_isLocalizedModule`, `Module.IsValuation.valuationRing_of_faithful_multiplication`, `Ideal.IsTwoAbsorbing.radical_sq_le`, `Ideal.isPrime_radical_of_valuationRing`, `Ideal.IsPrime.isPrimary_pow_two_of_valuationRing`, `Ideal.IsPrime.pow_two_isTwoAbsorbing_of_valuationRing`, `Ideal.isTwoAbsorbing_iff_of_valuationRing`, `Submodule.IsPrime.powSubmodule_two_isTwoAbsorbing`, `Submodule.isTwoAbsorbing_of_eq_or_eq_powSubmodule_two`, `Submodule.isPrime_primeRadical_of_ne_top`, `Submodule.isTwoAbsorbing_iff_exists_isPPrimary`, `Submodule.isTwoAbsorbing_iff_eq_primeRadical_or_powSubmodule_two`.
- `Submodule.valuationRing_localization_span_two_int`, `Module.isValuation_localization_span_two_int`, `Submodule.isTwoAbsorbing_maximalIdeal_sq_localization_span_two_int`, `Submodule.not_isPrime_maximalIdeal_sq_localization_span_two_int`, `Module.not_isMultiplication_int_prod`, `Module.not_isValuation_int_prod`, `Submodule.isTwoAbsorbing_colon_univ_bot_prod_int_quotient_six`.

**Literature-linked results**

- *theorem, exact match* — Characterization F = (F :_R M) M of multiplication modules, local cyclicity over local rings, quotient and localization permanence, and prime-radical identities on multiplication and valuation modules. (76 declarations; Barnard 1981; El-Bast & Smith 1988; Smith 1988; Jenkins & Smith 1992)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Barnard 1981](https://doi.org/10.1016/0021-8693(81)90112-5), *Multiplication modules*; [El-Bast & Smith 1988](https://doi.org/10.1080/00927878808823601), *Multiplication modules*; [Jenkins & Smith 1992](https://doi.org/10.1080/00927879208824530), *On the prime radical of a module over a commutative ring*; [Smith 1988](https://doi.org/10.1007/bf01187738), *Some remarks on multiplication modules*


### Noncommutative Prime Submodules, One-Sided Prime Ideals, and Prime Modules

`PaperLib.RingTheory.Submodule.NoncommPrime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/NoncommPrime.lean) · 50 public theorems · 5 definitions · 697 lines

This module extends the commutative prime submodule theory of `PaperLib.RingTheory.Submodule.Prime` to arbitrary associative unital (possibly noncommutative) rings `[Ring R]`, connecting prime submodules directly to `TwoSidedIdeal.IsPrime` and `IsPrimeRing` from `PaperLib.RingTheory.TwoSidedIdeal.Prime`.

**Main declarations**

- `Submodule.colonTwoSided`, `Submodule.colonTwoSided_def`, `Submodule.mem_colonTwoSided_iff`, `Submodule.colonTwoSided_eq_top_iff`, `Submodule.colonTwoSided_ne_top_iff`, `Submodule.asIdeal_colonTwoSided`, `Submodule.colonTwoSided_comap_of_surjective`, `Submodule.colonTwoSided_comap_equiv`, `Submodule.colonTwoSided_map_equiv`, `Submodule.colonTwoSided_comap_mkQ`, `Submodule.colonTwoSided_map_mkQ`, `Submodule.colonTwoSided_bot_quotient`, `TwoSidedIdeal.asIdeal_colonTwoSided`: two-sided residual/annihilator ideal $(N :_R M)$ of a submodule over a ring.
- `Submodule.IsNoncommPrime`, `Submodule.isNoncommPrime_def`, `Submodule.isNoncommPrime_iff`, `Submodule.isNoncommPrime_iff_colonTwoSided`, `Submodule.IsNoncommPrime.ne_top`, `Submodule.IsNoncommPrime.mem_or_mem`, `Submodule.IsNoncommPrime.mem_colonTwoSided_or_mem`, `Submodule.IsNoncommPrime.mem_of_forall_mul_smul_mem`, `Submodule.IsNoncommPrime.mem_colonTwoSided_of_forall_mul_smul_mem`, `Submodule.IsNoncommPrime.isPrime_colonTwoSided`, `Submodule.not_isNoncommPrime_top`, `Submodule.not_exists_isNoncommPrime_of_subsingleton`, `Submodule.isNoncommPrime_comap_iff_of_surjective`, `Submodule.isNoncommPrime_comap_equiv_iff`, `Submodule.isNoncommPrime_map_equiv_iff`, `Submodule.isNoncommPrime_comap_mkQ_iff`, `Submodule.isNoncommPrime_map_mkQ_iff`, `Submodule.isNoncommPrime_bot_quotient_iff`, `Submodule.isNoncommPrime_op_iff`, `Submodule.isNoncommPrime_iff_isPrime`: noncommutative prime submodules, associated prime two-sided ideal, functoriality, right-module form, and commutative compatibility.
- `Ideal.isNoncommPrime_iff_forall_mul_mul_mem`, `Submodule.isNoncommPrime_rightIdeal_iff_forall_mul_mul_mem`, `TwoSidedIdeal.asRightIdeal`, `TwoSidedIdeal.asRightIdeal_def`, `TwoSidedIdeal.mem_asRightIdeal`, `TwoSidedIdeal.isPrime_iff_asIdeal_isNoncommPrime`, `TwoSidedIdeal.isPrime_iff_asRightIdeal_isNoncommPrime`: one-sided prime left and right ideals and bridges to `TwoSidedIdeal.IsPrime`.
- `IsPrimeModule`, `isPrimeModule_iff_isNoncommPrime_bot`, `isPrimeModule_iff`, `isPrimeModule_op_iff`, `IsPrimeModule.nontrivial`, `IsPrimeModule.isPrime_colonTwoSided_bot`, `Submodule.isNoncommPrime_iff_isPrimeModule_quotient`, `isPrimeRing_iff_isPrimeModule_self`, `isPrimeRing_iff_isPrimeModule_op_self`: prime left and right modules, quotient characterization, and prime ring equivalence.
- `isPrimeModule_matrix_rat`, `Submodule.firstRowRightIdealMatrixRat`, `Submodule.mem_firstRowRightIdealMatrixRat_iff`, `Submodule.isNoncommPrime_firstRowRightIdeal_matrix_rat`, `Submodule.not_mul_mem_left_firstRowRightIdeal_matrix_rat`, `not_isPrimeModule_zmod_four`: concrete noncommutative witnesses over `Matrix (Fin 2) (Fin 2) ℚ` and negative witness `ZMod 4`.

**Literature-linked results**

- *theorem, exact match* — Primality of the two-sided colon ideal (N :_R M) of a noncommutative prime submodule, equivalence of IsNoncommPrime N with IsPrimeModule(M / N), and specialization to commutative prime submodules. (50 declarations; Dauns 1978; Lam 1999; Jacobson 1956)

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Dauns 1978](https://doi.org/10.1515/crll.1978.298.156), *Prime modules*


### Primary Submodules, the Prime–Primary–Semiprime Hierarchy, and Separating `ℤ`-Witnesses

`PaperLib.RingTheory.Submodule.Primary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Primary.lean) · 73 public theorems · 0 definitions · 601 lines

For a submodule $N \le M$ over a commutative semiring $R$, Mathlib defines `Submodule.IsPrimary` using pointwise nilpotency on $\top$. This module bridges `Submodule.IsPrimary` directly to the radical of the full-module colon ideal $(N :_R M)$ (`N.colon Set.univ`), establishes its transfer properties across surjective linear maps, linear equivalences, quotients, maximal-radical criteria, and direct products, proves the equivalences relating `Submodule.IsPrime`, `Submodule.IsPrimary`, `Submodule.IsSemiprime`, and `Submodule.IsWeaklyPrimary`, and constructs concrete separating proper submodules over $\mathbb{Z}$.

**Main declarations**

- `Submodule.isPrimary_iff`, `Submodule.IsPrimary.mem_of_smul_mem`, `Submodule.IsPrimary.mem_radical_colon_univ_of_smul_mem`, `Submodule.IsPrimary.colon_univ_ne_top`, `Submodule.IsPrimary.radical_colon_univ_ne_top`, `Submodule.isPrimary_iff_idealIsPrimary`, `Submodule.isPrimary_iff_ideal`: radical-colon API and ideal specialization for `Submodule.IsPrimary`.
- `Submodule.isPrimary_comap_iff_of_surjective`, `Submodule.isPrimary_comap_equiv_iff`, `Submodule.isPrimary_map_equiv_iff`, `Submodule.isPrimary_of_isMaximal_radical_colon_univ`, `Submodule.isPrimary_prod_left_top_iff`, `Submodule.isPrimary_prod_top_right_iff`, `Submodule.isPrimary_prod_self_iff`, `Submodule.IsPrimary.prod`, `Submodule.isPrimary_comap_mkQ_iff`, `Submodule.isPrimary_map_mkQ_iff`, `Submodule.isPrimary_bot_quotient_iff`: pullback, equivalence, maximal-radical, product, and quotient invariance of primary submodules.
- `Submodule.IsPrime.isPrimary`, `Submodule.IsPrimary.isWeaklyPrimary`, `Submodule.isPrime_of_isPrimary_of_isRadical_colon_univ`, `Submodule.isPrime_iff_isPrimary_and_isRadical_colon_univ`, `Submodule.isPrime_iff_isPrimary_and_isSemiprime`, `Submodule.isPrime_tfae`, `Submodule.IsPrimary.of_isCoatom`, `Submodule.IsWeaklyPrimary.of_isCoatom`: implication hierarchy and prime–primary–semiprime `List.TFAE` equivalence.
- `Submodule.isCoatom_span_singleton_two_int`, `Submodule.isPrime_prod_span_singleton_two_int`, `Submodule.isWeaklyPrimary_prod_span_singleton_two_int`, `Submodule.radical_colon_univ_span_singleton_four_int`, `Submodule.isPrimary_span_singleton_four_int`, `Submodule.isSemiprime_span_singleton_six_int`, `Submodule.isWeaklyPrimary_bot_quotient_span_six_int`, `Submodule.not_isPrime_bot_quotient_span_six_int`, `Submodule.not_isCoatom_bot_quotient_span_six_int`, `Submodule.isWeaklyPrimary_bot_quotient_span_twelve_int`, `Submodule.not_isPrime_bot_quotient_span_twelve_int`, `Submodule.not_isCoatom_bot_quotient_span_twelve_int`: separating proper $\mathbb{Z}$-submodule witnesses across coatoms, prime, primary, semiprime, and weakly primary submodules ($2\mathbb{Z} \le \mathbb{Z}$, $2\mathbb{Z} \times 2\mathbb{Z} \le \mathbb{Z} \times \mathbb{Z}$, $4\mathbb{Z} \le \mathbb{Z}$, $6\mathbb{Z} \le \mathbb{Z}$, $\bot \le \mathbb{Z} / 6\mathbb{Z}$, and $\bot \le \mathbb{Z} / 12\mathbb{Z}$).

**Literature-linked results**

- *theorem, exact match* — Characterization of Submodule.IsPrimary via membership in sqrt(N :_R M), primality of sqrt(N :_R M), maximal-radical criterion, quotient/surjection/product transfer, and separating Z-module counterexamples. (73 declarations; Lu 1984; Matsumura 1987; Atiyah & Macdonald 1969; Bourbaki 1989)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Lu 1984](https://openalex.org/W218555916), *Prime Submodules of Modules*


### Colon Ideals, Prime, Semiprime, and Weakly Primary Submodules

`PaperLib.RingTheory.Submodule.Prime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Prime.lean) · 77 public theorems · 3 definitions · 739 lines

For a module $M$ over a semiring or commutative semiring $R$ and a submodule $N \le M$, the full module colon ideal $(N :_R M)$ is represented canonically by `N.colon Set.univ` (`Submodule.colon`). This module develops the structural API of `N.colon Set.univ` across surjective pullbacks, linear equivalences, binary module products, and quotients, and introduces prime submodules (`Submodule.IsPrime`), semiprime submodules (`Submodule.IsSemiprime`), and weakly primary submodules (`Submodule.IsWeaklyPrimary`).

**Main declarations**

- `Submodule.mem_colon_univ_iff`, `Submodule.colon_univ_eq_top_iff`, `Submodule.colon_univ_ne_top_iff`, `Submodule.bot_colon_univ_eq_bot_of_isTorsionFree`, `Submodule.radical_bot_colon_univ_eq_bot_of_isTorsionFree`, `Submodule.colon_univ_comap_of_surjective`, `Submodule.colon_univ_map_equiv`, `Submodule.colon_univ_comap_equiv`, `Submodule.colon_univ_prod`, `Submodule.radical_colon_univ_prod`, `Submodule.colon_univ_comap_mkQ`, `Submodule.colon_univ_map_mkQ`, `Submodule.bot_colon_univ_quotient`: structural identities for $(N :_R M)$ (`N.colon Set.univ`).
- `Submodule.IsPrime`: predicate that a proper submodule $P < M$ over a commutative semiring $R$ satisfies $r \cdot x \in P \implies x \in P \vee r \in (P :_R M)$, together with associated prime ideal (`Submodule.IsPrime.isPrime_colon_univ`), ideal specialization (`Submodule.isPrime_iff_idealIsPrime`), torsion-free zero submodule primality (`Submodule.isPrime_bot_of_isTorsionFree`, `Submodule.isPrime_bot_self`), coatom primality (`Submodule.IsPrime.of_isCoatom`), pullback/equivalence/quotient transfers, equal-colon intersections (`Submodule.IsPrime.inf`), and binary product characterizations (`Submodule.isPrime_prod_left_top_iff`, `Submodule.isPrime_prod_top_right_iff`, `Submodule.isPrime_prod_self_iff`, `Submodule.IsPrime.prod`).
- `Submodule.IsSemiprime`: predicate that a proper submodule $P < M$ satisfies $r^2 \cdot x \in P \implies r \cdot x \in P$, with arbitrary positive-exponent characterization (`Submodule.IsSemiprime.smul_mem_of_pow_smul_mem`, `Submodule.isSemiprime_iff_pow_smul_mem`), radical colon ideal (`Submodule.IsSemiprime.isRadical_colon_univ`), ideal specialization (`Submodule.isSemiprime_iff_ideal`), prime-to-semiprime implication (`Submodule.IsPrime.isSemiprime`), unconditional binary intersections (`Submodule.IsSemiprime.inf`), and pullback/equivalence/product/quotient transfers.
- `Submodule.IsWeaklyPrimary`: predicate that a proper submodule $N < M$ satisfies $0 \neq r \cdot x \in N \implies x \in N \vee r \in \sqrt{(N :_R M)}$, with subsingleton non-existence (`Submodule.not_exists_isWeaklyPrimary_of_subsingleton`), zero-submodule universal witness (`Submodule.isWeaklyPrimary_bot`), and linear equivalence transfers (`Submodule.isWeaklyPrimary_map_equiv_iff`, `Submodule.isWeaklyPrimary_comap_equiv_iff`).
- `Submodule.exists_isPrime_int`, `Submodule.exists_not_isPrime_int`, `Submodule.exists_isSemiprime_int`, `Submodule.exists_not_isSemiprime_int`, `Submodule.exists_isWeaklyPrimary_int`, `Submodule.exists_not_isWeaklyPrimary_int`: non-vacuity and non-tautology witnesses over $\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Primality of (N :_R M) for prime submodules, quotient and surjective pullback equivalences, torsion-free characterizations of 0, and intersection closure of semiprime submodules. (77 declarations; Lu 1984; Jenkins & Smith 1992; Matsumura 1987; Atiyah & Macdonald 1969)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lu 1984](https://openalex.org/W218555916), *Prime Submodules of Modules*; [Jenkins & Smith 1992](https://doi.org/10.1080/00927879208824530), *On the prime radical of a module over a commutative ring*


### Prime Radical Lattice Identities, Transfer Laws, and Multiplication Colon Formulas

`PaperLib.RingTheory.Submodule.PrimeRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/PrimeRadical.lean) · 26 public theorems · 0 definitions · 473 lines

Building on `Submodule.primeRadical` and `Module.IsMultiplication` in `PaperLib.RingTheory.Submodule.Multiplication`, this module establishes the full lattice, transfer, and colon-ideal theory of the prime radical $\mathrm{rad}_M(N)$:

- `⊤`-criteria (`Submodule.primeRadical_eq_top_iff`, `Submodule.primeRadical_ne_top_iff`), semiprimality whenever `N.primeRadical ≠ ⊤` (`Submodule.isSemiprime_primeRadical_of_ne_top`), coincidence with `Ideal.radical` when $M = R$ (`Submodule.primeRadical_ideal_eq_radical`), and the radical inclusion for singleton colon ideals (`Submodule.radical_colon_singleton_le_colon_singleton_primeRadical`).
- Pullback and pushforward laws along arbitrary linear maps (`Submodule.IsPrime.comap_of_ne_top`), linear equivalences, surjective linear maps, quotients, binary direct products (`Submodule.primeRadical_prod`), prime-avoiding scalar residuals, and module localizations (`Submodule.localized'_primeRadical_le`).
- Multiplication-module extensions: the `· • ⊤ ⊣ ·.colon Set.univ` adjunction, distribution of `Submodule.primeRadical` over binary and nonempty finite intersections (`Submodule.primeRadical_inf`, `Submodule.primeRadical_inf'`), the singleton-colon radical formula `Submodule.colon_singleton_primeRadical`, and exact ideal-action cancellation in finitely generated faithful multiplication modules.
- Concrete $\mathbb{Z}$-witnesses on the divisible torsion quotient $\mathbb{Q} / \mathbb{Z}$ showing that `⊥ ≠ ⊤` while `⊥.primeRadical = ⊤`.

**Main declarations**

- `Submodule.primeRadical_eq_top_iff`, `Submodule.primeRadical_ne_top_iff`, `Submodule.isSemiprime_primeRadical_of_ne_top`, `Submodule.primeRadical_ideal_eq_radical`, `Submodule.radical_colon_singleton_le_colon_singleton_primeRadical`.
- `Submodule.IsPrime.comap_of_ne_top`, `Submodule.primeRadical_comap_equiv`, `Submodule.primeRadical_map_equiv`, `Submodule.comap_lsmul_primeRadical_eq`, `Submodule.primeRadical_comap_lsmul_eq`, `Submodule.primeRadical_prod`, `Submodule.primeRadical_comap_of_surjective`, `Submodule.primeRadical_map_of_surjective_of_ker_le`, `Submodule.primeRadical_comap_mkQ`, `Submodule.primeRadical_map_mkQ`, `Submodule.localized'_primeRadical_le`.
- `Submodule.smul_top_le_iff_le_colon_univ`, `Submodule.le_colon_univ_ideal_smul_top`, `Submodule.IsPrime.inf_le`, `Submodule.primeRadical_inf`, `Submodule.primeRadical_inf'`, `Submodule.colon_singleton_primeRadical`, `Submodule.ideal_smul_top_le_ideal_smul_top_iff`, `Submodule.ideal_smul_top_eq_ideal_smul_top_iff`.
- `Submodule.bot_quotient_rat_int_ne_top`, `Submodule.primeRadical_bot_quotient_rat_int`.

**Literature-linked results**

- *theorem, exact match* — Idempotence and semiprimality of Submodule.primeRadical, coincidence with Ideal.radical on R, surjective/quotient/product transfer, and El-Bast--Smith identity rad_M(N) = sqrt(N :_R M) M on multiplication modules. (26 declarations; Jenkins & Smith 1992; El-Bast & Smith 1988; Lu 1984; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Jenkins & Smith 1992](https://doi.org/10.1080/00927879208824530), *On the prime radical of a module over a commutative ring*; [El-Bast & Smith 1988](https://doi.org/10.1080/00927878808823601), *Multiplication modules*; [Lu 1984](https://openalex.org/W218555916), *Prime Submodules of Modules*


### Relative Superfluity, Completely Irreducible Submodules, and Prime Modules

`PaperLib.RingTheory.Submodule.Superfluous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/Superfluous.lean) · 24 public theorems · 3 definitions · 400 lines

This module develops foundational module-theoretic notions over semirings and rings:

1. **Relative superfluity** (`Submodule.IsSuperfluousIn`): a submodule $A \le M$ is superfluous in a submodule $B \le M$ ($A \ll B$) when $A \le B$ and $A$ is superfluous inside $B$ regarded as an $R$-module (`TauCeti.IsSuperfluous (A.comap B.subtype)`). We prove downward and upward monotonicity (`IsSuperfluousIn.mono_left`, `IsSuperfluousIn.mono_right`), Leonard's direct summand descent lemma (`IsSuperfluousIn.of_isCompl`), semisimple collapse, and the ideal Jacobson characterization `Ideal.isSuperfluous_iff_le_ringJacobson`.
2. **Completely irreducible submodules** (`Submodule.IsCompletelyIrreducible`): submodules $N$ that cannot be written as a nonempty meet $\inf S$ without already lying in $S$, with indexed `⨅` and finite `Fin n` specializations.
3. **Prime modules** (`Module.IsPrime`): nontrivial $R$-modules $M$ (over an arbitrary, not necessarily commutative, semiring $R$) in which every nonzero submodule $K \le M$ has the same annihilator as $M$, together with concrete `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `Submodule.IsSuperfluousIn`, `Submodule.isSuperfluousIn_def`, `Submodule.isSuperfluousIn_iff`, `Submodule.isSuperfluousIn_top_iff`, `Submodule.isSuperfluousIn_bot`, `Submodule.IsSuperfluousIn.le`, `Submodule.IsSuperfluousIn.isSuperfluous_comap`, `Submodule.IsSuperfluousIn.mono_left`, `Submodule.IsSuperfluousIn.mono_right`, `Submodule.IsSuperfluousIn.sup`, `Submodule.isSuperfluousIn_sup_iff`, `Submodule.IsSuperfluousIn.of_isCompl`, `Submodule.IsSuperfluousIn.eq_bot_of_isSemisimpleModule`, `Submodule.isSuperfluousIn_map_equiv_iff`, `Ideal.isSuperfluous_iff_le_ringJacobson`.
- `Submodule.IsCompletelyIrreducible`, `Submodule.isCompletelyIrreducible_def`, `Submodule.isCompletelyIrreducible_iff`, `Submodule.IsCompletelyIrreducible.eq_of_iInf`, `Submodule.IsCompletelyIrreducible.eq_of_fin_iInf`.
- `Module.IsPrime`, `Module.isPrime_def`, `Module.isPrime_iff`, `Module.IsPrime.annihilator_eq_moduleAnnihilator`, `Module.IsPrime.of_linearEquiv`, `Module.isPrime_int`, `Module.not_isPrime_zmod_six`.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, finite-join closure, and direct-summand descent for IsSuperfluousIn, equality of superfluous ideals with ideals inside the Jacobson radical, Birkhoff subdirect decomposition into completely irreducible submodules, and uniform annihilator constancy on prime modules. (24 declarations; Anderson & Fuller 1992; Dauns 1978; Lam 1999)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Dauns 1978](https://doi.org/10.1515/crll.1978.298.156), *Prime modules*


### 2-Absorbing Ideals and Submodules

`PaperLib.RingTheory.Submodule.TwoAbsorbing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Submodule/TwoAbsorbing.lean) · 66 public theorems · 9 definitions · 971 lines

Over a commutative semiring $R$, a proper ideal $I \neq \top$ is *2-absorbing* (`Ideal.IsTwoAbsorbing`) if $a b c \in I$ implies $a b \in I$, $a c \in I$, or $b c \in I$. For an $R$-module $M$, a proper submodule $F \neq \top$ is *2-absorbing* (`Submodule.IsTwoAbsorbing`) if $(a b) \cdot m \in F$ implies $a b \in (F :_R M)$, $a \cdot m \in F$, or $b \cdot m \in F$.

**Main declarations**

- `Ideal.IsTwoAbsorbing`, `Ideal.IsPrime.isTwoAbsorbing`, `Ideal.IsPrime.inf_isTwoAbsorbing`, `Ideal.IsTwoAbsorbing.forall_mul_mem_of_forall_mul_mul_mem`, `Ideal.IsTwoAbsorbing.comap`, `Ideal.isTwoAbsorbing_comap_iff_of_surjective`, `Ideal.IsTwoAbsorbing.map_of_surjective`.
- `TrivSqZeroExt.isTwoAbsorbing_comap_fstHom_iff`, `TrivSqZeroExt.isTwoAbsorbing_prodIdeal_top_iff`, `TrivSqZeroExt.isTwoAbsorbing_of_prodIdeal`, `TrivSqZeroExt.isTwoAbsorbing_submodule_of_prodIdeal`.
- `Submodule.IsTwoAbsorbing`, `Submodule.isTwoAbsorbing_iff_idealIsTwoAbsorbing`, `Submodule.IsPrime.isTwoAbsorbing`, `Submodule.IsPrime.inf_isTwoAbsorbing`, `Submodule.IsPPrimary`, `Submodule.IsPPrimary.isTwoAbsorbing_of_pow_le`, `Submodule.IsPPrimary.isTwoAbsorbing_of_pow_smul_top_le`, `Submodule.IsTwoAbsorbing.isTwoAbsorbing_colon`, `Submodule.IsTwoAbsorbing.isTwoAbsorbing_colon_univ`, `Submodule.IsTwoAbsorbing.le_comap_lsmul`, `Submodule.IsTwoAbsorbing.comap_lsmul`, `Submodule.IsTwoAbsorbing.iInf_of_chain`, `Submodule.IsTwoAbsorbing.iSup_of_chain_of_finite`.
- `Submodule.colon_univ_comap_semilinear_of_surjective`, `Submodule.IsTwoAbsorbing.comap`, `Submodule.isTwoAbsorbing_comap_iff_of_surjective`, `Submodule.IsTwoAbsorbing.map_of_surjective`, `Submodule.isTwoAbsorbing_comap_mkQ_iff`, `Submodule.isTwoAbsorbing_map_mkQ_iff`, `Submodule.isTwoAbsorbing_bot_quotient_iff`, `Submodule.isTwoAbsorbing_of_isPrincipal_top`, `Submodule.IsTwoAbsorbing.isTwoAbsorbing_localized'_of_ne_top`, `Submodule.IsTwoAbsorbing.isTwoAbsorbing_localized'_of_finite`, `Submodule.zeroDivisorsOn`, `Submodule.disjoint_zeroDivisorsOn_iff_isSaturatedBy`, `Submodule.isTwoAbsorbing_of_isTwoAbsorbing_localized'`.
- `Submodule.piSubmodule`, `Submodule.isTwoAbsorbing_piSubmodule_iff`, `Submodule.prodPair`, `Submodule.isTwoAbsorbing_prodPair_iff`, `Submodule.isTwoAbsorbing_span_singleton_four_int`, `Submodule.isTwoAbsorbing_span_singleton_six_int`, `Submodule.not_isTwoAbsorbing_span_singleton_twelve_int`, `Submodule.not_isTwoAbsorbing_bot_quotient_span_thirty_int`, `Submodule.not_isTwoAbsorbing_bot_prod_int_quotient_six`, `Submodule.not_isTwoAbsorbing_prodPair_bot_int_quotient_six`.

**Literature-linked results**

- *theorem, exact match* — 2-absorbing property of binary intersections of prime ideals/submodules and p-primary submodules, Badawi's theorem that sqrt(I) is prime or the intersection of two primes, Nagata trivial-extension characterization, and localization transfer. (67 declarations; Badawi 2007; Yousefian Darani & Soheilnia 2011; El-Bast & Smith 1988)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Badawi 2007](https://doi.org/10.1017/s0004972700039344), *On 2-absorbing ideals of commutative rings*; [Yousefian Darani & Soheilnia 2011](https://openalex.org/W1597070863), *2-Absorbing and Weakly 2-Absorbing Submodules*; [El-Bast & Smith 1988](https://doi.org/10.1080/00927878808823601), *Multiplication modules*


