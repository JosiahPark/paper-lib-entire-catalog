# Flag Varieties

Area `PaperLib.AlgebraicGeometry.FlagVarieties` of DeepMind's PaperLib: 29 modules, 1,211 public theorems, 357 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineHomologyBasis` | 50 | Affine Grassmannian Homology Basis, Pontryagin Subalgebra Closure, and Peterson Descent |
| `AffinePaving` | 64 | Opposite-Borel Patch Charts, Flag Zariski Topology, and Affine Pavings |
| `BorelWeilBott` | 24 | Shifted Weyl Action, Demazure Reflection, and Bott's Regularity Theorem |
| `BruhatZariski` | 16 | Zariski Topology on Complete Flags, Bruhat Cells, and Projective Spaces |
| `ClutchingFibration` | 75 | Clutching Fibration Geometry, Vertical Tangent Bundles, and Loop-Group Vanishing |
| `CompleteFlag` | 66 | Complete and Partial Flags, Homogeneous Borel Cosets, and Grassmannian Charts |
| `FanoIncidence` | 12 | Fano Subspace Restriction and Hypersurface Incidence Dimension |
| `FourChartCocycle` | 54 | Four-Chart Clutching Cocycle and Equivariant Line-Bundle Slope Additivity |
| `FrobeniusSplitting` | 38 | Frobenius Splittings of Commutative Rings and Schemes |
| `GrassmannianCell` | 51 | Box Diagrams, Rectangular Complement Tableaux, and Grassmannian Schubert Cells |
| `Hessenberg` | 52 | Hessenberg Varieties and Twin Unitary Quotients |
| `KazhdanLusztigIdeal/Ascent` | 2 | Knutson's Ascent Recursion for Type-A Kazhdan–Lusztig Ideals |
| `KazhdanLusztigIdeal/Basic` | 15 | Opposite Schubert Determinantal Ideals and Field Bridge to Opposite Bruhat Cells |
| `KazhdanLusztigIdeal/Chart` | 50 | Elek–Lu Bott–Samelson Affine Charts and Top-Chart Normal Form in Type A |
| `KazhdanLusztigIdeal/Descent` | 7 | Knutson's Descent Recursion for Type-A Kazhdan–Lusztig Ideals |
| `OsculatingFlag` | 23 | Osculating Flags, Two-Plane Schubert Cycles, and Wronskian Rigidity |
| `OsculatingSchubert` | 60 | Osculating Flags, Osculating Schubert Varieties, Real Subspaces, and Wronskian Divisibility |
| `ParabolicBruhat` | 34 | Parabolic Bruhat Cells and Bott--Samelson Subword Unions |
| `PfaffianPlucker` | 44 | Pfaffian Equations of Grassmannians of Lines |
| `PluckerFunctionField` | 63 | Sorted-Subset Plücker Quadrics, Diagonal Torus Action, and Chart Rationality |
| `PluckerIdeal` | 46 | Alternating Plücker Coordinates, Quadratic Relations, and Affine Chart Reconstruction |
| `RankOnePeterson` | 64 | Rank-One Affine Schubert Pontryagin Formula and Borel Peterson Homomorphism |
| `RelativePosition` | 46 | Relative Position of Complete Flags, Matsumoto Galleries, and Braid Varieties |
| `RichardsonProjection` | 26 | Projected Richardson Varieties and Sottile's Pieri Direct-Sum Decomposition |
| `SchubertCalculus` | 47 | The Grassmannian Schubert Ring, Unimodular Duality, and the BGG–Chevalley Formula |
| `SchubertVariety` | 60 | Schubert Varieties, Opposite Flags, Richardson Varieties, and Projected Correspondences |
| `SchurGysin` | 23 | Bialternant Schur Coefficient Extraction and Grassmann-Bundle Gysin Push-Forward |
| `WeylVolumeFormula` | 82 | Weyl Volume Polynomial, Alternating Factorization, and Regular-Representation Invariants |
| `Zariski` | 17 | Zariski Topology on General Linear Groups and Rank-One Minimal Parabolics |

### Affine Grassmannian Homology Basis, Pontryagin Subalgebra Closure, and Peterson Descent

`PaperLib.AlgebraicGeometry.FlagVarieties.AffineHomologyBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/AffineHomologyBasis.lean) · 50 public theorems · 13 definitions · 1,255 lines

Let `P : RootPairing ι R M N` be a finite reduced crystallographic irreducible root pairing over an Archimedean linearly ordered field `R` with simple base `b : P.Base`, and let `Λ ⊆ M` be a free `R₀`-submodule satisfying `RootPairing.AffineNilHecke.IsWeightLattice R₀ P Λ`. Write `S = SymmetricAlgebra R₀ Λ` and `K = FractionRing S`. Building on `NilHeckeBraid` and `QuantumModule`, this module develops under standard Lean axioms:

1. **Bruhat unitriangularity and bases**: support length bounds on `GrassmannianCosetRep P b`, nonvanishing diagonal localization coefficients, the `K`-basis `affineSchubertBasisK` of `K[Q^∨]`, and the integral `S`-basis `affineSchubertBasisS` of `affineGrassmannianHomology`.
2. **Nil-Hecke stability and fixed-point integrality**: the simple generator action `nilHeckeGen_smul_affineSchubertClass` (reusing `nilHeckeGen_some_smul_etaZero` from `NilHecke`), `nilHeckeSubring`-stability of `H^T_int(Gr)`, and fixed-point integrality `η_μ ∈ H^T_int(Gr)`.
3. **Pontryagin subalgebra closure (under standard Lean axioms)**: linear-reflection nil-Hecke operators `affineLinearNilHeckeGen ∈ nilHeckeSubring` (via `TauCeti.exists_mem_support_weylGroupToPerm_eq` at `none`), the Leibniz–Pontryagin identity `nilHeckeGen_smul_mul_eq`, suffix closure `isGrassmannianCosetRep_of_cons_isReduced`, inductive product closure, and the Pontryagin `S`-subalgebra `affineGrassmannianSubalgebra` with basis `affineSchubertSubalgBasisS` and fixed-point elements `etaFixedPointSubalg`.
4. **Localization-to-integral descent and general parabolic Peterson map**: injectivity of `Algebra.TensorProduct.includeRight` on free `S`-algebras and `b.LocalizedQuantumModule S J`, descent `algHomOfLocalizedEval`, the general parabolic Peterson `S`-linear map `petersonLinearMap`, and the concrete rational `A₂` witness `a2_affineHomologyBasis_witness`.

**Main declarations**

- `GrassmannianCosetRep`, `length_le_of_coeff_affineSchubertClass_ne_zero`, `length_lt_of_coeff_affineSchubertClass_ne_zero`, `coeff_affineSchubertClass_apply_zero_eq_prod`, `coeff_affineSchubertClass_apply_zero_ne_zero`.
- `affineSchubertLinearIndepK`, `affineSchubertSpanK`, `affineSchubertBasisK`, `affineSchubertLinearIndepS`, `affineSchubertBasisS`.
- `affineSchubertClass_eq_zero_of_not_isGrassmannianCosetRep`, `nilHeckeGen_smul_affineSchubertClass`, `nilHeckeSubring_smul_mem_affineGrassmannianHomology`, `etaFixedPoint_mem_affineGrassmannianHomology`.
- `affineLinearNilHeckeGen`, `affineLinearNilHeckeGen_mem_nilHeckeSubring`, `nilHeckeGen_smul_mul_eq`, `isGrassmannianCosetRep_of_cons_isReduced`, `affineSchubertClass_mul_mem_affineGrassmannianHomology`, `mul_mem_affineGrassmannianHomology`, `affineGrassmannianSubalgebra`, `affineSchubertSubalgBasisS`, `etaFixedPointSubalg`.
- `includeRight_injective_of_free`, `localizedQuantumBasisS`, `moduleFree_localizedQuantumModule`, `tensor_eq_sum_of_basis`, `tensor_eq_sum_of_localizedQuantum_coeff`, `eval_etaFixedPointSubalg_of_localized`, `map_one_of_localized`, `map_mul_of_localized`, `algHomOfLocalizedEval`.
- `petersonLinearMap`, `petersonLinearMap_affineSchubertClass_of_isParabolicAffine`, `petersonLinearMap_affineSchubertClass_of_not_isParabolicAffine`, `petersonLinearMap_empty_affineSchubertClass`, `petersonLinearMap_one`, `a2_affineHomologyBasis_witness`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Peterson & Kac 1983](https://doi.org/10.1073/pnas.80.6.1778), *Infinite flag varieties and conjugacy theorems*; [Kostant & Kumar 1986](https://doi.org/10.1016/0001-8708(86)90101-5), *The nil Hecke ring and cohomology of G/P for a Kac-Moody group G*; [Lam & Shimozono 2010](https://doi.org/10.1007/s11511-010-0045-8), *Quantum cohomology of G/P and homology of affine Grassmannian*


### Opposite-Borel Patch Charts, Flag Zariski Topology, and Affine Pavings

`PaperLib.AlgebraicGeometry.FlagVarieties.AffinePaving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/AffinePaving.lean) · 64 public theorems · 25 definitions · 1,497 lines

Opposite-Borel patch matrices $M_w(x) = P_w L_w(x) \in \mathrm{GL}_n(R)$, universal `LDU` transitions over `Localization.Away` at $\Delta_{v, w}$, `flagZariskiTopology` on $\mathrm{Fl}_n(K^n)$, chart and Bruhat cell homeomorphisms, Zariski closedness of Hessenberg and Schubert varieties, $X_{w_0 w}(F^{\mathrm{std}}_\bullet) = \bigsqcup_{u \le w} C_u$, and Bruhat affine pavings.

**Main declarations**

- `PaperLib.AlgebraicGeometry.affineZariskiHomeomorphOfEquiv`, `PaperLib.AlgebraicGeometry.IsAffinePaving`, `IsAffinePaving.isClosed_biUnion_lt`, `IsAffinePaving.isLocallyClosed`, `IsAffinePaving.subtype`, `IsAffinePaving.inter_of_isClosed`.
- `PaperLib.Module.CompleteFlag.PatchIdx`, `patchLowerGL`, `patchGL`, `patchTransitionDelta`, `patchTransitionCoord`, `patchTransitionBorel`, `patchTransitionAlgEquiv`.
- `PaperLib.Module.CompleteFlag.oppBorelChart`, `patchChartEquiv`, `smul_stdCompleteFlag_mem_oppBorelChart_iff`, `flagZariskiTopology`, `patchChartZariskiHomeomorph`, `bruhatCellZariskiHomeomorph`, `bruhatCellZariskiHomeomorphFin`, `isClosed_flagZariski_hessenbergVariety`, `isClosed_flagZariski_stdSchubertVariety`, `stdSchubertVariety_revPerm_mul_eq_biUnion_bruhatCell`, `isAffinePaving_bruhatCell`, `exists_isAffinePaving_bruhatCell`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*; [Deodhar 1985](https://doi.org/10.1007/bf01388520), *On some geometric aspects of Bruhat orderings. I. A finer decomposition of Bruhat cells*


### Shifted Weyl Action, Demazure Reflection, and Bott's Regularity Theorem

`PaperLib.AlgebraicGeometry.FlagVarieties.BorelWeilBott` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/BorelWeilBott.lean) · 24 public theorems · 5 definitions · 528 lines

This module develops the integral shifted (dot) Weyl action on the weight lattice of a finite root datum over `ℤ` without dividing by `2`, proves Demazure's rank-one reflection skew-symmetry and longest-word alternation, and establishes Bott's Weyl-orbit regularity and Demazure Euler-characteristic dichotomy theorem together with concrete rank-one `sl₂` (`A₁`) witnesses on the singular wall and regular negative chamber.

**Main declarations**

- `RootPairing.integralDotAction`, `RootPairing.integralDotActionPerm`, `RootPairing.two_smul_integralDotAction_add_twoWeylVector`, `RootPairing.integralDotAction_one`, `RootPairing.integralDotAction_mul`, `RootPairing.integralDotAction_ofIdx`, `RootPairing.coroot'_integralDotAction_ofIdx`.
- `RootPairing.demazureOperator_single_integralDotAction_ofIdx`, `RootPairing.prod_map_demazureOperator_single_integralDotAction`.
- `RootPairing.integralDotAction_notMem_dominantChamber_of_singular`, `RootPairing.prod_map_demazureOperator_single_eq_zero_of_singular`, `RootPairing.bott_singular_vanishing`, `RootPairing.existsUnique_integralDotAction_mem_dominantChamber_of_regular`, `RootPairing.length_eq_ncard_neg_coroot'_of_integralDotAction_mem_dominantChamber`, `RootPairing.prod_map_demazureOperator_single_eq_of_integralDotAction_mem_dominantChamber`, `RootPairing.bott_regular_orbit_and_euler_characteristic`.

**Sources**: [Jantzen 2007](https://doi.org/10.1090/surv/107), *Representations of Algebraic Groups*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Bott 1957](https://doi.org/10.2307/1969996), *Homogeneous Vector Bundles*; [Demazure 1976](https://doi.org/10.1007/bf01404206), *A very simple proof of Bott's theorem*


### Zariski Topology on Complete Flags, Bruhat Cells, and Projective Spaces

`PaperLib.AlgebraicGeometry.FlagVarieties.BruhatZariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/BruhatZariski.lean) · 16 public theorems · 4 definitions · 712 lines

Quotient Zariski topologies on $\mathrm{Fl}_n(K^n)$ and $\mathbb{P}(K^n)$, closedness of Schubert intersection-dimension loci via minor vanishing, rank characterization and Zariski local closedness of Bruhat cells and projective Schubert strata, and the pure-topology unique open dense orbit theorem.

**Main declarations**

- `Module.CompleteFlag.completeFlagZariskiTopology`, `completeFlagLeftMulHomeomorph`, `continuous_smul_stdCompleteFlag`, `isOpenMap_smul_stdCompleteFlag`, `isIrreducible_orbit_completeFlag`, `isClosed_le_finrank_inf`, `bruhatCell_eq_borel_orbit`, `mem_bruhatCell_iff_finrank_inf`, `isLocallyClosed_bruhatCell`, `isLocallyClosed_smul_bruhatCell`, `isLocallyClosed_bruhatCell_finTwo_rat`.
- `Projectivization.projectivizationZariskiTopology`, `schubertStratum`, `exists_isOpen_inter_schubertStratum_union_of_lt`, `exists_isOpen_inter_schubertStratum_union_succ`.
- `AlgebraicGeometry.subset_closure_and_inter_nonempty_of_isIrreducible_of_isOpen_inter`, `AlgebraicGeometry.existsUnique_isOpen_orbit_of_isIrreducible_finite_isLocallyClosed`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


### Clutching Fibration Geometry, Vertical Tangent Bundles, and Loop-Group Vanishing

`PaperLib.AlgebraicGeometry.FlagVarieties.ClutchingFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/ClutchingFibration.lean) · 75 public theorems · 50 definitions · 1,299 lines

Standard Lean axioms for two-chart clutching fibrations over $\mathbb{P}^1$, Borel fixed-point openness, vertical tangent bundles and section classes of torus-invariant sections, and loop-group $\mathcal{K}$-orbit $H^1$-vanishing.

**Main declarations**

- `AlgebraicGeometry.LaurentBundle`: `TwoChartBase`, `UniversalClutching`, `universalClutchingRightAct`, `ClutchingQuotient`, `universalClutchingLeftAct`, `universalClutchingLeftAct_rightAct_comm`, `clutchingQuotientLeftAct`, `ClutchingFiber`, `TwoChartFiber`, `twoChartFiberFixedSection`, `clutchingFiberEquivTwoChart`, `clutchingFiberEquivTwoChart_witness`, `eq_univ_of_isOpen_of_fixedPoints_subset`, `eq_univ_of_isOpen_of_addFixedPoints_subset`, `borelOpenness_sharpness_int`, `borelOpenness_sharpness_multiplicativeInt`, `borelOpenness_optionFin2_witness`.
- `RootPairing` / `RootPairing.Base` / `RootPairing.AffineCoxeter`: `corootIntPair`, `LoopQuotientMode`, `kOrbitModeSubmodule`, `verticalTangentRoots`, `verticalTangentRoots_eq_negEvalSet`, `verticalTangentWeight`, `verticalTangentBundle`, `finrank_laurentH1_verticalTangentBundle`, `verticalTangentFirstChern`, `verticalTangentFirstChern_eq_parabolicDegreeDefect`, `verticalTangentFirstChern_sum_eq_zero_iff`, `sectionClassOfTInvariant`, `corootQuotient_eq_of_forall_linearMap_int`, `sectionClassOfTInvariant_unique`, `sectionClassOfTInvariant_coweightAct_eq_of_mem_parabolic`, `loopModeToVerticalLaurent`, `clutchingTangentExt`, `clutchingTangentExt_deg_lt`, `surjective_truncatedEval_of_kOrbit_le_range`, `subsingleton_laurentH1_of_kOrbit_le_range`, `kOrbitExtension`, `subsingleton_laurentH1_kOrbitExtension`, `a2_clutchingFibration_tangent_witness`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Pappas & Rapoport 2008](https://doi.org/10.1016/j.aim.2008.04.006), *Twisted loop groups and their affine flag varieties*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*


### Complete and Partial Flags, Homogeneous Borel Cosets, and Grassmannian Charts

`PaperLib.AlgebraicGeometry.FlagVarieties.CompleteFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/CompleteFlag.lean) · 66 public theorems · 21 definitions · 946 lines

This module develops complete and partial subspace filtrations over division rings and fields, identifies the complete flag set $\mathrm{Fl}_n(K^n)$ with the homogeneous coset space $\mathrm{GL}_n(K) / B_n(K)$ of the upper-triangular Borel subgroup, and constructs the canonical pointed bijection between any standard affine chart of `Module.Grassmannian` and $\mathrm{Hom}_R(N_0, M / N_0)$.

**Main declarations**

- `Module.IsCompleteFlag`, `Module.CompleteFlag`, `Module.CompleteFlag.ofBasis`, `Module.stdCompleteFlag`, `Module.CompleteFlag.mapEquiv`, `Module.CompleteFlag.universalQuotientFiber`, `Module.CompleteFlag.universalQuotientStepMap`, `Module.CompleteFlag.lineBundleFiber`
- `Module.IsPartialFlag`, `Module.PartialFlag`, `Module.CompleteFlag.forgetToPartialFlag`, `Module.CompleteFlag.forgetToGrassmannian`
- `Module.completeFlagTwoEquivGrassmannian`, `Module.completeFlagTwoEquivProjectivization`
- `Module.CompleteFlag.stabilizer_stdCompleteFlag`, `Module.CompleteFlag.equivQuotientUpperTriangular`
- `Module.Grassmannian.chartEquivHomQuotient`

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*


### Fano Subspace Restriction and Hypersurface Incidence Dimension

`PaperLib.AlgebraicGeometry.FlagVarieties.FanoIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/FanoIncidence.lean) · 12 public theorems · 3 definitions · 346 lines

This module defines degree-`d` homogeneous polynomial restriction along linear frames in `K^n` and the Fano incidence subspace `I_d(W) ⊆ Pol_d(K^n)` of degree-`d` forms vanishing on a linear subspace `W ⊆ K^n`, proving `GL_{r + 1}(K)`-invariance, basis-independence, surjectivity on linearly independent frames over fields, and the exact Fano incidence fiber dimension formula `(n - 1 + d).choose d - (d + r).choose r` on `TauCeti.finiteGrassmannian K (r + 1) n`.

**Main declarations**

- `Module.Grassmannian.fanoFrameRestrict`: degree-`d` homogeneous polynomial restriction along an `(r + 1)`-tuple of vectors in `K^n`.
- `Module.Grassmannian.fanoIncidenceSubspace`: subspace of degree-`d` forms vanishing on a linear subspace `W ⊆ K^n`.
- `Module.Grassmannian.finrank_homogeneousSubmodule_fin_succ`: binomial dimension `(d + r).choose r` of `MvPolynomial.homogeneousSubmodule (Fin (r + 1)) K d`.
- `Module.Grassmannian.finrank_ker_fanoFrameRestrict`: exact Fano incidence fiber dimension `(n - 1 + d).choose d - (d + r).choose r` for linearly independent frames.
- `Module.Grassmannian.finrank_fanoIncidenceSubspace`: exact Fano incidence fiber dimension on points of `TauCeti.finiteGrassmannian K (r + 1) n`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Debarre 2001](https://doi.org/10.1007/978-1-4757-5406-3), *Higher-Dimensional Algebraic Geometry*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*


### Four-Chart Clutching Cocycle and Equivariant Line-Bundle Slope Additivity

`PaperLib.AlgebraicGeometry.FlagVarieties.FourChartCocycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/FourChartCocycle.lean) · 54 public theorems · 15 definitions · 588 lines

For a group `Γ`, a left `Γ`-set `X`, a torus coordinate group `Gm`, and two group homomorphisms `x₁ x₂ : Gm →* Γ`, we formalize Iritani's four-chart clutching construction on `Bool × Bool` gluing copies of `Gm × Gm × X` into a bundle over $\mathbb{P}^1 \times \mathbb{P}^1$:

- Reflexive and triple cocycle laws (`fourChartTransition_refl`, `fourChartTransition_comp`, `fourChartEquiv`) when `x₁` and `x₂` commute (`∀ z w, Commute (x₁ z) (x₂ w)`).
- Horizontal, vertical, and diagonal slice restrictions (`fourChartTransition_horizontal`, `fourChartTransition_vertical`, `fourChartTransition_diagonal`), recovering two-chart clutching (`twoChartTransition`) along $x_1$, $x_2$, and the pointwise product `diagCochar`.
- Equivariant character transition 1-cocycles (`fourChartCocycle`, `fourChartCocycle_mul`) and additive degree/slope pairings (`cocharDegree_diagCochar`, `lineBundleSlope_diagCochar`).
- Nontrivial witnesses on `Multiplicative ℤ` and a hypothesis-sharpness counterexample on `Equiv.Perm (Fin 3)` refuting the triple cocycle law when `x₁` and `x₂` fail to commute.

**Main declarations**

- `AlgebraicGeometry.LaurentBundle.twoChartTransition`, `twoChartEquiv`
- `AlgebraicGeometry.LaurentBundle.fourChartBase`, `fourChartTransition`, `fourChartEquiv`
- `AlgebraicGeometry.LaurentBundle.fourChartTransition_refl`, `fourChartTransition_comp`
- `AlgebraicGeometry.LaurentBundle.diagCochar`, `fourChartCocycle`, `fourChartCocycle_mul`
- `AlgebraicGeometry.LaurentBundle.cocharDegree`, `cocharDegree_diagCochar`, `lineBundleSlope`, `lineBundleSlope_diagCochar`
- `AlgebraicGeometry.LaurentBundle.fourChartTransition_comp_ne_of_noncommute`

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Segal & Wilson 1985](https://doi.org/10.1007/bf02698802), *Loop groups and equations of KdV type*; [Iritani 2017](https://doi.org/10.2140/gt.2017.21.315), *Shift operators and toric mirror theorem*


### Frobenius Splittings of Commutative Rings and Schemes

`PaperLib.AlgebraicGeometry.FlagVarieties.FrobeniusSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/FrobeniusSplitting.lean) · 38 public theorems · 11 definitions · 690 lines

This module extends `TauCeti.RingTheory.Frobenius.Splitting` and `TauCeti.AlgebraicGeometry.Frobenius.Basic` with Frobenius splittings of schemes in prime characteristic `p`, iterated Frobenius base-change retractions on modules, the canonical Cartier Frobenius splitting on `(ZMod p)[X]`, the section-inverse Frobenius splitting when the absolute Frobenius is an isomorphism, section-bijective scheme pushforward and compatible-ideal descent, and `[Nontrivial]` positive and negative ring and scheme witnesses.

**Main declarations**

- `TauCeti.IsRingFrobeniusSplit`, `TauCeti.FrobeniusSplitting.congr`, `TauCeti.FrobeniusSplitting.iterate_map_pow_mul`, `TauCeti.frobeniusTwistMap`, `TauCeti.FrobeniusSplitting.frobeniusTwistRetraction`, `TauCeti.FrobeniusSplitting.injective_frobeniusTwistMap`.
- `Polynomial.cartierSplitting`, `Polynomial.isCompatible_cartierSplitting_span_X`, `Polynomial.isRingFrobeniusSplit_zmod`, `TauCeti.not_isRingFrobeniusSplit_trivSqZeroExt_zmod`, `TauCeti.not_isRingFrobeniusSplit_quotient_X_pow_zmod`.
- `AlgebraicGeometry.Scheme.FrobeniusSplitting`, `AlgebraicGeometry.Scheme.IsFrobeniusSplit`, `AlgebraicGeometry.Scheme.FrobeniusSplitting.IsCompatiblySplit`, `AlgebraicGeometry.Scheme.FrobeniusSplitting.isReduced`, `AlgebraicGeometry.Scheme.FrobeniusSplitting.ofIsIsoFrobenius`, `AlgebraicGeometry.Scheme.FrobeniusSplitting.pushforward`, `AlgebraicGeometry.Scheme.FrobeniusSplitting.isCompatiblySplit_pushforward_comap`.

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Mehta & Ramanathan 1985](https://doi.org/10.2307/1971368), *Frobenius Splitting and Cohomology Vanishing for Schubert Varieties*


### Box Diagrams, Rectangular Complement Tableaux, and Grassmannian Schubert Cells

`PaperLib.AlgebraicGeometry.FlagVarieties.GrassmannianCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/GrassmannianCell.lean) · 51 public theorems · 13 definitions · 829 lines

Young diagrams inside a `k × m` rectangle, complementary duality, jump-pivot bijections onto `k`-element subsets of `Fin (k + m)`, uniqueness of Littlewood–Richardson tableaux of rectangular complement skew shape `□_{k, m} / λ`, and the reduced-echelon Grassmannian Schubert cell paving over an arbitrary division ring.

**Main declarations**

- `YoungDiagram.FitsInBox`, `YoungDiagram.BoxDiagram`, `YoungDiagram.BoxDiagram.dual`, `YoungDiagram.BoxDiagram.boxTop`, `YoungDiagram.BoxDiagram.pivotEmb`, `YoungDiagram.BoxDiagram.pivotFinset`, `YoungDiagram.BoxDiagram.echelonFreeEntriesEquivFin`, `YoungDiagram.BoxDiagram.equivPowersetCard`, `YoungDiagram.BoxDiagram.card_boxDiagram`.
- `YoungDiagram.BoxDiagram.rectComplementTableau`, `YoungDiagram.BoxDiagram.lrTableau_boxTop_eq_rectComplementTableau`, `YoungDiagram.BoxDiagram.nonempty_lrTableau_boxTop_iff`, `YoungDiagram.BoxDiagram.natCard_lrTableau_boxTop`, `YoungDiagram.BoxDiagram.natCard_lrTableau_boxTop_dual`.
- `Module.Basis.grassmannianSchubertCell`, `Module.Basis.grassmannianSchubertCellEquivFun`, `Module.Basis.pairwiseDisjoint_grassmannianSchubertCell`, `Module.Basis.grassmannian_eq_iUnion_schubertCell`, `Module.Basis.exists_mem_and_notMem_grassmannianSchubertCell`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*


### Hessenberg Varieties and Twin Unitary Quotients

`PaperLib.AlgebraicGeometry.FlagVarieties.Hessenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/Hessenberg.lean) · 52 public theorems · 24 definitions · 868 lines

Reusable theory of Hessenberg varieties $\mathrm{Hess}(A, h)$ on complete flags `Module.CompleteFlag` over division rings and fields, matrix and unitary staircase characterizations, the compact unitary model $H_h(\Lambda) \subseteq U(n) / T^n$, and Cherepanov's twin orbit-space homeomorphism $H_h(\Lambda) / T^n \simeq_t M_h(\Lambda) / T^n$ for injective real spectra $\Lambda$, all under standard Lean axioms.

**Main declarations**

- **General Hessenberg varieties & matrix characterizations** (`PaperLib.Module`): `IsHessenbergFlag`, `hessenbergVariety`, `hessenbergVariety_mono`, `hessenbergVariety_fullHessenberg`, `mem_hessenbergVariety_diagonalHessenberg_iff`, `mapEquiv_mem_hessenbergVariety_iff`, `stdCompleteFlag_mem_hessenbergVariety_mulVecLin_iff`, `smul_stdCompleteFlag_mem_hessenbergVariety_iff`, `unitaryFlagEquivCompleteFlag`, `unitary_smul_stdCompleteFlag_mem_hessenbergVariety_iff`.
- **Twin unitary quotients & Cherepanov homeomorphism** (`PaperLib.AlgebraicGeometry.FlagVariety`): `unitarySpectralMap`, `unitarySpectralMap_eq_iff`, `unitaryHessenbergLift`, `unitaryHessenbergSet`, `unitaryHessenbergSetEquiv`, `hessenbergFlagQuotientHomeomorph`, `staircaseQuotientHomeomorph`, `HessenbergFlagOrbit`, `StaircaseOrbit`, `DoubleTorusOrbit`, `doubleHomeomorphHessenbergFlagOrbit`, `doubleHomeomorphStaircaseOrbit`, `twinOrbitSpaceHomeomorph`, `staircaseOrbitDiagReal_twinOrbitSpaceHomeomorph`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Brosnan & Chow 2018](https://doi.org/10.1016/j.aim.2018.02.020), *Unit interval orders and the dot action on the cohomology of regular semisimple Hessenberg varieties*; [De Mari, Procesi & Shayman 1992](https://doi.org/10.1090/s0002-9947-1992-1043857-6), *Hessenberg Varieties*; [Tymoczko 2006](https://doi.org/10.1353/ajm.2006.0050), *Linear conditions imposed on flag varieties*


### Knutson's Ascent Recursion for Type-A Kazhdan–Lusztig Ideals

`PaperLib.AlgebraicGeometry.FlagVarieties.KazhdanLusztigIdeal.Ascent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/KazhdanLusztigIdeal/Ascent.lean) · 2 public theorems · 1 definitions · 421 lines

This module proves the universal right-$P_s$ invariance and algebraic ascent recursion for Kazhdan–Lusztig ideals on the Elek–Lu top Bott–Samelson chart in type $A_{n-1}$ when $v s > v$ (i.e. $\neg\,\mathrm{IsRightDescent}\,v\,s$).

**Main declarations**

- `Matrix.oppSchubertMinorIdeal_mul_posRoot_pinnedSimple_of_not_isRightDescent`: universal right-$P_s$ invariance of `oppSchubertMinorIdeal v M` over any commutative ring $A$.
- `Matrix.kazhdanLusztigIdeal_append_singleton_of_not_isRightDescent`: appending $s$ extends `kazhdanLusztigIdeal R n v Q'` verbatim to the polynomial ring with one additional variable.
- `Matrix.kazhdanLusztigQuotientAlgEquivPolynomial`: canonical $R$-algebra isomorphism between the quotient coordinate ring for $Q' \mathbin{++} [s]$ and the univariate polynomial ring over the coordinate ring for $Q'$.

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*; [Woo & Yong 2008](https://doi.org/10.1016/j.jalgebra.2007.12.016), *Governing singularities of Schubert varieties*; [Knutson 2009](https://doi.org/10.48550/arxiv.0911.4941), *Frobenius splitting, point-counting, and degeneration*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*


### Opposite Schubert Determinantal Ideals and Field Bridge to Opposite Bruhat Cells

`PaperLib.AlgebraicGeometry.FlagVarieties.KazhdanLusztigIdeal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/KazhdanLusztigIdeal/Basic.lean) · 15 public theorems · 7 definitions · 557 lines

This module defines the opposite Schubert rank function `Matrix.oppSchubertRank`, the universal opposite Schubert determinantal ideal `Matrix.oppSchubertMinorIdeal` over any commutative ring, the Kazhdan–Lusztig ideal `Matrix.kazhdanLusztigIdeal` and variety `Matrix.kazhdanLusztigPoints` on the Elek–Lu top Bott–Samelson chart, and proves the field-level bridge showing that `oppSchubertMinorIdeal v g = ⊥` if and only if $g \in B^- P_u B$ for some $u \ge v$ in strong Bruhat order.

**Main declarations**

- `Matrix.oppSchubertRank`, `Matrix.oppSchubertRank_def`, `Matrix.bruhatLE_iff_oppSchubertRank_le`.
- `Matrix.oppSchubertMinorIdeal`, `Matrix.oppSchubertMinorIdeal_def`, `Matrix.det_submatrix_mem_oppSchubertMinorIdeal`, `Matrix.det_submatrix_mem_oppSchubertMinorIdeal_of_gt`, `Matrix.oppSchubertMinorIdeal_map`.
- `Matrix.genericTopChartMatrix`, `Matrix.genericTopChartMatrix_def`, `Matrix.genericTopChartMatrix_map_eval`, `Matrix.kazhdanLusztigIdeal`, `Matrix.kazhdanLusztigIdeal_def`, `Matrix.kazhdanLusztigPoints`, `Matrix.mem_kazhdanLusztigPoints_iff_oppSchubertMinorIdeal_eq_bot`.
- `Matrix.lowerTriangularToGL`, `Matrix.coe_lowerTriangularToGL`, `Matrix.oppSchubertMinorIdeal_eq_bot_iff_exists_bruhatLE`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Fulton 1992](https://doi.org/10.1215/s0012-7094-92-06516-1), *Flags, Schubert polynomials, degeneracy loci, and determinantal formulas*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*; [Woo & Yong 2008](https://doi.org/10.1016/j.jalgebra.2007.12.016), *Governing singularities of Schubert varieties*; [Kazhdan & Lusztig 1979](https://doi.org/10.1007/bf01390031), *Representations of Coxeter groups and Hecke algebras*


### Elek–Lu Bott–Samelson Affine Charts and Top-Chart Normal Form in Type A

`PaperLib.AlgebraicGeometry.FlagVarieties.KazhdanLusztigIdeal.Chart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/KazhdanLusztigIdeal/Chart.lean) · 50 public theorems · 17 definitions · 984 lines

This module develops the Elek–Lu Bott–Samelson affine charts on type-$A_{n-1}$ matrix groups over an arbitrary commutative ring $R$: elementary simple root subgroups $u_{\pm \alpha_i}(z)$, pinned simple reflection representatives $\dot{s}_i$, the rank-one gluing transition on units, the chart matrices $\phi^{Q,\sigma}(z)$, the top-chart normal form $\phi^Q(z)\,\dot{w}_Q^{-1} \in U_w$, the induced bijections $R^{|Q|} \simeq U_w \simeq B P_w B / B$ for reduced words $Q$, and the diagonal torus weight formula on the top chart.

**Main declarations**

- `Matrix.posRootMatrix`, `Matrix.negRootMatrix`, `Matrix.pinnedSimpleMatrix`, `Matrix.posRootGL`, `Matrix.negRootGL`, `Matrix.pinnedSimpleGL`, `Matrix.posRootSL`, `Matrix.negRootSL`, `Matrix.pinnedSimpleSL`.
- `Matrix.negRootMatrix_eq_posRootMatrix_mul_pinnedSimpleMatrix_mul`.
- `Matrix.bottSamelsonChartMatrix`, `Matrix.bottSamelsonChartGL`, `Matrix.topChartMatrix`, `Matrix.topChartGL`, `Matrix.pinnedWordMatrix`, `Matrix.pinnedWordGL`.
- `Matrix.pinnedWordGL_eq_diagGL_mul_permutationGL`, `Matrix.pinnedWordMatrix_col_eq_smul_single`, `Matrix.topChartGL_mul_pinnedWordGL_inv_mem_unitriangularInversionGroup`, `Matrix.topChartEquivUnitriangular`, `Matrix.topChartEquivBruhatCell`, `Matrix.diagGL_mul_topChartGL_mul_inv`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Elek & Lu 2019](https://doi.org/10.1093/imrn/rnz127), *Bott–Samelson Varieties and Poisson Ore Extensions*; [Demazure 1974](https://doi.org/10.24033/asens.1261), *Désingularisation des variétés de Schubert généralisées*


### Knutson's Descent Recursion for Type-A Kazhdan–Lusztig Ideals

`PaperLib.AlgebraicGeometry.FlagVarieties.KazhdanLusztigIdeal.Descent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/KazhdanLusztigIdeal/Descent.lean) · 7 public theorems · 1 definitions · 984 lines

This module proves the algebraic minor inclusions, exact last-variable minor membership, point-level descent equivalence over any field, and concrete witnesses in $\mathfrak{S}_2$ and $\mathfrak{S}_3$ for Kazhdan–Lusztig ideals and varieties on the Elek–Lu top Bott–Samelson chart in type $A_{n-1}$ when $v s < v$ and $v \not\le w'$ ($w = w' s > w'$).

**Main declarations**

- `Matrix.oppSchubertMinorIdeal_le_mul_pinnedSimple_of_isRightDescent`: universal minor inclusion `oppSchubertMinorIdeal (v * transposition s) M ≤ oppSchubertMinorIdeal v (M * pinnedSimpleMatrix)` over any commutative ring $A$ whenever `IsRightDescent v s`.
- `Matrix.X_last_mem_kazhdanLusztigIdeal`: exact last-variable minor showing that $X_{|Q'|} \in I_{Q' \mathbin{++} [s]}(X^{w' s}_{v\circ})$ over any commutative ring $R$ whenever $Q'$ is reduced for $w'$, $w' s > w'$, and $v \not\le w'$.
- `Matrix.mem_kazhdanLusztigPoints_append_singleton_iff`, `Matrix.kazhdanLusztigPointsEquivOfIsRightDescent`, `Matrix.kazhdanLusztigPointsEquivOfIsRightDescent_apply`, `Matrix.kazhdanLusztigPointsEquivOfIsRightDescent_symm_apply`: point-level descent characterization, explicit equivalence $X^{w' s}_{v\circ}(K) \simeq X^{w'}_{(v s)\circ}(K)$ over any field $K$, and its forward/inverse coordinate formulas.
- `Matrix.kazhdanLusztigIdeal_two_swap`, `Matrix.kazhdanLusztigPoints_three_witness`: concrete witnesses in $\mathfrak{S}_2$ and $\mathfrak{S}_3$.

**Sources**: [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Knutson & Miller 2005](https://doi.org/10.4007/annals.2005.161.1245), *Gröbner geometry of Schubert polynomials*; [Woo & Yong 2008](https://doi.org/10.1016/j.jalgebra.2007.12.016), *Governing singularities of Schubert varieties*; [Knutson 2009](https://doi.org/10.48550/arxiv.0911.4941), *Frobenius splitting, point-counting, and degeneration*


### Osculating Flags, Two-Plane Schubert Cycles, and Wronskian Rigidity

`PaperLib.AlgebraicGeometry.FlagVarieties.OsculatingFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/OsculatingFlag.lean) · 23 public theorems · 4 definitions · 682 lines

This module develops the osculating complete flag of the polynomial space $K[X]_{< n}$ at a point $p \in K$, two-plane Schubert cycles relative to an arbitrary complete flag over a division ring, and the Eisenbud--Harris Wronskian method for intersections of osculating Schubert cycles.

**Main declarations**

- `Polynomial.osculatingSubspace`, `Polynomial.mem_osculatingSubspace_iff`, `Polynomial.osculatingSubspace_zero`, `Polynomial.osculatingSubspace_last`, `Polynomial.monotone_osculatingSubspace`, `Polynomial.finrank_osculatingSubspace`
- `Polynomial.osculatingFlag`, `Polynomial.osculatingFlag_subspace`, `Polynomial.mem_osculatingFlag_subspace_iff`
- `Module.schubertCycle`, `Module.mem_schubertCycle_iff`, `Module.schubertCycle_anti`, `Module.schubertCycle_zero_zero`, `Module.schubertCycle_top`
- `Polynomial.pow_dvd_wronskian_of_pow_dvd`, `Polynomial.wronskian_linear_comb`, `Polynomial.wronskian_mul_left`, `Polynomial.pow_dvd_wronskian_of_mem_osculatingSchubert`, `Polynomial.wronskian_ne_zero_iff_linearIndependent`, `Polynomial.wronskian_ne_zero_of_linearIndependent`, `Polynomial.degree_wronskian_le_of_mem_degreeLT`, `Polynomial.natDegree_wronskian_le_of_mem_degreeLT`
- `Polynomial.osculatingSchubert_iInter_eq_empty_of_gt`, `Polynomial.exists_wronskian_eq_C_mul_prod_of_mem_osculatingSchubert`
- `Polynomial.exists_mem_osculatingSchubert_rat_four`, `Polynomial.exists_not_mem_osculatingSchubert_rat_four`

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Eisenbud & Harris 1983](https://doi.org/10.1007/bf01394242), *Divisors on general curves and cuspidal rational curves*; [Sottile 2000](https://doi.org/10.1080/10586458.2000.10504644), *Real Schubert Calculus: Polynomial Systems and a Conjecture of Shapiro and Shapiro*


### Osculating Flags, Osculating Schubert Varieties, Real Subspaces, and Wronskian Divisibility

`PaperLib.AlgebraicGeometry.FlagVarieties.OsculatingSchubert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/OsculatingSchubert.lean) · 60 public theorems · 17 definitions · 1,223 lines

Reusable Layer 3 infrastructure for osculating flags of the rational normal curve in `Polynomial.degreeLT K m` (`Polynomial.degreeLT_succ_eq_degreeLE` bridges to `degreeLE`), scheme-theoretic and subspace-level osculating Schubert varieties and cells, real Grassmannian points over `ℂ`, and the characteristic-zero Wronskian–Schubert divisibility theorem. The Mukhin–Tarasov–Varchenko reality and transversality theorem, its `@[megatheorem_corollary]` consequences, and base cases and sharpness counterexamples (under standard Lean axioms) live in the companion pillar leaf `PaperLib.AlgebraicGeometry.FlagVarieties.MukhinTarasovVarchenko`.

**Main declarations & Source correspondence**

- `\label{def:ag-flag-osculating-flag}`, `\label{prop:ag-flag-osculating-props}`: `projectiveLinePointEquivOption`, `osculatingBasis`, `osculatingFlag`, `mem_osculatingFlag_some_iff`, `mem_osculatingFlag_none_iff`, `osculatingFlag_some_eq_span_iterate_derivative`, `degreeLTTaylorLinearEquiv`, `map_osculatingFlag_some`, `map_osculatingFlag_none`.
- `\label{def:ag-flag-osculating-schubert}`, `\label{prop:ag-flag-osculating-schubert-props}`: `lamPivotEmb`, `osculatingSchubertIdeal`, `osculatingSchubertSet`, `osculatingSchubertCell`, `osculatingSchubertIdeal_le_ker_toSchemeHom_iff`, `osculatingSchubertCell_subset_osculatingSchubertSet`, `osculatingSchubertSet_eq_iUnion_ge`, `osculatingSchubertCell_eq_sdiff`, `mem_osculatingSchubertCell_iff_forall_le`, `existsUnique_mem_osculatingSchubertCell`, `exists_osculatingSchubert_witness_fin2`.
- `\label{def:ag-flag-real-points}`, `\label{prop:ag-flag-real-criteria}`: `IsRealSubspace`, `IsRealGrassmannianPoint`, `isRealSubspace_iff_exists_basis_real`, `isRealSubspace_iff_conj_invariant`, `isRealSubspace_span_X`, `not_isRealSubspace_span_X_add_I`.
- `\label{thm:ag-flag-wronskian-schubert}`: `hasseWronskian_basis_change`, `hasseWronskian_ne_zero_of_basis`, `natDegree_hasseWronskian_eq_of_mem_osculatingSchubertCell_none`, `exact_pow_dvd_hasseWronskian_of_mem_osculatingSchubertCell_some`, `pow_dvd_hasseWronskian_iff_exists_osculatingSchubertSet`, `natDegree_hasseWronskian_le_iff_exists_osculatingSchubertSet_none`, `exists_osculatingSchubertSet_none_of_hasseWronskian`, and classical Wronskian versions.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Eisenbud & Harris 1983](https://doi.org/10.1007/bf01394242), *Divisors on general curves and cuspidal rational curves*; [Mukhin, Tarasov & Varchenko 2009](https://doi.org/10.4007/annals.2009.170.863), *The B. and M. Shapiro conjecture in real algebraic geometry and the Bethe ansatz*; [Sottile 2000](https://doi.org/10.1080/10586458.2000.10504644), *Real Schubert Calculus: Polynomial Systems and a Conjecture of Shapiro and Shapiro*


### Parabolic Bruhat Cells and Bott--Samelson Subword Unions

`PaperLib.AlgebraicGeometry.FlagVarieties.ParabolicBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/ParabolicBruhat.lean) · 34 public theorems · 4 definitions · 534 lines

This module establishes the parabolic Bruhat cellular decomposition and Bott--Samelson subword cell union on $G / P_J$ for arbitrary Tits systems, together with explicit inversion-coordinate Bruhat cells on the complete flag set $\mathrm{Fl}_n(K^n)$.

**Main declarations**

- `TauCeti.TitsSystem.parabolicSchubertCell`, `TauCeti.TitsSystem.parabolicSchubertCell_tfae`, `TauCeti.TitsSystem.pairwise_disjoint_parabolicSchubertCell`, `TauCeti.TitsSystem.iUnion_parabolicSchubertCell_eq_univ`
- `TauCeti.TitsSystem.rankOneParabolicProd`, `TauCeti.TitsSystem.standardParabolic_singleton_mul_bruhatCell`, `TauCeti.TitsSystem.rankOneParabolicProd_mul_subgroupB`, `TauCeti.TitsSystem.image_mk_rankOneParabolicProd_mul_standardParabolic`
- `Module.CompleteFlag.bruhatCell`, `Module.CompleteFlag.bruhatCellEquivFun`, `Module.CompleteFlag.pairwise_disjoint_bruhatCell`, `Module.CompleteFlag.iUnion_bruhatCell_eq_univ`

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Demazure 1974](https://doi.org/10.24033/asens.1261), *Désingularisation des variétés de Schubert généralisées*; [Deodhar 1987](https://doi.org/10.1016/0021-8693(87)90232-8), *On some geometric aspects of Bruhat orderings II. The parabolic analogue of Kazhdan-Lusztig polynomials*


### Pfaffian Equations of Grassmannians of Lines

`PaperLib.AlgebraicGeometry.FlagVarieties.PfaffianPlucker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/PfaffianPlucker.lean) · 44 public theorems · 4 definitions · 668 lines

Bridges characteristic-free matrix Pfaffians (`PaperLib.LinearAlgebra.ExteriorPower.Pfaffian`) with signed Plücker coordinates and the quadratic Plücker ideal (`PaperLib.AlgebraicGeometry.FlagVarieties.PluckerIdeal`) over arbitrary commutative rings `R` and linearly ordered index types `ι`.

**Main declarations**

- `Module.Grassmannian.universalPluckerSkewMatrix`: universal skew-symmetric Plücker matrix over `MvPolynomial (Set.powersetCard ι 2) R`, with alternating, base-change, and `2 × ι` minor-evaluation API.
- `Module.Grassmannian.pluckerPfaffian`, `Module.Grassmannian.orderedPluckerPfaffian`: `4 × 4` sub-Pfaffians, exact equality `pluckerPfaffian_eq_pluckerQuadric`, permutation symmetry, repeated-index vanishing, Cayley identity, and `4 × 4` congruence covariance.
- `Module.Grassmannian.pfaffianPluckerIdeal`, `Module.Grassmannian.pfaffianPluckerIdeal_eq_pluckerIdeal`, `Module.Grassmannian.pfaffianPluckerIdeal_le_ker_aeval_plucker`, `Module.Grassmannian.card_powersetCard_fin_six_two`, `Module.Grassmannian.card_powersetCard_fin_six_four`, `Module.Grassmannian.pfaffianPluckerIdeal_fin_six`: characteristic-free ideal equality `pfaffianPluckerIdeal R ι = pluckerIdeal R ι 1` and specialization to `G(2, 6) ⊂ ℙ¹⁴`.
- `Module.Grassmannian.exists_fullRank_fin_two_six_rat_annihilating_pfaffianPluckerIdeal`, `Module.Grassmannian.exists_int_fin_two_six_annihilating_pfaffianPluckerIdeal`, `Module.Grassmannian.exists_nonGrassmannian_point_fin_six`, `Module.Grassmannian.exists_zmod_two_pfaffianPluckerIdeal_witness`: `[Nontrivial]` witnesses over `ℚ`, `ℤ`, arbitrary nontrivial commutative rings `R`, and `ZMod 2`.

**Sources**: [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry, Volume 1*


### Sorted-Subset Plücker Quadrics, Diagonal Torus Action, and Chart Rationality

`PaperLib.AlgebraicGeometry.FlagVarieties.PluckerFunctionField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/PluckerFunctionField.lean) · 63 public theorems · 20 definitions · 1,204 lines

Specializes `Module.Grassmannian.pluckerQuadric` to sorted subsets, establishes diagonal torus actions on Grassmannians and Plücker coordinates, and proves that `PluckerFunctionField K ι k` is purely transcendental over `K` of transcendence degree `k * (Fintype.card ι - k)` via explicit affine chart coordinates on every standard chart `J₀`.

**Main declarations**

- `Module.Grassmannian.sortedPluckerQuadric`, `Module.Grassmannian.sortedPluckerQuadric_eq_sum`, `Module.Grassmannian.signless_pluckerQuadric_finFour_ne_zero`.
- `Matrix.pluckerMinor_smul_cols`, `Matrix.pluckerMinor_mul_diagonal`, `Grassmannian.diagAction`, `Grassmannian.instMulActionUnitsGrassmannian`, `TauCeti.finiteGrassmannian.diagAction`, `TauCeti.finiteGrassmannian.pluckerMap_diagAction`.
- `Module.Grassmannian.PluckerConeField`, `Module.Grassmannian.PluckerFunctionField`, `Module.Grassmannian.diagAmbientAlgEquiv`, `Module.Grassmannian.diagConeAlgEquiv`, `Module.Grassmannian.diagFunctionAlgEquiv`, `Module.Grassmannian.pluckerChartRatio`, `Module.Grassmannian.pluckerFunctionFieldAlgEquivChart`, `Module.Grassmannian.isPurelyTranscendental_pluckerFunctionField`, `Module.Grassmannian.trdeg_pluckerFunctionField`.

**Sources**: [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry, Volume 1*; [Harris 1992](https://doi.org/10.1007/978-1-4757-2189-8), *Algebraic Geometry: A First Course*


### Alternating Plücker Coordinates, Quadratic Relations, and Affine Chart Reconstruction

`PaperLib.AlgebraicGeometry.FlagVarieties.PluckerIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/PluckerIdeal.lean) · 46 public theorems · 11 definitions · 1,043 lines

Constructs signed Plücker variables and the quadratic Plücker ideal over any commutative ring `R`, proving universal Plücker vanishing and the dehomogenized chart isomorphism on `D₊(p_{J₀})`.

**Main declarations**

- `Module.Grassmannian.pluckerSortingPerm`, `Module.Grassmannian.signedPluckerVar`: sorting permutation and alternating signed Plücker variables `p_σ`.
- `Module.Grassmannian.pluckerQuadric`, `Module.Grassmannian.pluckerIdeal`: homogeneous degree-`2` quadratic Plücker polynomials and the universal Plücker ideal.
- `Module.Grassmannian.signedPluckerVar_comp_perm`, `Module.Grassmannian.aeval_plucker_signedPluckerVar`, `Module.Grassmannian.aeval_plucker_pluckerQuadric`: alternating symmetry, minor evaluation, and universal quadratic Plücker vanishing.
- `Module.Grassmannian.PluckerChartIdx`, `Module.Grassmannian.pluckerChartMatrix`, `Module.Grassmannian.dehomogPluckerIdeal`: affine chart coordinates, universal normalized chart matrix, and dehomogenized Plücker ideal.
- `Module.Grassmannian.dehomogPluckerQuotientAlgEquiv`, `Module.Grassmannian.isClosedImmersion_spec_pluckerChartOpenToAffineAlgHom`: dehomogenized chart coordinate isomorphism and closed subscheme immersion into `D₊(p_{J₀})`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Hodge & Pedoe 1994](https://doi.org/10.1017/cbo9780511623875), *Methods of Algebraic Geometry, Volume 1*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*


### Rank-One Affine Schubert Pontryagin Formula and Borel Peterson Homomorphism

`PaperLib.AlgebraicGeometry.FlagVarieties.RankOnePeterson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/RankOnePeterson.lean) · 64 public theorems · 7 definitions · 1,298 lines

Develops the explicit rank-one specialization (`[Subsingleton b.support]`, simple root `i₀`, instantiated concretely on `DynkinType.A 1`) of the Kostant–Kumar nil-Hecke homology `affineGrassmannianHomology` and the Borel equivariant small quantum cohomology module `b.LocalizedQuantumModule S ∅`, proving the integral Pontryagin square formula `ξ_{s₀} * ξ_{s₀} = ξ_{s₁ s₀} + α • ξ_{s₀ s₁ s₀}` and its compatibility with the Borel Peterson linear map into `EquivariantQuantumP1`.

**Main declarations**

- **Rank-one root combinatorics, curve-class lattices, and quantum module equivalences**: `RootPairing.Base.rankOne_coe_support`, `RootPairing.Base.rankOne_posRoots`, `RootPairing.Base.rankOne_isPos_iff`, `RootPairing.Base.rankOne_root_eq_or_eq_neg`, `RootPairing.Base.rankOne_highestRoot`, `RootPairing.Base.rankOne_affineSimpleRootIndex_none`, `RootPairing.Base.corootQuotientRankOneEquiv`, `RootPairing.Base.effectiveCorootMonoidRankOneEquiv`, `RootPairing.Base.effectiveQuantumCoeffRankOneAlgEquiv`, `RootPairing.Base.localizedQuantumCoeffRankOneAlgEquiv`, `RootPairing.Base.rankOne_weylGroup_eq_one_or_ofIdx`, `RootPairing.Base.rankOne_parabolicCosetRep_empty_eq`, `RootPairing.Base.rankOneQuantumEquiv`, `RootPairing.Base.rankOneLocalizedQuantumEquiv`.
- **Rank-one affine Weyl decompositions, Grassmannian coset reps, and reduced words**: `RootPairing.AffineNilHecke.rankOne_affineSimpleRefl_none_eq_weylPointTrans`, `RootPairing.AffineNilHecke.rankOne_affineSimpleRefl_some_eq_weylPointTrans`, `RootPairing.AffineNilHecke.rankOne_s1_mul_s0_eq_weylPointTrans`, `RootPairing.AffineNilHecke.rankOne_s0_mul_s1_mul_s0_eq_weylPointTrans`, `RootPairing.AffineNilHecke.rankOne_isGrassmannianCosetRep_s0`, `RootPairing.AffineNilHecke.rankOne_isGrassmannianCosetRep_s1_mul_s0`, `RootPairing.AffineNilHecke.rankOne_isGrassmannianCosetRep_s0_mul_s1_mul_s0`, `RootPairing.AffineNilHecke.rankOne_isReduced_s0`, `RootPairing.AffineNilHecke.rankOne_isReduced_s1_s0`, `RootPairing.AffineNilHecke.rankOne_isReduced_s0_s1_s0`.
- **Rank-one Schubert expansions, Pontryagin formula, and Borel Peterson homomorphism**: `RootPairing.AffineNilHecke.rankOne_affineSchubertClass_s0`, `RootPairing.AffineNilHecke.rankOne_affineSchubertClass_s1_mul_s0`, `RootPairing.AffineNilHecke.rankOne_affineSchubertClass_s0_mul_s1_mul_s0`, `RootPairing.AffineNilHecke.rankOne_affineSchubertClass_s0_mul_self`, `RootPairing.AffineNilHecke.rankOne_s0_mul_self_mem_affineGrassmannianHomology`, `RootPairing.AffineNilHecke.rankOne_borelPeterson_image_s0`, `RootPairing.AffineNilHecke.rankOne_borelPeterson_image_s1_mul_s0`, `RootPairing.AffineNilHecke.rankOne_borelPeterson_image_s0_mul_s1_mul_s0`, `RootPairing.AffineNilHecke.rankOne_quantum_qInv_sigmaS_mul_self`, `RootPairing.AffineNilHecke.rankOne_borelPeterson_map_s0_mul_self`, `RootPairing.AffineNilHecke.rankOne_exists_borelPetersonLinearMap`, `RootPairing.AffineNilHecke.a1_pontryagin_and_peterson_witness`.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Peterson & Kac 1983](https://doi.org/10.1073/pnas.80.6.1778), *Infinite flag varieties and conjugacy theorems*; [Kostant & Kumar 1986](https://doi.org/10.1016/0001-8708(86)90101-5), *The nil Hecke ring and cohomology of G/P for a Kac-Moody group G*; [Lam & Shimozono 2010](https://doi.org/10.1007/s11511-010-0045-8), *Quantum cohomology of G/P and homology of affine Grassmannian*


### Relative Position of Complete Flags, Matsumoto Galleries, and Braid Varieties

`PaperLib.AlgebraicGeometry.FlagVarieties.RelativePosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/RelativePosition.lean) · 46 public theorems · 16 definitions · 1,433 lines

Develops the Weyl-group relative position calculus on `Module.CompleteFlag K n V`, its 0-Hecke and Matsumoto word-gallery characterizations, Demazure composition bounds, framed complete flags, and type-`A` braid matrices and affine braid varieties:

1. **Simple-reflection adjacency (`SimpleAdj`) and Bruhat-step-or-stay (`SimpleAdjOrEq`)**: `Module.CompleteFlag.SimpleAdj`, symmetry, irreflexivity, `LinearEquiv` invariance, the quadratic `(B s_i B)(B s_i B) = B ⊔ B s_i B` composition law `Module.CompleteFlag.SimpleAdj.comp_same`, idempotence of `SimpleAdjOrEq`, distant commutation (`|i - j| ≥ 2`), and the projective-plane braid hexagon (`|i - j| = 1`) over any division ring `K`.
2. **Matsumoto word-independence and Demazure triangle inequality**: `Module.CompleteFlag.WordGallery`, `Module.CompleteFlag.RelaxedGallery`, `Module.CompleteFlag.InRelativePosition`, reduced-word independence `Module.CompleteFlag.wordGallery_eq_of_isReduced_wordProd_eq` via `TauCeti.matsumoto` on the binary-relation monoid, additive-length gallery multiplication `Module.CompleteFlag.InRelativePosition.mul_of_length_add`, and the 0-Hecke Demazure bound `Module.CompleteFlag.RelaxedGallery.exists_bruhatLE_demazureProd` and `Module.CompleteFlag.InRelativePosition.bruhatLE_demazureProd_comp`.
3. **Successive 1D flag quotients, framed complete flags, and braid varieties**: `Module.CompleteFlag.stepQuotient` (`dim_K (F_{i+1} / F_i) = 1`), `Module.FramedFlag`, type-`A` braid matrices `Matrix.braidStepMatrix` (`det = -1`), and affine braid varieties `Matrix.braidVariety` cut out by upper-triangularity of `B_{i_1}(z_1) ⋯ B_{i_l}(z_l) P_w`.
4. **Nontrivial `Fin 3` witnesses**: explicit coordinate-flag gallery of length 3 in `Fl_3(ℚ³)` between `stdOppositeFlag ℚ 3` and `stdCompleteFlag ℚ 3` along both reduced words `[0, 1, 0]` and `[1, 0, 1]` of `Fin.revPerm`, plus a nonempty point of `braidVariety ℚ 3 [0, 1, 0] revPerm`.

**Main declarations**

- `Module.CompleteFlag.SimpleAdj`, `Module.CompleteFlag.SimpleAdj.symm`, `Module.CompleteFlag.SimpleAdj.comp_same`, `Module.CompleteFlag.simpleAdj_comm_of_dist_ge_two`, `Module.CompleteFlag.simpleAdj_braid_of_succ`
- `Module.CompleteFlag.WordGallery`, `Module.CompleteFlag.RelaxedGallery`, `Module.CompleteFlag.wordGallery_eq_of_isReduced_wordProd_eq`, `Module.CompleteFlag.InRelativePosition`, `Module.CompleteFlag.inRelativePosition_iff_forall`, `Module.CompleteFlag.InRelativePosition.finrank_inf_eq`, `Module.CompleteFlag.InRelativePosition.unique`, `Module.CompleteFlag.InRelativePosition.mul_of_length_add`, `Module.CompleteFlag.RelaxedGallery.exists_bruhatLE_demazureProd`, `Module.CompleteFlag.InRelativePosition.bruhatLE_demazureProd_comp`, `Module.CompleteFlag.coordFlag_simpleAdj_mul_transposition`, `Module.CompleteFlag.inRelativePosition_stdOppositeFlag_coordFlag`
- `Module.CompleteFlag.stepQuotient`, `Module.CompleteFlag.finrank_stepQuotient`, `Module.FramedFlag`
- `Matrix.braidStepMatrix`, `Matrix.det_braidStepMatrix`, `Matrix.braidWordMatrix`, `Matrix.braidVariety`
- `Module.CompleteFlag.inRelativePosition_revPerm_stdOpposite_stdComplete_fin_three`, `Matrix.braidVariety_fin_three_revPerm_nonempty`

**Sources**: [Tits 1974](https://doi.org/10.1007/bfb0057391), *Buildings of Spherical Type and Finite BN-Pairs*; [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings: Theory and Applications*


### Projected Richardson Varieties and Sottile's Pieri Direct-Sum Decomposition

`PaperLib.AlgebraicGeometry.FlagVarieties.RichardsonProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/RichardsonProjection.lean) · 26 public theorems · 7 definitions · 1,255 lines

Sottile's ambient coordinate-subspace bound and Pieri direct-sum decomposition for projected Richardson varieties $Y_w^u \subseteq \mathrm{Gr}_K(m, K^n)$ and $Z_w^u \subseteq \mathbb{P}(K^n)$ over an arbitrary division ring $K$, bridged to `Equiv.Perm.KBruhatLE`, `Equiv.Perm.PieriKBruhat`, and `Equiv.Perm.pieriRevSupport`.

**Main declarations**

- `Module.CompleteFlag.IsKBruhatStep`, `isKBruhatStep_def`, `Module.CompleteFlag.IsKBruhatChain`, `Module.CompleteFlag.IsPieriKBruhatChain`, `isPieriKBruhatChain_def`: saturated $m$-Bruhat and Pieri $m$-Bruhat chains.
- `Module.CompleteFlag.kBruhatCover_iff_exists_isKBruhatStep`, `Module.CompleteFlag.kBruhatLE_iff_exists_isKBruhatChain`, `Module.CompleteFlag.pieriKBruhat_iff_exists_isPieriKBruhatChain`, `Module.CompleteFlag.pieriRevSupport_eq_image_rev_apply`: exact bridges to `PaperLib.GroupTheory.Perm.KBruhat`.
- `Module.CompleteFlag.subspace_le_span_of_isKBruhatChain`, `Module.CompleteFlag.subspace_le_span_of_kBruhatLE`, `Module.CompleteFlag.projectedRichardsonProj_subset_span_of_isKBruhatChain`, `Module.CompleteFlag.projectedRichardsonProj_subset_span_pieriRevSupport`: Sottile's ambient coordinate-subspace bound.
- `Module.CompleteFlag.pieriSupportSet`, `pieriSupportSet_def`, `Module.CompleteFlag.pieriSupportSubspace`, `pieriSupportSubspace_def`, `Module.CompleteFlag.pieriComplementSet`, `pieriComplementSet_def`, `Module.CompleteFlag.pieriComplementSubspace`, `pieriComplementSubspace_def`, `Module.CompleteFlag.finrank_pieriSupportSubspace`, `Module.CompleteFlag.iSup_pieriSupportSubspace_eq_span`, `Module.CompleteFlag.iSup_pieriSupportSubspace_eq_span_pieriRevSupport`, `Module.CompleteFlag.iSup_pieriSupportSubspace_sup_complement`, `Module.CompleteFlag.disjoint_iSup_pieriSupportSubspace_complement`, `Module.CompleteFlag.disjoint_pieriSupportSubspace`, `Module.CompleteFlag.finrank_inf_pieriSupportSubspace_eq_one`: Sottile's Pieri direct-sum decomposition and intersection theorem.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Sottile 1996](https://doi.org/10.5802/aif.1508), *Pieri's formula for flag manifolds and Schubert polynomials*; [Knutson, Lam & Speyer 2012](https://doi.org/10.1515/crelle-2012-0045), *Projections of Richardson varieties*


### The Grassmannian Schubert Ring, Unimodular Duality, and the BGG–Chevalley Formula

`PaperLib.AlgebraicGeometry.FlagVarieties.SchubertCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/SchubertCalculus.lean) · 47 public theorems · 14 definitions · 864 lines

The Grassmannian Schubert quotient ring over an arbitrary commutative ring, its free Schubert basis and Borel quotient presentation, Giambelli's determinantal formula, Pieri's horizontal-strip rule, Littlewood–Richardson multiplication, unimodular Poincaré intersection duality, and the Bernstein–Gelfand–Gelfand divided-difference derivation of Chevalley's cap-product formula.

**Main declarations**

- `MvPolynomial.hsymmSym`, `MvPolynomial.schurSym`, `MvPolynomial.schubertIdeal`, `MvPolynomial.SchubertRing`, `MvPolynomial.schubertClass`, `MvPolynomial.specialSchubertClass`, `MvPolynomial.schurSymBasis`, `MvPolynomial.schubertIdeal_restrictScalars_eq_span`, `MvPolynomial.schubertBasis`, `MvPolynomial.borelQuotientAlgEquiv`.
- `MvPolynomial.schubertClass_eq_det_specialSchubertClass`, `MvPolynomial.specialSchubertClass_mul_schubertClass`, `MvPolynomial.schubertClass_mul_schubertClass`, `MvPolynomial.schubertDegree`, `MvPolynomial.schubertDegree_mul_dual`, `MvPolynomial.nontrivial_schubertRing_one_one`.
- `SymmetricAlgebra.augmentation`, `RootPairing.rootDividedDifference`, `RootPairing.wordDividedDifference`, `RootPairing.wordReflection`, `RootPairing.wordDividedDifference_ι_mul`, `RootPairing.augmentation_wordDividedDifference_ι_mul`.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*; [Bernstein, Gelfand & Gelfand 1973](https://doi.org/10.1070/rm1973v028n03abeh001557), *Schubert cells and cohomology of the spaces G/P*


### Schubert Varieties, Opposite Flags, Richardson Varieties, and Projected Correspondences

`PaperLib.AlgebraicGeometry.FlagVarieties.SchubertVariety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/SchubertVariety.lean) · 60 public theorems · 16 definitions · 932 lines

Classical Schubert varieties $X_w(E_\bullet)$, the standard opposite complete flag $E_\bullet'$, opposite Schubert varieties $X^u$, Richardson varieties $X_w^u = X_w \cap X^u$, coordinate subspaces and rank-count splitting criteria, the two-step flag forgetful correspondence $(\varphi, \pi, \psi)$, special Grassmannian Schubert varieties $Y_{(p)}$, and projected Richardson varieties $Y_w^u \subseteq \mathrm{Gr}_K(m, K^n)$ and $Z_w^u \subseteq \mathbb{P}(K^n)$ over an arbitrary division ring $K$.

**Main declarations**

- `Module.stdOppositeFlag`, `Module.stdOppositeFlag_def`, `Module.stdOppositeFlag_subspace`, `Module.mem_stdOppositeFlag_subspace_iff`, `Module.stdOppositeFlag_eq_mapEquiv`: standard opposite complete flag $E_\bullet'$.
- `Module.CompleteFlag.schubertVariety`, `stdSchubertVariety`, `oppSchubertVariety`, `richardsonVariety`, `coordFlag`, `coordSubspace`, `schubertVariety_one`, `schubertVariety_revPerm`, `schubertVariety_anti`, `coordFlag_mem_stdSchubertVariety_iff`, `coordFlag_mem_oppSchubertVariety_iff`, `coordFlag_mem_richardsonVariety_iff`, `stdCompleteFlag_inf_stdOppositeFlag_eq_bot`, `countGE`, `richardson_cut_bounds`, `subspace_splits_interval`, `richardsonVariety_nonempty_iff`: Schubert, opposite Schubert, and Richardson varieties with interval-splitting criteria.
- `Module.CompleteFlag.toGrassmannian`, `toTwoStepFlag`, `PartialFlag.twoStepToGrassmannian`, `PartialFlag.twoStepToProjectivization`, `specialGrassSchubertVariety`, `specialGrassSchubertVariety_eq_image_preimage`, `stdSchubertVariety_pieriCycle_eq_preimage`, `projectedRichardsonGrass`, `projectedRichardsonProj`, `mem_projectedRichardsonProj_iff`: forgetful correspondence, Pieri pullback using `Equiv.Perm.pieriCycle`, and projections.

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Brion & Kumar 2005](https://doi.org/10.1007/b137486), *Frobenius Splitting Methods in Geometry and Representation Theory*; [Richardson 1992](https://doi.org/10.1016/0019-3577(92)90028-j), *Intersections of double cosets in algebraic groups*; [Knutson, Lam & Speyer 2012](https://doi.org/10.1515/crelle-2012-0045), *Projections of Richardson varieties*


### Bialternant Schur Coefficient Extraction and Grassmann-Bundle Gysin Push-Forward

`PaperLib.AlgebraicGeometry.FlagVarieties.SchurGysin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/SchurGysin.lean) · 23 public theorems · 4 definitions · 464 lines

General algebraic infrastructure over arbitrary commutative rings for extracting Schur-basis coordinates of symmetric polynomials via Jacobi's bialternant identity, and for evaluating Darondeau–Pragacz Grassmann-bundle Gysin push-forwards via shifted Jacobi–Trudi determinants.

**Main declarations**

- `MvPolynomial.betaWeight`, `MvPolynomial.betaWeight_def`, `MvPolynomial.betaWeight_apply`, `MvPolynomial.betaWeight_injective_on_colLen_le`, `MvPolynomial.degree_betaWeight`.
- `MvPolynomial.staircaseAlt`, `MvPolynomial.staircaseAlt_def`, `MvPolynomial.isHomogeneous_staircaseAlt`, `MvPolynomial.schurSym_mul_staircaseAlt`, `MvPolynomial.coeff_alternant_betaNumber_betaWeight`.
- `MvPolynomial.coeff_mul_staircaseAlt_eq_schurSymBasis_repr`, `MvPolynomial.schurSymBasis_repr_eq_zero_of_card_ne`, `MvPolynomial.eq_sum_boxDiagram_of_isHomogeneous`.
- `MvPolynomial.grassmannSchurPush`, `MvPolynomial.grassmannSchurPush_def`, `MvPolynomial.map_grassmannSchurPush`, `MvPolynomial.grassmannSchurPush_eq_zero_of_rowLen_lt`, `MvPolynomial.grassmannSchurPush_eq_det_shifted`, `MvPolynomial.grassmannSchurPush_eq_map_schubertClass`.
- `MvPolynomial.grassmannGysinPush`, `MvPolynomial.grassmannGysinPush_def`, `MvPolynomial.grassmannGysinPush_schurSym`, `MvPolynomial.map_grassmannGysinPush`, `MvPolynomial.grassmannGysinPush_schurSym_eq_zero_of_rowLen_lt`, `MvPolynomial.grassmannGysinPush_eq_sum_boxDiagram_of_isHomogeneous`.
- `MvPolynomial.grassmannGysinPush_witness_ne_zero`, `MvPolynomial.grassmannGysinPush_witness_eq_zero`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Pragacz 1988](https://doi.org/10.24033/asens.1563), *Enumerative geometry of degeneracy loci*


### Weyl Volume Polynomial, Alternating Factorization, and Regular-Representation Invariants

`PaperLib.AlgebraicGeometry.FlagVarieties.WeylVolumeFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/WeylVolumeFormula.lean) · 82 public theorems · 8 definitions · 1,483 lines

Coordinate polynomial algebra `MvPolynomial b.support K` of a finite reduced crystallographic root system `P`, centered on the `ρ`-normalized coroot forms `F_i(x) = ⟨x, α_i^∨⟩ / ⟨ρ, α_i^∨⟩` and the Weyl volume / dimension polynomial `weylDimPoly = ∏_{i ∈ Φ_+} F_i`.

**Main declarations**

- `RootPairing.Base.linearPullback`, `RootPairing.Base.weylPolyEquiv`: contravariant linear pullback and left `P.weylGroup` action on `MvPolynomial b.support R`.
- `RootPairing.Base.corootPoly`, `RootPairing.Base.corootProd`, `RootPairing.Base.corootLinearForm`, `RootPairing.Base.weylDimPoly`: coroot forms, Weyl volume polynomial, homogeneity, evaluation at `ρ` / `λ + ρ`, bridge to `TauCeti.sum_coeff_mul_prod_coroot'_weylVector_eq`, and `W`-alternation.
- `RootPairing.Base.weylDimPoly_dvd_of_simple_antiInvariant`, `RootPairing.Base.weylDimPoly_dvd_of_vanish_corootHyperplanes`, `RootPairing.Base.eq_C_eval_one_mul_weylDimPoly_of_simple_antiInvariant`, `RootPairing.Base.eq_C_eval_one_mul_weylDimPoly_of_eval_reflection_neg`, `RootPairing.Base.eq_C_eval_one_mul_weylDimPoly_of_vanish_corootHyperplanes`: UFD factorization and uniqueness of `W`-alternating and coroot-hyperplane-vanishing polynomials in degree `≤ |Φ_+|`.
- `RootPairing.Base.shiftByNegRho`, `RootPairing.Base.homogeneousComponent_shiftByNegRho_of_totalDegree_le`, `RootPairing.Base.degree_one_of_weylDimPoly_eq_nat_mul_antiInvariant`, `RootPairing.Base.degree_one_of_weylDimPoly_eq_nat_mul_leadingPart`: `ρ`-shift equivalence and the integrality / degree-one criterion.
- `Representation.regularSum`, `Representation.invariants_leftRegular_eq_span`, `Representation.finrank_invariants_of_intertwining_leftRegular`, `Representation.eq_zero_of_mem_invariants_of_notMem_of_intertwining_leftRegular`, `RootPairing.Base.eq_zero_of_simple_invariant_of_intertwining_leftRegular`: regular-representation invariants and vanishing in proper submodules, plus `A₂` and `S₃` witnesses.

**Sources**: [Kumar 2002](https://doi.org/10.1007/978-1-4612-0105-2), *Kac-Moody Groups, their Flag Varieties and Representation Theory*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Kaveh & Khovanskii 2012](https://doi.org/10.4007/annals.2012.176.2.5), *Newton-Okounkov bodies, semigroups of integral points, graded algebras and intersection theory*; [Bernstein, Gelfand & Gelfand 1973](https://doi.org/10.1070/rm1973v028n03abeh001557), *Schubert cells and cohomology of the spaces G/P*


### Zariski Topology on General Linear Groups and Rank-One Minimal Parabolics

`PaperLib.AlgebraicGeometry.FlagVarieties.Zariski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/FlagVarieties/Zariski.lean) · 17 public theorems · 15 definitions · 576 lines

Affine Zariski topology on $\mathrm{GL}_n(K)$ over a field $K$, Zariski irreducibility of linear-subspace intersections over infinite fields, and rank-one minimal parabolic subgroups $P_k \le \mathrm{GL}_n(K)$ with block-$2\times 2$ Levi projections.

**Main declarations**

- `Matrix.GeneralLinearGroup.glZariskiTopology`, `glLeftMulHomeomorph`, `glRightMulHomeomorph`, `glInvHomeomorph`, `isIrreducible_glSubspace`, `irreducibleSpace_glZariski`, `isIrreducible_upperTriangularGroup`, `isIrreducible_conj_subgroup`.
- `Matrix.GeneralLinearGroup.blockIndex`, `minimalParabolic`, `mem_minimalParabolic_iff`, `upperTriangularGroup_le_minimalParabolic`, `permutationGL_swap_mem_minimalParabolic`, `isIrreducible_minimalParabolic`, `minimalParabolicToGL2`, `gl2ToMinimalParabolic`, `minimalParabolicToGL2_mem_gl2Borel_iff`.
- Witnesses: `exists_isIrreducible_glTwo_rat`, `minimalParabolic_finTwo_eq_top`.

**Sources**: [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Springer 1998](https://doi.org/10.1007/978-0-8176-4840-4), *Linear Algebraic Groups*


