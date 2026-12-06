# Artinian

Area `PaperLib.RingTheory.Artinian` of DeepMind's PaperLib: 26 modules, 1,135 public theorems, 118 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CEPRing` | 17 | Rings Whose Cyclic Modules Embed Essentially into Projective Modules (CEP Rings) |
| `CEPRingArtinian` | 6 | Artinianity of CEP Rings (Jain–López-Permouth and Gómez Pardo–Guil Asensio) |
| `CEPRingArtinian/Semiartinian` | 7 | Left Semiartinianity and Finiteness of Simple Classes for Left CEP Rings |
| `Cogenerated` | 17 | Finitely Cogenerated Modules |
| `CompositionSeries/BimoduleDuality` | 61 | Bimodule Duality and Orthogonal $\Omega$-Length Duality |
| `CompositionSeries/OmegaLength` | 52 | $\Omega$-Composition Lengths of Finite-Length Modules |
| `FittingIdempotent` | 63 | Fitting Idempotents and Hida's Ordinary Projector in Artinian Rings |
| `GorensteinSocle` | 94 | Gorenstein Artinian Local Rings, Socle Essentiality, and Canonical Modules |
| `OrdinaryPart` | 65 | Functoriality, Surjective Base Change, and Prime Localization of Ordinary Parts |
| `PeriodicRing` | 18 | Periodic Rings, $\pi$-UU Rings, Chacron's Criterion, and Matrix Strong $\pi$-Regularity |
| `PiRegular` | 45 | $\pi$-Regular Semirings, Reduced Quotients, Semiring Radicals, and Noetherian--Artinian Theory |
| `PolynomialZeroDivisor` | 71 | Zero Divisors and Polynomial Rings over Artinian Local Rings |
| `PrincipalIdeal` | 64 | Commutative Artinian Principal Ideal Rings |
| `ProjectiveFree` | 31 | Projective-Free Modules, Artinian Core Decompositions, and Projective Hom Multiplicity |
| `PruferSecondary` | 13 | Arithmetic Witnesses and the Prüfer $p$-Group for Secondary Representations |
| `QuasiFrobenius` | 71 | Annihilator Involution, Quasi-Frobenius Rings, and Artinian Principal Ideal Rings |
| `SecondaryRepresentation` | 29 | Secondary Modules and Secondary Representations |
| `Semiartinian/Basic` | 74 | Loewy Series, Semiartinian Modules, Radical-Quotient Criteria, and Hollow/Local Modules |
| `Semiartinian/CornerModule` | 62 | Idempotent Corner Modules, Coinduction, and Semiartinian Descent |
| `Semiartinian/DicksonTorsion` | 56 | Dickson Torsion Submodule and Dickson Splitting Properties |
| `Semiartinian/HollowDim` | 63 | Coindependent Submodule Families, Hollow Dimension, and Semilocal Finiteness |
| `SmithNormalForm` | 31 | Two-by-Two Smith Normal Form over Artinian Local Principal Ideal Rings |
| `SocleFreeness` | 21 | Socle Freeness over Gorenstein Artin Rings and Complete Intersection Embedding Bounds |
| `StronglyPiRegular` | 63 | Strongly $\pi$-Regular Semirings and Rings, Dischinger's Theorem, and Azumaya's Equivalence |
| `Unitization` | 24 | Local and Artinian Structure of Nilpotent Forced Unitizations |
| `WedderburnMalcev` | 17 | Wedderburn--Malcev Splitting for Finite Prime-Characteristic Rings |

### Rings Whose Cyclic Modules Embed Essentially into Projective Modules (CEP Rings)

`PaperLib.RingTheory.Artinian.CEPRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/CEPRing.lean) · 17 public theorems · 2 definitions · 690 lines

A ring `R` is a **left CEP ring** (`Ring.IsLeftCEPRing R`) if every cyclic left `R`-module embeds essentially into a projective left `R`-module, and a **right CEP ring** (`Ring.IsRightCEPRing R`) if every cyclic right `R`-module embeds essentially into a projective right `R`-module (equivalently `Ring.IsLeftCEPRing Rᵐᵒᵖ`).

**Main declarations**

- `Ring.IsLeftCEPRing`, `Ring.IsRightCEPRing`, `Ring.isLeftCEPRing_def`, `Ring.isLeftCEPRing_iff`, `Ring.isRightCEPRing_def`, `Ring.isRightCEPRing_iff`, `Ring.isRightCEPRing_iff_isLeftCEPRing_mulOpposite`, `RingEquiv.isLeftCEPRing_iff`, `RingEquiv.isRightCEPRing_iff`.
- `Ring.exists_injective_fin_pi_of_isEssential_projective`, `Ring.IsLeftCEPRing.forall_cyclic`, `Ring.isLeftCEPRing_iff_forall_cyclic`: universe-polymorphic invariance of `IsLeftCEPRing`.
- `Ring.isArtinianRing_of_isLeftCEPRing_of_fg_isEssential_socle`: unconditional Vámos finite-cogeneration base case under standard Lean axioms.
- `Ring.isLeftCEPRing_of_isSemisimpleRing`, `Ring.isLeftCEPRing_zmod_four`, `Ring.not_isLeftCEPRing_int`, `Ring.not_isLeftCEPRing_trivSqZeroExt_rat_prod`: concrete examples and separation witnesses under standard Lean axioms.

**Sources**: [Jain & López-Permouth 1990](https://doi.org/10.1016/0021-8693(90)90052-p), *Rings whose cyclics are essentially embeddable in projective modules*; [Gómez Pardo & Guil Asensio 1997](https://doi.org/10.1090/s0002-9947-97-01529-8), *Essential embedding of cyclic modules in projectives*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*


### Artinianity of CEP Rings (Jain–López-Permouth and Gómez Pardo–Guil Asensio)

`PaperLib.RingTheory.Artinian.CEPRingArtinian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/CEPRingArtinian.lean) · 6 public theorems · 0 definitions · 1,002 lines

Every left CEP ring (a ring whose cyclic left modules all embed essentially into projective left modules) is left Artinian, and dually every right CEP ring is right Artinian.

**Main declarations**

- `Ring.isArtinianRing_of_isLeftCEPRing`: every left CEP ring is left Artinian (Jain–López-Permouth 1990, Theorem 5, and Gómez Pardo–Guil Asensio 1997, Theorem 3.7).
- `Ring.isArtinianRing_op_of_isRightCEPRing`: opposite-ring corollary showing that every right CEP ring is right Artinian.
- `Ring.isArtinianRing_and_isLeftCEPRing_zmod_four`, `Ring.isArtinianRing_op_and_isRightCEPRing_zmod_four`, `Ring.not_isLeftCEPRing_and_not_isArtinianRing_int`, `Ring.isArtinianRing_and_not_isLeftCEPRing_trivSqZeroExt_rat_prod`: concrete examples and counterexamples.

**Sources**: [Jain & López-Permouth 1990](https://doi.org/10.1016/0021-8693(90)90052-p), *Rings whose cyclics are essentially embeddable in projective modules*; [Gómez Pardo & Guil Asensio 1997](https://doi.org/10.1090/s0002-9947-97-01529-8), *Essential embedding of cyclic modules in projectives*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*


### Left Semiartinianity and Finiteness of Simple Classes for Left CEP Rings

`PaperLib.RingTheory.Artinian.CEPRingArtinian.Semiartinian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/CEPRingArtinian/Semiartinian.lean) · 7 public theorems · 0 definitions · 1,349 lines

Finite-subset left annihilators, radical-socle duality, finiteness of simple left module classes, and left semiartinianity for left CEP rings.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_finset_leftAnnihilator_of_isLeftCEPRing`, `socle_mul_right_mem`, `mem_jacobson_iff_mul_socle_eq_zero`, `exists_ideal_not_le_jacobson_and_socle_equiv_of_isMaximal`, `exists_finite_simple_representatives_of_isLeftCEPRing`, `rightAnnihilator_socle_le_jacobson_of_isLeftCEPRing`, `isSemiartinian_of_isLeftCEPRing`

**Sources**: [Jain & López-Permouth 1990](https://doi.org/10.1016/0021-8693(90)90052-p), *Rings whose cyclics are essentially embeddable in projective modules*; [Gómez Pardo & Guil Asensio 1997](https://doi.org/10.1090/s0002-9947-97-01529-8), *Essential embedding of cyclic modules in projectives*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Finitely Cogenerated Modules

`PaperLib.RingTheory.Artinian.Cogenerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/Cogenerated.lean) · 17 public theorems · 1 definitions · 627 lines

This module introduces the dual finiteness condition of finitely cogenerated left modules over associative unital semirings and rings:

1. **Definition and characterizations (`PaperLib.Module.IsFinitelyCogenerated`)**: a left `R`-module `M` is *finitely cogenerated* if every set `S` of submodules of `M` with `sInf S = ⊥` admits a finite subset `F ⊆ S` with `F.inf id = ⊥`, together with the indexed-family characterizations `PaperLib.Module.IsFinitelyCogenerated.exists_finset_iInf_eq_bot` and `PaperLib.Module.IsFinitelyCogenerated.of_forall_iInf_eq_bot`.
2. **Stability and Artinian implication**: closure under injective linear maps (`PaperLib.Module.IsFinitelyCogenerated.of_injective`), invariance under linear equivalences (`PaperLib.Module.IsFinitelyCogenerated.congr`), and automatic finite cogeneration of Artinian modules (`PaperLib.Module.IsFinitelyCogenerated.of_isArtinian`).
3. **Extensions, products, and finite-subproduct projection embeddings**: closure under short exact sequences (`PaperLib.Module.IsFinitelyCogenerated.of_exact`), binary products (`PaperLib.Module.IsFinitelyCogenerated.prod`), and finite direct products (`PaperLib.Module.IsFinitelyCogenerated.pi`) over rings, as well as the projection-embedding lemma `PaperLib.LinearMap.exists_finset_pi_comp_injective` into infinite direct products over semirings.
4. **Nontrivial witnesses and sharpness counterexamples**: positive witnesses `ℚ` and `Fin 2 → ℚ` (`PaperLib.Module.isFinitelyCogenerated_rat`, `PaperLib.Module.isFinitelyCogenerated_fin_two_rat`), negative witnesses `ℤ`, `ℕ → R`, and `⨁ _ : ℕ, R` (`PaperLib.Module.not_isFinitelyCogenerated_int`, `PaperLib.Module.not_isFinitelyCogenerated_pi_nat`, `PaperLib.Module.not_isFinitelyCogenerated_directSum_nat`), the cyclic finitely generated submodule of `ℕ → R` failing finite support and finite-subproduct containment (`PaperLib.Module.exists_fg_submodule_not_finite_support_pi`, `PaperLib.Module.exists_fg_submodule_not_le_finite_pi`), and the `NNRat`-module counterexample on `ℚ` and `ℚ × ℚ` demonstrating that `of_exact`, `prod`, and `pi` require a ring rather than a semiring.

**Main declarations**

- `PaperLib.Module.IsFinitelyCogenerated`, `PaperLib.Module.isFinitelyCogenerated_def`, `PaperLib.Module.isFinitelyCogenerated_iff`: finitely cogenerated modules and defining characterizations.
- `PaperLib.Module.IsFinitelyCogenerated.exists_finset_iInf_eq_bot`, `PaperLib.Module.IsFinitelyCogenerated.of_forall_iInf_eq_bot`: indexed-family infimum characterizations.
- `PaperLib.Module.IsFinitelyCogenerated.of_injective`, `PaperLib.Module.IsFinitelyCogenerated.congr`, `PaperLib.Module.IsFinitelyCogenerated.of_isArtinian`: submodule/embedding closure, equivalence invariance, and Artinian implication.
- `PaperLib.Module.IsFinitelyCogenerated.of_exact`, `PaperLib.Module.IsFinitelyCogenerated.prod`, `PaperLib.Module.IsFinitelyCogenerated.pi`: exact-sequence and finite-product closure over rings.
- `PaperLib.LinearMap.exists_finset_pi_comp_injective`: finite-subproduct projection embedding for injective linear maps out of finitely cogenerated modules.
- `PaperLib.Module.isFinitelyCogenerated_rat`, `PaperLib.Module.isFinitelyCogenerated_fin_two_rat`, `PaperLib.Module.not_isFinitelyCogenerated_int`, `PaperLib.Module.not_isFinitelyCogenerated_pi_nat`, `PaperLib.Module.not_isFinitelyCogenerated_directSum_nat`, `PaperLib.Module.exists_fg_submodule_not_finite_support_pi`, `PaperLib.Module.exists_fg_submodule_not_le_finite_pi`, `PaperLib.Module.isFinitelyCogenerated_nnrat_rat`, `PaperLib.Module.not_isFinitelyCogenerated_nnrat_rat_prod`: nontrivial witnesses and sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Proves stability of finite cogeneration under submodules, isomorphisms, and short exact sequences, embedding into finite products, and basic examples/non-examples. (6 declarations; Anderson & Fuller 1992)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Bimodule Duality and Orthogonal $\Omega$-Length Duality

`PaperLib.RingTheory.Artinian.CompositionSeries.BimoduleDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/CompositionSeries/BimoduleDuality.lean) · 61 public theorems · 14 definitions · 1,487 lines

Let `R` and `S` be associative unital rings and let `U` be an `R`-`S` bimodule (`[Module R U] [Module Sᵐᵒᵖ U] [SMulCommClass R Sᵐᵒᵖ U]`). Given a left `R`-module `M`, a right `S`-module `N` (`[Module Sᵐᵒᵖ N]`), and a pairing `ϖ : M →ₗ[R] N →ₗ[Sᵐᵒᵖ] U`, we define the orthogonal submodules `PaperLib.Submodule.rightOrthogonal ϖ C` (`C^⊥`) and `PaperLib.Submodule.leftOrthogonal ϖ D` (`^⊥D`) together with pairing nondegeneracy `PaperLib.LinearMap.IsNondegenerate ϖ`.

**Main declarations**

- `PaperLib.Submodule.rightOrthogonal`, `PaperLib.Submodule.leftOrthogonal`, `PaperLib.Submodule.orthogonalGaloisConnection`
- `PaperLib.LinearMap.IsNondegenerate`, `PaperLib.LinearMap.mulPairing`, `PaperLib.LinearMap.piDotPairing`
- `PaperLib.Ring.IsSimpleDualBimodule`, `PaperLib.DivisionRing.instIsSimpleDualBimodule`, `PaperLib.Ring.IsQuasiFrobenius.instIsSimpleDualBimodule`
- `PaperLib.Submodule.isNoetherian_and_isArtinian_of_nondegenerate`, `PaperLib.Submodule.length_eq_of_isNondegenerate`, `PaperLib.Submodule.leftOrthogonal_rightOrthogonal`, `PaperLib.Submodule.rightOrthogonal_leftOrthogonal`, `PaperLib.Submodule.orthogonalOrderIso`
- `PaperLib.Module.omegaLength_add_omegaLength_leftOrthogonal`, `PaperLib.Module.omegaLength_add_omegaLength_rightOrthogonal`
- `PaperLib.Submodule.leftOrthogonal_piDotPairing_pi_bot`, `PaperLib.Submodule.leftOrthogonal_piDotPairing_pi_univ_const`

**Literature-linked results**

- *theorem, exact match* — Lattice laws for orthogonal complements and complementary Ω-composition length identities l_Ω(L) + l_{Ω*}(L⊥) = l_Ω(M). (4 declarations; Anderson & Fuller 1992; Lam 1999)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### $\Omega$-Composition Lengths of Finite-Length Modules

`PaperLib.RingTheory.Artinian.CompositionSeries.OmegaLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/CompositionSeries/OmegaLength.lean) · 52 public theorems · 5 definitions · 1,017 lines

Let `R` be an associative unital ring, `M` a left `R`-module, and `W : ι → Type*` a family of left `R`-modules (representing a collection `\Omega` of simple `R`-modules without assuming `Finite ι` or `Fintype ι`). For a composition series `s : CompositionSeries (Submodule R M)`, `PaperLib.Submodule.omegaCompositionLength s W` counts the indices `j : Fin s.length` whose composition factor is isomorphic to at least one `W i` — preventing double counting when `W` repeats isomorphism classes. When `M` has finite length (`[IsNoetherian R M] [IsArtinian R M]`), Jordan--Hölder invariance yields the module invariant `PaperLib.Module.omegaLength R M W`, formalized unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.Submodule.omegaCompositionLength`, `PaperLib.Submodule.omegaCompositionLength_def`, `PaperLib.Submodule.omegaCompositionLength_eq_of_head_eq_of_last_eq`: series-level `\Omega`-length and its Jordan--Hölder invariance.
- `PaperLib.Module.omegaLength`, `PaperLib.Module.omegaLength_def`, `PaperLib.Submodule.omegaCompositionLength_eq_omegaLength`: `\Omega`-composition length `\rho_\Omega(M)` for finite-length modules.
- `PaperLib.Module.omegaLength_eq_length_of_forall_isSimpleModule`, `PaperLib.Module.omegaLength_eq_finrank`: coincidence with `Module.length` when `W` covers all simple `R`-modules, and with `Module.finrank` over a division ring.
- `PaperLib.Module.omegaLength_eq_submodule_add_quotient`, `PaperLib.Module.omegaLength_eq_add_of_exact`, `PaperLib.Module.omegaLength_eq_add_quotient_of_le`: additivity in short exact sequences and intervals.
- `PaperLib.Module.omegaLength_mono_submodule`, `PaperLib.Module.omegaLength_step_up`, `PaperLib.Module.omegaLength_step_down_between`, `PaperLib.Module.omegaLength_step_down`, `PaperLib.Module.omegaLength_sup_add_inf`: submodule monotonicity, upward and downward one-step refinement, and Grassmann modularity.
- `PaperLib.Module.omegaLength_prod`, `PaperLib.Module.omegaLength_pi`, `PaperLib.Module.omegaLength_pi_const`, `PaperLib.Module.omegaLength_pi_finset_compl_bot`, `PaperLib.Module.omegaLength_pi_univ_const`: finite product, coordinate-support, and uniform-power formulas.

**Literature-linked results**

- *theorem, exact match* — Monotonicity, additivity on submodule–quotient exact sequences, lattice modularity l_Ω(L ⊔ K) + l_Ω(L ⊓ K) = l_Ω(L) + l_Ω(K), and finite product additivity. (6 declarations; Anderson & Fuller 1992; Lam 1999)

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Fitting Idempotents and Hida's Ordinary Projector in Artinian Rings

`PaperLib.RingTheory.Artinian.FittingIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/FittingIdempotent.lean) · 63 public theorems · 7 definitions · 668 lines

This module develops the commutative-algebraic theory of Fitting idempotents, Hida's ordinary projector in commutative Artinian rings, and the Fitting product decomposition into ordinary and nilpotent factors:

1. **Fitting idempotents in commutative rings**: the predicate structure `IsFittingIdempotent` characterizing an idempotent $e \in B$ attached to $u \in B$ on which $u$ acts invertibly ($\exists w,\; e u w = e$) and on whose complementary factor $(1 - e) u$ is nilpotent, together with uniqueness of the Fitting idempotent, functoriality under ring homomorphisms and ring equivalences, stability under positive powers and direct products, and evaluation on units, nilpotent elements, and idempotents.
2. **Hida's ordinary projector and the Fitting decomposition in commutative Artinian rings**: existence and uniqueness of `IsArtinianRing.ordinaryIdempotent`, characterizations of when the ordinary projector equals $1$ (units) or $0$ (nilpotent elements), the ordinary quotient `IsArtinianRing.OrdinaryPart` and nilpotent quotient `IsArtinianRing.NilpotentPart`, the canonical $R$-algebra isomorphism `IsArtinianRing.fittingAlgEquivProd`, nontriviality criteria for both factors, and the universal factorization `IsArtinianRing.liftOrdinaryPart` and equivalence `IsArtinianRing.liftOrdinaryPartEquiv` of ring homomorphisms inverting $u$.
3. **Concrete product and quotient witnesses**: non-vacuous and non-tautological realizations of `IsFittingIdempotent` on $K \times K$ and on the nontrivial quotient ring $\mathbb{Z} \mathbin{/} \langle 12 \rangle$ with distinct operator and nonzero nilpotent complement.

**Main declarations**

- `IsFittingIdempotent`, `isFittingIdempotent_def`, `isFittingIdempotent_iff`: predicate structure characterizing the Fitting (ordinary) idempotent $e \in B$ attached to an element $u \in B$.
- `IsFittingIdempotent.unique`, `IsFittingIdempotent.map`, `RingEquiv.isFittingIdempotent_iff`, `IsFittingIdempotent.map_eq_one_of_isUnit`, `IsFittingIdempotent.map_eq_zero_of_isNilpotent`, `IsFittingIdempotent.pow`, `IsFittingIdempotent.prod_iff`: uniqueness, functoriality, power invariance, and direct-product stability for Fitting idempotents.
- `IsArtinianRing.existsUnique_isFittingIdempotent`, `IsArtinianRing.ordinaryIdempotent`, `IsArtinianRing.isFittingIdempotent_ordinaryIdempotent`, `IsFittingIdempotent.eq_ordinaryIdempotent`, `IsArtinianRing.ordinaryIdempotent_eq_one_iff`, `IsArtinianRing.ordinaryIdempotent_eq_zero_iff`, `IsArtinianRing.ordinaryIdempotent_pow`, `IsArtinianRing.ordinaryIdempotent_prod`: Hida's ordinary projector $e(u) \in B$ in a commutative Artinian ring $B$ and its algebraic laws.
- `IsArtinianRing.OrdinaryPart`, `IsArtinianRing.NilpotentPart`, `IsArtinianRing.fittingAlgEquivProd`, `IsArtinianRing.isUnit_mk_ordinaryPart`, `IsArtinianRing.isNilpotent_mk_nilpotentPart`, `IsArtinianRing.nontrivial_ordinaryPart_iff`, `IsArtinianRing.nontrivial_nilpotentPart_iff`: the ordinary and nilpotent quotients and the Fitting $R$-algebra decomposition $B \simeq_R B^{\mathrm{ord}}(u) \times B^{\mathrm{nil}}(u)$.
- `IsArtinianRing.liftOrdinaryPart`, `IsArtinianRing.liftOrdinaryPart_mk`, `IsArtinianRing.liftOrdinaryPart_comp_mk`, `IsArtinianRing.liftOrdinaryPart_unique`, `IsArtinianRing.liftOrdinaryPartEquiv`: universal factorization of ring homomorphisms inverting $u$ through $B^{\mathrm{ord}}(u)$.

**Sources**: [Hida 1986](https://doi.org/10.1007/bf01390329), *Galois representations into GL2 (Z p [[X]]) attached to ordinary cusp forms*; [Hida 1986](https://doi.org/10.24033/asens.1507), *Iwasawa modules attached to congruences of cusp forms*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*


### Gorenstein Artinian Local Rings, Socle Essentiality, and Canonical Modules

`PaperLib.RingTheory.Artinian.GorensteinSocle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/GorensteinSocle.lean) · 94 public theorems · 7 definitions · 954 lines

This module develops the ideal socle functor $\mathrm{Soc}_I(M) = (0 :_M I)$ (`Ideal.socle`, `Ideal.socleMap`, `Ideal.socleEquiv`), its unification over local rings $(R, \mathfrak{m}_R)$ with the intrinsic module socle `TauCeti.socle`, essentiality (`TauCeti.IsEssential`) and injectivity detection, Gorenstein Artinian local rings (`IsLocalRing.IsGorensteinArtin`) and the local Ikeda–Nakayama six-way equivalence with `IsQuasiFrobeniusRing`, trivial square-zero extension socle and length formulas, and zero-dimensional canonical modules (`Module.IsCanonicalModule`).

**Main declarations**

- `Ideal.socle`, `Ideal.socleMap`, `Ideal.socleEquiv`, `Ideal.socleProdEquiv`, `Ideal.soclePiEquiv`: ideal socle functor $(0 :_M I)$, left exactness, and product decompositions.
- `IsLocalRing.socle_maximalIdeal_eq_socle`, `IsLocalRing.isEssential_socle_maximalIdeal`, `LinearMap.injective_iff_socleMap_maximalIdeal_injective`: unification with `TauCeti.socle`, essentiality via `TauCeti.IsEssential`, and injectivity detection.
- `IsLocalRing.IsGorensteinArtin`, `RingEquiv.isGorensteinArtin_iff`, `IsLocalRing.isGorensteinArtin_tfae`: Gorenstein Artinian local rings and the six-way equivalence.
- `TrivSqZeroExt.socle_maximalIdeal_eq_maximalIdeal`, `DualNumber.isGorensteinArtin`, `TrivSqZeroExt.not_isGorensteinArtin_prod_self`: square-zero extension socle/length witnesses.
- `Module.IsCanonicalModule`, `LinearEquiv.isCanonicalModule_iff`, `IsLocalRing.isCanonicalModule_self_iff_isGorensteinArtin`: canonical modules over Artinian local rings.

**Sources**: [Bass 1963](https://doi.org/10.1007/bf01112819), *On the ubiquity of Gorenstein rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Ikeda & Nakayama 1954](https://doi.org/10.1090/s0002-9939-1954-0060489-9), *On Some Characteristic Properties of Quasi-Frobenius and Regular Rings*; [Aoyama 1983](https://doi.org/10.1215/kjm/1250521612), *Some basic results on canonical modules*; [Geramita, Kreuzer & Robbiano 1993](https://doi.org/10.1090/s0002-9947-1993-1102886-5), *Cayley-Bacharach Schemes and Their Canonical Modules*


### Functoriality, Surjective Base Change, and Prime Localization of Ordinary Parts

`PaperLib.RingTheory.Artinian.OrdinaryPart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/OrdinaryPart.lean) · 65 public theorems · 12 definitions · 928 lines

This module develops functoriality, surjective base-change comparison, and ordinary prime localization for Hida's ordinary part `IsArtinianRing.OrdinaryPart`:

1. **Commutativity of $u$-equivariant additive maps with Fitting idempotents**: any additive endomorphism $t : A \to A$ commuting with multiplication by $u \in A$ automatically commutes with multiplication by any Fitting idempotent $e$ of $u$ (`IsFittingIdempotent.addMonoidHom_mul_eq`) and stabilizes the non-ordinary principal ideal $\langle 1 - e \rangle$.
2. **Unconditional functoriality and commuting endomorphisms on ordinary parts**: every ring homomorphism $f : A \to B$ (respectively, $R$-algebra homomorphism $f : A \to_R B$) between commutative Artinian rings induces `IsArtinianRing.OrdinaryPart.mapRingHom` (respectively, `IsArtinianRing.OrdinaryPart.mapAlgHom`) from $A^{\mathrm{ord}}(u)$ to $B^{\mathrm{ord}}(f(u))$, compatible with identities, composition, ring and algebra equivalences, and $u$-commuting $R$-linear endomorphisms (`IsArtinianRing.OrdinaryPart.mapEnd`).
3. **Global ordinary-part equivalence under $u$-power-torsion kernel**: when $f : A \to B$ is surjective and every element of $\ker(f)$ is annihilated by a power of $u$, the descended map upgrades to a ring isomorphism `IsArtinianRing.OrdinaryPart.mapRingEquiv` and an $R$-algebra isomorphism `IsArtinianRing.OrdinaryPart.mapAlgEquiv` intertwining $u$-commuting endomorphisms and indexed operator families.
4. **Localization equivalence at $u$-ordinary prime and maximal ideals**: over arbitrary commutative rings $A$ and $B$, any surjective homomorphism $f : A \to B$ with $u$-power-torsion kernel induces `Localization.localRingEquivOfSurjective` and `Localization.localAlgEquivOfSurjective` ($A_{f^{-1}(\mathfrak{m})} \simeq B_{\mathfrak{m}}$) at every prime ideal $\mathfrak{m} \subset B$ with $f(u) \notin \mathfrak{m}$, together with maximal-ideal pullback uniqueness (`Ideal.existsUnique_isMaximal_comap_le_of_surjective`).
5. **Arithmetic quotient witnesses and sharpness**: concrete realizations along $\pi : \mathbb{Z}/12\mathbb{Z} \twoheadrightarrow \mathbb{Z}/6\mathbb{Z}$ with nonzero $2$-torsion kernel $\langle \overline{6} \rangle$ at $u = \overline{2}$, and sharpness at $u' = \overline{3}$ where $\pi^{\mathrm{ord}}_{\overline{3}}$ fails to be injective.

**Main declarations**

- `IsFittingIdempotent.addMonoidHom_mul_eq`, `IsFittingIdempotent.addMonoidHom_one_sub_mul_eq`, `IsFittingIdempotent.map_mem_span_one_sub`: commutativity of $u$-equivariant additive maps with Fitting idempotents.
- `IsArtinianRing.OrdinaryPart.mapRingHom`, `IsArtinianRing.OrdinaryPart.mapAlgHom`, `IsArtinianRing.OrdinaryPart.mapEnd`, `IsArtinianRing.OrdinaryPart.mapRingEquivOfRingEquiv`, `IsArtinianRing.OrdinaryPart.mapAlgEquivOfAlgEquiv`, `IsArtinianRing.OrdinaryPart.mapAlgHom_mapEnd`: functoriality and endomorphism descent on `IsArtinianRing.OrdinaryPart`.
- `IsArtinianRing.mem_span_one_sub_ordinaryIdempotent_of_map_mem`, `IsArtinianRing.OrdinaryPart.mapRingEquiv`, `IsArtinianRing.OrdinaryPart.mapAlgEquiv`: global ordinary-part equivalences under surjective homomorphisms with $u$-power-torsion kernel.
- `Ideal.existsUnique_isMaximal_comap_le_of_surjective`, `Localization.localRingEquivOfSurjective`, `Localization.localAlgEquivOfSurjective`: prime localization equivalences at $u$-ordinary primes without Artinian assumptions.
- `ZMod.zmodTwelveToSixAlgHom`, `ZMod.zmodTwelveToSixOrdinaryPartAlgEquiv`, `ZMod.zmodTwelveToSixLocalizationAlgEquiv`, `ZMod.not_injective_mapAlgHom_three_zmodTwelveToSixAlgHom`: concrete $\mathbb{Z}/12\mathbb{Z} \twoheadrightarrow \mathbb{Z}/6\mathbb{Z}$ witnesses and sharpness.

**Sources**: [Hida 1986](https://doi.org/10.1007/bf01390329), *Galois representations into GL2 (Z p [[X]]) attached to ordinary cusp forms*; [Hida 1986](https://doi.org/10.24033/asens.1507), *Iwasawa modules attached to congruences of cusp forms*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Periodic Rings, $\pi$-UU Rings, Chacron's Criterion, and Matrix Strong $\pi$-Regularity

`PaperLib.RingTheory.Artinian.PeriodicRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/PeriodicRing.lean) · 18 public theorems · 2 definitions · 713 lines

This module develops periodic semirings and rings (`Ring.IsPeriodicRing`), $\pi$-UU rings (`Ring.IsPiUURing`), the bridge between strong $\pi$-regularity and universal Drazin invertibility, the prime-equals-maximal characterization and integral/matrix stability of commutative strongly $\pi$-regular rings (Borooah--Diesl--Dorsey 2008), Chacron's periodicity criterion (1969) / Bell's theorem (1980), and the Cui--Danchev characterization of periodic rings as strongly $\pi$-regular $\pi$-UU rings (2020). All definitions and theorems in this module are formalized unconditionally under standard Lean axioms.

**Main definitions**

- `Ring.IsPeriodicRing`, `Ring.isPeriodicRing_iff`: periodic semirings (`a ^ m = a ^ n` for some `1 ≤ n < m`).
- `Ring.IsPiUURing`, `Ring.isPiUURing_iff`: $\pi$-UU rings (every unit has a positive power `u ^ n` with `u ^ n - 1` nilpotent).

**Main results**

- `RingEquiv.isPeriodicRing_iff`, `Subsingleton.instIsPeriodicRing`, `Finite.instIsPeriodicRing`, `RingEquiv.isPiUURing_iff`: isomorphism invariance and finiteness instances.
- `Ring.isStronglyPiRegular_iff_forall_isDrazinInvertible`, `IsStronglyPiRegular.isNilpotent_of_mem_jacobson`: Drazin-invertibility characterization and nilpotency of the Jacobson radical in strongly $\pi$-regular rings.
- `CommRing.isStronglyPiRegular_iff_forall_isPrime_isMaximal`, `CommRing.isStronglyPiRegular_of_isIntegral`, `CommRing.isStronglyPiRegular_matrix`: Krull dimension zero characterization, integral-extension ascent, and Borooah--Diesl--Dorsey matrix strong $\pi$-regularity over commutative strongly $\pi$-regular rings.
- `Ring.isPeriodicRing_of_forall_exists_pow_eq_pow_succ_mul_aeval`, `Ring.isPeriodicRing_of_forall_isNilpotent_sub_pow`, `Ring.IsPeriodicRing.toIsStronglyPiRegular`, `Ring.IsPeriodicRing.toIsPiUURing`, `Ring.isPeriodicRing_iff_isStronglyPiRegular_and_isPiUURing`, `CommRing.pow_eq_self_quotient_jacobson_of_forall_isNilpotent_sub_pow`: Chacron's criterion, nilpotent-defect periodicity, Cui--Danchev equivalence, and quotient power identity modulo the Jacobson radical.
- `ZMod.isPeriodicRing`, `Int.isPiUURing`, `Int.not_isPeriodicRing`, `Rat.not_isPiUURing`, `Rat.not_isPeriodicRing`: concrete positive and negative separation witnesses.

**Sources**: [Chacron 1969](https://doi.org/10.4153/cjm-1969-148-5), *On a Theorem of Herstein*; [Bell 1980](https://doi.org/10.1007/bf01898145), *On commutativity of periodic rings and near-rings*; [Borooah, Diesl & Dorsey 2007](https://doi.org/10.1016/j.jpaa.2007.05.020), *Strongly clean matrix rings over commutative local rings*; [Kaplansky 1950](https://doi.org/10.1090/s0002-9947-1950-0032612-4), *Topological Representation of Algebras. II*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### $\pi$-Regular Semirings, Reduced Quotients, Semiring Radicals, and Noetherian--Artinian Theory

`PaperLib.RingTheory.Artinian.PiRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/PiRegular.lean) · 45 public theorems · 8 definitions · 655 lines

This module develops semiring-level von Neumann regularity, $\pi$-regularity, additive and multiplicative idempotence, and left subtractivity; bridges commutative $\pi$-regularity to zero-dimensionality and von Neumann regularity of the reduced quotient $R / \mathrm{Nil}(R)$; defines the semiring Jacobson radical alongside the Baer--McCoy prime radical; proves the six-way Noetherian--Artinian characterization; and provides nontrivial separating examples.

**Main definitions**

- `Semiring.IsVonNeumannRegular`, `Semiring.IsPiRegular`: semiring von Neumann regularity (`a * b * a = a`) and $\pi$-regularity (`∃ n ≥ 1, a ^ n * b * a ^ n = a ^ n`).
- `Semiring.IsAddIdempotent`, `Semiring.IsMulIdempotent`, `Semiring.IsIdempotent`: additive, multiplicative, and simultaneous (both additive and multiplicative) idempotence for semirings.
- `Semiring.IsLeftSubtractive`: semirings in which every left ideal is subtractive.
- `PrimeSpectrum.homeomorphQuotientNilradical`: canonical Zariski homeomorphism `PrimeSpectrum (R ⧸ nilradical R) ≃ₜ PrimeSpectrum R`.
- `Ideal.semiringJacobson`: intersection of all maximal left ideals of a semiring.

**Main results**

- `Ring.isVonNeumannRegularSemiring_iff_isVonNeumannRegular`, `Semiring.isPiRegular_iff_isStronglyPiRegular`, `Ring.instIsLeftSubtractive`, and `RingEquiv` invariance lemmas: comparisons with ring-level regularity, strong $\pi$-regularity, and isomorphism invariance.
- `CommRing.krullDimLE_zero_tfae`, `CommRing.krullDimLE_zero_iff_isPiRegular`, `CommRing.isPiRegular_iff_isVonNeumannRegular_quotient_nilradical`: three-way equivalence between `Ring.KrullDimLE 0 R`, `Ring.IsVonNeumannRegular (R ⧸ nilradical R)`, and `Semiring.IsPiRegular R` for any commutative ring `R`.
- `Ideal.semiringJacobson_eq_ringJacobson`, `Ring.primeRadical_eq_sInf_isPrime`, `Ring.primeRadical_eq_bot_iff`: radical comparisons for commutative semirings and rings.
- `CommRing.isArtinianRing_of_isNoetherianRing_tfae`, `CommRing.isArtinianRing_iff_isPiRegular_of_isNoetherianRing`: six-way characterization of Artinian rings among commutative Noetherian rings.
- Separating nontrivial examples for `ZMod 4`, `ℤ`, `ℚ`, `ZMod 2`, `ℕ`, `MinTropical (WithTop PUnit)`, and `MinTropical (WithTop ℤ)`.

**Sources**: [Golan 1999](https://doi.org/10.1007/978-94-015-9333-5), *Semirings and their Applications*; [Kaplansky 1950](https://doi.org/10.1090/s0002-9947-1950-0032612-4), *Topological Representation of Algebras. II*; Jacobson 1989, *Basic algebra. II*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*


### Zero Divisors and Polynomial Rings over Artinian Local Rings

`PaperLib.RingTheory.Artinian.PolynomialZeroDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/PolynomialZeroDivisor.lean) · 71 public theorems · 2 definitions · 742 lines

This module develops commutative-algebraic and radical-theoretic infrastructure connecting zero divisors in commutative monoids with zero, shifted units and the Jacobson radical `Ring.jacobson`, and the radical and zero-divisor structure of univariate polynomial rings over Artinian local commutative rings:

1. **Zero divisors in commutative monoids with zero**: the sets `Ring.zeroDivisors R` ($Z(R)$) and `Ring.nonZeroZeroDivisors R` ($Z^*(R)$), their set-theoretic complementation with `nonZeroDivisors R`, ideal-multiplication and principal-span absorption, disjointness from units, characterizations of `NoZeroDivisors` and `IsCancelMulZero`, invariance under multiplicative equivalences `R ≃* S`, and non-vacuity and non-tautology witnesses on `ZMod 4`.
2. **The Jacobson radical, shifted units, and local rings**: inclusion of `Ring.jacobson R` into the shifted-unit locus $\{1 - u \mid u \in R^\times\}$ for arbitrary rings, and inclusions $Z(R) \subseteq \mathfrak{m}_R = J(R) \subseteq 1 - R^\times$ over local commutative rings.
3. **Polynomial rings over Artinian local commutative rings**: equality $\mathfrak{m}_A = \mathrm{Nil}(A)$ and existence of a nonzero annihilator $s \neq 0$ of $\mathfrak{m}_A$, the equivalence (`List.TFAE`) for $f \in A[X]$ between membership in $\mathfrak{m}_A A[X]$, coefficientwise membership in $\mathfrak{m}_A$, and nilpotence, the general polynomial identity `Ring.jacobson R[X] = nilradical R[X]`, and the set-theoretic coincidences $\mathfrak{m}_A A[X] = J(A[X]) = Z(A[X])$.
4. **Principal maximal ideals, non-locality of $R[X]$, and prime-power residue rings**: specialization when $\mathfrak{m}_A = \langle t \rangle$ (including `[IsPrincipalIdealRing A]`) giving $\langle C(t) \rangle = J(A[X]) = Z(A[X])$ and non-domain witnesses when $t \neq 0$, non-locality `¬ IsLocalRing R[X]` over every nontrivial commutative ring $R$, prime-power maximal ideals `ZMod (p ^ r)`, and concrete witnesses on `(ZMod 4)[X]`.

**Main declarations**

- `Ring.zeroDivisors`, `Ring.zeroDivisors_def`, `Ring.mem_zeroDivisors_iff`, `Ring.nonZeroZeroDivisors`, `Ring.nonZeroZeroDivisors_def`, `Ring.mem_nonZeroZeroDivisors_iff`: the sets $Z(R)$ and $Z^*(R)$ of zero divisors and nonzero zero divisors of a commutative monoid with zero $R$.
- `Ring.zeroDivisors_eq_compl_nonZeroDivisors`, `Ring.coe_span_singleton_subset_zeroDivisors`, `Ring.not_isUnit_of_mem_zeroDivisors`, `Ring.nonZeroZeroDivisors_eq_empty_iff_noZeroDivisors`, `MulEquiv.mem_zeroDivisors_iff`, `MulEquiv.mem_nonZeroZeroDivisors_iff`: complementation, absorption, unit exclusion, cancellation characterization, and `MulEquiv` invariance.
- `Ring.isUnit_one_sub_of_mem_jacobson`, `Ring.exists_unit_eq_one_sub_of_mem_jacobson`, `Ring.jacobson_subset_one_sub_units`, `Ring.zeroDivisors_subset_maximalIdeal`, `Ring.zeroDivisors_subset_jacobson`, `IsLocalRing.exists_unit_eq_one_sub_of_mem_zeroDivisors`: shifted-unit representation of elements of `Ring.jacobson R` and local zero divisors.
- `Ring.jacobson_polynomial_eq_nilradical`, `IsLocalRing.maximalIdeal_eq_nilradical`, `IsLocalRing.exists_ne_zero_mul_eq_zero_of_mem_maximalIdeal`, `Polynomial.tfae_mem_map_C_maximalIdeal`, `Polynomial.map_C_maximalIdeal_eq_nilradical`, `Polynomial.map_C_maximalIdeal_eq_jacobson`, `Polynomial.coe_map_C_maximalIdeal_eq_zeroDivisors`, `Polynomial.coe_jacobson_eq_zeroDivisors`: radical and zero-divisor coincidences in $A[X]$ over an Artinian local ring $(A, \mathfrak{m}_A)$.
- `IsLocalRing.exists_maximalIdeal_eq_span_singleton`, `Polynomial.coe_span_C_eq_zeroDivisors`, `Polynomial.not_isDomain_of_maximalIdeal_eq_span`, `Polynomial.not_isDomain_of_not_isDomain`, `Polynomial.not_isLocalRing`, `ZMod.maximalIdeal_prime_pow_eq_span_polynomial_zero_divisor`, `ZMod.coe_span_C_two_eq_zeroDivisors_four`: principal-ideal specializations, non-locality of $R[X]$, and prime-power / `(ZMod 4)[X]` witnesses.

**Sources**: [Huckaba 1988](https://openalex.org/W1561067506), *Commutative Rings with Zero Divisors*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*


### Commutative Artinian Principal Ideal Rings

`PaperLib.RingTheory.Artinian.PrincipalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/PrincipalIdeal.lean) · 64 public theorems · 4 definitions · 1,037 lines

Flags: 2 formalization caveats

This module develops the structure theory of commutative Artinian principal ideal rings:

1. **Canonical local decomposition of commutative Artinian rings**: defines `PaperLib.IsArtinianRing.nilradicalPowBotIndex` ($m = \max(\min\{k \mid \mathrm{Nil}(R)^k = 0\}, 1) \ge 1$) and constructs the canonical ring isomorphism `PaperLib.IsArtinianRing.equivPiQuotientMaximalPow` $$R \simeq \prod_{\mathfrak{m} \in \mathrm{MaxSpec}(R)} R / \mathfrak{m}^m$$ whose factors are Artinian local rings (finite if $R$ is finite, and principal ideal rings if $R$ is a principal ideal ring), characterizing commutative Artinian principal ideal rings as finite direct products of Artinian local principal ideal rings.
2. **Artinian local principal ideal rings and canonical valuation**: for a commutative Artinian local ring $(R, \mathfrak{m})$, defines the nilpotency index `PaperLib.IsLocalRing.nilpotencyIndex` ($\min\{k \mid \mathfrak{m}^k = 0\} \ge 1$) and the canonical truncated valuation `PaperLib.IsLocalRing.localVal` ($v(0) = \mathrm{nilpotencyIndex}(R)$). When $\mathfrak{m} = \langle \pi \rangle$ is principal (in particular whenever $R$ is a principal ideal ring), classifies every ideal as $\langle \pi^k \rangle$ for $k \le \mathrm{nilpotencyIndex}(R)$ (unique for $k$, and with $k < \mathrm{nilpotencyIndex}(R)$ when nonzero), factors every nonzero $x \in R$ as $u \pi^k$ with $u \in R^\times$ and unique $k < \mathrm{nilpotencyIndex}(R)$, and establishes divisibility comparison and truncated additivity under multiplication for `PaperLib.IsLocalRing.localVal`.
3. **Concrete witnesses and sharpness**: evaluates the nilpotency index and canonical valuation on `ZMod 2` and `ZMod 8`, exhibits the two-factor local decomposition of `ZMod 12` via `PaperLib.IsArtinianRing.equivPiQuotientMaximalPow`, and shows via `ZMod 2 × ZMod 2` that a finite commutative Artinian principal ideal ring need not be local.

**Main declarations**

- `PaperLib.IsArtinianRing.nilradicalPowBotIndex`, `PaperLib.IsArtinianRing.nilradicalPowBotIndex_def`, `PaperLib.IsArtinianRing.nilradicalPowBotIndex_pos`, `PaperLib.IsArtinianRing.nilradical_pow_nilradicalPowBotIndex_eq_bot`, `PaperLib.IsArtinianRing.equivPiQuotientMaximalPow`, `PaperLib.IsArtinianRing.equivPiQuotientMaximalPow_def`, `PaperLib.IsArtinianRing.equivPiQuotientMaximalPow_apply`, `PaperLib.IsArtinianRing.equivPiQuotientMaximalPow_symm_const`, `PaperLib.IsArtinianRing.isLocalRing_quotient_maximalPow`, `PaperLib.IsArtinianRing.isArtinianRing_quotient_maximalPow`, `PaperLib.IsArtinianRing.finite_quotient_maximalPow`, `PaperLib.IsArtinianRing.isPrincipalIdealRing_quotient_maximalPow`, `PaperLib.IsArtinianRing.isPrincipalIdealRing_iff_forall_quotient_maximalPow`, `PaperLib.IsArtinianRing.isUnit_quotientMk_maximalPow_iff`: canonical local decomposition of commutative Artinian rings and Artinian principal ideal rings.
- `PaperLib.Ideal.span_singleton_pow_eq_span_pow`, `PaperLib.IsLocalRing.maximalIdeal_pow_eq_span_pow`, `PaperLib.IsLocalRing.exists_maximalIdeal_pow_eq_bot`, `PaperLib.IsLocalRing.nilpotencyIndex`, `PaperLib.IsLocalRing.nilpotencyIndex_def`, `PaperLib.IsLocalRing.nilpotencyIndex_pos`, `PaperLib.IsLocalRing.maximalIdeal_pow_nilpotencyIndex`, `PaperLib.IsLocalRing.maximalIdeal_pow_ne_bot_of_lt`, `PaperLib.IsLocalRing.nilpotencyIndex_le_iff`, `PaperLib.IsLocalRing.nilpotencyIndex_eq_one_iff`, `PaperLib.IsLocalRing.pow_nilpotencyIndex_eq_zero`, `PaperLib.IsLocalRing.pow_ne_zero_of_lt_nilpotencyIndex`, `PaperLib.IsLocalRing.pow_eq_zero_iff_nilpotencyIndex_le`, `PaperLib.IsLocalRing.eq_of_unit_mul_pow_eq`, `PaperLib.IsLocalRing.exists_unit_mul_pow_of_ne_zero`, `PaperLib.IsLocalRing.ideal_eq_span_pow_of_isPrincipalIdealRing`, `PaperLib.IsLocalRing.existsUnique_ideal_eq_span_pow_of_ne_bot`, `PaperLib.IsLocalRing.existsUnique_pow_unit_mul_of_ne_zero`, `PaperLib.IsLocalRing.isPrincipalIdealRing_of_maximalIdeal_eq_span`: nilpotency index, ideal classification, and unit-times-power factorization in Artinian local principal ideal rings.
- `PaperLib.IsLocalRing.localVal`, `PaperLib.IsLocalRing.localVal_def`, `PaperLib.IsLocalRing.localVal_le_nilpotencyIndex`, `PaperLib.IsLocalRing.mem_maximalIdeal_pow_localVal`, `PaperLib.IsLocalRing.localVal_zero`, `PaperLib.IsLocalRing.localVal_lt_of_ne_zero`, `PaperLib.IsLocalRing.localVal_eq_nilpotencyIndex_iff`, `PaperLib.IsLocalRing.mem_maximalIdeal_pow_iff_le_localVal`, `PaperLib.IsLocalRing.localVal_unit_mul_pow_eq_min`, `PaperLib.IsLocalRing.localVal_unit_mul_pow`, `PaperLib.IsLocalRing.exists_unit_mul_pow_localVal`, `PaperLib.IsLocalRing.localVal_pow_eq_min`, `PaperLib.IsLocalRing.localVal_pow`, `PaperLib.IsLocalRing.localVal_one`, `PaperLib.IsLocalRing.localVal_eq_zero_iff`, `PaperLib.IsLocalRing.pow_dvd_iff_le_localVal`, `PaperLib.IsLocalRing.dvd_iff_localVal_le`, `PaperLib.IsLocalRing.localVal_mul`, `PaperLib.IsLocalRing.localVal_mul_of_ne_zero`, `PaperLib.IsLocalRing.min_localVal_le_localVal_add`: canonical truncated valuation on commutative Artinian local rings and principal ideal specializations.
- `PaperLib.ZMod.isArtinianRing_of_neZero`, `PaperLib.ZMod.isLocalRing_eight`, `PaperLib.ZMod.nilpotencyIndex_prime_pow`, `PaperLib.ZMod.nilpotencyIndex_two`, `PaperLib.ZMod.localVal_two_one`, `PaperLib.ZMod.localVal_two_zero`, `PaperLib.ZMod.nilpotencyIndex_eight`, `PaperLib.ZMod.localVal_eight_four`, `PaperLib.ZMod.isMaximal_span_two_twelve`, `PaperLib.ZMod.isMaximal_span_three_twelve`, `PaperLib.ZMod.maxSpec_twelve_dichotomy`, `PaperLib.ZMod.nilradical_twelve_eq_span_six`, `PaperLib.ZMod.nilradicalPowBotIndex_twelve`, `PaperLib.ZMod.exists_two_distinct_maximal_factors_twelve`, `PaperLib.ZMod.finite_pir_not_isLocalRing_prod_two_two`: concrete `ZMod` evaluations and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Structure of commutative Artinian PIRs: product characterization over maximal-power quotients and uniformizer power parameterization of ideals in special PIRs (7 declarations; Hungerford 1968)
- *theorem, close match* — Finite commutative principal ideal rings and local prime-power factor examples (3 declarations; Nečaev 1973)

**Sources**: Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Zariski & Samuel 1960](https://doi.org/10.1007/978-3-662-29244-0), *Commutative Algebra*; [Hungerford 1968](https://doi.org/10.2140/pjm.1968.25.543), *On the structure of principal ideal rings*; [Nečaev 1973](https://doi.org/10.1070/sm1973v020n03abeh001880), *Finite principal ideal rings*


### Projective-Free Modules, Artinian Core Decompositions, and Projective Hom Multiplicity

`PaperLib.RingTheory.Artinian.ProjectiveFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/ProjectiveFree.lean) · 31 public theorems · 5 definitions · 787 lines

This module develops projective-free modules (`Module.IsProjectiveFree`), the Artinian projective-free / projective core decomposition $M \simeq_R U_0 \times P$ together with its Krull–Schmidt uniqueness, and the projective cover Hom-dimension multiplicity formula $\dim_k \mathrm{Hom}_A(Q, T) = [Q : P_T]_{\oplus} \cdot \dim_k \mathrm{End}_A(T)$ over left Artinian $k$-algebras, building directly on Layer 2 `TauCeti.RingTheory.KrullSchmidt` and `TauCeti.Algebra.Module.ProjectiveCover`.

**Main declarations**

- `Module.IsProjectiveFree`: `Prop`-valued predicate on a module `M` over a semiring `R` asserting that every complemented projective submodule `C ≤ M` vanishes (`C = ⊥`), with `Module.isProjectiveFree_iff`, `LinearEquiv.isProjectiveFree_iff`, `Module.IsProjectiveFree.of_isCompl`, `Module.IsProjectiveFree.of_split`, `Module.isProjectiveFree_iff_forall_split`, `Module.isProjectiveFree_zmod_four_quotient_span_two`, and `Module.not_isProjectiveFree_self`.
- `Module.isProjectiveFree_iff_forall_isIndecomposableModule`, `Module.indecomposableMultiplicity_eq_zero_of_isProjectiveFree`, `Module.exists_isCompl_isProjectiveFree_projective`, `Module.exists_linearEquiv_isProjectiveFree_prod_projective`, `Module.nonempty_linearEquiv_right_of_isProjectiveFree_prod_projective`, `Module.nonempty_linearEquiv_left_of_isProjectiveFree_prod_projective`, `Module.indecomposableMultiplicity_eq_of_isProjectiveFree_prod`: Artinian indecomposable-summand criterion, vanishing Krull–Schmidt multiplicity, existence of the projective-free / projective decomposition, and Krull–Schmidt uniqueness of both factors.
- `TauCeti.IsProjectiveCover.nonempty_linearMap_linearEquiv_end`, `TauCeti.IsProjectiveCover.finrank_linearMap_eq_finrank_end_of_nonempty_linearEquiv`, `TauCeti.IsProjectiveCover.subsingleton_linearMap_of_isEmpty_linearEquiv`, `TauCeti.IsProjectiveCover.finrank_linearMap_eq_zero_of_isEmpty_linearEquiv`, `TauCeti.IsProjectiveCover.nonempty_linearMap_linearEquiv_pi_end`, `TauCeti.IsProjectiveCover.finrank_linearMap_eq_multiplicity_mul_finrank_end`, `TauCeti.IsProjectiveCover.finrank_linearMap_eq_indecomposableMultiplicity`: projective cover dichotomy on finitely generated projective indecomposables and Hom-dimension multiplicity formulas over general and algebraically closed fields.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Fuller 1969](https://doi.org/10.2140/pjm.1969.29.115), *On indecomposable injectives over artinian rings*


### Arithmetic Witnesses and the Prüfer $p$-Group for Secondary Representations

`PaperLib.RingTheory.Artinian.PruferSecondary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/PruferSecondary.lean) · 13 public theorems · 0 definitions · 325 lines

Concrete domain-authentic $\mathbb{Z}$-module witnesses illustrating cosupport, attached primes, $\mathfrak{p}$-secondary modules, and finite-length obstructions, verified under standard Lean axioms:

1. **Finite torsion and polynomial-free rings over $\mathbb{Z}$**: $\mathrm{Cosupp}_{\mathbb{Z}}(\mathbb{Z}/12\mathbb{Z}) = \mathrm{Att}_{\mathbb{Z}}(\mathbb{Z}/12\mathbb{Z}) = \{(2), (3)\}$ (`Int.cosupport_zmod_twelve`, `Int.attachedPrimes_zmod_twelve`, `Int.isFiniteLength_zmod_twelve`, `Int.attachedPrimes_zmod_twelve_quotient_two`), $(2)$-secondaryness of $\mathbb{Z}/4\mathbb{Z}$ (`Int.isPSecondary_zmod_four`), non-secondaryness and attached primes of $\mathbb{Z}$ (`Int.not_isSecondary_self`, `Int.attachedPrimes_self`), and $(0)$-secondaryness of $\mathbb{Q}$ (`Int.isPSecondary_rat`).
2. **Prüfer $p$-group** (`Rat.PruferGroup`): for every prime $p$, the canonical Prüfer $p$-group $\mathbb{Z}[1/p]/\mathbb{Z}$ is Artinian (`Rat.PruferGroup.isArtinian`), not finitely generated (`Rat.PruferGroup.not_moduleFinite`), $(0)$-secondary (`Rat.PruferGroup.isPSecondary`) with $\mathrm{Att}_{\mathbb{Z}}(\mathbb{Z}/p^\infty) = \{(0)\}$ (`Rat.PruferGroup.attachedPrimes_eq`), and fails to have finite length (`Rat.PruferGroup.not_isFiniteLength`).

**Main results**

- `Int.cosupport_zmod_twelve`, `Int.attachedPrimes_zmod_twelve`, `Int.isFiniteLength_zmod_twelve`, `Int.isPSecondary_zmod_four`, `Int.not_isSecondary_self`, `Int.isPSecondary_rat`, `Int.attachedPrimes_self`, `Int.attachedPrimes_zmod_twelve_quotient_two`
- `Rat.PruferGroup.isPSecondary`, `Rat.PruferGroup.isArtinian`, `Rat.PruferGroup.not_moduleFinite`, `Rat.PruferGroup.attachedPrimes_eq`, `Rat.PruferGroup.not_isFiniteLength`

**Sources**: [Sharp 1976](https://doi.org/10.1017/s0013091500010658), *Secondary representations for injective modules over commutative Noetherian rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Melkersson 1995](https://doi.org/10.7146/math.scand.a-12561), *Cohomological Properties of Modules with Secondary Representations.*


### Annihilator Involution, Quasi-Frobenius Rings, and Artinian Principal Ideal Rings

`PaperLib.RingTheory.Artinian.QuasiFrobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/QuasiFrobenius.lean) · 71 public theorems · 4 definitions · 897 lines

This module develops colon-annihilator identities $\mathrm{Ann}_A(I N) = (\mathrm{Ann}_A(N) : I)$, scalar-restriction annihilator pullbacks, annihilator ideals (`Ideal.IsAnnihilatorIdeal`) and the order-reversing Galois involution (`Ideal.annihilatorOrderIso`), commutative quasi-Frobenius rings (`IsQuasiFrobeniusRing`) bridged to `TauCeti.IsIwanagaGorenstein`, Ikeda–Nakayama characterizations, associative nondegenerate multiplication pairings on finite-dimensional algebras, and quotient quasi-Frobenius characterizations of commutative Artinian principal ideal rings.

**Main declarations**

- `Submodule.annihilator_smul_eq_colon`, `Module.annihilator_smul_top_eq_colon`, `Submodule.annihilator_biSup`, `Submodule.annihilator_restrictScalars`, `Module.annihilator_restrictScalars`: colon-annihilator and scalar-restriction identities.
- `Ideal.IsAnnihilatorIdeal`, `Ideal.annihilatorOrderIso`, `Ideal.wellFoundedLT_isAnnihilatorIdeal_iff_wellFoundedGT`: annihilator ideals and involution.
- `IsQuasiFrobeniusRing`, `IsQuasiFrobeniusRing.isIwanagaGorenstein`, `Ideal.baer_of_forall_annihilator_annihilator`, `isQuasiFrobeniusRing_iff_isArtinianRing_and_annihilator_annihilator`, `isQuasiFrobeniusRing_iff_forall_exists_fg_annihilator`: quasi-Frobenius rings and Ikeda–Nakayama.
- `RingEquiv.isQuasiFrobeniusRing_iff`, `isQuasiFrobeniusRing_prod_iff`, `isQuasiFrobeniusRing_pi_iff`, `isQuasiFrobeniusRing_of_nondegenerate_mul_pairing`: stability and associative multiplication pairings.
- `IsQuasiFrobeniusRing.of_isPrincipalIdealRing`, `IsArtinianRing.exists_principal_annihilator_eq`, `isArtinian_and_isPrincipal_iff_forall_ne_top_isQuasiFrobeniusRing_quotient`, `isArtinian_and_isPrincipal_iff_forall_isQuasiFrobeniusRing_quotient`: Artinian principal ideal ring characterizations and witnesses (`Field`, `ZMod`, reduced Artinian rings, `ℤ`).

**Sources**: [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Nicholson & Yousif 2003](https://doi.org/10.1017/cbo9780511546525), *Quasi-Frobenius Rings*; [Ikeda & Nakayama 1954](https://doi.org/10.1090/s0002-9939-1954-0060489-9), *On Some Characteristic Properties of Quasi-Frobenius and Regular Rings*; [Eilenberg & Nakayama 1955](https://doi.org/10.1017/s0027763000023229), *On the Dimension of Modules and Algebras, II: (Frobenius Algebras and Quasi-Frobenius Rings)*; [Osofsky 1966](https://doi.org/10.1016/0021-8693(66)90028-7), *A generalization of quasi-frobenius rings*


### Secondary Modules and Secondary Representations

`PaperLib.RingTheory.Artinian.SecondaryRepresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/SecondaryRepresentation.lean) · 29 public theorems · 2 definitions · 773 lines

Foundational theory of secondary modules and secondary representations over commutative rings, dual to primary decomposition and associated primes, verified under standard Lean axioms:

1. **Secondary modules** (`Module.IsSecondary`, `Module.IsPSecondary`): nontrivial modules on which every scalar acts surjectively or nilpotently, primality of $\sqrt{\mathrm{Ann}_R(M)}$, quotient and equivalence stability, and $\mathfrak{p} \in \mathrm{Att}_R(M)$ over Noetherian rings.
2. **Secondary decompositions**: existence of finite and minimal decompositions for Artinian modules (`IsArtinian.exists_secondary_decomposition`, `IsArtinian.exists_minimal_secondary_decomposition`), first uniqueness (`Module.attachedPrimes_eq_image_of_isMinimalSecondary`), quotient realization (`IsArtinian.exists_quotient_isPSecondary_of_mem_attachedPrimes`).
3. **Artinian modules over Noetherian rings**: finiteness and nonemptiness of $\mathrm{Att}_R(M)$ (`IsArtinian.finite_attachedPrimes`, `IsArtinian.nonempty_attachedPrimes_of_nontrivial`, `IsArtinian.attachedPrimes_eq_empty_iff`), annihilator radical bounds, and `IsArtinian.isFiniteLength_tfae`.

**Main declarations**

- `Module.IsSecondary`, `Module.isSecondary_def`, `Module.IsSecondary.nontrivial`, `Module.isSecondary_iff_mem_radical`, `Module.IsPSecondary`, `Module.isPSecondary_def`, `Module.IsPSecondary.isPrime`, `Module.IsPSecondary.isSecondary`, `Module.IsPSecondary.radical_annihilator`, `Module.IsSecondary.isPrime_radical_annihilator`, `Module.IsSecondary.isPSecondary_radical_annihilator`, `Module.isPSecondary_iff`, `LinearEquiv.isSecondary_iff`, `LinearEquiv.isPSecondary_iff`, `Module.IsPSecondary.quotient`, `Module.IsPSecondary.mem_attachedPrimes`, `IsArtinian.exists_secondary_decomposition`, `IsArtinian.exists_minimal_secondary_decomposition`, `Module.attachedPrimes_subset_image_of_isSecondary`, `Module.attachedPrimes_eq_image_of_isMinimalSecondary`, `IsArtinian.exists_quotient_isPSecondary_of_mem_attachedPrimes`, `IsArtinian.finite_attachedPrimes`, `IsArtinian.finite_attachedPrimeSpectrum`, `IsArtinian.nonempty_attachedPrimes_of_nontrivial`, `IsArtinian.attachedPrimes_eq_empty_iff`, `IsArtinian.radical_annihilator_eq_iInf_attachedPrimes`, `IsArtinian.exists_pow_iInf_attachedPrimes_le_annihilator`, `IsArtinian.isFiniteLength_tfae`, `IsArtinian.isFiniteLength_iff_cosupport_subset_maximal`, `IsArtinian.isFiniteLength_iff_attachedPrimeSpectrum_subset_maximal`, `IsArtinian.cosupport_subset_maximal_iff_attachedPrimeSpectrum_subset_maximal`

**Sources**: [Sharp 1976](https://doi.org/10.1017/s0013091500010658), *Secondary representations for injective modules over commutative Noetherian rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Melkersson 1995](https://doi.org/10.7146/math.scand.a-12561), *Cohomological Properties of Modules with Secondary Representations.*; [Çeken & Alkan 2014](https://doi.org/10.1007/s40840-014-0097-6), *On Graded Second and Coprimary Modules and Graded Secondary Representations*


### Loewy Series, Semiartinian Modules, Radical-Quotient Criteria, and Hollow/Local Modules

`PaperLib.RingTheory.Artinian.Semiartinian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/Semiartinian/Basic.lean) · 74 public theorems · 9 definitions · 1,009 lines

Foundational theory of finite and `ω`-step Loewy series, semiartinian (Loewy) modules, radical-quotient characterizations over rings with semisimple `R ⧸ Ring.jacobson R`, and hollow, local, and indecomposable modules.

**Main declarations**

- **Loewy step & finite/`ω` Loewy series**: `PaperLib.Submodule.loewyStep` (`_def`, `le_loewyStep`, `loewyStep_bot`, `loewyStep_top`, `loewyStep_mono`, `isSemisimpleModule_quotient_loewyStep`, `map_loewyStep_le`, `le_loewyStep_iff_isSemisimpleModule`), `PaperLib.Module.loewyNat` (`_zero`, `_succ`, `_one`, `_mono`, `map_loewyNat_le`, `loewyNat_eq_top_of_le`, `comap_loewyNat_of_injective`), `PaperLib.Module.loewyOmega` (`_def`, `loewyNat_le_loewyOmega`, `mem_loewyOmega_iff`), `PaperLib.Module.HasFiniteLoewyLength` (`_def`, `of_subsingleton`, `of_isSemisimpleModule`, `of_surjective`, `of_injective`, `of_linearEquiv`, `of_submodule_and_quotient`, `prod`, `pi`).
- **Semiartinian modules**: `PaperLib.Module.IsSemiartinian` (`isSemiartinian_iff`, `socle_ne_bot_of_nontrivial`, `isEssential_socle`, `instOfSubsingleton`, `instOfIsSimpleModule`, `instOfIsSemisimpleModule`, `of_hasFiniteLoewyLength`, `of_isArtinian`, `of_finite_over_field`, `instSubmodule`, `of_injective`, `instQuotient`, `of_surjective`, `of_linearEquiv`, `isSemiartinian_iff_of_linearEquiv`, `of_submodule_and_quotient`, `isSemiartinian_iSup`, `isSemiartinian_sSup`, `isSemiartinian_sup`, `isSemiartinian_prod`, `isSemiartinian_pi_of_finite`, `isSemiartinian_dfinsupp`, `isSemiartinian_iff_of_surjective`, `isSemiartinian_of_isSemiartinian_ring`).
- **Semisimple radical quotient criteria**: `PaperLib.Module.isSemisimpleModule_iff_jacobson_smul_top_eq_bot`, `PaperLib.Module.jacobson_eq_jacobson_smul_top`, `PaperLib.Module.le_socle_iff_jacobson_smul_eq_bot`, `PaperLib.Module.mem_socle_iff_jacobson_smul_eq_zero`, `PaperLib.Module.jacobson_pow_smul_loewyNat_eq_bot`, `PaperLib.Module.loewyNat_eq_top_iff_jacobson_pow_smul_top_eq_bot`, `PaperLib.Module.hasFiniteLoewyLength_iff_exists_jacobson_pow_smul_top_eq_bot`, `PaperLib.Module.jacobson_pow_fg`, `PaperLib.Module.jacobson_smul_fg`, `PaperLib.Module.jacobson_smul_top_fg`.
- **Hollow, local, and indecomposable modules**: `PaperLib.Module.IsHollow`, `PaperLib.Module.isHollow_iff_forall_ne_top_isSuperfluous`, `PaperLib.Module.IsLocalModule`, `PaperLib.Module.IsLocalModule.isCoatom_unique`, `PaperLib.Module.isLocalModule_iff_existsUnique_isCoatom_of_fg`, `PaperLib.Module.isHollow_of_isLocalModule`, `PaperLib.Module.IsDirectSumIndecomposable`, `PaperLib.Module.isHollow_of_cyclic_of_isLocalRing`, `PaperLib.Module.isDirectSumIndecomposable_of_cyclic_of_isLocalRing`, `PaperLib.Module.isLocalModule_of_cyclic_of_isLocalRing`, `PaperLib.Module.isIndecomposableModule_of_cyclic_of_isLocalRing`.
- **Witnesses**: `PaperLib.Module.isSemiartinian_zmod_two`, `PaperLib.Module.hasFiniteLoewyLength_zmod_two`, `PaperLib.Module.not_isSemiartinian_int`, `PaperLib.Module.not_hasFiniteLoewyLength_int`, `PaperLib.Module.isLocalModule_rat`, `PaperLib.Module.not_isLocalModule_ratProd`.

**Sources**: [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Năstăsescu & Popescu 1968](https://doi.org/10.24033/bsmf.1673), *Anneaux semi-artiniens*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Idempotent Corner Modules, Coinduction, and Semiartinian Descent

`PaperLib.RingTheory.Artinian.Semiartinian.CornerModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/Semiartinian/CornerModule.lean) · 62 public theorems · 10 definitions · 963 lines

Let `A` be a ring and `e : A` be an idempotent (`he : IsIdempotentElem e`). Building directly on `TauCeti.RingTheory.Idempotents.Module` and `TauCeti.RingTheory.Morita.Corner` — which supply the corner functor `T_e(M) = ↥(e • (⊤ : Submodule ℤ M))`, the left `A`-module structure `IsIdempotentElem.instModuleSmulTopLinearMap` on `↥(e • (⊤ : Submodule ℤ A)) →ₗ[he.Corner] N`, the unit `IsIdempotentElem.smulTopActionHom`, and the counit equivalence `IsIdempotentElem.smulTopCoindEquiv` — this module develops exactness, submodule correspondence, coinduction adjunction, essential socle preservation, and corner ascent/descent for semiartinianity and left Dickson splitting.

**Main definitions**

- `PaperLib.IsIdempotentElem.cornerToSmulTop`: canonical `he.Corner`-linear embedding `he.Corner →ₗ[he.Corner] ↥(e • (⊤ : Submodule ℤ A))`.
- `PaperLib.IsIdempotentElem.smulTopLinearMap`, `PaperLib.IsIdempotentElem.smulTopLinearEquiv`: functoriality of the corner functor `T_e(M) = ↥(e • (⊤ : Submodule ℤ M))` on `A`-linear maps and equivalences.
- `PaperLib.IsIdempotentElem.smulSubmodule`, `PaperLib.IsIdempotentElem.smulQuotientLinearEquiv`, `PaperLib.IsIdempotentElem.liftSmulSubmodule`: submodule restriction `Q ↦ e • Q`, quotient commutation `e • (M ⧸ Q) ≃ₗ[he.Corner] (e • M) ⧸ (e • Q)`, and maximal submodule lift.
- `PaperLib.IsIdempotentElem.smulTopCoindMap`, `PaperLib.IsIdempotentElem.smulTopAdjEquiv`: functoriality and adjunction equivalence for coinduction `N ↦ (eA →ₗ[he.Corner] N)`.
- `PaperLib.IsIdempotentElem.evalSubmodule`: evaluation submodule `{f he.smulTopGen | f ∈ X}` of `N` for an `A`-submodule `X` of `eA →ₗ[he.Corner] N`.

**Main results**

- `PaperLib.IsIdempotentElem.range_smulTopLinearMap_eq_ker`, `PaperLib.IsIdempotentElem.isCompl_smulSubmodule`, `PaperLib.IsIdempotentElem.smulSubmodule_liftSmulSubmodule`, `PaperLib.IsIdempotentElem.smulSubmodule_span_coe`: exactness and submodule correspondence of `T_e`.
- `PaperLib.IsIdempotentElem.smul_eq_smulTopCoindEquiv_symm`, `PaperLib.IsIdempotentElem.evalSubmodule_ne_bot`, `PaperLib.IsIdempotentElem.smulSubmodule_ne_bot_of_ne_bot`, `PaperLib.IsIdempotentElem.smul_submodule_ne_bot`: counit action formula and non-vanishing of evaluation and corner submodules.
- `PaperLib.IsIdempotentElem.exists_isSimpleModule_le_of_isSimpleModule_le_evalSubmodule`, `PaperLib.IsIdempotentElem.isEssential_socle_smulTopLinearMap`: simple-submodule lifting and essential socle preservation under coinduction.
- `PaperLib.Module.isEssential_socle_prod`, `PaperLib.Module.isEssential_socle_pi_of_finite`, `PaperLib.Module.isSemiartinian_of_sum_eq_one`, `PaperLib.IsIdempotentElem.isSemiartinian_smul_top`, `PaperLib.IsIdempotentElem.isSemiartinian_corner`, `PaperLib.CompleteOrthogonalIdempotents.isSemiartinian`, `PaperLib.CompleteOrthogonalIdempotents.isSemiartinian_iff`, `PaperLib.CompleteOrthogonalIdempotents.isSemiartinian_ring`, `PaperLib.CompleteOrthogonalIdempotents.isSemiartinian_ring_iff`: semiartinian ascent and descent for idempotent corners and complete orthogonal idempotent decompositions.
- `PaperLib.Ring.HasLeftDicksonSplitting.corner`: Năstăsescu–Torrecillas descent of left Dickson splitting to corner rings.
- Concrete examples and counterexamples on `ℚ × ℚ` and `ℤ × ℤ` at `(1, 0)`: `PaperLib.IsIdempotentElem.isEssential_socle_smulTopLinearMap_ratProd`, `PaperLib.IsIdempotentElem.isSemiartinian_ratProd`, `PaperLib.IsIdempotentElem.not_isSemiartinian_corner_fst_intProd`, `PaperLib.IsIdempotentElem.not_isSemiartinian_intProd`, `PaperLib.Ring.hasLeftDicksonSplitting_corner_fst_ratProd`, `PaperLib.Ring.not_hasLeftDicksonSplitting_corner_fst_intProd`.

**Sources**: [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Năstăsescu & Popescu 1968](https://doi.org/10.24033/bsmf.1673), *Anneaux semi-artiniens*


### Dickson Torsion Submodule and Dickson Splitting Properties

`PaperLib.RingTheory.Artinian.Semiartinian.DicksonTorsion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/Semiartinian/DicksonTorsion.lean) · 56 public theorems · 4 definitions · 679 lines

The Dickson torsion submodule `PaperLib.Module.dicksonTorsion R M` of a left `R`-module `M` is the supremum of all semiartinian submodules of `M` (the torsion radical of the localizing Serre subcategory of semiartinian left `R`-modules). A module `M` has the **Dickson splitting property** (`PaperLib.Module.HasDicksonSplitting R M`) if `PaperLib.Module.dicksonTorsion R M` is a direct summand of `M`. A ring `R` has `PaperLib.Ring.HasLeftDicksonSplitting R` (resp. `PaperLib.Ring.HasCyclicLeftDicksonSplitting R`) if every left `R`-module in the same universe (resp. every cyclic quotient `R ⧸ I`) has Dickson splitting.

**Main declarations**

- **Dickson torsion**: `PaperLib.Module.dicksonTorsion` (`_def`, `le_dicksonTorsion`, `dicksonTorsion_le`, `dicksonTorsion_le_iff`, `instIsSemiartinianDicksonTorsion`, `le_dicksonTorsion_iff_isSemiartinian`, `mem_dicksonTorsion_iff_isSemiartinian_span`, `dicksonTorsion_eq_top_iff`, `dicksonTorsion_eq_top`, `socle_le_dicksonTorsion`, `dicksonTorsion_eq_bot_iff_socle_eq_bot`, `loewyNat_le_dicksonTorsion`, `loewyOmega_le_dicksonTorsion`).
- **Radical & uniqueness**: `PaperLib.Module.socle_quotient_dicksonTorsion_eq_bot`, `PaperLib.Module.dicksonTorsion_quotient_dicksonTorsion_eq_bot`, `PaperLib.Module.eq_dicksonTorsion_of_isSemiartinian_of_socle_quotient_eq_bot`, `PaperLib.Module.eq_dicksonTorsion_of_isCompl`, `PaperLib.Module.eq_dicksonTorsion_of_isCompl_of_dicksonTorsion_eq_bot`.
- **Functoriality & change of rings**: `PaperLib.Module.map_dicksonTorsion_le`, `PaperLib.Module.dicksonTorsion_le_comap`, `PaperLib.Module.isFullyInvariant_dicksonTorsion`, `PaperLib.Module.map_dicksonTorsion_linearEquiv`, `PaperLib.Module.comap_subtype_dicksonTorsion`, `PaperLib.Module.map_subtype_dicksonTorsion`, `PaperLib.Module.map_subtype_dicksonTorsion_dicksonTorsion`, `PaperLib.Module.dicksonTorsion_prod`, `PaperLib.Module.mem_dicksonTorsion_prod_iff`, `PaperLib.Module.dicksonTorsion_compHom_of_surjective`, `PaperLib.Module.mem_dicksonTorsion_compHom_iff_of_surjective`.
- **Splitting properties**: `PaperLib.Module.HasDicksonSplitting` (`_def`, `of_isSemiartinian`, `of_dicksonTorsion_eq_bot`, `of_socle_eq_bot`, `of_linearEquiv`, `_iff_of_linearEquiv`, `prod`, `hasDicksonSplitting_compHom_iff_of_surjective`), `PaperLib.Ring.HasLeftDicksonSplitting` (`_def`, `hasDicksonSplitting`, `hasCyclicLeftDicksonSplitting`, `of_isSemiartinian`, `of_surjective`, `of_ringEquiv`, `_iff_of_ringEquiv`), `PaperLib.Ring.HasCyclicLeftDicksonSplitting` (`_def`, `hasDicksonSplitting_of_cyclic`, `_iff_forall_cyclic`, `of_surjective`, `of_ringEquiv`, `_iff_of_ringEquiv`).
- **Witnesses**: `PaperLib.Module.dicksonTorsion_zmod_two_eq_top`, `PaperLib.Module.dicksonTorsion_int_eq_bot`, `PaperLib.Module.mem_dicksonTorsion_int_iff`, `PaperLib.Ring.hasLeftDicksonSplitting_of_divisionRing`, `PaperLib.Ring.hasLeftDicksonSplitting_rat`, `PaperLib.Ring.hasCyclicLeftDicksonSplitting_int`, `PaperLib.Ring.not_hasLeftDicksonSplitting_int`.

**Sources**: [Dickson 1966](https://doi.org/10.1090/s0002-9947-1966-0191935-0), *A Torsion Theory for Abelian Categories*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of Quotients*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Faith 1967](https://doi.org/10.1007/bfb0074319), *Lectures on Injective Modules and Quotient Rings*


### Coindependent Submodule Families, Hollow Dimension, and Semilocal Finiteness

`PaperLib.RingTheory.Artinian.Semiartinian.HollowDim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/Semiartinian/HollowDim.lean) · 63 public theorems · 8 definitions · 1,041 lines

Dual theory to Goldie uniform dimension in the submodule lattice: coindependent families, hollow dimension (`PaperLib.Module.hollowDim`), and finite hollow dimension (`PaperLib.Module.HasFiniteHollowDim`), ending with finiteness for Artinian modules and finitely generated modules over semilocal rings.

**Main definitions**

- `PaperLib.Module.IsCoindependent`: coindependence of a family of submodules.
- `PaperLib.Submodule.quotientInfToPi`, `PaperLib.Submodule.quotientInfEquivPi`: canonical module Chinese Remainder homomorphism and equivalence on `(M ⧸ ⨅ i, U i) →ₗ[R] (∀ i, M ⧸ U i)`.
- `PaperLib.Module.HasCoindependentSubmodulesOfCard`, `PaperLib.Module.hollowDim`: cardinality predicate for coindependent proper submodules and Fleury's hollow (dual Goldie) dimension in `ℕ∞`.
- `PaperLib.Module.HasFiniteHollowDim`: absence of an infinite coindependent sequence of proper submodules.

**Main results**

- **Coindependence & module CRT**: `PaperLib.Module.isCoindependent_iff_forall_ne`, `PaperLib.Module.isCoindependent_nat_iff`, `PaperLib.Submodule.injective_quotientInfToPi`, `PaperLib.Submodule.bijective_quotientInfToPi_iff_isCoindependent`.
- **Order properties & permanence**: `PaperLib.Module.hollowDim_le_iff`, `PaperLib.Module.hollowDim_eq_zero_iff`, `PaperLib.Module.one_le_hollowDim_iff_nontrivial`, `PaperLib.Module.HasFiniteHollowDim.of_hollowDim_lt_top`, `PaperLib.Module.hollowDim_eq_top_of_not_hasFiniteHollowDim`, `PaperLib.Module.hollowDim_le_of_surjective`, `PaperLib.LinearEquiv.hollowDim_eq`, `PaperLib.Module.IsHollow.hollowDim_eq_one`, `PaperLib.Module.hollowDim_eq_one_iff`, `PaperLib.Module.IsSimpleModule.hollowDim_eq_one`.
- **Subadditivity, products & superfluous quotients**: `PaperLib.Module.hollowDim_le_add_of_submodule`, `PaperLib.Module.HasFiniteHollowDim.of_submodule_of_quotient`, `PaperLib.Module.hollowDim_prod_le`, `PaperLib.Module.hollowDim_pi_le_sum`, `PaperLib.Module.hollowDim_pi_le`, `PaperLib.Module.HasFiniteHollowDim.pi`, `PaperLib.Module.hollowDim_eq_quotient_of_isSuperfluous`, `PaperLib.Module.hasFiniteHollowDim_quotient_iff_of_isSuperfluous`.
- **Artinian & semilocal finiteness**: `PaperLib.Module.hasFiniteHollowDim_of_isArtinian`, `PaperLib.IsSemisimpleModule.hollowDim_lt_top_of_finite`, `PaperLib.IsSemisimpleRing.hollowDim_lt_top_self`, `PaperLib.IsSemilocalRing.hollowDim_lt_top_of_finite`, `PaperLib.IsSemilocalRing.hasFiniteHollowDim_of_finite`, `PaperLib.IsSemilocalRing.hollowDim_lt_top_self`, `PaperLib.IsSemilocalRing.hollowDim_lt_top_self_mulOpposite`.
- **Examples**: `PaperLib.Module.hollowDim_rat`, `PaperLib.Module.hollowDim_rat_prod`, `PaperLib.Int.not_hasFiniteHollowDim`, `PaperLib.Int.hollowDim_eq_top`.

**Sources**: [Fleury 1974](https://doi.org/10.4153/cmb-1974-090-0), *A Note on Dualizing Goldie Dimension*; [Anderson & Fuller 1992](https://doi.org/10.1007/978-1-4612-4418-9), *Rings and Categories of Modules*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Two-by-Two Smith Normal Form over Artinian Local Principal Ideal Rings

`PaperLib.RingTheory.Artinian.SmithNormalForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/SmithNormalForm.lean) · 31 public theorems · 4 definitions · 763 lines

This module constructs explicit elementary `2 × 2` matrices in `Matrix.GeneralLinearGroup (Fin 2) R` and develops the `2 × 2` Smith Normal Form, determinant-valuation identity, kernel parametrization, and kernel wedge-vanishing theorem over commutative Artinian local principal ideal rings, together with concrete `ZMod` evaluations and sharpness witnesses.

**Main declarations**

- `PaperLib.Matrix.swapGL`, `PaperLib.Matrix.swapGL_val`, `PaperLib.Matrix.swapGL_inv`, `PaperLib.Matrix.det_swapGL`, `PaperLib.Matrix.GeneralLinearGroup.det_swapGL`, `PaperLib.Matrix.diagUnitGL`, `PaperLib.Matrix.diagUnitGL_val`, `PaperLib.Matrix.diagUnitGL_inv`, `PaperLib.Matrix.diagUnitGL_one`, `PaperLib.Matrix.diagUnitGL_mul`, `PaperLib.Matrix.det_diagUnitGL`, `PaperLib.Matrix.GeneralLinearGroup.det_diagUnitGL`, `PaperLib.Matrix.transvection01GL`, `PaperLib.Matrix.transvection01GL_val`, `PaperLib.Matrix.transvection01GL_inv`, `PaperLib.Matrix.transvection01GL_zero`, `PaperLib.Matrix.transvection01GL_add`, `PaperLib.Matrix.det_transvection01GL`, `PaperLib.Matrix.GeneralLinearGroup.det_transvection01GL`, `PaperLib.Matrix.transvection10GL`, `PaperLib.Matrix.transvection10GL_val`, `PaperLib.Matrix.transvection10GL_inv`, `PaperLib.Matrix.transvection10GL_zero`, `PaperLib.Matrix.transvection10GL_add`, `PaperLib.Matrix.det_transvection10GL`, `PaperLib.Matrix.GeneralLinearGroup.det_transvection10GL`, `PaperLib.Matrix.fin_two_mulVec_wedge`: explicit elementary `2 × 2` general linear matrices and `2 × 2` wedge identity over a commutative ring `R`.
- `PaperLib.Matrix.exists_smithNormalForm_fin_two_of_isLocalRing`, `PaperLib.Matrix.smithNormalForm_fin_two_det`, `PaperLib.Matrix.mulVec_eq_zero_iff_of_smithNormalForm`, `PaperLib.Matrix.fin_two_mulVec_det_eq_zero_of_det_ne_zero`: `2 × 2` Smith Normal Form over a commutative Artinian local principal ideal ring `(R, (π))`, determinant-valuation characterization, explicit kernel parametrization, and vanishing of the `2 × 2` wedge product on `ker M` when `M.det ≠ 0`.
- `PaperLib.ZMod.exists_smithNormalForm_nonDiag_eight`, `PaperLib.ZMod.fin_two_mulVec_eq_zero_of_det_ne_zero_two`, `PaperLib.ZMod.exists_fin_two_mulVec_det_ne_zero_four`, `PaperLib.ZMod.exists_fin_two_mulVec_det_ne_zero_six`: concrete `ZMod 8` SNF and wedge evaluation, `ZMod 2` field base case, and `ZMod 4` / `ZMod 6` sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — 2×2 Smith normal form over commutative Artinian local principal ideal rings via truncated valuation pivoting (5 declarations; Hungerford 1968)

**Sources**: [Jategaonkar 1970](https://doi.org/10.1007/bfb0060430), *Left principal ideal rings*; Jacobson 1974, *Basic algebra. I*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Hungerford 1968](https://doi.org/10.2140/pjm.1968.25.543), *On the structure of principal ideal rings*


### Socle Freeness over Gorenstein Artin Rings and Complete Intersection Embedding Bounds

`PaperLib.RingTheory.Artinian.SocleFreeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/SocleFreeness.lean) · 21 public theorems · 0 definitions · 1,314 lines

This module proves, under standard Lean axioms, three foundational results in local commutative algebra concerning socle-based freeness detection over Gorenstein Artin local rings and minimal generator bounds for complete intersection quotients:

1. **Local ring quotients and maximal-ideal adic completions**: characterizations of when a quotient `A ⧸ I` of a local ring `(A, 𝔪)` is a local ring (`I ≤ 𝔪`), injectivity of the canonical map into the maximal-ideal adic completion of a Noetherian local ring, adic completeness of Artinian local rings, canonical compatibility of completion with quotients, and faithfully flat invariance of ideal `spanFinrank` under maximal-ideal completion.
2. **Socle-to-maximal-ideal freeness criterion over Gorenstein Artin local rings** (S. Brochard and A. Mézard, *Multiplicity, richness and freeness*, Michigan Math. J. 62 (2013), 505–525): over a Gorenstein Artin local ring `(R, 𝔪)` whose socle is generated by `δ`, a finite `R`-module `M₀` is free over `R` if and only if every `δ`-torsion element of `M₀` lies in `𝔪 • ⊤`.
3. **Assmus–Tate invariance and embedding-dimension bound for complete intersection quotients** (J. Tate, *Homology of Noetherian rings and local rings*, Illinois J. Math. 1 (1957), 14–27; E. F. Assmus, Jr., *On the homology of local rings*, Illinois J. Math. 3 (1959), 187–199; S. Brochard and A. Mézard, *Multiplicity, richness and freeness*, Michigan Math. J. 62 (2013), 505–525): minimal regular presentations `S₁ ⧸ J₁ ≃+* S₂ ⧸ J₂` (`Jᵢ ≤ 𝔪ᵢ²`) have equal relation counts `J₁.spanFinrank = J₂.spanFinrank` and equal embedding dimensions; consequently, for any Noetherian local ring `(B, 𝔪_B)` and any ideal `I` with complete intersection quotient `B ⧸ I`, `I.spanFinrank ≤ (maximalIdeal B).spanFinrank`.
4. **Concrete witnesses and sharpness**: freeness and non-freeness detection over `ZMod 4`, and failure of the embedding-dimension bound on `MvPowerSeries (Fin 2) ℚ ⧸ 𝔪²` where `𝔪²` requires `3 > 2` generators and the quotient is not a complete intersection.

**Main declarations**

- `IsLocalRing.nontrivial_quotient_of_le_maximalIdeal`, `IsLocalRing.isLocalRing_quotient`, `IsLocalRing.le_maximalIdeal_of_isLocalRing_quotient`, `IsLocalRing.isLocalRing_quotient_iff`, `IsLocalRing.isLocalRing_quotient_map_maximalIdeal`: local ring quotient characterizations.
- `IsLocalRing.isHausdorff_maximalIdeal_of_isNoetherianRing`, `IsLocalRing.algebraMap_adicCompletion_maximalIdeal_injective`, `IsLocalRing.isAdicComplete_maximalIdeal_of_isArtinianRing`, `IsLocalRing.map_socle_maximalIdeal_of_ringEquiv`, `IsLocalRing.nonempty_adicCompletionQuotientRingEquiv`, `IsLocalRing.spanFinrank_map_adicCompletion_eq`: adic completion and socle transport lemmas.
- `IsLocalRing.socle_smul_mem_maximalIdeal_smul_of_free`, `IsLocalRing.free_of_socle_smul_mem`, `IsLocalRing.free_iff_socle_smul_mem`: socle torsion freeness criterion over Artinian (and in particular Gorenstein Artin) local rings with principal socle.
- `IsRegularLocalRing.spanFinrank_eq_of_minimal_regular_quotient_equiv`, `IsLocalRing.spanFinrank_le_maximalIdeal_of_isCompleteIntersection`, `IsLocalRing.spanFinrank_map_maximalIdeal_le_of_isCompleteIntersection`, `IsLocalRing.spanFinrank_map_maximalIdeal_le_of_isCompleteIntersection_ringHom`: Assmus–Tate invariance and the complete intersection embedding-dimension bound.
- `IsLocalRing.socle_zmod_four_eq_span_two`, `IsLocalRing.not_free_quotient_maximalIdeal_zmod_four`, `IsLocalRing.spanFinrank_maximalIdeal_sq_mvPowerSeries_fin_two_rat`: concrete witnesses and sharpness counterexamples.

**Sources**: [Tate 1957](https://doi.org/10.1215/ijm/1255378502), *Homology of Noetherian rings and local rings*; [Assmus 1959](https://doi.org/10.1215/ijm/1255455121), *On the homology of local rings*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Strongly $\pi$-Regular Semirings and Rings, Dischinger's Theorem, and Azumaya's Equivalence

`PaperLib.RingTheory.Artinian.StronglyPiRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/StronglyPiRegular.lean) · 63 public theorems · 3 definitions · 982 lines

This module develops left, right, and two-sided strongly $\pi$-regular semirings and rings (Kaplansky 1950, Azumaya 1954), together with Dischinger's theorem (1976) proving left-right symmetry in arbitrary associative unital rings.

**Main declarations**

- `IsLeftStronglyPiRegular`, `IsRightStronglyPiRegular`, `IsStronglyPiRegular`: `Prop`-valued typeclasses on `Semiring S`, with `_iff` characterizations and `CommSemiring` equivalences.
- `Finite.instIsStronglyPiRegular`, `DivisionRing.instIsStronglyPiRegular`, `IsArtinianRing.isLeftStronglyPiRegular`, `not_isLeftStronglyPiRegular_int`, `not_isRightStronglyPiRegular_int`, `not_isStronglyPiRegular_int`: instances and `ℤ` witnesses.
- `isLeftStronglyPiRegular_mulOpposite_iff`, `isRightStronglyPiRegular_mulOpposite_iff`, `isStronglyPiRegular_mulOpposite_iff`, `MulEquiv.isLeftStronglyPiRegular_iff`, `MulEquiv.isRightStronglyPiRegular_iff`, `MulEquiv.isStronglyPiRegular_iff`, `isLeftStronglyPiRegular_prod_iff`, `isRightStronglyPiRegular_prod_iff`, `isStronglyPiRegular_prod_iff`, `isLeftStronglyPiRegular_pi_iff`, `isRightStronglyPiRegular_pi_iff`, `isStronglyPiRegular_pi_iff`: duality, `MulEquiv` invariance, and binary/finite product closure.
- `isDedekindFiniteMonoid_of_forall_exists_pow_eq_pow_two_mul`, `IsRightStronglyPiRegular.toIsDedekindFiniteMonoid`, `IsLeftStronglyPiRegular.toIsDedekindFiniteMonoid`, `corner_unit_mul_eq_one`, `eq_mul_sq_of_isIdempotentElem_of_isDedekindFiniteMonoid`: Dedekind finiteness and corner units.
- `forall_exists_pow_eq_pow_two_mul_iff`: Dischinger's theorem (1976) for doubled exponents.
- `commute_pow_mul_pow_succ_of_pow_eq`, `isStronglyPiRegular_iff_isLeftStronglyPiRegular_and_isRightStronglyPiRegular`, `IsStronglyPiRegular.exists_isIdempotentElem_commute_pow_eq_mul`, `isLeftStronglyPiRegular_iff_isRightStronglyPiRegular`, `isStronglyPiRegular_tfae`, `IsArtinianRing.isStronglyPiRegular`: Azumaya's theorem (1954), commuting Fitting idempotents, ring `List.TFAE`, and two-sided strong $\pi$-regularity of left Artinian rings.

**Sources**: [Kaplansky 1950](https://doi.org/10.1090/s0002-9947-1950-0032612-4), *Topological Representation of Algebras. II*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; [Borooah, Diesl & Dorsey 2007](https://doi.org/10.1016/j.jpaa.2007.05.020), *Strongly clean matrix rings over commutative local rings*; [Drazin 1958](https://doi.org/10.1080/00029890.1958.11991949), *Pseudo-Inverses in Associative Rings and Semigroups*


### Local and Artinian Structure of Nilpotent Forced Unitizations

`PaperLib.RingTheory.Artinian.Unitization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/Unitization.lean) · 24 public theorems · 3 definitions · 609 lines

This module develops the commutative ring-theoretic theory of Mathlib's forced unitization `Unitization R A` ($R \ltimes A$, with Dorroh multiplication $(r_1, a_1)(r_2, a_2) = (r_1 r_2, r_1 \cdot a_2 + r_2 \cdot a_1 + a_1 a_2)$) when the non-unital commutative $R$-algebra $A$ is nilpotent, over a commutative local or Artinian base ring $R$. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.Unitization.isNilpotent_inr`, `PaperLib.Unitization.isNilpotent_inr_of_pow`, `PaperLib.Unitization.isUnit_of_isUnit_fst_of_isNilpotent_inr`, `PaperLib.Unitization.isUnit_of_isUnit_fst_of_isNilpotent`, `PaperLib.Unitization.isUnit_iff_isUnit_fst_of_isNilpotent_inr`, `PaperLib.Unitization.isUnit_iff_isUnit_fst_of_isNilpotent`, `PaperLib.Unitization.isUnit_iff_isUnit_fst_of_forall_isNilpotent_inr`: nilpotency reflection and unit criteria in forced unitizations.
- `PaperLib.Unitization.isLocalHom_algebraMap`, `PaperLib.Unitization.isLocalRing_of_forall_isNilpotent_inr`, `PaperLib.Unitization.mem_maximalIdeal_iff_of_forall_isNilpotent_inr`, `PaperLib.Unitization.maximalIdeal_eq_comap_fstHom_of_forall_isNilpotent_inr`, `PaperLib.Unitization.ker_fstHom_le_maximalIdeal_of_forall_isNilpotent_inr`, `PaperLib.Unitization.mem_maximalIdeal_iff_fst_eq_zero_of_forall_isNilpotent_inr`, `PaperLib.Unitization.maximalIdeal_eq_ker_fstHom_of_field`: local homomorphism, locality, and maximal ideal descriptions.
- `PaperLib.Unitization.fstHom_surjective`, `PaperLib.Unitization.ker_fstHom_eq`, `PaperLib.Unitization.kerFstLinearEquiv`, `PaperLib.Unitization.kerFstLinearEquiv_apply`, `PaperLib.Unitization.kerFstLinearEquiv_symm_apply`, `PaperLib.Unitization.module_finite_of_finite`, `PaperLib.Unitization.isArtinianRing_of_finite`, `PaperLib.Unitization.length_restrictScalars`, `PaperLib.Unitization.length_self_eq_add_ker_fstHom`, `PaperLib.Unitization.length_self_le_add`, `PaperLib.Unitization.length_self_eq_add_of_forall_isNilpotent_inr`: augmentation kernel equivalence, Artinianity, and module-length decomposition.

**Sources**: [Dorroh 1932](https://doi.org/10.1090/s0002-9904-1932-05333-2), *Concerning adjunctions to algebras*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Wedderburn--Malcev Splitting for Finite Prime-Characteristic Rings

`PaperLib.RingTheory.Artinian.WedderburnMalcev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Artinian/WedderburnMalcev.lean) · 17 public theorems · 2 definitions · 1,241 lines

This module develops the Hensel/Frobenius lifting machinery and the Wedderburn--Malcev principal theorem for finite associative rings of prime characteristic `p` (both unital and non-unital):

1. **Hensel/Frobenius lifting of finite fields modulo nil ideals (`ZMod.exists_algHom_lift_of_finite_field`)**: over a ring `T` equipped with a `ZMod p`-algebra structure (`p` prime) and a nil two-sided ideal `I`, every `ZMod p`-algebra homomorphism `φ : F →ₐ[ZMod p] T ⧸ I` from a finite field `F` lifts to `σ : F →ₐ[ZMod p] T`. The proof lifts a cyclic generator `α` of `Fˣ` to `a₀ : T`, stabilizes `b := a₀ ^ (q ^ r)` in the commutative subalgebra `(ZMod p)[a₀]` so that `b ^ q = b`, and uses separability of `X ^ q - X` (`galois_poly_separable`) to cancel the cofactor of `minpoly (ZMod p) (α : F)`.
2. **Matrix-algebra lifting modulo nil ideals (`ZMod.exists_algHom_lift_matrix_of_finite_field`)**: every `ZMod p`-algebra homomorphism `ψ : Matrix (Fin n) (Fin n) F →ₐ[ZMod p] T ⧸ I` (`n ≠ 0`) lifts to `Matrix (Fin n) (Fin n) F →ₐ[ZMod p] T`, via lifting the diagonal matrix units to complete orthogonal idempotents `e : Fin n → T`, adjusting off-diagonal corner lifts to a system of matrix units `Ring.IsMatrixUnits E`, reconstructing `T` via `Ring.IsMatrixUnits.algEquivMatrixCorner`, and lifting `F` into the `(0, 0)`-corner.
3. **Wedderburn--Malcev theorem for finite `ZMod p`-algebras and characteristic-`p` rings (`ZMod.exists_algHom_section_jacobson`, `ZMod.exists_subalgebra_isCompl_jacobson`, `ZMod.exists_subalgebra_isCompl_jacobson_galoisField`, `CharP.exists_subalgebra_isCompl_jacobson`, `ZMod.exists_subring_isCompl_jacobson_of_charP`)**: for any finite `ZMod p`-algebra `T`, the quotient map `T →ₐ[ZMod p] T ⧸ Ring.jacobson T` admits a `ZMod p`-algebra section `σ`, giving a semisimple complementary subalgebra `S` with `S ≃ₐ[ZMod p] T ⧸ Ring.jacobson T`, and (when `T` is nontrivial or of characteristic `p`) `S ≃ₐ[ZMod p] Π i, M_{nᵢ}(GaloisField p dᵢ)`.
4. **Non-unital finite prime-characteristic Wedderburn--Malcev (`ZMod.exists_nonUnitalSubring_isCompl_jacobson_of_module`, `ZMod.exists_nonUnitalSubring_isCompl_jacobson`)**: for a finite non-unital ring `R` killed by a prime `p`, embedding `R` into `Unitization (ZMod p) R` via `AddCommGroup.zmodModule`, splitting the unitization, and extracting the central idempotent generator `TwoSidedIdeal.centralIdempotent` of the augmentation kernel yields a complementary `NonUnitalSubring` `S` to `TauCeti.nonUnitalJacobson (ZMod p) R` that is isomorphic to `R ⧸ TauCeti.nonUnitalJacobson (ZMod p) R` and is either `⊥` or a nontrivial unital semisimple ring.
5. **Concrete `[Nontrivial]` and boundary witnesses**: instantiates Wedderburn--Malcev on `Matrix (Fin 2) (Fin 2) (DualNumber (ZMod 2))` and on the non-unital `2 × 2` first-row matrix ring over `ZMod 2`, and shows `GaloisField 2 2` is not ring-isomorphic to `ZMod 2 × ZMod 2`.

**Main declarations**

- `ZMod.exists_algHom_lift_of_finite_field`
- `ZMod.exists_algHom_lift_matrix_of_finite_field`
- `ZMod.exists_algHom_section_jacobson`
- `ZMod.exists_subalgebra_isCompl_jacobson`
- `ZMod.exists_subalgebra_isCompl_jacobson_galoisField`
- `CharP.exists_subalgebra_isCompl_jacobson`
- `ZMod.exists_subring_isCompl_jacobson_of_charP`
- `ZMod.isScalarTower_of_nsmul`, `ZMod.smulCommClass_of_nsmul`
- `ZMod.exists_nonUnitalSubring_isCompl_jacobson_of_module`
- `ZMod.exists_nonUnitalSubring_isCompl_jacobson`
- `ZMod.upperRowFinTwo`, `ZMod.not_isSemisimpleRing_matrix_fin_two_dualNumber_zmod_two`, `ZMod.exists_subalgebra_isCompl_jacobson_matrix_fin_two_dualNumber_zmod_two`, `ZMod.exists_nonUnitalSubring_isCompl_jacobson_upperRowFinTwo`, `ZMod.not_nonempty_ringEquiv_galoisField_two_two_prod`

**Sources**: [Pierce 1982](https://doi.org/10.1007/978-1-4757-0163-0), *Associative Algebras*; [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Lam 2001](https://doi.org/10.1007/978-1-4419-8616-0), *A First Course in Noncommutative Rings*; Bourbaki 1998, *Algebra. I. Chapters 1–3*


