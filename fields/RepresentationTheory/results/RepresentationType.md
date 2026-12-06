# Representation Type

Area `PaperLib.RepresentationTheory.RepresentationType` of DeepMind's PaperLib: 7 modules, 201 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AuslanderRingelTachikawa` | 5 | The Auslander–Ringel–Tachikawa Theorem |
| `Basic` | 61 | Representation Type, Superdecomposability, Generic Modules, and Free Algebras |
| `Brenner` | 18 | Tame/Wild Definitions and Brenner's Universality Theorem |
| `QuiverClassification` | 43 | Dynkin Quivers, Euclidean Quivers, Cyclomatic Bounds, and Kac Roots |
| `RingelTachikawa` | 13 | Pure Submodules and the Ringel–Tachikawa Theorem |
| `TameWild` | 6 | Base Wildness, Base Tameness, and Finite-Field Sharpness |
| `ThreeKronecker` | 55 | The Three-Kronecker Quiver, Generic Representation, and Ringel's Functor |

### The Auslander–Ringel–Tachikawa Theorem

`PaperLib.RepresentationTheory.RepresentationType.AuslanderRingelTachikawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/AuslanderRingelTachikawa.lean) · 5 public theorems · 4 definitions · 891 lines

This module completes the unconditional proof under standard Lean axioms of the **Auslander–Ringel–Tachikawa theorem** for any finite-dimensional algebra `A` over a field `k`:

- `Algebra.rf_tfae`: the four representation-finiteness conditions
1. `(RF1)` `Algebra.IsPureSemisimple A` (every left `A`-module is a direct sum of indecomposables),
2. `(RF2)` `Algebra.EveryIndecomposableFiniteDimensional k A` (every indecomposable left `A`-module is finite-dimensional over `k`),
3. `(RF3)` `Algebra.IsRepresentationFinite k A` (finitely many isomorphism classes of finite-dimensional indecomposable left `A`-modules),
4. `(RF4)` `Algebra.HasFinitelyManyIndecomposables A` (finitely many isomorphism classes of all indecomposable left `A`-modules) are pairwise equivalent.
- `Algebra.isRepresentationFinite_iff_hasFiniteIndecomposableDirectSum`: `(RF3)` holds if and only if every left `A`-module is a direct sum of copies of finitely many finite-dimensional indecomposables.

**Main declarations**

- `Algebra.exists_nonIso_chain_of_not_isRepresentationFinite`
- `Algebra.EveryIndecomposableFiniteDimensional.isRepresentationFinite`
- `Algebra.IsPureSemisimple.isRepresentationFinite`
- `Algebra.rf_tfae`
- `Algebra.isRepresentationFinite_iff_hasFiniteIndecomposableDirectSum`

**Sources**: [Auslander 1974](https://doi.org/10.1080/00927877409412807), *Representation Theory of Artin Algebras II*; [Ringel & Tachikawa 1975](https://openalex.org/W1606339065), *QF-3 rings*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras, Vol. 2: Tubes and Concealed Algebras of Euclidean Type*


### Representation Type, Superdecomposability, Generic Modules, and Free Algebras

`PaperLib.RepresentationTheory.RepresentationType.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/Basic.lean) · 61 public theorems · 12 definitions · 1,245 lines

This module develops foundational Layer 3 infrastructure for representation type of rings and algebras over a field, focusing on:

1. **Superdecomposable modules** (`Module.IsSuperdecomposable`): nonzero modules having no indecomposable direct summand, characterized both submodule-theoretically (every nonzero direct summand splits nontrivially) and idempotent-theoretically (every nonzero idempotent in the endomorphism ring dominates a strictly smaller nonzero idempotent). In particular, superdecomposability is an invariant of the endomorphism ring up to ring isomorphism, excludes direct sums of indecomposable modules, and excludes Artinian and finite-dimensional modules.
2. **Generic modules** (`Module.IsGeneric`): indecomposable infinite-dimensional modules over a `k`-algebra `A` that have finite length (both Noetherian and Artinian) over their endomorphism ring `Module.End A M`. Includes transfer along `A`-linear equivalences and the canonical positive witness `RatFunc k` over `k[X]`, alongside the negative witness `k` over `k`.
3. **The four representation-finiteness conditions `(RF1)`–`(RF4)`**:
- `Algebra.IsPureSemisimple` (`RF1`): every `A`-module is a direct sum of indecomposables;
- `Algebra.EveryIndecomposableFiniteDimensional` (`RF2`): every indecomposable `A`-module is finite-dimensional over `k`;
- `Algebra.IsRepresentationFinite` (`RF3`): finitely many isomorphism classes of finite-dimensional indecomposable `A`-modules;
- `Algebra.HasFinitelyManyIndecomposables` (`RF4`): finitely many isomorphism classes of all indecomposable `A`-modules; together with `Algebra.HasFiniteIndecomposableDirectSum`, all unconditional implications among `(RF1)`–`(RF4)`, and the unconditional field base case.
4. **Superdecomposable injective envelopes of the free algebra `FreeAlgebra k (Fin 2)`**: the two-loop quiver `TauCeti.Quiver.TwoLoop`, the `k`-algebra isomorphism `FreeAlgebra.twoLoopPathAlgebraAlgEquiv : FreeAlgebra k (Fin 2) ≃ₐ[k] pathAlgebra k TwoLoop`, disjointness of the left ideals `A·(X·a)` and `A·(Y·a)` (`FreeAlgebra.disjoint_leftIdeal_X_Y`), and the proof that every injective envelope of `FreeAlgebra k (Fin 2)` as a left module over itself is superdecomposable (`TauCeti.IsInjectiveEnvelope.isSuperdecomposable_freeAlgebra`).

**Main declarations**

- `Module.IsSuperdecomposable`, `Module.isSuperdecomposable_iff_exists_nontrivial_compl`, `Module.isSuperdecomposable_iff_forall_idempotent`, `Module.isSuperdecomposable_iff_of_endRingEquiv`, `Module.not_isSuperdecomposable_of_directSum_isIndecomposable`, `Module.IsSuperdecomposable.not_isArtinian`, `Module.IsSuperdecomposable.not_finiteDimensional`
- `Module.IsGeneric`, `Module.IsGeneric.of_linearEquiv`, `Module.ratFunc_linearMap_eq_mulLeft`, `Module.isGeneric_ratFunc_polynomial`
- `Algebra.IsPureSemisimple`, `Algebra.EveryIndecomposableFiniteDimensional`, `Algebra.IsRepresentationFinite`, `Algebra.HasFinitelyManyIndecomposables`, `Algebra.HasFiniteIndecomposableDirectSum`, `Algebra.hasFiniteIndecomposableDirectSum_self`
- `TauCeti.Quiver.TwoLoop`, `FreeAlgebra.twoLoopPathAlgebraAlgEquiv`, `FreeAlgebra.disjoint_leftIdeal_X_Y`, `TauCeti.IsInjectiveEnvelope.isSuperdecomposable_freeAlgebra`, `FreeAlgebra.exists_isSuperdecomposable`

**Sources**: [Auslander 1974](https://doi.org/10.1080/00927877409412807), *Representation Theory of Artin Algebras II*; [Ringel & Tachikawa 1975](https://openalex.org/W1606339065), *QF-3 rings*; [Crawley-Boevey 1988](https://doi.org/10.1112/plms/s3-56.3.451), *On Tame Algebras and Bocses*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Tame/Wild Definitions and Brenner's Universality Theorem

`PaperLib.RepresentationTheory.RepresentationType.Brenner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/Brenner.lean) · 18 public theorems · 19 definitions · 1,399 lines

This module defines the tame/wild representation-type predicates and proves Brenner's universality theorem on canonical `TauCeti` carriers under standard Lean axioms:

1. **One-parameter polynomial families, tameness, representation embeddings, and wildness**:
- `OneParamRepFamily k Q d`, `OneParamRepFamily.specialize`: Crawley-Boevey / Drozd polynomial families of representations.
- `IsAtMostTameQuiver k Q`, `IsTameQuiver k Q`, `IsRepresentationEmbedding G`, `IsWildQuiver k Q`.
2. **Brenner's universality theorem (1974)**:
- `BrennerMod k n M` and `brennerFunctor k n`: shift-and-column functor `ModuleCat (FreeAlgebra k (Fin n)) ⥤ ModuleCat (FreeAlgebra k (Fin 2))`, proved additive, full, faithful, exact (`brennerFunctor_shortExact_iff`), and finite-dimensionality preserving.
- `exists_representationEmbedding_freeAlgebraTwo` and `IsWildQuiver.exists_representationEmbedding_of_finiteDimensional`: any wild quiver's representation category admits a representation embedding from `ModuleCat A` for every finite-dimensional `k`-algebra `A`.
- `IsWildQuiver.not_isFiniteRepType`: every wild quiver has infinite representation type over every field `k`.

**Public declarations** (extracted from source; the module docstring lists none)

`OneParamRepFamily`, `entry`, `entry_def`, `evalArrow`, `evalArrow_apply`, `specialize`, `specialize_obj`, `specialize_isFinDim`, `specialize_dimVector`, `IsAtMostTameQuiver`, `isAtMostTameQuiver_def`, `IsTameQuiver`, `isTameQuiver_def`, `isTameQuiver_iff`, `IsRepresentationEmbedding`, `IsWildQuiver`, `isWildQuiver_def`, `isWildQuiver_iff`, `AlgRestrictMod`, `algRestrictFunctor`, `BrennerShiftSpace`, `brennerXOp`, `brennerYOp`, `brennerAlgHom`, `BrennerMod`, `brennerMapHom`, `brennerFunctor`, `brennerFunctor_additive`, `brennerFunctor_faithful`, `brennerFunctor_full`, `brennerFunctor_shortExact_iff`, `brennerFunctor_preserves_finiteDimensional`, `exists_representationEmbedding_freeAlgebraTwo`, `IsWildQuiver.exists_representationEmbedding_of_finiteDimensional`, `IsWildQuiver.not_isFiniteRepType`

**Sources**: [Brenner 1967](https://doi.org/10.1016/0021-8693(67)90016-6), *Endomorphism algebras of vector spaces with distinguished sets of subspaces*; [Drozd 1980](https://doi.org/10.1007/bfb0088467), *Tame and wild matrix problems*; [Crawley-Boevey 1988](https://doi.org/10.1112/plms/s3-56.3.451), *On Tame Algebras and Bocses*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras, Vol. 2: Tubes and Concealed Algebras of Euclidean Type*; [Benson 1991](https://doi.org/10.1017/cbo9780511623615), *Representations and Cohomology*


### Dynkin Quivers, Euclidean Quivers, Cyclomatic Bounds, and Kac Roots

`PaperLib.RepresentationTheory.RepresentationType.QuiverClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/QuiverClassification.lean) · 43 public theorems · 12 definitions · 1,390 lines

This module develops infrastructure (under standard Lean axioms) (`namespace RepresentationType`) for the combinatorial classification of finite quivers, cyclomatic bounds, and Kac's root system on canonical `TauCeti` carriers:

1. **Dynkin and Euclidean quivers (`IsDynkinQuiver`, `IsEuclideanQuiver`)**:
- `IsDynkinQuiver Q` characterizes connected finite quivers with at most one arrow between any two vertices (counting both directions) whose underlying simple graph is a simply-laced Dynkin diagram `Aₙ`, `Dₙ`, `E₆`, `E₇`, or `E₈`, bridging directly to `TauCeti.IsFiniteRepType` via `isFiniteRepType_iff_isDynkinQuiver`.
- `IsEuclideanQuiver Q` covers all simply-laced affine (extended Dynkin) multigraphs: `Ã₀` (`OneLoop`), `Ã₁` (`Kronecker (Fin 2)` and the oriented `2`-cycle), and graphical affine types `Ãₙ` (`n ≥ 2`), `D̃ₙ` (`n ≥ 4`), `Ẽ₆`, `Ẽ₇`, `Ẽ₈`.
- Proves orientation/reindexing invariance (`isDynkinQuiver_iff_of_equiv`, `isEuclideanQuiver_iff_of_equiv`), connectedness of Euclidean quivers, existence of a strictly positive null vector of the Tits form on every Euclidean quiver (`IsEuclideanQuiver.exists_pos_titsForm_eq_zero`), disjointness (`IsEuclideanQuiver.not_isDynkinQuiver`), infinite representation type (`IsEuclideanQuiver.not_isFiniteRepType`), and concrete positive/negative classifications on `OneLoop`, `Kronecker (Fin 2)`, `Kronecker Bool`, `TwoLoop`, and `Kronecker (Fin 3)`.
2. **Cyclomatic number (`quiverEdgeCount`, `cyclomaticNumber`)**:
- Proves `IsDynkinQuiver.cyclomaticNumber_eq_zero`, `IsEuclideanQuiver.cyclomaticNumber_le_one` (`c = 1` in type `Ãₙ` for `n ≥ 0` and `c = 0` in types `D̃ₙ, Ẽ₆, Ẽ₇, Ẽ₈`), and `not_isDynkinQuiver_and_not_isEuclideanQuiver_of_two_le_cyclomaticNumber`.
3. **Kac's root system (`kacSimpleReflection`, `InKacWeylOrbit`, `HasConnectedSupport`, `InKacFundamentalSet`, `IsKacPositiveRealRoot`, `IsKacPositiveImaginaryRoot`, `IsKacPositiveRoot`)**:
- Proves real vs. imaginary disjointness (`IsKacPositiveRealRoot.titsForm_eq_one`, `IsKacPositiveImaginaryRoot.titsForm_nonpos`, `IsKacPositiveRealRoot.not_imaginary`), unconditional Kac's theorem for positive-definite quivers over **every** field (`isKacPositiveRoot_iff_titsForm_eq_one_of_posDef`, `exists_indecomposable_dimVector_eq_iff_isKacPositiveRoot_of_posDef`), and the disconnected sharpness witness on `OneLoop ⊕ OneLoop`.

**Main declarations**

- `RepresentationType.IsDynkinQuiver`, `RepresentationType.isFiniteRepType_iff_isDynkinQuiver`, `RepresentationType.IsEuclideanQuiver`, `RepresentationType.IsEuclideanQuiver.connected`, `RepresentationType.IsEuclideanQuiver.not_isDynkinQuiver`, `RepresentationType.IsEuclideanQuiver.not_isFiniteRepType`
- `RepresentationType.quiverEdgeCount`, `RepresentationType.cyclomaticNumber`, `RepresentationType.IsDynkinQuiver.cyclomaticNumber_eq_zero`, `RepresentationType.IsEuclideanQuiver.cyclomaticNumber_le_one`, `RepresentationType.not_isDynkinQuiver_and_not_isEuclideanQuiver_of_two_le_cyclomaticNumber`
- `RepresentationType.kacSimpleReflection`, `RepresentationType.InKacWeylOrbit`, `RepresentationType.HasConnectedSupport`, `RepresentationType.InKacFundamentalSet`, `RepresentationType.IsKacPositiveRealRoot`, `RepresentationType.IsKacPositiveImaginaryRoot`, `RepresentationType.IsKacPositiveRoot`, `RepresentationType.exists_indecomposable_dimVector_eq_iff_isKacPositiveRoot_of_posDef`

**Sources**: [Gabriel 1972](https://doi.org/10.1007/bf01298413), *Unzerlegbare Darstellungen I*; [Kac 1980](https://doi.org/10.1007/bf01403155), *Infinite root systems, representations of graphs and invariant theory*; [Kac 1982](https://doi.org/10.1016/0021-8693(82)90105-3), *Infinite root systems, representations of graphs and invariant theory, II*; [Assem, Simson & Skowroński 2006](https://doi.org/10.1017/cbo9780511614309), *Elements of the Representation Theory of Associative Algebras*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*


### Pure Submodules and the Ringel–Tachikawa Theorem

`PaperLib.RepresentationTheory.RepresentationType.RingelTachikawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/RingelTachikawa.lean) · 13 public theorems · 1 definitions · 650 lines

This module proves the **Ringel–Tachikawa theorem** for finite-dimensional algebras over a field: every representation-finite finite-dimensional `k`-algebra `A` satisfies the strong finite indecomposable direct-sum property `Algebra.HasFiniteIndecomposableDirectSum k A` — that is, every left `A`-module (of arbitrary dimension) decomposes as a direct sum of copies of finitely many finite-dimensional indecomposable `A`-modules.

**Main declarations**

- `Submodule.isPureMono_subtype_iff_liftQ`, `Submodule.isPureMono_subtype_bot`, `Submodule.isPureMono_subtype_sSup_of_isChain`, `Submodule.isPureMono_subtype_of_map_mkQ`
- `Algebra.isRepresentationFinite_iff_tauCeti`, `Algebra.exists_leftAlmostSplit_biproduct`
- `Algebra.IsRepresentationFinite.exists_splitMono_of_nontrivial`, `Algebra.IsRepresentationFinite.hasFiniteIndecomposableDirectSum`, `Algebra.IsRepresentationFinite.isPureSemisimple`, `Algebra.IsRepresentationFinite.everyIndecomposableFiniteDimensional`, `Algebra.IsRepresentationFinite.hasFinitelyManyIndecomposables`

**Sources**: [Ringel & Tachikawa 1975](https://openalex.org/W1606339065), *QF-3 rings*; [Auslander 1974](https://doi.org/10.1080/00927877409412807), *Representation Theory of Artin Algebras II*; [Dlab & Ringel 1975](https://doi.org/10.1016/0021-8693(75)90125-8), *On algebras of finite representation type*; [Auslander, Reiten & Smalø 1995](https://doi.org/10.1017/cbo9780511623608), *Representation Theory of Artin Algebras*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras, Vol. 2: Tubes and Concealed Algebras of Euclidean Type*


### Base Wildness, Base Tameness, and Finite-Field Sharpness

`PaperLib.RepresentationTheory.RepresentationType.TameWild` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/TameWild.lean) · 6 public theorems · 0 definitions · 544 lines

This module proves the concrete base cases and sharpness witnesses building on `PaperLib.RepresentationTheory.RepresentationType.Brenner` under standard Lean axioms:

1. **Unconditional wildness of base quivers** (`TwoLoop`, `Kronecker (Fin 3)`):
- `isWildQuiver_twoLoop`: `TwoLoop` is wild over **every** field `k`.
- `isWildQuiver_threeKronecker`: `Kronecker (Fin 3)` is wild over **every** field `k` (via Ringel's functor).
2. **Base tameness and finite-field sharpness**:
- `isAtMostTameQuiver_of_isFiniteRepType`: every quiver of finite representation type over `k` is at most tame over `k`.
- `isTameQuiver_oneLoop`: over any algebraically closed field `k`, `OneLoop` (`Ã₀`) is tame (its finite-dimensional indecomposables of dimension `n` are exhausted by the cyclic Jordan-block family `X·Iₙ + Nₙ`).
- `isAtMostTameQuiver_of_finite_field` and `isTameQuiver_and_isWildQuiver_threeKronecker_of_finite`: over any finite field `k`, every finite quiver is at most tame, so `Kronecker (Fin 3)` is simultaneously tame and wild over every finite field (showing algebraic closedness cannot be omitted from tame/wild exclusivity).

**Public declarations** (extracted from source; the module docstring lists none)

`isWildQuiver_twoLoop`, `isWildQuiver_threeKronecker`, `isAtMostTameQuiver_of_isFiniteRepType`, `isTameQuiver_oneLoop`, `isAtMostTameQuiver_of_finite_field`, `isTameQuiver_and_isWildQuiver_threeKronecker_of_finite`

**Sources**: [Drozd 1980](https://doi.org/10.1007/bfb0088467), *Tame and wild matrix problems*; [Donovan & Freislich 1973](https://openalex.org/W1551672350), *The Representation Theory of Finite Graphs and Associated Algebras*; [Nazarova 1973](https://doi.org/10.1070/im1973v007n04abeh001975), *Representations of quivers of infinite type*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras, Vol. 2: Tubes and Concealed Algebras of Euclidean Type*; [Erdmann 1990](https://doi.org/10.1007/bfb0084003), *Blocks of Tame Representation Type and Related Algebras*


### The Three-Kronecker Quiver, Generic Representation, and Ringel's Functor

`PaperLib.RepresentationTheory.RepresentationType.ThreeKronecker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationType/ThreeKronecker.lean) · 55 public theorems · 18 definitions · 1,054 lines

This module constructs the canonical representation-theoretic witnesses on the generalized Kronecker quiver `TauCeti.Quiver.Kronecker (Fin 3)` (`• ⇉ •` with three arrows `0, 1, 2`) over a field `k`, proving that its finite-dimensional path algebra (`finrank = 5`) violates all four representation-finiteness conditions `(RF1)`–`(RF4)`:

1. **The `1`-parameter family `scalarRep k lam` (`M_λ`)**: `1`-dimensional at both vertices with arrow actions `0 ↦ lam • 𝟙`, `1 ↦ 0`, `2 ↦ 𝟙`. Every `scalarRep k lam` is pointwise finite-dimensional and indecomposable (a brick with `1`-dimensional endomorphism algebra), and `scalarRep k lam ≅ scalarRep k mu ↔ lam = mu`. When `[Infinite k]`, transporting along `TauCeti.quiverRepEquivalence` refutes `(RF3)` (`not_isRepresentationFinite_threeKronecker`) and `(RF4)` (`not_hasFinitelyManyIndecomposables_threeKronecker`).
2. **The generic representation `genericRep k` (`G`)**: `RatFunc k` at both vertices with arrow actions `0 ↦ mulLeft RatFunc.X`, `1 ↦ 0`, `2 ↦ 𝟙`. Its endomorphism `k`-algebra is isomorphic to `RatFunc k` (`endGenericRepAlgEquiv`), making `genericRep k` indecomposable and infinite-dimensional, and its path-algebra module `genericMod k` is a generic module (`isGeneric_genericMod`), refuting `(RF2)` (`not_everyIndecomposableFiniteDimensional_threeKronecker`) over **every** field `k`!
3. **Ringel's functor `ringelFunctor k`**: the additive functor `ModuleCat (FreeAlgebra k (Fin 2)) ⥤ QuiverRep k (Kronecker (Fin 3))` sending a left `k⟨X, Y⟩`-module `M` to `(M, M)` with arrow actions `(X·-, Y·-, id_M)`. We prove that `ringelFunctor k` is full, faithful, additive, preserves and reflects short exact sequences (`ringelFunctor_shortExact_iff`), and induces an isomorphism of endomorphism rings so that `M` is superdecomposable over `FreeAlgebra k (Fin 2)` if and only if its image `ringelMod k M` over the `3`-Kronecker path algebra is superdecomposable (`isSuperdecomposable_ringelMod_iff`). Combined with Vitória's superdecomposable injective hull of `FreeAlgebra k (Fin 2)` from `Basic.lean`, this produces a superdecomposable module over the finite-dimensional `3`-Kronecker path algebra (`exists_isSuperdecomposable_threeKronecker`), refutes `(RF1)` (`not_isPureSemisimple_threeKronecker`) over every field `k`, and instantiates the unconditional Auslander–Ringel–Tachikawa `TFAE` of `(RF1)`–`(RF4)` (`rf_tfae_threeKronecker`) over every field.

**Main declarations**

- `TauCeti.Quiver.Kronecker.scalarRep`, `TauCeti.Quiver.Kronecker.isFinDim_scalarRep`, `TauCeti.Quiver.Kronecker.indecomposable_scalarRep`, `TauCeti.Quiver.Kronecker.nonempty_iso_scalarRep_iff`, `TauCeti.Quiver.Kronecker.not_isRepresentationFinite_threeKronecker`, `TauCeti.Quiver.Kronecker.not_hasFinitelyManyIndecomposables_threeKronecker`
- `TauCeti.Quiver.Kronecker.genericRep`, `TauCeti.Quiver.Kronecker.not_isFinDim_genericRep`, `TauCeti.Quiver.Kronecker.endGenericRepAlgEquiv`, `TauCeti.Quiver.Kronecker.indecomposable_genericRep`, `TauCeti.Quiver.Kronecker.genericMod`, `TauCeti.Quiver.Kronecker.isGeneric_genericMod`, `TauCeti.Quiver.Kronecker.not_everyIndecomposableFiniteDimensional_threeKronecker`
- `TauCeti.Quiver.Kronecker.ringelFunctor`, `TauCeti.Quiver.Kronecker.ringelMod`, `TauCeti.Quiver.Kronecker.ringelFunctor_shortExact_iff`, `TauCeti.Quiver.Kronecker.isSuperdecomposable_ringelMod_iff`, `TauCeti.Quiver.Kronecker.exists_isSuperdecomposable_threeKronecker`, `TauCeti.Quiver.Kronecker.not_isPureSemisimple_threeKronecker`, `TauCeti.Quiver.Kronecker.rf_tfae_threeKronecker`

**Sources**: [Brenner 1967](https://doi.org/10.1016/0021-8693(67)90016-6), *Endomorphism algebras of vector spaces with distinguished sets of subspaces*; [Crawley-Boevey 1988](https://doi.org/10.1112/plms/s3-56.3.451), *On Tame Algebras and Bocses*; [Ringel 1984](https://doi.org/10.1007/bfb0072870), *Tame Algebras and Integral Quadratic Forms*; [Simson & Skowroński 2007](https://doi.org/10.1017/cbo9780511619403), *Elements of the Representation Theory of Associative Algebras, Vol. 2: Tubes and Concealed Algebras of Euclidean Type*


