# Integral Lattice

Area `PaperLib.LinearAlgebra.IntegralLattice` of DeepMind's PaperLib: 43 modules, 1,157 public theorems, 411 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConstructionAB` | 48 | Generalized Construction A and Construction B on Type `A` Root Lattices |
| `DeepHole/AlcoveRigidity` | 4 | Alcove Rigidity and Uniqueness of Leech Deep Holes |
| `DeepHole/CoarseCovering` | 3 | Coarse Covering Bound for the Leech Lattice |
| `DeepHole/CoveringRadius` | 4 | Covering Radius of the Leech Lattice and Convexity of Deep Holes |
| `DeepHole/GolayCovering` | 4 | Binary Golay Code Covering Radii and Mod-`2` Leech Coset Bounds |
| `DeepHole/NiemeierAlcove` | 20 | Niemeier Root-System Alcove Geometry and Kneser Neighbor Dual Generators |
| `DeepHole/Witnesses` | 1 | Explicit Deep-Hole Witnesses for All 23 Rootful Niemeier Types |
| `DeepHole/WitnessesCore` | 3 | Computable Verification Engine for the 23 Leech Lattice Deep Holes |
| `DiscriminantColatticeBridge` | 47 | Finite Quadratic Discriminant and Polar Colattice Bridge |
| `DiscriminantInterop/NikulinGluingBridge` | 48 | Nikulin Overlattice Correspondence, Partial Gluing, and Dual-Lattice Discriminant Bridges |
| `Divisibility` | 35 | Vector Divisibility and Generalized Integral Reflections |
| `DualScaling` | 55 | Scaled Duals, `ℓ`-Modular Lattices, Fixed/Coinvariant Sublattices, and Vector Neighbors |
| `Gluing/Basic` | 37 | Nikulin's Partial Discriminant Gluing: Construction and Invariants |
| `Gluing/Classification` | 11 | Nikulin's Partial Discriminant Gluing: Discriminant Modules and Classification |
| `Gluing/Stabilizer` | 19 | Overlattice Automorphism Stabilizer and Subquotient Descent |
| `Gluing/TypeE6` | 40 | The `E₆` Root Lattice as a Partial Discriminant Gluing of `D₅ ⊥ ⟨12⟩` |
| `HyperbolicSublattice` | 35 | Hyperbolic Sublattices from Isotropic Pairs and Parity Obstructions |
| `KorkineZolotarev` | 1 | Korkine–Zolotarev Projection Bases |
| `LeechDeepHole` | 35 | Frame Shapes, Leech Lattice Deep Holes, and Monomial Automorphisms |
| `MinimalSublattice` | 95 | Complexification, Minimal Defining Sublattices, and Binary Hyperbolic Embeddings |
| `Niemeier/CoxeterGlueClassification` | 27 | Rank-24 Equal-Coxeter Root Systems, Self-Orthogonal Glue Codes, and Overlattice Uniqueness |
| `Niemeier/GlueUniquenessComposite` | 3 | Glue-Code Uniqueness for `A₅⁴ D₄`, `A₃⁸`, and All Five Medium-Large Niemeier Types |
| `Niemeier/GlueUniquenessGolay` | 4 | Uniqueness of Glue Codes for the Three Code-Based Rootful Niemeier Types |
| `Niemeier/GlueUniquenessMedium` | 12 | Glue-Code Uniqueness for `A₆⁴`, `A₄⁶`, and `A₇² D₅²` |
| `Niemeier/GlueUniquenessSmall` | 15 | Uniqueness of Root-Free Lagrangian Glue Codes for the 15 Smaller Niemeier Types |
| `Niemeier/GolayUniqueness` | 5 | Uniqueness of the Hexacode and the Extended Binary and Ternary Golay Codes |
| `Niemeier/LeechUniqueness` | 1 | Conway's uniqueness theorem for the Leech lattice |
| `Niemeier/RootSystemClassification` | 3 | Root-Sublattice Classification of Rank-24 Even Unimodular Lattices |
| `Niemeier/VenkovDesign` | 8 | Venkov's 2-design identity and rank-24 rootless shell counts |
| `OrthogonalExtension` | 26 | Orthogonal Extensions and Unimodular Algebraic-Lattice Index Formula |
| `Primitive` | 54 | Primitive Sublattices, Orthogonal Complements, and Unimodular Complement Duality |
| `Rank24Classification` | 40 | Classification of Rank-24 Even Unimodular Lattices, Leech Deep Holes, and Conway Classes |
| `RootLatticeDecomp` | 23 | Simple Root Bases and ADE Decomposition of Euclidean Even Root Lattices |
| `RootVector` | 39 | Root Vectors, Reflection Vectors, Root Sublattices, and Minimum Bounds |
| `ScaleOneNorm` | 35 | Norm Ideals and Divisibility Transfer for Scale-One Integral Lattices |
| `ShortVector` | 6 | Short Vectors in Column Lattices of Full-Rank Integer Matrices |
| `SublatticeProjection` | 16 | Primitive Short Vectors, Sublattice Covolume, and Orthogonal Lattice Projections |
| `TensorProduct` | 62 | Tensor Products of Integral Symmetric Lattices |
| `Transvection/Basic` | 83 | Discriminant Action of Eichler Transvections and Hyperbolic-Summand Families |
| `Transvection/OrthogonalLift` | 31 | Hyperbolic-Summand Orthogonal Lifts, Discriminant Compatibility, and Witnesses |
| `WeylQuadratic/ChernJet` | 35 | Formal Equivariant Chern Jets and Homogeneous Polynomial Evaluation |
| `WeylQuadratic/TypeA1` | 34 | Type `A₁ⁿ` Character Lattices and Weyl-Invariant Quadratic Quotients |
| `WeylQuadratic/TypeA3` | 50 | Type `A₃²` Character Lattices and Weyl-Invariant Quadratic Quotients |

### Generalized Construction A and Construction B on Type `A` Root Lattices

`PaperLib.LinearAlgebra.IntegralLattice.ConstructionAB` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/ConstructionAB.lean) · 48 public theorems · 21 definitions · 1,025 lines

Flags: 1 formalization caveat

Fundamental weights, Weyl vectors, Coxeter isometries, and Generalized Construction A/B on orthogonal sums of type `A` root lattices (`typeAPiLattice`).

**Main declarations**

- `typeAFundamentalWeightAt`, `typeAWeylVector`, `typeACoxeterIsometry`, `orderOf_typeACoxeterIsometry`, `typeACoxeterIsometry_pow_fixed_iff`, `typeACoxeterNegEigenIsometry`, `half_sum_typeACoxeterNegEigenVec_sub_mem`.
- `typeAPiLattice`, `piFundamentalWeight`, `piChiVector`, `typeAPiDiscriminantEquiv`, `genConstACarrier`, `genConstBCarrier`, `piCoxeterMap`, `genConstACarrier_eq_sup_span`, `form_piFundamentalWeight_self_mem_even_iff`, `relIndex_genConstBCarrier_eq_lcm_iff`, `piCoxeterMap_preserves_genConstBCarrier_iff`, `piCoxeterMap_fixedPointFree_and_order_iff`, `a1EightGlueCode`, `a1EightConstB_spec`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Alcove Rigidity and Uniqueness of Leech Deep Holes

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.AlcoveRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/AlcoveRigidity.lean) · 4 public theorems · 2 definitions · 1,490 lines

This module proves the uniform alcove-rigidity and classification theorems for norm-`2` deep holes of `TauCeti.leechLattice` that admit a positive convex combination of nearest lattice vectors:

1. **Alcove rigidity (`alcoveRigidity_of_convexRelation`)**: Given a norm-`2` deep hole `w` with a nonempty positive convex combination of nearest lattice vectors `S(w) = {x ∈ Λ | ⟨x - w, x - w⟩ = 2}`, any isometry `e : Isometry Λ^{[w]} r.lattice` maps a dual generator `u₀ ∈ Λ` (with `Λ = (Λ^{[w]})^{[u₀]}`) into the unique alcove center `z_r` modulo `W_aff(R_r)`. Consequently:
- the exact order of `w` modulo `Λ` is `r.coxeterNumber`;
- `S(w) - w` corresponds bijectively under `g ∘ e` to the affine simple roots of all components of `r`, spans `Fin 24 → ℚ`, and carries a strictly positive null-root convex combination;
- `|S(w)| = 24 + r.components.length`.
2. **Connected component size bound**: Every subset of `S(w)` connected in the non-orthogonality graph `⟨a - w, b - w⟩ ≠ 0` has cardinality at most `1 + (r.componentType i).rank` for some irreducible component `i` of `r` (`exists_component_card_le_of_connected_nearestVectors`).
3. **Affine-isometry uniqueness**: Two norm-`2` deep holes admitting positive convex combinations have isometric Kneser vector neighbors `Λ^{[w₁]} ≃ Λ^{[w₂]}` if and only if they are equivalent modulo `Λ ⋊ O(Λ)` (`areEquivalentLeechDeepHoles_iff_of_convexRelation`).

**Main definitions**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.nearestVectors`

**Main results**

- `alcoveRigidity_of_convexRelation`: exact order, spanning, and cardinality of `nearestVectors w`.
- `exists_component_card_le_of_connected_nearestVectors`: connected-component size bound.
- `areEquivalentLeechDeepHoles_iff_of_convexRelation`: equivalence modulo `Λ ⋊ O(Λ)`.

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Coarse Covering Bound for the Leech Lattice

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.CoarseCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/CoarseCovering.lean) · 3 public theorems · 2 definitions · 1,054 lines

This file establishes `O(Λ)`-transitivity on Type-4 half-lattice cosets and uses a pure-`ℚ` halving contraction via the standard cross `2 e₀ ± 2 eᵢ ∈ Λ` to prove the coarse covering bound `∀ v : Fin 24 → ℚ, ∃ x ∈ Λ, ‖v - x‖² ≤ 11 / 5 < 9 / 4`.

**Main results**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.existsUnique_rootfulNiemeierType_of_hasRoot`
- `exists_isometry_leechLattice_sub_piSingle_zero_two`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.leechLattice_coarse_covering`

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Covering Radius of the Leech Lattice and Convexity of Deep Holes

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.CoveringRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/CoveringRadius.lean) · 4 public theorems · 4 definitions · 1,389 lines

This module proves that the covering radius of the Leech lattice `TauCeti.leechLattice` is `√2` (squared covering radius `2`), establishes Part 1 of the Conway–Parker–Sloane deep-hole classification (every deep hole is equivalent modulo `Λ ⋊ O(Λ)` to a norm-`2` deep hole), and proves that every norm-`2` deep hole lies in the strict positive rational convex hull of its nearest lattice vectors.

**Main results**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.leechLattice_coveringRadius_le_two`: every `v : Fin 24 → ℚ` lies within squared distance `2` of some `x ∈ leechLattice.carrier`.
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.leechDeepHole_exists_norm_two_equivalent`: every Leech deep hole is equivalent modulo `Λ ⋊ O(Λ)` to a norm-`2` deep hole.
- `exists_convexRelation_of_isLeechDeepHole_norm_two`: every norm-`2` Leech deep hole admits a strictly positive rational convex combination of nearest lattice vectors summing to `0`.
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_rootfulNiemeierType_vectorNeighbor`: every norm-`2` vector `w` has a Kneser vector neighbor isometric to `r.lattice` for some `r : RootfulNiemeierType`.

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Binary Golay Code Covering Radii and Mod-`2` Leech Coset Bounds

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.GolayCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/GolayCovering.lean) · 4 public theorems · 0 definitions · 1,495 lines

This file proves the covering-radius properties of the extended binary Golay code `G₂₄` and deduces that every vector `z ∈ Λ` in the Leech lattice satisfies `‖z - 2 x‖² ≤ 8` for some `x ∈ Λ`.

**Main results**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_hammingDist_le_four`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_hammingDist_compl_octad_le_two`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_eq_on_compl_dodecad`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_norm_sub_two_smul_le_eight`

**Literature-linked results**

- *theorem, exact match* — Covering radius 4 and octad/dodecad covering properties of the extended binary Golay code G_24 used in the Conway-Parker-Sloane mod-2 coset bound for the Leech lattice. (4 declarations; Conway, Parker & Sloane 1982; Conway & Sloane 1999)

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Niemeier Root-System Alcove Geometry and Kneser Neighbor Dual Generators

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.NiemeierAlcove` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/NiemeierAlcove.lean) · 20 public theorems · 4 definitions · 967 lines

This module establishes the foundational bridge between the root systems of rootful Niemeier lattices (`TauCeti.RootfulNiemeierType`), their Weyl groups and alcove centers, and the dual generators of Kneser vector neighbors of `TauCeti.leechLattice`:

1. **Simply-laced root-lattice bridge**: For every valid simply-laced `DynkinType` `t`, we identify `t.rootLattice ht` with the coroot lattice of `t.rationalRootSystem hv`, prove that the Weyl group `Subgroup.closure (Set.range P.coreflection)` acts by isometries of `t.rootLattice ht` fixing its discriminant group pointwise, and show uniformly via `RootPairing.InvariantForm.UniqueScale` and `RootPairing.Base.corootForm_coroot_highestRoot` that `b.height b.highestRoot + 1 = (r.coxeterNumber : ℤ)` for every component of `r : RootfulNiemeierType`.
2. **Componentwise Weyl isometries and alcove center**: Componentwise Weyl elements lift to self-isometries `niemeierWeylIsometry` of `r.lattice`; norm-`2` vectors of `r.lattice` are precisely `componentRoot r i k`; and `alcoveCenter r` is the unique point at which every simple root evaluates to `1 / r.coxeterNumber`.
3. **Dual generator for Kneser vector neighbors**: For any rational vector `w` with `leechLattice.form w w = 2`, there exists a minimal positive order `d ≥ 2` modulo `Λ` and a dual generator `u₀ ∈ Λ` with `⟨u₀, w⟩ ≡ 1 / d (mod ℤ)` reconstructing `Λ` as the vector neighbor of `Λ^{[w]}` at `u₀`.

**Main definitions**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.niemeierWeylIsometry`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.componentRoot`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.alcoveCenter`

**Main results**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.height_highestRoot_add_one_eq_coxeterNumber`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_componentRoot_eq_of_norm_two`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.root'_alcoveCenter`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.eq_alcoveCenter_of_root'_simple_eq`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_exact_order_of_norm_two`
- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_dual_generator_of_exact_order`

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Explicit Deep-Hole Witnesses for All 23 Rootful Niemeier Types

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/Witnesses.lean) · 1 public theorems · 56 definitions · 880 lines

This module constructs an explicit norm-`2` deep hole `w` of `TauCeti.leechLattice` realizing every `r : TauCeti.RootfulNiemeierType` as its Kneser vector neighbor `Λ^{[w]} ≃ r.lattice`, establishing Part 3 of the Conway–Parker–Sloane classification of Leech deep holes.

**Main results**

- `PaperLib.LinearAlgebra.IntegralLattice.DeepHole.exists_deepHole_isometry_rootfulNiemeierType`: for every `r : TauCeti.RootfulNiemeierType`, there exists a Leech deep hole `w` of squared norm `2` whose Kneser vector neighbor `Λ^{[w]}` is isometric to `r.lattice`.

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Computable Verification Engine for the 23 Leech Lattice Deep Holes

`PaperLib.LinearAlgebra.IntegralLattice.DeepHole.WitnessesCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DeepHole/WitnessesCore.lean) · 3 public theorems · 15 definitions · 737 lines

This module provides a small, kernel-reducible (`decide`) verification engine and soundness proofs for explicit deep-hole representatives of the Leech lattice `TauCeti.leechLattice`.

**Public declarations** (extracted from source; the module docstring lists none)

`vecOfList`, `vecOfList_apply`, `holeVec`, `holeVec_apply`, `golayBlockBool`, `bitAt`, `isGolayList`, `isLeechIntList`, `dotList`, `innerScaled`, `distSqScaled`, `checkNotDiv`, `checkNoProperDiv`, `listNodup`, `checkHole`, `checkDistinctNearest`, `checkConnectedNearest`, `exists_hole_of_checkHole`

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Finite Quadratic Discriminant and Polar Colattice Bridge

`PaperLib.LinearAlgebra.IntegralLattice.DiscriminantColatticeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DiscriminantColatticeBridge.lean) · 47 public theorems · 5 definitions · 920 lines

This module connects the matrix colattice arithmetic of `((Pi.basisFun ℤ ι).latticeOfMatrix N).toAddSubgroup` (`TauCeti.LinearAlgebra.Basis.LatticeOfMatrix`) with the discriminant group, discriminant quadratic module, divisible-norm orthogonal splittings, and Nikulin orthogonal decompositions of integral lattices in `TauCeti`.

**Main results**

- **Gram colattice ↔ discriminant group canonical bridge**:
- `PaperLib.LinearAlgebra.IntegralLattice.colAddSubgroup_index_eq_natAbs_det`: for any square integer matrix `N`, the index of `((Pi.basisFun ℤ ι).latticeOfMatrix N).toAddSubgroup` equals `N.det.natAbs`.
- `PaperLib.LinearAlgebra.IntegralLattice.colAddSubgroup_index_discriminantCard_eq`: for an integral lattice `L` with basis `e`, `(((Pi.basisFun ℤ ι).latticeOfMatrix (L.gramMatrix e)).toAddSubgroup).index = Nat.card L.DiscriminantGroup`.
- `PaperLib.LinearAlgebra.IntegralLattice.gramColatticeEquivDiscriminantGroup`: canonical additive equivalence `((ι → ℤ) ⧸ ((Pi.basisFun ℤ ι).latticeOfMatrix (L.gramMatrix e)).toAddSubgroup) ≃+ L.DiscriminantGroup` mapping the coordinate basis class `Pi.single j 1` to the dual basis class `Submodule.Quotient.mk (L.dualCarrierBasis e j)`.
- `gramColattice_addOrderOf_piSingle_eq_dualBasis`, `gramColattice_addOrderOf_piSingle_dvd_discriminantCard`, `gramColattice_discriminantCard_dvd_prod_addOrderOf_piSingle`, and `colAddSubgroup_diagonal_addOrderOf_piSingle`: identifies coordinate generator orders in the Gram colattice quotient with additive orders of dual basis classes in `L.DiscriminantGroup` and establishes divisibility bounds with `Nat.card L.DiscriminantGroup`.
- **Divisible-norm orthogonal splitting & index factorization**:
- `PaperLib.LinearAlgebra.IntegralLattice.divisibleNorm_discriminant_eq_mul_orthogonal`, `divisibleNorm_discriminantCard_eq_mul_orthogonal`, `divisibleNorm_colAddSubgroup_index_eq_mul_orthogonal`, `divisibleNorm_isNondegenerate_orthogonal`, and `divisibleNorm_isEven_orthogonal`.
- **Nikulin finite quadratic orthogonal splittings & orthogonal projections**:
- `PaperLib.LinearAlgebra.IntegralLattice.discriminantSplitProj` and `PaperLib.LinearAlgebra.IntegralLattice.discriminantSplitOrthProj`: complementary idempotent orthogonal projections on any finite quadratic module along a nondegenerate subgroup `H`, satisfying the `ℚ/ℤ` Pythagorean law `discriminantSplit_quadratic_eq_add` and cardinality factorization `finiteQuadratic_card_eq_mul_orthogonalComplement`.
- `PaperLib.LinearAlgebra.IntegralLattice.finiteQuadraticOrthogonalSplitIsometry`: lattice discriminant specialization of the orthogonal splitting isometry, together with Gram colattice index factorization and transport under lattice isometries.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Nikulin discriminant-form orthogonal splitting along nondegenerate subgroups and index/cardinality multiplicativity (6 declarations; Nikulin 1980)

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; Serre 1968, *Corps locaux*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Nikulin Overlattice Correspondence, Partial Gluing, and Dual-Lattice Discriminant Bridges

`PaperLib.LinearAlgebra.IntegralLattice.DiscriminantInterop.NikulinGluingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DiscriminantInterop/NikulinGluingBridge.lean) · 48 public theorems · 16 definitions · 1,136 lines

This module (under standard Lean axioms) unifies `TauCeti`'s discriminant bilinear/quadratic modules and intermediate-carrier overlattice hierarchy with `PaperLib`'s partial discriminant gluing (`Gluing.Basic`), scaled duals and `ℓ`-modular lattices (`DualScaling`), vector divisibility (`Divisibility`), and generalized Construction A/B overlattices (`ConstructionAB`).

**Main definitions**

- In `namespace PaperLib.LinearAlgebra.IntegralLattice.DiscriminantInterop`:
- `overlatticeOrderIsoIsotropicSubgroup` and `evenOverlatticeOrderIsoIsotropicSubgroup`: Nikulin's canonical order isomorphisms between integral (respectively, even) overlattices `L ≤ M ≤ L^∨` and bilinear-isotropic (respectively, quadratic-isotropic) subgroups `H = M / L` of the discriminant group `A_L`.
- `overlatticeDiscriminantBilinearOrthogonalQuotientIsometry` and `evenOverlatticeDiscriminantQuadraticOrthogonalQuotientIsometry`: canonical orthogonal-quotient discriminant identifications `A_M ≃ H^⊥ / H`.
- `IsPrimitiveFactorGluing`, `IsEvenPrimitiveFactorGluing`, `gluingEquivAntiIsometricDiscriminantIso`, and `evenGluingEquivQuadraticAntiIsometricDiscriminantIso`: primitive-factor gluing predicates and Nikulin's bijective classification equivalences with discriminant anti-isometries `γ : H₁ ≃+ H₂` between subgroups `H₁ ≤ A_{L₁}` and `H₂ ≤ A_{L₂}`.

**Main results**

- In `namespace PaperLib.LinearAlgebra.IntegralLattice.DiscriminantInterop`:
- `overlattice_equiv_isotropicDiscriminantSubgroup`, `overlattice_isUnimodular_iff_isLagrangian`, and `overlatticeOrderIsoIsotropicSubgroup_naturality`: existence, Lagrangian unimodularity criterion, and isometry naturality for Nikulin's overlattice correspondence.
- `overlattice_discriminantCard_index_sq`, `overlattice_discriminant_eq_index_sq_mul`, `overlattice_tower_discriminantCard_relIndex_sq`, and `overlattice_isUnimodular_iff_index_sq_eq_discriminantCard`: exact index-squared discriminant laws `|A_L| = [M : L]^2 · |A_M|` (`disc(L) = [M : L]^2 · disc(M)`), tower multiplicativity, and the unimodularity criterion `M.IsUnimodular ↔ [M : L]^2 = |A_L|`.
- `gluing_equiv_antiIsometric_discriminantIso`: existence formulation of Nikulin's bijective classification of primitive-factor gluings, bridging `partialGlue` with `overlatticeOrderIsoIsotropicSubgroup`.
- `evenUnimodular_iff_trivialDiscriminant`: equivalence characterizing unimodularity of an even nondegenerate lattice via triviality of its discriminant quadratic module, together with bridges relating `IsModular ℓ` (`DualScaling`) and `divisibility v` (`Divisibility`) to discriminant group order and exponent.
- `constructionA_discriminant_from_dualCode`: exact bridge between `genConstACarrier n C` (`ConstructionAB`) and Nikulin's overlattice correspondence, characterizing integrality, evenness, discriminant, and unimodularity in terms of `C ≤ ∏ i, ZMod (n i + 1)`, instantiated on `a1EightGlueCode` and the `[8, 4, 4]` extended Hamming code to construct an explicit even unimodular rank-8 (`E_8`-type) overlattice.

**Sources**: [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*


### Vector Divisibility and Generalized Integral Reflections

`PaperLib.LinearAlgebra.IntegralLattice.Divisibility` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Divisibility.lean) · 35 public theorems · 5 definitions · 705 lines

For an integral symmetric lattice `L` in a rational vector space `V` and a vector `v : L`, the *divisibility* `L.divisibility v : ℕ` generates the principal ideal `{B(v, x) : x ∈ L} ≤ ℤ`. It divides `L.integralNorm v`, is invariant under lattice isometries, scales by `|n|` under `n • v`, is positive for nonzero `v` in a nondegenerate lattice, and characterizes dual-carrier membership: `(d : ℚ)⁻¹ • (v : V) ∈ L.dualCarrier ↔ d ∣ L.divisibility v`. For non-isotropic `v : L` with `S := Submodule.span ℤ {v}` and `T := L.integralForm.orthogonal S`, the quotient `L ⧸ (S ⊔ T)` has cardinality `(L.integralNorm v).natAbs / L.divisibility v`, yielding `(L.divisibility v) ^ 2 * (L.restrict T).discriminant = (L.integralNorm v).natAbs * L.discriminant` and `(L.divisibility v : ℤ) ^ 2 * (L.restrict T).determinant = L.integralNorm v * L.determinant`.

**Main declarations**

- `TauCeti.IntegralLattice.divisibility`, `TauCeti.IntegralLattice.divisibility_def`, `TauCeti.IntegralLattice.dvd_divisibility_iff`, `TauCeti.IntegralLattice.exists_integralForm_eq_divisibility`, `TauCeti.IntegralLattice.div_smul_mem_dualCarrier_iff`, `TauCeti.IntegralLattice.addOrderOf_mk_inv_divisibility_smul`, `TauCeti.IntegralLattice.divisibility_dvd_discriminant`, `TauCeti.IntegralLattice.Isometry.divisibility_map`.
- `TauCeti.IntegralLattice.isNondegenerate_restrict_span_singleton`, `TauCeti.IntegralLattice.restrictSpanSingletonIsometryRankOne`, `TauCeti.IntegralLattice.relIndex_restrictFull_eq_natCard_quotient`, `TauCeti.IntegralLattice.natCard_quotient_sup_orthogonal_span_singleton`, `TauCeti.IntegralLattice.divisibility_sq_mul_discriminant_orthogonal`, `TauCeti.IntegralLattice.divisibility_sq_mul_determinant_orthogonal`.
- `TauCeti.IntegralLattice.vectorReflection`, `TauCeti.IntegralLattice.vectorReflection_apply`, `TauCeti.IntegralLattice.vectorReflection_carrierEquiv_apply`, `TauCeti.IntegralLattice.det_vectorReflection`, `TauCeti.IntegralLattice.vectorReflection_eq_rootReflection`.
- `TauCeti.IntegralLattice.typeATwoLongVector`, `TauCeti.IntegralLattice.typeATwoLongVectorReflection`, `TauCeti.IntegralLattice.typeATwoLongVectorReflection_spec`.

**Sources**: [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Eichler 1974](https://doi.org/10.1007/978-3-642-80764-0), *Quadratische Formen und orthogonale Gruppen*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Scaled Duals, `ℓ`-Modular Lattices, Fixed/Coinvariant Sublattices, and Vector Neighbors

`PaperLib.LinearAlgebra.IntegralLattice.DualScaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/DualScaling.lean) · 55 public theorems · 17 definitions · 1,036 lines

Flags: 1 formalization caveat

Reusable integral-lattice theory (under standard Lean axioms) built over `TauCeti.IntegralLattice` and `PaperLib.LinearAlgebra.IntegralLattice.Primitive`: scaled duals `√ℓ L*`, `ℓ`-modular lattices, fixed and coinvariant sublattices with orbit averaging, Kneser vector neighbors `L^{[β]}`, abstract `ℓ`-duality neighbor theorems, root-divisibility orthogonal splitting, and internal non-vacuity checks.

**Main definitions**

- In `namespace PaperLib.LinearAlgebra.IntegralLattice`:
- `scaledDual`: the `ℓ`-scaled dual lattice `√ℓ L*`.
- `IsModular`: Quebbemann `ℓ`-modularity of an integral lattice `L`.
- `fixedSubmodule`, `coinvariantSubmodule`, `fixedLattice`, `coinvariantLattice`: fixed and coinvariant sublattices of a lattice self-isometry `τ`.
- `orbitAvg`: ambient orbit-averaging projection `(n : ℚ)⁻¹ • ∑ j : Fin n, τ^j`.
- `kerPairingSubmodule`, `vectorNeighborCarrier`, `vectorNeighbor`, `vectorNeighborIsometry`, `kerPairingSupSpanLattice`: Kneser vector neighbor lattices `L^{[β]}`, descended self-isometries, and `F_β + ℤ (ℓ β)`.
- `fixedLatticeVectorNeighborIsometry`, `scaledDualKerPairingSupSpanLatticeIsometry`, `dualityNeighborIsometry`: abstract `ℓ`-duality isometries identifying `√ℓ (F_β + ℤ (ℓ β))*` with fixed sublattices of vector neighbors.

**Main results**

- In `namespace PaperLib.LinearAlgebra.IntegralLattice`:
- `determinant_scaledDual_mul`, `discriminant_scaledDual_mul`, `isPosDef_scaledDual`, `isModular_iff_nonempty_isometry_scaledDual`, `IsModular.discriminant_sq_eq`, `IsModular.discriminant_eq_pow`, `IsModular.smul`: determinant, discriminant, definiteness, and scaling laws for scaled duals and `ℓ`-modular lattices.
- `isSaturated_fixedSubmodule`, `isSaturated_coinvariantSubmodule`, `discriminant_fixedLattice_eq_discriminant_coinvariantLattice`, `finrank_fixedLattice_add_finrank_coinvariantLattice`, `orbitAvg_map_self`, `orbitAvg_mem_ambientSpan_fixedSubmodule`: primitivity, rank/discriminant duality, and orbit-averaging properties of `fixedLattice` and `coinvariantLattice`.
- `isEven_vectorNeighbor`, `dualSubmodule_kerPairingSubmodule`, `relIndex_kerPairingSubmodule_eq_relIndex_dualCarrier_sup`, `relIndex_kerPairingSubmodule_left`, `relIndex_kerPairingSubmodule_right`, `isNeighbor_vectorNeighbor`, `isUnimodular_vectorNeighbor`: Kneser neighbor evenness, dual-index duality, and unimodularity.
- `zsmul_restrictMap_isometry_mem_carrier_iff`: neighbor order theorem on fixed sublattices under `ℓ`-duality.
- `root_divisibility_eq_two_and_orthogonal_split`: root-divisibility forcing `n = 2` and orthogonal direct-sum splitting along a norm-`2` vector.

**Sources**: [Quebbemann 1995](https://doi.org/10.1006/jnth.1995.1111), *Modular Lattices in Euclidean Spaces*; [Kneser 1957](https://doi.org/10.1007/bf01898782), *Klassenzahlen definiter quadratischer Formen*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Nikulin's Partial Discriminant Gluing: Construction and Invariants

`PaperLib.LinearAlgebra.IntegralLattice.Gluing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Gluing/Basic.lean) · 37 public theorems · 7 definitions · 589 lines

For nondegenerate integral lattices `L₁` and `L₂` and an additive equivalence `γ : H₁ ≃+ H₂` between discriminant subgroups `H₁ ≤ A_{L₁}` and `H₂ ≤ A_{L₂}`, the glue graph subgroup `partialGlueSubgroup L₁ L₂ γ ≤ A_{L₁ ⊥ L₂}` has order `|H₁|` and is isotropic if and only if `γ` reverses the discriminant pairing (`IsBilinearAntiIsometry`) or quadratic form (`IsQuadraticAntiIsometry`).

**Main declarations**

- `IsBilinearAntiIsometry`, `isBilinearAntiIsometry_iff`, `IsBilinearAntiIsometry.symm`, `IsQuadraticAntiIsometry`, `isQuadraticAntiIsometry_iff`, `IsQuadraticAntiIsometry.symm`, `IsQuadraticAntiIsometry.isBilinearAntiIsometry`: anti-isometry predicates, inversion, and polarization.
- `partialGlueSubgroup`, `partialGlueSubgroup_def`, `mem_partialGlueSubgroup_iff`, `partialGlueSubgroupEquiv`, `coe_partialGlueSubgroupEquiv_apply`, `coe_partialGlueSubgroupEquiv_symm_apply`, `natCard_partialGlueSubgroup`, `partialGlueSubgroup_eq_partialGlueSubgroup_iff`, `isIsotropic_partialGlueSubgroup_iff`, `isQuadraticIsotropic_partialGlueSubgroup_iff`: glue graph subgroup, cardinality, uniqueness, and isotropy criteria.
- `partialGlue`, `partialGlue_def`, `partialGlue_carrier`, `partialGlue_form`, `instIsNondegeneratePartialGlue`, `orthogonalSum_carrier_le_partialGlue`, `isEven_partialGlue`, `mem_partialGlue_iff_of_dualCarrier`, `mem_partialGlue_carrier_iff`, `mem_partialGlue_left_iff`, `mem_partialGlue_right_iff`, `partialGlueLeft`, `partialGlueRight`, `coe_partialGlueLeft_apply`, `coe_partialGlueRight_apply`, `integralForm_partialGlueLeft`, `integralForm_partialGlueRight`, `integralForm_partialGlueLeft_partialGlueRight`, `integralForm_partialGlueRight_partialGlueLeft`, `partialGlueLeft_injective`, `partialGlueRight_injective`, `range_partialGlueLeft`, `range_partialGlueRight`, `isTorsionFree_quotient_range_partialGlueLeft`, `isTorsionFree_quotient_range_partialGlueRight`, `relIndex_partialGlue`, `discriminant_partialGlue_mul_natCard_sq`, `signature_partialGlue`: partially glued lattice, primitive coordinate embeddings, and numerical invariants.

**Sources**: [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*


### Nikulin's Partial Discriminant Gluing: Discriminant Modules and Classification

`PaperLib.LinearAlgebra.IntegralLattice.Gluing.Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Gluing/Classification.lean) · 11 public theorems · 4 definitions · 332 lines

Building on `PaperLib.LinearAlgebra.IntegralLattice.Gluing.Basic`, this file identifies the discriminant bilinear and quadratic modules of `partialGlue L₁ L₂ γ hγ` with the orthogonal subquotients `Γ_γ⊥ / Γ_γ`, proves uniqueness (`partialGlue_eq_partialGlue_iff`) and the bijective classification converses (`exists_eq_partialGlue`, `exists_isQuadraticAntiIsometry_eq_partialGlue`) for integral and even primitive-factor overlattices of `L₁ ⊥ L₂`, and constructs a concrete non-unimodular even partial gluing witness of `⟨4⟩` and `⟨-4⟩` along their order-`2` discriminant subgroups.

**Main declarations**

- `partialGlueDiscriminantBilinearIsometry`, `partialGlueDiscriminantQuadraticIsometry`: identification of the discriminant bilinear and quadratic modules of `partialGlue` with `Γ_γ⊥ / Γ_γ`.
- `partialGlue_eq_partialGlue_iff`, `exists_eq_partialGlue`, `exists_isQuadraticAntiIsometry_eq_partialGlue`: uniqueness and bijective classification converses for integral and even primitive-factor gluings.
- `instNeZeroNegFourInt`, `isEven_rankOne_four`, `isEven_rankOne_neg_four`, `rankOneFourOrderTwoEquiv`, `isQuadraticAntiIsometry_rankOneFourOrderTwoEquiv`, `not_isBilinearAntiIsometry_refl_top_rankOne_four`, `not_isQuadraticAntiIsometry_refl_top_rankOne_four`, `rankOneFourOrderTwoPartialGlue`, `isEven_rankOneFourOrderTwoPartialGlue`, `discriminant_rankOneFourOrderTwoPartialGlue`, `not_isUnimodular_rankOneFourOrderTwoPartialGlue`: positive and negative anti-isometry witnesses and non-unimodular even partial gluing of `⟨4⟩` and `⟨-4⟩`.

**Sources**: [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Overlattice Automorphism Stabilizer and Subquotient Descent

`PaperLib.LinearAlgebra.IntegralLattice.Gluing.Stabilizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Gluing/Stabilizer.lean) · 19 public theorems · 6 definitions · 451 lines

Under the order isomorphism between intermediate carriers `L ≤ M ≤ Lᵛ` of an integral lattice `L` and additive subgroups `H = M / L ≤ A_L` of its discriminant group, a self-isometry `g ∈ O(L)` fixes `M` if and only if its induced discriminant automorphism stabilizes `H` in `A_L`.

**Main declarations**

- `intermediateCarrierEquiv_eq_self_iff`, `map_intermediateCarrier_ambientEquiv_eq_self_iff`, `overlatticeStabilizer`, `mem_overlatticeStabilizer_iff`, `intermediateCarrierEquiv_ofDiscriminantSubgroup_eq_self_iff`, `discriminantKernel_le_overlatticeStabilizer`, `overlatticeStabilizer_bot`, `overlatticeStabilizer_top`: stabilizer criterion `g(M) = M ↔ gbar(H) = H`, stabilizer subgroup, and containment of `Õ(L)`.
- `map_discriminantBilinearIsometry_of_mem_overlatticeStabilizer`, `map_discriminantQuadraticIsometry_of_mem_overlatticeStabilizer`, `overlatticeLiftHom`, `overlatticeLiftHom_apply`, `overlatticeLiftHom_symm_apply`, `overlatticeLiftHom_injective`, `discriminantBilinearOrthogonalQuotientIsometryOfSubgroup_overlatticeLiftHom`, `discriminantOrthogonalQuotientIsometryOfSubgroup_overlatticeLiftHom`, `evenOverlatticeLiftHom`, `evenOverlatticeLiftHom_apply`, `evenOverlatticeLiftHom_injective`, `ofIsotropicSubgroupDiscriminantIsometry`, `ofIsotropicSubgroupDiscriminantIsometry_evenOverlatticeLiftHom`: injective homomorphic descent to `O(M_H)` and subquotient intertwining on `H⊥ / H`.
- `a1DiagSubgroup`, `a1LeftSubgroup`, `orthogonalSumComm_mem_overlatticeStabilizer_a1Diag`, `orthogonalSumComm_notMem_overlatticeStabilizer_a1Left`: positive and negative stabilizer witnesses on `⟨2⟩ ⊥ ⟨2⟩`.

**Sources**: [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### The `E₆` Root Lattice as a Partial Discriminant Gluing of `D₅ ⊥ ⟨12⟩`

`PaperLib.LinearAlgebra.IntegralLattice.Gluing.TypeE6` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Gluing/TypeE6.lean) · 40 public theorems · 8 definitions · 874 lines

The root lattice of type `E₆` arises by gluing the rank-five checkerboard lattice `D₅` to the even rank-one lattice `⟨12⟩` along their cyclic order-four discriminant subgroups. Specifically, `A_{D₅} ≃+ ℤ/4ℤ` is generated by the spinor class `s = (1/2, 1/2, 1/2, 1/2, 1/2)` of quadratic value `q_{D₅}(s) = 5/8 mod 1`, while `A_{⟨12⟩} ≃+ ℤ/12ℤ` contains the order-four subgroup generated by `3g = 1/4 + ℤ` of quadratic value `q_{⟨12⟩}(3g) = 9/24 = 3/8 mod 1`. Since `5/8 + 3/8 = 1 ≡ 0 (mod 1)`, sending `s ↦ 3g` defines a quadratic anti-isometry `typeE₆GlueEquiv : A_{D₅} ≃+ ⟨3g⟩ ≤ A_{⟨12⟩}`.

**Main declarations**

- `typeE₆RankOneGlueSubgroup`, `natCard_typeE₆RankOneGlueSubgroup`, `typeE₆GlueEquiv`, `isQuadraticAntiIsometry_typeE₆GlueEquiv`: the order-four glue subgroup of `A_{⟨12⟩}` and the quadratic anti-isometry `A_{D₅} ≃+ ⟨3g⟩`.
- `typeE₆GluedLattice`, `isEven_typeE₆GluedLattice`, `isPosDef_typeE₆GluedLattice`, `finrank_typeE₆GluedLattice`, `discriminant_typeE₆GluedLattice`, `determinant_typeE₆GluedLattice`, `signature_typeE₆GluedLattice`: the glued lattice `D₅ ⊥_γ ⟨12⟩` and its lattice invariants.
- `typeE₆GluedSimpleRoot`, `typeE₆GluedBasis`, `gramMatrix_typeE₆GluedBasis`, `typeE₆GluedIsometry`: Bourbaki simple-root basis inside `D₅ ⊥_γ ⟨12⟩` and explicit isometry to `typeE₆RootLattice`.
- `mem_typeE₆GluedLattice_dualCarrier_iff`, `checkerboard_mk_eq_zero_iff_of_gluing`, `checkerboard_mk_eq_checkerboardVectorClass_iff_of_gluing`, `checkerboard_mk_eq_checkerboardSpinorClass_iff_of_gluing`, `checkerboard_mk_eq_checkerboardCospinorClass_iff_of_gluing`, `zero_one_third_mem_typeE₆GluedLattice_dualCarrier`, `checkerboardVector_one_sixth_mem_typeE₆GluedLattice_dualCarrier`: dual lattice characterization, `ℤ/4ℤ` coset correlation, and minuscule weight representatives.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Hyperbolic Sublattices from Isotropic Pairs and Parity Obstructions

`PaperLib.LinearAlgebra.IntegralLattice.HyperbolicSublattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/HyperbolicSublattice.lean) · 35 public theorems · 4 definitions · 683 lines

Given an integral symmetric lattice `L` in a rational vector space `V` and vectors `l, m : L` satisfying `L.integralNorm l = 0` and `L.integralForm l m = 1`, the span `L.isotropicPairSpan l m = Submodule.span ℤ {l, m}` is free of rank `2` with basis `L.isotropicPairBasis hl hlm`. Its restriction `L.restrict (L.isotropicPairSpan l m)` has Gram determinant `-1`, hence is nondegenerate and unimodular of signature `(1, 0, 1)`, and splits `L` orthogonally as `L = S ⊕ S^⊥` so `L.isotropicPairSpan l m` is saturated in `L`.

**Main declarations**

- `TauCeti.IntegralLattice.isotropicPairSpan`, `TauCeti.IntegralLattice.isotropicPairSpan_def`, `TauCeti.IntegralLattice.linearIndependent_isotropicPair`, `TauCeti.IntegralLattice.isotropicPairBasis`, `TauCeti.IntegralLattice.finrank_isotropicPairSpan_eq_two`: rank-2 freeness and basis of an isotropic pair's span.
- `TauCeti.IntegralLattice.determinant_restrict_isotropicPairSpan`, `TauCeti.IntegralLattice.isNondegenerate_restrict_isotropicPairSpan`, `TauCeti.IntegralLattice.isUnimodular_restrict_isotropicPairSpan`, `TauCeti.IntegralLattice.signature_restrict_isotropicPairSpan`, `TauCeti.IntegralLattice.isCompl_isotropicPairSpan_orthogonal`, `TauCeti.IntegralLattice.isSaturated_isotropicPairSpan`: unimodularity, signature `(1, 0, 1)`, orthogonal splitting, and primitivity.
- `TauCeti.IntegralLattice.integralForm_sub_half_smul_eq_one`, `TauCeti.IntegralLattice.hyperbolicSublatticeIsometry`, `TauCeti.IntegralLattice.isEven_restrict_isotropicPairSpan`: explicit lattice isometry onto `hyperbolicPlane` when `Even (L.integralNorm m)`.
- `TauCeti.IntegralLattice.integralNorm_zsmul_add_zsmul_add`, `TauCeti.IntegralLattice.integralNorm_zsmul_add_zsmul_add_of_isotropic`, `TauCeti.IntegralLattice.integralNorm_zsmul_add`, `TauCeti.IntegralLattice.exists_mem_isotropicPairSpan_integralNorm_eq_of_even`, `TauCeti.IntegralLattice.isEven_of_forall_not_even_integralNorm_zmod_four`, `TauCeti.IntegralLattice.isEven_of_forall_not_even_integralNorm_zmod_eight`, `TauCeti.IntegralLattice.isEven_of_forall_odd_integralNorm_zmod_eight`: quadratic expansion, even-integer representation, and congruence-modulo-8 obstruction.
- `TauCeti.IntegralLattice.isotropicPairSpan_hyperbolicPlaneBasis`, `TauCeti.IntegralLattice.exists_distinct_odd_zmod_eight_hyperbolic_orthogonalSum_unit`: concrete base and sharpness witnesses.

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Korkine–Zolotarev Projection Bases

`PaperLib.LinearAlgebra.IntegralLattice.KorkineZolotarev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/KorkineZolotarev.lean) · 1 public theorems · 0 definitions · 716 lines

Coordinate-free Korkine–Zolotarev complementary basis theorem for a saturated sublattice `Λ₁ ≤ Λ₀` of a discrete Euclidean `ℤ`-lattice `Λ₀ ≤ E`, proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.ZLattice.exists_korkineZolotarev_basis`: if every intermediate discrete sublattice `Λ₁ ≤ K ≤ Λ₀` satisfies `A ^ (finrank ℤ Λ₀ - finrank ℤ K) * sublatticeCovolume Λ₀ ≤ sublatticeCovolume K`, then there exists a complementary family `v : Fin r' → Λ₀` (`r' = finrank ℤ Λ₀ - finrank ℤ Λ₁`) spanning `Λ₀` over `Λ₁` whose orthogonal projections onto `(span ℝ Λ₁)ᗮ` have norm `≤ r' / A`, and such that every intermediate span `N = Λ₁ ⊔ span {v i : i ∈ I}` is saturated in `Λ₀`, has rank `finrank ℤ Λ₁ + I.card`, and satisfies `sublatticeCovolume N ≤ sublatticeCovolume Λ₁ * (r' / A) ^ I.card`.

**Literature-linked results**

- *theorem, close match* — Proves existence of Korkine-Zolotarev complementary bases modulo a saturated sublattice under intermediate covolume lower bounds. (1 declaration; Cassels 1959; Gruber 2007; Yu 2007)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Yu 2007](https://doi.org/10.1515/forum.2007.009), *P-adic logarithmic forms and group varieties III*


### Frame Shapes, Leech Lattice Deep Holes, and Monomial Automorphisms

`PaperLib.LinearAlgebra.IntegralLattice.LeechDeepHole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/LeechDeepHole.lean) · 35 public theorems · 16 definitions · 840 lines

This module develops (under standard Lean axioms) foundational components for the geometry and automorphism theory of the Leech lattice `TauCeti.leechLattice`:

1. **Frame shapes and twisted conformal weights**: `PaperLib.LinearAlgebra.IntegralLattice.FrameShape` models formal cycle products `∏ k^{a_k}` as finitely supported integer-valued maps on positive integers, equipped with degree `∑ k a_k`, fixed-point rank `∑ a_k`, order `lcm {k}`, inverse sum `∑ a_k / k`, and twisted vacuum conformal weight `(1 / 24) ∑ a_k (k^2 - 1) / k`. We prove the degree-24 identity `φ(s) = 1 - (1 / 24) ∑ a_k / k` and the cyclic eigenvalue summation identity `(1 / (4 k^2)) ∑_{j=0}^{k-1} j (k - j) = (k^2 - 1) / (24 k)`.
2. **Lorentzian Leech roots and deep holes**: A rational vector `v : Fin 24 → ℚ` is a *deep hole* (`PaperLib.LinearAlgebra.IntegralLattice.IsLeechDeepHole v`) if every lattice point `x ∈ Λ` satisfies `⟨x - v, x - v⟩ ≥ 2`. We establish invariance under the affine isometry group `Λ ⋊ O(Λ)` via `PaperLib.LinearAlgebra.IntegralLattice.AreEquivalentLeechDeepHoles`, embed `Λ` into the Lorentzian space `Λ ⊕ Π_{1,1}` via Leech roots `λ^* = (λ, 1, ⟨λ, λ⟩ / 2 - 1)` and isotropic lifts `β̂ = (β, 1, ⟨β, β⟩ / 2)`, and prove Conway's convex-combination criterion (`PaperLib.LinearAlgebra.IntegralLattice.isLeechDeepHole_of_convexCombination`): if `β` lies in the convex hull of lattice points at squared distance `2` from `β`, then `β` is a deep hole.
3. **Monomial isometries `2^{12} : M_{24} ≤ O(Λ)`**: Sign flips along codewords of the extended binary Golay code `TauCeti.BinaryGolay.code` and coordinate permutations preserving the Golay code define explicit lattice isometries `PaperLib.LinearAlgebra.IntegralLattice.golaySignFlipIsometry` and `PaperLib.LinearAlgebra.IntegralLattice.golayPermIsometry` of `TauCeti.leechLattice`.
4. **Concrete deep-hole witnesses**: The vector `2 e_0` (`Pi.single 0 2`) has norm `2` and is a deep hole of `TauCeti.leechLattice`, while `0` is not.

**Main definitions**

- `PaperLib.LinearAlgebra.IntegralLattice.FrameShape`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.ofList`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.degree`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.fixedRank`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.order`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.twistedWeight`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.invSum`.
- `PaperLib.LinearAlgebra.IntegralLattice.IsLeechDeepHole`, `PaperLib.LinearAlgebra.IntegralLattice.AreEquivalentLeechDeepHoles`, `PaperLib.LinearAlgebra.IntegralLattice.lorentzianLeechForm`, `PaperLib.LinearAlgebra.IntegralLattice.leechRoot`, `PaperLib.LinearAlgebra.IntegralLattice.leechIsotropicLift`.
- `PaperLib.LinearAlgebra.IntegralLattice.golaySignFlipMap`, `PaperLib.LinearAlgebra.IntegralLattice.golaySignFlipIsometry`, `PaperLib.LinearAlgebra.IntegralLattice.golayPermMap`, `PaperLib.LinearAlgebra.IntegralLattice.golayPermIsometry`.

**Main results**

- `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.twistedWeight_eq_div_sub`, `PaperLib.LinearAlgebra.IntegralLattice.FrameShape.twistedWeight_eq_one_sub_of_degree_eq_24`, `PaperLib.LinearAlgebra.IntegralLattice.cycle_eigenvalue_weight_sum`.
- `PaperLib.LinearAlgebra.IntegralLattice.IsLeechDeepHole.map_isometry`, `PaperLib.LinearAlgebra.IntegralLattice.IsLeechDeepHole.add_mem_leechLattice`, `PaperLib.LinearAlgebra.IntegralLattice.equivalence_areEquivalentLeechDeepHoles`, `PaperLib.LinearAlgebra.IntegralLattice.AreEquivalentLeechDeepHoles.isLeechDeepHole_iff`.
- `PaperLib.LinearAlgebra.IntegralLattice.lorentzianLeechForm_leechRoot_self`, `PaperLib.LinearAlgebra.IntegralLattice.lorentzianLeechForm_leechIsotropicLift_self`, `PaperLib.LinearAlgebra.IntegralLattice.leechLattice_form_sub_eq_lorentzian`, `PaperLib.LinearAlgebra.IntegralLattice.lorentzianLeechForm_leechRoot_le_zero`, `PaperLib.LinearAlgebra.IntegralLattice.isLeechDeepHole_of_convexCombination`, `PaperLib.LinearAlgebra.IntegralLattice.isLeechDeepHole_of_shifted_convexCombination`.
- `PaperLib.LinearAlgebra.IntegralLattice.golaySignFlipIsometry_apply`, `PaperLib.LinearAlgebra.IntegralLattice.golaySignFlipIsometry_sq`, `PaperLib.LinearAlgebra.IntegralLattice.golayPermIsometry_apply`.
- `PaperLib.LinearAlgebra.IntegralLattice.leechLattice_form_piSingle_zero_two`, `PaperLib.LinearAlgebra.IntegralLattice.piSingle_zero_two_isLeechDeepHole`, `PaperLib.LinearAlgebra.IntegralLattice.not_isLeechDeepHole_zero`.

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Kondo 1985](https://doi.org/10.2969/jmsj/03720337), *The automorphism group of Leech lattice and elliptic modular functions*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Complexification, Minimal Defining Sublattices, and Binary Hyperbolic Embeddings

`PaperLib.LinearAlgebra.IntegralLattice.MinimalSublattice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/MinimalSublattice.lean) · 95 public theorems · 17 definitions · 1,165 lines

Realification `ℝ ⊗[ℚ] V` and complexification `ℂ ⊗[ℚ] V` of an integral symmetric lattice `L : IntegralLattice V`, extended bilinear forms `realForm L` and `complexForm L`, complex conjugation `ratComplexConj V`, real and imaginary part maps `ratRealPart V` and `ratImagPart V`, integral orthogonal complement `complexOrthogonal L ψ`, minimal primitive defining sublattice `minimalSublattice L ψ`, Hodge `2`-plane rank and signature bounds, rank-`2` rationality criterion, constructive primitive isometric embedding `evenBinaryToHyperbolicTwo`, and concrete `[Nontrivial]` witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `TauCeti.IntegralLattice.realEmbed`, `TauCeti.IntegralLattice.complexEmbed`, `TauCeti.IntegralLattice.realToComplex`: canonical embeddings `V →ₗ[ℚ] ℝ ⊗[ℚ] V`, `V →ₗ[ℚ] ℂ ⊗[ℚ] V`, and `ℝ ⊗[ℚ] V →ₗ[ℝ] ℂ ⊗[ℚ] V`.
- `TauCeti.IntegralLattice.ratComplexConj`, `TauCeti.IntegralLattice.ratTensorRealLinear`, `TauCeti.IntegralLattice.ratRealPart`, `TauCeti.IntegralLattice.ratImagPart`: complex conjugation and real/imaginary part projections on `ℂ ⊗[ℚ] V`.
- `TauCeti.IntegralLattice.latticeToReal`, `TauCeti.IntegralLattice.latticeToComplex`, `TauCeti.IntegralLattice.realForm`, `TauCeti.IntegralLattice.complexForm`: lattice embeddings and scalar-extended bilinear forms on `ℝ ⊗[ℚ] V` and `ℂ ⊗[ℚ] V`.
- `TauCeti.IntegralLattice.realSpan`, `TauCeti.IntegralLattice.complexOrthogonal`, `TauCeti.IntegralLattice.complexSpan`, `TauCeti.IntegralLattice.minimalSublattice`: real/complex spans, complex orthogonal sublattice `ψ⊥ ∩ L`, and minimal primitive defining sublattice `T_L(ψ) = (ψ⊥_L)⊥`.
- `TauCeti.IntegralLattice.evenBinaryToHyperbolicTwo`: constructive primitive isometric embedding of `evenBinaryLattice a b c` into `AlgebraicGeometry.hyperbolicPlaneTwo`.

**Main results**

- `TauCeti.IntegralLattice.complexForm_self_eq`, `TauCeti.IntegralLattice.complexForm_self_ratComplexConj_eq`, `TauCeti.IntegralLattice.linearIndependent_ratRealPart_ratImagPart`, `TauCeti.IntegralLattice.finrank_span_ratRealPart_ratImagPart`, `TauCeti.IntegralLattice.posDef_realForm_restrict_span_ratRealPart_ratImagPart`: real/imaginary form expansions and positive-definite Hodge `2`-plane under `(ψ, ψ) = 0`, `Re ⟨ψ, conj ψ⟩ > 0`.
- `TauCeti.IntegralLattice.isSaturated_complexOrthogonal`, `TauCeti.IntegralLattice.isSaturated_minimalSublattice`, `TauCeti.IntegralLattice.mem_complexSpan_iff_orthogonal`, `TauCeti.IntegralLattice.mem_complexSpan_iff_minimalSublattice_le`, `TauCeti.IntegralLattice.two_le_finrank_minimalSublattice`, `TauCeti.IntegralLattice.sigPos_restrict_complexOrthogonal_add_two_le`, `TauCeti.IntegralLattice.finrank_minimalSublattice_eq_two_iff_exists_realSpan`, `TauCeti.IntegralLattice.finrank_minimalSublattice_eq_two_iff_span_eq_realSpan`: primitivity, universal defining property, rank/signature bounds, and rank-`2` rationality criterion.
- `TauCeti.IntegralLattice.evenBinaryToHyperbolicTwo_injective`, `TauCeti.IntegralLattice.integralForm_evenBinaryToHyperbolicTwo`, `TauCeti.IntegralLattice.integralNorm_evenBinaryToHyperbolicTwo`, `TauCeti.IntegralLattice.isSaturated_range_evenBinaryToHyperbolicTwo`: injectivity, isometry, and primitivity of `evenBinaryToHyperbolicTwo a b c`.

**Sources**: [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Peters & Steenbrink 2008](https://doi.org/10.1007/978-3-540-77017-6), *Mixed Hodge Structures*; [Voisin 2002](https://doi.org/10.1017/cbo9780511615344), *Hodge Theory and Complex Algebraic Geometry I*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*


### Rank-24 Equal-Coxeter Root Systems, Self-Orthogonal Glue Codes, and Overlattice Uniqueness

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.CoxeterGlueClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/CoxeterGlueClassification.lean) · 27 public theorems · 6 definitions · 826 lines

This module unifies the classification of the `23` nonempty simply-laced ADE root systems of rank `24` with uniform Coxeter number, the intrinsic Nikulin correspondence between root-preserving even unimodular overlattices of an even integral lattice `R` and self-orthogonal root-free glue codes in the discriminant quadratic module `R* / R`, and the unconditional uniqueness up to isometry of the even unimodular overlattice for each of the `23` rootful Niemeier configurations.

**Main definitions**

- `PaperLib.NiemeierClassification.IsRank24EqualCoxeter`: predicate characterizing finite multisets of valid simply-laced Dynkin components of total rank `24` with uniform Coxeter number.
- `PaperLib.NiemeierClassification.rank24EqualCoxeterEquiv`: canonical bijection between `TauCeti.RootfulNiemeierType` and the `23` rank-`24` equal-Coxeter ADE multisets.
- `PaperLib.NiemeierClassification.niemeierCoxeterSpectrum`: the `18`-element spectrum of Coxeter numbers realized by the `23` rootful Niemeier root systems.
- `PaperLib.NiemeierClassification.IsRootFreeGlueCode`: predicate for a Lagrangian (self-orthogonal, quadratically isotropic) glue code `C ≤ R* / R` containing no nonzero coset represented by a vector of norm `2` (equivalently, every nonzero coset has minimum norm `≥ 4`).
- `PaperLib.NiemeierClassification.IsRootPreservingEvenUnimodularOverlattice`: predicate for an even unimodular overlattice `M ≥ R` having the same bilinear form and no additional norm-`2` vectors outside `R`.
- `PaperLib.NiemeierClassification.evenUnimodularOverlatticeEquivRootFreeGlueCode`: Nikulin bijection between root-preserving even unimodular overlattices of a positive-definite even lattice `R` and root-free Lagrangian glue codes in `R* / R`.

**Main results**

- `PaperLib.NiemeierClassification.isRank24EqualCoxeter_iff_exists_rootfulNiemeierType` and `PaperLib.NiemeierClassification.natCard_rank24EqualCoxeter`: exact bijective classification and count (`23`) of rank-`24` equal-Coxeter ADE root systems.
- `PaperLib.NiemeierClassification.isRootFreeGlueCode_iff_no_norm_two`: equivalence between minimum norm `≥ 4` and absence of norm-`2` vectors on nonzero glue cosets for positive-definite even lattices.
- `PaperLib.NiemeierClassification.isRootFreeGlueCode_rootLattice_iff_glueModule`: equivalence between intrinsic root-free Lagrangian glue codes in `R_r* / R_r` and root-free Lagrangian subgroups of `r.glueModule`.
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice` and `PaperLib.NiemeierClassification.nonempty_isometry_ofIsotropicSubgroup_rootLattice`: unified glue-code uniqueness up to isometry across all `23` rootful Niemeier types.
- `PaperLib.NiemeierClassification.nonempty_isometry_of_rootSublattice_isometry` and `PaperLib.NiemeierClassification.nonempty_isometry_of_same_rootfulNiemeierType`: uniqueness up to isometry of the even unimodular overlattice for each of the `23` configurations in an arbitrary rational vector space.
- `PaperLib.NiemeierClassification.existsUnique_rootfulNiemeierType_isometry`: complete classification of rootful rank-`24` positive-definite even unimodular lattices under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Complete classification of the 23 rank-24 equal-Coxeter ADE root systems, Nikulin correspondence between root-preserving even unimodular overlattices and self-orthogonal root-free glue codes in R*/R, and unconditional uniqueness of the even unimodular overlattice for each of the 23 rootful Niemeier configurations. (9 declarations; Niemeier 1973; Venkov 1980; Conway & Sloane 1982; Conway & Sloane 1999)

**Sources**: [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Conway & Sloane 1982](https://doi.org/10.1016/0022-314x(82)90084-1), *On the enumeration of lattices of determinant one*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Glue-Code Uniqueness for `A₅⁴ D₄`, `A₃⁸`, and All Five Medium-Large Niemeier Types

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.GlueUniquenessComposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/GlueUniquenessComposite.lean) · 3 public theorems · 7 definitions · 1,223 lines

This module proves unconditionally, under standard Lean axioms, that for the two composite-modulus medium-large rootful Niemeier root systems `A₅⁴ D₄` and `A₃⁸` (`TauCeti.RootfulNiemeierType.a5FourthD4` and `.a3Eighth`), every Lagrangian root-free glue subgroup `H` of `r.glueModule` produces a glued lattice isometric to `r.lattice`, and combines these with `GlueUniquenessMedium` into a single theorem covering all five medium-large types `A₇² D₅²`, `A₆⁴`, `A₅⁴ D₄`, `A₄⁶`, and `A₃⁸`.

**Main results**

- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a5FourthD4`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a3Eighth`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_of_isMedium`

**Sources**: [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Conway & Sloane 1982](https://doi.org/10.1016/0022-314x(82)90084-1), *On the enumeration of lattices of determinant one*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Uniqueness of Glue Codes for the Three Code-Based Rootful Niemeier Types

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.GlueUniquenessGolay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/GlueUniquenessGolay.lean) · 4 public theorems · 3 definitions · 798 lines

This module proves, under standard Lean axioms, that for each of the three code-based rootful Niemeier root systems — $D_4^6$ (Hexacode), $A_2^{12}$ (extended ternary Golay code), and $A_1^{24}$ (extended binary Golay code) — every root-free Lagrangian glue subgroup `H` produces a glued lattice isometric to the canonical Niemeier lattice:

- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_d4Sixth`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a2Twelfth`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a1TwentyFourth`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_of_isGolay`

**Public declarations** (extracted from source; the module docstring lists none)

`nonempty_isometry_gluedLattice_d4Sixth`, `nonempty_isometry_gluedLattice_a2Twelfth`, `nonempty_isometry_gluedLattice_a1TwentyFourth`, `nonempty_isometry_gluedLattice_of_isGolay`

**Sources**: [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Conway & Sloane 1982](https://doi.org/10.1016/0022-314x(82)90084-1), *On the enumeration of lattices of determinant one*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*


### Glue-Code Uniqueness for `A₆⁴`, `A₄⁶`, and `A₇² D₅²`

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.GlueUniquenessMedium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/GlueUniquenessMedium.lean) · 12 public theorems · 10 definitions · 1,292 lines

This module provides shared systematic-basis, signed-permutation, and `D₄` triality-reflection machinery for rootful Niemeier glue modules, and proves unconditionally under standard Lean axioms that for the three medium-large rootful Niemeier root systems `A₆⁴`, `A₄⁶`, and `A₇² D₅²` (`TauCeti.RootfulNiemeierType.a6Fourth`, `.a4Sixth`, and `.a7SquaredD5Squared`), every Lagrangian root-free glue subgroup `H` of `r.glueModule` produces a glued lattice isometric to `r.lattice`.

**Main results**

- `PaperLib.NiemeierClassification.systematic_basis_zmod`
- `PaperLib.NiemeierClassification.exists_typeD4_isometry_of_distinct`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a6Fourth`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a4Sixth`
- `PaperLib.NiemeierClassification.nonempty_isometry_gluedLattice_a7SquaredD5Squared`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Conway & Sloane 1982](https://doi.org/10.1016/0022-314x(82)90084-1), *On the enumeration of lattices of determinant one*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Uniqueness of Root-Free Lagrangian Glue Codes for the 15 Smaller Niemeier Types

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.GlueUniquenessSmall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/GlueUniquenessSmall.lean) · 15 public theorems · 22 definitions · 1,456 lines

For each of the 15 smaller rootful Niemeier types (`E₈³`, `D₂₄`, `D₁₆ E₈`, `A₂₄`, `D₁₂²`, `A₁₇ E₇`, `D₁₀ E₇²`, `A₁₅ D₉`, `D₈³`, `A₁₂²`, `A₁₁ D₇ E₆`, `E₆⁴`, `A₉² D₆`, `D₆⁴`, `A₈³`), every Lagrangian root-free glue subgroup `H ≤ r.glueModule` produces a glued lattice isometric to `r.lattice`. We also export a reusable automorphism toolkit for even type-`D` outer automorphisms, componentwise sign changes, and component-preserving permutations. All proofs use only standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`checkerboardLastNeg`, `checkerboardLastNeg_apply`, `discriminantGroupEquiv_checkerboardLastNeg_vectorClass`, `discriminantGroupEquiv_checkerboardLastNeg_spinorClass`, `discriminantGroupEquiv_checkerboardLastNeg_cospinorClass`, `typeDOuterAut`, `typeDOuterAut_apply`, `typeDSpinorSwap`, `typeDSpinorSwap_ofEq`, `typeDSpinorSwap_apply_apply`, `typeDSpinorSwap_symm`, `typeDSpinorSwap_glueLabelEquiv`, `typeDOuterAut_discriminant`, `typeDOuterAutBool`, `typeDSpinorSwapBool`, `typeDOuterAutBool_discriminant`, `unitsSMul_discriminant_glueAlphabet`, `gluedLatticeIsometryOfComponentAutsPerm`, `nonempty_isometry_gluedLattice_of_le_map`, `nonempty_isometry_gluedLattice_of_map_le`, `nonempty_isometry_gluedLattice_of_isSmall`

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Conway & Sloane 1982](https://doi.org/10.1016/0022-314x(82)90084-1), *On the enumeration of lattices of determinant one*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Uniqueness of the Hexacode and the Extended Binary and Ternary Golay Codes

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.GolayUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/GolayUniqueness.lean) · 5 public theorems · 12 definitions · 1,488 lines

This module proves, under standard Lean axioms, the uniqueness up to equivalence of the three exceptional codes used in Niemeier's classification of even unimodular rank-24 lattices and Conway's characterization of the Leech lattice:

- `PaperLib.CodingTheory.exists_equiv_hexacode_of_card_64_minDist_four`: additive Hexacode uniqueness over any field `F` of order `4`;
- `PaperLib.CodingTheory.exists_perm_eq_binaryGolay_of_doublyEven_minDist_eight` and `PaperLib.CodingTheory.isPermutationEquivalent_binaryGolay_of_doublyEven_minDist_eight`: extended binary Golay `[24, 12, 8]` uniqueness via the Curtis–Conway MOG;
- `PaperLib.CodingTheory.exists_perm_aut_binaryGolay_apply`: transitivity of `Aut(BinaryGolay.code)` on `Fin 24`;
- `PaperLib.CodingTheory.exists_signedPerm_eq_ternaryGolay_of_selfOrthogonal_minDist_six`: extended ternary Golay `[12, 6, 6]` uniqueness via Pless's systematic-form proof.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_equiv_hexacode_of_card_64_minDist_four`, `exists_perm_eq_binaryGolay_of_doublyEven_minDist_eight`, `isPermutationEquivalent_binaryGolay_of_doublyEven_minDist_eight`, `exists_perm_aut_binaryGolay_apply`, `exists_signedPerm_eq_ternaryGolay_of_selfOrthogonal_minDist_six`

**Sources**: [Pless 1968](https://doi.org/10.1016/s0021-9800(68)80067-5), *On the uniqueness of the Golay codes*; [MacWilliams & Sloane 1977](https://doi.org/10.1016/s0924-6509(08)x7030-8), *The Theory of Error-Correcting Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Conway's uniqueness theorem for the Leech lattice

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.LeechUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/LeechUniqueness.lean) · 1 public theorems · 3 definitions · 1,330 lines

This module proves Conway's 1969 characterization of the Leech lattice under standard Lean axioms: every positive-definite, even, unimodular integral lattice of rank `24` with no vectors of norm `2` is isometric to `TauCeti.leechLattice`.

**Main results**

- `PaperLib.IntegralLattice.nonempty_isometry_leechLattice_of_rootless`: every positive-definite even unimodular integral lattice of rank `24` with `L.vectorsOfNorm 2 = ∅` is isometric to `TauCeti.leechLattice`.

**Sources**: [Conway 1969](https://doi.org/10.1007/bf01389796), *A characterisation of Leech's lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Root-Sublattice Classification of Rank-24 Even Unimodular Lattices

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.RootSystemClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/RootSystemClassification.lean) · 3 public theorems · 5 definitions · 1,318 lines

This module establishes the three algebraic and geometric pillars of Venkov's classification of rootful rank-24 positive-definite even unimodular lattices (Niemeier lattices):

1. **Equal-Coxeter Diophantine classification** (`PaperLib.NiemeierClassification`): every list of valid simply-laced ADE components of total rank `24` whose components share a common Coxeter number `h` (in the sense `numRoots = rank * h`) agrees as a multiset with the component list of one of the `23` `TauCeti.RootfulNiemeierType`s.
2. **ADE orthogonal decomposition** (`PaperLib.IntegralLattice.exists_ade_rootLattice_isometry`): every positive-definite even integral lattice generated over `ℤ` by its norm-`2` vectors is isometric to a finite orthogonal sum `IntegralLattice.pi` of valid simply-laced ADE root lattices `t.rootLattice ht`.
3. **Niemeier root-system and glue-subgroup extraction** (`PaperLib.IntegralLattice.exists_gluedLattice_isometry_of_venkov`): for any rank-`24` positive-definite even unimodular lattice `L` with nonempty root set satisfying Venkov's `2`-design identity, `L` is isometric to `DynkinType.gluedLattice` for one of the `23` `TauCeti.RootfulNiemeierType`s `r` and a Lagrangian glue subgroup `H ≤ r.glueModule` whose nonzero words all have coset minimum norm at least `4`.

**Main results**

- `PaperLib.NiemeierClassification.exists_rootfulNiemeierType_of_equal_coxeter`: the equal-Coxeter rank-`24` Diophantine classification into the `23` `TauCeti.RootfulNiemeierType`s.
- `PaperLib.IntegralLattice.exists_ade_rootLattice_isometry`: ADE orthogonal decomposition of any positive-definite even integral root lattice.
- `PaperLib.IntegralLattice.exists_gluedLattice_isometry_of_venkov`: extraction of a `TauCeti.RootfulNiemeierType` and a root-free Lagrangian glue subgroup realizing any rootful rank-`24` even unimodular lattice satisfying Venkov's identity as a glued ADE lattice.

**Sources**: [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Venkov's 2-design identity and rank-24 rootless shell counts

`PaperLib.LinearAlgebra.IntegralLattice.Niemeier.VenkovDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Niemeier/VenkovDesign.lean) · 8 public theorems · 3 definitions · 1,169 lines

For an even unimodular lattice `L` of rank `24` in a real inner product space `E`, every shell `L_{2m} = {x ∈ L | ‖x‖² = 2m}` forms a spherical `2`-design: for every `y ∈ E`, `∑_{x ∈ L_{2m}} ⟪x, y⟫² = (m / 12) ‖y‖² r_L(2m)`.

**Main results**

- `PaperLib.ZLattice.IsEven.sum_inner_sq_shell_eq_of_finrank_eq_twenty_four`: Venkov's `2`-design identity on every shell `L_{2m}` of a rank-`24` even unimodular `ZLattice`.
- `PaperLib.ZLattice.IsEven.representationNumber_six_of_rootless` and `PaperLib.ZLattice.IsEven.representationNumber_eight_of_rootless`: explicit shell counts `r_L(6)` and `r_L(8)` for a rootless rank-`24` even unimodular `ZLattice`.
- `PaperLib.IntegralLattice.sum_form_sq_vectorsOfNorm_two_mul_eq` and `PaperLib.IntegralLattice.sum_form_sq_vectorsOfNorm_two_eq`: Venkov's `2`-design identity on `TauCeti.IntegralLattice`.
- `PaperLib.IntegralLattice.representationNumber_four_of_rootless_rank24`, `PaperLib.IntegralLattice.representationNumber_six_of_rootless_rank24`, and `PaperLib.IntegralLattice.representationNumber_eight_of_rootless_rank24`: explicit shell counts for rootless rank-`24` even unimodular integral lattices.

**Sources**: [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*


### Orthogonal Extensions and Unimodular Algebraic-Lattice Index Formula

`PaperLib.LinearAlgebra.IntegralLattice.OrthogonalExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/OrthogonalExtension.lean) · 26 public theorems · 12 definitions · 1,259 lines

For a nondegenerate integral lattice `M` and a nondegenerate sublattice `S ≤ M` with orthogonal complement `T := M.integralForm.orthogonal S`, every discriminant-kernel isometry `g ∈ Isometry.discriminantKernel (M.restrict T)` lifts uniquely to a self-isometry of `M` fixing `S` pointwise and acting as `g` on `T`, yielding the injective group homomorphism `PaperLib.IntegralLattice.unimodularOrthogonalLiftHom`.

**Main definitions**

- `PaperLib.IntegralLattice.unimodularOrthogonalLiftHom`: injective extension homomorphism `Õ(M|_T) →* O(M)` fixing `S` pointwise and acting as `g` on `T`.
- `PaperLib.IntegralLattice.embedRestrictSubmodule`: embedded sublattice `Q_M ≤ M` of a submodule `Q ≤ M.restrict N`.
- `PaperLib.IntegralLattice.restrictEmbedRestrictSubmoduleIsometry`: canonical isometry `Isometry ((M.restrict N).restrict Q) (M.restrict (embedRestrictSubmodule M N Q))`.
- `PaperLib.IntegralLattice.restrictOrthogonalIsometryOfNatCardEqOne`: isometric splitting `M|_A ≃ rankOne (M.integralNorm h) ⊥ ((M.restrict L₀).restrict K)` when `[A : H_K] = 1`.

**Main results**

- `PaperLib.IntegralLattice.unimodularOrthogonalLiftHom_apply_of_mem_left`, `PaperLib.IntegralLattice.unimodularOrthogonalLiftHom_apply_of_mem_right`, `PaperLib.IntegralLattice.unimodularOrthogonalLiftHom_injective`, `PaperLib.IntegralLattice.eq_unimodularOrthogonalLiftHom_of_apply`: action, injectivity, and uniqueness of discriminant-kernel orthogonal extensions.
- `PaperLib.IntegralLattice.mem_embedRestrictSubmodule_iff`, `PaperLib.IntegralLattice.coe_mem_embedRestrictSubmodule_iff`, `PaperLib.IntegralLattice.embedRestrictSubmodule_le`, `PaperLib.IntegralLattice.embedRestrictSubmodule_bot`, `PaperLib.IntegralLattice.embedRestrictSubmodule_top`, `PaperLib.IntegralLattice.embedRestrictSubmodule_mono`, `PaperLib.IntegralLattice.embedRestrictSubmodule_inf`, `PaperLib.IntegralLattice.embedRestrictSubmodule_sup`, `PaperLib.IntegralLattice.embedRestrictSubmodule_injective`, `PaperLib.IntegralLattice.embedRestrictSubmodule_orthogonal`, `PaperLib.IntegralLattice.isSaturated_embedRestrictSubmodule`, `PaperLib.IntegralLattice.restrictMap_restrictEmbedRestrictSubmoduleIsometry`: membership, order, lattice, primitivity, and orthogonal API for `embedRestrictSubmodule`.
- `PaperLib.IntegralLattice.orthogonal_map_eq_saturation_span_sup`, `PaperLib.IntegralLattice.natCard_quotient_span_sup_dvd_natAbs_integralNorm`, `PaperLib.IntegralLattice.natCard_quotient_span_sup_sq_mul_discriminant`, `PaperLib.IntegralLattice.natCard_quotient_span_sup_eq_one_or_natAbs`, `PaperLib.IntegralLattice.orthogonal_map_eq_span_sup_of_natCard_eq_one`: saturation identity, index divisibility, unimodular algebraic-lattice index formula, prime dichotomy, and splitting criterion.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Primitive Sublattices, Orthogonal Complements, and Unimodular Complement Duality

`PaperLib.LinearAlgebra.IntegralLattice.Primitive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Primitive.lean) · 54 public theorems · 6 definitions · 932 lines

For an integral symmetric lattice `L` in a rational vector space `V` and a `ℤ`-submodule `S ≤ L`, primitivity of `S` in `L` is modeled directly by `S.IsSaturated`. Writing `L.ambientSpan S ≤ V` for the ambient `ℚ`-subspace spanned by `S`, this file identifies `S.saturation` with `L ∩ L.ambientSpan S`, proves the four-way `List.TFAE` characterization of primitivity, and shows unconditionally that every orthogonal complement `L.integralForm.orthogonal S` is primitive and invariant under replacing `S` by `S.saturation`.

**Main declarations**

- `TauCeti.IntegralLattice.ambientSpan`, `TauCeti.IntegralLattice.ambientSpan_def`, `TauCeti.IntegralLattice.range_restrictMap_eq_ambientSpan`, `TauCeti.IntegralLattice.finrank_ambientSpan_eq_finrank`: ambient `ℚ`-span of `S ≤ L` and rank.
- `TauCeti.IntegralLattice.mem_saturation_iff_mem_ambientSpan`, `TauCeti.IntegralLattice.saturation_eq_comap_ambientSpan`, `TauCeti.IntegralLattice.ambientSpan_saturation`, `TauCeti.IntegralLattice.finrank_saturation`, `TauCeti.IntegralLattice.instFiniteQuotientSaturation`, `TauCeti.IntegralLattice.isSaturated_tfae`, `TauCeti.IntegralLattice.isSaturated_orthogonal`, `TauCeti.IntegralLattice.orthogonal_saturation`: rational-intersection saturation, four-way primitivity `TFAE`, and orthogonal primitivity.
- `TauCeti.IntegralLattice.mem_orthogonal_iff_mem_form_orthogonal`, `TauCeti.IntegralLattice.ambientSpan_orthogonal_eq_form_orthogonal`, `TauCeti.IntegralLattice.finrank_add_finrank_orthogonal`, `TauCeti.IntegralLattice.orthogonal_orthogonal_eq_saturation`, `TauCeti.IntegralLattice.orthogonal_orthogonal_eq_self_iff`, `TauCeti.IntegralLattice.instIsNondegenerateRestrictOrthogonal`, `TauCeti.IntegralLattice.disjoint_orthogonal_of_restrict_nondegenerate`, `TauCeti.IntegralLattice.inf_orthogonal_eq_bot_of_restrict_nondegenerate`, `TauCeti.IntegralLattice.instIsLatticeMapSupOrthogonal`, `TauCeti.IntegralLattice.restrictOrthogonalSumIsometry`, `TauCeti.IntegralLattice.sigPos_eq_add_orthogonal`, `TauCeti.IntegralLattice.sigNull_eq_add_orthogonal`, `TauCeti.IntegralLattice.sigNeg_eq_add_orthogonal`, `TauCeti.IntegralLattice.signature_eq_orthogonal`: double-orthogonal saturation, nondegenerate orthogonal decomposition, and signature additivity.
- `TauCeti.IntegralLattice.unimodularComplementOverlattice`, `TauCeti.IntegralLattice.unimodularComplementBilinearIsometry`, `TauCeti.IntegralLattice.unimodularComplementBilinearIsometry_mk_eq_mk_iff`, `TauCeti.IntegralLattice.discriminant_restrict_eq_discriminant_orthogonal`, `TauCeti.IntegralLattice.natCard_quotient_sup_orthogonal_eq_discriminant`, `TauCeti.IntegralLattice.unimodularComplementQuadraticIsometry`, `TauCeti.IntegralLattice.unimodularComplementQuadraticIsometry_mk_eq_mk_iff`: Nikulin's unimodular complement discriminant anti-isometries and index formulas.
- `TauCeti.IntegralLattice.nontrivial_unitLattice_fin_two`, `TauCeti.IntegralLattice.isSaturated_span_unitLatticeBasis_zero`, `TauCeti.IntegralLattice.not_isSaturated_span_two_smul_unitLatticeBasis_zero`: `[Nontrivial]` positive and negative primitivity witnesses on `unitLattice (Fin 2)`.

**Sources**: [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Classification of Rank-24 Even Unimodular Lattices, Leech Deep Holes, and Conway Classes

`PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Rank24Classification.lean) · 40 public theorems · 6 definitions · 724 lines

Flags: **1 megatheorem** (stated, not proved) · 8 results depend on megatheorems

This module develops (under standard Lean axioms) definitions, witnesses, the full unconditional proofs of Niemeier's classification of rank-24 even unimodular lattices and the Conway–Parker–Sloane classification of deep holes of the Leech lattice, and the canonical missing-pillar `megatheorem` specification for Conway classes of fixed-point rank `≥ 4` around `TauCeti.leechLattice` and the 24 Niemeier lattices (all declarations live in `PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification`):

1. **Niemeier lattices (`PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification.IsNiemeierLattice`)**: positive definite, even, unimodular integral lattices of rank `24`, with isometry invariance, (under standard Lean axioms) membership for `TauCeti.leechLattice` and all `23` `TauCeti.RootfulNiemeierType` lattices, pairwise separation between `leechLattice` and rootful Niemeier lattices, sharpness under standard Lean axioms counterexamples (`unitLattice (Fin 24)` dropping evenness; `(2 : ℤ) • leechLattice` dropping unimodularity), and the unconditional proof under standard Lean axioms of **Niemeier's classification theorem** (`PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification.niemeier_classification_rank24` and `Rank24Classification.niemeier_classification_rank24_niemeierType`), assembling Venkov's 2-design identity, ADE root-system classification, Conway's Leech-lattice uniqueness, and glue-code uniqueness across all `23` rootful types.
2. **Conway–Parker–Sloane classification of deep holes of the Leech lattice (`Rank24Classification.conway_parker_sloane_leech_deepHoles`)**: proved unconditionally under standard Lean axioms by assembling the covering-radius bound `ρ(Λ) = √2` (via Golay covering and induced affine Coxeter–Dynkin diagrams), Borcherds–Conway–Parker–Sloane Weyl alcove rigidity for Kneser vector neighbors `Λ^{[w]}`, and explicit certified deep-hole witnesses for all `23` rootful Niemeier types.
3. **Conway frame shapes of fixed-point rank `≥ 4` (`PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification.MatchesLeechIsometry`, `PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification.IsLeechRankGe4`, `PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification.IsLeechP0`)**: all `42` frame shapes of `Co₀ = O(Λ)` (`1A` plus the `41` nontrivial classes with `rk(Λ^τ) ≥ 4`, Kondo 1985, Table I), the `11` classes of `P₀`, and verification under standard Lean axioms on `1A` and inclusion `IsLeechP0 → IsLeechRankGe4`, together with the canonical `megatheorem` pillar `PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification.conway_co0_rankGe4_classification` (Conway 1969; Kondo 1985; ATLAS 1985; Harada–Lang 1990; Höhn–Mason 2016) and its `@[megatheorem_corollary]` corollaries.

**Megatheorems (literature results taken as axioms)**

- `conway_co0_rankGe4_classification` — Classification of `Co₀` conjugacy classes and frame shapes with fixed-point rank `≥ 4` [Conway 1969; Kondo 1985; Conway, Curtis, Norton et al. 1985; Harada & Lang 1990]

**Main definitions**

- All declarations below live in `PaperLib.LinearAlgebra.IntegralLattice.Rank24Classification`:
- `Rank24Classification.IsNiemeierLattice`, `Rank24Classification.isNiemeierLattice_def`.
- `Rank24Classification.MatchesLeechIsometry`, `Rank24Classification.matchesLeechIsometry_def`, `Rank24Classification.leechRankGe4FrameShapeLists`, `Rank24Classification.IsLeechRankGe4`, `Rank24Classification.isLeechRankGe4_def`, `Rank24Classification.leechP0FrameShapeLists`, `Rank24Classification.IsLeechP0`, `Rank24Classification.isLeechP0_def`.

**Main results**

- `Rank24Classification.isNiemeierLattice_iff_of_isometry`, `Rank24Classification.IsLeechP0.isLeechRankGe4`.
- `Rank24Classification.isNiemeierLattice_leechLattice`, `Rank24Classification.isNiemeierLattice_rootfulNiemeierType`, `Rank24Classification.not_nonempty_isometry_leechLattice_rootfulNiemeierType`, `Rank24Classification.piSingle_zero_two_deepHole_norm_two`, `Rank24Classification.one_matchesLeechIsometry_identity`, `Rank24Classification.not_isEven_unitLattice_fin24`, `Rank24Classification.not_isometric_niemeier_unitLattice_fin24`, `Rank24Classification.not_isUnimodular_two_smul_leechLattice`.
- `Rank24Classification.niemeier_classification_rank24`, `Rank24Classification.niemeier_classification_rank24_niemeierType`.
- `Rank24Classification.conway_parker_sloane_leech_deepHoles`, `Rank24Classification.leechDeepHole_exists_norm_two_equivalent`, `Rank24Classification.leechDeepHole_norm_two_unique_rootfulNiemeierType`, `Rank24Classification.leechDeepHole_norm_two_exists_convexCombination`, `Rank24Classification.exists_leechDeepHole_norm_two_isometry_rootfulNiemeierType`, `Rank24Classification.areEquivalentLeechDeepHoles_iff_nonempty_isometry_vectorNeighbor`.
- `Rank24Classification.conway_co0_rankGe4_classification`, `Rank24Classification.existsUnique_frameShape_matchesLeechIsometry_of_four_le_finrank`, `Rank24Classification.degree_eq_24_of_matchesLeechIsometry`, `Rank24Classification.fixedRank_eq_finrank_fixedLattice_of_matchesLeechIsometry`, `Rank24Classification.order_eq_orderOf_of_matchesLeechIsometry`, `Rank24Classification.nonempty_isometry_fixedLattice_three_smul_e8_of_matchesLeechIsometry`, `Rank24Classification.nonempty_isometry_fixedLattice_six_smul_unit_four_of_matchesLeechIsometry`, `Rank24Classification.discriminant_fixedLattice_eq_196_of_matchesLeechIsometry`, `Rank24Classification.exists_conj_of_matchesLeechIsometry_of_isLeechP0`.

**Sources**: [Conway, Parker & Sloane 1982](https://doi.org/10.1098/rspa.1982.0042), *The covering radius of the Leech lattice*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Conway 1969](https://doi.org/10.1007/bf01389796), *A characterisation of Leech's lattice*; [Kondo 1985](https://doi.org/10.2969/jmsj/03720337), *The automorphism group of Leech lattice and elliptic modular functions*; [Conway, Curtis, Norton et al. 1985](https://openalex.org/W12766527), *ATLAS of Finite Groups*; [Harada & Lang 1990](https://doi.org/10.14492/hokmj/1381517491), *On some sublattices of the Leech lattice*; [Höhn & Mason 2016](https://doi.org/10.1016/j.jalgebra.2015.08.028), *The 290 fixed-point sublattices of the Leech lattice*; [Duncan & Mack-Crane 2015](https://doi.org/10.1017/fms.2015.7), *The moonshine module for Conway's group*; [Niemeier 1973](https://doi.org/10.1016/0022-314x(73)90068-1), *Definite quadratische Formen der Dimension 24 und Diskriminante 1*; [Venkov 1980](https://zbmath.org/0443.10021), *On the classification of integral even unimodular 24-dimensional quadratic forms*; …


### Simple Root Bases and ADE Decomposition of Euclidean Even Root Lattices

`PaperLib.LinearAlgebra.IntegralLattice.RootLatticeDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/RootLatticeDecomp.lean) · 23 public theorems · 10 definitions · 1,274 lines

An even integral root lattice in a real inner product space `E` is a full-rank `ℤ`-submodule `L ≤ E` with integer pairwise inner products, even integer squared norms, and generated over `ℤ` by its root set `Φ = {α ∈ L | ‖α‖² = 2}` (`Submodule.IsEvenRootLattice`).

**Main declarations**

- `Submodule.IsEvenRootLattice`, `Submodule.isEvenRootLattice_def`, `Submodule.isEvenRootLattice_map_linearIsometryEquiv_iff`, `Submodule.isEvenRootLattice_span_of_norm_sq_eq_two`, `Submodule.isEvenRootLattice_span_of_dist_sq_mem_two_four`: canonical predicate, projections, isometry invariance, and constructors from norm-`2` sets and connected `{2, 4}`-distance sets.
- `EuclideanSpace.zeroSumHyperplane`, `EuclideanSpace.mem_zeroSumHyperplane_iff`: zero-sum hyperplane in `EuclideanSpace ℝ (Fin n)` hosting the coordinate model of `A_{n-1}`.
- `Submodule.IsEvenRootLattice.finite_roots`, `Submodule.IsEvenRootLattice.exists_simpleRootBasis`: finiteness of roots and existence of a simple root `ℝ`-basis / `ℤ`-basis with Gram entries `2` on the diagonal and `0` or `-1` off the diagonal.
- `Submodule.IsEvenRootLattice.reducible_or_ade`: Witt / ADE orthogonal decomposition and direct coordinate-model classification into reducible, `A_d`, `D_d` (`4 ≤ d`), or `E_6 / E_7 / E_8`.
- `Submodule.typeATwoRootLattice`, `Submodule.isEvenRootLattice_typeATwoRootLattice`, `Submodule.stdIntLatticeTwo`, `Submodule.not_isEvenRootLattice_stdIntLatticeTwo`, `Submodule.aOneOrthAOneLattice`, `Submodule.isEvenRootLattice_aOneOrthAOneLattice`, `Submodule.reducible_aOneOrthAOneLattice`: `[Nontrivial]` positive, negative, and reducible witnesses.

**Sources**: [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*


### Root Vectors, Reflection Vectors, Root Sublattices, and Minimum Bounds

`PaperLib.LinearAlgebra.IntegralLattice.RootVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/RootVector.lean) · 39 public theorems · 5 definitions · 466 lines

This module builds the integral-lattice root API on `TauCeti.IntegralLattice`:

- `PaperLib.LinearAlgebra.IntegralLattice.IsRoot`: root vectors `x ∈ L` of squared norm `L.integralNorm x = 2`, closed under negation, invariant under lattice isometries, and inducing `rootReflection`.
- `PaperLib.LinearAlgebra.IntegralLattice.IsReflectionVector`: non-isotropic vectors `x ∈ L` satisfying `L.integralNorm x ≠ 0` and `L.integralNorm x ∣ 2 * L.integralForm x y` for all `y ∈ L` (every root is a reflection vector, whereas norm-`1` vectors in odd unimodular lattices are reflection vectors that are not roots).
- `PaperLib.LinearAlgebra.IntegralLattice.HasRoot` and `PaperLib.LinearAlgebra.IntegralLattice.rootSublattice`: existence of a root and the `ℤ`-submodule generated by all roots, with isometry invariance, orthogonal-sum behavior (showing that both positive semidefiniteness and evenness are required for rootlessness to pass from an orthogonal sum to its summands), and sublattice descent.
- Minimum-norm characterization on nontrivial even positive definite lattices: `HasRoot L ↔ L.minimum = 2` and `¬ HasRoot L ↔ 4 ≤ L.minimum`.
- Concrete witnesses (`typeE₈RootLattice`, `leechLattice`, all `24` `NiemeierType` rows, `unitLattice (Fin 1)`, and `(2 : ℤ) • L`).

**Main declarations**

- `PaperLib.LinearAlgebra.IntegralLattice.IsRoot`, `PaperLib.LinearAlgebra.IntegralLattice.isRoot_iff`, `PaperLib.LinearAlgebra.IntegralLattice.IsRoot.reflection`.
- `PaperLib.LinearAlgebra.IntegralLattice.IsReflectionVector`, `PaperLib.LinearAlgebra.IntegralLattice.isReflectionVector_iff`, `PaperLib.LinearAlgebra.IntegralLattice.IsReflectionVector.integralNorm_ne_zero`, `PaperLib.LinearAlgebra.IntegralLattice.IsReflectionVector.ne_zero`, `PaperLib.LinearAlgebra.IntegralLattice.IsRoot.isReflectionVector`.
- `PaperLib.LinearAlgebra.IntegralLattice.HasRoot`, `PaperLib.LinearAlgebra.IntegralLattice.hasRoot_iff`, `PaperLib.LinearAlgebra.IntegralLattice.Isometry.hasRoot_iff`, `PaperLib.LinearAlgebra.IntegralLattice.IsPosSemidef.hasRoot_orthogonalSum_iff`, `PaperLib.LinearAlgebra.IntegralLattice.HasRoot.of_restrict`.
- `PaperLib.LinearAlgebra.IntegralLattice.rootSublattice`, `PaperLib.LinearAlgebra.IntegralLattice.rootSublattice_def`, `PaperLib.LinearAlgebra.IntegralLattice.hasRoot_iff_rootSublattice_ne_bot`, `PaperLib.LinearAlgebra.IntegralLattice.Isometry.map_rootSublattice`.
- `PaperLib.LinearAlgebra.IntegralLattice.IsPosDef.hasRoot_iff_minimum_eq_two`, `PaperLib.LinearAlgebra.IntegralLattice.IsPosDef.four_le_minimum_of_not_hasRoot`, `PaperLib.LinearAlgebra.IntegralLattice.IsPosDef.four_le_minimum_iff_not_hasRoot`.
- `PaperLib.LinearAlgebra.IntegralLattice.hasRoot_typeE₈RootLattice`, `PaperLib.LinearAlgebra.IntegralLattice.not_hasRoot_leechLattice`, `PaperLib.LinearAlgebra.IntegralLattice.hasRoot_niemeierType_lattice_iff`, `PaperLib.LinearAlgebra.IntegralLattice.IsEven.not_hasRoot_two_smul`.

**Sources**: [Conway & Sloane 1999](https://doi.org/10.1007/978-1-4757-6568-7), *Sphere Packings, Lattices and Groups*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Norm Ideals and Divisibility Transfer for Scale-One Integral Lattices

`PaperLib.LinearAlgebra.IntegralLattice.ScaleOneNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/ScaleOneNorm.lean) · 35 public theorems · 0 definitions · 541 lines

Let `L` be an integral symmetric lattice in a rational vector space `V` whose scale ideal `L.scaleIdeal` is `⊤` (so `L` has scale `1`, i.e., its integral pairings have greatest common divisor `1`). Polarization `Ideal.span {(2 : ℤ)} * L.scaleIdeal ≤ L.normIdeal` forces `(2 : ℤ) ∈ L.normIdeal`, so `L.normIdeal` is either `Ideal.span {(2 : ℤ)}` (precisely when `L.IsEven`) or `⊤` (precisely when `¬ L.IsEven`).

**Main declarations**

- `TauCeti.IntegralLattice.two_mem_normIdeal_of_scaleIdeal_eq_top`, `TauCeti.IntegralLattice.normIdeal_eq_span_two_of_scaleIdeal_eq_top_of_isEven`, `TauCeti.IntegralLattice.normIdeal_eq_top_of_scaleIdeal_eq_top_of_not_isEven`, `TauCeti.IntegralLattice.isEven_iff_normIdeal_eq_span_two_of_scaleIdeal_eq_top`, `TauCeti.IntegralLattice.not_isEven_iff_normIdeal_eq_top_of_scaleIdeal_eq_top`: dichotomy for the norm ideal of a scale-`⊤` integral lattice.
- `TauCeti.IntegralLattice.scaleIdeal_eq_top_of_integralForm_eq_one`, `TauCeti.IntegralLattice.scaleIdeal_eq_top_of_isUnimodular`, `TauCeti.IntegralLattice.scaleIdeal_eq_top_iff_forall_dvd`, `TauCeti.IntegralLattice.normIdeal_eq_top_iff_forall_dvd`: unimodular and GCD characterizations of `scaleIdeal = ⊤` and `normIdeal = ⊤`.
- `TauCeti.IntegralLattice.dvd_two_of_forall_dvd_integralNorm`, `TauCeti.IntegralLattice.isUnit_of_forall_dvd_integralNorm_of_not_isEven`, `TauCeti.IntegralLattice.isEven_of_forall_two_dvd_integralNorm`, `TauCeti.IntegralLattice.not_forall_four_dvd_integralNorm_of_scaleIdeal_eq_top`, `TauCeti.IntegralLattice.exists_not_dvd_integralNorm_of_prime_ne_two`, `TauCeti.IntegralLattice.exists_two_dvd_not_four_dvd_or_odd`: Bezout divisor bounds and prime-by-prime non-divisibility witnesses.
- `TauCeti.IntegralLattice.dvd_mul_two_pow_of_forall_integralNorm_pow`, `TauCeti.IntegralLattice.dvd_of_forall_integralNorm_pow_of_not_isEven`, `TauCeti.IntegralLattice.rat_mul_two_pow_mul_int_of_forall_integralNorm`, `TauCeti.IntegralLattice.rat_mul_int_of_forall_integralNorm_of_not_isEven`: integer and rational power divisibility transfer.
- `TauCeti.IntegralLattice.scaleIdeal_hyperbolicPlane`, `TauCeti.IntegralLattice.normIdeal_hyperbolicPlane`, `TauCeti.IntegralLattice.scaleIdeal_unitLattice_fin_one`, `TauCeti.IntegralLattice.normIdeal_unitLattice_fin_one`, `TauCeti.IntegralLattice.scaleIdeal_a1`, `TauCeti.IntegralLattice.normIdeal_a1`: concrete base and sharpness witnesses.

**Sources**: [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Eichler 1974](https://doi.org/10.1007/978-3-642-80764-0), *Quadratische Formen und orthogonale Gruppen*


### Short Vectors in Column Lattices of Full-Rank Integer Matrices

`PaperLib.LinearAlgebra.IntegralLattice.ShortVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/ShortVector.lean) · 6 public theorems · 1 definitions · 452 lines

Given an integer matrix `B : Matrix ι κ ℤ` whose columns are linearly independent over `ℚ` (with `κ` nonempty and finite), the column lattice `B ℤ^κ` sits inside the Euclidean space `ℝ^ι` as a full-rank lattice of its `ℝ`-column span `W`, with covolume `√det(Bᵀ B)`. Transporting `B ℤ^κ` to orthonormal coordinates on `W` and applying Minkowski and Bombieri–Vaaler's cube-slicing inequality to `W`, to `B ℤ^κ` in ambient coordinates, and to the saturated lattice `col_ℚ(B) ∩ ℤ^ι` gives explicit short-vector bounds in the `ℓ²`, `ℓ¹`, and `ℓ^∞` norms under standard Lean axioms. We also record the Gram-determinant identity `det(Bᵀ B) = det(A Aᵀ)` when a unimodular column matrix `B` spans the rational kernel of a unimodular row matrix `A`.

**Main results**

- `PaperLib.Matrix.det_transpose_mul_self_pos`: `0 < (Bᵀ * B).det` when the columns of `B` are linearly independent over `ℚ`.
- `PaperLib.Matrix.exists_ne_zero_mulVec_sq_sum_le`: Minkowski's `ℓ²` bound guaranteeing a nonzero `z : κ → ℤ` with `∑ i, (B z)_i² ≤ |κ| · det(Bᵀ B)^{1 / |κ|}`.
- `PaperLib.Matrix.exists_ne_zero_mulVec_l1_le`: Minkowski's `ℓ¹` bound guaranteeing a nonzero `z : κ → ℤ` with `∑ i, |(B z)_i| ≤ √(|κ| · |ι|) · det(Bᵀ B)^{1 / (2 |κ|)}`.
- `PaperLib.Matrix.exists_ne_zero_mulVec_sup_le`: Bombieri–Vaaler's `ℓ^∞` bound guaranteeing a nonzero `z : κ → ℤ` with `max_i |(B z)_i| ≤ det(Bᵀ B)^{1 / (2 |κ|)}`.
- `PaperLib.Matrix.exists_ne_zero_mem_colSpan_sup_le`: saturated Bombieri–Vaaler `ℓ^∞` bound dividing `√det(Bᵀ B)` by the maximal-minor greatest common divisor `Bᵀ.minorGcd`.
- `PaperLib.Matrix.det_transpose_mul_self_eq_det_mul_transpose_of_ker`: Gram-determinant equality `det(Bᵀ B) = det(A Aᵀ)` for dual unimodular integer matrices with `range B = ker A` over `ℚ`.

**Sources**: [Bombieri & Vaaler 1983](https://doi.org/10.1007/bf01393823), *On Siegel's lemma*; [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*


### Primitive Short Vectors, Sublattice Covolume, and Orthogonal Lattice Projections

`PaperLib.LinearAlgebra.IntegralLattice.SublatticeProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/SublatticeProjection.lean) · 16 public theorems · 5 definitions · 1,213 lines

Coordinate-free Geometry of Numbers results for discrete `ℤ`-sublattices in finite-dimensional real inner product spaces `E`, proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.ZLattice.sublatticeCovolume`: sublattice covolume of a discrete `ℤ`-submodule `Λ ≤ E` inside `Submodule.span ℝ (Λ : Set E)`.
- `PaperLib.ZLattice.orthProjSubmodule`: orthogonal projection of `Λ₀` onto `(span ℝ Λ₁)ᗮ`.

**Main results**

- `PaperLib.ZLattice.det_gram_le_prod_norm_sq` and `PaperLib.ZLattice.det_gram_sumElim_eq_mul`: Hadamard's determinant inequality and orthogonal-block Gram determinant factorization.
- `PaperLib.ZLattice.exists_primitive_short_vector`: Minkowski's first theorem with primitive vector extraction in any finite-dimensional real inner product space `E`.
- `PaperLib.ZLattice.discreteTopology_orthProjSubmodule`, `finrank_orthProjSubmodule`, `sublatticeCovolume_orthProjSubmodule`, and `exists_orth_proj_lattice`: discreteness, rank, quotient covolume, and isometric Euclidean projection onto `(span ℝ Λ₁)ᗮ` modulo saturated `Λ₁`.

**Literature-linked results**

- *theorem, close match* — Proves Hadamard's determinant inequality, orthogonal-block Gram factorization, Minkowski's first theorem with primitive vector extraction, and orthogonal lattice projection covolume factorization. (6 declarations; Cassels 1959; Gruber 2007)

**Sources**: [Cassels 1959](https://doi.org/10.1007/978-3-642-62035-5), *An Introduction to the Geometry of Numbers*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*


### Tensor Products of Integral Symmetric Lattices

`PaperLib.LinearAlgebra.IntegralLattice.TensorProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/TensorProduct.lean) · 62 public theorems · 16 definitions · 1,237 lines

Given integral symmetric lattices `L₁` in `V₁` and `L₂` in `V₂` over `ℚ`, their ambient rational tensor product `V₁ ⊗[ℚ] V₂` carries the symmetric rational bilinear form `B₁.tmul B₂` characterized on pure tensors by `(B₁.tmul B₂) (u₁ ⊗ₜ u₂) (v₁ ⊗ₜ v₂) = B₁ u₁ v₁ * B₂ u₂ v₂`, and the `ℤ`-span of `{x₁ ⊗ₜ[ℚ] x₂ | x₁ ∈ L₁.carrier, x₂ ∈ L₂.carrier}` forms a full integral lattice `PaperLib.IntegralLattice.tensorProduct L₁ L₂`.

**Main definitions**

- `PaperLib.IntegralLattice.submoduleTmulEquiv`: canonical `ℤ`-linear equivalence from `S₁ ⊗[ℤ] S₂` onto the pure-tensor span of full lattices `S₁` and `S₂`.
- `PaperLib.IntegralLattice.tensorProduct`: the tensor product `L₁ ⊗ L₂` of two integral symmetric lattices in `V₁ ⊗[ℚ] V₂`.
- `PaperLib.IntegralLattice.tensorProductTmul`: pure-tensor inclusion into `tensorProduct L₁ L₂`.
- `PaperLib.IntegralLattice.tensorProductBasis`: `ℤ`-basis `(b₁ i ⊗ₜ[ℚ] b₂ j)` induced by `ℤ`-bases `b₁` of `L₁` and `b₂` of `L₂`.
- `PaperLib.IntegralLattice.tensorProductCarrierEquiv`, `PaperLib.IntegralLattice.tensorProductCarrierIsometry`: canonical isometric `ℤ`-linear equivalence `L₁ ⊗[ℤ] L₂ ≃ₗ[ℤ] tensorProduct L₁ L₂`.
- `PaperLib.IntegralLattice.tensorProductDualCarrierEquiv`: canonical `ℤ`-linear equivalence `L₁.dualCarrier ⊗[ℤ] L₂.dualCarrier ≃ₗ[ℤ] (tensorProduct L₁ L₂).dualCarrier` for nondegenerate lattices.
- `PaperLib.IntegralLattice.Isometry.tensorProduct`, `PaperLib.IntegralLattice.Isometry.tensorProductComm`, `PaperLib.IntegralLattice.Isometry.tensorProductAssoc`, `PaperLib.IntegralLattice.Isometry.tensorProductOrthogonalSum`, `PaperLib.IntegralLattice.Isometry.orthogonalSumTensorProduct`, `PaperLib.IntegralLattice.Isometry.rankOneTensorProduct`: monoidal lattice isometries.

**Main results**

- `PaperLib.IntegralLattice.gramMatrix_tensorProductBasis`, `PaperLib.IntegralLattice.gramDet_tensorProductBasis`, `PaperLib.IntegralLattice.finrank_tensorProduct`, `PaperLib.IntegralLattice.determinant_tensorProduct`, `PaperLib.IntegralLattice.discriminant_tensorProduct`: Kronecker Gram, rank, determinant, and discriminant formulas.
- `PaperLib.IntegralLattice.instIsNondegenerateTensorProduct`, `PaperLib.IntegralLattice.isNondegenerate_tensorProduct_iff`, `PaperLib.IntegralLattice.dualCarrier_tensorProduct`, `PaperLib.IntegralLattice.IsUnimodular.tensorProduct`, `PaperLib.IntegralLattice.isUnimodular_tensorProduct_iff`, `PaperLib.IntegralLattice.isEven_tensorProduct`, `PaperLib.IntegralLattice.isEven_unitLattice_fin_two_tensorProduct_a1`, `PaperLib.IntegralLattice.not_isEven_unitLattice_fin_two_tensorProduct_self`: nondegeneracy, dual carrier, unimodularity, and evenness propagation with concrete parity witnesses.
- `PaperLib.IntegralLattice.norm_tensorProduct_eq_tmul`, `PaperLib.IntegralLattice.sigPos_tensorProduct`, `PaperLib.IntegralLattice.sigNeg_tensorProduct`, `PaperLib.IntegralLattice.sigNull_tensorProduct`, `PaperLib.IntegralLattice.IsPosDef.tensorProduct`, `PaperLib.IntegralLattice.IsNegDef.tensorProduct_isPosDef`, `PaperLib.IntegralLattice.IsPosDef.tensorProduct_isNegDef`, `PaperLib.IntegralLattice.IsNegDef.tensorProduct_isPosDef_left`: inertia and definiteness laws.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*


### Discriminant Action of Eichler Transvections and Hyperbolic-Summand Families

`PaperLib.LinearAlgebra.IntegralLattice.Transvection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Transvection/Basic.lean) · 83 public theorems · 14 definitions · 779 lines

For an integral symmetric lattice `L` in a rational vector space `V`, an isotropic vector `u : L`, and `w : L.evenOrthogonal u`, the integral Eichler transvection `eichlerTransvection hu w` shifts every dual vector `x : L.dualCarrier` by an explicit integer combination of `u` and `w` inside `(ℤ ∙ u) ⊔ (ℤ ∙ w) ≤ L`. Thus `eichlerTransvection hu w` belongs to `Isometry.discriminantKernel L ⊓ L.specialOrthogonalGroup` and acts trivially on `L.DiscriminantGroup` and `L.discriminantQuadraticModule hL`. Moreover, `eichlerTransvection` is natural under lattice isometries `e : Isometry L M` and conjugation in `Isometry L L`.

**Main declarations**

- `TauCeti.IntegralLattice.eichlerTransvection_dualCarrier_sub`, `TauCeti.IntegralLattice.eichlerTransvection_dualCarrierEquiv_sub`, `TauCeti.IntegralLattice.eichlerTransvection_dualCarrier_sub_mem_sup_span`, `TauCeti.IntegralLattice.eichlerTransvection_mem_discriminantKernel`, `TauCeti.IntegralLattice.eichlerTransvection_mem_discriminantKernel_inf_specialOrthogonalGroup`, `TauCeti.IntegralLattice.discriminantGroupEquiv_eichlerTransvection`, `TauCeti.IntegralLattice.discriminantGroupHom_eichlerTransvection`, `TauCeti.IntegralLattice.discriminantOrthogonalHom_eichlerTransvection`: integral dual-difference formula and discriminant-kernel membership of Eichler transvections.
- `TauCeti.IntegralLattice.Isometry.evenSubmoduleEquiv`, `TauCeti.IntegralLattice.Isometry.evenOrthogonalEquiv`, `TauCeti.IntegralLattice.Isometry.map_eichlerTransvection`, `TauCeti.IntegralLattice.Isometry.conjMulEquiv_eichlerTransvection`, `TauCeti.IntegralLattice.conj_eichlerTransvection`: naturality and conjugation transport of Eichler transvections along lattice isometries.
- `TauCeti.IntegralLattice.instIsNondegenerateHyperbolicPlane`, `TauCeti.IntegralLattice.isUnimodular_hyperbolicPlane`, `TauCeti.IntegralLattice.instSubsingletonHyperbolicPlaneDiscriminantGroup`: nondegeneracy, unimodularity, and trivial discriminant group of `hyperbolicPlane`.
- `TauCeti.IntegralLattice.hyperbolicAxisZero`, `TauCeti.IntegralLattice.hyperbolicAxisOne`, `TauCeti.IntegralLattice.isPrimitive_hyperbolicAxisZero`, `TauCeti.IntegralLattice.isPrimitive_hyperbolicAxisOne`, `TauCeti.IntegralLattice.hyperbolicParameterZero`, `TauCeti.IntegralLattice.hyperbolicParameterOne`, `TauCeti.IntegralLattice.hyperbolicTransvectionZero`, `TauCeti.IntegralLattice.hyperbolicTransvectionOne`, `TauCeti.IntegralLattice.IsEven.hyperbolicTransvectionZero`, `TauCeti.IntegralLattice.IsEven.hyperbolicTransvectionOne`, `TauCeti.IntegralLattice.hyperbolicTransvectionZeroHom`, `TauCeti.IntegralLattice.hyperbolicTransvectionOneHom`, `TauCeti.IntegralLattice.IsEven.hyperbolicTransvectionZeroHom`, `TauCeti.IntegralLattice.IsEven.hyperbolicTransvectionOneHom`: hyperbolic isotropic axes, Eichler transvections, and bundled injective homomorphisms.

**Sources**: [Eichler 1974](https://doi.org/10.1007/978-3-642-80764-0), *Quadratische Formen und orthogonale Gruppen*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*


### Hyperbolic-Summand Orthogonal Lifts, Discriminant Compatibility, and Witnesses

`PaperLib.LinearAlgebra.IntegralLattice.Transvection.OrthogonalLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/Transvection/OrthogonalLift.lean) · 31 public theorems · 7 definitions · 458 lines

For an integral lattice `M`, the hyperbolic summand lift `hyperbolicOrthogonalLift M : O(M) →* O(M ⊥ U)` sends `g` to `g ⊥ id_U`. Using the unimodularity of `hyperbolicPlane`, the discriminant group `A_{M ⊥ U}` projects canonically onto `A_M` via `discriminantGroupHyperbolicSumEquiv`, upgrading to the discriminant bilinear and quadratic isometries `discriminantBilinearHyperbolicSumIsometry` and `discriminantQuadraticHyperbolicSumIsometry`.

**Main declarations**

- `TauCeti.IntegralLattice.Isometry.det_orthogonalSum`: determinant multiplicativity on orthogonal sums of lattice self-isometries.
- `TauCeti.IntegralLattice.hyperbolicOrthogonalLift`, `TauCeti.IntegralLattice.hyperbolicOrthogonalLift_injective`, `TauCeti.IntegralLattice.det_hyperbolicOrthogonalLift`, `TauCeti.IntegralLattice.hyperbolicOrthogonalLift_mem_specialOrthogonalGroup_iff`: hyperbolic summand lift `O(M) →* O(M ⊥ U)` and determinant preservation.
- `TauCeti.IntegralLattice.discriminantGroupHyperbolicSumEquiv`, `TauCeti.IntegralLattice.discriminantBilinearHyperbolicSumIsometry`, `TauCeti.IntegralLattice.discriminantQuadraticHyperbolicSumIsometry`, `TauCeti.IntegralLattice.discriminantGroupHyperbolicSumEquiv_hyperbolicOrthogonalLift`, `TauCeti.IntegralLattice.discriminantBilinearHyperbolicSumIsometry_hyperbolicOrthogonalLift`, `TauCeti.IntegralLattice.discriminantQuadraticHyperbolicSumIsometry_hyperbolicOrthogonalLift`, `TauCeti.IntegralLattice.hyperbolicOrthogonalLift_mem_discriminantKernel_iff`: canonical discriminant projections, equivariance of `hyperbolicOrthogonalLift`, and discriminant-kernel reflection.
- `TauCeti.IntegralLattice.hyperbolicOrthogonalLift_conj_hyperbolicTransvectionZero`, `TauCeti.IntegralLattice.hyperbolicOrthogonalLift_conj_hyperbolicTransvectionOne`, `TauCeti.IntegralLattice.hyperbolicPlaneSwap_conj_hyperbolicTransvectionZero`, `TauCeti.IntegralLattice.hyperbolicPlaneSwap_conj_hyperbolicTransvectionOne`: conjugation laws for hyperbolic Eichler transvections under lifted isometries and `hyperbolicPlaneSwap`.
- `TauCeti.IntegralLattice.a1UnitGenerator`, `TauCeti.IntegralLattice.not_isOfFinOrder_a1_hyperbolicTransvectionZero`, `TauCeti.IntegralLattice.exists_mem_discriminantKernel_and_not_isOfFinOrder_a1_hyperbolic`, `TauCeti.IntegralLattice.neg_rankOne_four_notMem_discriminantKernel`, `TauCeti.IntegralLattice.hyperbolicOrthogonalLift_neg_rankOne_four_notMem_discriminantKernel`: nontrivial witnesses on `a1 ⊥ U` and `(rankOne 4) ⊥ U`.

**Sources**: [Eichler 1974](https://doi.org/10.1007/978-3-642-80764-0), *Quadratische Formen und orthogonale Gruppen*; [Nikulin 1980](https://doi.org/10.1070/im1980v014n01abeh001060), *Integral symmetric bilinear forms and some of their applications*; [Ebeling 2012](https://doi.org/10.1007/978-3-658-00360-9), *Lattices and Codes*; [Milnor & Husemoller 1973](https://doi.org/10.1007/978-3-642-88330-9), *Symmetric Bilinear Forms*


### Formal Equivariant Chern Jets and Homogeneous Polynomial Evaluation

`PaperLib.LinearAlgebra.IntegralLattice.WeylQuadratic.ChernJet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/WeylQuadratic/ChernJet.lean) · 35 public theorems · 8 definitions · 299 lines

This module develops two foundational algebraic ingredients shared across Weyl-invariant degree-`2` symmetric polynomial calculations on character lattices of split semisimple groups:

1. **Formal equivariant Chern jets (`ChernJet`)**: a commutative-ring carrier `(rank, c1, c2)` modeling the rank and first two Chern classes of a virtual bundle or torus representation, with direct sum `ChernJet.directSum` and tensor product `ChernJet.tensor` governed by the exact splitting-principle formulas `c₁(V ⊗ W) = s · c₁(V) + r · c₁(W)` and `c₂(V ⊗ W) = C(s, 2) · c₁(V)² + C(r, 2) · c₁(W)² + (r · s - 1) · c₁(V) · c₁(W) + s · c₂(V)` `+ r · c₂(W)`. Specializing to line bundles (`lineChernJet`), opposite-weight pairs (`pairChernJet`), and `n`-fold tensor products (`tensorPairChernJet`) yields `c₂(⨂ᵢ (e^{xᵢ} + e^{-xᵢ})) = -2^{n-1} ∑ᵢ xᵢ²` for `n ≥ 1`.
2. **Homogeneous integer polynomial evaluation lemmas**: composition of `MvPolynomial.eval` with `MvPolynomial.aeval` (`eval_aeval_apply`), scaling homogeneity `eval (c • v) q = c ^ d * eval v q` (`isHomogeneous_eval_smul`), and parity congruence `2 ∣ eval u q - eval v q` whenever `u ≡ v (mod 2)` (`eval_sub_eval_even_of_mod_two_eq`).

**Main declarations**

- `LinearAlgebra.WeylQuadratic.eval_aeval_apply`, `LinearAlgebra.WeylQuadratic.isHomogeneous_eval_smul`, `LinearAlgebra.WeylQuadratic.eval_sub_eval_even_of_mod_two_eq`, `LinearAlgebra.WeylQuadratic.sum_fin_eq_of_support_pair`, `LinearAlgebra.WeylQuadratic.sum_fin_eq_of_support_triple`.
- `LinearAlgebra.WeylQuadratic.ChernJet`, `LinearAlgebra.WeylQuadratic.ChernJet.zero`, `LinearAlgebra.WeylQuadratic.ChernJet.one`, `LinearAlgebra.WeylQuadratic.ChernJet.directSum`, `LinearAlgebra.WeylQuadratic.ChernJet.tensor`, `LinearAlgebra.WeylQuadratic.ChernJet.tensor_c2_of_c1_eq_zero`, `LinearAlgebra.WeylQuadratic.ChernJet.directSum_comm`, `LinearAlgebra.WeylQuadratic.ChernJet.directSum_assoc`, `LinearAlgebra.WeylQuadratic.ChernJet.tensor_comm`.
- `LinearAlgebra.WeylQuadratic.lineChernJet`, `LinearAlgebra.WeylQuadratic.pairChernJet`, `LinearAlgebra.WeylQuadratic.tensorPairChernJet`, `LinearAlgebra.WeylQuadratic.tensorPairChernJet_rank`, `LinearAlgebra.WeylQuadratic.tensorPairChernJet_c1`, `LinearAlgebra.WeylQuadratic.tensorPairChernJet_c2`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Borel & Hirzebruch 1958](https://doi.org/10.2307/2372795), *Characteristic Classes and Homogeneous Spaces, I*; [Totaro 2014](https://doi.org/10.1017/cbo9781139059480), *Group Cohomology and Algebraic Cycles*


### Type `A₁ⁿ` Character Lattices and Weyl-Invariant Quadratic Quotients

`PaperLib.LinearAlgebra.IntegralLattice.WeylQuadratic.TypeA1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/WeylQuadratic/TypeA1.lean) · 34 public theorems · 15 definitions · 923 lines

For `n ≥ 2`, let `μ = {(λ₁, …, λₙ) ∈ (μ₂)ⁿ | λ₁ ⋯ λₙ = 1}` be the maximal central subgroup of `(SL₂)ⁿ` inside `(GL₂)ⁿ`, and form the split reductive quotient `G = (GL₂)ⁿ / μ` and split semisimple quotient `H = (SL₂)ⁿ / μ`. This module formalizes:

1. **Character lattices and explicit `ℤ`-basis**: the sublattices `T_G^* ≤ ℤⁿ × ℤⁿ` (`typeA1PowGLCharLattice`) and `T_H^* ≤ ℤⁿ` (`typeA1PowCharLattice`), the restriction surjection `typeA1PowGLToSL` (`map_typeA1PowGLCharLattice`), and the explicit `ℤ`-basis `{2 x̄ₖ (k < n - 1), ∑ᵢ x̄ᵢ}` (`typeA1PowCharBasis`) via the coordinate linear equivalence `typeA1PowCharRepr`.
2. **Sign-flip Weyl action and diagonal quadratic forms**: the `(S₂)ⁿ`-action `typeA1PowWeylAction` on `ℤ[x̄₁, …, x̄ₙ]` and the uniqueness theorem `existsUnique_typeA1PowDiagQuad_of_weylInv` identifying `S²(T̄_H^*)^W` with diagonal forms `∑ᵢ dᵢ x̄ᵢ²` (`typeA1PowDiagQuad`).
3. **Congruence and closure presentations of `S²(T_H^*)^W` and `Im(c₂)`**: exact characterizations for both `n = 2` (`mem_typeA1PowWeylQuadSubgroup_two_iff`, `typeA1PowWeylQuadSubgroup_eq_closure_two`, `mem_typeA1PowChernImage_two_iff`) and `n ≥ 3` (`mem_typeA1PowWeylQuadSubgroup_iff_of_three_le`, `typeA1PowWeylQuadSubgroup_eq_closure`, `mem_typeA1PowChernImage_iff_of_three_le`), matching `Im(c₂)` with `pairChernJet (2 x̄ᵢ)` and `tensorPairChernJet x̄`.
4. **Canonical quotient isomorphism**: the parity homomorphism `typeA1PowParityHom` with kernel `Im(c₂)` (`ker_typeA1PowParityHom`), yielding the canonical additive equivalence `S²(T_H^*)^W ⧸ Im(c₂) ≃+ ZMod 2` (`typeA1PowWeylQuadQuotientEquiv`) and non-vacuity separation witness (`typeA1PowGenerator_not_mem_chernImage`).

**Main declarations**

- `typeA1PowGLCharLattice`, `typeA1PowGLToSL`, `typeA1PowCharLattice`, `map_typeA1PowGLCharLattice`, `typeA1PowCharBasisVec`, `typeA1PowCharRepr`, `typeA1PowCharBasis`.
- `typeA1PowWeylAction`, `typeA1PowDiagQuad`, `existsUnique_typeA1PowDiagQuad_of_weylInv`, `typeA1PowBasisPolyMap`, `typeA1PowWeylQuadSubgroup`, `mem_typeA1PowWeylQuadSubgroup_two_iff`, `mem_typeA1PowWeylQuadSubgroup_iff_of_three_le`, `typeA1PowWeylQuadSubgroup_eq_closure_two`, `typeA1PowWeylQuadSubgroup_eq_closure`.
- `typeA1PowChernImage`, `pairChernJet_two_X_c2`, `tensorPairChernJet_X_c2`, `typeA1PowChernImage_eq_closure`, `mem_typeA1PowChernImage_two_iff`, `mem_typeA1PowChernImage_iff_of_three_le`, `typeA1PowChernImage_le_weylQuadSubgroup`, `typeA1PowChernImageSub`, `typeA1PowParityHom`, `ker_typeA1PowParityHom`, `typeA1PowGenerator`, `typeA1PowWeylQuadQuotientEquiv`, `typeA1PowGenerator_not_mem_chernImage`.

**Sources**: [Brylinski & Deligne 2001](https://doi.org/10.1007/s10240-001-8192-2), *Central extensions of reductive groups by K2*; [Totaro 1999](https://doi.org/10.1090/pspum/067/1743244), *The Chow ring of a classifying space*; [Totaro 2014](https://doi.org/10.1017/cbo9781139059480), *Group Cohomology and Algebraic Cycles*; [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


### Type `A₃²` Character Lattices and Weyl-Invariant Quadratic Quotients

`PaperLib.LinearAlgebra.IntegralLattice.WeylQuadratic.TypeA3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/IntegralLattice/WeylQuadratic/TypeA3.lean) · 50 public theorems · 26 definitions · 809 lines

For `μ = {(λ₁, λ₂) ∈ (μ₄)² | λ₁² λ₂² = 1}` inside the center of `SL₄ × SL₄ ⊂ GL₄ × GL₄`, let `G = (GL₄ × GL₄) / μ` and `H = (SL₄ × SL₄) / μ`. This module formalizes:

1. **Character lattices and explicit `ℤ`-bases**: `T_G^* ≤ ℤ⁴ × ℤ⁴` (`typeA3SqGLCharLattice`) with its `8`-element `ℤ`-basis (`typeA3SqGLCharBasis`), the restriction homomorphism `typeA3SqGLToSL` surjecting onto `T_H^* ≤ ℤ³ × ℤ³` (`typeA3SqCharLattice`, `map_typeA3SqGLCharLattice`), and the explicit `6`-element `ℤ`-basis `{x̄₁ - x̄₂, x̄₁ - x̄₃, ȳ₁ - ȳ₂, ȳ₁ - ȳ₃, 2 x̄₁ + 2 ȳ₁, 2 x̄₁ - 2 ȳ₁}` (`typeA3SqCharBasis`).
2. **Weyl invariance and exact `S²(T_H^*)^W` presentation**: the `S₄ × S₄` Weyl action `typeA3SqWeylAction` on `ℤ[x̄₁, x̄₂, x̄₃, ȳ₁, ȳ₂, ȳ₃]`, invariance of `q₁`, `q₂`, and `a q₁ + b q₂` (`typeA3SqWeylAction_quad1`, `typeA3SqWeylAction_quad2`, `typeA3SqWeylAction_quad`), explicit degree-`2` polynomial expansions in the `T_H^*`-basis (`typeA3SqTwoQ1AddSixQ2_basis_expansion`, `typeA3SqFourQ1AddFourQ2_basis_expansion`), and the congruence and closure presentations `S²(T_H^*)^W = {(a, b) | 8 ∣ a + b ∧ 4 ∣ a - b} = ⟨4 q₁ + 4 q₂, 2 q₁ + 6 q₂⟩` (`mem_typeA3SqWeylQuadSubgroup_iff`, `typeA3SqWeylQuadSubgroup_eq_closure`).
3. **Second Chern class image and canonical quotient**: `ChernJet` realizations of `SL₄` fundamental and exterior-square representations (`sl4FundamentalChernJet`, `sl4Wedge2ChernJet`) yielding `-8 q₁`, `-12 q₁ - 12 q₂`, and `-16 q₁ - 16 q₂`, the exact closure and congruence characterizations `Im(c₂) = ⟨8 q₁, 4 q₁ + 4 q₂⟩ = {(a, b) | 4 ∣ a ∧ 4 ∣ b ∧ 8 ∣ a + b}` (`typeA3SqChernImage_eq_closure`, `mem_typeA3SqChernImage_iff`), the parity homomorphism `typeA3SqParityHom` with kernel `Im(c₂)` (`ker_typeA3SqParityHom`), the canonical additive equivalence `S²(T_H^*)^W ⧸ Im(c₂) ≃+ ZMod 2` (`typeA3SqWeylQuadQuotientEquiv`), and concrete positive/negative witnesses for `2 q₁ + 6 q₂`.

**Main declarations**

- `LinearAlgebra.WeylQuadratic.typeA3SqGLCharLattice`, `LinearAlgebra.WeylQuadratic.typeA3SqGLCharBasisVec`, `LinearAlgebra.WeylQuadratic.typeA3SqGLCharRepr`, `LinearAlgebra.WeylQuadratic.typeA3SqGLCharBasis`, `LinearAlgebra.WeylQuadratic.typeA3SqGLToSL`, `LinearAlgebra.WeylQuadratic.typeA3SqCharLattice`, `LinearAlgebra.WeylQuadratic.map_typeA3SqGLCharLattice`, `LinearAlgebra.WeylQuadratic.typeA3SqCharBasisVec`, `LinearAlgebra.WeylQuadratic.typeA3SqCharRepr`, `LinearAlgebra.WeylQuadratic.typeA3SqCharBasis`.
- `LinearAlgebra.WeylQuadratic.typeA3SqWeylAction`, `LinearAlgebra.WeylQuadratic.typeA3SqQuad1`, `LinearAlgebra.WeylQuadratic.typeA3SqQuad2`, `LinearAlgebra.WeylQuadratic.typeA3SqQuad`, `LinearAlgebra.WeylQuadratic.typeA3SqWeylAction_quad1`, `LinearAlgebra.WeylQuadratic.typeA3SqWeylAction_quad2`, `LinearAlgebra.WeylQuadratic.typeA3SqWeylAction_quad`, `LinearAlgebra.WeylQuadratic.typeA3SqBasisPolyMap`, `LinearAlgebra.WeylQuadratic.typeA3SqTwoQ1AddSixQ2Poly`, `LinearAlgebra.WeylQuadratic.typeA3SqFourQ1AddFourQ2Poly`, `LinearAlgebra.WeylQuadratic.typeA3SqTwoQ1AddSixQ2_basis_expansion`, `LinearAlgebra.WeylQuadratic.typeA3SqFourQ1AddFourQ2_basis_expansion`, `LinearAlgebra.WeylQuadratic.exists_typeA3SqBasisPolyMap_eq_quad_iff`, `LinearAlgebra.WeylQuadratic.typeA3SqWeylQuadSubgroup`, `LinearAlgebra.WeylQuadratic.typeA3SqWeylQuadSubgroup_eq_closure`.
- `LinearAlgebra.WeylQuadratic.sl4FundamentalChernJet`, `LinearAlgebra.WeylQuadratic.sl4Wedge2ChernJet`, `LinearAlgebra.WeylQuadratic.typeA3Sq_c2_adjoint1`, `LinearAlgebra.WeylQuadratic.typeA3Sq_c2_wedge2Tensor`, `LinearAlgebra.WeylQuadratic.typeA3Sq_c2_doubledTensor`, `LinearAlgebra.WeylQuadratic.typeA3SqChernImage`, `LinearAlgebra.WeylQuadratic.typeA3SqChernImage_eq_closure`, `LinearAlgebra.WeylQuadratic.mem_typeA3SqChernImage_iff`, `LinearAlgebra.WeylQuadratic.typeA3SqChernImage_le_weylQuadSubgroup`, `LinearAlgebra.WeylQuadratic.typeA3SqChernImageSub`, `LinearAlgebra.WeylQuadratic.typeA3SqParityHom`, `LinearAlgebra.WeylQuadratic.ker_typeA3SqParityHom`, `LinearAlgebra.WeylQuadratic.typeA3SqGenerator`, `LinearAlgebra.WeylQuadratic.typeA3SqWeylQuadQuotientEquiv`, `LinearAlgebra.WeylQuadratic.twoQ1AddSixQ2_mem_typeA3SqWeylQuadSubgroup`, `LinearAlgebra.WeylQuadratic.twoQ1AddSixQ2_not_mem_typeA3SqChernImage`.

**Sources**: [Brylinski & Deligne 2001](https://doi.org/10.1007/s10240-001-8192-2), *Central extensions of reductive groups by K2*; [Totaro 1999](https://doi.org/10.1090/pspum/067/1743244), *The Chow ring of a classifying space*; [Totaro 2014](https://doi.org/10.1017/cbo9781139059480), *Group Cohomology and Algebraic Cycles*; [Garibaldi, Merkurjev & Serre 2003](https://doi.org/10.1090/ulect/028), *Cohomological Invariants in Galois Cohomology*; [Bourbaki 2002](https://doi.org/10.1007/978-3-540-89394-3), *Lie Groups and Lie Algebras: Chapters 4–6*


