# Support

Area `PaperLib.RingTheory.Support` of DeepMind's PaperLib: 8 modules, 358 public theorems, 45 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseChange` | 41 | Support of Modules under Localization, Tensor Products, and Base Change |
| `Basic` | 68 | Module Support, Associated Primes, Coproducts, and Zeroth Fitting Ideals |
| `Cosupport` | 32 | Cosupport and Attached Primes of Modules |
| `FinitePresentation` | 28 | Finite Presentation, Hom Supports, and Thomason Subsets of Prime Spectra |
| `GabrielTakahashi` | 30 | Gabriel's and Takahashi's Subcategory Classification Theorems |
| `Torsion` | 78 | Support Torsion, Prime-Spectrum Associated Primes, and Hom-Orthogonal Subcategories |
| `WeaklyAssociated` | 56 | Weakly Associated Primes of Modules over Arbitrary Commutative Rings |
| `WeaklyLaskerian` | 25 | Weakly Laskerian and FSF Modules |

### Support of Modules under Localization, Tensor Products, and Base Change

`PaperLib.RingTheory.Support.BaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/BaseChange.lean) · 41 public theorems · 0 definitions · 639 lines

This module develops the behavior of `Module.support` under module localization, restriction of scalars along localization and surjective algebra maps, tensor products over a commutative ring, and arbitrary base change of finite modules (Stacks Tag 0BUR), together with sharpness counterexamples over `ℤ`.

**Main declarations**

- `IsLocalizedModule.mem_support_iff`, `IsLocalizedModule.support_eq_preimage_comap`, `LocalizedModule.support_eq_preimage_comap`: over a localized ring `R'` of `R` at a submonoid `S`, the support of an `S`-localized module `M'` over `R'` is the preimage of `Module.support R M` under `PrimeSpectrum.comap (algebraMap R R')`.
- `IsLocalizedModule.mem_support_restrictScalars_iff`, `IsLocalizedModule.support_restrictScalars_eq_specializationClosure`, `IsLocalizedModule.support_restrictScalars_eq_specializationClosure_image_comap`: viewing an `S`-localized module `M'` as an `R`-module by restriction of scalars, its `R`-support equals the specialization closure of the set of primes in `Module.support R M` disjoint from `S`.
- `Module.support_tensorProduct_subset`, `Module.support_tensorProduct`, `Module.support_tensorProduct_of_finite_of_flat`, `Module.support_tensorProduct_of_finitePresentation_of_flat`: inclusion `Module.support R (M ⊗[R] N) ⊆ Module.support R M ∩ Module.support R N` for arbitrary modules, and equality when both factors are finite or when one factor is finite (or finitely presented) and flat.
- `Module.support_baseChange_subset_preimage_comap`, `Module.mem_support_baseChange_iff`, `Module.support_baseChange`, `IsBaseChange.support_eq_preimage_comap`: Stacks Tag 0BUR, identifying `Module.support A (A ⊗[R] M)` with `PrimeSpectrum.comap (algebraMap R A) ⁻¹' Module.support R M` for any finite `R`-module `M` and arbitrary commutative `R`-algebra `A`.
- `Module.mem_support_of_surjective_algebraMap_iff`, `Module.support_eq_preimage_comap_of_surjective`, `Module.support_restrictScalars_eq_image_comap_of_surjective`: invariance of module support under surjective scalar restriction.
- `Module.subsingleton_quotient_span_two_tensorProduct_rat`, `Module.support_rat_int`, `Module.support_quotient_span_two_tensorProduct_rat_ne_inter`, `Module.finitePresentation_and_flat_support_quotient_span_two_tensorProduct_rat`, `Module.support_baseChange_quotient_span_two_rat`, `Module.nonempty_preimage_comap_quotient_span_two_support_rat`, `Module.support_baseChange_quotient_span_two_rat_ne_preimage_comap`: over `ℤ`, the tensor product `(ℤ ⧸ Ideal.span {2}) ⊗[ℤ] ℚ` vanishes even though `Module.support ℤ ℚ = Set.univ` and both the intersection of the two factor supports and the `PrimeSpectrum.comap` preimage of `Module.support ℤ ℚ` along `ℤ → ℤ ⧸ Ideal.span {2}` are nonempty, showing that finiteness and flatness cannot be split across tensor factors and that `[Module.Finite R M]` cannot be dropped in `Module.support_baseChange`.

**Literature-linked results**

- *theorem, exact match* — Localization preimage formula Supp_{S^{-1}R}(S^{-1}M) = comap^{-1}(Supp_R(M)), specialization-closure formula under restriction of scalars, tensor-product intersection Supp_R(M tensor_R N) = Supp_R(M) cap Supp_R(N) for finite modules, and base-change preimage equality. (41 declarations; Matsumura 1987; Bourbaki 1989; Eisenbud 1995; Grothendieck & Dieudonné 1971)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*


### Module Support, Associated Primes, Coproducts, and Zeroth Fitting Ideals

`PaperLib.RingTheory.Support.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/Basic.lean) · 68 public theorems · 4 definitions · 929 lines

This module develops foundational structural characterizations of the support $\mathrm{Supp}_R(M) = \{\mathfrak{p} \in \mathrm{Spec}(R) \mid M_{\mathfrak{p}} \ne 0\}$ of a module $M$ over a commutative ring $R$, extending `Mathlib.RingTheory.Support`, `Mathlib.RingTheory.Spectrum.Prime.Module`, and `TauCeti.RingTheory.Support`:

- **Element annihilators, colon ideals, and specialization closure**: union formulas over cyclic annihilators and generating sets, inclusion in $\mathcal{V}(\mathrm{Ann}_R(M))$, idempotence under `PaperLib.TopologicalSpace.specializationClosure`, and the exact characterization that a subset $W \subseteq \mathrm{Spec}(R)$ equals $\mathrm{Supp}_R(M)$ for some $R$-module $M$ in the same universe if and only if $W$ satisfies `StableUnderSpecialization` (`Module.exists_support_eq_iff_stableUnderSpecialization`).
- **Associated primes**: containment $\mathrm{Ass}_R(M) \subseteq \mathrm{Supp}_R(M)$ over arbitrary commutative rings, and over Noetherian rings the stratification $\mathrm{Supp}_R(M) = \bigcup_{\mathfrak{q} \in \mathrm{Ass}_R(M)} \mathcal{V}(\mathfrak{q}) = \mathrm{sp}(\mathrm{Ass}_R(M))$ and the coincidence of minimal primes of $\mathrm{Supp}_R(M)$ with minimal associated primes.
- **Exactness, submodules, products, and coproducts**: subadditivity across middle-exact sequences, additivity across submodules and quotients, suprema of submodules, binary and finite products, arbitrary direct sums and `DFinsupp`/`Finsupp` modules without decidability or finiteness hypotheses, and cyclic quotients $R / I$.
- **Finitely generated modules and zeroth Fitting ideals**: closure, radical-annihilator, stalk and away vanishing characterizations, the quantitative power bound $\mathrm{Ann}_R(M)^n \subseteq \mathrm{Fitt}_0(M)$ for $n$-generated modules, and the equality $\mathrm{Supp}_R(M) = \mathcal{V}(\mathrm{Fitt}_0(M))$ together with $\sqrt{\mathrm{Fitt}_0(M)} = \sqrt{\mathrm{Ann}_R(M)}$ via `TauCeti.fittingIdeal`.
- **Concrete support and non-closedness witnesses**: prime support equality $\mathrm{Supp}_{\mathbb{Z}}(\mathbb{Z} / (6)) = \{(2), (3)\}$, membership and non-membership for $k[X_0, X_1] / (X_0 X_1)$, and the infinite direct sum $\bigoplus_{p \text{ prime}} \mathbb{Z} / (p)$ exhibiting non-closed support, trivial global annihilator, and strict divergence between infinite direct-sum and infinite product supports.

**Main declarations**

- `PrimeSpectrum.mem_specializationClosure_iff`, `PrimeSpectrum.specializationClosure_eq_biUnion_zeroLocus`: order and zero-locus formulas for `PaperLib.TopologicalSpace.specializationClosure` in $\mathrm{Spec}(R)$.
- `Module.mem_support_iff_exists_colon_singleton_le`, `Module.support_eq_iUnion_zeroLocus_annihilator_span_singleton`, `Module.support_eq_biUnion_zeroLocus_of_span_eq_top`, `Module.subsingleton_tfae`: element-annihilator zero-locus decompositions and module vanishing equivalences.
- `Module.specializationClosure_support`, `Module.support_directSum_quotient_asIdeal`, `Module.exists_support_eq_iff_stableUnderSpecialization`: specialization closure of module support and realization of arbitrary specialization-stable subsets of $\mathrm{Spec}(R)$.
- `IsAssociatedPrime.mem_support`, `Module.mem_support_iff_exists_associatedPrimes_le`, `Module.support_eq_biUnion_zeroLocus_associatedPrimes`, `Module.support_eq_specializationClosure_associatedPrimes`, `Module.minimal_mem_support_iff_minimal_mem_associatedPrimes`, `Module.mem_associatedPrimes_of_minimal_mem_support`: associated prime containment and Noetherian support decomposition.
- `Module.support_subset_union_of_exact`, `Submodule.support_eq_union_quotient`, `Submodule.support_sup`, `Submodule.support_iSup`, `Module.support_prod`, `Module.support_pi`, `Module.support_directSum`, `Module.support_dfinsupp`, `Module.support_finsupp`, `Module.support_quotient_ideal`: exactness, lattice, product, coproduct, and cyclic-quotient laws.
- `Module.annihilator_pow_le_fittingIdeal_zero_of_surjective`, `Module.annihilator_pow_card_le_fittingIdeal_zero`, `Module.support_eq_zeroLocus_fittingIdeal_zero`, `Module.radical_fittingIdeal_zero_eq_radical_annihilator`, `Module.annihilator_le_radical_fittingIdeal_zero`: zeroth Fitting ideal bridges and power bounds for finite modules (re-exporting `TauCeti.fittingIdeal_zero_le_annihilator`).
- `Int.primeSpecTwo`, `Int.primeSpecThree`, `Int.primeSpecFive`, `Module.support_quotient_span_six_int_eq_pair`, `MvPolynomial.primeSpecX`, `Module.support_directSum_quotient_span_prime_int`, `Module.not_isClosed_support_directSum_quotient_span_prime_int`, `Module.bot_mem_support_pi_quotient_span_prime_int`: explicit prime witnesses and infinite coproduct vs. product separation over $\mathbb{Z}$ and $k[X_0, X_1]$.

**Literature-linked results**

- *theorem, exact match* — Characterization of subsets realized as Supp_R(M) via StableUnderSpecialization, direct-sum union formula, equality Supp_R(M) = V(Ann_R(M)) = V(Fitt_0(M)) for finite modules, and equality of minimal primes of Supp_R(M) and Ass_R(M) over Noetherian rings. (68 declarations; Matsumura 1987; Bourbaki 1989; Eisenbud 1995; Takahashi 2008)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Takahashi 2008](https://doi.org/10.1112/jlms/jdn056), *Classifying subcategories of modules over a commutative noetherian ring*


### Cosupport and Attached Primes of Modules

`PaperLib.RingTheory.Support.Cosupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/Cosupport.lean) · 32 public theorems · 4 definitions · 378 lines

Foundational theory of module cosupport and attached primes over commutative rings, dual to module support and associated primes:

1. **Cosupport** (`Module.cosupport`): Zariski zero locus $\mathrm{Cosupp}_R(M) = \mathcal{V}(\mathrm{Ann}_R(M)) \subseteq \mathrm{Spec}(R)$, with coincidence with `Module.support` for finitely generated modules (`Module.cosupport_eq_support`), cyclic quotients, empty/nonempty criteria, functoriality under injections and surjections, exact-sequence bounds (`Module.cosupport_of_exact`, `Module.cosupport_eq_union_of_shortExact`), and finite product formulas.
2. **Attached primes** (`Module.IsAttachedPrime`, `Module.attachedPrimes`, `Module.attachedPrimeSpectrum`): primes realized as $\mathrm{Ann}_R(M / N)$ for submodules $N \le M$, with containment in $\mathrm{Cosupp}_R(M)$, contravariance under surjections, linear-equivalence invariance, and quotient formulas for $M / I M$, $M / x M$, and $(R / I) \otimes_R M$.

**Main declarations**

- `Module.cosupport`, `Module.cosupport_def`, `Module.mem_cosupport_iff`, `Module.cosupport_eq_support`, `Module.cosupport_quotient_ideal`, `Module.mem_cosupport_quotient_ideal_iff`, `Module.cosupport_eq_empty_iff`, `Module.nonempty_cosupport_iff`, `Module.cosupport_subsingleton`, `Module.cosupport_subset_zeroLocus_of_le`, `Module.cosupport_subset_of_injective`, `Module.cosupport_subset_of_surjective`, `LinearEquiv.cosupport_eq`, `Module.cosupport_of_exact`, `Module.cosupport_eq_union_of_shortExact`, `Module.cosupport_smul_subset`, `Module.cosupport_quotient_smul_top_subset`, `Module.cosupport_prod`, `Module.cosupport_pi`
- `Module.IsAttachedPrime`, `Module.isAttachedPrime_def`, `Module.attachedPrimes`, `Module.mem_attachedPrimes_iff`, `Module.attachedPrimeSpectrum`, `Module.mem_attachedPrimeSpectrum_iff`, `Module.IsAttachedPrime.isPrime`, `Module.instIsPrimeAttachedPrimes`, `Module.attachedPrimes_subset_cosupport`, `Module.attachedPrimeSpectrum_subset_cosupport`, `Module.attachedPrimes_surjective_subset`, `LinearEquiv.attachedPrimes_eq`, `LinearEquiv.attachedPrimeSpectrum_eq`, `Module.attachedPrimes_subsingleton`, `Module.attachedPrimeSpectrum_subsingleton`, `Module.attachedPrimes_quotient_ideal_smul_top`, `Module.attachedPrimes_quotientSMulTop_singleton`, `Module.attachedPrimes_quotient_ideal_tensorProduct`

**Literature-linked results**

- *theorem, exact match* — Equality cosupport = support on finitely generated modules, short-exact-sequence union laws for cosupport, containment Att_R(M) subseteq Cosupp_R(M), and quotient contravariance of attached primes. (33 declarations; Yassemi 1995; Benson, Iyengar & Krause 2012; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Yassemi 1995](https://doi.org/10.1080/00927879508825288), *Coassociated primes*; [Benson, Iyengar & Krause 2012](https://doi.org/10.1515/crelle.2011.180), *Colocalizing subcategories and cosupport*


### Finite Presentation, Hom Supports, and Thomason Subsets of Prime Spectra

`PaperLib.RingTheory.Support.FinitePresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/FinitePresentation.lean) · 28 public theorems · 0 definitions · 718 lines

This module develops the interaction between finite presentation of modules, supports and associated primes of homomorphism modules, Fitting ideals, and Thomason subsets of prime spectra $\mathrm{Spec}(R)$ over commutative rings.

**Main declarations**

- `Module.support_linearMap_subset`, `Module.support_dual_subset`: upper bounds on supports of homomorphism and dual modules from a finitely presented source.
- `Module.support_linearMap_of_finitePresentation_of_flat`, `Module.support_dual_of_finitePresentation_of_flat`: exact support formulas when the finitely presented source is flat.
- `Module.associatedPrimes_linearMap_subset`, `Module.mem_support_and_exists_colon_singleton_eq_of_linearMap`, `Module.mem_support_and_exists_injective_linearMap_of_linearMap`: inclusion $\mathrm{Ass}_R(\mathrm{Hom}_R(M, N)) \subseteq \mathrm{Ass}_R(N) \cap \mathrm{Supp}_R(M)$ for finite $M$ over any commutative ring, both for radical colon primes (`associatedPrimes`) and for strict point-annihilator and $R / \mathfrak{p}$-embedding associated primes.
- `Module.isAssociatedPrime_linearMap_iff`, `Module.isAssociatedPrime_linearMap_iff_mem_support`, `Module.associatedPrimes_linearMap`, `Module.subsingleton_linearMap_iff_disjoint_support_associatedPrimes`: Bourbaki / Stacks Tag 0ATK description of associated primes and vanishing of $\mathrm{Hom}_R(M, N)$ over a Noetherian ring.
- `TauCeti.fittingIdeal_fg_of_finitePresentation`: every Fitting ideal of a finitely presented module is finitely generated.
- `Module.isRetrocompact_compl_support`, `Module.isCompact_compl_support`, `Module.isConstructible_support`, `Module.isThomasonSubset_support`: Stacks Tag 051B topological finiteness properties of the support of a finitely presented module.
- `PrimeSpectrum.isThomasonSubset_iff_exists_iUnion_zeroLocus_fg`, `Module.isThomasonSubset_iff_exists_directSum_finitePresentation_support_eq`, `PrimeSpectrum.isThomasonSubset_tfae`: Thomason characterizations of module supports on $\mathrm{Spec}(R)$.
- `MvPolynomial.isMaximal_ker_eval_zero`, `MvPolynomial.support_quotient_ker_eval_zero`, `MvPolynomial.not_isThomasonSubset_support_quotient_ker_eval_zero`, `MvPolynomial.not_finitePresentation_quotient_ker_eval_zero`, `MvPolynomial.isMaximal_ker_eval_zero_nat_rat`, `MvPolynomial.support_quotient_ker_eval_zero_nat_rat`, `MvPolynomial.not_isThomasonSubset_support_quotient_ker_eval_zero_nat_rat`, `MvPolynomial.not_finitePresentation_quotient_ker_eval_zero_nat_rat`, `Module.exists_finite_isClosed_support_and_not_isThomasonSubset`: non-Noetherian separation witnesses between closed finite-module supports and Thomason subsets.

**Literature-linked results**

- *theorem, exact match* — Inclusion Supp_R(Hom_R(M, N)) subseteq Supp_R(M) cap Supp_R(N) (with equality when M is finitely presented and flat), Bourbaki formula Ass_R(Hom_R(M, N)) = Supp_R(M) cap Ass_R(N) for finite M, and retrocompactness of Spec(R) \ Supp_R(M) (Thomason subsets). (28 declarations; Thomason 1997; Matsumura 1987; Bourbaki 1989; Eisenbud 1995)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Thomason 1997](https://doi.org/10.1023/a:1017932514274), *The classification of triangulated subcategories*


### Gabriel's and Takahashi's Subcategory Classification Theorems

`PaperLib.RingTheory.Support.GabrielTakahashi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/GabrielTakahashi.lean) · 30 public theorems · 6 definitions · 669 lines

Over a commutative Noetherian ring $R$, this module proves Gabriel's (1962) and Takahashi's (2008) classification theorems for full subcategories of `FGModuleCat.{v} R` on top of `PaperLib.RingTheory.Support.Torsion`:

- **Torsion-free embedding**: over any integral domain $D$, every finitely generated torsion-free $D$-module embeds into `Fin r → D` (`Module.exists_injective_linearMap_fin_of_isTorsionFree`).
- **Gabriel's Theorem**: `supportPreimage_support_eq` recovers $\mathcal{X}$ from $\mathrm{Supp}\,\mathcal{X}$ for Serre classes without `[Small.{v} R]`; under `[Small.{v} R]`, `gabrielSerreOrderIso` gives `SerreClass R ≃o {W // StableUnderSpecialization W}`.
- **Takahashi's Theorem**: `associatedPrimesPreimage_associatedPrimeSpectrum_eq` recovers $\mathcal{X}$ from $\mathrm{Ass}\,\mathcal{X}$ for zero-containing, subobject- and extension-closed classes without `[Small.{v} R]`; under `[Small.{v} R]`, `takahashiOrderIso` gives `SubExtClosedClass R ≃o Set (PrimeSpectrum R)`.
- **Commutativity square & witnesses**: proves commutativity of the Gabriel–Takahashi square, characterizes when `associatedPrimesPreimage W` is Serre (`StableUnderSpecialization W`), and separates `Ass⁻¹ {⊥}` from `Supp⁻¹ V((2))` over $\mathbb{Z}$.

**Main declarations**

- `Module.exists_injective_linearMap_fin_of_isTorsionFree`, `Module.finite_associatedPrimeSpectrum`, `FGModuleCat.SubExtClosedClass`, `FGModuleCat.SerreClass`, `FGModuleCat.serreClassToSubExtClosedClass`, `FGModuleCat.support_mono`, `FGModuleCat.supportPreimage_mono`, `FGModuleCat.associatedPrimeSpectrum_mono`, `FGModuleCat.associatedPrimesPreimage_mono`, `FGModuleCat.quotientPrimeObj_mem_of_mem_associatedPrimeSpectrum`, `FGModuleCat.quotientPrimeObj_mem_of_mem_support`, `FGModuleCat.supportPreimage_support_eq`, `FGModuleCat.gabrielSerreOrderIso`, `FGModuleCat.associatedPrimesPreimage_associatedPrimeSpectrum_eq`, `FGModuleCat.takahashiOrderIso`, `FGModuleCat.support_eq_associatedPrimeSpectrum_of_isSerreClass`, `FGModuleCat.supportPreimage_eq_associatedPrimesPreimage`, `FGModuleCat.takahashiOrderIso_inclusion_eq_gabrielSerreOrderIso`, `FGModuleCat.gabrielSerreOrderIso_symm_eq_takahashiOrderIso_symm`, `FGModuleCat.isClosedUnderQuotients_associatedPrimesPreimage_iff`, `FGModuleCat.isSerreClass_associatedPrimesPreimage_iff`.

**Literature-linked results**

- *theorem, exact match* — Embedding of finitely generated torsion-free modules over a domain into free modules, Gabriel's order isomorphism SerreClass(R) ~=o {W subseteq Spec(R) | StableUnderSpecialization W}, and Takahashi's order isomorphism SubExtClosedClass(R) ~=o Set(PrimeSpectrum R) via Ass. (30 declarations; Gabriel 1962; Takahashi 2008; Matsumura 1987; Stenström 1975)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Takahashi 2008](https://doi.org/10.1112/jlms/jdn056), *Classifying subcategories of modules over a commutative noetherian ring*


### Support Torsion, Prime-Spectrum Associated Primes, and Hom-Orthogonal Subcategories

`PaperLib.RingTheory.Support.Torsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/Torsion.lean) · 78 public theorems · 24 definitions · 1,003 lines

Minimal prime spectra, `PrimeSpectrum`-valued associated primes, support-torsion submodule $\Gamma_W(M)$ and its left-exact endofunctor on `ModuleCat` and `FGModuleCat`, categorical indecomposability of finitely generated modules, subcategory support/associated-prime preimages, and Hom-orthogonal formulas (`D^⊥`, `^⊥ D`). Reuses Mathlib's `StableUnderSpecialization`, `PaperLib.Topology.Sets.SpecializationClosure.Defs`, `PaperLib.RingTheory.Support.{Basic, FinitePresentation}`, and `TauCeti`. For `R : Type u`, `[Small.{v} R]` is assumed strictly where $R / \mathfrak{p}$ is shrunk into `FGModuleCat.{v} R`.

**Main declarations**

- `PrimeSpectrum.minimalPrimeSpectrum`, `Module.associatedPrimeSpectrum`, `Module.supportTorsion`, `Module.IsSupportTorsion`, `Module.IsSupportTorsionfree`, `Module.supportTorsionEquivOfExact`, `Module.quotientSupportTorsionEquivOfExact`, `Module.associatedPrimeSpectrum_supportTorsion`, `Module.associatedPrimeSpectrum_quotient_supportTorsion`, `ModuleCat.supportTorsionFunctor`, `FGModuleCat.homLinearEquiv`, `FGModuleCat.indecomposable_iff_isIndecomposableModule`, `FGModuleCat.quotientPrimeObj`, `FGModuleCat.supportTorsionFunctor`, `FGModuleCat.rightOrthogonal_eq_associatedPrimesPreimage_compl_support`, `FGModuleCat.leftOrthogonal_eq_supportPreimage_compl_associatedPrimeSpectrum`.

**Literature-linked results**

- *theorem, exact match* — Finiteness of minimalPrimeSpectrum over Noetherian rings, left-exactness and idempotence of Gamma_W for specialization-stable W, characterization IsSupportTorsion W M &lt;-> Ass(M) subseteq W, and Hom-orthogonality characterizations. (94 declarations; Gabriel 1962; Takahashi 2008; Stenström 1975; Matsumura 1987)

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Takahashi 2008](https://doi.org/10.1112/jlms/jdn056), *Classifying subcategories of modules over a commutative noetherian ring*


### Weakly Associated Primes of Modules over Arbitrary Commutative Rings

`PaperLib.RingTheory.Support.WeaklyAssociated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/WeaklyAssociated.lean) · 56 public theorems · 5 definitions · 672 lines

This module develops Bourbaki's theory of **weakly associated primes** (*Commutative Algebra*, Ch. IV, §1, Ex. 17; Stacks Project Tag 0546, Lemma 10.66.5) of submodules and modules over arbitrary (not necessarily Noetherian) commutative semirings and commutative rings, modeled directly alongside Mathlib's `Submodule.IsAssociatedPrime`, `IsAssociatedPrime`, and `associatedPrimes`:

- **Definitions and invariance**: an ideal $\mathfrak{p} \le R$ is weakly associated to a submodule $N \le M$ if $\mathfrak{p}$ is a minimal prime over the colon ideal $(N :_R \{x\})$ for some $x \in M$, and weakly associated to the module $M$ if $\mathfrak{p}$ is a minimal prime over the element annihilator $(0 :_R \{x\}) = \mathrm{Ann}_R(R \cdot x)$ for some $x \in M$. Weakly associated primes are prime ideals, push forward along injective $R$-linear maps, and are invariant under $R$-linear equivalences.
- **Comparison with `associatedPrimes` and Noetherian coincidence**: every radical-annihilator associated prime $\mathfrak{p} = \sqrt{(0 :_R \{x\})}$ is weakly associated, giving $\mathrm{Ass}_R(M) \subseteq \mathrm{WeakAss}_R(M)$ unconditionally, with equality $\mathrm{WeakAss}_R(M) = \mathrm{Ass}_R(M)$ over any Noetherian commutative semiring.
- **Unconditional nonemptiness, support stratification, and exactness**: over any commutative semiring $R$, $\mathrm{WeakAss}_R(M) \ne \emptyset \iff M \ne 0$ (and $\mathrm{WeakAss}_R(M) = \emptyset \iff M = 0$). Over any commutative ring $R$ (without any Noetherian hypothesis), $\mathrm{WeakAss}_R(M) \subseteq \mathrm{Supp}_R(M)$, $\mathrm{Supp}_R(M) = \bigcup_{\mathfrak{q} \in \mathrm{WeakAss}_R(M)} \mathcal{V}(\mathfrak{q}) = \mathrm{sp}(\mathrm{WeakAss}_R(M))$, minimal primes of $\mathrm{Supp}_R(M)$ coincide with minimal weakly associated primes, and left-exact sequences and submodules satisfy $\mathrm{WeakAss}_R(N) \subseteq \mathrm{WeakAss}_R(M) \subseteq \mathrm{WeakAss}_R(N) \cup \mathrm{WeakAss}_R(M / N)$.
- **Non-Noetherian Boolean separation witness**: for the Boolean product ring $R = \prod_{n \in \mathbb{N}} \mathbb{Z} / 2\mathbb{Z}$ and the ideal $I$ of finitely supported sequences, $R / I$ is nontrivial with $\mathrm{WeakAss}_R(R / I) \ne \emptyset$ whereas $\mathrm{Ass}_R(R / I) = \emptyset$.

**Main declarations**

- `Submodule.IsWeaklyAssociatedPrime`, `Submodule.weaklyAssociatedPrimes`, `IsWeaklyAssociatedPrime`, `weaklyAssociatedPrimes`: weakly associated primes of submodules and modules over arbitrary commutative semirings.
- `isWeaklyAssociatedPrime_iff_exists_annihilator_span_singleton`, `IsWeaklyAssociatedPrime.map_of_injective`, `LinearEquiv.weaklyAssociatedPrimes_eq`: cyclic annihilator characterization and functorial invariance.
- `Submodule.IsAssociatedPrime.isWeaklyAssociatedPrime`, `IsAssociatedPrime.isWeaklyAssociatedPrime`, `associatedPrimes_subset_weaklyAssociatedPrimes`, `isWeaklyAssociatedPrime_iff_isAssociatedPrime`, `weaklyAssociatedPrimes_eq_associatedPrimes`: unconditional inclusion and Noetherian coincidence.
- `Module.nonempty_weaklyAssociatedPrimes`, `Module.weaklyAssociatedPrimes_eq_empty_iff_subsingleton`, `Module.nonempty_weaklyAssociatedPrimes_iff_nontrivial`: unconditional nonemptiness criteria.
- `IsWeaklyAssociatedPrime.mem_support`, `Module.mem_support_iff_exists_weaklyAssociatedPrimes_le`, `Module.support_eq_biUnion_zeroLocus_weaklyAssociatedPrimes`, `Module.support_eq_specializationClosure_weaklyAssociatedPrimes`, `Module.minimal_mem_support_iff_minimal_mem_weaklyAssociatedPrimes`, `Module.mem_weaklyAssociatedPrimes_of_minimal_mem_support`: unconditional support stratification.
- `Module.weaklyAssociatedPrimes_subset_of_injective`, `Module.weaklyAssociatedPrimes_subset_union_of_exact`, `Module.weaklyAssociatedPrimes_prod`, `Submodule.weaklyAssociatedPrimes_submodule_subset`, `Submodule.weaklyAssociatedPrimes_subset_union_quotient`, `Submodule.weaklyAssociatedPrimes_quotient`, `Module.weaklyAssociatedPrimes_quotient_of_isPrimary`, `Module.weaklyAssociatedPrimes_quotient_of_isPrime`: exactness, submodule, product, and quotient laws.
- `Ideal.finiteSupport`, `Module.nontrivial_quotient_finiteSupport_nat_zmod_two`, `Module.nonempty_weaklyAssociatedPrimes_quotient_finiteSupport_nat_zmod_two`, `Module.associatedPrimes_quotient_finiteSupport_nat_zmod_two_eq_empty`, `Module.associatedPrimes_ssubset_weaklyAssociatedPrimes_quotient_finiteSupport`: non-Noetherian separation of `associatedPrimes` and `weaklyAssociatedPrimes` over `ℕ → ZMod 2`.

**Literature-linked results**

- *theorem, exact match* — Inclusion Ass_R(M) subseteq Ass_f(M) with equality over Noetherian rings, non-emptiness of Ass_f(M) for every nonzero module over any commutative ring, left-exactness on short exact sequences, and exact localization correspondence. (59 declarations; Bourbaki 1989; Matsumura 1987)

**Sources**: Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Weakly Laskerian and FSF Modules

`PaperLib.RingTheory.Support.WeaklyLaskerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Support/WeaklyLaskerian.lean) · 25 public theorems · 2 definitions · 403 lines

This module introduces two standard finiteness conditions on modules over a commutative ring $R$:

- **Weakly Laskerian modules** (Divaani-Aazar and Mafi, 2005): an $R$-module $M$ satisfies `Module.IsWeaklyLaskerian R M` if $\mathrm{Ass}_R(M / N)$ is finite for every submodule $N \le M$.
- **FSF modules** (Quy, 2010): an $R$-module $M$ satisfies `Module.IsFSF R M` if there exists a finitely generated submodule $N \le M$ whose quotient $M / N$ has finite support $\mathrm{Supp}_R(M / N)$ in $\mathrm{Spec}(R)$.

**Main declarations**

- `Submodule.associatedPrimes_eq_quotient`: equality between `N.associatedPrimes` and `associatedPrimes R (M ⧸ N)`.
- `Module.IsWeaklyLaskerian`, `Module.isWeaklyLaskerian_def`, `Module.isWeaklyLaskerian_iff`, `Module.isWeaklyLaskerian_iff_finite_associatedPrimeSpectrum`, `Module.IsWeaklyLaskerian.finite_associatedPrimes`, `Module.IsWeaklyLaskerian.finite_associatedPrimeSpectrum`, `Module.isWeaklyLaskerian_of_subsingleton`, `LinearEquiv.isWeaklyLaskerian_iff`, `Module.IsWeaklyLaskerian.quotient`, `Module.IsWeaklyLaskerian.of_injective`, `Module.IsWeaklyLaskerian.submodule`, `Module.IsWeaklyLaskerian.of_isLasker`, `Module.isWeaklyLaskerian_of_isNoetherian`: weakly Laskerian modules and inheritance.
- `Module.IsFSF`, `Module.isFSF_def`, `Module.isFSF_iff`, `Module.isFSF_of_subsingleton`, `Module.isFSF_of_finite`, `LinearEquiv.isFSF_iff`, `Module.IsFSF.of_surjective`, `Module.IsFSF.quotient`: FSF modules and quotient permanence.
- `Module.isFSF_directSum_nat_quotient_span_two_int`, `Module.isWeaklyLaskerian_directSum_nat_quotient_span_two_int`, `Module.not_finite_directSum_nat_quotient_span_two_int`, `Module.not_isWeaklyLaskerian_directSum_prime_int`, `Module.not_isFSF_directSum_prime_int`: separating witnesses over $\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Submodule, quotient, and extension closure of weakly Laskerian and FSF modules, Noetherian and Laskerian implications, and explicit Z-module counterexamples separating Noetherian, Laskerian, weakly Laskerian, and FSF classes. (25 declarations; Divaani-Aazar & Mafi 2006; Bahmanpour 2014; Matsumura 1987)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; Bourbaki 1989, *Commutative algebra. Chapters 1--7*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Divaani-Aazar & Mafi 2006](https://doi.org/10.1080/00927870500387945), *Associated Primes of Local Cohomology Modules of Weakly Laskerian Modules*; [Bahmanpour 2014](https://doi.org/10.7146/math.scand.a-18002), *On the Category of Weakly Laskerian Cofinite Modules*


