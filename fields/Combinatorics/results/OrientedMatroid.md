# Oriented Matroid

Area `PaperLib.Combinatorics.OrientedMatroid` of DeepMind's PaperLib: 13 modules, 485 public theorems, 108 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Chirotope` | 32 | Grassmann–Plücker Chirotopes, Realizable Vector Chirotopes, and Gale Transforms |
| `ConeFacePoset` | 26 | Chirotope Sign Invariance of Cones, Sliced Polytopes, and Face Posets |
| `CovectorAxioms` | 88 | Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors |
| `FanRealization` | 18 | Complete Simplicial Fan Theorem, Regular Realizations, and Realization Hierarchy |
| `GaleFan` | 41 | Cones, Gale Duality, Closed Pseudomanifolds, and Simplicial Fan Conditions |
| `GraphicMatroid` | 71 | Graphic Signed-Circuit Oriented Matroids |
| `PolytopeGale` | 56 | Polytope Gale Duality |
| `SignedCircuit` | 55 | Signed-Circuit Oriented Matroids and Anchored Fundamental Circuits |
| `SimplicialConeTopology` | 14 | Topological Lemmas and Covering Theorem for Complete Simplicial Fans |
| `UnderlyingMatroid/Basic` | 22 | Underlying Matroids and Elementary Operations on Chirotopes |
| `UnderlyingMatroid/Dual` | 2 | Orthogonal Duality for Chirotopes and Underlying Matroids |
| `UnderlyingMatroid/Orientable` | 20 | Orientable Matroids, Minor Closure, Ordered Representability, and the Fano Obstruction |
| `VectorMatroid` | 40 | Realizable Vector and Affine Signed-Circuit Oriented Matroids |

### Grassmann–Plücker Chirotopes, Realizable Vector Chirotopes, and Gale Transforms

`PaperLib.Combinatorics.OrientedMatroid.Chirotope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/Chirotope.lean) · 32 public theorems · 9 definitions · 841 lines

This module develops rank-`r` Grassmann–Plücker chirotopes on finite ground types, realizable chirotopes of full-row-rank vector configurations over linearly ordered fields, Gale transforms of full-row-rank matrices, and the Gale-dual determinant identity and ridge-flip determinant sign law.

**Main declarations**

- `OrientedMatroid.prependTwo`, `OrientedMatroid.Chirotope`, `OrientedMatroid.Chirotope.ext`, `OrientedMatroid.Chirotope.toFun_eq_zero_of_not_injective`, `OrientedMatroid.Chirotope.instNeg`, `OrientedMatroid.Chirotope.hasBasisExchange`, `OrientedMatroid.triangleChirotope`, `OrientedMatroid.squareChirotope`, `OrientedMatroid.exists_not_grassmannPlucker`: rank-`r` Grassmann–Plücker chirotopes, alternating vanishing on repeated entries, negation, Steinitz basis exchange for the support, and concrete witnesses at `(r, m) = (2, 3)` and `(r, m) = (2, 4)`.
- `OrientedMatroid.orderedSubmatrix`, `OrientedMatroid.det_mul_det_eq_sum_cramer_updateCol`, `OrientedMatroid.plucker_three_term_det`, `OrientedMatroid.vectorChirotope`, `OrientedMatroid.vectorChirotope_apply`, `OrientedMatroid.vectorChirotope_mul_left`: ordered square column submatrices, the Cramer–Sylvester determinant exchange identity, the three-term Grassmann–Plücker determinant identity, and the realizable chirotope of a rank-`r` matrix over any linearly ordered field `K`.
- `OrientedMatroid.IsGaleTransform`, `OrientedMatroid.isGaleTransform_def`, `OrientedMatroid.isGaleTransform_iff_span_row_eq_ker`, `OrientedMatroid.IsGaleTransform.symm`, `OrientedMatroid.IsGaleTransform.mul_left`, `OrientedMatroid.IsGaleTransform.exists_mul_eq`, `OrientedMatroid.exists_isGaleTransform`, `OrientedMatroid.exists_isGaleTransform_and_not_isGaleTransform`: Gale transforms over arbitrary fields, symmetry, `GL_n(K)`-invariance and uniqueness up to left multiplication by `Matrix.GeneralLinearGroup (Fin n) K`, and existence of Gale transforms.
- `OrientedMatroid.IsGaleTransform.isUnit_det_mul_transpose`, `OrientedMatroid.IsGaleTransform.exists_det_orderedSubmatrix_compl_eq`, `OrientedMatroid.IsGaleTransform.det_orderedSubmatrix_ne_zero_iff_compl`, `OrientedMatroid.IsGaleTransform.sign_det_compl_mul_eq`: nonsingularity of `B * Bᵀ`, the exact Gale-dual minor determinant identity relating `det B|_{Iᶜ}` and `(-1)^{∑ i ∈ I, i} det A|_I` across all `r`-subsets `I` (singular or nonsingular), and the ridge-exchange determinant sign equivalence.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.Chirotope (Grassmann-Plücker Chirotopes, Realizable Vector Chirotopes, and Gale Transforms). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.Chirotope (Grassmann-Plücker Chirotopes, Realizable Vector Chirotopes, and Gale Transforms). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.Chirotope (Grassmann-Plücker Chirotopes, Realizable Vector Chirotopes, and Gale Transforms). (2 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Chirotope Sign Invariance of Cones, Sliced Polytopes, and Face Posets

`PaperLib.Combinatorics.OrientedMatroid.ConeFacePoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/ConeFacePoset.lean) · 26 public theorems · 15 definitions · 1,413 lines

This module establishes the chirotope (maximal-minor sign) invariance of strict cone feasibility, polyhedral cone face posets, sliced polyhedron face posets, and affine dimension of polytopes under face-lattice order isomorphism:

- **Strict cone feasibility (`cone_strict_feasibility_of_sign_det_eq`)**: over any linearly ordered field `K`, if `A, A' : Matrix m n K` have full column rank and identical `n × n` minor signs `SignType.sign (A.submatrix I id).det`, then strict feasibility with zero locus `Z` and target row `s` is invariant.
- **Cone and sliced-polyhedron face posets (`coneFaceOrderIso`, `slicedPolyhedronFaceOrderIso`)**: over `ℝ`, identical maximal-minor signs induce canonical order isomorphisms between the face lattices of `{x | ∀ r, 0 ≤ (A *ᵥ x) r}` and of `slicedPolyhedron A L = {x | (∀ r, 0 ≤ (A *ᵥ x) r) ∧ L x = 1}`.
- **Affine dimension invariance (`affineDim_eq_of_face_orderIso`, `Convex.CombinatoriallyEquivalent.affineDim_eq`)**: face-poset order isomorphisms between nonempty convex polytopes preserve `Convex.affineDim`.
- **Concrete witnesses**: positive `3 × 2` witnesses with identical minor signs and distinct cones/polytopes, plus single-minor sharpness witnesses separating strict feasibility, cone face posets, and sliced-polytope affine dimension.

**Public declarations** (extracted from source; the module docstring lists none)

`cone_strict_feasibility_of_sign_det_eq`, `cone_strict_positivity_iff_of_sign_det_eq`, `coneFaceOrderIso`, `coneFaceOrderIso_empty`, `coneFaceOrderIso_apply_of_nonempty`, `coneFaceOrderIso_symm_empty`, `coneFaceOrderIso_symm_apply_of_nonempty`, `cone_combinatoriallyEquivalent_of_sign_det_eq`, `slicedPolyhedron`, `slicedPolyhedron_def`, `mem_slicedPolyhedron_iff`, `convex_slicedPolyhedron`, `isClosed_slicedPolyhedron`, `isPolytope_slicedPolyhedron`, `slicedPolyhedron_strict_positivity_iff_of_sign_det_eq`, `slicedPolyhedron_positivity_iff_of_sign_det_eq`, `slicedPolyhedron_nonempty_iff_of_sign_det_eq`, `slicedPolyhedronFaceOrderIso`, `slicedPolyhedronFaceOrderIso_empty`, `slicedPolyhedronFaceOrderIso_apply_of_nonempty`, `slicedPolyhedronFaceOrderIso_symm_empty`, `slicedPolyhedronFaceOrderIso_symm_apply_of_nonempty`, `slicedPolyhedron_combinatoriallyEquivalent_of_sign_det_eq`, `affineDim_eq_of_face_orderIso`, `slicedPolyhedron_affineDim_eq_of_sign_det_eq`, `CombinatoriallyEquivalent.affineDim_eq`, `exists_cone_and_slicedPolyhedron_face_orderIso_ne`, `exists_single_minor_sign_diff_strict_feasibility_ne`, `exists_single_minor_sign_diff_face_posets_noniso`

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.ConeFacePoset (Chirotope Sign Invariance of Cones, Sliced Polytopes, and Face Posets). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.ConeFacePoset (Chirotope Sign Invariance of Cones, Sliced Polytopes, and Face Posets). (11 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors

`PaperLib.Combinatorics.OrientedMatroid.CovectorAxioms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/CovectorAxioms.lean) · 88 public theorems · 14 definitions · 1,484 lines

Flags: 1 formalization caveat

This module develops sign-vector conversions and orthogonality on `OrientedMatroid.SignedSet`, bridges `OrientedMatroid.SignedMatroid` to `Matroid.Orientation` to establish Minty's colored painting lemma (`SignedMatroid.minty_lemma`), strong circuit elimination (`SignedMatroid.strong_circuit_elim`), signed cocircuits and duality (`SignedMatroid.IsCocircuit`, `SignedMatroid.dual`, `SignedMatroid.dual_dual`), and deletion/contraction minors (`SignedMatroid.delete`, `SignedMatroid.contract`), constructs the covector complex `SignedMatroid.toCovectorComplex` with conformal decomposition, verifies cocircuit and duality witnesses on $U_{2,3}$, and bridges combinatorial signed cocircuits (`SignedMatroid.IsCocircuit`) with linear-algebraic matrix row-space cocircuits (`OrientedMatroid.IsCocircuit` in `PaperLib.Combinatorics.OrientedMatroid.PolytopeGale`) on realizable vector oriented matroids.

**Main declarations**

- `OrientedMatroid.SignedSet`: sign-vector conversions (`ofSignFun`, `toSignFun`), set operations (`sdiff`, `map`), and Bland–Las Vergnas orthogonality (`IsOrthogonal`, `IsOrthogonalSign`).
- `OrientedMatroid.SignedMatroid`: signed cocircuits (`IsCocircuit`), Minty's colored painting lemma (`minty_lemma`), strong circuit elimination (`strong_circuit_elim`), duality (`dual`), and deletion/contraction minors (`delete`, `contract`).
- `OrientedMatroid.SignedMatroid.toCovectorComplex`: covector complex construction, conformal cocircuit existence, and conformal decomposition, plus $U_{2,3}$ witnesses.
- `OrientedMatroid.vectorMatroid_col_isCocircuit_iff_exists_matrix_isCocircuit`, `OrientedMatroid.isCocircuit_vectorSignedMatroid_of_matrix_isCocircuit`, `OrientedMatroid.vectorSignedMatroid_isCocircuit_iff_exists_matrix_isCocircuit`: unoriented and signed cocircuit comparison bridge between `OrientedMatroid.IsCocircuit` and `OrientedMatroid.SignedMatroid.IsCocircuit` on realizable matrix column matroids.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.CovectorAxioms (Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.CovectorAxioms (Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.CovectorAxioms (Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.CovectorAxioms (Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.CovectorAxioms (Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.CovectorAxioms (Oriented Matroid Covector Axioms, Minty's Lemma, Strong Elimination, and Minors). (13 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Complete Simplicial Fan Theorem, Regular Realizations, and Realization Hierarchy

`PaperLib.Combinatorics.OrientedMatroid.FanRealization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/FanRealization.lean) · 18 public theorems · 6 definitions · 1,287 lines

This module proves the Basis/Flip/Injectivity characterization of complete simplicial fans over `ℝ` (both primal and Gale-dual forms) for closed `(r - 1)`-pseudomanifolds, defines the three-tier realization hierarchy (`IsPolytopalRealization`, `IsGeodesicRealization`, `IsChirotopalRealization`), establishes the Gale-dual open-cone characterization of regular (polytopal) realizations, and exhibits concrete `[Nontrivial]` witnesses in `ℝ²`.

**Main declarations**

- `OrientedMatroid.isCompleteSimplicialFan_iff_basis_flip_injectivity`, `OrientedMatroid.IsGaleTransform.isCompleteSimplicialFan_iff_dual`: characterization of complete simplicial fans for closed `(r - 1)`-pseudomanifolds over `ℝ` via `(B) ∧ (F) ∧ (I)` in both primal and Gale-dual formulations.
- `OrientedMatroid.IsChirotopalRealization`, `OrientedMatroid.IsGeodesicRealization`, `OrientedMatroid.IsPolytopalRealization`: chirotopal `(B) ∧ (F)`, geodesic (complete simplicial fan), and regular/polytopal realizations (strictly convex piecewise-linear height function on the fan rays).
- `OrientedMatroid.IsGaleTransform.isPolytopalRealization_iff_dualCone_iInter_nonempty`, `OrientedMatroid.IsGaleTransform.isPolytopalRealization_iff_dualCone_iInter_interior_nonempty`: Gale-dual characterizations of regularity via nonemptiness of `⋂ I ∈ facets, relIntConeOfConfig B Iᶜ` and via nonempty interior of `⋂ I ∈ facets, coneOfConfig B Iᶜ` in `Fin n → ℝ`.
- `OrientedMatroid.IsPolytopalRealization.isGeodesicRealization`, `OrientedMatroid.IsGeodesicRealization.isChirotopalRealization`, `OrientedMatroid.IsPolytopalRealization.isChirotopalRealization`: the realization hierarchy `Polytopal → Geodesic → Chirotopal`.
- `OrientedMatroid.triangleFacets`, `OrientedMatroid.triangleFacets_isClosedPseudomanifold`, `OrientedMatroid.triangleFacets_isPolytopalRealization`, `OrientedMatroid.exists_chirotopal_not_geodesic`: concrete `ℝ²` witnesses verifying non-vacuity and separation of the realization classes.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.FanRealization (Complete Simplicial Fan Theorem, Regular Realizations, and Realization Hierarchy). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.FanRealization (Complete Simplicial Fan Theorem, Regular Realizations, and Realization Hierarchy). (3 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Cones, Gale Duality, Closed Pseudomanifolds, and Simplicial Fan Conditions

`PaperLib.Combinatorics.OrientedMatroid.GaleFan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/GaleFan.lean) · 41 public theorems · 11 definitions · 1,180 lines

This module develops conical hulls and relative interiors of vector configurations over linearly ordered fields, acyclic/totally cyclic Gale duality, combinatorial closed `(r - 1)`-pseudomanifolds, complete simplicial fan realizations, and the primal, determinant/chirotope, and Gale-dual equivalences of the Basis `(B)`, Flip `(F)`, and Injectivity `(I)` conditions.

**Main declarations**

- `OrientedMatroid.coneOfConfig`, `OrientedMatroid.coneOfConfig_eq_coe_hull`, `OrientedMatroid.relIntConeOfConfig`, `OrientedMatroid.IsAcyclicConfig`, `OrientedMatroid.IsTotallyCyclicConfig`, `OrientedMatroid.IsGaleTransform.isTotallyCyclicConfig_iff_isAcyclicConfig`: conical hulls and relative interiors over linearly ordered fields `K`, bridged to `PointedCone.hull`, and Gordan–Stiemke Gale duality between totally cyclic and acyclic configurations.
- `OrientedMatroid.RidgeAdj`, `OrientedMatroid.IsClosedPseudomanifold`, `OrientedMatroid.IsClosedPseudomanifold.one_le_rank`, `OrientedMatroid.IsClosedPseudomanifold.exists_unique_ridge_neighbor`, `OrientedMatroid.IsCompleteSimplicialFanOfComplex`, `OrientedMatroid.isCompleteSimplicialFanOfComplex_iff_disjoint_relInt`: ridge adjacency, closed gallery-connected `(r - 1)`-pseudomanifolds, and complete simplicial fan realizations with their disjoint relative-interior characterization.
- `OrientedMatroid.SatisfiesBasisCondition`, `OrientedMatroid.SatisfiesFlipCondition`, `OrientedMatroid.SatisfiesDetFlipCondition`, `OrientedMatroid.SatisfiesInjectivityCondition`: Conditions `(B)`, `(F)` (geometric and determinant/chirotope forms), and `(I)`.
- `OrientedMatroid.satisfiesBasisCondition_and_flipCondition_iff_det`, `OrientedMatroid.IsGaleTransform.satisfiesBasisCondition_and_flipCondition_iff_dualCone`, `OrientedMatroid.IsGaleTransform.satisfiesBasisCondition_and_detFlipCondition_iff_dualDet`: equivalences of `(B) ∧ (F)` across primal hyperplane separation, ordered-minor ridge-flip determinant signs, Gale-dual open-cone adjacency, and Gale-dual determinant signs over any linearly ordered field `K`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GaleFan (Cones, Gale Duality, Closed Pseudomanifolds, and Simplicial Fan Conditions). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GaleFan (Cones, Gale Duality, Closed Pseudomanifolds, and Simplicial Fan Conditions). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GaleFan (Cones, Gale Duality, Closed Pseudomanifolds, and Simplicial Fan Conditions). (11 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Graphic Signed-Circuit Oriented Matroids

`PaperLib.Combinatorics.OrientedMatroid.GraphicMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/GraphicMatroid.lean) · 71 public theorems · 11 definitions · 1,428 lines

Flags: 1 formalization caveat

This module develops the signed-circuit oriented matroid theory of oriented multigraphs `o : G.Orientation` on arbitrary multigraphs `G : Graph α β`. For each orientation `o`, we define the rational vertex–edge incidence vectors `Graph.Orientation.incidenceVec o e : α →₀ ℚ` (`Finsupp.single (o.head ⟨e, he⟩).1 1 - Finsupp.single (o.tail ⟨e, he⟩).1 1` for `he : e ∈ E(G)`, else `0`), prove without any finiteness assumptions that the rational vector matroid `Matroid.vectorMatroid ℚ o.incidenceVec E(G)` equals the cycle matroid `G.cycleMatroid`, and when `E(G)` is finite construct the graphic signed-circuit oriented matroid `Graph.Orientation.graphicSignedMatroid o hE : OrientedMatroid.SignedMatroid β`.

**Main declarations**

- `Graph.Orientation.incidenceVec`, `Graph.Orientation.incidenceVec_def`, `Graph.Orientation.incidenceVec_of_mem`, `Graph.Orientation.incidenceVec_of_notMem`, `Graph.Orientation.incidenceVec_reverse`, `Graph.Orientation.incidenceVec_of_isLoopAt`, `Graph.Orientation.sum_incidenceVec_of_mem`, `Graph.Orientation.linearCombination_incidenceVec_of_mem`: rational vertex–edge incidence vectors of an oriented multigraph and their pairing API.
- `Graph.Walk.forwardEdges`, `Graph.Walk.backwardEdges`, `Graph.Walk.sum_incidenceVec_forwardEdges_sub_backwardEdges`, `Graph.Walk.IsTrail.finsum_signed_incidenceVec`: forward/backward edge partitions along walks and telescoping incidence-vector sums.
- `Graph.Orientation.vectorMatroid_incidenceVec_eq_cycleMatroid`: rational vector matroid representation `Matroid.vectorMatroid ℚ o.incidenceVec E(G) = G.cycleMatroid` for arbitrary (possibly infinite) multigraphs.
- `Graph.Orientation.graphicSignedMatroid`, `Graph.Orientation.graphicSignedMatroid_def`, `Graph.Orientation.graphicSignedMatroid_ground`, `Graph.Orientation.graphicSignedMatroid_toMatroid_eq`, `Graph.Orientation.graphicSignedMatroid_indep_iff`, `Graph.Orientation.graphicSignedMatroid_isBase_iff`, `Graph.Orientation.cycleSignedSet`, `Graph.Orientation.graphicSignedMatroid_isCircuit_iff`: graphic signed-circuit oriented matroid, underlying matroid/independence/bases, and exact signed-cycle circuit classification (including self-loops).
- `Graph.Orientation.graphicSignedMatroid_anchoredFundCircuit_neg_eq_singleton_iff`, `Graph.Orientation.graphicSignedMatroid_anchoredFundCircuit_neg_of_isLoopAt`: directed-path characterization of `anchoredFundCircuit.neg = {e}` holding uniformly for loops and non-loops.
- `Graph.triangleWitnessGraph`, `Graph.Orientation.triangleWitnessOrientation`, `Graph.Orientation.triangleWitnessDirectedBasis_anchoredFundCircuit_neg`, `Graph.Orientation.triangleWitnessOpposedBasis_isBase_and_mem_sdiff`, `Graph.Orientation.triangleWitnessOpposedBasis_anchoredFundCircuit_neg_ne`, `Graph.Orientation.triangleWitnessCycle_cycleSignedSet`, `Graph.Orientation.bouquetLoopOrientation_cycleSignedSet_pos`, `Graph.Orientation.bouquetLoopOrientation_neg_cycleSignedSet_neg`, `Graph.Orientation.bouquetLoopOrientation_anchoredFundCircuit_neg`: concrete positive, negative, 3-cycle, and self-loop witnesses.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GraphicMatroid (Graphic Signed-Circuit Oriented Matroids). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GraphicMatroid (Graphic Signed-Circuit Oriented Matroids). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GraphicMatroid (Graphic Signed-Circuit Oriented Matroids). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GraphicMatroid (Graphic Signed-Circuit Oriented Matroids). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.GraphicMatroid (Graphic Signed-Circuit Oriented Matroids). (11 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Polytope Gale Duality

`PaperLib.Combinatorics.OrientedMatroid.PolytopeGale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/PolytopeGale.lean) · 56 public theorems · 10 definitions · 1,380 lines

Polytope Gale duality linking faces and facets of a Gale polytope `galePolytope B` in `EuclideanSpace ℝ (Fin (d + 1))` (sitting on the affine hyperplane `{x | x 0 = 1}`) with nonnegative kernel vectors, relative-interior containment `0 ∈ ri conv(A_I)`, and positive circuits of a Gale transform `A : Matrix (Fin r) (Fin m) ℝ`.

**Main declarations**

- `Convex.affineDim_add_one_le_ncard_extremePoints`, `Convex.affineDim_le_ncard_extremePoints_facet`: general extreme-point cardinality lower bounds for nonempty polytopes and their facets.
- `OrientedMatroid.galeColPoint`, `OrientedMatroid.galeColPoint_apply`, `OrientedMatroid.galePolytope`, `OrientedMatroid.isPolytope_galePolytope`, `OrientedMatroid.galePolytope_subset_hyperplane`, `OrientedMatroid.affineDim_galePolytope`: Gale column points, Gale polytopes, hyperplane containment, and exact affine dimension.
- `OrientedMatroid.mulVecCLE`, `OrientedMatroid.galePolytope_mul_left`, `OrientedMatroid.affineDim_galePolytope_mul_left`, `OrientedMatroid.isFace_galePolytope_mul_left_iff`, `OrientedMatroid.isFacet_galePolytope_mul_left_iff`, `OrientedMatroid.IsGaleTransform.exists_continuousLinearEquiv_galePolytope`: `GL_n(ℝ)`-equivariance of Gale polytopes, preserving faces, facets, and affine dimension.
- `OrientedMatroid.IsCircuit`, `OrientedMatroid.IsPosCircuit`, `OrientedMatroid.IsCocircuit`, `OrientedMatroid.IsPosCocircuit`, `OrientedMatroid.isCircuit_iff_minimal_nonneg`, `OrientedMatroid.IsGaleTransform.isCocircuit_iff_isCircuit`, `OrientedMatroid.IsGaleTransform.isPosCocircuit_iff_isPosCircuit`: circuits, positive circuits, cocircuits, minimality equivalence for nonnegative kernel vectors, and circuit–cocircuit duality under `IsGaleTransform`.
- `OrientedMatroid.exists_nonneg_ker_eq_supp_iff_exists_isFace`, `OrientedMatroid.exists_nonneg_ker_eq_supp_iff_zero_mem_intrinsicInterior`, `OrientedMatroid.zero_mem_intrinsicInterior_iff_exists_isFace`, `OrientedMatroid.exists_isPosCircuit_supp_iff_exists_isFacet`: the Polytope Gale Duality Theorem for faces and facets.
- `OrientedMatroid.exists_isFacet_convexHull_compl_not_ker_support`, `OrientedMatroid.octaA`, `OrientedMatroid.octaB`, `OrientedMatroid.octaCircuit`, `OrientedMatroid.isGaleTransform_octa`, `OrientedMatroid.isPosCircuit_octaCircuit`, `OrientedMatroid.exists_isFacet_octa`: repeated-column counterexample justifying the exact `i ∈ I ↔ galeColPoint B i ∉ F` condition, and the concrete 3-dimensional regular octahedron positive circuit / facet witness.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.PolytopeGale (Polytope Gale Duality). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.PolytopeGale (Polytope Gale Duality). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.PolytopeGale (Polytope Gale Duality). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.PolytopeGale (Polytope Gale Duality). (11 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Signed-Circuit Oriented Matroids and Anchored Fundamental Circuits

`PaperLib.Combinatorics.OrientedMatroid.SignedCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/SignedCircuit.lean) · 55 public theorems · 9 definitions · 817 lines

Flags: 1 formalization caveat

This module develops the signed-circuit axiomatization of finite oriented matroids via `OrientedMatroid.SignedSet` and `OrientedMatroid.SignedMatroid` (axioms `(C1)`–`(C4)` of Björner–Las Vergnas–Sturmfels–White–Ziegler, *Oriented Matroids*, 1999), constructs the underlying unoriented matroid `SignedMatroid.toMatroid : Matroid α`, establishes the unique anchored fundamental circuit `SignedMatroid.anchoredFundCircuit` together with its positive-support characterization `SignedMatroid.anchoredFundCircuit_neg_eq_singleton_iff`, proves the single-element basis exchange symmetric-difference characterization `OrientedMatroid.symmDiff_ncard_eq_two_iff_exists_exchange`, and gives a concrete rank-`2` witness on `Fin 3` ($U_{2,3}$).

**Main declarations**

- `OrientedMatroid.SignedSet`, `OrientedMatroid.SignedSet.support`, `OrientedMatroid.SignedSet.empty`, `OrientedMatroid.SignedSet.instNeg`, `OrientedMatroid.SignedSet.instInvolutiveNeg`: signed sets with disjoint positive and negative parts, support, empty signed set, and involutive sign reversal.
- `OrientedMatroid.SignedMatroid`, `OrientedMatroid.SignedMatroid.isCircuit_neg_iff`, `OrientedMatroid.SignedMatroid.eq_or_eq_neg_of_support_eq`, `OrientedMatroid.SignedMatroid.eq_of_support_eq_of_mem_neg`: finite oriented matroids defined by signed circuits satisfying nontriviality `(C1)`, symmetry `(C2)`, incomparability `(C3)`, and weak circuit elimination `(C4)`.
- `OrientedMatroid.SignedMatroid.Indep`, `OrientedMatroid.SignedMatroid.indep_empty`, `OrientedMatroid.SignedMatroid.indep_subset`, `OrientedMatroid.SignedMatroid.indep_aug`, `OrientedMatroid.SignedMatroid.toMatroid`, `OrientedMatroid.SignedMatroid.toMatroid_ground`, `OrientedMatroid.SignedMatroid.toMatroid_indep_iff`, `OrientedMatroid.SignedMatroid.instFiniteToMatroid`, `OrientedMatroid.SignedMatroid.instRankFiniteToMatroid`, `OrientedMatroid.SignedMatroid.IsCircuit.toMatroid_isCircuit`, `OrientedMatroid.SignedMatroid.toMatroid_isCircuit_iff`: underlying unoriented matroid constructed via `IndepMatroid.ofFinite` together with its circuit identification.
- `OrientedMatroid.SignedMatroid.existsUnique_anchoredFundCircuit`, `OrientedMatroid.SignedMatroid.anchoredFundCircuit`, `OrientedMatroid.SignedMatroid.anchoredFundCircuit_spec`, `OrientedMatroid.SignedMatroid.anchoredFundCircuit_eq`, `OrientedMatroid.SignedMatroid.anchoredFundCircuit_isCircuit`, `OrientedMatroid.SignedMatroid.anchoredFundCircuit_support`, `OrientedMatroid.SignedMatroid.mem_neg_anchoredFundCircuit`, `OrientedMatroid.SignedMatroid.anchoredFundCircuit_neg_eq_singleton_iff`: unique signed fundamental circuit of `e ∈ M.E \ B` with respect to a basis `B`, anchored with `e` in its negative part, and positive-support characterization of `neg = {e}`.
- `OrientedMatroid.symmDiff_ncard_eq_two_iff_exists_exchange`: single-element basis exchange characterization of `(symmDiff B₁ B₂).ncard = 2`.
- `OrientedMatroid.uniformTwoThreeCircuit`, `OrientedMatroid.uniformTwoThreeSignedMatroid`, `OrientedMatroid.uniformTwoThreeSignedMatroid_toMatroid_eq`, `OrientedMatroid.uniformTwoThreeSignedMatroid_rank`, `OrientedMatroid.uniformTwoThreeSignedMatroid_anchoredFundCircuit_two`, `OrientedMatroid.uniformTwoThreeSignedMatroid_anchoredFundCircuit_one`: concrete rank-`2` signed-circuit oriented matroid witness on `Fin 3` ($U_{2,3}$).

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.SignedCircuit (Signed-Circuit Oriented Matroids and Anchored Fundamental Circuits). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.SignedCircuit (Signed-Circuit Oriented Matroids and Anchored Fundamental Circuits). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.SignedCircuit (Signed-Circuit Oriented Matroids and Anchored Fundamental Circuits). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.SignedCircuit (Signed-Circuit Oriented Matroids and Anchored Fundamental Circuits). (10 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Topological Lemmas and Covering Theorem for Complete Simplicial Fans

`PaperLib.Combinatorics.OrientedMatroid.SimplicialConeTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/SimplicialConeTopology.lean) · 14 public theorems · 0 definitions · 1,140 lines

This module establishes the finite-dimensional topological infrastructure over `ℝ` used to prove the Basis/Flip/Injectivity characterization of complete simplicial fans for closed `(r - 1)`-pseudomanifolds: closedness of simplicial cones and their faces, openness of open simplicial cones, codimension-2 and ridge-hyperplane avoidance via Baire density of finite intersections of dense open sets, local ridge extension, transverse ridge-crossing multiplicity invariance, global covering from `(B) ∧ (F)`, and localized star-ball covering.

**Main declarations**

- `OrientedMatroid.isClosed_coneOfConfig_of_det_ne_zero`, `OrientedMatroid.isOpen_relIntConeOfConfig_of_det_ne_zero`, `OrientedMatroid.interior_coneOfConfig_eq_relIntConeOfConfig`: closedness of full-dimensional simplicial cones, openness of their relative interiors, and identification `interior (coneOfConfig A I) = relIntConeOfConfig A I`.
- `OrientedMatroid.iUnion_coneOfConfig_eq_univ_of_basis_flip`: for a closed `(r - 1)`-pseudomanifold `facets` satisfying `(B) ∧ (F)`, the union of facet cones covers `Set.univ : Set (Fin r → ℝ)`.
- `OrientedMatroid.ball_subset_star_of_basis_flip`: localized star-ball covering around any point `x ∈ relIntConeOfConfig A τ` (`τ ⊆ I ∈ facets`) under `(B) ∧ (F)`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.SimplicialConeTopology (Topological Lemmas and Covering Theorem for Complete Simplicial Fans). (14 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Underlying Matroids and Elementary Operations on Chirotopes

`PaperLib.Combinatorics.OrientedMatroid.UnderlyingMatroid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/UnderlyingMatroid/Basic.lean) · 22 public theorems · 6 definitions · 787 lines

This module constructs the underlying finite matroid `χ.toMatroid` of a Grassmann–Plücker chirotope `χ : OrientedMatroid.Chirotope E r` and establishes invariance and minor-correspondence theorems for negation, rank reindexing, reorientation, ground equivalences, single-element deletion, and single-element contraction.

**Main declarations**

- **Underlying matroid**: `OrientedMatroid.Chirotope.toMatroid`, `OrientedMatroid.Chirotope.toMatroid_ground`, `OrientedMatroid.Chirotope.toMatroid_finite`, `OrientedMatroid.Chirotope.toMatroid_isBase_iff`, `OrientedMatroid.Chirotope.toMatroid_isBase_range_iff`, `OrientedMatroid.Chirotope.toMatroid_eRank`, `OrientedMatroid.Chirotope.toMatroid_rank`, `OrientedMatroid.Chirotope.toMatroid_indep_iff`, `OrientedMatroid.Chirotope.neg_toMatroid`, `OrientedMatroid.Chirotope.castRank`, `OrientedMatroid.Chirotope.castRank_rfl`, `OrientedMatroid.Chirotope.castRank_toMatroid`, `OrientedMatroid.Chirotope.injective_of_ne_zero`, `OrientedMatroid.Chirotope.rank_le_card`, `OrientedMatroid.Chirotope.grassmannPlucker_nonpos`, `OrientedMatroid.Chirotope.grassmannPlucker_eq_of_zero`.
- **Chirotope operations**: `OrientedMatroid.Chirotope.reorient`, `OrientedMatroid.Chirotope.reorient_apply`, `OrientedMatroid.Chirotope.reorient_toMatroid`, `OrientedMatroid.Chirotope.mapEquiv`, `OrientedMatroid.Chirotope.mapEquiv_apply`, `OrientedMatroid.Chirotope.mapEquiv_toMatroid_eq`, `OrientedMatroid.Chirotope.mapEquiv_toMatroid_isIso`, `OrientedMatroid.Chirotope.deleteElem`, `OrientedMatroid.Chirotope.deleteElem_apply`, `OrientedMatroid.Chirotope.deleteElem_toMatroid_isIso`, `OrientedMatroid.Chirotope.contractElem`, `OrientedMatroid.Chirotope.contractElem_apply`, `OrientedMatroid.Chirotope.contractElem_toMatroid_isIso`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.UnderlyingMatroid.Basic (Underlying Matroids and Elementary Operations on Chirotopes). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.UnderlyingMatroid.Basic (Underlying Matroids and Elementary Operations on Chirotopes). (7 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Orthogonal Duality for Chirotopes and Underlying Matroids

`PaperLib.Combinatorics.OrientedMatroid.UnderlyingMatroid.Dual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/UnderlyingMatroid/Dual.lean) · 2 public theorems · 6 definitions · 880 lines

Flags: 1 formalization caveat

This module constructs the orthogonal dual chirotope `χ.dualFin` on `Fin n` and `χ.dual` on an arbitrary finite ground type `E`, and proves that the underlying matroid of the dual chirotope equals the matroid dual `(χ.toMatroid)✶`.

**Main declarations**

- `OrientedMatroid.Chirotope.dualFin`: orthogonal dual chirotope on `Fin n` of rank `n - r`.
- `OrientedMatroid.Chirotope.dualFin_toMatroid`: equality `χ.dualFin.toMatroid = (χ.toMatroid)✶`.
- `OrientedMatroid.Chirotope.dual`: orthogonal dual chirotope on an arbitrary finite type `E` of rank `Fintype.card E - r`.
- `OrientedMatroid.Chirotope.dual_toMatroid`: equality `χ.dual.toMatroid = (χ.toMatroid)✶`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.UnderlyingMatroid.Dual (Orthogonal Duality for Chirotopes and Underlying Matroids). (2 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Orientable Matroids, Minor Closure, Ordered Representability, and the Fano Obstruction

`PaperLib.Combinatorics.OrientedMatroid.UnderlyingMatroid.Orientable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/UnderlyingMatroid/Orientable.lean) · 20 public theorems · 1 definitions · 563 lines

This module defines `Matroid.IsOrientable`, proves its permanence under matroid isomorphisms, duality, deletion, contraction, restriction, minors, and linear representability over any linearly ordered field, constructs orientable witnesses (`freeOn`, `loopyOn`, `unif 2 4`), and proves non-orientability of the Fano matroid $F_7$.

**Main declarations**

- `Matroid.IsOrientable`: orientability predicate for finite matroids via rank-preserving chirotopes on `Fin n`.
- `Matroid.isOrientable_def`, `Matroid.isOrientable_iff`, `Matroid.IsOrientable.finite`.
- `OrientedMatroid.Chirotope.toMatroid_isOrientable`.
- `Matroid.IsOrientable.iso`, `Matroid.IsIso.isOrientable_iff`, `Matroid.IsOrientable.dual`, `Matroid.isOrientable_dual_iff`, `Matroid.IsOrientable.deleteElem`, `Matroid.IsOrientable.contractElem`, `Matroid.IsOrientable.delete`, `Matroid.IsOrientable.contract`, `Matroid.IsOrientable.restrict`, `Matroid.IsOrientable.minor`.
- `Matroid.IsRepresentableOver.isOrientable`: ordered-field representability implies orientability.
- `Matroid.isOrientable_freeOn`, `Matroid.isOrientable_loopyOn`, `Matroid.isOrientable_unif_two_four`, `Matroid.not_isOrientable_fanoMatroid`, `Matroid.exists_isOrientable_and_not_isOrientable`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.UnderlyingMatroid.Orientable (Orientable Matroids, Minor Closure, Ordered Representability, and the Fano Obstruction). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.UnderlyingMatroid.Orientable (Orientable Matroids, Minor Closure, Ordered Representability, and the Fano Obstruction). (5 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


### Realizable Vector and Affine Signed-Circuit Oriented Matroids

`PaperLib.Combinatorics.OrientedMatroid.VectorMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/OrientedMatroid/VectorMatroid.lean) · 40 public theorems · 10 definitions · 979 lines

Flags: 1 formalization caveat

This module develops realizable vector signed-circuit oriented matroids (`vectorSignedMatroid`) and affine signed-circuit oriented matroids (`affineSignedMatroid`) over linearly ordered fields, connects their underlying unoriented matroids to `Matroid.vectorMatroid`, characterizes their anchored fundamental circuits via unique basis representations, characterizes positive-support anchored fundamental circuits (`(M.anchoredFundCircuit e B).neg = {e}`) geometrically via conical hulls (`PointedCone.hull`) and convex hulls (`convexHull`), establishes rank and basis characterizations for full-dimensional affine point configurations, and exhibits concrete positive and negative planar witnesses in `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `OrientedMatroid.IsVectorSignedCircuit`, `OrientedMatroid.isVectorSignedCircuit_def`, `OrientedMatroid.isVectorSignedCircuit_iff`, `OrientedMatroid.not_isVectorSignedCircuit_empty`, `OrientedMatroid.IsVectorSignedCircuit.neg`, `OrientedMatroid.isVectorSignedCircuit_neg_iff`, `OrientedMatroid.IsVectorSignedCircuit.eq_or_eq_neg_of_subset`, `OrientedMatroid.IsVectorSignedCircuit.circuit_elim`: signed circuits and axioms `(C1)`–`(C4)`.
- `OrientedMatroid.vectorSignedMatroid`, `OrientedMatroid.vectorSignedMatroid_def`, `OrientedMatroid.vectorSignedMatroid_ground`, `OrientedMatroid.vectorSignedMatroid_isCircuit_iff`, `OrientedMatroid.vectorSignedMatroid_toMatroid_eq`: realizable signed-circuit oriented matroid.
- `OrientedMatroid.existsUnique_basisCoord`, `OrientedMatroid.basisCoord`, `OrientedMatroid.basisCoord_spec`, `OrientedMatroid.basisCoord_eq`, `OrientedMatroid.vectorSignedMatroid_anchoredFundCircuit_pos`, `OrientedMatroid.vectorSignedMatroid_anchoredFundCircuit_neg`, `OrientedMatroid.vectorSignedMatroid_anchoredFundCircuit_neg_eq_singleton_iff`: basis coordinates and conical-hull characterization of `anchoredFundCircuit.neg = {e}`.
- `OrientedMatroid.affineLift`, `OrientedMatroid.affineLift_def`, `OrientedMatroid.affineLift_apply`, `OrientedMatroid.affineLift_fst`, `OrientedMatroid.affineLift_snd`, `OrientedMatroid.linearIndepOn_affineLift_iff`: affine lift.
- `OrientedMatroid.affineSignedMatroid`, `OrientedMatroid.affineSignedMatroid_def`, `OrientedMatroid.affineSignedMatroid_ground`, `OrientedMatroid.affineSignedMatroid_isCircuit_iff`, `OrientedMatroid.affineSignedMatroid_toMatroid_eq`, `OrientedMatroid.affineSignedMatroid_indep_iff`, `OrientedMatroid.affineSignedMatroid_anchoredFundCircuit_neg_eq_singleton_iff`, `OrientedMatroid.affineSignedMatroid_rank_eq`, `OrientedMatroid.affineSignedMatroid_isBase_iff`: affine oriented matroids, convex-hull characterization of `anchoredFundCircuit.neg = {e}`, and full-dimensional rank and bases.
- `OrientedMatroid.originHullPlaneBasis`, `OrientedMatroid.originHullPlaneGround`, `OrientedMatroid.originHullPlane_anchoredFundCircuit_neg`, `OrientedMatroid.shiftedPlaneBasis`, `OrientedMatroid.shiftedPlaneGround`, `OrientedMatroid.shiftedPlane_isBase_and_mem_sdiff`, `OrientedMatroid.shiftedPlane_anchoredFundCircuit_neg_ne`: planar witnesses in `ℝ²`.

**Literature-linked results**

- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.VectorMatroid (Realizable Vector and Affine Signed-Circuit Oriented Matroids). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.VectorMatroid (Realizable Vector and Affine Signed-Circuit Oriented Matroids). (15 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)
- *theorem, close match* — Proved structural, bijective, and enumerative properties in OrientedMatroid.VectorMatroid (Realizable Vector and Affine Signed-Circuit Oriented Matroids). (10 declarations; Bland & Las Vergnas 1978; Folkman & Lawrence 1978; Edelman 1982)

**Sources**: [Björner, Las Vergnas, Sturmfels et al. 1999](https://doi.org/10.1017/cbo9780511586507), *Oriented Matroids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bland & Las Vergnas 1978](https://doi.org/10.1016/0095-8956(78)90080-1), *Orientability of matroids*; [Folkman & Lawrence 1978](https://doi.org/10.1016/0095-8956(78)90039-4), *Oriented matroids*; [Edelman 1982](https://doi.org/10.1016/0095-8956(82)90043-0), *The lattice of convex sets of an oriented matroid*


