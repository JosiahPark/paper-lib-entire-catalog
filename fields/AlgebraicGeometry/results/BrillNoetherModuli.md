# Brill Noether Moduli

Area `PaperLib.AlgebraicGeometry.BrillNoetherModuli` of DeepMind's PaperLib: 49 modules, 1,244 public theorems, 503 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AffineLciLift` | 10 | Affine LCI Flat Deformation Lifting over the Artinian Tower |
| `ArtinTorsorLift` | 25 | Artinian Square-Zero Torsor Theory and First-Order Lifts |
| `ArtinTowerKoszul` | 44 | Affine LCI Deformation Lifting over the Power-Series Artinian Tower |
| `BlockHilbertMumford` | 30 | Polynomial Representations, Cartan Decomposition, and Hilbert–Mumford Criterion |
| `BlockLinearGIT` | 2 | Linear GIT for Products of General Linear Groups |
| `BlockLinearReductivity` | 1 | Linear Reductivity of Block General Linear Group Representations |
| `BundleDetIso` | 10 | Local freeness from flat stalks and short-exact determinant multiplicativity |
| `BundleLatticeSheaf` | 36 | Bundle Lattice Sheaves and Adelic Degree Formula on Curves |
| `BundleLatticeTensor` | 7 | Adelic Realization and Tensor Products of Curve Vector Bundles |
| `CastelnuovoNumber` | 60 | Castelnuovo's Extremal Genus Bound and Rectangular Hook-Length Enumerative Numbers |
| `CurveBundleLattice` | 9 | Adelic Bundle Lattices, Saturated Sublattices, and Plücker Semistability on Curves |
| `CurveConormal` | 4 | The Conormal Isomorphism for a Smooth Proper Curve |
| `CurveDetDegree` | 9 | Vector-bundle degree equals determinant degree on a regular proper curve |
| `CurveEvalKernel` | 6 | Multi-Point Evaluation Kernel on a Regular Proper Curve |
| `CurvePowerBundle` | 32 | Poincaré Bundle, Pushforward Filtration, and Brill–Noether Evaluation Morphism on `C^n` |
| `CurvePowerEuler` | 17 | Euler Characteristics and Top-Degree Intersection Pairing on `C^n` |
| `CurvePowerLocus` | 8 | Determinantal Nonvanishing Locus of the Brill–Noether Evaluation Map |
| `CurvePowerScheme` | 55 | Cartesian Powers of a Smooth Proper Curve, Point Slices, and Diagonals |
| `CurvePowerSpec` | 22 | Line-Bundle Specifications and Word Induction on `C^n` |
| `DeterminantalLocus` | 41 | Determinantal Kernel-Dimension Ideals, Zariski Tangent Maps, and Porteous Codimension |
| `DiagonalRestriction` | 49 | Point Restriction, Diagonal Contraction, and Poincaré Duality on $H_g^{\otimes n}$ |
| `DvrBundleDegree` | 5 | Flat invariance of vector-bundle degree over a DVR |
| `DvrMatrixFactor` | 25 | DVR Valuation Matrix Algebra and Factorizations on Curves |
| `DvrSmoothingRank` | 11 | DVR regular-sequence lifting, node-smoothing Fitting criterion, and 2-term Euler characteristic |
| `ExteriorFiltration` | 9 | Exterior Power Short Exact Sequences |
| `FlagBundleQuot` | 1 | Universal Quotient Bundle on the Flag Bundle Tower |
| `FlagBundleTower` | 41 | Flag Bundle Tower and K-Theoretic Pushforward Formula |
| `FlagBundleVanish` | 6 | Flag Bundle Locally Split Section and Pushforward Vanishing |
| `FlagPushDet` | 49 | Kempf–Laksov Determinantal Formula and Brill–Noether Nonvanishing |
| `FlagPushPoly` | 61 | Flag-Bundle Pushforward Polynomials and Binomial Transform |
| `GonalityLocus` | 65 | Curve Gonality, Function-Field Gonality, Castelnuovo–Severi Bounds, and Hurwitz Strata |
| `GrassmannAlgebra` | 124 | Formal Curve-Power Cohomology Algebra $H_g^{\otimes n}$ |
| `KempfOptimalFlag` | 22 | Kempf Optimal Flags, Galois Descent, and Levi Semistability |
| `KoszulComplex` | 61 | Koszul Complexes, Locality, and Filtered Euler Characteristics |
| `LangtonExtension` | 2 | Langton's DVR subbundle extension for prestable curve families |
| `LeviSemiInvariant` | 1 | Integral Levi Semi-Invariant Polynomials on Minimal-Weight Plücker Slices |
| `LimitLinearSeries` | 79 | Eisenbud–Harris Limit Linear Series, Vanishing Sequences, and Compact-Type Additivity |
| `LineBundleFiltration` | 17 | Line-Bundle Filtrations and Filtered Koszul Euler Characteristics |
| `LocalNodeLift` | 8 | Local LCI structure of nodal curves in affine space |
| `NodalDerivationLift` | 4 | Local Derivation Lifting and Nodal Smoothing Sections |
| `NodalSmoothingCohom` | 9 | Projective Cohomology Finiteness, Prestable Connectedness, and DVR Base Change |
| `PluckerConvexHull` | 49 | Plücker Coordinates, Rational Convex Hulls, and Common Flag Bases |
| `ProjBundlePush` | 13 | Projective Bundle Pushforward and Euler Characteristic |
| `ProjBundleTaut` | 5 | Tautological Quotient and Kernel Bundle on a Projective Bundle |
| `SpecialLinearWeyl` | 15 | Weyl Complete Reductivity for Products of Special Linear Lie Algebras |
| `SymmetricEuler` | 5 | Symmetric Power Euler Characteristic Recursions |
| `SymmetricFiltration` | 7 | Symmetric Power Filtrations |
| `SymmetricSplitting` | 38 | Characteristic-Free Symmetric Power Splitting and Filtration Morphisms |
| `ThetaChern` | 35 | Theta Class Top Intersection and Brill–Noether Chern Roots |

### Affine LCI Flat Deformation Lifting over the Artinian Tower

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.AffineLciLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/AffineLciLift.lean) · 10 public theorems · 4 definitions · 788 lines

This module establishes the inductive existence of flat lifts `I_{n+1} ◁ P_{n+1}` of an ideal `I_n ◁ P_n` in a `FlatLiftChain` whose base ideal `I_0 ◁ k[y_0, ..., y_{r-1}]` is locally generated by regular sequences (`IsLocallyRegularIdeal`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsFlatLiftStep`, `FlatLiftChain`, `FlatLiftChain.extend`, `FlatLiftChain.base`, `exists_flatLift_succ`

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Hartshorne 2009](https://doi.org/10.1007/978-1-4419-1596-2), *Deformation Theory*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*; [Hartshorne & Hirschowitz 1985](https://doi.org/10.1007/bfb0074998), *Smoothing algebraic space curves*; [Sernesi 1984](https://doi.org/10.1007/bf01403088), *On the existence of certain families of curves*


### Artinian Square-Zero Torsor Theory and First-Order Lifts

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.ArtinTorsorLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/ArtinTorsorLift.lean) · 25 public theorems · 11 definitions · 1,235 lines

This module develops the axiomatic square-zero extension torsor (`ArtinRingStep`, `torsorAct`, `existsUnique_torsorAct`), localization and ring-equivalence compatibility (`away`, `torsorAct_map_away`, `torsorAct_map_equiv`), and first-order normal-bundle lifts (`trivialFirstOrderLift`, `firstOrderLift`) used to glue affine LCI deformations on overlaps.

**Public declarations** (extracted from source; the module docstring lists none)

`ArtinRingStep`, `ArtinRingStep.IsFlatLift`, `ArtinRingStep.torsorAct`, `ArtinRingStep.existsUnique_torsorAct`, `polyArtinStep`, `locMkPow`, `ArtinRingStep.awayProj`, `ArtinRingStep.awayToBase`, `ArtinRingStep.awayMulTop`, `ArtinRingStep.away`, `trivialFirstOrderLift`, `firstOrderLift`

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Illusie 1971](https://doi.org/10.1007/bfb0059052), *Complexe Cotangent et Déformations I*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Affine LCI Deformation Lifting over the Power-Series Artinian Tower

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.ArtinTowerKoszul` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/ArtinTowerKoszul.lean) · 44 public theorems · 14 definitions · 1,193 lines

This module develops the purely algebraic deformation theory over the Artinian quotients $A_n = k\llbracket t \rrbracket / (t^{n+1})$ needed for the Hartshorne–Hirschowitz unobstructed nodal curve smoothing theorem:

- **Power-series Artinian tower** (`ArtinRing`, `artinT`, `artinProj`, `artinToField`, `artinZeroEquiv`, and multivariate polynomial lifts `PolyArtin`, `polyArtinProj`, `polyToBase`, `polyMulTop`): exact kernels, $t$-annihilator characterizations, and top-degree multiplication identities.
- **Regular sequences and Koszul relations** (`mem_koszul_of_isWeaklyRegular`, `cotangent_basis_of_isWeaklyRegular`, `inter_smul_le_koszul_sup_smul`, `projective_cotangent_of_locally_regular`): if $I_0 \triangleleft P_0$ is locally generated by regular sequences at all maximal ideals containing $I_0$, then every relation in $K_0 \cap I_0 P_0^m$ lies in $\mathrm{Koszul}(f) + I_0 K_0$, and $I_0/I_0^2$ is projective over $P_0/I_0$.
- **Inductive affine LCI lifting and torsor action** (`FlatLiftChain`, `exists_flatLift_succ`, `torsorAct`, `torsorAct_isFlatLift`, `existsUnique_torsorAct`, `firstOrderLift`, and localization/overlap compatibility): flat lifts of $I_n \triangleleft P_n$ to $I_{n+1} \triangleleft P_{n+1}$ exist and form a torsor under $\mathrm{Hom}_{B_0}(I_0/I_0^2, B_0)$ compatibly with localization away from any element.

**Public declarations** (extracted from source; the module docstring lists none)

`ArtinRing`, `artinT`, `artinProj`, `artinToField`, `artinZeroEquiv`, `PolyArtin`, `polyArtinProj`, `polyToBase`, `polyArtinZeroEquiv`, `polyLiftBase`, `polyMulTop`, `koszulSubmodule`, `mem_koszul_of_isWeaklyRegular`, `cotangentBasisOfIsWeaklyRegular`, `cotangentBasisOfIsWeaklyRegular_apply`, `IsLocallyRegularIdeal`, `mem_koszul_sup_smul_ker_of_isLocallyRegular`, `projective_cotangent_of_isLocallyRegular`

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Polynomial Representations, Cartan Decomposition, and Hilbert–Mumford Criterion

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.BlockHilbertMumford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/BlockHilbertMumford.lean) · 30 public theorems · 16 definitions · 1,119 lines

Foundational representation theory and Hilbert–Mumford numerical criterion for polynomial matrix representations of a block general linear group `H = ∏_{k : Fin m} GL_{d k}`:

1. **Polynomial representations (`BlockLinearRep`)**: coordinate variables `BlockGroupVar d`, evaluation `blockGroupEval`, integer determinant powers `zpowPoly`, diagonal elements `glDiagonal`, unipotent elements `unipotentGL`, denominator clearing `exists_clearDetDenom`, and functorial evaluation `BlockLinearRep.eval`.
2. **Cartan decomposition (`cartan_decomp_valuationSubring`)**: over any valuation subring `R` of a field `L`, every `A ∈ GL_n(L)` factors as `u₁ * glDiagonal t * u₂` with `u₁, u₂ ∈ GL_n(R)`.
3. **Hilbert–Mumford numerical criterion (`exists_destabilizing_onePS_of_zero_in_closure`)**: if `0` lies in the Zariski closure of `H(F) · v` for a nonzero vector `v` over an algebraically closed field `F`, then there exist `h ∈ H(F)` and a one-parameter subgroup `μ` with strictly positive weights on all nonzero coordinates of `ρ.eval h *ᵥ v`.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.KempfFlag`:
- `BlockGroupVar`, `blockGroupEval`, `blockGroupEval_inl`, `blockGroupEval_inr`, `map_blockGroupEval`, `zpowPoly`, `aeval_zpowPoly`, `zpowPoly_units`
- `glDiagonal`, `glDiagonal_val`, `glDiagonal_one`, `glDiagonal_mul`, `glDiagonal_inv`, `glDiagonal_map`
- `BlockLinearRep`, `BlockLinearRep.eval`, `BlockLinearRep.eval_apply`, `BlockLinearRep.eval_one'`, `BlockLinearRep.eval_mul'`, `BlockLinearRep.eval_diag'`, `BlockLinearRep.eval_inv`, `BlockLinearRep.eval_map`
- `unipotentGL`, `unipotentGL_val`, `unipotentGL_inv_val`, `BlockEntryVar`, `blockDetPoly`, `blockDetPoly_def`, `blockDetAllPoly`, `blockDetAllPoly_def`, `blockDetAllPoly_ne_zero`, `exists_clearDetDenom`
- `cartan_decomp_valuationSubring`, `orbitIdeal`, `mem_orbitIdeal`, `exists_destabilizing_onePS_of_zero_in_closure`
- Defining representation and non-vacuity witnesses: `definingBlockLinearRep`, `definingBlockLinearRep_eval`, `zero_mem_orbitIdeal`, `one_notMem_orbitIdeal`, `X_zero_mem_orbitIdeal_defining_two_zero`, `X_zero_notMem_orbitIdeal_defining_two_basis`

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*; [Ramanan & Ramanathan 1984](https://doi.org/10.2748/tmj/1178228852), *Some remarks on the instability flag*; [Haboush 1975](https://doi.org/10.2307/1970974), *Reductive Groups are Geometrically Reductive*


### Linear GIT for Products of General Linear Groups

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.BlockLinearGIT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/BlockLinearGIT.lean) · 2 public theorems · 5 definitions · 850 lines

Symmetric-power invariant separation and integral descent for polynomial matrix representations of a block general linear group `H = ∏_{k : Fin m} GL_{d k}`:

1. **Symmetric-power representation and invariant separation (`exists_invariant_poly_of_zero_not_in_closure`)**: combining `BlockLinearRep` with complete reducibility (`exists_invariant_complement` from `BlockLinearReductivity`) produces an `H(F)`-invariant polynomial vanishing at `0` and nonvanishing at `v` whenever `0` does not lie in the Zariski closure of the orbit `H(F) · v` over a characteristic-`0` field `F`.
2. **Integral descent (`exists_int_invariant_poly_of_semistable`)**: combining the Hilbert–Mumford numerical criterion (`exists_destabilizing_onePS_of_zero_in_closure` from `BlockHilbertMumford`) with invariant separation and rationality descent yields an integral `H(K)`-invariant polynomial vanishing at `0` and nonvanishing at any Hilbert–Mumford semistable nonzero vector `v` over a characteristic-`0` field `K`.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.KempfFlag`:
- `exists_invariant_poly_of_zero_not_in_closure`: invariant polynomial separation over any characteristic-`0` field `F`.
- `exists_int_invariant_poly_of_semistable`: integral invariant polynomial descent for Hilbert–Mumford semistable nonzero vectors over any characteristic-`0` field `K`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*; [Haboush 1975](https://doi.org/10.2307/1970974), *Reductive Groups are Geometrically Reductive*; [Ramanan & Ramanathan 1984](https://doi.org/10.2748/tmj/1178228852), *Some remarks on the instability flag*


### Linear Reductivity of Block General Linear Group Representations

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.BlockLinearReductivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/BlockLinearReductivity.lean) · 1 public theorems · 11 definitions · 1,107 lines

Complete reducibility (`exists_invariant_complement`) for polynomial matrix representations `BlockLinearRep` of `H = ∏_{k : Fin m} GL_{d k}` over any field `F` of characteristic `0`:

1. Dual-number differentiation (`dualDeriv`) producing a Lie algebra representation of `∏_{k : Fin m} sl_{d k}(F)` on `Fin N → F`, with integer-diagonalizable Cartan elements and finite Taylor series along one-parameter unipotent subgroups.
2. Decomposition into central-torus weight spaces, application of Weyl complete reducibility (`exists_lie_compl`), and lifting invariance from `∏ sl_{d k}` back to `∏ GL_{d k}` via diagonal matrices and transvections (`Matrix.TransvectionStruct`).

**Main declarations**

- In `TauCeti.AlgebraicGeometry.KempfFlag`:
- `exists_invariant_complement`: complete reducibility of any `BlockLinearRep` of `∏_{k : Fin m} GL_{d k}` over a characteristic-`0` field `F`.

**Sources**: [Humphreys 1975](https://doi.org/10.1007/978-1-4684-9443-3), *Linear Algebraic Groups*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Haboush 1975](https://doi.org/10.2307/1970974), *Reductive Groups are Geometrically Reductive*; [Ramanan & Ramanathan 1984](https://doi.org/10.2748/tmj/1178228852), *Some remarks on the instability flag*


### Local freeness from flat stalks and short-exact determinant multiplicativity

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.BundleDetIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/BundleDetIso.lean) · 10 public theorems · 6 definitions · 1,323 lines

This module establishes two foundational results for vector bundles on schemes in Lean with standard axioms:

1. **Local freeness from flat stalks (`isFiniteLocallyFree_of_flat_stalks`)**: On a locally Noetherian scheme `X`, a quasi-coherent `𝒪_X`-module of finite type whose stalks are all flat is finite locally free; on an integral scheme its rank is constant (`fixedRankOfRankAt`).
2. **Short-exact multiplicativity of the determinant (`determinantShortExactIso`)**: On any scheme `X`, a short exact sequence `0 → E₁ → E₂ → E₃ → 0` of fixed-rank vector bundles of ranks `r₁`, `r₁ + r₃`, `r₃` induces a canonical isomorphism `det E₁ ⊗ det E₃ ≅ det E₂`, obtained by gluing `exteriorPower.projectiveShortExactDetEquiv` across the affine-open basis.

**Main declarations**

- In `TauCeti.AlgebraicGeometry`:
- `flat_sections_of_flat_stalks`, `isFiniteLocallyFree_of_flat_stalks`, `fixedRankOfRankAt`: local freeness from flat stalks on locally Noetherian schemes and constant rank on integral schemes.
- `extPowObj`, `wedgeSectionsMap`, `bijective_wedgeSectionsMap_of_isAffineOpen`, `bijective_sectionsFunctor_μ_of_isAffineOpen`, `affineOpen_fixedRank_data`: affine-open comparison isomorphisms for exterior powers and tensor products of quasi-coherent modules.
- `determinantShortExactIso`: canonical determinant isomorphism `det E₁ ⊗ det E₃ ≅ det E₂` for a short exact sequence `0 → E₁ → E₂ → E₃ → 0` of fixed-rank vector bundles on any scheme `X`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Knudsen & Mumford 1976](https://doi.org/10.7146/math.scand.a-11642), *The projectivity of the moduli space of stable curves. I: Preliminaries on "det" and "Div"*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Bundle Lattice Sheaves and Adelic Degree Formula on Curves

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.BundleLatticeSheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/BundleLatticeSheaf.lean) · 36 public theorems · 28 definitions · 1,451 lines

For a proper integral curve `C` over a field `k` whose codimension-one local rings are discrete valuation rings, this file builds the sheaf-theoretic foundation of `BundleLattice C r`, local trivializations into `FixedRank C r`, and the exact adelic degree formula via elementary modifications and Cartan/Smith diagonalization.

**Main declarations**

- `TauCeti.AlgebraicGeometry.CurveBundleLattice.rationalVec`, `rationalVecπ`, `rationalVecι`, `rationalVecEquiv`, `rationalVecMulMat`: ambient rational-vector sheaf `𝒦_C^r` and matrix action.
- `BundleLattice`, `BundleLattice.trivial`, `BundleLattice.detDivisor`, `BundleLattice.latticeDegree`, `BundleLattice.sections`, `BundleLattice.submodule`, `BundleLattice.toSheaf`, `BundleLattice.ι`, `BundleLattice.sectionMk`, `BundleLattice.sectionVec`: adelic bundle lattices, determinant Weil divisors, and lattice sheaves.
- `BundleLattice.trivializeOver`, `BundleLattice.isFiniteLocallyFree_toSheaf`, `BundleLattice.toFixedRank`, `BundleLattice.trivialIsoFree`, `BundleLattice.leftMul`, `BundleLattice.leftMulIso`: local trivializations, constant-rank bundles, and global basis change.
- `BundleLattice.elemModPoint`, `BundleLattice.vectorBundleDegree_elemModPoint`, `BundleLattice.vectorBundleDegree_toFixedRank`, `BundleLattice.latticeDegree_leftMul`: elementary modifications and the exact adelic degree formula `vectorBundleDegree k Λ.toFixedRank = Λ.latticeDegree k`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_28), *Généralisation des fonctions abéliennes*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*


### Adelic Realization and Tensor Products of Curve Vector Bundles

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.BundleLatticeTensor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/BundleLatticeTensor.lean) · 7 public theorems · 12 definitions · 1,096 lines

Let `C` be a proper integral curve over a field `k` whose codimension-one local rings are discrete valuation rings. Building on `BundleLatticeSheaf` (which attaches a constant-rank vector bundle `Λ.toFixedRank` to every `BundleLattice C r` and proves the exact adelic degree formula `vectorBundleDegree k Λ.toFixedRank = Λ.latticeDegree k`), this file establishes bundle realization by adelic lattices, the Kronecker-product sheaf tensor isomorphism, and the tensor product degree and Mumford-slope formulas.

**Main declarations**

- `TauCeti.AlgebraicGeometry.CurveBundleLattice.exists_mem_freeIso`, `exists_bundleLattice_iso`: local trivializations and adelic lattice realization of arbitrary `E : FixedRank C r`.
- `BundleLattice.tensor`, `BundleLattice.detDivisor_tensor`, `BundleLattice.latticeDegree_tensor`, `BundleLattice.tensorIso`: Kronecker product of lattices, determinant divisor and degree formulas, and sheaf isomorphism `Λ₁.toSheaf ⊗ Λ₂.toSheaf ≅ (Λ₁.tensor Λ₂).toSheaf`.
- `vectorBundleDegree_tensor_of_isCurveOver`, `mumfordSlope_tensor_of_isCurveOver`: `deg_k(E₁ ⊗ E₂) = r₂ · deg_k(E₁) + r₁ · deg_k(E₂)` and `μ_k(E₁ ⊗ E₂) = μ_k(E₁) + μ_k(E₂)`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_28), *Généralisation des fonctions abéliennes*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*; [Maruyama 1981](https://doi.org/10.1007/bf01450706), *The theorem of Grauert-Mülich-Spindler*


### Castelnuovo's Extremal Genus Bound and Rectangular Hook-Length Enumerative Numbers

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CastelnuovoNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CastelnuovoNumber.lean) · 60 public theorems · 5 definitions · 828 lines

Flags: 3 formalization caveats

This module formalizes the extremal and enumerative numerical invariants governing opposite regimes of Brill–Noether curve geometry:

1. **Castelnuovo's extremal genus number**: Euclidean quotient `AlgebraicGeometry.castelnuovoQuotient` and remainder `AlgebraicGeometry.castelnuovoRemainder` of `d - 1` upon division by `r - 1`, Castelnuovo's piecewise-quadratic genus bound `AlgebraicGeometry.castelnuovoNumber`, its Hilbert-function sum and doubled quadratic identities, low-degree vanishing threshold `castelnuovoNumber d r = 0 ↔ d ≤ r` (for `2 ≤ r`), plane-curve genus `(d - 1).choose 2` (`r = 2`), Halphen's space-curve bounds `(k - 1) ^ 2` and `k * (k - 1)` (`r = 3`), unit and `(r - 1)`-period step recurrences, monotonicity and discrete convexity in `d`, and antitonicity in `r`.
2. **Rectangular Young-tableau enumerative numbers and Kempf–Kleiman–Laksov degrees**: `AlgebraicGeometry.rectBrillNoetherNumber` (counting standard Young tableaux of `YoungDiagram.rectangle a b` via `TauCeti.standardCount`), cell arm/leg/hook lengths and the division-free superfactorial hook-length product on `YoungDiagram.rectangle`, the division-free and characteristic-zero field superfactorial formulas for `rectBrillNoetherNumber`, positivity, boundary evaluations, transpose symmetry, `AlgebraicGeometry.kempfKleimanLaksovNumber` with its Serre duality invariance at `brillNoetherNumber (g : ℤ) r d = 0`, Catalan specialization for `2 × k` and `k × 2` rectangles (minimal pencils `g = 2k, r = 1, d = k + 1`), and the `3 × 3` evaluation `rectBrillNoetherNumber 3 3 = 42` (`g = 9, r = 2, d = 8`).

**Main declarations**

- `AlgebraicGeometry.castelnuovoQuotient`, `AlgebraicGeometry.castelnuovoRemainder`, `AlgebraicGeometry.castelnuovoNumber`: Euclidean parameters $m = \lfloor(d - 1)/(r - 1)\rfloor$, $\varepsilon = (d - 1) \bmod (r - 1)$, and Castelnuovo's extremal genus bound $\pi(d, r) = \binom{m}{2}(r - 1) + m\varepsilon$.
- `AlgebraicGeometry.castelnuovoNumber_eq_sum_Icc`, `AlgebraicGeometry.two_mul_cast_castelnuovoNumber`, `AlgebraicGeometry.two_mul_castelnuovoNumber`: Hilbert-function sum and doubled quadratic identities in $\mathbb{Z}$ and $\mathbb{N}$.
- `AlgebraicGeometry.castelnuovoNumber_eq_zero_iff`, `AlgebraicGeometry.castelnuovoNumber_pos_iff`, `AlgebraicGeometry.castelnuovoNumber_two`, `AlgebraicGeometry.castelnuovoNumber_two_mul_three`, `AlgebraicGeometry.castelnuovoNumber_two_mul_add_one_three`: low-degree vanishing characterization and specializations to plane curves ($r = 2$) and space curves ($r = 3$).
- `AlgebraicGeometry.castelnuovoNumber_add_one`, `AlgebraicGeometry.castelnuovoNumber_add_pred_rank`, `AlgebraicGeometry.monotone_castelnuovoNumber`, `AlgebraicGeometry.castelnuovoNumber_convex_diff`, `AlgebraicGeometry.castelnuovoNumber_anti_right`: step recurrences, degree monotonicity, discrete convexity of first differences, and projective-rank antitonicity.
- `AlgebraicGeometry.rectBrillNoetherNumber`, `AlgebraicGeometry.kempfKleimanLaksovNumber`: standard Young tableau count $N_{\mathrm{BN}}(a, b) = f^{\square_{a, b}}$ and Kempf–Kleiman–Laksov enumerative degree $N_{\mathrm{BN}}(r + 1, g + r - d)$.
- `AlgebraicGeometry.prod_hookLength_rectangle_mul_prod_factorial`, `AlgebraicGeometry.rectBrillNoetherNumber_mul_prod_factorial`, `AlgebraicGeometry.cast_rectBrillNoetherNumber_eq_div`: superfactorial hook product and superfactorial formulas for $N_{\mathrm{BN}}(a, b)$.
- `AlgebraicGeometry.rectBrillNoetherNumber_symm`, `AlgebraicGeometry.kempfKleimanLaksovNumber_serreDual`, `AlgebraicGeometry.rectBrillNoetherNumber_two_left`, `AlgebraicGeometry.rectBrillNoetherNumber_two_right`, `AlgebraicGeometry.kempfKleimanLaksovNumber_pencil_catalan`, `AlgebraicGeometry.rectBrillNoetherNumber_three_three`: transpose and Serre-duality symmetries, Catalan pencil specialization, and $N_{\mathrm{BN}}(3, 3) = 42$.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Harris 1980](https://doi.org/10.1007/bf01363895), *The genus of space curves*; [Frame, Robinson & Thrall 1954](https://doi.org/10.4153/cjm-1954-030-1), *The Hook Graphs of the Symmetric Group*; [Ciliberto 1981](https://doi.org/10.1007/bfb0078177), *Hilbert functions of finite sets of points and the genus of a curve in a projective space*


### Adelic Bundle Lattices, Saturated Sublattices, and Plücker Semistability on Curves

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurveBundleLattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurveBundleLattice.lean) · 9 public theorems · 3 definitions · 836 lines

Let `C` be a proper integral curve over a field `k` whose codimension-one local rings are discrete valuation rings. Together with `DvrMatrixFactor`, `BundleLatticeSheaf`, and `BundleLatticeTensor` (all publicly re-exported by this module), this file completes the adelic bundle-lattice dictionary for vector bundles on `C`: Plücker valuations, saturated sublattices, saturation dominance for subbundle monomorphisms, and the adelic Plücker characterization of Mumford semistability.

**Main declarations**

- `BundleLattice.pluckerOrd`, `BundleLattice.pluckerOrd_le`, `BundleLattice.exists_ord_pluckerVec_eq_pluckerOrd`, `BundleLattice.exists_col_echelon_for_lattice`: minimum Plücker valuation and local column echelon reduction for a subspace `im(B) ⊆ K^r`.
- `BundleLattice.sublatticeOfBasis`, `BundleLattice.detDivisor_sublatticeOfBasis`, `BundleLattice.sublatticeOfBasisIncl`: saturated rank-`s` sublattice along `im(B)` and its Plücker determinant-divisor formula.
- `BundleLattice.exists_sublattice_detDivisor_ge_of_mono`, `BundleLattice.exists_sublattice_ge_degree_of_mono`: saturation dominance for monomorphisms into `Λ.toSheaf`.
- `BundleLattice.isMumfordSemistable_toFixedRank_iff_plucker`, `BundleLattice.exists_bundleLattice_isMumfordSemistable_iff`: adelic Plücker characterization of Mumford semistability for bundle lattices and arbitrary constant-rank vector bundles.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_28), *Généralisation des fonctions abéliennes*; [Harder & Narasimhan 1975](https://doi.org/10.1007/bf01357141), *On the cohomology groups of moduli spaces of vector bundles on curves*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*


### The Conormal Isomorphism for a Smooth Proper Curve

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurveConormal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurveConormal.lean) · 4 public theorems · 9 definitions · 861 lines

For a smooth separated scheme `C` of relative dimension `1` over `Spec k` with diagonal `Δ_C = diagC k C : C ⟶ C ×_k C`, this module constructs the canonical conormal isomorphism

**Main declarations**

- `bijective_smul_pullbackSectionsLE_sectionMk`: local Cartier generators pull back to local bases of `g^* I`.
- `conormalHom`: canonical morphism `Ω_{C/k} ⟶ Δ_C^* I_{Δ_C}`.
- `isIso_conormalHom`, `conormalIso`: the conormal isomorphism `Ω_{C/k} ≅ Δ_C^* I_{Δ_C}`.
- `pullback_diagCLineBundleClass_eq_inv_relativeDifferentials`: `Δ_C^* 𝒪_{C ×_k C}(Δ_C) = Ω_{C/k}⁻¹` in `LineBundleClass C`.
- `eulerDegree_pullback_diagCLineBundleClass`: `deg_k(Δ_C^* 𝒪_{C ×_k C}(Δ_C)) = 2 - 2g(C)` for a regular proper curve over an algebraically closed field `k`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Lichtenbaum & Schlessinger 1967](https://doi.org/10.1090/s0002-9947-1967-0209339-1), *The Cotangent Complex of a Morphism*


### Vector-bundle degree equals determinant degree on a regular proper curve

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurveDetDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurveDetDegree.lean) · 9 public theorems · 2 definitions · 1,391 lines

This module proves that on a proper integral curve `C` over a field `k` whose codimension-one local rings are discrete valuation rings, the Euler-characteristic degree of any vector bundle `E` of constant rank `r` equals the degree of its determinant line bundle `det E = ⋀^r E`:

**Main declarations**

- `TauCeti.AlgebraicGeometry.vectorBundleDegree_eq_eulerDegree_determinant`: equality of the Euler-characteristic degree of a constant-rank vector bundle and the degree of its determinant line bundle on a regular proper curve.
- `TauCeti.AlgebraicGeometry.modStalkMap`, `TauCeti.AlgebraicGeometry.modStalkMap_germ`, `TauCeti.AlgebraicGeometry.modStalkMap_comp`, `TauCeti.AlgebraicGeometry.sectionsFunctor_map_injective_of_mono`, `TauCeti.AlgebraicGeometry.exists_codimensionOnePoint_of_isCurveOver`, `TauCeti.AlgebraicGeometry.isTorsionFree_of_isLocalizedModule`, `TauCeti.AlgebraicGeometry.primeIdealOf_genericPoint_eq_bot`, `TauCeti.AlgebraicGeometry.finrank_stalk_genericPoint_eq_rank`, `TauCeti.AlgebraicGeometry.stalkMap_exact_of_cokernel`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Knudsen & Mumford 1976](https://doi.org/10.7146/math.scand.a-11642), *The projectivity of the moduli space of stable curves. I: Preliminaries on "det" and "Div"*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*


### Multi-Point Evaluation Kernel on a Regular Proper Curve

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurveEvalKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurveEvalKernel.lean) · 6 public theorems · 3 definitions · 758 lines

For an invertible sheaf `M` on a regular proper curve `C` over a field `k` and pairwise distinct `k`-rational points `R : Fin f → (Spec k ⟶ C)`, this module defines the iteratively twisted invertible sheaf `M(-∑ R_i)` (`twistNegPoints`) and the `k`-linear multi-point evaluation map `multiPointEvalLinear : H⁰(C, M) →ₗ[k] ∀ i, Γ(R_i^* M, ⊤)`, proving that its kernel is `k`-linearly equivalent to `H⁰(C, M(-∑ R_i))`.

**Main declarations**

- `twistNegPoint`, `eulerDegree_twistNegPoint`: single-point ideal-sheaf twist `M(-Q)` and its Euler degree `deg(M) - 1`.
- `twistNegPoints`, `twistNegPoints_zero`, `twistNegPoints_succ`, `eulerDegree_twistNegPoints`: iterated multi-point twist `M(-∑ R_i)` and its Euler degree `deg(M) - f`.
- `multiPointEvalLinear`, `multiPointEvalLinear_apply`: `k`-linear multi-point evaluation map on global sections of `M`.
- `nonempty_linearEquiv_ker_multiPointEval`: kernel identification with `H⁰(C, M(-∑ R_i))` for pairwise distinct `k`-points.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Atiyah 1957](https://doi.org/10.1112/plms/s3-7.1.414), *Vector Bundles Over an Elliptic Curve*; [Narasimhan & Seshadri 1965](https://doi.org/10.2307/1970710), *Stable and Unitary Vector Bundles on a Compact Riemann Surface*


### Poincaré Bundle, Pushforward Filtration, and Brill–Noether Evaluation Morphism on `C^n`

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurvePowerBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurvePowerBundle.lean) · 32 public theorems · 28 definitions · 1,425 lines

For a regular proper curve `C` of genus `g ≥ 1` over an algebraically closed field `k`, a base point `P₀ : Spec k ⟶ C`, and `f` points `R : Fin f → (Spec k ⟶ C)`, this module constructs on `X = C^n` and `Y = C^{n+1}` (with projection `π : Y ⟶ X` and second projection `q : Y ⟶ C`):

1. **Poincaré line bundle tower** `poincareSheaf`: `𝒫_0 = q^* 𝒪_C((2g - 1) P₀)` and `𝒫_{m+1} = 𝒫_m ⊗ 𝒪_Y(Γ_m)` along the diagonal graphs `Γ_m = diagEmbed (m.castSucc < last n)`.
2. **Higher vanishing and pushforward filtration**: inductively proving `H^{j+1}(π⁻¹ W, 𝒫_m) = 0` for every affine open `W ⊆ X` and `j : ℕ`, and constructing a line-bundle filtration of `ℰ_n = π_* 𝒫_n` of rank `g + n`, whose quotients after twisting by `S_n = ⨂_i p_i^* 𝒪_C(-P₀)` have Chern classes `brillChernRoots g n j`.
3. **Brill–Noether vector bundle evaluation map**: setting `E₀ = (ℰ_n ⊗ S_n)ᵛ`, `F₀ = ⨁_{r : Fin f} (S_n ⊗ c_r^* 𝒫_n)`, and `φ : E₀ᵛ ⟶ F₀` induced by restricting sections of `𝒫_n` along the point sections `c_r = insertPoint (Fin.last n) (R r)`, together with a specification `brillSpecVal : FlagVar (g + n) f 0 → CurveLineBundleSpec k C n` matching `baseFlagVal M N` and sending `eVar j ↦ -brillChernRoots g n j.rev`, `fVar r ↦ 0`.

**Main declarations**

- `pushforwardSectionEval`, `subsingleton_cohomologyOn_pushforward_closedImmersion`, `shortExact_pushforward_of_subsingleton_cohomologyOn_one`, `hasLineBundleFiltration_biproduct`, `invTensorPow`, `invTensorFin`: pushforward section restriction, exactness, and tensor helpers.
- `poincareStep`, `poincareSheaf`, `poincareStepSpec`, `poincareFiltQuot`, `poincareStep_vanishing_and_filtration`: Poincaré line-bundle tower, affine-preimage higher cohomology vanishing, and pushforward line-bundle filtration.
- `twistSheaf`, `poincarePushforward`, `twistedPushforward`, `brillSourceDual`, `brillSourceFilt`, `brillTargetBundle`, `brillTargetFilt`, `brillEvalRaw`, `brillEvalHom`: twisted source and target bundles and the Brill–Noether evaluation morphism.
- `brillSpecVal`, `toLineBundleClass_brillSpecVal`, `neg_toCohom_brillSpecVal_eVar`, `neg_toCohom_brillSpecVal_fVar`: `CurveLineBundleSpec` valuation and `-c₁` root computation.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*


### Euler Characteristics and Top-Degree Intersection Pairing on `C^n`

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurvePowerEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurvePowerEuler.lean) · 17 public theorems · 9 definitions · 1,469 lines

For a regular proper curve `C` over an algebraically closed field `k` of genus `g`, this module establishes:

1. **Effective Cartier divisor cohomology transfer**: for a closed immersion `i : Z ⟶ X` with effective Cartier ideal `I = i.ker`, finite cohomology transfers across `I` and `χ(X, B) - χ(X, B ⊗ I) = χ(Z, i^* B)`.
2. **Flat base change pushforward on `X ×_k C`**: for a `k`-scheme `X`, proper separated curve `C`, and quasi-coherent sheaf `M` on `C` with finite-dimensional `H⁰(C, M)`, `π_* (q^* M)` is globally free of rank `h⁰(C, M)`, and `H^{j+1}(π⁻¹ W, q^* M) = 0` on affine `W ⊆ X` whenever `H^{j+1}(C, M) = 0`.
3. **Line-bundle specifications `CurveLineBundleSpec k C n` (imported from `CurvePowerSpec`)**: formal products of `p_i^* L_i` and `(p_i, p_j)^* 𝒪(Δ_C)^{d_{ij}}`, whose `insertPoint` and `diagEmbed` pullback formulas matching `resPoint` and `resDiag` are proved in `CurvePowerSpec`.
4. **Euler differences and `MvPolynomial` bridge**: by simultaneous induction on `n`, every `CurveLineBundleSpec` has finite cohomology on `C^n`, Euler differences of order `m > n` vanish, and order-`n` differences equal `topCoeff g n` of the product of `-c₁` classes; hence for `Q` with `HasMinDegree n Q`, `evalPolyEuler k (curvePower k C n) (toLineBundleClass ∘ specVal) (deltaInv Q)` equals `topCoeff g n (aeval (-toCohom ∘ specVal) (homogeneousComponent n Q))`.

**Main declarations**

- `closedImmersionIsoKerSubscheme`, `tensorPushforwardKerSubschemeIso`, `cartierQuotCohomologyEquiv`, `hasFiniteCohomClass_cartier_iff`, `eulerCharClass_sub_mul_cartier`: effective Cartier cohomology transfer and Euler difference formula.
- `subsingleton_cohomologyOn_product_pullback`, `pushforwardProductPullbackIsoFree`, `hasFiniteCohom_product_pullback`: base-change pushforward and finite cohomology on `X ×_k C`.
- `eulerDiff`, `curvePower_euler_master`, `hasFiniteCohomClass_monomialClass_curvePower`, `evalPolyEuler_deltaInv_eq_topCoeff`: iterated Euler differences, simultaneous induction on `C^n`, monomial finite cohomology, and the `MvPolynomial` Euler-to-top-degree bridge.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*


### Determinantal Nonvanishing Locus of the Brill–Noether Evaluation Map

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurvePowerLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurvePowerLocus.lean) · 8 public theorems · 3 definitions · 1,158 lines

Assuming that the Brill–Noether locus $W^r_d(C)$ is empty on a smooth proper curve $C$ over an algebraically closed field $k$ of genus $g \ge 1$, where $d = (2g - 1) + n - f$, this module proves that the Brill–Noether evaluation morphism `brillEvalHom : E₀ᵛ ⟶ F₀` on $C^n$ satisfies `HasKerDimIdealTop (brillEvalHom ...) (r + 1)`.

**Main declarations**

- `fiberSection`, `fiberSection_comp_fst`, `fiberSection_comp_snd`, `comp_insertPointLast_eq_comp_fiberSection`, `isPullback_fiberSection`: fiber inclusion `i_y : C ⟶ C^{n+1}` over a `k`-point `y : Spec k ⟶ C^n` and its Cartesian square.
- `eulerDegree_pullback_poincareStep`, `eulerDegree_pullback_poincareSheaf`: fiberwise Euler degree `(2g - 1) + m` and `(2g - 1) + n` of the Poincaré tower.
- `nonempty_linearEquiv_ker_brillEvalRaw_baseChange`: base-change identification of the kernel of `brillEvalRaw` at `yW` with the kernel of `multiPointEvalLinear` on `i_y^* 𝒫_n`.
- `hasKerDimIdealTop_brillEvalHom_of_not_exists_inBrillNoetherLocus`: main determinantal nonvanishing theorem for `brillEvalHom` when $W^r_d(C) = \emptyset$.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*


### Cartesian Powers of a Smooth Proper Curve, Point Slices, and Diagonals

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurvePowerScheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurvePowerScheme.lean) · 55 public theorems · 16 definitions · 1,009 lines

For a smooth proper geometrically connected curve `C` over a field `k` (in particular, any `RegularProperCurveCat k` over an algebraically closed field `k`), this module develops the scheme-theoretic geometry of the Cartesian powers `C^n`:

1. **Geometric irreducibility and rational points**: over an algebraically closed field `k`, every `RegularProperCurveCat k` is smooth of relative dimension `1`, geometrically irreducible, geometrically connected, and admits arbitrarily many distinct `k`-rational points.
2. **Cartesian powers `curvePower k C n`**: inductive fiber products over `Spec k`, with projections `curvePowerProj i : C^n ⟶ C`, universal property `curvePowerLift` / `curvePower_hom_ext`, pair projections `curvePowerPair i j : C^n ⟶ C ×_k C`, and coordinate forgetful maps `forgetCoord i : C^{n+1} ⟶ C^n` (smooth of relative dimension `1`).
3. **Point slices and diagonals**: `insertPoint i P : C^n ⟶ C^{n+1}` and `diagEmbed hij : C^n ⟶ C^{n+1}` (for `i < j`) are sections of `forgetCoord`, hence closed immersions cutting out relative effective Cartier divisors whose ideal sheaves pull back from `P.ker` on `C` and `Δ_C.ker` on `C ×_k C`, with exact restriction formulas matching `resPoint` and `resDiag` from `DiagonalRestriction`.
4. **Conormal isomorphism**: the canonical conormal isomorphism `Ω_{C/k} ≅ Δ_C^* I_{Δ_C}` and the resulting diagonal self-intersection formula `deg_k(Δ_C^* 𝒪(Δ_C)) = 2 - 2g` are constructed on top of this infrastructure in `CurveConormal`.

**Main declarations**

- `geometricallyIrreducible_of_isSepClosed`, `smoothOfRelativeDimension_regularProperCurve`, `geometricallyIrreducible_regularProperCurve`, `geometricallyConnected_regularProperCurve`: smoothness and geometric irreducibility/connectedness of regular proper curves.
- `infinite_closedPoints_curve`, `exists_injective_kPoints`, `exists_kPoint`: infinitude of closed points and existence of arbitrarily many distinct `k`-rational points on smooth connected curves.
- `curvePower`, `curvePowerProj`, `curvePowerLift`, `curvePower_hom_ext`, `curvePowerPair`, `forgetCoord`, `isPullback_curvePowerProj_forgetCoord`: inductive Cartesian powers `C^n` over `Spec k`, their universal property, and fiber-product structure of `forgetCoord`.
- `diagC`, `isRelativeEffectiveCartier_ker_diagC`, `diagCLineBundleClass`, `pointLineBundleClass`: the diagonal `Δ_C : C ⟶ C ×_k C` as a relative effective Cartier divisor and the line-bundle classes `𝒪_{C ×_k C}(Δ_C)` and `𝒪_C(P)`.
- `insertPoint`, `isPullback_insertPoint`, `class_ker_insertPoint`, `diagEmbed`, `isPullback_diagEmbed`, `class_ker_diagEmbed`, `pullback_pair_swap_diagCLineBundleClass`: point-slice and diagonal embeddings, their base-change squares, ideal-sheaf classes, and factor swap symmetry.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Line-Bundle Specifications and Word Induction on `C^n`

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.CurvePowerSpec` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/CurvePowerSpec.lean) · 22 public theorems · 11 definitions · 1,064 lines

For a regular proper curve `C` over an algebraically closed field `k`, this module introduces formal line-bundle specifications `CurveLineBundleSpec k C n` representing products of coordinate pullbacks `p_i^* L_i` and diagonal bundles `(p_i, p_j)^* 𝒪(Δ_C)^{d_{ij}}` on `C^n`, establishes their exact pullback formulas along `insertPoint` and `diagEmbed` matching `resPoint` and `resDiag` in `EvenCohom g n`, and proves the word induction principle `curveLineBundleSpec_induction`.

**Main declarations**

- `diagPairs`: the finite set of strictly upper-triangular index pairs `(i, j)` with `i < j`.
- `CurveLineBundleSpec`: formal line-bundle specifications on `C^n` with operations `one`, `mul`, `inv`, `ofProj`, `ofDiag`.
- `CurveLineBundleSpec.toLineBundleClass`, `CurveLineBundleSpec.toCohom`: realization maps into `LineBundleClass (curvePower k C n)` and `EvenCohom g n`.
- `CurveLineBundleSpec.resPointSpec`, `CurveLineBundleSpec.resDiagSpec`: formal restriction operations along point slices and diagonals.
- `CurveLineBundleSpec.pullback_insertPoint_toLineBundleClass`, `CurveLineBundleSpec.toCohom_resPointSpec`: compatibility of `resPointSpec` with geometric pullback along `insertPoint` and algebraic restriction `resPoint`.
- `CurveLineBundleSpec.pullback_diagEmbed_toLineBundleClass`, `CurveLineBundleSpec.toCohom_resDiagSpec`: compatibility of `resDiagSpec` with geometric pullback along `diagEmbed` and algebraic contraction `resDiag`.
- `CurveLineBundleSpec.lineBundleClass_curve_induction`, `CurveLineBundleSpec.curveLineBundleSpec_induction`: generator and word induction principles on `LineBundleClass C` and `CurveLineBundleSpec k C n`.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*


### Determinantal Kernel-Dimension Ideals, Zariski Tangent Maps, and Porteous Codimension

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.DeterminantalLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/DeterminantalLocus.lean) · 41 public theorems · 12 definitions · 912 lines

This module develops the algebraic and scheme-theoretic determinantal theory of two-term linear complexes $\varphi : E \to F$ over commutative rings, modeling the determinantal Brill–Noether loci $\mathcal{W}^r(\varphi) \hookrightarrow \mathrm{Spec}(R)$, their Fitting-ideal and base-change compatibilities, their Porteous expected codimension, and their first-order Zariski tangent characterization via the Petri–Kodaira–Spencer map:

- **Determinantal ideals and subschemes**: `LinearMap.kerDimIdeal` defines $I_{\ker \ge k}(\varphi) = \mathrm{minors}_{e + 1 - k}(\mathrm{im}(\varphi))$ for $k \le e$ and $\top$ for $k > e$, cutting out `AlgebraicGeometry.determinantalBrillNoetherSubscheme` via the closed immersion `AlgebraicGeometry.determinantalBrillNoetherSubschemeι`.
- **Deformations, Petri–Kodaira–Spencer maps, and Porteous codimension**: `LinearMap.firstOrderDeform` forms $\Phi(\varphi_0, \delta) : R[\varepsilon] \otimes_R E \to R[\varepsilon] \otimes_R F$, `LinearMap.petriTangentMap` projects $\delta$ to $\ker(\varphi_0) \to \mathrm{coker}(\varphi_0)$, and `AlgebraicGeometry.porteousCodim` sets $\mathrm{codim}_{\mathrm{Port}}(e, f, k) := k(f - e + k) \in \mathbb{Z}$.
- **Fitting-ideal, base-change, fiber, and Zariski tangent theorems**: `LinearMap.kerDimIdeal_monotone`, `LinearMap.kerDimIdeal_eq_fittingIdeal_coker`, `LinearMap.kerDimIdeal_baseChange`, `LinearMap.kerDimIdeal_le_prime_iff`, `LinearMap.zeroLocus_kerDimIdeal`, `LinearMap.kerDimIdeal_eq_bot_iff`, `AlgebraicGeometry.porteousCodim_eq_sub_brillNoetherNumber`, `LinearMap.firstOrderDeform_tangent_tfae`, `LinearMap.petriTangentMap_surjective`, `LinearMap.finrank_sub_finrank_ker_petriTangentMap`, and the diagonal witness `AlgebraicGeometry.diagPolyLinearMap`.

**Main declarations**

- `LinearMap.kerDimIdeal`, `AlgebraicGeometry.determinantalBrillNoetherSubscheme`, `AlgebraicGeometry.determinantalBrillNoetherSubschemeι`, `LinearMap.firstOrderDeform`, `LinearMap.petriTangentMap`, `AlgebraicGeometry.porteousCodim`.
- `LinearMap.kerDimIdeal_monotone`, `LinearMap.kerDimIdeal_eq_fittingIdeal_coker`, `LinearMap.kerDimIdeal_baseChange`, `LinearMap.kerDimIdeal_le_prime_iff`, `LinearMap.zeroLocus_kerDimIdeal`, `LinearMap.kerDimIdeal_eq_bot_iff`.
- `AlgebraicGeometry.porteousCodim_eq_mul_of_sub_eq`, `AlgebraicGeometry.porteousCodim_eq_sub_brillNoetherNumber`, `LinearMap.firstOrderDeform_tangent_tfae`, `LinearMap.petriTangentMap_surjective`, `LinearMap.finrank_sub_finrank_ker_petriTangentMap`.
- `AlgebraicGeometry.diagPolyLinearMap`, `AlgebraicGeometry.diagZeroLinearMap`, `AlgebraicGeometry.diagObstructedDeform`, `AlgebraicGeometry.diagTangentDeform`.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Porteous 1971](https://doi.org/10.1007/bfb0066829), *Simple singularities of maps*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*


### Point Restriction, Diagonal Contraction, and Poincaré Duality on $H_g^{\otimes n}$

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.DiagonalRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/DiagonalRestriction.lean) · 49 public theorems · 11 definitions · 1,463 lines

This module constructs the top-degree functional `topCoeff`, the point restriction ring homomorphism `resPoint`, and the diagonal contraction ring homomorphism `resDiag` on the even formal curve-power cohomology algebra `EvenCohom g n`, together with Poincaré duality and explicit evaluation on point, Künneth, and diagonal classes.

**Main declarations**

- `topCoeff`: top-degree coefficient functional `EvenCohom g n →ₗ[ℚ] ℚ` extracting the coefficient of `topWord g n`.
- `resPointVal`, `resPoint`: point restriction ring homomorphism `EvenCohom g (n + 1) →+* EvenCohom g n` evaluating factor `i` at `BasisH.one`, with `topCoeff_mul_xClass : topCoeff g (n + 1) (xClass i * α) = topCoeff g n (resPoint i α)` and evaluation formulas on `xClass`, `gammaClass`, and `diagClass`.
- `leftIdx`, `contractIdx`, `insertPair`, `diagMoveExp`, `diagMoveSign`, `resDiagVal`, `diagWordCoeff`, `resDiag`: diagonal contraction ring homomorphism `EvenCohom g (n + 1) →+* EvenCohom g n` (for `i < j`) multiplying factor `j` into factor `i`, with Poincaré duality `topCoeff_mul_diagClass : topCoeff g (n + 1) (diagClass i j * α) = topCoeff g n (resDiag hij α)` and self-intersection formula `resDiag_diagClass_ij : resDiag hij (diagClass i j) = (2 - 2 * g : ℚ) • xClass (leftIdx hij)`.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*


### Flat invariance of vector-bundle degree over a DVR

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.DvrBundleDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/DvrBundleDegree.lean) · 5 public theorems · 0 definitions · 663 lines

For a prestable curve family `π : 𝒳 ⟶ Spec R` over a discrete valuation ring `R` whose generic fiber `𝒳_η` and special fiber `𝒳_0` are regular proper curves, this module proves:

1. `𝒳` is Noetherian, regular, and integral (`isNoetherian_of_prestableFamily_dvr`, `isRegular_of_prestableFamily_dvr`, `isIntegral_of_prestableFamily_dvr`).
2. Every line bundle class on `𝒳` has the same Euler-characteristic degree on `𝒳_η` and `𝒳_0` (`eulerDegree_pullback_genericFiber_eq_specialFiber`), proved by reducing via the Picard–class group isomorphism `weilClassGroupEquivLineBundleClass` to prime divisors: the special fiber is principal (`mk_toInvertibleSheaf_ker_specialFiberι_of_isDiscreteValuationRing`), while every horizontal prime divisor is a finite flat relative effective Cartier divisor whose rank is locally constant on `Spec R`.
3. Every constant-rank vector bundle `ℰ` on `𝒳` satisfies `deg(ℰ_η) = deg(ℰ_0)` (`vectorBundleDegree_genericFiber_eq_specialFiber`), via `vectorBundleDegree_eq_eulerDegree_determinant` and `pullbackDeterminantIso`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.isNoetherian_of_prestableFamily_dvr`, `TauCeti.AlgebraicGeometry.isRegular_of_prestableFamily_dvr`, `TauCeti.AlgebraicGeometry.isIntegral_of_prestableFamily_dvr`.
- `TauCeti.AlgebraicGeometry.eulerDegree_pullback_genericFiber_eq_specialFiber`: flat invariance of line-bundle Euler degree over a DVR.
- `TauCeti.AlgebraicGeometry.vectorBundleDegree_genericFiber_eq_specialFiber`: flat invariance of vector-bundle degree over a DVR.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*; [Langton 1975](https://doi.org/10.2307/1970987), *Valuative Criteria for Families of Vector Bundles on Algebraic Varieties*; [Knudsen & Mumford 1976](https://doi.org/10.7146/math.scand.a-11642), *The projectivity of the moduli space of stable curves. I: Preliminaries on "det" and "Div"*


### DVR Valuation Matrix Algebra and Factorizations on Curves

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.DvrMatrixFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/DvrMatrixFactor.lean) · 25 public theorems · 9 definitions · 1,028 lines

Let `C` be an integral locally Noetherian scheme (e.g. a smooth curve) with function field `K = C.functionField`. At codimension-one points `x : CodimensionOnePoint C` whose local ring `𝒪_{C, x}` is a discrete valuation ring, this file develops the matrix-valuation primitives underlying adelic/lattice realizations of vector bundles:

1. **Integrality and unimodularity**: `IsIntegralMatrix` and `IsUnimodularAt`, closure under products, inverses, determinants, compound matrices (`ord_compoundMatrix_nonneg`), Kronecker products (`kronGL`, `isUnimodularAt_kronGL`), and finiteness of non-unimodular support on Noetherian schemes (`finite_not_isIntegralMatrix`, `finite_not_isUnimodularAt`).
2. **Cartan / Smith diagonalization**: `exists_cartan_decomp`, factoring every `g ∈ GL_r(K)` as `g = U * diag(ϖ^(e i)) * V` with `U, V ∈ GL_r(𝒪_{C, x})`.
3. **Rectangular column-echelon form**: `exists_col_echelon`, factoring every injective-column matrix `M : Matrix (Fin r) (Fin s) K` as `P * M * h = stdInclMatrix` with `P ∈ GL_r(𝒪_{C, x})` and `h ∈ GL_s(K)`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.CurveBundleLattice.IsIntegralMatrix`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.IsUnimodularAt`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.kronGL`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.diagGL`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.stdInclMatrix`.
- `TauCeti.AlgebraicGeometry.CurveBundleLattice.exists_not_isIntegralMatrix`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.exists_not_isUnimodularAt`: negative non-tautology witnesses at any DVR codimension-one point.
- `TauCeti.AlgebraicGeometry.CurveBundleLattice.finite_not_isIntegralMatrix`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.finite_not_isUnimodularAt`.
- `TauCeti.AlgebraicGeometry.CurveBundleLattice.exists_cartan_decomp`, `TauCeti.AlgebraicGeometry.CurveBundleLattice.exists_col_echelon`.

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Atiyah & Macdonald 1969](https://zbmath.org/?q=an%3A0175.03601), *Introduction to commutative algebra*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_28), *Généralisation des fonctions abéliennes*; [Langton 1975](https://doi.org/10.2307/1970987), *Valuative Criteria for Families of Vector Bundles on Algebraic Varieties*


### DVR regular-sequence lifting, node-smoothing Fitting criterion, and 2-term Euler characteristic

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.DvrSmoothingRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/DvrSmoothingRank.lean) · 11 public theorems · 3 definitions · 1,281 lines

This module provides the DVR algebraic toolkit for the Hartshorne–Hirschowitz unobstructed smoothing theorem:

1. Lifting weakly regular sequences and flat ideals from the special fiber `Q ⧸ (t)` to a local Noetherian ring `Q` (`isWeaklyRegular_lift_of_quotient`, `ideal_eq_of_map_quotient_eq`).
2. The node-smoothing Jacobian/Fitting ideal criterion (`mem_ideal_of_quad_add_unit_mul`, `map_coord_compDer_eq_of_quotient`, `algebraMap_mem_fittingIdeal_of_node_smoothing`).
3. DVR rank-difference formula (`dvr_finrank_quot_sub_ker_eq_fractionRing`) and 2-term complex Euler characteristic invariance and base change (`dvr_twoTerm_eulerChar_eq`, `dvr_twoTerm_subsingleton_of_specialFiber`).

**Public declarations** (extracted from source; the module docstring lists none)

`isWeaklyRegular_lift_of_quotient`, `ideal_eq_of_map_quotient_eq`, `mem_ideal_of_quad_add_unit_mul`, `map_coord_compDer_eq_of_quotient`, `algebraMap_mem_fittingIdeal_of_node_smoothing`, `quotMaximalModuleOfKill`, `dvr_finrank_torsion_quot_eq_ker`, `dvr_finrank_quot_sub_ker_eq_fractionRing`, `redModMaximal`, `dvr_twoTerm_eulerChar_eq`, `dvr_twoTerm_subsingleton_of_specialFiber`

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*; [Hartshorne & Hirschowitz 1985](https://doi.org/10.1007/bfb0074998), *Smoothing algebraic space curves*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*


### Exterior Power Short Exact Sequences

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.ExteriorFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/ExteriorFiltration.lean) · 9 public theorems · 3 definitions · 1,157 lines

This module develops the exterior-power short exact sequence for extensions by a line bundle:

1. **Exterior power splitting identities**: module-level wedge decomposition for `u + c • s` and cyclic-sign movement (`mk_add_smul_eq`, `mk_update_eq_cons`), plus restriction compatibility of `exteriorContract`.
2. **Exterior power short exact sequence**: for any short exact sequence `0 → A → B → L → 0` with `B` quasicoherent and `L` invertible, the sequence `0 → ⋀^{k+1} A → ⋀^{k+1} B → ⋀^k A ⊗ L → 0` is locally split and hence short exact, even after tensoring on the left with an arbitrary `𝒪_X`-module `G`.

**Main declarations**

- `mk_add_smul_eq`, `mk_update_eq_cons`: module-level wedge splitting and cyclic-sign identities.
- `restrictExteriorPowerIso_comp_exteriorContract`: restriction compatibility of `exteriorContract`.
- `mono_exteriorPower_whiskerRight`, `exteriorContract_comp_cokernel_π_eq_zero`: monicity of `(⋀^k f) ▷ L` and vanishing of `exteriorContract S.g k` modulo its image.
- `exteriorPowerQuotSpec`, `exteriorPowerQuot`, `exteriorPowerQuot_comp_whiskerRight`, `exteriorPower_map_comp_quot`: the canonical quotient morphism `⋀^{k+1} B ⟶ ⋀^k A ⊗ L` and its factorization and composition identities.
- `exteriorPower_shortExact`, `exteriorPower_shortExact_tensorLeft`: short exactness of `0 → ⋀^{k+1} A → ⋀^{k+1} B → ⋀^k A ⊗ L → 0` and its left tensor product with any `𝒪_X`-module.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Knudsen & Mumford 1976](https://doi.org/10.7146/math.scand.a-11642), *The projectivity of the moduli space of stable curves. I: Preliminaries on "det" and "Div"*


### Universal Quotient Bundle on the Flag Bundle Tower

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.FlagBundleQuot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/FlagBundleQuot.lean) · 1 public theorems · 0 definitions · 232 lines

Constructs the universal rank-`m` quotient bundle `Q_m` on `(flagStage E₀ m).scheme` together with its epimorphism `π_m^* E₀ ↠ Q_m` and its line-bundle filtration by the tautological line bundles `(flagStage E₀ m).tautLine i.rev`.

**Main declarations**

- `exists_flagQuot`: existence of the universal rank-`m` quotient bundle `Q_m` on `(flagStage E₀ m).scheme` with epimorphism `π_m^* E₀ ↠ Q_m` and line-bundle filtration by `(flagStage E₀ m).tautLine i.rev`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*


### Flag Bundle Tower and K-Theoretic Pushforward Formula

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.FlagBundleTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/FlagBundleTower.lean) · 41 public theorems · 12 definitions · 1,137 lines

Starting from a finite locally free sheaf `E₀` of rank `e` on a scheme `X`, this file constructs the iterated projective bundle tower `Y_m` (`flagStage E₀ m`) with `Y_0 = X` and `Y_{m+1} = ℙ(E_m)` where `E_{m+1} = ker(p_{m+1}^* E_m ↠ 𝒪_{Y_{m+1}}(1))`, together with:

1. **`LineBundleClass` Euler characteristics and polynomial evaluation**: descending `HasFiniteCohom` and `eulerChar` to `LineBundleClass`, defining `evalPolyEulerTwist` and `evalPolyEuler` on `MvPolynomial σ ℤ`.
2. **Kernel-chain symmetric-power Euler characteristics**: on a fixed scheme `Y`, expressing `χ(Y, G ⊗ Sym^r E_m)` in terms of `symKernPoly e f m r` via `SymmetricEuler`.
3. **Flag-bundle pushforward theorem**: proving inductively for all `m` with `∀ j < m, j + 2 ≤ e` that all monomial line bundles on `Y_m` have finite cohomology, and `evalPolyEuler k Y_p (flagStageVal E₀ M N p) P =` `evalPolyEuler k X (baseFlagVal M N) (flagPushIter e f p P)`.

**Main declarations**

- `HasFiniteCohomClass`, `eulerCharClass`, `monomialClass`, `evalPolyEulerTwist`, `evalPolyEuler`.
- `shortExact_pullback_of_invertible_right`, `hasFiniteCohom_and_eulerChar_symPow_filtration`, `hasFiniteCohom_and_eulerChar_symPow_kernelChain`.
- `FlagStage`, `flagStage`, `stepProj`, `rank_flagStage_kernel`, `flagKernelChain`, `flagKernelChainZeroIso`, `flagKernelChain_shortExact`.
- `baseFlagVal`, `flagStageVal`, `hasFiniteCohom_flagStage`, `evalFlagEuler_step`, `evalFlagEuler_iter`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*


### Flag Bundle Locally Split Section and Pushforward Vanishing

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.FlagBundleVanish` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/FlagBundleVanish.lean) · 6 public theorems · 5 definitions · 1,469 lines

Given a morphism `φ : E₀.dual ⟶ F₀` between finite locally free sheaves on a scheme `X`, where `E₀` and `F₀` admit line-bundle filtrations `M : Fin e → InvertibleSheaf X` and `N : Fin f → InvertibleSheaf X`, this module proves that if the determinantal kernel-dimension ideal of `φ` at rank `p` is the unit ideal everywhere on `X` (`HasKerDimIdealTop φ p`), then the pushed-forward Koszul polynomial vanishes in `K`-theoretic Euler characteristic: `evalPolyEuler k X (baseFlagVal M N) (flagPushIter e f p (koszulFlagPoly e f p)) = 0`.

**Main declarations**

- `HasKerDimIdealTop`: local unit-ideal condition on the rank-`p` determinantal kernel-dimension ideal of a morphism between finite locally free sheaves.
- `isLocallySplitSection_of_hasKerDimIdealTop`: local splitting of the pairing section `𝒪_Y ⟶ Q ⊗ π^* F₀` induced by a rank-`p` quotient `π^* E₀ ↠ Q` under `HasKerDimIdealTop φ p`.
- `evalFlagPush_koszul_eq_zero`: vanishing of the pushed-forward Koszul flag polynomial in `K`-theoretic Euler characteristic.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*; [Kempf 1971](https://openalex.org/W2113423230), *Schubert methods with an application to algebraic curves*


### Kempf–Laksov Determinantal Formula and Brill–Noether Nonvanishing

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.FlagPushDet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/FlagPushDet.lean) · 49 public theorems · 7 definitions · 1,207 lines

This module establishes the degree-filtration properties of `deltaPushIter`, proves the Kempf–Laksov determinantal formula for the iterated homogeneous flag-bundle pushforward via a bordered polynomial matrix identity, and evaluates the lowest-degree component of `brillPushDeltaPoly (g + n) f p` at the Brill–Noether Chern roots to prove nonvanishing of its top intersection number when $n = pq \le g$.

**Main declarations**

- `HasMinDegree`, `homogeneousComponent_mul_of_hasMinDegree`, `homogeneousComponent_prod_of_hasMinDegree`, `isHomogeneous_symKernPoly`: minimum total degree filtration on `MvPolynomial`, multiplicativity of lowest-degree homogeneous components, and homogeneity of `symKernPoly`.
- `homPushStep`, `homPushIter`, `hasMinDegree_deltaPushStep`, `homogeneousComponent_deltaPushStep`, `hasMinDegree_deltaPushIter`, `homogeneousComponent_deltaPushIter`: the lowest-degree homogeneous flag-bundle pushforward operators and their agreement (up to sign) with the lowest-degree component of `deltaPushIter`.
- `det_border_eq_sum_powerset`, `hSeries`, `hInt`, `symKernPoly_expand_varT`, `homPushIter_prod_varT`: the bordered polynomial matrix identity and the Kempf–Laksov determinantal formula for `homPushIter` on monomials in the tautological variables.
- `killF`, `hasMinDegree_brillPushDeltaPoly`, `killF_homogeneousComponent_brillPushDeltaPoly`, `brillVal`, `aeval_homogeneousComponent_brillPushDeltaPoly`, `topCoeff_aeval_homogeneousComponent_brillPushDeltaPoly_ne_zero`: specialization of the target variables to zero, evaluation at the Brill–Noether Chern roots in `EvenCohom g n`, and the algebraic nonvanishing theorem for the top intersection number.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & Pragacz 1998](https://doi.org/10.1007/bfb0096380), *Schubert Varieties and Degeneracy Loci*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Porteous 1971](https://doi.org/10.1007/bfb0066829), *Simple singularities of maps*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*


### Flag-Bundle Pushforward Polynomials and Binomial Transform

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.FlagPushPoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/FlagPushPoly.lean) · 61 public theorems · 23 definitions · 1,011 lines

This module defines the $K$-theoretic pushforward operators for iterated projective flag bundles $\mathbb{P}(E_{p-1}) \to \cdots \to \mathbb{P}(E_0) \to X$, proves positivity of the inverse-factorial Hankel determinant, and establishes the formal power-series binomial transform identity conjugating the flag pushforward into Chern-root variables $\Delta_j = 1 - t_j$.

**Main declarations**

- `invFactorialMatrix`, `det_invFactorialMatrix_pos`, `det_invFactorial_pow`: the $p \times p$ inverse-factorial Hankel matrix $(1/(q + j - i)!)$, strict positivity of its determinant, and its scaling law for powers in a $\mathbb{Q}$-algebra.
- `FlagVar`, `varE`, `varF`, `varT`, `liftStep`, `liftBase`, `flagSplitEquiv`, `polyEvalSeq`: variable types, step/base polynomial inclusions, splitting off the last tautological variable $T_m$, and linear evaluation of univariate polynomials at a sequence.
- `binomTransformSeq`, `binomTransform`, `binomTransform_prod_geomSeries`, `one_sub_X_pow_mul_binomTransform_prod_one_sub`: the binomial transform on sequences and formal power series and its identities on geometric series and linear factors.
- `symKernSeries`, `symKernPoly`, `flagPushStep`, `flagPushIter`, `koszulFlagPoly`, `deltaInv`, `brillPushDeltaPoly`, `deltaPushStep`, `deltaPushIter`, `binomTransform_map_deltaInv_symKernSeries`, `deltaPushStep_eq_polyEvalSeq`: the formal Segre–Chern kernel series, $K$-theoretic and Chern-root flag-bundle pushforward operators, and the conjugated pushforward evaluation formula.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*


### Curve Gonality, Function-Field Gonality, Castelnuovo–Severi Bounds, and Hurwitz Strata

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.GonalityLocus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/GonalityLocus.lean) · 65 public theorems · 8 definitions · 1,019 lines

This module develops function-field gonality, curve gonality on `RegularProperCurveCat k`, their complete-linear-series and Brill–Noether characterizations, low-genus dichotomies and canonical upper bounds, Castelnuovo–Severi product-map lower bounds and prime-index uniqueness, and Hurwitz cover-space and expected $d$-gonal moduli codimension numerics.

**Main declarations**

- `TauCeti.functionFieldGonality`, `TauCeti.AlgebraicGeometry.RegularProperCurveCat.gonality`
- `AlgebraicGeometry.hurwitzSpaceDim`, `AlgebraicGeometry.expectedGonalityStratumDim`, `AlgebraicGeometry.expectedGonalityCodim`
- `TauCeti.functionFieldGonality_eq_sInf_divisor`, `gonality_eq_sInf_inBrillNoetherLocus`, `TauCeti.poles_eq_of_mem_riemannRochSpace_of_degree_eq_functionFieldGonality`, `TauCeti.dim_eq_two_of_degree_eq_functionFieldGonality`, `inStrictBrillNoetherLocus_of_inBrillNoetherLocus_gonality`
- `TauCeti.functionFieldGonality_eq_one_iff_genus_eq_zero`, `TauCeti.functionFieldGonality_eq_two_of_genus_eq_zero_of_forall_degree_ne_one`, `TauCeti.PointlessConic`, `TauCeti.exists_pointlessConic_rat`, `TauCeti.functionFieldGonality_le_genus_add_one_of_degree_eq_one`, `TauCeti.functionFieldGonality_eq_two_of_genus_eq_two`, `TauCeti.functionFieldGonality_le_two_mul_genus_sub_two`
- `TauCeti.genus_le_finrank_mul_genus_add_of_genus_eq_zero`, `TauCeti.genus_le_finrank_adjoin_sub_one_mul_of_adjoin_eq_top`, `TauCeti.sup_ne_top_of_sq_lt_genus`, `TauCeti.eq_of_genus_eq_zero_of_finrank_eq_prime`

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*; [Fulton 1969](https://doi.org/10.2307/1970748), *Hurwitz Schemes and Irreducibility of Moduli of Algebraic Curves*; [Accola 1979](https://doi.org/10.1090/s0002-9947-1979-0531984-2), *On Castelnuovo's Inequality for Algebraic Curves. I*; [Kani 1984](https://doi.org/10.1515/crll.1984.352.24), *On Castelnuovo's equivalence defect*; [Martens 1967](https://doi.org/10.1515/crll.1967.227.111), *On the varieties of special divisors on a curve*; [Harris & Mumford 1982](https://doi.org/10.1007/bf01393371), *On the Kodaira dimension of the moduli space of curves*


### Formal Curve-Power Cohomology Algebra $H_g^{\otimes n}$

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.GrassmannAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/GrassmannAlgebra.lean) · 124 public theorems · 24 definitions · 1,401 lines

This module develops the formal graded-commutative rational cohomology algebra $H_g^{\otimes n}$ of the $n$-fold power $C^n$ of a genus-$g$ curve, used in the pure Euler-characteristic proof of the Kempf–Kleiman–Laksov Brill–Noether existence theorem.

**Main declarations**

- `AlgebraicGeometry.BrillNoetherModuli.BasisH`, `BasisH.deg`, `BasisH.mulCoeff`: $(2g + 2)$-element cohomology basis $\{1, e_a, f_a, X\}$ of $H_g$, cohomological degree, and structure constants.
- `AlgebraicGeometry.BrillNoetherModuli.CurvePowerCohom`, `CurvePowerCohom.EvenCohom`: graded-commutative algebra $H_g^{\otimes n}$ (`Ring`, `Module ℚ`) and its central even subalgebra (`CommRing`, `Algebra ℚ`), with Koszul structure constants `wordMulCoeff`.
- `CurvePowerCohom.xClass`, `CurvePowerCohom.gammaClass`, `CurvePowerCohom.diagClass`, `CurvePowerCohom.sClass`, `CurvePowerCohom.thetaClass`: point, Künneth cross, diagonal, sum, and theta classes in `EvenCohom g n`.
- `CurvePowerCohom.xClass_sq`, `CurvePowerCohom.xClass_mul_gammaClass_left`, `CurvePowerCohom.gammaClass_sq`, `CurvePowerCohom.gammaClass_mul_gammaClass_shared`: intersection-theoretic multiplication identities on $H_g^{\otimes n}$.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Griffiths & Harris 1994](https://doi.org/10.1002/9781118032527), *Principles of Algebraic Geometry*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*


### Kempf Optimal Flags, Galois Descent, and Levi Semistability

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.KempfOptimalFlag` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/KempfOptimalFlag.lean) · 22 public theorems · 14 definitions · 1,490 lines

Constructs the Kempf optimal flag and parabolic block decomposition for a nonzero Plücker vector `ω : PluckerIdx (r₁ * r₂) s → K` over a characteristic-zero field `K`, combining weight triangularity, rational convex-hull closest-point uniqueness, Galois descent from `AlgebraicClosure K`, and unified block-diagonal Levi semistability.

**Main declarations**

- `TauCeti.AlgebraicGeometry.KempfFlag.pluckerWeight`, `isWeightUpperTriangular`, `weightDiagPart`, `blockWeight`, `isWeightUpperTriangular_inv`, `diagBlock_inv_of_blockWeight`, `compoundMatrix_kron_weightUpperTriangular`: weight triangularity, diagonal blocks, and Kronecker compound-matrix compatibility.
- `TauCeti.AlgebraicGeometry.KempfFlag.centeredWeight`, `sum_centeredWeight_inl`, `sum_centeredWeight_inr`, `qDot_centeredWeight_of_sum_zero`, `qDot_centeredWeight_int`: centered rational Plücker weights and dot-product identities.
- `TauCeti.AlgebraicGeometry.KempfFlag.galois_descent_submodule`: Galois descent for `Gal(AlgebraicClosure K / K)`-invariant subspaces in characteristic zero.
- `TauCeti.AlgebraicGeometry.KempfFlag.exists_kempf_optimal_blocks`: unified Kempf optimal parabolic block decomposition and Levi semistability over characteristic-zero fields.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*; [Ramanan & Ramanathan 1984](https://doi.org/10.2748/tmj/1178228852), *Some remarks on the instability flag*


### Koszul Complexes, Locality, and Filtered Euler Characteristics

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.KoszulComplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/KoszulComplex.lean) · 61 public theorems · 17 definitions · 1,475 lines

Flags: 1 formalization caveat

This module establishes the homological and Koszul-complex tools needed to relate the vanishing of a global section of a vector bundle to an alternating sum of Euler characteristics:

1. **Finite cohomology and Euler characteristic**: `HasFiniteCohomBelow`, `HasFiniteCohom`, and `eulerChar` with 2-out-of-3 closure on short exact sequences, additivity, and vanishing of the alternating sum along any finite exact sequence.
2. **Locality on a scheme**: exactness, short exactness, monomorphisms, epimorphisms, zero maps, and local affine splittings of extensions by an invertible sheaf are local on open covers.
3. **Koszul complexes of global sections**: global `koszulDiff`, `exteriorContract`, and `koszulContract` built from sectionwise exterior-power maps; contracting-homotopy exactness for locally split sections; vanishing of `⋀^k E` above the rank; and vanishing of the twisted Koszul alternating Euler characteristic.

**Main declarations**

- `HasFiniteCohomBelow`, `HasFiniteCohom`, `eulerChar`, `eulerChar_eq_add`, `eulerChar_exact_seq_eq_zero`: finite cohomology and additive Euler characteristics.
- `exact_iff_of_iSup_eq_top`, `mono_iff_of_iSup_eq_top`, `epi_iff_of_iSup_eq_top`, `shortExact_iff_of_iSup_eq_top`, `eq_zero_iff_of_iSup_eq_top`, `exists_affineOpen_splitting`: open-cover locality and local affine splittings of line-bundle extensions.
- `moduleKoszulDiff`, `moduleExteriorContract`, `moduleKoszulContract`, `presheafKoszulDiff`, `presheafExteriorContract`, `siteKoszulDiff`, `siteExteriorContract`, `siteKoszulContract`, `koszulDiff`, `exteriorContract`, `koszulContract`: module-, presheaf-, site-, and sheaf-level Koszul differentials, exterior contractions, and contracting homotopies.
- `IsLocallySplitSection`, `isZero_exteriorPower_of_rank_lt`, `exact_tensorLeft_koszulDiff`, `eulerChar_koszul_eq_zero`: exactness of the twisted Koszul complex for a locally split section and vanishing of its alternating Euler characteristic.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*


### Langton's DVR subbundle extension for prestable curve families

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.LangtonExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/LangtonExtension.lean) · 2 public theorems · 0 definitions · 1,167 lines

Let `R` be a discrete valuation ring with fraction field `K` and residue field `k`, and let `π : 𝒳 ⟶ Spec R` be a prestable curve family whose generic fiber `𝒳_η` and special fiber `𝒳_0` are regular proper curves. Given a constant-rank vector bundle `ℰ` of rank `r` on `𝒳` and a subbundle (monomorphism of fixed-rank vector bundles) `iη : Fη ↪ ℰ_η` of rank `s` on `𝒳_η`, this module constructs the Langton saturation

**Main declarations**

- `TauCeti.AlgebraicGeometry.langton_saturation`: Langton's DVR subbundle saturation theorem constructing a constant-rank-`s` locally free subsheaf `iℱ : ℱ ↪ ℰ` on `𝒳` whose generic-fiber pullback matches `iη : Fη ↪ ℰ_η`, whose special-fiber pullback `i^* ℱ ⟶ i^* ℰ` remains a monomorphism, and whose degrees satisfy `deg_K(Fη) = deg_κ(i^* ℱ)` (zero saturation defect).
- `TauCeti.AlgebraicGeometry.langton_dvr_subbundle_extension_aux`: Langton's DVR subbundle extension (explicit `Over` version) giving flat degree invariance for `ℰ` and special-fiber subbundle extension for every rank-`s` subbundle `Fη ↪ ℰ_η` (`0 < s < r`), derived as a corollary of `langton_saturation` with `c = 0`.

**Sources**: [Huybrechts & Lehn 2010](https://doi.org/10.1017/cbo9780511711985), *The Geometry of Moduli Spaces of Sheaves*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Langton 1975](https://doi.org/10.2307/1970987), *Valuative Criteria for Families of Vector Bundles on Algebraic Varieties*; [Maruyama 1977](https://doi.org/10.1215/kjm/1250522815), *Moduli of stable sheaves, I*; [Maruyama 1978](https://doi.org/10.1215/kjm/1250522511), *Moduli of stable sheaves, II*


### Integral Levi Semi-Invariant Polynomials on Minimal-Weight Plücker Slices

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.LeviSemiInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/LeviSemiInvariant.lean) · 1 public theorems · 19 definitions · 1,301 lines

Given a Kempf optimal parabolic block decomposition of `V₁ ⊗ V₂` together with a Levi-semistable minimal-weight Plücker slice `ω₀`, this module constructs the twisted representation `leviSliceRep` of `(∏ GL_{n_i}) × (∏ GL_{m_j}) × GL_1` on `S₀ ⊕ K` and applies characteristic-zero block-linear GIT (`BlockLinearGIT.exists_int_invariant_poly_of_semistable`) to descend an integral-coefficient Levi semi-invariant polynomial `f ∈ ℤ[X₁, ..., X_{M₀}]` of positive homogeneous degree `e * q` that does not vanish at `ω₀`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.KempfFlag.exists_levi_semiinvariant_poly`: existence of a nonzero `ℤ`-coefficient semi-invariant polynomial of positive degree for a Levi-semistable minimal-weight Plücker slice.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*; [Ramanan & Ramanathan 1984](https://doi.org/10.2748/tmj/1178228852), *Some remarks on the instability flag*


### Eisenbud–Harris Limit Linear Series, Vanishing Sequences, and Compact-Type Additivity

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.LimitLinearSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/LimitLinearSeries.lean) · 79 public theorems · 16 definitions · 948 lines

This module formalizes vanishing sequences, ramification sequences, Riemann–Roch filtration jumps at rational places, Eisenbud–Harris node compatibility and weight bounds, adjusted Brill–Noether numbers, and subadditivity across clutching and compact-type dual graphs:

- **Vanishing and ramification sequences**: `AlgebraicGeometry.IsVanishingSeq`, `AlgebraicGeometry.IsRamificationSeq`, `AlgebraicGeometry.VanishingSeq`, `AlgebraicGeometry.RamificationSeq`, `AlgebraicGeometry.ramificationOfVanishing`, `AlgebraicGeometry.vanishingOfRamification`, `AlgebraicGeometry.ramificationWeight`, and bijections `AlgebraicGeometry.vanishingSeqEquivRamificationSeq` and `AlgebraicGeometry.vanishingSeqEquivPowersetCard` of size `(d + 1).choose (r + 1)`.
- **Riemann–Roch filtration jumps**: `TauCeti.Divisor.vanishingOrderFinset` for `V ≤ L(D)` at a rational place `P` (without requiring `0 ≤ D`), step drop `≤ 1`, `V ⊓ L(D - (d + 1)P) = ⊥`, jump count `r + 1`, and `TauCeti.Divisor.vanishingSeqOfSubspace`, with a `RatFunc` witness.
- **Node gluing and adjusted $\rho$**: `AlgebraicGeometry.IsCompatibleNodePair`, `AlgebraicGeometry.IsRefinedNodePair`, node weight bound `(r + 1) * (d - r) ≤ w(a) + w(b)` (equality iff refined), and `AlgebraicGeometry.adjustedBrillNoetherNumber`.
- **Compact-type dual graphs**: two-component clutching subadditivity, `TauCeti.DualGraph.IsCompactType` (`G.firstBetti = 0`), tree edge–vertex and genus identities, `clutch` closure, positive/negative witnesses (`singleVertex` clutch vs `cycle 3`), and global subadditivity of `TauCeti.DualGraph.vertexAdjustedBrillNoether`.

**Main declarations**

- `AlgebraicGeometry.IsVanishingSeq`, `AlgebraicGeometry.VanishingSeq`, `AlgebraicGeometry.IsRamificationSeq`, `AlgebraicGeometry.RamificationSeq`, `AlgebraicGeometry.ramificationOfVanishing`, `AlgebraicGeometry.vanishingOfRamification`, `AlgebraicGeometry.ramificationWeight`, `AlgebraicGeometry.vanishingSeqEquivRamificationSeq`, `AlgebraicGeometry.vanishingSeqEquivPowersetCard`, `AlgebraicGeometry.card_vanishingSeq`.
- `TauCeti.Divisor.vanishingOrderFinset`, `TauCeti.Divisor.card_vanishingOrderFinset`, `TauCeti.Divisor.vanishingSeqOfSubspace`, `TauCeti.Divisor.isVanishingSeq_vanishingSeqOfSubspace`.
- `AlgebraicGeometry.IsCompatibleNodePair`, `AlgebraicGeometry.IsRefinedNodePair`, `AlgebraicGeometry.ramificationWeight_add_eq`, `AlgebraicGeometry.le_ramificationWeight_add`, `AlgebraicGeometry.ramificationWeight_add_eq_iff_isRefinedNodePair`, `AlgebraicGeometry.adjustedBrillNoetherNumber`, `AlgebraicGeometry.adjustedBrillNoetherNumber_clutch_le`, `AlgebraicGeometry.adjustedBrillNoetherNumber_clutch_eq_iff_isRefinedNodePair`.
- `TauCeti.DualGraph.IsCompactType`, `TauCeti.DualGraph.vertexAdjustedBrillNoether`, `TauCeti.DualGraph.sum_vertexAdjustedBrillNoether_le`, `TauCeti.DualGraph.sum_vertexAdjustedBrillNoether_eq_iff`, `TauCeti.DualGraph.brillNoetherNumber_nonneg_of_isCompactType`.

**Sources**: [Arbarello, Cornalba & Griffiths 2011](https://doi.org/10.1007/978-3-540-69392-5), *Geometry of Algebraic Curves*; [Harris & Morrison 1998](https://doi.org/10.1007/b98867), *Moduli of Curves*; [Eisenbud & Harris 1986](https://doi.org/10.1007/bf01389094), *Limit linear series: Basic theory*; [Osserman 2006](https://doi.org/10.5802/aif.2209), *A limit linear series moduli scheme*; [Eisenbud & Harris 1987](https://doi.org/10.1007/bf01388710), *The Kodaira dimension of the moduli space of curves of genus ≥ 23*; [Cools, Draisma, Payne & Robeva 2012](https://doi.org/10.1016/j.aim.2012.02.019), *A tropical proof of the Brill–Noether Theorem*


### Line-Bundle Filtrations and Filtered Koszul Euler Characteristics

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.LineBundleFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/LineBundleFiltration.lean) · 17 public theorems · 4 definitions · 1,091 lines

This module develops line-bundle filtrations on schemes and their exterior-power Euler characteristic identities:

1. **Line-bundle filtrations**: `HasLineBundleFiltration`, finite local freeness and rank, and closure under isomorphisms, extensions, direct sums, tensor products, arbitrary scheme pullbacks, and duals, together with rank-mismatch negative witnesses.
2. **Filtered exterior Euler characteristics and Koszul vanishing**: expressing `χ(G ⊗ ⋀^j E)` as a sum over `j`-element subsets of the filtration quotients, and deducing the alternating sum vanishing `∑_I (-1)^|I| χ(G ⊗ ⨂_{i ∈ I} L_i) = 0` from a locally split section of `E`.

**Main declarations**

- `HasLineBundleFiltration`, `HasLineBundleFiltration.of_iso`, `HasLineBundleFiltration.cast_eq`, `HasLineBundleFiltration.singleton`, `HasLineBundleFiltration.isFiniteLocallyFree_and_rank`, `HasLineBundleFiltration.isQuasicoherent`, `not_hasLineBundleFiltration_of_rank_ne`, `not_hasLineBundleFiltration_invertible_of_ne_one`.
- `HasLineBundleFiltration.extension`, `HasLineBundleFiltration.biprod`, `HasLineBundleFiltration.tensorLeft_lineBundle`, `HasLineBundleFiltration.tensorRight_lineBundle`, `HasLineBundleFiltration.tensor`, `HasLineBundleFiltration.pullback`, `HasLineBundleFiltration.dual`.
- `tensorFinset`, `isInvertible_tensorFinset`, `hasFiniteCohom_and_eulerChar_exteriorPower_filtration`, `eulerChar_filtration_eq_zero_of_locallySplitSection`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Kleiman & Laksov 1974](https://doi.org/10.1007/bf02392112), *Another proof of the existence of special divisors*


### Local LCI structure of nodal curves in affine space

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.LocalNodeLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/LocalNodeLift.lean) · 8 public theorems · 2 definitions · 1,467 lines

This module provides the local complete-intersection presentations for nodal curves in `𝔸ʳ`:

1. Regular sequences in regular local rings from linear independence modulo `𝔪²`.
2. Formal-smoothness kernel comparison (`ideal_eq_span_of_formallySmooth_quotient`), yielding complete-intersection generators at both smooth points and nodes.
3. Explicit local LCI presentations at smooth points (`local_lci_smooth_of_fittingIdeal_eq_top`) and nodes (`local_lci_node_of_fittingIdeal_ne_top`) of affine curve charts in `𝔸ʳ`, with the nodal equation already lying in `(y₀, y₁)²` in the ambient local ring `Q`.
4. `isLocallyRegularIdeal_of_nodal`: every affine chart of a nodal curve in `𝔸ʳ` is defined by a locally regular ideal.

**Public declarations** (extracted from source; the module docstring lists none)

`isRegular_of_linearIndependent_mod_sq`, `ideal_eq_span_of_formallySmooth_quotient`, `ideal_eq_bot_of_formallySmooth_quotient`, `ideal_eq_span_singleton_of_formallySmooth_quotient`, `mvPolynomial_maximal_coordinates`, `local_lci_smooth_of_fittingIdeal_eq_top`, `local_lci_node_of_fittingIdeal_ne_top`, `isLocallyRegularIdeal_of_nodal`

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Deligne & Mumford 1969](https://doi.org/10.1007/bf02684599), *The irreducibility of the space of curves of given genus*; [Hartshorne & Hirschowitz 1985](https://doi.org/10.1007/bfb0074998), *Smoothing algebraic space curves*; [Grothendieck 1964](https://doi.org/10.1007/bf02684747), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas*


### Local Derivation Lifting and Nodal Smoothing Sections

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.NodalDerivationLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/NodalDerivationLift.lean) · 4 public theorems · 0 definitions · 1,086 lines

Purely commutative-algebraic core for Pillar 1 of the Hartshorne–Hirschowitz unobstructed nodal smoothing proof:

1. `exists_derivation_smul_eq_of_smooth_prime`: at any smooth prime `q` (`Fitt₁(Ω[B/k]) ≰ q`), every normal section `ξ : I.Cotangent →ₗ[B] B` lifts up to a denominator `s ∉ q` to a `k`-derivation `D : Derivation k P B` restricted to `I`.
2. `derivation_mem_maximalIdeal_of_mem_sq`: at a singular maximal ideal `m ≥ I`, every derivation `D : Derivation k P B` sends every `g' ∈ I` with `g' ∈ 𝔪_Q²` into `m / I`.
3. `exists_local_nodal_smoothing_section`: constructs a chart normal section `ζ : I₀.Cotangent →ₗ[B₀] B₀` non-vanishing on a local quadratic nodal equation `g' ∈ 𝔪_Q²` at every singular maximal ideal `m ≥ I₀`.
4. `nodal_smoothing_invariant_of_local_node_presentation`: transfers the non-vanishing smoothing condition at a node from any witness `g' ∈ I₀ ∩ 𝔪_Q²` to the quadratic equation `g''` of any local LCI nodal presentation.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_derivation_smul_eq_of_smooth_prime`, `derivation_mem_maximalIdeal_of_mem_sq`, `exists_local_nodal_smoothing_section`, `nodal_smoothing_invariant_of_local_node_presentation`

**Sources**: [Sernesi 2006](https://doi.org/10.1007/978-3-540-30615-3), *Deformations of Algebraic Schemes*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hartshorne & Hirschowitz 1985](https://doi.org/10.1007/bfb0074998), *Smoothing algebraic space curves*; [Sernesi 1984](https://doi.org/10.1007/bf01403088), *On the existence of certain families of curves*; [Schlessinger 1968](https://doi.org/10.1090/s0002-9947-1968-0217093-3), *Functors of Artin Rings*


### Projective Cohomology Finiteness, Prestable Connectedness, and DVR Base Change

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.NodalSmoothingCohom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/NodalSmoothingCohom.lean) · 9 public theorems · 3 definitions · 901 lines

This module establishes general scheme-cohomological tools over Noetherian rings, fields, and discrete valuation rings under standard Lean axioms:

1. **Cohomology finiteness on projective schemes and flatness of sections** (`moduleFinite_cohomology_proj`, `flat_sections_of_isFiniteLocallyFree`): over a Noetherian commutative ring `A`, every quasicoherent finite-type sheaf on `Proj (A[Z]/J)` has finitely generated `A`-cohomology in every degree `n`; over any base `Spec R`, flat structure morphism and finite local freeness yield `R`-flat sections on every affine open.
2. **Reducedness and geometric connectedness of prestable curves** (`isReduced_of_prestable`, `finrank_cohomology_zero_trivial_eq_one_of_prestable`, `connectedSpace_of_finrank_cohomology_zero_trivial_eq_one`, `geometricallyConnected_of_finrank_cohomology_zero_trivial_eq_one`).
3. **DVR Euler characteristic invariance, `H⁰` upper semicontinuity, and `H¹` vanishing transfer** (`powerSeriesQuotMaximalEquiv`, `dvr_twoAffine_eulerCharBelow_and_finrank_zero`, `subsingleton_cohomology_one_genericFiber_of_specialFiber`).

**Public declarations** (extracted from source; the module docstring lists none)

`moduleFinite_cohomology_proj`, `flat_sections_of_isFiniteLocallyFree`, `isReduced_of_prestable`, `finrank_cohomology_zero_trivial_eq_one_of_prestable`, `connectedSpace_of_finrank_cohomology_zero_trivial_eq_one`, `geometricallyConnected_of_finrank_cohomology_zero_trivial_eq_one`, `powerSeriesQuotMaximalEquiv`, `dvr_twoAffine_eulerCharBelow_and_finrank_zero`, `subsingleton_cohomology_one_genericFiber_of_specialFiber`

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Liu 2002](https://doi.org/10.1093/oso/9780198502845.001.0001), *Algebraic Geometry and Arithmetic Curves*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*; [Hartshorne & Hirschowitz 1985](https://doi.org/10.1007/bfb0074998), *Smoothing algebraic space curves*


### Plücker Coordinates, Rational Convex Hulls, and Common Flag Bases

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.PluckerConvexHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/PluckerConvexHull.lean) · 49 public theorems · 14 definitions · 1,464 lines

Linear-algebraic foundations for Kempf's optimal flag and GIT semistability:

1. **Compound matrices & Cauchy–Binet**: `compoundMatrix s A`, `pluckerVec B`, `kronMatrix A B`, `blockDiagMat hn M`, and `det_of_blockUpperTriangular`.
2. **Closest point in rational convex hulls**: purely algebraic existence, uniqueness, and variational separation of the closest point to `0` in `qConvHull S ⊆ (ι → ℚ)`, yielding integer separating functionals (`exists_int_sep_of_zero_not_mem_qConvHull`).
3. **Common adapted basis for two flags**: double-refinement construction (`exists_common_adapted_basis`) for any pair of flags in `Fin n → F`.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.KempfFlag`:
- `PluckerIdx`, `PluckerIdx.emb`, `compoundMatrix`, `pluckerVec`, `compoundMatrix_mulVec_pluckerVec`, `pluckerVec_ne_zero_of_injective_mulVec`
- `kronMatrix`, `det_kronMatrix`, `blockEquiv`, `blockDiagMat`, `diagBlock`, `det_of_blockUpperTriangular`, `det_blockDiagMat`
- `qDot`, `qNormSq`, `qDot_sq_le`, `qDot_sq_eq_iff`, `qConvHull`, `qAffHull`, `exists_closest_point_qConvHull`, `exists_int_sep_of_zero_not_mem_qConvHull`
- `Flag`, `exists_common_adapted_basis`, `standardFlagRatTwo`, `ones_mem_qConvHull_singleton_ones`, `zero_not_mem_qConvHull_singleton_ones`

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Fulton & Harris 1991](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Kempf 1978](https://doi.org/10.2307/1971168), *Instability in Invariant Theory*; [Ramanan & Ramanathan 1984](https://doi.org/10.2748/tmj/1178228852), *Some remarks on the instability flag*


### Projective Bundle Pushforward and Euler Characteristic

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.ProjBundlePush` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/ProjBundlePush.lean) · 13 public theorems · 19 definitions · 1,004 lines

For a finite locally free sheaf `E` on a separated quasi-compact scheme `X` over a field `k` with rank at least `2` everywhere, this file constructs its projective bundle `p : ℙ(E) := Proj_X(Sym E) ⟶ X` together with its twisting sheaves `𝒪(n)` (`projBundleO E n`), and proves:

1. **Acyclic Leray pushforward** (`cohomologyPushforwardBaseLinearEquivOfAcyclic`): if `U` is a finite affine open cover of a separated scheme `Y` and `H^{q+1}(f⁻¹(⋂_{i∈s} Uᵢ), M) = 0` for all nonempty `s` and `q`, then `Hⁿ(Y, f_* M) ≃ₗ[R] Hⁿ(X, M)`.
2. **Direct image isomorphism** (`projBundlePushforwardTwistingIso`): for `E` of rank `≥ 2` and `m : ℕ`, `Symᵐ E ≅ p_* 𝒪(m)`.
3. **Cohomology and Euler characteristic pushforward** (`projBundleCohomologyLinearEquiv`, `hasFiniteCohom_projBundle_tensorPow_iff`, `eulerChar_projBundle_tensorPow_eq`): for any finite locally free sheaf `G` on `X` and `m : ℕ`, `Hᵠ(X, G ⊗ Symᵐ E) ≃ₗ[k] Hᵠ(ℙ(E), p^* G ⊗ 𝒪(1)^{⊗m})`, so `χ(ℙ(E), p^* G ⊗ 𝒪(1)^{⊗m}) = χ(X, G ⊗ Symᵐ E)`.

**Main declarations**

- In `AlgebraicGeometry.BrillNoetherModuli.ProjBundlePush`:
- `hasFiniteCohomBelow_iff_of_linearEquiv`, `hasFiniteCohom_iff_of_linearEquiv`, `eulerCharBelow_eq_of_linearEquiv`, `eulerChar_eq_of_linearEquiv`: transfer of finite cohomology and Euler characteristics across degreewise `k`-linear equivalences.
- `cohomologyPushforwardIsoOfAcyclic`, `cohomologyPushforwardBaseLinearEquivOfAcyclic`: Leray cohomology comparison for morphisms with an acyclic finite affine cover.
- `projBundleAlg`, `projBundle`, `projBundleToBase`, `projBundleO`, `projBundleOTensorIso`, `projBundleOZeroIso`, `tensorPowProjBundleOIso`, `isGeneratedInDegreeOne_projBundleAlg`, `isProper_projBundleToBase`: the projective bundle `p : ℙ(E) := Proj_X(Sym E) ⟶ X`, its twisting sheaves `𝒪_{ℙ(E)}(n)`, tensor-power identifications, and properness.
- `projBundleSectionsGradedHom`, `projBundleSectionsGradedHomInv`, `projBundleChartIso`, `sectionsBasisOfGeneratingSections`: affine chart identifications and local section bases.
- `projBundlePushforwardTwistingIso`, `projBundleCohomologyLinearEquiv`, `hasFiniteCohom_projBundle_iff`, `eulerChar_projBundle_eq`, `hasFiniteCohom_projBundle_tensorPow_iff`, `eulerChar_projBundle_tensorPow_eq`: direct image isomorphism `Symᵐ E ≅ p_* 𝒪(m)` and cohomology/Euler characteristic pushforward for `ℙ(E)`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*


### Tautological Quotient and Kernel Bundle on a Projective Bundle

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.ProjBundleTaut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/ProjBundleTaut.lean) · 5 public theorems · 12 definitions · 1,045 lines

For any finite locally free sheaf `E` on a scheme `X`, this file constructs the canonical tautological quotient morphism on the projective bundle `p : ℙ(E) := Proj_X(Sym E) ⟶ X`:

**Main declarations**

- In `AlgebraicGeometry.BrillNoetherModuli.ProjBundleTaut`:
- `projBundleDegOneIso`, `projBundleTautQuotAdj`, `projBundleTautQuotCore`, `projBundleTautQuot`: the degree-1 identification `E ≅ (Sym E)₁`, adjoint morphism `E ⟶ p_* 𝒪_{ℙ(E)}(1)`, and tautological quotient morphism `p^* E ⟶ 𝒪_{ℙ(E)}(1)`.
- `epi_projBundleTautQuot`, `isFiniteLocallyFree_kernel_projBundleTautQuot`, `projBundleKernel`, `projBundleKernel_obj`: epimorphism property of the tautological quotient and construction of the finite locally free tautological kernel bundle `K = ker(p^* E ↠ 𝒪_{ℙ(E)}(1))`.
- `projBundleTautShortComplex`, `shortExact_projBundleTautShortComplex`, `rank_projBundleKernel_apply`, `exists_affineOpen_splitting_projBundleTautShortComplex`: the tautological short exact sequence `0 → K → p^* E → 𝒪_{ℙ(E)}(1) → 0`, its pointwise rank formula `rank(K, y) = rank(E, p y) - 1`, and local affine splittings.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*


### Weyl Complete Reductivity for Products of Special Linear Lie Algebras

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.SpecialLinearWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/SpecialLinearWeyl.lean) · 15 public theorems · 6 definitions · 1,373 lines

This file develops the Lie-algebraic core needed for linear reductivity of products of general linear groups in characteristic `0`:

- `proj_mem_of_diag_invariant`: Lagrange spectral projection onto eigenspaces of a diagonal matrix.
- `IsIntDiag`: integer-diagonalizable linear endomorphisms, closed under invariant subspaces, quotients, and `Hom` spaces, with nonvanishing trace of squares for nonzero operators in characteristic `0`.
- `slSub`, `slBracket`, `diagDiffSl`: the traceless matrix Lie algebra `\mathfrak{sl}_n(F)` and its simplicity in characteristic `0` for `n ≥ 2`.
- `exists_lie_compl`: Weyl's complete reducibility theorem via the Casimir operator for finite products `\prod_{k : \mathrm{Fin}\, m} \mathfrak{sl}_{d_k}(F)` acting on finite-dimensional vector spaces with integer-diagonalizable Cartan elements.

**Main declarations**

- In `TauCeti.AlgebraicGeometry.KempfFlag`:
- `proj_mem_of_diag_invariant`, `IsIntDiag`, `isIntDiag_of_diag`
- `slSub`, `mem_slSub`, `single_mem_slSub`, `diagDiff_mem_slSub`, `bracket_mem_slSub`, `slBracket`, `slBracket_val`, `diagDiffSl`, `diagDiffSl_val`, `slSub_eq_span_single`, `slSub_eq_bot_of_le_one`
- `exists_lie_compl`
- Non-vacuity and separation witnesses: `isIntDiag_id_rat_two`, `not_isIntDiag_half_id_rat_two`, `diagDiffSl_rat_two_ne_zero`, `not_one_mem_slSub_rat_two`

**Sources**: [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Fulton & Harris 1991](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Haboush 1975](https://doi.org/10.2307/1970974), *Reductive Groups are Geometrically Reductive*; [Mumford 2004](https://doi.org/10.1007/978-1-4757-4265-7_2), *Projective Invariants of Projective Structures and Applications*


### Symmetric Power Euler Characteristic Recursions

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.SymmetricEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/SymmetricEuler.lean) · 5 public theorems · 13 definitions · 644 lines

This module identifies `Sym^d L ≅ L^{⊗d}` for an invertible sheaf `L` and derives the global characteristic-free symmetric-power Euler characteristic identities for a short exact sequence `0 → A → B → L → 0` with `B` quasicoherent and `L` invertible:

1. `symPowerInvertibleIso`: `Sym^d L ≅ L^{⊗d}` for any invertible sheaf `L` and `d : ℕ`.
2. `hasFiniteCohom_and_eulerChar_symPower_extension`: `χ(G ⊗ Sym^m B) = ∑_{j=0}^m χ(G ⊗ (Sym^j A ⊗ L^{⊗(m-j)}))`.
3. `hasFiniteCohom_and_eulerChar_symPower_kernel`: `χ(G ⊗ Sym^{n+1} A) = χ(G ⊗ Sym^{n+1} B) - χ(G ⊗ (L ⊗ Sym^n B))`.

**Main declarations**

- `tensorPow`, `tensorPow_zero`, `tensorPow_succ`, `isInvertible_tensorPow`, `tensorPowAddIso`.
- `symPowerInvertibleIso`.
- `hasFiniteCohom_and_eulerChar_symPower_extension`, `hasFiniteCohom_and_eulerChar_symPower_kernel`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Symmetric Power Filtrations

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.SymmetricFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/SymmetricFiltration.lean) · 7 public theorems · 21 definitions · 1,216 lines

This module builds the global characteristic-free symmetric power filtration for an extension `0 → A → B → L → 0` with `B` quasicoherent and `L` invertible:

1. **Restriction compatibility**: `restrictSymmetricPowerIso_mul` and `symFiltPsi_restrict` show that `symmetricPowerMul` and `symFiltPsi` commute with restriction along open immersions.
2. **Global symmetric filtration**: `F_j = im(Sym^j A ⊗ Sym^{m-j} B ⟶ Sym^m B)` satisfies `F_0 ≅ Sym^m B`, `Sym^m A ≅ F_m`, and locally split short exact sequences `0 → F_{j+1} → F_j → Sym^j A ⊗ Sym^{m-j} L → 0` that remain short exact after tensoring on the left with any `𝒪_X`-module `G`.

**Main declarations**

- `restrictSymmetricPowerIso_mul`, `symPow`, `symPowIso`, `symPowZeroIso`, `restrictSymPowIso`, `symFiltPsiMod`, `symFiltPsi_restrict`.
- `symFiltObj`, `symFiltObjCongr`, `symFiltIncl`, `symFiltIncl_comp_ι`, `symFiltInclLe`, `symFiltInclLe_comp_ι`, `symFiltQuot`, `factorThruImage_comp_symFiltQuot`, `symFiltIncl_comp_quot`.
- `symFilt_shortExact_tensorLeft`, `symFiltZeroIso`, `symFiltTopIso`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Grothendieck 1961](https://doi.org/10.1007/bf02684890), *Éléments de géométrie algébrique : III. Étude cohomologique des faisceaux cohérents, Première partie*


### Characteristic-Free Symmetric Power Splitting and Filtration Morphisms

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.SymmetricSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/SymmetricSplitting.lean) · 38 public theorems · 20 definitions · 1,449 lines

This module builds the algebraic and sheaf-theoretic splitting infrastructure for symmetric powers of extensions by a line bundle `0 → A → B → L → 0`:

1. **Module-level polynomial splitting**: for a split extension `0 → A → B → R → 0`, an algebra homomorphism `Sym B →ₐ[R] (Sym A)[X]` and its inverse give projections `Sym^m B → Sym^j A` and inclusions `Sym^j A → Sym^m B` forming a direct-sum decomposition in arbitrary characteristic, along with `symUnitHom` / `symUnitInv` identifying `Sym^n R ≅ R`.
2. **Presheaf- and site-level splitting**: lifting to sheaves of modules on a site and on a scheme `X`, yielding `symUnitIso : Sym^n 𝒪_X ≅ 𝒪_X`, `sheafSymProj`, `sheafSymIncl`, orthogonality, and partition of unity.
3. **Filtration map `symFiltPsi`**: defining `ψ_j : Sym^j A ⊗ Sym^{m-j} B ⟶ Sym^m B`, its composition with `sheafSymProj`, and factorization of `sheafSymIncl` through `ψ_j`.

**Main declarations**

- `symSplitAlgHom`, `symSplitInvAlgHom`, `symSplitProj`, `symSplitIncl`, `symSplitIncl_comp_proj`, `sum_symSplitProj_comp_incl`, `symSplitProj_mul_lt`, `symSplitProj_mul_eq`, `symUnitHom`, `symUnitInv`.
- `presheafSymUnitHom`, `presheafSymUnitInv`, `presheafSymProj`, `presheafSymIncl`.
- `siteSymmetricPower_hom_ext`, `siteSymmetricPower_tensor_hom_ext_tmul`, `siteSymUnitIso`, `siteSymProj`, `siteSymIncl`, `siteSymIncl_comp_proj`, `sum_siteSymProj_comp_incl`, `siteSymFiltPsi`, `siteSymTrivIso`, `siteSymFiltPsi_comp_proj_lt`, `siteSymFiltPsi_comp_proj_eq`, `siteSymIncl_factors_through_psi`.
- `symUnitIso`, `sheafSymProj`, `sheafSymIncl`, `sheafSymIncl_comp_proj`, `sum_sheafSymProj_comp_incl`, `symFiltPsi`, `symTrivIso`, `symFiltPsi_comp_sheafSymProj_lt`, `symFiltPsi_comp_sheafSymProj_eq`, `sheafSymIncl_factors_through_psi`.

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; Cartan & Eilenberg 1956, *Homological Algebra*; [Grothendieck 1958](https://doi.org/10.24033/bsmf.1501), *La théorie des classes de Chern*; [Serre 1955](https://doi.org/10.2307/1969915), *Faisceaux algébriques cohérents*


### Theta Class Top Intersection and Brill–Noether Chern Roots

`PaperLib.AlgebraicGeometry.BrillNoetherModuli.ThetaChern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/BrillNoetherModuli/ThetaChern.lean) · 35 public theorems · 10 definitions · 1,052 lines

This module develops two algebraic pillars in `EvenCohom g n`:

1. **Theta top intersection**: decomposing `thetaClass g n = ∑ a : Fin g, thetaTerm g n a` with `(thetaTerm g n a) ^ 2 = 0`, we prove by induction via `topCoeff_mul_xClass` and `resPoint` that `topCoeff g n (thetaClass g n ^ n) = (n.factorial : ℚ) ^ 2 * (Nat.choose g n : ℚ)` (strictly positive whenever `n ≤ g`).
2. **Brill–Noether Chern roots**: defining `brillChernRoots g n : Fin (g + n) → EvenCohom g n`, we prove via telescoping sums that their power sums satisfy `∑ j, brillChernRoots g n j = -thetaClass g n` and `∑ j, brillChernRoots g n j ^ k = 0` for all `k ≥ 2`, and deduce via formal power-series differentiation that their complete homogeneous symmetric functions satisfy `PowerSeries.coeff m (∏ j, geomSeries (brillChernRoots g n j)) = (1 / (m.factorial : ℚ)) • (-thetaClass g n) ^ m`.

**Main declarations**

- In `AlgebraicGeometry.BrillNoetherModuli.CurvePowerCohom`:
- `eSum`, `fSum`, `thetaTermVal`, `thetaTerm`, `thetaTerm_sq`, `thetaClass_eq_sum_thetaTerm`: square-zero decomposition of `thetaClass g n` into `g` summands.
- `AvoidsIndex`, `avoidsIndex_one`, `not_avoidsIndex_eSum`, `exists_avoidsIndex_and_not_avoidsIndex`: index-avoidance predicate with closure lemmas and nontrivial positive/negative witnesses.
- `topCoeff_prod_thetaTerm`, `topCoeff_thetaClass_pow`, `topCoeff_thetaClass_pow_pos`: top-degree theta intersection formula `(n!)^2 * Nat.choose g n` and positivity for `n ≤ g`.
- `brillChernRoots`, `sum_brillChernRoots`, `sum_brillChernRoots_pow`: formal Brill–Noether Chern roots and their power-sum identities.
- `geomSeries`, `coeff_prod_geomSeries_of_powerSums`, `coeff_prod_geomSeries_brillChernRoots`: power-series exponential identity and complete homogeneous symmetric functions of `brillChernRoots g n`.

**Sources**: [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Macdonald 1962](https://doi.org/10.1016/0040-9383(62)90019-8), *Symmetric products of an algebraic curve*; [Kleiman & Laksov 1972](https://doi.org/10.2307/2374630), *On the Existence of Special Divisors*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*


