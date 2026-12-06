# Bounds

Area `PaperLib.Order.Bounds` of DeepMind's PaperLib: 4 modules, 368 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConditionalCompleteCut/DedekindCofinalCompact` | 75 | Dedekind–MacNeille Density, Cofinal/Coinitial Bounds, Funayama, and Interval Compactness |
| `DedekindMacNeilleCutUniv/NormalCutCompletion` | 115 | Dedekind–MacNeille Completions, Join/Meet Density, and Glivenko Boolean Completeness |
| `FreeseWhitmanBrunsLakser/BrunsLakserHull` | 100 | Dedekind–MacNeille Uniqueness and the Bruns–Lakser Injective Hull of Meet-Semilattices |
| `MacNeilleCanonicalCompl/DensityCanonicalExt` | 78 | Join/Meet-Density, Completions of Heyting/Orthoposets, and Canonical Extension Smoothness |

### Dedekind–MacNeille Density, Cofinal/Coinitial Bounds, Funayama, and Interval Compactness

`PaperLib.Order.Bounds.ConditionalCompleteCut.DedekindCofinalCompact` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Bounds/ConditionalCompleteCut/DedekindCofinalCompact.lean) · 75 public theorems · 14 definitions · 1,369 lines

This module establishes the Banaschewski–Bruns characterization of Dedekind–MacNeille completions via join-density and meet-density, exact cofinal supremum and coinitial infimum preservation with monotone transport and interval/lower/upper/dense preservation theorems, Funayama's (1944) distributive-lattice counterexample contrasted with Boolean MacNeille completeness via Sikorski's uniqueness theorem, and the equivalence on lattices between conditional completeness (principality of nonempty bounded Dedekind cuts), closed-interval compactness (Helly intersection property), and interval fixed-point completeness. All proofs use only standard Lean axioms.

**Main declarations**

- `Order.MedianGateCutCompare.dedekindMacNeille_joinMeetDense_char`: Banaschewski–Bruns characterization `IsSupDense (Set.range ι) ∧ IsInfDense (Set.range ι) ↔ ∃! Φ : DedekindCut P ≃o L, ∀ x, Φ (DedekindCut.principal x) = ι x`, together with preservation of all existing `IsLUB` and `IsGLB` by `DedekindCut.principalEmbedding` and dense embeddings.
- `Order.MedianGateCutCompare.cofinalSubset_preservesSup_coinitialInf`: exact cofinal supremum and coinitial infimum preservation, `IsCoinitial` dual API and monotone image transport, preservation for `IsLowerSet`, `IsUpperSet`, `OrdConnected`, and `BoundedLatticeHom.IsDenseEmbedding`, the real cofinal `IsGLB` non-preservation counterexample, Funayama's (1944) distributive lattice `funayamaLattice ⊆ Set (ℕ ⊕ ℕ ⊕ ℕ)` whose `DedekindCut` fails distributivity, and Boolean MacNeille completeness (`dedekindCutEquivNormalIdeal` and uniqueness via Sikorski).
- `Order.MedianGateCutCompare.conditionalComplete_intervalCompact_fixed`: equivalence for any `[Lattice L]` between `IsCutConditionallyComplete L`, `IsIntervalCompact L`, and `IsIntervalFixedPointComplete L` (and `ConditionallyCompleteLattice L` for `[Nonempty L]`), together with positive witnesses on `ℝ` and negative witnesses on `ℚ`.

**Literature-linked results**

- *theorem, exact match* — Banaschewski–Bruns density characterization: an order embedding into a complete lattice extends (uniquely) to an order isomorphism with the Dedekind–MacNeille completion iff its range is both join-dense and meet-dense. (2 declarations; Banaschewski & Bruns 1967)
- *theorem, exact match* — Funayama's counterexample showing the Dedekind–MacNeille completion of a distributive lattice need not be distributive, contrasted with Boolean completeness of DedekindCut B. (3 declarations; Funayama 1944)
- *theorem, close match* — Equivalence on lattices between conditional completeness, interval intersection compactness (Frink interval-topology compactness), and Tarski–Davis monotone interval fixed-point completeness, together with cofinal/coinitial bound preservation. (2 declarations; Frink 1942)

**Sources**: [Banaschewski & Bruns 1967](https://doi.org/10.1007/bf01898828), *Categorical characterization of the MacNeille completion*; [Funayama 1944](https://doi.org/10.3792/pia/1195573210), *On the completion by cuts of distributive lattices*; [Frink 1942](https://doi.org/10.1090/s0002-9947-1942-0006496-x), *Topology in Lattices*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Schröder 2003](https://doi.org/10.1007/978-1-4612-0053-6), *Ordered Sets*


### Dedekind–MacNeille Completions, Join/Meet Density, and Glivenko Boolean Completeness

`PaperLib.Order.Bounds.DedekindMacNeilleCutUniv.NormalCutCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Bounds/DedekindMacNeilleCutUniv/NormalCutCompletion.lean) · 115 public theorems · 18 definitions · 1,337 lines

Formalization of Dedekind–MacNeille cut completions `MacNeilleCut P` via the polarity `(u, ℓ)` under standard Lean axioms.

**Main declarations**

- **Polarity and `Order.MacNeilleHausdorffScattered.MacNeilleCut`**: `subset_lowerBounds_iff_subset_upperBounds`, Galois connections, `Order.dmClosure` lemmas, `MacNeilleCut P`, `SetLike`, `PartialOrder`, `CompleteLattice`, `Nontrivial`, `MacNeilleCut.closure`, and canonical `OrderIso` bridges (`macNeilleCutOrderIsoDedekindCut`, `macNeilleCutOrderIsoNormalCut`, `macNeilleCutOrderIsoAntisymmetrization`).
- **Principal embedding, density, and bound preservation**: `macNeillePreorderHom`, `macNeillePrincipal : P ↪o MacNeilleCut P`, `biSup_macNeillePrincipal`, `biInf_macNeillePrincipal`, `macNeillePrincipal_isSupDense`, `macNeillePrincipal_isInfDense`, `macNeilleEmbedding_preservesAllExistingSupsInfs`, and lattice/bound preservation lemmas.
- **Banaschewski–Bruns minimality and universal characterization**: `macNeilleLowerLift`, `macNeilleUpperLift`, `macNeilleCompletionMinimalRangeOrderIso`, `macNeilleCompletionMinimalUniversalOrderIso`, `macNeilleCompletion_minimalUniversal_orderIso`, uniqueness witness `macNeilleCompletionMinimalUniversalUnique`, and idempotence (`MacNeilleCut L ≃o L`, `MacNeilleCut (MacNeilleCut P) ≃o MacNeilleCut P`).
- **Glivenko Boolean completeness and regularization**: `instCompleteBooleanAlgebraMacNeilleCut`, `macNeillePrincipalBooleanHom`, `macNeillePrincipalHeytingHom`, `macNeilleCompletion_booleanAlgebra_glivenko_complete`, and `glivenko_regular_macNeille_bridge` via `Heyting.Regular`.
- **Concrete witnesses**: `macNeilleCut_int_bounds_nonPrincipal_witness`, `macNeilleCut_rat_orderIso_ereal_witness`, `finiteCofiniteNatSubalgebra`, and `finiteCofiniteNat_completion_witness`.

**Literature-linked results**

- *theorem, exact match* — MacNeille's completion theorems: join-density and meet-density of principal cuts, preservation of all existing suprema and infima, and complete Boolean algebra structure on the completion by cuts of any Boolean algebra. (4 declarations; MacNeille 1937)
- *theorem, exact match* — Banaschewski–Bruns minimality and uniqueness of the Dedekind–MacNeille completion among complete lattice extensions. (4 declarations; Banaschewski & Bruns 1967)

**Sources**: [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*; [Banaschewski & Bruns 1967](https://doi.org/10.1007/bf01898828), *Categorical characterization of the MacNeille completion*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Dedekind–MacNeille Uniqueness and the Bruns–Lakser Injective Hull of Meet-Semilattices

`PaperLib.Order.Bounds.FreeseWhitmanBrunsLakser.BrunsLakserHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Bounds/FreeseWhitmanBrunsLakser/BrunsLakserHull.lean) · 100 public theorems · 20 definitions · 1,336 lines

This module establishes the Banaschewski–Bruns uniqueness and minimality theorem for the Dedekind–MacNeille completion and the Bruns–Lakser theory of distributive subset joins, distributive ideals, universal frame hulls, and injective hulls in `SemilatInfCat` under standard Lean axioms:

1. **Banaschewski–Bruns Uniqueness and Minimality**: For an order embedding `e : P ↪o L` into a complete lattice `L`, `e` extends uniquely to `DedekindCut P ≃o L` iff `e` is join-dense and meet-dense, iff the lower and upper cut envelopes on `L` coincide everywhere; moreover, `DedekindCut P` is order-reflectingly minimal over `P`.
2. **Distributive Subset Joins & Distributive Ideals (`DIdeal P`)**: Lower sets closed under all distributive subset joins (`IsDistributiveSubsetJoin`) form a complete Heyting algebra (`Order.Frame (DIdeal P)`) with `U ⇨ V = {x | ∀ y ∈ U, x ⊓ y ∈ V}`, and `DIdeal.principal` preserves meets and distributive subset joins.
3. **Bruns–Lakser Universal Frame Property & Injective Hulls**: `DIdeal P` is universal among frames receiving a distributive-join-preserving `InfTopHom` from `P`. In `SemilatInfCat`, monomorphisms coincide with injective maps, an object is injective iff its `(⊓, ⊤)` structure extends to an `Order.Frame`, `DIdeal.principalInfTopHom` is an essential monomorphism, and injective hulls are unique up to isomorphism.
4. **Separating Examples**: Concrete examples on `Order.AboveTwoChain`, `Order.NonDistribSixElem`, `Bool`, and `Fin 3` separate `DIdeal` from `DedekindCut`.

**Public declarations** (extracted from source; the module docstring lists none)

`IsJoinDense`, `isJoinDense_def`, `isJoinDense_iff`, `IsMeetDense`, `isMeetDense_def`, `isMeetDense_iff`, `isJoinDense_iff_eq_biSup`, `isJoinDense_iff_le_of_forall_le`, `isMeetDense_iff_eq_biInf`, `isMeetDense_iff_le_of_forall_le`, `IsJoinDense.comp_orderIso`, `IsMeetDense.comp_orderIso`, `principalCutEmbedding`, `principalCutEmbedding_def`, `principalCutEmbedding_apply`, `isJoinDense_principalCutEmbedding`, `isMeetDense_principalCutEmbedding`, `dmLowerMap`, `dmLowerMap_def`, `dmLowerMap_apply`, `dmUpperMap`, `dmUpperMap_def`, `dmUpperMap_apply`, `dmLowerMap_le_dmUpperMap`, `dmLowerMap_mono`, `dmUpperMap_mono`, `dmLowerMap_principal`, `dmUpperMap_principal`, `dmLowerMap_le_iff`, `dmUpperMap_le_iff`, `dmOrderIsoOfJoinMeetDense`, `dmOrderIsoOfJoinMeetDense_apply`, `dmOrderIsoOfJoinMeetDense_principal`, `dmLowerMap_eq_dmUpperMap_of_isJoinDense`, `dmLowerMap_eq_dmUpperMap_of_isJoinDense_isMeetDense`, `dedekindCut_orderIso_unique`, `exists_orderIso_dedekindCut_iff_isJoinDense_isMeetDense`, `existsUnique_orderIso_dedekindCut_iff_isJoinDense_isMeetDense`, `macNeilleCompletion_reflects_order`, `macNeilleOrderEmbeddingOfPrincipal` …

**Literature-linked results**

- *theorem, exact match* — Banaschewski–Bruns characterization of the Dedekind–MacNeille completion via join/meet density, coincidence of lower and upper cut envelopes, and order-reflecting minimality. (2 declarations; Banaschewski & Bruns 1967)
- *theorem, exact match* — Bruns–Lakser theorem: injective objects in meet-semilattices are precisely frames (complete Heyting algebras), and the frame DIdeal(P) of distributive ideals is the unique injective hull (essential extension) of P. (5 declarations; Bruns & Lakser 1970)

**Sources**: [Banaschewski & Bruns 1967](https://doi.org/10.1007/bf01898828), *Categorical characterization of the MacNeille completion*; [Bruns & Lakser 1970](https://doi.org/10.4153/cmb-1970-023-6), *Injective Hulls of Semilattices*; Johnstone 1982, *Stone Spaces*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Join/Meet-Density, Completions of Heyting/Orthoposets, and Canonical Extension Smoothness

`PaperLib.Order.Bounds.MacNeilleCanonicalCompl.DensityCanonicalExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Bounds/MacNeilleCanonicalCompl/DensityCanonicalExt.lean) · 78 public theorems · 27 definitions · 1,335 lines

Developed under standard Lean axioms: (1) Banaschewski–Schmidt uniqueness, `dedekindCut_principal_isLUB`, `dedekindCut_principal_isGLB`, and `DedekindCut L ≃o L`; (2) scoped `dedekindCutFrame`, Glivenko equivalence, `FunayamaSublattice`, and orthoposets; (3) Gehrke–Jónsson uniqueness, `CanonicalExt L ≃o CanonicalExtension L`, `(σ, π)`-smoothness, and a non-smooth monotone counterexample.

**Main declarations**

- **Banaschewski–Schmidt density**: `Order.PreorderRollerMacNeille.dedekindCutOrderIsoDedekindMacNeilleCut`, `dedekindCut_principal_isSupDense`, `dedekindCut_principal_isInfDense`, `dedekindCut_principal_isLUB`, `dedekindCut_principal_isGLB`, `macNeilleCompletion_uniqueJoinMeetDense_iso`, `dedekindCutOrderIsoSelf`.
- **Heyting, Funayama & orthoposets**: `dedekindCutHImp`, `dedekindCutFrame`, `dedekindCutRegularOrderIso`, `dedekindCutCompleteBooleanAlgebra`, `FunayamaSublattice`, `funayama_dedekindCut_not_distribLattice`, `dedekindCutOrthoCompl`, `dedekindCutOrtholattice`, `macNeilleCompletion_booleanIff_atomicOrOrthocomp`.
- **Canonical extension uniqueness & smoothness**: `jonssonTarski_canonicalExt_compactDenseUnique`, `canonicalExtOrderIsoCanonicalExtension`, `canonSigmaExt`, `canonPiExt`, `canonSigmaExt_eq_canonPiExt_of_supBotHom`, `canonSigmaExt_eq_canonPiExt_of_infTopHom`, `canonExtCompleteLatticeHom`, `RatUnitInterval`, `exists_nonSmooth_monotone_canonicalExt`.

**Literature-linked results**

- *theorem, exact match* — Schmidt–Banaschewski characterization of the Dedekind–MacNeille completion up to unique commuting isomorphism by simultaneous join-density and meet-density. (3 declarations; Schmidt 1956)
- *theorem, exact match* — Non-distributivity of the Dedekind–MacNeille completion of Funayama's distributive lattice. (1 declaration; Funayama 1944)
- *theorem, exact match* — Uniqueness of canonical extensions by compactness and density, inequality f^σ &lt;= f^π for monotone maps, smoothness (f^σ = f^π) for finite-join-preserving and finite-meet-preserving maps, and existence of non-smooth monotone maps. (5 declarations; Gehrke & Jónsson 2004)
- *theorem, close match* — Comparison of MacNeille completions and canonical extensions on Heyting, Boolean, atomic, and orthocomplemented structures. (1 declaration; Gehrke, Harding & Venema 2005)

**Sources**: [Schmidt 1956](https://doi.org/10.1007/bf01900297), *Zur Kennzeichnung der Dedekind-MacNeilleschen HÜlle einer geordneten HÜlle*; [Funayama 1944](https://doi.org/10.3792/pia/1195573210), *On the completion by cuts of distributive lattices*; [MacNeille 1937](https://doi.org/10.1090/s0002-9947-1937-1501929-x), *Partially Ordered Sets*; [Gehrke & Jónsson 2004](https://doi.org/10.7146/math.scand.a-14428), *Bounded distributive lattice expansions*; [Gehrke, Harding & Venema 2005](https://doi.org/10.1090/s0002-9947-05-03816-x), *MacNeille completions and canonical extensions*; [Esakia 2019](https://doi.org/10.1007/978-3-030-12096-2), *Heyting Algebras*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


