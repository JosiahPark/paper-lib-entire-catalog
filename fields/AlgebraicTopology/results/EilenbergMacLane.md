# Eilenberg Mac Lane

Area `PaperLib.AlgebraicTopology.EilenbergMacLane` of DeepMind's PaperLib: 5 modules, 195 public theorems, 65 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cohomology` | 46 | Cohomology, Fundamental Classes, and Group Cohomology of Eilenberg--Mac Lane Spaces |
| `Delooping` | 79 | Eilenberg–Mac Lane Delooping, Rigidity, and Serre Fibration Recognition |
| `DoldKanModel` | 25 | Functorial Dold--Kan Topological Eilenberg--Mac Lane Spaces |
| `PuncturedPlane` | 12 | Eilenberg--Mac Lane Structure of Finitely Punctured Complex Planes |
| `Uniqueness` | 33 | Skeletal Compression, CW Existence, and Homotopy Uniqueness of Eilenberg--Mac Lane Spaces |

### Cohomology, Fundamental Classes, and Group Cohomology of Eilenberg--Mac Lane Spaces

`PaperLib.AlgebraicTopology.EilenbergMacLane.Cohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EilenbergMacLane/Cohomology.lean) · 46 public theorems · 8 definitions · 948 lines

This module develops the homological and cohomological theory of $(n - 1)$-connected spaces, Eilenberg--Mac Lane spaces $K(A, m + 2)$ in degrees $m + 2 \ge 2$, and aspherical CW complexes and $K(G, 1)$ spaces of CW type in degree $1$.

**Main declarations**

- `IsEilenbergMacLaneSpace.isZero_singularHomology_of_subsingleton_homotopyGroup`, `IsEilenbergMacLaneSpace.isZero_singularCohomology_of_subsingleton_homotopyGroup`, `IsEilenbergMacLaneSpace.isZero_singularHomology_of_lt`, `IsEilenbergMacLaneSpace.isZero_singularCohomology_of_lt`: sub-critical singular homology and cohomology vanishing below degree $n$ without CW hypotheses.
- `IsEilenbergMacLaneSpace.hurewiczCohomologyAddEquiv`, `IsEilenbergMacLaneSpace.hurewiczCohomologyAddEquiv_naturality`, `IsEilenbergMacLaneSpace.hurewiczCohomologyAddEquiv_coefficient_naturality`, `IsEilenbergMacLaneSpace.cohomologyAddEquiv`, `IsEilenbergMacLaneSpace.cohomologyAddEquiv_coefficient_naturality`, `IsEilenbergMacLaneSpace.cohomologyAddEquiv_change_equiv`: critical-degree Kronecker--Hurewicz cohomology isomorphisms and naturality in maps, coefficients, and homotopy-group identifications.
- `IsEilenbergMacLaneSpace.tautologicalFundamentalClass`, `IsEilenbergMacLaneSpace.fundamentalCohomologyClass`, `IsEilenbergMacLaneSpace.eq_fundamentalCohomologyClass_iff`, `IsEilenbergMacLaneSpace.existsUnique_pushforward_fundamentalCohomologyClass_eq`, `IsEilenbergMacLaneSpace.hurewiczCohomologyAddEquiv_pullback_fundamentalCohomologyClass`, `IsEilenbergMacLaneSpace.singularCohomologyMap_fundamentalCohomologyClass_eq_iff`: tautological and $K(A, m + 2)$ fundamental cohomology classes, uniqueness, universal coefficient pushforward generation, and pointed pullback compatibility.
- `IsAspherical.singularCohomologyIsoGroupCohomology`, `IsAspherical.singularCohomologyIsoGroupCohomology_hom_naturality`, `IsAspherical.singularCohomologyBockstein_comp_singularCohomologyIsoGroupCohomology_hom`, `IsAspherical.singularHomologyIsoGroupHomology`, `IsEilenbergMacLaneSpaceOne.nonempty_singularCohomologyIsoGroupCohomology`, `IsEilenbergMacLaneSpaceOne.nonempty_singularHomologyIsoGroupHomology`: group cohomology and homology comparisons for aspherical CW covers and CW-type $K(G, 1)$ spaces.
- `IsEilenbergMacLaneSpace.fundamentalCohomologyClass_ne_zero`, `IsEilenbergMacLaneSpace.nontrivial_singularCohomology_critical`, `IsEilenbergMacLaneSpace.exists_isEilenbergMacLaneSpace_int_cohomology_witness`, `IsEilenbergMacLaneSpace.nonempty_addCircle_singularCohomologyIsoGroupCohomology`, `IsEilenbergMacLaneSpace.nonempty_circle_singularCohomologyIsoGroupCohomology`, `IsEilenbergMacLaneSpace.nonempty_circle_singularHomologyIsoGroupHomology`: nontrivial witnesses on $K(\mathbb{Z}, m + 2)$, $\mathbb{R}/p\mathbb{Z}$, and $S^1$.

**Literature-linked results**

- *theorem, exact match* — Vanishing of singular homology and cohomology of K(G, n) in positive degrees below n, universal pushforward property α = φ_*(ι_n) of the fundamental class, and compatibility of topological and algebraic Bockstein homomorphisms on K(G, 1). (5 declarations; Eilenberg & MacLane 1945; Hatcher 2002; Brown 1982)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [Brown 1982](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Eilenberg & MacLane 1945](https://doi.org/10.2307/1969165), *Relations Between Homology and Homotopy Groups of Spaces*; [Eilenberg & Mac Lane 1953](https://doi.org/10.2307/1969820), *On the Groups H(Π, n), I*


### Eilenberg–Mac Lane Delooping, Rigidity, and Serre Fibration Recognition

`PaperLib.AlgebraicTopology.EilenbergMacLane.Delooping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EilenbergMacLane/Delooping.lean) · 79 public theorems · 7 definitions · 897 lines

Weak homotopy and homeomorphism invariance, contractibility dichotomy, degree and abelian rigidity, iterated loop delooping, and Serre fibration extensions for Eilenberg–Mac Lane spaces.

**Main declarations**

- `ContinuousMap.IsWeakHomotopyEquivalence.isEilenbergMacLaneSpace_iff`, `Homeomorph.isEilenbergMacLaneSpace_iff`, `TauCeti.isEilenbergMacLaneSpace_iff_isNConnected`
- `TauCeti.isEilenbergMacLaneSpace_iff_subsingleton_of_contractibleSpace`, `TauCeti.isEilenbergMacLaneSpace_iff_contractibleSpace_of_subsingleton`, `TauCeti.isEilenbergMacLaneSpace_and_iff_of_ne`, `TauCeti.IsEilenbergMacLaneSpace.degree_eq_of_nontrivial`, `TauCeti.IsEilenbergMacLaneSpace.mul_comm_of_two_le`, `TauCeti.IsEilenbergMacLaneSpace.commGroupOfTwoLe`
- `TauCeti.BasedTopologicalSpace.zerothHomotopyIteratedLoopSpaceEquiv`, `TauCeti.isEilenbergMacLaneSpace_iteratedLoopSpace_iff`, `TauCeti.isEilenbergMacLaneSpace_genLoopSpace_iff`
- `TauCeti.TopCat.fibrationBoundaryMulEquiv`, `TauCeti.TopCat.isEilenbergMacLaneSpace_base_iff_fiber`, `TauCeti.TopCat.sameDegreeQuotientMulEquiv`, `TauCeti.TopCat.splitFibrationHomotopyGroupMulEquiv`, `TauCeti.TopCat.isEilenbergMacLaneSpace_prod_of_section`, `TauCeti.TopCat.not_isEilenbergMacLaneSpace_total_of_separated_degrees`

**Literature-linked results**

- *theorem, close match* — Weak homotopy invariance and degree uniqueness of K(G, n), K(G × H, n) recognition for sectioned Serre fibrations of K(-, n) spaces, and obstruction to Eilenberg–MacLane structure when base and fiber have distinct nontrivial degrees. (5 declarations; Serre 1951; Whitehead 1978; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


### Functorial Dold--Kan Topological Eilenberg--Mac Lane Spaces

`PaperLib.AlgebraicTopology.EilenbergMacLane.DoldKanModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EilenbergMacLane/DoldKanModel.lean) · 25 public theorems · 15 definitions · 668 lines

Functorial geometric realization `|Γ(A[m])|` of Eilenberg--Mac Lane spaces `K(G, m)` for commutative groups `G` and degrees `m ≥ 1`, carrying a canonical continuous pointed action of `MulAut G` compatible with the natural identification `πₘ(K(G, m)) ≃* G`.

**Main declarations**

- `AlgebraicTopology.EilenbergMacLane.doldKanChain`, `AlgebraicTopology.EilenbergMacLane.doldKanSSet`, `AlgebraicTopology.EilenbergMacLane.instKanComplexDoldKanSSet`: the single-degree chain complex `(Additive G)[m]` and its Dold--Kan Kan complex `Γ((Additive G)[m])`.
- `AlgebraicTopology.EilenbergMacLane.doldKanSpace`, `AlgebraicTopology.EilenbergMacLane.doldKanBasepoint`: the topological realization `|Γ((Additive G)[m])|` with `TopologicalSpace`, `T2Space`, `TauCeti.CWType`, and basepoint.
- `AlgebraicTopology.EilenbergMacLane.doldKanMap`, `AlgebraicTopology.EilenbergMacLane.doldKanSpaceMap`: functoriality in group homomorphisms `φ : G →* H`, preserving basepoint, identity, and composition.
- `AlgebraicTopology.EilenbergMacLane.instMulActionMulAutDoldKanSpace`, `AlgebraicTopology.EilenbergMacLane.instContinuousConstSMulMulAutDoldKanSpace`, `AlgebraicTopology.EilenbergMacLane.doldKanBasepoint_mem_fixedPoints`: continuous pointed `MulAut G`-action on `doldKanSpace G m`.
- `AlgebraicTopology.EilenbergMacLane.doldKanPiMulEquiv`, `AlgebraicTopology.EilenbergMacLane.isEilenbergMacLaneSpace_doldKanSpace`, `AlgebraicTopology.EilenbergMacLane.doldKanPiMulEquiv_map`, `AlgebraicTopology.EilenbergMacLane.doldKanPiMulEquiv_smul`: verification of the `K(G, m)` homotopy-group profile and naturality under group homomorphisms and `MulAut G`.
- `AlgebraicTopology.EilenbergMacLane.doldKanSpace_int_two_witness`, `AlgebraicTopology.EilenbergMacLane.doldKanSpace_zmod_two_one_witness`: non-degenerate witnesses on `K(ℤ, 2)` and `K(ZMod 2, 1)`.

**Literature-linked results**

- *theorem, exact match* — Verification that |Γ(A[n])| is a pointed CW Eilenberg–MacLane space K(A, n) for every abelian group A and n ≥ 1, with natural induced map on π_n. (4 declarations; Dold 1958; Kan 1958; Milnor 1957; Goerss & Jardine 2009)

**Sources**: [Goerss & Jardine 2009](https://doi.org/10.1007/978-3-0346-0189-4), *Simplicial Homotopy Theory*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Eilenberg & Mac Lane 1953](https://doi.org/10.2307/1969820), *On the Groups H(Π, n), I*; [Dold 1958](https://doi.org/10.2307/1970043), *Homology of symmetric products and other functors of complexes*; [Kan 1958](https://doi.org/10.1090/s0002-9947-1958-0131873-8), *Functors Involving C.S.S. Complexes*; [Milnor 1957](https://doi.org/10.2307/1969967), *The Geometric Realization of a Semi-Simplicial Complex*


### Eilenberg--Mac Lane Structure of Finitely Punctured Complex Planes

`PaperLib.AlgebraicTopology.EilenbergMacLane.PuncturedPlane` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EilenbergMacLane/PuncturedPlane.lean) · 12 public theorems · 32 definitions · 987 lines

For any finite subset $s \subseteq \mathbb{C}$, the punctured plane $\mathbb{C} \setminus s$ is homotopy equivalent to the wedge sum of circles $\bigvee_{p \in s} S^1$, hence is an aspherical Eilenberg--Mac Lane space of type $K(F_s, 1)$ where $F_s$ is the free group on $s$.

**Main declarations**

- `TauCeti.nonempty_compl_homotopyEquiv_wedgeSum_circle`: $\mathbb{C} \setminus s \simeq_h \bigvee_{p \in s} S^1$ for finite $s \subseteq \mathbb{C}$
- `TauCeti.isEilenbergMacLaneSpaceOne_compl_finite_complex`, `TauCeti.isEilenbergMacLaneSpace_compl_finite_complex`, `TauCeti.isAspherical_compl_finite_complex`: $K(F_s, 1)$ and asphericity at every basepoint
- `TauCeti.not_simplyConnectedSpace_compl_finite_of_nonempty`, `TauCeti.simplyConnectedSpace_compl_finite_complex_iff`, `TauCeti.contractibleSpace_compl_finite_complex_iff`: simple-connectivity and contractibility dichotomies
- `TauCeti.isAspherical_compl_empty_complex`, `TauCeti.isAspherical_compl_singleton_complex`, `TauCeti.isAspherical_compl_pair_complex`, `TauCeti.not_simplyConnectedSpace_compl_singleton_complex`, `TauCeti.not_contractibleSpace_compl_singleton_complex`: concrete positive and negative witnesses

**Literature-linked results**

- *theorem, exact match* — Homotopy equivalence ℂ \ F ≃ ⋁_{x ∈ F} S^1 for every finite subset F ⊆ ℂ, proving that ℂ \ F is an aspherical K(FreeGroup F, 1) space that is simply connected (or contractible) iff F = ∅. (5 declarations; Hatcher 2002)

**Sources**: Hatcher 2002, *Algebraic topology*; Munkres 2000, *Topology*


### Skeletal Compression, CW Existence, and Homotopy Uniqueness of Eilenberg--Mac Lane Spaces

`PaperLib.AlgebraicTopology.EilenbergMacLane.Uniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/EilenbergMacLane/Uniqueness.lean) · 33 public theorems · 3 definitions · 910 lines

This module develops cellular compression, low-dimensional nullhomotopy, CW existence, the sharp higher-degree abelian criterion, homomorphism realization, and Hatcher's homotopy uniqueness theorem for Eilenberg--Mac Lane spaces of type $K(G, n)$ across all positive degrees $n \ge 1$:

1. **Diagonal compression and skeletal homotopy uniqueness (`\label{thm:em-diagonal-skeletal-compression}`, `\label{cor:em-above-degree-nullhomotopy}`)**: vanishing of $\pi_{k+1}(Y \times Y, \Delta_Y, b)$ for $k \ge d$ when $\pi_{k+1}(Y, y)$ vanishes, relative CW compression above dimension $d$ (with pointed nullhomotopy corollary), and $d$-skeleton homotopy uniqueness.
2. **Low-dimensional CW nullhomotopy (`\label{thm:em-low-dimensional-nullhomotopy}`)**: relative and free nullhomotopy of maps from CW complexes without cells in dimensions $\ge n$ into path-connected targets with $\pi_k(Y, y_0) = 1$ for $1 \le k < n$ (in particular $K(G, n)$).
3. **CW replacement, CW existence, and the abelian criterion (`\label{thm:em-cw-existence-and-abelian-criterion}`)**: cellular CW replacement of $K(G, n)$ spaces, Hausdorff CW-type existence of $K(G, 1)$ for all groups $G$ and $K(A, n)$ ($n \ge 1$) for all abelian groups $A$, and the necessary and sufficient commutativity criterion for $K(G, m + 2)$.
4. **Wedge generation, homomorphism realization, and homotopy uniqueness (`\label{lem:em-wedge-sphere-generation}`, `\label{thm:em-homomorphism-realization}`, `\label{thm:em-cw-homotopy-uniqueness}`)**: subgroup generation of $\pi_{m+2}(W_\iota, w_0)$ by `wedgeSphereLoop`, realization of homomorphisms $\pi_{m+2}(X, x) \to \pi_{m+2}(Y, y)$ out of CW-type $K(G, m + 2)$ spaces, and realization of isomorphisms $\pi_n(X, x) \simeq^* \pi_n(Y, y)$ across all $n \ge 1$ by homotopy equivalences $X \simeq_h Y$, witnessed on `Circle`.

**Main declarations**

- `TauCeti.subsingleton_relHomotopyGroup_diagonal_of_le`, `TauCeti.homotopicRel_base_of_forall_isEmpty_cell`, `TauCeti.homotopicRel_skeletonLT_of_eq`, `TauCeti.homotopicRel_skeletonLT_of_eq_of_cwComplex`, `TauCeti.IsEilenbergMacLaneSpace.homotopicRel_const_of_forall_isEmpty_cell_le`
- `TauCeti.homotopicRel_const_of_forall_isEmpty_cell_ge`, `TauCeti.homotopic_const_of_forall_isEmpty_cell`, `TauCeti.homotopic_of_forall_isEmpty_cell`
- `TauCeti.IsEilenbergMacLaneSpace.cwApproximation`, `TauCeti.IsEilenbergMacLaneSpace.exists_cwType_isWeakHomotopyEquivalence`, `TauCeti.exists_cwType_isEilenbergMacLaneSpaceOne`, `TauCeti.exists_cwType_isEilenbergMacLaneSpace`, `TauCeti.exists_isEilenbergMacLaneSpace_succ_succ_iff_mul_comm`, `TauCeti.exists_cwType_isEilenbergMacLaneSpace_succ_succ_iff_mul_comm`
- `TauCeti.EilenbergMacLane.wedgeSphereLoop`, `TauCeti.EilenbergMacLane.closure_range_wedgeSphereLoop`, `TauCeti.IsEilenbergMacLaneSpace.exists_path_homotopyGroupMulEquivOfPath_map_succ_succ`, `TauCeti.IsEilenbergMacLaneSpace.exists_homotopyEquiv`, `TauCeti.IsEilenbergMacLaneSpace.nonempty_homotopyEquiv`, `TauCeti.isEilenbergMacLaneSpace_circle_one`, `TauCeti.IsEilenbergMacLaneSpace.nullhomotopic_circle_and_not_nullhomotopic_id`

**Literature-linked results**

- *theorem, exact match* — CW approximation and existence of CW K(G, 1) for arbitrary groups, existence of CW K(G, n) (n ≥ 2) iff G is abelian, and homotopy equivalence of any two CW models of K(G, n). (4 declarations; Eilenberg & MacLane 1945; Cartan 1954; Cartan 1954; Whitehead 1978)

**Sources**: Hatcher 2002, *Algebraic topology*; [Whitehead 1978](https://doi.org/10.1007/978-1-4612-6318-0), *Elements of Homotopy Theory*; [May 1999](https://openalex.org/W2129539457), *A Concise Course in Algebraic Topology*; [Eilenberg & MacLane 1945](https://doi.org/10.2307/1969165), *Relations Between Homology and Homotopy Groups of Spaces*; [Cartan 1954](https://doi.org/10.1073/pnas.40.6.467), *Sur les groupes d'Eilenberg-Mac Lane H(Π, n): I. Méthode des constructions*; [Cartan 1954](https://doi.org/10.1073/pnas.40.8.704), *Sur les groupes d'Eilenberg-Mac Lane. II*


