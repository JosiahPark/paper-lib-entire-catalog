# Flagged Weyl

Area `PaperLib.Combinatorics.FlaggedWeyl` of DeepMind's PaperLib: 4 modules, 242 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Diagram` | 87 | Grid Diagrams, Gale Order, Lower Schubert Matroids, and Bounding Polynomials |
| `Module` | 61 | Flagged Weyl Modules, Torus Trace Characters, and Attainment Criteria |
| `SkylineBounds` | 57 | Un-Truncated Skyline Bounding Polynomials, Row Swaps, and Padding Stability |
| `UpperTriangularMinor` | 37 | Generic Upper-Triangular Minors, Laplace Dependence, and Disjoint-Column Independence |

### Grid Diagrams, Gale Order, Lower Schubert Matroids, and Bounding Polynomials

`PaperLib.Combinatorics.FlaggedWeyl.Diagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlaggedWeyl/Diagram.lean) · 87 public theorems · 16 definitions · 901 lines

Combinatorial and algebraic infrastructure for $n \times n$ grid diagrams, componentwise Gale order, lower Schubert matroids, Rothe and skyline diagrams, and the diagram bounding polynomials $\mathrm{Min}_D$ and $\mathrm{Max}_D$.

**Main declarations**

- **Gale order (`Finset`)**: `Finset.galeLe_iff_card_filter_le_mem`, `Finset.instDecidableRelGaleLe`, `Finset.galeLe_empty_iff`, `Finset.empty_galeLe_iff`, `Finset.galeLe_singleton_iff`, `Finset.galeLe_image_rev_iff`, `Finset.subset_of_isLowerSet_of_galeLe`, `Finset.eq_of_isLowerSet_of_galeLe`, `Finset.galeLe_sdiff_of_isLowerSet_of_galeLe`, `Finset.galeLe_sdiff_iff_of_subset`.
- **Lower Schubert matroids (`Matroid`)**: `Matroid.lowerSchubert_exchangeProperty`, `Matroid.lowerSchubertMatroid`, `Matroid.lowerSchubertMatroid_ground`, `Matroid.lowerSchubertMatroid_isBase_coe_iff`, `Matroid.lowerSchubertMatroid_isBase_self`, `Matroid.lowerSchubertMatroid_rank`, `Matroid.basisGenPoly_lowerSchubertMatroid`.
- **Initial prefix and reduced column (`FlaggedWeyl`)**: `FlaggedWeyl.initialPrefixFinset`, `FlaggedWeyl.reducedColumn`, `FlaggedWeyl.reducedColumn_eq_sdiff_initialPrefixFinset`, `FlaggedWeyl.disjoint_initialPrefixFinset_reducedColumn`, `FlaggedWeyl.initialPrefixFinset_union_reducedColumn`, `FlaggedWeyl.isLowerSet_initialPrefixFinset`, `FlaggedWeyl.lt_of_mem_initialPrefixFinset_of_mem_reducedColumn`, `FlaggedWeyl.exists_notMem_and_forall_lt_mem_of_mem_reducedColumn`, `FlaggedWeyl.initialPrefixFinset_subset_of_galeLe`, `FlaggedWeyl.galeLe_sdiff_initialPrefixFinset_iff`, `FlaggedWeyl.galeLe_iff_subset_and_galeLe_reducedColumn`.
- **Diagrams (`FlaggedWeyl`)**: `FlaggedWeyl.GridDiagram`, `FlaggedWeyl.GridDiagram.Le`, `FlaggedWeyl.galeSubdiagrams`, `FlaggedWeyl.gridDiagram_le_iff_forall_isBase_lowerSchubertMatroid`, `FlaggedWeyl.rotheDiagram`, `FlaggedWeyl.mem_rotheDiagram_iff_not_hook`, `FlaggedWeyl.rotheDiagram_revPerm_apply`, `FlaggedWeyl.galeSubdiagrams_rotheDiagram_revPerm`, `FlaggedWeyl.skylineGrid`, `FlaggedWeyl.skylineGrid_anti`, `FlaggedWeyl.mem_skylineGrid_iff_mem_keySkylineDiagram`, `FlaggedWeyl.skylineGridSize`, `FlaggedWeyl.padComposition`, `FlaggedWeyl.fullSkylineGrid`, `FlaggedWeyl.galeSubdiagrams_skylineGrid_of_antitone`, `FlaggedWeyl.galeSubdiagrams_fullSkylineGrid_of_antitone`.
- **Monomials, coefficient order, and bounding polynomials**: `FlaggedWeyl.diagramRowWeight`, `FlaggedWeyl.diagramMonomial`, `FlaggedWeyl.diagramMonomial_eq_monomial_diagramRowWeight`, `MvPolynomial.CoeffLe`, `FlaggedWeyl.minPoly`, `FlaggedWeyl.maxPoly`, `FlaggedWeyl.coeff_minPoly`, `FlaggedWeyl.coeff_maxPoly`, `FlaggedWeyl.minPoly_coeffLe_maxPoly`, `FlaggedWeyl.maxPoly_isHomogeneous`, `FlaggedWeyl.maxPoly_eq_prod_columnSum`, `FlaggedWeyl.map_maxPoly_eq_prod_basisGenPoly`, `FlaggedWeyl.maxPoly_eq_prod_basisGenPoly`.

**Literature-linked results**

- *theorem, close match* — Proves Gale-order matroid exchange properties, order-reversal duality, northwest/percentage-avoiding properties of Rothe and skyline diagrams, and coefficient characterizations of minPoly and maxPoly. (87 declarations; Magyar 1998; Reiner & Shimozono 1998; Fulton 1992)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Magyar 1998](https://doi.org/10.1007/s000140050071), *Schubert polynomials and Bott-Samelson varieties*; [Reiner & Shimozono 1998](https://doi.org/10.1006/jcta.1997.2841), *Percentage-Avoiding, Northwest Shapes and Peelable Tableaux*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*


### Flagged Weyl Modules, Torus Trace Characters, and Attainment Criteria

`PaperLib.Combinatorics.FlaggedWeyl.Module` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlaggedWeyl/Module.lean) · 61 public theorems · 11 definitions · 898 lines

Flagged Weyl module $\mathcal{M}_D$ of an $n \times n$ grid diagram $D$ over a field $K$, its torus weight-space decomposition, genuine `LinearMap.trace` character and dual character, dual-character polynomial, bounding inequalities, attainment criteria, and specializations.

**Main declarations**

- **Row-weight grading & torus action**: `FlaggedWeyl.monomialRowWeight`, `FlaggedWeyl.torusRowScale`, `FlaggedWeyl.monomialRowWeight_eq_of_mem_support_upperTriangularMinorDet`, `FlaggedWeyl.monomialRowWeight_eq_of_mem_support_diagramMinorProd`, `FlaggedWeyl.finsuppProd_diagramRowWeight`, `FlaggedWeyl.torusRowScale_upperTriangularMinorDet`, `FlaggedWeyl.torusRowScale_diagramMinorProd`, `FlaggedWeyl.torusRowScale_diagramMinorProd_eq_finsuppProd`, `FlaggedWeyl.torusRowScale_inv_upperTriangularMinorDet`, `FlaggedWeyl.torusRowScale_inv_diagramMinorProd`.
- **Flagged Weyl module & weight spaces**: `FlaggedWeyl.flaggedWeylModule`, `FlaggedWeyl.instModuleFiniteFlaggedWeylModule`, `FlaggedWeyl.flaggedWeylWeightSpace`, `FlaggedWeyl.instModuleFiniteFlaggedWeylWeightSpace`, `FlaggedWeyl.flaggedWeylWeightSpace_le_flaggedWeylModule`, `FlaggedWeyl.weightFilterLinearMap`, `FlaggedWeyl.weightFilterLinearMap_diagramMinorProd`, `FlaggedWeyl.iSupIndep_flaggedWeylWeightSpace`, `FlaggedWeyl.biSup_flaggedWeylWeightSpace_eq_flaggedWeylModule`, `FlaggedWeyl.flaggedWeylModuleEquivPi`, `FlaggedWeyl.finrank_flaggedWeylModule_eq_sum`.
- **Torus endomorphisms, trace characters & dual-character bounds**: `FlaggedWeyl.flaggedWeylWeightTorusEndo`, `FlaggedWeyl.flaggedWeylTorusEndo`, `FlaggedWeyl.flaggedWeylCharTrace`, `FlaggedWeyl.flaggedWeylDualCharTrace`, `FlaggedWeyl.flaggedWeylDualChar`, `FlaggedWeyl.coeff_flaggedWeylDualChar`, `FlaggedWeyl.mem_support_flaggedWeylDualChar_iff`, `FlaggedWeyl.flaggedWeylDualCharTrace_eq_aeval_flaggedWeylDualChar`, `FlaggedWeyl.flaggedWeylCharTrace_eq_aeval_inv_flaggedWeylDualChar`, `FlaggedWeyl.minPoly_coeffLe_flaggedWeylDualChar`, `FlaggedWeyl.flaggedWeylDualChar_coeffLe_maxPoly`, `FlaggedWeyl.flaggedWeylDualChar_eq_minPoly_iff`, `FlaggedWeyl.flaggedWeylDualChar_eq_minPoly_iff_forall_finrank_le_one`, `FlaggedWeyl.linearIndependent_diagramMinorProd_iff_forall_weight`, `FlaggedWeyl.flaggedWeylDualChar_eq_maxPoly_iff_forall_finrank`, `FlaggedWeyl.flaggedWeylDualChar_eq_maxPoly_iff`, `FlaggedWeyl.flaggedWeylDualChar_ne_maxPoly_of_patternConfig`, `FlaggedWeyl.flaggedWeylDualChar_eq_maxPoly_of_pairwise_disjoint_reducedColumn`, `FlaggedWeyl.flaggedWeylDualChar_rotheDiagram_revPerm`, `FlaggedWeyl.flaggedWeylDualChar_skylineGrid_of_antitone`, `FlaggedWeyl.flaggedWeylDualChar_fullSkylineGrid_of_antitone`.

**Literature-linked results**

- *theorem, exact match* — Proves direct-sum weight-space decompositions, equality of polynomial evaluation with LinearMap.trace characters, sandwiching between minPoly and maxPoly, and linear-independence attainment criteria. (61 declarations; Magyar 1998; Reiner & Shimozono 1998; Kraśkiewicz & Pragacz 2004; Fulton 1992)

**Sources**: [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Magyar 1998](https://doi.org/10.1007/s000140050071), *Schubert polynomials and Bott-Samelson varieties*; [Reiner & Shimozono 1998](https://doi.org/10.1006/jcta.1997.2841), *Percentage-Avoiding, Northwest Shapes and Peelable Tableaux*; [Kraśkiewicz & Pragacz 2004](https://doi.org/10.1016/j.ejc.2003.09.016), *Schubert functors and Schubert polynomials*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*


### Un-Truncated Skyline Bounding Polynomials, Row Swaps, and Padding Stability

`PaperLib.Combinatorics.FlaggedWeyl.SkylineBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlaggedWeyl/SkylineBounds.lean) · 57 public theorems · 7 definitions · 994 lines

Standard Lean axioms combinatorics and polynomial infrastructure connecting un-truncated composition skyline columns on `Fin n` to the square padded grid `FlaggedWeyl.fullSkylineGrid`, together with adjacent row-swap operations on `FlaggedWeyl.GridDiagram` and zero-padding stability for `KeyPolynomial.keyPolynomial`.

**Main declarations**

- **Un-truncated skyline columns & variable projection** (`FlaggedWeyl`): `FlaggedWeyl.skylineColumn`, `FlaggedWeyl.sum_card_skylineColumn`, `FlaggedWeyl.val_lt_of_mem_of_galeLe_fullSkylineGrid`, `FlaggedWeyl.projSkylinePoly`, `FlaggedWeyl.projSkylinePoly_rename_castLE`, `FlaggedWeyl.rename_castLE_projSkylinePoly_of_support`, `MvPolynomial.coeffLe_rename_iff_of_injective`.
- **Un-truncated skyline bounding polynomials on `Fin n`** (`FlaggedWeyl`): `FlaggedWeyl.skylineMinPoly`, `FlaggedWeyl.skylineMaxPoly`, `FlaggedWeyl.rename_castLE_skylineMinPoly`, `FlaggedWeyl.rename_castLE_skylineMaxPoly`, `FlaggedWeyl.skylineMinPoly_coeffLe_skylineMaxPoly`, `FlaggedWeyl.skylineMaxPoly_eq_prod_columnSum`, `FlaggedWeyl.map_skylineMaxPoly_eq_prod_basisGenPoly`, `FlaggedWeyl.skylineMaxPoly_eq_prod_basisGenPoly`, `FlaggedWeyl.skylineMaxPoly_eq_maxPoly_skylineGrid_of_le`, `FlaggedWeyl.skylineMinPoly_eq_minPoly_skylineGrid_of_le`, `FlaggedWeyl.skylineMaxPoly_isHomogeneous`, `FlaggedWeyl.isLorentzian_map_skylineMaxPoly`.
- **Adjacent row swaps & key-polynomial padding stability** (`FlaggedWeyl`): `FlaggedWeyl.swapRows`, `FlaggedWeyl.swapRows_swapRows`, `FlaggedWeyl.swapRows_skylineGrid`, `FlaggedWeyl.keyPolynomial_padComposition_eq_rename`.
- **Northwest & percentage-avoiding diagrams and Magyar orthodontia** (`FlaggedWeyl`): `FlaggedWeyl.GridDiagram.IsNorthwest`, `FlaggedWeyl.GridDiagram.IsPercentageAvoiding`, `FlaggedWeyl.GridDiagram.IsNorthwest.isPercentageAvoiding`, `FlaggedWeyl.isNorthwest_rotheDiagram`, `FlaggedWeyl.isPercentageAvoiding_rotheDiagram`, `FlaggedWeyl.isNorthwest_skylineGrid`, `FlaggedWeyl.isPercentageAvoiding_skylineGrid`, `FlaggedWeyl.isNorthwest_fullSkylineGrid`, `FlaggedWeyl.isPercentageAvoiding_fullSkylineGrid`, `FlaggedWeyl.GridDiagram.IsPercentageAvoiding.swapRows_of_strandSucc_imp_strand`, `FlaggedWeyl.GridDiagram.IsPercentageAvoiding.swapRows_of_strand_imp_strandSucc`, `FlaggedWeyl.GridDiagram.IsNorthwest.swapRows_of_strand_imp_strandSucc`, `FlaggedWeyl.GridDiagram.IsPercentageAvoiding.exists_orthodontia_step`, `FlaggedWeyl.isPercentageAvoiding_and_not_isNorthwest_witness`, `FlaggedWeyl.not_isPercentageAvoiding_finTwo_witness`.

**Literature-linked results**

- *theorem, close match* — Proves padding stability for skyline bounding polynomials and Demazure key polynomials together with preservation of percentage-avoidance under adjacent row swaps. (57 declarations; Reiner & Shimozono 1998; Magyar 1998)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Reiner & Shimozono 1998](https://doi.org/10.1006/jcta.1997.2841), *Percentage-Avoiding, Northwest Shapes and Peelable Tableaux*; [Magyar 1998](https://doi.org/10.1007/s000140050071), *Schubert polynomials and Bott-Samelson varieties*


### Generic Upper-Triangular Minors, Laplace Dependence, and Disjoint-Column Independence

`PaperLib.Combinatorics.FlaggedWeyl.UpperTriangularMinor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/FlaggedWeyl/UpperTriangularMinor.lean) · 37 public theorems · 6 definitions · 1,103 lines

Flags: 1 formalization caveat

Combinatorial and algebraic theory of column-minor products of the generic $n \times n$ upper-triangular matrix $Y = (y_{i,j})_{i \le j}$ over an arbitrary commutative ring $R$.

**Main declarations**

- **Generic matrix & minors**: `FlaggedWeyl.upperTriangularGenericMatrix`, `FlaggedWeyl.upperTriangularMinorDet`, `FlaggedWeyl.diagramMinorProd`.
- **Gale nonvanishing**: `FlaggedWeyl.diagMonomial`, `FlaggedWeyl.coeff_diagMonomial_upperTriangularMinorDet`, `FlaggedWeyl.upperTriangularMinorDet_eq_zero_of_not_galeLe`, `FlaggedWeyl.upperTriangularMinorDet_ne_zero_iff`, `FlaggedWeyl.diagramMinorProd_ne_zero_iff`.
- **Block-triangular factorizations**: `FlaggedWeyl.upperTriangularMinorDet_self`, `FlaggedWeyl.galeLe_insert_erase`, `FlaggedWeyl.upperTriangularMinorDet_erase_insert`, `FlaggedWeyl.galeLe_interval_compl`, `FlaggedWeyl.upperTriangularMinorDet_interval_compl`, `FlaggedWeyl.upperTriangularMinorDet_sdiff_of_isLowerSet`, `FlaggedWeyl.diagramMinorProd_sdiff_of_isLowerSet`.
- **Laplace linear dependence**: `FlaggedWeyl.intervalMinorTerm`, `FlaggedWeyl.alternatingSum_intervalMinorTerm_eq_zero`, `FlaggedWeyl.patternModifiedDiagram`, `FlaggedWeyl.galeLe_patternModifiedDiagram`, `FlaggedWeyl.diagramRowWeight_patternModifiedDiagram_eq`, `FlaggedWeyl.patternModifiedDiagram_injective_on_Icc`, `FlaggedWeyl.diagramMinorProd_patternModifiedDiagram`, `FlaggedWeyl.alternatingSum_diagramMinorProd_patternModifiedDiagram_eq_zero`, `FlaggedWeyl.not_linearIndependent_diagramMinorProd_of_patternConfig`.
- **Disjoint-column independence**: `FlaggedWeyl.mem_of_mem_support_upperTriangularMinorDet`, `FlaggedWeyl.sum_col_of_mem_support_upperTriangularMinorDet`, `FlaggedWeyl.sum_row_of_mem_support_upperTriangularMinorDet`, `FlaggedWeyl.column_eq_filter_of_mem_support_diagramMinorProd`, `FlaggedWeyl.disjoint_support_diagramMinorProd_of_pairwise_disjoint`, `FlaggedWeyl.linearIndependent_diagramMinorProd_of_pairwise_disjoint`, `FlaggedWeyl.linearIndependent_diagramMinorProd_of_pairwise_disjoint_sdiff`, `FlaggedWeyl.linearIndependent_diagramMinorProd_of_pairwise_disjoint_reducedColumn`.

**Literature-linked results**

- *theorem, close match* — Proves vanishing criteria via Gale order, triangular leading-monomial independence for disjoint columns, and Laplace expansion linear dependence relations for diagram minor products. (37 declarations; Kraśkiewicz & Pragacz 2004; Reiner & Shimozono 1998; Fulton 1992)

**Sources**: [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Kraśkiewicz & Pragacz 2004](https://doi.org/10.1016/j.ejc.2003.09.016), *Schubert functors and Schubert polynomials*; [Reiner & Shimozono 1998](https://doi.org/10.1006/jcta.1997.2841), *Percentage-Avoiding, Northwest Shapes and Peelable Tableaux*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*


