# Moduli

Area `PaperLib.AlgebraicGeometry.Moduli` of DeepMind's PaperLib: 20 modules, 1,096 public theorems, 334 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryStrata` | 66 | Boundary-Strata Component Profiles and Dual-Graph Realizations |
| `CoarseSpace` | 105 | Fine, Categorical, and Coarse Moduli Spaces of Functors and Groupoid Prestacks |
| `CurveModuliDivisor` | 7 | Curve Moduli Divisors, Maximal Quadric Rank, Severi Varieties, and Hurwitz Covers |
| `CurveModuliDivisor/ConeAlgebra` | 40 | Curve Moduli Cone Algebra, Severi Varieties, and Hurwitz Monodromy Foundations |
| `CurveModuliDivisor/KhoslaFarkas` | 6 | Khosla--Farkas Maximal Quadric Rank at Brill--Noether Number $\rho = 0$ |
| `DeterminantLine` | 36 | Knudsen–Mumford Determinant Lines of Projective Complexes and Plücker Polarizations |
| `EnhancedLevelGraph` | 77 | Enhanced Level Graphs, Global Residue Conditions, Level Consolidation, and Prong-Matching Groups |
| `FenchelNielsenTwist` | 37 | Fenchel--Nielsen Coordinates, Wolpert Symplectic Phase Space, and Twist Shears |
| `FieldOfModuli` | 83 | Fields of Moduli, Non-Abelian Galois Cocycles, and Weil–Dèbes–Douai Obstructions |
| `GenusZeroMarked` | 32 | Configuration Moduli Spaces of Genus-Zero Marked Projective Lines |
| `GenusZeroModuli` | 86 | Genus-Zero Pointed Moduli Spaces, Cross-Ratio Charts, and Affine Zariski Openness |
| `GeodesicTwistSymplectic` | 30 | Geodesic Twist Beltrami Differentials and Wolpert's Weil--Petersson Symplectic Theorem |
| `HilbertQuot` | 46 | Grothendieck Quot and Hilbert Schemes, Punctual Locus, Fulton–MacPherson Space, and Zero-Cycles |
| `K3SurfaceClass/DivisibilityNL` | 58 | Lattice Divisibility, Reduced GW Möbius Inversion, and Refined Noether–Lefschetz Reconstruction |
| `LeakyCover` | 68 | Leaky Covers of Metric Line Graphs, Cut-Slope Laws, and Ordered-Digraph Flows |
| `PrestableStrata` | 68 | Prestable Dual Graphs, Genus-Zero Trees, Decorated Strata Spaces, and Gluing |
| `QuotScheme` | 76 | Grothendieck's Relative Quot Scheme of Modules, Unification, and Zariski Tangent Space |
| `Shtuka/CyclicChain` | 68 | Fibered Products, Equivariant Fixed Points, and Cyclic Shtuka Chains |
| `Shtuka/UntiltChart` | 23 | Untilt Uniformizer Charts and Loop-Group Grassmannian Quotients |
| `StableCurve` | 84 | Deligne–Mumford Boundary Strata, Half-Edge Automorphism Groups, and Brill–Noether Slope Numerics |

### Boundary-Strata Component Profiles and Dual-Graph Realizations

`PaperLib.AlgebraicGeometry.Moduli.BoundaryStrata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/BoundaryStrata.lean) · 66 public theorems · 8 definitions · 942 lines

Boundary strata of the Deligne–Mumford compactification $\overline{\mathcal{M}}_g$ of stable curves of genus $g \ge 2$ are stratified by the multiset of topological types `(g(v), val(v) + n(v))` of their irreducible normalization components. This module develops the canonical component-type profile on `TauCeti.DualGraph`, characterizes realizable boundary strata via `HasBoundaryStratum`, constructs modular two-marked building blocks (`oneHandleChainGraph`, `pantsChainGraph`, `singleVertexGraph`) and gluing operations (`closeTwoMarked`, `chainJoinTwoMarked`, `ringJoinTwoMarked`), and proves complete realization theorems for pair-of-pants, one-handle, and prescribed-genus-component boundary strata.

**Main declarations**

- `TauCeti.DualGraph.componentType`, `TauCeti.DualGraph.isStable_iff_forall_componentType`: component profile `(g(v), val(v) + n(v))` and stability characterization.
- `TauCeti.DualGraph.HasBoundaryStratum`, `TauCeti.DualGraph.two_le_of_hasBoundaryStratum`, `TauCeti.DualGraph.forall_stable_of_hasBoundaryStratum`, `TauCeti.DualGraph.sum_euler_of_hasBoundaryStratum`, `TauCeti.DualGraph.sum_euler_int_of_hasBoundaryStratum`, `TauCeti.DualGraph.card_pos_of_hasBoundaryStratum`, `TauCeti.DualGraph.card_le_of_hasBoundaryStratum`: unmarked boundary stratum realizability and Euler-characteristic / vertex-count bounds.
- `TauCeti.DualGraph.singleVertexGraph`, `TauCeti.DualGraph.oneHandleChainGraph`, `TauCeti.DualGraph.pantsChainGraph`, `TauCeti.DualGraph.closeTwoMarked`, `TauCeti.DualGraph.chainJoinTwoMarked`, `TauCeti.DualGraph.ringJoinTwoMarked`, `TauCeti.DualGraph.stratumDim_closeTwoMarked`, `TauCeti.DualGraph.stratumDim_chainJoinTwoMarked`, `TauCeti.DualGraph.stratumDim_ringJoinTwoMarked`, `TauCeti.DualGraph.stratumDim_pantsChainGraph`, `TauCeti.DualGraph.isMaximalDegenerate_pantsChainGraph`, `TauCeti.DualGraph.isMaximalDegenerate_closeTwoMarked_pantsChainGraph`: building-block two-marked and closed dual graphs via `TauCeti.DualGraph.clutch`, `TauCeti.DualGraph.selfClutch`, and `TauCeti.DualGraph.reindex`, with stratum-dimension additivity and maximal degeneration.
- `TauCeti.DualGraph.hasBoundaryStratum_pants_and_oneHandles`, `TauCeti.DualGraph.hasBoundaryStratum_pants_oneHandles_and_tail`, `TauCeti.DualGraph.exists_pants_oneHandle_stratum`, `TauCeti.DualGraph.exists_pants_oneHandle_largeGenus_stratum`, `TauCeti.DualGraph.hasBoundaryStratum_maximalDegenerate`, `TauCeti.DualGraph.hasBoundaryStratum_pants_and_single_oneHandle`: realization theorems for pair-of-pants, one-handle, and large-genus-tail boundary strata.
- `TauCeti.DualGraph.hasBoundaryStratum_two_pants`, `TauCeti.DualGraph.hasBoundaryStratum_two_oneHandle`, `TauCeti.DualGraph.not_hasBoundaryStratum_one_pants`, `TauCeti.DualGraph.not_hasBoundaryStratum_two_unstable`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proves Euler-characteristic additivity and the 3g - 3 + n edge upper bound on boundary strata, stability and stratum dimensions of chain/ring/pants dual graphs, and realizability of maximal pants degenerations. (66 declarations; Arbarello, Cornalba & Griffiths 2011)

**Sources**: [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*


### Fine, Categorical, and Coarse Moduli Spaces of Functors and Groupoid Prestacks

`PaperLib.AlgebraicGeometry.Moduli.CoarseSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/CoarseSpace.lean) · 105 public theorems · 25 definitions · 1,137 lines

Following Grothendieck's functor-of-points formalism and Mumford's geometric invariant theory, a moduli problem on a category `C` is modeled either as a contravariant set-valued presheaf `F : Cᵒᵖ ⥤ Type v` of isomorphism classes of families or, retaining automorphisms, as a contravariant `Cat`-valued pseudofunctor `ℱ : LocallyDiscrete Cᵒᵖ ⥤ᵖ Cat.{v', u'}`. When nontrivial automorphisms obstruct fine representability `F ≅ yoneda.obj M`, Mumford's `𝒢`-coarse moduli presentation `(M, φ : F ⟶ yoneda.obj M)` isolates the universal transformation to representable presheaves inducing bijections on `Ω`-points for every geometric point object `Ω` satisfying `𝒢 Ω`.

**Main declarations**

- `PaperLib.CategoryTheory.IsCategoricalModuli`, `PaperLib.CategoryTheory.IsCategoricalModuli.desc`, `PaperLib.CategoryTheory.IsCategoricalModuli.homEquiv`, `PaperLib.CategoryTheory.IsCategoricalModuli.isoOfIsCategoricalModuli`: categorical moduli & uniqueness.
- `PaperLib.CategoryTheory.IsCoarseModuli`, `PaperLib.CategoryTheory.IsFineModuli`, `PaperLib.CategoryTheory.IsFineModuli.representableBy`, `PaperLib.CategoryTheory.IsCategoricalModuli.isFineModuli_tfae`: coarse/fine moduli & `TFAE` upgrade.
- `PaperLib.CategoryTheory.Pseudofunctor.isoSetoid`, `PaperLib.CategoryTheory.Pseudofunctor.IsoClass`, `PaperLib.CategoryTheory.Pseudofunctor.isoClassPresheaf`, `PaperLib.CategoryTheory.Pseudofunctor.isoClassPresheafMap`, `PaperLib.CategoryTheory.Pseudofunctor.isoClassPresheafIsoOfEquiv`, `PaperLib.CategoryTheory.Pseudofunctor.isoClassPresheafDiscreteIso`, `PaperLib.AlgebraicGeometry.isoClassPresheafSchIso`: `π₀` presheaf & discrete recovery.
- `PaperLib.AlgebraicGeometry.isSpecAlgClosedField`, `PaperLib.AlgebraicGeometry.AffineInvariantQuotient.OrbitHom`, `PaperLib.AlgebraicGeometry.AffineInvariantQuotient.orbitModuliFunctor`, `PaperLib.AlgebraicGeometry.AffineInvariantQuotient.orbitModuliToQuotient`, `PaperLib.AlgebraicGeometry.AffineInvariantQuotient.isCategoricalModuli_orbitModuliToQuotient`, `...AffineInvariantQuotient.injective_orbitModuliToQuotient_app_spec_of_isDomain`, `...AffineInvariantQuotient.bijective_orbitModuliToQuotient_app_spec_of_isAlgClosed`, `PaperLib.AlgebraicGeometry.AffineInvariantQuotient.isCoarseModuli_orbitModuliToQuotient`: finite-group coarse space.
- `...AffineInvariantQuotient.isFineModuli_orbitModuliToQuotient_ratPoly_punit`, `...AffineInvariantQuotient.isCoarseModuli_orbitModuliToQuotient_ratPoly_zmod2`, `PaperLib.AlgebraicGeometry.AffineInvariantQuotient.not_exists_section_projection_ratPoly_zmod2`, `...AffineInvariantQuotient.not_isFineModuli_orbitModuliToQuotient_ratPoly_zmod2`, `...AffineInvariantQuotient.not_surjective_orbitModuliToQuotient_ratPoly_zmod2_spec_rat`: `[Nontrivial]` separation witnesses over `ℚ[X]`.

**Literature-linked results**

- *theorem, close match* — Proves uniqueness up to canonical isomorphism of categorical/coarse/fine moduli spaces, characterizations of fine moduli among categorical moduli, and coarse (but non-fine) moduli of A^1 modulo Z/2Z. (105 declarations; Mumford, Fogarty & Kirwan 1994)

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*


### Curve Moduli Divisors, Maximal Quadric Rank, Severi Varieties, and Hurwitz Covers

`PaperLib.AlgebraicGeometry.Moduli.CurveModuliDivisor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/CurveModuliDivisor.lean) · 7 public theorems · 0 definitions · 477 lines

Flags: **1 megatheorem** (stated, not proved) · 1 result depend on megatheorems

Canonical algebraic-geometric megatheorem on Severi varieties of nodal plane curves and Hurwitz covers (`PaperLib.AlgebraicGeometry.Moduli.harris_severi_and_clebschHurwitz_irreducibility`), together with its `@[megatheorem_corollary]` consequences, base cases and sharpness counterexamples under standard Lean axioms, and re-exports of the Cornalba--Harris cone algebra (`CurveModuliDivisor.ConeAlgebra`) and Khosla--Farkas maximal quadric rank theorem (`CurveModuliDivisor.KhoslaFarkas`):

1. **Cone algebra, Severi, and Hurwitz foundations (under standard Lean axioms)** (`CurveModuliDivisor.ConeAlgebra`): Cornalba--Harris elliptic-tail intersection `ellipticTailDeg`, canonical Severi nodal plane curve forms and vanishing ideal (`ternaryMonomial`, `ternaryForm`, `projectiveSingularLocus`, `IsNodalPlaneCurveForm`, `severiFormSet`, `severiIdeal`), Hurwitz transposition monodromy (`IsHurwitzMonodromy`, `hurwitzMove`, `HurwitzEquiv`), parameterized cone consequences on `CurveModuliPicQ g`, and Castelnuovo-scaled Khosla--Farkas slope elimination.
2. **Khosla--Farkas maximal quadric rank (under standard Lean axioms)** (`CurveModuliDivisor.KhoslaFarkas`): symmetric quadratic multiplication rank upper bound `finrank_range_riemannRochMulLinearMap_self_le`, maximal quadric rank on `RegularProperCurveCat k` at $\rho(g, r, d) = 0$ (`khoslaFarkas_maximalQuadricRank`), `khoslaFarkas_quadricRank_corollaries`, Veronese and $\mathbb{P}^1$ base cases, and Klein-quartic sharpness at $r = 0$.
3. **Harris's Severi and Clebsch--Hurwitz irreducibility pillar** (`PaperLib.AlgebraicGeometry.Moduli.harris_severi_and_clebschHurwitz_irreducibility`): Harris's Severi irreducibility and affine-cone Krull dimension `3 * d + g` of `severiIdeal k d g` ($d \ge 3$, $g \le \binom{d - 1}{2}$) and Clebsch--Hurwitz braid transitivity and simply branched Hurwitz cover realization on `RegularProperCurveCat k` ($n \ge 2$), with bundled `@[megatheorem_corollary]` consequences `harris_severi_and_clebschHurwitz_corollaries`, base cases under standard Lean axioms (`exists_isHurwitzMonodromy`, `clebschHurwitz_transitivity_deg_two`, `severi_lines_irreducible_and_dim`), and sharpness counterexamples.

**Megatheorems (literature results taken as axioms)**

- `harris_severi_and_clebschHurwitz_irreducibility` — Harris's Severi Irreducibility Theorem and the Clebsch--Hurwitz Theorem [Harris 1986; Clebsch 1873; Hurwitz 1891; Fulton 1969]

**Main results**

- `PaperLib.AlgebraicGeometry.Moduli.harris_severi_and_clebschHurwitz_irreducibility`, `PaperLib.AlgebraicGeometry.Moduli.harris_severi_and_clebschHurwitz_corollaries`: Severi irreducibility and Clebsch--Hurwitz irreducibility and Riemann existence pillar and bundled corollaries.
- `PaperLib.AlgebraicGeometry.Moduli.exists_isHurwitzMonodromy`, `PaperLib.AlgebraicGeometry.Moduli.clebschHurwitz_transitivity_deg_two`, `PaperLib.AlgebraicGeometry.Moduli.severi_lines_irreducible_and_dim`: unconditional base cases under standard Lean axioms.
- `PaperLib.AlgebraicGeometry.Moduli.not_isPrime_severiIdeal_of_genus_gt`, `PaperLib.AlgebraicGeometry.Moduli.not_isPrime_severiIdeal_zero`, `PaperLib.AlgebraicGeometry.Moduli.not_isHurwitzMonodromy_deg_one_and_odd`: unconditional sharpness counterexamples under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — States Harris's Severi variety irreducibility theorem (nonemptiness, primality, and affine-cone Krull dimension 3d + g of severiIdeal k d g for d >= 3, 0 &lt;= g &lt;= (d-1)(d-2)/2) and the Clebsch-Hurwitz/Fulton theorem on connectedness and Riemann existence of simple Hurwitz covers in characteristic zero. (1 declaration; Harris 1986; Clebsch 1873; Hurwitz 1891; Fulton 1969)
- *theorem, close match* — Proves corollaries of Severi and Clebsch-Hurwitz irreducibility, existence of simple Hurwitz monodromy tuples, degree-2 and line base cases, and sharpness counterexamples. (7 declarations; Harris 1986; Clebsch 1873; Hurwitz 1891; Fulton 1969)

**Sources**: [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Harris 1986](https://doi.org/10.1007/bf01388741), *On the Severi problem*; [Clebsch 1873](https://doi.org/10.1007/bf01443193), *Zur Theorie der Riemann'schen Fläche*; [Hurwitz 1891](https://doi.org/10.1007/bf01199469), *Ueber Riemann'sche Flächen mit gegebenen Verzweigungspunkten*; [Fulton 1969](https://doi.org/10.2307/1970748), *Hurwitz Schemes and Irreducibility of Moduli of Algebraic Curves*


### Curve Moduli Cone Algebra, Severi Varieties, and Hurwitz Monodromy Foundations

`PaperLib.AlgebraicGeometry.Moduli.CurveModuliDivisor.ConeAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/CurveModuliDivisor/ConeAlgebra.lean) · 40 public theorems · 10 definitions · 643 lines

Under standard Lean axioms, algebraic and combinatorial foundations for curve moduli divisor cones, Severi varieties of nodal plane curves, and Hurwitz transposition monodromy:

1. **Elliptic-tail intersection functional**: Cornalba--Harris test-curve functional `ellipticTailDeg` on `CurveModuliPicQ g` ($g \ge 2$), vanishing on Teixidor's theta-null class and Harris--Mumford's odd-genus Brill--Noether class.
2. **Severi nodal plane curve foundations**: homogeneous ternary monomials and forms (`ternaryMonomial`, `ternaryForm`), projective singular locus (`projectiveSingularLocus`), nodal plane curve forms (`IsNodalPlaneCurveForm`), Severi locus (`severiFormSet`), and Severi vanishing ideal (`severiIdeal`).
3. **Hurwitz monodromy foundations**: transitive transposition tuples (`IsHurwitzMonodromy`), elementary braid moves (`hurwitzMove`), and braid equivalence (`HurwitzEquiv`).
4. **Cornalba--Harris cone consequences and Khosla--Farkas slope theorems**: parameterized cone consequences on `CurveModuliPicQ g` and Castelnuovo-scaled Khosla--Farkas slope elimination.

**Main definitions**

- `PaperLib.AlgebraicGeometry.Moduli.ellipticTailDeg`: Cornalba--Harris elliptic-tail test-curve intersection functional on `CurveModuliPicQ g` ($g \ge 2$).
- `PaperLib.AlgebraicGeometry.Moduli.ternaryMonomial`, `PaperLib.AlgebraicGeometry.Moduli.ternaryForm`, `PaperLib.AlgebraicGeometry.Moduli.projectiveSingularLocus`, `PaperLib.AlgebraicGeometry.Moduli.IsNodalPlaneCurveForm`, `PaperLib.AlgebraicGeometry.Moduli.severiFormSet`, `PaperLib.AlgebraicGeometry.Moduli.severiIdeal`: homogeneous ternary forms, projective singular loci, nodal plane curve predicates, and Severi loci and vanishing ideals.
- `PaperLib.AlgebraicGeometry.Moduli.IsHurwitzMonodromy`, `PaperLib.AlgebraicGeometry.Moduli.hurwitzMove`, `PaperLib.AlgebraicGeometry.Moduli.HurwitzEquiv`: transitive transposition tuples, elementary Hurwitz braid moves, and braid equivalence.

**Main results**

- `PaperLib.AlgebraicGeometry.Moduli.ellipticTailDeg_smul_hodgeClass_sub_totalBoundaryClass`, `PaperLib.AlgebraicGeometry.Moduli.ellipticTailDeg_teixidorThetaNullClass`, `PaperLib.AlgebraicGeometry.Moduli.ellipticTailDeg_harrisMumfordBrillNoetherClass`: elliptic-tail intersection formulas and vanishing on classical tautological divisors.
- `PaperLib.AlgebraicGeometry.Moduli.isHomogeneous_ternaryMonomial`, `PaperLib.AlgebraicGeometry.Moduli.isHomogeneous_ternaryForm`, `PaperLib.AlgebraicGeometry.Moduli.exists_and_exists_not_isNodalPlaneCurveForm_rat`: homogeneity and non-tautology witnesses for nodal plane curve forms.
- `PaperLib.AlgebraicGeometry.Moduli.hurwitzEquiv_of_move`, `PaperLib.AlgebraicGeometry.Moduli.hurwitzEquiv_refl`, `PaperLib.AlgebraicGeometry.Moduli.hurwitzEquiv_symm`, `PaperLib.AlgebraicGeometry.Moduli.hurwitzEquiv_trans`: equivalence laws for Hurwitz braid equivalence.
- `PaperLib.AlgebraicGeometry.Moduli.cornalbaHarris_kappaOne_ample_and_hodge_mem`, `PaperLib.AlgebraicGeometry.Moduli.seven_lambda_sub_deltaZero_isBigOn_of_cornalbaHarris`, `PaperLib.AlgebraicGeometry.Moduli.teixidorThetaNullClass_not_mem_amp_and_slope`, `PaperLib.AlgebraicGeometry.Moduli.harrisMumfordBrillNoetherClass_not_mem_amp_and_slope`, `PaperLib.AlgebraicGeometry.Moduli.exists_explicit_pointed_cornalbaHarris_cones`: Cornalba--Harris cone consequences, non-ampleness obstructions, and explicit pointed cone witnesses.
- `PaperLib.AlgebraicGeometry.Moduli.khoslaFarkas_weighted_slope_independent_of_coverDeg`, `PaperLib.AlgebraicGeometry.Moduli.khoslaFarkas_equalRank_farkasPopa_genusTen`, `PaperLib.AlgebraicGeometry.Moduli.khoslaNormalizedPush_degenerate_low_genus`: Castelnuovo-scaled Khosla--Farkas slope elimination and genus-$10$ Farkas--Popa witness.

**Sources**: [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Harris 1986](https://doi.org/10.1007/bf01388741), *On the Severi problem*; [Fulton 1969](https://doi.org/10.2307/1970748), *Hurwitz Schemes and Irreducibility of Moduli of Algebraic Curves*; [Harris & Mumford 1982](https://doi.org/10.1007/bf01393371), *On the Kodaira dimension of the moduli space of curves*; [Khosla 2006](https://doi.org/10.48550/arxiv.math/0608024), *Moduli spaces of curves with linear series and the slope conjecture*; [Farkas 2009](https://doi.org/10.1353/ajm.0.0053), *Koszul divisors on moduli spaces of curves*; [Farkas & Popa 2004](https://doi.org/10.1090/s1056-3911-04-00392-3), *Effective divisors on M_g, curves on K3 surfaces, and the slope conjecture*; [Farkas 2006](https://doi.org/10.1215/s0012-7094-06-13512-3), *Syzygies of curves and the effective cone of M_g*; …


### Khosla--Farkas Maximal Quadric Rank at Brill--Noether Number $\rho = 0$

`PaperLib.AlgebraicGeometry.Moduli.CurveModuliDivisor.KhoslaFarkas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/CurveModuliDivisor/KhoslaFarkas.lean) · 6 public theorems · 0 definitions · 445 lines

Under standard Lean axioms, quadratic section multiplication rank bounds and the Khosla--Farkas maximal quadric rank theorem on regular proper curves `RegularProperCurveCat k` at Brill--Noether number $\rho(g, r, d) = 0$:

1. **Symmetric multiplication rank upper bound**: for any function field `F / k` and divisor `D` with `Divisor.dim D = r + 1`, the quadratic multiplication map `L(D) ⊗_k L(D) → L(2D)` has rank at most `min ((r + 2).choose 2) (Divisor.dim (D + D))` (`finrank_range_riemannRochMulLinearMap_self_le`).
2. **Khosla--Farkas Maximal Quadric Rank Theorem (`khoslaFarkas_maximalQuadricRank`)**: maximal quadric rank on `RegularProperCurveCat k` at $\rho(g, r, d) = 0$ ($r \ge 2$, $s \ge 1$), proved under standard Lean axioms via `BirkhoffSmoothCurve`, with bundled consequences `khoslaFarkas_quadricRank_corollaries`, Veronese and $\mathbb{P}^1$ base cases (`finrank_range_polyMul_degreeLT`, `projectiveLineCurve_maximalRank_zero`), and Klein-quartic sharpness at $r = 0$ (`not_maximalRank_formula_at_r_zero_kleinQuartic`).

**Main results**

- `PaperLib.AlgebraicGeometry.Moduli.finrank_range_riemannRochMulLinearMap_self_le`
- `PaperLib.AlgebraicGeometry.Moduli.khoslaFarkas_maximalQuadricRank`, `PaperLib.AlgebraicGeometry.Moduli.khoslaFarkas_quadricRank_corollaries`
- `PaperLib.AlgebraicGeometry.Moduli.finrank_range_polyMul_degreeLT`, `PaperLib.AlgebraicGeometry.Moduli.projectiveLineCurve_maximalRank_zero`, `PaperLib.AlgebraicGeometry.Moduli.not_maximalRank_formula_at_r_zero_kleinQuartic`

**Sources**: [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Khosla 2006](https://doi.org/10.48550/arxiv.math/0608024), *Moduli spaces of curves with linear series and the slope conjecture*; [Farkas 2009](https://doi.org/10.1353/ajm.0.0053), *Koszul divisors on moduli spaces of curves*; [Farkas 2006](https://doi.org/10.1215/s0012-7094-06-13512-3), *Syzygies of curves and the effective cone of M_g*; [Farkas & Popa 2004](https://doi.org/10.1090/s1056-3911-04-00392-3), *Effective divisors on M_g, curves on K3 surfaces, and the slope conjecture*


### Knudsen–Mumford Determinant Lines of Projective Complexes and Plücker Polarizations

`PaperLib.AlgebraicGeometry.Moduli.DeterminantLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/DeterminantLine.lean) · 36 public theorems · 14 definitions · 978 lines

For a finitely generated projective module $P$ of constant stalk rank $r$ over a commutative ring $R$, Goldman and Knudsen–Mumford define its invertible determinant module $\det_r(P) := \bigwedge^r_R P$ and determinant Picard class $[\det_r(P)] \in \mathrm{Pic}(R)$. This module develops projective determinant classes, two-term Knudsen–Mumford determinants, Grassmannian Plücker polarizations, the splitting-independent short-exact determinant isomorphism, universal Grassmannian determinant duality, base-change commutation, Goldman orientation scaling, projective resolution invariance, and the non-free Dedekind witness $\mathfrak{p} = (2, 1 + \sqrt{-5})$ in $\mathbb{Z}[\sqrt{-5}]$.

**Main declarations**

- `CommRing.Pic.picardDet`, `CommRing.Pic.knudsenMumfordPic`, `CommRing.Pic.picardDet_shortExact`, `CommRing.Pic.knudsenMumfordPic_of_exact`.
- `Module.knudsenMumfordDet`, `Module.rankAtStalk_eq_add_of_exact`, `exteriorPower.projectiveShortExactDetEquiv`, `Module.knudsenMumfordDetBaseChangeEquiv`, `Module.knudsenMumfordTrivOfEquiv`, `Module.knudsenMumfordResolutionEquiv`.
- `Module.Grassmannian.pluckerModule`, `Module.Grassmannian.pluckerPic`, `Module.Grassmannian.pluckerModuleMapEquiv`, `Module.Grassmannian.mapRingHom_pluckerPic`, `Module.Grassmannian.picardDet_baseChange_eq_mul_pluckerPic`.
- `Zsqrtd.zsqrtdNegFiveIdeal`, `Zsqrtd.instInvertibleZsqrtdNegFiveIdeal`, `Zsqrtd.not_free_zsqrtdNegFiveIdeal`, `Zsqrtd.picardDet_zsqrtdNegFiveIdeal_ne_one`, `Zsqrtd.knudsenMumfordPic_zsqrtdNegFiveIdeal_ne_one`, `Zsqrtd.picardDet_zsqrtdNegFiveIdeal_sq`.

**Literature-linked results**

- *theorem, close match* — Proves invertibility and base-change naturality of Knudsen-Mumford determinants, multiplicativity in short exact sequences and exact complexes in Pic(R), Grassmannian Plucker identities, and nontriviality of Pic(Z[sqrt(-5)]). (36 declarations; Knudsen & Mumford 1976)

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Knudsen & Mumford 1976](https://doi.org/10.7146/math.scand.a-11642), *The projectivity of the moduli space of stable curves. I: Preliminaries on "det" and "Div"*


### Enhanced Level Graphs, Global Residue Conditions, Level Consolidation, and Prong-Matching Groups

`PaperLib.AlgebraicGeometry.Moduli.EnhancedLevelGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/EnhancedLevelGraph.lean) · 77 public theorems · 46 definitions · 1,251 lines

Multi-scale enhanced level graphs on `TauCeti.DualGraph`: vertical/horizontal partitions, canonical degree balancing, the global order-genus law, twisted residues with $\mathfrak{R}$-global residue conditions, monotone level consolidation to at most three levels, and prong-matching, level rotation, twist, simple twist, and ghost automorphism groups with boundary degree formulas.

**Main declarations**

- `TauCeti.DualGraph.halfEdgesAt`, `TauCeti.DualGraph.EnhancedLevelGraph`, `level`, `codimension`, `halfEdgeOrder`, `sum_ord_eq_two_mul_arithmeticGenus_sub_two`, `transportIso`.
- `TauCeti.DualGraph.TwistedResidue`, `IsClosedUpperCut`, `TwistedResidue.SatisfiesGRC`, `legRes_eq_zero_of_numPassages_eq_zero`, `unmarkedTopEllipticTail_enhancement_and_order`, `halfEdgeRes_eq_zero_of_unmarkedTopTail`, `exists_twistedResidue_satisfiesGRC_and_not_singleton`.
- `IsPurelyVertical`, `consolidate`, `consolidateGraph`, `consolidateContracted`, `consolidateThreeLevel`, `consolidateThreeLevel_genus_of_depth_eq`, `consolidateTopTwoLevel`, `consolidateBottomTwoLevel`.
- `ProngGroup`, `prongProduct`, `levelLcm`, `levelRotationHom`, `twistGroup`, `simpleTwistGroup`, `GhostAutGroup`, `ProngEquivClass`, `LevelGraphAut`, `openProjDegree`, `openCoverDegree`, `HasNoLongEdges`, `HasNoLongEdges.subsingleton_ghostAutGroup`, `HasNoLongEdges.openProjDegree_eq_prod`, `openProjDegree_div_openCoverDegree_of_numPassages_eq_one`, `longEdgeThreeLevel`, `card_ghostAutGroup_longEdgeThreeLevel`.

**Literature-linked results**

- *theorem, close match* — Proves GRC residue vanishing on unmarked top elliptic tails, arithmetic-genus and zero-order preservation under level consolidation, prong-equivalence covering-degree formulas, triviality of ghost automorphisms in the absence of long edges, and 3-level long-edge witnesses. (77 declarations; Bainbridge, Chen, Gendron et al. 2018)

**Sources**: [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Bainbridge, Chen, Gendron et al. 2018](https://doi.org/10.1215/00127094-2018-0012), *Compactification of strata of Abelian differentials*


### Fenchel--Nielsen Coordinates, Wolpert Symplectic Phase Space, and Twist Shears

`PaperLib.AlgebraicGeometry.Moduli.FenchelNielsenTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/FenchelNielsenTwist.lean) · 37 public theorems · 10 definitions · 627 lines

Flags: 1 formalization caveat

Symplectic, coordinate, and twist-periodicity foundations for Fenchel--Nielsen Teichmüller cells under standard Lean axioms (`namespace PaperLib.Teichmuller`):

1. **Stable moduli complex dimension and Wolpert Darboux phase space**: `PaperLib.Teichmuller.moduliComplexDim`, `PaperLib.Teichmuller.moduliComplexDim_coe_int`, `PaperLib.Teichmuller.WolpertDarbouxSpace`, `PaperLib.Teichmuller.wolpertForm`, `PaperLib.Teichmuller.isSymplectic_wolpertForm`, and `PaperLib.Teichmuller.liouvilleMeasure_wolpertForm`.
2. **Open Fenchel--Nielsen cell and Wolpert Liouville volume dichotomy**: `PaperLib.Teichmuller.fenchelNielsenCell`, `PaperLib.Teichmuller.FenchelNielsenSpace`, `PaperLib.Teichmuller.fenchelNielsenMeasure`, `PaperLib.Teichmuller.fenchelNielsenMeasure_ne_zero`, `PaperLib.Teichmuller.fenchelNielsenMeasure_zero_univ`, and `PaperLib.Teichmuller.fenchelNielsenMeasure_univ_eq_top_of_pos`.
3. **Wolpert twist-length duality, Dehn-twist shears, and primitive twist periodicity**: `PaperLib.Teichmuller.stdSymplecticForm_twistDirection_right`, `PaperLib.Teichmuller.fenchelNielsenTwistShear`, `PaperLib.Teichmuller.stdSymplecticForm_fenchelNielsenTwistShear`, `PaperLib.Teichmuller.fenchelNielsenTwistAction`, `PaperLib.Teichmuller.HasPrimitiveTwistPeriod`, `PaperLib.Teichmuller.hasPrimitiveTwistPeriod_fenchelNielsenTwistAction`, and `PaperLib.Teichmuller.eq_one_or_neg_one_of_primitiveTwistPeriod_rescale`.
4. **Wolpert Darboux complex structure and Kähler compatibility**: `PaperLib.Teichmuller.wolpertComplexStruct`, `PaperLib.Teichmuller.wolpertComplexStruct_eq_product`, `PaperLib.Teichmuller.wolpertComplexStruct_apply_apply`, `PaperLib.Teichmuller.norm_wolpertComplexStruct`, `PaperLib.Teichmuller.stdSymplecticForm_wolpertComplexStruct_invariant`, `PaperLib.Teichmuller.stdSymplecticForm_wolpertComplexStruct_right`, and `PaperLib.Teichmuller.stdSymplecticForm_wolpertComplexStruct_self`.

**Main definitions**

- `PaperLib.Teichmuller.moduliComplexDim`, `PaperLib.Teichmuller.WolpertDarbouxSpace`, `PaperLib.Teichmuller.wolpertForm`, `PaperLib.Teichmuller.fenchelNielsenTwistShear`
- `PaperLib.Teichmuller.fenchelNielsenCell`, `PaperLib.Teichmuller.FenchelNielsenSpace`, `PaperLib.Teichmuller.fenchelNielsenMeasure`
- `PaperLib.Teichmuller.fenchelNielsenTwistAction`, `PaperLib.Teichmuller.HasPrimitiveTwistPeriod`, `PaperLib.Teichmuller.wolpertComplexStruct`

**Main results**

- `PaperLib.Teichmuller.moduliComplexDim_coe_int`, `PaperLib.Teichmuller.isSymplectic_wolpertForm`, `PaperLib.Teichmuller.liouvilleMeasure_wolpertForm`
- `PaperLib.Teichmuller.fenchelNielsenMeasure_ne_zero`, `PaperLib.Teichmuller.fenchelNielsenMeasure_zero_univ`, `PaperLib.Teichmuller.fenchelNielsenMeasure_univ_eq_top_of_pos`
- `PaperLib.Teichmuller.stdSymplecticForm_twistDirection_right`, `PaperLib.Teichmuller.stdSymplecticForm_fenchelNielsenTwistShear`, `PaperLib.Teichmuller.hasPrimitiveTwistPeriod_fenchelNielsenTwistAction`, `PaperLib.Teichmuller.eq_one_or_neg_one_of_primitiveTwistPeriod_rescale`
- `PaperLib.Teichmuller.wolpertComplexStruct_eq_product`, `PaperLib.Teichmuller.wolpertComplexStruct_apply_apply`, `PaperLib.Teichmuller.norm_wolpertComplexStruct`, `PaperLib.Teichmuller.stdSymplecticForm_wolpertComplexStruct_invariant`, `PaperLib.Teichmuller.stdSymplecticForm_wolpertComplexStruct_right`, `PaperLib.Teichmuller.stdSymplecticForm_wolpertComplexStruct_self`

**Literature-linked results**

- *theorem, close match* — Symplecticity, Liouville volume preservation, and Fenchel–Nielsen twist periodicity properties on Teichmüller coordinate cells. (37 declarations; Wolpert 1982; Wolpert 1983; Wolpert 1985)

**Sources**: [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Farb & Margalit 2011](https://doi.org/10.1515/9781400839049), *A Primer on Mapping Class Groups*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*; [Wolpert 1983](https://doi.org/10.2307/2007075), *On the Symplectic Geometry of Deformations of a Hyperbolic Surface*; [Wolpert 1985](https://doi.org/10.2307/2374363), *On the Weil-Petersson Geometry of the Moduli Space of Curves*


### Fields of Moduli, Non-Abelian Galois Cocycles, and Weil–Dèbes–Douai Obstructions

`PaperLib.AlgebraicGeometry.Moduli.FieldOfModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/FieldOfModuli.lean) · 83 public theorems · 18 definitions · 984 lines

For a field extension `L / K` with Galois automorphism group `Γ = (L ≃ₐ[K] L)` acting on a set `M` of `L`-isomorphism classes of algebro-geometric objects, following Weil, Shimura, Koizumi, and Dèbes–Douai, the **field of moduli** `IntermediateField.fieldOfModuli K L c` of `c : M` is the intermediate field fixed pointwise by `IntermediateField.moduliStabilizer K L c`. Descent to a model over the field of moduli is governed by non-abelian Galois `1`-cocycles and the twisted `2`-cocycle defect of comparison cochains valued in the automorphism group of a representative object. All results are verified under standard Lean axioms.

**Main definitions**

- `IntermediateField.moduliStabilizer`: moduli stabilizer `Γ_c ≤ (L ≃ₐ[K] L)` of a class `c : M`.
- `IntermediateField.fieldOfModuli`: field of moduli `M_{L/K}(c)` as the fixed field of `Γ_c`.
- `IntermediateField.StabilizesModuliClass`: Galois-compatible stabilization predicate for an intermediate field `E`.
- `MulDistribMulAction.NonabelianOneCocycle`, `MulDistribMulAction.NonabelianOneCocycle.Cohomologous`, `MulDistribMulAction.NonabelianH1`: non-abelian `1`-cocycles, coboundary equivalence, and the pointed cohomology set `H¹(G, A)`.
- `MulDistribMulAction.debesDouaiDefect`, `MulDistribMulAction.twistedConj`: Dèbes–Douai `2`-cochain defect and `f`-twisted conjugation action.
- `QuadraticAlgebra.GaussianRat`, `QuadraticAlgebra.signOneCocycleGaussianRat`, `QuadraticAlgebra.conicObstructionCocycle`: `ℚ(i) / ℚ` witnesses and pointless-conic norm `-1` obstruction cocycle.

**Main results**

- `IntermediateField.moduliStabilizer_smul`, `IntermediateField.fieldOfModuli_smul`, `IntermediateField.moduliStabilizer_le_of_equivariant`, `IntermediateField.fieldOfModuli_le_of_equivariant`, `IntermediateField.moduliStabilizer_eq_of_injOn_orbit`, `IntermediateField.fieldOfModuli_eq_of_injOn_orbit`, `IntermediateField.fieldOfModuli_le_of_stabilizesModuliClass`, `IntermediateField.fieldOfModuli_le_iff_stabilizesModuliClass`, `IntermediateField.fieldOfModuli_le_iff_stabilizesModuliClass_of_isGalois`, `IntermediateField.fixingSubgroup_fieldOfModuli`, `IntermediateField.instIsGaloisFieldOfModuli`, `IntermediateField.instFiniteDimensionalFieldOfModuli`, `IntermediateField.finrank_fieldOfModuli_eq_index`, `IntermediateField.finrank_fieldOfModuli_eq_card_orbit`: equivariance, forgetful functoriality, minimality, and finite Galois orbit-degree laws for fields of moduli.
- `MulDistribMulAction.NonabelianOneCocycle.semidirectSectionEquiv`, `MulDistribMulAction.forall_debesDouaiDefect_eq_one_iff`, `MulDistribMulAction.twistedConj_debesDouaiDefect_mul`, `MulDistribMulAction.debesDouaiDefect_eq_one_of_subsingleton`, `MulDistribMulAction.existsUnique_nonabelianOneCocycle_of_subsingleton`, `MulDistribMulAction.instSubsingletonNonabelianH1`, `MulDistribMulAction.instUniqueNonabelianH1`, `MulDistribMulAction.smul_debesDouaiDefect_mul`, `MulDistribMulAction.debesDouaiDefect_mul`, `MulDistribMulAction.exists_mul_debesDouaiDefect_eq_one_iff`: semidirect section equivalence, Giraud–Dèbes–Douai `2`-cocycle identity, Weil rigidity, and abelian `H²` coboundary criteria.
- `QuadraticAlgebra.fieldOfModuli_omega_gaussianRat`, `QuadraticAlgebra.fieldOfModuli_one_gaussianRat`, `QuadraticAlgebra.stabilizesModuliClass_top_omega_gaussianRat`, `QuadraticAlgebra.not_stabilizesModuliClass_bot_omega_gaussianRat`, `QuadraticAlgebra.conicObstructionCocycle_cocycle`, `QuadraticAlgebra.not_exists_coboundary_conicObstructionCocycle`: explicit `ℚ(i) / ℚ` witnesses and non-coboundary proof for the pointless-conic `2`-cocycle.

**Literature-linked results**

- *theorem, close match* — Proves Galois minimality and degree-index formulas for the field of moduli, bijection between nonabelian 1-cocycles and semidirect-product sections, Debes-Douai obstruction criteria for descent to the field of moduli, and Q(i)/Q conic-obstruction witnesses. (83 declarations; Dèbes & Douai 1997)

**Sources**: [Giraud 1971](https://doi.org/10.1007/978-3-662-62103-5), *Cohomologie non abélienne*; [Hindry & Silverman 2000](https://doi.org/10.1007/978-1-4612-1210-2), *Diophantine Geometry*; [Dèbes & Douai 1997](https://doi.org/10.1016/s0012-9593(97)89922-3), *Algebraic covers: Field of moduli versus field of definition*


### Configuration Moduli Spaces of Genus-Zero Marked Projective Lines

`PaperLib.AlgebraicGeometry.Moduli.GenusZeroMarked` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/GenusZeroMarked.lean) · 32 public theorems · 14 definitions · 594 lines

For a field `K` and an integer `m`, the genus-zero marked configuration space `AlgebraicGeometry.GenusZeroMarked K m` parametrizes `PGL(2, K)`-equivalence classes of ordered `m`-tuples of pairwise distinct points on the projective line `OnePoint K` (`Fin m ↪ OnePoint K`).

**Main definitions**

- `AlgebraicGeometry.GenusZeroMarked`: `PGL(2, K)`-orbits on `Fin m ↪ OnePoint K`.
- `AlgebraicGeometry.GenusZeroMarked.mk`: quotient projection from `Fin m ↪ OnePoint K`.
- `AlgebraicGeometry.GenusZeroMarked.forgetEmb`, `AlgebraicGeometry.GenusZeroMarked.forget`: functorial multi-point and single-point forgetful maps induced by index embeddings.
- `AlgebraicGeometry.GenusZeroMarked.instMulActionPerm`: canonical `Equiv.Perm (Fin m)` action permuting marked points.
- `AlgebraicGeometry.GenusZeroMarked.chartDomain`: the arrangement complement `{ x : Fin n → K | (∀ i, x i ≠ 0 ∧ x i ≠ 1) ∧ Function.Injective x }`.
- `AlgebraicGeometry.GenusZeroMarked.chartEmbedding`, `AlgebraicGeometry.GenusZeroMarked.chartMap`, `AlgebraicGeometry.GenusZeroMarked.chartCoord`, `AlgebraicGeometry.GenusZeroMarked.chartEquiv`: explicit two-sided bijection between `chartDomain K n` and `GenusZeroMarked K (n + 3)`.
- `AlgebraicGeometry.GenusZeroMarked.chartPermEquiv`: conjugated `Equiv.Perm (Fin (n + 3))` action on `chartDomain K n` given by normalized cross-ratios.

**Main results**

- `AlgebraicGeometry.GenusZeroMarked.instSubsingletonThree`, `AlgebraicGeometry.GenusZeroMarked.instUniqueThree`: uniqueness of the three-pointed moduli space `GenusZeroMarked K 3`.
- `AlgebraicGeometry.GenusZeroMarked.chartEquiv`: canonical bijection between `chartDomain K n` and `GenusZeroMarked K (n + 3)`.
- `AlgebraicGeometry.GenusZeroMarked.chartPermEquiv_one`, `AlgebraicGeometry.GenusZeroMarked.chartPermEquiv_mul`, `AlgebraicGeometry.GenusZeroMarked.chartPermEquiv_apply_coe`: group action laws and explicit cross-ratio coordinate formula for the conjugated symmetric-group action.

**Literature-linked results**

- *theorem, close match* — Proves PGL_2 gauge normalization to (0, 1, infty), bijectivity of cross-ratio coordinates onto the complement of {0, 1} and pairwise diagonals in A^n, functoriality of forgetful maps, and S_{n+3}-equivariance. (32 declarations; Kapranov 1993)

**Sources**: [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Kapranov 1993](https://doi.org/10.1090/advsov/016.2/02), *Chow quotients of Grassmannians. I*


### Genus-Zero Pointed Moduli Spaces, Cross-Ratio Charts, and Affine Zariski Openness

`PaperLib.AlgebraicGeometry.Moduli.GenusZeroModuli` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/GenusZeroModuli.lean) · 86 public theorems · 24 definitions · 1,394 lines

This module develops the genus-zero pointed moduli space $M_{0, I}(K) = \mathrm{Conf}_I(\mathbb{P}^1(K)) / \mathrm{PGL}_2(K)$ on canonical upstream carriers (`PaperLib.Topology.OrbitConfigurationSpace PGL(2, K) (_root_.OnePoint K) I` and TauCeti's `OnePoint.crossRatio`), together with contravariant forgetful and reindexing maps, base-field functoriality, punctured affine configuration charts via $(0, 1, \infty)$-normalization, three-overlap factorization, $4$-point cross-ratio charts with uniform integer-polynomial rational representations, and affine Zariski openness in `AlgebraicGeometry.affineZariskiTopology`.

**Main definitions**

- `PaperLib.OnePoint.mapRingHom`: base-change map `_root_.OnePoint K → _root_.OnePoint L` along a ring homomorphism.
- `PaperLib.AlgebraicGeometry.GenusZeroModuli`, `toOrbitEquiv`, `mk`, `lift`, `forget`, `reindex`, `forgetFinset`, `forgetProd`, `mapField`: the moduli space $M_{0, I}(K)$, contravariant forgetful/reindexing maps, product forgetful maps, and base-field change.
- `PaperLib.AlgebraicGeometry.PuncturedConfigSpace`, `restrict`, `reindex`, `mapField`, `discPoly`: the punctured affine configuration space of injective tuples in $K \setminus \{0, 1\}$ and its integral discriminant polynomial.
- `PaperLib.AlgebraicGeometry.GenusZeroModuli.gaugeConfig`, `gaugeChartEquiv`, `fourPointConfig`, `fourPointEquiv`, `det2`, `gaugeHomCoord`, `crossRatioNumPoly`, `crossRatioDenPoly`: $(0, 1, \infty)$-gauge and $4$-point cross-ratio charts and integer cross-ratio polynomials.
- `PaperLib.AlgebraicGeometry.GenusZeroModuli.instUniqueFinThree`: uniqueness of `GenusZeroModuli K (Fin 3)`.

**Main results**

- `PaperLib.OnePoint.mapRingHom_injective`, `PaperLib.OnePoint.mapRingHom_pgl_smul`, `PaperLib.OnePoint.mapRingHom_crossRatio`: injectivity, `PGL(2, ·)`-equivariance, and cross-ratio preservation along field homomorphisms.
- `PaperLib.AlgebraicGeometry.GenusZeroModuli.mk_eq_mk_iff`, `forget_id`, `forget_comp`, `reindex_refl`, `reindex_trans`, `reindex_symm`, `mapField_id`, `mapField_comp`, `mapField_injective`, `forget_mapField`, `reindex_mapField`, `forgetFinset_mapField`, `forgetProd_mapField`: contravariant functoriality and injective base-field change.
- `PaperLib.AlgebraicGeometry.PuncturedConfigSpace.aeval_discPoly_ne_zero_iff`, `map_discPoly_ne_zero`, `discPoly_ne_zero`, `range_val_eq_basicOpen_discPoly`: discriminant characterization of punctured configurations.
- `PaperLib.AlgebraicGeometry.GenusZeroModuli.gaugeChartEquiv_forget`, `forgetFinset_pair_gaugeChart`, `forgetFinset_pair_injective`, `mem_range_forgetFinset_pair_iff`: gauge-chart compatibility and three-overlap factorization for $A \cup B = \mathrm{univ}$ with $A \cap B = \{i_0, i_1, i_2\}$.
- `PaperLib.AlgebraicGeometry.GenusZeroModuli.det2_plucker`, `aeval_crossRatioNumPoly_div_denPoly_eq_crossRatio`, `fourPointEquiv_forgetFinset_gaugeChartEquiv_symm`: Plücker identity and uniform integer-polynomial rational representation of cross ratios.
- `PaperLib.AlgebraicGeometry.isOpen_affineZariski_range_puncturedConfigSpace`, `PaperLib.AlgebraicGeometry.nonempty_puncturedConfigSpace_of_infinite`, `PaperLib.AlgebraicGeometry.GenusZeroModuli.nontrivial_finFour`: Zariski openness, nonemptiness over infinite fields, and nontriviality of $4$-point moduli.

**Literature-linked results**

- *theorem, exact match* — Cross-ratio chart on M_{0, 4}, three-term Plucker relation, rational cross-ratio evaluation, and Zariski openness of the punctured affine configuration chart. (4 declarations; Knudsen 1983; Keel 1992; Kapranov 1993)

**Sources**: [Knudsen 1983](https://doi.org/10.7146/math.scand.a-12001), *The projectivity of the moduli space of stable curves, II: The stacks M_{g,n}*; [Keel 1992](https://doi.org/10.1090/s0002-9947-1992-1034665-0), *Intersection theory of moduli space of stable n-pointed curves of genus zero*; [Kapranov 1993](https://doi.org/10.1090/advsov/016.2/02), *Chow quotients of Grassmannians. I*


### Geodesic Twist Beltrami Differentials and Wolpert's Weil--Petersson Symplectic Theorem

`PaperLib.AlgebraicGeometry.Moduli.GeodesicTwistSymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/GeodesicTwistSymplectic.lean) · 30 public theorems · 7 definitions · 1,084 lines

Flags: 4 formalization caveats

Standard Lean axioms analytic and symplectic infrastructure deriving Wolpert's magic formula $\omega^{\mathrm{WP}} = \omega^{\mathrm{FN}}$ from annular Fenchel--Nielsen geodesic twists and length-twist Weil--Petersson duality (`namespace PaperLib.AlgebraicGeometry`):

1. **Annular Fenchel--Nielsen twist trivialization, Beltrami differential, and quadratic differential pairing**: `PaperLib.AlgebraicGeometry.annularTwistTrivialization`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami`, `PaperLib.AlgebraicGeometry.conjWirtinger_deriv_annularTwistTrivialization`, `PaperLib.AlgebraicGeometry.quadraticDiffCircleIntegral`, `PaperLib.AlgebraicGeometry.quadraticDiffCircleIntegral_eq_neg_mul_polar`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq_neg_one`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq_one`, and `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq_of_cutoff`.
2. **Hyperbolic cylinder conformal metric and radial Liouville curvature equation**: `PaperLib.AlgebraicGeometry.hyperbolicCylinderDensity`, `PaperLib.AlgebraicGeometry.hyperbolicCylinderDensity_at_waist`, `PaperLib.AlgebraicGeometry.hyperbolicCylinderDensity_liouville_ode`, and `PaperLib.AlgebraicGeometry.eventually_hyperbolicCylinderDensity_liouville_ode`.
3. **Weil--Petersson Hermitian pairing, Fenchel--Nielsen symplectic form, and Wolpert's theorem**: `PaperLib.AlgebraicGeometry.wpHermitianPairing`, `PaperLib.AlgebraicGeometry.wpSymplecticForm`, `PaperLib.AlgebraicGeometry.fenchelNielsenSymplecticForm`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_twist_twist_eq_zero`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_length_length_eq_zero`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_twist_length_eq`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_eq_fenchelNielsenSymplecticForm`, `PaperLib.AlgebraicGeometry.wirtinger_tau_eq_neg_I_wp`, and `PaperLib.AlgebraicGeometry.deriv_length_twist_skew`.

**Main definitions**

- `PaperLib.AlgebraicGeometry.annularTwistTrivialization`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami`, `PaperLib.AlgebraicGeometry.quadraticDiffCircleIntegral`
- `PaperLib.AlgebraicGeometry.hyperbolicCylinderDensity`
- `PaperLib.AlgebraicGeometry.wpHermitianPairing`, `PaperLib.AlgebraicGeometry.wpSymplecticForm`, `PaperLib.AlgebraicGeometry.fenchelNielsenSymplecticForm`

**Main results**

- `PaperLib.AlgebraicGeometry.conjWirtinger_deriv_annularTwistTrivialization`, `PaperLib.AlgebraicGeometry.quadraticDiffCircleIntegral_eq_neg_mul_polar`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq_neg_one`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq_one`, `PaperLib.AlgebraicGeometry.annularTwistBeltrami_pairing_eq_of_cutoff`
- `PaperLib.AlgebraicGeometry.hyperbolicCylinderDensity_at_waist`, `PaperLib.AlgebraicGeometry.hyperbolicCylinderDensity_liouville_ode`, `PaperLib.AlgebraicGeometry.eventually_hyperbolicCylinderDensity_liouville_ode`
- `PaperLib.AlgebraicGeometry.wpSymplecticForm_twist_twist_eq_zero`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_length_length_eq_zero`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_twist_length_eq`, `PaperLib.AlgebraicGeometry.wpSymplecticForm_eq_fenchelNielsenSymplecticForm`, `PaperLib.AlgebraicGeometry.wirtinger_tau_eq_neg_I_wp`, `PaperLib.AlgebraicGeometry.deriv_length_twist_skew`

**Literature-linked results**

- *theorem, exact match* — Annular Beltrami pairing formulas, hyperbolic collar Liouville equation identities, and Wolpert's symplectic theorem ω^WP = ω^FN. (30 declarations; Wolpert 1982; Wolpert 1983; Wolpert 1985)

**Sources**: [Hubbard 2016](https://openalex.org/W2570329849), *Teichmüller Theory and Applications to Geometry, Topology, and Dynamics*; [Imayoshi & Taniguchi 1992](https://doi.org/10.1007/978-4-431-68174-8), *An Introduction to Teichmüller Spaces*; [Wolpert 1982](https://doi.org/10.2307/2007011), *The Fenchel-Nielsen Deformation*; [Wolpert 1983](https://doi.org/10.2307/2007075), *On the Symplectic Geometry of Deformations of a Hyperbolic Surface*; [Wolpert 1985](https://doi.org/10.2307/2374363), *On the Weil-Petersson Geometry of the Moduli Space of Curves*


### Grothendieck Quot and Hilbert Schemes, Punctual Locus, Fulton–MacPherson Space, and Zero-Cycles

`PaperLib.AlgebraicGeometry.Moduli.HilbertQuot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/HilbertQuot.lean) · 46 public theorems · 28 definitions · 869 lines

Flags: 2 results depend on megatheorems

This module unifies and extends the foundational moduli spaces of subschemes, quotients, point configurations, and algebraic zero-cycles in `PaperLib.AlgebraicGeometry`:

1. **Yoneda uniqueness and Grothendieck Quot / Hilbert scheme representability**: canonical `Over S`-uniqueness (`PaperLib.AlgebraicGeometry.overIsoOfRepresentedBySchemeOver`, `PaperLib.AlgebraicGeometry.schemeIsoOfRepresentedBySchemeOver`) and morphism-property invariance (`PaperLib.AlgebraicGeometry.morphismProperty_iff_of_isRepresentedBySchemeOver`) for relative functors represented by `S`-schemes, projective representability and intrinsic projectivity of Grothendieck's Quot and Hilbert functors (`PaperLib.AlgebraicGeometry.exists_projective_quot_scheme_unique`, `PaperLib.AlgebraicGeometry.exists_projective_hilb_scheme_unique`), and the Yoneda equivalence bridging `HilbPointsRep` with `hilbPointsFunctor` (`PaperLib.AlgebraicGeometry.hilbPointsRepNatIso`).
2. **Punctual Hilbert schemes and Fogarty smoothness on surfaces**: infinitesimal-neighborhood algebras and affine punctual Hilbert schemes (`PaperLib.AlgebraicGeometry.punctualHilbScheme`, `PaperLib.AlgebraicGeometry.punctualHilbToSpec`), global closed-immersion punctual subschemes (`PaperLib.AlgebraicGeometry.punctualHilbPointsRep`, `PaperLib.AlgebraicGeometry.punctualHilbPointsι`), properness over the base, collapse at length `0` and length `1` along sections, and intrinsic Fogarty smoothness of relative dimension `2 * n` on smooth quasi-projective surfaces (`PaperLib.AlgebraicGeometry.smoothOfRelativeDimension_of_represented_hilbPoints_surface`).
3. **Fulton–MacPherson configuration space compactification `FM(X/S, I)` and `FM_n(X/S)`**: the simultaneous blowup (`PaperLib.AlgebraicGeometry.fmConfigSpace`, `PaperLib.AlgebraicGeometry.fultonMacPhersonSpace`) of `X^I_S` along the product ideal sheaf `PaperLib.AlgebraicGeometry.fmCenterIdeal` of all screen diagonals `|A| ≥ 2`, factorwise effective Cartier pullbacks (`PaperLib.AlgebraicGeometry.isEffectiveCartier_comap_fmToConfig_screenIdeal`), canonical projections to every individual screen blowup (`PaperLib.AlgebraicGeometry.fmScreenProj`), restriction isomorphism over the open configuration locus `PaperLib.AlgebraicGeometry.openConfigOpens`, projectivity and properness over `S`, and exact collapse for `n ∈ {0, 1}` together with the diagonal-blowup identification `FM_2(X/S) = Bl_Δ(X ×_S X)`.
4. **Effective Chow cycles and the Hilbert–Chow zero-cycle interface**: the monoid of effective `d`-cycles (`PaperLib.AlgebraicGeometry.effectiveCyclesOfDimension`), degree-`n` effective zero-cycles (`PaperLib.AlgebraicGeometry.IsEffectiveZeroCycleOfDegree`), pushforward from zero-dimensional closed subschemes to effective zero-cycles and `CH_0(X)` (`PaperLib.AlgebraicGeometry.hilbertChowZeroClass`), configuration-point cycle sums (`PaperLib.AlgebraicGeometry.configZeroCycle`), and fat-point multiplicity witnesses.

**Main definitions**

- `PaperLib.AlgebraicGeometry.overIsoOfRepresentedBySchemeOver`, `PaperLib.AlgebraicGeometry.schemeIsoOfRepresentedBySchemeOver`, `PaperLib.AlgebraicGeometry.hilbPointsRepNatIso`
- `PaperLib.AlgebraicGeometry.infinitesimalQuotAlg`, `PaperLib.AlgebraicGeometry.punctualHilbScheme`, `PaperLib.AlgebraicGeometry.punctualHilbToSpec`, `PaperLib.AlgebraicGeometry.quotientKerPowOneAlgEquiv`, `PaperLib.AlgebraicGeometry.punctualHilbZeroIsoSpec`, `PaperLib.AlgebraicGeometry.punctualHilbOneSectionIsoSpec`, `PaperLib.AlgebraicGeometry.punctualHilbPointsRep`, `PaperLib.AlgebraicGeometry.punctualHilbPointsι`
- `PaperLib.AlgebraicGeometry.fmScreenFinset`, `PaperLib.AlgebraicGeometry.fmCenterIdeal`, `PaperLib.AlgebraicGeometry.openConfigOpens`, `PaperLib.AlgebraicGeometry.fmConfigSpace`, `PaperLib.AlgebraicGeometry.fmToConfig`, `PaperLib.AlgebraicGeometry.fmToBase`, `PaperLib.AlgebraicGeometry.fmScreenProj`, `PaperLib.AlgebraicGeometry.fultonMacPhersonSpace`, `PaperLib.AlgebraicGeometry.fultonMacPhersonToConfig`, `PaperLib.AlgebraicGeometry.fultonMacPhersonToBase`, `PaperLib.AlgebraicGeometry.fultonMacPhersonZeroIso`, `PaperLib.AlgebraicGeometry.fultonMacPhersonOneIso`
- `PaperLib.AlgebraicGeometry.effectiveCyclesOfDimension`, `PaperLib.AlgebraicGeometry.effectiveToChowMonoidHom`, `PaperLib.AlgebraicGeometry.IsEffectiveZeroCycleOfDegree`, `PaperLib.AlgebraicGeometry.hilbertChowZeroClass`, `PaperLib.AlgebraicGeometry.configZeroCycle`

**Main results**

- `PaperLib.AlgebraicGeometry.morphismProperty_iff_of_isRepresentedBySchemeOver`, `PaperLib.AlgebraicGeometry.exists_projective_quot_scheme_unique`, `PaperLib.AlgebraicGeometry.exists_projective_hilb_scheme_unique`, `PaperLib.AlgebraicGeometry.isRepresentedBySchemeOver_hilbPointsRep`, `PaperLib.AlgebraicGeometry.isRepresentedBySchemeOver_hilbPointsFunctor_zero`, `PaperLib.AlgebraicGeometry.isQuasiProjective_of_represented_hilbPoints`
- `PaperLib.AlgebraicGeometry.smoothOfRelativeDimension_of_represented_hilbPoints_surface`, `PaperLib.AlgebraicGeometry.punctual_vs_ambient_affineLine_sharpness`
- `PaperLib.AlgebraicGeometry.isEffectiveCartier_comap_finset_prod_blowupToBase`, `PaperLib.AlgebraicGeometry.isEffectiveCartier_comap_fmToConfig_screenIdeal`, `PaperLib.AlgebraicGeometry.isIso_fmToConfig_of_card_le_one`, `PaperLib.AlgebraicGeometry.fultonMacPhersonTwoCenter_eq_screenIdeal`
- `PaperLib.AlgebraicGeometry.subschemeCycle_mem_effectiveCyclesOfDimension`, `PaperLib.AlgebraicGeometry.hilbertChowZeroClass_eq_subschemeChowClass`, `PaperLib.AlgebraicGeometry.isEffectiveZeroCycleOfDegree_configZeroCycle`, `PaperLib.AlgebraicGeometry.dualNumber_hilbertChow_degree_two`

**Literature-linked results**

- *theorem, close match* — Establishes uniqueness of projective Quot/Hilbert representatives, Fulton–MacPherson screen blowup properties, and Hilbert–Chow zero-cycle compatibility on fat-point subschemes. (4 declarations; Fulton & MacPherson 1994; Nakajima 1999; Nakajima 1997)

**Sources**: [Nakajima 1999](https://doi.org/10.1090/ulect/018), *Lectures on Hilbert Schemes of Points on Surfaces*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Kollár 1996](https://doi.org/10.1007/978-3-662-03276-3), *Rational Curves on Algebraic Varieties*; [Fulton & MacPherson 1994](https://doi.org/10.2307/2946631), *A Compactification of Configuration Spaces*; [Haiman 2001](https://doi.org/10.1090/s0894-0347-01-00373-3), *Hilbert schemes, polygraphs and the Macdonald positivity conjecture*; [Nakajima 1997](https://doi.org/10.2307/2951818), *Heisenberg Algebra and Hilbert Schemes of Points on Projective Surfaces*


### Lattice Divisibility, Reduced GW Möbius Inversion, and Refined Noether–Lefschetz Reconstruction

`PaperLib.AlgebraicGeometry.Moduli.K3SurfaceClass.DivisibilityNL` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/K3SurfaceClass/DivisibilityNL.lean) · 58 public theorems · 10 definitions · 1,036 lines

Under standard Lean axioms, lattice divisibility, genus-$0$ Aspinwall–Morrison Möbius inversion, and refined Noether–Lefschetz reconstruction on integral lattices and bordered Gram matrices:

- `intrinsicDivisibility`, `latticeElemDivisibility` (with unimodular/self-dual agreement), and `k3AmbientDivisibility` (with primitivity characterization on `k3Lattice`).
- `aspinwallMorrisonGenusZero`, `bpsFromGWGenusZero`, `k3BPSFromReducedGW`, and `reducedGW_eq_aspinwallMorrison_of_ray`.
- `tupleGcd`, `gramPreimageDivisibility`, `borderedNLDiscriminant_scale`, `primitiveNLFromUnrefined`, `refinedNLFromUnrefined`, and the uniqueness theorems `eq_refinedNLFromUnrefined` and `eq_refinedNLFromUnrefined_of_isUnit`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.intrinsicDivisibility`, `PaperLib.AlgebraicGeometry.latticeElemDivisibility`, `PaperLib.AlgebraicGeometry.latticeElemDivisibility_eq_intrinsicDivisibility`, `PaperLib.AlgebraicGeometry.k3AmbientDivisibility`, `PaperLib.AlgebraicGeometry.k3AmbientDivisibility_eq_one_iff`, `PaperLib.AlgebraicGeometry.aspinwallMorrisonGenusZero`, `PaperLib.AlgebraicGeometry.bpsFromGWGenusZero`, `PaperLib.AlgebraicGeometry.k3BPSFromReducedGW`, `PaperLib.AlgebraicGeometry.reducedGW_eq_aspinwallMorrison_of_ray`, `PaperLib.AlgebraicGeometry.tupleGcd`, `PaperLib.AlgebraicGeometry.gramPreimageDivisibility`, `PaperLib.AlgebraicGeometry.gramPreimageDivisibility_eq_tupleGcd_of_isUnit`, `PaperLib.AlgebraicGeometry.borderedNLDiscriminant_scale`, `PaperLib.AlgebraicGeometry.primitiveNLFromUnrefined`, `PaperLib.AlgebraicGeometry.primitiveNLFromUnrefined_of_borderedNLDiscriminant_eq_zero`, `PaperLib.AlgebraicGeometry.refinedNLFromUnrefined`, `PaperLib.AlgebraicGeometry.refinedNLFromUnrefined_of_borderedNLDiscriminant_eq_zero`, `PaperLib.AlgebraicGeometry.refinedNLFromUnrefined_of_borderedNLDiscriminant_eq_zero_of_isUnit`, `PaperLib.AlgebraicGeometry.refinedNLFromUnrefined_one_of_nonneg`, `PaperLib.AlgebraicGeometry.eq_refinedNLFromUnrefined`, `PaperLib.AlgebraicGeometry.eq_refinedNLFromUnrefined_of_isUnit`.

**Sources**: [Huybrechts 2016](https://doi.org/10.1017/cbo9781316594193), *Lectures on K3 Surfaces*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Aspinwall & Morrison 1993](https://doi.org/10.1007/bf02096768), *Topological field theory and rational curves*; [Voisin 1996](https://openalex.org/W2603887727), *A mathematical proof of a formula of Aspinwall and Morrison*; [Katz, Klemm & Vafa 1999](https://doi.org/10.4310/atmp.1999.v3.n5.a6), *M-theory, topological strings and spinning black holes*; [Pandharipande & Thomas 2016](https://doi.org/10.1017/fmp.2016.2), *The Katz–Klemm–Vafa conjecture for surfaces*; [Maulik & Pandharipande 2007](https://doi.org/10.48550/arxiv.0705.1653), *Gromov-Witten theory and Noether-Lefschetz theory*; [Borcherds 1999](https://doi.org/10.1215/s0012-7094-99-09710-7), *The Gross-Kohnen-Zagier theorem in higher dimensions*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Morrison 1984](https://doi.org/10.1007/bf01403093), *On K3 surfaces with large Picard number*


### Leaky Covers of Metric Line Graphs, Cut-Slope Laws, and Ordered-Digraph Flows

`PaperLib.AlgebraicGeometry.Moduli.LeakyCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/LeakyCover.lean) · 68 public theorems · 14 definitions · 1,062 lines

Combinatorial theory of $k$-leaky covers on `TauCeti.DualGraph`, governing piecewise integer affine maps from tropical curves to subdivided metric line graphs with log-canonical vertex leakage `k * G.logCanonicalDegree v`. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TauCeti.DualGraph.LeakyCover`: $k$-leaky covers on a dual graph `G` with integer marking degree vector `x`, carrying a surjective target position map `targetPos`, positive edge slopes `slope`, non-horizontality, and vertex $k$-leaky log-canonical balancing.
- `TauCeti.DualGraph.LeakyCover.halfEdgeSlope`, `TauCeti.DualGraph.LeakyCover.localDegree`: signed half-edge slopes and local flag degree vectors at vertices.
- `TauCeti.DualGraph.LeakyCover.transportIso`, `TauCeti.DualGraph.LeakyCover.reverse`: transport along dual-graph isomorphisms and orientation reversal sending `(k, x)` to `(-k, -x)`.
- `TauCeti.DualGraph.LeakyCover.Aut`, `TauCeti.DualGraph.LeakyCover.edgePermSubgroup`, `TauCeti.DualGraph.LeakyCover.edgeSlopeProd`, `TauCeti.DualGraph.LeakyCover.edgeWeight`: leaky-cover automorphism subgroup of `HalfEdgeAut G`, parallel-edge slope-preserving permutations, edge-slope product, and rational tropical multiplicity weight.
- `TauCeti.DualGraph.LeakyCover.toOrderedDigraph`, `TauCeti.DualGraph.LeakyCover.toCanonicalOrderedDigraph`: induced `FlowPolytope.OrderedDigraph` under strict linear refinements of `targetPos` (canonical when `targetPos` is bijective).

**Main results**

- `TauCeti.DualGraph.LeakyCover.not_isLoop`, `TauCeti.DualGraph.LeakyCover.numLevels_lt_card_vertex`, `TauCeti.DualGraph.LeakyCover.bijective_targetPos_iff_card_vertex_eq`: loop absence, target-level cardinality bounds, and injectivity/bijectivity equivalence.
- `TauCeti.DualGraph.LeakyCover.sum_degree_eq_k_mul_euler`, `TauCeti.DualGraph.LeakyCover.sum_cut_halfEdgeSlope`, `TauCeti.DualGraph.LeakyCover.slope_eq_of_unique_cut_edge`, `TauCeti.DualGraph.sum_logCanonicalDegree_of_tree_cut`, `TauCeti.DualGraph.LeakyCover.slope_eq_of_tree_cut`, `TauCeti.DualGraph.LeakyCover.slope_eq_of_genus_zero_tree_cut`: global $k$-leaky degree law, arbitrary vertex-cut balance, unique bridge cut-slope formula, and tree cut-slope formulas.
- `TauCeti.DualGraph.nonempty_leakyCover_neg_iff`: orientation-reversal duality for existence of leaky covers.
- `TauCeti.DualGraph.LeakyCover.toGraphAutHom_injective`, `TauCeti.DualGraph.LeakyCover.vertexEquiv_eq_one_of_injective_targetPos`, `TauCeti.DualGraph.LeakyCover.branchPerm_eq_one_of_mem_aut`, `TauCeti.DualGraph.LeakyCover.edgePermSubgroupEquivOfInjective`: automorphism rigidity and parallel-edge subgroup isomorphism.
- `TauCeti.DualGraph.LeakyCover.sum_src_sub_sum_dst_slope_eq`: exact vertex flow conservation on the induced `FlowPolytope.OrderedDigraph`.
- `TauCeti.DualGraph.twoVertexFourMarkedGraph`, `TauCeti.DualGraph.twoVertexFourMarkedLeakyCover`, `TauCeti.DualGraph.nonempty_twoVertexFourMarkedLeakyCover`, `TauCeti.DualGraph.isEmpty_twoVertexFourMarkedLeakyCover_unbalanced`: concrete `[Nontrivial]` positive and negative leaky-cover witnesses with `edgeSlopeProd = 3`, `card Aut = 1`, and `edgeWeight = 3`.

**Literature-linked results**

- *theorem, close match* — Proves global and cut-set balancing laws for half-edge slopes, uniqueness of slopes across tree cuts, absence of loops, level-reversal duality, triviality of vertex/branch permutations under injective level orders, and 4-marked witness computations. (68 declarations; Bainbridge, Chen, Gendron et al. 2018)

**Sources**: [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Bainbridge, Chen, Gendron et al. 2018](https://doi.org/10.1215/00127094-2018-0012), *Compactification of strata of Abelian differentials*


### Prestable Dual Graphs, Genus-Zero Trees, Decorated Strata Spaces, and Gluing

`PaperLib.AlgebraicGeometry.Moduli.PrestableStrata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/PrestableStrata.lean) · 68 public theorems · 48 definitions · 1,094 lines

Prestable $n$-pointed dual graphs of arithmetic genus $g$ with $\kappa/\psi$-monomial decorations, forming the free $\mathbb{Q}$-vector space $S_{g,n}$ graded by edge count, together with genus-zero tree characterizations, half-edge isomorphisms, canonical rational trees, and vertex-gluing operators.

**Main declarations**

- `TauCeti.DualGraph`: `incidentHalfEdges`, `markingsAt`, `specialPointCount`, `specialPointCount_eq_componentType_snd`, `sum_specialPointCount`, `arithmeticGenus_eq_zero_iff`, `firstBetti_eq_zero_iff_card_edge_add_one`, `endpoint_ne_of_firstBetti_eq_zero`, `not_isLoop_of_firstBetti_eq_zero`, `exists_valence_eq_one_of_firstBetti_eq_zero`, `HalfEdgeIso`, `glueAtVertex`, `arithmeticGenus_glueAtVertex`, `glueAtVertexIsoRight`.
- `AlgebraicGeometry`: `FinDualGraph`, `MonomialDecoration`, `DecoratedPrestableGraph`, `DecoratedStratum`, `StrataSpace`, `stratumBasis`, `strataSubspaceByEdges`, `isInternal_strataSubspaceByEdges`, `trivialPrestableGraph`, `twoVertexTreeGraph`, `unstableLeafGraph`, `semistableBubbleGraph`, `glueAtVertex`, `glueAtVertex_codimension_add`, `glueAtVertexLinear`, `glueAtVertexLinear_trivialPrestableGraph`, `relationsGeneratedBy`, `instNontrivialStrataSpace`.

**Literature-linked results**

- *theorem, close match* — Proves tree characterizations at b_1 = 0, genus and edge-count formulas under vertex gluing, codimension additivity of glued decorated prestable strata, edge-graded direct-sum decomposition of StrataSpace, and unstable/semistable graph witnesses. (68 declarations; Janda, Pandharipande, Pixton & Zvonkine 2017)

**Sources**: [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Janda, Pandharipande, Pixton & Zvonkine 2017](https://doi.org/10.1007/s10240-017-0088-x), *Double ramification cycles on the moduli spaces of curves*


### Grothendieck's Relative Quot Scheme of Modules, Unification, and Zariski Tangent Space

`PaperLib.AlgebraicGeometry.Moduli.QuotScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/QuotScheme.lean) · 76 public theorems · 25 definitions · 1,121 lines

For a commutative `R`-algebra `S`, an `S`-module `E`, and `k : ℕ`, `TauCeti.CentralBaseChange` equips `A ⊗[R] E` with its canonical `(A ⊗[R] S)`-module structure `(a' ⊗ₜ s) • (a ⊗ₜ e) = (a' * a) ⊗ₜ (s • e)`. We define `quotSubmoduleLocus S` cutting out `(A ⊗[R] S)`-submodules with finite projective rank-`k` `A`-quotient, glue it to Grothendieck's relative Quot scheme `quotScheme R S E k` over `Spec R` (proving separatedness, properness, rank-`0` collapse, and unification with `scheme R E k` at `S = R` and `hilbScheme R S k` at `E = S`), classify square-zero and dual-number deformations (`quotSquareZeroFiberEquiv`, `quotDualNumberFiberEquiv`), and construct rank-`2` witnesses `intPolyProdQuotPoint` and `intPolyProdNonQuotPoint` on `ℤ[X] × ℤ[X]`.

**Main declarations**

- `Module.Grassmannian.quotSubmoduleLocus`, `Module.Grassmannian.quotSubmoduleLocus_le_ker_tfae`, `Module.Grassmannian.quotSubmodule`, `Module.Grassmannian.quotSubmoduleLocusEquiv`, `Module.Grassmannian.quotSubmoduleMapLinearEquiv`
- `Module.Grassmannian.schemeQuotSubmoduleLocus`, `Module.Grassmannian.quotScheme`, `Module.Grassmannian.quotToGrassmannian`, `Module.Grassmannian.quotToSpec`, `Module.Grassmannian.quotSchemeSubmoduleEquiv`, `Module.Grassmannian.quotZeroIsoSpec`, `Module.Grassmannian.quotSelfIsoGrassmannian`, `Module.Grassmannian.quotAlgebraIsoHilb`
- `Module.Grassmannian.quotSubmoduleLocus_squareZeroLift_eq_bot_iff`, `Module.Grassmannian.quotSquareZeroFiberEquiv`, `Module.Grassmannian.quotDualNumberFiberEquiv`, `Module.Grassmannian.intPolyProdQuotPoint`, `Module.Grassmannian.intPolyProdNonQuotPoint`

**Literature-linked results**

- *theorem, close match* — Proves finitely generated ideal closed-immersion and properness of the Quot scheme over Spec R, universal representability of locally free module quotients, isomorphism with the Hilbert scheme for O_S, and Grothendieck's tangent-space formula Hom_A(K, E/K). (76 declarations; Huybrechts & Lehn 2010)

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*


### Fibered Products, Equivariant Fixed Points, and Cyclic Shtuka Chains

`PaperLib.AlgebraicGeometry.Moduli.Shtuka.CyclicChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/Shtuka/CyclicChain.lean) · 68 public theorems · 13 definitions · 976 lines

This module develops equivariant fixed-point equivalences on `Function.fixedPoints`, symmetry, functoriality, equivariant fixed-point descent, and the $3 \times 3$ Fubini commutation equivalence on canonical set-theoretic fibered products (`Function.Pullback`), together with the cyclic Frobenius-shift presentation of $r$-step shtuka chains.

**Main declarations**

- `PaperLib.Function.fixedPointsCongrEquiv`, `PaperLib.Function.piFixedPointsEquiv`: equivalences of fixed-point subtypes across equivariant bijections and indexed dependent products, with `PaperLib.Function.fixedPointsCongrEquiv_def`, `PaperLib.Function.coe_fixedPointsCongrEquiv_apply`, `PaperLib.Function.coe_fixedPointsCongrEquiv_symm_apply`, `PaperLib.Function.fixedPointsCongrEquiv_refl`, `PaperLib.Function.fixedPointsCongrEquiv_symm`, `PaperLib.Function.fixedPointsCongrEquiv_trans`, `PaperLib.Function.piFixedPointsEquiv_def`, `PaperLib.Function.coe_piFixedPointsEquiv_apply`, and `PaperLib.Function.coe_piFixedPointsEquiv_symm_apply`.
- `PaperLib.Function.Pullback.fst_mk`, `PaperLib.Function.Pullback.snd_mk`, `PaperLib.Function.Pullback.condition`, `PaperLib.Function.Pullback.symm`, `PaperLib.Function.Pullback.map`, `PaperLib.Function.Pullback.mapEquiv`, `PaperLib.Function.Pullback.fixedPointsEquiv`, `PaperLib.Function.Pullback.threeByThreeEquiv`: projections, symmetry, functorial maps and equivalences (bridged to `Function.mapPullback` via `PaperLib.Function.Pullback.map_eq_mapPullback` and `PaperLib.Function.Pullback.mapPullback_eq_map`), equivariant fixed-point descent, and the $3 \times 3$ Fubini commutation equivalence on `Function.Pullback`.
- `PaperLib.AlgebraicGeometry.Shtuka.phiShift`, `PaperLib.AlgebraicGeometry.Shtuka.IsShtukaChain`, `PaperLib.AlgebraicGeometry.Shtuka.shtukaChainEquivPullback`: the cyclic Frobenius-shift map $\Phi_S^r : S^r \to (S \times S)^r$, the $r$-step shtuka chain compatibility class, and the canonical equivalence with the fibered product along $\Phi_S^r$.
- `PaperLib.AlgebraicGeometry.Shtuka.cyclicPerm`, `PaperLib.AlgebraicGeometry.Shtuka.cyclicPermStates`, `PaperLib.AlgebraicGeometry.Shtuka.cyclicPermSteps`, `PaperLib.AlgebraicGeometry.Shtuka.isShtukaChain_cyclicPerm`, `PaperLib.AlgebraicGeometry.Shtuka.exists_isShtukaChain`, `PaperLib.AlgebraicGeometry.Shtuka.exists_not_isShtukaChain`: non-identity cyclic-shift shtuka chain witnesses and non-tautology witnesses on `Fin (r + 1)` for $r \ge 2$.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Varshavsky 2004](https://doi.org/10.1007/s00029-004-0343-0), *Moduli spaces of principal F-bundles*; [Drinfeld 1987](https://doi.org/10.1007/bf01078024), *Varieties of modules of F-sheaves*; [Lafforgue 2002](https://doi.org/10.1007/s002220100174), *Chtoucas de Drinfeld et correspondance de Langlands*


### Untilt Uniformizer Charts and Loop-Group Grassmannian Quotients

`PaperLib.AlgebraicGeometry.Moduli.Shtuka.UntiltChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/Shtuka/UntiltChart.lean) · 23 public theorems · 9 definitions · 487 lines

In mixed-characteristic local geometry, choosing a uniformizer $\xi$ of Fontaine's integral de Rham period ring $B_{\mathrm{dR}}^+$ identifies $(B_{\mathrm{dR}}^+, B_{\mathrm{dR}})$ compatibly with formal power and Laurent series $(C^\sharp[[\xi]], C^\sharp((\xi)))$ over an untilt $C^\sharp$, thereby identifying the de Rham coset space $\mathrm{GL}_n(B_{\mathrm{dR}}) / \mathrm{im}(\mathrm{GL}_n(i_{\mathrm{dR}}))$ with the algebraic $\mathrm{GL}_n$ loop-group affine Grassmannian over $C^\sharp$.

**Main declarations**

- `PaperLib.AlgebraicGeometry.Shtuka.LoopGL`, `PaperLib.AlgebraicGeometry.Shtuka.arcGL`, `PaperLib.AlgebraicGeometry.Shtuka.AlgGrGL`, `PaperLib.AlgebraicGeometry.Shtuka.instNontrivialAlgGrGL`: algebraic loop group $\mathrm{GL}_n(R((t)))$, arc subgroup $\mathrm{L}^+\mathrm{GL}_n(R)$, and affine Grassmannian coset space $\mathrm{Gr}_{\mathrm{GL}_n}^{\mathrm{alg}}(R)$.
- `PaperLib.AlgebraicGeometry.Shtuka.map_range_inclBdR_eq_arcGL`, `PaperLib.AlgebraicGeometry.Shtuka.loopQuotientEquivOfRingEquiv`: compatibility of $\mathrm{GL}_n$ arc subgroups and induced left-coset equivalence from compatible ring isomorphisms.
- `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart`, `PaperLib.AlgebraicGeometry.Shtuka.IsCompatibleChart`, `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart.canonical`, `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart.instIsCompatibleChartCanonical`: untilt uniformizer charts, ring-homomorphism compatibility mixin, and canonical formal Laurent chart.
- `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart.loopQuotientEquiv`, `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart.loopQuotientFixedPointsEquiv`: chart-induced bijections on $\mathrm{GL}_n$ loop quotients and equivariant fixed-point loci.
- `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart.exists_isCompatibleChart`, `PaperLib.AlgebraicGeometry.Shtuka.UntiltUniformizerChart.exists_not_isCompatibleChart`: nontrivial positive and negative witnesses for `PaperLib.AlgebraicGeometry.Shtuka.IsCompatibleChart`.

**Sources**: [Frenkel & Ben-Zvi 2004](https://doi.org/10.1090/surv/088), *Vertex Algebras and Algebraic Curves*; [Bosch 2014](https://doi.org/10.1007/978-3-319-04417-0), *Lectures on Formal and Rigid Geometry*; [Zhu 2017](https://doi.org/10.1090/pcms/024/02), *An introduction to affine Grassmannians and the geometric Satake equivalence*; [Mirković & Vilonen 2007](https://doi.org/10.4007/annals.2007.166.95), *Geometric Langlands duality and representations of algebraic groups over commutative rings*; [Fargues & Fontaine 2018](https://doi.org/10.24033/ast.1056), *Courbes et fibrés vectoriels en théorie de Hodge p-adique*


### Deligne–Mumford Boundary Strata, Half-Edge Automorphism Groups, and Brill–Noether Slope Numerics

`PaperLib.AlgebraicGeometry.Moduli.StableCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Moduli/StableCurve.lean) · 84 public theorems · 11 definitions · 1,006 lines

In the Deligne–Mumford compactification $\overline{\mathcal{M}}_{g, I}$ of stable $I$-pointed curves of arithmetic genus $g$ in the stable range $2g - 2 + |I| > 0$, boundary strata correspond to isomorphism classes of stable dual graphs `G : TauCeti.DualGraph ι`, and Knudsen's gluing map is generically a torsor under the half-edge automorphism group `TauCeti.DualGraph.HalfEdgeAut G`.

**Main declarations**

- `TauCeti.DualGraph.instGroupIso`, `TauCeti.DualGraph.instFiniteIso`, `TauCeti.DualGraph.HalfEdgeAut`, `TauCeti.DualGraph.toGraphAutHom`, `TauCeti.DualGraph.IsLoop`, `TauCeti.DualGraph.loopFinset`: graph and half-edge automorphism groups, forgetful homomorphism, and loop edges.
- `TauCeti.DualGraph.stratumDim`, `TauCeti.DualGraph.IsMaximalDegenerate`, `TauCeti.DualGraph.IsStable.three_le_three_mul_genus_add_valence_add_numMarkings`, `TauCeti.DualGraph.IsStable.stratumDim_add_card_edge_add_three`, `TauCeti.DualGraph.IsStable.stratumDim_eq`, `TauCeti.DualGraph.stratumDim_clutch`, `TauCeti.DualGraph.stratumDim_selfClutch`, `TauCeti.DualGraph.IsStable.maxDegenerate_tfae`, `TauCeti.DualGraph.IsMaximalDegenerate.card_vertex_add_two`: boundary stratum dimension, codimension law, clutching additivity, and `List.TFAE` maximal degeneration equivalence.
- `TauCeti.DualGraph.surjective_toGraphAutHom`, `TauCeti.DualGraph.kerToGraphAutMulEquiv`, `TauCeti.DualGraph.card_halfEdgeAut`, `TauCeti.DualGraph.card_vertex_eq_one_or_two_of_card_edge_eq_one`, `TauCeti.DualGraph.card_halfEdgeAut_of_card_edge_eq_one_of_card_vertex_eq_one`, `TauCeti.DualGraph.bijective_toGraphAutHom_of_card_edge_eq_one_of_card_vertex_eq_two`, `TauCeti.DualGraph.card_halfEdgeAut_eq_two_of_card_edge_eq_one_of_isEmpty_of_genus_eq`, `TauCeti.DualGraph.card_halfEdgeAut_eq_one_of_card_edge_eq_one_of_nonempty_or_genus_ne`: loop-flip exact sequence and codimension-one (`|E| = 1`) dichotomy.
- `AlgebraicGeometry.brillNoetherSlope`, `AlgebraicGeometry.mumford_canonical_add_hodge_sub_boundary`, `AlgebraicGeometry.mumford_canonical_eq_smul_add_hodge`, `AlgebraicGeometry.mumford_canonical_decomp`, `AlgebraicGeometry.pos_thirteen_sub_two_mul_div_iff`, `AlgebraicGeometry.brillNoetherSlope_lt_thirteen_div_two_iff`, `AlgebraicGeometry.brillNoetherSlope_eq_thirteen_div_two_iff`, `AlgebraicGeometry.brillNoetherSlope_gt_thirteen_div_two_iff`, `AlgebraicGeometry.two_le_and_brillNoetherSlope_gt_thirteen_div_two_iff`, `TauCeti.DualGraph.singleLoopGraph`, `TauCeti.DualGraph.dumbbellGraph`, `TauCeti.DualGraph.bridgeGraph`: Mumford canonical decomposition, Harris–Mumford slope threshold, and `[Nontrivial]` dual-graph witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the exact sequence relating half-edge and graph automorphisms with kernel (Z/2Z)^{|loops|}, clutching stratum-dimension formulas, pants characterizations of maximal degenerations, and 1-edge stable graph classifications. (73 declarations; Deligne & Mumford 1969)
- *theorem, close match* — Establishes Mumford's canonical-divisor decomposition K = 13 lambda - 2 delta and proves that the Brill-Noether slope drops strictly below 13/2 iff g >= 24. (11 declarations; Harris & Mumford 1982)

**Sources**: [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*; [Harris & Mumford 1982](https://doi.org/10.1007/bf01393371), *On the Kodaira dimension of the moduli space of curves*


