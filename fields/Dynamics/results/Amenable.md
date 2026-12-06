# Amenable

Area `PaperLib.Dynamics.Amenable` of DeepMind's PaperLib: 23 modules, 839 public theorems, 220 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BanachDensity` | 79 | Følner Invariance and Banach Densities |
| `BogoliubovFolner` | 10 | The Bogoliouboff–Følner Difference-Set Theorem |
| `BorelFlagAmenability` | 9 | Topological Amenability and Non-Amenability Contrast on the Full Flag Manifold of `SL(3, ℝ)` |
| `BorelFlagManifold` | 29 | Iwasawa Decomposition and the Full Flag Manifold of `SL(3, ℝ)` |
| `CoverJoin` | 58 | Set-Valued Cover Order, Cover Join Subadditivity, and Opposite-Face Cube Covers |
| `CubicalLowerBound` | 13 | Cubical Cover-Order Lower Bound and Canonical Full-Shift Action |
| `FlagBoundary` | 77 | Flag Boundary Piece and Equivariant Flag Map for `SL(3, ℤ)` |
| `FolnerDensity` | 98 | Følner Sequences, Banach Density, Bohr Neighborhoods, and Piecewise Bohr Sets |
| `FullShift` | 14 | Functoriality of Mean Dimension and Full Shifts over Cubes |
| `FullShiftFactor` | 23 | Completely Positive Mean Dimension, Completely Infinite Entropy, and Path-Connected Full Shifts |
| `GromovMeanDimension` | 55 | Gromov Mean Dimension, Følner Equivalence, and Full Shifts |
| `MeanDimension` | 56 | Mean Topological Dimension and Function Perturbation Encoding |
| `OrnsteinWeiss` | 22 | Ornstein–Weiss Measurable Castle Covering and the `(c, ε)`-Property |
| `OzawaCalkin` | 32 | Ozawa's Calkin Factoring from Topological Amenability of the Stone–Čech Boundary |
| `StoneCechBoundary` | 54 | Stone–Čech Boundary of a Set and Equivariant Pullback of Topological Amenability |
| `SturmianSubshift` | 9 | Beatty–Sturmian Hulls and Subshifts of Prescribed Mean Dimension |
| `SubspaceVolume` | 38 | Subspace Cube Volume and Lattice Tubes in Euclidean Space |
| `TopologicallyAmenable` | 32 | Topologically Amenable Group Actions and the GGKN Paradoxical Triple Theorem |
| `UniformRokhlin/CastleStep` | 1 | Simultaneous Topological Castle Overwrite Step |
| `UniformRokhlin/KerrSzabo` | 11 | The Kerr–Szabó Theorem: From Small Boundary Property to Uniform Rokhlin Property |
| `UniformRokhlin/SmallBoundary` | 44 | Orbit Capacity, Small Boundary Property, and Small-Boundary Open Covers |
| `VariationalDensity` | 17 | Metric Shrinking, Variational Banach Density Identities, and Kerr's Compactness Gap |
| `Widim` | 58 | Gromov Width Dimension and Cube Lower Bounds |

### Følner Invariance and Banach Densities

`PaperLib.Dynamics.Amenable.BanachDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/BanachDensity.lean) · 79 public theorems · 6 definitions · 1,057 lines

Flags: 1 formalization caveat

This module develops `(F, ε)`-invariance of finite subsets of a group `G`, Kerr–Szabó subset stability and large-cardinality Følner forcing, and lower and upper Banach densities of subsets under a group action `MulAction G Y`.

**Main declarations**

- `Group.IsFolnerInvariant`, `Group.isFolnerInvariant_def`, `Group.isFolnerInvariant_iff`, `Group.isFolnerInvariant_iff_card_inf'`, `Group.isFolnerInvariant_image_mul_right`, `Group.amenable_iff_forall_isFolnerInvariant`: `(F, ε)`-invariance of finite group subsets and its exact bridges to `MulAction.IsFoelnerShape` and `TauCeti.Amenable`.
- `Group.exists_isFolnerInvariant_of_subset_card_ge`: Kerr–Szabó subset stability for `(K, ε)`-invariant sets.
- `Group.exists_isFolnerInvariant_card_gt`: large-cardinality Følner forcing on infinite groups.
- `MulAction.orbitDensity`, `MulAction.lowerBanachDensityOn`, `MulAction.upperBanachDensityOn`, `MulAction.lowerBanachDensity`, `MulAction.upperBanachDensity`: orbit densities and lower/upper Banach densities with bounds, monotonicity, complement duality, left-translate invariance, amenable subadditivity/superadditivity, covering lower bounds, and density-to-Følner counting.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Kerr & Szabó 2020](https://doi.org/10.1007/s00220-019-03519-z), *Almost finiteness and the small boundary property*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*


### The Bogoliouboff–Følner Difference-Set Theorem

`PaperLib.Dynamics.Amenable.BogoliubovFolner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/BogoliubovFolner.lean) · 10 public theorems · 1 definitions · 1,027 lines

This module proves the Bogoliouboff–Følner difference-set theorem on countable abelian groups: if `A ⊆ G` has strictly positive sequential upper Banach density, then `A - A` contains `B \ Z` for a Bohr neighborhood `B` of `0` and a set `Z` of zero sequential upper Banach density, and consequently `(A - A) - (A - A)` is a Bohr neighborhood of `0`.

**Main results**

- `PaperLib.AddCommGroup.exists_symmetric_isBohrNbhdAt_zero_add_subset`: symmetric sum-set refinement for Bohr neighborhoods of `0`.
- `PaperLib.AddCommGroup.bogoliubov_folner_part1`: if `0 < AddGroup.folnerUpperBanachDensity G A`, then `A - A` contains `B \ Z` for a Bohr neighborhood `B` of `0` and a set `Z` of density `0`.
- `PaperLib.AddCommGroup.bogoliubov_folner_part2`: if `0 < AddGroup.folnerUpperBanachDensity G A`, then `(A - A) - (A - A)` is a Bohr neighborhood of `0`.
- Concrete examples on `ℤ`: `PaperLib.AddCommGroup.exists_bohrNbhdAt_zero_sdiff_sub_even_int`, `PaperLib.AddCommGroup.isBohrNbhdAt_zero_sub_sub_even_int`, `PaperLib.AddCommGroup.isBohrNbhdAt_zero_even_int`, `PaperLib.AddCommGroup.exists_symmetric_isBohrNbhdAt_zero_add_subset_even_int`, `PaperLib.AddCommGroup.not_folnerUpperBanachDensity_pos_singleton_zero_int`, `PaperLib.AddCommGroup.not_isBohrNbhdAt_zero_sub_sub_singleton_zero_int`, and `PaperLib.AddCommGroup.not_exists_bohrNbhdAt_zero_sdiff_sub_singleton_zero_int`.

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogoliouboff to topological groups. With an appendix on Banach mean values in nonabelian groups*


### Topological Amenability and Non-Amenability Contrast on the Full Flag Manifold of `SL(3, ℝ)`

`PaperLib.Dynamics.Amenable.BorelFlagAmenability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/BorelFlagAmenability.lean) · 9 public theorems · 17 definitions · 1,425 lines

Building on `PaperLib.Dynamics.Amenable.BorelFlagManifold` (the continuous Gram–Schmidt Iwasawa decomposition `SL(3, ℝ) = SO(3, ℝ) · B_+`, the sign factorization `borelSubgroup = F₄ · B_+`, and the compact Hausdorff full flag manifold `SL(3, ℝ) ⧸ borelSubgroup` / `BorelFlagManifold`), this module proves under standard Lean axioms that every discrete subgroup of `SL(3, ℝ)` — in particular `SL(3, ℤ)` — acts topologically amenably on the full flag manifold, in sharp contrast with the failure of topological amenability for `SL(3, ℤ)` on any space carrying an invariant Borel probability measure.

**Main declarations**

- `Matrix.SpecialLinearGroup.isTopologicallyAmenable_borelQuotient_of_entry_sep`, `Matrix.SpecialLinearGroup.isTopologicallyAmenable_borelQuotient_of_discrete`, `Matrix.SpecialLinearGroup.isTopologicallyAmenable_int_borelQuotient`, `Matrix.SpecialLinearGroup.isTopologicallyAmenable_int_borelFlagManifold`: topological amenability of discrete and `SL(3, ℤ)` actions on the full flag manifold.
- `Matrix.SpecialLinearGroup.freeGroupEmbeddingInt`, `Matrix.SpecialLinearGroup.coe_freeGroupEmbeddingInt_of_zero`, `Matrix.SpecialLinearGroup.coe_freeGroupEmbeddingInt_of_one`, `Matrix.SpecialLinearGroup.injective_freeGroupEmbeddingInt`, `Matrix.SpecialLinearGroup.not_isTopologicallyAmenable_int_of_invariantProbMeasure`, `Matrix.SpecialLinearGroup.not_isTopologicallyAmenable_int_bool`: ping-pong embedding of `FreeGroup (Fin 2)` into `SL(3, ℤ)` and non-amenability obstruction.

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Anantharaman-Delaroche 2002](https://doi.org/10.1090/s0002-9947-02-02978-1), *Amenability and exactness for dynamical systems and their C*-algebras*; [Ozawa 2000](https://doi.org/10.1016/s0764-4442(00)00248-2), *Amenable actions and exactness for discrete groups*


### Iwasawa Decomposition and the Full Flag Manifold of `SL(3, ℝ)`

`PaperLib.Dynamics.Amenable.BorelFlagManifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/BorelFlagManifold.lean) · 29 public theorems · 28 definitions · 792 lines

This module constructs the upper-triangular Borel subgroup `borelSubgroup` of `Matrix.SpecialLinearGroup (Fin 3) ℝ`, establishes the continuous Gram–Schmidt Iwasawa decomposition `SL(3, ℝ) = SO(3, ℝ) · B_+` together with its uniqueness and the four-element sign factorization `borelSubgroup = F₄ · B_+`, and equips the full flag quotient `SL(3, ℝ) ⧸ borelSubgroup` (and its nominal carrier `BorelFlagManifold`) with its compact Hausdorff topology and continuous actions of `SL(3, ℝ)` and `SL(3, ℤ)`.

**Main declarations**

- `Matrix.SpecialLinearGroup.borelSubgroup`, `Matrix.SpecialLinearGroup.mem_borelSubgroup_iff`, `Matrix.SpecialLinearGroup.isClosed_borelSubgroup`: the closed upper-triangular Borel subgroup of `SL(3, ℝ)`.
- `Matrix.SpecialLinearGroup.specialOrthogonalSubgroup`, `Matrix.SpecialLinearGroup.posBorelSubgroup`, `Matrix.SpecialLinearGroup.borelOrthogonalSubgroup`: `SO(3, ℝ)`, positive-diagonal Borel `B_+`, and the 4-element sign group `F₄`.
- `Matrix.SpecialLinearGroup.iwasawaSO`, `Matrix.SpecialLinearGroup.iwasawaPosBorel`, `Matrix.SpecialLinearGroup.iwasawaSO_mul_iwasawaPosBorel`, `Matrix.SpecialLinearGroup.iwasawa_unique`, `Matrix.SpecialLinearGroup.continuous_iwasawaSO`, `Matrix.SpecialLinearGroup.continuous_iwasawaPosBorel`: explicit continuous `3 × 3` Gram–Schmidt Iwasawa decomposition and its uniqueness.
- `Matrix.SpecialLinearGroup.BorelFlagManifold`, `Matrix.SpecialLinearGroup.borelFlagManifoldHomeomorph`, `Matrix.SpecialLinearGroup.borelFlagMulActionInt`: compact Hausdorff full flag manifold with continuous actions of `SL(3, ℝ)` and `SL(3, ℤ)`.

**Sources**: [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*


### Set-Valued Cover Order, Cover Join Subadditivity, and Opposite-Face Cube Covers

`PaperLib.Dynamics.Amenable.CoverJoin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/CoverJoin.lean) · 58 public theorems · 7 definitions · 1,391 lines

Flags: 1 formalization caveat

This module develops set-valued cover ply, cover order, and cover dimension (`Dynamics.setCoverPly`, `Dynamics.setCoverOrder`, `Dynamics.setCoverDim`), exact bridges to finite-cover order/dimension (`Dynamics.coverOrder`, `Dynamics.coverDim`) and Lebesgue covering dimension (`HasCoverOrderLE`, `HasCoveringDimLE`), Lindenstrauss–Weiss cover-join and product-cover subadditivity on compact Hausdorff spaces (`[LiW00, Cor. 2.5]`), Lindenstrauss–Weiss's exact cover-dimension calculation for opposite-face-disjoint covers of the $N$-cube `[0, 1]^N` via Brouwer's fixed-point theorem (`[LiW00, Lemma 3.2]`), and a compact non-$T_1$ counterexample on `FinThreeWedge × FinThreeWedge` showing necessity of separation hypotheses for subadditivity.

**Main declarations**

- `Dynamics.setCoverPly`, `Dynamics.setCoverOrder`, `Dynamics.setCoverDim`: set-valued cover ply $\mathrm{ply}(\mathcal{C})$, order $\mathrm{ord}(\mathcal{C}) = \mathrm{ply}(\mathcal{C}) - 1$, and cover dimension $\mathcal{D}(\mathcal{C})$ in $\mathbb{N}_\infty$.
- `Dynamics.setCoverPly_coe_finset`, `Dynamics.setCoverOrder_coe_finset`, `Dynamics.setCoverDim_coe_finset`, `Dynamics.hasCoverOrderLE_iff_setCoverOrder_le`, `Dynamics.setCoverDim_le_of_hasCoveringDimLE`: exact bridges to `Dynamics.coverOrder`, `Dynamics.coverDim`, `HasCoverOrderLE`, and `HasCoveringDimLE`.
- `Dynamics.setCoverDim_coverJoin_le`, `Dynamics.coverDim_coverJoin_le`, `Dynamics.coverDim_finset_coverJoin_le`, `Dynamics.coverProd`, `Dynamics.setCoverDim_coverProd_le`: Lindenstrauss–Weiss subadditivity of cover dimension under binary joins, group-action joins, and products on compact Hausdorff spaces.
- `Dynamics.oppositeFaceDisjoint`, `Dynamics.unitCubeBoxCover`, `Dynamics.setCoverDim_eq_of_oppositeFaceDisjoint`, `Dynamics.setCoverDim_unitCubeBoxCover`: exact cover dimension $N$ for any open cover of $[0, 1]^N$ whose members avoid opposite faces.
- `Dynamics.finThreeWedge_prod_coverJoin_sharpness`, `Dynamics.not_t1Space_finThreeWedge_prod`: compact non-$T_1$ sharpness witness where $\mathcal{D}(\alpha) \le 1$, $\mathcal{D}(\beta) \le 1$, and $\mathcal{D}(\alpha \vee \beta) = 3 > 1 + 1$.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; Engelking 1989, *General Topology*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


### Cubical Cover-Order Lower Bound and Canonical Full-Shift Action

`PaperLib.Dynamics.Amenable.CubicalLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/CubicalLowerBound.lean) · 13 public theorems · 3 definitions · 428 lines

This module establishes the cubical open-cover order lower bound via general-position perturbation and Brouwer's fixed-point theorem, together with the canonical continuous left translation shift action and basic open-cover pullback inequalities needed for mean-dimension computations on full shifts and subshifts.

**Main declarations**

- `Dynamics.unitCubeCover`, `Dynamics.unitCubeCover_def`, `Dynamics.mem_unitCubeCover_iff`, `Dynamics.isOpen_mem_unitCubeCover`, `Dynamics.iUnion_unitCubeCover_eq_univ`: standard boundary-avoiding $2^M$-element open cover of $[0, 1]^M$.
- `Dynamics.coverOrder_ge_of_no_opposite_faces`, `Dynamics.hasCoveringDimLE_pi_unitInterval`, `Dynamics.coverDim_unitCubeCover`: Brouwer fixed-point cover-order lower bound $\mathrm{ord}(\mathcal{V}) \ge M + 1$ for covers separating opposite faces of $[0, 1]^M$, unit-cube covering dimension bound, and exact cover dimension $\dim(\mathcal{U}_M) = M + 1$.
- `Dynamics.shiftMulAction`, `Dynamics.shiftMulAction_smul`, `Dynamics.continuousConstSMul_shiftMulAction`: canonical continuous left translation shift action `(g • x) h = x (g⁻¹ * h)` of a group $G$ on configurations $G \to K$.
- `Dynamics.coverDim_preimage_le`, `Dynamics.coverDim_le_of_continuous_factor_dim`, `Dynamics.finsetCoverJoin_preimage_eq`, `Dynamics.exists_finset_open_refinement_product`: cover-dimension pullback and finite product-basis refinement lemmas.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; Engelking 1989, *General Topology*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


### Flag Boundary Piece and Equivariant Flag Map for `SL(3, ℤ)`

`PaperLib.Dynamics.Amenable.FlagBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/FlagBoundary.lean) · 77 public theorems · 32 definitions · 1,375 lines

This module develops the boundary geometry of `Ultrafilter.Boundary (SpecialLinearGroup (Fin 3) ℤ)` under the two-sided action of `SL(3, ℤ) × SL(3, ℤ)`, establishes the singular value decomposition and Frobenius-normalized ultrafilter limits on `SL(3, ℤ)`, characterizes the closed `(SL(3, ℤ) × SL(3, ℤ))`-invariant boundary piece `flagBoundaryPiece` in terms of rank-one limits, constructs the continuous `(SL(3, ℤ) × SL(3, ℤ))`-equivariant map `flagBoundaryMap : C(flagBoundaryPiece, BorelFlagManifold)` into the full flag manifold, and provides an involution-set criterion together with a nonemptiness witness under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`twoSidedSMul`, `twoSidedSMul_def`, `twoSidedMulAction`, `twoSidedMulAction_smul`, `twoSidedBoundarySMul`, `coe_twoSidedBoundarySMul`, `mem_twoSidedBoundarySMul_iff`, `twoSidedBoundaryMulAction`, `twoSidedBoundaryMulAction_smul`, `continuous_twoSidedBoundarySMul`, `twoSidedBoundaryContinuousConstSMul`, `frobNorm`, `frobNorm_def`, `frobNorm_nonneg`, `frobNorm_sq`, `frobNorm_sq_eq_trace`, `frobNorm_transpose`, `frobNorm_smul`, `frobNorm_neg`, `frobNorm_mul_le`, `abs_entry_le_frobNorm`, `frobNorm_eq_zero_iff`, `frobNorm_pos_of_ne_zero`, `continuous_frobNorm`, `frobNorm_specialOrthogonal_mul`, `frobNorm_mul_specialOrthogonal`, `invTranspose`, `coe_invTranspose`, `invTranspose_one`, `invTranspose_mul`, `invTranspose_inv`, `invTranspose_invTranspose`, `invTransposeInt`, `coe_invTransposeInt`, `map_invTransposeInt`, `invTransposeInt_invTransposeInt`, `invTransposeBoundary`, `coe_invTransposeBoundary`, `frobNorm_pos`, `one_le_frobNorm_int` …

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Raghunathan 1972](https://doi.org/10.1007/978-3-642-86426-1), *Discrete Subgroups of Lie Groups*; [Ozawa 2000](https://doi.org/10.1016/s0764-4442(00)00248-2), *Amenable actions and exactness for discrete groups*; [Anantharaman-Delaroche 2002](https://doi.org/10.1090/s0002-9947-02-02978-1), *Amenability and exactness for dynamical systems and their C*-algebras*


### Følner Sequences, Banach Density, Bohr Neighborhoods, and Piecewise Bohr Sets

`PaperLib.Dynamics.Amenable.FolnerDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/FolnerDensity.lean) · 98 public theorems · 9 definitions · 1,468 lines

This module develops Følner sequences and sequential upper Banach density on groups (`Group.IsFolnerSeq`, `Group.seqUpperDensity`, `Group.folnerUpperBanachDensity`, and `@[to_additive]` counterparts), equates `folnerUpperBanachDensity` with `MulAction.upperBanachDensity` on countable discrete amenable and abelian groups, proves full density calculus and finite-window hitting bounds, and studies Bohr neighborhoods, piecewise Bohr sets, piecewise syndeticity, and the Bohr compactification `AddRaikovCompletion (Bohr G)`.

**Main declarations**

- `Group.IsFolnerSeq` (`AddGroup.IsFolnerSeq`), `Group.seqUpperDensity` (`AddGroup.seqUpperDensity`), `Group.folnerUpperBanachDensity` (`AddGroup.folnerUpperBanachDensity`).
- `Group.seqUpperDensity_le_upperBanachDensity`, `Group.folnerUpperBanachDensity_le_upperBanachDensity`, `Group.exists_isFolnerSeq_tendsto_density_eq_upperBanachDensity`, `Group.folnerUpperBanachDensity_eq_upperBanachDensity`, `AddCommGroup.folnerUpperBanachDensity_eq_upperBanachDensity`, `AddCommGroup.exists_isFolnerSeq_tendsto_density_eq_folnerUpperBanachDensity`.
- `AddEquiv.folnerUpperBanachDensity_image`, `AddEquiv.folnerUpperBanachDensity_preimage`, `AddSubgroup.isFolnerSeq_of_monotone_iSup_eq_top`, `AddCommGroup.exists_sub_inter_finset_card_ge_mul_folnerUpperBanachDensity`.
- `AddCommGroup.IsBohrNbhdAt`, `AddCommGroup.IsBohrNbhd`, `AddCommGroup.IsBohrNbhd.folnerUpperBanachDensity_pos`, `AddCommGroup.IsPiecewiseBohr`, `AddCommGroup.IsPiecewiseBohr.sub_self_contains_bohrNbhdAt_zero`, `AddCommGroup.isPiecewiseBohr_of_folnerUpperBanachDensity_eq_one`, `AddCommGroup.IsPiecewiseSyndetic`, `AddCommGroup.IsPiecewiseBohr.isPiecewiseSyndetic`, `AddCommGroup.IsPiecewiseSyndetic.folnerUpperBanachDensity_pos`.
- `AddCommGroup.BohrCompactification`, `AddCommGroup.bohrCompactificationHom`, `AddCommGroup.denseRange_bohrCompactificationHom`, `AddCommGroup.closure_bohrCompactificationHom_eq_univ_of_dense_bohr`, `AddCommGroup.addHaarMeasure_closure_bohrCompactificationHom_eq_one_of_dense_bohr`.
- Concrete `[Nontrivial]` separation witnesses on `ℤ`: `AddCommGroup.folnerUpperBanachDensity_even_int_pos`, `AddCommGroup.folnerUpperBanachDensity_even_int_lt_one`, `AddCommGroup.folnerUpperBanachDensity_singleton_zero_int`, `AddCommGroup.isPiecewiseBohr_even_int`, `AddCommGroup.not_isPiecewiseBohr_singleton_zero_int`.

**Sources**: [Rudin 1990](https://doi.org/10.1002/9781118165621), *Fourier Analysis on Groups*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Følner 1954](https://doi.org/10.7146/math.scand.a-10389), *Generalization of a theorem of Bogoliouboff to topological groups. With an appendix on Banach mean values in nonabelian groups*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*


### Functoriality of Mean Dimension and Full Shifts over Cubes

`PaperLib.Dynamics.Amenable.FullShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/FullShift.lean) · 14 public theorems · 3 definitions · 663 lines

This module establishes functoriality of mean topological dimension, general projective and cube-slice cover-dimension bounds for cube subshifts, and the exact mean topological dimension of finite- and infinite-dimensional cube full shifts:

1. **Functoriality of mean dimension**: monotonicity of `MulAction.HasMeanDimLT` and `MulAction.meanDim` under closed $G$-invariant subspaces (`MulAction.meanDim_le_of_isClosed_invariant`), and invariance under $G$-equivariant homeomorphisms (`MulAction.meanDim_congr_equivariant`).
2. **Projective and cube-slice cover-dimension bounds**: thickened window cardinality estimates (`Dynamics.card_mul_finset_le`), covering dimension of finite cube products (`Dynamics.hasCoveringDimLE_pi_fin_cube`), and projective upper and cube-slice lower bounds for group-join covers on cube subshifts (`MulAction.coverDim_finsetCoverJoin_shift_cube_le`, `MulAction.coverDim_finsetCoverJoin_cube_ge_of_subset`).
3. **Exact mean dimension of cube and Hilbert-cube full shifts**: for every infinite group $G$ and every $d \in \mathbb{N}$, $\mathrm{mdim}(G \curvearrowright ([0, 1]^d)^G) \le d$ (`MulAction.meanDim_shift_cube_le`); when $G$ admits counting-measure Følner sets (`TauCeti.HasFoelnerSets G`), equality holds (`MulAction.meanDim_shift_cube`) and the Hilbert-cube full shift satisfies $\mathrm{mdim}(G \curvearrowright ([0, 1]^{\mathbb{N}})^G) = \infty$ (`MulAction.meanDim_shift_hilbertCube`), with concrete specializations to $\mathbb{Z}$ and $\mathbb{Z}^k$ ($k \ge 1$).

**Main declarations**

- `MulAction.invariantSubtypeAction`: canonical restriction of a left group action to a $G$-invariant subset.
- `MulAction.hasMeanDimLT_of_isClosed_invariant`, `MulAction.meanDim_le_of_isClosed_invariant`, `MulAction.hasMeanDimLT_congr_equivariant`, `MulAction.meanDim_congr_equivariant`: closed invariant subspace monotonicity and equivariant homeomorphism invariance.
- `Dynamics.card_mul_finset_le`, `Dynamics.hasCoveringDimLE_pi_fin_cube`, `MulAction.coverDim_finsetCoverJoin_shift_cube_le`, `MulAction.coverDim_finsetCoverJoin_cube_ge_of_subset`: thickened window cardinality, finite cube product covering dimension, and subshift group-join cover-dimension bounds.
- `MulAction.meanDim_shift_cube_le`, `MulAction.meanDim_shift_cube`, `MulAction.meanDim_shift_hilbertCube`, `MulAction.meanDim_shift_int_cube`, `MulAction.meanDim_shift_int_hilbertCube`, `MulAction.meanDim_shift_intPow_cube`: exact mean dimension of finite- and infinite-dimensional cube full shifts.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Coornaert & Krieger 2005](https://doi.org/10.3934/dcds.2005.13.779), *Mean topological dimension for actions of discrete amenable groups*


### Completely Positive Mean Dimension, Completely Infinite Entropy, and Path-Connected Full Shifts

`PaperLib.Dynamics.Amenable.FullShiftFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/FullShiftFactor.lean) · 23 public theorems · 7 definitions · 999 lines

This module develops completely positive mean topological dimension, completely infinite topological entropy, open-cover entropy monotonicity under topological semiconjugacies (`Dynamics.IsTopologicalSemiconj` / `Dynamics.IsTopologicalFactor`), the cube-face separation lower bound for Gromov width dimension, and the Lindenstrauss–Weiss / Li / Coornaert theorem that every nontrivial compact metrizable factor of a two-sided full shift $(K^\mathbb{Z}, \sigma)$ over a path-connected compact metrizable alphabet $K$ has positive mean dimension and infinite topological entropy. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Dynamics.HasCompletelyPositiveMeanDim`: every nontrivial compact metrizable factor of `(X, T)` has strictly positive Gromov mean dimension.
- `Dynamics.HasCompletelyInfiniteEntropy`: every nontrivial compact metrizable factor of `(X, T)` has infinite Adler–Konheim–McAndrew topological entropy.
- `Dynamics.FactorEntropyMeanDimConjecture`: open conjecture asserting equivalence between completely infinite entropy and completely positive mean dimension for compact metrizable homeomorphisms.

**Main results**

- `Dynamics.IsTopologicalSemiconj.akmEntropy_le`: monotonicity of Adler–Konheim–McAndrew open-cover entropy under topological semiconjugacies.
- `Dynamics.HasCompletelyPositiveMeanDim.meanDim_pos`, `Dynamics.HasCompletelyInfiniteEntropy.akmEntropy_eq_top`, `Dynamics.HasCompletelyInfiniteEntropy.coverEntropy_eq_top`: universe-polymorphic factor elimination lemmas.
- `Dynamics.HasCompletelyPositiveMeanDim.of_factor`, `Dynamics.HasCompletelyInfiniteEntropy.of_factor`, `Dynamics.IsTopologicallyConjugate.hasCompletelyPositiveMeanDim_iff`, `Dynamics.IsTopologicallyConjugate.hasCompletelyInfiniteEntropy_iff`, `Dynamics.HasCompletelyPositiveMeanDim.of_iterate`, `Dynamics.HasCompletelyInfiniteEntropy.of_iterate`: factor, conjugacy, and iterate permanence.
- `Dynamics.le_widimWith_of_cube_face_sep`: cube-face separation lower bound $\mathrm{widim}_\varepsilon(Y, \rho_Y) \ge k$ for continuous maps $[0, 1]^k \to Y$.
- `Dynamics.meanDim_pos_of_factor_twoSidedShift`, `Dynamics.akmEntropy_eq_top_of_factor_twoSidedShift`, `Dynamics.coverEntropy_eq_top_of_factor_twoSidedShift`, `Dynamics.hasCompletelyPositiveMeanDim_twoSidedShift`, `Dynamics.hasCompletelyInfiniteEntropy_twoSidedShift`: positive mean dimension and infinite topological entropy for nontrivial factors of path-connected full shifts.
- `Dynamics.hasCompletelyInfiniteEntropy_iff_hasCompletelyPositiveMeanDim_twoSidedShift`, `Dynamics.exists_hasCompletelyPositiveMeanDim_and_not`: confirmation of the factor conjecture for path-connected full shifts, together with positive and negative examples.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Lindenstrauss 1999](https://doi.org/10.1007/bf02698858), *Mean dimension, small entropy factors and an embedding theorem*


### Gromov Mean Dimension, Følner Equivalence, and Full Shifts

`PaperLib.Dynamics.Amenable.GromovMeanDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/GromovMeanDimension.lean) · 55 public theorems · 6 definitions · 1,405 lines

Flags: 2 formalization caveats

This module develops Gromov's metric formulation of mean topological dimension via Bowen–Dinaburg dynamical metrics $\rho_n$ and $\rho_F$, proves subadditivity and Fekete convergence of $\mathrm{widim}_\varepsilon(X, \rho_n) / n$, establishes metric independence, shifted-interval Følner convergence, and equivalence with `MulAction.meanDim` for self-homeomorphisms of compact metrizable spaces, and proves iterate/power scaling, dynamical embedding monotonicity, and exact mean-dimension formulas for full shifts over $[0, 1]^D$ and $[0, 1]^\mathbb{N}$.

**Main declarations**

- `Dynamics.dynDist`, `Dynamics.dynDistFinset`, `TopologicalSpace.IsCompatibleMetric.dynDist`, `TopologicalSpace.IsCompatibleMetric.dynDistFinset`, `Dynamics.widimWith_dynDistFinset_image_add_left`, `Dynamics.widimWith_dynDistFinset_union_le`: dynamical metrics $\rho_n$ and $\rho_F$, topological compatibility, shift invariance, and union subadditivity.
- `Dynamics.meanWidimWith`, `Metric.meanWidim`, `Dynamics.widimWith_dynDist_add_le`, `Dynamics.tendsto_widimWith_dynDist_div_atTop`, `Dynamics.le_meanWidimWith_of_subseq`: scale-$\varepsilon$ mean width dimension, subadditivity, and Fekete convergence.
- `Dynamics.meanDim`, `Dynamics.meanDim_eq_sSup_meanWidimWith`, `Dynamics.tendsto_meanWidimWith_nhdsGT_zero`, `Dynamics.tendsto_widimWith_dynDistFinset_Ico_div_atTop`, `Homeomorph.mulActionMultiplicativeInt`, `Dynamics.meanDim_homeomorph_eq_mulAction_meanDim`: Gromov mean dimension, metric independence, shifted-interval Følner convergence, and equivalence with `MulAction.meanDim`.
- `Dynamics.meanDim_of_isEmpty`, `Dynamics.meanDim_id`, `Dynamics.meanDim_eq_zero_of_coveringDim_lt_top`, `Dynamics.meanDim_le_of_semiconj_injective`, `Dynamics.DynamicalEmbedsIn.meanDim_le`, `Dynamics.IsTopologicallyConjugate.meanDim_eq`, `Dynamics.meanDim_iterate`, `Dynamics.meanDim_homeomorph_symm`, `Dynamics.meanDim_homeomorph_zpow`, `Dynamics.meanDim_twoSidedShift_le_coveringDim`, `Dynamics.meanDim_twoSidedShift_pi_unitInterval`, `Dynamics.meanDim_twoSidedShift_unitInterval`, `Dynamics.meanDim_twoSidedShift_nat_unitInterval`, `Dynamics.not_dynamicalEmbedsIn_twoSidedShift_pi_unitInterval_of_lt_meanDim`, `Dynamics.not_dynamicalEmbedsIn_twoSidedShift_unitInterval_of_one_lt_meanDim`.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Gromov 1999](https://doi.org/10.1023/a:1009841100168), *Topological invariants of dynamical systems and spaces of holomorphic maps: I*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


### Mean Topological Dimension and Function Perturbation Encoding

`PaperLib.Dynamics.Amenable.MeanDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/MeanDimension.lean) · 56 public theorems · 10 definitions · 1,153 lines

Flags: 1 formalization caveat

This module formalizes finite open-cover order and dimension, group-join covers, mean topological dimension for group actions, honest partitions of unity on pseudometric spaces, general-position perturbation in the unit cube $[0, 1]^N$, and Gutman–Tsukamoto's function perturbation encoding lemma.

**Main declarations**

- `Dynamics.coverOrder`, `Dynamics.coverDim`, `Dynamics.coverRestrict`, `Dynamics.coverSmul`, `Dynamics.finsetCoverJoin`: order $\mathrm{ord}(\mathcal{U})$, cover dimension $\dim(\mathcal{U})$, subspace restriction, group translation, and group-join $\bigvee_{g \in S} g^{-1} \mathcal{U}$.
- `MulAction.HasMeanDimLT`, `MulAction.meanDim`: mean topological dimension predicate $\mathrm{mdim}(G \curvearrowright X) < M$ and extended real value in $[0, \infty]$.
- `Dynamics.openIndicatorFn`, `Dynamics.exists_honest_partitionOfUnity`: continuous distance-to- complement indicators and honest partitions of unity on pseudometric spaces.
- `Dynamics.Encodes`, `Dynamics.not_pi_Ioo_subset_biUnion_submodule`, `Dynamics.exists_linearIndependent_pi_near`, `Dynamics.exists_perturbation_encodes`: cover encoding predicate, box avoidance of proper subspaces, general-position perturbation in $[0, 1]^N$, and coordinate-projection encoding.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Gutman & Tsukamoto 2020](https://doi.org/10.1007/s00222-019-00942-w), *Embedding minimal dynamical systems into Hilbert cubes*


### Ornstein–Weiss Measurable Castle Covering and the `(c, ε)`-Property

`PaperLib.Dynamics.Amenable.OrnsteinWeiss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/OrnsteinWeiss.lean) · 22 public theorems · 11 definitions · 1,435 lines

This module establishes atomlessness from essential freeness of infinite group actions on countably separated spaces, Ornstein–Weiss measurable Følner castle covering up to arbitrarily small measure remainder, and the `(c, ε)`-property for essentially free probability-preserving actions of infinite countable discrete amenable groups, together with positive and negative sharpness witnesses.

**Main declarations**

- `MeasureTheory.isAtomless_of_nullSingletonClass`, `MulAction.IsEssentiallyFree.of_isCancelSMul`, `MulAction.IsEssentiallyFree.nullSingletonClass`, `MulAction.IsEssentiallyFree.isAtomless`.
- `MeasureTheory.IsFolnerInvariantSet`, `MeasureTheory.isFolnerInvariantSet_def`, `MeasureTheory.isFolnerInvariantSet_iff`, `MeasureTheory.IsFolnerInvariantSet.measurableSet`, `MeasureTheory.IsFolnerInvariantSet.of_subset`, `MeasureTheory.IsFolnerInvariantSet.mono_const`.
- `MeasureTheory.exists_disjoint_folnerCastle_measureReal_gt`, `MeasureTheory.exists_isFolnerInvariantSet_measureReal_eq`, `MeasureTheory.exists_isFolnerInvariantSet_measureReal_eq_of_isCancelSMul`.
- `AddCircle.sqrtTwoRotationHom`, `AddCircle.sqrtTwoRotationHom_def`, `AddCircle.sqrtTwoRotationHom_apply`, `AddCircle.sqrtTwoMulAction`, `AddCircle.sqrtTwoMulAction_def`, `AddCircle.sqrtTwoMulAction_ofAdd_smul`, `AddCircle.isCancelSMul_sqrtTwoMulAction`, `AddCircle.smulInvariantMeasure_sqrtTwoMulAction`, `AddCircle.ergodicSMul_sqrtTwoMulAction`, `AddCircle.exists_isFolnerInvariantSet_sqrtTwoMulAction`, `MeasureTheory.not_exists_isFolnerInvariantSet_zmod_two`, `MeasureTheory.not_exists_isFolnerInvariantSet_trivial_dirac`.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; Bogachev 2007, *Measure theory. Vol. I, II*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*


### Ozawa's Calkin Factoring from Topological Amenability of the Stone–Čech Boundary

`PaperLib.Dynamics.Amenable.OzawaCalkin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/OzawaCalkin.lean) · 32 public theorems · 13 definitions · 1,096 lines

This module proves Ozawa's and Anantharaman-Delaroche's factoring theorem for quasi-regular $C^*$-algebras under standard Lean axioms: if a discrete group $G$ acts topologically amenably on the Stone–Čech boundary $\partial_\beta(G/H)$, then the Calkin-type quotient $C^*_{\lambda_{G/H}}(G) / \mathcal{I}_{\mathcal{K}}(G, H)$ factors canonically through the reduced group $C^*$-algebra $C^*_r(G)$ via a surjective unital $*$-homomorphism. When $C^*_r(G)$ is simple and $G/H$ is infinite, this factoring map is a $*$-isomorphism, yielding simplicity of the quotient and closed-ideal rigidity in $C^*_{\lambda_{G/H}}(G)$.

**Main definitions**

- `PaperLib.CStarAlgebra.diagLeftQuasiRegularCLM`, `PaperLib.CStarAlgebra.leftRegularProdIdCLM`: the diagonal unitary representation $\lambda_G \otimes \lambda_{G/H}$ and amplified left regular representation $\lambda_G \otimes 1$ on $\ell^2(G \times (G/H), \mathbb{C})$.
- `PaperLib.CStarAlgebra.fellAbsorptionEquiv`: Fell's absorption unitary equivalence $(U f)(g, z) = f(g, g^{-1} \cdot z)$ on $\ell^2(G \times (G/H), \mathbb{C})$.
- `PaperLib.CStarAlgebra.diagLeftQuasiRegularAlgHom`: extension of $\lambda_G \otimes \lambda_{G/H}$ to the complex group algebra $\mathbb{C}[G]$.
- `PaperLib.CStarAlgebra.reducedToQuasiRegularQuotientStarAlgHom`: the canonical surjective unital $*$-homomorphism $C^*_r(G) \twoheadrightarrow C^*_{\lambda_{G/H}}(G) / \mathcal{I}_{\mathcal{K}}(G, H)$ under topological amenability of $G \curvearrowright \partial_\beta(G/H)$.
- `PaperLib.CStarAlgebra.reducedEquivQuasiRegularQuotient`, `PaperLib.CStarAlgebra.reducedEquivQuasiRegularQuotientOfInfinite`: the resulting $*$-isomorphism when $C^*_r(G)$ is simple and $\mathcal{I}_{\mathcal{K}}(G, H) \neq \top$ (in particular when $G/H$ is infinite).

**Main results**

- `PaperLib.CStarAlgebra.norm_mk_quasiRegularCompactIdeal_eq_essentialNorm`, `PaperLib.CStarAlgebra.norm_mk_quasiRegularCompactIdeal`: isometric identification of the quotient norm modulo `quasiRegularCompactIdeal G H` with the essential norm in the ambient Calkin algebra.
- `PaperLib.CStarAlgebra.diagLeftQuasiRegularCLM_intertwine`, `PaperLib.CStarAlgebra.norm_diagLeftQuasiRegularAlgHom_le_reduced`: Fell's absorption intertwining identity and operator-norm domination by $C^*_r(G)$ on $\mathbb{C}[G]$.
- `PaperLib.CStarAlgebra.quasiRegularQuotient_norm_le_reduced`: Ozawa's Calkin-norm domination inequality $\lVert \lambda_{G/H}(x) + \mathcal{I}_{\mathcal{K}}(G, H) \rVert \le \lVert \lambda_G(x) \rVert_{C^*_r(G)}$ for all $x \in \mathbb{C}[G]$.
- `PaperLib.CStarAlgebra.reducedToQuasiRegularQuotientStarAlgHom_surjective`, `PaperLib.CStarAlgebra.reducedToQuasiRegularQuotientStarAlgHom_comp_fullToReduced`, `PaperLib.CStarAlgebra.reducedToQuasiRegularQuotientStarAlgHom_unique`: canonical factoring, uniqueness, and surjectivity of the quotient map through $C^*_r(G)$.
- `PaperLib.CStarAlgebra.quasiRegularCompactIdeal_ne_top_iff_infinite`, `PaperLib.CStarAlgebra.isSimpleCStarAlgebra_quasiRegularQuotient`, `PaperLib.CStarAlgebra.eq_quasiRegularCompactIdeal_of_le_of_ne_top`, `PaperLib.CStarAlgebra.eq_quasiRegularCompactIdeal_of_ne_bot_of_ne_top`: properness criterion, simplicity of the Calkin quotient, and closed-ideal rigidity under quasi-regular spectral gap.

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Ozawa 2000](https://doi.org/10.1016/s0764-4442(00)00248-2), *Amenable actions and exactness for discrete groups*; [Anantharaman-Delaroche 2002](https://doi.org/10.1090/s0002-9947-02-02978-1), *Amenability and exactness for dynamical systems and their C*-algebras*


### Stone–Čech Boundary of a Set and Equivariant Pullback of Topological Amenability

`PaperLib.Dynamics.Amenable.StoneCechBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/StoneCechBoundary.lean) · 54 public theorems · 8 definitions · 845 lines

This module develops the **Stone–Čech boundary** (corona) `Ultrafilter.Boundary Z` of an arbitrary set `Z : Type u` directly on `Ultrafilter Z` without requiring a prior topology on `Z`, proves its clopen-partition approximation property for continuous maps into pseudometric spaces, establishes covariant functoriality along finite-fiber and injective maps together with left group actions and comparison homeomorphisms to `StoneCech Z` in the discrete case, and proves equivariant pullback and finite-index coset permanence for `MulAction.IsTopologicallyAmenable` under standard Lean axioms.

**Main declarations**

- `Ultrafilter.boundary`, `Ultrafilter.boundary_def`, `Ultrafilter.mem_boundary_iff`, `Ultrafilter.mem_boundary_iff_forall_finite`, `Ultrafilter.pure_notMem_boundary`, `Ultrafilter.boundary_eq_compl_range_pure`, `Ultrafilter.isClosed_boundary`: the Stone–Čech corona `{ω : Ultrafilter Z | (ω : Filter Z) ≤ Filter.cofinite}` inside `Ultrafilter Z`.
- `Ultrafilter.Boundary`, `Ultrafilter.instCompactSpaceBoundary`, `Ultrafilter.nonempty_boundary_iff`, `Ultrafilter.isEmpty_boundary_iff`: the compact Hausdorff totally disconnected subtype `↥(Ultrafilter.boundary Z)` and its nonemptiness characterization `Nonempty (Boundary Z) ↔ Infinite Z`.
- `Ultrafilter.basicClopen`, `Ultrafilter.isOpen_basicClopen`, `Ultrafilter.isClosed_basicClopen`, `Ultrafilter.isClopen_basicClopen`, `Ultrafilter.nonempty_basicClopen_iff`, `Ultrafilter.exists_disjoint_clopen_partition_of_continuous`: basic clopen subsets of `Boundary Z` and finite pairwise-disjoint infinite-set clopen approximations of continuous maps into pseudometric spaces.
- `Ultrafilter.map_mem_boundary`, `Ultrafilter.continuous_ultrafilterMap`, `Ultrafilter.Boundary.map`, `Ultrafilter.Boundary.isClosedEmbedding_map`, `Ultrafilter.Boundary.range_map_of_injective`: continuous functoriality of `Boundary` along finite-fiber maps and closed-clopen embeddings along injective maps.
- `Ultrafilter.smulUltrafilter`, `Ultrafilter.instMulActionBoundary`, `Ultrafilter.instContinuousConstSMulBoundary`, `Ultrafilter.Boundary.map_smul`, `Ultrafilter.stoneCechHomeomorph`, `Ultrafilter.stoneCechBoundaryHomeomorph`: induced left group actions on `Boundary Z` and canonical homeomorphisms with `StoneCech Z` and its compactification remainder for discrete `Z`.
- `MulAction.IsTopologicallyAmenable.of_equivariant_continuousMap`, `MulAction.IsTopologicallyAmenable.subMulAction`, `MulAction.IsTopologicallyAmenable.invariantSubspace`, `MulAction.finite_preimage_quotientMapOfLE`, `MulAction.IsTopologicallyAmenable.ultrafilterBoundary_quotient_of_finiteIndex`: equivariant continuous pullback and finite-index subgroup coset boundary permanence for topological amenability, together with concrete positive and negative witnesses on `Ultrafilter.Boundary ℕ` and `Ultrafilter.Boundary Bool`.

**Sources**: Engelking 1989, *General Topology*; [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Ozawa 2000](https://doi.org/10.1016/s0764-4442(00)00248-2), *Amenable actions and exactness for discrete groups*


### Beatty–Sturmian Hulls and Subshifts of Prescribed Mean Dimension

`PaperLib.Dynamics.Amenable.SturmianSubshift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/SturmianSubshift.lean) · 9 public theorems · 6 definitions · 733 lines

This module constructs Beatty–Sturmian binary support hulls and closed shift-invariant Sturmian cube subshifts inside $([0, 1]^d)^{\mathbb{Z}}$, proving that every real number $\rho \in [0, d]$ is realized as the exact mean topological dimension of a closed $\mathbb{Z}$-subshift:

1. **Beatty–Sturmian hulls and cube subshifts**: for every slope $\alpha \in \mathbb{R}$, the indicator sequence `Dynamics.beattySeq α` generates a closed shift-invariant binary hull `Dynamics.beattyHull α`, and `Dynamics.sturmianCubeSubshift d α` consists of configurations in $([0, 1]^d)^{\mathbb{Z}}$ supported on some $\omega \in \Omega_\alpha$.
2. **Exact and prescribed mean dimension**: for every $d \in \mathbb{N}$ and $\alpha \in [0, 1]$, combining relative upper Banach density on $\mathbb{Z}$, the finite closed sum theorem for covering dimension, and cubical slice embeddings yields $\mathrm{mdim}(\mathbb{Z} \curvearrowright Y_{d, \alpha}) = d \alpha$ (`MulAction.meanDim_sturmianCubeSubshift`), hence a closed shift-invariant subshift of mean dimension $\rho$ for every $\rho \in [0, d]$ (`MulAction.exists_subshift_meanDim_eq`).

**Main definitions**

- `Dynamics.beattySeq`, `Dynamics.beattyHull`, `Dynamics.sturmianCubeSubshift`: Beatty–Sturmian indicator sequence, support hull, and Sturmian cube subshift.
- `MulAction.sturmianCubeAction`: restricted left-translation action of `Multiplicative ℤ` on `Dynamics.sturmianCubeSubshift d α`.

**Main results**

- `Dynamics.isClosed_sturmianCubeSubshift`, `Dynamics.smul_mem_sturmianCubeSubshift`, `MulAction.continuousConstSMul_sturmianCubeAction`: closedness, shift-invariance, and continuous restricted $\mathbb{Z}$-action on $Y_{d, \alpha}$.
- `MulAction.meanDim_sturmianCubeSubshift`, `MulAction.exists_subshift_meanDim_eq`: exact mean dimension $\mathrm{mdim}(\mathbb{Z} \curvearrowright Y_{d, \alpha}) = d \alpha$ and existence of closed shift-invariant subshifts of $([0, 1]^d)^{\mathbb{Z}}$ with arbitrary prescribed mean dimension $\rho \in [0, d]$.

**Sources**: Engelking 1989, *General Topology*


### Subspace Cube Volume and Lattice Tubes in Euclidean Space

`PaperLib.Dynamics.Amenable.SubspaceVolume` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/SubspaceVolume.lean) · 38 public theorems · 9 definitions · 990 lines

This module formalizes real and integer cubes in $\mathbb{R}^k$ and $\mathbb{Z}^k$, the $h$-dimensional volume $\mathrm{vol}_h(V \cap [-N, N]^k)$ of a linear subspace $V \subseteq \mathbb{R}^k$ intersected with $[-N, N]^k$, uniform two-sided volume bounds independent of $V$, the exact volume for coordinate hyperplanes, and lattice tubes $B_r(V) \subseteq \mathbb{Z}^k$ together with the finite-shift covering lemma used to establish radius independence of directional mean dimension.

**Main definitions**

- `EuclideanSpace.realCube`: the closed real cube $[-N, N]^k \subseteq \mathbb{R}^k$.
- `EuclideanSpace.subspaceCubeVol`: the intrinsic $h$-dimensional Lebesgue volume $\mathrm{vol}_h(V \cap [-N, N]^k)$ of a linear subspace $V \subseteq \mathbb{R}^k$.
- `Dynamics.intCube`, `Dynamics.intCubeBoundary`: integer cubes $[-N, N]^k \subseteq \mathbb{Z}^k$ and their boundaries $\partial[-N, N]^k$.
- `Dynamics.intVecToEuclidean`: canonical embedding $\mathbb{Z}^k \hookrightarrow \mathbb{R}^k$.
- `Dynamics.latticeTube`: lattice tube $B_r(V) \subseteq \mathbb{Z}^k$ around a linear subspace $V \subseteq \mathbb{R}^k$.

**Main results**

- `EuclideanSpace.isCompact_realCube`, `EuclideanSpace.convex_realCube`, `EuclideanSpace.volume_realCube`: compactness, convexity, and $k$-dimensional Lebesgue measure of $[-N, N]^k$.
- `EuclideanSpace.subspaceCubeVol_eq_of_orthonormalBasis`, `EuclideanSpace.subspaceCubeVol_bounds`, `EuclideanSpace.exists_subspaceCubeVol_bounds`, `EuclideanSpace.subspaceCubeVol_orth_single`: orthonormal-basis invariance, uniform two-sided bounds $C_1 N^h \le \mathrm{vol}_h(V \cap [-N, N]^k) \le C_2 N^h$ independent of $V$, and exact coordinate-hyperplane volume $(2N)^{k-1}$.
- `Dynamics.card_intCube`, `Dynamics.card_intCubeBoundary_le`: integer-cube and boundary cardinality formulas.
- `Dynamics.exists_intVec_dist_lt_of_sqrt_div_two_lt`, `Dynamics.infinite_latticeTube`, `Dynamics.exists_finset_latticeTube_inter_intCube_subset`: lattice rounding approximation, infinitude for $V \ne \{0\}$ and $r > \sqrt{k}/2$, and the $N$-independent finite-shift covering lemma.

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*; [Gutman & Tsukamoto 2020](https://doi.org/10.1007/s00222-019-00942-w), *Embedding minimal dynamical systems into Hilbert cubes*


### Topologically Amenable Group Actions and the GGKN Paradoxical Triple Theorem

`PaperLib.Dynamics.Amenable.TopologicallyAmenable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/TopologicallyAmenable.lean) · 32 public theorems · 12 definitions · 1,138 lines

This module develops **topologically amenable** left group actions on topological spaces via continuous maps into the $\ell^1(G)$-probability simplex, establishes persistence under discrete amenability and subgroup restriction, proves the Gardella–Geffen–Kranz–Naryshkin (GGKN) paradoxical-triple theorem for topologically amenable actions of groups containing `FreeGroup (Fin 2)`, and exhibits the obstruction from invariant Borel probability measures together with concrete `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `MulAction.IsProbVector`, `MulAction.isProbVector_def`, `MulAction.isProbVector_iff`: discrete probability vectors inside `lp (fun _ : G ↦ ℝ) 1`.
- `MulAction.leftTranslateL1`, `MulAction.leftTranslateL1_def`, `MulAction.leftTranslateL1_apply`, `MulAction.norm_leftTranslateL1`, `MulAction.isProbVector_leftTranslateL1`, `MulAction.tsum_set_leftTranslateL1`: isometric left translation on `lp (fun _ : G ↦ ℝ) 1`.
- `MulAction.IsTopologicallyAmenable`, `MulAction.isTopologicallyAmenable_def`, `MulAction.isTopologicallyAmenable_iff`, `MulAction.isTopologicallyAmenable_iff_tendsto_sSup`: topological amenability of a left group action via continuous approximately equivariant maps `X → lp (fun _ : G ↦ ℝ) 1`.
- `MulAction.isTopologicallyAmenable_of_amenable`: every action of a countable discrete amenable group is topologically amenable.
- `MulAction.IsTopologicallyAmenable.compHom_injective`: topological amenability passes along any injective group homomorphism via right-coset summation.
- `MulAction.exists_paradoxical_triple_of_isTopologicallyAmenable`: the Gardella–Geffen–Kranz–Naryshkin (GGKN) paradoxical-triple theorem for topologically amenable actions of groups containing `FreeGroup (Fin 2)`.
- `MulAction.not_paradoxical_triple_of_four_le_card_of_invariantProbMeasure`, `MulAction.not_exists_paradoxical_triple_of_invariantProbMeasure`, `MulAction.not_isTopologicallyAmenable_of_exists_invariantProbMeasure`: invariant Borel probability measure obstruction to the GGKN conclusion and topological amenability.
- `MulAction.trivialMulAction`, `MulAction.trivialMulAction_smul`, `MulAction.isTopologicallyAmenable_multiplicative_int_bool`, `MulAction.not_isTopologicallyAmenable_freeGroup_bool`: `[Nontrivial]` positive and negative witnesses on `Bool`.

**Sources**: [Brown & Ozawa 2008](https://doi.org/10.1090/gsm/088), *C*-Algebras and Finite-Dimensional Approximations*; [Anantharaman-Delaroche 2002](https://doi.org/10.1090/s0002-9947-02-02978-1), *Amenability and exactness for dynamical systems and their C*-algebras*; [Gardella, Geffen, Kranz & Naryshkin 2023](https://doi.org/10.1515/crelle-2023-0012), *Classifiability of crossed products by nonamenable groups*


### Simultaneous Topological Castle Overwrite Step

`PaperLib.Dynamics.Amenable.UniformRokhlin.CastleStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/UniformRokhlin/CastleStep.lean) · 1 public theorems · 9 definitions · 1,353 lines

This module formalizes the simultaneous topological castle overwrite step for open `(K₁, ε₁)`-invariant small-boundary castles under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), used in the proof of the Kerr–Szabó theorem.

**Main results**

- `PaperLib.Dynamics.exists_openSmallBoundaryCastle_step`: topological Rokhlin castle overwrite step increasing every invariant probability measure on the support when the remainder exceeds a threshold.

**Literature-linked results**

- *theorem, close match* — Proves the simultaneous topological Rokhlin castle overwrite step increasing every invariant probability measure on the support when the remainder measure exceeds eta_0. (1 declaration; Kerr & Szabó 2020)

**Sources**: [Kerr & Szabó 2020](https://doi.org/10.1007/s00220-019-03519-z), *Almost finiteness and the small boundary property*


### The Kerr–Szabó Theorem: From Small Boundary Property to Uniform Rokhlin Property

`PaperLib.Dynamics.Amenable.UniformRokhlin.KerrSzabo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/UniformRokhlin/KerrSzabo.lean) · 11 public theorems · 3 definitions · 839 lines

This module formalizes the Kerr–Szabó theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): every free continuous action of a discrete amenable group on a compact metrizable space with the small boundary property satisfies the uniform Rokhlin property, and in particular every free minimal topological dynamical system of a countable discrete amenable group on a compact metrizable space with the small boundary property has the uniform Rokhlin property. Non-vacuity and hypothesis-sharpness witnesses are also formalized.

**Main results**

- `PaperLib.Dynamics.exists_uniformRokhlin_castle_of_hasSmallBoundaryProperty`: Kerr–Szabó theorem with nonempty closed bases and Følner symmetric-difference refinements.
- `PaperLib.Dynamics.hasUniformRokhlinProperty_of_hasSmallBoundaryProperty`: SBP implies URP for free continuous actions on compact metrizable spaces (including free minimal systems of countable discrete amenable groups).
- `PaperLib.Dynamics.hasUniformRokhlinProperty_zmod_two`, `PaperLib.Dynamics.hasSmallBoundaryProperty_irrational_rotation`, `PaperLib.Dynamics.hasUniformRokhlinProperty_irrational_rotation`, `PaperLib.Dynamics.not_hasUniformRokhlinProperty_trivial_punit`, `PaperLib.Dynamics.not_hasSmallBoundaryProperty_antipodal_circle`, `PaperLib.Dynamics.not_hasUniformRokhlinProperty_antipodal_circle`: non-vacuity and hypothesis sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Formalizes the Kerr-Szabo theorem: every free continuous action of a discrete amenable group on a compact metrizable space with the small boundary property (and in particular every free minimal system of a countable discrete amenable group with SBP) satisfies the uniform Rokhlin property. (2 declarations; Kerr & Szabó 2020)
- *theorem, related* — Non-vacuity witnesses (finite Z/2Z translation and infinite irrational circle rotation) and sharpness counterexamples (trivial Z-action on a point and antipodal Z/2Z-action on the circle). (12 declarations; Kerr & Szabó 2020)

**Sources**: [Kerr & Szabó 2020](https://doi.org/10.1007/s00220-019-03519-z), *Almost finiteness and the small boundary property*


### Orbit Capacity, Small Boundary Property, and Small-Boundary Open Covers

`PaperLib.Dynamics.Amenable.UniformRokhlin.SmallBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/UniformRokhlin/SmallBoundary.lean) · 44 public theorems · 6 definitions · 968 lines

This module provides the foundational definitions and topological lemmas for the Kerr–Szabó theorem under standard Lean axioms: group-action orbit capacity `PaperLib.Dynamics.orbitCapacity`, dynamically small sets, the small boundary property (SBP), open small-boundary Rokhlin castles, the uniform Rokhlin property (URP), finite-group and `Multiplicative ℤ` comparisons, closed inner approximation of small-boundary open sets, and small-boundary disjointifying open covers.

**Main definitions**

- `PaperLib.Dynamics.orbitCapacity`: orbit capacity `ocap_G(E)` of a subset `E ⊆ X`.
- `PaperLib.Dynamics.IsSmallSet`: dynamically small sets (`orbitCapacity G E = 0`).
- `PaperLib.Dynamics.HasSmallBoundaryProperty`: the small boundary property (SBP).
- `PaperLib.Dynamics.OpenSmallBoundaryCastle`: finite `(K, ε)`-invariant open small-boundary castles in `X`.
- `PaperLib.Dynamics.HasUniformRokhlinProperty`: the uniform Rokhlin property (URP).

**Main results**

- `PaperLib.Dynamics.hasSmallBoundaryProperty_iff_isOpen`, `PaperLib.Dynamics.HasSmallBoundaryProperty.of_zeroDimensionalSpace`, `PaperLib.Dynamics.hasSmallBoundaryProperty_iff_zeroDimensionalSpace_of_finite`, `PaperLib.Dynamics.orbitCapacity_multiplicative_int_eq_orbitCap`, `PaperLib.Dynamics.hasSmallBoundaryProperty_multiplicative_int_iff`: basic properties of small sets and SBP, finite-group characterization, and comparison with single-map orbit capacity.
- `PaperLib.Dynamics.exists_isClosed_subset_orbitCapacity_lt`: closed inner approximation of small-boundary open sets on compact metrizable spaces.
- `PaperLib.Dynamics.exists_isOpen_cover_isSmallSet_frontier_pairwiseDisjoint`: small-boundary disjointifying open covers on compact Hausdorff spaces.

**Literature-linked results**

- *theorem, close match* — Establishes closure properties of small sets and frontiers, finite-group and single-map comparisons, closed inner approximation of small-boundary open sets, and small-boundary disjointifying open covers. (44 declarations; Kerr & Szabó 2020; Kerr 2020; Lindenstrauss & Weiss 2000)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Kerr & Szabó 2020](https://doi.org/10.1007/s00220-019-03519-z), *Almost finiteness and the small boundary property*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


### Metric Shrinking, Variational Banach Density Identities, and Kerr's Compactness Gap

`PaperLib.Dynamics.Amenable.VariationalDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/VariationalDensity.lean) · 17 public theorems · 2 definitions · 550 lines

This module develops the open metric shrinking `Metric.shrinking` of subsets in pseudo-metric spaces (avoiding the `infDist ∅ = 0` degeneracy), the variational identities and attainment of upper and lower Banach densities over `G`-invariant Borel probability measures on compact metrizable spaces, Kerr's compactness gap lemma, and the uniform Følner orbit-counting inequality.

**Main declarations**

- `Metric.shrinking`, `Metric.shrinking_def`, `Metric.mem_shrinking_iff`, `Metric.isOpen_shrinking`, `Metric.shrinking_eq_setOf_infDist_gt`, `Metric.iUnion_shrinking_nat`: open metric shrinking of subsets without empty-complement `infDist` degeneracy.
- `MulAction.measure_toReal_le_upperBanachDensity`, `MulAction.lowerBanachDensity_le_measure_toReal`: general bounds comparing `G`-invariant Borel probability measures with upper and lower Banach densities.
- `MulAction.upperBanachDensity_eq_sSup_measure`, `MulAction.exists_smulInvariant_measure_toReal_eq_upperBanachDensity`, `MulAction.lowerBanachDensity_eq_sInf_measure`, `MulAction.exists_smulInvariant_measure_toReal_eq_lowerBanachDensity`: variational identities and attainment for closed and open sets over `G`-invariant Borel probability measures.
- `MulAction.exists_thickening_add_lt_shrinking_of_measure_lt`: Kerr's compactness gap lemma.
- `MulAction.exists_isFolnerInvariant_ncard_lt_of_measure_lt`: uniform Følner orbit-counting inequality.

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; Bogachev 2007, *Measure theory. Vol. I, II*; [Kerr 2020](https://doi.org/10.4171/jems/995), *Dimension, comparison, and almost finiteness*; [Kerr & Szabó 2020](https://doi.org/10.1007/s00220-019-03519-z), *Almost finiteness and the small boundary property*


### Gromov Width Dimension and Cube Lower Bounds

`PaperLib.Dynamics.Amenable.Widim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/Amenable/Widim.lean) · 58 public theorems · 12 definitions · 1,400 lines

This module develops topology-compatible metrics on topological spaces, $(\rho, \varepsilon)$- and metric $\varepsilon$-embeddings, Gromov's $\varepsilon$-width dimension $\mathrm{widim}_\varepsilon(X, \rho) \in \mathbb{N}_\infty$, polyhedral attainment via barycentric open-cover nerve maps along the real moment curve, binary and finite $\ell^\infty$-product subadditivity, small-scale recovery of Lebesgue covering dimension as $\varepsilon \to 0^+$, and exact $\ell^\infty$ cube and coordinate-box width dimension bounds via the Knaster–Kuratowski–Mazurkiewicz simplex intersection theorem.

**Main declarations**

- `TopologicalSpace.IsCompatibleMetric`, `TopologicalSpace.isCompatibleMetric_dist`, `TopologicalSpace.exists_isCompatibleMetric`, `TopologicalSpace.IsCompatibleMetric.comap`, `TopologicalSpace.IsCompatibleMetric.prod`, `TopologicalSpace.IsCompatibleMetric.pi`, `TopologicalSpace.IsCompatibleMetric.continuous`, `TopologicalSpace.IsCompatibleMetric.exists_pos_forall_lt_of_compact`: topology-compatible metrics, embedding pullback, $\ell^\infty$ products, joint continuity, and uniform-continuity comparison on compact spaces.
- `Dynamics.IsEpsEmbeddingWith`, `Metric.IsEpsEmbedding`, `Dynamics.exists_isEpsEmbeddingWith_nontrivial`, `Dynamics.exists_not_isEpsEmbeddingWith_nontrivial`: $(\rho, \varepsilon)$-embeddings and metric $\varepsilon$-embeddings with nontrivial positive and negative witnesses.
- `Dynamics.widimWith`, `Metric.widim`, `Dynamics.widimWith_le_coveringDim_of_isEpsEmbeddingWith`, `Dynamics.widimWith_le_nat_iff_exists_isOpen_cover`, `Dynamics.widimWith_lt_top`, `Dynamics.isLeast_widimWith`: Gromov width dimension, universe-independent covering-dimension comparison, open-cover mesh equivalence, finiteness, and polyhedral minimum attainment.
- `Dynamics.widimWith_anti`, `Dynamics.widimWith_le_of_distanceIncreasing`, `Dynamics.widimWith_prod_le`, `Dynamics.widimWith_pi_le`, `Dynamics.iSup_widimWith_eq_coveringDim`, `Dynamics.tendsto_widimWith_nhdsGT_zero`, `Metric.tendsto_widim_nhdsGT_zero`: scale antitonicity, distance-increasing monotonicity, product subadditivity, and small-scale convergence to `coveringDim X`.
- `Metric.widim_pi_Icc_const`, `Metric.widim_Icc_const`, `Metric.widim_pi_Icc_le`, `Metric.widim_pi_Icc_ge_card`: exact $\ell^\infty$ cube width dimension $\mathrm{widim}_\delta([0, \tau]^n) = n$ for $0 < \delta < \tau$ and wide-coordinate lower bounds for coordinate boxes.

**Sources**: [Coornaert 2015](https://doi.org/10.1007/978-3-319-19794-4), *Topological Dimension and Dynamical Systems*; Engelking 1989, *General Topology*; [Gromov 1999](https://doi.org/10.1023/a:1009841100168), *Topological invariants of dynamical systems and spaces of holomorphic maps: I*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


