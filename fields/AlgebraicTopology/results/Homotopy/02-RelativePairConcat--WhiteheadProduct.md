# Homotopy — RelativePairConcat – WhiteheadProduct

Area `PaperLib.AlgebraicTopology.Homotopy` of DeepMind's PaperLib: 111 modules, 2,970 public theorems, 1,505 definitions. This file is part 2 of 2 (17 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RelativePairConcat` | 10 | Vertical Concatenation of Cube Pair Maps and Collar-Slide Multiplicativity |
| `RelativePairObstruction` | 27 | Relative Pair Transfer, Mayer–Vietoris Splittings, and Disk-Boundary Vanishing |
| `RetractSplitting` | 13 | Splitting of Homotopy Groups for Retracts |
| `RetractionComparison` | 4 | Cofibration--Fibration Retraction Comparison and Counterexample to the Unrestricted Converse |
| `SamelsonProduct/Bracket` | 46 | The Samelson Bracket, Graded Samelson Product, and Non-Abelian Witnesses |
| `SamelsonProduct/Pointwise` | 39 | Cube-Coordinate Permutation Signs, Pointwise Homotopy Groups, and Eckmann--Hilton Agreement |
| `SimpleSpace/Basic` | 56 | `n`-Simple Topological Spaces, Permanence, and Path-Independent Basepoint Transport |
| `SimpleSpace/FreeHomotopy` | 44 | Free Homotopy Classes, H-Space Simplicity, and Separation Witnesses |
| `SingularKanChains` | 84 | Singular Cubical Chains, Kan Cubical Sets, Prism Homotopies, and Box-Category Kan Filling |
| `SmashProduct` | 68 | Point-Set Smash Products, Iterated Suspensions, and Smash Powers |
| `SmashWedgeRetract` | 5 | Iterated Smash-Wedge Doubling and Binomial Smash-Power Retracts |
| `SoftGrpCat/Basic` | 80 | Soft Sets, Soft Groups, Morphisms, and Soft Products |
| `TaylorTower` | 12 | Goodwillie Taylor Towers, Homogeneous Layers, and the Quadratic Tensor-Square Witness |
| `TopologicalGroup` | 103 | Monoidal Fundamental Groupoids and Homotopy Groups of Topological Groups |
| `VisualBoundaryCech` | 9 | Unconditional Visual-Boundary Čech Isomorphism for Proper $\mathrm{CAT}(0)$ Spaces |
| `WhiteheadDomination` | 9 | Whitehead's Theorem for Spaces Homotopy Dominated by Spaces of CW Type |
| `WhiteheadProduct` | 34 | Whitehead Products and Vanishing on H-Spaces |

### Vertical Concatenation of Cube Pair Maps and Collar-Slide Multiplicativity

`PaperLib.AlgebraicTopology.Homotopy.RelativePairConcat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/RelativePairConcat.lean) · 10 public theorems · 7 definitions · 1,050 lines

For continuous maps `A, C : C(I × (I^N), Y)` sending the relative cube boundary `Cube.prodBoundary N` into a subspace `B ⊆ Y` and agreeing along `A (1, w) = C (0, w)` for all `w : I^N`, `TauCeti.cubeVertTrans A C hglue` concatenates `A` and `C` along the distinguished relative interval coordinate `I` (running `A` on `[0, 1/2]` and `C` on `[1/2, 1]`), dual to `TauCeti.cubeTransAt` which concatenates along a group coordinate `j : N`.

**Main declarations**

- `TauCeti.cubeVertTrans`, `TauCeti.cubeVertTrans_def`, `TauCeti.cubeVertTrans_apply_of_le`, `TauCeti.cubeVertTrans_apply_of_gt`, `TauCeti.mapsTo_cubeVertTrans`, `TauCeti.homotopicWith_cubeVertTrans`: vertical concatenation along the distinguished relative coordinate `I` and homotopy congruence through maps of pairs.
- `TauCeti.RelHomotopyGroup.mul_comm_of_simplyConnected`, `TauCeti.RelHomotopyGroup.commGroupOfSimplyConnected`: commutativity of `RelHomotopyGroup (Fin (d + 1)) ⟨TopPair.ofSubset B, b⟩` for simply connected `B` in all degrees `d + 2 ≥ 2`.
- `TauCeti.RelHomotopyGroup.pairClass_cubeVertTrans`, `TauCeti.RelHomotopyGroup.pairClass_cubeVertTrans_eq_mul`: multiplicativity of `pairClass` under vertical concatenation along `I`.
- `TauCeti.RelHomotopyGroup.exists_nontrivial_sphere_pairClass_cubeVertTrans`: `[Nontrivial]` positive witness on `(S^{d+2}, {N})` where doubling along `cubeVertTrans` strictly changes the nontrivial generator class.

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Relative Pair Transfer, Mayer–Vietoris Splittings, and Disk-Boundary Vanishing

`PaperLib.AlgebraicTopology.Homotopy.RelativePairObstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/RelativePairObstruction.lean) · 27 public theorems · 12 definitions · 1,182 lines

Under standard Lean axioms, this module develops three general tools for topological pairs `(X, A)` and nested subspaces `A ⊆ U ⊆ X`:

1. **Homotopy, homology, and Hurewicz transfer across subspace equivalences**: A strong deformation retraction of `U` onto `A` yields a homotopy equivalence `A ≃ₕ U` whose forward map is the subset inclusion `A ↪ U` (`exists_homotopyEquiv_inclusion_of_isStrongDeformationRetract`). Whenever `A ↪ U` is a weak homotopy equivalence (respectively, the forward map of a homotopy equivalence `A ≃ₕ U`), the pair inclusion `(X, A) ⟶ (X, U)` induces bijections on relative homotopy groups and preserves triviality in all degrees (`bijective_relHomotopyGroupMap_of_isWeakHomotopyEquivalence`, `subsingleton_relHomotopyGroup_of_isWeakHomotopyEquivalence`), induces isomorphisms on relative singular homology and cohomology (`isIso_singularHomologyMap_of_homotopyEquiv_subset`, `isIso_singularCohomologyMap_of_homotopyEquiv_subset`), and transfers the hypotheses and canonical bijectivity of the relative Hurewicz homomorphism in every degree `d ≥ 2` (`relativeHurewicz_of_homotopyEquiv_subset`, `relHurewiczAddEquivOfHomotopyEquivSubset`).
2. **Mayer–Vietoris cohomology exactness and vanishing-intersection splittings**: Using the canonical singular cohomology restriction map `mayerVietorisRestriction` and difference map `mayerVietorisDifference`, `MayerVietorisExact A B R k M q` records four-term Mayer–Vietoris exactness for subsets `A, B ⊆ X` (including exactness at `H^{q-1}(A ∩ B)` and `H^q(A ∪ B)` for `q ≥ 1`, and injectivity of restriction at `q = 0`). This holds unconditionally whenever `A` and `B` are open in `A ∪ B` (`mayerVietorisExact_of_isOpen`). When `H^{q-1}(A ∩ B)` (for `q ≠ 0`) and `H^q(A ∩ B)` vanish, the canonical restriction map is an isomorphism `H^q(A ∪ B) ≃+ H^q(A) × H^q(B)` (`bijective_mayerVietorisRestriction_of_inter_subsingleton`, `mayerVietorisRestrictionEquiv`), yielding finite-union product splittings `H^q(⋃ α ∈ S, strata α) ≃+ (↥S → G)` by induction (`singularCohomology_biUnion_addEquiv_pi`).
3. **Disk-boundary vanishing, forward pullback vanishing, and Kronecker linear independence**: The boundary sphere `S^d` of a continuous `(d + 1)`-disk `Φ : D^{d+1} ⟶ X` vanishes in `H_d(X, B; R)` (`diskBoundary_singularHomologyMap_eq_zero_of_extension`), so any finite family of relative disk-pair classes summing to `[S^d] ∈ H_d(S^d, φ⁻¹(U); ULift ℤ)` pushes forward to zero in `H_d(X, U; ULift ℤ)` and lifts to zero in `π_d(X, A, b)` along the canonical relative Hurewicz isomorphism (`sum_relHomologyClassOfDiskMap_eq_zero_of_disk_extension`, `sum_lift_relHomologyClassOfDiskMap_eq_zero_of_disk_extension`). Contravariantly, pulling back a relative cohomology class along a map homotopic into `A` kills `π_{X,A}^*(w)` (`singularCohomologyMap_singularCohomologyπ_eq_zero_of_homotopic_range_subset`), and Kronecker duality against homology classes implies `k`-linear independence in `H^d(P; R, M)` (`linearIndependent_of_singularKronecker_eq_ite`).

**Main declarations**

- All public declarations live in `namespace PaperLib.AlgebraicTopology`:
- `ofSubsetInclusion`, `exists_homotopyEquiv_inclusion_of_isStrongDeformationRetract`, `bijective_relHomotopyGroupMap_of_isWeakHomotopyEquivalence`, `subsingleton_relHomotopyGroup_zero_of_isWeakHomotopyEquivalence`, `subsingleton_relHomotopyGroup_of_isWeakHomotopyEquivalence`, `isIso_singularHomologyMap_of_homotopyEquiv_subset`, `isIso_singularCohomologyMap_of_homotopyEquiv_subset`, `relativeHurewicz_of_homotopyEquiv_subset`, `relHurewiczAddEquivOfHomotopyEquivSubset`.
- `mayerVietorisRestriction`, `mayerVietorisDifference`, `MayerVietorisExact`, `mayerVietorisExact_of_isOpen`, `mayerVietorisExact_of_isOpen_ambient`, `bijective_mayerVietorisRestriction_of_inter_subsingleton`, `mayerVietorisRestrictionEquiv`, `singularCohomology_union_addEquiv_of_inter_subsingleton`, `singularCohomology_biUnion_addEquiv_pi`.
- `diskBoundary_singularHomologyMap_eq_zero_of_extension`, `relHomologyClassOfDiskMap`, `sum_relHomologyClassOfDiskMap_eq_zero_of_disk_extension`, `sum_lift_relHomologyClassOfDiskMap_eq_zero_of_disk_extension`, `singularCohomologyMap_singularCohomologyπ_eq_zero_of_homotopic_range_subset`, `linearIndependent_of_singularKronecker_eq_ite`, `linearIndependent_of_singularKronecker_ulift_eq_ite`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Davis & Kirk 2001](https://doi.org/10.1090/gsm/035), *Lecture Notes in Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Splitting of Homotopy Groups for Retracts

`PaperLib.AlgebraicTopology.Homotopy.RetractSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/RetractSplitting.lean) · 13 public theorems · 4 definitions · 338 lines

Let $X = (X, A, a_0)$ be a based topological pair (`TauCeti.BasedTopPair`) admitting a continuous retraction $r : X \to A$ satisfying $r(i(a)) = a$ for all $a \in A$, where $i : A \hookrightarrow X$ is the subspace embedding. From the long exact homotopy sequence of the pair $(X, A, a_0)$ we prove:

1. In every degree (for any index type `N`, including `N = Empty` for `π_0`), the induced map $i_* : \pi_N(A, a_0) \to \pi_N(X, a_0)$ is injective (`RelHomotopyGroup.injective_homotopyGroupMap_of_retract`), the connecting map $\partial : \pi_{N+1}(X, A, a_0) \to \pi_N(A, a_0)$ is constant (`RelHomotopyGroup.boundary_eq_const_of_retract`), and $j_* : \pi_{N+1}(X, a_0) \to \pi_{N+1}(X, A, a_0)$ is surjective (`RelHomotopyGroup.surjective_ofHomotopyGroup_of_retract`).
2. In group degrees `[DecidableEq N] [Nonempty N]` (i.e., $n = |N| + 1 \ge 2$), the boundary homomorphism vanishes (`RelHomotopyGroup.boundaryHom_eq_one_of_retract`), the relative homotopy group $\pi_{N+1}(X, A, a_0)$ is automatically abelian (`RelHomotopyGroup.mul_comm_of_retract`), and the homomorphism $(j_*, r_*) : \pi_{N+1}(X, a_0) \to \pi_{N+1}(X, A, a_0) \times \pi_{N+1}(A, a_0)$ is a group isomorphism (`RelHomotopyGroup.retractMulEquiv`).
3. Specializing to a subspace $A \subseteq X$ with $x_0 \in A$ and $n \ge 2$ via `Fin n ≃ Option (Fin (n - 1))`, we obtain `RelHomotopyGroup.retractSubsetMulEquiv` and the bundled splitting theorem `RelHomotopyGroup.retract_homotopyGroup_splitting`.

**Main declarations**

- `RelHomotopyGroup.injective_homotopyGroupMap_of_retract`: injectivity of $i_*$ in every degree.
- `RelHomotopyGroup.boundary_eq_const_of_retract`, `RelHomotopyGroup.boundaryHom_eq_one_of_retract`: vanishing of the boundary map $\partial$.
- `RelHomotopyGroup.surjective_ofHomotopyGroup_of_retract`: surjectivity of $j_*$.
- `RelHomotopyGroup.mul_comm_of_retract`: commutativity of $\pi_{N+1}(X, A, a_0)$ for a retract pair (even when $|N| = 1$).
- `RelHomotopyGroup.retractMulEquiv`, `RelHomotopyGroup.retractMulEquiv_def`, `RelHomotopyGroup.retractMulEquiv_apply`, `RelHomotopyGroup.retractMulEquiv_map_incl`, `RelHomotopyGroup.retractMulEquiv_symm_one_left`: canonical isomorphism $\pi_{N+1}(X, a_0) \cong \pi_{N+1}(X, A, a_0) \times \pi_{N+1}(A, a_0)$ and its API.
- `RelHomotopyGroup.basedPairOfSubset`, `RelHomotopyGroup.finEquivOptionPred`, `RelHomotopyGroup.retractSubsetMulEquiv`, `RelHomotopyGroup.retract_homotopyGroup_splitting`: subspace splitting for $n \ge 2$.
- `RelHomotopyGroup.retract_homotopyGroup_splitting_boolProd`, `RelHomotopyGroup.not_injective_homotopyGroupMap_unitInterval_endpoints`, `RelHomotopyGroup.not_exists_retract_unitInterval_endpoints`: positive and negative witnesses.

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Cofibration--Fibration Retraction Comparison and Counterexample to the Unrestricted Converse

`PaperLib.AlgebraicTopology.Homotopy.RetractionComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/RetractionComparison.lean) · 4 public theorems · 0 definitions · 297 lines

Building on the Barratt--Puppe orbit exactness and pointed monodromy action in `PaperLib.AlgebraicTopology.Homotopy.FiberMonodromy`, this module establishes:

- `TauCeti.PointedHomotopySet.mapLeft_fiberIncl_eq_of_mapRight_proj_eq_of_exact`: non-abelian abstract cofibration--fibration retraction comparison.
- `TauCeti.ReducedMappingCone.comp_proj_eq_of_comp_fiberProj_eq`: concrete topological retraction comparison for `A → X → C_* a` and `Fib_*(p) → E → B`.
- `TauCeti.ReducedMappingCone.comp_proj_eq_iff_comp_fiberProj_eq_of_injective`: sharp repaired bidirectional equivalence under fiber-reflection.
- `TauCeti.exists_counterexample_retraction_comparison_converse`: explicit topological counterexample on `(PUnit, Circle)` refuting the unrestricted converse.

**Public declarations** (extracted from source; the module docstring lists none)

`PointedHomotopySet.mapLeft_fiberIncl_eq_of_mapRight_proj_eq_of_exact`, `ReducedMappingCone.comp_proj_eq_of_comp_fiberProj_eq`, `ReducedMappingCone.comp_proj_eq_iff_comp_fiberProj_eq_of_injective`, `exists_counterexample_retraction_comparison_converse`

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Arkowitz 2011](https://doi.org/10.1007/978-1-4419-7329-0), *Introduction to Homotopy Theory*; [Cornea, Lupton, Oprea & Tanré 2003](https://doi.org/10.1090/surv/103), *Lusternik-Schnirelmann Category*; [Puppe 1958](https://doi.org/10.1007/bf01187411), *Homotopiemengen und ihre induzierten Abbildungen. I*


### The Samelson Bracket, Graded Samelson Product, and Non-Abelian Witnesses

`PaperLib.AlgebraicTopology.Homotopy.SamelsonProduct.Bracket` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SamelsonProduct/Bracket.lean) · 46 public theorems · 4 definitions · 695 lines

Two generalized loops `p : Ω^ M G 1` and `q : Ω^ N G 1` in a topological group `G` determine the Samelson commutator loop `t ↦ p (t ∘ Sum.inl) * q (t ∘ Sum.inr) * (p (t ∘ Sum.inl))⁻¹ * (q (t ∘ Sum.inr))⁻¹` in `Ω^ (M ⊕ N) G 1`, descending to `PaperLib.HomotopyGroup.samelsonBracket` and, via `finSumFinEquiv`, the graded Samelson product `PaperLib.HomotopyGroup.samelsonProduct (p q : ℕ) : π_ p G 1 → π_ q G 1 → π_ (p + q) G 1`.

**Main definitions**

- `PaperLib.GenLoop.samelsonLoop`: the Samelson commutator loop in `Ω^ (M ⊕ N) G 1`.
- `PaperLib.HomotopyGroup.samelsonBracket`: the indexed Samelson commutator bracket on `HomotopyGroup M G 1 × HomotopyGroup N G 1 → HomotopyGroup (M ⊕ N) G 1`.
- `PaperLib.HomotopyGroup.samelsonProduct`: the graded Samelson product `π_ p G 1 → π_ q G 1 → π_ (p + q) G 1`.
- `PaperLib.HomotopyGroup.samelsonProductAddHom`: the positive-degree graded Samelson product packaged as a bilinear `AddMonoidHom` on `Additive (π_ p G 1)`.

**Main results**

- `PaperLib.GenLoop.Homotopic.samelsonLoop`, `PaperLib.GenLoop.map_samelsonLoop`, `PaperLib.GenLoop.congr_sumComm_samelsonLoop`, `PaperLib.GenLoop.samelsonLoop_transAt_left`, `PaperLib.GenLoop.samelsonLoop_transAt_right`: homotopy invariance, naturality, coordinate-swap inversion, and strict directional concatenation distributivity for `samelsonLoop`.
- `PaperLib.HomotopyGroup.map_samelsonBracket`, `PaperLib.HomotopyGroup.map_samelsonProduct`, `PaperLib.HomotopyGroup.samelsonBracket_eq_const_of_mul_comm`, `PaperLib.HomotopyGroup.samelsonBracket_eq_const_of_mul_homotopic`, `PaperLib.HomotopyGroup.samelsonProduct_eq_const_of_mul_homotopic`: naturality and vanishing under strict or free homotopy commutativity of `G`.
- `PaperLib.HomotopyGroup.samelsonBracket_mul_left`, `PaperLib.HomotopyGroup.samelsonBracket_mul_right`, `PaperLib.HomotopyGroup.samelsonProduct_mul_left`, `PaperLib.HomotopyGroup.samelsonProduct_mul_right`: positive-degree multiplicativity in both arguments.
- `PaperLib.HomotopyGroup.congrEquiv_sumComm_samelsonBracket`, `PaperLib.HomotopyGroup.congrEquiv_samelsonProduct_comm`: indexed skew-symmetry and graded anticommutativity with sign exponent `(-1 : ℤ) ^ (p * q + 1)`.
- `PaperLib.HomotopyGroup.pi0EquivZerothHomotopy_samelsonProduct`, `PaperLib.HomotopyGroup.samelsonProduct_circle_eq_const`, `PaperLib.HomotopyGroup.samelsonProduct_multiplicative_int_eq_const`, `PaperLib.HomotopyGroup.samelsonProduct_zero_perm_fin3_ne_const`, `PaperLib.HomotopyGroup.not_mul_homotopic_perm_fin3`: degree-zero commutator formula, vanishing on `Circle` and `Multiplicative ℤ`, and non-abelian obstruction on `Equiv.Perm (Fin 3)`.

**Sources**: Hatcher 2002, *Algebraic topology*


### Cube-Coordinate Permutation Signs, Pointwise Homotopy Groups, and Eckmann--Hilton Agreement

`PaperLib.AlgebraicTopology.Homotopy.SamelsonProduct.Pointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SamelsonProduct/Pointwise.lean) · 39 public theorems · 15 definitions · 643 lines

On an arbitrary pointed topological space `(X, x₀)`, permuting the cube coordinates of a finite nonempty index type `N` by `π : Equiv.Perm N` acts on `HomotopyGroup N X x₀` by raising homotopy classes to the sign `Equiv.Perm.sign π ∈ {±1}` (`HomotopyGroup.congrEquiv_perm`), established via a clamped two-plane quarter-turn homotopy on `I × I` (`HomotopyGroup.congrEquiv_swap`).

**Main declarations**

- `HomotopyGroup.congrEquiv_refl`, `HomotopyGroup.congrEquiv_trans`, `HomotopyGroup.congrEquiv_swap`, `HomotopyGroup.congrEquiv_perm`: functoriality of cube reindexing and the cube-coordinate permutation sign law.
- `GenLoop.pointwiseMul`, `GenLoop.pointwiseInv`, `GenLoop.pointwiseGroup`, `GenLoop.pointwiseMul_transAt`: pointwise group operations on `Ω^ N G 1` and strict distributivity over cubical concatenation `GenLoop.transAt`.
- `ZerothHomotopy.topologicalMul`, `ZerothHomotopy.topologicalInv`, `ZerothHomotopy.topologicalGroup`: induced group structure on `ZerothHomotopy G`.
- `HomotopyGroup.pointwiseMul`, `HomotopyGroup.pointwiseInv`, `HomotopyGroup.pointwiseGroup`, `HomotopyGroup.pointwiseMulEquivZerothHomotopyOfIsEmpty`, `HomotopyGroup.pi0PointwiseMulEquivZerothHomotopy`: induced pointwise group structure on `HomotopyGroup N G 1` and degree-zero multiplicative equivalence with `ZerothHomotopy G`.
- `HomotopyGroup.pointwiseMul_eq_mul`, `HomotopyGroup.pointwiseInv_eq_inv`, `HomotopyGroup.pointwiseGroup_eq_group`, `HomotopyGroup.mul_comm_of_topologicalGroup`, `HomotopyGroup.commGroupOfTopologicalGroup`, `HomotopyGroup.pi1CommGroupOfTopologicalGroup`: Eckmann--Hilton coincidence and commutativity of `HomotopyGroup N G 1` and `π_ 1 G 1`.

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Arkowitz 2011](https://doi.org/10.1007/978-1-4419-7329-0), *Introduction to Homotopy Theory*; [Eckmann & Hilton 1962](https://doi.org/10.1007/bf01451367), *Group-like structures in general categories I multiplications and comultiplications*; [Samelson 1953](https://doi.org/10.2307/2372549), *A Connection Between the Whitehead and the Pontryagin Product*


### `n`-Simple Topological Spaces, Permanence, and Path-Independent Basepoint Transport

`PaperLib.AlgebraicTopology.Homotopy.SimpleSpace.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SimpleSpace/Basic.lean) · 56 public theorems · 7 definitions · 679 lines

On a topological space `X`, transporting a generalized loop along a path `γ : Path x₀ x₁` defines a basepoint-change bijection `TauCeti.homotopyGroupTransport γ : HomotopyGroup N X x₀ → HomotopyGroup N X x₁` (a group isomorphism `TauCeti.homotopyGroupMulEquivOfPath γ` when `N` is nonempty) that in general depends on the homotopy class of `γ`. At a single basepoint `x₀`, loops give the monodromy action of `FundamentalGroup X x₀` on `HomotopyGroup N X x₀`.

**Main declarations**

- `TopologicalSpace.IsSimpleAt`, `TopologicalSpace.IsNSimpleAt`, `TopologicalSpace.IsNSimple`, `TopologicalSpace.IsHomotopySimple`: local and global simplicity predicates on topological spaces.
- `TopologicalSpace.isNSimple_zero`, `TopologicalSpace.isNSimpleAt_one_iff_mul_comm`, `TopologicalSpace.commGroupFundamentalGroupOfIsNSimpleAtOne`, `TopologicalSpace.isHomotopySimple_of_simplyConnectedSpace`: low-dimensional and simply connected characterizations.
- `Joined.isSimpleAt_iff`, `Joined.isNSimpleAt_iff`, `TopologicalSpace.isNSimple_iff_isNSimpleAt`, `TopologicalSpace.IsNSimple.prod`, `TopologicalSpace.IsNSimple.pi`, `TopologicalSpace.IsNSimple.of_retract`, `Homeomorph.isNSimple_iff`, `ContinuousMap.HomotopyEquiv.isNSimple_iff`, `ContinuousMap.IsWeakHomotopyEquivalence.isNSimple_iff`, `ContinuousMap.IsWeakHomotopyEquivalence.isHomotopySimple_iff`: path-component invariance and categorical permanence.
- `TopologicalSpace.isNSimple_iff_forall_path_homotopyGroupTransport_eq`, `TopologicalSpace.IsNSimple.existsUnique_homotopyGroupMulEquiv`, `TopologicalSpace.IsNSimple.homotopyGroupMulEquiv`, `TopologicalSpace.IsNSimple.homotopyGroupMulEquiv_eq_of_path`, `TopologicalSpace.IsNSimple.homotopyGroupMulEquiv_refl`, `TopologicalSpace.IsNSimple.homotopyGroupMulEquiv_symm`, `TopologicalSpace.IsNSimple.homotopyGroupMulEquiv_trans`: path-independence of basepoint transport and canonical isomorphism `π_ n X x₀ ≃* π_ n X x₁`.

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*


### Free Homotopy Classes, H-Space Simplicity, and Separation Witnesses

`PaperLib.AlgebraicTopology.Homotopy.SimpleSpace.FreeHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SimpleSpace/FreeHomotopy.lean) · 44 public theorems · 8 definitions · 602 lines

Building on `PaperLib.AlgebraicTopology.Homotopy.SimpleSpace.Basic`, this module develops the free-homotopy characterization of `n`-simple spaces, simplicity of topological H-spaces and topological groups, and `[Nontrivial]` separation witnesses:

1. **Free sphere homotopy classes (`ContinuousMap.FreeHomotopySet`, `HomotopyGroup.toFreeSphere`)**: the set `[B, X]` of free homotopy classes of continuous maps `C(B, X)` and the basepoint-forgetting map `π_ n X x₀ → [Sⁿ, X]`, whose fibers are precisely the `FundamentalGroup X x₀`-orbits, which is surjective when `X` is path-connected (`n ≥ 1`), and which is injective (hence bijective on path-connected `X`) if and only if `X` is `n`-simple at `x₀` (`TopologicalSpace.IsNSimpleAt.freeSphereEquiv`);
2. **H-space and topological-group simplicity and separation witnesses**: every `HSpace X` is `N`-simple at `HSpace.e`, hence path-connected H-spaces and arbitrary topological groups are homotopy-simple; `Circle × Circle` is a `[Nontrivial]` homotopy-simple space that is not simply connected, while the figure-eight wedge sum `S¹ ∨ S¹` is a `[Nontrivial]` path-connected space that is neither `1`-simple nor homotopy-simple and admits no `HSpace` structure.

**Main declarations**

- `ContinuousMap.freeHomotopySetoid`, `ContinuousMap.FreeHomotopySet`, `ContinuousMap.FreeHomotopySet.mk`, `ContinuousMap.FreeHomotopySet.mapLeft`, `ContinuousMap.FreeHomotopySet.mapRight`, `ContinuousMap.HomotopyEquiv.freeHomotopySetCongr`, `HomotopyGroup.toFreeSphere`, `HomotopyGroup.toFreeSphere_eq_iff_mem_orbit`, `HomotopyGroup.surjective_toFreeSphere`, `HomotopyGroup.injective_toFreeSphere_iff_isNSimpleAt`, `HomotopyGroup.bijective_toFreeSphere_iff_isNSimpleAt`, `TopologicalSpace.IsNSimpleAt.freeSphereEquiv`: free homotopy classes and orbit/simplicity correspondence for `[Sⁿ, X]`.
- `HSpace.isSimpleAt_e`, `HSpace.isNSimpleAt_e`, `HSpace.isNSimple`, `HSpace.isHomotopySimple`, `IsTopologicalGroup.isSimpleAt`, `IsTopologicalGroup.isHomotopySimple`, `TopologicalSpace.isHomotopySimple_and_not_simplyConnectedSpace_circle_prod_circle`, `TauCeti.not_isNSimple_one_wedgeSum_circle_fin_two`, `TauCeti.not_isHomotopySimple_wedgeSum_circle_fin_two`, `TauCeti.not_isHomotopySimple_and_isEmpty_hSpace_wedgeSum_circle_fin_two`: H-space simplicity and `[Nontrivial]` separation witnesses.

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Spanier 1981](https://doi.org/10.1007/978-1-4684-9322-1), *Algebraic Topology*; [Eckmann & Hilton 1962](https://doi.org/10.1007/bf01451367), *Group-like structures in general categories I multiplications and comultiplications*


### Singular Cubical Chains, Kan Cubical Sets, Prism Homotopies, and Box-Category Kan Filling

`PaperLib.AlgebraicTopology.Homotopy.SingularKanChains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SingularKanChains.lean) · 84 public theorems · 34 definitions · 1,362 lines

Bridges abstract cubical sets (`KanCubicalSet`, `BoxHom`, `ZigZagHom`, `CubicalHomotopyRel`, `combPi`) with singular cubical chains (`TauCeti.SingularCube`, `TauCeti.CubicalChain`).

**Main definitions and results**

- `unitCubeHomeomorph`, `singularCubeEquivKanObj`, `tauCetiSingularCubicalSet`, `tauCetiSingularIsoKan`: homeomorphism $[0, 1]^n \simeq_{\mathrm{top}} [-1, 1]^n$ and `tauCetiSingularCubicalSet X ≅ singularCubicalSet X`.
- `KanCubicalChain`, `kanBoundary`, `kanChainComplex`, `cubeSign_faceBoundary_sq_zero`: cubical chain complex with $\partial_n \circ \partial_{n+1} = 0$.
- `singularKanChainEquiv`, `kanCubicalToCubicalChainMap`: chain-level equivalence and transfer.
- `kanHomotopyPrism`, `cubicalHomotopyRelChainHomotopy`, `cubicalMapHomotopicRel_homologyMap_eq`: prism chain homotopy and homology invariance.
- `zigZagPiMap`, `zigZagPostComp`, `zigZagHom_combPi_naturality`: $\pi_{n+1}$-naturality.
- `boxHomAct`, `standardCubeHomEquiv`, `standardHorn`, `standardBoundary`, `boxHom_kanFilling_boundary_lift`, `isKanFibration_iff_standardHorn_lift`: box-category action, cubical Yoneda bijection, and Kan fibration characterization via standard horn lifting.

**Literature-linked results**

- *theorem, exact match* — Cubical `∂² = 0`, chain equivalence with singular cubical chains, and horn-extension characterizations of Kan cubical sets and Kan fibrations. (4 declarations; Kan 1955; Massey 1980; Serre 1951)

**Sources**: [Kan 1955](https://doi.org/10.1073/pnas.41.12.1092), *Abstract homotopy. I*; [Massey 1980](https://doi.org/10.1007/978-1-4684-9231-6), *Singular Homology Theory*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*


### Point-Set Smash Products, Iterated Suspensions, and Smash Powers

`PaperLib.AlgebraicTopology.Homotopy.SmashProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SmashProduct.lean) · 68 public theorems · 55 definitions · 1,090 lines

Point-set smash products `TauCeti.SmashProduct X x₀ Y y₀` (`X ∧ Y`), Hausdorff closed collapses (`t2Space_quotient_collapse_closed`), `CompactSpace` and `T2Space` instances, canonical pointed homeomorphisms (symmetry, `S⁰` units, associativity, suspension compatibility, wedge distributivity), iterated reduced suspensions `TauCeti.IterReducedSuspension`, and smash powers `TauCeti.SmashPow`.

**Public declarations** (extracted from source; the module docstring lists none)

`t2Space_quotient_collapse_closed`, `SmashProduct.setoid`, `SmashProduct.setoid_iff`, `SmashProduct`, `basepoint`, `mk`, `isQuotientMap_mk`, `mk_surjective`, `mk_eq_mk_iff`, `mk_basepoint_left`, `mk_basepoint_right`, `mk_eq_basepoint_iff`, `ind`, `lift`, `lift_mk`, `lift_basepoint`, `hom_ext`, `liftProd`, `liftProd_mk`, `liftProd_basepoint`, `map`, `map_mk`, `map_basepoint`, `map_id`, `map_comp`, `map_homotopicRel`, `congrHomeomorph`, `congrHomeomorph_mk`, `congrHomeomorph_basepoint`, `nontrivial_bool`, `WedgeSum.congrHomeomorph`, `WedgeSum.congrHomeomorph_incl`, `WedgeSum.congrHomeomorph_base`, `congrHomeomorph`, `congrHomeomorph_mk`, `congrHomeomorph_basepoint`, `wedgeHomeomorph`, `wedgeHomeomorph_mk_incl`, `wedgeHomeomorph_basepoint`, `commHomeomorph` …

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [tom Dieck 2008](https://doi.org/10.4171/048), *Algebraic Topology*; [Bredon 1993](https://doi.org/10.1007/978-1-4757-6848-0), *Topology and Geometry*


### Iterated Smash-Wedge Doubling and Binomial Smash-Power Retracts

`PaperLib.AlgebraicTopology.Homotopy.SmashWedgeRetract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SmashWedgeRetract.lean) · 5 public theorems · 2 definitions · 366 lines

Point-set iterated smash-wedge doubling and binomial splitting theorems on compact Hausdorff pointed spaces `(Y, y₀)`.

**Main declarations**

- `TauCeti.iteratedWedgeSmashPowRetract`: if `⋁_{Fin c} Σ^d Y` is a pointed homotopy retract of `Σ^a (Y^{\wedge (m + 1)})`, then `⋁_{Fin (c^s)} Σ^{s * d} Y` is a pointed homotopy retract of `Σ^{s * a} (Y^{\wedge (s * m + 1)})`.
- `TauCeti.iteratedShiftedWedgeSmashPowRetract`: non-uniform shift family version for `⋁_{i : Fin r} Σ^{d i} P ↪ P^{\wedge (m + 1)}`.
- `TauCeti.binomialSmashPowRetract` & `TauCeti.binomialSmashPowRetract_of_le`: binomial splitting extracting `Nat.choose (j + k) j` summands of `Σ^{j * d₁ + k * d₂} P` from `P^{\wedge ((j + k) * m + 1)}`.
- `TauCeti.iteratedWedgeSmashPowRetract_hasAddRetract`: degree-`n` homotopy abelian group retract corollary combining `iteratedWedgeSmashPowRetract` with `hasAddRetract_fin_homotopyAbGroup_wedge`.

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Arkowitz 2011](https://doi.org/10.1007/978-1-4419-7329-0), *Introduction to Homotopy Theory*; [James 1955](https://doi.org/10.2307/2007107), *Reduced Product Spaces*


### Soft Sets, Soft Groups, Morphisms, and Soft Products

`PaperLib.AlgebraicTopology.Homotopy.SoftGrpCat.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/SoftGrpCat/Basic.lean) · 80 public theorems · 22 definitions · 771 lines

This module develops the foundational theory of Molodtsov soft sets, soft subsets, Aktaş–Çağman soft groups, bundled soft group objects, soft group homomorphisms and isomorphisms, and binary and finite soft products, all verified under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `SoftGroup.SoftSet`: a soft set `(F, A)` over a universe `U` with parameter subset `A ⊆ E` and set-valued approximation map `F : A → Set U`.
- `SoftGroup.SoftSet.IsSoftSubset`: the soft subset relation `(F, A) ⊑ (G, B)`.
- `SoftGroup.SoftSet.IsSoftGroup`: predicate that every approximation `F(a)` of a soft set over a group `G` is the carrier of a subgroup of `G`.
- `SoftGroup.SoftGrpCat`: bundled soft groups `(F, A)_G`, equipped with conversions to and from `SoftSet` (`SoftGrpCat.mkOf`, `SoftGrpCat.approxSet`, `SoftGrpCat.toSoftSet`, `SoftGrpCat.restrictSoftSet`, `SoftGrpCat.restrict`, `SoftSet.toSoftGrpCat`).
- `SoftGroup.IsTrivialSoftGroup` and `SoftGroup.IsCompletelySoftGroup`: trivial (`F(x) = {1}`) and completely soft (`F(x) = G`) groups.
- `SoftGroup.IsSoftGroupHom` and `SoftGroup.SoftGroupHom`: unbundled power-set diagram predicate and bundled morphisms `(f, p) : (F, A)_G → (H, B)_K`, together with `SoftGroupHom.id` and `SoftGroupHom.comp`.
- `SoftGroup.SoftGroupHom.IsSoftGroupIso`, `SoftGroup.SoftGroupHom.invOfIso`, and `SoftGroup.AreSoftGroupIso`: soft group isomorphisms, explicit two-sided inverses, and the isomorphism relation.
- `SoftGroup.softProd` and `SoftGroup.finSoftProd`: binary and finite `n`-fold soft products of soft groups.

**Main results**

- `SoftGroup.SoftSet.instPartialOrder`: partial order structure on soft sets induced by `SoftSet.IsSoftSubset`.
- `SoftGroup.IsSoftGroupHom.comp`, `SoftGroup.SoftGroupHom.comp_assoc`, `SoftGroup.SoftGroupHom.id_comp`, `SoftGroup.SoftGroupHom.comp_id`: closure under composition and category laws for soft group homomorphisms.
- `SoftGroup.SoftGroupHom.invOfIso_comp`, `SoftGroup.SoftGroupHom.comp_invOfIso`, `SoftGroup.SoftGroupHom.isSoftGroupIso_invOfIso`: two-sided invertibility of soft group isomorphisms.
- `SoftGroup.AreSoftGroupIso.refl`, `SoftGroup.AreSoftGroupIso.symm`, `SoftGroup.AreSoftGroupIso.trans`: soft group isomorphism is an equivalence relation.
- `SoftGroup.AreSoftGroupIso.isTrivialSoftGroup_iff`, `SoftGroup.AreSoftGroupIso.isCompletelySoftGroup_iff`: invariance of triviality and completeness under soft group isomorphism.
- `SoftGroup.not_isCompletelySoftGroup_of_isTrivialSoftGroup`, `SoftGroup.not_isTrivialSoftGroup_of_isCompletelySoftGroup`, `SoftGroup.exists_trivial_and_completely_not_iso`: mutual exclusivity and non-isomorphism of trivial and completely soft groups over nontrivial groups with nonempty parameter types.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Riehl 2017](https://math.jhu.edu/~eriehl/context.pdf), *Category theory in context*; [Molodtsov 1999](https://doi.org/10.1016/s0898-1221(99)00056-5), *Soft set theory—First results*; [Aktaş & Çağman 2007](https://doi.org/10.1016/j.ins.2006.12.008), *Soft sets and soft groups*


### Goodwillie Taylor Towers, Homogeneous Layers, and the Quadratic Tensor-Square Witness

`PaperLib.AlgebraicTopology.Homotopy.TaylorTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/TaylorTower.lean) · 12 public theorems · 23 definitions · 1,287 lines

This module establishes closure of `n`-excisive functors under limits and colimits, and builds Goodwillie's elementary excision operator $T_n F$, universal `n`-excisive Taylor approximation $P_n F$ (which stabilizes at $T_n F$ in this additive-to-abelian setting), Taylor-tower transition morphisms $q_n : P_{n+1} F \to P_n F$, `n`-homogeneous functors, `n`-th homogeneous fiber layers $D_n F = \ker(P_n F \to P_{n-1} F)$, and the canonical quadratic tensor-square functor $Q_R(M) = M \otimes_R M$ on `ModuleCat.{u} R`.

**Main declarations**

- `GoodwillieCalculus.isExcisive_limits_and_filteredColimits`: `n`-excisive functors are closed under all existing limits and colimits in the target abelian category.
- `GoodwillieCalculus.goodwillieStep`, `GoodwillieCalculus.toGoodwillieStep`: elementary excision operator $T_n F$ and natural transformation $t_n F : F \to T_n F$.
- `GoodwillieCalculus.taylorApprox`, `GoodwillieCalculus.toTaylorApprox`, `GoodwillieCalculus.taylorTowerProj`: universal `n`-excisive Taylor approximation $P_n F$, reflection $p_n F : F \to P_n F$, and tower projection $q_n : P_{n+1} F \to P_n F$.
- `GoodwillieCalculus.IsHomogeneous`, `GoodwillieCalculus.homogeneousLayer`: `n`-homogeneous functors and `n`-th fiber layer $D_n F$.
- `GoodwillieCalculus.taylorApprox_universal`: universal left-reflection property of $P_n F$ into `n`-excisive functors.
- `GoodwillieCalculus.homogeneousLayer_isHomogeneous`: over any `ℚ`-linear abelian target category, every fiber layer $D_n F$ is `n`-homogeneous.
- `GoodwillieCalculus.tensorSquareFunctor`, `GoodwillieCalculus.tensorSquare_isTwoExcisive_not_oneExcisive`: over every nontrivial commutative ring `R`, `tensorSquareFunctor R` is reduced, `2`-excisive, and not `1`-excisive.

**Sources**: [Munson & Volić 2015](https://doi.org/10.1017/cbo9781139343329), *Cubical Homotopy Theory*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Goodwillie 1990](https://doi.org/10.1007/bf00534191), *Calculus I: The first derivative of pseudoisotopy theory*; [Goodwillie 1991](https://openalex.org/W2009989341), *Calculus II: Analytic functors*; [Goodwillie 2003](https://doi.org/10.2140/gt.2003.7.645), *Calculus III: Taylor Series*


### Monoidal Fundamental Groupoids and Homotopy Groups of Topological Groups

`PaperLib.AlgebraicTopology.Homotopy.TopologicalGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/TopologicalGroup.lean) · 103 public theorems · 32 definitions · 1,477 lines

Pointwise multiplication on a topological monoid `M` upgrades `_root_.FundamentalGroupoid M` into a monoidal category (`monoidalCategoryOfMonoid`), into a braided and symmetric monoidal category when `M` is commutative (`symmetricCategoryOfCommMonoid`), and upgrades continuous monoid homomorphisms into monoidal and braided functors (`monoidalMapOfMonoidHom`, `braidedMapOfMonoidHom`).

**Main definitions**

- `PaperLib.FundamentalGroupoid.monoidalCategoryStructOfMonoid`, `monoidalCategoryOfMonoid`, `braidedCategoryOfCommMonoid`, `symmetricCategoryOfCommMonoid`, `coreMonoidalMapOfMonoidHom`, `monoidalMapOfMonoidHom`, `braidedMapOfMonoidHom`: monoidal/braided structures and functors.
- `PaperLib.FundamentalGroupoid.homeomorphIso`, `mulLeftIso`, `mulRightIso`, `invIso`, `homEquivHomOneLeft`, `homEquivHomOneRight`: groupoid automorphisms and hom-set bijections.
- `PaperLib.FundamentalGroup.mulLeftOneEquiv`, `mulRightOneEquiv`, `commGroupOfIsTopologicalGroup`, `conjOneEquiv`: translation, global commutativity, and conjugation automorphisms on `π₁`.
- `PaperLib.HomotopyGroup.commGroupOfIsTopologicalGroup`, `mulLeftOneEquiv`, `conjEquiv`, `inclusionMulEquivOfPathComponentSubset`, `connectedComponentOfOneInclusionMulEquiv`, `subgroupConnectedComponentOfOneToAmbientMulEquiv`, and `PaperLib.Subgroup.connectedComponentOfOneContinuousMulEquiv`: higher homotopy groups, conjugation, and identity-component inclusions.

**Main results**

- `PaperLib.FundamentalGroup.mul_comm_of_isTopologicalGroup`, `map_inv_eq_inv`, `mulLeftOneEquiv_trans_mulRightOneEquiv_symm`, `mulLeftOneEquiv_eq_mulRightOneEquiv_of_joined_one`.
- `PaperLib.HomotopyGroup.mul_comm_of_isTopologicalGroup`, `mul_comm_of_isTopologicalGroup_at`, `conjEquiv_eq_refl_of_joined_one`, `subgroupConnectedComponentOfOneToAmbientMulEquiv_eq_trans`.
- `PaperLib.GenLoop.range_subset_pathComponent`, `homotopyRel_range_subset_pathComponent`, `PaperLib.Subgroup.map_connectedComponentOfOne_eq_of_le`.
- `PaperLib.HomotopyGroup.subsingleton_pi1_sphere`, `subsingleton_pi1_sphere_of_ge`, `nontrivial_pi1_circle`, `nontrivial_pi1_sphere_complex`, `nontrivial_pi1_sphere_euclidean_fin_two`: sphere simple-connectivity threshold and witnesses.

**Literature-linked results**

- *theorem, close match* — Coherence of the monoidal/symmetric structure on `FundamentalGroupoid M`, global commutativity and inversion formula `[γ⁻¹] = [γ]⁻¹` in `π₁(G, g)`, and triviality of the adjoint action on the identity path component. (61 declarations; Brown & Spencer 1976; Brown 2006; Hatcher 2002)

**Sources**: [Brown 2006](https://zbmath.org/?q=an:1093.55001), *Topology and groupoids*; [Mac Lane 1978](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Hatcher 2002, *Algebraic topology*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*; [Brown & Spencer 1976](https://doi.org/10.1016/1385-7258(76)90068-8), *G-groupoids, crossed modules and the fundamental groupoid of a topological group*


### Unconditional Visual-Boundary Čech Isomorphism for Proper $\mathrm{CAT}(0)$ Spaces

`PaperLib.AlgebraicTopology.Homotopy.VisualBoundaryCech` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/VisualBoundaryCech.lean) · 9 public theorems · 7 definitions · 965 lines

This module proves the unconditional Conner--Fischer isomorphism between the fundamental group at infinity along a unit-speed geodesic ray `w : Metric.GeodesicRay x₀` in a proper $\mathrm{CAT}(0)$ space `X` and the Čech fundamental group of the visual boundary `Metric.GeodesicRay x₀` pointed at `w`, under standard Lean axioms.

**Main definitions**

- `PaperLib.Metric.visualBoundaryCechForward`: canonical forward homomorphism `RayFundamentalGroupAtInfinity X w →* CechCoverFundamentalGroup (GeodesicRay x₀) w`.
- `PaperLib.Metric.visualBoundaryCechBackward`: canonical backward homomorphism `CechCoverFundamentalGroup (GeodesicRay x₀) w →* RayFundamentalGroupAtInfinity X w`.
- `PaperLib.Metric.visualBoundaryCechEquiv`: canonical group isomorphism `RayFundamentalGroupAtInfinity X w ≃* CechCoverFundamentalGroup (GeodesicRay x₀) w`.

**Main results**

- `PaperLib.Metric.visualBoundaryCechForward_apply_eq`, `PaperLib.Metric.visualBoundaryCechBackward_apply_eq`: evaluation formulas at covers and compact subsets.
- `PaperLib.Metric.visualBoundaryCechForward_comp_backward`, `PaperLib.Metric.visualBoundaryCechBackward_comp_forward`: left and right inverse laws.
- `PaperLib.Metric.visualBoundaryCechEquiv_apply`, `PaperLib.Metric.visualBoundaryCechEquiv_symm_apply`, `PaperLib.Metric.coe_visualBoundaryCechEquiv`, `PaperLib.Metric.coe_visualBoundaryCechEquiv_symm`: evaluation and homomorphism coercion lemmas.
- `PaperLib.Metric.conner_fischer_boundary_cech_iso_unconditional`: unconditional existence of the Conner--Fischer isomorphism for every proper $\mathrm{CAT}(0)$ space `X : Type u`.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Geoghegan 2008](https://zbmath.org/?q=an:1141.57001), *Topological Methods in Group Theory*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory - The Inverse System Approach*; [Conner & Fischer 2003](https://doi.org/10.1016/s0166-8641(02)00138-4), *The fundamental group of a visual boundary versus the fundamental group at infinity*


### Whitehead's Theorem for Spaces Homotopy Dominated by Spaces of CW Type

`PaperLib.AlgebraicTopology.Homotopy.WhiteheadDomination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/WhiteheadDomination.lean) · 9 public theorems · 2 definitions · 345 lines

If a topological space `U` is homotopy dominated by a space `Y` of CW type (`TauCeti.CWType Y`) via continuous maps `φ : C(U, Y)` and `ψ : C(Y, U)` satisfying `(ψ.comp φ).Homotopic (id U)`, then maps out of `U` retain the homotopy-theoretic lifting and uniqueness properties of maps out of a CW-type space. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.homotopyEquivOfHomotopyDomination`: explicit homotopy equivalence `X ≃ₕ U` constructed from a weak homotopy equivalence `f : C(X, U)` when `X` has CW type and `U` is homotopy dominated by a space of CW type.
- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.homotopyEquivOfBothHomotopyDomination`: explicit homotopy equivalence `U ≃ₕ V` from a weak homotopy equivalence `f : C(U, V)` when both `U` and `V` are homotopy dominated by spaces of CW type.

**Main results**

- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.exists_comp_homotopic_of_homotopyDomination`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence` `.homotopic_of_comp_homotopic_of_homotopyDomination`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.comp_homotopic_comp_iff_of_homotopyDomination`: homotopy lifting and uniqueness out of spaces homotopy dominated by spaces of CW type.
- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.homotopyEquivOfHomotopyDomination_toFun`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.exists_homotopyEquiv_of_homotopyDomination`, `PaperLib.ContinuousMap.isWeakHomotopyEquivalence_iff_exists_homotopyEquiv_of_homotopyDomination`: Whitehead's theorem for a CW-type domain and a CW-dominated codomain.
- `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.homotopyEquivOfBothHomotopyDomination_toFun`, `PaperLib.ContinuousMap.IsWeakHomotopyEquivalence.exists_homotopyEquiv_of_bothHomotopyDomination`, `PaperLib.ContinuousMap` `.isWeakHomotopyEquivalence_iff_exists_homotopyEquiv_of_bothHomotopyDomination`: two-sided homotopy-dominated Whitehead theorem.

**Sources**: Hatcher 2002, *Algebraic topology*; [Lundell & Weingram 1969](https://doi.org/10.1007/978-1-4684-6254-8), *The Topology of CW Complexes*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Milnor 1959](https://doi.org/10.2307/1993204), *On Spaces Having the Homotopy Type of a CW-Complex*; [Palais 1966](https://doi.org/10.1016/0040-9383(66)90002-4), *Homotopy theory of infinite dimensional manifolds*; [Wall 1965](https://doi.org/10.2307/1970382), *Finiteness Conditions for CW-Complexes*


### Whitehead Products and Vanishing on H-Spaces

`PaperLib.AlgebraicTopology.Homotopy.WhiteheadProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Homotopy/WhiteheadProduct.lean) · 34 public theorems · 13 definitions · 1,094 lines

For $p, q \in \mathbb{N}$ and a pointed topological space $(X, x_0)$, two generalized loops $f \in \Omega^{\mathrm{Fin}\,p}(X, x_0)$ and $g \in \Omega^{\mathrm{Fin}\,q}(X, x_0)$ determine the *Whitehead boundary map* on the product-cube boundary $\partial(I^p \times I^q) = (\partial I^p \times I^q) \cup (I^p \times \partial I^q)$ sending $(s, t) \mapsto g(t)$ for $s \in \partial I^p$ and $(s, t) \mapsto f(s)$ for $t \in \partial I^q$. For positive degrees $p + 1, q + 1 \ge 1$, pulling back along a pointed homeomorphism $S^{p+q+1} \simeq_t \partial(I^{p+1} \times I^{q+1})$ mapping the north pole to $(0, 0)$ yields a pointed map $(S^{p+q+1}, e_{\mathrm{last}}) \to (X, x_0)$, hence a generalized loop in $\Omega^{\mathrm{Fin}(p+q+1)}(X, x_0)$ whose homotopy class defines the graded Whitehead product $[\,\cdot, \cdot\,] : \pi_{p+1}(X, x_0) \times \pi_{q+1}(X, x_0) \to \pi_{p+q+1}(X, x_0)$ (Whitehead 1941; Hatcher, Section 4.1).

**Main declarations**

- `TauCeti.cubeProdBoundary`, `TauCeti.mem_cubeProdBoundary_iff`, `TauCeti.isClosed_cubeProdBoundary`, `TauCeti.zero_mem_cubeProdBoundary`: the product-cube boundary $\partial(I^p \times I^q) = (\partial I^p \times I^q) \cup (I^p \times \partial I^q)$.
- `TauCeti.cubeProdHomeomorphCube`, `TauCeti.cubeProdBoundaryHomeomorphCubeBoundary`, `TauCeti.sphereHomeomorphCubeBoundary`, `TauCeti.sphereHomeomorphCubeProdBoundary`: pointed homeomorphism $S^{p+q+1} \simeq_t \partial(I^{p+1} \times I^{q+1})$ sending `sphereNorthPole (p + q + 1)` to `(0, 0)`.
- `GenLoop.whiteheadBoundaryMap`, `GenLoop.whiteheadLoop`, `HomotopyGroup.whiteheadProduct`: Whitehead boundary map, Whitehead generalized loop, and graded Whitehead product $\pi_{p+1}(X, x_0) \times \pi_{q+1}(X, x_0) \to \pi_{p+q+1}(X, x_0)$.
- `GenLoop.homotopic_const_of_extends_cubeProd`, `GenLoop.exists_extends_cubeProd_of_nullhomotopic`: cube extension and null-homotopy on $\partial(I^p \times I^q)$.
- `HomotopyGroup.whiteheadProduct_eq_one_iff_nullhomotopic`, `HomotopyGroup.whiteheadProduct_eq_one_iff_homotopicRel`, `HomotopyGroup.whiteheadProduct_eq_one_iff_extends_cubeProd`, `HomotopyGroup.map_whiteheadProduct`, `HomotopyGroup.whiteheadProduct_one_left`, `HomotopyGroup.whiteheadProduct_one_right`, `HomotopyGroup.whiteheadProduct_transport_eq_one_iff`: free/pointed null-homotopy and cube-extension criteria, naturality, unital vanishing, and invariance of vanishing under basepoint transport.
- `GenLoop.whiteheadBoundaryMap_nullhomotopic_of_hSpace`, `GenLoop.whiteheadBoundaryMap_homotopic_const_of_hSpace`, `HSpace.whiteheadProduct_eq_one_at_e`, `HSpace.whiteheadProduct_eq_one`, `HSpace.whiteheadBoundaryMap_nullhomotopic`: vanishing of all Whitehead products on H-spaces.
- `HomotopyGroup.mul_comm_of_whiteheadProduct_eq_one`: degree-$(1, 1)$ commutator criterion.
- `HomotopyGroup.whiteheadProduct_circle_eq_one`, `TauCeti.exists_whiteheadProduct_wedgeSum_circle_fin_two_ne_one`, `TauCeti.isEmpty_hSpace_wedgeSum_circle_fin_two`: positive vanishing witness on `Circle` and `[Nontrivial]` non-vanishing / non-H-space witness on `S¹ ∨ S¹`.

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; Hatcher 2002, *Algebraic topology*; [Arkowitz 2011](https://doi.org/10.1007/978-1-4419-7329-0), *Introduction to Homotopy Theory*; [Aguilar, Gitler & Prieto 2002](https://doi.org/10.1007/b97586), *Algebraic Topology from a Homotopical Viewpoint*; [Whitehead 1941](https://doi.org/10.2307/1968907), *On Adding Relations to Homotopy Groups*


