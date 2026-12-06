# Invariant Theory

Area `PaperLib.RepresentationTheory.InvariantTheory` of DeepMind's PaperLib: 15 modules, 424 public theorems, 180 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BialynickiBirula/OrderMatrix` | 31 | One-Parameter Subgroups, Decreasing Order Matrices, and Ambient Negative Roots |
| `BialynickiBirula/RootRestriction` | 48 | Type A Negative Roots, Inversion Sets, and Product Root Restrictions |
| `BranchingCone` | 49 | Semigroup Cones, Invariant Graded Section Cones, and Representation Branching Cones |
| `FaceRotation` | 56 | Exposed Faces, Linear Spans, and Polyhedral Cone Face Rotation |
| `FactorCentralizer` | 41 | Schur Centralizers of Direct-Sum Factor Actions |
| `OrbitMultiplicity` | 50 | Reductive Complement Splittings, Vanishing Submodules, and Orbit Multiplicities |
| `OrthogonalTrace/FirstFundamental` | 12 | First Fundamental Theorem of Invariant Theory for `O(m, ℝ)` and Multilinear Pairings |
| `OrthogonalTrace/SymmetricForms` | 7 | Trace-Form Generation of `O(m, ℝ)`-Invariant Alternating Forms on Symmetric Matrices |
| `OrthogonalTrace/TraceForms` | 27 | Canonical Trace Alternating Forms and Vanishing Identities on Real Symmetric Matrices |
| `SpecialOrthogonal` | 21 | First Fundamental Theorem and Multilinear Invariants for `SO(m, ℝ)` |
| `Symplectic` | 11 | First Fundamental Theorem of Invariant Theory for `Sp(2m, ℝ)` |
| `SymplecticFirstFundamental` | 6 | First Fundamental Theorem of Invariant Theory for `Sp(2m, ℂ)` |
| `SymplecticMultilinear` | 14 | Symplectic Unitary Trick and Complete-Pairing Multilinear Invariants |
| `SymplecticPairing` | 26 | Symplectic Multilinear Pairings and Mixed Contragredient–Cogredient Invariants |
| `TensorCubeInvariant` | 25 | Fundamental `SL_{k^2}^3`-Invariants of Order-3 Tensors |

### One-Parameter Subgroups, Decreasing Order Matrices, and Ambient Negative Roots

`PaperLib.RepresentationTheory.InvariantTheory.BialynickiBirula.OrderMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/BialynickiBirula/OrderMatrix.lean) · 31 public theorems · 8 definitions · 358 lines

This module develops integer cocharacter pairs (`(Fin n₁ → ℤ) × (Fin n₂ → ℤ)`) with dominance, $G$-regularity, and $\hat{G}$-regularity predicates, additive weight matrices, decreasing-order Weyl permutations and order matrices, and $\tau$-negative ambient root characterizations for $G = \mathrm{GL}_{n_1} \times \mathrm{GL}_{n_2}$ inside $\hat{G} = \mathrm{GL}_{n_1 n_2}$.

**Main declarations**

- `LieAlgebra.IsDominantOPS`, `LieAlgebra.IsRegularOPS`, `LieAlgebra.IsGHatRegularOPS`, `LieAlgebra.opsWeightMatrix`, `LieAlgebra.opsFlattenedWeight`, `LieAlgebra.orderPerm`, `LieAlgebra.orderMatrix`, `LieAlgebra.negRootsOfOPS`: dominance and regularity of cocharacter pairs, additive weight matrices, decreasing-order Weyl permutations, order matrices, and $\tau$-negative ambient root sets.

**Sources**: [Bialynicki-Birula 1973](https://doi.org/10.2307/1970915), *Some Theorems on Actions of Algebraic Groups*; [Ressayre 2010](https://doi.org/10.1007/s00222-010-0233-3), *Geometric invariant theory and the generalized eigenvalue problem*; [Belkale & Kumar 2009](https://doi.org/10.1090/s1056-3911-09-00517-7), *Eigencone, saturation and Horn problems for symplectic and odd orthogonal groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*


### Type A Negative Roots, Inversion Sets, and Product Root Restrictions

`PaperLib.RepresentationTheory.InvariantTheory.BialynickiBirula.RootRestriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/BialynickiBirula/RootRestriction.lean) · 48 public theorems · 11 definitions · 479 lines

This module develops Type A negative and inversion root sets together with their product and tensor-product weight-restriction combinatorics for $G = \mathrm{GL}_{n_1} \times \mathrm{GL}_{n_2}$ inside $\hat{G} = \mathrm{GL}_{n_1 n_2}$.

**Main declarations**

- `Equiv.Perm.negRootA`, `Equiv.Perm.permActRoot`, `Equiv.Perm.inversionRootSet`, `Equiv.Perm.coxeterLength`, `Equiv.Perm.permLeftDual`: Type A negative roots, permutation root action, inversion root sets, Coxeter length, and left-multiplication reversal duality.
- `Equiv.Perm.prodNegRoots`, `Equiv.Perm.prodInversionRootSet`, `Equiv.Perm.prodCoxeterLength`, `Equiv.Perm.stdBasisDiff`, `Equiv.Perm.prodRootToWeight`, `Equiv.Perm.rootRestriction`: product roots for $\mathrm{GL}_{n_1} \times \mathrm{GL}_{n_2}$, standard root weight differences, and tensor-product root restriction from $\mathrm{GL}_{n_1 n_2}$.

**Sources**: [Ressayre 2010](https://doi.org/10.1007/s00222-010-0233-3), *Geometric invariant theory and the generalized eigenvalue problem*; [Belkale & Kumar 2009](https://doi.org/10.1090/s1056-3911-09-00517-7), *Eigencone, saturation and Horn problems for symplectic and odd orthogonal groups*; [Humphreys 1990](https://doi.org/10.1017/cbo9780511623646), *Reflection Groups and Coxeter Groups*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*


### Semigroup Cones, Invariant Graded Section Cones, and Representation Branching Cones

`PaperLib.RepresentationTheory.InvariantTheory.BranchingCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/BranchingCone.lean) · 49 public theorems · 15 definitions · 928 lines

This module develops pointed convex cones generated by additive submonoids, $G$-invariant graded section semigroups and cones on domain section rings, representation-theoretic branching semigroups and cones together with the Borel–Weil reciprocity bridge, and concrete polynomial section and one-dimensional torus weight models:

- `PointedCone.semigroupCone`: pointed convex cone generated by an additive submonoid along an additive monoid homomorphism, pushforward functoriality (`PointedCone.map_semigroupCone`, `PointedCone.map_semigroupCone_of_intertwine`), and rational scaling membership over `ℚ` (`PointedCone.mem_semigroupCone_rat_iff`);
- `PointedCone.invSectionSubmodule`, `PointedCone.gitSemigroup`, `PointedCone.gitCone`: $G$-invariant homogeneous section submodules, GIT invariant section semigroups on nontrivial domain semirings, and associated pointed convex cones;
- `Polynomial.polyDegreeSubmodule`, `Polynomial.polyMonomialSubmodule`, `Polynomial.polyNegXAlgEquiv`, `Polynomial.mem_gitSemigroup_polyMonomial_zpowers_iff`: degree-filtered and homogeneous monomial internally $\mathbb{N}$-graded polynomial models and even-degree parity characterization under $X \mapsto -X$;
- `Representation.resRep`, `Representation.branchingInvariants`, `Representation.branchingInvariantsEquivIntertwiningMap`, `Representation.branchingMult`, `Representation.IsBranchingClosed`, `Representation.branchingSemigroup`, `Representation.branchingCone`, `Representation.isBranchingClosed_of_finrank_eq`, `Representation.gitSemigroup_eq_branchingSemigroup_of_finrank_eq`, `Representation.gitCone_eq_branchingCone_of_finrank_eq`, `Representation.unitsWeightRep`, `Representation.isBranchingClosed_unitsWeightRep`: representation branching invariants, contraction bridge to `Representation.IntertwiningMap`, Borel–Weil semigroup and cone reciprocity, and characteristic-zero torus weight witnesses.

**Main declarations**

- `PointedCone.semigroupCone`, `PointedCone.map_semigroupCone`, `PointedCone.map_semigroupCone_of_intertwine`, `PointedCone.mem_semigroupCone_rat_iff`
- `PointedCone.invSectionSubmodule`, `PointedCone.instGradedMonoidInvSectionSubmodule`, `PointedCone.gitSemigroup`, `PointedCone.gitCone`
- `Polynomial.polyDegreeSubmodule`, `Polynomial.instGradedMonoidPolyDegreeSubmodule`, `Polynomial.polyMonomialSubmodule`, `Polynomial.instGradedMonoidPolyMonomialSubmodule`, `Polynomial.polyNegXAlgEquiv`, `Polynomial.mem_gitSemigroup_polyMonomial_zpowers_iff`
- `Representation.resRep`, `Representation.branchingInvariants`, `Representation.branchingInvariantsEquivIntertwiningMap`, `Representation.branchingMult`, `Representation.branchingMult_eq_finrank_intertwiningMap`, `Representation.IsBranchingClosed`, `Representation.branchingSemigroup`, `Representation.branchingCone`, `Representation.isBranchingClosed_of_finrank_eq`, `Representation.gitSemigroup_eq_branchingSemigroup_of_finrank_eq`, `Representation.gitCone_eq_branchingCone_of_finrank_eq`, `Representation.unitsWeightRep`, `Representation.branchingInvariants_unitsWeightRep_ne_bot_iff`, `Representation.isBranchingClosed_unitsWeightRep`

**Sources**: [Ressayre 2010](https://doi.org/10.1007/s00222-010-0233-3), *Geometric invariant theory and the generalized eigenvalue problem*; [Knutson & Tao 1999](https://doi.org/10.1090/s0894-0347-99-00299-4), *The honeycomb model of $GL_n(\mathbb C)$ tensor products I: Proof of the saturation conjecture*; [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Exposed Faces, Linear Spans, and Polyhedral Cone Face Rotation

`PaperLib.RepresentationTheory.InvariantTheory.FaceRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/FaceRotation.lean) · 56 public theorems · 6 definitions · 756 lines

Flags: 1 formalization caveat

This module develops exposed faces of pointed cones cut out by nonnegative linear functionals, their ambient linear spans and relative codimensions, and the polyhedral cone face-rotation principle for tilted linear functionals $\varphi_\tau = \tau \varphi_\infty + \psi$ over linearly ordered fields.

**Main declarations**

- `PointedCone.IsNonnegOnCone`, `PointedCone.exposedFace`, `PointedCone.isFaceOf_exposedFace`
- `PointedCone.faceSpan`, `PointedCone.faceCodim`
- `PointedCone.tiltedForm`, `PointedCone.rotationThreshold`
- `PointedCone.exists_mem_achieving_rotationThreshold`, `PointedCone.isNonnegOnCone_tiltedForm_of_ge`, `PointedCone.exposedFace_tiltedForm_eq_of_gt`
- `PointedCone.exists_mem_exposedFace_tiltedForm_rotationThreshold_notMem`, `PointedCone.faceSpan_lt_faceSpan_tiltedForm_rotationThreshold`
- `PointedCone.finrank_faceSpan_add_one_le_tiltedForm_rotationThreshold`, `PointedCone.finrank_faceSpan_exposedFace_tiltedForm_rotationThreshold_add_one`, `PointedCone.faceCodim_exposedFace_tiltedForm_rotationThreshold_eq_one`

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Ressayre 2010](https://doi.org/10.1007/s00222-010-0233-3), *Geometric invariant theory and the generalized eigenvalue problem*


### Schur Centralizers of Direct-Sum Factor Actions

`PaperLib.RepresentationTheory.InvariantTheory.FactorCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/FactorCentralizer.lean) · 41 public theorems · 11 definitions · 1,177 lines

This module develops Schur centralizers and block-scalar decompositions for finite product / direct-sum representations `Representation.pi ρ` on `(i : ι) → V i` over algebraically closed fields (and general commutative rings where applicable), building on Mathlib's `FDRep`, `CategoryTheory.finrank_hom_simple_simple`, and `TauCeti.RepresentationTheory.Pi`:

1. **Schur's lemma on unbundled representations**: for finite-dimensional representations over an algebraically closed field `k`, morphisms between non-isomorphic simple `FDRep k G` objects vanish, and every `G`-equivariant endomorphism of a simple `FDRep.of ρ` is a unique scalar multiple of the identity, giving `ρ.IntertwiningMap ρ ≃ₐ[k] k`.
2. **Factor-preserving centralizer decomposition**: the `k`-subalgebra `Representation.factorPreservingEndSubalgebra ρ` of equivariant endomorphisms preserving each coordinate summand `V i` identifies canonically with `∀ i, (ρ i).IntertwiningMap (ρ i)`, and for any subset `I : Set ι` of simple factors splits as `((i : I) → k) × ((j : ↥Iᶜ) → ...)`.
3. **Pairwise non-isomorphic simple factors**: when all `FDRep.of (ρ i)` are simple and pairwise non-isomorphic, every equivariant endomorphism preserves each summand and acts factorwise by scalars, yielding `(Representation.pi ρ).IntertwiningMap (Representation.pi ρ) ≃ₐ[k] (ι → k)`.
4. **Invariance of product filtrations**: invertible block-scalar operators preserve every factor filtration `F i : ℤ → Submodule k (V i)` and hence map the product filtration `Submodule.pi Set.univ (fun i ↦ F i p)` bijectively onto itself for every `p : ℤ`.
5. **Complex `[Nontrivial]` witnesses**: an explicit 2-dimensional irreducible representation of `DihedralGroup 4` on `Fin 2 → ℂ`, contrast against the trivial 2-dimensional representation, mixed-dimension non-isomorphic factors, and an isomorphic-summand swap counterexample showing that pairwise non-isomorphism is sharp for off-diagonal cross terms.

**Main declarations**

- `Representation.intertwiningMap_eq_zero_of_isEmpty_fdrepIso`, `Representation.linearMap_eq_zero_of_isEmpty_fdrepIso`, `Representation.intertwiningMap_eq_algebraMap_unique_of_simple`, `Representation.existsUnique_smul_id_of_simple`, `Representation.simpleIntertwiningAlgEquiv`: Schur vanishing and scalar endomorphism algebra isomorphism for simple `FDRep.of ρ`.
- `Representation.PreservesFactor`, `Representation.factorPreservingEndSubalgebra`, `Representation.factorPreservingEndSubalgebraAlgEquivPi`, `Representation.factorPreservingEndSubalgebraAlgEquivProd`: factor-preserving centralizer subalgebra and its product decomposition.
- `Representation.blockScalarIntertwining`, `Representation.preservesFactor_of_pairwise_not_iso`, `Representation.factorPreservingEndSubalgebra_eq_top_of_pairwise_not_iso`, `Representation.existsUnique_blockScalar_of_pairwise_not_iso`, `Representation.piIntertwiningAlgEquivPi`: full centralizer collapse to `ι → k` for pairwise non-isomorphic simple factors.
- `Representation.blockScalarEquiv`, `Representation.blockScalarEquiv_mem_pi_iff`, `Representation.map_blockScalarEquiv_pi_eq`, `Representation.blockScalarFiltrationEquiv`, `Representation.equiv_preserves_pi_filtration_of_pairwise_not_iso`: invariance of product filtrations under block-scalar operators and equivariant automorphisms.
- `Representation.dihedralFourRep`, `Representation.isIrreducible_dihedralFourRep`, `Representation.exists_simple_fdrep_complex`, `Representation.exists_nonScalar_intertwiningMap_trivial_fin_two_complex`, `Representation.exists_pairwise_not_iso_simple_factors_complex`, `Representation.exists_offDiagonal_intertwiningMap_isomorphic_simple_factors`: `[Nontrivial]` positive and negative witnesses over `ℂ`.

**Sources**: [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Derksen & Kemper 2015](https://doi.org/10.1007/978-3-662-48422-7), *Computational Invariant Theory*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Reductive Complement Splittings, Vanishing Submodules, and Orbit Multiplicities

`PaperLib.RepresentationTheory.InvariantTheory.OrbitMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/OrbitMultiplicity.lean) · 50 public theorems · 10 definitions · 751 lines

This module formalizes $G$-equivariant complement splittings $A \simeq_k I \times (A / I)$, product and equivalence identifications on `Representation.IntertwiningMap`, vanishing submodules $I(Z) \le A$, coordinate-ring restriction maps $A / I(Z) \to_k (O \to k)$ to dense orbits $O \subseteq Z$, multiplicity additivity and lower bounds in vanishing submodules, submonoid invariant submodules $W^S \le W$, and stabilizer-characterization separation of stabilizer invariants.

**Main declarations**

- `Representation.isComplSplittingEquiv`, `Representation.isComplSplittingRepEquiv`, `Representation.intertwiningMapProdEquiv`, `Representation.intertwiningMapEquivOfEquiv`, `Representation.intertwiningMapIsComplEquiv`: $G$-equivariant complement splitting equivalences and induced isomorphisms on `Representation.IntertwiningMap`.
- `Representation.finrank_intertwiningMap_eq_add_of_isCompl`, `Representation.finrank_intertwiningMap_pos_of_gt_quotient`, `Representation.finrank_intertwiningMap_pos_of_ne_zero_of_eq_zero`: multiplicity additivity and reductive ideal occurrence criteria over a field.
- `Representation.vanishingSubmodule`, `Representation.coordRingRestrictLinearMap`, `Representation.coordRingRestrictLinearMap_injective_of_dense`: vanishing submodules on subsets and injectivity of coordinate restriction to dense orbits.
- `Representation.intertwiningMapCompLeft`, `Representation.intertwiningMapCompLeft_injective`, `Representation.finrank_intertwiningMap_le_of_injective`, `Representation.finrank_intertwiningMap_pos_of_gt_orbit_of_isCompl`, `Representation.finrank_intertwiningMap_pos_of_ne_zero_of_orbit_eq_zero_of_isCompl`: post-composition on intertwining maps and dense-orbit multiplicity positivity in vanishing submodules.
- `Representation.submonoidInvariants`, `Representation.submonoidInvariants_toSubmonoid`, `MulAction.IsCharacterizedByStabilizer`, `Representation.exists_eq_smul_of_submonoidInvariants_stabilizer_le`, `Representation.not_submonoidInvariants_stabilizer_le_of_forall_ne_smul`: submonoid invariant submodules and stabilizer-characterization orbit uniqueness and non-containment, together with concrete `[Nontrivial]` witnesses on `Fin 2 → ℚ`.

**Sources**: [Mumford, Fogarty & Kirwan 1994](https://doi.org/10.1007/978-3-642-57916-5), *Geometric Invariant Theory*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Derksen & Kemper 2015](https://doi.org/10.1007/978-3-662-48422-7), *Computational Invariant Theory*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*


### First Fundamental Theorem of Invariant Theory for `O(m, ℝ)` and Multilinear Pairings

`PaperLib.RepresentationTheory.InvariantTheory.OrthogonalTrace.FirstFundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/OrthogonalTrace/FirstFundamental.lean) · 12 public theorems · 8 definitions · 1,061 lines

This module proves Weyl's First Fundamental Theorem of Invariant Theory for the real orthogonal group $O(m, \mathbb{R})$ acting by left multiplication on rectangular $m \times d$ matrices, deduces the complete-pairing characterization of $O(m, \mathbb{R})$-invariant multilinear forms on $\mathbb{R}^m$, and provides an explicit $2 \times 2$ determinant witness showing that $SO(2, \mathbb{R})$ invariance does not suffice for Gram polynomiality.

**Main declarations**

- `Matrix.gramPoly`, `Matrix.gramSubalgebra`, `Matrix.mem_gramSubalgebra_iff_orthogonalGroup_invariant`, `Matrix.exists_mvPolynomial_gram_iff`: the First Fundamental Theorem for $O(m, \mathbb{R})$ on `Matrix (Fin m) (Fin d) ℝ`.
- `Matrix.pairingMultilinear`, `Matrix.multilinearMap_eq_zero_of_odd_of_orthogonalGroup_invariant`, `Matrix.multilinearMap_mem_span_pairingMultilinear_iff`: complete-pairing characterization of $O(m, \mathbb{R})$-invariant multilinear forms on `Fin m → ℝ`.
- `Matrix.exists_specialOrthogonal_invariant_not_gram_polynomial`: hypothesis-sharpness witness on $2 \times 2$ real matrices invariant under $SO(2, \mathbb{R})$ but not $O(2, \mathbb{R})$.

**Sources**: [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Lehrer & Zhang 2016](https://doi.org/10.1007/s00220-016-2731-7), *The First Fundamental Theorem of Invariant Theory for the Orthosymplectic Supergroup*


### Trace-Form Generation of `O(m, ℝ)`-Invariant Alternating Forms on Symmetric Matrices

`PaperLib.RepresentationTheory.InvariantTheory.OrthogonalTrace.SymmetricForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/OrthogonalTrace/SymmetricForms.lean) · 7 public theorems · 7 definitions · 1,471 lines

This module proves that $O(m, \mathbb{R})$-invariant continuous alternating forms on `selfAdjoint.submodule ℝ (Matrix (Fin m) (Fin m) ℝ)` are generated under wedge products in `AltAlgebra` by the odd trace forms `((Matrix.symIdForm m) ^ (4 * j + 1)).trace` with $2 j + 1 \le m$, characterizes the $I_m$-horizontal invariant subalgebra ($1 \le j$), and proves $1$-dimensional proportionality in top horizontal degree $(n - 1)(2 n + 1)$ when $m = 2 n$.

**Main declarations**

- `Matrix.of_mem_adjoin_symTraceForm_iff_orthogonalGroup_invariant`, `Matrix.of_mem_adjoin_symTraceForm_of_orthogonalGroup_invariant`: trace-form generation of $O(m, \mathbb{R})$-invariant alternating forms on `m × m` real symmetric matrices.
- `Matrix.of_mem_adjoin_symTraceForm_horizontal_iff`, `Matrix.of_mem_adjoin_symTraceForm_horizontal_of_orthogonalGroup_invariant`: characterization of $I_m$-horizontal $O(m, \mathbb{R})$-invariant alternating forms via generators with $1 \le j$.
- `Matrix.sum_four_mul_add_one_Ico`, `Matrix.exists_smul_prod_symTraceForm_top_degree`: $1$-dimensionality in top horizontal degree $(n - 1)(2 n + 1)$ for $m = 2 n$ ($1 \le n$).
- `Matrix.of_symTraceForm_fin_two_one_not_mem_horizontal_adjoin`: hypothesis-sharpness witness on $2 \times 2$ real symmetric matrices showing that horizontality cannot be dropped.

**Sources**: [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Kostant 1958](https://doi.org/10.1512/iumj.1958.7.57019), *A Theorem of Frobenius, a Theorem of Amitsur-Levitski and Cohomology Theory**; [Procesi 1976](https://doi.org/10.1016/0001-8708(76)90027-x), *The invariant theory of n × n matrices*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*


### Canonical Trace Alternating Forms and Vanishing Identities on Real Symmetric Matrices

`PaperLib.RepresentationTheory.InvariantTheory.OrthogonalTrace.TraceForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/OrthogonalTrace/TraceForms.lean) · 27 public theorems · 6 definitions · 548 lines

This module develops the grading parity involution and interior product on `AltAlgebra`, constructs the canonical matrix-valued $1$-form `Matrix.symIdForm` and trace $r$-forms `Matrix.symTraceForm` on `selfAdjoint.submodule ℝ (Matrix (Fin m) (Fin m) ℝ)`, and proves their Amitsur--Levitzki, cyclic-shift, transposition, and identity-contraction identities.

**Main declarations**

- `AltAlgebra.paritySign`, `AltAlgebra.interiorProd`, `AltAlgebra.interiorProd_mul`: the grading parity involution and degree-`(-1)` interior product (graded antiderivation) on `AltAlgebra E`.
- `Matrix.symOne`, `Matrix.symCoordForm`, `Matrix.symIdForm`, `Matrix.symTraceForm`: canonical coordinate `1`-forms and trace `r`-forms on `selfAdjoint.submodule ℝ (Matrix (Fin m) (Fin m) ℝ)`.
- `Matrix.symIdForm_pow_two_mul`, `Matrix.symTraceForm_two_mul`, `Matrix.symTraceForm_four_mul_add_three`, `Matrix.symTraceForm_four_mul_add_one_of_lt`: Amitsur--Levitzki matrix nilpotence `(symIdForm m) ^ (2 * m) = 0` and vanishing of `symTraceForm m r` for $r = 2 k$ ($k \ge 1$), $r = 4 k + 3$, and $r = 4 k + 1$ with $m < 2 k + 1$.
- `Matrix.interiorProd_symOne_of_symTraceForm_one`, `Matrix.interiorProd_symOne_of_symTraceForm_four_mul_add_one`: contraction of `symTraceForm m r` with the identity matrix `symOne m`.
- `Matrix.symTraceForm_fin_two_one_ne_zero_and_five_eq_zero`: concrete positive and Amitsur--Levitzki sharpness witness on $2 \times 2$ real symmetric matrices.

**Sources**: [Amitsur & Levitzki 1950](https://doi.org/10.1090/s0002-9939-1950-0036751-9), *Minimal Identities for Algebras*; [Kostant 1958](https://doi.org/10.1512/iumj.1958.7.57019), *A Theorem of Frobenius, a Theorem of Amitsur-Levitski and Cohomology Theory**; [Procesi 1976](https://doi.org/10.1016/0001-8708(76)90027-x), *The invariant theory of n × n matrices*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*


### First Fundamental Theorem and Multilinear Invariants for `SO(m, ℝ)`

`PaperLib.RepresentationTheory.InvariantTheory.SpecialOrthogonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/SpecialOrthogonal.lean) · 21 public theorems · 9 definitions · 1,361 lines

This module proves Weyl's First Fundamental Theorem of Invariant Theory for the real special orthogonal group $SO(m, \mathbb{R})$ acting by left multiplication on rectangular $m \times d$ real matrices, establishes the Gram-minor decomposition of skew-orthogonal polynomials, classifies all $SO(m, \mathbb{R})$-invariant multilinear forms on $\mathbb{R}^m$ in terms of complete inner product pairings and determinantal-pairing functionals, deduces automatic promotion from $SO(m, \mathbb{R})$ invariance to $O(m, \mathbb{R})$ invariance when $d < m$ or when $m$ and $d$ have opposite parity, and provides an explicit $3$-dimensional determinantal sharpness witness.

**Main declarations**

- `Matrix.minorPoly`, `Matrix.specialOrthogonalSubalgebra`, `Matrix.mem_span_gramSubalgebra_mul_minorPoly_iff`, `Matrix.mem_specialOrthogonalSubalgebra_iff_specialOrthogonalGroup_invariant`, `Matrix.exists_mvPolynomial_gram_minor_iff`: generic $m \times m$ minors, skew-orthogonal decomposition, and the First Fundamental Theorem for $SO(m, \mathbb{R})$.
- `Matrix.detPairingMultilinear`, `Matrix.evenPairingSet`, `Matrix.detPairingSet`, `Matrix.multilinearMap_mem_span_evenPairingSet_union_detPairingSet_iff`, `Matrix.multilinearMap_orthogonalGroup_invariant_of_specialOrthogonalGroup_invariant`: classification of $SO(m, \mathbb{R})$-invariant multilinear forms on `Fin m → ℝ` and parity/degree promotion to $O(m, \mathbb{R})$ invariance.
- `Matrix.exists_specialOrthogonal_multilinear_not_orthogonal_invariant`: explicit $3$-multilinear determinantal witness on $\mathbb{R}^3$ invariant under $SO(3, \mathbb{R})$ but not $O(3, \mathbb{R})$.

**Sources**: [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Lehrer & Zhang 2016](https://doi.org/10.1007/s00220-016-2731-7), *The First Fundamental Theorem of Invariant Theory for the Orthosymplectic Supergroup*


### First Fundamental Theorem of Invariant Theory for `Sp(2m, ℝ)`

`PaperLib.RepresentationTheory.InvariantTheory.Symplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/Symplectic.lean) · 11 public theorems · 10 definitions · 1,424 lines

This module proves Weyl's First Fundamental Theorem of Invariant Theory for the real symplectic group $\mathrm{Sp}(2m, \mathbb{R})$ acting by left multiplication on rectangular $2m \times d$ real matrices, in algebraic form, full Gram-entry functional form, and strict upper-triangular functional form, under standard Lean axioms. It also establishes a two-dimensional sharpness witness showing that the Euclidean inner product of matrix columns is not invariant under $\mathrm{Sp}(2, \mathbb{R})$ and cannot be written as a polynomial in the symplectic Gram matrix.

**Main declarations**

- `Matrix.symplecticGramPoly`, `Matrix.symplecticGramSubalgebra`, `Matrix.symplecticGramPoly_swap`, `Matrix.symplecticGramPoly_self`, `Matrix.symplecticGramSubalgebra_eq_adjoin_lt`: generic symplectic Gram polynomials, their skew-symmetry, and strict upper-triangular generation of the symplectic invariant subalgebra.
- `Matrix.mem_symplecticGramSubalgebra_iff_symplecticGroup_invariant`, `Matrix.exists_mvPolynomial_symplecticGram_iff`, `Matrix.exists_mvPolynomial_symplecticGram_lt_iff`: algebraic, functional, and strict upper-triangular forms of the First Fundamental Theorem for $\mathrm{Sp}(2m, \mathbb{R})$.
- `Matrix.exists_euclidean_gram_not_symplecticGroup_invariant`: explicit sharpness witness showing that the Euclidean column inner product on $2 \times 2$ matrices is not $\mathrm{Sp}(2, \mathbb{R})$-invariant.

**Sources**: [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Deligne, Lehrer & Zhang 2017](https://doi.org/10.1016/j.aim.2017.06.009), *The first fundamental theorem of invariant theory for the orthosymplectic super group*


### First Fundamental Theorem of Invariant Theory for `Sp(2m, ℂ)`

`PaperLib.RepresentationTheory.InvariantTheory.SymplecticFirstFundamental` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/SymplecticFirstFundamental.lean) · 6 public theorems · 17 definitions · 1,004 lines

This module proves Weyl's First Fundamental Theorem of Invariant Theory for the complex symplectic group $\mathrm{Sp}(2m, \mathbb{C})$ acting by left multiplication on rectangular $2m \times d$ complex matrices. The unitary trick for $\mathrm{U}(2m) \cap \mathrm{Sp}(2m, \mathbb{C})$ and the complete-pairing characterization of symplectic-invariant multilinear forms are developed in `PaperLib.RepresentationTheory.InvariantTheory.SymplecticMultilinear`.

**Main declarations**

- `Matrix.sympGramPoly`, `Matrix.sympGramSubalgebra`: generic symplectic Gram polynomials and the $\mathbb{C}$-subalgebra they generate.
- `Matrix.mem_sympGramSubalgebra_iff_symplecticGroup_invariant`, `Matrix.exists_mvPolynomial_sympGram_iff`: algebraic and functional forms of the First Fundamental Theorem for $\mathrm{Sp}(2m, \mathbb{C})$.

**Sources**: [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Deligne, Lehrer & Zhang 2017](https://doi.org/10.1016/j.aim.2017.06.009), *The first fundamental theorem of invariant theory for the orthosymplectic super group*


### Symplectic Unitary Trick and Complete-Pairing Multilinear Invariants

`PaperLib.RepresentationTheory.InvariantTheory.SymplecticMultilinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/SymplecticMultilinear.lean) · 14 public theorems · 15 definitions · 1,014 lines

This module proves Weyl's unitary trick equating polynomial invariance under the compact symplectic group $\mathrm{U}(2m) \cap \mathrm{Sp}(2m, \mathbb{C})$ with invariance under $\mathrm{Sp}(2m, \mathbb{C})$, deduces the compact-group forms of the symplectic First Fundamental Theorem, proves the complete-pairing characterization of symplectic-invariant multilinear forms on $\mathbb{C}^{2m}$ (over both all permutations and canonical pairings), and establishes explicit low-rank identities and a maximal-torus sharpness witness.

**Main declarations**

- `Matrix.unitarySymplectic_invariant_iff_symplecticGroup_invariant`: Weyl's unitary trick equating polynomial invariance under $\mathrm{U}(2m) \cap \mathrm{Sp}(2m, \mathbb{C})$ and $\mathrm{Sp}(2m, \mathbb{C})$.
- `Matrix.mem_sympGramSubalgebra_iff_unitarySymplectic_invariant`, `Matrix.exists_mvPolynomial_sympGram_iff_unitarySymplectic`: compact-symplectic forms of the First Fundamental Theorem.
- `Matrix.sympPairingMultilinear`, `Matrix.multilinearMap_eq_zero_of_odd_of_symplecticGroup_invariant`, `Matrix.multilinearMap_eq_zero_of_odd_of_unitarySymplectic_invariant`, `Matrix.multilinearMap_mem_span_sympPairingMultilinear_iff`, `Matrix.multilinearMap_mem_span_sympPairingMultilinear_iff_unitarySymplectic`, `Matrix.span_range_sympPairingMultilinear_canonicalPairing_eq`: complete-pairing characterization of symplectic-invariant multilinear forms.
- `Matrix.eval_sympGramPoly_one_two_eq_det`, `Matrix.sympGramSubalgebra_one_right`, `Matrix.exists_torus_invariant_not_sympGram_polynomial`: determinant specialization, single-column triviality, and maximal-torus sharpness witness.

**Sources**: [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Deligne, Lehrer & Zhang 2017](https://doi.org/10.1016/j.aim.2017.06.009), *The first fundamental theorem of invariant theory for the orthosymplectic super group*


### Symplectic Multilinear Pairings and Mixed Contragredient–Cogredient Invariants

`PaperLib.RepresentationTheory.InvariantTheory.SymplecticPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/SymplecticPairing.lean) · 26 public theorems · 15 definitions · 1,215 lines

This module classifies multilinear forms and mixed contragredient–cogredient polynomial and multilinear invariants for the real symplectic group $\mathrm{Sp}(2m, \mathbb{R})$ under standard Lean axioms.

**Main declarations**

- `Matrix.symplecticPairingMultilinear`, `Matrix.evenSymplecticPairingSet`, `Matrix.multilinearMap_eq_zero_of_odd_of_symplecticGroup_invariant`, `Matrix.multilinearMap_mem_span_symplecticPairingMultilinear_iff`, `Matrix.multilinearMap_mem_span_evenSymplecticPairingSet_iff`: complete symplectic pairing multilinear forms, odd-degree vanishing, and classification of pure cogredient $\mathrm{Sp}(2m, \mathbb{R})$-invariant multilinear forms.
- `Matrix.J_mulVec_symplecticGroup_inv_transpose_mulVec`, `Matrix.symplecticGroup_inv_transpose_mulVec`, `Matrix.exists_mvPolynomial_mixedSymplectic_lt_iff`: symplectic contragredient–cogredient intertwining and the mixed contragredient–cogredient First Fundamental Theorem.
- `Matrix.mixedSymplecticBracket`, `Matrix.mixedSymplecticPairingMultilinear`, `Matrix.mixedSymplecticPairingSet`, `Matrix.multilinearMap_eq_zero_of_odd_of_mixedSymplectic_invariant`, `Matrix.multilinearMap_mem_span_mixedSymplecticPairingSet_iff`: mixed symplectic bracket, complete mixed pairing multilinear forms, odd-degree vanishing, and the mixed multilinear pairing theorem for $\mathrm{Sp}(2m, \mathbb{R})$.
- `Matrix.exists_mixedSymplectic_not_cogredient_invariant`: sharpness witness showing that the Euclidean pairing on $\mathbb{R}^2 \times \mathbb{R}^2$ is mixed $\mathrm{Sp}(2, \mathbb{R})$ invariant but not invariant under the pure cogredient action.

**Sources**: [Weyl 1946](https://openalex.org/W6942626529), *The Classical groups: their Invariants and Representations*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*; [Deligne, Lehrer & Zhang 2017](https://doi.org/10.1016/j.aim.2017.06.009), *The first fundamental theorem of invariant theory for the orthosymplectic super group*


### Fundamental `SL_{k^2}^3`-Invariants of Order-3 Tensors

`PaperLib.RepresentationTheory.InvariantTheory.TensorCubeInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/InvariantTheory/TensorCubeInvariant.lean) · 25 public theorems · 32 definitions · 1,473 lines

This module develops the natural action of `SL_n(R) × SL_n(R) × SL_n(R)` on order-3 tensors `(Fin 3 → Fin n) → R` over an arbitrary commutative ring `R`, the corresponding notion of pointwise `SL_n(R)^3`-invariant multivariate polynomials (which agrees with formal polynomial invariance over infinite domains, or universally when checked after base change to every commutative ring `R`), and a self-contained elementary proof under standard Lean axioms of the existence of a nonzero homogeneous `SL_{k^2}(K)^3`-invariant polynomial of degree `k^3` over every field `K` of characteristic `0` (in fact arising from an integral polynomial over `ℤ` that is universally `SL_{k^2}(R)^3`-invariant over every commutative ring `R`).

**Main declarations**

- `RepresentationTheory.slCubeAction`, `RepresentationTheory.slCubeAction_def`, `RepresentationTheory.slCubeAction_apply`, `RepresentationTheory.slCubeAction_one`, `RepresentationTheory.slCubeAction_mul`, `RepresentationTheory.slCubeAction_zero`, `RepresentationTheory.slCubeAction_add`, `RepresentationTheory.slCubeAction_smul`, `RepresentationTheory.slCubeAction_diag`: left action of `SL_n(R)^3` on order-3 tensors `(Fin 3 → Fin n) → R`.
- `RepresentationTheory.IsSLCubeInvariant`, `RepresentationTheory.isSLCubeInvariant_def`, `RepresentationTheory.isSLCubeInvariant_iff`: invariance predicate for polynomials in `MvPolynomial (Fin 3 → Fin n) R` together with ring-closure lemmas.
- `RepresentationTheory.sum_conj_anti_symm_anti_eq`: elementary symmetric-group transpose identity relating conjugacy sums of `anti H * symm R * anti H` and `anti R * symm H * anti R`.
- `RepresentationTheory.exists_nonzero_slCube_invariant_int`: existence of a nonzero homogeneous polynomial of degree `k^3` in `MvPolynomial (Fin 3 → Fin (k ^ 2)) ℤ` whose base change to any commutative ring `R` is `SL_{k^2}(R)^3`-invariant.
- `RepresentationTheory.exists_nonzero_slCube_invariant`: existence of a nonzero homogeneous `SL_{k^2}(K)^3`-invariant polynomial of degree `k^3` over any field `K` of characteristic `0`.
- `RepresentationTheory.isSLCubeInvariant_X_zero`, `RepresentationTheory.exists_nonzero_slCube_invariant_one`, `RepresentationTheory.exists_nonzero_slCube_invariant_two_rat`: concrete witnesses for `k = 1` and `k = 2`.

**Sources**: [Bürgisser & Ikenmeyer 2017](https://doi.org/10.1016/j.jalgebra.2016.12.035), *Fundamental invariants of orbit closures*; [Goodman & Wallach 2009](https://doi.org/10.1007/978-0-387-79852-3), *Symmetry, Representations, and Invariants*; [Procesi 2006](https://doi.org/10.1007/978-0-387-28929-8), *Lie Groups: An Approach through Invariants and Representations*


