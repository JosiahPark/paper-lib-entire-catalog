# Endomorphism

Area `PaperLib.AlgebraicGeometry.Endomorphism` of DeepMind's PaperLib: 10 modules, 226 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AxGrothendieck/AlgClosed` | 5 | Ax–Grothendieck Theorem over Algebraically Closed Fields |
| `AxGrothendieck/DefinableGraph` | 6 | Definable-Graph Ax–Grothendieck Transfer over Algebraically Closed Fields |
| `AxGrothendieck/General` | 16 | General-Base Ax–Grothendieck Theorem, Automorphism Upgrades, and Sharpness Counterexamples |
| `AxGrothendieck/Jacobson` | 6 | Ax–Grothendieck Theorem over Noetherian Jacobson Rings with Finite Residue Fields |
| `DmlPillars` | 17 | Bell–Ghioca–Tucker Étale DML Theorem, Base Cases, and Sharpness |
| `DynamicalMordellLang` | 49 | Dynamical Mordell–Lang Property and the Ghioca–Tucker Conjecture |
| `GhiocaScanlon` | 31 | Quasi-Projective Dynamical Mordell–Lang and Ghioca–Scanlon Conjectures |
| `Hopfian/Basic` | 39 | Endomorphism Iteration, Global-Section Anti-Homomorphisms, and Closed-Immersion Rigidity Classes |
| `Hopfian/Rigidity` | 30 | Affine Anti-Isomorphisms, Proper-to-Affine Factorization, and Closed-Immersion Rigidity |
| `Hopfian/Witnesses` | 27 | Sharpness Witnesses for Closed-Immersion Rigidity and Endomorphisms of the Affine Line |

### Ax–Grothendieck Theorem over Algebraically Closed Fields

`PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.AlgClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/AxGrothendieck/AlgClosed.lean) · 5 public theorems · 1 definitions · 586 lines

This module proves the scheme-theoretic Ax–Grothendieck theorem over an algebraically closed field `k` via definable-graph Lefschetz transfer (`DefinableGraph.lean`): for a finite-type `k`-scheme `π : X ⟶ Spec (.of k)` and `k`-endomorphism `f : X ⟶ X`, injectivity on `closedPoints X` is equivalent to injectivity on `k`-rational points, and implies `UniversallyInjective f`, `Function.Surjective f`, `Set.BijOn f (closedPoints X) (closedPoints X)`, and bijectivity on `k`-rational points.

**Main declarations**

- `AlgebraicGeometry.injOn_closedPoints_iff_injective_rationalPointMap`
- `AlgebraicGeometry.universallyInjective_of_injective_rationalPointMap`
- `AlgebraicGeometry.bijective_rationalPointMap_of_injective`
- `AlgebraicGeometry.surjective_of_injective_rationalPointMap`
- `AlgebraicGeometry.ax_grothendieck_of_isAlgClosed`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.AlgClosed` (Endomorphism.AxGrothendieck.AlgClosed). (5 declarations; Ax 1968; Grothendieck & Dieudonné 1971; Matsumura 1987)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Definable-Graph Ax–Grothendieck Transfer over Algebraically Closed Fields

`PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.DefinableGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/AxGrothendieck/DefinableGraph.lean) · 6 public theorems · 3 definitions · 360 lines

This module proves a first-order definable-graph version of the Ax–Grothendieck theorem over algebraically closed fields using the completeness of `Theory.ACF` and Frobenius-fixed finite subfields in positive characteristic (`ax_grothendieck_of_definable_graph`), together with the definable chart-stratum and polynomial transition-relation predicates (`chartStratumAt`, `chartRelPair`, `definable_chartRelPair`) used to reduce the scheme-theoretic Ax–Grothendieck theorem over algebraically closed fields to first-order definable graphs.

**Main declarations**

- `AlgebraicGeometry.ax_grothendieck_of_definable_graph`
- `AlgebraicGeometry.chartStratumAt`, `AlgebraicGeometry.chartRelPair`
- `AlgebraicGeometry.definable_chartRelPair`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.DefinableGraph` (Endomorphism.AxGrothendieck.DefinableGraph). (6 declarations; Ax 1968; Grothendieck & Dieudonné 1971; Matsumura 1987)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### General-Base Ax–Grothendieck Theorem, Automorphism Upgrades, and Sharpness Counterexamples

`PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.General` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/AxGrothendieck/General.lean) · 16 public theorems · 2 definitions · 336 lines

This module establishes the scheme-theoretic Ax–Grothendieck theorem over an arbitrary base scheme under universal injectivity (by base-changing to geometric points and applying `ax_grothendieck_of_isAlgClosed`), derives flat, étale, and open-immersion automorphism upgrades, and provides sharpness counterexamples showing the necessity of quasi-compactness, finite type, and algebraic closure / universal injectivity.

**Main declarations**

- `AlgebraicGeometry.surjective_of_universallyInjective_endomorphism`, `AlgebraicGeometry.surjective_endomorphism_of_universallyInjective`, `AlgebraicGeometry.surjective_of_mono_endomorphism`
- `AlgebraicGeometry.isIso_of_flat_of_mono_endomorphism`, `AlgebraicGeometry.isIso_of_etale_of_mono_endomorphism`, `AlgebraicGeometry.isIso_of_isOpenImmersion_endomorphism`, `AlgebraicGeometry.isIso_of_etale_of_injective_rationalPointMap`, `AlgebraicGeometry.isIso_of_etale_of_injOn_closedPoints`
- `AlgebraicGeometry.etale_mono_and_not_surjective_countableSpecShift`, `AlgebraicGeometry.isClosedImmersion_and_not_surjective_mvPolynomialShiftLeftHom`, `AlgebraicGeometry.ratAffineLineHom`, `AlgebraicGeometry.ratAffineLineCube`, `AlgebraicGeometry.injective_rationalPointMap_ratAffineLineCube`, `AlgebraicGeometry.not_surjective_rationalPointMap_ratAffineLineCube`, `AlgebraicGeometry.not_injective_ratAffineLineCube`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.General` (Endomorphism.AxGrothendieck.General). (15 declarations; Ax 1968; Grothendieck & Dieudonné 1971; Matsumura 1987)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.General` (Endomorphism.AxGrothendieck.General). (1 declaration; Ax 1968; Grothendieck & Dieudonné 1971; Matsumura 1987)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Ax–Grothendieck Theorem over Noetherian Jacobson Rings with Finite Residue Fields

`PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.Jacobson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/AxGrothendieck/Jacobson.lean) · 6 public theorems · 0 definitions · 325 lines

This module proves Jacobson permanence and residue-field finiteness for maximal ideals of `ℤ` and finite-type algebras over Jacobson rings with finite residue fields, together with the scheme-theoretic Ax–Grothendieck theorem over Noetherian Jacobson base rings whose maximal ideals have finite residue fields (in particular `ℤ`, `ULift ℤ`, and any finite-type `ℤ`-algebra): any `R`-endomorphism of a finite-type `R`-scheme injective on `closedPoints X` is surjective on all scheme points and bijective on `closedPoints X`.

**Main declarations**

- `Int.finite_quotient_of_isMaximal`, `Ideal.finite_quotient_of_finiteType` (building on `Int.instIsJacobsonRing` from `PaperLib.RingTheory.Spectrum.Maximal`)
- `AlgebraicGeometry.surjective_and_bijOn_closedPoints_of_injOn_closedPoints`
- `AlgebraicGeometry.surjective_of_injOn_closedPoints_over_int`
- `AlgebraicGeometry.surjective_of_injOn_closedPoints_over_uliftInt`
- `AlgebraicGeometry.surjective_of_injOn_closedPoints_of_finiteType_int`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.AxGrothendieck.Jacobson` (Endomorphism.AxGrothendieck.Jacobson). (6 declarations; Ax 1968; Grothendieck & Dieudonné 1971; Matsumura 1987)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Ax 1968](https://doi.org/10.2307/1970573), *The Elementary Theory of Finite Fields*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Bell–Ghioca–Tucker Étale DML Theorem, Base Cases, and Sharpness

`PaperLib.AlgebraicGeometry.Endomorphism.DmlPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/DmlPillars.lean) · 17 public theorems · 2 definitions · 543 lines

This module proves the published Bell–Ghioca–Tucker étale Dynamical Mordell–Lang theorem over `ℂ` directly under standard Lean axioms (via `PaperLib.AlgebraicGeometry.Morphisms.EtaleDML`), together with its closed-subset and arbitrary-closed-immersion corollaries and unmarked base cases and hypothesis-sharpness counterexamples:

1. **Bell–Ghioca–Tucker étale Dynamical Mordell–Lang theorem** (`bell_ghioca_tucker_etale_dml`; Bell–Ghioca–Tucker 2010, Theorem 1.3): for every quasi-projective `ℂ`-scheme `X` (`[IsQuasiProjective (X ↘ Spec (.of ℂ))]`) and every étale `ℂ`-endomorphism `f : X ⟶ X`, `f.HasDMLProperty ℂ` holds (`\label{thm:ag-endo-bgt-etale-dml}`).
2. **Ergonomic corollaries**: closed-subset and arbitrary-closed-subscheme return-time theorems (`bell_ghioca_tucker_etale_dml_isClosed`, `bell_ghioca_tucker_etale_dml_returnTimeSet`).
3. **Unmarked base cases and hypothesis-sharpness counterexamples (under standard Lean axioms)** (`\label{def:ag-endo-affine-translation}`, `\label{prop:ag-endo-dml-pillars-witnesses}`):
- *Finite-order base case*: `Scheme.Hom.hasDMLProperty_of_iterateHom_eq_id` proves under standard Lean axioms that every finite-order `K`-endomorphism (`f.iterateHom d = 𝟙 X`, `0 < d`) is an étale automorphism satisfying `HasDMLProperty K`.
- *Affine-translation base case*: `hasDMLProperty_affineSpaceTrans` proves under standard Lean axioms that every translation `x ↦ x + c` on `𝔸ⁿ_K = Spec (.of (MvPolynomial (Fin n) K))` over a characteristic-zero field `K` is an étale automorphism satisfying `HasDMLProperty K`.
- *Necessity of quasi-compactness in Bell–Ghioca–Tucker (2010)*: on `Scheme.countableSpecCoprod ℂ` (which is locally of finite type and separated over `Spec (.of ℂ)`, with `Scheme.countableSpecShift ℂ` an open-and-closed immersion and hence étale), `not_hasDMLProperty_countableSpecShift` refutes `HasDMLProperty ℂ` via the discrete closed subset `⋃ k : ℕ, Set.range (ι_{2^k})`.
- *Necessity of characteristic zero even for étale automorphisms*: `isIso_lechDiagEnd` and `etale_lechDiagEnd` prove under standard Lean axioms that Lech's counterexample `lechDiagEnd` on `𝔸³_{𝔽₂(T)}` is an étale `𝔽₂(T)`-automorphism of a smooth quasi-projective `𝔽₂(T)`-variety failing `HasDMLProperty (RatFunc (ZMod 2))` (`exists_etale_charP_not_hasDMLProperty`).

**Main definitions**

- `AlgebraicGeometry.affineSpaceTransAlgHom`, `AlgebraicGeometry.affineSpaceTrans`.

**Main results**

- `AlgebraicGeometry.bell_ghioca_tucker_etale_dml`, `AlgebraicGeometry.bell_ghioca_tucker_etale_dml_isClosed`, `AlgebraicGeometry.bell_ghioca_tucker_etale_dml_returnTimeSet`.
- `AlgebraicGeometry.Scheme.Hom.isIso_of_iterateHom_eq_id`, `AlgebraicGeometry.Scheme.Hom.etale_of_iterateHom_eq_id`, `AlgebraicGeometry.Scheme.Hom.hasDMLProperty_of_iterateHom_eq_id`, `AlgebraicGeometry.etale_affineSpaceTrans`, `AlgebraicGeometry.hasDMLProperty_affineSpaceTrans`.
- `AlgebraicGeometry.not_isQuasiProjective_countableSpecCoprodToSpec`, `AlgebraicGeometry.not_hasDMLProperty_countableSpecShift`, `AlgebraicGeometry.isIso_lechDiagEnd`, `AlgebraicGeometry.etale_lechDiagEnd`, `AlgebraicGeometry.exists_etale_charP_not_hasDMLProperty`.

**Literature-linked results**

- *theorem, exact match* — Complete Lean proof under standard axioms of `AlgebraicGeometry.bell_ghioca_tucker_etale_dml` in `PaperLib.AlgebraicGeometry.Endomorphism.DmlPillars`. (1 declaration; Bell, Ghioca & Tucker 2010)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.DmlPillars` (Endomorphism.DmlPillars). (13 declarations; Bell, Ghioca & Tucker 2010; Ghioca & Tucker 2009)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.DmlPillars` (Endomorphism.DmlPillars). (5 declarations; Bell, Ghioca & Tucker 2010; Ghioca & Tucker 2009)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*; [Ghioca & Tucker 2009](https://doi.org/10.1016/j.jnt.2008.09.014), *Periodic points, linearizing maps, and the dynamical Mordell–Lang problem*


### Dynamical Mordell–Lang Property and the Ghioca–Tucker Conjecture

`PaperLib.AlgebraicGeometry.Endomorphism.DynamicalMordellLang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/DynamicalMordellLang.lean) · 49 public theorems · 8 definitions · 1,051 lines

Flags: states conjecture(s)

For a scheme `X` over a field `K` and a `K`-endomorphism `f : X ⟶ X`, `f` satisfies the **Dynamical Mordell–Lang (DML) property** (`AlgebraicGeometry.Scheme.Hom.HasDMLProperty`) if for every `x ∈ X(K)` and every closed subvariety `V` of `X` over `K`, `{n ∈ ℕ | f^[n](x) ∈ V(K)}` is a finite union of arithmetic progressions (`AlgebraicGeometry.IsFiniteUnionArithProg`). We bridge `IsFiniteUnionArithProg` to `LinearRecurrence.IsSkolemZeroSet`, define periodic subsets, forward orbits, `Scheme.Hom.HasDMLProperty`, and `Scheme.GhiocaTuckerDMLConjecture`, prove dense-orbit criteria and iterate/isomorphism/conjugation/base-change descent, and give `[Nontrivial]` positive (`𝟙 (projectiveSpace ℚ 1)`) and characteristic-`2` sharpness (`lechDiagEnd`) witnesses.

**Main declarations**

- `AlgebraicGeometry.IsFiniteUnionArithProg`, `isFiniteUnionArithProg_iff_isSkolemZeroSet`, `IsFiniteUnionArithProg.of_finite`, `isFiniteUnionArithProg_arithProg`, `isFiniteUnionArithProg_biUnion`, `IsFiniteUnionArithProg.preimage_mul_add`, `IsFiniteUnionArithProg.of_forall_mod`: finite unions of arithmetic progressions in `ℕ`.
- `AlgebraicGeometry.Scheme.Hom.IsPeriodicSubset`, `Scheme.Hom.rationalPointOrbit`, `Scheme.Hom.HasDMLProperty`, `Scheme.Hom.hasDMLProperty_iff_isClosed`, `AlgebraicGeometry.Scheme.GhiocaTuckerDMLConjecture`: orbits, DML property, and conjecture.
- `AlgebraicGeometry.Scheme.Hom.hasDMLProperty_of_dense_orbit_imp_periodic`, `hasDMLProperty_of_dense_orbit_integral_imp_periodic`, `hasDMLProperty_of_isQuasiProjective_of_dense_orbit_imp_periodic`, `dense_orbit_periodic_of_iterate`, `dense_orbit_integral_periodic_of_iterate`, `hasDMLProperty_of_iterate`, `hasDMLProperty_of_iso`, `hasDMLProperty_of_conj`, `hasDMLProperty_of_conj_iterate`, `baseChangeEnd`, `hasDMLProperty_of_isPullback`, `hasDMLProperty_of_baseChange`: criteria & descent.
- `AlgebraicGeometry.Scheme.Hom.hasDMLProperty_id`, `hasDMLProperty_id_projectiveSpace_rat_one`, `lechDiagEnd`, `not_isFiniteUnionArithProg_lechZeroSet`, `not_hasDMLProperty_lechDiagEnd`, `exists_isQuasiProjectiveVarietyOver_charP_not_hasDMLProperty`: `[Nontrivial]` witnesses.

**Literature-linked results**

- *conjecture, exact match* — Open mathematical conjecture predicate `AlgebraicGeometry.Scheme.GhiocaTuckerDMLConjecture` formalized in `PaperLib.AlgebraicGeometry.Endomorphism.DynamicalMordellLang`. (1 declaration; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.DynamicalMordellLang` (Endomorphism.DynamicalMordellLang). (15 declarations; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.DynamicalMordellLang` (Endomorphism.DynamicalMordellLang). (15 declarations; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.DynamicalMordellLang` (Endomorphism.DynamicalMordellLang). (15 declarations; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.DynamicalMordellLang` (Endomorphism.DynamicalMordellLang). (4 declarations; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Silverman 2007](https://doi.org/10.1007/978-0-387-69904-2), *The Arithmetic of Dynamical Systems*; [Ghioca & Tucker 2009](https://doi.org/10.1016/j.jnt.2008.09.014), *Periodic points, linearizing maps, and the dynamical Mordell–Lang problem*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*


### Quasi-Projective Dynamical Mordell–Lang and Ghioca–Scanlon Conjectures

`PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/GhiocaScanlon.lean) · 31 public theorems · 9 definitions · 636 lines

Flags: states conjecture(s)

For possibly reducible or non-reduced quasi-projective schemes over a field `K` (`AlgebraicGeometry.IsQuasiProjective (X ↘ Spec (.of K))`), this module establishes:

1. **Affine-base Hartshorne characterization of `IsQuasiProjective`** (`isQuasiProjective_iff_exists_immersion_projectiveSpace`): over any commutative ring `R`, `X ↘ Spec (.of R)` satisfies `IsQuasiProjective` if and only if `X ↘ Spec (.of R)` is quasi-compact and `X` admits an `R`-immersion into `projectiveSpace R N` for some `N : ℕ`, together with quasi-projectivity of affine `n`-space `Spec (.of (MvPolynomial (Fin n) R))` over any commutative ring (`instIsQuasiProjectiveSpecMvPolynomial`).
2. **Arbitrary-closed-subscheme characterization of `Scheme.Hom.HasDMLProperty`** (`Scheme.Hom.hasDMLProperty_iff_forall_isClosedImmersion`): `f.HasDMLProperty K` holds if and only if for every `K`-morphism `α : Spec (.of K) ⟶ X` (`[α.IsOver (Spec (.of K))]`) and every (not necessarily reduced or `K`-equipped) closed immersion `ιV : V ⟶ X`, the dynamical return-time set `{n : ℕ | ∃ v : Spec (.of K) ⟶ V, v ≫ ιV = α ≫ f.iterateHom n}` is a finite union of arithmetic progressions.
3. **Canonical `p`-sets and positive-characteristic return sets** (`pSetRaw`, `IsPSet`, `IsFiniteUnionArithProgOrPSet`, `Scheme.Hom.HasCharPDMLProperty`): rational `p`-sets `B(p; c₁, …, cₘ; k₁, …, kₘ) ⊆ ℕ` (`cⱼ ∈ ℚ \ {0}`, `kⱼ ∈ ℕ`), finite unions of arithmetic progressions and `p`-sets, and the positive-characteristic Dynamical Mordell–Lang property over `K`.
4. **Canonical open conjectures (`PaperLib/CONJECTURES.md`)**:
- `Scheme.QuasiProjectiveDMLConjectureAt` and `Scheme.QuasiProjectiveDMLConjecture`: the characteristic-zero Dynamical Mordell–Lang conjecture for possibly reducible quasi-projective schemes over `K`, with standard Lean axioms implication `Scheme.QuasiProjectiveDMLConjecture.toGhiocaTucker` (`\label{def:ag-endo-gs-conjectures}`).
- `Scheme.GhiocaScanlonConjectureAt` and `Scheme.GhiocaScanlonConjecture`: the positive-characteristic Ghioca–Scanlon conjecture (`[BGT16, Conjecture 13.2.0.1]`), together with closed-subset and arbitrary-closed-immersion equivalences and Lech's `𝔽₂(T)` witness `isPSet_lechZeroSet` (`\label{prop:ag-endo-gs-equivalences}`).

**Main declarations**

- `AlgebraicGeometry.isQuasiProjective_iff_exists_immersion_projectiveSpace`, `AlgebraicGeometry.instIsQuasiProjectiveSpecMvPolynomial`, `AlgebraicGeometry.IsQuasiProjectiveVarietyOver.instIsQuasiProjective`.
- `AlgebraicGeometry.Scheme.Hom.returnTimeSet`, `AlgebraicGeometry.Scheme.Hom.hasDMLProperty_iff_forall_isClosedImmersion`.
- `AlgebraicGeometry.pSetRaw`, `AlgebraicGeometry.IsPSet`, `AlgebraicGeometry.IsFiniteUnionArithProgOrPSet`, `AlgebraicGeometry.Scheme.Hom.HasCharPDMLProperty`, `AlgebraicGeometry.Scheme.Hom.hasCharPDMLProperty_iff_isClosed`, `AlgebraicGeometry.Scheme.Hom.hasCharPDMLProperty_iff_forall_isClosedImmersion`.
- `AlgebraicGeometry.Scheme.QuasiProjectiveDMLConjectureAt`, `AlgebraicGeometry.Scheme.QuasiProjectiveDMLConjecture`, `AlgebraicGeometry.Scheme.QuasiProjectiveDMLConjecture.toGhiocaTucker`, `AlgebraicGeometry.Scheme.GhiocaScanlonConjectureAt`, `AlgebraicGeometry.Scheme.GhiocaScanlonConjecture`.

**Literature-linked results**

- *conjecture, exact match* — Open mathematical conjecture predicate `AlgebraicGeometry.Scheme.QuasiProjectiveDMLConjectureAt` formalized in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon`. (1 declaration; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)
- *conjecture, exact match* — Open mathematical conjecture predicate `AlgebraicGeometry.Scheme.QuasiProjectiveDMLConjecture` formalized in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon`. (1 declaration; Ghioca & Tucker 2009; Bell, Ghioca & Tucker 2010)
- *conjecture, exact match* — Open mathematical conjecture predicate `AlgebraicGeometry.Scheme.GhiocaScanlonConjectureAt` formalized in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon`. (1 declaration; Ghioca & Scanlon 2015; Ghioca 2017)
- *conjecture, exact match* — Open mathematical conjecture predicate `AlgebraicGeometry.Scheme.GhiocaScanlonConjecture` formalized in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon`. (1 declaration; Ghioca & Scanlon 2015; Ghioca 2017)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon` (Endomorphism.GhiocaScanlon). (15 declarations; Ghioca & Tucker 2009; Ghioca & Scanlon 2015; Ghioca 2017)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon` (Endomorphism.GhiocaScanlon). (15 declarations; Ghioca & Tucker 2009; Ghioca & Scanlon 2015; Ghioca 2017)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.GhiocaScanlon` (Endomorphism.GhiocaScanlon). (1 declaration; Ghioca & Tucker 2009; Ghioca & Scanlon 2015; Ghioca 2017)

**Sources**: [Bell, Ghioca & Tucker 2016](https://doi.org/10.1090/surv/210), *The Dynamical Mordell–Lang Conjecture*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Ghioca & Tucker 2009](https://doi.org/10.1016/j.jnt.2008.09.014), *Periodic points, linearizing maps, and the dynamical Mordell–Lang problem*; [Bell, Ghioca & Tucker 2010](https://doi.org/10.1353/ajm.2010.a404144), *The dynamical Mordell-Lang problem for étale maps*; [Ghioca & Scanlon 2015](https://doi.org/10.1090/tran6648), *Density of orbits of endomorphisms of abelian varieties*; [Ghioca 2017](https://doi.org/10.1090/tran/7261), *The dynamical Mordell-Lang conjecture in positive characteristic*


### Endomorphism Iteration, Global-Section Anti-Homomorphisms, and Closed-Immersion Rigidity Classes

`PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/Hopfian/Basic.lean) · 39 public theorems · 8 definitions · 427 lines

Iteration of scheme endomorphisms `f.iterateHom n`, contravariant global-section anti-homomorphisms from `End X`, `Aut X`, `End (X.asOver (Spec (.of R)))`, and `Aut (X.asOver (Spec (.of R)))` to opposite ring- and algebra-endomorphism/automorphism monoids and groups on `Γ(X, ⊤)`, together with the absolute and relative closed-immersion rigidity classes `IsClosedImmersionRigid` and `Scheme.Hom.IsRelClosedImmersionRigid` and Zariski-local ascent at the target.

**Main declarations**

- `AlgebraicGeometry.Scheme.Hom.iterateHom`: the `n`-th categorical iterate `((End.of f) ^ n).asHom` with compatibility lemmas (`base_iterateHom`, `appTop_iterateHom`, `appTop_hom_iterateHom`, `iterateHom_comp_eq`, `instIsClosedImmersionIterateHom`, `ker_iterateHom_mono`).
- `AlgebraicGeometry.Scheme.endAppTopMulHom`, `AlgebraicGeometry.Scheme.autAppTopMulHom`, `AlgebraicGeometry.Scheme.baseRingGlobalSectionsAlgebra`, `AlgebraicGeometry.Scheme.Hom.endAppTopAlgHom`, `AlgebraicGeometry.Scheme.overEndAppTopMulHom`, and `AlgebraicGeometry.Scheme.overAutAppTopMulHom`: global-section anti-homomorphisms for absolute and `R`-relative scheme endomorphisms and automorphisms.
- `AlgebraicGeometry.IsClosedImmersionRigid` and `AlgebraicGeometry.Scheme.Hom.IsRelClosedImmersionRigid`: closed-immersion rigidity classes, invariance under isomorphism (`of_iso`, `isClosedImmersionRigid_congr`, `of_overIso`, `isRelClosedImmersionRigid_congr_overIso`), and Zariski-local ascent at the target (`isIso_iff_forall_resLE_of_iSup_eq_top`, `IsRelClosedImmersionRigid.of_iSup_eq_top`, `IsRelClosedImmersionRigid.of_openCover`).

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Basic` (Endomorphism.Hopfian.Basic). (15 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Basic` (Endomorphism.Hopfian.Basic). (15 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Basic` (Endomorphism.Hopfian.Basic). (9 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Russell 1970](https://doi.org/10.2140/pjm.1970.32.527), *Forms of the affine line and its additive group*


### Affine Anti-Isomorphisms, Proper-to-Affine Factorization, and Closed-Immersion Rigidity

`PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Rigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/Hopfian/Rigidity.lean) · 30 public theorems · 14 definitions · 652 lines

On affine schemes and affine `R`-schemes, contravariant global-section pullback upgrades to monoid and group anti-isomorphisms (`endAppTopMulEquiv`, `autAppTopMulEquiv`, `overEndAppTopMulEquiv`, `overAutAppTopMulEquiv`), identifying closed-immersion rigidity with the Hopfian property on global sections (`isClosedImmersionRigid_iff_isHopfian`, `Scheme.isRelClosedImmersionRigid_iff_algebra_isHopfian`). For morphisms with bijective `appTop` (in particular universally closed geometrically reduced connected or geometrically integral `k`-schemes), `S`-morphisms into affine `S`-schemes factor uniquely through sections and `End M`/`Aut M` of invertible sheaves reduce to the base ring/field. Finally, Noetherian schemes are closed-immersion rigid (`IsNoetherian.isClosedImmersionRigid`) and affine morphisms locally of finite type are relatively closed-immersion rigid over arbitrary bases (`Scheme.Hom.instIsRelClosedImmersionRigidOfIsAffineHom`, Vasconcelos's theorem).

**Main declarations**

- `AlgebraicGeometry.Scheme.endAppTopMulEquiv`, `AlgebraicGeometry.Scheme.autAppTopMulEquiv`, `AlgebraicGeometry.Scheme.overEndAppTopMulEquiv`, and `AlgebraicGeometry.Scheme.overAutAppTopMulEquiv`: affine monoid and group anti-isomorphisms.
- `AlgebraicGeometry.isClosedImmersionRigid_iff_isHopfian` and `AlgebraicGeometry.Scheme.isRelClosedImmersionRigid_iff_algebra_isHopfian`: affine equivalence between closed-immersion rigidity and Hopfian rings/algebras.
- `AlgebraicGeometry.Scheme.Hom.sectionEquivHomOverOfAppTopBijective`, `AlgebraicGeometry.Scheme.Hom.existsUnique_section_comp_eq_of_appTop_bijective`, `AlgebraicGeometry.Scheme.Hom.isIso_of_appTop_bijective`, `AlgebraicGeometry.Scheme.Hom.uniqueEndOverOfIsAffineOfAppTopBijective`, `AlgebraicGeometry.Scheme.Hom.globalSectionsBaseRingEquivEnd`, `AlgebraicGeometry.Scheme.Hom.unitsGlobalSectionsBaseMulEquivAut`, and their field specializations `Scheme.sectionEquivHomOverOfGeometricallyReducedConnected`, `Scheme.sectionEquivHomOverOfGeometricallyIntegral`, `Scheme.fieldRingEquivEndOfGeometricallyReducedConnected`, `Scheme.unitsFieldMulEquivAutOfGeometricallyReducedConnected`, `Scheme.fieldRingEquivEndOfGeometricallyIntegral`, `Scheme.unitsFieldMulEquivAutOfGeometricallyIntegral`.
- `AlgebraicGeometry.IsClosedImmersion.isIso_of_endomorphism`, `AlgebraicGeometry.IsNoetherian.isClosedImmersionRigid`, `AlgebraicGeometry.IsClosedImmersion.isIso_and_isIso_of_mutual`, `AlgebraicGeometry.Scheme.Hom.instIsRelClosedImmersionRigidOfIsAffineHom`, and `AlgebraicGeometry.IsClosedImmersion.isIso_of_comp_eq_of_isAffineHom`: Noetherian and Vasconcelos closed-immersion rigidity.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Rigidity` (Endomorphism.Hopfian.Rigidity). (15 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Rigidity` (Endomorphism.Hopfian.Rigidity). (15 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Russell 1970](https://doi.org/10.2140/pjm.1970.32.527), *Forms of the affine line and its additive group*


### Sharpness Witnesses for Closed-Immersion Rigidity and Endomorphisms of the Affine Line

`PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Endomorphism/Hopfian/Witnesses.lean) · 27 public theorems · 9 definitions · 598 lines

Counterexamples witnessing the sharpness of Noetherian and Vasconcelos closed-immersion rigidity, together with the explicit endomorphism monoid and automorphism computations on the relative affine line $\mathbb{A}^1_k = \mathrm{Spec}(k[X])$:

- Binary coproduct injections `coprod.inl` and `coprod.inr` in `Scheme.{u}` are closed immersions.
- The countable coproduct `∐ (_ : ℕ), Spec (.of k)` (`Scheme.countableSpecCoprod`) and its unilateral shift `Scheme.countableSpecShift` show that both quasi-compactness (in Noetherian rigidity) and affineness (in Vasconcelos rigidity) are essential.
- The polynomial shift on `Spec (.of (MvPolynomial ℕ k))` (`Scheme.mvPolynomialShiftLeftHom`) shows that `LocallyOfFiniteType` is essential, and `Scheme.affineLine_mvPolynomial_nat_int_separation` separates relative closed-immersion rigidity from both `IsNoetherian` and absolute `IsClosedImmersionRigid`.
- `Scheme.affineLineEndEquivPolynomial` identifies `End (𝔸¹_k / k)` with `k[X]` under polynomial composition, with affine-linear automorphisms (`Scheme.affineLineLinearAut`), the finite surjective non-isomorphism squaring map (`Scheme.affineLineSquareHom`), and the positive `[Nontrivial]` closed-immersion rigidity witness on $\mathbb{A}^1_k$ over any field `k` (`Scheme.isClosedImmersionRigid_and_nontrivial_affineLine`).

**Main declarations**

- `AlgebraicGeometry.instIsClosedImmersionCoprodInl` and `AlgebraicGeometry.instIsClosedImmersionCoprodInr`.
- `AlgebraicGeometry.Scheme.countableSpecCoprod`, `AlgebraicGeometry.Scheme.countableSpecCoprodToSpec`, `AlgebraicGeometry.Scheme.countableSpecShift`, `AlgebraicGeometry.Scheme.countableSpecSplitIso`, `AlgebraicGeometry.Scheme.not_isClosedImmersionRigid_countableSpecCoprod`, and `AlgebraicGeometry.Scheme.not_isRelClosedImmersionRigid_countableSpecCoprodToSpec`.
- `AlgebraicGeometry.Scheme.mvPolynomialShiftLeftHom`, `AlgebraicGeometry.Scheme.not_isRelClosedImmersionRigid_mvPolynomial_nat`, `AlgebraicGeometry.Scheme.not_isClosedImmersionRigid_mvPolynomial_nat`, and `AlgebraicGeometry.Scheme.affineLine_mvPolynomial_nat_int_separation`.
- `AlgebraicGeometry.Scheme.affineLineEndEquivPolynomial`, `AlgebraicGeometry.Scheme.affineLineEndEquivPolynomial_mul`, `AlgebraicGeometry.Scheme.affineLineLinearAut`, `AlgebraicGeometry.Scheme.affineLineSquareEnd`, `AlgebraicGeometry.Scheme.affineLineSquareHom`, `AlgebraicGeometry.Scheme.isFinite_affineLineSquareHom`, `AlgebraicGeometry.Scheme.surjective_affineLineSquareHom`, `AlgebraicGeometry.Scheme.not_isIso_affineLineSquareHom`, and `AlgebraicGeometry.Scheme.isClosedImmersionRigid_and_nontrivial_affineLine`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Witnesses` (Endomorphism.Hopfian.Witnesses). (15 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Endomorphism.Hopfian.Witnesses` (Endomorphism.Hopfian.Witnesses). (12 declarations; Grothendieck & Dieudonné 1971; Matsumura 1987; Russell 1970)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud & Harris 2000](https://doi.org/10.1007/b97680), *The Geometry of Schemes*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Russell 1970](https://doi.org/10.2140/pjm.1970.32.527), *Forms of the affine line and its additive group*


