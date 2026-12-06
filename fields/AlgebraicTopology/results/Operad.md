# Operad

Area `PaperLib.AlgebraicTopology.Operad` of DeepMind's PaperLib: 5 modules, 342 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 87 | Coordinate-Free Topological Symmetric Operads and Topological Algebras |
| `Configuration` | 67 | Coordinate-Free Ordered Configuration Spaces, Open-Cube Models, and Homotopy Types |
| `LittleCubes` | 94 | Boardman–Vogt Little `d`-Cubes Operads, Center Evaluation, and Stabilization |
| `MooreLoopSuspensionInterop/MooreSuspensionBridge` | 29 | Moore Loop Spaces, Free Loops, and Reduced Suspension Interoperability |
| `Stabilization` | 65 | Stabilization Maps on Euclidean Ordered Configuration Spaces |

### Coordinate-Free Topological Symmetric Operads and Topological Algebras

`PaperLib.AlgebraicTopology.Operad.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Operad/Basic.lean) · 87 public theorems · 39 definitions · 1,033 lines

This module develops single-colored coordinate-free topological symmetric operads `TopOperad` indexed by arbitrary finite input sets `{I : Type} [Finite I]`, their category of continuous operad morphisms, the discrete-forgetful adjunction `discreteFunctor ⊣ forgetToOperad`, universal limits (initial identity operad, terminal commutative operad, and Hadamard binary products), topological `O`-algebras `AlgStruct` and `TopAlg` with unconditional compact-open currying into `C(I → X, X)`, and `Σ`-freeness (`IsFreeSymmetric`) with positive and negative witnesses.

**Main declarations**

- `PaperLib.CategoryTheory.TopOperad`, `PaperLib.CategoryTheory.TopOperad.reindexHomeomorph`, `PaperLib.CategoryTheory.TopOperad.instContinuousConstSMulPermOp`, `PaperLib.CategoryTheory.TopOperad.continuous_partialComp`, `PaperLib.CategoryTheory.TopOperad.IsFreeSymmetric`, `PaperLib.CategoryTheory.TopOperad.isFreeSymmetric_idOperad`, `PaperLib.CategoryTheory.TopOperad.isFreeSymmetric_discrete_assoc`, `PaperLib.CategoryTheory.TopOperad.nontrivial_discrete_assoc_finTwo`, `PaperLib.CategoryTheory.TopOperad.not_isFreeSymmetric_comm`: coordinate-free topological symmetric operads, reindexing homeomorphisms, continuous right `(Equiv.Perm I)ᵐᵒᵖ`-actions, jointly continuous Markl partial composition, and `Σ`-freeness with positive (including `[Nontrivial]`) and negative witnesses.
- `PaperLib.CategoryTheory.TopOperad.Hom`, `PaperLib.CategoryTheory.TopOperad.instCategory`, `PaperLib.CategoryTheory.TopOperad.isoMk`, `PaperLib.CategoryTheory.TopOperad.forgetToOperad`, `PaperLib.CategoryTheory.TopOperad.discrete`, `PaperLib.CategoryTheory.TopOperad.discreteFunctor`, `PaperLib.CategoryTheory.TopOperad.discreteAdjunction`: morphisms, category structure, homeomorphism isomorphism constructor, faithful forgetful functor, discrete topological operad functor, and left adjointness `discreteFunctor ⊣ forgetToOperad`.
- `PaperLib.CategoryTheory.TopOperad.idOperad`, `PaperLib.CategoryTheory.TopOperad.isInitialIdOperad`, `PaperLib.CategoryTheory.TopOperad.comm`, `PaperLib.CategoryTheory.TopOperad.isTerminalComm`, `PaperLib.CategoryTheory.TopOperad.hadamard`, `PaperLib.CategoryTheory.TopOperad.hadamardFst`, `PaperLib.CategoryTheory.TopOperad.hadamardSnd`, `PaperLib.CategoryTheory.TopOperad.hadamardLift`, `PaperLib.CategoryTheory.TopOperad.hadamardIsLimit`: initial, terminal, and Hadamard binary product topological operads, yielding `HasInitial`, `HasTerminal`, `HasBinaryProducts`, and `HasFiniteProducts` on `TopOperad.{v}`.
- `PaperLib.CategoryTheory.TopOperad.AlgStruct`, `PaperLib.CategoryTheory.TopOperad.AlgStruct.actContinuousMap`, `PaperLib.CategoryTheory.TopOperad.AlgStruct.ofHomeomorph`, `PaperLib.CategoryTheory.TopOperad.TopAlg`, `PaperLib.CategoryTheory.TopOperad.TopAlg.Hom`, `PaperLib.CategoryTheory.TopOperad.TopAlg.forget`, `PaperLib.CategoryTheory.TopOperad.TopAlg.restrict`, `PaperLib.CategoryTheory.TopOperad.TopAlg.prod`, `PaperLib.CategoryTheory.TopOperad.TopAlg.prodIsLimit`: jointly continuous topological `O`-algebras, unconditional compact-open currying `C(O.Op I, C(I → X, X))`, homeomorphism transport, bundled category, faithful forgetful functor to `TopCat.{u}`, contravariant restriction, and binary products.

**Literature-linked results**

- *theorem, close match* — Continuity of partial composition, Σ-freeness of the identity and associative operads, and non-Σ-freeness of the commutative operad. (4 declarations; May 1972)

**Sources**: [Markl, Shnider & Stasheff 2007](https://doi.org/10.1090/surv/096), *Operads in Algebra, Topology and Physics*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*


### Coordinate-Free Ordered Configuration Spaces, Open-Cube Models, and Homotopy Types

`PaperLib.AlgebraicTopology.Operad.Configuration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Operad/Configuration.lean) · 67 public theorems · 26 definitions · 999 lines

Coordinate-free ordered configuration spaces `OrderedConfigurationSpace X I` of injective `I`-tuples in `X`, open-interval and open-cube homeomorphism models, one-dimensional linear-order chambers and `π₀`, the binary Gauss sphere homotopy equivalence, higher path-connectedness, and Milnor's infinite-cube contractibility theorem.

**Main declarations**

- `PaperLib.Topology.OrderedConfigurationSpace`, `PaperLib.Topology.OrderedConfigurationSpace.reindexHomeomorph`, `PaperLib.Topology.OrderedConfigurationSpace.mapOfEmbedding`, `PaperLib.Topology.OrderedConfigurationSpace.congrHomeomorph`, `PaperLib.Topology.OrderedConfigurationSpace.isOpenEmbedding_coe`: coordinate-free ordered configurations, free `(Equiv.Perm I)ᵐᵒᵖ`-action, and open-embedding structure.
- `PaperLib.Topology.OpenUnitInterval`, `PaperLib.Topology.openUnitIntervalHomeomorphReal`, `PaperLib.Topology.strictMono_openUnitIntervalHomeomorphReal`, `PaperLib.Topology.openCubePiHomeomorph`, `PaperLib.Topology.openCubeHomeomorphEuclidean`, `PaperLib.Topology.openCubeConfigHomeomorphEuclidean`, `PaperLib.Topology.openOneCubeConfigHomeomorph`: open-interval and open-cube configuration models.
- `PaperLib.Topology.OrderedConfigurationSpace.configLinearOrder`, `PaperLib.Topology.OrderedConfigurationSpace.orderChamber`, `PaperLib.Topology.OrderedConfigurationSpace.stdOrderConfig`, `PaperLib.Topology.OrderedConfigurationSpace.retractToStdOrderConfigHomotopy`, `PaperLib.Topology.OrderedConfigurationSpace.configOpenUnitIntervalZerothHomotopyEquiv`: linear-order chambers, convex chamber contractions, and `π₀(Conf_I((0, 1))) ≃ LinearOrder I`.
- `PaperLib.Topology.OrderedConfigurationSpace.binaryGaussMap`, `PaperLib.Topology.OrderedConfigurationSpace.binaryConfigHomotopyEquivSphere`, `PaperLib.Topology.OrderedConfigurationSpace.not_contractibleSpace_binaryConfig`, `PaperLib.Topology.OrderedConfigurationSpace.pathConnectedSpace_of_one_lt_rank`, `PaperLib.Topology.OrderedConfigurationSpace.instContractibleSpaceNatOpenUnitInterval`: binary Gauss sphere equivalence, non-contractibility, path-connectedness, and infinite-cube contractibility.

**Literature-linked results**

- *theorem, close match* — Open-embedding topology, clopen 1D order chambers, non-contractibility of Conf₂(ℝⁿ), and path-connectedness of Conf_I(ℝⁿ) for n ≥ 2. (5 declarations; Fadell & Neuwirth 1962)

**Sources**: [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; Hatcher 2002, *Algebraic topology*


### Boardman–Vogt Little `d`-Cubes Operads, Center Evaluation, and Stabilization

`PaperLib.AlgebraicTopology.Operad.LittleCubes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Operad/LittleCubes.lean) · 94 public theorems · 29 definitions · 983 lines

This module develops Boardman–Vogt's and May's topological symmetric operad of little `d`-cubes $\mathscr{C}_d$ (`PaperLib.Topology.littleCubesOperad`) in coordinate-free form indexed by arbitrary finite input sets `{I : Type} [Finite I]`, together with its $\Sigma$-freeness, contractibility in unary arity, equivariant center-evaluation maps to open-cube and Euclidean ordered configuration spaces, and dimensional stabilization operad morphisms $\mathscr{C}_{d_1} \to \mathscr{C}_{d_2}$ for $d_1 \le d_2$. All constructions and results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Topology.LittleInterval`, `PaperLib.Topology.LittleInterval.id`, `PaperLib.Topology.LittleInterval.comp`, `PaperLib.Topology.LittleInterval.interiorSet`, `PaperLib.Topology.LittleInterval.center`: nondegenerate oriented affine subintervals $[a, b] \subseteq [0, 1]$ ($0 \le a < b \le 1$) with subspace topology, associative unital affine composition, open interior $(a, b)$, and midpoint in $(0, 1)$.
- `PaperLib.Topology.LittleCube`, `PaperLib.Topology.LittleCube.id`, `PaperLib.Topology.LittleCube.comp`, `PaperLib.Topology.LittleCube.interiorSet`, `PaperLib.Topology.LittleCube.centerOpenCube`, `PaperLib.Topology.LittleCube.centerEuclidean`, `PaperLib.Topology.LittleCube.stabilizeLe`: little `d`-cubes in $[0, 1]^d$, open interiors, open-cube and Euclidean centers, and coordinate-padding stabilization.
- `PaperLib.Topology.LittleCubesSpace`, `PaperLib.Topology.LittleCubesSpace.reindexHomeomorph`, `PaperLib.Topology.LittleCubesSpace.instMulActionPerm`, `PaperLib.Topology.LittleCubesSpace.unit`, `PaperLib.Topology.LittleCubesSpace.comp`, `PaperLib.Topology.LittleCubesSpace.evalOpenCubeCenter`, `PaperLib.Topology.LittleCubesSpace.evalCenter`, `PaperLib.Topology.LittleCubesSpace.stdGridConfig`, `PaperLib.Topology.LittleCubesSpace.stabilizeLe`: configuration spaces of pairwise interior-disjoint little `d`-cubes, equivariant center-evaluation maps into ordered configuration spaces, and uniform-grid configurations.
- `PaperLib.Topology.littleCubesSetOperad`, `PaperLib.Topology.littleCubesOperad`, `PaperLib.Topology.littleCubesStabilizeLe`, `PaperLib.Topology.littleCubesStabilize`: coordinate-free topological symmetric operad $\mathscr{C}_d$ and dimensional stabilization morphisms in `PaperLib.CategoryTheory.TopOperad.{0}`.

**Main results**

- `PaperLib.Topology.LittleInterval.id_comp`, `PaperLib.Topology.LittleInterval.comp_id`, `PaperLib.Topology.LittleInterval.comp_assoc`, `PaperLib.Topology.LittleInterval.comp_interiorSet_subset`, `PaperLib.Topology.LittleInterval.disjoint_comp_interiorSet`: monoidal and interior-disjointness laws for affine substitution on little intervals.
- `PaperLib.Topology.LittleCube.nonempty_interiorSet`, `PaperLib.Topology.LittleCube.comp_interiorSet_subset`, `PaperLib.Topology.LittleCube.disjoint_comp_interiorSet`, `PaperLib.Topology.LittleCube.disjoint_stabilizeLe`: open-interior nonemptiness, substitution, and stabilization invariance for little `d`-cubes.
- `PaperLib.Topology.LittleCubesSpace.instIsCancelSMulPerm`, `PaperLib.Topology.LittleCubesSpace.instContractibleSpaceOfUnique`, `PaperLib.Topology.LittleCubesSpace.instNonemptyOfPos`, `PaperLib.Topology.LittleCubesSpace.instIsEmptyZeroOfNontrivial`, `PaperLib.Topology.LittleCubesSpace.evalOpenCubeCenter_smul`, `PaperLib.Topology.LittleCubesSpace.evalCenter_smul`: free symmetric group actions, unary contractibility, positive-dimensional nonemptiness vs. dimension-zero emptiness, and equivariance of center evaluation.
- `PaperLib.Topology.isFreeSymmetric_littleCubesOperad`, `PaperLib.Topology.littleCubesStabilizeLe_refl`, `PaperLib.Topology.littleCubesStabilizeLe_comp`: unconditional $\Sigma$-freeness of $\mathscr{C}_d$ and functoriality of dimensional stabilization.

**Sources**: Hatcher 2002, *Algebraic topology*


### Moore Loop Spaces, Free Loops, and Reduced Suspension Interoperability

`PaperLib.AlgebraicTopology.Operad.MooreLoopSuspensionInterop.MooreSuspensionBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Operad/MooreLoopSuspensionInterop/MooreSuspensionBridge.lean) · 29 public theorems · 9 definitions · 1,116 lines

This module bridges the reduced-suspension / loop adjunction infrastructure on CW complexes with based and free Moore loop spaces, singular homology Hurewicz isomorphisms, first-homology (`H₁`) loop-space identifications, and the split exact sequence on homotopy groups of the contractible component of the free loop space.

**Main Results**

- `reducedSuspensionBoolHomeomorphCircle`: canonical homeomorphism `Σ Bool ≃ₜ Circle`.
- `basedCircleSuspensionCurryMulEquiv`, `basedCircle_suspensionCurry_mulEquiv`: `MulEquiv` on `π_{m+1}` induced by the reduced suspension adjunction `Σ Bool ⊣ Ω`, matching `TauCeti.basedMapCircleHomotopyGroupMulEquiv`.
- `suspensionAdjunction_pathLoopHurewicz_compat`: natural compatibility diagram unifying the Hurewicz equivalences on `BasedMap (ReducedSuspension Bool false) X (basepoint false) x`, `LoopSpace X x`, and `MooreLoopSpace X x`.
- `mooreDoubleLoop_firstHomology_comm`: commuting `H₁` diagram for `MooreLoopSpace (MooreLoopSpace X x) 1` and `LoopSpace (LoopSpace X x) (Path.refl x)` together with strict associativity and naturality.
- `freeLoop_contractibleComponent_exact`: split short exact sequence and unique product factorization on `π_{m+1}` of the contractible free-loop component, together with Moore comparison and basepoint-change transport.
- `compactImage_basedLoop_factorization`: compact-image lifting, compact-open factorization, and topological embedding of `BasedMap (ReducedSuspension X x₀) Z (basepoint x₀) z₀` into `C(I × X, Z)`.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Compatibility between based/free path loop spaces and strictly associative Moore loop spaces on H₁, Hurewicz homomorphisms, and homotopy exact sequences. (5 declarations; May 1972)

**Sources**: [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; Hatcher 2002, *Algebraic topology*


### Stabilization Maps on Euclidean Ordered Configuration Spaces

`PaperLib.AlgebraicTopology.Operad.Stabilization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Operad/Stabilization.lean) · 65 public theorems · 10 definitions · 861 lines

This module develops dimensional stabilization maps on coordinate-free ordered configuration spaces `Conf_I(ℝ^n) → Conf_I(ℝ^{n+1})` and `Conf_I(ℝ^m) → Conf_I(ℝ^n)` (`m ≤ n`), their `Σ_I`-equivariance, compatibility with point-forgetting maps and the binary Gauss sphere map `Conf_2(ℝ^n) → S^{n-1}`, the explicit non-equivariant nullhomotopy of the equatorial sphere inclusion `S^{n-1} ↪ S^n` and binary configuration stabilization `Conf_2(ℝ^n) → Conf_2(ℝ^{n+1})`, and the `Σ_2`-equivariant obstruction showing that no `Σ_2`-equivariant map `Conf_2(ℝ^n) → Conf_2(ℝ^{n+1})` is constant for `n ≥ 1`.

**Main declarations**

- `PaperLib.Topology.euclideanEquatorialEmb`, `PaperLib.Topology.euclideanLeEmb`: linear isometric equatorial and coordinate-prefix embeddings `ℝ^n →ₗᵢ[ℝ] ℝ^{n+1}` and `ℝ^m →ₗᵢ[ℝ] ℝ^n` (`m ≤ n`).
- `PaperLib.Topology.sphereEquatorialInclusion`, `PaperLib.Topology.sphereNorthPole`, `PaperLib.Topology.sphereEquatorialNullhomotopy`, `PaperLib.Topology.sphereEquatorialInclusion_homotopic_const`, `PaperLib.Topology.sphereEquatorialInclusion_not_antipodal_const`: the equatorial sphere inclusion `S^{n-1} ↪ S^n`, its explicit orthogonal trigonometric nullhomotopy to the north pole, and the antipodal obstruction to equivariant constancy for `n ≥ 1`.
- `PaperLib.Topology.OrderedConfigurationSpace.stabilize`, `PaperLib.Topology.OrderedConfigurationSpace.stabilizeLe`, `PaperLib.Topology.OrderedConfigurationSpace.forget`, `PaperLib.Topology.OrderedConfigurationSpace.forgetOption`: continuous `Σ_I`-equivariant stabilization embeddings and point-forgetting maps with their mutual commutation laws.
- `PaperLib.Topology.OrderedConfigurationSpace.binaryGaussMap_comp_stabilize`, `PaperLib.Topology.OrderedConfigurationSpace.stabilize_binary_homotopic_const`, `PaperLib.Topology.OrderedConfigurationSpace.not_exists_const_equivariant_binary`, `PaperLib.Topology.OrderedConfigurationSpace.not_exists_equivariant_nullhomotopy_binary`: compatibility of stabilization with the binary Gauss map, the non-equivariant nullhomotopy of `Conf_2(ℝ^n) → Conf_2(ℝ^{n+1})`, and the free-action obstruction to `Σ_2`-equivariant constancy and `Σ_2`-equivariant nullhomotopy.
- `PaperLib.Topology.OrderedConfigurationSpace.not_joined_stdBinary_finOne`, `PaperLib.Topology.OrderedConfigurationSpace.joined_stabilize_stdBinary_finOne`, `PaperLib.Topology.OrderedConfigurationSpace.binaryStabilizationWitness_one`, `PaperLib.Topology.OrderedConfigurationSpace.binaryStabilizationWitness_two`, `PaperLib.Topology.OrderedConfigurationSpace.binaryStabilizationWitness_three`, `PaperLib.Topology.OrderedConfigurationSpace.binaryStabilizationWitness_four`: concrete witnesses in dimensions `n = 1, 2, 3, 4`, including `Conf_2(ℝ^1) → Conf_2(ℝ^2)` collapsing two path components and `Conf_2(ℝ^3) → Conf_2(ℝ^4)` being non-equivariantly nullhomotopic yet not equivariantly nullhomotopic.

**Literature-linked results**

- *theorem, close match* — Σ_I-equivariance of configuration stabilization, non-equivariant nullhomotopy of binary stabilization Conf₂(ℝⁿ) → Conf₂(ℝⁿ⁺¹), and Borsuk–Ulam antipodal obstruction to Σ₂-equivariant nullhomotopy. (4 declarations; May 1972)

**Sources**: [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*; [Fadell & Neuwirth 1962](https://doi.org/10.7146/math.scand.a-10517), *Configuration Spaces*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*


