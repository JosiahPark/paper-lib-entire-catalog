# Profinite

Area `PaperLib.Condensed.Profinite` of DeepMind's PaperLib: 2 modules, 96 public theorems, 26 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExtremallyDisconnGleason/ProfiniteGleasonProjectiveCoverCantorRetract` | 31 | Stone–Gleason Projective Covers, Coherent Condensed Sheaves, and Cantor Retracts |
| `GleasonCover/GleasonTestSites` | 65 | Extremally Disconnected Profinite Covers, Gleason Covers, and Condensed Test Sites |

### Stone–Gleason Projective Covers, Coherent Condensed Sheaves, and Cantor Retracts

`PaperLib.Condensed.Profinite.ExtremallyDisconnGleason.ProfiniteGleasonProjectiveCoverCantorRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Profinite/ExtremallyDisconnGleason/ProfiniteGleasonProjectiveCoverCantorRetract.lean) · 31 public theorems · 5 definitions · 782 lines

This module develops four foundational pillars connecting extremally disconnected compact Hausdorff (`Stonean`) spaces, coherent sheaves on compact Hausdorff and profinite sites, retracts of closed subsets of Cantor space, and sequential finite-quotient presentations of light profinite sets, all proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Condensed.Profinite.gleasonStonean`, `PaperLib.Condensed.Profinite.gleasonCoverCompHausHom`, `PaperLib.Condensed.Profinite.gleasonCoverProfiniteHom`: canonical irreducible Gleason projective covers of compact Hausdorff and profinite spaces built from the Stone spectrum of regular open sets.
- `PaperLib.Condensed.Profinite.gleasonCompHausProjectivePresentation`, `PaperLib.Condensed.Profinite.gleasonProfiniteProjectivePresentation`: canonical projective presentations in `CompHaus` and `Profinite`.

**Main results**

- `PaperLib.Condensed.Profinite.gleasonCover_iso_of_irreducible_stonean`, `PaperLib.Condensed.Profinite.gleasonCover_hom_unique_of_irreducible`: uniqueness and rigidity of minimal irreducible projective covers.
- `PaperLib.Condensed.Profinite.compHaus_extremallyDisconnected_iff_gleasonCover_isIso`, `PaperLib.Condensed.Profinite.profinite_extremallyDisconnected_iff_gleasonCover_isIso`, `PaperLib.Condensed.Profinite.profinite_extremallyDisconnected_iff_clopens_complete`: characterizations of extremally disconnected spaces via Gleason covers and Stone duality.
- `PaperLib.Condensed.Profinite.extremallyDisconnected_iff_clopens_surjective_regularOpen` (regular-open surjectivity criterion, with profinite specialization `profinite_extremallyDisconnected_iff_clopens_surjective_regularOpen`).
- `PaperLib.Condensed.Profinite.extremallyDisconnected_projectiveSurjection_lift`, `PaperLib.Condensed.Profinite.extremallyDisconnected_iff_forall_surjection_split`: universe-polymorphic Gleason projectivity and splitting characterization.
- `PaperLib.Condensed.Profinite.profinite_finiteCoprod_extremallyDisconnected`, `PaperLib.Condensed.Profinite.compHaus_finiteCoprod_effectiveEpiFamily_iff`, `PaperLib.Condensed.Profinite.profinite_finiteCoprod_effectiveEpiFamily_iff`: finite coproduct stability and universe-polymorphic effective epimorphic families.
- `PaperLib.Condensed.Profinite.finiteCoprodEffectiveEpi_condensedSheaf_iff`, `PaperLib.Condensed.Profinite.condensedSheaf_iff_stonean_preservesFiniteProducts`: explicit sheaf characterization for `coherentTopology CompHaus` and equivalence with finite-product-preserving presheaves on `Stonean`.
- `PaperLib.Condensed.Profinite.cantorClosedSubset_exists_retract`, `PaperLib.Condensed.Profinite.uliftCantorClosedSubset_exists_retract`, `PaperLib.Condensed.Profinite.not_extremallyDisconnected_cantorSpace`: retraction theorem for nonempty closed subsets of Cantor space and non-extremal disconnectedness of `ℕ → Bool`.
- `PaperLib.Condensed.Profinite.lightProfinite_exists_sequential_finiteQuotient`: sequential finite-quotient limit presentations of light profinite spaces.

**Sources**: [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*; Engelking 1989, *General Topology*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Séminaire de géométrie algébrique du Bois-Marie 1963–1964: Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1*


### Extremally Disconnected Profinite Covers, Gleason Covers, and Condensed Test Sites

`PaperLib.Condensed.Profinite.GleasonCover.GleasonTestSites` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Profinite/GleasonCover/GleasonTestSites.lean) · 65 public theorems · 21 definitions · 1,476 lines

This module develops the topological, Stone-duality, and site-theoretic foundations of extremally disconnected profinite (`Stonean`) test objects in condensed mathematics.

**Main declarations**

- `Condensed.ProfiniteAnalytic.IsExtremallyDisconnectedProfinite`: predicate packaging compact Hausdorff totally disconnected extremally disconnected (`Stonean`) spaces, together with homeomorphism invariance, Gleason's projectivity characterization, finite disjoint unions, Stone-Čech compactifications, and Gleason covers.
- `Condensed.ProfiniteAnalytic.FiniteClopenDecomposition`: clopen partitions of profinite and Stonean spaces, Stone-duality correspondence with locally constant maps, categorical coproduct decompositions in `Profinite` and `Stonean`, and order-completeness of the dual clopen Boolean algebra on extremally disconnected profinite spaces.
- `Condensed.ProfiniteAnalytic.projectiveLift_continuousSurjection`: projective lifting along continuous surjections between compact Hausdorff spaces and splitting of continuous surjections onto extremally disconnected profinite spaces.
- Stone-Čech presentation (`isExtremallyDisconnectedProfinite_retract_stoneCech_iff`, `minimal_stoneCech_subspace_homeomorph_gleasonCover`, `gleasonCoverHomeomorphOverOfIsIrreducibleMap`): Stone-Čech retracts, universal homeomorphism of minimal closed surjective subsets of `Ultrafilter X` to `GleasonCover X`, and rigidity.
- `Condensed.ProfiniteAnalytic.finiteDisjointUnion_sheafCondition_iff`, `Condensed.ProfiniteAnalytic.extensiveSheafStonean_iff_preservesFiniteProducts`, `Condensed.ProfiniteAnalytic.coherentSheafStonean_iff_extensiveSheaf`, `Condensed.ProfiniteAnalytic.coherentSheafStonean_iff_preservesFiniteProducts`: Clausen–Scholze simplification equating coherent sheaves, extensive sheaves, finite-product-preserving presheaves, and presheaves converting finite disjoint unions into finite products on `Stonean`.
- `Condensed.ProfiniteAnalytic.profinite_cech_exact`, `profinite_cech_splitting`: profinite Čech exactness and Nöbeling/PID contracting homotopy on `LocallyConstant _ ℤ`.

**Sources**: [Gleason 1958](https://doi.org/10.1215/ijm/1255454110), *Projective topological spaces*; Scholze 2019, *Lectures on Condensed Mathematics*; [Bezhanishvili 2010](https://doi.org/10.1016/j.topol.2010.01.007), *Stone duality and Gleason covers through de Vries duality*


