# Growth

Area `PaperLib.GroupTheory.Growth` of DeepMind's PaperLib: 27 modules, 629 public theorems, 112 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | Asymptotic Growth Equivalence, Spherical Growth Series, and Group Growth Regimes |
| `CarnotBall` | 28 | Carnot Piecewise-Ray Balls, Homogeneous Volume, and Polynomial Box Bounds |
| `CarnotBallBox` | 2 | Discrete and Continuous Ball–Box Theorems for Torsion-Free Nilpotent Groups |
| `CarnotModel` | 46 | Real Lie Group, Graded Carnot Group, Dilations, and Haar Measure |
| `CarnotReverseSandwich` | 2 | Reverse Ball Sandwich via Step-2 Block Compression |
| `CarnotSandwich` | 9 | Discrete-to-Carnot Comparison and Forward Ball Sandwich |
| `CayleyIsoperimetry` | 14 | Cayley Graphs, Discrete Coarea, and Volume-Growth Isoperimetry |
| `CompleteSeries` | 66 | Complete and Numerical Group Growth Series |
| `Exponential` | 50 | Free Subsemigroups, Free-Group Growth Series, and Exponential Growth Criteria |
| `GreenSeries` | 46 | Green Series (Cogrowth Series) of Groups with Generating Multisets |
| `HallModel` | 4 | Hall Polynomial Group Models on Malcev Coordinates |
| `LinearGrowth` | 17 | ShortLex Geodesics and Justin's Linear-Growth Torsion-Free Element Theorem |
| `LocallySubexponential` | 38 | FC Groups, Locally Subexponential Word Growth, and Amenability |
| `MalcevBasis` | 5 | Malcev Bases from the Isolator Filtration |
| `MalcevPoly` | 1 | Hall Multiplication, Inversion, and Power Polynomials on Malcev Coordinates |
| `MalcevPowerPoly` | 7 | Tail Malcev Systems and Shifted Power Polynomiality |
| `Nilpotent` | 36 | Nilpotent Word Growth, Wolf's Polynomial Growth Theorem, and Bass–Guivarc'h Archetypes |
| `NilpotentWordBound` | 10 | Polynomial Word-Ball Bounds for Nilpotent and Virtually Nilpotent Groups |
| `QuasiIsometry` | 35 | Quasi-Isometry Invariance, Finite-Index Subgroups, and Low-Degree Word Growth |
| `SphericalHigherStep` | 1 | Spherical-Growth Upper Bound for Higher-Step Torsion-Free Nilpotent Groups |
| `SphericalLower` | 5 | Spherical-Growth Lower Bounds, Finite-Torsion Reduction, and Bass–Guivarc'h Degree Matching |
| `SphericalNilpotent` | 18 | Spherical Growth of Nilpotent Groups and the Breuillard–Le Donne Estimate |
| `SphericalTwoStep` | 1 | Sharp $O(n^{d - 1})$ Spherical-Growth Upper Bound for Step-$\le 2$ Nilpotent Groups |
| `TwoStepBall` | 14 | Continuous Piecewise-Ray Balls and Discrete-Continuous Sandwich in Step-$\le 2$ Models |
| `TwoStepModel` | 20 | Symmetric 2-Step Lie Embedding for Torsion-Free Nilpotent Groups |
| `VirtualNilpotence` | 17 | Virtual Nilpotence, Virtually Free Growth Dichotomy, and Quasi-Isometric Rigidity |
| `WeightedPoly` | 49 | Weighted-Degree Multivariate Polynomials, Discrete Antiderivatives, and Graded Parts |

### Asymptotic Growth Equivalence, Spherical Growth Series, and Group Growth Regimes

`PaperLib.GroupTheory.Growth.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/Basic.lean) · 88 public theorems · 11 definitions · 1,007 lines

Flags: 1 formalization caveat

Asymptotic growth dominance (`Group.GrowthLe`) and growth equivalence (`Group.GrowthEquiv`) on `ℕ → ℕ`, combinatorial word spheres (`Group.wordSphereFinset`) and spherical word growth (`Group.sphericalGrowth`), spherical and ball ordinary formal power series in `PowerSeries ℤ` (`Group.sphericalGrowthSeries`, `Group.ballGrowthSeries`), and the three canonical growth regimes for finitely generated groups: polynomial growth (`Group.HasPolynomialGrowth`), intermediate growth (`Group.HasIntermediateGrowth`), and exponential growth (`Group.HasExponentialGrowth`).

**Main declarations**

- `Group.GrowthLe`, `Group.GrowthEquiv`, `Group.growthEquivSetoid`: asymptotic growth dominance and equivalence on `ℕ → ℕ`, algebraic closure, and polynomial/exponential archetypes.
- `Group.prodGenFinset`, `Group.growthEquiv_wordGrowth_of_closure_eq_top`, `Group.growthEquiv_wordGrowth_prodGenFinset`: generator and direct-product invariance.
- `Group.wordSphereFinset`, `Group.sphericalGrowth`, `Group.sphericalGrowthSeries`, `Group.ballGrowthSeries`, `Group.one_sub_X_mul_ballGrowthSeries`: spherical growth, geodesic submultiplicativity, finiteness criterion, and $(1 - X) B_S(X) = \Sigma_S(X)$ in `PowerSeries ℤ`.
- `Group.HasPolynomialGrowth`, `Group.HasIntermediateGrowth`, `Group.HasExponentialGrowth`, `Group.one_lt_growthRate_iff_growthEquiv_two_pow`, `Group.growth_trichotomy`: Fekete bridge, permanence properties, growth trichotomy, and `[Nontrivial]` separation witnesses.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Grigorchuk 1985](https://doi.org/10.1070/im1985v025n02abeh001281), *Degrees of growth of finitely generated groups, and the theory of invariant means*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### Carnot Piecewise-Ray Balls, Homogeneous Volume, and Polynomial Box Bounds

`PaperLib.GroupTheory.Growth.CarnotBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CarnotBall.lean) · 28 public theorems · 3 definitions · 1,034 lines

Given a `HallGroup G r` for a finitely generated torsion-free nilpotent group $G = \langle S \rangle$ of nilpotency class at most $r$, this module defines the graded Carnot piecewise-ray ball `HallGroup.carnotBall` generated by one-parameter Carnot rays, and establishes:

1. Exact dilation scaling (`HallGroup.dilate_image_carnotBall`) and $F_\sigma$ measurability (`HallGroup.measurableSet_carnotBall`).
2. Telescoping coordinate bounds (`HallGroup.evalCarnot_coord_bound`) and the homogeneous Lebesgue volume formula $V_0 R^d$ (`HallGroup.volume_carnotBall_eq`).
3. Polynomial box bounds for `mulReal`, `invReal`, `carnotMul`, `carnotInv`, and the discrete word-ball coordinate bound `HallGroup.wordBall_coord_bound`.
4. Lower-triangular coordinate peeling helpers and rescaled power-product convergence (`HallGroup.dilate_list_pow_tendsto_carnotListProd`).

**Public declarations** (extracted from source; the module docstring lists none)

`HallGroup.carnotListProd`, `HallGroup.evalCarnot`, `HallGroup.carnotBall`

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*; [Breuillard 2014](https://doi.org/10.4171/ggd/244), *Geometry of locally compact groups of polynomial growth and shape of large balls*


### Discrete and Continuous Ball–Box Theorems for Torsion-Free Nilpotent Groups

`PaperLib.GroupTheory.Growth.CarnotBallBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CarnotBallBox.lean) · 2 public theorems · 5 definitions · 964 lines

Using the graded Malcev/Hall coordinate system (`HallGroup G r`), simple commutator power words, and rescaled convergence to Carnot rays (`CarnotBall`), this module establishes both:

1. **Discrete Ball–Box theorem** (`HallGroup.exists_wordBall_of_malcevBox`): if $|x_l(g)| \le B^{w_l}$ for all $l$ ($B \ge 1$), then $g \in B_S(K B)$.
2. **Continuous Carnot Ball–Box theorem** (`HallGroup.exists_carnotBall_of_box`): if $|x_l| \le R^{w_l}$ for all $l$ ($R \ge 0$), then $x \in B_C(K R)$.

**Public declarations** (extracted from source; the module docstring lists none)

`HallGroup.exists_wordBall_of_malcevBox`, `HallGroup.exists_carnotBall_of_box`

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*; [Breuillard 2014](https://doi.org/10.4171/ggd/244), *Geometry of locally compact groups of polynomial growth and shape of large balls*


### Real Lie Group, Graded Carnot Group, Dilations, and Haar Measure

`PaperLib.GroupTheory.Growth.CarnotModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CarnotModel.lean) · 46 public theorems · 8 definitions · 1,425 lines

Given a `HallGroup G r`, this module constructs the real polynomial Lie group law (`mulReal`, `invReal`), the graded Carnot group law (`carnotMul`, `carnotInv`), exact group dilations (`dilate`), one-parameter Carnot rays (`carnotRay`), and proves:

1. Exact group axioms for `carnotMul` and `carnotInv` (via `topWeightedPart_bind₁`).
2. Exact homogeneity under `dilate`, exact 1-parameter subgroup law for `carnotRay g`, and agreement of `polyMul` and `carnotPoly` on all coordinates of weight at most $2$.
3. Preservation of Lebesgue measure under left Carnot translation (`volume_carnotMul_image`) and exact dilation volume scaling (`volume_dilate_image`).
4. Convergence of rescaled multiplication and rescaled discrete powers to `carnotMul` and `carnotRay` as $n \to \infty$.

**Public declarations** (extracted from source; the module docstring lists none)

`HallGroup.coordReal`, `HallGroup.mulReal`, `HallGroup.invReal`, `HallGroup.carnotMul`, `HallGroup.carnotInv`, `HallGroup.dilate`, `HallGroup.carnotRay`, `HallGroup.rescaledMul`

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Breuillard 2014](https://doi.org/10.4171/ggd/244), *Geometry of locally compact groups of polynomial growth and shape of large balls*; [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*


### Reverse Ball Sandwich via Step-2 Block Compression

`PaperLib.GroupTheory.Growth.CarnotReverseSandwich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CarnotReverseSandwich.lean) · 2 public theorems · 3 definitions · 1,487 lines

This module proves the Breuillard–Le Donne reverse ball sandwich for torsion-free nilpotent groups of arbitrary step $r \ge 1$: every lattice point lying in the continuous Carnot ball $B_{\mathrm{Carnot}}(R)$ belongs to the discrete word ball $B_S(\lfloor R \rfloor + \lceil C R^{1 - 2/(3r)} \rceil)$.

**Main Results**

- `PaperLib.GroupTheory.Growth.HallGroup.exists_bounded_pieces_wt_le_two`: exact weight-$\le 2$ Carnot compression to at most $k(\dim + 1)$ pieces.
- `PaperLib.GroupTheory.Growth.HallGroup.mem_wordBall_of_mem_carnotBall`: reverse sandwich $G \cap B_{\mathrm{Carnot}}(R) \subseteq B_S(\lfloor R \rfloor + \lceil C R^{1 - 2/(3r)} \rceil)$.

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*


### Discrete-to-Carnot Comparison and Forward Ball Sandwich

`PaperLib.GroupTheory.Growth.CarnotSandwich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CarnotSandwich.lean) · 9 public theorems · 0 definitions · 1,345 lines

This module proves the quantitative telescoping comparison between discrete products of generator powers in a torsion-free nilpotent group $G$ (represented in Mal'cev–Hall coordinates) and continuous Carnot products in its asymptotic cone $G_\infty$, and deduces the forward ball sandwich embedding discrete word balls into slightly enlarged graded Carnot balls.

**Main Results**

- `PaperLib.GroupTheory.Growth.abs_prod_sub_prod_le`, `PaperLib.GroupTheory.Growth.abs_pow_sub_pow_le`, `PaperLib.GroupTheory.Growth.abs_monomial_sub_le`: telescoping difference bounds for products, powers, and monomials.
- `PaperLib.GroupTheory.Growth.HallGroup.carnotMul_inv_diff_bound` and `PaperLib.GroupTheory.Growth.HallGroup.mulReal_inv_diff_bound`: weighted-coordinate error bounds for $y^{-1} x$ in both the Carnot and Mal'cev group laws.
- `PaperLib.GroupTheory.Growth.HallGroup.coordReal_sub_evalCarnot_le`: unified discrete-vs-Carnot comparison for arbitrary sequences of generator powers.
- `PaperLib.GroupTheory.Growth.HallGroup.mem_carnotBall_of_mem_wordBall`: forward sandwich $B_S(n) \subseteq B_{\mathrm{Carnot}}(n + C n^{1 - 1/r})$.

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*


### Cayley Graphs, Discrete Coarea, and Volume-Growth Isoperimetry

`PaperLib.GroupTheory.Growth.CayleyIsoperimetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CayleyIsoperimetry.lean) · 14 public theorems · 3 definitions · 919 lines

Flags: 1 formalization caveat

This module builds discrete `ℓ¹` gradient and volume-growth isoperimetric inequalities on top of the canonical right-multiplication Cayley simple graph `SimpleGraph.mulCayley`, together with the finitely supported `ℓ^p` expression `Finsupp.lpNormExpr`, the discrete coarea formula, Woess's discrete Sobolev inequality under `p`-isoperimetry, and the Coulhon–Saloff-Coste isoperimetric inequality from volume growth on Cayley graphs.

**Main declarations**

- `Finsupp.lpNormExpr`, `Finsupp.lpNormExpr_def`, `Finsupp.lpNormExpr_nonneg`, `Finsupp.lpNormExpr_zero`, `Finsupp.lpNormExpr_eq_sum_superset`: finitely supported `ℓ^p` expression and its foundational API.
- `SimpleGraph.l1GradNorm`, `SimpleGraph.l1GradNorm_indicator`, `SimpleGraph.l1GradNorm_eq_integral_edgeBoundarySet`: undirected discrete `ℓ¹` gradient seminorm, indicator specialization, and discrete coarea formula on locally finite simple graphs.
- `SimpleGraph.lpNormExpr_le_l1GradNorm_of_isoperimetric`: discrete `ℓ^p` Sobolev inequality from `1/p`-isoperimetry (Woess 2000, Proposition 4.3).
- `Group.l1GradNorm_mulCayley_eq_sum`: generator decomposition of the discrete `ℓ¹` gradient on `SimpleGraph.mulCayley`.
- `Group.card_le_two_mul_radius_mul_edgeBoundary_mulCayley`, `Group.hasDimIsop_mulCayley_of_wordGrowth_lower`: Coulhon–Saloff-Coste volume-growth isoperimetric lower bound and its polynomial-growth specialization on `SimpleGraph.mulCayley` (Coulhon & Saloff-Coste 1993, Théorème 1).

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*


### Complete and Numerical Group Growth Series

`PaperLib.GroupTheory.Growth.CompleteSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/CompleteSeries.lean) · 66 public theorems · 12 definitions · 1,183 lines

This module develops the complete and numerical growth series of groups with respect to finite subsets, their semiring-rationality and semiring-algebraicity lattice, monomial weighted automaton recognition, the cycle-pumping lemma with asymptotic translation numbers, dead-end and saddle-element obstructions to complete `ℕ[G]`-rationality, and context-free growth cross-sections. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.MonoidAlgebra.augmentationHom`: coefficient-sum augmentation homomorphism `R[M] →+* R`.
- `PaperLib.PowerSeries.WeightedAutomaton.AutomatonPath.pathGroupProd`, `PaperLib.PowerSeries.WeightedAutomaton.AutomatonPath.pathDeg`: ordered group product and exponent sum along an automaton path.
- `PaperLib.Group.completeGrowthSeries`, `PaperLib.Group.numericalGrowthSeries`: complete growth series in `(ℕ[G])⟦X⟧` and numerical growth series in `ℕ⟦X⟧`.
- `PaperLib.Group.IsCompleteRational`, `PaperLib.Group.IsCompleteAlgebraic`, `PaperLib.Group.IsNumericalRational`, `PaperLib.Group.IsNumericalAlgebraic`: semiring rationality and algebraicity for complete and numerical growth series.
- `PaperLib.Group.growthEval`, `PaperLib.Group.IsCFCompleteGrowthCrossSection`, `PaperLib.Group.HasCFCompleteGrowthCrossSection`: product-sum evaluation and context-free complete growth cross-sections.

**Main results**

- `PaperLib.Group.map_augmentationHom_completeGrowthSeries`, `PaperLib.Group.completeGrowthSeries_eq_coe_polynomial`: augmentation specialization and polynomiality for finite closures.
- `PaperLib.Group.IsCompleteRational.isCompleteAlgebraic`, `PaperLib.Group.IsCompleteRational.isNumericalRational`, `PaperLib.Group.IsCompleteRational.of_ringHom`: transfer lattice for complete and numerical rationality and algebraicity.
- `PaperLib.Group.pathGroupProd_mem_wordSphereFinset`, `PaperLib.Group.wordLength_pathGroupProd_eq_pathDeg`, `PaperLib.Group.exists_automatonPath_of_mem_closure`: monomial automaton geodesic length certification.
- `PaperLib.Group.exists_pump_of_isCompleteRational_nat`: cycle-pumping lemma with asymptotic translation numbers for complete `ℕ[G]`-rational groups.
- `PaperLib.Group.not_isCompleteRational_nat_of_hasDeepPockets`, `PaperLib.Group.not_isCompleteRational_nat_of_saddle_seq`: deep-pocket and saddle-element obstructions to complete `ℕ[G]`-rationality.
- `PaperLib.Group.exists_isCFCompleteGrowthCrossSection_of_finite_closure`, `PaperLib.Group.hasCFCompleteGrowthCrossSection_of_finite_closure`: finite-closure context-free complete growth cross-sections.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Grigorchuk & Nagnibeda 1997](https://doi.org/10.1007/s002220050181), *Complete growth functions of hyperbolic groups*; [Benson 1987](https://doi.org/10.1515/9781400882083-012), *On the rational growth of virtually nilpotent groups*


### Free Subsemigroups, Free-Group Growth Series, and Exponential Growth Criteria

`PaperLib.GroupTheory.Growth.Exponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/Exponential.lean) · 50 public theorems · 7 definitions · 1,014 lines

Free-subsemigroup and uniform free pairs (`Monoid.IsFreeSubsemigroupPair`, `Monoid.IsUniformFreePair`), Klein's semigroup ping-pong criterion (`Monoid.isFreeSubsemigroupPair_of_pingPong`), quantitative Fekete rate bounds, finite generation, order-`4` torsion, and exact growth dichotomies for `Matrix.SpecialLinearGroup (Fin n) ℤ`, spherical enumeration, rational growth power series in `PowerSeries ℤ`, and exact Fekete rate `2 * |α| - 1` for `FreeGroup α`, and exponential word growth of restricted wreath products `A ≀ ℤ` and the lamplighter group `(ℤ/2ℤ) ≀ ℤ` (finitely generated, metabelian, elementary amenable, not polycyclic, and of exponential growth).

**Main declarations**

- `Monoid.boolWordEval`, `Monoid.finBoolWordEval`, `Monoid.IsFreeSubsemigroupPair`, `Monoid.IsUniformFreePair`, `Monoid.isFreeSubsemigroupPair_of_pingPong`.
- `Group.two_pow_le_wordGrowth_of_isUniformFreePair`, `Group.two_le_growthRate_of_isUniformFreePair`, `Group.rpow_two_inv_le_growthRate_of_isUniformFreePair`, `Group.HasExponentialGrowth.of_isUniformFreePair`, `Group.HasExponentialGrowth.of_isFreeSubsemigroupPair`.
- `Group.instFGSpecialLinearGroupInt`, `Matrix.SpecialLinearGroup.isFreeSubsemigroupPair_transvection_fin`, `Matrix.SpecialLinearGroup.exists_orderOf_eq_four_int`, `Group.hasExponentialGrowth_specialLinearGroup_int_iff`, `Group.hasPolynomialGrowth_specialLinearGroup_int_iff`.
- `FreeGroup.stdGenFinset`, `FreeGroup.wordLength_stdGenFinset`, `FreeGroup.sphericalGrowth_stdGenFinset_succ`, `FreeGroup.one_sub_mul_sphericalGrowthSeries_stdGenFinset`, `FreeGroup.one_sub_X_mul_one_sub_mul_ballGrowthSeries_stdGenFinset`, `FreeGroup.growthRate_stdGenFinset`, `Group.hasExponentialGrowth_freeGroup_iff`, `Group.hasPolynomialGrowth_freeGroup_iff`.
- `StandardRestrictedWreathProduct.instFG`, `StandardRestrictedWreathProduct.isFreeSubsemigroupPair_single_mul_shift`, `StandardRestrictedWreathProduct.instHasExponentialGrowthInt`, `RestrictedBase.not_fg`, `RestrictedWreathProduct.not_isPolycyclic`, `StandardRestrictedWreathProduct.instIsSolvableLamplighter`, `StandardRestrictedWreathProduct.isElementaryAmenable_lamplighter`, `StandardRestrictedWreathProduct.not_isPolycyclic_lamplighter`, `StandardRestrictedWreathProduct.lamplighter_package`.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Grigorchuk 1985](https://doi.org/10.1070/im1985v025n02abeh001281), *Degrees of growth of finitely generated groups, and the theory of invariant means*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### Green Series (Cogrowth Series) of Groups with Generating Multisets

`PaperLib.GroupTheory.Growth.GreenSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/GreenSeries.lean) · 46 public theorems · 9 definitions · 939 lines

This module develops walk counts, closed walk counts, and Green (cogrowth) power series for groups equipped with generating multisets, finite subsets, or finitely indexed generating families, together with direct-product multiset-to-set lifting, overgroup congruence lifting, the exact algebraic and D-finite Green series of `Multiplicative ℤ` with `{x, x⁻¹}`, and concrete finite and infinite witnesses, all proved under standard Lean axioms.

**Main definitions**

- `Group.multisetWalkCount`, `Group.walkCount`, `Group.closedWalkCount`: length-`n` walk counts and closed walk counts for multisets and indexed families.
- `Group.multisetGreenSeries`, `Group.greenSeries`, `Group.finsetGreenSeries`: Green (cogrowth) formal power series in `ℤ⟦X⟧`.
- `Group.IsGeneratingMultiset`: generating predicate for multisets.
- `Group.intSymmetricMultiset`: the symmetric generating multiset `{x, x⁻¹}` of `Multiplicative ℤ`.

**Main results**

- `Group.multisetWalkCount_map_univ`, `Group.multisetWalkCount_map_univ_one`, `Group.greenSeries_eq_multisetGreenSeries`, `Group.isGeneratingMultiset_map_univ_iff`: bridge between finitely indexed families and pushforward multisets.
- `Group.multisetWalkCount_map_of_injective`, `Group.multisetGreenSeries_map_of_injective`, `Group.multisetWalkCount_map_mulEquiv`, `Group.multisetGreenSeries_map_mulEquiv`: functoriality under injective group homomorphisms and group isomorphisms.
- `Group.multisetWalkCount_prod_lift`, `Group.multisetGreenSeries_prod_lift`, `Group.nodup_prod_lift`, `Group.isGeneratingMultiset_prod_lift`: direct-product multiset-to-set lifting identity for `A + |K| • B` via `G × K`.
- `Group.multisetWalkCount_add_nsmul_modEq`, `Group.dvd_coeff_multisetGreenSeries_add_nsmul_sub`, `Group.isGeneratingMultiset_add_nsmul_of_right`: overgroup congruence lifting modulo `M`.
- `Group.multisetWalkCount_intSymmetric_eq`, `Group.multisetWalkCount_intSymmetric_even`, `Group.multisetWalkCount_intSymmetric_odd`, `Group.one_sub_four_X_sq_mul_intSymmetric_greenSeries_sq`, `Group.isAlgebraic_multisetGreenSeries_intSymmetric`, `Group.isDFinite_multisetGreenSeries_intSymmetric`: exact binomial walk counts, central binomial return counts, quadratic equation `(1 - 4 X²) G(X)² = 1`, algebraicity, and D-finiteness of the Green series of `Multiplicative ℤ` with `{x, x⁻¹}`.
- `Group.multisetWalkCount_zmodTwo_one`, `Group.multisetWalkCount_zmodTwo_ofAdd_one`, `Group.multisetWalkCount_intSymmetric_two`, `Group.multisetWalkCount_intSymmetric_four`: concrete finite and infinite witnesses.

**Sources**: [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Kouksov 1998](https://doi.org/10.1090/s0002-9939-98-04741-8), *On rationality of the cogrowth series*; [Szwarc 1989](https://doi.org/10.1090/s0002-9939-1989-0975660-2), *A short proof of the Grigorchuk–Cohen cogrowth theorem*; [Kesten 1959](https://doi.org/10.7146/math.scand.a-10568), *Full Banach Mean Values on Countable groups*


### Hall Polynomial Group Models on Malcev Coordinates

`PaperLib.GroupTheory.Growth.HallModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/HallModel.lean) · 4 public theorems · 3 definitions · 559 lines

Using `exists_malcevSystem` and `exists_hallPoly`, this module builds `HallGroup G r`: the multiplication polynomials `polyMul`, inversion polynomials `polyInv`, univariate power polynomials `powPoly g`, and top-weighted-degree Carnot polynomials `carnotPoly` and `carnotInvPoly` for every finitely generated torsion-free nilpotent group $G$ of class at most $r$.

**Public declarations** (extracted from source; the module docstring lists none)

`HallGroup`, `HallGroup.carnotPoly`, `HallGroup.carnotInvPoly`, `exists_hallModel`

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### ShortLex Geodesics and Justin's Linear-Growth Torsion-Free Element Theorem

`PaperLib.GroupTheory.Growth.LinearGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/LinearGrowth.lean) · 17 public theorems · 2 definitions · 602 lines

This module develops ShortLex-minimal group words over finite ordered generating alphabets, compactness extraction of bi-infinite ShortLex geodesic words and bi-infinite isometric geodesics in arbitrary infinite finitely generated groups, and Justin's theorem that every infinite finitely generated group of linear word growth contains an element of infinite order (under standard Lean axioms).

**Main definitions**

- `Group.wordEval`: evaluation of finite words over an alphabet `α` in a monoid `G`.
- `Group.IsShortLexMinimal`: ShortLex minimality of a word `w : List α` with respect to an alphabet map `f : α → G`.

**Main results**

- `Group.IsShortLexMinimal.of_append`, `Group.IsShortLexMinimal.eq_of_wordEval_eq`, `Group.IsShortLexMinimal.length_eq_wordLength`, `Group.exists_isShortLexMinimal`: contiguous subword closure, uniqueness, word-length realization, and existence of ShortLex-minimal representatives for elements of `Subgroup.closure (S : Set G)`.
- `Group.exists_shortLex_biInfinite_word`, `Group.exists_biInfinite_geodesic_of_infinite`: compactness extraction of a bi-infinite ShortLex geodesic word and existence of a bi-infinite geodesic `γ : ℤ → G` anchored at `γ 0 = 1` in any infinite finitely generated group.
- `Group.exists_not_isOfFinOrder_of_linear_wordGrowth`, `Group.exists_not_isOfFinOrder_of_growthLe_id`: Justin's theorem establishing the existence of an element of infinite order in any infinite finitely generated group of linear word growth, together with a `Group.GrowthLe` specialization and an explicit witness on `Multiplicative ℤ`.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### FC Groups, Locally Subexponential Word Growth, and Amenability

`PaperLib.GroupTheory.Growth.LocallySubexponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/LocallySubexponential.lean) · 38 public theorems · 3 definitions · 552 lines

Finite-conjugacy-class groups (`Group.IsFCGroup`), locally subexponential word growth (`Group.HasLocallySubexponentialGrowth`), the finite normal radical (`Group.finiteNormalRadical`), amenability of groups of locally subexponential growth, and `[Nontrivial]` positive and separation witnesses.

**Main declarations**

- `Group.IsFCGroup`, `Group.isFCGroup_def`, `Group.isFCGroup_iff`, `Group.isFCGroup_iff_finite_index_centralizer`, `Group.IsFCGroup.exists_conjInvariant_finset`, `Group.instIsFCGroupOfCommGroup`, `Group.instIsFCGroupOfFinite`, `Group.IsFCGroup.subgroup`, `Group.IsFCGroup.of_surjective`, `Group.instIsFCGroupQuotient`, `Group.isFCGroup_congr`, `Group.IsFCGroup.hasFiniteIndex_center_of_fg`, `Group.HasSubexponentialGrowth.of_finiteIndex`, `Group.HasPolynomialGrowth.of_finiteIndex`, `Group.IsFCGroup.hasPolynomialGrowth_of_fg`, `Group.IsFCGroup.hasSubexponentialGrowth_of_fg`.
- `Group.HasLocallySubexponentialGrowth`, `Group.hasLocallySubexponentialGrowth_def`, `Group.hasLocallySubexponentialGrowth_iff`, `Group.hasLocallySubexponentialGrowth_congr`, `Group.hasLocallySubexponentialGrowth_iff_hasSubexponentialGrowth_of_fg`, `Group.instHasLocallySubexponentialGrowthOfHasSubexponentialGrowth`, `Group.instHasLocallySubexponentialGrowthOfIsFCGroup`, `Group.hasLocallySubexponentialGrowth_of_locallyFinite`, `Group.HasLocallySubexponentialGrowth.subgroup`, `Group.HasLocallySubexponentialGrowth.of_surjective`, `Group.HasLocallySubexponentialGrowth.of_directed_of_iSup_eq_top`, `Group.HasLocallySubexponentialGrowth.amenable`.
- `Group.finiteNormalRadical`, `Group.finiteNormalRadical_def`, `Group.le_finiteNormalRadical`, `Group.mem_finiteNormalRadical_iff`, `Group.instNormalFiniteNormalRadical`, `Group.finite_of_fg_finiteNormalRadical`, `Group.instIsLocallyFiniteFiniteNormalRadical`, `Group.instHasLocallySubexponentialGrowthFiniteNormalRadical`, `Group.infinite_finiteNormalRadical`.
- `Group.isFCGroup_multiplicative_int`, `Group.hasLocallySubexponentialGrowth_multiplicative_int`, `Group.isFCGroup_multiplicative_zmod_two`, `Group.hasLocallySubexponentialGrowth_multiplicative_zmod_two`, `Group.not_hasLocallySubexponentialGrowth_baumslagSolitarTwo`, `Group.not_isFCGroup_baumslagSolitarTwo`, `Group.not_hasLocallySubexponentialGrowth_freeGroup_two`, `Group.not_isFCGroup_freeGroup_two`, `Group.exists_nontrivial_isFCGroup`, `Group.exists_nontrivial_not_isFCGroup`, `Group.exists_nontrivial_hasLocallySubexponentialGrowth`, `Group.exists_nontrivial_not_hasLocallySubexponentialGrowth`.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Neumann 1951](https://doi.org/10.1112/plms/s3-1.1.178), *Groups with Finite Classes of Conjugate Elements (In Memoriam Issai Schur)*; [Grigorchuk 1985](https://doi.org/10.1070/im1985v025n02abeh001281), *Degrees of growth of finitely generated groups, and the theory of invariant means*; [Kesten 1959](https://doi.org/10.7146/math.scand.a-10568), *Full Banach Mean Values on Countable groups*


### Malcev Bases from the Isolator Filtration

`PaperLib.GroupTheory.Growth.MalcevBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/MalcevBasis.lean) · 5 public theorems · 3 definitions · 1,167 lines

For any finitely generated torsion-free nilpotent group $G$ of nilpotency class at most $r$, this module constructs a Malcev coordinate system (`MalcevBasis G r`) refining the isolator filtration of the lower central series, with nondecreasing weights $1 \le w_i \le r$ summing to the Bass–Guivarc'h degree $D_{\mathrm{BG}}(G, r)$ and an explicit coordinate bijection `evalProd : (Fin dim → ℤ) ≃ G`.

**Public declarations** (extracted from source; the module docstring lists none)

`evalOrdered`, `MalcevBasis`, `exists_malcevSystem`

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603), *The Degree of Polynomial Growth of Finitely Generated Nilpotent Groups*


### Hall Multiplication, Inversion, and Power Polynomials on Malcev Coordinates

`PaperLib.GroupTheory.Growth.MalcevPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/MalcevPoly.lean) · 1 public theorems · 0 definitions · 1,329 lines

For any finitely generated torsion-free nilpotent group $G$ of nilpotency class at most $r$, this module proves Hall's polynomiality theorem by tail induction (`exists_hallPoly`) and packages the resulting polynomial group laws (`polyMul`, `polyInv`), univariate power polynomials (`powPoly`), and top-weighted-degree Carnot polynomials (`carnotPoly`, `carnotInvPoly`) into `HallGroup G r`.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_hallPoly`

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*


### Tail Malcev Systems and Shifted Power Polynomiality

`PaperLib.GroupTheory.Growth.MalcevPowerPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/MalcevPowerPoly.lean) · 7 public theorems · 3 definitions · 961 lines

This module defines the inductive `TailMalcev` and `HallPolyLaw` structures and proves the key shifted univariate power-polynomiality lemma (`exists_pow_poly_shifted`) used to construct Hall multiplication polynomials by tail induction.

**Public declarations** (extracted from source; the module docstring lists none)

`TailMalcev`, `TailMalcev.tail`, `HallPolyLaw`

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*


### Nilpotent Word Growth, Wolf's Polynomial Growth Theorem, and Bass–Guivarc'h Archetypes

`PaperLib.GroupTheory.Growth.Nilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/Nilpotent.lean) · 36 public theorems · 10 definitions · 985 lines

Lower-central commutator filtration via Hall's three-subgroups lemma, Wolf's polynomial growth theorem (1968) via weighted Hall–Bass commutator collection, exact degree-`d` polynomial growth of `(Fin d → Multiplicative ℤ)`, and exact homogeneous quartic growth `n ^ 4` of `TauCeti.HeisenbergGroup ℤ` (Bass–Guivarc'h degree `1 * 2 + 2 * 1 = 4 > 3`).

**Main declarations**

- `Subgroup.commutatorElement_mem_lowerCentralSeries_add`: element-level three-subgroups commutator filtration on the zero-indexed lower central series.
- `Group.exists_wordGrowth_le_pow_of_lowerCentralSeries_eq_bot`, `Group.instHasPolynomialGrowthOfFGOfIsNilpotent`, `Group.HasPolynomialGrowth.of_fg_isNilpotent`, `Group.HasSubexponentialGrowth.of_fg_isNilpotent`: Wolf's polynomial word-growth theorem via weighted Hall–Bass commutator collection.
- `Group.freeAbelianStdGenFinset`, `Group.growthEquiv_wordGrowth_freeAbelianStdGenFinset`, `Group.growthEquiv_wordGrowth_freeAbelianStdGenFinset_iff`: exact degree-`d` polynomial growth of `(Fin d → Multiplicative ℤ)`.
- `TauCeti.HeisenbergGroup.stdGenFinset`, `TauCeti.HeisenbergGroup.stdGenX_ne_one`, `TauCeti.HeisenbergGroup.nontrivial_int`, `TauCeti.HeisenbergGroup.instFGInt`, `TauCeti.HeisenbergGroup.instIsNilpotent`, `TauCeti.HeisenbergGroup.growthEquiv_wordGrowth_stdGenFinset`, `TauCeti.HeisenbergGroup.not_growthEquiv_wordGrowth_stdGenFinset_pow`, `TauCeti.HeisenbergGroup.exists_nontrivial_nonabelian_nilpotent_hasPolynomialGrowth`: exact homogeneous quartic word growth `n ^ 4` and `[Nontrivial]` non-abelian nilpotent witness `TauCeti.HeisenbergGroup ℤ`.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*; [Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603), *The Degree of Polynomial Growth of Finitely Generated Nilpotent Groups*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### Polynomial Word-Ball Bounds for Nilpotent and Virtually Nilpotent Groups

`PaperLib.GroupTheory.Growth.NilpotentWordBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/NilpotentWordBound.lean) · 10 public theorems · 7 definitions · 696 lines

Wolf's polynomial growth theorem on `Group.symmUnit (S : Set G) ^ n` and `Set.ncard` for nilpotent and virtually nilpotent groups, exponential obstruction, and concrete witnesses on `Multiplicative ℤ` and `FreeGroup (Fin 2)`. All results hold under standard Lean axioms.

**Main declarations**

- `Group.exists_wordBall_ncard_le_pow_of_lowerCentralSeries_eq_bot`: Hall--Bass polynomial word-ball upper bound for finite subsets when `(⊤ : Subgroup G).lowerCentralSeries c = ⊥`.
- `Group.exists_pow_ncard_le_pow_of_isNilpotent`: Wolf's polynomial growth upper bound `((S ^ n).ncard : ℝ) ≤ C * (n + 1 : ℝ) ^ d` for finite subsets of a nilpotent group.
- `Group.exists_pow_ncard_le_pow_of_isVirtuallyNilpotent`: Wolf's polynomial growth upper bound for finite subsets of a virtually nilpotent group via Schreier coset reduction.
- `Group.exists_wordBall_ncard_le_pow_of_isVirtuallyNilpotent`: symmetric word-ball polynomial upper bound for virtually nilpotent groups.
- `Group.not_isVirtuallyNilpotent_of_two_pow_le_ncard_pow`: exponential-growth obstruction to virtual nilpotency.
- `Group.symmUnit_intSymmetricGenSet_pow_ncard_le`: linear growth witness on `Multiplicative ℤ` over `Group.intSymmetricGenSet`.
- `Group.nontrivial_fg_isNilpotent_multiplicative_int`: concrete witness of a nontrivial, finitely generated nilpotent and virtually nilpotent group.
- `Group.two_pow_le_ncard_pow_freeGroup_fin_two`: exponential lower bound `2 ^ n ≤ ({FreeGroup.of 0, FreeGroup.of 1} ^ n).ncard` on `FreeGroup (Fin 2)`.
- `Group.freeGroup_two_not_isVirtuallyNilpotent`: non-virtual-nilpotency of `FreeGroup (Fin 2)`.
- `Group.nontrivial_fg_freeGroup_fin_two`: concrete witness of a nontrivial, finitely generated group that is not virtually nilpotent.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*; [Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603), *The Degree of Polynomial Growth of Finitely Generated Nilpotent Groups*


### Quasi-Isometry Invariance, Finite-Index Subgroups, and Low-Degree Word Growth

`PaperLib.GroupTheory.Growth.QuasiIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/QuasiIsometry.lean) · 35 public theorems · 0 definitions · 692 lines

Functoriality of word-ball growth (`Group.wordGrowth`) under quasi-isometric embeddings between group word-metric spaces (`Group.WithWordDist`), invariance of growth equivalence (`Group.GrowthEquiv`) and all four group growth regimes (`Group.HasPolynomialGrowth`, `Group.HasSubexponentialGrowth`, `Group.HasIntermediateGrowth`, `Group.HasExponentialGrowth`) under quasi-isometries, finite-index subgroups, and abstract commensurability (`Group.IsAbstractlyCommensurable`), quotient-subgroup word-ball cardinality bounds, finite-kernel growth invariance, and the classification of finitely generated groups of polynomial growth of degrees `0` and `1`.

**Main declarations**

- `Group.GrowthLe.of_isQuasiIsometricEmbedding_withWordDist`, `Group.GrowthEquiv.of_isQuasiIsometry_withWordDist`, `Group.GrowthEquiv.of_isQuasiIsometric_withWordDist`, `Group.hasPolynomialGrowth_iff_of_isQuasiIsometric_withWordDist`, `Group.hasSubexponentialGrowth_iff_of_isQuasiIsometric_withWordDist`, `Group.hasExponentialGrowth_iff_of_isQuasiIsometric_withWordDist`, `Group.hasIntermediateGrowth_iff_of_isQuasiIsometric_withWordDist`: coarse monotonicity and quasi-isometry invariance of word growth and all four growth regimes.
- `Group.growthLe_wordGrowth_subgroup`, `Group.HasPolynomialGrowth.subgroup`, `Group.HasSubexponentialGrowth.subgroup`, `Group.HasExponentialGrowth.of_subgroup`, `Group.growthEquiv_wordGrowth_of_finiteIndex`, `Group.hasPolynomialGrowth_iff_of_finiteIndex`, `Group.hasSubexponentialGrowth_iff_of_finiteIndex`, `Group.hasExponentialGrowth_iff_of_finiteIndex`, `Group.hasIntermediateGrowth_iff_of_finiteIndex`, `Group.IsAbstractlyCommensurable.hasPolynomialGrowth_iff`, `Group.IsAbstractlyCommensurable.hasSubexponentialGrowth_iff`, `Group.IsAbstractlyCommensurable.hasExponentialGrowth_iff`, `Group.IsAbstractlyCommensurable.hasIntermediateGrowth_iff`: subgroup monotonicity, Schreier finite-index growth equivalence, and abstract commensurability invariance.
- `Group.wordBall_image`, `Group.inv_wordBall`, `Group.wordGrowth_map_mulEquiv`, `Group.wordGrowth_quotient_mul_card_inter_le`, `Group.wordGrowth_le_wordGrowth_quotient_mul_card_inter_two_mul`, `Group.growthEquiv_wordGrowth_quotient_of_finite`, `Group.finite_iff_exists_wordGrowth_le`, `Group.finite_iff_growthEquiv_one`, `Group.growthLe_id_wordGrowth_of_infinite`, `Group.wordGrowth_multiplicative_int_singleton`, `Group.growthEquiv_wordGrowth_int_singleton`, `Group.growthEquiv_wordGrowth_of_isVirtuallyCyclic_of_infinite`, `Group.growthEquiv_wordGrowth_dihedralGroup_zero`, `Group.closure_dihedralGroup_zero_sr_pair`, `Group.growthEquiv_wordGrowth_dihedralGroup_zero_sr`: quotient-subgroup bounds, finite-kernel extensions, and exact characterization of degrees `0` (finite groups) and `1` (infinite virtually cyclic groups).

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### Spherical-Growth Upper Bound for Higher-Step Torsion-Free Nilpotent Groups

`PaperLib.GroupTheory.Growth.SphericalHigherStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/SphericalHigherStep.lean) · 1 public theorems · 0 definitions · 396 lines

This module proves the Breuillard–Le Donne spherical-growth upper bound for finitely generated torsion-free nilpotent groups $G$ of step $r \ge 3$: if $G = \langle S \rangle$ has $\gamma_{r+1}(G) = 1$ and Bass–Guivarc'h degree $d = D_{\mathrm{BG}}(G, r) \ge 1$, then there exists $C_2 > 0$ such that $$ \sigma_S(n) \le C_2 \, n^{d - 2 / (3 r)} \qquad \forall n \ge 1. $$

**Main Results**

- `PaperLib.GroupTheory.Growth.sphericalGrowth_higherStep_upper`: spherical-growth upper bound $\sigma_S(n) \le C_2 n^{d - 2/(3r)}$ for torsion-free nilpotent groups of class $r \ge 3$.

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*


### Spherical-Growth Lower Bounds, Finite-Torsion Reduction, and Bass–Guivarc'h Degree Matching

`PaperLib.GroupTheory.Growth.SphericalLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/SphericalLower.lean) · 5 public theorems · 0 definitions · 680 lines

This module provides three foundational reductions for polynomial spherical-growth bounds on finitely generated nilpotent groups, all proved under standard Lean axioms:

1. **Coulhon–Saloff-Coste spherical lower bound** (`PaperLib.GroupTheory.Growth.sphericalGrowth_lower_of_growthEquiv_pow`): from `Group.GrowthEquiv (Group.wordGrowth S) (fun n ↦ n ^ d)` (`d ≥ 1`), every finite generating set satisfies `C₁ * n ^ (d - 1) ≤ σ_S(n)` for all `n ≥ 1`.
2. **Finite normal quotient reduction** (`PaperLib.GroupTheory.Growth.sphericalGrowth_le_of_quotient_finite_normal`, `PaperLib.GroupTheory.Growth.lowerCentralSeries_quotient_eq_bot`, and `PaperLib.GroupTheory.Growth.growthEquiv_wordGrowth_quotient_of_finite`): quotienting by a finite normal subgroup preserves `lowerCentralSeries r = ⊥`, preserves `GrowthEquiv (wordGrowth S) (fun n ↦ n ^ d)`, and transfers upper bounds `σ_{S̄}(n) ≤ C₂ * n ^ α` back to `G`.
3. **Bass–Guivarc'h degree matching** (`PaperLib.GroupTheory.Growth.bassGuivarchStepSum_eq_of_growthEquiv`): `Group.GrowthEquiv (Group.wordGrowth S) (fun n ↦ n ^ d)` together with `(⊤ : Subgroup G).lowerCentralSeries r = ⊥` forces `Group.bassGuivarchStepSum G r = d`.

**Public declarations** (extracted from source; the module docstring lists none)

`sphericalGrowth_lower_of_growthEquiv_pow`, `lowerCentralSeries_quotient_eq_bot`, `growthEquiv_wordGrowth_quotient_of_finite`, `sphericalGrowth_le_of_quotient_finite_normal`, `bassGuivarchStepSum_eq_of_growthEquiv`

**Sources**: [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*; [Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603), *The Degree of Polynomial Growth of Finitely Generated Nilpotent Groups*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*


### Spherical Growth of Nilpotent Groups and the Breuillard–Le Donne Estimate

`PaperLib.GroupTheory.Growth.SphericalNilpotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/SphericalNilpotent.lean) · 18 public theorems · 3 definitions · 668 lines

Canonical pillar module for polynomial spherical-growth asymptotics on infinite finitely generated nilpotent groups, proving the Breuillard–Le Donne / Stoll / Coulhon–Saloff-Coste spherical-growth theorem completely under standard Lean axioms (`{propext, Classical.choice, Quot.sound}`), together with free-abelian ($r = 1$) bounds, hypothesis-sharpness counterexamples, and its class-$\le 2$ and integer Heisenberg corollaries:

1. **Free-abelian base case ($r = 1$)**: Exact $\ell^1$ word-length identity `Group.wordLength_freeAbelianStdGenFinset` and explicit two-sided degree-$(d - 1)$ spherical growth bounds $d^{-(d - 1)} n^{d - 1} \le \sigma_{S_d}(n) \le 2 \cdot 3^{d - 1} n^{d - 1}$ (`Group.sphericalGrowth_freeAbelianStdGenFinset_bounds`) on `(Fin d → Multiplicative ℤ)`.
2. **Hypothesis-sharpness counterexamples**:
- Dropping `1 ≤ d` (infiniteness of $G$): `TauCeti.HeisenbergGroup (ZMod 2)` is a finite nonabelian nilpotent group of class $2$ (`lowerCentralSeries 2 = ⊥`, order $8$) generated by $\{X, Y\}$ with polynomial ball growth of degree $d = 0$, yet $\sigma_S(n) = 0$ for all $n \ge 8$ (`TauCeti.HeisenbergGroup.sphericalGrowth_zmodTwoGenFinset_eq_zero`), refuting any positive lower bound `C₁ * n ^ ((0 : ℝ) - 1) ≤ σ(n)` (`TauCeti.HeisenbergGroup.not_exists_pos_rpow_le_sphericalGrowth_zmod_two`).
- Dropping nilpotency `lowerCentralSeries r = ⊥`: `FreeGroup (Fin 2)` on its standard basis satisfies $\sigma_S(n) = 4 \cdot 3^{n - 1}$ for all $n \ge 1$ (`FreeGroup.sphericalGrowth_stdGenFinset_fin_two_eq`) and refutes any polynomial spherical upper bound (`FreeGroup.not_exists_sphericalGrowth_le_pow`).
- Dropping subgroup generation `Subgroup.closure (S : Set G) = ⊤`: the empty subset on `Multiplicative ℤ` (`lowerCentralSeries 1 = ⊥`) has $\sigma_\emptyset(n) = 0$ for all $n \ge 1$ (`Group.not_exists_pos_le_sphericalGrowth_empty_multiplicative_int`).
3. **Breuillard–Le Donne spherical-growth theorem and corollaries**: `Group.breuillard_leDonne_sphericalGrowth_nilpotent` (proved under standard Lean axioms by combining the Coulhon–Saloff-Coste lower bound, torsion quotient reduction, the Stoll step-$\le 2$ Lie-model upper bound, and the higher-step Mal'cev–Carnot sandwich upper bound), its relaxed exponent corollary `Group.sphericalGrowth_bounds_of_lowerCentralSeries_eq_bot_relaxed`, its class-$\le 2$ specialization `Group.sphericalGrowth_bounds_of_lowerCentralSeries_le_two`, and the cubic spherical-growth bounds on `TauCeti.HeisenbergGroup ℤ` (`TauCeti.HeisenbergGroup.sphericalGrowth_stdGenFinset_bounds`).

**Main declarations**

- `Group.wordLength_freeAbelianStdGenFinset`, `Group.sphericalGrowth_freeAbelianStdGenFinset_le_two_mul_pow`, `Group.div_add_one_pow_le_sphericalGrowth_freeAbelianStdGenFinset`, `Group.sphericalGrowth_freeAbelianStdGenFinset_bounds`.
- `Group.infinite_of_growthEquiv_wordGrowth_pow`, `Group.one_le_of_lowerCentralSeries_eq_bot_of_growthEquiv`.
- `TauCeti.HeisenbergGroup.zmodTwoGenFinset`, `TauCeti.HeisenbergGroup.closure_zmodTwoGenFinset_eq_top`, `TauCeti.HeisenbergGroup.sphericalGrowth_zmodTwoGenFinset_eq_zero`, `TauCeti.HeisenbergGroup.not_exists_pos_rpow_le_sphericalGrowth_zmod_two`, `FreeGroup.sphericalGrowth_stdGenFinset_fin_two_eq`, `FreeGroup.not_exists_sphericalGrowth_le_pow`, `Group.not_exists_pos_le_sphericalGrowth_empty_multiplicative_int`.
- `Group.breuillard_leDonne_sphericalGrowth_nilpotent`: Breuillard–Le Donne / Stoll / Coulhon–Saloff-Coste spherical-growth theorem for nilpotent groups.
- `Group.sphericalGrowth_bounds_of_lowerCentralSeries_eq_bot_relaxed`, `Group.sphericalGrowth_bounds_of_lowerCentralSeries_le_two`, `Group.sphericalGrowth_natPow_bounds_of_lowerCentralSeries_le_two`, `TauCeti.HeisenbergGroup.sphericalGrowth_stdGenFinset_bounds`.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Woess 2000](https://doi.org/10.1017/cbo9780511470967), *Random Walks on Infinite Graphs and Groups*; [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*; [Coulhon & Saloff-Coste 1993](https://doi.org/10.4171/rmi/138), *Isopérimétrie pour les groupes et les variétés*; [Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603), *The Degree of Polynomial Growth of Finitely Generated Nilpotent Groups*


### Sharp $O(n^{d - 1})$ Spherical-Growth Upper Bound for Step-$\le 2$ Nilpotent Groups

`PaperLib.GroupTheory.Growth.SphericalTwoStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/SphericalTwoStep.lean) · 1 public theorems · 1 definitions · 1,015 lines

This module proves the sharp Stoll / Breuillard–Le Donne spherical-growth upper bound $\sigma_S(n) \le C_2 n^{d - 1}$ for every finitely generated torsion-free nilpotent group of step at most $2$ (`PaperLib.GroupTheory.Growth.sphericalGrowth_twoStep_upper`), directly under standard Lean axioms.

**Main declarations**

- `PaperLib.GroupTheory.Growth.sphericalGrowth_twoStep_upper`: for a finitely generated torsion-free group $G = \langle S \rangle$ with $\gamma_3(G) = 1$ and Bass–Guivarc'h degree $d = D_{\mathrm{BG}}(G, 2) \ge 1$, there exists $C_2 > 0$ such that $\sigma_S(n) \le C_2 n^{d - 1}$ for all $n \ge 1$.

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*; [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*


### Continuous Piecewise-Ray Balls and Discrete-Continuous Sandwich in Step-$\le 2$ Models

`PaperLib.GroupTheory.Growth.TwoStepBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/TwoStepBall.lean) · 14 public theorems · 3 definitions · 1,305 lines

This module defines the continuous piecewise-ray ball `contBall` in a symmetric 2-step Lie model `TwoStepLaw a b`, proves bounded-piece realization (at most $k(b+1)$ pieces) by linear-algebraic pivoting and compactness of `contBall`, and establishes the constant-width discrete-continuous sandwich via exact step-2 central commutator block insertion.

**Main declarations**

- `PaperLib.GroupTheory.Growth.evalCont`, `PaperLib.GroupTheory.Growth.contCost`, `PaperLib.GroupTheory.Growth.contBall`: continuous piecewise-ray evaluation, cost, and ball.
- `PaperLib.GroupTheory.Growth.isCompact_contBall`: compactness of `contBall`.
- `PaperLib.GroupTheory.Growth.mem_contBall_of_mem_wordBall`: discrete ball lies in continuous ball.
- `PaperLib.GroupTheory.Growth.exists_wordBall_of_contBall`: constant-width reverse sandwich.

**Sources**: [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*; [Breuillard 2014](https://doi.org/10.4171/ggd/244), *Geometry of locally compact groups of polynomial growth and shape of large balls*


### Symmetric 2-Step Lie Embedding for Torsion-Free Nilpotent Groups

`PaperLib.GroupTheory.Growth.TwoStepModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/TwoStepModel.lean) · 20 public theorems · 5 definitions · 945 lines

This module constructs a discrete symmetric 2-step Lie embedding $\Phi \colon G \hookrightarrow (\mathbb{R}^a \times \mathbb{R}^b, \ast)$ for every finitely generated torsion-free nilpotent group $G$ of step at most $2$, where $(x, z) \ast (x', z') = (x + x', z + z' + \tfrac{1}{2}\omega(x, x'))$ with $\omega$ skew-symmetric bilinear and $a + 2b = D_{\mathrm{BG}}(G, 2)$.

**Main declarations**

- `PaperLib.GroupTheory.Growth.TwoStepLaw`: skew-symmetric bilinear 2-step group law on $\mathbb{R}^a \times \mathbb{R}^b$.
- `PaperLib.GroupTheory.Growth.TwoStepEmbedding`: discrete symmetric 2-step embedding package for a group $G$, including discreteness (`TwoStepEmbedding.discrete`) and finite box intersections (`TwoStepEmbedding.finite_box`).
- `PaperLib.GroupTheory.Growth.exists_twoStepEmbedding`: every finitely generated torsion-free group $G$ with $\gamma_3(G) = 1$ admits a `TwoStepEmbedding G`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Breuillard & Le Donne 2012](https://doi.org/10.1073/pnas.1203854109), *On the rate of convergence to the asymptotic cone for nilpotent groups and subFinsler geometry*


### Virtual Nilpotence, Virtually Free Growth Dichotomy, and Quasi-Isometric Rigidity

`PaperLib.GroupTheory.Growth.VirtualNilpotence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/VirtualNilpotence.lean) · 17 public theorems · 0 definitions · 373 lines

Wolf's polynomial word-growth theorem for finitely generated virtually nilpotent groups, the complete word-growth dichotomy for finitely generated virtually free groups (ruling out intermediate word growth and polynomial degrees `d ≥ 2`), quasi-isometric rank rigidity of free abelian groups `Fin d → Multiplicative ℤ`, large-scale non-quasi-isometry between the integer Heisenberg group `TauCeti.HeisenbergGroup ℤ` and free abelian groups `Fin d → Multiplicative ℤ` for `d ≠ 4` (in particular at equal Hirsch length `d = 3`), and five-way structural and growth separation across `Multiplicative (ZMod 2)`, `DihedralGroup 0`, `TauCeti.HeisenbergGroup ℤ`, `StandardRestrictedWreathProduct (Multiplicative (ZMod 2)) (Multiplicative ℤ)`, and `FreeGroup (Fin 2)`.

**Main declarations**

- `Group.instHasPolynomialGrowthOfFGOfIsVirtuallyNilpotent`, `Group.HasPolynomialGrowth.of_fg_isVirtuallyNilpotent`, `Group.HasSubexponentialGrowth.of_fg_isVirtuallyNilpotent`, `Group.hasFoelnerSets_of_fg_isVirtuallyNilpotent`, `Group.amenable_of_fg_isVirtuallyNilpotent`: Wolf's polynomial and subexponential word-growth theorem for finitely generated virtually nilpotent groups, with counting-measure Følner and topological amenability corollaries via `Group.HasSubexponentialGrowth.hasFoelnerSets`.
- `Group.virtuallyFree_growth_trichotomy`, `Group.virtuallyFree_growth_disjoint`, `Group.not_hasIntermediateGrowth_of_isVirtuallyFree`, `Group.not_growthEquiv_pow_of_isVirtuallyFree`: exact three-regime growth classification (`1`, `n`, `2 ^ n`) and intermediate/higher-polynomial exclusions for virtually free groups.
- `Group.instFactClosureFreeAbelianStdGenFinset`, `TauCeti.HeisenbergGroup.instFactClosureStdGenFinset`, `Group.isQuasiIsometric_withWordDist_freeAbelian_iff`, `Group.not_isQuasiIsometric_heisenberg_freeAbelian`, `Group.not_isQuasiIsometric_heisenberg_freeAbelian_three`: `Fact` instances for `WithWordDist`, quasi-isometric rank rigidity of `ℤ^d`, and non-quasi-isometry between `H_3(ℤ)` and `ℤ^d` (`d ≠ 4`, and `d = 3`).
- `Group.growthRegime_multiplicative_zmod_two`, `Group.growthRegime_dihedralGroup_zero`, `Group.growthRegime_heisenbergGroup_int`, `Group.growthRegime_lamplighter`, `Group.growthRegime_freeGroup_two`: five-way algebraic and word-growth separation across the five canonical finitely generated model groups.

**Sources**: [Mann 2012](https://openalex.org/W605774583), *How Groups Grow*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Wolf 1968](https://doi.org/10.4310/jdg/1214428658), *Growth of finitely generated solvable groups and curvature of Riemannian manifolds*; [Bass 1972](https://doi.org/10.1112/plms/s3-25.4.603), *The Degree of Polynomial Growth of Finitely Generated Nilpotent Groups*; [Gromov 1981](https://doi.org/10.1007/bf02698687), *Groups of polynomial growth and expanding maps (with an appendix by Jacques Tits)*


### Weighted-Degree Multivariate Polynomials, Discrete Antiderivatives, and Graded Parts

`PaperLib.GroupTheory.Growth.WeightedPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Growth/WeightedPoly.lean) · 49 public theorems · 8 definitions · 1,020 lines

This module develops an elementary toolkit on `MvPolynomial σ ℚ` supporting the construction of Hall multiplication polynomials on finitely generated torsion-free nilpotent groups and their associated graded Carnot group laws.

**Main declarations**

- `PaperLib.GroupTheory.Growth.HasWeightedDeg`: predicate stating that every monomial in the support of `p : MvPolynomial σ ℚ` has weighted degree at most `D` under `wt : σ → ℕ`.
- `PaperLib.GroupTheory.Growth.hasWeightedDeg_bind₁` and `PaperLib.GroupTheory.Growth.hasWeightedDeg_bind₁_drop`: weighted-degree bounds under polynomial substitution, including degree drops when a distinguished subset of variables is weight-dropped.
- `PaperLib.GroupTheory.Growth.mvPoly_eq_of_nat_eval`: two polynomials in `MvPolynomial σ ℚ` (with `[Finite σ]`) agreeing on all `ℕ`-valued inputs are equal.
- `PaperLib.GroupTheory.Growth.poly_int_of_nat_eval`: a univariate polynomial `p : Polynomial ℚ` taking integer values on all `ℕ` takes integer values on all `ℤ`.
- `PaperLib.GroupTheory.Growth.discreteAntideriv`: explicit discrete antiderivative on `MvPolynomial (Option σ) ℚ` increasing weighted degree by `wt none`.
- `PaperLib.GroupTheory.Growth.topWeightedPart` and `PaperLib.GroupTheory.Growth.topWeightedPart_bind₁`: homogeneous top weighted-degree component and its compatibility with substitution.

**Sources**: [Segal 1983](https://doi.org/10.1017/cbo9780511565953), *Polycyclic Groups*


