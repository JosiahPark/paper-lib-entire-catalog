# Sphere

Area `PaperLib.AlgebraicTopology.Sphere` of DeepMind's PaperLib: 27 modules, 1,320 public theorems, 361 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BouquetCohomology` | 50 | Singular Homology and Cohomology of Bouquets of Spheres and Circle-Bouquet Wedges |
| `CollapsedBundle` | 94 | Collapsed Sphere Bundles Over Disks and Radial Indentation |
| `CollapsedBundleCohomology` | 26 | Singular Cohomology of Collapsed Sphere Bundles and Degree-Shift Theorem |
| `Degree` | 54 | Homological Mapping Degree, Orthogonal Determinants, and Antipodal Parity |
| `DimensionInvariance` | 15 | Homotopy and Topological Dimension Invariance of Spheres and Normed Spaces |
| `DivisionHopf` | 67 | Euclidean Division-Algebra Hopf Fibrations and Complex Self-Equivalence Commutation |
| `DoldDegree` | 8 | Dold's Theorem on the Mapping Degree of Equivariant Sphere Self-Maps |
| `HairyBall` | 25 | Tangent Vector Fields on Unit Spheres and the Brouwer–Poincaré Hairy Ball Theorem |
| `HopfClassification` | 31 | Surjectivity of Integer Degrees and the Hopf Degree Classification Theorem |
| `HopfDegreeObstruction` | 19 | Unstable Hilton–James–Toda Degree-Commutation Obstructions for Higher Hopf Constructions |
| `HopfHomotopy` | 49 | Higher Homotopy Groups of Spheres and Homological Invisibility via Hopf Fibrations |
| `HyperbolicLevelSet` | 38 | Sphere Degree of Radial Normalizations and Connectedness of Hyperbolic Level Sets |
| `MooreBouquet` | 28 | CW Structure, Connectivity, and Homotopy Recognition of Bouquets of Spheres |
| `ProjectiveLine` | 54 | Projective Line Models and Explicit Hopf Homeomorphisms onto $S^2$ and $S^4$ |
| `RadonHurwitz` | 78 | Radon–Hurwitz Numbers, Adams Clifford Exponents, and Orthogonal Sphere Vector Fields |
| `Suspension` | 28 | Canonical Suspension Homeomorphisms of Euclidean Spheres |
| `ThricePunctured/Morphism/GaloisClosure` | 43 | Action-Cover Realizations, Block Quotients, and Topological Galois Closures |
| `ThricePuncturedSphere/BelyiPair/Basic` | 83 | Intrinsic Invariants and Structural Predicates of Analytic Belyi Pairs |
| `ThricePuncturedSphere/BelyiPair/HurwitzBound` | 48 | Uniform Ramification, Hurwitz's `84(g - 1)` Bound, and Concrete Belyi Pair Witnesses |
| `ThricePuncturedSphere/BelyiPair/IsoClass` | 66 | Relabeling-Class Invariants and Structural Predicates of Permutation Triples |
| `ThricePuncturedSphere/BelyiPair/RiemannHurwitz` | 34 | Isomorphism Invariance, Riemann–Hurwitz, Shabat Trees, and Clean Belyi Pairs |
| `ThricePuncturedSphere/CyclicCover` | 99 | Arithmetic Connectedness, Component Count, Ramification, and Genus of Cyclic Covers |
| `ThricePuncturedSphere/Morphism/Basic` | 35 | Covering Morphism Equivalence, Rigidity, and Deck-Group Automorphisms |
| `ThricePuncturedSphere/Morphism/BelyiPair` | 16 | Analytic Belyi Pair Morphism Equivalence, Rigidity, and Equal-Degree Invertibility |
| `ThricePuncturedSphere/Morphism/Enumeration` | 22 | Finiteness, Subgroup Bridge, and Hurwitz Enumeration of Degree-`n` Cover Classes |
| `ThricePuncturedSphere/Symmetry` | 145 | Anharmonic Symmetries, Modular Invariants, and Abelianized Winding on the Thrice-Punctured Sphere |
| `UnreducedSuspension` | 65 | Unreduced Suspensions of Topological Spaces |

### Singular Homology and Cohomology of Bouquets of Spheres and Circle-Bouquet Wedges

`PaperLib.AlgebraicTopology.Sphere.BouquetCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/BouquetCohomology.lean) · 50 public theorems · 23 definitions · 900 lines

This module computes the reduced and ordinary singular homology and singular cohomology over any field `K` of arbitrary wedges of spheres `⋁_{i : J} S^{dim i}`, finite bouquets of `d`-spheres `⋁_{i : Fin m} S^d` (`TopCat.sphereBouquet m d`), and circle-bouquet wedges `S^1 ∨ ⋁_{i : Fin m} S^d` (`TopCat.circleWedgeSphereBouquet m d`), uniformly across all `m, d : ℕ` (including `d = 0` and `m = 0`).

**Main declarations**

- Good-basepoint data on `TopCat.sphere d`: `TopCat.sphereBasepoint`, `TopCat.sphereBasepointNbhd`, `TopCat.isClosed_singleton_sphereBasepoint`, `TopCat.isOpen_sphereBasepointNbhd`, `TopCat.sphereBasepoint_mem_sphereBasepointNbhd`, `TopCat.nonempty_homotopyRel_sphereBasepointNbhd`.
- General sphere wedges: `TopCat.sphereWedge`, `TopCat.sphereWedgeIncl`, `TopCat.reducedSingularHomologySphereWedgeIso`, `TopCat.reducedSingularHomologySphereWedgeLinearEquiv`, `TopCat.finrank_singularCohomology_sphereWedge`, `TopCat.singularCohomologySuccSphereWedgeEquiv`, `TopCat.singularCohomologyZeroSphereWedgeEquiv`.
- Sphere bouquets: `TopCat.sphereBouquet`, `TopCat.reducedSingularHomologySphereBouquetEquiv`, `TopCat.finrank_reducedSingularHomology_sphereBouquet`, `TopCat.finrank_singularCohomology_sphereBouquet`, `TopCat.singularCohomologyZeroSphereBouquetZeroEquiv`, `TopCat.singularCohomologyZeroSphereBouquetEquiv`, `TopCat.singularCohomologyDimSphereBouquetEquiv`.
- Circle-bouquet wedges: `TopCat.circleWedgeSphereBouquet`, `TopCat.finrank_singularCohomology_circleWedgeSphereBouquet`, `TopCat.singularCohomologyZeroCircleWedgeSphereBouquetEquiv`, `TopCat.singularCohomologyOneCircleWedgeSphereBouquetEquiv`, `TopCat.singularCohomologyDimCircleWedgeSphereBouquetEquiv`, `TopCat.singularCohomologyOneCircleWedgeSphereBouquetOneEquiv`.
- Homotopy-invariance transfer: `ContinuousMap.HomotopyEquiv.singularCohomologyIsoBouquetCohomology`, `ContinuousMap.HomotopyEquiv.singularCohomologyLinearEquiv`, `ContinuousMap.HomotopyEquiv.finite_singularCohomology_iff`, `ContinuousMap.HomotopyEquiv.finrank_singularCohomology_eq`, `ContinuousMap.HomotopyEquiv.isZero_singularCohomology_iff`.
- Rational witnesses: `TopCat.finrank_singularCohomology_sphereBouquet_two_two_rat`, `TopCat.finrank_singularCohomology_circleWedgeSphereBouquet_two_two_rat`, `TopCat.finrank_singularCohomology_sphereBouquet_one_zero_rat_ne_one`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Collapsed Sphere Bundles Over Disks and Radial Indentation

`PaperLib.AlgebraicTopology.Sphere.CollapsedBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/CollapsedBundle.lean) · 94 public theorems · 47 definitions · 1,459 lines

Point-set and homotopy-theoretic infrastructure for **fiber-collapsed products** $(B \times F) / {\sim_K}$ and **collapsed sphere bundles** $(D^k \times S^m) / {\sim_K}$ over closed Euclidean disks $D^k \subseteq \mathbb{R}^k$ with sphere fibers $S^m \subseteq \mathbb{R}^{m+1}$ for all $k, m \in \mathbb{N}$ (including $k = 0$ and $m = 0$).

**Main declarations**

- `TauCeti.collapsedProdRel`, `TauCeti.collapsedProdSetoid`, `TauCeti.CollapsedProd`: general quotient $(B \times F) / {\sim_K}$ with `mk`, `desc`, `proj`, closed/proper quotient map, $T_2$ separation without base compactness, fiber/open trivializations, strong deformation retraction lifting, homeomorphism transfer `congr`, and empty-collapse trivialization.
- `TauCeti.closedDisk`, `TauCeti.openDisk`, `TauCeti.unitSphere`, `TauCeti.collapsedSphereRel`, `TauCeti.collapsedSphereSetoid`, `TauCeti.CollapsedSphereBundle`, `TauCeti.collapsedSphereBundleOpenTriv`: canonical Euclidean carriers.
- `TauCeti.euclideanAppend`, `TauCeti.euclideanSplitLeft`, `TauCeti.euclideanSplitRight`: isometric coordinate splitting $\mathbb{R}^{k+n} \cong \mathbb{R}^k \times \mathbb{R}^n$.
- `TauCeti.indentRadius`, `TauCeti.indentMapVal`, `TauCeti.indentMap`, `TauCeti.indentEmbed`, `TauCeti.isClosedEmbedding_indentEmbed`: radial indentation and closed embedding into $S^{k+m}$.
- `TauCeti.openIndentComplement`, `TauCeti.openIndentComplementHomeomorph`, `TauCeti.collapsedSphereBundleHomeoCompl`, `TauCeti.indentCollarPiece`, `TauCeti.indentCollarPieceHomeomorph`: explicit open collar complement $(S^{k-1} \setminus K) \times \mathring{D}^{m+1} \simeq_t \Omega_K$ and component decomposition.
- `TauCeti.fullCollapseMap`, `TauCeti.collapsedSphereBundleFullHomeo`: full boundary collapse homeomorphism $(D^k \times S^m) / {\sim_{S^{k-1}}} \simeq_t S^{k+m}$.
- `TauCeti.contractibleSpace_sphere_compl_ball`, `TauCeti.contractibleSpace_sphere_sdiff_ball`: contractibility of $S(E) \setminus B(p, r)$ for $0 < r \le 2$ with sharpness at $r = 0$, $r > 2$.
- `TauCeti.collapsedSphereBundleTransfer`: disk/polytope transfer and concrete witnesses.

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Singular Cohomology of Collapsed Sphere Bundles and Degree-Shift Theorem

`PaperLib.AlgebraicTopology.Sphere.CollapsedBundleCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/CollapsedBundleCohomology.lean) · 26 public theorems · 25 definitions · 1,372 lines

Computes singular cohomology with arbitrary module coefficients `M : ModuleCat.{w} k` over any commutative ring `k` for fiber-collapsed products `(B × S^{m+1}) / ~_K` over contractible bases `B` and for Euclidean collapsed sphere bundles `CollapsedSphereBundle d (m + 1) K`.

**Main declarations**

- **Cohomology of `S^{m+1} × Y`**: `PaperLib.isIso_singularCohomologyMap_snd_sphere_of_lt`, `PaperLib.singularCohomologySphereProdLowEquiv`, `PaperLib.singularCohomologySphereProdLowEquiv_apply`, `PaperLib.singularCohomologySphereProdLowEquiv_naturality`, `PaperLib.singularCohomologySphereProdSlantEquiv_naturality`, `PaperLib.singularCohomologySphereProdSlantEquiv_symm_naturality`, `PaperLib.singularCohomologySphereProdEquiv`, `PaperLib.singularCohomologySphereProdEquiv_symm_naturality`, `PaperLib.singularCohomologySphereProdEquiv_naturality`, `PaperLib.isZero_singularCohomology_sphere_prod_of_contractible`, `PaperLib.singularCohomologySphereProdContractibleZeroEquiv`, `PaperLib.singularCohomologySphereProdContractibleTopEquiv`.
- **Disk complement & radial collar**: `PaperLib.contractibleSpace_closedDisk`, `PaperLib.contractibleSpace_closedDisk_sdiff`, `PaperLib.contractibleSpace_closedDisk_compl_preimage`, `PaperLib.closedDisk_sdiff_nonempty_of_isOpen_nbhd`, `PaperLib.fullBoundaryStrongDeformationRetract`, `PaperLib.fullBoundaryStrongDeformationRetract_zero`, `PaperLib.fullBoundaryStrongDeformationRetract_one`, `PaperLib.fullBoundaryStrongDeformationRetract_fixed`.
- **Base Mayer–Vietoris & lifted retraction**: `PaperLib.isIso_singularCohomologyMap_inter_right_of_contractible`, `PaperLib.isIso_reducedSingularCohomologyMap_inter_right_of_contractible`, `PaperLib.strongDeformationRetractHomotopyEquiv`, `PaperLib.projRestrictHomotopyEquiv`, `PaperLib.isIso_singularCohomologyMap_proj_restrict`, `PaperLib.isIso_reducedSingularCohomologyMap_proj_restrict`, `PaperLib.collapsedProd_pathConnectedSpace`.
- **Abstract collapsed bundle vanishing & degree shift**: `PaperLib.isZero_reducedSingularCohomology_collapsedProd_zero`, `PaperLib.isZero_singularCohomology_collapsedProd_of_lt`, `PaperLib.isZero_singularCohomology_collapsedProd_topFiber`, `PaperLib.isZero_reducedSingularCohomology_collapsedProd_of_le`, `PaperLib.collapsedProdCohomologyShiftIso`, `PaperLib.collapsedProdCohomologyShiftEquiv`.
- **Euclidean `CollapsedSphereBundle`**: `PaperLib.collapsedSphereBundleHomeoTopCatSphere`, `PaperLib.isZero_reducedSingularCohomology_collapsedSphereBundle_of_le`, `PaperLib.collapsedSphereBundleCohomologyShiftIso`, `PaperLib.collapsedSphereBundleCohomologyShiftEquiv`.
- **Component formula, full-boundary collapse & sharpness**: `PaperLib.reducedSingularCohomologyZeroFinEquiv`, `PaperLib.collapsedSphereBundleCohomologyShiftFinEquiv`, `PaperLib.collapsedSphereBundleFullCohomologyShiftEquiv`, `PaperLib.collapsedSphereBundleEmptyTopCohomologyEquiv`, `PaperLib.not_isZero_singularCohomology_collapsedSphereBundle_empty_top`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Homological Mapping Degree, Orthogonal Determinants, and Antipodal Parity

`PaperLib.AlgebraicTopology.Sphere.Degree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/Degree.lean) · 54 public theorems · 7 definitions · 938 lines

This module develops the basis-free homological mapping degree for continuous self-maps of unit spheres of nontrivial finite-dimensional real normed spaces, its algebraic and homotopy calculus, determinant formulas for orthogonal transformations and reflections, antipodal degree parity, and fixed-point and free group action consequences on even-dimensional spheres.

**Main declarations**

- `ContinuousMap.sphereDegree`, `TopCat.Hom.sphereDegree`: integer homological mapping degree of a continuous self-map of `Metric.sphere (0 : E) 1` and of `TopCat.sphere n`.
- `ContinuousMap.reducedSingularHomologyFunctor_map_eq_sphereDegree_smul`, `ContinuousMap.sphereDegree_eq_iff`, `ContinuousMap.singularHomologyMap_eq_sphereDegree_smul`, `ContinuousMap.sphereDegree_eq_iff_singularHomologyMap`: generator-free characterizations via reduced and unreduced integral singular homology.
- `ContinuousMap.sphereDegree_id`, `ContinuousMap.sphereDegree_comp`, `ContinuousMap.Homotopic.sphereDegree_eq`, `ContinuousMap.Nullhomotopic.sphereDegree_eq_zero`, `ContinuousMap.sphereDegree_const`, `ContinuousMap.sphereDegree_eq_zero_of_notMem_range`, `ContinuousMap.surjective_of_sphereDegree_ne_zero`, `ContinuousMap.HomotopyEquiv.isUnit_sphereDegree`, `ContinuousMap.sphereDegree_conj_homeomorph`: functorial, homotopy, surjectivity, unit, and conjugation-invariance calculus.
- `ContinuousMap.sphereDegree_unitSphereMap`, `ContinuousMap.sphereDegree_reflection`: `deg(u|_{S(E)}) = sign(det u)` for linear isometries `u : E →ₗᵢ[ℝ] E` and `-1` for reflections.
- `ContinuousMap.sphereAntipodal`, `ContinuousMap.sphereDegree_sphereAntipodal`, `ContinuousMap.sphereDegree_eq_of_forall_ne`, `ContinuousMap.homotopic_sphereAntipodal_id_iff`: antipodal map `x ↦ -x`, degree `(-1) ^ (Module.finrank ℝ E)` of fixed-point-free maps, and the even-dimension `iff` characterization of antipodal homotopy to the identity.
- `TauCeti.sphereActionDegreeHom`, `TauCeti.finite_of_odd_finrank_of_smul_ne`, `TauCeti.natCard_le_two_of_odd_finrank_of_smul_ne`: degree homomorphism `G →* ℤˣ` and the sharp bound `Nat.card G ≤ 2` for free group actions on even-dimensional spheres.

**Sources**: Hatcher 2002, *Algebraic topology*; [Outerelo & Ruiz 2009](https://doi.org/10.1090/gsm/108), *Mapping Degree Theory*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Homotopy and Topological Dimension Invariance of Spheres and Normed Spaces

`PaperLib.AlgebraicTopology.Sphere.DimensionInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/DimensionInvariance.lean) · 15 public theorems · 1 definitions · 206 lines

This module establishes homotopy-equivalence and homeomorphism dimension invariance for unit spheres of finite-dimensional real normed spaces, constructs the radial deformation homotopy equivalence between a punctured real normed space `E \ {0}` and its unit sphere `S(E)`, and deduces full topological dimension invariance for arbitrary finite-dimensional real normed spaces (including dimension `0`).

**Main declarations**

- `ContinuousMap.HomotopyEquiv.finrank_eq_of_sphere`, `Homeomorph.finrank_eq_of_sphere` (proved in `PaperLib.AlgebraicTopology.Sphere.Degree`), `TauCeti.nonempty_homotopyEquiv_sphere_iff`, `TauCeti.nonempty_homeomorph_sphere_iff`, `TauCeti.nonempty_homotopyEquiv_sphere_iff_of_finrank_eq`, `TauCeti.nonempty_homeomorph_sphere_iff_of_finrank_eq`: homotopy-equivalence and homeomorphism dimension invariance for unit spheres across arbitrary universes and all finite dimensions (including dimension `0`).
- `TauCeti.puncturedNormedSpaceHomotopyEquivSphere`: radial deformation homotopy equivalence `({0}ᶜ : Set E) ≃ₕ sphere (0 : E) 1` sending `z ↦ ‖z‖⁻¹ • z` with inclusion homotopy inverse.
- `Homeomorph.finrank_eq_of_normedSpace`, `TauCeti.nonempty_homeomorph_normedSpace_iff`: topological dimension invariance `Nonempty (E ≃ₜ F) ↔ Module.finrank ℝ E = Module.finrank ℝ F` for arbitrary finite-dimensional real normed spaces (including dimension `0`), together with `[Nontrivial]` positive and negative witnesses in dimensions `2` and `3`.

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Euclidean Division-Algebra Hopf Fibrations and Complex Self-Equivalence Commutation

`PaperLib.AlgebraicTopology.Sphere.DivisionHopf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/DivisionHopf.lean) · 67 public theorems · 19 definitions · 1,363 lines

This module constructs uniform Euclidean sphere models of the complex ($S^1 \hookrightarrow S^3 \to S^2$), quaternionic ($S^3 \hookrightarrow S^7 \to S^4$), and octonionic ($S^7 \hookrightarrow S^{15} \to S^8$) Hopf fibrations together with their equatorial fiber inclusions and stereographic sections, proves the complete degree-commutation theorem for homotopy self-equivalences on the complex Hopf fibration, and establishes general degree-zero and degree-one sphere-homotopy commutation lemmas. All results in this module are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicTopology.Sphere.euclideanComplexHopfFiber`: equatorial fiber inclusion $S^1 \hookrightarrow S^3$ over $(1, 0, 0) \in S^2$ of `TauCeti.euclideanHopfMap`.
- `PaperLib.AlgebraicTopology.Sphere.euclideanFin8EquivQuatFin2`, `PaperLib.AlgebraicTopology.Sphere.euclideanQuaternionicHopfFiber`, and `PaperLib.AlgebraicTopology.Sphere.euclideanQuaternionicHopfMap`: Euclidean model $S^3 \hookrightarrow S^7 \to S^4$ of the quaternionic Hopf fibration.
- `PaperLib.AlgebraicTopology.Sphere.octonionicHopfMap`, `PaperLib.AlgebraicTopology.Sphere.octonionicHopfSection`, `PaperLib.AlgebraicTopology.Sphere.euclideanFin16EquivOctonionFin2`, `PaperLib.AlgebraicTopology.Sphere.euclideanOctonionicHopfFiber`, and `PaperLib.AlgebraicTopology.Sphere.euclideanOctonionicHopfMap`: explicit octonionic Hopf fibration $S(\mathbb{O}^2) \to S^8$, stereographic section, and Euclidean model $S^7 \hookrightarrow S^{15} \to S^8$.
- `PaperLib.AlgebraicTopology.Sphere.euclideanComplexHopfConj` and `PaperLib.AlgebraicTopology.Sphere.euclideanSphere2Reflect`: complex-conjugation involution on $S^3$ and equatorial reflection on $S^2$.

**Main results**

- All results below live in `namespace PaperLib.AlgebraicTopology.Sphere`:
- `PaperLib.AlgebraicTopology.Sphere.isEmbedding_euclideanComplexHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.range_euclideanComplexHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.euclideanHopfMap_comp_euclideanComplexHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.nullhomotopic_euclideanComplexHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.surjective_classicalHopfMap`, and `PaperLib.AlgebraicTopology.Sphere.surjective_euclideanHopfMap`: fiber characterization, null-homotopy, and surjectivity for `TauCeti.classicalHopfMap` and `TauCeti.euclideanHopfMap`.
- `PaperLib.AlgebraicTopology.Sphere.isEmbedding_euclideanQuaternionicHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.range_euclideanQuaternionicHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.nullhomotopic_euclideanQuaternionicHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.surjective_quaternionicHopfMap`, `PaperLib.AlgebraicTopology.Sphere.surjective_euclideanQuaternionicHopfMap`, and the constant-composition identity `PaperLib.AlgebraicTopology.Sphere.euclideanQuaternionicHopfMap_comp_euclideanQuaternionicHopfFiber` for `TauCeti.quaternionicHopfMap` and the Euclidean quaternionic Hopf fibration.
- `PaperLib.AlgebraicTopology.Sphere.octonionicHopfMap_octonionicHopfSection`, `PaperLib.AlgebraicTopology.Sphere.surjective_octonionicHopfMap`, `PaperLib.AlgebraicTopology.Sphere.isEmbedding_euclideanOctonionicHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.range_euclideanOctonionicHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.euclideanOctonionicHopfMap_comp_euclideanOctonionicHopfFiber`, `PaperLib.AlgebraicTopology.Sphere.nullhomotopic_euclideanOctonionicHopfFiber`, and `PaperLib.AlgebraicTopology.Sphere.surjective_euclideanOctonionicHopfMap`: right-inverse section, fiber characterization, null-homotopy, and surjectivity for the octonionic Hopf fibration.
- `PaperLib.AlgebraicTopology.Sphere.sphereDegree_euclideanComplexHopfConj`, `PaperLib.AlgebraicTopology.Sphere.sphereDegree_euclideanSphere2Reflect`, `PaperLib.AlgebraicTopology.Sphere.euclideanHopfMap_comp_euclideanComplexHopfConj`, and `PaperLib.AlgebraicTopology.Sphere.euclideanHopfMap_homotopic_comp_iff_of_isUnit_sphereDegree`: complex-conjugation commutation $\eta_{\mathbb{C}} \circ \tau_{\mathbb{C}} = R_3 \circ \eta_{\mathbb{C}}$ and the characterization $\eta_{\mathbb{C}} \circ f_1 \simeq f_2 \circ \eta_{\mathbb{C}} \iff \mathrm{deg}(f_1) = 1$ for self-maps of unit degree.
- `PaperLib.AlgebraicTopology.Sphere.homotopic_comp_of_sphereDegree_eq_zero` and `PaperLib.AlgebraicTopology.Sphere.homotopic_comp_of_sphereDegree_eq_one`: general homotopy commutation $g \circ f_1 \simeq f_2 \circ g$ across any continuous map $g \colon S(E) \to S(F)$ between spheres of dimension $\ge 1$ when $\mathrm{deg}(f_1) = \mathrm{deg}(f_2) = 0$ or $\mathrm{deg}(f_1) = \mathrm{deg}(f_2) = 1$.

**Sources**: [Steenrod 1951](https://openalex.org/W1509036934), *The Topology of Fibre Bundles*; Hatcher 2002, *Algebraic topology*; [Hopf 1935](https://doi.org/10.4064/fm-25-1-427-440), *Über die Abbildungen von Sphären auf Sphäre niedrigerer Dimension*; [Kim & Oda 2013](https://doi.org/10.1016/j.topol.2013.02.002), *The set of cyclic-element preserving maps*


### Dold's Theorem on the Mapping Degree of Equivariant Sphere Self-Maps

`PaperLib.AlgebraicTopology.Sphere.DoldDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/DoldDegree.lean) · 8 public theorems · 26 definitions · 1,469 lines

This module establishes Dold's theorem for free continuous actions of finite cyclic groups `G = Multiplicative (ZMod p)` on unit spheres `Metric.sphere (0 : E) 1` of nontrivial finite-dimensional real normed spaces `E : Type w` over all universes and dimensions (`dim_ℝ E ≥ 1`).

**Main results**

- `ContinuousMap.isUnit_zmod_sphereDegree_of_zmod_equivariant`, `ContinuousMap.sphereDegree_modEq_of_zmod_equivariant`: Dold's theorem on the mapping degree of self-maps intertwining free `Multiplicative (ZMod p)` actions on `sphere (0 : E) 1`.
- `ContinuousMap.surjective_of_zmod_equivariant_of_two_actions`, `ContinuousMap.surjective_of_zmod_equivariant`: surjectivity when `1 < p`.
- `ContinuousMap.odd_sphereDegree_of_map_neg`, `ContinuousMap.surjective_sphere_of_map_neg`: Borsuk–Ulam odd-degree and surjectivity corollaries (`p = 2`).
- `ContinuousMap.sphereDegree_antipodal_zmod_witness`, `ContinuousMap.sphereDegree_rotation_zmod_witness`: nontrivial witnesses (`p = 2` and `p = 3`).

**Sources**: [Matoušek 2008](https://doi.org/10.1007/978-3-540-76649-0), *Using the Borsuk–Ulam Theorem*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*; [Dold 1983](https://doi.org/10.1090/conm/019/711043), *Simple proofs of some Borsuk-Ulam results*


### Tangent Vector Fields on Unit Spheres and the Brouwer–Poincaré Hairy Ball Theorem

`PaperLib.AlgebraicTopology.Sphere.HairyBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/HairyBall.lean) · 25 public theorems · 4 definitions · 339 lines

This module formalizes continuous and nowhere-vanishing tangent vector fields on unit spheres of real inner product spaces and proves the Brouwer–Poincaré hairy ball theorem: the unit sphere of a nontrivial finite-dimensional real inner product space `E` admits a continuous nowhere-vanishing tangent vector field if and only if `Module.finrank ℝ E` is even.

**Main declarations**

- `TauCeti.IsSphereTangentField`, `TauCeti.IsNowhereVanishingSphereTangentField`: predicates for continuous and nowhere-vanishing tangent vector fields `V : sphere (0 : E) 1 → E` on the unit sphere (`⟪x, V x⟫ = 0`).
- `TauCeti.homotopic_sphereAntipodal_id_of_isNowhereVanishingSphereTangentField`: great-circle homotopy `cos (π (1 - t)) • x + sin (π (1 - t)) • (‖V x‖⁻¹ • V x)` from the antipodal map to the identity induced by a nowhere-vanishing tangent vector field.
- `TauCeti.exists_isNowhereVanishingSphereTangentField_iff`, `TauCeti.exists_eq_zero_of_isSphereTangentField`: full `iff` and vanishing forms of the Brouwer–Poincaré hairy ball theorem.
- `TauCeti.circleTangentField`, `TauCeti.isNowhereVanishingSphereTangentField_circleTangentField`, `TauCeti.not_isSphereTangentField_radial`, `TauCeti.not_isNowhereVanishingSphereTangentField_zero`, `TauCeti.not_exists_isNowhereVanishingSphereTangentField_fin_three`, `TauCeti.exists_eq_zero_of_isSphereTangentField_fin_three`: explicit `[Nontrivial]` positive and negative witnesses on `S¹`, `S²`, and nontrivial inner product spaces.

**Sources**: Hatcher 2002, *Algebraic topology*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Surjectivity of Integer Degrees and the Hopf Degree Classification Theorem

`PaperLib.AlgebraicTopology.Sphere.HopfClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/HopfClassification.lean) · 31 public theorems · 5 definitions · 681 lines

Flags: 1 formalization caveat

This module determines the exact image of `ContinuousMap.sphereDegree` in every sphere dimension and proves the pointed and free Hopf degree theorems classifying continuous self-maps of spheres of dimension `n ≥ 1` up to pointed and free homotopy.

**Main declarations**

- `ContinuousMap.range_sphereDegree_of_finrank_eq_one`, `ContinuousMap.range_sphereDegree_fin_one`, `ContinuousMap.two_notMem_range_sphereDegree_fin_one`: on `0`-dimensional spheres (`Module.finrank ℝ E = 1`), the image of `ContinuousMap.sphereDegree` is `{-1, 0, 1}`.
- `TauCeti.sphereDegreeMap`, `TauCeti.sphereDegreeMap_sphereNorthPole`, `TauCeti.sphereDegree_sphereDegreeMap`, `TauCeti.exists_pointed_sphereDegree_eq`, `ContinuousMap.surjective_sphereDegree_euclideanSpace`, `ContinuousMap.surjective_sphereDegree`: pointed continuous self-maps of `Sⁿ` (`n ≥ 1`) realizing every integer degree `d ∈ ℤ` and surjectivity of `ContinuousMap.sphereDegree` whenever `2 ≤ Module.finrank ℝ E`.
- `ContinuousMap.homotopicRel_sphereNorthPole_iff_sphereDegree_eq`, `ContinuousMap.homotopic_iff_sphereDegree_eq`, `ContinuousMap.homotopic_iff_sphereDegree_eq_of_finrank_eq`, `ContinuousMap.homotopic_iff_sphereDegree_eq_euclideanSpace`: pointed and free Hopf degree classification theorems (`f ≃ g ↔ deg(f) = deg(g)` for `n ≥ 1`).
- `ContinuousMap.nullhomotopic_iff_sphereDegree_eq_zero`, `ContinuousMap.exists_homotopic_comp_id_iff_isUnit_sphereDegree`, `ContinuousMap.Homotopic.sphereDegreeEquiv`, `ContinuousMap.Homotopic.sphereDegreeEuclideanEquiv`: null-homotopy and homotopy-invertibility characterizations and the canonical bijection `[S(E), S(E)] ≃ ℤ` for `2 ≤ Module.finrank ℝ E`, paired with a negative boundary witness on `S⁰`.

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Guillemin & Pollack 2010](https://doi.org/10.1090/chel/370), *Differential Topology*


### Unstable Hilton–James–Toda Degree-Commutation Obstructions for Higher Hopf Constructions

`PaperLib.AlgebraicTopology.Sphere.HopfDegreeObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/HopfDegreeObstruction.lean) · 19 public theorems · 9 definitions · 961 lines

Flags: **1 megatheorem** (stated, not proved) · 10 results depend on megatheorems

Unlike the complex Hopf fibration $\eta_{\mathbb{C}} \colon S^3 \to S^2$, which commutes with an orientation-reversing reflection on $S^2$ via coordinatewise complex conjugation on $S^3$ (`PaperLib.AlgebraicTopology.Sphere.euclideanHopfMap_comp_euclideanComplexHopfConj`), every higher Euclidean Hopf construction $H(\mu) \colon S^{2r-1} \to S^r$ ($r \ge 4$) built from a norm-multiplicative $\mathbb{R}$-bilinear map $\mu \colon \mathbb{R}^r \times \mathbb{R}^r \to \mathbb{R}^r$ carries a nontrivial $2$-primary unstable homotopy obstruction to commuting with sphere self-maps. By Hurwitz's theorem on composition of quadratic forms, such a bilinear map exists for $r \ge 4$ only when $r \in \{4, 8\}$, where every such $\mu$ is orthogonally isotopic to quaternionic or octonionic multiplication. Combining Hilton's left-distributivity formula, the James–Hopf invariant, and Toda's determination of $\pi_7(S^4) \cong \mathbb{Z} \oplus \mathbb{Z}/12\mathbb{Z}$ and $\pi_{15}(S^8) \cong \mathbb{Z} \oplus \mathbb{Z}/120\mathbb{Z}$, a homotopy commutation $H(\mu) \circ f_1 \simeq f_2 \circ H(\mu)$ forces both the Hopf-invariant square law $\mathrm{deg}(f_1) = \mathrm{deg}(f_2)^2$ and the $2$-primary divisibility congruence $2r \mid \mathrm{deg}(f_2)(\mathrm{deg}(f_2) - 1)$.

**Megatheorems (literature results taken as axioms)**

- `euclideanHopfConstruction_homotopic_comp_degree_obstruction` — Hilton–James–Toda $2$-primary degree-commutation obstruction for higher Euclidean Hopf constructions [Hurwitz 1922]

**Main definitions**

- `PaperLib.AlgebraicTopology.Sphere.euclideanHopfConstruction`: the Euclidean Hopf construction $H(\mu) \colon S^{2r-1} \to S^r$ sending $(x_0, x_1)$ to $(\lVert x_0 \rVert^2 - \lVert x_1 \rVert^2, \, 2 \mu(x_0, x_1))$ for any norm-multiplicative $\mathbb{R}$-bilinear map $\mu \colon \mathbb{R}^r \times \mathbb{R}^r \to \mathbb{R}^r$.

**Main results**

- `PaperLib.AlgebraicTopology.Sphere.euclideanHopfConstruction_homotopic_comp_degree_obstruction`: for $r \ge 4$ and any norm-multiplicative bilinear map $\mu \colon \mathbb{R}^r \times \mathbb{R}^r \to \mathbb{R}^r$, $H(\mu) \circ f_1 \simeq f_2 \circ H(\mu)$ implies $\mathrm{deg}(f_1) = \mathrm{deg}(f_2)^2$ and $2r \mid \mathrm{deg}(f_2)(\mathrm{deg}(f_2) - 1)$.
- `PaperLib.AlgebraicTopology.Sphere.quaternionicHopf_homotopic_comp_degree_obstruction`: for continuous self-maps $f_1 \colon S^7 \to S^7$ and $f_2 \colon S^4 \to S^4$, $\eta_{\mathbb{H}} \circ f_1 \simeq f_2 \circ \eta_{\mathbb{H}}$ implies $\mathrm{deg}(f_1) = \mathrm{deg}(f_2)^2$ and $8 \mid \mathrm{deg}(f_2)(\mathrm{deg}(f_2) - 1)$.
- `PaperLib.AlgebraicTopology.Sphere.octonionicHopf_homotopic_comp_degree_obstruction`: for continuous self-maps $f_1 \colon S^{15} \to S^{15}$ and $f_2 \colon S^8 \to S^8$, $\eta_{\mathbb{O}} \circ f_1 \simeq f_2 \circ \eta_{\mathbb{O}}$ implies $\mathrm{deg}(f_1) = \mathrm{deg}(f_2)^2$ and $16 \mid \mathrm{deg}(f_2)(\mathrm{deg}(f_2) - 1)$.
- In `PaperLib.AlgebraicTopology.Sphere`: `not_homotopic_comp_euclideanQuaternionicHopfMap_of_sphereDegree_eq_neg_one` and `not_homotopic_comp_euclideanOctonionicHopfMap_of_sphereDegree_eq_neg_one`: no continuous self-map of the total sphere can cover a degree-$(-1)$ self-map of $S^4$ or $S^8$ up to homotopy.
- `PaperLib.AlgebraicTopology.Sphere.quaternionicHopf_homotopic_comp_iff_of_isUnit_sphereDegree` and `PaperLib.AlgebraicTopology.Sphere.octonionicHopf_homotopic_comp_iff_of_isUnit_sphereDegree`: for self-maps of unit degree, $\eta_{\mathbb{K}} \circ f_1 \simeq f_2 \circ \eta_{\mathbb{K}} \iff \mathrm{deg}(f_1) = 1 \land \mathrm{deg}(f_2) = 1$ ($\mathbb{K} \in \{\mathbb{H}, \mathbb{O}\}$).
- `PaperLib.AlgebraicTopology.Sphere.not_nullhomotopic_euclideanQuaternionicHopfMap`, `PaperLib.AlgebraicTopology.Sphere.not_nullhomotopic_euclideanOctonionicHopfMap`, `PaperLib.AlgebraicTopology.Sphere.not_nullhomotopic_quaternionicHopfMap`, and `PaperLib.AlgebraicTopology.Sphere.not_nullhomotopic_octonionicHopfMap`: essentiality of the quaternionic and octonionic Hopf fibrations.
- Unconditional witnesses under standard Lean axioms in `PaperLib.AlgebraicTopology.Sphere`: `euclideanHopfConstruction_comp_sphereAntipodal`, `quaternionicHopf_degree_obstruction_holds_of_sphereDegree_eq_zero_or_one`, `octonionicHopf_degree_obstruction_holds_of_sphereDegree_eq_zero_or_one`, `exists_ne_id_homotopic_comp_euclideanQuaternionicHopfMap`, `exists_ne_id_homotopic_comp_euclideanOctonionicHopfMap`, `exists_euclideanHopfMap_homotopic_comp_and_not_sixteen_dvd`, and `exists_eight_dvd_mul_sub_one_and_not_sixteen_dvd`.

**Sources**: [Toda 1962](https://openalex.org/W1479919192), *Composition methods in homotopy groups of spheres*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Hopf 1935](https://doi.org/10.4064/fm-25-1-427-440), *Über die Abbildungen von Sphären auf Sphäre niedrigerer Dimension*; [Hurwitz 1922](https://doi.org/10.1007/bf01448439), *Über die Komposition der quadratischen Formen*; [Kim & Oda 2013](https://doi.org/10.1016/j.topol.2013.02.002), *The set of cyclic-element preserving maps*; [Hilton 1955](https://doi.org/10.1112/jlms/s1-30.2.154), *On the Homotopy Groups of the Union of Spheres*; [James 1957](https://doi.org/10.2307/1969666), *On the Suspension Sequence*


### Higher Homotopy Groups of Spheres and Homological Invisibility via Hopf Fibrations

`PaperLib.AlgebraicTopology.Sphere.HopfHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/HopfHomotopy.lean) · 49 public theorems · 16 definitions · 772 lines

Combining the explicit projective-line homeomorphisms $\mathbb{CP}^1 \simeq_t S^2$ and $\mathbb{HP}^1 \simeq_t S^4$ from `PaperLib.AlgebraicTopology.Sphere.ProjectiveLine` with the long exact homotopy sequences of the complex and quaternionic Hopf fibrations, this module computes higher homotopy groups of $S^2$, $S^3$, and $S^4$, proves that $[\eta]$ generates $\pi_3(S^2) \simeq^+ \mathbb{Z}$, and establishes the essentiality of all complex Hopf projections $S^{2n+1} \to \mathbb{CP}^n$ ($n \ge 1$) alongside the complete vanishing of $\eta_{\mathbb{C}}$ on reduced singular homology in every degree.

**Main declarations**

- `TauCeti.classicalHopfHomotopyGroupMulEquiv`, `TauCeti.classicalHopfPiMulEquiv`, `TauCeti.euclideanFin4EquivComplexFin2`, `TauCeti.euclideanHopfMap`, and `TauCeti.sphere3ToSphere2PiMulEquiv`: higher homotopy group isomorphisms $\pi_{m+3}(S^3) \simeq^* \pi_{m+3}(S^2)$ induced by the complex and Euclidean Hopf maps.
- `TauCeti.sphereFundamentalClass`, `TauCeti.zpowers_sphereFundamentalClass`, `TauCeti.euclideanHopfClass`, `TauCeti.zpowers_euclideanHopfClass`, and `TauCeti.zpowers_map_classicalHopfMap_eq_top_iff`: cyclic generation of $\pi_{n+2}(S^{n+2})$ by the tautological class and of $\pi_3(S^2)$ by the Hopf fibration class $[\eta]$.
- `TauCeti.euclideanHopfSection`, `TauCeti.piThreeSphereTwoAddEquiv`, `TauCeti.isUnit_piThreeSphereTwoAddEquiv_euclideanHopfClass`, `TauCeti.nontrivial_pi_three_sphere_of_finrank_eq_three`, and `TauCeti.infinite_pi_three_sphere_of_finrank_eq_three`: $\pi_3(S^2) \simeq^+ \mathbb{Z}$ sending $[\eta_{\mathbb{R}}]$ to $\pm 1$, and nontriviality/infinitude of $\pi_3(S(E))$ for $\dim_{\mathbb{R}} E = 3$.
- `TauCeti.not_nullhomotopic_complexProjectiveSpace_mk`, `TauCeti.nullhomotopic_complexProjectiveSpace_mk_iff`, `TauCeti.not_nullhomotopic_classicalHopfMap`, `TauCeti.not_nullhomotopic_euclideanHopfMap`, `TauCeti.reducedSingularHomologyFunctor_map_sphere_eq_zero_of_ne`, `TauCeti.singularHomologyMap_sphere_eq_zero_of_ne`, `TauCeti.reducedSingularHomologyFunctor_map_classicalHopfMap`, `TauCeti.singularHomologyMap_classicalHopfMap`, and `TauCeti.classicalHopfMap_not_nullhomotopic_and_singularHomologyMap_eq_zero`: essentiality of the Hopf fibration versus complete vanishing on reduced singular homology.
- `TauCeti.quaternionicHopfSphere4BoundaryMulEquiv`, `TauCeti.quaternionicHopfSphere4PiMulEquiv`, `TauCeti.unitQuaternionHomeomorphSphere3At`, `TauCeti.quaternionicHopfSphere4ToSphere3PiMulEquiv`, `TauCeti.piFiveSphereFourMulEquivPiFourSphereThree`, `TauCeti.piFiveSphereFourMulEquivPiFourSphereTwo`, and `TauCeti.piFourSphereFourAddEquiv`: boundary isomorphisms $\pi_{k+1}(S^4) \simeq^* \pi_k(S^3)$ ($1 \le k \le 5$), $\pi_5(S^4) \simeq^* \pi_4(S^3) \simeq^* \pi_4(S^2)$, and $\pi_4(S^4) \simeq^+ \mathbb{Z}$.

**Sources**: Hatcher 2002, *Algebraic topology*; [Steenrod 1951](https://openalex.org/W1509036934), *The Topology of Fibre Bundles*; [Hopf 1931](https://doi.org/10.1007/bf01457962), *Über die Abbildungen der dreidimensionalen Sphäre auf die Kugelfläche*


### Sphere Degree of Radial Normalizations and Connectedness of Hyperbolic Level Sets

`PaperLib.AlgebraicTopology.Sphere.HyperbolicLevelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/HyperbolicLevelSet.lean) · 38 public theorems · 2 definitions · 724 lines

This module extends `PaperLib.AlgebraicTopology.Sphere.Degree` with two complementary sets of results, proved unconditionally under standard Lean axioms:

1. **Mapping-degree calculus for radial normalizations and linear isometries**:
- Positive radial maps `f : sphere (0 : E) 1 → E` (`∀ x, ∃ c > 0, f x = c • x`) normalize to the identity map and therefore have mapping degree `1`.
- Nowhere-zero maps `f : sphere (0 : E) 1 → E` lying in an open half-space (`0 < ⟪f x, v⟫`) normalize into a punctured sphere omitting `-(‖v‖⁻¹ • v)`, hence are null-homotopic with mapping degree `0`.
- Along any path-connected parameter set `s ⊆ C`, continuous nowhere-zero families `H : C(C × sphere (0 : E) 1, E)` induce locally constant sphere mapping degree.
- Post-composition by a linear isometry `ψ : E →ₗᵢ[ℝ] E` multiplies the sphere mapping degree by `SignType.sign (LinearMap.det ψ.toLinearMap)` (negating it when `det ψ = -1`).
2. **Exterior-of-ball connectedness and hyperbolic quadratic level sets**:
- Path-connectedness of `{x : E | R < ‖x‖}` whenever `1 < Module.finrank ℝ E`, paired with the `finrank = 1` counterexample `{x : ℝ | 1 < ‖x‖}`.
- Path-connectedness of the hyperbolic level set `hypLevelSet H K N := {c : H × K | ‖c.1‖ ^ 2 - ‖c.2‖ ^ 2 = N}` away from a ball across all three regimes `N > 0`, `N = 0`, and `N < 0` (together with compactness of the closed-ball cutoff `{c ∈ hypLevelSet H K N | ‖c.1‖ ^ 2 + ‖c.2‖ ^ 2 ≤ R}` and nonemptiness of its complement), plus `[Nontrivial]` concrete witnesses and `finrank = 1` sharpness counterexamples.

**Main definitions**

- `ContinuousMap.unitSphereMap`: bundled continuous restriction of a linear isometry `ψ : E →ₗᵢ[R] F` to unit spheres.
- `TauCeti.hypLevelSet`: the hyperbolic quadratic level set `{(h, k) ∈ H × K | ‖h‖ ^ 2 - ‖k‖ ^ 2 = N}`.

**Main results**

- `ContinuousMap.unitSphereMap_id`, `ContinuousMap.unitSphereMap_comp`, `ContinuousMap.normalizeToSphere_eq_id_of_pos_smul`, `ContinuousMap.sphereDegree_normalize_pos_smul`, `ContinuousMap.neg_normalize_notMem_range_of_pos_inner`, `ContinuousMap.nullhomotopic_normalize_pos_inner`, `ContinuousMap.sphereDegree_normalize_pos_inner`, `ContinuousMap.homotopic_normalize_of_joinedIn`, `ContinuousMap.sphereDegree_normalize_eq_of_isPathConnected`, `ContinuousMap.sphereDegree_comp_unitSphereMap`, `ContinuousMap.sphereDegree_comp_unitSphereMap_of_det_eq_one`, `ContinuousMap.sphereDegree_comp_unitSphereMap_of_det_eq_neg_one`.
- `TauCeti.isPathConnected_norm_gt`, `TauCeti.not_isPathConnected_norm_gt_real`, `TauCeti.not_isPathConnected_norm_gt_one_real`.
- `TauCeti.isPathConnected_hypLevelSet_of_pos`, `TauCeti.isPathConnected_hypLevelSet_sdiff_zero_of_pos`, `TauCeti.isPathConnected_hypLevelSet_zero_sdiff_zero`, `TauCeti.isPathConnected_hypLevelSet_inter_normSq_gt_of_neg`, `TauCeti.isCompact_hypLevelSet_inter_normSq_le`, `TauCeti.nonempty_hypLevelSet_inter_normSq_gt_of_neg`.

**Sources**: [Outerelo & Ruiz 2009](https://doi.org/10.1090/gsm/108), *Mapping Degree Theory*; [Guillemin & Pollack 2010](https://doi.org/10.1090/chel/370), *Differential Topology*; Munkres 2000, *Topology*


### CW Structure, Connectivity, and Homotopy Recognition of Bouquets of Spheres

`PaperLib.AlgebraicTopology.Sphere.MooreBouquet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/MooreBouquet.lean) · 28 public theorems · 15 definitions · 1,267 lines

This module constructs the classical CW complex structure on arbitrary wedges of spheres `TopCat.sphereWedge dim = ⋁_{j : J} S^{dim j}`, establishes their homotopical connectivity and simple connectivity in arbitrary universes, and proves the **simply connected free Moore space recognition theorem**: every simply connected space `X` of CW type whose integral singular homology above degree `1` is concentrated in a single degree `d ≥ 2` and is free abelian of rank indexed by `J` is homotopy equivalent to `⋁_{j : J} S^d`.

**Main declarations**

- Pole-to-basepoint reflection homeomorphism and CW structure: `TopCat.spherePoleHomeomorph`, `TopCat.spherePoleHomeomorph_pole`, `TopCat.spherePoleHomeomorph_sphereBasepoint`, `TopCat.t2Space_sphereWedge`, `TopCat.sphereWedgeCWComplex`, `TopCat.cwType_sphereWedge`, `TopCat.cwType_sphereBouquet`, `TopCat.sphereWedgeIndexHomeomorph`.
- Skeletal filtration, connectivity, and contractibility: `TopCat.skeletonLT_sphereWedgeCWComplex`, `TopCat.isNConnected_sphereWedge`, `TopCat.simplyConnectedSpace_sphereWedge`, `TopCat.isNConnected_sphereWedge_const`, `TopCat.simplyConnectedSpace_sphereWedge_const`, `TopCat.isNConnected_sphereBouquet`, `TopCat.simplyConnectedSpace_sphereBouquet`, `TopCat.contractibleSpace_sphereWedge_of_isEmpty`, `TopCat.contractibleSpace_sphereBouquet_zero`.
- Simply connected free Moore space / sphere-bouquet recognition: `TopCat.homotopyEquivSphereWedgeOfHomologyEquiv`, `TopCat.nonempty_homotopyEquiv_sphereWedge_of_homologyEquiv`, `TopCat.nonempty_homotopyEquiv_sphereWedge_chooseBasisIndex`, `TopCat.exists_homotopyEquiv_sphereWedge_of_free_homology`, `TopCat.nonempty_homotopyEquiv_sphereWedge_nat_of_basis`, `TopCat.nonempty_homotopyEquiv_sphereWedge_nat_of_countable_not_finite`, `TopCat.nonempty_homotopyEquiv_sphereBouquet_of_fintype`, `TopCat.nonempty_homotopyEquiv_sphereBouquet_finrank`.
- Non-vacuity and sharpness witnesses: `TopCat.nonempty_homotopyEquiv_sphere_sphereBouquet_one`, `TopCat.not_contractibleSpace_sphereBouquet_of_pos`, `TopCat.sphereTwoProd_not_homotopyEquiv_sphereBouquet_two`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


### Projective Line Models and Explicit Hopf Homeomorphisms onto $S^2$ and $S^4$

`PaperLib.AlgebraicTopology.Sphere.ProjectiveLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ProjectiveLine.lean) · 54 public theorems · 18 definitions · 991 lines

This module identifies the complex and quaternionic projective lines with the Alexandroff one-point compactifications of $\mathbb{C}$ and $\mathbb{H}$ via inhomogeneous coordinate ratios, defines the explicit quadratic complex and quaternionic Hopf maps $S(\mathbb{C}^2) \to S^2 \subseteq \mathbb{R}^3$ and $S(\mathbb{H}^2) \to S^4 \subseteq \mathbb{R}^5$, and descends them along the canonical projective quotient projections to explicit stereographic homeomorphisms $\mathbb{CP}^1 \simeq_t S^2$ and $\mathbb{HP}^1 \simeq_t S^4$.

**Main declarations**

- `TauCeti.ComplexProjectiveSpace.homeomorphOnePoint`: homeomorphism `ComplexProjectiveSpace 1 ≃ₜ OnePoint ℂ` sending $[z_0 : z_1]$ to $z_1 / z_0$ ($z_0 \neq 0$) and $[0 : 1]$ to $\infty$.
- `TauCeti.classicalHopfMap` and `TauCeti.complexHopfSection`: the explicit Hopf map $S(\mathbb{C}^2) \to S^2$ and its explicit stereographic unit-vector section.
- `TauCeti.ComplexProjectiveSpace.hopfHomeomorphSphere2`: explicit homeomorphism `ComplexProjectiveSpace 1 ≃ₜ sphere (0 : EuclideanSpace ℝ (Fin 3)) 1`.
- `TauCeti.QuaternionicProjectiveSpace.homeomorphOnePoint`: homeomorphism `QuaternionicProjectiveSpace 1 ≃ₜ OnePoint ℍ` sending $[q_0 : q_1]$ to $q_1 q_0^{-1}$ ($q_0 \neq 0$) and $[0 : 1]$ to $\infty$.
- `TauCeti.quaternionicHopfMap` and `TauCeti.quaternionicHopfSection`: the explicit quaternionic Hopf map $S(\mathbb{H}^2) \to S^4$ sending $(q_0, q_1)$ to $(\lvert q_0 \rvert^2 - \lvert q_1 \rvert^2, 2 q_1 \overline{q_0})$ and its explicit stereographic unit-vector section.
- `TauCeti.QuaternionicProjectiveSpace.hopfHomeomorphSphere4`: explicit homeomorphism `QuaternionicProjectiveSpace 1 ≃ₜ sphere (0 : EuclideanSpace ℝ (Fin 5)) 1`.

**Sources**: [Steenrod 1951](https://openalex.org/W1509036934), *The Topology of Fibre Bundles*; Hatcher 2002, *Algebraic topology*; [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*


### Radon–Hurwitz Numbers, Adams Clifford Exponents, and Orthogonal Sphere Vector Fields

`PaperLib.AlgebraicTopology.Sphere.RadonHurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/RadonHurwitz.lean) · 78 public theorems · 15 definitions · 894 lines

Flags: 1 formalization caveat

This module formalizes the classical Radon–Hurwitz function `ψ(n)` (Eckmann 1942, Adams 1962), its 2-adic arithmetic and Clifford-module exponent `φ(k)`, and the bridge to linearly independent continuous tangent vector fields on unit spheres via Hurwitz–Radon families of pairwise anticommuting skew-adjoint complex structures.

**Main declarations**

- `TauCeti.radonHurwitzOfVal`: the 2-adic valuation formula `8 * (b / 4) + 2 ^ (b % 4)` for `b : ℕ`, with periodicity `radonHurwitzOfVal (b + 4) = radonHurwitzOfVal b + 8`, strict monotonicity, and the sharp bound `radonHurwitzOfVal b ≤ 2 ^ b` (equality iff `b ≤ 3`).
- `TauCeti.radonHurwitz`: the Radon–Hurwitz number `ψ(n)` for `n : ℕ` (with totalized default `radonHurwitz 0 = 0`), residue laws mod `2, 4, 8, 16`, multiplicative laws `radonHurwitz (m * n) = radonHurwitz n` for odd `m` and `radonHurwitz (16 * n) = radonHurwitz n + 8`, and the exact characterization `radonHurwitz n = n ↔ n = 1 ∨ n = 2 ∨ n = 4 ∨ n = 8` for `n ≠ 0`.
- `TauCeti.adamsCliffordExp`: the Adams Clifford-module count `φ(k) = #{j ∈ {1, ..., k} | j ≡ 0, 1, 2, 4 (mod 8)}`, its period-8 recurrence `adamsCliffordExp (k + 8) = adamsCliffordExp k + 4`, and the Galois/divisibility equivalences `adamsCliffordExp k ≤ b ↔ k < radonHurwitzOfVal b` and `2 ^ adamsCliffordExp k ∣ n ↔ k < radonHurwitz n` (`n ≠ 0`).
- `TauCeti.IsLinearlyIndependentSphereTangentFields`: predicate for `k` pointwise linearly independent continuous tangent vector fields on `Metric.sphere (0 : E) 1`, with Hairy Ball corollaries matching `radonHurwitz n = 1` (odd `n`) and `2 ≤ radonHurwitz n` (even `n`).
- `TauCeti.IsHurwitzRadonFamily`: predicate for `k` pairwise anticommuting skew-adjoint linear operators squaring to `-id`, together with the theorem that every Hurwitz–Radon family induces orthonormal (hence linearly independent) continuous tangent vector fields on `Metric.sphere (0 : E) 1`.
- `TauCeti.complexHurwitzRadonFamily`, `TauCeti.quaternionHurwitzRadonFamily`, `TauCeti.octonionHurwitzRadonFamily`: explicit Hurwitz–Radon families realizing `radonHurwitz n - 1` linear tangent vector fields for `n = 2, 4, 8` (`k = 1, 3, 7`), alongside `[Nontrivial]` negative witnesses on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Sources**: [Husemöller 1994](https://doi.org/10.1007/978-1-4757-2261-1), *Fibre Bundles*; Hatcher 2002, *Algebraic topology*; [Atiyah, Bott & Shapiro 1964](https://doi.org/10.1016/0040-9383(64)90003-5), *Clifford modules*; [Radon 1922](https://doi.org/10.1007/bf02940576), *Lineare scharen orthogonaler matrizen*; [Hurwitz 1922](https://doi.org/10.1007/bf01448439), *Über die Komposition der quadratischen Formen*; [Eckmann 1942](https://doi.org/10.1007/bf02565652), *Gruppentheoretischer Beweis des Satzes von Hurwitz-Radon über die Komposition quadratischer Formen*; [Adams 1962](https://doi.org/10.2307/1970213), *Vector Fields on Spheres*


### Canonical Suspension Homeomorphisms of Euclidean Spheres

`PaperLib.AlgebraicTopology.Sphere.Suspension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/Suspension.lean) · 28 public theorems · 10 definitions · 494 lines

This module constructs the explicit homeomorphisms identifying the unreduced suspension of a Euclidean unit sphere with the next-dimensional Euclidean unit sphere for every dimension `n : ℕ` (including `n = 0`, where `S(ℝ⁰) = ∅` and `S(∅) ≃ₜ S⁰ = {-1, 1}`), establishes equivariance between polar time-reversal `TauCeti.UnreducedSuspension.flip` and reflection in the last coordinate `TauCeti.sphereLastFlip`, and descends `TauCeti.suspensionToSphere` to a homeomorphism `TauCeti.circleSuspensionHomeomorphSphere2 : UnreducedSuspension Circle ≃ₜ Sphere2`.

**Main declarations**

- `TauCeti.sphereLastFlip`: involutive self-homeomorphism of `sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1` negating the height coordinate `Fin.last n` and fixing equatorial coordinates `i.castSucc`.
- `TauCeti.sphereSuspensionCyl`, `TauCeti.sphereSuspensionHomeomorph`: explicit continuous meridian collapse `(t, x) ↦ (sin (π t) • x, cos (π t))` and descended homeomorphism `UnreducedSuspension (sphere (0 : EuclideanSpace ℝ (Fin n)) 1) ≃ₜ sphere (0 : EuclideanSpace ℝ (Fin (n + 1))) 1` valid for all `n : ℕ` (including `n = 0`), with polar-flip equivariance `TauCeti.sphereSuspensionHomeomorph_flip`.
- `TauCeti.circleSuspensionHomeomorphSphere2`: explicit homeomorphism `UnreducedSuspension Circle ≃ₜ Sphere2` factoring `TauCeti.suspensionToSphere` through `TauCeti.UnreducedSuspension.mk`.

**Sources**: Hatcher 2002, *Algebraic topology*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*


### Action-Cover Realizations, Block Quotients, and Topological Galois Closures

`PaperLib.AlgebraicTopology.Sphere.ThricePunctured.Morphism.GaloisClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePunctured/Morphism/GaloisClosure.lean) · 43 public theorems · 14 definitions · 599 lines

This module realizes connected permutation triples, intermediate block quotients, and Galois closures as connected fiber-numbered covers of the thrice-punctured sphere via action covers under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`). Using the covering-morphism equivalence from `PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.Morphism.Basic`, it constructs surjective intermediate block-quotient and Galois-closure projections, proves regularity, invariant preservation, genus-geometry trichotomy, and deck-group isomorphisms for topological Galois closures, and constructs concrete separating covers in degrees `2`, `3`, `4`, and `12`.

**Main definitions**

- `PaperLib.PermutationTriple.toConnectedFiberNumberedCover`, `PaperLib.PermutationTriple.blockActionCover`, `PaperLib.PermutationTriple.galoisProjHom`: action-cover realizations of connected permutation triples and intermediate block quotients, and the Galois sheet evaluation morphism.
- `PaperLib.ConnectedFiberNumberedCover.blockQuotient`, `PaperLib.ConnectedFiberNumberedCover.blockQuotientProj`, `PaperLib.ConnectedFiberNumberedCover.galoisClosure`, `PaperLib.ConnectedFiberNumberedCover.galoisClosureProjAt`, `PaperLib.ConnectedFiberNumberedCover.galoisClosureProj`: intermediate block covers, topological Galois closures, and their canonical covering projections.
- `PaperLib.ConnectedFiberNumberedCover.deckGaloisClosureMulEquiv`, `PaperLib.ConnectedFiberNumberedCover.deckGaloisClosureMulEquivMonodromyGroup`: group isomorphisms identifying the deck group of the topological Galois closure with the opposite monodromy group and with the monodromy group itself.
- `PaperLib.ConnectedFiberNumberedCover.torusCover`, `PaperLib.ConnectedFiberNumberedCover.s3Cover`, `PaperLib.ConnectedFiberNumberedCover.cyclicThreeCover`, `PaperLib.ConnectedFiberNumberedCover.tetrahedralCover`: concrete connected covers in degrees `3` and `4` realizing the torus, symmetric `S₃`, cyclic `C₃`, and alternating `A₄` triples.

**Main results**

- `PaperLib.ConnectedFiberNumberedCover.surjective_blockQuotientProj`, `PaperLib.ConnectedFiberNumberedCover.surjective_galoisClosureProj`, `PaperLib.ConnectedFiberNumberedCover.ncard_preimage_homToTripleHom_galoisClosureProj_mul`: surjectivity and uniform sheet-fiber cardinality of block-quotient and Galois projections.
- `PaperLib.ConnectedFiberNumberedCover.isRegular_galoisClosure`, `PaperLib.ConnectedFiberNumberedCover.natCard_deck_galoisClosure`, `PaperLib.ConnectedFiberNumberedCover.natCard_deck_galoisClosure_eq_card_monodromyGroup`: universal regularity and deck-group order of topological Galois closures.
- `PaperLib.ConnectedFiberNumberedCover.orderTriple_galoisClosure`, `PaperLib.ConnectedFiberNumberedCover.geometryType_galoisClosure`, `PaperLib.ConnectedFiberNumberedCover.genus_le_genus_galoisClosure`, `PaperLib.ConnectedFiberNumberedCover.geometryType_eq_spherical_iff_genus_galoisClosure_eq_zero`, `PaperLib.ConnectedFiberNumberedCover.geometryType_eq_euclidean_iff_genus_galoisClosure_eq_one`, `PaperLib.ConnectedFiberNumberedCover.geometryType_eq_hyperbolic_iff_two_le_genus_galoisClosure`: peripheral order and geometry preservation, genus monotonicity, and genus-geometry trichotomy.
- `PaperLib.ConnectedFiberNumberedCover.exists_galoisClosure_s3Cover_six`, `PaperLib.ConnectedFiberNumberedCover.isEmpty_hom_cyclicThreeCover_s3Cover`, `PaperLib.ConnectedFiberNumberedCover.exists_galoisClosure_tetrahedralCover_twelve`: concrete Galois-closure degree and genus jumps and covering-morphism obstructions.

**Literature-linked results**

- *theorem, exact match* — Topological realization of connected permutation triples and construction of the Galois closure with its deck/monodromy isomorphism. (4 declarations; Girondo & González-Diez 2011; Lando & Zvonkin 2004)
- *theorem, exact match* — Regularity and monodromy-order degree of Galois closures, genus monotonicity, and S_3 / A_4 realizations. (5 declarations; Girondo & González-Diez 2011; Lando & Zvonkin 2004)

**Sources**: [Girondo & González-Diez 2011](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d’Enfants*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; Hatcher 2002, *Algebraic topology*


### Intrinsic Invariants and Structural Predicates of Analytic Belyi Pairs

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.BelyiPair.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/BelyiPair/Basic.lean) · 83 public theorems · 18 definitions · 716 lines

This module establishes the universe-polymorphic bridge between analytic ramification partitions and monodromy cycle types for `TauCeti.AnalyticBelyiPair.{u}`, and defines the intrinsic numerical invariants and structural predicates lifted from `PaperLib.ConnectedIsoClass`: cycle counts (`cycleCounts`, `orbitCountZero`, `orbitCountOne`, `orbitCountInf`), Euler characteristic (`eulerChar`), genus (`genus`), total ramification (`totalRamification`), monodromy order triple (`orderTriple`), orbifold Euler characteristic (`orbifoldEulerChar`), triangle-group geometry type (`geometryType`), and the structural predicates `IsRegular`, `IsUniformlyRamified`, `IsShabatPolynomial`, `IsPlaneTree`, `IsPreclean`, and `IsClean`, together with their fiber-cardinality and monodromy-triple evaluation lemmas.

**Main declarations**

- `PaperLib.AnalyticBelyiPair.map_localMultiplicity_fiber_zero_univ`, `PaperLib.AnalyticBelyiPair.map_localMultiplicity_fiber_one_univ`, `PaperLib.AnalyticBelyiPair.map_localMultiplicity_fiber_inf_univ`, `PaperLib.AnalyticBelyiPair.monodromyTriple_transport_eq`: universe-polymorphic ramification partitions over `0, 1, ∞` and sheet-transport identification of `P.isoClass`.
- `PaperLib.AnalyticBelyiPair.cycleCounts`, `orbitCountZero`, `orbitCountOne`, `orbitCountInf`, `orbitCountZero_eq_natCard_fiber`, `orbitCountOne_eq_natCard_fiber`, `orbitCountInf_eq_natCard_fiber`: monodromy cycle counts and branch-fiber cardinalities.
- `PaperLib.AnalyticBelyiPair.eulerChar`, `genus`, `totalRamification`, `orderTriple`, `orbifoldEulerChar`, `geometryType`: intrinsic topological, ramification, and orbifold invariants on `TauCeti.AnalyticBelyiPair.{u}`.
- `PaperLib.AnalyticBelyiPair.IsRegular`, `IsUniformlyRamified`, `IsShabatPolynomial`, `IsPlaneTree`, `IsPreclean`, `IsClean`: intrinsic structural predicates and monodromy-triple characterizations on `TauCeti.AnalyticBelyiPair.{u}`.

**Literature-linked results**

- *theorem, exact match* — Intrinsic numerical invariants and structural predicates (regularity, Shabat polynomials, plane trees, cleanliness) of analytic Belyi pairs. (10 declarations; Girondo & González-Diez 2011; Lando & Zvonkin 2004)
- *theorem, exact match* — Agreement of analytic Belyi pair invariants with combinatorial monodromy permutation-triple invariants. (5 declarations; Girondo & González-Diez 2011; Lando & Zvonkin 2004)

**Sources**: [Belyi 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Girondo & González-Diez 2011](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d’Enfants*


### Uniform Ramification, Hurwitz's `84(g - 1)` Bound, and Concrete Belyi Pair Witnesses

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.BelyiPair.HurwitzBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/BelyiPair/HurwitzBound.lean) · 48 public theorems · 0 definitions · 450 lines

This module establishes the positivity of the monodromy order triple, the regularity characterizations via `|Aut(P)| = deg(P.β)` and `|Deck(P.β)| = deg(P.β)`, the orbifold Euler identity for uniformly ramified analytic Belyi pairs, the genus–geometry trichotomy (spherical iff `g = 0`, Euclidean iff `g = 1`, hyperbolic iff `g ≥ 2`), Hurwitz's sharp `84(g - 1)` degree, automorphism, and deck-group bounds with `{2, 3, 7}` equality characterization, and concrete non-vacuity witnesses on the power map `pow`, quadratic Chebyshev map `chebyshev`, superelliptic torus cover `superelliptic`, and the non-uniformly-ramified degree-`3` cover of `s3Triple`.

**Main declarations**

- `PaperLib.AnalyticBelyiPair.orderTriple_pos`, `isRegular_iff_natCard_iso`, `isRegular_iff_natCard_deck`, `IsRegular.isUniformlyRamified`, `IsUniformlyRamified.eulerChar_eq_degree_mul_orbifoldEulerChar`, `IsUniformlyRamified.eulerChar_eq_degree_mul_inv_sum`: regularity, uniform ramification, and the orbifold Euler identity.
- `PaperLib.AnalyticBelyiPair.IsUniformlyRamified.geometryType_eq_spherical_iff_genus_eq_zero`, `IsUniformlyRamified.geometryType_eq_euclidean_iff_genus_eq_one`, `IsUniformlyRamified.geometryType_eq_hyperbolic_iff_two_le_genus`, `IsRegular.geometryType_eq_spherical_iff_genus_eq_zero`, `IsRegular.geometryType_eq_euclidean_iff_genus_eq_one`, `IsRegular.geometryType_eq_hyperbolic_iff_two_le_genus`: genus–geometry trichotomy.
- `PaperLib.AnalyticBelyiPair.IsUniformlyRamified.degree_le_84_mul_genus_sub_one`, `IsUniformlyRamified.degree_eq_84_mul_genus_sub_one_iff`, `IsRegular.degree_le_84_mul_genus_sub_one`, `IsRegular.natCard_iso_le_84_mul_genus_sub_one`, `IsRegular.natCard_deck_le_84_mul_genus_sub_one`: Hurwitz's sharp `84(g - 1)` bound.
- `PaperLib.AnalyticBelyiPair.isRegular_pow`, `isUniformlyRamified_pow`, `isPlaneTree_pow`, `isShabatPolynomial_pow`, `genus_pow`, `eulerChar_pow`, `cycleCounts_pow`, `totalRamification_pow`, `isPreclean_pow`, `not_isClean_pow`, `isClean_chebyshev`, `isRegular_chebyshev`, `isUniformlyRamified_chebyshev`, `genus_chebyshev`, `eulerChar_chebyshev`, `cycleCounts_chebyshev`, `isPlaneTree_chebyshev`, `orderTriple_chebyshev`, `cycleCounts_superelliptic`, `eulerChar_superelliptic`, `genus_superelliptic`, `totalRamification_superelliptic`, `orderTriple_superelliptic`, `geometryType_superelliptic`, `isRegular_superelliptic`, `isUniformlyRamified_superelliptic`, `not_isShabatPolynomial_superelliptic`, `not_isPlaneTree_superelliptic`, `not_isPreclean_superelliptic`, `not_isClean_superelliptic`, `exists_not_isUniformlyRamified_analyticBelyiPair`: concrete analytic Belyi pair witnesses.

**Literature-linked results**

- *theorem, exact match* — Hurwitz's 84(g - 1) automorphism and degree bound for regular and uniformly ramified analytic Belyi pairs plus Chebyshev tree witness. (6 declarations; Hurwitz 1892; Girondo & González-Diez 2011)

**Sources**: [Hurwitz 1892](https://doi.org/10.1007/bf01443420), *Ueber algebraische Gebilde mit eindeutigen Transformationen in sich*; [Girondo & González-Diez 2011](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d’Enfants*; [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*


### Relabeling-Class Invariants and Structural Predicates of Permutation Triples

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.BelyiPair.IsoClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/BelyiPair/IsoClass.lean) · 66 public theorems · 27 definitions · 545 lines

This module defines the rational orbifold Euler characteristic on `TauCeti.PermutationTriple`, establishes sheet-transport invariance for `orbifoldEulerChar`, `monodromyGroup`, `IsConnected`, `IsRegular`, and relabeling classes, and lifts all relabeling-invariant numerical quantities and structural predicates of permutation triples to `TauCeti.PermutationTriple.IsoClass` and `TauCeti.ConnectedIsoClass`.

**Main declarations**

- `PaperLib.PermutationTriple.orbifoldEulerChar`, `PaperLib.PermutationTriple.orbifoldEulerChar_eq_inv_sum`, `PaperLib.PermutationTriple.monodromyGroup_transport`, `PaperLib.PermutationTriple.isConnected_transport_iff`, `PaperLib.PermutationTriple.isRegular_transport_iff`, `PaperLib.PermutationTriple.transport_smul`, `PaperLib.PermutationTriple.isoClass_transport_eq_of_isoClass_eq`: orbifold Euler characteristic and sheet-transport invariance on `TauCeti.PermutationTriple`.
- `PaperLib.PermutationTriple.IsoClass.cycleCounts`, `eulerChar`, `genus`, `totalRamification`, `orderTriple`, `orbifoldEulerChar`, `geometryType`, `IsRegular`, `IsUniformlyRamified`, `IsPolynomialTriple`, `IsPlaneTree`, `IsPreclean`, `IsClean`: relabeling-class lifts on `TauCeti.PermutationTriple.IsoClass`.
- `PaperLib.ConnectedIsoClass.cycleCounts`, `eulerChar`, `genus`, `totalRamification`, `orderTriple`, `orbifoldEulerChar`, `geometryType`, `IsRegular`, `IsUniformlyRamified`, `IsPolynomialTriple`, `IsPlaneTree`, `IsPreclean`, `IsClean`: lifts to `TauCeti.ConnectedIsoClass`.

**Literature-linked results**

- *theorem, exact match* — Well-defined relabeling-class invariants on permutation triples and connected isomorphism classes. (6 declarations; Lando & Zvonkin 2004; Grothendieck 1997)
- *theorem, exact match* — Sheet-transport invariance of orbifold Euler characteristic, monodromy, and regularity. (4 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Grothendieck 1997](https://doi.org/10.1017/cbo9780511758874.003), *Esquisse d'un Programme*


### Isomorphism Invariance, Riemann–Hurwitz, Shabat Trees, and Clean Belyi Pairs

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.BelyiPair.RiemannHurwitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/BelyiPair/RiemannHurwitz.lean) · 34 public theorems · 1 definitions · 358 lines

This module proves isomorphism invariance of all intrinsic numerical invariants and structural predicates on `TauCeti.AnalyticBelyiPair.{u}`, establishes the analytic Riemann–Hurwitz formula and the identification of `totalRamification` with both the branch-fiber local-multiplicity sum and the global `RiemannSurface.ramificationDegree`, characterizes genus-zero analytic Belyi pairs via a four-way equivalence (`genus_eq_zero_tfae`), and derives the Shabat plane-tree characterizations and Euler's polyhedral formula (`V - E + F = χ`) for clean dessins.

**Main declarations**

- `PaperLib.AnalyticBelyiPair.Iso.cycleCounts_eq`, `orbitCountZero_eq`, `orbitCountOne_eq`, `orbitCountInf_eq`, `eulerChar_eq`, `genus_eq`, `totalRamification_eq`, `orderTriple_eq`, `orbifoldEulerChar_eq`, `geometryType_eq`, `conjAutMulEquiv`, `natCard_iso_eq`, `isRegular_iff`, `isUniformlyRamified_iff`, `isShabatPolynomial_iff`, `isPlaneTree_iff`, `isPreclean_iff`, `isClean_iff`: isomorphism invariance of invariants, automorphism groups, and structural predicates on `TauCeti.AnalyticBelyiPair.{u}`.
- `PaperLib.AnalyticBelyiPair.eulerChar_eq_two_sub_two_mul_genus`, `eulerChar_eq_two_mul_degree_sub_totalRamification`, `totalRamification_eq`, `totalRamification_eq_sum_fiber_localMultiplicity_sub_one`, `totalRamification_eq_ramificationDegree`, `genus_eq_zero_iff_eulerChar_eq_two`, `genus_eq_zero_iff_totalRamification`, `genus_eq_zero_iff_sum_orbitCount`, `genus_eq_zero_tfae`: analytic Riemann–Hurwitz and genus-zero characterizations.
- `PaperLib.AnalyticBelyiPair.IsShabatPolynomial.orbitCount_add_two_mul_genus`, `isPlaneTree_iff_isShabatPolynomial_and_orbitCount_add`, `isPlaneTree_iff_isShabatPolynomial_and_sub_add`, `IsClean.two_mul_orbitCountOne`, `IsClean.even_degree`, `IsClean.eulerChar_eq`: Shabat plane trees and Euler's polyhedral formula for clean Belyi pairs.

**Literature-linked results**

- *theorem, exact match* — Conjugation isomorphism of automorphism groups induced by an isomorphism of analytic Belyi pairs. (1 declaration; Girondo & González-Diez 2011)
- *theorem, exact match* — Analytic Riemann-Hurwitz formula, Euler characteristic of tree-like Shabat polynomials, and evenness of clean Belyi degrees. (5 declarations; Forster 1981; Girondo & González-Diez 2011)

**Sources**: [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*; [Girondo & González-Diez 2011](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d’Enfants*; [Hurwitz 1891](https://doi.org/10.1007/bf01199469), *Ueber Riemann'sche Flächen mit gegebenen Verzweigungspunkten*


### Arithmetic Connectedness, Component Count, Ramification, and Genus of Cyclic Covers

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.CyclicCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/CyclicCover.lean) · 99 public theorems · 4 definitions · 1,044 lines

For a positive integer `m` (`[NeZero m]`) and exponents `a b : ℕ`, the affine algebraic curve `CyclicCover m a b` (`y ^ m = t ^ a * (t - 1) ^ b` over `ℂ \ {0, 1}`) projects onto the thrice-punctured sphere as an `m`-sheeted covering map whose monodromy triple in the standard root-of-unity numbering is `PaperLib.AlgebraicTopology.ThricePuncturedSphere.cyclicCoverTriple m a b` (`(finRotate m ^ a, finRotate m ^ b, (finRotate m ^ (a + b))⁻¹)`).

**Main definitions**

- `PaperLib.IsCoveringMap.monodromyOrbitEquivConnectedComponents`: canonical bijection between monodromy orbits and connected components of a finite-sheeted cover of `ThricePuncturedSphere`.
- `PaperLib.AlgebraicTopology.ThricePuncturedSphere.cyclicCoverTriple`: the cyclic permutation triple `(finRotate m ^ a, finRotate m ^ b, (finRotate m ^ (a + b))⁻¹)`.
- In `PaperLib.AlgebraicTopology.ThricePuncturedSphere.CyclicCover`, `monodromyOrbitEquivConnectedComponents` identifies `(cyclicCoverTriple m a b).MonodromyOrbit` with `ConnectedComponents (CyclicCover m a b)`.

**Main results**

- `PaperLib.Equiv.Perm.orderOf_finRotate_pow`, `PaperLib.Equiv.Perm.orderOf_finRotate_pow_inv`, `PaperLib.Equiv.Perm.minimalPeriod_finRotate_pow`, `PaperLib.Equiv.Perm.parts_partition_finRotate_pow_eq_replicate`, `PaperLib.Equiv.Perm.orbitCount_finRotate_pow`, `PaperLib.Equiv.Perm.orbitCount_finRotate_pow_inv`, `PaperLib.Equiv.Perm.reflectionLength_finRotate_pow`, `PaperLib.Equiv.Perm.reflectionLength_finRotate_pow_inv`, `PaperLib.Equiv.Perm.orbitCount_finRotate_pow_eq_one_iff`, `PaperLib.Equiv.Perm.isPretransitive_zpowers_finRotate_pow_iff`, `PaperLib.Equiv.Perm.finRotate_pow_eq_one_iff`: cycle structure, periods, orbit counts, and reflection length of powers of `finRotate m`.
- `PaperLib.IsCoveringMap.card_connectedComponents_eq_card_monodromyOrbit`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.monodromyGroup_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.card_monodromyGroup_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.card_monodromyOrbit_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.isConnected_cyclicCoverTriple_iff`: monodromy group and orbit count of cyclic covers.
- `PaperLib.AlgebraicTopology.ThricePuncturedSphere.CyclicCover.card_connectedComponents`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.CyclicCover.pathConnectedSpace_iff`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.CyclicCover.connectedSpace_iff`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.CyclicCover.pathConnectedSpace_tfae`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.CyclicCover.isRegular_fst_of_gcd`: exact connected-component count, arithmetic connectedness equivalences, and regularity on `CyclicCover m a b`.
- `PaperLib.AlgebraicTopology.ThricePuncturedSphere.cycleCounts_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.orderTriple_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.isUniformlyRamified_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.eulerChar_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.totalRamification_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.isRegular_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.two_mul_genus_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.genus_cyclicCoverTriple`: ramification, regularity, Euler characteristic, and closed-form genus formulas.
- `PaperLib.AlgebraicTopology.ThricePuncturedSphere.genus_cyclicCoverTriple_one_one`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.surjective_genus_cyclicCoverTriple`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.genus_cyclicCoverTriple_sub`, `PaperLib.AlgebraicTopology.ThricePuncturedSphere.genus_cyclicCoverTriple_of_prime`: diagonal superelliptic, unramified-at-infinity, and prime-degree cyclic families.

**Sources**: [Miranda 1995](https://doi.org/10.1090/gsm/005), *Algebraic Curves and Riemann Surfaces*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Covering Morphism Equivalence, Rigidity, and Deck-Group Automorphisms

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.Morphism.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/Morphism/Basic.lean) · 35 public theorems · 9 definitions · 533 lines

This module establishes the full and faithful equivalence between morphisms of connected covers of the thrice-punctured sphere and covering morphisms of their monodromy permutation triples, deducing unique lifting rigidity, finite morphism bounds, sheet-fiber block structure, degree divisibility, automatic invertibility of equal-degree morphisms and endomorphisms, surjectivity of covering morphisms, and the deck-group self-isomorphism bridge. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.IsCoveringMap.monodromyTripleHom`, `PaperLib.ConnectedFiberNumberedCover.homToTripleHom`: induced permutation-triple morphisms.
- `PaperLib.ConnectedFiberNumberedCover.homEquivTripleHom`: full and faithful equivalence between covering morphisms and permutation-triple morphisms.
- `PaperLib.ConnectedFiberNumberedCover.hom_eq_of_homToTripleHom_apply_eq`, `PaperLib.ConnectedFiberNumberedCover.hom_eq_of_apply_eq`, `PaperLib.IsCoveringMap.monodromyTripleHom_injective`, `PaperLib.IsCoveringMap.natCard_hom_le`, `PaperLib.ConnectedFiberNumberedCover.natCard_hom_le`, `PaperLib.ConnectedFiberNumberedCover.dvd_of_nonempty_hom`: rigidity, morphism bounds, and degree divisibility.
- `PaperLib.ConnectedFiberNumberedCover.isoEquivHom`, `PaperLib.ConnectedFiberNumberedCover.isoSelfEquivHomSelf`, `PaperLib.ConnectedCover.isoSelfEquivHomSelf`, `PaperLib.ConnectedFiberNumberedCover.deckMulEquivIsoSelf`, `PaperLib.ConnectedFiberNumberedCover.isRegular_proj_iff_natCard_hom_self`: automatic invertibility of equal-degree morphisms and endomorphisms and deck-group identification.
- `PaperLib.ConnectedCoveringSpace.surjective_hom_left`: surjectivity of morphisms between connected covering spaces over locally path-connected bases.

**Literature-linked results**

- *theorem, exact match* — Functor from covering morphisms over the thrice-punctured sphere to monodromy permutation-triple morphisms and deck-automorphism identification. (3 declarations; Hatcher 2002; Grothendieck 1997)
- *theorem, exact match* — Full faithfulness of monodromy functor, unique lifting rigidity, degree divisibility, and regularity criterion. (4 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Grothendieck 1997](https://doi.org/10.1017/cbo9780511758874.003), *Esquisse d'un Programme*


### Analytic Belyi Pair Morphism Equivalence, Rigidity, and Equal-Degree Invertibility

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.Morphism.BelyiPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/Morphism/BelyiPair.lean) · 16 public theorems · 10 definitions · 370 lines

This module establishes the full and faithful equivalence between morphisms of analytic Belyi pairs in arbitrary universes and covering morphisms of their monodromy permutation triples, deducing unique lifting rigidity on unbranched points, finiteness and degree-boundedness of morphism sets, degree divisibility, and automatic invertibility of endomorphisms and equal-degree morphisms. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.AnalyticBelyiPair.Hom.toTripleHom`: induced permutation-triple morphism over `basePt`, with functoriality (`toTripleHom_id`, `toTripleHom_comp`).
- `PaperLib.AnalyticBelyiPair.Hom.eq_of_apply_eq`, `PaperLib.AnalyticBelyiPair.Hom.toTripleHom_injective`: unique lifting rigidity for Belyi morphisms.
- `PaperLib.AnalyticBelyiPair.homEquivTripleHom`: full and faithful equivalence between Belyi morphisms in arbitrary universes and monodromy permutation-triple morphisms, constructed via universe shrinking to a small covering model and branched-cover extension.
- `PaperLib.AnalyticBelyiPair.Hom.instFinite`, `PaperLib.AnalyticBelyiPair.Hom.natCard_le_degree`, `PaperLib.AnalyticBelyiPair.degree_β_dvd_of_nonempty_hom`: scoped finiteness, morphism count bound, and degree divisibility for Belyi morphisms.
- `PaperLib.AnalyticBelyiPair.Iso.toHomEquiv`, `PaperLib.AnalyticBelyiPair.Iso.toHomEquivOfDegreeEq`: automatic invertibility of Belyi endomorphisms and equal-degree morphisms.

**Literature-linked results**

- *theorem, exact match* — Morphism equivalence between analytic Belyi pairs and permutation triples and equal-degree invertibility. (3 declarations; Girondo & González-Diez 2011)
- *theorem, exact match* — Lifting rigidity, full faithfulness on monodromy triples, and degree divisibility for analytic Belyi morphisms. (3 declarations; Girondo & González-Diez 2011)

**Sources**: [Girondo & González-Diez 2011](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d’Enfants*; [Belyi 1980](https://doi.org/10.1070/im1980v014n02abeh001096), *On Galois extensions of a maximal cyclotomic field*


### Finiteness, Subgroup Bridge, and Hurwitz Enumeration of Degree-`n` Cover Classes

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.Morphism.Enumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/Morphism/Enumeration.lean) · 22 public theorems · 4 definitions · 384 lines

This module equips all five degree-`n` isomorphism-class quotients over the thrice-punctured sphere (fiber-numbered covers, pointed covers, bare covers, topological branched covers, and analytic Belyi pairs) with scoped `Fintype` instances and explicit cardinality transports to monodromy permutation-triple classes. It also establishes the pointed cover subgroup classification, freeness of pointed relabeling actions, the rooted Hurwitz identity, and the orbit-stabilizer and pointed-fiber deck-group identities. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.ConnectedFiberNumberedCoverClass.instFintype`, `PaperLib.ConnectedPointedCoverClass.instFintype`, `PaperLib.ConnectedCoverClass.instFintype`, `PaperLib.TopBranchedCover.IsoClass.instFintype`, `PaperLib.AnalyticBelyiPair.instFintypeQuotientIsoSetoid`: scoped finiteness of degree-`n` cover, branched-cover, and analytic Belyi-pair isomorphism classes.
- `PaperLib.TopBranchedCover.IsoClass.restrictEquiv`: equivalence between topological branched-cover classes and bare connected cover classes of the thrice-punctured sphere.
- `PaperLib.ConnectedPointedCoverClass.subgroupEquiv`: bijection between pointed connected degree-`n` cover classes and index-`n` subgroups of `π₁(U, basePt)`.
- `PaperLib.ConnectedPointedCoverClass.factorial_pred_mul_card`: rooted Hurwitz identity `(n - 1)! * |M_n| = |C_n|`.
- `PaperLib.ConnectedFiberNumberedCover.forgetNumberingFiberEquivOrbitFinset`, `PaperLib.ConnectedFiberNumberedCover.natCard_forgetNumbering_fiber_mul_card_deck`, `PaperLib.ConnectedFiberNumberedCover.ncard_preimage_forgetNumbering_mul_card_deck`: orbit-stabilizer deck-group weight identities for `forgetNumbering` fibers.
- `PaperLib.ConnectedFiberNumberedCover.forgetPointFiberEquiv`, `PaperLib.ConnectedFiberNumberedCover.natCard_forgetPoint_fiber_mul_card_deck`, `PaperLib.ConnectedFiberNumberedCover.natCard_forgetPoint_fiber_eq_one_iff_isRegular`, `PaperLib.ConnectedFiberNumberedCover.natCard_forgetPoint_fiber_eq_iff_subsingleton_deck`: pointed forgetful fiber-size identity and regularity / trivial-deck characterizations.

**Literature-linked results**

- *theorem, exact match* — Galois subgroup correspondence for pointed covers and unramified-locus restriction equivalence. (2 declarations; Hatcher 2002; Lando & Zvonkin 2004)
- *theorem, exact match* — Hurwitz cardinality identities comparing fiber-numbered, pointed, unpointed, branched, and Belyi isomorphism classes. (6 declarations; Hurwitz 1891; Lando & Zvonkin 2004)

**Sources**: [Hurwitz 1891](https://doi.org/10.1007/bf01199469), *Ueber Riemann'sche Flächen mit gegebenen Verzweigungspunkten*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; Hatcher 2002, *Algebraic topology*


### Anharmonic Symmetries, Modular Invariants, and Abelianized Winding on the Thrice-Punctured Sphere

`PaperLib.AlgebraicTopology.Sphere.ThricePuncturedSphere.Symmetry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/ThricePuncturedSphere/Symmetry.lean) · 145 public theorems · 13 definitions · 1,147 lines

This module develops the symmetric-group action of $\mathfrak{S}_3$ (`Equiv.Perm (Fin 3)`) on the thrice-punctured sphere $U = \mathbb{C} \setminus \{0, 1\}$ (`TauCeti.ThricePuncturedSphere`), its cross-ratio equivariance and fixed-point classification into harmonic and equianharmonic loci, the rational modular invariant $I(z) = (z^2 - z + 1)^3 / (z^2 (z - 1)^2)$ and Klein's $j$-invariant $j(z) = 256 \, I(z)$ together with orbit separation and the $\{2, 3, 6\}$ orbit-cardinality trichotomy, and the peripheral winding isomorphism $\pi_1(U, 1/2)^{\mathrm{ab}} \simeq^* \mathrm{Multiplicative}(\mathbb{Z} \times \mathbb{Z})$ with its induced anharmonic automorphisms and infinite-order and commutator witnesses.

**Main declarations**

- `PaperLib.ThricePuncturedSphere.anharmonicHom`, `PaperLib.ThricePuncturedSphere.smul_def`, `PaperLib.ThricePuncturedSphere.instSMulPermFinThree`, `PaperLib.ThricePuncturedSphere.instMulActionPermFinThree`, `PaperLib.ThricePuncturedSphere.instContinuousConstSMulPermFinThree`, `PaperLib.ThricePuncturedSphere.instFaithfulSMulPermFinThree`, `PaperLib.Equiv.Perm.anharmonic_injective`: the anharmonic homomorphism $\mathfrak{S}_3 \to \mathrm{Homeo}(U)$ and its faithful continuous left action on $U$.
- `PaperLib.ThricePuncturedSphere.harmonicTwo`, `PaperLib.ThricePuncturedSphere.harmonicNegOne`, `PaperLib.ThricePuncturedSphere.genericThree`, `PaperLib.ThricePuncturedSphere.equianharmonicPlus`, `PaperLib.ThricePuncturedSphere.equianharmonicMinus`, `PaperLib.ThricePuncturedSphere.IsHarmonic`, `PaperLib.ThricePuncturedSphere.IsEquianharmonic`: harmonic points, equianharmonic sixth roots of unity, generic witness $3$, and harmonic / equianharmonic loci.
- `PaperLib.ThricePuncturedSphere.modularInvariant`, `PaperLib.ThricePuncturedSphere.jInvariant`, `PaperLib.ThricePuncturedSphere.modularInvariant_eq_iff_mem_orbit`, `PaperLib.ThricePuncturedSphere.jInvariant_eq_iff_mem_orbit`, `PaperLib.ThricePuncturedSphere.card_orbit_eq_two_iff`, `PaperLib.ThricePuncturedSphere.card_orbit_eq_three_iff`, `PaperLib.ThricePuncturedSphere.card_orbit_eq_six_iff`, `PaperLib.ThricePuncturedSphere.card_orbit_mem`: continuous modular invariants, complete $\mathfrak{S}_3$-orbit separation, and the $\{2, 3, 6\}$ orbit trichotomy.
- `PaperLib.ThricePuncturedSphere.crossRatioPoint`: the point of $U$ attached to four pairwise distinct complex numbers via `Field.crossRatio`, with $\mathfrak{S}_3$-equivariance.
- `PaperLib.ThricePuncturedSphere.windingHom`, `PaperLib.ThricePuncturedSphere.abelianizationMulEquiv`, `PaperLib.ThricePuncturedSphere.toAdd_windingHom_homeomorphMulEquivOfEq_mob01`, `PaperLib.ThricePuncturedSphere.toAdd_windingHom_mob1InfMulAut`, `PaperLib.ThricePuncturedSphere.not_isOfFinOrder_periph0`, `PaperLib.ThricePuncturedSphere.not_isOfFinOrder_periph1`, `PaperLib.ThricePuncturedSphere.not_isOfFinOrder_periphInf`, `PaperLib.ThricePuncturedSphere.periph0_mul_periph1_ne_periph1_mul_periph0`, `PaperLib.ThricePuncturedSphere.commutatorElement_periph0_periph1_ne_one`: peripheral winding homomorphism, abelianization isomorphism, anharmonic winding automorphisms, infinite order of peripheral loops, and nontrivial commutator in $\ker W$.

**Literature-linked results**

- *theorem, exact match* — Anharmonic S_3 Möbius action, harmonic/equianharmonic loci, j-invariant, and winding abelianization of pi_1(C\{0,1}). (6 declarations; Girondo & González-Diez 2011)
- *theorem, exact match* — Non-abelianness of pi_1(C\{0,1}), identification of kernel of winding homomorphism with the commutator subgroup, and generic S_3-orbit size 6. (3 declarations; Girondo & González-Diez 2011; Forster 1981)

**Sources**: [Girondo & González-Diez 2011](https://doi.org/10.1017/cbo9781139048910), *Introduction to Compact Riemann Surfaces and Dessins d’Enfants*; [Forster 1981](https://doi.org/10.1007/978-1-4612-5961-9), *Lectures on Riemann Surfaces*


### Unreduced Suspensions of Topological Spaces

`PaperLib.AlgebraicTopology.Sphere.UnreducedSuspension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Sphere/UnreducedSuspension.lean) · 65 public theorems · 19 definitions · 928 lines

This module constructs the unreduced suspension $SX$ of an arbitrary topological space $X$ on the canonical raw carrier $\mathrm{Bool} \oplus (I \times X)$ so that $SX$ behaves uniformly for both nonempty and empty spaces (with $S\varnothing \simeq_t \mathrm{Bool}$ discrete on two poles), and develops its universal descent API, polar time-reversal involution, point-set separation and path-connectedness properties, and homotopy functoriality.

**Main declarations**

- `TauCeti.unreducedSuspensionRel`, `TauCeti.unreducedSuspensionSetoid`, `TauCeti.UnreducedSuspension`: the explicit endpoint-collapsing relation and setoid on `Bool ⊕ (I × X)` and the quotient topological space $SX$.
- `TauCeti.UnreducedSuspension.north`, `TauCeti.UnreducedSuspension.south`, `TauCeti.UnreducedSuspension.mk`, `TauCeti.UnreducedSuspension.inductionOn`: polar points, bundled meridian map `C(I × X, UnreducedSuspension X)`, induction principle, and exact equality `iff` characterizations (`north_ne_south`, `mk_eq_north_iff`, `mk_eq_south_iff`, `mk_eq_mk_iff`).
- `TauCeti.UnreducedSuspension.desc`, `TauCeti.UnreducedSuspension.continuousMap_ext`, `TauCeti.UnreducedSuspension.desc_unique`, `TauCeti.UnreducedSuspension.map`, `TauCeti.UnreducedSuspension.flip`, `TauCeti.UnreducedSuspension.height`: universal descent out of $SX$, continuous-map extensionality, covariant functoriality, polar time-reversal homeomorphism swapping `north` and `south` via `unitInterval.symm`, and the canonical continuous height projection `C(UnreducedSuspension X, I)`.
- `TauCeti.UnreducedSuspension.eq_north_or_eq_south_of_isEmpty`, `TauCeti.UnreducedSuspension.instDiscreteTopology`, `TauCeti.UnreducedSuspension.homeomorphBoolOfIsEmpty`, `TauCeti.UnreducedSuspension.mk_surjective`, `TauCeti.UnreducedSuspension.isQuotientMap_mk`, `TauCeti.UnreducedSuspension.instNontrivial`, `TauCeti.UnreducedSuspension.instCompactSpace`, `TauCeti.UnreducedSuspension.instT2Space`, `TauCeti.UnreducedSuspension.instPathConnectedSpace`, `TauCeti.UnreducedSuspension.pathConnectedSpace_iff`: two-pole discrete topology and boundary homeomorphism $S\varnothing \simeq_t \mathrm{Bool}$ for empty $X$, meridian quotient map property for nonempty $X$, nontriviality, compactness, general $T_2$ separation without compactness hypotheses, and the sharp `PathConnectedSpace (UnreducedSuspension X) ↔ Nonempty X` characterization with concrete `[Nontrivial]` positive and negative witnesses.
- `ContinuousMap.Homotopy.unreducedSuspension`, `ContinuousMap.Homotopic.unreducedSuspension`, `ContinuousMap.HomotopyEquiv.unreducedSuspensionCongr`, `Homeomorph.unreducedSuspensionCongr`: homotopy invariance, homotopy-equivalence congruence, and homeomorphism congruence for `UnreducedSuspension`.

**Sources**: [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*


