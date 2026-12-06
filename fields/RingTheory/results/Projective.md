# Projective

Area `PaperLib.RingTheory.Projective` of DeepMind's PaperLib: 4 modules, 117 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaerSchanuel/DualBasisInjective` | 34 | Dual Bases, Schanuel's Lemma, Hereditary Rings, and Baer's Criterion |
| `CartierFiniteLocFreeInterop/FiniteLocallyFreeGroupSchemeBaseChangeBridge` | 29 | Base-Change Bridge for Finite Locally Free Commutative Affine Group Schemes |
| `GrassChartProjModInterop/GrassmannianChartProjectiveQuotientBridge` | 47 | Grassmannian Standard Charts, Projective Complements, and Linear Transport |
| `ProjectiveFree` | 7 | Projective-Free Rings and $2 \times 2$ Idempotent Diagonalization |

### Dual Bases, Schanuel's Lemma, Hereditary Rings, and Baer's Criterion

`PaperLib.RingTheory.Projective.BaerSchanuel.DualBasisInjective` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Projective/BaerSchanuel/DualBasisInjective.lean) · 34 public theorems · 9 definitions · 1,372 lines

This module provides a unified, self-contained homological foundation for projective and injective modules over associative rings, packaged in `namespace RingTheory.KrullPrueferHomol` under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- **Dual Basis Family & Projective Characterization**:
- `DualBasisFamily`, `dualBasisFamily_iff`, `dualBasisFamily_iff_exists_indexed`: coordinate dual-basis families for modules over a semiring.
- `projective_iff_dualBasisFamily`, `projective_tfae`: equivalence of `Module.Projective R P`, lifting along arbitrary surjections, splitting of every surjection onto `P`, direct summand of a free module, and admitting a dual-basis family.
- `finite_projective_iff_fin_dualBasis`: finite dual-basis characterization of finitely generated projective modules.
- **Schanuel's Lemma & Inductive Syzygy Invariance**:
- `schanuel_projectiveKernel_directSumIso`, `schanuel_exactSequence_directSumIso`: isomorphism `K₁ × P₂ ≃ₗ[R] K₂ × P₁` for two projective presentations of `M`.
- `schanuel_projective_iff_of_surjective`, `schanuel_step_projective_iff`: invariance of projectivity across one-step and multi-step syzygy extensions.
- **Hereditary Ring Equivalence**:
- `hereditary_iff_forall_ideal_projective`, `hereditary_iff_submodule_free_projective`, `hereditary_projective_of_submodule_univ`: Kaplansky's theorem and lifting to arbitrary universes.
- `hereditary_iff_quotient_injective`: Cartan–Eilenberg characterization of left hereditary rings via injectivity of quotients of injective modules.
- **Baer's Criterion & Divisibility Equivalence over PIDs**:
- `baer_injective_iff_idealExtension`, `baer_injective_iff_exists_smul_eq`: Baer's criterion via extensions from ideals and Baer multipliers.
- `injective_iff_divisible_over_pid`, `injective_iff_divisibleBy_over_pid`, `quotient_injective_over_pid`: equivalence of injectivity and divisibility over a PID, and closedness of injective modules under quotients over PIDs.
- **Injective Cogenerator & Injective Hull Embedding via `Hom_ℤ(R, ℚ/ℤ)`**:
- `CharacterCogenerator`, `characterCogenerator_injective`, `characterCogenerator_separates`: the character module `Hom_ℤ(R, ℚ/ℤ)` as an injective cogenerator.
- `exists_injective_embedding_via_characterCogenerator`, `exists_injective_hull_via_characterCogenerator`: canonical embedding into an injective product of character modules and restriction to an essential injective envelope.
- **Concrete Non-Degenerate & Negative Examples**:
- `rat_injective_over_int`, `rat_quotient_int_injective`, `not_injective_int_over_int`, `not_projective_zmod_two_over_int`, `idempotent_ideal_projective_not_free_example`.

**Literature-linked results**

- *theorem, exact match* — Dual basis characterization of projective modules, Schanuel's lemma, hereditary ring equivalences, and enough injectives via Hom_ℤ(R, ℚ/ℤ) (7 declarations; Cartan & Eilenberg 1956)
- *theorem, exact match* — Baer's ideal-extension criterion for injective modules and equivalence of injectivity with divisibility over a PID (3 declarations; Baer 1940)
- *theorem, exact match* — Finite dual basis theorem for finitely generated projective modules and existence of injective hulls (2 declarations; Lam 1999)

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Rotman 2008](https://doi.org/10.1007/b98977), *An Introduction to Homological Algebra*; [Cartan & Eilenberg 1956](https://doi.org/10.1515/9781400883844), *Homological Algebra*; [Baer 1940](https://doi.org/10.1090/s0002-9904-1940-07306-9), *Abelian groups that are direct summands of every containing abelian group*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Base-Change Bridge for Finite Locally Free Commutative Affine Group Schemes

`PaperLib.RingTheory.Projective.CartierFiniteLocFreeInterop.FiniteLocallyFreeGroupSchemeBaseChangeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Projective/CartierFiniteLocFreeInterop/FiniteLocallyFreeGroupSchemeBaseChangeBridge.lean) · 29 public theorems · 15 definitions · 1,389 lines

This module develops the functorial scalar-tower and rank-preservation bridge for finite locally free bicommutative Hopf algebras and finite locally free commutative affine group schemes over general commutative base rings, proved entirely under standard Lean axioms.

**Main declarations**

- **Hopf-algebra base change and duality**:
- `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeHopfAlgBaseChangeIdIso`: base change along the identity ring map `R → R` is naturally isomorphic to the identity functor on `TauCeti.FiniteLocallyFreeBicommutativeHopfAlgCat R`.
- `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeHopfAlgBaseChangeTowerIso`: for a scalar tower `R → S → T`, iterated scalar extension is naturally isomorphic to direct scalar extension, with explicit action formulas `finiteLocallyFreeHopfAlg_baseChange_towerIso_hom_app_apply` and `finiteLocallyFreeHopfAlg_baseChange_towerIso_inv_app_apply`.
- `finiteLocallyFreeHopfAlg_dual_baseChange_tower_compat`: compatibility of `baseChangeDualIso` with the scalar-tower isomorphism.
- `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeHopfAlgAntipodeEnd` and `AlgebraicGeometry.CartierRelSpecSerreInterop.exists_prime_fixed_by_antipode`: involutive antipode endomorphism and existence of an antipode-fixed prime ideal over a domain.
- **Group-scheme base change and Cartier duality**:
- `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeBaseChangeIdIso` and `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeBaseChangeTowerIso`: identity and scalar-tower transitivity for `TauCeti.FiniteLocallyFreeCommAffineGroupSchemeCat.baseChangeFunctor`, lifted from `TauCeti.AffineGroupSchemeCat.baseChangeFunctorIdIso` and `TauCeti.AffineGroupSchemeCat.baseChangeFunctorCompIso`, together with component formulas `finiteLocallyFree_baseChange_towerIso_hom_app_hom_hom_hom` and `finiteLocallyFree_baseChange_towerIso_inv_app_hom_hom_hom`.
- `AlgebraicGeometry.CartierRelSpecSerreInterop.cartierDual_baseChange_tower_compat`: factorization of `cartierDualBaseChangeIso` across a scalar tower `R → S → T` via the Hopf-algebra tower coherence.
- **Hopf-spectrum and coordinate-Hopf compatibility**:
- `AlgebraicGeometry.CartierRelSpecSerreInterop.hopfSpecBaseChangeCompFunctorCompιIso`, `AlgebraicGeometry.CartierRelSpecSerreInterop.coordinateHopfBaseChangeHopfSpecCompat`, and `AlgebraicGeometry.CartierRelSpecSerreInterop.cartierDual_baseChange_coordinateHopf_compat`.
- **Stalk rank preservation and local constancy**:
- `rankAtStalk_finiteLocallyFreeHopfAlg_baseChange`, `rankAtStalk_finiteLocallyFreeHopfAlg_dual`, `finrank_finiteLocallyFreeGroupScheme_eq_rankAtStalk`, `finrank_finiteLocallyFreeGroupScheme_baseChange`, `finrank_cartierDual_eq`, and `isLocallyConstant_finrank_finiteLocallyFreeGroupScheme` (all in `AlgebraicGeometry.CartierRelSpecSerreInterop`).
- **Non-degenerate witnesses**:
- `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeGroupScheme_zmodTwo_witness` (rank 2 over the scalar tower `ℤ → ℚ → ℚ[X]`) and `AlgebraicGeometry.CartierRelSpecSerreInterop.finiteLocallyFreeGroupScheme_trivial_witness` (rank 1 over `ℤ`).

**Literature-linked results**

- *theorem, close match* — Involutivity of the antipode on bicommutative Hopf algebras and compatibility of Cartier duality with scalar extension (4 declarations; Waterhouse 1979)
- *theorem, close match* — Order/rank invariance under base change and Cartier duality for finite locally free commutative group schemes (4 declarations; Tate & Oort 1970)

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Tate & Oort 1970](https://doi.org/10.24033/asens.1186), *Group schemes of prime order*


### Grassmannian Standard Charts, Projective Complements, and Linear Transport

`PaperLib.RingTheory.Projective.GrassChartProjModInterop.GrassmannianChartProjectiveQuotientBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Projective/GrassChartProjModInterop/GrassmannianChartProjectiveQuotientBridge.lean) · 47 public theorems · 7 definitions · 801 lines

Let `R` be a commutative ring, let `M` and `M'` be `R`-modules (with no finiteness, freeness, or projectivity assumptions), and let `k : ℕ`. Following Grothendieck's quotient convention, a point `N : G(k, M; R)` in the standard affine chart `Module.Grassmannian.chart R x` determined by a tuple `x : Fin k → M` admits both a linear trivialization `chartQuotEquiv N : (Fin k → R) ≃ₗ[R] M ⧸ N.1.toSubmodule` and a canonical left inverse `(chartEquiv R x N).1 : M →ₗ[R] Fin k → R` to `Fintype.linearCombination R x`.

**Public declarations** (extracted from source; the module docstring lists none)

`chartSpanEquiv`, `chartSpanEquiv_apply`, `chartSpanEquiv_symm_apply`, `linearIndependent_of_mem_chart`, `isCompl_chart_span`, `mem_chart_iff_isCompl`, `projective_chart_span`, `chartProj`, `chartProj_def`, `chartProj_apply`, `chartProj_self`, `chartProj_eq_zero_iff`, `chartProj_isIdempotentElem`, `isProj_chartProj`, `ker_chartProj`, `range_chartProj`, `chartSplittingEquiv`, `chartSplittingEquiv_apply_fst`, `chartSplittingEquiv_apply_snd`, `chartSplittingEquiv_symm_apply`, `chartSplittingEquiv_eq_prodEquivOfIsCompl_symm`, `chartQuotSplittingEquiv`, `chartQuotSplittingEquiv_apply_fst`, `chartQuotSplittingEquiv_apply_snd`, `chartQuotSplittingEquiv_symm_apply`, `projective_toSubmodule_of_projective`, `chartQuotEquiv_projectiveComplement_split`, `grassmannianCongr_mem_chart_iff`, `grassmannianCongrChart`, `coe_grassmannianCongrChart_apply`, `coe_grassmannianCongrChart_symm_apply`, `chartEquiv_comp_grassmannianCongr_simp`, `chartQuotEquiv_grassmannianCongr_apply`, `mapLinearEquiv_eq_grassmannianCongr`, `mapLinearEquiv_mem_chart_iff`, `mapLinearEquiv_mem_chart_tmul_iff`, `mapLinearEquivChart`, `coe_mapLinearEquivChart_apply`, `coe_mapLinearEquivChart_symm_apply`, `mapLinearEquivTmulChart` …

**Literature-linked results**

- *theorem, close match* — Grothendieck Grassmannian standard open subfunctors characterized by direct-sum complementation and projective kernel splittings (6 declarations; Grothendieck & Dieudonné 1960)

**Sources**: [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2010](https://doi.org/10.1007/978-3-8348-9722-0), *Algebraic Geometry I*; [Grothendieck & Dieudonné 1960](https://doi.org/10.1007/bf02684778), *Éléments de géométrie algébrique : I. Le langage des schémas*


### Projective-Free Rings and $2 \times 2$ Idempotent Diagonalization

`PaperLib.RingTheory.Projective.ProjectiveFree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Projective/ProjectiveFree.lean) · 7 public theorems · 2 definitions · 291 lines

A commutative ring $R$ is **projective-free** (`PaperLib.Ring.IsProjectiveFree R`) if every finitely generated projective $R$-module is free over $R$. By Kaplansky's finite free summand theorem (`Module.Projective.free_of_finite_of_isLocalRing`), every commutative local ring is projective-free. Over any projective-free commutative ring $R$, every idempotent element is $0$ or $1$, and every $2 \times 2$ idempotent matrix $E \in M_2(R)$ is $\mathrm{GL}_2(R)$-conjugate to $0$, $I_2$, or $\mathrm{diag}(1, 0)$.

**Main definitions**

- `PaperLib.Ring.IsProjectiveFree`: typeclass asserting that every finitely generated projective module over a commutative ring `R` is free.

**Main results**

- `PaperLib.Ring.isProjectiveFree_def`, `PaperLib.Ring.isProjectiveFree_iff`, `PaperLib.Ring.IsProjectiveFree.free`: unfolding equivalences and universe-polymorphic elimination for projective-free commutative rings.
- `PaperLib.IsLocalRing.isProjectiveFree`: every commutative local ring is projective-free.
- `PaperLib.Ring.IsProjectiveFree.eq_zero_or_one_of_isIdempotentElem`: projective-free commutative rings have only trivial idempotents $0$ and $1$.
- `PaperLib.Ring.IsProjectiveFree.exists_conj_diag_of_isIdempotentElem_fin_two`: every idempotent $2 \times 2$ matrix over a projective-free commutative ring is $\mathrm{GL}_2(R)$-conjugate to $0$, $1$, or `Matrix.diagonal ![1, 0]`.
- `PaperLib.Ring.isProjectiveFree_zmod_four`, `PaperLib.Ring.not_isProjectiveFree_rat_prod_rat`: positive and negative witnesses on `ZMod 4` and `ℚ × ℚ`.

**Literature-linked results**

- *theorem, close match* — Freeness of projective modules over local and projective-free rings (1 declaration; Kaplansky 1958)
- *theorem, exact match* — Absence of nontrivial idempotents and GL₂ similarity of 2×2 idempotent matrices to diagonal {0, 1} matrices over projective-free commutative rings (4 declarations; Cohn 2003)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre’s Problem on Projective Modules*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Cohn 1966](https://doi.org/10.1016/0040-9383(66)90006-1), *Some remarks on the invariant basis property*; [Kaplansky 1958](https://doi.org/10.2307/1970252), *Projective Modules*; [Cohn 2003](https://doi.org/10.1007/s00012-003-1725-4), *Some remarks on projective-free rings*


