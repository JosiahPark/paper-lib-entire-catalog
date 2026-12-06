# Analytic Minimal Model

Area `PaperLib.AlgebraicGeometry.AnalyticMinimalModel` of DeepMind's PaperLib: 6 modules, 295 public theorems, 68 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ExtremalContraction` | 66 | Extremal Rays, Cone Thresholds, Contraction Exact Sequences, and Flip Sign Laws |
| `HigherDirectImage` | 39 | Module Sheaves, Higher Direct Images on Locally Ringed Spaces, and Kawamata–Viehweg Twists |
| `LogDiscrepancy` | 84 | Dlt Truncations, Valuation Discrepancies, Tie-Breaking, and Proper Shrinking |
| `ScalingSequence` | 44 | Elementary MMP Steps, Picard Rank Descent, and Ample Scaling Sequences |
| `ShokurovPolytope` | 16 | Shokurov's Rational Polytope Theorem and Strict Convex Decompositions |
| `SteinGermRing` | 46 | Holomorphic Hulls, Stein Manifolds, and Subset Germ Section Rings |

### Extremal Rays, Cone Thresholds, Contraction Exact Sequences, and Flip Sign Laws

`PaperLib.AlgebraicGeometry.AnalyticMinimalModel.ExtremalContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticMinimalModel/ExtremalContraction.lean) · 66 public theorems · 9 definitions · 805 lines

Extremal contractions in the minimal model program are governed by extremal rays of the cone of curves exposed by supporting nef functionals and by short exact sequences relating relative Néron–Severi spaces across contractions and flips.

**Main declarations**

- `PointedCone.IsExtremalRayGen`, `PointedCone.IsExtremalRay`, `PointedCone.IsSupportingFunctional`: extremal ray generators, extremal rays, and supporting functionals on pointed cones, with `PointedCone.hull_singleton_smul_of_pos`, `PointedCone.isExtremalRayGen_iff_forall_add_mem`, and `PointedCone.IsSupportingFunctional.isFaceOf`.
- `PointedCone.supportingThreshold_unique_and_pos`, `PointedCone.forall_nonneg_add_smul_iff_le`, `PointedCone.polyhedral_neg_cone_threshold_attainment`, `PointedCone.isSupportingFunctional_moriCone_of_mem_nefCone`: supporting threshold uniqueness, polyhedral $D$-negative cone threshold attainment, and Kleiman–Mori cone duality bridge.
- `TauCeti.AlgebraicGeometry.IsExtremalRayContractionSeq`, `TauCeti.AlgebraicGeometry.ExtremalContractionKind`, `TauCeti.AlgebraicGeometry.MmpStepKind.toExtremalContractionKind`: contraction exact sequences and three-way extremal contraction classification.
- `TauCeti.AlgebraicGeometry.IsExtremalRayContractionSeq.existsUnique_mem_nef_pull_eq`, `TauCeti.AlgebraicGeometry.IsExtremalRayContractionSeq.finrank_add_one_eq`, `TauCeti.AlgebraicGeometry.IsExtremalRayContractionSeq.divisorialSplittingEquiv`, `TauCeti.AlgebraicGeometry.IsExtremalRayContractionSeq.finrank_eq_of_common_base`, `TauCeti.AlgebraicGeometry.IsExtremalRayContractionSeq.flip_scalar_neg_and_opposite_sign`, `TauCeti.AlgebraicGeometry.logDiscrepancy_le_and_lt_iff_mem_support`: nef descent, Picard rank drop, divisorial splitting, small-flip sign law, and common-resolution discrepancy monotonicity.
- `PointedCone.finTwoQuadrantCone`, `PointedCone.isExtremalRayGen_finTwoQuadrantCone_e0`, `PointedCone.not_isExtremalRayGen_finTwoQuadrantCone_diag`, `TauCeti.AlgebraicGeometry.isExtremalRayContractionSeq_finTwo`, `TauCeti.AlgebraicGeometry.not_isExtremalRayContractionSeq_finTwo_sameCoord`: nontrivial positive and negative witnesses on `Fin 2 → ℝ`.

**Sources**: [Matsuki 2002](https://doi.org/10.1007/978-1-4757-5602-9), *Introduction to the Mori Program*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Mori 1982](https://doi.org/10.2307/2007050), *Threefolds Whose Canonical Bundles Are Not Numerically Effective*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*


### Module Sheaves, Higher Direct Images on Locally Ringed Spaces, and Kawamata–Viehweg Twists

`PaperLib.AlgebraicGeometry.AnalyticMinimalModel.HigherDirectImage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticMinimalModel/HigherDirectImage.lean) · 39 public theorems · 15 definitions · 707 lines

Let $f : Y \to X$ be a morphism of locally ringed spaces. While Mathlib develops the abelian category `Scheme.Modules` of sheaves of $\mathcal{O}_X$-modules and its pushforward functoriality for schemes, complex analytic geometry and the analytic minimal model program require the full Grothendieck abelian category of sheaves of $\mathcal{O}_X$-modules, enough injectives, right derived higher direct image functors $R^q f_*$, and stalk-level exactness criteria directly on arbitrary locally ringed spaces.

**Main declarations**

- `AlgebraicGeometry.LocallyRingedSpace.ringCatSheaf`: the underlying sheaf of `RingCat`s of a locally ringed space `X`.
- `AlgebraicGeometry.LocallyRingedSpace.Modules`: the Grothendieck abelian category of sheaves of $\mathcal{O}_X$-modules on `X`, equipped with `instEnoughInjectivesModules`.
- `AlgebraicGeometry.LocallyRingedSpace.Hom.pushforwardModule`, `AlgebraicGeometry.LocallyRingedSpace.Hom.higherDirectImage`, `AlgebraicGeometry.LocallyRingedSpace.Hom.higherDirectImageZeroIso`: module pushforward $f_*$, higher direct images $R^q f_*$, and the degree-zero canonical isomorphism $R^0 f_* \cong f_*$.
- `AlgebraicGeometry.LocallyRingedSpace.modulePresheaf`, `AlgebraicGeometry.LocallyRingedSpace.moduleHomPresheaf`, `AlgebraicGeometry.LocallyRingedSpace.moduleStalk`, `AlgebraicGeometry.LocallyRingedSpace.moduleStalkMap`: underlying abelian presheaves, stalks, and induced stalk homomorphisms of $\mathcal{O}_X$-modules.
- `AlgebraicGeometry.LocallyRingedSpace.Hom.isZero_higherDirectImage_of_isIso`, `AlgebraicGeometry.LocallyRingedSpace.Hom.epi_pushforwardModule_of_shortExact_of_isZero_r1`, `AlgebraicGeometry.LocallyRingedSpace.isLocallySurjective_of_epi_modules`, `AlgebraicGeometry.LocallyRingedSpace.surjective_moduleStalkMap_of_epi`, `AlgebraicGeometry.LocallyRingedSpace.Hom.surjective_stalk_pushforward_of_isZero_r1`: vanishing of higher direct images along isomorphisms, epimorphism of $f_*$ on short exact sequences with $R^1 f_* = 0$, local surjectivity, and stalkwise surjectivity.
- `TauCeti.AlgebraicGeometry.RelQLinearEquiv`: relative $\mathbb{Q}$-linear equivalence of $\mathbb{Q}$-Weil divisors modulo a submodule `triv`.
- `TauCeti.AlgebraicGeometry.exists_pnat_smul_eq_toRatWeilDivisor`: positive-integer denominator clearing from `RatWeilDivisor` to `WeilDivisor`.
- `TauCeti.AlgebraicGeometry.RelQLinearEquiv.pairing_eq`, `TauCeti.AlgebraicGeometry.RelQLinearEquiv.nonneg_iff`: invariance of $\mathbb{R}$-linear curve pairings and nonnegativity across `RelQLinearEquiv`.
- `TauCeti.AlgebraicGeometry.relQLinearEquiv_neg_smul_excess_sub_twist`: the crepant Kawamata–Viehweg twist identity in relative $\mathbb{Q}$-Weil divisor calculus.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Cartan & Eilenberg 1956, *Homological Algebra*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár 1986](https://doi.org/10.2307/1971351), *Higher Direct Images of Dualizing Sheaves I*; [Kawamata 1982](https://doi.org/10.1007/bf01456407), *A generalization of Kodaira-Ramanujam's vanishing theorem*


### Dlt Truncations, Valuation Discrepancies, Tie-Breaking, and Proper Shrinking

`PaperLib.AlgebraicGeometry.AnalyticMinimalModel.LogDiscrepancy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticMinimalModel/LogDiscrepancy.lean) · 84 public theorems · 16 definitions · 1,025 lines

Flags: 4 formalization caveats

Given an $\mathbb{R}$-Weil divisor $D \in \mathrm{Div}_{\mathbb{R}}(P)$ on a point type $P$, the coefficientwise rounding operations $\lfloor D \rfloor$, $\lceil D \rceil$, and $\{D\}$ extend those on $\mathbb{Q}$-Weil divisors, while the dlt truncation $D^{\le 1}$ (`minOnePart`), excess part $D - D^{\le 1}$ (`excessPart`), and reduced coefficient-one part $D^{= 1}$ (`eqOnePart`) canonically decompose $D$ into subboundary, strictly-above-$1$, and reduced components.

**Main declarations**

- `TauCeti.AlgebraicGeometry.RealWeilDivisor.floor`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.roundUp`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.fract`: coefficientwise floor, round-up, and fractional part of an $\mathbb{R}$-Weil divisor, compatible with $\mathbb{Z}$- and $\mathbb{Q}$-Weil divisor embeddings.
- `TauCeti.AlgebraicGeometry.RealWeilDivisor.minOnePart`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.excessPart`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.eqOnePart`: dlt truncation $D^{\le 1}$, excess part $D - D^{\le 1}$, and reduced coefficient-one part $D^{= 1}$, with subboundary, support, rationality, and boundary-subtraction characterizations.
- `TauCeti.AlgebraicGeometry.logDiscrepancy`, `TauCeti.AlgebraicGeometry.IsLogCanonicalOn`, `TauCeti.AlgebraicGeometry.IsKltOn`, `TauCeti.AlgebraicGeometry.IsPltExceptional`, `TauCeti.AlgebraicGeometry.IsDivisorialLogTerminalOn`, `TauCeti.AlgebraicGeometry.IsDltOn`: valuation log discrepancies and regional (sub-)lc, (sub-)klt, plt, and dlt predicates, with monotonicity, affine-combination, convexity, and snc-locus comparison laws.
- `TauCeti.AlgebraicGeometry.excessPart_eq_zero_iff_forall_logDiscrepancy_nonneg`, `TauCeti.AlgebraicGeometry.exc_eq_empty_and_excessPart_eq_zero_of_klt`: crepant dlt blow-up excess-vanishing characterization of log canonicity and klt smallness.
- `TauCeti.AlgebraicGeometry.exists_rat_plt_tie_breaking`: rational plt tie-breaking perturbation isolating a distinguished log canonical place $e_0 \in S$.
- `TauCeti.AlgebraicGeometry.exists_open_superset_isLogCanonicalOn_of_isClosedMap`, `TauCeti.AlgebraicGeometry.exists_open_superset_isKltOn_of_isClosedMap`, `TauCeti.AlgebraicGeometry.exists_open_superset_isDivisorialLogTerminalOn_of_isClosedMap`, `TauCeti.AlgebraicGeometry.exists_polynomialPolyhedron_isKltOn`: open-neighborhood and polynomial-polyhedron shrinking along closed maps.
- `TauCeti.AlgebraicGeometry.finTwoCoordMult`, `TauCeti.AlgebraicGeometry.finTwoHalfDivisor`, `TauCeti.AlgebraicGeometry.finTwoBoundaryOneZero`, `TauCeti.AlgebraicGeometry.finTwoExcessDivisor`: concrete two-component positive and negative singularity examples on `RealWeilDivisor (Fin 2)`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18810-7), *Positivity in Algebraic Geometry II*; [Fujino 2017](https://doi.org/10.2969/msjmemoirs/035010000), *Foundations of the Minimal Model Program*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*


### Elementary MMP Steps, Picard Rank Descent, and Ample Scaling Sequences

`PaperLib.AlgebraicGeometry.AnalyticMinimalModel.ScalingSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticMinimalModel/ScalingSequence.lean) · 44 public theorems · 8 definitions · 648 lines

Flags: 1 formalization caveat

Each step of a minimal model program (MMP) with scaling of an ample or nef divisor is either a divisorial contraction (decreasing the relative Picard rank by $1$) or a small flip (preserving the relative Picard rank). Because the relative Picard rank is a natural number, only finitely many divisorial contractions can occur along any MMP sequence, so every infinite MMP sequence eventually consists exclusively of small flips with stabilized Picard rank.

**Main declarations**

- `TauCeti.AlgebraicGeometry.MmpStepKind`, `TauCeti.AlgebraicGeometry.MmpStepKind.picardRankRel`: elementary MMP step kinds (`divisorial` vs `smallFlip`) and their Picard rank transition law.
- `TauCeti.AlgebraicGeometry.prevScalingThreshold`, `TauCeti.AlgebraicGeometry.IsScalingChamberSequence`: previous scaling threshold ($t_{-1} = 1$, $t_{i-1}$ for $i \ge 1$) and dependent nef-cone scaling chamber predicate across MMP stages.
- `TauCeti.AlgebraicGeometry.card_divisorial_add_picardRank_eq`, `TauCeti.AlgebraicGeometry.card_divisorial_le_picardRank_zero`, `TauCeti.AlgebraicGeometry.antitone_picardRank_of_picardRankRel`, `TauCeti.AlgebraicGeometry.exists_smallFlip_tail`: exact divisorial contraction count and eventual stabilization to a pure small-flip tail.
- `TauCeti.AlgebraicGeometry.neg_pairing_below_threshold`, `TauCeti.AlgebraicGeometry.flippedRay_pos_below_threshold`, `TauCeti.AlgebraicGeometry.IsLogCanonicalOn.of_logDiscrepancy_le`, `TauCeti.AlgebraicGeometry.IsKltOn.of_logDiscrepancy_le`, `TauCeti.AlgebraicGeometry.IsPltExceptional.of_logDiscrepancy_le`, `TauCeti.AlgebraicGeometry.ne_logDiscrepancy_of_strict_step`: opposite-sign flipped ray positivity, singularity transfer under discrepancy monotonicity, and no-cycling asymmetry.
- `TauCeti.AlgebraicGeometry.IsScalingChamberSequence.eq_sInf`, `TauCeti.AlgebraicGeometry.IsScalingChamberSequence.exists_tendsto`, `TauCeti.AlgebraicGeometry.IsScalingChamberSequence.exists_chamber_index_of_tendsto_zero`, `TauCeti.AlgebraicGeometry.IsScalingChamberSequence.exists_chamber_index_of_eq_zero`, `TauCeti.AlgebraicGeometry.not_exists_moriFiberRay_of_mem_pseudoEff`, `TauCeti.AlgebraicGeometry.not_exists_moriFiberRay_of_iterated_pushforward`, `TauCeti.AlgebraicGeometry.isPltExceptional_stage_of_lt_prevScalingThreshold`: infimum formula, monotone convergence, chamber selection, Mori-fiber exclusion, and active-stage plt preservation.
- `TauCeti.AlgebraicGeometry.finTwoEffectiveCone`, `TauCeti.AlgebraicGeometry.geomHalfThreshold`, `TauCeti.AlgebraicGeometry.isScalingChamberSequence_finTwoGeom`, `TauCeti.AlgebraicGeometry.not_isScalingChamberSequence_const_two`: nontrivial geometric scaling chamber witnesses on `RealWeilDivisor (Fin 2)`.

**Sources**: [Matsuki 2002](https://doi.org/10.1007/978-1-4757-5602-9), *Introduction to the Mori Program*; [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*; [Birkar, Cascini, Hacon & McKernan 2009](https://doi.org/10.1090/s0894-0347-09-00649-3), *Existence of minimal models for varieties of log general type*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*


### Shokurov's Rational Polytope Theorem and Strict Convex Decompositions

`PaperLib.AlgebraicGeometry.AnalyticMinimalModel.ShokurovPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticMinimalModel/ShokurovPolytope.lean) · 16 public theorems · 3 definitions · 789 lines

Given a finite system of rational linear equations and inequalities $A v \ge b$ with $A \in M_{\kappa \times \iota}(\mathbb{Q})$ and $b \in \mathbb{Q}^\kappa$, any real solution $v \in \mathbb{R}^\iota$ lies in the open convex hull of finitely many rational solutions $x_1, \dots, x_q \in \mathbb{Q}^\iota$ preserving all active equations $(A v)_i = b_i$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.exists_rat_solution_of_exists_real_solution`: descent of solvability for rational linear systems in finitely many variables from $\mathbb{R}$ to $\mathbb{Q}$.
- `TauCeti.AlgebraicGeometry.exists_rat_basis_real_ker`: finite $\mathbb{Q}$-basis spanning the real kernel of a rational linear system in finitely many variables.
- `TauCeti.AlgebraicGeometry.exists_strictConvexCombination_rat_of_rationalPolyhedron`: Shokurov's rational polyhedron strict convex hull theorem preserving all active equalities.
- `TauCeti.AlgebraicGeometry.logDiscrepancy_finset_combo`, `TauCeti.AlgebraicGeometry.IsLogCanonicalOn.finset_combo`, `TauCeti.AlgebraicGeometry.exists_open_inter_isLogCanonicalOn_finset_combo`: finite convex combination identities and open-neighborhood stability for `logDiscrepancy` and `IsLogCanonicalOn`.
- `TauCeti.AlgebraicGeometry.exists_ratWeilDivisor_strictConvex_decomp_isLogCanonicalOn`, `TauCeti.AlgebraicGeometry.exists_ratWeilDivisor_strictConvex_decomp_isLogCanonicalOn_set`: Shokurov rational polytope strict convex decomposition for effective $\mathbb{R}$-Weil divisors preserving support, rational Cartier equations, and pointwise or regional log canonicity.
- `TauCeti.AlgebraicGeometry.finTwoCoordMultQ`, `TauCeti.AlgebraicGeometry.finTwoCoordMult_toRealWeilDivisor`, `TauCeti.AlgebraicGeometry.finTwoIrrationalBoundary`, `TauCeti.AlgebraicGeometry.exists_ratWeilDivisor_decomp_finTwoIrrationalBoundary`, `TauCeti.AlgebraicGeometry.not_exists_rat_solution_sqrt_two`: concrete nontrivial positive and sharpness witnesses on `RealWeilDivisor (Fin 2)` and `Fin 1 → ℝ`.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kollár & Kovács 2013](https://doi.org/10.1017/cbo9781139547895), *Singularities of the Minimal Model Program*; [Shokurov 1993](https://doi.org/10.1070/im1993v040n01abeh001862), *3-fold log flips*; [Fujino 2017](https://doi.org/10.2969/msjmemoirs/035010000), *Foundations of the Minimal Model Program*; [Birkar 2011](https://doi.org/10.1515/crelle.2011.062), *On existence of log minimal models II*


### Holomorphic Hulls, Stein Manifolds, and Subset Germ Section Rings

`PaperLib.AlgebraicGeometry.AnalyticMinimalModel.SteinGermRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AnalyticMinimalModel/SteinGermRing.lean) · 46 public theorems · 17 definitions · 972 lines

This module develops uniform function-family hulls (`AlgebraicGeometry.uniformHolomorphicHull`), bridges global holomorphic hulls on $\mathbb{C}^n$ with polynomial hulls (`TauCeti.polynomialHull`), defines Stein complex manifolds (`AlgebraicGeometry.IsSteinManifold`) together with positive Stein witnesses ($\mathbb{C}^n$ and open polydiscs) and negative geometric obstructions (compact connected complex manifolds and the Hartogs--Kontinuitätssatz punctured plane $\mathbb{C}^2 \setminus \{0\}$), and constructs filtered colimit germ section rings $\mathcal{O}_X(K)$ along arbitrary subsets $K \subseteq X$ (`TopCat.Presheaf.subsetSectionRing`), establishing their singleton stalk isomorphism, open-subspace restriction isomorphism, and Noetherianity at points of boundaryless complex manifolds.

**Main declarations**

- `AlgebraicGeometry.uniformHolomorphicHull`: the uniform hull of a subset `K : Set X` with respect to a family `F : Set (X → ℂ)` of complex-valued functions.
- `AlgebraicGeometry.globalHolomorphicFunctions`: the family of global holomorphic (`MDifferentiable`) functions `M → ℂ` on a complex charted space `M`.
- `AlgebraicGeometry.uniformHolomorphicHull_mvPolynomial_eq_polynomialHull`: identification of the uniform hull with respect to multivariate polynomials on `ι → ℂ` with `TauCeti.polynomialHull`.
- `AlgebraicGeometry.IsSteinManifold`: Stein complex manifold predicate requiring `T2Space`, `SecondCountableTopology`, holomorphic convexity, global holomorphic point separation, and local holomorphic immersions into `ℂⁿ`.
- `AlgebraicGeometry.isSteinManifold_pi_complex`, `AlgebraicGeometry.isSteinManifold_openBall_pi_complex`: Steinness of `ℂⁿ` and of open polydiscs in `ℂⁿ`.
- `AlgebraicGeometry.not_isSteinManifold_of_compactSpace`, `AlgebraicGeometry.not_isSteinManifold_puncturedComplexPlane2`: non-Steinness of nontrivial compact preconnected complex manifolds and of `ℂ² \ {0}`.
- `TopCat.Presheaf.SubsetOpenNhds`, `TopCat.Presheaf.subsetSectionRing`: the poset of open neighborhoods of a subset `K : Set X` and the filtered colimit commutative ring of sections near `K`, with germ maps `TopCat.Presheaf.subsetSectionGerm` and contravariant restriction morphisms `TopCat.Presheaf.subsetSectionMap`.
- `TopCat.Presheaf.subsetSectionRingSingletonIso`, `TopCat.Presheaf.subsetSectionRingRestrictIso`: canonical ring isomorphisms identifying `F.subsetSectionRing {x}` with the stalk `F.stalk x` and identifying subset section rings of an open-subspace restriction with subset section rings along the ambient image.
- `AlgebraicGeometry.isNoetherianRing_subsetSectionRing_singleton`: Noetherianity of singleton subset section rings on finite-dimensional boundaryless complex manifolds.

**Sources**: [Hörmander 1973](https://doi.org/10.1016/s0924-6509(08)x7016-3), *An Introduction to Complex Analysis in Several Variables*; [Gunning & Rossi 2009](https://doi.org/10.1090/chel/368), *Analytic Functions of Several Complex Variables*; [Grauert & Remmert 2004](https://doi.org/10.1007/978-3-642-18921-0), *Theory of Stein Spaces*; [Grauert & Remmert 1984](https://doi.org/10.1007/978-3-642-69582-7), *Coherent Analytic Sheaves*


