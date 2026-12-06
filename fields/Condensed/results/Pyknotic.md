# Pyknotic

Area `PaperLib.Condensed.Pyknotic` of DeepMind's PaperLib: 4 modules, 188 public theorems, 222 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CutoffCardinalSiteChange/CutoffKanComparison` | 36 | Pyknotic Cutoff-Cardinal Site Change and Left Kan Extension Comparison |
| `ProfiniteSiteSheaf/PyknoticSheafComparison` | 63 | Pyknotic Sheaves on `κ`-Small Profinite Sets and Extremally Disconnected Comparison |
| `StoneanProjectiveResolv/DeligneEnoughPoints` | 35 | Pyknotic Sets, Stonean Projective Generators, Conservative Points, and Universe Change |
| `UniverseChangeKanCompare/PyknoticUniverseChange` | 54 | Cutoff Change, Kan Extension Adjunctions, and Compactly Generated Comparison for Pyknotic Sets |

### Pyknotic Cutoff-Cardinal Site Change and Left Kan Extension Comparison

`PaperLib.Condensed.Pyknotic.CutoffCardinalSiteChange.CutoffKanComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/CutoffCardinalSiteChange/CutoffKanComparison.lean) · 36 public theorems · 70 definitions · 1,412 lines

Strong-limit cutoff-cardinal formalism of Barwick--Haine and Clausen--Scholze for extremally disconnected (`Stonean`) and profinite sites: site-change inclusions `ExtrDisc_κ ↪ ExtrDisc_{κ'}` (`κ ≤ κ'`), exactness and full faithfulness of left Kan extension on `κ`-condensed sets, internal-Hom compatibility, and stabilization across cutoffs. All results use standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.NuclearPyknoticSixFunc.CutoffCardinal`, `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffAleph0`, `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffBethOmega`, `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffAbove`: strong-limit cutoff cardinals.
- `PaperLib.Condensed.NuclearPyknoticSixFunc.ExtrDiscKappa`, `PaperLib.Condensed.NuclearPyknoticSixFunc.ProfiniteKappa`, `PaperLib.Condensed.NuclearPyknoticSixFunc.extrDiscCutoffIncl`, `PaperLib.Condensed.NuclearPyknoticSixFunc.profiniteCutoffIncl`: `κ`-small sites and site-change inclusions.
- `PaperLib.Condensed.NuclearPyknoticSixFunc.KappaCondensed`, `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffRestrict`, `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffLeftKan`, `PaperLib.Condensed.NuclearPyknoticSixFunc.kappaInternalHom`: `κ`-condensed objects, restriction, left Kan extension, and Gleason-cover internal Hom.

**Main results**

- `PaperLib.Condensed.NuclearPyknoticSixFunc.profiniteKappaGleasonCover_card_lt`, `PaperLib.Condensed.NuclearPyknoticSixFunc.extrDiscCutoffIncl_representablyFlat`: Gleason-cover stability and representable flatness of cutoff site-change inclusions.
- `PaperLib.Condensed.NuclearPyknoticSixFunc.kappaCondensed_leftKanExtension_fullyFaithful`: full faithfulness and finite-limit exactness of left Kan extension on `κ`-condensed sets.
- `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffRestrictKappaInternalHomIso`, `PaperLib.Condensed.NuclearPyknoticSixFunc.cutoffLeftKanKappaInternalHomEvalEquiv`, `PaperLib.Condensed.NuclearPyknoticSixFunc.filteredCutoffColimit_pyknoticStabilization`: internal-Hom compatibility and stabilization across chains of strong-limit cutoffs.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Riehl 2017, *Category theory in context*


### Pyknotic Sheaves on `κ`-Small Profinite Sets and Extremally Disconnected Comparison

`PaperLib.Condensed.Pyknotic.ProfiniteSiteSheaf.PyknoticSheafComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/ProfiniteSiteSheaf/PyknoticSheafComparison.lean) · 63 public theorems · 48 definitions · 1,168 lines

Foundational sheaf theory for `κ`-small pyknotic objects (`Profinite.{u}` and `Stonean.{u}`, cutoff universe `u`) and comparison with extensive sheaves on `Stonean.{u}` and condensed objects on `CompHaus.{u}`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.PyknoticSixFunctors.PyknoticPresheaf`, `PaperLib.Condensed.PyknoticSixFunctors.PyknoticObject`, `PaperLib.Condensed.PyknoticSixFunctors.PyknoticSet`, `PaperLib.Condensed.PyknoticSixFunctors.IsPyknoticSheaf`: `u`-small pyknotic presheaves and coherent sheaves on `Profinite.{u}`.
- `PaperLib.Condensed.PyknoticSixFunctors.yonedaCompactHausdorff`, `PaperLib.Condensed.PyknoticSixFunctors.yonedaTop`, `PaperLib.Condensed.PyknoticSixFunctors.yonedaTopCompactlyGenerated`, `PaperLib.Condensed.PyknoticSixFunctors.discreteTopToPyknoticSet`, `PaperLib.Condensed.PyknoticSixFunctors.sequentialTopToPyknoticSet`: topological Yoneda embeddings into `PyknoticSet`.
- `PaperLib.Condensed.PyknoticSixFunctors.gleasonCover`, `PaperLib.Condensed.PyknoticSixFunctors.gleasonCoverHom`, `PaperLib.Condensed.PyknoticSixFunctors.pyknoticObjectEquivExtensiveStonean`, `PaperLib.Condensed.PyknoticSixFunctors.pyknoticObjectEquivCondensed`: projective Gleason covers and site-comparison equivalences.
- `PaperLib.Condensed.PyknoticSixFunctors.pyknoticBool`, `PaperLib.Condensed.PyknoticSixFunctors.pyknoticEmptyNotSheafPresheaf`, `PaperLib.Condensed.PyknoticSixFunctors.pyknoticSeqContinuousBoolPresheaf`: non-degenerate and sharpness presheaf witnesses.

**Main results**

- `PaperLib.Condensed.PyknoticSixFunctors.pyknoticSheaf_iff_finiteCoprod_surjDescent`, `PaperLib.Condensed.PyknoticSixFunctors.isPyknoticSheaf_type_iff_explicit`: two-axiom and explicit elementwise characterizations of pyknotic sheaves.
- `PaperLib.Condensed.PyknoticSixFunctors.yonedaCompactHausdorff_isPyknoticSheaf`: Yoneda sheaf property for compact Hausdorff spaces.
- `PaperLib.Condensed.PyknoticSixFunctors.isStoneanPyknoticSheaf_iff_preservesFiniteProducts`, `PaperLib.Condensed.PyknoticSixFunctors.stoneanExtensiveSheaf_iff_preservesFiniteProducts`, `PaperLib.Condensed.PyknoticSixFunctors.stoneanCoherentSheaf_iff_extensiveSheaf`: coherent and extensive sheaf equivalences on `Stonean.{u}`.
- `PaperLib.Condensed.PyknoticSixFunctors.pyknoticSheaf_gleasonCover_equalizer`, `PaperLib.Condensed.PyknoticSixFunctors.pyknoticHom_ext_iff_stonean`: Gleason-cover equalizer descent and `Stonean` morphism extensionality.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


### Pyknotic Sets, Stonean Projective Generators, Conservative Points, and Universe Change

`PaperLib.Condensed.Pyknotic.StoneanProjectiveResolv.DeligneEnoughPoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/StoneanProjectiveResolv/DeligneEnoughPoints.lean) · 35 public theorems · 57 definitions · 1,427 lines

Foundational site- and topos-theoretic machinery for `κ`-small pyknotic sheaves over an infinite strong limit cardinal `κ : Cardinal.{u}`, established under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.QcqsLightPyknotic.KappaCompHaus`, `PaperLib.Condensed.QcqsLightPyknotic.KappaProfinite`, `PaperLib.Condensed.QcqsLightPyknotic.KappaStonean`: `κ`-small compact Hausdorff, profinite, and extremally disconnected sites.
- `PaperLib.Condensed.QcqsLightPyknotic.Pyknotic`, `PaperLib.Condensed.QcqsLightPyknotic.PykSet`: categories of `κ`-pyknotic objects and sets.
- `PaperLib.Condensed.QcqsLightPyknotic.pykCompHausYoneda`, `PaperLib.Condensed.QcqsLightPyknotic.pykStoneanYoneda`: sheafified Yoneda embeddings into `PykSet κ`.
- `PaperLib.Condensed.QcqsLightPyknotic.ClopenNbhd`, `PaperLib.Condensed.QcqsLightPyknotic.pyknoticUltrafilterPoint`, `PaperLib.Condensed.QcqsLightPyknotic.pyknoticUltrafilterPoints`: clopen-neighborhood poset and `(u + 1)`-small family of ultrafilter-germ points on `KappaCompHaus κ`.
- `PaperLib.Condensed.QcqsLightPyknotic.pyknoticExtension`, `PaperLib.Condensed.QcqsLightPyknotic.pyknoticRestriction`, `PaperLib.Condensed.QcqsLightPyknotic.pyknoticRan`: universe-change adjoint triple along `κ ≤ κ'`.

**Main results**

- `PaperLib.Condensed.QcqsLightPyknotic.extrDisc_finitarySite_projectiveGenerators`: site equivalences across compact Hausdorff, profinite, and Stonean sites, finite-product sheaf criterion, and locally weakly contractible projective generators `pykStoneanYoneda.obj S`.
- `PaperLib.Condensed.QcqsLightPyknotic.pyknoticTopos_conservativePoints_ultrafilter`: Deligne's enough-points theorem showing `pyknoticUltrafilterPoints κ` is a `(u + 1)`-small conservative family of points.
- `PaperLib.Condensed.QcqsLightPyknotic.pyknoticRestriction_preserves_finiteLimitsColim`: exactness of `pyknoticRestriction` and `pyknoticExtension`, and full faithfulness of `pyknoticRan`.
- `PaperLib.Condensed.QcqsLightPyknotic.kappaProfinite_asLimit_discrete`, `PaperLib.Condensed.QcqsLightPyknotic.kappaProfinite_of_cofilteredLimit_finite`: pro-discrete limits and `< κ`-indexed cofiltered limit representability.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


### Cutoff Change, Kan Extension Adjunctions, and Compactly Generated Comparison for Pyknotic Sets

`PaperLib.Condensed.Pyknotic.UniverseChangeKanCompare.PyknoticUniverseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/UniverseChangeKanCompare/PyknoticUniverseChange.lean) · 54 public theorems · 47 definitions · 1,383 lines

For a strong limit cardinal `κ`, this module constructs the sites `StoneanKappa κ` and `CompHausKappa κ` of `κ`-small extremally disconnected and compact Hausdorff spaces, establishes their finitary extensive, preregular, precoherent, and projectivity properties, and defines `PyknoticSet κ` as coherent sheaves on `StoneanKappa κ`. For strong limit cardinals `κ ≤ μ`, it constructs the cutoff-change adjoint triple and compares `κ`-compactly generated topological spaces across cutoffs under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.QcqsSequentialPyknotic.StoneanKappa`, `PaperLib.Condensed.QcqsSequentialPyknotic.CompHausKappa`: `κ`-small extremally disconnected and compact Hausdorff sites.
- `PaperLib.Condensed.QcqsSequentialPyknotic.PyknoticSet`: category of `κ`-pyknotic sets.
- `PaperLib.Condensed.QcqsSequentialPyknotic.pyknoticLeftKan`, `PaperLib.Condensed.QcqsSequentialPyknotic.pyknoticRestriction`, `PaperLib.Condensed.QcqsSequentialPyknotic.pyknoticRightKan`: cutoff-change Kan extension and restriction functors along `κ ≤ μ`.
- `PaperLib.Condensed.QcqsSequentialPyknotic.IsKappaCompactlyGenerated`, `PaperLib.Condensed.QcqsSequentialPyknotic.CompactlyGeneratedKappa`, `PaperLib.Condensed.QcqsSequentialPyknotic.pyknoticToTop`, `PaperLib.Condensed.QcqsSequentialPyknotic.topCatToPyknotic`: `κ`-compactly generated topological spaces and their adjunction with `PyknoticSet κ`.

**Main results**

- `PaperLib.Condensed.QcqsSequentialPyknotic.pyknoticRestrictionLeftRightKanAdjunction`: adjoint triple `pyknoticLeftKan κ μ hκμ ⊣ pyknoticRestriction κ μ hκμ ⊣ pyknoticRightKan κ μ hκμ` with fully faithful Kan extensions and finite-limit preservation of `pyknoticLeftKan`.
- `PaperLib.Condensed.QcqsSequentialPyknotic.compactlyGeneratedUniverseChangeFullyFaithful`: full faithfulness of `CompactlyGeneratedKappa κ ⥤ PyknoticSet μ`.
- `PaperLib.Condensed.QcqsSequentialPyknotic.pyknoticLeftKan_yoneda_iso_of_t2_card_lt`: Yoneda comparison isomorphism for Hausdorff spaces of cardinality `< κ`.
- `PaperLib.Condensed.QcqsSequentialPyknotic.isStrongLimit_beth_omega`, `PaperLib.Condensed.QcqsSequentialPyknotic.aleph0_lt_beth_omega`: strong-limit witnesses showing `ℵ₀ < ℶ_ ω` for concrete cutoff-change instantiations.

**Sources**: Scholze 2019, *Lectures on Condensed Mathematics*; Riehl 2017, *Category theory in context*


