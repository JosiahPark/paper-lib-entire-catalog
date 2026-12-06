# Divisor

Area `PaperLib.AlgebraicGeometry.Divisor` of DeepMind's PaperLib: 23 modules, 1,081 public theorems, 272 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EffectiveCartierDivisor/PrimeFactorization` | 13 | Global Prime Factorization of Effective Cartier Divisors on Locally Factorial Schemes |
| `EffectiveCartierDivisor/Regularity` | 8 | Pointwise Regularity Ascent Along Effective Cartier Divisors |
| `HeightPositivityInterop/NeronTateMovingNumericalBridge` | 76 | Moving-Part Nefness, Height Leading Terms, and Sublevel Counting Bridges |
| `MovingFixed` | 92 | Linear Systems, Moving and Fixed Parts, and Involution Parity |
| `Numerical` | 99 | Numerical Equivalence Scalar Extensions, Dual Nef Cones, and Kleiman–Snapper Polynomials |
| `Numerical/Monodromy` | 40 | Pullback Homotopies, Sequential Monodromy Chains, and Monodromy Breakup |
| `Numerical/TraceTest` | 31 | Subset Traces, Affine-Linear Trace Submodules, and the Algebraic Trace Test |
| `Numerical/WitnessSet` | 46 | Scheme-Theoretic Witness Sets, Base-Change Slices, and Adapted Linear Projections |
| `Pullback/Cartier` | 15 | Dominant Pullback of Integral Cartier Divisors |
| `Pullback/RatCartier` | 30 | Rational and Real Cartier Divisors, Flatness, and Clearing Denominators |
| `Pullback/RatWeil` | 67 | Rational and Real Weil Divisors, Boundaries, and Rounding Calculus |
| `VarietyDivisor/CanonicalDivisor` | 14 | Canonical Sheaves, Divisor-Sheaf Restriction, and Canonical Divisors $K_X$ |
| `VarietyDivisor/LinearSystems` | 64 | Linear Systems, Projective Bundles, and the Scheme-Theoretic Plücker Embedding |
| `VarietyDivisor/PicardNeronSeveri` | 103 | Algebraic and Numerical Equivalence, Néron–Severi Groups, and Positivity Cones |
| `VarietyDivisor/RamificationDivisors` | 28 | Scheme-Theoretic Ramification Divisors, Tame Ramification Divisors, and Branch Divisors |
| `VarietyDivisor/RationalMaps` | 27 | Dominant Rational Maps, Function-Field Equivalence, Birationality, and Degree |
| `VarietyDivisor/SteinFactorization` | 20 | Finite Morphism Degree, Scheme-Theoretic Stein Factorization, and Variety Normalization |
| `VarietyDivisor/Varieties` | 72 | Normal Varieties, Non-Regular and Non-Smooth Loci, and First Jet Bundles |
| `VarietyDivisor/WeilQCartier` | 87 | $\mathbb{Q}$-Cartier Divisors, Cartier Index, Push-Pull Calculus, and $\mathbb{Q}$-Factoriality |
| `WeilBezoutInterop/PrincipalOrderBezoutBridge` | 57 | Principal Divisors, Weil Class Groups, and Plane Bézout Intersection Cycles |
| `WeilCartier/Comparison` | 35 | Weil–Cartier Comparison on Normal and Locally Factorial Schemes |
| `WeilCartier/Hartogs` | 21 | Algebraic Hartogs' Principle and Normal Cartier Gluing |
| `WeilCartier/Localization` | 36 | Open Restriction of Weil Divisors and Nagata Localization |

### Global Prime Factorization of Effective Cartier Divisors on Locally Factorial Schemes

`PaperLib.AlgebraicGeometry.Divisor.EffectiveCartierDivisor.PrimeFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/EffectiveCartierDivisor/PrimeFactorization.lean) · 13 public theorems · 1 definitions · 345 lines

On an integral locally Noetherian scheme `X` whose local rings are unique factorization domains (for instance, any regular integral locally Noetherian scheme of arbitrary Krull dimension), every codimension-one point `η : CodimensionOnePoint X` defines a prime effective Cartier ideal sheaf `primeIdeal η := vanishingIdeal (closure {η})` whose associated Weil divisor is `WeilDivisor.ofPoint η`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Divisor.primeIdeal`: the vanishing ideal sheaf of `closure {η}` for a codimension-one point `η`.

**Main results**

- `PaperLib.AlgebraicGeometry.Divisor.primeIdeal_def`, `PaperLib.AlgebraicGeometry.Divisor.toCartierDivisor_pow`, `PaperLib.AlgebraicGeometry.Divisor.toCartierDivisor_prod`.
- `PaperLib.AlgebraicGeometry.Divisor.isEffectiveCartier_primeIdeal`, `PaperLib.AlgebraicGeometry.Divisor.toWeilDivisor_primeIdeal`, `PaperLib.AlgebraicGeometry.Divisor.exists_isEffectiveCartier_toWeilDivisor_eq`, `PaperLib.AlgebraicGeometry.Divisor.isEffectiveCartier_eq_prod_primeIdeal`, `PaperLib.AlgebraicGeometry.Divisor.isEffectiveCartier_le_iff_toWeilDivisor_le`.
- Regular-scheme specializations (`isEffectiveCartier_primeIdeal_of_isRegular`, `toWeilDivisor_primeIdeal_of_isRegular`, `exists_isEffectiveCartier_toWeilDivisor_eq_of_isRegular`, `isEffectiveCartier_eq_prod_primeIdeal_of_isRegular`, `isEffectiveCartier_le_iff_toWeilDivisor_le_of_isRegular`).

**Literature-linked results**

- *theorem, exact match* — Global prime factorization and order-reversing Weil–Cartier correspondence on locally factorial and regular schemes. (13 declarations; Hartshorne 1977; Matsumura 1987)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Pointwise Regularity Ascent Along Effective Cartier Divisors

`PaperLib.AlgebraicGeometry.Divisor.EffectiveCartierDivisor.Regularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/EffectiveCartierDivisor/Regularity.lean) · 8 public theorems · 3 definitions · 308 lines

On any locally Noetherian scheme `X`, if `I : X.IdealSheafData` is an effective Cartier divisor with closed subscheme `ι : I.subscheme ⟶ X` and `y : I.subscheme` is a point whose stalk `𝒪_{I.subscheme, y}` is a regular local ring, then the ambient stalk `𝒪_{X, ι(y)}` is also a regular local ring; equivalently, `ι '' I.subscheme.regularLocus ⊆ X.regularLocus`. This sharpens the global regularity ascent of `TauCeti.AlgebraicGeometry.EffectiveCartierDivisor.Regular` to a purely pointwise statement: regularity is not required at any other point of the divisor.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Divisor.coordLineIdealSheaf`: the coordinate-line ideal sheaf `V(Y)` on `𝔸²_ℚ = Spec ℚ[X][Y]`.

**Main results**

- `IsEffectiveCartier.isRegularLocalRing_stalk_of_isRegularLocalRing_subscheme` (in `PaperLib.AlgebraicGeometry.Divisor`): pointwise stalk regularity ascent from `I.subscheme` to `X`.
- `PaperLib.AlgebraicGeometry.Divisor.IsEffectiveCartier.image_regularLocus_subscheme_subset`: regular-locus image inclusion `I.subschemeι '' I.subscheme.regularLocus ⊆ X.regularLocus`.
- `IsEffectiveCartier.isRegularLocalRing_stalk_of_exists_regular_subscheme` (in `PaperLib.AlgebraicGeometry.Divisor`): support-point formulation of pointwise regularity ascent.
- `PaperLib.AlgebraicGeometry.Divisor.coordLineIdealSheaf_def`, `PaperLib.AlgebraicGeometry.Divisor.isEffectiveCartier_coordLineIdealSheaf`, `PaperLib.AlgebraicGeometry.Divisor.instNonemptySubschemeCoordLineIdealSheaf`, `PaperLib.AlgebraicGeometry.Divisor.isRegular_subscheme_coordLineIdealSheaf`, `PaperLib.AlgebraicGeometry.Divisor.isRegularLocalRing_stalk_coordLineIdealSheaf`, and `PaperLib.AlgebraicGeometry.Divisor.exists_effectiveCartier_on_regular_not_isRegular`: positive and converse-failure examples.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Moving-Part Nefness, Height Leading Terms, and Sublevel Counting Bridges

`PaperLib.AlgebraicGeometry.Divisor.HeightPositivityInterop.NeronTateMovingNumericalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/HeightPositivityInterop/NeronTateMovingNumericalBridge.lean) · 76 public theorems · 9 definitions · 1,178 lines

Flags: 1 formalization caveat

This module connects divisor-theoretic moving-and-fixed decompositions and numerical equivalence (`PaperLib.AlgebraicGeometry.Divisor.MovingFixed`, `PaperLib.AlgebraicGeometry.Divisor.Numerical`) with Néron–Tate canonical heights and Northcott sublevel finiteness (`TauCeti.AlgebraicGeometry.EllipticCurve.CanonicalHeight.Basic`, `Mathlib.NumberTheory.Height.NumberField`), under standard Lean axioms.

**Main definitions**

- `AlgebraicGeometry.EllipticDivisorInterop.realNumericalClass`: canonical real numerical class `(1 : ℝ) ⊗ₜ[ℤ] TauCeti.leftNumericalQuotientMk b D`.
- `AlgebraicGeometry.EllipticDivisorInterop.heightLeadingTerm`, `AlgebraicGeometry.EllipticDivisorInterop.descendHeightLeadingTerm`, `AlgebraicGeometry.EllipticDivisorInterop.descendHeightLeadingTermHom`: quadratic height leading term `lim_{n → ∞} h D (n • P) / n^2` and its descent to `TauCeti.LeftNumericalQuotient b`.
- `AlgebraicGeometry.EllipticDivisorInterop.degreePairing`, `AlgebraicGeometry.EllipticDivisorInterop.degreeDivisorHeight`: degree pairing on Weil divisors and degree-weighted naive height on an elliptic curve.

**Main results**

- `AlgebraicGeometry.EllipticDivisorInterop.movingPart_isNef_numerical_bridge`: moving parts of linear systems lie in `TauCeti.nefCone b C` under numerical triviality of principal divisors and geometric avoidance positivity (with Mori-cone duality and complete linear system transfers).
- `AlgebraicGeometry.EllipticDivisorInterop.numericalEquiv_preserves_heightLeadingTerm`: height families additive up to `O(1)` in divisors and sub-quadratic on `TauCeti.leftRadical b` have numerically invariant leading terms, specializing to elliptic curves over number fields.
- `AlgebraicGeometry.EllipticDivisorInterop.fixedMoving_decomp_additive_bounds`, `AlgebraicGeometry.EllipticDivisorInterop.northcott_sublevel_ncard_le_of_le_add`, `AlgebraicGeometry.EllipticDivisorInterop.northcott_iff_of_abs_sub_le`: additive `O(1)` moving-fixed bounds, complete linear system height bounds, and monotone Northcott / `ncard` counting transfers.
- Concrete non-vacuity witnesses on `WeilDivisor.natSwapOrderSystem`, `TauCeti.fstIntPairing`, `TauCeti.CurveX3SubX.curve ℚ`, and `ℤ`-valued quadratic heights with `O(1)`/`O(n)` perturbations.

**Sources**: [Bombieri & Gubler 2001](https://doi.org/10.1017/cbo9780511542879), *Heights in Diophantine Geometry*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*; [Kawamata 1998](https://doi.org/10.1353/ajm.1998.0038), *Subadjunction of log canonical divisors, II*


### Linear Systems, Moving and Fixed Parts, and Involution Parity

`PaperLib.AlgebraicGeometry.Divisor.MovingFixed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/MovingFixed.lean) · 92 public theorems · 13 definitions · 957 lines

Flags: 1 formalization caveat

Given a family `Λ : Set (WeilDivisor X)` of formal Weil divisors on a point type `X`, its *fixed part* `WeilDivisor.fixedPart Λ` is the coefficientwise greatest lower bound of `Λ` whenever `Λ` is nonempty and bounded below (and `0` otherwise). Subtracting `fixedPart Λ` from a reference divisor `D` and from each member of `Λ` yields the *moving part* `WeilDivisor.movingPart D Λ = D - fixedPart Λ` and the *canonical moving system* `WeilDivisor.movingSystem Λ = (· - fixedPart Λ) '' Λ`. Relative to any `WeilDivisor.OrderSystem X G`, every nonempty linear system `Λ ⊆ S.completeLinearSystem D` admits a unique decomposition `D = M + Z` into a moving divisor `M` and an effective fixed divisor `Z` whose residual family `(· - Z) '' Λ` is mobile (free of fixed components). On an integral Noetherian scheme `X` whose codimension-one local rings are discrete valuation rings, mobility of a linear system `Λ ⊆ (OrderSystem.ofScheme X).completeLinearSystem D` implies that at each codimension-one point `y` some nonzero global section `s ∈ SchemeWeilDivisor.sections D ⊤` attains exact order `-D(y)`.

**Main declarations**

- `WeilDivisor.IsEffectiveSystem`: predicate for nonempty families of effective Weil divisors.
- `WeilDivisor.fixedPart`, `WeilDivisor.residualSystem`, `WeilDivisor.movingSystem`, `WeilDivisor.movingPart`, `WeilDivisor.IsMobileSystem`: canonical fixed part, residual translate, canonical moving system, moving divisor, and mobility (freedom from fixed components).
- `WeilDivisor.OrderSystem.IsLinearSystem`, `WeilDivisor.OrderSystem.IsMovingFixedDecomposition`: linear subsystems `Λ ⊆ S.completeLinearSystem D` and moving-and-fixed decompositions `D = M + Z`.
- `WeilDivisor.OrderSystem.isMovingFixedDecomposition_movingPart_fixedPart`, `WeilDivisor.OrderSystem.IsMovingFixedDecomposition.unique`, `WeilDivisor.OrderSystem.fixedPart_completeLinearSystem_add_le`, `WeilDivisor.OrderSystem.add_movingPart_completeLinearSystem_le`: existence and uniqueness of moving-and-fixed decompositions, subadditivity of fixed parts, and superadditivity of moving parts for complete linear systems.
- `SchemeWeilDivisor.exists_mem_sections_top_ord_add_coeff_eq_zero`: codimension-one base-component vanishing via global sections of `𝒪_X(D)` for mobile linear systems on integral Noetherian schemes regular in codimension one.
- `WeilDivisor.IsBalanced`, `WeilDivisor.balancedSubgroup`, `WeilDivisor.symmetrize`: permutation-balanced Weil divisors, their additive subgroup, and symmetrization `D + σ • D`.
- `Finsupp.even_sum_of_involutive`, `WeilDivisor.IsBalanced.even_degree_of_involutive`, `WeilDivisor.IsBalanced.two_dvd_degree_of_involutive`: orbit-pair even parity for finitely supported sums and `σ`-balanced Weil divisors under involutions free on the support.
- `WeilDivisor.natSwapOrderSystem`, `WeilDivisor.intReflectPerm`: concrete `[Nontrivial]` witnesses on `ℕ` and `ℤ` for mobile vs. non-mobile systems, nonzero moving and fixed parts, and sharpness of fixed-point freeness for involution degree parity.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kawamata 1998](https://doi.org/10.1353/ajm.1998.0038), *Subadjunction of log canonical divisors, II*; [Kawamata 1997](https://doi.org/10.1090/conm/207/02721), *Subadjunction of log canonical divisors for a subvariety of codimension 2*


### Numerical Equivalence Scalar Extensions, Dual Nef Cones, and Kleiman–Snapper Polynomials

`PaperLib.AlgebraicGeometry.Divisor.Numerical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Numerical.lean) · 99 public theorems · 23 definitions · 1,110 lines

Given a $\mathbb{Z}$-bilinear pairing $b : L \to_{\mathbb{Z}} M \to_{\mathbb{Z}} \mathbb{Z}$ between additive commutative groups $L$ and $M$, `TauCeti.LeftNumericalQuotient` and `TauCeti.RightNumericalQuotient` form the integral numerical quotients $L / \mathrm{rad}_L(b)$ and $M / \mathrm{rad}_R(b)$. This module develops $\mathbb{Q}$- and $\mathbb{R}$-scalar extensions of numerical quotients (Néron–Severi spaces), dual Mori and nef cones, curve-family specialization on `TauCeti.AlgebraicGeometry.LineBundleClass`, projection-formula pullback, dual-basis Künneth splitting, $k$-ary multilinear descent, and multivariate Kleiman–Snapper numerical polynomials.

**Main declarations**

- `TauCeti.ratLeftNumericalPairing`, `TauCeti.realLeftNumericalPairing`, `TauCeti.ratDivPairing`, `TauCeti.realDivPairing`, `TauCeti.ratDivQuotientEquiv`, `TauCeti.realDivQuotientEquiv`, `TauCeti.ratToRealLeftNumericalEquiv`: $\mathbb{Q}$/$\mathbb{R}$-extended pairings, unconditional non-degeneracy, and intrinsic divisor-quotient equivalences.
- `TauCeti.rank_rat_leftNumericalQuotient_eq_rank_real`, `TauCeti.finrank_rat_leftNumericalQuotient_eq_finrank_real`, `TauCeti.finrank_int_leftNumericalQuotient_eq_finrank_real`: Picard rank identities.
- `TauCeti.moriCone`, `TauCeti.nefCone`, `TauCeti.nefCone_eq_dual_moriCone`, `TauCeti.AlgebraicGeometry.LineBundleClass.curveFamilyPairing`, `TauCeti.AlgebraicGeometry.LineBundleClass.tmul_inv_mk_toInvertibleSheaf_mem_nefCone`: dual Mori and nef cones and curve-family specialization to `LineBundleClass`.
- `TauCeti.pullbackLeftNumericalMap`, `TauCeti.pullbackLeftNumericalMap_injective`, `TauCeti.kunnethLeftNumericalEquiv`, `TauCeti.IsLeftNumericalInvariant`, `TauCeti.descendLeftNumericalMultilinear`: projection-formula pullback, dual-basis Künneth equivalence, and unique $k$-ary multilinear descent.
- `MvPolynomial.homogMultiIndices`, `MvPolynomial.leMultiIndices`, `MvPolynomial.snapperHomogPoly`, `MvPolynomial.snapperPoly`, `MvPolynomial.projectiveSnapperPoly`, `MvPolynomial.funext_natCast`, `MvPolynomial.funext_intCast`, `MvPolynomial.tendsto_eval_snapperPoly_div_pow`, `MvPolynomial.exists_nat_eval_snapperPoly_pos`: Kleiman–Snapper polynomials and ray positivity.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*


### Pullback Homotopies, Sequential Monodromy Chains, and Monodromy Breakup

`PaperLib.AlgebraicGeometry.Divisor.Numerical.Monodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Numerical/Monodromy.lean) · 40 public theorems · 5 definitions · 463 lines

Given a family locus `V ⊆ X × U` over a parameter target `U` and a base map `g : T → U`, the set-theoretic pullback homotopy `PaperLib.AlgebraicGeometry.pullbackHomotopy g V` cuts out the locus of pairs `(x, t) ∈ X × T` satisfying `(x, g t) ∈ V`. Alongside contravariant base-change and Boolean lattice functoriality of pullback homotopies, this module develops (under standard Lean axioms) the ascending chain of sequential monodromy subgroups `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup`, proper-subgroup monodromy deficiency (`PaperLib.AlgebraicGeometry.IsDeficientMonodromyGroup`), superset generation sandwiches (`PaperLib.AlgebraicGeometry.closure_image_eq_of_subset`), pairwise disjoint witness set partitions (`PaperLib.AlgebraicGeometry.IsWitnessSetPartition`), component-stabilizer permutation subgroups (`PaperLib.AlgebraicGeometry.componentStabilizerSubgroup`), degree additivity across components, and monodromy breakup orbit confinement and exact component-orbit characterizations.

**Main definitions**

- `PaperLib.AlgebraicGeometry.pullbackHomotopy`: set-theoretic pullback homotopy locus `{(x, t) ∈ X × T | (x, g t) ∈ V}`.
- `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup`: subgroup generated by the first `i` monodromy elements `{σ j | j < i}`.
- `PaperLib.AlgebraicGeometry.IsDeficientMonodromyGroup`: proper monodromy subgroup predicate `𝒢 < ⊤`.
- `PaperLib.AlgebraicGeometry.IsWitnessSetPartition`: pairwise disjoint decomposition `W = ⋃ i, Wcomp i`.
- `PaperLib.AlgebraicGeometry.componentStabilizerSubgroup`: subgroup of permutations stabilizing each component `Wcomp i`.

**Main results**

- `PaperLib.AlgebraicGeometry.pullbackHomotopy_fiber_eq`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_comp`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_id`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_empty`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_univ`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_mono`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_union`, `PaperLib.AlgebraicGeometry.pullbackHomotopy_inter`: fiber, contravariant functoriality, monotonicity, and Boolean lattice laws for pullback homotopies.
- `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup_zero`, `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup_succ`, `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup_mono`, `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup_le_iff`, `PaperLib.AlgebraicGeometry.iSup_sequentialMonodromySubgroup`, `PaperLib.AlgebraicGeometry.eq_top_of_sequentialMonodromySubgroup_eq_top`, `PaperLib.AlgebraicGeometry.sequentialMonodromySubgroup_lt_top_of_isDeficientMonodromyGroup`, `PaperLib.AlgebraicGeometry.closure_image_eq_of_subset`: lattice recurrence, stabilization to `Subgroup.closure (Set.range σ)`, deficiency obstruction, and superset generation sandwich.
- `PaperLib.AlgebraicGeometry.IsWitnessSetPartition.subset`, `PaperLib.AlgebraicGeometry.IsWitnessSetPartition.eq_of_mem`, `PaperLib.AlgebraicGeometry.IsWitnessSetPartition.existsUnique_mem`, `PaperLib.AlgebraicGeometry.IsWitnessSetPartition.ncard_eq_sum`: unique component membership and `Set.ncard` degree additivity across witness set partitions.
- `PaperLib.AlgebraicGeometry.mulAction_orbit_closure_mono`, `PaperLib.AlgebraicGeometry.mulAction_orbit_subset_component_of_closure`, `PaperLib.AlgebraicGeometry.mulAction_orbit_eq_component_iff`: orbit monotonicity, monodromy breakup orbit confinement, and transitivity criterion for recovering each component.

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Sommese & Wampler 2005](https://doi.org/10.1142/5763), *The Numerical Solution of Systems of Polynomials Arising in Engineering and Science*; [Bates, Hauenstein, Sommese & Wampler 2013](https://doi.org/10.1137/1.9781611972702), *Numerically Solving Polynomial Systems with Bertini*; [Sommese, Verschelde & Wampler 2001](https://doi.org/10.1007/978-94-010-1011-5_16), *Using monodromy to decompose solution sets of polynomial systems into irreducible components*; [Leykin & Verschelde 2009](https://doi.org/10.1504/ijcse.2009.027001), *Decomposing solution sets of polynomial systems: a new parallel monodromy breakup algorithm*


### Subset Traces, Affine-Linear Trace Submodules, and the Algebraic Trace Test

`PaperLib.AlgebraicGeometry.Divisor.Numerical.TraceTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Numerical/TraceTest.lean) · 31 public theorems · 8 definitions · 916 lines

In numerical algebraic geometry, the affine-linear trace test of Sommese, Verschelde, and Wampler characterizes unions of irreducible witness components inside a finite witness set slice $W = \bigsqcup_{i \in I} W_i$ by tracking how the sum/centroid $\sum_{w \in S} w(t)$ varies along a one-parameter pencil $t \in R$. For algebraic subvarieties over $\mathbb{C}$ under a generic parallel linear slice, algebraic geometry ensures that each irreducible component's trace is affine-linear while proper nonempty subsets and non-component unions fail affine-linearity.

**Main definitions**

- `PaperLib.AlgebraicGeometry.subsetTrace`: trace path $t \mapsto \sum_{w \in S} w_t(w, t)$ of a finite subset $S \subseteq \alpha$ along a tracked family $w_t : \alpha \to R \to E$.
- `PaperLib.AlgebraicGeometry.IsAffineLinearTrace`: predicate asserting $f(t) = t \cdot a + b$ for some $a, b \in E$.
- `PaperLib.AlgebraicGeometry.affineLinearTraceSubmodule`: the $R$-submodule of `R → E` consisting of affine-linear trace paths over a commutative semiring $R$.
- `PaperLib.AlgebraicGeometry.IsGenericTraceFamily`: quotient-independence generic trace-test predicate on a pairwise disjoint family of witness components $\{W_i\}_{i \in I}$.

**Main results**

- `PaperLib.AlgebraicGeometry.subsetTrace_empty`, `PaperLib.AlgebraicGeometry.subsetTrace_singleton`, `PaperLib.AlgebraicGeometry.subsetTrace_union_disjoint`, `PaperLib.AlgebraicGeometry.subsetTrace_sdiff`: empty, singleton, disjoint-union, and set-difference identities for subset traces.
- `PaperLib.AlgebraicGeometry.isAffineLinearTrace_zero`, `PaperLib.AlgebraicGeometry.isAffineLinearTrace_const`, `PaperLib.AlgebraicGeometry.IsAffineLinearTrace.add`, `PaperLib.AlgebraicGeometry.IsAffineLinearTrace.neg`, `PaperLib.AlgebraicGeometry.IsAffineLinearTrace.sub`, `PaperLib.AlgebraicGeometry.IsAffineLinearTrace.smul`, `PaperLib.AlgebraicGeometry.isAffineLinearTrace_sum`: closure of affine-linear traces under module operations and arbitrary finite sums.
- `PaperLib.AlgebraicGeometry.eq_and_eq_of_forall_smul_add_eq`, `PaperLib.AlgebraicGeometry.isAffineLinearTrace_iff_eq_sub_smul_add`: uniqueness of slope and intercept coefficients and finite-difference characterization $f(t) = t \cdot (f(1) - f(0)) + f(0)$.
- `PaperLib.AlgebraicGeometry.isAffineLinearTrace_coe_affineMap`, `PaperLib.AlgebraicGeometry.isAffineLinearTrace_iff_exists_affineMap`: equivalence between `PaperLib.AlgebraicGeometry.IsAffineLinearTrace` and bundled affine maps `R →ᵃ[R] E`.
- `PaperLib.AlgebraicGeometry.isGenericTraceFamily_of_linearIndependent_mkQ`, `PaperLib.AlgebraicGeometry.isGenericTraceFamily_of_linearIndependent_mkQ_ring`, `PaperLib.AlgebraicGeometry.IsGenericTraceFamily.eq_on_component_of_sum_zsmul_mkQ_eq_zero`, `PaperLib.AlgebraicGeometry.isGenericTraceFamily_iff_forall_zsmul_eq_on_component`: single-representative and characteristic-zero ring criteria and choice-free kernel equivalence for `PaperLib.AlgebraicGeometry.IsGenericTraceFamily`.
- `PaperLib.AlgebraicGeometry.IsGenericTraceFamily.subset_of_mem_of_isAffineLinearTrace`, `PaperLib.AlgebraicGeometry.IsGenericTraceFamily.subset_and_isAffineLinearTrace_iff`, `PaperLib.AlgebraicGeometry.IsGenericTraceFamily.isAffineLinearTrace_subsetTrace_iff`, `PaperLib.AlgebraicGeometry.IsGenericTraceFamily.existsUnique_subset_biUnion`, `PaperLib.AlgebraicGeometry.IsGenericTraceFamily.minimal_nonempty_isAffineLinearTrace_iff`: component-union characterizations, unique index-set recovery, and minimal nonempty component recovery.

**Sources**: [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Sommese & Wampler 2005](https://doi.org/10.1142/5763), *The Numerical Solution of Systems of Polynomials Arising in Engineering and Science*


### Scheme-Theoretic Witness Sets, Base-Change Slices, and Adapted Linear Projections

`PaperLib.AlgebraicGeometry.Divisor.Numerical.WitnessSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Numerical/WitnessSet.lean) · 46 public theorems · 7 definitions · 573 lines

This module develops scheme-theoretic witness sets and witness supersets cut out by pairs of closed immersions into an ambient scheme $A$, compatibility with scheme-theoretic intersections $V \times_A L$, base-change pullbacks along arbitrary scheme morphisms $f : B \longrightarrow A$, fiber transport along pullback homotopy families $A \times_U T$, closed-point hyperplane slices on the affine line $\mathrm{Spec}(K[X])$ over an arbitrary field $K$, coordinate witness sets and degree-fiber decompositions, and adapted block-matrix image witness sections over semirings and rings.

**Main declarations**

- `AlgebraicGeometry.IsSchemeWitnessSet`, `AlgebraicGeometry.IsSchemeWitnessSuperset`, `AlgebraicGeometry.IsSchemeWitnessSet.eq_of_isSchemeWitnessSet`, `AlgebraicGeometry.IsSchemeWitnessSet.degree_unique`, `AlgebraicGeometry.IsSchemeWitnessSet.isSchemeWitnessSuperset`, `AlgebraicGeometry.IsSchemeWitnessSet.isClosed_of_isClosed`, `AlgebraicGeometry.isSchemeWitnessSuperset_inter_of_subset`, `AlgebraicGeometry.IsSchemeWitnessSuperset.closure_image_eq`: scheme-theoretic witness sets and supersets cut out by closed immersions, uniqueness, Zariski closedness, and monodromy subgroup generation.
- `AlgebraicGeometry.IsSchemeWitnessSuperset.subset_range_pullback`, `AlgebraicGeometry.IsSchemeWitnessSet.eq_range_pullback_of_eq_range`, `AlgebraicGeometry.IsSchemeWitnessSuperset.preimage`, `AlgebraicGeometry.IsSchemeWitnessSet.preimage`, `AlgebraicGeometry.IsSchemeWitnessSet.preimage_of_injOn`, `AlgebraicGeometry.Scheme.image_inter_preimage_pullback_singleton`, `AlgebraicGeometry.Scheme.image_preimage_pullback_singleton`: fiber-product range identities, stability of witness sets and supersets under base change, and pullback homotopy fiber transport.
- `AlgebraicGeometry.affineLinePointImmersion`, `AlgebraicGeometry.affineLineClosedPoint`, `AlgebraicGeometry.instIsClosedImmersionAffineLinePointImmersion`, `AlgebraicGeometry.range_affineLinePointImmersion`, `AlgebraicGeometry.affineLineClosedPoint_injective`, `AlgebraicGeometry.affineLineClosedPoint_inj`, `AlgebraicGeometry.nontrivial_spec_polynomial_of_field`, `AlgebraicGeometry.isSchemeWitnessSet_affineLine`, `AlgebraicGeometry.not_isSchemeWitnessSet_affineLine_ne`: closed-point evaluation slices and `[Nontrivial]` non-vacuity/non-tautology witnesses on $\mathrm{Spec}(K[X])$.
- `AlgebraicGeometry.IsWitnessSet`, `AlgebraicGeometry.IsWitnessSuperset`, `AlgebraicGeometry.IsWitnessSet.eq_mul_of_ncard_fiber_eq`, `AlgebraicGeometry.imageWitnessSection`, `AlgebraicGeometry.adaptedTopMatrix_mulVec`, `AlgebraicGeometry.ker_adaptedTopMatrix_eq_preimage`, `AlgebraicGeometry.imageWitnessSection_eq`, `AlgebraicGeometry.imageWitnessSection_eq_inter_preimage_zero`: coordinate witness sets, degree-fiber cardinality decomposition, and adapted linear-projection sections.

**Sources**: [Sommese & Wampler 2005](https://doi.org/10.1142/5763), *The Numerical Solution of Systems of Polynomials Arising in Engineering and Science*; [Cox, Little & O'Shea 1997](https://doi.org/10.1007/978-1-4757-2693-0), *Ideals, varieties, and algorithms - an introduction to computational algebraic geometry and commutative algebra*; [Sommese, Verschelde & Wampler 2001](https://doi.org/10.1007/978-94-010-1011-5_16), *Using monodromy to decompose solution sets of polynomial systems into irreducible components*; [Leykin & Verschelde 2009](https://doi.org/10.1504/ijcse.2009.027001), *Decomposing solution sets of polynomial systems: a new parallel monodromy breakup algorithm*


### Dominant Pullback of Integral Cartier Divisors

`PaperLib.AlgebraicGeometry.Divisor.Pullback.Cartier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Pullback/Cartier.lean) · 15 public theorems · 6 definitions · 625 lines

Let $f : X \to Y$ be a dominant morphism between integral schemes. Because $f$ sends the generic point of $X$ to the generic point of $Y$, its function-field pullback $f^* : K(Y) \to K(X)$ carries regular units on $U \subseteq Y$ to regular units on $f^{-1}(U)$, allowing local rational equations of a Cartier divisor $D$ on $Y$ to glue uniquely in $\mathcal{K}_X^\times / \mathcal{O}_X^\times$ to the dominant Cartier pullback $f^* D$. We prove contravariant functoriality on $\mathrm{Cart}$ and $\mathrm{CaCl}$, compatibility with principal and effective divisors, and the canonical sheaf and Picard isomorphism $f^* \mathcal{O}_Y(D) \cong \mathcal{O}_X(f^* D)$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.existsUnique_pullback`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.pullback`, `Scheme.CartierDivisor.pullback_restrict_of_restrict_eq_rationalUnitClass`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.eq_pullback_iff`: existence, uniqueness, and local equation characterization of the dominant Cartier pullback homomorphism `CartierDivisor Y →+ CartierDivisor X`.
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.IsLocalEquationAt.pullback`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.pullback_id`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.pullback_comp`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.pullback_principalCartierDivisor`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.IsEffective.pullback`: functoriality and compatibility with local equations, principal divisors, and effectivity.
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.ClassGroup.pullback`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.ClassGroup.pullback_divisorClass`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.ClassGroup.pullback_id`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.ClassGroup.pullback_comp`: induced dominant pullback on the Cartier class group $\mathrm{CaCl}(Y) \to \mathrm{CaCl}(X)$.
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.pullbackSheafIso`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.toLineBundleClass_pullback`: sheaf and Picard comparison $f^* \mathcal{O}_Y(D) \cong \mathcal{O}_X(f^* D)$.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*; [Bartolo, Martín-Morales & Ortigas-Galindo 2014](https://doi.org/10.1142/s0129167x14501006), *Cartier and Weil divisors on varieties with quotient singularities*


### Rational and Real Cartier Divisors, Flatness, and Clearing Denominators

`PaperLib.AlgebraicGeometry.Divisor.Pullback.RatCartier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Pullback/RatCartier.lean) · 30 public theorems · 13 definitions · 463 lines

We define the $\mathbb{Q}$- and $\mathbb{R}$-vector spaces of rational and real Cartier divisors $\mathrm{Cart}_{\mathbb{Q}}(X) = \mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{Cart}(X)$ and $\mathrm{Cart}_{\mathbb{R}}(X) = \mathbb{R} \otimes_{\mathbb{Z}} \mathrm{Cart}(X)$ on an integral scheme $X$, construct their functorial dominant pullbacks and $\mathbb{Z}$-flatness injectivity of the extended cycle maps, establish clearing denominators for $\mathbb{Q}$-linear equivalence, and record concrete non-degenerate witnesses on $\mathrm{Spec}\,\mathbb{Q} \to \mathrm{Spec}\,\mathbb{Z}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor`, `TauCeti.AlgebraicGeometry.Scheme.RealCartierDivisor`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.toRatCartierDivisor`, `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.toRealCartierDivisor`: scalar extensions $\mathbb{Q} \otimes_{\mathbb{Z}} \mathrm{Cart}(X)$ and $\mathbb{R} \otimes_{\mathbb{Z}} \mathrm{Cart}(X)$.
- `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.pullback`, `TauCeti.AlgebraicGeometry.Scheme.RealCartierDivisor.pullback`: functorial dominant pullbacks (`pullback_id`, `pullback_comp`).
- `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.principalLinearMap`, `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.IsQLinearEquiv`, `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.isQLinearEquiv_tmul_one_iff`: $\mathbb{Q}$-linear equivalence, invariance under dominant pullback, and clearing denominators.
- `TauCeti.AlgebraicGeometry.Scheme.RatCartierDivisor.toWeilDivisorLinearMap`, `TauCeti.AlgebraicGeometry.Scheme.RealCartierDivisor.toWeilDivisorLinearMap`, `Scheme.RatCartierDivisor.toWeilDivisorLinearMap_injective_of_injective`, `Scheme.RealCartierDivisor.toWeilDivisorLinearMap_injective_of_injective`: $\mathbb{Q}$- and $\mathbb{R}$-extended cycle homomorphisms and injectivity via $\mathbb{Z}$-flatness.
- `TauCeti.AlgebraicGeometry.specRatToSpecInt`, `TauCeti.AlgebraicGeometry.specIntTwoUnit`, `TauCeti.AlgebraicGeometry.specIntTwoDivisor`, `TauCeti.AlgebraicGeometry.instNontrivialCartierDivisorSpecInt`: concrete non-degenerate witnesses on $\mathrm{Spec}\,\mathbb{Z}$ and $\mathrm{Spec}\,\mathbb{Q} \to \mathrm{Spec}\,\mathbb{Z}$.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*; [Bartolo, Martín-Morales & Ortigas-Galindo 2014](https://doi.org/10.1142/s0129167x14501006), *Cartier and Weil divisors on varieties with quotient singularities*


### Rational and Real Weil Divisors, Boundaries, and Rounding Calculus

`PaperLib.AlgebraicGeometry.Divisor.Pullback.RatWeil` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/Pullback/RatWeil.lean) · 67 public theorems · 18 definitions · 534 lines

We develop $\mathbb{Q}$- and $\mathbb{R}$-Weil divisors on arbitrary point types and on schemes (`CodimensionOnePoint X`), together with canonical order-reflecting embeddings $\mathrm{Div}(P) \hookrightarrow \mathrm{Div}_{\mathbb{Q}}(P) \hookrightarrow \mathrm{Div}_{\mathbb{R}}(P)$, coefficientwise floor, round-up, fractional-part, and reduced-part operations, boundary/subboundary/reduced predicates, and concrete non-degenerate witnesses on $\mathbb{N}$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.RatWeilDivisor`, `TauCeti.AlgebraicGeometry.RealWeilDivisor`, `TauCeti.AlgebraicGeometry.SchemeRatWeilDivisor`, `TauCeti.AlgebraicGeometry.SchemeRealWeilDivisor`: $\mathbb{Q}$- and $\mathbb{R}$-Weil divisors.
- `TauCeti.AlgebraicGeometry.WeilDivisor.toRatWeilDivisor`, `TauCeti.AlgebraicGeometry.RatWeilDivisor.toRealWeilDivisor`, `TauCeti.AlgebraicGeometry.WeilDivisor.toRealWeilDivisor`: canonical embeddings with injectivity and order reflection (`toRatWeilDivisor_le_iff`, `toRealWeilDivisor_le_iff`).
- `TauCeti.AlgebraicGeometry.WeilDivisor.reducedPart`, `TauCeti.AlgebraicGeometry.RatWeilDivisor.floor`, `TauCeti.AlgebraicGeometry.RatWeilDivisor.roundUp`, `TauCeti.AlgebraicGeometry.RatWeilDivisor.fract`: rounding and reduced-part calculus (`roundUp_neg`, `floor_neg`, `floor_add_toRatWeilDivisor`, `roundUp_add_toRatWeilDivisor`, `toRatWeilDivisor_floor_add_fract`, `isBoundary_fract`, `floor_mono`, `roundUp_mono`, `reducedPart_idem`).
- `TauCeti.AlgebraicGeometry.RatWeilDivisor.IsBoundary`, `TauCeti.AlgebraicGeometry.RatWeilDivisor.IsSubboundary`, `TauCeti.AlgebraicGeometry.RatWeilDivisor.IsReducedDivisor`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.IsBoundary`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.IsSubboundary`, `TauCeti.AlgebraicGeometry.RealWeilDivisor.IsReducedDivisor`: boundary, subboundary, and reduced divisor predicates.
- `TauCeti.AlgebraicGeometry.natHalfSpike`: concrete non-degenerate witness on $\mathbb{N}$.

**Sources**: [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*; [Kawamata 1997](https://doi.org/10.1090/conm/207/02721), *Subadjunction of log canonical divisors for a subvariety of codimension 2*


### Canonical Sheaves, Divisor-Sheaf Restriction, and Canonical Divisors $K_X$

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.CanonicalDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/CanonicalDivisor.lean) · 14 public theorems · 5 definitions · 794 lines

This module develops canonical-divisor theory on smooth and normal Noetherian integral schemes, proved unconditionally under standard Lean axioms inside `namespace PaperLib.AlgebraicGeometry.Divisor`:

1. **Open-restriction compatibility of divisor sheaves**: canonical isomorphisms `(Scheme.rationalFunctions X).restrict U.ι ≅ Scheme.rationalFunctions U.toScheme` and `(SchemeWeilDivisor.sheaf D).restrict U.ι ≅ SchemeWeilDivisor.sheaf (D|_U)` for every nonempty open subscheme $U \subseteq X$ of a locally Noetherian normal integral scheme, together with their section-level and inclusion-commutativity characterizations and local principality of any Weil divisor whose divisorial sheaf is invertible.
2. **Existence, uniqueness, and open restriction of canonical divisors**: existence, local principality, Cartier index `1`, and linear-equivalence uniqueness of canonical divisors on smooth Noetherian integral schemes; reduction to the smooth locus and codimension-$\ge 2$ existence and uniqueness on normal Noetherian integral schemes (hence over any perfect field); and open-subscheme permanence `isCanonicalDivisor_restrictOpen`.
3. **Affine and projective examples**: `0` is a canonical divisor on `Spec K[X]` over any field `K`, with concrete examples on $\mathrm{Spec}\,\mathbb{Q}[X]$ and $\mathbb{P}^1_{\mathbb{Q}}$ distinguishing trivial from nontrivial canonical classes.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Divisor.restrictRationalFunctionsIso`: canonical isomorphism `(Scheme.rationalFunctions X).restrict U.ι ≅ Scheme.rationalFunctions U.toScheme` for a nonempty open subscheme $U \subseteq X$ of an integral scheme.
- `PaperLib.AlgebraicGeometry.Divisor.restrictSheafIsoSheafRestrictOpen`: canonical isomorphism `(SchemeWeilDivisor.sheaf D).restrict U.ι ≅ SchemeWeilDivisor.sheaf (D|_U)` for a Weil divisor $D$ on a locally Noetherian normal integral scheme $X$.

**Main results**

- `PaperLib.AlgebraicGeometry.Divisor.rationalFunctionsEquiv_restrictRationalFunctionsIso_hom_app` and `PaperLib.AlgebraicGeometry.Divisor.restrictSheafIsoSheafRestrictOpen_hom_comp_sheafι`: compatibility of the open-restriction isomorphisms with function fields and inclusions into rational-function sheaves.
- `PaperLib.AlgebraicGeometry.Divisor.isLocallyPrincipal_of_nonempty_iso_invertibleSheaf`: on a normal Noetherian integral scheme, a Weil divisor whose divisorial sheaf is invertible is locally principal.
- `PaperLib.AlgebraicGeometry.Divisor.exists_isCanonicalDivisor_of_smooth`, `PaperLib.AlgebraicGeometry.Divisor.isLocallyPrincipal_of_isCanonicalDivisor_of_smooth`, `PaperLib.AlgebraicGeometry.Divisor.cartierIndex_eq_one_of_isCanonicalDivisor_of_smooth`, and `PaperLib.AlgebraicGeometry.Divisor.linearlyEquivalent_of_isCanonicalDivisor_of_smooth`: existence, local principality, Cartier index `1`, and uniqueness up to linear equivalence on smooth Noetherian integral schemes.
- `PaperLib.AlgebraicGeometry.Divisor.isCanonicalDivisor_iff_restrictOpen_smoothLocus`, `PaperLib.AlgebraicGeometry.Divisor.exists_isCanonicalDivisor_of_normal`, `PaperLib.AlgebraicGeometry.Divisor.linearlyEquivalent_of_isCanonicalDivisor`, `PaperLib.AlgebraicGeometry.Divisor.exists_isCanonicalDivisor_of_perfectField`, `PaperLib.AlgebraicGeometry.Divisor.linearlyEquivalent_of_isCanonicalDivisor_of_perfectField`, and `PaperLib.AlgebraicGeometry.Divisor.isCanonicalDivisor_restrictOpen`: smooth-locus reduction, existence and uniqueness on normal schemes with codimension-$\ge 2$ non-smooth locus (in particular over any perfect field), and open restriction of canonical divisors.
- `PaperLib.AlgebraicGeometry.Divisor.isCanonicalDivisor_zero_spec_polynomial`: `0` is a canonical divisor on `Spec K[X]` over any field `K`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*; [Kawamata 1997](https://doi.org/10.1090/conm/207/02721), *Subadjunction of log canonical divisors for a subvariety of codimension 2*


### Linear Systems, Projective Bundles, and the Scheme-Theoretic Plücker Embedding

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.LinearSystems` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/LinearSystems.lean) · 64 public theorems · 35 definitions · 1,399 lines

Unconditional projective algebraic geometry under standard Lean axioms:

1. Sub-linear systems $V \subseteq \Gamma(X, \mathcal{L})$, base loci, projective dimension, and Cartier divisor sub-linear systems (`PaperLib.AlgebraicGeometry.LinearSystem`).
2. Base-point-free morphisms `toProj` / `toProjectiveSpace` and rational maps on integral schemes.
3. Projective bundle tautological surjection $\pi^*\mathcal{E} \twoheadrightarrow \mathcal{O}(1)$, twisting pullback under `projectiveBundleMapOfEpi`, and $\mathbb{P}_R(M) \cong \mathrm{Gr}(1, M)$ (`PaperLib.AlgebraicGeometry.Scheme`).
4. Scheme-theoretic Plücker closed immersion `pluckerMorphism R n k` (`PaperLib.Module.Grassmannian`) and computations on $\mathbb{P}^1_{\mathbb{Q}}$ and $\mathrm{Gr}(2, \mathbb{Q}^4)$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.LinearSystem.nonBaseOpen`, `baseLocus`, `IsBasePointFree`, `projectiveDim`, `divisorsOfSubspace`, and `projectivizationEquivDivisorsOfSubspace`.
- `PaperLib.AlgebraicGeometry.LinearSystem.toProj`, `toProjectiveSpace`, `toProjRationalMap`, and `toProjectiveSpaceRationalMap`.
- `PaperLib.AlgebraicGeometry.Scheme.projectiveBundleTautologicalHom` and `PaperLib.AlgebraicGeometry.Scheme.projectiveBundleSpecIsoGrassmannianOne`.
- `PaperLib.Module.Grassmannian.pluckerMorphism` and `plucker_quadric_two_four`.

**Main results**

- `PaperLib.AlgebraicGeometry.LinearSystem.isClosed_baseLocus` and `isBasePointFree_iff_nonBaseOpen_eq_top`.
- `PaperLib.AlgebraicGeometry.LinearSystem.pullbackTwistingIsoOfToProj` and `pullbackTwistingIsoOfToProjectiveSpace`.
- `PaperLib.AlgebraicGeometry.Scheme.projectiveBundleMapOfEpiTwistingSheafIso`.
- `PaperLib.Module.Grassmannian.isClosedImmersion_pluckerMorphism` and `plucker_quadric_two_four`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Orlov 1993](https://doi.org/10.1070/im1993v041n01abeh002182), *Projective bundles, monoidal transformations, and derived categories of coherent sheaves*


### Algebraic and Numerical Equivalence, Néron–Severi Groups, and Positivity Cones

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.PicardNeronSeveri` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/PicardNeronSeveri.lean) · 103 public theorems · 33 definitions · 1,394 lines

Develops algebraic equivalence $\mathrm{Pic}^0_{\mathrm{alg}}(X)$, the contravariant Néron–Severi group $\mathrm{NS}(X)$, numerical spaces $N^1(X)_{\mathbb{Z}/\mathbb{Q}/\mathbb{R}}$ and $N_1(X)_{\mathbb{Z}/\mathbb{R}}$ on `LineBundleClass.oneCycleIntersectionPairing`, the surjection $\mathrm{NS}(X) \twoheadrightarrow N^1(X)_{\mathbb{Z}}$, positivity cones with Mori duality, and computations and separating witnesses on $\mathbb{P}^1_k$, under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.NeronSeveri.DirectlyAlgEquiv`, `picAlgZero`, `NeronSeveriGroup`, `neronSeveriMk`, and `IsAlgebraicallyEquivalent`.
- `PaperLib.AlgebraicGeometry.NeronSeveri.oneCycleIntersectionBilin`, `numEquivSubgroup`, `N1Int`, `N1Rat`, `N1Real`, `N1CurveInt`, `N1CurveReal`, and `IsNumericallyEquivalent`.
- `PaperLib.AlgebraicGeometry.NeronSeveri.moriCone`, `nefCone`, `veryAmpleCone`, `ampleCone`, `semiampleCone`, `effectiveCone`, `pseudoeffectiveCone`, and `bigCone`.

**Main results**

- `PaperLib.AlgebraicGeometry.NeronSeveri.neronSeveriMk_surjective` and `ker_neronSeveriMk`.
- `PaperLib.AlgebraicGeometry.NeronSeveri.neronSeveriProjectiveLineEquiv`, `n1IntProjectiveLineEquiv`, and `n1RealProjectiveLineEquiv`.
- `PaperLib.AlgebraicGeometry.NeronSeveri.projectiveLine_twisting_one_mem_cones`, `projectiveLine_twisting_zero_mem_and_notMem_ampleCone`, and `projectiveLine_twisting_neg_one_notMem_nef_and_effective`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*


### Scheme-Theoretic Ramification Divisors, Tame Ramification Divisors, and Branch Divisors

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.RamificationDivisors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/RamificationDivisors.lean) · 28 public theorems · 8 definitions · 861 lines

This module develops the scheme-theoretic ramification divisor, tame ramification divisor, and branch divisors for morphisms locally of finite type on Noetherian integral schemes, proved unconditionally under standard Lean axioms inside `namespace PaperLib.AlgebraicGeometry.Divisor`:

1. **Stalk length of relative differentials**: `differentialsStalkLength f x` defines `length_{𝒪_{X,x}}((Ω¹_{X/Y})_x)` at codimension-one points `x ∈ X^{(1)}`, guarded against `⊤`-to-`0` collapse by `isFiniteLength_differentials_stalk` when `f` is locally of finite type and generically unramified on a Noetherian integral scheme, together with support and ramification-index characterizations.
2. **Ramification, tame ramification, and branch divisors**: `ramificationDivisor`, `tameRamificationDivisor`, `branchDivisor`, and `tameBranchDivisor`, with coefficient formulas, effectivity, support characterizations, vanishing for formally unramified/unramified/étale morphisms, preservation of generic unramifiedness under composition, and the tame tower formula `R_{f ≫ g, tame} = R_{f, tame} + f^*(R_{g, tame})`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Divisor.differentialsStalkLength`: local `𝒪_{X,x}`-module length (as a natural number) of the stalk `(Ω¹_{X/Y})_x` at a codimension-one point `x ∈ X^{(1)}`.
- `PaperLib.AlgebraicGeometry.Divisor.ramificationDivisor`: scheme-theoretic ramification divisor `R_f = ∑_{x ∈ X^{(1)}} length_{𝒪_{X,x}}((Ω¹_{X/Y})_x) · [x]`.
- `PaperLib.AlgebraicGeometry.Divisor.tameRamificationDivisor`: tame ramification divisor `R_{f, tame} = ∑_{x ∈ X^{(1)}, coht(f(x)) = 1} (e_x(f) - 1) · [x]`.
- `PaperLib.AlgebraicGeometry.Divisor.branchDivisor`: branch divisor `B_f = f_*(R_f)`.
- `PaperLib.AlgebraicGeometry.Divisor.tameBranchDivisor`: tame branch divisor `B_{f, tame} = f_*(R_{f, tame})`.

**Main results**

- `PaperLib.AlgebraicGeometry.Divisor.isFiniteLength_differentials_stalk`: finite length of `(Ω¹_{X/Y})_x` at codimension-one points under generic unramifiedness on a Noetherian integral scheme.
- `PaperLib.AlgebraicGeometry.Divisor.differentialsStalkLength_pos_iff_mem_differentialSupport` and `PaperLib.AlgebraicGeometry.Divisor.finite_codimOne_differentialSupport`: positivity on the differential support and finiteness of `X^{(1)} ∩ supp(Ω¹_{X/Y})`.
- `PaperLib.AlgebraicGeometry.Divisor.ramificationIdxAt_eq_one_of_notMem_differentialSupport`: trivial ramification index outside `f.differentialSupport`.
- `PaperLib.AlgebraicGeometry.Divisor.coeff_ramificationDivisor`, `PaperLib.AlgebraicGeometry.Divisor.ramificationDivisor_nonneg`, `PaperLib.AlgebraicGeometry.Divisor.support_ramificationDivisor`, and `PaperLib.AlgebraicGeometry.Divisor.ramificationDivisor_eq_zero_of_formallyUnramified`: coefficients, effectivity, support, and vanishing of `R_f`.
- `PaperLib.AlgebraicGeometry.Divisor.coeff_tameRamificationDivisor`, `PaperLib.AlgebraicGeometry.Divisor.tameRamificationDivisor_nonneg`, `PaperLib.AlgebraicGeometry.Divisor.support_tameRamificationDivisor`, and `PaperLib.AlgebraicGeometry.Divisor.tameRamificationDivisor_eq_zero_of_formallyUnramified`: coefficients, effectivity, support, and vanishing of `R_{f, tame}`.
- `PaperLib.AlgebraicGeometry.Divisor.branchDivisor_nonneg`, `PaperLib.AlgebraicGeometry.Divisor.tameBranchDivisor_nonneg`, `PaperLib.AlgebraicGeometry.Divisor.branchDivisor_eq_zero_of_unramified`, `PaperLib.AlgebraicGeometry.Divisor.tameBranchDivisor_eq_zero_of_unramified`, and `PaperLib.AlgebraicGeometry.Divisor.support_branchDivisor`: effectivity, vanishing, and support of `B_f` and `B_{f, tame}`.
- `PaperLib.AlgebraicGeometry.Divisor.subsingleton_differentials_stalk_genericPoint_comp` and `PaperLib.AlgebraicGeometry.Divisor.tameRamificationDivisor_comp`: generic unramifiedness under composition and the tame tower formula `R_{f ≫ g, tame} = R_{f, tame} + f^*(R_{g, tame})`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*


### Dominant Rational Maps, Function-Field Equivalence, Birationality, and Degree

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.RationalMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/RationalMaps.lean) · 27 public theorems · 4 definitions · 830 lines

Develops unconditionally under standard Lean axioms:

1. **Dominant rational maps and function-field functoriality** (`PaperLib.AlgebraicGeometry.Scheme.Hom`, `PaperLib.AlgebraicGeometry.Scheme.RationalMap`): generic-point dominance criteria, contravariant function-field pullbacks `functionFieldMap` and `functionFieldAlgHom`, and the contravariant equivalence `dominantRationalMapEquivFunctionFieldAlgHom` with function-field $k$-algebra homomorphisms.
2. **Birationality and degree**: two-sided inverse and function-field bijectivity characterizations of birationality, and rational-map degree `degree` with multiplicativity under composition and birationality at degree `1`.
3. **Private witness** (`cremonaInvolution_rat_witness`): the Cremona involution $t \mapsto 1/t$ on $\mathbb{A}^1_{\mathbb{Q}}$, birational of degree `1` with domain $D(X)$ strictly smaller than $\top$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Scheme.RationalMap.functionFieldMap`, `functionFieldAlgHom`, and `dominantRationalMapEquivFunctionFieldAlgHom`.
- `PaperLib.AlgebraicGeometry.Scheme.RationalMap.degree`.

**Main results**

- `PaperLib.AlgebraicGeometry.Scheme.RationalMap.dominantRationalMapEquivFunctionFieldAlgHom_apply`.
- `PaperLib.AlgebraicGeometry.Scheme.RationalMap.isBirational_iff_exists_twoSided_inv`.
- `PaperLib.AlgebraicGeometry.Scheme.RationalMap.degree_comp` and `degree_eq_one_iff_isBirational`.

**Sources**: [Shafarevich 1994](https://doi.org/10.1007/978-3-642-57908-0), *Basic Algebraic Geometry 1: Varieties in Projective Space*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*


### Finite Morphism Degree, Scheme-Theoretic Stein Factorization, and Variety Normalization

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.SteinFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/SteinFactorization.lean) · 20 public theorems · 3 definitions · 725 lines

Flags: 1 formalization caveat

Develops unconditionally under standard Lean axioms:

1. **Finite morphism degree** (`AlgebraicGeometry.Scheme.Hom`): `finiteDegree`, positivity, multiplicativity, agreement with `RationalMap.degree` and `functionFieldDegree`, and the degree-one birationality characterization for finite dominant morphisms of integral schemes.
2. **Scheme-theoretic Stein factorization** (`AlgebraicGeometry.Scheme.Hom`): structure-sheaf pushforward isomorphism `IsIso f.toAffinization.c`, properness and contraction of `f.toAffinization`, finiteness and properness of `f.fromAffinization` under properness into locally Noetherian targets (Stein finiteness), comparison morphism `f.affinizationToNormalization : f.affinization ⟶ f.normalization`, and canonical isomorphism `f.affinization ≅ f.normalization`.
3. **Variety normalization** (`AlgebraicGeometry.Scheme`): induced base-scheme structure and lift compatibility on `X.normalization`, `X.fromNormalization`, and `f.liftNormalization`, finiteness, modification, preservation of normality, properness, projectivity, quasi-projectivity, `varietyDim`, `topologicalKrullDim`, and the variety normality isomorphism criterion.
4. **Non-degenerate witnesses** (`AlgebraicGeometry.RationalMaps`): the non-normal cuspidal cubic $\mathrm{Spec}\,\mathbb{Q}[t^2, t^3]$ and the proper non-affine Stein morphism $\mathbb{P}^1_{\mathbb{Q}} \to \mathrm{Spec}\,\mathbb{Q}$.

**Public declarations** (extracted from source; the module docstring lists none)

`finiteDegree`, `finiteDegree_def`, `finiteDegree_eq_rationalMap_degree`, `finiteDegree_eq_functionFieldDegree`, `finiteDimensional_functionField_over_fieldRange`, `finiteDegree_pos`, `finiteDegree_id`, `finiteDegree_comp`, `isBirational_of_isFinite_of_bijective_functionFieldMap`, `finiteDegree_eq_one_iff_isBirational`, `finiteDegree_eq_one_iff_isBirational_rationalMap`, `affinizationToNormalization`, `toAffinization_comp_affinizationToNormalization`, `affinizationToNormalization_comp_fromNormalization`, `affinizationIsoNormalization`, `isFinite_fromNormalization`, `isModification_fromNormalization`, `isProper_normalization`, `varietyDim_normalization_eq`, `topologicalKrullDim_normalization_eq`, `isIso_fromNormalization_iff_isNormalVarietyOver`, `cuspidalCurve_normalization_witness_rat`, `projectiveLine_stein_witness_rat`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Grothendieck & Dieudonné 1971, *Éléments de géométrie algébrique: I. Le langage des schémas*; [Kawamata 1998](https://doi.org/10.1353/ajm.1998.0038), *Subadjunction of log canonical divisors, II*; [Vistoli 2004](https://arxiv.org/abs/math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*


### Normal Varieties, Non-Regular and Non-Smooth Loci, and First Jet Bundles

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.Varieties` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/Varieties.lean) · 72 public theorems · 34 definitions · 1,435 lines

Formalizes unconditionally under standard Lean axioms the normal variety hierarchy, non-regular and non-smooth loci with Zariski tangent space criteria, algebraic first jet modules and first jet sheaves, and concrete examples over `ℚ`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Scheme.IsNormalVarietyOver`, `IsNormalProjectiveVarietyOver`, `IsNormalQuasiProjectiveVarietyOver`, and `nonRegularLocus`.
- `PaperLib.AlgebraicGeometry.Scheme.Hom.nonSmoothLocus`.
- `PaperLib.AlgebraicGeometry.JetBundle.DerivationJet`, `firstJetModule`, `presheafFirstJet`, `firstJetSheaf`, and `firstJetFiniteLocallyFree`.

**Main results**

- `PaperLib.AlgebraicGeometry.Scheme.nonRegularLocus_eq_empty_iff`, `isClosed_nonRegularLocus_of_perfectField`, and `two_le_coheight_of_mem_nonRegularLocus`.
- `PaperLib.AlgebraicGeometry.JetBundle.rank_firstJetFiniteLocallyFree_apply`.
- `PaperLib.AlgebraicGeometry.Scheme.quadricCone_normal_singular_witness_rat`.

**Sources**: [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### $\mathbb{Q}$-Cartier Divisors, Cartier Index, Push-Pull Calculus, and $\mathbb{Q}$-Factoriality

`PaperLib.AlgebraicGeometry.Divisor.VarietyDivisor.WeilQCartier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/VarietyDivisor/WeilQCartier.lean) · 87 public theorems · 9 definitions · 1,244 lines

Flags: 1 formalization caveat

Develops unconditional scheme-theoretic $\mathbb{Q}$-Cartier and $\mathbb{Q}$-factoriality theory, $\mathbb{Q}$- and $\mathbb{R}$-divisor push-pull calculus, and a singular $\mathbb{Q}$-factorial variety example under standard Lean axioms:

1. **$\mathbb{Q}$-Cartier characterization and Cartier index**: clearing-denominator criteria for `SchemeRatWeilDivisor.IsQCartier`, `cartierIndex` via `Nat.find` (default `0`), additive order in $\mathrm{Div}(X)/\mathrm{Div}_{\mathrm{lp}}(X)$, divisibility, linear-equivalence invariance, and the $\mathrm{lcm}$ bound.
2. **$\mathbb{Q}$-Cartier pullback, $\mathbb{Q}$/$\mathbb{R}$-pushforward, and projection formula**: dominant `pullbackQCartier`, compatibility with `pullbackRCartier` and flat `ramifiedPullback`, preservation of $\mathbb{Q}$/$\mathbb{R}$-linear equivalence, `pushforwardRat`/`pushforwardReal`, and the finite flat projection formula $f_* f^* D = \deg(f) \cdot D$.
3. **$\mathbb{Q}$-factoriality characterizations and functoriality**: characterizations via `cartierIndex`, torsion of $\mathrm{Cl}(X)/\mathrm{CaCl}(X)$ and $\mathrm{Cl}(X)/\mathrm{Pic}(X)$, regular/smooth $\mathbb{Q}$-factoriality (Auslander–Buchsbaum), linear pullbacks `pullbackRatOfIsQFactorial`/`pullbackRealOfIsQFactorial`, and open-subscheme permanence.
4. **Singular $\mathbb{Q}$-factorial variety**: the normal $\mathbb{Q}$-factorial affine quadric cone over any field of characteristic $\neq 2$ whose ruling divisor is non-Cartier with exact Cartier index `2`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.WeilQCartier.cartierIndex`, `pullbackQCartier`, `ramifiedPullbackRat`, `ramifiedPullbackReal`, `pushforwardRat`, `pushforwardReal`, `pullbackRatOfIsQFactorial`, and `pullbackRealOfIsQFactorial`.

**Main results**

- `PaperLib.AlgebraicGeometry.WeilQCartier.isQCartier_iff_exists_pos_nsmul_cartier`, `cartierIndex_eq_addOrderOf`, and `cartierIndex_eq_one_iff`.
- `PaperLib.AlgebraicGeometry.WeilQCartier.isQFactorial_quadricConeScheme` and `cartierIndex_rulingDivisor`.

**Sources**: [Lazarsfeld 2004](https://doi.org/10.1007/978-3-642-18808-4), *Positivity in Algebraic Geometry I*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kollár & Mori 1998](https://doi.org/10.1017/cbo9780511662560), *Birational Geometry of Algebraic Varieties*; [Reid 1987](https://doi.org/10.1090/pspum/046.1/927963), *Young person's guide to canonical singularities*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*


### Principal Divisors, Weil Class Groups, and Plane Bézout Intersection Cycles

`PaperLib.AlgebraicGeometry.Divisor.WeilBezoutInterop.PrincipalOrderBezoutBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/WeilBezoutInterop/PrincipalOrderBezoutBridge.lean) · 57 public theorems · 13 definitions · 944 lines

This module bridges the abstract theory of principal Weil divisors and divisor class groups attached to an `OrderSystem` with projective plane Bézout intersection theory for pairs of relatively prime homogeneous ternary polynomials over a field `K`. All proofs rely exclusively on standard Lean axioms.

**Main definitions and results**

- `AlgebraicGeometry.WeilToricInterop.weilClassGroupOfOrderSystem`, `weilClassGroupProj`, `weilClassGroupLift`, and functorial `OrderSystemHom.mapClassGroup`.
- `AlgebraicGeometry.WeilToricInterop.degreeHom_factorsThrough_weilClassGroup`, `weightedDegreeClassHom`, `unweightedDegreeClassHom`, and exactness/surjectivity theorems.
- `AlgebraicGeometry.WeilToricInterop.planeBezout_intersectionWeilDivisor` with effectivity, support, finite-sum expansion, symmetry, scalar/sign invariance, factor additivity, and `GL_3(K)` covariance via `WeilDivisor.pushforward` and `pullback`.
- `AlgebraicGeometry.WeilToricInterop.planeBezout_intersectionWeilDivisor_degree` over `[IsAlgClosed K]`, class-group degree evaluation, non-vanishing, and degree-zero differences.
- Concrete witnesses: `twoPointOrderSystem` (`Cl ≃+ ℤ`, involutive `OrderSystemHom`) and transverse lines, tangent conic-line, and reducible curve pairs over `AlgebraicClosure ℚ`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kleiman 1966](https://doi.org/10.2307/1970447), *Toward a Numerical Theory of Ampleness*


### Weil–Cartier Comparison on Normal and Locally Factorial Schemes

`PaperLib.AlgebraicGeometry.Divisor.WeilCartier.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/WeilCartier/Comparison.lean) · 35 public theorems · 9 definitions · 578 lines

On a Noetherian normal integral scheme $X$, Cartier divisors agree with locally principal Weil divisors with matching associated sheaves $\mathcal{O}_X(D) \cong \mathcal{O}_X(D_{\mathrm{Weil}})$ and effectivity, yielding injections $\mathrm{Pic}(X) \simeq \mathrm{CaCl}(X) \hookrightarrow \mathrm{Cl}(X)$. On locally factorial schemes—and in particular on regular schemes of codimension at most two—every Weil divisor is locally principal, upgrading these maps to isomorphisms $\mathrm{CaDiv}(X) \simeq \mathrm{Div}(X)$ and $\mathrm{Cl}(X) \simeq \mathrm{CaCl}(X) \simeq \mathrm{Pic}(X)$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.sections_eq_toWeilDivisor_of_isNormalScheme`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.sheafIsoToWeilDivisorOfIsNormalScheme`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.isEffective_iff_toWeilDivisor_of_isNormalScheme`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.toWeilDivisor_cartierDivisorOfIsNormalScheme`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.cartierDivisorOfIsNormalScheme_toWeilDivisor`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.locallyPrincipalEquivCartierDivisor`.
- `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.classGroupToWeilClassGroupHom`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.lineBundleClassToWeilClassGroupHom`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.toWeilDivisorHom_injective`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.range_toWeilDivisorHom`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.classGroupToWeilClassGroupHom_injective`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.lineBundleClassToWeilClassGroupHom_injective`.
- `TauCeti.AlgebraicGeometry.isNormalScheme_of_uniqueFactorizationMonoid_stalk`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.isLocallyPrincipal_ofPoint_of_locallyFactorial`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.isLocallyPrincipal_of_locallyFactorial`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.locallyPrincipalSubgroup_eq_top_of_locallyFactorial`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.equivWeilDivisorOfLocallyFactorial`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.isEffective_iff_equivWeilOfLocallyFactorial`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.weilClassGroupEquivOfLocallyFactorial`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.weilClassGroupEquivLineBundleClass`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.equivWeilDivisorOfIsRegular`, `TauCeti.AlgebraicGeometry.Scheme.CartierDivisor.weilClassGroupEquivLineBundleClassOfIsRegular`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fossum 1973](https://doi.org/10.1007/978-3-642-88405-4), *The Divisor Class Group of a Krull Domain*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*; [Bartolo, Martín-Morales & Ortigas-Galindo 2014](https://doi.org/10.1142/s0129167x14501006), *Cartier and Weil divisors on varieties with quotient singularities*


### Algebraic Hartogs' Principle and Normal Cartier Gluing

`PaperLib.AlgebraicGeometry.Divisor.WeilCartier.Hartogs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/WeilCartier/Hartogs.lean) · 21 public theorems · 3 definitions · 441 lines

Krull's height-one intersection theorem for Noetherian integrally closed domains implies algebraic Hartogs' principle for regular functions and units on locally Noetherian normal integral schemes, yielding the canonical isomorphism $\mathcal{O}_X \cong \mathcal{O}_X(0)$ and unique gluing of locally principal Weil divisors into Cartier divisors.

**Main declarations**

- `IsIntegrallyClosed.mem_range_algebraMap_iff_forall_height_eq_one`, `IsIntegrallyClosed.biInf_localization_subalgebra_height_eq_one_eq_bot`.
- `TauCeti.AlgebraicGeometry.CodimensionOnePoint.isDiscreteValuationRing_stalk_of_isNormalScheme`, `Scheme.exists_germToFunctionField_eq_of_ord_nonneg_of_isNormalScheme_hartogs`, `TauCeti.AlgebraicGeometry.Scheme.mem_range_germToFunctionField_iff_forall_ord_nonneg`, `TauCeti.AlgebraicGeometry.Scheme.exists_unit_germToFunctionField_of_isNormalScheme`, `TauCeti.AlgebraicGeometry.Scheme.mem_range_regularUnitToFunctionField_iff_forall_ord_eq_zero`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.mem_sections_zero_iff_of_isNormalScheme`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.unitIsoSheafZeroOfIsNormalScheme`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsLocallyPrincipal.existsUnique_cartier_of_normal`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.IsLocallyPrincipal.cartierDivisorOfIsNormalScheme`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.locallyPrincipalToCartierDivisorHom`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Fossum 1973](https://doi.org/10.1007/978-3-642-88405-4), *The Divisor Class Group of a Krull Domain*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*


### Open Restriction of Weil Divisors and Nagata Localization

`PaperLib.AlgebraicGeometry.Divisor.WeilCartier.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Divisor/WeilCartier/Localization.lean) · 36 public theorems · 10 definitions · 490 lines

For an open subscheme $U \subseteq X$, codimension-one points of $U$ embed into those of $X$, inducing split-surjective open restriction $\mathrm{Div}(X) \twoheadrightarrow \mathrm{Div}(U)$ and, on Noetherian integral schemes with nonempty $U$, Nagata's localization exact sequence $\mathrm{Cl}(X) \twoheadrightarrow \mathrm{Cl}(U)$ together with codimension-two excision and a concrete non-vacuity witness on $\mathrm{Spec}\,\mathbb{Z}$ and $D(2)$.

**Main declarations**

- `TauCeti.AlgebraicGeometry.Scheme.Opens.instIsNoetherian`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.openCodimensionOneInclusion`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictOpen`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.extendByZeroOpen`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictOpen_surjective`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.mem_ker_restrictOpen_iff`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ker_restrictOpen_eq_closure`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictOpenEquivOfForallMem`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.instIsDominantOpensInclusion`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictOpen_principalDivisor`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.map_restrictOpen_principalSubgroup`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictClassGroup`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictClassGroup_surjective`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.mem_ker_restrictClassGroup_iff`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ker_restrictClassGroup_eq_map`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.ker_restrictClassGroup_eq_closure`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.restrictClassGroupEquivOfForallMem`.
- `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.primeTwoSpecInt`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.codimOneTwoSpecInt`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.basicOpenTwoSpecInt`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.primeDivisorTwoSpecInt`, `TauCeti.AlgebraicGeometry.SchemeWeilDivisor.exists_nonvacuous_weilCartier_witness`.

**Sources**: [Fossum 1973](https://doi.org/10.1007/978-3-642-88405-4), *The Divisor Class Group of a Krull Domain*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Sakai 1984](https://doi.org/10.1215/s0012-7094-84-05138-x), *Weil divisors on normal surfaces*; [Bartolo, Martín-Morales & Ortigas-Galindo 2014](https://doi.org/10.1142/s0129167x14501006), *Cartier and Weil divisors on varieties with quotient singularities*


