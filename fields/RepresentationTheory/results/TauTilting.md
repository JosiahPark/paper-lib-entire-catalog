# Tau Tilting

Area `PaperLib.RepresentationTheory.TauTilting` of DeepMind's PaperLib: 15 modules, 373 public theorems, 103 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnnihilatorQuotient` | 11 | Annihilator Quotient Rings and Projective Lifting |
| `Basic` | 85 | Foundations of $\tau$-Tilting Theory |
| `Bijection` | 6 | The Adachi–Iyama–Reiten Bijection |
| `Bongartz` | 8 | Bongartz Completion and the $\tau$-Rigid Pair Interval Theorem |
| `BongartzBound` | 10 | Bongartz Completion and Rank Bounds for Partial Tilting and $\tau$-Rigid Modules |
| `Correspondence` | 33 | Demonet–Iyama–Jasso Brick–$\tau$-Rigid Correspondence and $\tau$-Tilting Finiteness |
| `Counting` | 31 | Simple-Class Counting, Projective Trace Ideals, and Basic Modules |
| `FaithfulQuotient` | 1 | Annihilator Quotient Reduction for Minimal Left Approximations |
| `Gabriel` | 22 | Gabriel's Theorem for Left and Right Path Algebra Modules |
| `LeftApproximation` | 1 | Existence of Basic $\tau$-Tilting Pairs for Functorially Finite Torsion Classes |
| `LinearIndependence` | 3 | Linear Independence of $\delta$-Vectors, Summand Bound, and Uniqueness of $P$ |
| `Pair` | 31 | $\tau$-Rigid Pairs, Pair $\delta$/$g$-Vectors, and the Hom-Cokernel Formula |
| `QuiverPresentation` | 55 | Bound-Quiver Projective Ideals, Vertex Simples, and Quotient-Module Descent |
| `Stability` | 9 | Semistable Torsion Classes and Asai's $\delta$-Vector Identity |
| `SupportTauTilting` | 67 | Support $\tau$-Tilting Pairs, Rank Bounds, and Maximization |

### Annihilator Quotient Rings and Projective Lifting

`PaperLib.RepresentationTheory.TauTilting.AnnihilatorQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/AnnihilatorQuotient.lean) · 11 public theorems · 14 definitions · 765 lines

Given a finite-dimensional `k`-algebra `Λ` and a `Λ`-module `U`, this module constructs the two-sided annihilator ideal `annIdeal U`, the faithful quotient algebra `AnnQuot U = Λ / ann_Λ(U)`, restriction `RestrictQuot` along `Λ →+* AnnQuot U`, annihilated module wrappers `AnnMod`, and quotient modules `annQuotMod U X = X / ann_Λ(U) X`, and proves:

1. Finite-dimensionality and projectivity preservation (`finiteDimensional_annQuot`, `finiteDimensional_annModOf`, `finiteDimensional_annQuotMod`, `projective_annQuotMod`).
2. Preservation of indecomposability and pairwise non-isomorphism for indecomposable projectives having nonzero morphisms into `U` (`indecomposable_annQuotMod_family`).
3. Annihilation of `Fac(U)` (`ann_of_mem_facClass`) and biproduct compatibility of `annHomOf` (`annHomOfBiproductIso`).

**Main declarations**

- `ModuleCat.annIdeal`, `ModuleCat.AnnQuot`, `ModuleCat.annQuotHom`, `ModuleCat.RestrictQuot`, `ModuleCat.restrictQuotObj`, `ModuleCat.quotByAnn`, `ModuleCat.annQuotMod`, `ModuleCat.AnnMod`, `ModuleCat.annModOf`, `ModuleCat.annHomOf`, `ModuleCat.dualAnnQuotMod`.
- `ModuleCat.projective_annQuotMod`, `ModuleCat.indecomposable_annQuotMod_family`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### Foundations of $\tau$-Tilting Theory

`PaperLib.RepresentationTheory.TauTilting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Basic.lean) · 85 public theorems · 15 definitions · 1,466 lines

Foundational module-theoretic notions for Adachi–Iyama–Reiten $\tau$-tilting theory over an associative ring or finite-dimensional $k$-algebra $\Lambda$: indecomposable summand count `|M|` and basic modules, `Fac(M)`, functorially finite torsion classes, torsion closure, left finite modules, bricks, Ext-projectives, exhaustive projective/simple families, dimension vectors, $\delta$-vectors, $g$-vectors, and concrete `[Nontrivial]` witnesses over `ℚ` and `DualNumber ℚ`.

**Main declarations**

- `ModuleCat.numIndecSummands`, `ModuleCat.numIndecSummands_of_iso`, `ModuleCat.numIndecSummands_zero`, `ModuleCat.numIndecSummands_of_indecomposable`, `ModuleCat.numIndecSummands_biproduct_eq`, `ModuleCat.numIndecSummands_biprod_le`, `ModuleCat.numIndecSummands_biprod_eq_add_iff`, `ModuleCat.numIndecSummands_le_of_retract`, `ModuleCat.numIndecSummands_le_of_additiveClosure`, `ModuleCat.numIndecSummands_regular_eq_card_simples`.
- `ModuleCat.IsBasic`, `ModuleCat.isBasicModule_iff_exists_biproduct`, `ModuleCat.IsBasic.numIndecSummands_eq_summandCount`, `ModuleCat.exists_basic_version`, `ModuleCat.nonempty_iso_of_isBasicModule_of_additiveClosure_eq`.
- `ModuleCat.facClass`, `ModuleCat.IsFunctoriallyFiniteTorsionClass`, `ModuleCat.torsionClosure`, `ModuleCat.torsionClosure_eq_facClass_of_isTauRigid`, `ModuleCat.IsLeftFiniteModule`.
- `ModuleCat.IsBrick`, `ModuleCat.IsBrick.divisionRingEnd`, `ModuleCat.IsBrick.indecomposable`, `ModuleCat.IsBrick.of_simple`, `ModuleCat.IsBrick.of_radBrick`.
- `ModuleCat.IsExtProjectiveIn`, `ModuleCat.IsTauRigid.isExtProjectiveIn_facClass`.
- `ModuleCat.exists_exhaustive_indecProj_simple_family`, `ModuleCat.dimVector`, `ModuleCat.deltaVector`, `ModuleCat.gVector`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*


### The Adachi–Iyama–Reiten Bijection

`PaperLib.RepresentationTheory.TauTilting.Bijection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Bijection.lean) · 6 public theorems · 4 definitions · 811 lines

This module establishes the Adachi–Iyama–Reiten (AIR) bijection between isomorphism classes of basic $\tau$-tilting pairs and functorially finite torsion classes over an arbitrary field `k` and finite-dimensional `k`-algebra `Λ`:

1. **Adachi–Iyama–Reiten Bijection (`\label{thm:tt-air-torsion}`)**:
- `ModuleCat.functoriallyFiniteTorsionClass_facClass_of_isTauRigidPair` (Part (i)): `Fac(M)` is a functorially finite torsion class for every $\tau$-rigid pair `(M, P)`.
- `ModuleCat.basicTauTiltingPairProp`, `ModuleCat.nonempty_iso_proj_facClass_of_isBasicTauTiltingPair`, and `ModuleCat.basicTauTiltingPairEquivTorsionClass` (Part (ii)): `(M, P) ↦ Fac(M)` induces a bijection between isomorphism classes of basic $\tau$-tilting pairs and functorially finite torsion classes in `mod(Λ)`.
- `ModuleCat.isExtProjectiveIn_facClass_iff_mem_additiveClosure` and `ModuleCat.isExtProjectiveIn_facClass_iff_nonempty_retract_of_indecomposable` (Part (iii)): for every $\tau$-tilting pair `(M, P)`, the Ext-projective modules in `Fac(M)` are precisely `add(M)`, and the indecomposable Ext-projectives in `Fac(M)` are precisely the indecomposable direct summands of `M`.

**Main declarations**

- `ModuleCat.TauPairObj`, `ModuleCat.basicTauTiltingPairProp`
- `ModuleCat.functoriallyFiniteTorsionClass_facClass_of_isTauRigidPair`
- `ModuleCat.isExtProjectiveIn_facClass_iff_mem_additiveClosure`
- `ModuleCat.isExtProjectiveIn_facClass_iff_nonempty_retract_of_indecomposable`
- `ModuleCat.nonempty_iso_proj_facClass_of_isBasicTauTiltingPair`
- `ModuleCat.basicTauTiltingPairEquivTorsionClass`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### Bongartz Completion and the $\tau$-Rigid Pair Interval Theorem

`PaperLib.RepresentationTheory.TauTilting.Bongartz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Bongartz.lean) · 8 public theorems · 4 definitions · 1,292 lines

Given a finite-dimensional $k$-algebra $\Lambda$ over an arbitrary field $k$ and a $\tau$-rigid pair $(U, Q)$ in $\mathrm{mod}\,\Lambda$, this module defines the left Auslander–Reiten orthogonal class `ModuleCat.leftArOrthogonal` (${}^\bot(\tau U)$) and right projective orthogonal class `ModuleCat.rightProjOrthogonal` ($Q^\bot$), and establishes Adachi–Iyama–Reiten's interval characterization (Proposition 2.9 and Theorem 2.10):

1. `ModuleCat.facClass k U` and `ModuleCat.leftArOrthogonal k U ⊓ ModuleCat.rightProjOrthogonal k Q` are functorially finite torsion classes in $\mathrm{mod}\,\Lambda$.
2. For a basic $\tau$-rigid pair $(U, Q)$ and a basic $\tau$-tilting pair $(M, P)$, the inclusion chain $\mathrm{Fac}\,U \subseteq \mathrm{Fac}\,M \subseteq {}^\bot(\tau U) \cap Q^\bot$ holds if and only if $(U, Q)$ is a direct summand pair of $(M, P)$.
3. In particular, for every basic $\tau$-tilting pair $(M, P)$, $\mathrm{Fac}\,M = {}^\bot(\tau M) \cap P^\bot$.

**Main declarations**

- `ModuleCat.leftArOrthogonal`, `ModuleCat.rightProjOrthogonal`: finite-dimensional left Auslander–Reiten orthogonal ${}^\bot(\tau U)$ and right projective orthogonal $Q^\bot$, with `_def` and `@[simp, grind =] _iff` lemmas.
- `ModuleCat.isFinDimTorsionClass_leftArOrthogonal_inf_rightProjOrthogonal`: ${}^\bot(\tau U) \cap Q^\bot \cap \mathrm{mod}\,\Lambda$ is a torsion class.
- `ModuleCat.isFunctoriallyFiniteTorsionClass_leftArOrthogonal_inf_rightProjOrthogonal`: for any $\tau$-rigid pair $(U, Q)$, ${}^\bot(\tau U) \cap Q^\bot \cap \mathrm{mod}\,\Lambda$ is a functorially finite torsion class (Bongartz completion).
- `ModuleCat.facClass_le_and_le_orth_iff_isDirectSummandPair`: $\mathrm{Fac}\,U \subseteq \mathrm{Fac}\,M \subseteq {}^\bot(\tau U) \cap Q^\bot$ if and only if $(U, Q)$ is a direct summand pair of $(M, P)$.
- `ModuleCat.facClass_eq_leftArOrthogonal_inf_rightProjOrthogonal`: $\mathrm{Fac}\,M = {}^\bot(\tau M) \cap P^\bot$ for every basic $\tau$-tilting pair $(M, P)$.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### Bongartz Completion and Rank Bounds for Partial Tilting and $\tau$-Rigid Modules

`PaperLib.RepresentationTheory.TauTilting.BongartzBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/BongartzBound.lean) · 10 public theorems · 5 definitions · 1,285 lines

This module proves Bongartz's rank bound `|T| ≤ s(Λ)` and tilting characterization for classical partial tilting modules over a finite-dimensional `k`-algebra `Λ`, and extends the bound to arbitrary $\tau$-rigid modules `|M| ≤ s(Λ)` via passage to the quotient modulo the annihilator ideal:

1. **Ext¹-splitting and Bongartz completion (`ModuleCat.isExtOneSplit_iff_forall_ext_eq_zero`, `ModuleCat.finiteProjectiveModules_le_additiveClosure_self`, `ModuleCat.exists_bongartz_completion`)**: identification of `IsExtOneSplit M Y` with vanishing of `Ext¹(M, Y)`, containment of finitely generated projectives in `add(Λ)`, and existence of a finite-dimensional Bongartz complement `E` such that `T ⊞ E` is classical partial tilting and coresolves all finitely generated projectives.
2. **Grothendieck-group rank and classical Bongartz bound (`ModuleCat.indecSummandCount_eq_simpleIsoClassCount_of_coresolved`, `ModuleCat.indecSummandCount_le_simpleIsoClassCount_of_isPartialTilting`, `ModuleCat.coresolved_iff_indecSummandCount_eq_of_isPartialTilting`)**: elementary Grothendieck-group rank comparison via pushouts of coresolutions and Schanuel's lemma, yielding `|T| = s(Λ)` when `T` coresolves all finitely generated projectives, and in general `|T| ≤ s(Λ)` with equality iff `T` is classical `1`-tilting.
3. **Annihilator reduction and $\tau$-rigid rank bound (`ModuleCat.isTauRigid_quotModule`, `ModuleCat.isPartialTilting_quotModule_annihilator_of_isTauRigid`, `ModuleCat.indecSummandCount_le_simpleIsoClassCount_of_isTauRigid`)**: preservation of $\tau$-rigidity under quotienting by an annihilating two-sided ideal, surjectivity of the trace pairing `End_k(M_B) →ₗ[B] D(Bᵐᵒᵖ)` for the faithful quotient module `M_B` over `B := Λ ⧸ ann(M)` yielding `D(Bᵐᵒᵖ) ∈ Fac_B(M_B)` and `IsPartialTilting M_B 1`, and consequently `|M| ≤ s(Λ)` for every finite-dimensional $\tau$-rigid module `M`.

**Main declarations**

- `ModuleCat.isExtOneSplit_iff_forall_ext_eq_zero`: `IsExtOneSplit M Y ↔ ∀ e : Ext¹(M, Y), e = 0`.
- `ModuleCat.finiteProjectiveModules_le_additiveClosure_self`: every finitely generated projective `Λ`-module lies in `TauCeti.additiveClosure (ModuleCat.of Λ Λ)`.
- `ModuleCat.exists_bongartz_completion`: finite-dimensional Bongartz completion of a classical partial tilting module.
- `ModuleCat.indecSummandCount_eq_simpleIsoClassCount_of_coresolved`: `indecSummandCount T = simpleIsoClassCount Λ` when `T` is partial `1`-tilting and coresolves finitely generated projectives.
- `ModuleCat.indecSummandCount_le_simpleIsoClassCount_of_isPartialTilting`, `ModuleCat.coresolved_iff_indecSummandCount_eq_of_isPartialTilting`: Bongartz's rank bound and `1`-tilting equality characterization for classical partial tilting modules.
- `ModuleCat.isTauRigid_quotModule`, `ModuleCat.indecSummandCount_quotModule`, `ModuleCat.isPartialTilting_quotModule_annihilator_of_isTauRigid`, `ModuleCat.indecSummandCount_le_simpleIsoClassCount_of_isTauRigid`: descent of $\tau$-rigidity and summand counts to quotient algebras, classical partial tilting over `Λ ⧸ Module.annihilator Λ M`, and Bongartz's rank bound for $\tau$-rigid modules.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*; [Happel & Ringel 1982](https://doi.org/10.1090/s0002-9947-1982-0675063-2), *Tilted algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### Demonet–Iyama–Jasso Brick–$\tau$-Rigid Correspondence and $\tau$-Tilting Finiteness

`PaperLib.RepresentationTheory.TauTilting.Correspondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Correspondence.lean) · 33 public theorems · 9 definitions · 1,144 lines

Unconditional formalization under standard Lean axioms over an arbitrary field `k` and associative `k`-algebra `Λ`:

1. Filtration characterization of `torsionClosure` and uniqueness of bricks generating a torsion class (`ModuleCat.epi_of_ne_zero_of_mem_torsionClosure_of_isBrick`, `ModuleCat.nonempty_iso_of_isBrick_of_torsionClosure_eq`).
2. Demonet–Iyama–Jasso's brick–$\tau$-rigid correspondence (`ModuleCat.tauRigidBrick`, `ModuleCat.exists_unique_brick_of_indec_isTauRigid`, `ModuleCat.nonempty_iso_of_indec_isTauRigid_of_facClass_eq`, `ModuleCat.exists_indec_isTauRigid_of_isLeftFinite_of_isBrick`, `ModuleCat.indecTauRigidEquivLeftFiniteBrick`).
3. $\tau$-tilting finiteness and Demonet–Iyama–Jasso Theorem 4.2 (`ModuleCat.IsTauTiltingFinite`, `ModuleCat.isTauTiltingFinite_tfae`, `ModuleCat.IsTauTiltingFinite.forall_isFunctoriallyFiniteTorsionClass`, `ModuleCat.IsTauTiltingFinite.forall_isLeftFiniteModule`).
4. Concrete `[Nontrivial]` witnesses over `ℚ`, `DualNumber ℚ`, and `TauCeti.pathAlgebra ℚ (TauCeti.Quiver.Kronecker (Fin 2))`.

**Main declarations**

- `ModuleCat.epi_of_ne_zero_of_mem_torsionClosure_of_isBrick`, `ModuleCat.exists_hom_ne_zero_of_mem_torsionClosure`, `ModuleCat.nonempty_iso_of_isBrick_of_torsionClosure_eq`
- `ModuleCat.brickProp`, `ModuleCat.leftFiniteBrickProp`, `ModuleCat.indecTauRigidProp`, `ModuleCat.tauRigidBrick`, `ModuleCat.tauRigidBrickProj`, `ModuleCat.isBrick_tauRigidBrick`, `ModuleCat.torsionClosure_tauRigidBrick_eq_facClass`, `ModuleCat.isLeftFiniteModule_tauRigidBrick`, `ModuleCat.exists_unique_brick_of_indec_isTauRigid`, `ModuleCat.nonempty_iso_of_indec_isTauRigid_of_facClass_eq`, `ModuleCat.exists_indec_isTauRigid_of_isLeftFinite_of_isBrick`, `ModuleCat.indecTauRigidEquivLeftFiniteBrick`
- `ModuleCat.IsTauTiltingFinite`, `ModuleCat.IsTauTiltingFinite.forall_isFunctoriallyFiniteTorsionClass`, `ModuleCat.IsTauTiltingFinite.forall_isLeftFiniteModule`, `ModuleCat.isTauTiltingFinite_tfae`, `ModuleCat.isTauTiltingFinite_iff_finite_bricks`, `ModuleCat.isTauTiltingFinite_iff_finite_leftFiniteBricks`, `ModuleCat.isTauTiltingFinite_iff_finite_isFinDimTorsionClass`
- `ModuleCat.isTauTiltingFinite_rat`, `ModuleCat.isTauTiltingFinite_dualNumber_rat`, `ModuleCat.not_isTauTiltingFinite_kronecker_rat`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*; [Asai 2020](https://doi.org/10.1093/imrn/rny150), *Semibricks*; [Demonet, Iyama, Reading et al. 2023](https://doi.org/10.1090/btran/100), *Lattice theory of torsion classes: beyond τ-tilting theory*


### Simple-Class Counting, Projective Trace Ideals, and Basic Modules

`PaperLib.RepresentationTheory.TauTilting.Counting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Counting.lean) · 31 public theorems · 7 definitions · 965 lines

This module develops representation-theoretic counting infrastructure over left Artinian rings and general finite-length modules in `ModuleCat`:

1. **Simple isomorphism-class count (`ModuleCat.simpleIsoClassCount`)**: over any left Artinian ring `Λ`, the well-defined finite number of isomorphism classes of simple left `Λ`-modules, existence of an exhaustive pairwise non-isomorphic family of simples (`ModuleCat.exists_exhaustive_simple_family_card`) and of indecomposable finitely generated projective covers (`ModuleCat.exists_exhaustive_indecomp_proj_family`), and monotonicity under two-sided ring quotients (`ModuleCat.simpleIsoClassCount_quotient_le`).
2. **Trace ideal annihilation (`ModuleCat.subsingleton_hom_iff_isTorsionBySet_traceIdeal`)**: the exact Hom-vanishing equivalence `Subsingleton (P ⟶ M) ↔ Module.IsTorsionBySet Λ M (Module.traceIdeal Λ P : Set Λ)` for projective modules, via `Module.traceIdeal` from `PaperLib.LinearAlgebra.Projective.TraceIdeal`.
3. **Indecomposable summand count and basic modules (`ModuleCat.summandIsoClassSet`, `ModuleCat.indecSummandCount`, `ModuleCat.IsBasicModule`)**: isomorphism invariance, retract and biproduct laws, deduplication into a basic biproduct with equal `TauCeti.additiveClosure` (`ModuleCat.exists_dedup_indecomposables_card`), and positive Krull–Schmidt multiplicity and retract extraction for indecomposables in `TauCeti.additiveClosure` (`ModuleCat.pos_indecomposableMultiplicity_of_mem_additiveClosure`).
4. **Simple-count drop under quotienting by a trace ideal (`ModuleCat.simpleIsoClassCount_quotient_traceIdeal_add_le`)**: for any finitely generated projective module `P` over a left Artinian ring `Λ`, `simpleIsoClassCount (Λ ⧸ Module.traceIdeal Λ P) + indecSummandCount P ≤ simpleIsoClassCount Λ`.

**Main declarations**

- `ModuleCat.simpleIsoClassCount`, `ModuleCat.simpleIsoClassCount_def`, `ModuleCat.simpleIsoClassCount_eq_of_exhaustive`, `ModuleCat.exists_exhaustive_simple_family_card`, `ModuleCat.exists_exhaustive_indecomp_proj_family`, `ModuleCat.isArtinianRing_quotient`, `ModuleCat.simpleIsoClassCount_quotient_le`: simple isomorphism-class counts, projective-cover families, and quotient monotonicity.
- `ModuleCat.subsingleton_hom_iff_isTorsionBySet_traceIdeal`: Hom-vanishing from a projective module via `Module.traceIdeal` annihilation.
- `ModuleCat.summandIsoClassSet`, `ModuleCat.summandIsoClassSet_def`, `ModuleCat.mk_mem_summandIsoClassSet_iff`, `ModuleCat.indecSummandCount`, `ModuleCat.indecSummandCount_def`, `ModuleCat.IsBasicModule`, `ModuleCat.isBasicModule_def`, `ModuleCat.isBasicModule_iff`, `ModuleCat.indecSummandCount_eq_of_iso`, `ModuleCat.indecSummandCount_zero`, `ModuleCat.indecSummandCount_eq_one_of_indecomposable`, `ModuleCat.isBasicModule_of_iso`, `ModuleCat.isBasicModule_of_retract`, `ModuleCat.isBasicModule_zero`, `ModuleCat.isBasicModule_of_indecomposable`, `ModuleCat.isBasicModule_biproduct_iff`, `ModuleCat.isBasicModule_biproduct_of_indecomposable_iff`, `ModuleCat.isBasicModule_biprod_iff`, `ModuleCat.indecSummandCount_eq_card_of_biproduct`, `ModuleCat.indecSummandCount_le_of_retract`, `ModuleCat.indecSummandCount_biprod_le`, `ModuleCat.indecSummandCount_biprod_eq_add_of_disjoint`, `ModuleCat.exists_dedup_indecomposables_card`, `ModuleCat.pos_indecomposableMultiplicity_of_mem_additiveClosure`, `ModuleCat.retract_of_indecomposable_mem_additiveClosure`, `ModuleCat.biproductLinearEquivPi`, `ModuleCat.instIsNoetherianBiprod`, `ModuleCat.instIsArtinianBiprod`, `ModuleCat.instIsNoetherianBiproduct`, `ModuleCat.instIsArtinianBiproduct`, `ModuleCat.instIsNoetherianZero`, `ModuleCat.instIsArtinianZero`: summand counting, basic modules, deduplication, and `additiveClosure` retract membership.
- `ModuleCat.simpleIsoClassCount_quotient_traceIdeal_add_le`: simple-count drop inequality under quotienting by the trace ideal of a finitely generated projective module.

**Sources**: [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Annihilator Quotient Reduction for Minimal Left Approximations

`PaperLib.RepresentationTheory.TauTilting.FaithfulQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/FaithfulQuotient.lean) · 1 public theorems · 0 definitions · 1,356 lines

Given a finite-dimensional `k`-algebra `Λ`, a finite-dimensional `Λ`-module `U` generating a torsion class `W = Fac(U) = Fac(M)` with `M` basic and `Ext^1_Λ(M, W) = 0`, and minimal left `W`-approximations `f_t : P_t ⟶ T_t` of the indecomposable projective `Λ`-modules, this module passes to the faithful quotient algebra `Λ / ann_Λ(U)` to prove that the number of pairwise non-isomorphic indecomposable summands `P₀ a` of `⨁_{T_t ≠ 0} P_t` is bounded above by `numIndecSummands M`.

**Main declarations**

- `ModuleCat.numIndecSummands_le_of_faithful_quotient`: bounds the number of pairwise non-isomorphic indecomposable projective summands with `T_t ≠ 0` by `numIndecSummands M` via the annihilator quotient algebra `Λ / ann_Λ(U)`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### Gabriel's Theorem for Left and Right Path Algebra Modules

`PaperLib.RepresentationTheory.TauTilting.Gabriel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Gabriel.lean) · 22 public theorems · 9 definitions · 666 lines

This module defines Dynkin quivers (`RepresentationTheory.Quiver.IsDynkinQuiver`) and transports Gabriel's correspondence from quiver representations (`TauCeti.gabrielIndecomposableEquivPositiveRoot`) to both finite-dimensional left and right modules over the path algebra `TauCeti.pathAlgebra k Q` over an arbitrary field `k`.

**Main declarations**

- `RepresentationTheory.Quiver.IsDynkinQuiver`: finite connected simply-laced Dynkin quivers, with `RepresentationTheory.isDynkinQuiver_def`, `RepresentationTheory.isDynkinQuiver_iff_connected_and_posDef`, `RepresentationTheory.Quiver.IsDynkinQuiver.posDef_titsForm`, `RepresentationTheory.Quiver.IsDynkinQuiver.opposite`, `RepresentationTheory.Quiver.IsDynkinQuiver.finite_totalPath`, and `RepresentationTheory.Quiver.IsDynkinQuiver.finiteDimensional_pathAlgebra`.
- `RepresentationTheory.titsForm_opposite_eq`, `RepresentationTheory.posDef_titsForm_opposite`: invariance of `titsForm` and its positive definiteness under passage to `Qᵒᵖ`.
- `RepresentationTheory.pathAlgebraModDimVector`, `RepresentationTheory.pathAlgebraRightModDimVector`: dimension vectors of left and right `pathAlgebra k Q`-modules.
- `RepresentationTheory.gabrielModuleEquivPositiveRoot`, `RepresentationTheory.gabrielRightModuleEquivPositiveRoot`: Gabriel's bijection between isomorphism classes of finite-dimensional indecomposable left (resp. right) `pathAlgebra k Q`-modules and positive roots `{ d : Q → ℤ // 0 ≤ d ∧ titsForm Q d = 1 }`.
- `RepresentationTheory.nonempty_iso_of_pathAlgebraModDimVector_eq`, `RepresentationTheory.nonempty_iso_of_pathAlgebraRightModDimVector_eq`: finite-dimensional indecomposable left (resp. right) `pathAlgebra k Q`-modules over a Dynkin quiver are uniquely determined up to isomorphism by their dimension vectors.
- `RepresentationTheory.isDynkinQuiver_preprojectiveA2Quiver`, `RepresentationTheory.not_isDynkinQuiver_of_loop`, `RepresentationTheory.not_isDynkinQuiver_loopQuiver`: positive and negative witnesses.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*


### Existence of Basic $\tau$-Tilting Pairs for Functorially Finite Torsion Classes

`PaperLib.RepresentationTheory.TauTilting.LeftApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/LeftApproximation.lean) · 1 public theorems · 0 definitions · 417 lines

Given a functorially finite torsion class `W` in `mod(Λ)` over an arbitrary field `k` and finite-dimensional `k`-algebra `Λ`, this module constructs a basic $\tau$-tilting pair `(M, Q)` such that `W = facClass k M` via minimal left `W`-approximations of the indecomposable projective `Λ`-modules (`ModuleCat.exists_proj_minimal_leftApprox`) and the annihilator quotient bound (`ModuleCat.numIndecSummands_le_of_faithful_quotient`).

**Main declarations**

- `ModuleCat.exists_basicTauTiltingPair_of_isFunctoriallyFiniteTorsionClass`: every functorially finite torsion class `W` in `mod(Λ)` has the form `facClass k M` for a basic $\tau$-tilting pair `(M, Q)`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*


### Linear Independence of $\delta$-Vectors, Summand Bound, and Uniqueness of $P$

`PaperLib.RepresentationTheory.TauTilting.LinearIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/LinearIndependence.lean) · 3 public theorems · 2 definitions · 1,258 lines

Building on `PaperLib.RepresentationTheory.TauTilting.Pair`, this module establishes Proposition 2 of Adachi–Iyama–Reiten's $\tau$-tilting theory over an arbitrary field `k` and finite-dimensional `k`-algebra `Λ`:

1. `ModuleCat.linearIndependent_deltaVector_of_isTauRigidPair`: the $\delta$-vectors of the indecomposable direct summands of a $\tau$-rigid pair `(M, P)` (negated on `P`) are $\mathbb{Z}$-linearly independent.
2. `ModuleCat.numIndecSummands_add_le_regular_of_isTauRigidPair`: `|M| + |P| ≤ |Λ|`.
3. `ModuleCat.nonempty_iso_proj_of_isBasicTauTiltingPair`: if `(M, P)` and `(M', P')` are basic $\tau$-tilting pairs with `M ≅ M'`, then `P ≅ P'`.

**Main declarations**

- `ModuleCat.linearIndependent_deltaVector_of_isTauRigidPair`
- `ModuleCat.numIndecSummands_add_le_regular_of_isTauRigidPair`
- `ModuleCat.nonempty_iso_proj_of_isBasicTauTiltingPair`

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*


### $\tau$-Rigid Pairs, Pair $\delta$/$g$-Vectors, and the Hom-Cokernel Formula

`PaperLib.RepresentationTheory.TauTilting.Pair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Pair.lean) · 31 public theorems · 9 definitions · 659 lines

This module defines $\tau$-rigid pairs, $\tau$-tilting pairs, basic $\tau$-rigid/tilting pairs, direct summand pairs, and pair $\delta$- and $g$-vectors over an arbitrary field `k` and finite-dimensional `k`-algebra `Λ`, and establishes:

1. **Predicates, summand relation, and $\delta$/$g$-vectors**: `ModuleCat.IsTauRigidModulePair`, `ModuleCat.IsTauTiltingPair`, `ModuleCat.IsBasicTauRigidPair`, `ModuleCat.IsBasicTauTiltingPair`, `ModuleCat.IsDirectSummandPair`, `ModuleCat.isDirectSummandPair_iff_additiveClosure`, `ModuleCat.pairDeltaVector`, `ModuleCat.pairGVector`, `ModuleCat.pairGVector_zero_indecProj`, and isomorphism invariance.
2. **Auslander–Reiten Hom-cokernel $\delta$-vector formula**: `ModuleCat.endSimpleDim`, `ModuleCat.hom_sub_hom_arTranslate_eq_sum_deltaVector`, and `ModuleCat.pairDeltaVector_weighted_pairing_eq`.

**Main declarations**

- `ModuleCat.IsTauRigidModulePair`, `ModuleCat.IsTauTiltingPair`, `ModuleCat.IsBasicTauRigidPair`, `ModuleCat.IsBasicTauTiltingPair`, `ModuleCat.IsDirectSummandPair`, `ModuleCat.pairDeltaVector`, `ModuleCat.pairGVector`, `ModuleCat.pairGVector_zero_indecProj`.
- `ModuleCat.endSimpleDim`, `ModuleCat.hom_sub_hom_arTranslate_eq_sum_deltaVector`, `ModuleCat.pairDeltaVector_weighted_pairing_eq`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Demonet, Iyama & Jasso 2019](https://doi.org/10.1093/imrn/rnx135), *τ-tilting finite algebras, bricks, and g-vectors*


### Bound-Quiver Projective Ideals, Vertex Simples, and Quotient-Module Descent

`PaperLib.RepresentationTheory.TauTilting.QuiverPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/QuiverPresentation.lean) · 55 public theorems · 15 definitions · 973 lines

This module develops bound-quiver module presentation infrastructure over a commutative base ring or field `k` and finite-vertex quiver `Q`:

1. **Vertex idempotents and vertex projective ideals**: the quotient idempotents `ModuleCat.quotientVertexIdem` in `pathAlgebra k Q ⧸ I`, their completeness and orthogonality, the vertex projective left ideals `ModuleCat.vertexProjIdeal`, idempotent corner pieces `ModuleCat.vertexPiece`, Hom-piece identifications `ModuleCat.homIdempotentSpanEquiv` and `ModuleCat.moduleCatHomVertexProjIdealEquiv`, and right-multiplication morphisms `ModuleCat.rightMulVertexProj`.
2. **Vertex simple modules and exhaustiveness**: the one-dimensional vertex simple modules `ModuleCat.vertexSimple`, identification of the radical quotient of `ModuleCat.vertexProjIdeal` for an admissible ideal `I`, primitivity of `ModuleCat.quotientVertexIdem`, indecomposability and pairwise non-isomorphism of vertex projectives, classification of all simple modules, and exhaustiveness `ModuleCat.isExhaustiveIndecomposableProjectiveFamily_vertexProjIdeal`.
3. **Quotient-ring module descent and `QuiverRep` annihilation**: `ModuleCat.quotModule` descending `R`-modules annihilated by a two-sided ideal `I` to `R ⧸ I`-modules (preserving indecomposability, finite-dimensionality, short exactness, and biproducts), two-sided ideal generation annihilation `ModuleCat.isTorsionBySet_twoSidedIdeal_span_iff`, and `arrowIdeal ^ 2` annihilation criteria for quiver representations (`ModuleCat.isTorsionBySet_arrowIdeal_sq_asModule_iff` and `ModuleCat.isTorsionBySet_arrowIdeal_sq_asModuleShrink_iff`).
4. **Auslander–Reiten translate Hom vanishing**: the minimal projective presentation criterion `ModuleCat.subsingleton_hom_arTranslate_iff_surjective_lcomp`.

**Main declarations**

- `ModuleCat.quotientVertexIdem`, `ModuleCat.quotientVertexIdem_def`, `ModuleCat.quotientVertexIdem_mul_self`, `ModuleCat.quotientVertexIdem_mul_of_ne`, `ModuleCat.sum_quotientVertexIdem`, `ModuleCat.completeOrthogonalIdempotents_quotientVertexIdem`, `ModuleCat.quotientVertexIdem_ne_zero`: vertex idempotents in `pathAlgebra k Q ⧸ I`.
- `ModuleCat.vertexProjIdeal`, `ModuleCat.vertexProjIdeal_def`, `ModuleCat.vertexPiece`, `ModuleCat.mem_vertexPiece_iff`, `ModuleCat.homIdempotentSpanEquiv`, `ModuleCat.moduleCatHomVertexProjIdealEquiv`, `ModuleCat.rightMulVertexProj`: vertex projective ideals, idempotent pieces, Hom identifications, and right-multiplication maps.
- `ModuleCat.vertexSimple`, `ModuleCat.isSimpleModule_vertexSimple`, `ModuleCat.finrank_vertexSimple`, `ModuleCat.not_nonempty_iso_vertexSimple_of_ne`, `ModuleCat.vertexProjIdealQuotientJacobsonEquiv`, `ModuleCat.isPrimitiveIdempotent_quotientVertexIdem`, `ModuleCat.indecomposable_vertexProjIdeal`, `ModuleCat.not_nonempty_iso_vertexProjIdeal_of_ne`, `ModuleCat.exists_nonempty_iso_vertexSimple_of_isSimpleModule`, `ModuleCat.isExhaustiveIndecomposableProjectiveFamily_vertexProjIdeal`: vertex simple modules and admissible-ideal classification.
- `ModuleCat.quotModule`, `ModuleCat.quotModule_mk_smul`, `ModuleCat.quotModuleRestrictScalarsIso`, `ModuleCat.quotModuleHomEquiv`, `ModuleCat.indecomposable_quotModule_iff`, `ModuleCat.finiteDimensional_quotModule`, `ModuleCat.shortExact_quotModule_iff`, `ModuleCat.quotModuleBiprodIso`, `ModuleCat.isTorsionBySet_twoSidedIdeal_span_iff`, `ModuleCat.isTorsionBySet_arrowIdeal_sq_asModule_iff`, `ModuleCat.isTorsionBySet_arrowIdeal_sq_asModuleShrink_iff`: quotient-module descent and radical-square annihilation criteria.
- `ModuleCat.subsingleton_hom_arTranslate_iff_surjective_lcomp`: minimal projective presentation criterion for `Hom(N, τ M) = 0`.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


### Semistable Torsion Classes and Asai's $\delta$-Vector Identity

`PaperLib.RepresentationTheory.TauTilting.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/Stability.lean) · 9 public theorems · 2 definitions · 474 lines

Given a finite-dimensional $k$-algebra $\Lambda$ over an arbitrary field $k$ and a family $S = (S_1, \dots, S_n)$ of finite-length left $\Lambda$-modules, this module defines the unweighted and weighted semistable subcategories `ModuleCat.semistableTorsionClass` ($\overline{\mathcal{T}}_\delta$) and `ModuleCat.weightedSemistableTorsionClass` ($\overline{\mathcal{T}}_{\delta, w}$), and establishes:

1. **Baumann–Kamnitzer–Tingley Torsion Class Theorem** (`\label{thm:tt-asai}`): for every stability vector $\delta \in \mathbb{R}^n$ and weight vector $w \in \mathbb{R}^n$, $\overline{\mathcal{T}}_\delta$ and $\overline{\mathcal{T}}_{\delta, w}$ are torsion classes in $\mathrm{mod}\,\Lambda$.
2. **Asai's $\delta$-Vector Semistability Identity** (`\label{thm:tt-asai}`): for any basic $\tau$-tilting pair $(M, P)$ with $\delta = \delta_{(M,P)}$ and simple endomorphism dimensions $d_i = \dim_k \mathrm{End}_\Lambda(S_i)$, $\mathrm{Fac}\,M = \overline{\mathcal{T}}_{\delta, d}$. When $d_1 = \cdots = d_n$ (in particular when $k$ is algebraically closed), $\mathrm{Fac}\,M = \overline{\mathcal{T}}_\delta$.

**Main declarations**

- `ModuleCat.semistableTorsionClass`, `ModuleCat.weightedSemistableTorsionClass`: semistable subcategories $\overline{\mathcal{T}}_\delta$ and $\overline{\mathcal{T}}_{\delta, w}$, with `_def` and `@[simp, grind =] _iff` lemmas.
- `ModuleCat.isFinDimTorsionClass_weightedSemistableTorsionClass`, `ModuleCat.isFinDimTorsionClass_semistableTorsionClass`: Baumann–Kamnitzer–Tingley torsion class property.
- `ModuleCat.facClass_eq_weightedSemistableTorsionClass`: Asai's weighted $\delta$-vector semistability identity over an arbitrary field $k$.
- `ModuleCat.facClass_eq_semistableTorsionClass_of_equal_endSimpleDim`, `ModuleCat.facClass_eq_semistableTorsionClass_of_isAlgClosed`: unweighted equality when simple endomorphism dimensions agree or when $k$ is algebraically closed.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [King 1994](https://doi.org/10.1093/qmath/45.4.515), *MODULI OF REPRESENTATIONS OF FINITE DIMENSIONAL ALGEBRAS*; [Baumann, Kamnitzer & Tingley 2014](https://doi.org/10.1007/s10240-013-0057-y), *Affine Mirković–Vilonen polytopes*; [Asai 2020](https://doi.org/10.1093/imrn/rny150), *Semibricks*; [Demonet, Iyama, Reading et al. 2023](https://doi.org/10.1090/btran/100), *Lattice theory of torsion classes: beyond τ-tilting theory*


### Support $\tau$-Tilting Pairs, Rank Bounds, and Maximization

`PaperLib.RepresentationTheory.TauTilting.SupportTauTilting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/TauTilting/SupportTauTilting.lean) · 67 public theorems · 8 definitions · 934 lines

This module develops classical tilting modules, $\tau$-tilting modules, $\tau$-rigid pairs, and support $\tau$-tilting pairs over finite-dimensional algebras in `ModuleCat`: biproduct `Module.Finite` / `Module.Projective` instances, Hom and Auslander–Reiten translate biproduct and retract calculus, summand disjointness and basicity, the rank bound `|T| + |P| ≤ s(Λ)` via descent modulo `Module.traceIdeal Λ P`, and Ringel / Adachi–Iyama–Reiten maximization.

**Main declarations**

- `ModuleCat.instModuleFiniteBiprod`, `ModuleCat.instModuleFiniteBiproduct`, `ModuleCat.instModuleProjectiveBiproduct`: finiteness and projectivity instances on biproducts.
- `ModuleCat.subsingleton_hom_biprod_left`, `ModuleCat.subsingleton_hom_biprod_right`, `ModuleCat.subsingleton_hom_biproduct_left`, `ModuleCat.subsingleton_hom_biproduct_right`, `ModuleCat.isExtOneSplit_biprod_iff`, `ModuleCat.isExtOneSplit_biproduct_iff`, `ModuleCat.subsingleton_hom_arTranslate_biprod_right`, `ModuleCat.subsingleton_hom_arTranslate_biproduct_right`, `ModuleCat.subsingleton_hom_arTranslate_of_retract`, `ModuleCat.isTauRigid_of_retract`, `ModuleCat.isTauRigid_of_iso`, `ModuleCat.isTauRigid_biprod_iff`, `ModuleCat.isTauRigid_biproduct_iff`, `ModuleCat.isTauRigid_biproduct_iff_pairwise`, `ModuleCat.isTauRigid_of_isPartialTilting`: Hom and Auslander–Reiten translate calculus.
- `ModuleCat.IsClassicalTilting`, `ModuleCat.IsTauTilting`, `ModuleCat.IsTauRigidPair`, `ModuleCat.isTauRigidPair_iff_of_projective`, `ModuleCat.IsSupportTauTiltingPair`, `ModuleCat.IsBasicSupportTauTiltingPair`, `ModuleCat.IsSupportTauTilting`, `ModuleCat.isSupportTauTiltingPair_iff_add_eq`, `ModuleCat.IsBasicSupportTauTiltingPair.isBasicModule_biprod`, `ModuleCat.isTauTilting_iff_isSupportTauTiltingPair_zero`, `ModuleCat.isBasicSupportTauTiltingPair_biproduct_of_indecomposable_iff`, `ModuleCat.exists_isBasicSupportTauTiltingPair_additiveClosure_eq`: predicates and basicity API.
- `ModuleCat.indecSummandCount_add_le_of_isTauRigidPair`, `ModuleCat.indecSummandCount_biprod_le_of_isTauRigidPair`, `ModuleCat.additiveClosure_of_indecSummandCount_biprod_le`, `ModuleCat.mem_additiveClosure_of_isClassicalTilting_of_isPartialTilting_biprod`, `ModuleCat.isClassicalTilting_iff_forall_mem_additiveClosure`, `ModuleCat.mem_additiveClosure_of_isTauTilting_of_isTauRigid_biprod`, `ModuleCat.mem_additiveClosure_of_isSupportTauTiltingPair_of_isTauRigidPair_biprod`: rank bound, saturation, maximization, and regular/rational witnesses.

**Sources**: [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Adachi, Iyama & Reiten 2014](https://doi.org/10.1112/s0010437x13007422), *τ-tilting theory*; [Bongartz 1981](https://doi.org/10.1007/bfb0092982), *Tilted algebras*


