# Stanley Depth

Area `PaperLib.RingTheory.StanleyDepth` of DeepMind's PaperLib: 15 modules, 423 public theorems, 93 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 69 | Multigraded Modules, Stanley Decompositions, and Stanley Depth |
| `DegreeTruncation` | 6 | Degree-Layer Truncation and Matching for Squarefree Interval Partitions |
| `ExactSequence` | 9 | Short Exact Sequences, Filtrations, and Noetherian Existence of Stanley Decompositions |
| `Freeness` | 10 | Prime Quotients, Cardinality Upper Bounds, and Freeness at Maximum Stanley Depth |
| `GradedRetract` | 35 | Graded Algebra Retracts and Their Classifications |
| `HilbertDepth` | 37 | Hilbert Depth, $\mathbb{Z}$-Graded Stanley Depth, and Fundamental Bounds |
| `HilbertSeries` | 36 | Hilbert–Poincaré Series and Krull Dimension of $\mathbb{Z}$-Graded Modules |
| `IntervalPartition` | 25 | Herzog--Vlădoiu--Zheng Interval Partitions for Squarefree Monomial Subquotients |
| `MaximalIdeal` | 13 | Boolean Interval Partitions and Stanley Depth of the Homogeneous Maximal Ideal |
| `MonomialCone` | 17 | Exponent Cone Partitions and Combinatorial Stanley Depth of Monomial Subquotients |
| `PrimeFiltration` | 21 | Homogeneous Prime Filtrations and Principal Dimension Drop |
| `RationalPositivity` | 37 | Coefficient Nonnegativity and Uliczka's Rational Decomposition |
| `SquarefreePoset` | 45 | Squarefree Monomial Factors, Degree-Slice Counts, and Degree Stanley Depth Bounds |
| `Uliczka` | 22 | Hilbert–Serre Numerator and Uliczka's Positivity Theorem |
| `ZGrading` | 41 | Standard $\mathbb{Z}$-Grading and Coarsening of Multigradings |

### Multigraded Modules, Stanley Decompositions, and Stanley Depth

`PaperLib.RingTheory.StanleyDepth.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/Basic.lean) · 69 public theorems · 20 definitions · 1,028 lines

Flags: 1 formalization caveat

Foundational definitions and structural lemmas for $\mathbb{Z}^\sigma$-graded (multigraded) modules over $S = K[x_i : i \in \sigma]$, Stanley spaces $m K[Z]$, Stanley decompositions $\mathcal{D} : M = \bigoplus_{i=1}^r m_i K[Z_i]$, Stanley depth $\mathrm{sdepth}(M)$, graded depth $\mathrm{depth}(M)$, Stanley's conjecture $\mathrm{sdepth}(M) \ge \mathrm{depth}(M)$, and induced multigradings on homogeneous submodules, quotients, shifts, and binary products.

**Main declarations**

- `MvPolynomial.natToIntMultigrade`, `MvPolynomial.multigradeWeight`, `MvPolynomial.multigradedPiece`: canonical $\mathbb{Z}^\sigma$-grading on `MvPolynomial σ K`, equivalence between $\mathbb{Z}^\sigma$-homogeneous ideals and monomial ideals, and coordinate characterization of monomial prime ideals.
- `MvPolynomial.submoduleMultigradedPiece`, `MvPolynomial.quotientMultigradedPiece`, `MvPolynomial.shiftMultigradedPiece`, `MvPolynomial.prodMultigradedPiece`: induced $\mathbb{Z}^\sigma$-gradings on homogeneous submodules, quotients, shifts, and binary products.
- `MvPolynomial.stanleyEval`, `MvPolynomial.stanleySubspace`, `MvPolynomial.IsStanleyGenerator`, `MvPolynomial.IsStanleyDecomposition`, `MvPolynomial.decompStanleyDepth`, `MvPolynomial.stanleyDepth`: Stanley spaces, Stanley decompositions, and Stanley depth in `ℕ∞`.
- `MvPolynomial.mem_coordVarIdeal_univ_iff_coeff_zero`, `MvPolynomial.instIsMaximalCoordVarIdealUniv`, `MvPolynomial.isMaximal_coordVarIdeal_univ`, `MvPolynomial.mvPolyGradedDepth`, `MvPolynomial.mvPolyGradedDepth_eq_localDepth`, `MvPolynomial.SatisfiesStanleyConjecture`: maximality of the homogeneous maximal ideal `coordVarIdeal K Set.univ`, graded depth, agreement with local depth at `coordVarIdeal K Set.univ`, and Stanley's conjecture.
- `MvPolynomial.exists_isStanleyGenerator_and_not`: `[Nontrivial]` positive and negative witness over `ℚ[X₀, X₁]`.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Stanley 1982](https://doi.org/10.1007/bf01394054), *Linear diophantine equations and local cohomology*; [Duval, Goeckner, Klivans & Martin 2016](https://doi.org/10.1016/j.aim.2016.05.011), *A non-partitionable Cohen–Macaulay simplicial complex*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*


### Degree-Layer Truncation and Matching for Squarefree Interval Partitions

`PaperLib.RingTheory.StanleyDepth.DegreeTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/DegreeTruncation.lean) · 6 public theorems · 0 definitions · 564 lines

Combinatorial characterization of `(k + 1 : ℕ∞) ≤ stanleyDepth` for finite Boolean posets and squarefree monomial subquotients whose elements all have degree at least `k`: an interval partition of depth at least `k + 1` exists if and only if the degree-`k` layer admits an injective inclusion-matching into the degree-`(k + 1)` layer.

**Main declarations**

- `MvPolynomial.exists_injOn_card_succ_of_isIntervalPartition`, `MvPolynomial.isIntervalPartition_of_forall_card_ge_of_injOn`: equivalence between interval partitions of depth at least `k + 1` and injective inclusion-matchings from the degree-`k` layer to the degree-`(k + 1)` layer when all subsets in `P` have cardinality at least `k`.
- `MvPolynomial.succ_le_stanleyDepth_monomialSubquotient_iff`, `MvPolynomial.ncard_card_eq_le_succ_of_le_stanleyDepth`, `MvPolynomial.le_stanleyDepth_monomialSubquotient_of_forall_card_ge`: transfer to `stanleyDepth` of squarefree monomial subquotients `I / (I ⊓ J)` and layer-size inequality `|P_k| ≤ |P_{k + 1}|`.
- `MvPolynomial.exists_matching_and_not_finThree_rat`: concrete `[Nontrivial]` positive and negative matching witnesses on `ℚ[X₀, X₁, X₂]`.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Biró, Howard, Keller et al. 2009](https://doi.org/10.1016/j.jcta.2009.07.008), *Interval partitions and Stanley depth*


### Short Exact Sequences, Filtrations, and Noetherian Existence of Stanley Decompositions

`PaperLib.RingTheory.StanleyDepth.ExactSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/ExactSequence.lean) · 9 public theorems · 0 definitions · 799 lines

Behavior of Stanley depth along short exact sequences and ascending homogeneous filtrations of $\mathbb{Z}^\sigma$-graded $S$-modules, together with Noetherian existence of Stanley decompositions and attainment of optimal Stanley depth on finitely generated modules.

**Main declarations**

- `MvPolynomial.exists_homogeneous_lift_of_surjective`: homogeneous lifting along degree-preserving surjective linear maps.
- `MvPolynomial.IsStanleyDecomposition.of_exact`, `MvPolynomial.min_stanleyDepth_le_of_exact`, `MvPolynomial.stanleyDepth_sub_le_of_lt_right`: Stanley decompositions and Stanley depth bounds along short exact sequences `0 → U → M → N → 0`.
- `MvPolynomial.inf_quotient_stanleyDepth_le_of_filtration`: Stanley depth bound along ascending chains of homogeneous submodules.
- `MvPolynomial.exists_isStanleyDecomposition`, `MvPolynomial.exists_isStanleyDecomposition_eq_stanleyDepth`: Noetherian existence and attainment of `stanleyDepth` on finitely generated $\mathbb{Z}^\sigma$-graded modules.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Stanley 1982](https://doi.org/10.1007/bf01394054), *Linear diophantine equations and local cohomology*; [Herzog, Jahan & Yassemi 2007](https://doi.org/10.1007/s10801-007-0076-1), *Stanley decompositions and partitionable simplicial complexes*


### Prime Quotients, Cardinality Upper Bounds, and Freeness at Maximum Stanley Depth

`PaperLib.RingTheory.StanleyDepth.Freeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/Freeness.lean) · 10 public theorems · 0 definitions · 452 lines

Zero-module Stanley depth evaluation, the cardinality upper bound $\mathrm{sdepth}(M) \le |\sigma|$ for nontrivial $\mathbb{Z}^\sigma$-graded modules, the freeness criterion when $\mathrm{sdepth}(M) = |\sigma|$, homogeneous support of Stanley spaces, and exact Stanley depth evaluations on monomial prime quotients $S / P_A$, $S$, and $K$.

**Main declarations**

- `MvPolynomial.stanleyDepth_of_subsingleton`, `MvPolynomial.stanleyDepth_le_card`, `MvPolynomial.module_free_of_card_le_stanleyDepth`, `MvPolynomial.module_free_of_stanleyDepth_eq_card`: zero-module evaluation, upper bound $\mathrm{sdepth}(M) \le |\sigma|$, and freeness when $\mathrm{sdepth}(M) = |\sigma|$.
- `MvPolynomial.exists_monomial_of_decompose_stanleyEval_ne_zero`: homogeneous support of a Stanley space `m · K[Z]`.
- `MvPolynomial.isStanleyDecomposition_coordVarIdeal_quotient`, `MvPolynomial.stanleyDepth_coordVarIdeal_quotient`, `MvPolynomial.stanleyDepth_self`, `MvPolynomial.stanleyDepth_quotient_coordVarIdeal_univ`: canonical 1-piece Stanley decomposition and exact evaluations $\mathrm{sdepth}(S / P_A) = |\sigma \setminus A|$, $\mathrm{sdepth}(S) = |\sigma|$, and $\mathrm{sdepth}(K) = 0$.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Stanley 1982](https://doi.org/10.1007/bf01394054), *Linear diophantine equations and local cohomology*; [Apel 2003](https://doi.org/10.1023/a:1021912724441), *On a Conjecture of R.P. Stanley; Part I—Monomial Ideals*; [Apel 2003](https://doi.org/10.1023/a:1021916908512), *On a Conjecture of R.P. Stanley; Part II—Quotients Modulo Monomial Ideals*


### Graded Algebra Retracts and Their Classifications

`PaperLib.RingTheory.StanleyDepth.GradedRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/GradedRetract.lean) · 35 public theorems · 14 definitions · 870 lines

Genuine $G$-graded $K$-algebra retracts `GradedAlgRetract`, dedicated pullback module carrier `GradedAlgRetract.RetractModule`, quotient identification `retractModuleLinearEquivQuotient`, external section-retraction constructor `GradedAlgRetract.ofSectionRetraction`, coordinate retracts `coordGradedAlgRetract`, and full classifications of $\mathbb{Z}^\sigma$-graded and $\mathbb{Z}$-graded retracts over a field together with their graded depths and Hilbert functions.

**Main declarations**

- `MvPolynomial.GradedAlgRetract`, `MvPolynomial.GradedAlgRetract.RetractModule`, `MvPolynomial.retractModuleLinearEquivQuotient`, `MvPolynomial.GradedAlgRetract.ofSectionRetraction`, `MvPolynomial.coordGradedAlgRetract`: graded $K$-algebra retracts, pullback module carrier, quotient isomorphism, section-retraction constructor, and coordinate retracts.
- `MvPolynomial.mvPolyGradedDepth_quotient_coordVarIdeal_compl`, `MvPolynomial.mvPolyGradedDepth_coordGradedAlgRetract`: exact graded depth of coordinate prime quotients and coordinate retract modules.
- `MvPolynomial.GradedAlgRetract.endomorphism_X_eq_zero_or_self`, `MvPolynomial.GradedAlgRetract.eq_coordGradedAlgRetract`, `MvPolynomial.GradedAlgRetract.mvPolyGradedDepth_retractModule_multigradedPiece`: classification and graded depth of $\mathbb{Z}^\sigma$-graded $K$-algebra retracts.
- `MvPolynomial.GradedAlgRetract.exists_zGradedAlgEquiv_coordGradedAlgRetract`, `MvPolynomial.GradedAlgRetract.mvPolyGradedDepth_retractModule_zGradedPiece`, `MvPolynomial.GradedAlgRetract.finrank_piece_zGradedPiece`: classification, graded depth, and graded piece dimensions of $\mathbb{Z}$-graded $K$-algebra retracts.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Bruns, Krattenthaler & Uliczka 2010](https://doi.org/10.1216/jca-2010-2-3-327), *Stanley decompositions and Hilbert depth in the Koszul complex*; [Uliczka 2010](https://doi.org/10.1007/s00229-010-0341-9), *Remarks on Hilbert series of graded modules over polynomial rings*


### Hilbert Depth, $\mathbb{Z}$-Graded Stanley Depth, and Fundamental Bounds

`PaperLib.RingTheory.StanleyDepth.HilbertDepth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/HilbertDepth.lean) · 37 public theorems · 14 definitions · 798 lines

Flags: 4 formalization caveats

Hilbert decompositions `IsHilbertDecomposition`, Hilbert depth `decompHilbertDepth`, $\mathbb{Z}$-graded Hilbert depth $\mathrm{hdepth}_1$ (`zHilbertDepth`), multigraded Hilbert depth $\mathrm{hdepth}_n$ (`multigradedHilbertDepth`), retract-based $\mathbb{Z}$-graded Stanley depth $\mathrm{sdepth}_1$ (`zStanleyDepth`), the fundamental inequalities $\mathrm{sdepth}_1 \le \mathrm{hdepth}_1$, $\mathrm{sdepth}_n \le \mathrm{hdepth}_n$, and $\mathrm{hdepth}_n \le \mathrm{hdepth}_1$, exact evaluations on polynomial rings and residue fields, and concrete non-coordinate $\mathbb{Q}[X_0, X_1]$ witnesses.

**Main declarations**

- `MvPolynomial.IsHilbertDecomposition`, `MvPolynomial.IsHilbertDecomposition.finrank_eq_sum`, `MvPolynomial.decompHilbertDepth`, `MvPolynomial.decompHilbertDepth_eq_iInf`, `MvPolynomial.zHilbertDepth`, `MvPolynomial.multigradedHilbertDepth`: Hilbert decompositions, Hilbert depth $\mathrm{hdepth}_1$ and $\mathrm{hdepth}_n$, invariance, shift-invariance, and cardinality upper bound.
- `MvPolynomial.retractStanleyEval`, `MvPolynomial.retractStanleySubspace`, `MvPolynomial.IsRetractStanleyGenerator`, `MvPolynomial.IsRetractStanleyDecomposition`, `MvPolynomial.retractStanleyDepth`, `MvPolynomial.IsZStanleyGenerator`, `MvPolynomial.IsZStanleyDecomposition`, `MvPolynomial.zStanleyDepth`, `MvPolynomial.multigradedRetractStanleyDepth`: retract-based Stanley decompositions and depths.
- `MvPolynomial.zStanleyDepth_le_zHilbertDepth`, `MvPolynomial.multigradedRetractStanleyDepth_eq_stanleyDepth`, `MvPolynomial.stanleyDepth_le_multigradedHilbertDepth`, `MvPolynomial.multigradedHilbertDepth_le_zHilbertDepth_coarsen`: fundamental comparison inequalities and retract-based recovery of `stanleyDepth`.
- `MvPolynomial.zHilbertDepth_self`, `MvPolynomial.multigradedHilbertDepth_self`, `MvPolynomial.zHilbertDepth_quotient_coordVarIdeal_univ`, `MvPolynomial.multigradedHilbertDepth_quotient_coordVarIdeal_univ`, `MvPolynomial.diagonalZRetract`, `MvPolynomial.zRank_diagonalZRetract`, `MvPolynomial.mvPolyGradedDepth_diagonalZRetract`, `MvPolynomial.not_exists_multigradedRetract_eq_diagonalZRetract`: exact evaluations and concrete $\mathbb{Q}[X_0, X_1]$ witnesses.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Bruns, Krattenthaler & Uliczka 2010](https://doi.org/10.1216/jca-2010-2-3-327), *Stanley decompositions and Hilbert depth in the Koszul complex*; [Ichim & Moyano-Fernández 2013](https://doi.org/10.1002/mana.201300120), *How to compute the multigraded Hilbert depth of a module*; [Uliczka 2010](https://doi.org/10.1007/s00229-010-0341-9), *Remarks on Hilbert series of graded modules over polynomial rings*


### Hilbert–Poincaré Series and Krull Dimension of $\mathbb{Z}$-Graded Modules

`PaperLib.RingTheory.StanleyDepth.HilbertSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/HilbertSeries.lean) · 36 public theorems · 4 definitions · 654 lines

Flags: 2 formalization caveats

Piecewise finiteness and degree lower bounds for finitely generated $\mathbb{Z}$-graded modules over $S = K[x_i : i \in \sigma]$, module Krull dimension `zModuleDim`, formal power-series and Laurent Hilbert–Poincaré series, shift and exactness formulas, and closed rational evaluations.

**Main declarations**

- `MvPolynomial.IsMonomialIdeal.isHomogeneous_zGradedPiece`, `MvPolynomial.exists_zGradedPiece_eq_bot_of_lt`, `MvPolynomial.moduleFinite_zGradedPiece`, `MvPolynomial.instModuleFiniteSubmoduleZGradedPiece`, `MvPolynomial.instModuleFiniteQuotientZGradedPiece`, `MvPolynomial.instModuleFiniteShiftZGradedPiece`, `MvPolynomial.instModuleFiniteProdZGradedPiece`, `MvPolynomial.instModuleFinitePiZGradedPiece`, `MvPolynomial.GradedAlgRetract.piece_of_neg`: homogeneity, degree lower bound, and piece finiteness.
- `MvPolynomial.zModuleDim`, `MvPolynomial.zModuleDim_spec`, `MvPolynomial.zModuleDim_le_card`, `MvPolynomial.zModuleDim_self`, `MvPolynomial.zModuleDim_coordVarIdeal_univ`, `MvPolynomial.zModuleDim_quotient_coordVarIdeal_univ`: module Krull dimension over $S$.
- `MvPolynomial.zHilbertPowerSeries`, `MvPolynomial.zHilbertPoincareSeries`, `MvPolynomial.coe_zHilbertPowerSeries_eq_zHilbertPoincareSeries`, `MvPolynomial.zHilbertPoincareSeries_shiftZGradedPiece`, `MvPolynomial.zHilbertPowerSeries_shiftZGradedPiece_natCast`, `MvPolynomial.zHilbertPowerSeries_prodZGradedPiece`, `MvPolynomial.zHilbertPowerSeries_piZGradedPiece`, `MvPolynomial.zHilbertPowerSeries_eq_add_of_exact`: power/Laurent Hilbert series and exactness.
- `MvPolynomial.zHilbertPowerSeries_zGradedPiece_mul`, `MvPolynomial.zHilbertPowerSeries_retract_piece_mul`, `MvPolynomial.zHilbertPoincareSeries_of_isHilbertDecomposition`, `MvPolynomial.zHilbertPowerSeries_quotient_coordVarIdeal_univ`, `MvPolynomial.zHilbertPowerSeries_coordVarIdeal_univ_add_one`, `MvPolynomial.zHilbertPowerSeries_coordVarIdeal_univ_add_one_mul`: closed rational identities.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; Atiyah & Macdonald 1969, *Introduction to commutative algebra*; [Uliczka 2010](https://doi.org/10.1007/s00229-010-0341-9), *Remarks on Hilbert series of graded modules over polynomial rings*; [Fröberg 1985](https://doi.org/10.7146/math.scand.a-12092), *An inequality for Hilbert series of graded algebras*


### Herzog--Vlădoiu--Zheng Interval Partitions for Squarefree Monomial Subquotients

`PaperLib.RingTheory.StanleyDepth.IntervalPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/IntervalPartition.lean) · 25 public theorems · 2 definitions · 611 lines

Combinatorial characterization of Stanley decompositions and Stanley depth for squarefree monomial subquotients $J / I$ (including squarefree monomial quotients $S / I$ and squarefree monomial ideals $J \subseteq S$) in terms of Boolean interval partitions $[u_i, v_i]$ of the corresponding set of squarefree supports, following Herzog--Vlădoiu--Zheng (2009).

**Main declarations**

- `MvPolynomial.IsIntervalPartition`, `MvPolynomial.finsetExp`, `MvPolynomial.squarefreeMonomial_eq_monomial_finsetExp`: interval partitions of `P : Set (Finset σ)` and indicator exponent vectors `finsetExp w`.
- `MvPolynomial.IsSquarefreeMonomialIdeal.monomial_one_mem_iff_squarefreeMonomial_mem`: reduction of monic monomial membership in a squarefree monomial ideal to squarefree support membership.
- `MvPolynomial.memExponentCone_finsetExp_iff`: equivalence between membership in `MemExponentCone (finsetExp u) v γ` and the interval condition `u ⊆ γ.support ⊆ v` when `u ⊆ v`.
- `MvPolynomial.stanleyDepth_monomialSubquotient_eq_sSup_intervalPartition`, `MvPolynomial.stanleyDepth_quotient_eq_sSup_intervalPartition`, `MvPolynomial.stanleyDepth_ideal_eq_sSup_intervalPartition`: Herzog--Vlădoiu--Zheng interval partition characterization of `stanleyDepth` on $J / I$, $S / I$, and $J$ over arbitrary index types `σ`.
- `MvPolynomial.IsIntervalPartition.le_stanleyDepth_monomialSubquotient`, `MvPolynomial.IsIntervalPartition.le_stanleyDepth_quotient`, `MvPolynomial.IsIntervalPartition.le_stanleyDepth_ideal`, `MvPolynomial.stanleyDepth_monomialSubquotient_le_of_intervalPartition`, `MvPolynomial.stanleyDepth_quotient_le_of_intervalPartition`, `MvPolynomial.stanleyDepth_ideal_le_of_intervalPartition`: lower- and upper-bound transfer lemmas between interval partitions and `stanleyDepth`.
- `MvPolynomial.exists_isIntervalPartition_singleton`, `MvPolynomial.le_stanleyDepth_ideal_of_forall_card_le`: singleton interval partitions for finite set families and the minimum-generator-degree lower bound on `stanleyDepth` of a squarefree monomial ideal.
- `MvPolynomial.exists_isIntervalPartition_and_not`, `MvPolynomial.stanleyDepth_quotient_pathThree_eq_one`, `MvPolynomial.two_le_stanleyDepth_pathThree`: positive, negative, and `stanleyDepth` witnesses for `I = Ideal.span {squarefreeMonomial ℚ {0, 1}, squarefreeMonomial ℚ {1, 2}}` on `Fin 3`.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Herzog, Jahan & Yassemi 2007](https://doi.org/10.1007/s10801-007-0076-1), *Stanley decompositions and partitionable simplicial complexes*


### Boolean Interval Partitions and Stanley Depth of the Homogeneous Maximal Ideal

`PaperLib.RingTheory.StanleyDepth.MaximalIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/MaximalIdeal.lean) · 13 public theorems · 5 definitions · 776 lines

Biró–Howard–Keller–Trotter–Young Boolean interval partition theorem for $\mathcal{P}(\sigma) \setminus \{\emptyset\}$, transport and specialization of `MvPolynomial.IsIntervalPartition` / `MvPolynomial.finsetExp` to nonzero exponents, quadratic pigeonhole upper bound, and the exact evaluation $\mathrm{sdepth}(\mathfrak{m}) = \lceil |\sigma| / 2 \rceil$ on the homogeneous maximal ideal $\mathfrak{m} = (x_i : i \in \sigma) \subseteq K[x_i : i \in \sigma]$.

**Main declarations**

- `MvPolynomial.IsIntervalPartition.map_equiv`, `MvPolynomial.IsIntervalPartition.isExponentConePartition_ne_zero`: transport of `MvPolynomial.IsIntervalPartition` along bijections and conversion from interval partitions of nonempty subsets to exponent-cone partitions of nonzero exponents using `MvPolynomial.finsetExp`.
- `MvPolynomial.exists_isIntervalPartition_nonempty_ge_half_card`: Biró–Howard–Keller–Trotter–Young theorem constructing an `IsIntervalPartition` of `{S : Finset σ | S.Nonempty}` with `(Fintype.card σ + 1) / 2 ≤ (v i).card` for every `i`.
- `MvPolynomial.IsExponentConePartition.decompStanleyDepth_le_half_card_of_ne_zero`, `MvPolynomial.IsIntervalPartition.card_le_half_card_of_nonempty`, `MvPolynomial.stanleyDepth_coordVarIdeal_univ_le_half_card`, `MvPolynomial.stanleyDepth_coordVarIdeal_univ_eq`, `MvPolynomial.stanleyDepth_coordVarIdeal_univ_le_prod_self`: quadratic pigeonhole upper bound, optimality, exact evaluation $\mathrm{sdepth}(\mathfrak{m}) = \lceil |\sigma| / 2 \rceil$, and comparison $\mathrm{sdepth}(\mathfrak{m}) \le \mathrm{sdepth}(S \oplus \mathfrak{m})$.
- `MvPolynomial.exists_isIntervalPartition_fin_three_nonempty_and_not`, `MvPolynomial.stanleyDepth_coordVarIdeal_univ_fin_three_rat`, `MvPolynomial.stanleyDepth_coordVarIdeal_univ_fin_four_rat`, `MvPolynomial.stanleyDepth_coordVarIdeal_univ_empty_rat`: concrete `Fin 3`, `Fin 4`, and `Empty` benchmark witnesses.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Biró, Howard, Keller et al. 2009](https://doi.org/10.1016/j.jcta.2009.07.008), *Interval partitions and Stanley depth*


### Exponent Cone Partitions and Combinatorial Stanley Depth of Monomial Subquotients

`PaperLib.RingTheory.StanleyDepth.MonomialCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/MonomialCone.lean) · 17 public theorems · 3 definitions · 710 lines

Combinatorial characterization of Stanley decompositions and Stanley depth for monomial ideals $J \subseteq S$, monomial quotients $S / I$, and monomial subquotients $J / I$ in terms of partitions of exponent sets into disjoint affine variable cones $\alpha_i + \mathbb{N}^{Z_i}$.

**Main declarations**

- `MvPolynomial.MemExponentCone`, `MvPolynomial.IsExponentConePartition`: membership in an exponent cone $\alpha + \mathbb{N}^Z$ and partition of an exponent set $E \subseteq (\sigma \to_0 \mathbb{N})$ into pairwise disjoint cones.
- `MvPolynomial.stanleyDepth_monomialSubquotient_eq_sSup_conePartition`, `MvPolynomial.stanleyDepth_quotient_eq_sSup_conePartition`, `MvPolynomial.stanleyDepth_ideal_eq_sSup_conePartition`: exact equality between module-theoretic `stanleyDepth` on $J / I$, $S / I$, and $J$ and the supremum of `decompStanleyDepth` over combinatorial exponent cone partitions.
- `MvPolynomial.IsExponentConePartition.le_stanleyDepth_quotient`, `MvPolynomial.IsExponentConePartition.le_stanleyDepth_ideal`, `MvPolynomial.IsExponentConePartition.le_stanleyDepth_monomialSubquotient`, `MvPolynomial.stanleyDepth_quotient_le_of_conePartition`, `MvPolynomial.stanleyDepth_ideal_le_of_conePartition`, `MvPolynomial.stanleyDepth_monomialSubquotient_le_of_conePartition`: lower- and upper-bound transfer principles between exponent cone partitions and `stanleyDepth`.
- `MvPolynomial.exists_isExponentConePartition_and_not`: nontrivial positive and negative witness for `IsExponentConePartition` on `Fin 2 →₀ ℕ`.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Miller & Sturmfels 2005](https://doi.org/10.1007/b138602), *Combinatorial Commutative Algebra*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*; [Sturmfels 1990](https://doi.org/10.1007/bf02571229), *Gröbner bases and Stanley decompositions of determinantal rings*; [Apel 2003](https://doi.org/10.1023/a:1021912724441), *On a Conjecture of R.P. Stanley; Part I—Monomial Ideals*; [Apel 2003](https://doi.org/10.1023/a:1021916908512), *On a Conjecture of R.P. Stanley; Part II—Quotients Modulo Monomial Ideals*


### Homogeneous Prime Filtrations and Principal Dimension Drop

`PaperLib.RingTheory.StanleyDepth.PrimeFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/PrimeFiltration.lean) · 21 public theorems · 1 definitions · 635 lines

Standard $\mathbb{Z}$-graded prime-ideal and prime-filtration infrastructure over $S = K[x_i : i \in \sigma]$ (`MvPolynomial σ K`), formalizing the homogeneous prime-filtration and principal-dimension-drop steps needed for the Hilbert–Serre numerator theorem (`Uliczka.tex`, `\label{thm:hilbert-serre-numerator}`): proper `ℤ`-homogeneous ideal containment in `coordVarIdeal K Set.univ`, the graded multiplication-by-`X i` short exact sequence and principal Krull-dimension drop on homogeneous prime quotients, maximal `ℤ`-homogeneous prime annihilators, and `ℤ`-homogeneous prime filtrations of finitely generated `ℤ`-graded modules.

**Main declarations**

- `MvPolynomial.isHomogeneous_zGradedPiece_coordVarIdeal`, `MvPolynomial.le_coordVarIdeal_univ_of_isHomogeneous_ne_top`, `MvPolynomial.exists_X_notMem_of_lt_coordVarIdeal_univ`, `MvPolynomial.eq_coordVarIdeal_univ_of_isHomogeneous_isPrime_ringKrullDim_le_zero`, `MvPolynomial.exists_X_notMem_of_isHomogeneous_isPrime_one_le_ringKrullDim`.
- `MvPolynomial.mulXQuotientMap`, `MvPolynomial.mulXQuotientMap_injective`, `MvPolynomial.mulXQuotientMap_mem_quotientZGradedPiece_iff`, `MvPolynomial.exact_mulXQuotientMap_factor`, `MvPolynomial.exact_mulXQuotientMap_submoduleFactor`, `MvPolynomial.ringKrullDim_quotient_sup_span_X_add_one`.
- `MvPolynomial.exists_maximal_zHomogeneous_annihilator_isPrime`, `MvPolynomial.supportDim_eq_iSup_of_filtration`, `MvPolynomial.exists_zHomogeneous_prime_filtration`, `MvPolynomial.ringKrullDim_quotient_coordVarIdeal_zero_fin_two_rat`, `MvPolynomial.exists_zHomogeneous_prime_filtration_fin_two_rat`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Coefficient Nonnegativity and Uliczka's Rational Decomposition

`PaperLib.RingTheory.StanleyDepth.RationalPositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/RationalPositivity.lean) · 37 public theorems · 1 definitions · 663 lines

Ordered-ring bridges for `Polynomial.HasNonnegCoeffs` and `PowerSeries.HasNonnegCoeffs`, `LaurentSeries.HasNonnegCoeffs`, geometric-series and partial-sum identities for $(1 - X)^{-1} = \sum_{n=0}^\infty X^n$ (`PowerSeries.mk 1`), degree upper bounds and eventual strict positivity of coefficients for $G(X) / (1 - X)^r$ when $G(1) > 0$, Uliczka's nonnegative polynomial decomposition $G(X) / (1 - X)^k = \sum_{\ell=0}^k P_\ell(X) / (1 - X)^\ell$, and concrete benchmark witnesses.

**Main declarations**

- `Polynomial.eval_one_nonneg_of_hasNonnegCoeffs`, `Polynomial.eq_zero_of_hasNonnegCoeffs_of_eval_one_le_zero`: evaluation at `1` and vanishing criterion for `Polynomial.HasNonnegCoeffs` over ordered semirings / rings.
- `PowerSeries.hasNonnegCoeffs_coe_polynomial_iff`, `PowerSeries.hasNonnegCoeffs_zero`, `PowerSeries.hasNonnegCoeffs_one`, `PowerSeries.hasNonnegCoeffs_mk_one`, `PowerSeries.hasNonnegCoeffs_mk_one_pow`, `PowerSeries.HasNonnegCoeffs.add`, `PowerSeries.HasNonnegCoeffs.mul`, `PowerSeries.HasNonnegCoeffs.pow`, `PowerSeries.HasNonnegCoeffs.sum`: compatibility and dot-notation helpers for `PowerSeries.HasNonnegCoeffs`.
- `PowerSeries.one_sub_X_mul_mk_one`, `PowerSeries.mk_one_mul_one_sub_X`, `PowerSeries.one_sub_X_pow_mul_mk_one_pow`, `PowerSeries.mk_one_pow_mul_one_sub_X_pow`, `PowerSeries.coeff_mul_mk_one`, `PowerSeries.coeff_mk_one_pow`: inverse, partial-sum, and binomial-coefficient identities for `PowerSeries.mk (1 : ℕ → ℤ)`.
- `LaurentSeries.HasNonnegCoeffs`, `LaurentSeries.hasNonnegCoeffs_def`, `LaurentSeries.hasNonnegCoeffs_iff`, `LaurentSeries.hasNonnegCoeffs_coe_powerSeries_iff`, `LaurentSeries.hasNonnegCoeffs_coe_powerSeries`, `LaurentSeries.hasNonnegCoeffs_single_one_mul_iff`, `LaurentSeries.hasNonnegCoeffs_zero`, `LaurentSeries.hasNonnegCoeffs_one`, `LaurentSeries.HasNonnegCoeffs.add`, `LaurentSeries.HasNonnegCoeffs.mul`, `LaurentSeries.HasNonnegCoeffs.pow`, `LaurentSeries.HasNonnegCoeffs.sum`, `LaurentSeries.one_sub_single_pow_mul_coe_powerSeries`: coefficient nonnegativity on `LaurentSeries R`, monomial shift invariance, and power-series coercion compatibility.
- `PowerSeries.le_of_one_sub_X_pow_mul_hasNonnegCoeffs`, `PowerSeries.coeff_coe_mul_mk_one_of_ge_natDegree`, `PowerSeries.exists_forall_ge_coeff_pos_of_eval_one_pos`, `PowerSeries.exists_forall_ge_sum_coeff_pos_of_eval_one_pos`, `PowerSeries.exists_nonneg_poly_sum_of_hasNonnegCoeffs`: pole-order upper bound, eventual strict positivity, and Uliczka's rational decomposition over $\mathbb{N}[X]$.
- `Polynomial.hasNonnegCoeffs_one_add_X_sq_and_not_one_sub_X`, `PowerSeries.hasNonnegCoeffs_trinomial_mul_mk_one_and_not_coe`, `PowerSeries.not_hasNonnegCoeffs_one_sub_two_X_add_two_X_sq_mul_mk_one`: concrete positive and negative benchmark witnesses on `Polynomial ℤ` and `PowerSeries ℤ`.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Uliczka 2010](https://doi.org/10.1007/s00229-010-0341-9), *Remarks on Hilbert series of graded modules over polynomial rings*; [Bruns, Krattenthaler & Uliczka 2010](https://doi.org/10.1216/jca-2010-2-3-327), *Stanley decompositions and Hilbert depth in the Koszul complex*; [Fröberg 1985](https://doi.org/10.7146/math.scand.a-12092), *An inequality for Hilbert series of graded algebras*


### Squarefree Monomial Factors, Degree-Slice Counts, and Degree Stanley Depth Bounds

`PaperLib.RingTheory.StanleyDepth.SquarefreePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/SquarefreePoset.lean) · 45 public theorems · 11 definitions · 688 lines

Combinatorial and graded-module theory for squarefree monomial subquotients $I / (I \cap J)$: degree-lower-bound generation (`MvPolynomial.IsGeneratedInDegreeGe`), squarefree monomial difference posets `MvPolynomial.squarefreeDiffSet`, degree-slice counts `MvPolynomial.squarefreeDiffCount` ($\rho_t(I \setminus J)$) and `MvPolynomial.squarefreeIdealCount` ($\rho_t(I)$), Herzog–Vlădoiu–Zheng interval-partition characterizations on `MvPolynomial.idealFactor I J`, and degree-based lower and upper bounds on Stanley depth over finite variable sets.

**Main declarations**

- `MvPolynomial.idealFactor`, `MvPolynomial.idealFactorMultigradedPiece`, `MvPolynomial.idealFactorDecomposition`, `MvPolynomial.nontrivial_idealFactor_iff`, `MvPolynomial.nontrivial_idealFactor_of_not_le`: canonical $\mathbb{Z}^\sigma$-graded monomial factor module $I / (I \cap J)$, its direct-sum decomposition, and its nontriviality criterion.
- `MvPolynomial.squarefreeMonomial_ne_zero`, `MvPolynomial.squarefreeMonomial_notMem_bot`, `MvPolynomial.IsSquarefreeMonomialIdeal.monomial_mem_congr_support`: nonvanishing and exponent-support invariance of squarefree monomials.
- `MvPolynomial.IsGeneratedInDegreeGe`, `MvPolynomial.IsSquarefreeMonomialIdeal.isGeneratedInDegreeGe_iff`, `MvPolynomial.isSquarefreeMonomialIdeal_and_isGeneratedInDegreeGe_iff_exists_span`: support and generator-set characterizations of ideals generated in degrees $\ge d$.
- `MvPolynomial.squarefreeDiffSet`, `MvPolynomial.squarefreeDiffFinset`, `MvPolynomial.squarefreeDiffDegFinset`, `MvPolynomial.squarefreeDiffCount`, `MvPolynomial.squarefreeIdealCount`: squarefree monomial difference poset $P_{I \setminus J}$ and degree-slice cardinalities $\rho_t(I \setminus J)$ and $\rho_t(I)$.
- `MvPolynomial.stanleyDepth_idealFactor_eq_sSup_intervalPartition`, `MvPolynomial.IsIntervalPartition.le_stanleyDepth_idealFactor`, `MvPolynomial.stanleyDepth_idealFactor_le_of_intervalPartition`: Herzog–Vlădoiu–Zheng interval partition characterization of $\mathrm{sdepth}(I / (I \cap J))$.
- `MvPolynomial.le_stanleyDepth_idealFactor_of_isGeneratedInDegreeGe`, `MvPolynomial.stanleyDepth_idealFactor_le_of_count_eq_zero`: degree-based lower and upper bounds on $\mathrm{sdepth}(I / (I \cap J))$ over finite variable sets.
- `MvPolynomial.exists_isIntervalPartition_idealFactor_and_not`, `MvPolynomial.stanleyDepth_pathIdealFactor_fin_three`: concrete positive and negative interval partition witnesses and exact Stanley depth evaluation on `Fin 3` over `ℚ`.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Herzog & Hibi 2010](https://doi.org/10.1007/978-0-85729-106-6), *Monomial Ideals*; [Herzog, Vlădoiu & Zheng 2009](https://doi.org/10.1016/j.jalgebra.2008.01.006), *How to compute the Stanley depth of a monomial ideal*


### Hilbert–Serre Numerator and Uliczka's Positivity Theorem

`PaperLib.RingTheory.StanleyDepth.Uliczka` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/Uliczka.lean) · 22 public theorems · 1 definitions · 936 lines

Flags: 1 formalization caveat

Coarsening bridges for homogeneous submodules and Stanley depth, the Hilbert–Serre numerator polynomial `hilbertSerreNumerator` and its positive evaluation at $1$, Uliczka's rational positivity theorem characterizing $\mathbb{Z}$-graded Hilbert depth via nonnegative Laurent or formal power-series coefficients of $(1 - X)^e \mathrm{HP}_M(X)$, the Krull-dimension upper bound $\mathrm{hdepth}_1(M) \le \dim M$, and the exact evaluation $\mathrm{sdepth}(\mathfrak{m}) = \mathrm{sdepth}_1(\mathfrak{m}) = \mathrm{hdepth}_n(\mathfrak{m}) = \mathrm{hdepth}_1(\mathfrak{m}) = \lceil |\sigma| / 2 \rceil$ on the homogeneous maximal ideal.

**Main declarations**

- `MvPolynomial.coarsenMultigradedPiece_submoduleMultigradedPiece`, `MvPolynomial.stanleyDepth_le_zStanleyDepth_coarsen`: coarsening compatibility on $\mathbb{Z}^\sigma$-homogeneous submodules and comparison $\mathrm{sdepth}(M) \le \mathrm{sdepth}_1(M)$.
- `MvPolynomial.hilbertSerreNumerator`, `MvPolynomial.eq_hilbertSerreNumerator_of_mul_eq`, `MvPolynomial.hilbertSerreNumerator_of_subsingleton`, `MvPolynomial.hilbertSerreNumerator_spec`, `MvPolynomial.zHilbertPowerSeries_eq_hilbertSerreNumerator_mul_mk_one_pow`, `MvPolynomial.eval_one_hilbertSerreNumerator_pos`, `MvPolynomial.exists_unique_hilbertSerreNumerator`: Hilbert–Serre numerator and $G(1) > 0$.
- `MvPolynomial.zHilbertDepth_eq_sSup_laurentSeries`, `MvPolynomial.zHilbertDepth_eq_sSup_powerSeries`, `MvPolynomial.exists_max_zHilbertDepth_of_nontrivial`, `MvPolynomial.zHilbertDepth_le_zModuleDim`: Uliczka's positivity theorem and $\mathrm{hdepth}_1 \le \dim M$.
- `MvPolynomial.zHilbertDepth_coordVarIdeal_univ_eq`, `MvPolynomial.multigradedHilbertDepth_coordVarIdeal_univ_eq`, `MvPolynomial.zStanleyDepth_coordVarIdeal_univ_eq`, `MvPolynomial.hilbertSerreNumerator_zGradedPiece`, `MvPolynomial.hilbertSerreNumerator_coordVarIdeal_univ`, `MvPolynomial.zHilbertDepth_coordVarIdeal_univ_fin_three_rat`: maximal-ideal and $\mathbb{Q}$ witnesses.

**Sources**: [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Uliczka 2010](https://doi.org/10.1007/s00229-010-0341-9), *Remarks on Hilbert series of graded modules over polynomial rings*; [Bruns, Krattenthaler & Uliczka 2010](https://doi.org/10.1216/jca-2010-2-3-327), *Stanley decompositions and Hilbert depth in the Koszul complex*


### Standard $\mathbb{Z}$-Grading and Coarsening of Multigradings

`PaperLib.RingTheory.StanleyDepth.ZGrading` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/StanleyDepth/ZGrading.lean) · 41 public theorems · 17 definitions · 617 lines

Standard total integer degree `totalIntDegree`, unit weight `zGradeWeight`, standard $\mathbb{Z}$-grading `zGradedPiece` on `MvPolynomial σ K`, coordinate basis `zGradedPieceOneBasis` of degree $1$, induced $\mathbb{Z}$-gradings (`submoduleZGradedPiece`, `quotientZGradedPiece`, `shiftZGradedPiece`, `prodZGradedPiece`, `piZGradedPiece`), and coarsening `coarsenMultigradedPiece` from $\mathbb{Z}^\sigma$-gradings to $\mathbb{Z}$-gradings.

**Main declarations**

- `MvPolynomial.totalIntDegree`, `MvPolynomial.zGradeWeight`, `MvPolynomial.zGradedPiece`, `MvPolynomial.zGradedPieceOneBasis`, `MvPolynomial.finrank_zGradedPiece_one`, `MvPolynomial.finrank_zGradedPiece_eq_natCard`: total integer degree, standard $\mathbb{Z}$-grading on `MvPolynomial σ K`, degree-$1$ coordinate basis, and dimension formulas.
- `MvPolynomial.submoduleZGradedPiece`, `MvPolynomial.quotientZGradedPiece`, `MvPolynomial.shiftZGradedPiece`, `MvPolynomial.prodZGradedPiece`, `MvPolynomial.piZGradedPiece`: induced $\mathbb{Z}$-graded pieces, graded scalar actions, and direct-sum decompositions.
- `MvPolynomial.coarsenMultigradedPiece`, `MvPolynomial.coarsenMultigradedPiece_multigradedPiece`, `MvPolynomial.coarsenMultigradedPiece_quotientMultigradedPiece`, `MvPolynomial.coarsenMultigradedPiece_prodMultigradedPiece`: coarsening from $\mathbb{Z}^\sigma$-multigradings to $\mathbb{Z}$-gradings and compatibility lemmas.

**Sources**: [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Herzog 2013](https://doi.org/10.1007/978-3-642-38742-5_1), *A Survey on Stanley Depth*; [Uliczka 2010](https://doi.org/10.1007/s00229-010-0341-9), *Remarks on Hilbert series of graded modules over polynomial rings*


