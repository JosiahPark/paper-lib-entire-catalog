# Donaldson Thomas

Area `PaperLib.AlgebraicGeometry.DonaldsonThomas` of DeepMind's PaperLib: 7 modules, 582 public theorems, 138 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticPartition` | 135 | Asymptotic Three-Dimensional Partitions, Diagonal Slicing, and Orbifold DT Vertices |
| `InterlacingMaya` | 62 | Young-Diagram Interlacing, Maya Edge Sequences, and Hook-Inversion Bijections |
| `MacMahon` | 61 | Multivariate Formal $q$-Pochhammer and MacMahon Series over `FormalSeriesField` |
| `PlanePartition` | 65 | Three-Dimensional Young Diagrams, Plane Partitions, Diagonal Slicing, and MacMahon's Theorem |
| `Plethystic` | 102 | Plethystic Exponentials, Plethystic Logarithms, and Macdonald--MacMahon Generating Series |
| `PolynomialReduction` | 88 | Universal Multivariable Polynomial Determination of Wall-Crossing Invariant Functionals |
| `WallCrossing` | 69 | Jacobian Algebras, Torus Lie Algebras, and Kontsevich-Soibelman Wall-Crossing |

### Asymptotic Three-Dimensional Partitions, Diagonal Slicing, and Orbifold DT Vertices

`PaperLib.AlgebraicGeometry.DonaldsonThomas.AsymptoticPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/AsymptoticPartition.lean) · 135 public theorems · 36 definitions · 1,455 lines

Combinatorial and formal generating-series theory of asymptotic $3$-dimensional partitions and orbifold Donaldson–Thomas topological vertices over `MvPowerSeries.FormalSeriesField`:

1. **Planar BCY coordinates and diagonal rays**: `YoungDiagram.memBCY` and `YoungDiagram.bcyCells` realize $\eta_{\mathrm{BCY}} = \{(a, b) \in \mathbb{N}^2 \mid a < \eta_b\}$, while `YoungDiagram.bcyDiagCount`, `YoungDiagram.sliceOrigin`, and `YoungDiagram.sliceRay` parameterize diagonal rays $i - j = m$ outside $\nu_{\mathrm{BCY}}$ with step recurrence governed by `ν.transpose.edgeSeq (-m)`.
2. **Asymptotic $3$-dimensional partitions**: `AlgebraicGeometry.Asymptotic3DPartition ξ μ ν` models lower sets in $\mathbb{N}^3$ containing `legCylinder1`, `legCylinder2`, and `legCylinder3` with finite residual set `extraCells`, equipped with `PartialOrder`, `OrderBot`, cyclic symmetry `cycleEquiv`, and unlegged order isomorphisms `equivSolidYoungDiagram` and `equivPlanePartition`.
3. **Renormalized $g$-box counts and finiteness**: `boxWeight` and `doubleTripleLegFinset` isolate cells with nonzero multiplicity $\xi_\pi(i, j, k)$, yielding `renormCount`, the decomposition `renormCount_eq_min_add_card_extra`, and finiteness of bounded-extra-volume and fixed-multidegree asymptotic partitions.
4. **Bryan–Cadman–Young diagonal slicing**: `diagSliceEquiv` bijects `AlgebraicGeometry.Asymptotic3DPartition ξ μ ν` with signed-interlacing chains `IsDiagSliceChain` controlled by `ν.transpose.edgeSeq (-m)` and stabilizing to `ξ.transpose` at $+\infty$ and `μ` at $-\infty$.
5. **Orbifold Donaldson–Thomas $G$-vertices**: `extraPartitionSeries` and `orbifoldVertex` construct $V_{\xi\mu\nu}^G$ in `FormalSeriesField G` without topological summation defaults, proving nonvanishing, renaming/cyclic covariance, and $\mathbb{Z}_n$ and $\mathbb{Z}_2 \times \mathbb{Z}_2$ specializations `dtZnVertex` and `dtZ2Z2Vertex`.

**Main declarations**

- `YoungDiagram.memBCY`, `YoungDiagram.bcyCells`, `YoungDiagram.bcyDiagCount`, `YoungDiagram.sliceOrigin`, `YoungDiagram.sliceRay`.
- `AlgebraicGeometry.Asymptotic3DPartition` (`legCylinder1`, `legCylinder2`, `legCylinder3`, `legUnion`, `isLowerSet_legUnion`, `extraCells`, `extraCells_injective`, `equivSolidYoungDiagram`, `equivPlanePartition`, `cycleEquiv`).
- `AlgebraicGeometry.Asymptotic3DPartition` (`boxWeight`, `doubleTripleLegFinset`, `extraColorFinsupp`, `renormCount`, `renormCount_eq_min_add_card_extra`, `finite_card_extraCells_le`, `finite_card_extraCells_eq`, `finite_extraColorFinsupp_eq`).
- `AlgebraicGeometry.Asymptotic3DPartition` (`colHeight`, `diagSlice`, `IsDiagSliceChain`, `diagSliceEquiv`).
- `AlgebraicGeometry.extraPartitionSeries`, `AlgebraicGeometry.orbifoldVertex`, `AlgebraicGeometry.orbifoldVertex_ne_zero`, `AlgebraicGeometry.znColoring`, `AlgebraicGeometry.dtZnVertex`, `AlgebraicGeometry.z2z2Coloring`, `AlgebraicGeometry.dtZ2Z2Vertex`, `AlgebraicGeometry.z2z2CycleEquiv`, `AlgebraicGeometry.renameFormalSeriesFieldEquiv_dtZ2Z2Vertex_cycle`.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Bryan, Cadman & Young 2011](https://doi.org/10.1016/j.aim.2011.09.008), *The orbifold topological vertex*; [Maulik, Nekrasov, Okounkov & Pandharipande 2006](https://doi.org/10.1112/s0010437x06002302), *Gromov–Witten theory and Donaldson–Thomas theory, I*; [Okounkov, Reshetikhin & Vafa 2007](https://doi.org/10.1007/0-8176-4467-9_16), *Quantum Calabi-Yau and Classical Crystals*


### Young-Diagram Interlacing, Maya Edge Sequences, and Hook-Inversion Bijections

`PaperLib.AlgebraicGeometry.DonaldsonThomas.InterlacingMaya` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/InterlacingMaya.lean) · 62 public theorems · 9 definitions · 866 lines

This module develops the equivalent characterizations of $2$-dimensional Young-diagram row and column interlacing, Maya bead sets and $\pm 1$-valued Maya edge sequences, signed interlacing relations, the charge-zero identity, and the cell-to-hook-inversion bijection underlying partition vertex operators and orbifold Donaldson–Thomas / pyramid-partition slicing:

1. **Equivalent characterizations of Young-diagram interlacing**: building on `YoungDiagram.InterlacedBy` ($\mu \succ \nu$) and `YoungDiagram.IsVerticalStrip` ($\mu \succ' \nu$), we establish the column-difference characterizations `YoungDiagram.interlacedBy_iff_sub_colLen_mem` and `YoungDiagram.interlacedBy_iff_le_and_colLen_sub_le_one`, the $0$-indexed column sharpness counterexample `YoungDiagram.not_interlacedBy_bot_ofRowLens_two_ones`, the adjacent plane-partition diagonal-slice characterization `YoungDiagram.interlacedBy_iff_exists_planePartition_diagSlice`, and the three-way equivalence `YoungDiagram.interlacedBy_tfae`.
2. **Maya bead sets, Maya edge sequences, and signed interlacing**: `YoungDiagram.mayaBeadSet` realizes $S(\nu) = \{\nu_j - j - 1 \mid j \in \mathbb{N}\}$ as `ν.shiftedBetaSet (-1)` with computable membership `YoungDiagram.decidableMemMayaBeadSet`, complement column-hole description `YoungDiagram.notMem_mayaBeadSet_iff`, $\pm 1$ edge sequence `YoungDiagram.edgeSeq` (including closed alternating evaluations on `YoungDiagram.staircase`), finite positive-bead and negative-hole sets `YoungDiagram.mayaPosBeads` and `YoungDiagram.mayaNegHoles`, and signed row and column interlacing relations `YoungDiagram.SignedInterlaced` and `YoungDiagram.SignedColInterlaced`.
3. **Charge-zero property and hook-inversion bijection**: `YoungDiagram.edgeSeq_eq_one_of_lt` and `YoungDiagram.edgeSeq_eq_neg_one_of_ge` establish asymptotic stabilization of `edgeSeq`, `YoungDiagram.card_mayaPosBeads_eq_card_mayaNegHoles` proves $|S_+(\nu)| = |S_-(\nu)|$, and `YoungDiagram.cellsEquivEdgeHookInversions` constructs the canonical equivalence between `ν.cells` and `YoungDiagram.edgeHookInversions` sending $(i, j) \in \nu$ to $(j - \nu'_j,\, \nu_i - i - 1)$ with gap equal to `(ν.hookLength (i, j) : ℤ)`.

**Main declarations**

- `YoungDiagram.interlacedBy_iff_isVerticalStrip_transpose`, `YoungDiagram.interlacedBy_iff_sub_colLen_mem`, `YoungDiagram.interlacedBy_iff_le_and_colLen_sub_le_one`, `YoungDiagram.not_interlacedBy_bot_ofRowLens_two_ones`, `YoungDiagram.interlacedBy_iff_exists_planePartition_diagSlice`, `YoungDiagram.interlacedBy_tfae`, `YoungDiagram.interlacedBy_staircase_succ`, `YoungDiagram.isVerticalStrip_staircase_succ`: equivalent characterizations of Young-diagram interlacing, plane-partition slice realization, staircase witnesses, and column-zero sharpness.
- `YoungDiagram.mayaBeadSet`, `YoungDiagram.decidableMemMayaBeadSet`, `YoungDiagram.notMem_mayaBeadSet_iff`, `YoungDiagram.mem_mayaBeadSet_transpose`, `YoungDiagram.edgeSeq`, `YoungDiagram.edgeSeq_transpose`, `YoungDiagram.mayaBeadSet_staircase`, `YoungDiagram.edgeSeq_staircase`, `YoungDiagram.edgeSeq_staircase_two_mul`, `YoungDiagram.edgeSeq_staircase_two_mul_add_one`: Maya bead sets, $\pm 1$ Maya edge sequences, transpose duality, and staircase evaluations.
- `YoungDiagram.mayaPosBeads`, `YoungDiagram.mayaNegHoles`, `YoungDiagram.SignedInterlaced`, `YoungDiagram.SignedColInterlaced`, `YoungDiagram.signedColInterlaced_iff_transpose`: positive Maya beads, negative Maya holes, and signed row/column interlacing relations.
- `YoungDiagram.edgeSeq_eq_one_of_lt`, `YoungDiagram.edgeSeq_eq_neg_one_of_ge`, `YoungDiagram.card_mayaPosBeads_eq_card_mayaNegHoles`, `YoungDiagram.edgeHookInversions`, `YoungDiagram.cellsEquivEdgeHookInversions`, `YoungDiagram.snd_sub_fst_cellsEquivEdgeHookInversions`, `YoungDiagram.card_edgeHookInversions`, `YoungDiagram.prod_edgeHookInversions`: asymptotic stabilization, charge-zero identity, and cell-to-hook-inversion equivalence.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Okounkov, Reshetikhin & Vafa 2007](https://doi.org/10.1007/0-8176-4467-9_16), *Quantum Calabi-Yau and Classical Crystals*; [Bryan, Cadman & Young 2011](https://doi.org/10.1016/j.aim.2011.09.008), *The orbifold topological vertex*


### Multivariate Formal $q$-Pochhammer and MacMahon Series over `FormalSeriesField`

`PaperLib.AlgebraicGeometry.DonaldsonThomas.MacMahon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/MacMahon.lean) · 61 public theorems · 11 definitions · 1,215 lines

Flags: 2 formalization caveats

This module develops the formal multivariate $q$-Pochhammer and MacMahon generating series in `FormalSeriesField σ := FractionRing (MvPowerSeries σ ℚ)`, avoiding topological completeness requirements by constructing infinite tail products via degreewise coefficient stabilization.

**Main declarations**

- `MvPowerSeries.FormalSeriesField`: the fraction field of multivariate formal power series `MvPowerSeries σ ℚ` over `ℚ`.
- `MvPowerSeries.IsFormalQPair`: formal convergence-pair predicate for `(a, q)` in `FormalSeriesField σ`.
- `MvPowerSeries.isFormalQPair_zero`, `MvPowerSeries.isFormalQPair_one`, `MvPowerSeries.isFormalQPair_neg`, `MvPowerSeries.isFormalQPair_mul`, `MvPowerSeries.isFormalQPair_mul_zpow`, `MvPowerSeries.isFormalQPair_algebraMap`, `MvPowerSeries.isFormalQPair_inv_of_mul_eq`, `MvPowerSeries.isFormalQPair_inv_of_dvd_q_pow`.
- `MvPowerSeries.qPochhammerTail`, `MvPowerSeries.macMahonTail`: coefficientwise-stabilizing infinite tail products in `MvPowerSeries σ ℚ`.
- `MvPowerSeries.qPochhammerInf`, `MvPowerSeries.macMahon`, `MvPowerSeries.macMahonTilde`.
- `MvPowerSeries.qPochhammerInf_eq_one_sub_mul_shift`, `MvPowerSeries.macMahon_eq_shift_inv_mul_qPochhammerInf`, `MvPowerSeries.macMahon_shift_nat`, `MvPowerSeries.macMahon_shift_int`, `MvPowerSeries.macMahonTilde_inv`, `MvPowerSeries.macMahonTilde_div_q_mul_inv`.
- `MvPowerSeries.renameFormalSeriesField`, `MvPowerSeries.renameFormalSeriesFieldEquiv`, `MvPowerSeries.doubleExpRingHom`, `MvPowerSeries.doubleExpFieldHom`.
- `MvPowerSeries.exists_qPochhammerInf_unit_witness`, `MvPowerSeries.qPochhammerInf_one_eq_zero`, `MvPowerSeries.macMahon_one_ne_zero`: positive non-vacuity and negative sharpness witnesses.

**Sources**: [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Maulik, Nekrasov, Okounkov & Pandharipande 2006](https://doi.org/10.1112/s0010437x06002302), *Gromov–Witten theory and Donaldson–Thomas theory, I*; [Okounkov, Reshetikhin & Vafa 2007](https://doi.org/10.1007/0-8176-4467-9_16), *Quantum Calabi-Yau and Classical Crystals*


### Three-Dimensional Young Diagrams, Plane Partitions, Diagonal Slicing, and MacMahon's Theorem

`PaperLib.AlgebraicGeometry.DonaldsonThomas.PlanePartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/PlanePartition.lean) · 65 public theorems · 29 definitions · 1,282 lines

Flags: 2 formalization caveats

Combinatorial and algebraic theory of torus-fixed zero-dimensional subschemes of $\mathbb{A}^3_k$, $3$-dimensional Young diagrams (`SolidYoungDiagram`), plane partitions (`PlanePartition`), bounded $a \times b \times c$ box partitions (`PlanePartition.FitsInBox`, `BoxPlanePartition`), monomial colength ideals (`SolidYoungDiagram.monomialIdeal`, `SolidYoungDiagram.quotientBasis`), Okounkov--Reshetikhin--Vafa diagonal slicing (`PlanePartition.diagSliceEquiv`), rectangular semistandard tableau bijections (`BoxPlanePartition.equivBoundedSSYT`), and MacMahon's box and infinite-product generating theorems (`PlanePartition.generatingSeries_eq_macMahonSeries`).

**Main declarations**

- `SolidYoungDiagram`, `SolidYoungDiagram.volume`, `PlanePartition`, `PlanePartition.support`, `PlanePartition.volume`, `PlanePartition.FitsInBox`, `BoxPlanePartition`.
- `SolidYoungDiagram.equivPlanePartition`, `SolidYoungDiagram.permEquiv`, `SolidYoungDiagram.monomialIdeal`, `SolidYoungDiagram.quotientBasis`, `SolidYoungDiagram.finrank_quotient_monomialIdeal`, `SolidYoungDiagram.monomialIdeal_injective`.
- `PlanePartition.diagSlice`, `PlanePartition.IsInterlacingDiagChain`, `PlanePartition.diagSliceEquiv`, `PlanePartition.volume_eq_finsum_card_diagSlice`.
- `BoxPlanePartition.equivBoundedSSYT`, `BoxPlanePartition.sum_mul_weight_equivBoundedSSYT`, `BoxPlanePartition.sum_pow_volume_mul_prod_one_sub`, `BoxPlanePartition.sum_pow_volume_mul_triple_prod_one_sub`, `BoxPlanePartition.card_mul_triple_prod_eq`.
- `PlanePartition.generatingSeries`, `PlanePartition.coeff_generatingSeries_eq_coeff_prod`, `PlanePartition.generatingSeries_eq_macMahonSeries`, `PlanePartition.hasProd_macMahon_generatingSeries`, `PlanePartition.tprod_macMahon_eq_generatingSeries`, `PlanePartition.natCard_volume_zero`, `PlanePartition.natCard_volume_one`, `PlanePartition.natCard_volume_two`, `PlanePartition.natCard_volume_three`.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Andrews 1984](https://doi.org/10.1017/cbo9780511608650), *The Theory of Partitions*; [Okounkov, Reshetikhin & Vafa 2007](https://doi.org/10.1007/0-8176-4467-9_16), *Quantum Calabi-Yau and Classical Crystals*; [Maulik, Nekrasov, Okounkov & Pandharipande 2006](https://doi.org/10.1112/s0010437x06002302), *Gromov–Witten theory and Donaldson–Thomas theory, I*


### Plethystic Exponentials, Plethystic Logarithms, and Macdonald--MacMahon Generating Series

`PaperLib.AlgebraicGeometry.DonaldsonThomas.Plethystic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/Plethystic.lean) · 102 public theorems · 17 definitions · 1,166 lines

Flags: 2 formalization caveats

This module develops Adams-twisted plethystic divisor and Möbius transforms, plethystic exponentials and logarithms on univariate formal power series over commutative $\mathbb{Q}$-algebras, their mutual inversion and exponential group isomorphism, single-monomial and infinite Euler product expansions in the coefficientwise topology, and the Macdonald symmetric-power, MacMahon plane-partition, and degree-zero Maulik--Nekrasov--Okounkov--Pandharipande partition generating series.

**Main declarations**

- `PowerSeries.plethysticDivisorTransform`, `PowerSeries.plethysticMoebiusTransform`, `PowerSeries.divisorTransform`, `PowerSeries.moebiusTransform`: $\psi$-twisted and ordinary plethystic divisor and Möbius transforms on $A\llbracket X \rrbracket$.
- `PowerSeries.plethysticExpWith`, `PowerSeries.plethysticLogWith`, `PowerSeries.plethysticExp`, `PowerSeries.plethysticLog`, `PowerSeries.plethysticExpUnitsWith`, `PowerSeries.plethysticExpUnits`: plethystic exponentials, logarithms, and unit liftings.
- `PowerSeries.plethysticDivisorLinearEquiv`, `PowerSeries.divisorLinearEquiv`, `PowerSeries.plethysticExpMulEquivWith`, `PowerSeries.plethysticExpMulEquiv`: Möbius inversion and group isomorphism between $(A\llbracket X \rrbracket_+, +)$ and $(1 + A\llbracket X \rrbracket_+, \cdot)$.
- `PowerSeries.oneSubXPowUnit`, `PowerSeries.plethysticExp_zsmul_X_pow`, `PowerSeries.hasProd_plethysticExp_euler_product`, `PowerSeries.plethysticExp_eq_tprod_euler_product`: single-monomial units and Euler products.
- `PowerSeries.macMahonSeries`, `PowerSeries.macMahonUnit`, `PowerSeries.plethysticExp_zsmul_X`, `PowerSeries.plethysticExp_mk_natCast_eq_macMahonSeries`, `PowerSeries.coeff_logOf_macMahonSeries`, `PowerSeries.rescale_neg_one_plethysticExp_zsmul_mk_natCast`: Macdonald, MacMahon, and MNOP generating series.
- `PowerSeries.exists_nontrivial_plethysticExp_ne_one`, `PowerSeries.exists_nontrivial_adamsFamily`, `PowerSeries.plethysticExp_X_ne_exp`, `PowerSeries.macMahonSeries_ne_plethysticExp_X`, `PowerSeries.rescale_neg_one_macMahonSeries_ne_self`: non-vacuity and separation witnesses over nontrivial commutative $\mathbb{Q}$-algebras.

**Sources**: [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Benvenuti, Feng, Hanany & He 2007](https://doi.org/10.1088/1126-6708/2007/11/050), *Counting BPS operators in gauge theories: quivers, syzygies and plethystics*; [Kontsevich & Soibelman 2008](https://arxiv.org/abs/0811.2435), *Stability structures, motivic Donaldson-Thomas invariants and cluster transformations*; [Joyce & Song 2011](https://doi.org/10.1090/s0065-9266-2011-00630-1), *A theory of generalized Donaldson–Thomas invariants*


### Universal Multivariable Polynomial Determination of Wall-Crossing Invariant Functionals

`PaperLib.AlgebraicGeometry.DonaldsonThomas.PolynomialReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/PolynomialReduction.lean) · 88 public theorems · 12 definitions · 930 lines

Flags: 1 formalization caveat

Across families of stability chambers, polarizations, or geometric backgrounds indexed by a state type `Ω`, Joyce--Song and Feyzbakhsh--Thomas wall-crossing formulas express higher-rank generalized Donaldson--Thomas invariants `ω ↦ I(v)(ω)` as universal multivariable polynomials evaluated at invariants `ω ↦ I(b_i)(ω)` of simpler admissible classes `b_i` (such as rank-`0`, rank-`-1`, or rank-`1` sheaf classes). Critically, both the finite tuple of admissible indices `b : Fin m → β` and the multivariable polynomial `Q : MvPolynomial (Fin m) R` are uniform across all states `ω : Ω`.

**Main declarations**

- `AlgebraicGeometry.IsPolyDeterminedBy`, `AlgebraicGeometry.isPolyDeterminedBy_def`, `AlgebraicGeometry.isPolyDeterminedBy_iff`, `AlgebraicGeometry.IsPolyDeterminedBy.exists_mvPolynomial_eval`
- `AlgebraicGeometry.polyDeterminedSubsemiring`, `AlgebraicGeometry.polyDeterminedSubring`, `AlgebraicGeometry.polyDeterminedSubalgebra`, `AlgebraicGeometry.mem_polyDeterminedSubalgebra_iff`, `AlgebraicGeometry.polyDeterminedSubalgebra_eq_adjoin`, `AlgebraicGeometry.IsPolyDeterminedBy.of_add_sum_mul_prod`
- `AlgebraicGeometry.IsPolyDeterminedBy.mono_pred`, `AlgebraicGeometry.IsPolyDeterminedBy.comp_state`, `AlgebraicGeometry.IsPolyDeterminedBy.trans`, `AlgebraicGeometry.IsPolyDeterminedBy.trans_on`
- `AlgebraicGeometry.IsPolyDeterminedBy.eq_of_forall_gen_eq`, `AlgebraicGeometry.not_isPolyDeterminedBy_of_exists_sep`, `AlgebraicGeometry.IsHomogPolyDeterminedBy`, `AlgebraicGeometry.IsHomogPolyDeterminedBy.trans`, `AlgebraicGeometry.IsHomogPolyDeterminedBy.apply_eq_zero_of_forall_gen_eq_zero`
- `AlgebraicGeometry.isPolyDeterminedBy_rank_two_to_one`, `AlgebraicGeometry.rankTowerInv`, `AlgebraicGeometry.isPolyDeterminedBy_rankTowerInv_two`, `AlgebraicGeometry.rankOneSepFamily`, `AlgebraicGeometry.not_isPolyDeterminedBy_rankOneSepFamily_two_zero`, `AlgebraicGeometry.not_isPolyDeterminedBy_eval_rank_two_zero`

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Joyce & Song 2011](https://doi.org/10.1090/s0065-9266-2011-00630-1), *A theory of generalized Donaldson–Thomas invariants*; [Kontsevich & Soibelman 2008](https://arxiv.org/abs/0811.2435), *Stability structures, motivic Donaldson-Thomas invariants and cluster transformations*; [Pandharipande & Thomas 2009](https://doi.org/10.1007/s00222-009-0203-9), *Curve counting via stable pairs in the derived category*


### Jacobian Algebras, Torus Lie Algebras, and Kontsevich-Soibelman Wall-Crossing

`PaperLib.AlgebraicGeometry.DonaldsonThomas.WallCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/DonaldsonThomas/WallCrossing.lean) · 69 public theorems · 24 definitions · 1,030 lines

Flags: 2 formalization caveats

Three-dimensional Calabi-Yau categories in local Donaldson-Thomas theory arise from Jacobian algebras of quivers with potentials, and their numerical Grothendieck groups carry alternating Euler pairings governing wall-crossing. We formalize Jacobian ideals and algebras (commutator invariance, universal property, and the three-loop Calabi-Yau isomorphism onto `MvPolynomial (Fin 3) k`), Poisson and Kontsevich-Soibelman torus brackets and quadratic refinements on `AddMonoidAlgebra R Γ`, the primitive Joyce-Song / Kontsevich-Soibelman wall-crossing formula, and the all-order pentagon automorphism identity in `MvPowerSeries (Fin 2) R ≃ₐ[R] MvPowerSeries (Fin 2) R`.

**Main declarations**

- `TauCeti.PathAlgebra.jacobianRelIdeal`, `TauCeti.PathAlgebra.JacobianAlgebra`, `TauCeti.PathAlgebra.mkJacobianAlgHom`, `TauCeti.PathAlgebra.liftJacobianAlgHom`, `TauCeti.PathAlgebra.jacobianAlgHomEquiv`, `TauCeti.PathAlgebra.jacobianAlgebraCommutatorEquiv`, `TauCeti.PathAlgebra.ThreeLoopQuiver`, `TauCeti.PathAlgebra.calabiYauCubicPotential`, `TauCeti.PathAlgebra.calabiYauThreeLoopJacobianAlgEquiv`
- `AddMonoidAlgebra.torusPoissonBracket`, `AddMonoidAlgebra.ksTorusBracket`, `AddMonoidAlgebra.isPoissonBracket_torusPoissonBracket`, `AddMonoidAlgebra.ksTorusBracket_jacobi`, `AddMonoidAlgebra.IsQuadraticRefinement`, `AddMonoidAlgebra.quadraticRefinementEquiv`, `AddMonoidAlgebra.quadraticRefinementEquiv_ksTorusBracket`, `AddMonoidAlgebra.isQuadraticRefinement_stdSymplectic`
- `AddMonoidAlgebra.primitive_wall_crossing_of_ksTorusBracket`, `AddMonoidAlgebra.primitive_wall_crossing_of_lie_hom`, `AddMonoidAlgebra.kronecker_primitive_wall_crossing`
- `MvPowerSeries.ksWallAut`, `MvPowerSeries.ksWallAut_pentagon_comp`, `MvPowerSeries.ksWallAut_pentagon_trans`, `MvPowerSeries.ksWallAut_comm_ne`

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Kontsevich & Soibelman 2008](https://arxiv.org/abs/0811.2435), *Stability structures, motivic Donaldson-Thomas invariants and cluster transformations*; [Kontsevich & Soibelman 2011](https://doi.org/10.4310/cntp.2011.v5.n2.a1), *Cohomological Hall algebra, exponential Hodge structures and motivic Donaldson–Thomas invariants*; [Derksen, Weyman & Zelevinsky 2008](https://doi.org/10.1007/s00029-008-0057-9), *Quivers with potentials and their representations I: Mutations*; [Joyce & Song 2011](https://doi.org/10.1090/s0065-9266-2011-00630-1), *A theory of generalized Donaldson–Thomas invariants*


