# Action

Area `PaperLib.RepresentationTheory.Action` of DeepMind's PaperLib: 12 modules, 457 public theorems, 134 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BurnsideTableOfMarks/BurnsideGhostMackey` | 42 | Burnside Ring Table of Marks, Mackey Product Formula, and Ghost Cokernel |
| `Closed` | 38 | Closed Monoidal Structure, Equivariant Internal Homs, and Group Sharpness |
| `FellWeakContainmentDual/CompactAbelianDual` | 24 | Integrated $L^1$-Representations, Compact Discreteness, and the Abelian Unitary Dual |
| `FellWeakContainmentDual/FellUnitaryDual` | 53 | The Unitary Dual and Fell Topology of a Topological Group |
| `FellWeakContainmentDual/MatrixCoeffContainment` | 37 | Matrix-Coefficient Characterization, Infinite Amplification, and Functoriality |
| `FellWeakContainmentDual/WeakContainmentOps` | 28 | Weak Containment Operations: Direct Sums, Tensor Products, and Cyclic Reduction |
| `FreeCofree` | 78 | Free and Cofree Monoid Actions, Copower–Power Realizations, and Concrete Yoneda Corepresentability |
| `GreenVertexBrauerInduct/GreenCorrespondenceArtin` | 37 | Green Vertices, Sources, Green Correspondence, and Rational Artin Induction |
| `Induction` | 43 | Induction and Coinduction Along Monoid Homomorphisms |
| `KrammerBurauEquivariance` | 6 | Braid-Group Equivariance and Divided-Power Symmetric Square Equivalence |
| `KrammerGarside` | 11 | Trace, Determinant, and Garside Twists of the Lawrence–Krammer–Bigelow Representation |
| `Trivial` | 60 | Trivial Categorical Actions, Invariants, and Coinvariants |

### Burnside Ring Table of Marks, Mackey Product Formula, and Ghost Cokernel

`PaperLib.RepresentationTheory.Action.BurnsideTableOfMarks.BurnsideGhostMackey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/BurnsideTableOfMarks/BurnsideGhostMackey.lean) · 42 public theorems · 11 definitions · 1,002 lines

This module develops the structural theory of the Burnside ring `BurnsideRing G` of a finite group `G` built on the canonical `_root_.BurnsideRing` and `OrbitType` carriers, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Mackey's double-coset product decomposition**: for subgroups `H, K ≤ G` and any section `r` of double-coset representatives `H \ G / K`, the diagonal `G`-set `(G ⧸ H) × (G ⧸ K)` decomposes equivariantly into the disjoint union of transitive `G`-sets `G ⧸ (H ⊓ MulAut.conj (r D) • K)`, yielding the Burnside ring product formula.
2. **Table-of-marks (ghost) homomorphism**: the injective ring homomorphism into the ghost ring `OrbitType G → ℤ`, upper-triangular with respect to the subconjugacy partial order with diagonal entries `oH.weylCard = [N_G(H) : H]`.
3. **Rational algebra isomorphism**: after base change to `ℚ`, the ghost map induces a `ℚ`-algebra isomorphism `ℚ ⊗[ℤ] BurnsideRing G ≃ₐ[ℚ] (OrbitType G → ℚ)`.
4. **Exact finite cokernel order**: the cokernel `(OrbitType G → ℤ) ⧸ (burnsideGhostHom G).toAddMonoidHom.range` is finite of exact cardinality `∏_{[H]} [N_G(H) : H]`, specialized to `2` on `Multiplicative (ZMod 2)`.

**Main definitions**

- `PaperLib.RepresentationTheory.Action.BurnsideRing`, `PaperLib.RepresentationTheory.Action.burnsideBasis`, `PaperLib.RepresentationTheory.Action.burnsideOfMulAction`: Burnside ring of a group, orbit-type basis `[G/H]`, and class `[X]` of a finite `G`-set.
- `PaperLib.RepresentationTheory.Action.mackeyCosetProdEquiv`: Mackey's explicit `G`-equivariant double-coset bijection `(G ⧸ H) × (G ⧸ K) ≃ Σ D, G ⧸ (H ⊓ r(D) K r(D)⁻¹)`.
- `PaperLib.RepresentationTheory.Action.burnsideGhostHom`: Burnside's table-of-marks (ghost) ring homomorphism `BurnsideRing G →+* (OrbitType G → ℤ)`.
- `PaperLib.RepresentationTheory.Action.burnsideGhostRatAlgHom`, `PaperLib.RepresentationTheory.Action.burnsideGhostRatAlgEquiv`: rational scalar-extension algebra isomorphism `ℚ ⊗[ℤ] BurnsideRing G ≃ₐ[ℚ] (OrbitType G → ℚ)`.
- `PaperLib.RepresentationTheory.Action.burnsideGhostCokernelEquiv`: explicit bijection between `∀ o : OrbitType G, Fin o.weylCard` and the ghost cokernel.

**Main results**

- `PaperLib.RepresentationTheory.Action.burnsideOfMulAction_eq_sum_orbitCount_smul_basis`: orbit-type basis decomposition `[X] = ∑ o, n_o(X) • [G/H_o]` for any `G`-set `X`.
- `PaperLib.RepresentationTheory.Action.burnsideBasis_mul_eq_sum_doubleCoset`: Mackey product formula `[G/H] * [G/K] = ∑ D, [G / (H ⊓ r(D) K r(D)⁻¹)]` in `BurnsideRing G`.
- `PaperLib.RepresentationTheory.Action.burnsideGhostHom_basis_eq_zero_of_not_le`, `PaperLib.RepresentationTheory.Action.burnsideGhostHom_basis_self`, `PaperLib.RepresentationTheory.Action.weylCard_eq_index_normalizer`, `PaperLib.RepresentationTheory.Action.burnsideGhostHom_injective`: upper-triangularity, Weyl diagonal formula `[N_G(H) : H]`, and injectivity of the ghost homomorphism.
- `PaperLib.RepresentationTheory.Action.burnsideGhostRatAlgHom_bijective`: bijectivity of the rational ghost homomorphism.
- `PaperLib.RepresentationTheory.Action.finite_burnsideGhostCokernel`, `PaperLib.RepresentationTheory.Action.natCard_burnsideGhostCokernel_eq_prod_weylCard`, `PaperLib.RepresentationTheory.Action.natCard_burnsideGhostCokernel_eq_prod_normalizer_index`, `PaperLib.RepresentationTheory.Action.natCard_burnsideGhostCokernel_zmod2`: finiteness and exact cardinality `∏_{[H]} [N_G(H) : H]` of the ghost cokernel, and order `2` for `ZMod 2`.

**Sources**: [Dieck 1987](https://doi.org/10.1515/9783110858372), *Transformation Groups*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*


### Closed Monoidal Structure, Equivariant Internal Homs, and Group Sharpness

`PaperLib.RepresentationTheory.Action.Closed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/Closed.lean) · 38 public theorems · 10 definitions · 716 lines

For a monoidal category `V` and a *group* `G`, conjugation by `G` equips the underlying internal hom `A.V ⟶[V] B.V` with a covariant left `G`-action whenever `A.V` is right-closed in `V`: `g ↦ (MonoidalClosed.pre (A.ρ g⁻¹).asHom).app B.V ≫ (ihom A.V).map (B.ρ g).asHom`.

**Main definitions**

- `PaperLib.Action.ihomObj`, `PaperLib.Action.ihomFunctor`, `PaperLib.Action.ihomEvNatTrans`, `PaperLib.Action.ihomCoevNatTrans`, `PaperLib.Action.instClosed`, `PaperLib.Action.instMonoidalClosed`: conjugation `G`-action on `A.V ⟶[V] B.V`, internal-hom endofunctor, equivariant evaluation and coevaluation, right-closed instance `Closed A` for `[Closed A.V]`, and global `MonoidalClosed (Action V G)` for `[MonoidalClosed V]`.
- `PaperLib.Action.trivialIhomIso`, `PaperLib.Action.instMonoidalClosedFunctorForget`, `PaperLib.Action.instMonoidalClosedFunctorRes`, `PaperLib.Action.instMonoidalClosedFunctorTrivialFunctor`: canonical trivial-action internal-hom isomorphism and Cartesian closed functor instances for `Action.forget`, `Action.res`, and `PaperLib.Action.trivialFunctor`.
- `PaperLib.Action.tensorTrivialHomEquiv`, `PaperLib.Action.homEquivTensorUnitToIhom`, `PaperLib.Action.tensorTrivialHomEquivInvariants`, `PaperLib.Action.homEquivUnitToInvariantsIhom`: identifications of equivariant hom-sets with morphisms from trivial/unit objects and with categorical invariants of `[A, B]_G`.
- `PaperLib.Action.leftRegularProdWithZeroUnitHomEquivBool`: canonical bijection between `(Action.leftRegular (WithZero Unit) ⊗ Action.leftRegular (WithZero Unit) ⟶ Action.trivial (WithZero Unit) Bool)` and `Bool`.

**Main results**

- `PaperLib.Action.ihom_obj_V`, `PaperLib.Action.ihom_obj_ρ_asHom`, `PaperLib.Action.ihom_ev_app_hom`, `PaperLib.Action.ihom_coev_app_hom`, `PaperLib.Action.ihom_map_hom`, `PaperLib.Action.curry_hom`, `PaperLib.Action.uncurry_hom`, `PaperLib.Action.pre_app_hom`, `PaperLib.Action.instIsTrivialIhom`: `@[simp]` projection lemmas for the closed monoidal structure on `Action V G` and closure of trivial actions under internal homs.
- `PaperLib.Action.forget_ihomComparison_app`, `PaperLib.Action.instIsIsoForgetIhomComparison`, `PaperLib.Action.res_ihomComparison_app_hom`, `PaperLib.Action.instIsIsoResIhomComparison`, `PaperLib.Action.trivialFunctor_ihomComparison_app_hom`, `PaperLib.Action.instIsIsoTrivialFunctorIhomComparison`, `PaperLib.Action.expComparison_eq_ihomComparison`: invertibility of internal-hom comparisons for `Action.forget`, `Action.res`, and `PaperLib.Action.trivialFunctor`, and coincidence of Cartesian and monoidal internal-hom comparisons.
- `PaperLib.Action.natCard_ihom_leftRegular_withZeroUnit_bool`, `PaperLib.Action.natCard_fun_leftRegular_withZeroUnit_bool`, `PaperLib.Action.isEmpty_equiv_ihom_leftRegular_withZeroUnit_bool`, `PaperLib.Action.not_monoidalClosedFunctor_forget_withZeroUnit`: sharp non-group obstruction on `WithZero Unit` proving `|(M_reg ⟹ B).V| = 2 ≠ 4 = |M_reg.V → B.V|` for every `Closed (Action.leftRegular (WithZero Unit))` structure.

**Literature-linked results**

- *theorem, exact match* — Equivariant internal hom by conjugation and closed monoidal category/functor instances for categorical group actions. (7 declarations; Mac Lane 1998; Kelly 1982; Borceux 1994)
- *theorem, exact match* — Underlying object, currying, and comparison-morphism compatibility for equivariant internal homs. (3 declarations; Mac Lane 1998; Kelly 1982)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*


### Integrated $L^1$-Representations, Compact Discreteness, and the Abelian Unitary Dual

`PaperLib.RepresentationTheory.Action.FellWeakContainmentDual.CompactAbelianDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/FellWeakContainmentDual/CompactAbelianDual.lean) · 24 public theorems · 5 definitions · 1,371 lines

This module connects the Fell topology on the unitary dual $\widehat{G}$ with integrated $L^1$-representations, Schur orthogonality on compact groups, and Pontryagin duality for abelian topological groups.

**Main definitions**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.integratedRep`: the integrated $L^1$-representation operator $\pi(f) \in \mathcal{B}(H)$ of a strongly continuous unitary representation $\pi$ for $f \in L^1(G, \mu)$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.repCStarSeminorm`: the $C^*$-seminorm $\|f\|_\pi := \|\pi(f)\|$ on $L^1(G, \mu)$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.charRep`: one-dimensional unitary representation $\rho_\chi$ attached to $\chi \in \mathrm{PontryaginDual}(G)$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.pontryaginToUnitaryDual`: canonical map sending a continuous character to its unitary equivalence class in $\widehat{G}$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.abelianDualPontryaginHomeomorph`: canonical homeomorphism $\widehat{A} \simeq_t \mathrm{PontryaginDual}(A)$ for an abelian topological group.

**Main results**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.norm_integratedRep_le`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.inner_integratedRep_apply`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.IsUnitarilyEquivRep.repCStarSeminorm_eq`: contraction bound, matrix-element formula, and unitary-equivalence invariance for integrated representations and $C^*$-seminorms.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.repCStarSeminorm_le_of_weaklyContained`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.repCStarSeminorm_le_sSup_of_weaklyContainedSet`: monotonicity of $C^*$-seminorms under weak containment and hull-kernel domination.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.discreteTopology_unitaryDual_of_compactSpace` and `integral_diagMatrixCoeff_mul_conj_eq_zero_of_not_equiv` (in the same namespace): Schur orthogonality of diagonal matrix coefficients and discreteness of $\widehat{G}$ for compact Hausdorff groups.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.pontryaginToUnitaryDual_injective`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.pontryaginToUnitaryDual_surjective`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellTopology_abelianDual_pontryaginHomeomorph`: bijectivity of the character representation map and the Fell--Pontryagin homeomorphism for abelian topological groups.

**Literature-linked results**

- *theorem, exact match* — Hull-kernel monotonicity of representation C*-seminorms under Fell weak containment. (2 declarations; Fell 1960)
- *theorem, exact match* — Schur L²-orthogonality of diagonal matrix coefficients, discreteness of the Fell topology on compact Hausdorff groups, and homeomorphism of the abelian unitary dual with the Pontryagin dual. (3 declarations; Bekka, de la Harpe & Valette 2008)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Fell 1960](https://doi.org/10.2307/1993431), *The Dual Spaces of C*-Algebras*; [Folland 2015](https://doi.org/10.1201/b19172), *A Course in Abstract Harmonic Analysis*


### The Unitary Dual and Fell Topology of a Topological Group

`PaperLib.RepresentationTheory.Action.FellWeakContainmentDual.FellUnitaryDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/FellWeakContainmentDual/FellUnitaryDual.lean) · 53 public theorems · 16 definitions · 1,279 lines

This module constructs the unitary dual `UnitaryDual G` of a topological group $G$ as the quotient of pure normalized continuous positive-definite states by unitary equivalence of their GNS representations, equips it with the compact-open Fell topology `fellTopology G`, proves that the Fell basic sets form a topological basis, establishes the exact Fell closure characterization via weak containment on locally compact Hausdorff groups, and constructs the $T_0$ weak-equivalence quotient `WeakEquivDual G`.

**Main definitions**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.PurePosDefState`: pure normalized continuous positive-definite states on a topological group $G$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual.mkRep`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual.trivial`: the unitary dual $\widehat{G}$, class constructor for irreducible strongly continuous unitary representations, and the trivial representation class.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContainedSet`: weak containment of a continuous representation in a subset $S \subseteq \widehat{G}$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellBasicSet`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellBasisSets`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellTopology`: Fell compact-open basic sets and the Fell topology on $\widehat{G}$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyEquiv`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeakEquivDual`: weak equivalence of representations and the $T_0$ weak-equivalence quotient $\widehat{G}/{\sim}$.

**Main results**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual.isIrreducible`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual.isStronglyContinuous`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual.mkRep_eq_iff`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.UnitaryDual.mkRep_rep`: parametrization of $\widehat{G}$ by unitary equivalence classes of irreducible strongly continuous unitary representations.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContainedSet_iff_hilbertSum`: identification of weak containment in $S \subseteq \widehat{G}$ with weak containment in the Hilbert direct sum $\bigoplus_{x \in S} x.\mathrm{rep}$.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellTopology_compactOpenBasis_isTopological`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.mem_nhds_fellTopology_iff`: topological basis and neighborhood characterization of the Fell topology.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.fellTopology_closure_iff_weaklyContainedSet`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContainedSet_iff_single_of_irreducible`: Fell closure characterization via weak containment and single-vector reduction on locally compact Hausdorff groups.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.inseparable_fellTopology_iff_weaklyEquiv`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.t0Space_weakEquivDual`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.nonempty_unitaryDual`: topological inseparability criterion, $T_0$-separation of `WeakEquivDual G`, and nonemptiness of `UnitaryDual G`.

**Literature-linked results**

- *theorem, exact match* — Topological basis property of compact-open matrix-coefficient neighborhoods, closure characterization of the Fell topology via weak containment, and T₀ separation of the weak-equivalence quotient. (4 declarations; Fell 1962)

**Sources**: [Fell 1960](https://doi.org/10.2307/1993431), *The Dual Spaces of C*-Algebras*; [Fell 1962](https://doi.org/10.4153/cjm-1962-016-6), *Weak Containment and Induced Representations of Groups*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Matrix-Coefficient Characterization, Infinite Amplification, and Functoriality

`PaperLib.RepresentationTheory.Action.FellWeakContainmentDual.MatrixCoeffContainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/FellWeakContainmentDual/MatrixCoeffContainment.lean) · 37 public theorems · 3 definitions · 1,087 lines

This module develops functorial closure properties and matrix-coefficient characterizations of Zimmer--Fell weak containment `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained`: restriction along continuous group homomorphisms, invariant subrepresentations, external Hilbert tensor products `PaperLib.RepresentationTheory.FellUnitaryDualTop.outerTensorRep`, finite-dimensional conjugate representations `PaperLib.RepresentationTheory.FellUnitaryDualTop.conjRep`, convex-combination approximation by unit vectors, and single-vector reduction via countable infinite amplification `PaperLib.RepresentationTheory.FellUnitaryDualTop.infAmplification`.

**Main definitions**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.outerTensorRep`: external Hilbert tensor product representation `π₁ boxtimes π₂` of `G₁ × G₂` on `HilbertTensor ℂ H₁ H₂` (implemented via `ContRepresentation.externalHilbertTensor`).
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.conjRep`: conjugate (contragredient) representation attached to a finite orthonormal basis.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.infAmplification`: countable infinite amplification `∞ · σ` acting on `lp (fun _ : ℕ ↦ H) 2`.

**Main results**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.outerTensorRep_eq_externalHilbertTensor`: identification of `outerTensorRep` with `ContRepresentation.externalHilbertTensor`.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_restrict`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_subrepresentation`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_outerTensorRep`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_conjugate`: functoriality of weak containment under restriction, subrepresentations, external tensor products, and basis conjugation.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_preorder_directSum_tensor`: bundled preorder and closure properties of weak containment.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_iff_convexCombo`: characterization of weak containment via compact-uniform approximation by convex combinations of normalized diagonal matrix coefficients.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_infAmplification_iff`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_iff_single_infAmplification`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_cyclic_compactUniform_iff`: infinite-amplification reduction and cyclic compact-uniform equivalence.

**Literature-linked results**

- *theorem, close match* — Functoriality of weak containment under restriction, subrepresentations, external tensor products, and conjugation, together with convex-combination and infinite-amplification characterizations. (6 declarations; Fell 1963)

**Sources**: [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*; [Fell 1963](https://doi.org/10.2140/pjm.1963.13.503), *Weak containment and Kronecker products of group representations*; [Zimmer 1984](https://doi.org/10.1007/978-1-4684-9488-4), *Ergodic Theory and Semisimple Groups*


### Weak Containment Operations: Direct Sums, Tensor Products, and Cyclic Reduction

`PaperLib.RepresentationTheory.Action.FellWeakContainmentDual.WeakContainmentOps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/FellWeakContainmentDual/WeakContainmentOps.lean) · 28 public theorems · 2 definitions · 819 lines

This module develops inner Hilbert tensor products of continuous representations, strong continuity of Hilbert direct sums and tensor products, Zimmer--Fell weak containment `WeaklyContained`, its equivalence with Gram-matrix weak containment `ContRepresentation.WeaklyContained`, and simultaneous finite-block matrix-coefficient approximation on cyclic subspaces and arbitrary Hilbert spaces.

**Main definitions**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.tensorRep`: inner Hilbert tensor product representation `π₁ ⊗ π₂` acting on `HilbertTensor ℂ H₁ H₂` (implemented via `ContRepresentation.hilbertTensor`).
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained`: Zimmer--Fell weak containment `π ≺ σ` via compact-uniform approximation of diagonal matrix coefficients by finite sums of diagonal matrix coefficients of `σ`.

**Main results**

- `PaperLib.RepresentationTheory.FellUnitaryDualTop.tensorRep_eq_hilbertTensor`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.isUnitary_tensorRep`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.isStronglyContinuousRep_tensorRep`: identification with `ContRepresentation.hilbertTensor`, unitarity, and strong continuity of inner Hilbert tensor product representations.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.diagMatrixCoeff_hilbertSum_single`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.exists_finset_hilbertSum_diag_sub_lt`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.isStronglyContinuousRep_hilbertSum`: diagonal matrix coefficients, uniform finite truncation, and strong continuity of Hilbert direct sums.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained.refl`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained.trans`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_of_isUnitarilyEquivRep`: preorder structure and unitary-equivalence invariance of `WeaklyContained`.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_hilbertSum_of_mem`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_hilbertSum_left`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_hilbertSum_mono`: Hilbert direct-sum functoriality and monotonicity of `WeaklyContained`.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained.of_contRepresentation`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.WeaklyContained.toContRepresentation`, and `weaklyContained_iff_contRepresentation_weaklyContained` (in the same namespace): equivalence between diagonal `WeaklyContained` and Gram-matrix `ContRepresentation.WeaklyContained` for unitary representations.
- `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_cyclic_iff`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_tensorRep_left`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.isUnitarilyEquivRep_tensorRep_comm`, `PaperLib.RepresentationTheory.FellUnitaryDualTop.weaklyContained_tensorRep`: cyclic-vector reduction, tensor-swap unitary equivalence, and tensor-product monotonicity of `WeaklyContained`.

**Literature-linked results**

- *theorem, exact match* — Preorder structure of weak containment, cyclic-vector reduction, and monotonicity under Hilbert direct sums and inner tensor products. (7 declarations; Fell 1963)

**Sources**: [Fell 1962](https://doi.org/10.4153/cjm-1962-016-6), *Weak Containment and Induced Representations of Groups*; [Fell 1963](https://doi.org/10.2140/pjm.1963.13.503), *Weak containment and Kronecker products of group representations*; [Bekka, de la Harpe & Valette 2008](https://doi.org/10.1017/cbo9780511542749), *Kazhdan's Property (T)*


### Free and Cofree Monoid Actions, Copower–Power Realizations, and Concrete Yoneda Corepresentability

`PaperLib.RepresentationTheory.Action.FreeCofree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/FreeCofree.lean) · 78 public theorems · 22 definitions · 944 lines

For any category `V` and any monoid `G` (without assuming invertibility of elements), the forgetful functor `Action.forget V G : Action V G ⥤ V` admits left and right adjoints whenever `V` admits `G`-indexed coproducts or `G`-indexed products:

1. **Copower free actions (`PaperLib.Action.freeObj`, `PaperLib.Action.freeFunctor`, `PaperLib.Action.freeAdjunction`)**: The `G`-indexed copower `∐ fun _ : G ↦ X` carries a covariant left-translation action sending summand `h` to `g * h`, yielding `PaperLib.Action.freeFunctor V G ⊣ Action.forget V G` and preserving projective objects when `Action.forget V G` preserves epimorphisms.
2. **Power cofree actions (`PaperLib.Action.cofreeObj`, `PaperLib.Action.cofreeFunctor`, `PaperLib.Action.cofreeAdjunction`)**: Dually, the `G`-indexed power `∏ᶜ fun _ : G ↦ X` carries a covariant right-translation action projecting `h` after `g` to `h * g`, yielding `Action.forget V G ⊣ PaperLib.Action.cofreeFunctor V G` and preserving injective objects when `Action.forget V G` preserves monomorphisms.
3. **Epimorphisms, isomorphisms, and `ℤˣ`-witnesses (`PaperLib.Action.epi_iff_surjective`, `PaperLib.Action.isIso_iff_bijective`)**: Complementing `TauCeti.mono_action_iff_injective`, morphisms in `Action (Type u) G` are epic iff surjective and isomorphisms iff bijective, with concrete separation witnesses `Int.natAbs` and `n ↦ 2 * n` under the `ℤˣ`-sign action on `ℤ`.
4. **Concrete Yoneda corepresentability (`PaperLib.Action.leftRegularHomEquiv`, `PaperLib.Action.coyonedaLeftRegularIsoForget`, `PaperLib.Action.endLeftRegularMulEquiv`)**: Evaluation at `1 : G` identifies `(Action.leftRegular G ⟶ A) ≃ A.V` naturally in `A` and `End (Action.leftRegular G) ≃* Gᵐᵒᵖ`.
5. **Concrete free and cofree models (`PaperLib.Action.freeFunctorIsoFreeType`, `PaperLib.Action.freeFunctorPUnitIsoLeftRegular`, `PaperLib.Action.cofreeFunctorIsoCofreeType`)**: On `Type u`, free and cofree `G`-sets are naturally isomorphic to `G × X` and `G → X`, with free `PUnit` isomorphic to `Action.leftRegular G`.

**Main definitions**

- `PaperLib.Action.freeObj`, `PaperLib.Action.freeFunctor`, `PaperLib.Action.freeAdjunction`: copower free `G`-action, functor, and left adjunction to `Action.forget V G`.
- `PaperLib.Action.cofreeObj`, `PaperLib.Action.cofreeFunctor`, `PaperLib.Action.cofreeAdjunction`: power cofree `G`-action, functor, and right adjunction to `Action.forget V G`.
- `PaperLib.Action.leftRegularHomEquiv`, `PaperLib.Action.coyonedaLeftRegularIsoForget`, `PaperLib.Action.forgetCorepresentableByLeftRegular`, `PaperLib.Action.endLeftRegularMulEquiv`: concrete Yoneda corepresentability of `Action.forget (Type u) G` and `End (Action.leftRegular G) ≃* Gᵐᵒᵖ`.
- `PaperLib.Action.freeTypeObj`, `PaperLib.Action.freeTypeFunctor`, `PaperLib.Action.freeFunctorIsoFreeType`, `PaperLib.Action.freeFunctorPUnitIsoLeftRegular`, `PaperLib.Action.cofreeTypeObj`, `PaperLib.Action.cofreeTypeFunctor`, `PaperLib.Action.cofreeFunctorIsoCofreeType`: concrete Cartesian-product and function-type models.

**Main results**

- `PaperLib.Action.projective_freeFunctor_obj`, `PaperLib.Action.injective_cofreeFunctor_obj`: projective preservation by free actions and injective preservation by cofree actions.
- `PaperLib.Action.epi_iff_surjective`, `PaperLib.Action.isIso_iff_bijective`, `PaperLib.Action.isIso_iff_mono_and_epi`: epimorphism and isomorphism characterizations in `Action (Type u) G`, with separation witnesses `PaperLib.Action.intSignNatAbsHom` and `PaperLib.Action.intSignMulTwoHom` on `ℤ`.
- `PaperLib.Action.leftRegularHomEquiv_comp`: naturality of evaluation at `1 : G`.

**Literature-linked results**

- *theorem, exact match* — Copower free G-action left adjoint and power cofree G-action right adjoint to Action.forget V G. (6 declarations; Mac Lane 1998; Riehl 2017)
- *theorem, exact match* — Preservation of projective objects by the free G-action functor and underlying object identifications. (3 declarations; Mac Lane 1998; Riehl 2017)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Green Vertices, Sources, Green Correspondence, and Rational Artin Induction

`PaperLib.RepresentationTheory.Action.GreenVertexBrauerInduct.GreenCorrespondenceArtin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/GreenVertexBrauerInduct/GreenCorrespondenceArtin.lean) · 37 public theorems · 14 definitions · 1,119 lines

This module packages the core modular and rational induction theorems for finite group representations over canonical `Rep` and `FDRep` carriers, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Higman's criterion and Green's vertex/source theorems**: Higman's five-way characterization of relative projectivity (`Rep.IsRelProjective`), Sylow relative projectivity in characteristic `p`, existence and conjugacy uniqueness of `p`-group Green vertices, and existence and normalizer conjugacy uniqueness of Green sources.
2. **Green correspondence bijection on isomorphism classes**: the quotient `IndecWithVertex k G Q` of finite-dimensional `k[G]`-representations with Green vertex `Q`, the canonical equivalence `IndecWithVertex k G Q ≃ IndecWithVertex k N (Q.subgroupOf N)` for `N_G(Q) ≤ N`, retract duality, and trivial-intersection projective-complement splittings.
3. **Sharp rational Artin induction, algebraically closed Artin induction, and Brauer induction**: for every finite group `G` and every rational representation `V : FDRep ℚ G`, `Nat.card G • V.character` lies in the additive subgroup generated by induced trivial characters of cyclic subgroups `C ≤ G` (proved by Möbius inversion on the lattice of cyclic subgroups and Galois invariance of rational characters), together with algebraically closed Artin and characteristic-zero Brauer induction.
4. **Concrete modular and rational sharpness examples**: explicit realizations on `Multiplicative (ZMod 2)` and `Equiv.Perm (Fin 3)` over `ZMod 2`, and the `1`-dimensional rational sign representation `permFinThreeSignFDRep` of `Equiv.Perm (Fin 3)` showing that the multiplier `Nat.card G` cannot be omitted in rational Artin induction.

**Main definitions**

- `PaperLib.RepresentationTheory.Action.indecWithVertexSetoid`: isomorphism setoid on finite-dimensional `k[G]`-representations with Green vertex `Q`.
- `PaperLib.RepresentationTheory.Action.IndecWithVertex`: quotient of isomorphism classes of finite-dimensional `k[G]`-representations with Green vertex `Q`.
- `PaperLib.RepresentationTheory.Action.IndecWithVertex.mk`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.out`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.congrSubgroup`: constructor, chosen representative, and subgroup-conjugacy equivalence for `IndecWithVertex`.
- `PaperLib.RepresentationTheory.Action.greenCorrespondenceNormalizerMap`, `PaperLib.RepresentationTheory.Action.greenCorrespondenceNormalizerEquiv`: canonical Green correspondence map and equivalence `IndecWithVertex k G Q ≃ IndecWithVertex k N (Q.subgroupOf N)`.
- `PaperLib.RepresentationTheory.Action.permFinThreeSignRep`, `PaperLib.RepresentationTheory.Action.permFinThreeSignFDRep`: `1`-dimensional rational sign representation of `Equiv.Perm (Fin 3)` on `ℚ`.

**Main results**

- `PaperLib.RepresentationTheory.Action.higman_relativeProjectivity_equiv`, `PaperLib.RepresentationTheory.Action.isRelProjective_iff_exists_relTrace_eq_id`, `PaperLib.RepresentationTheory.Action.isRelProjective_sylow_of_charP`: Higman's criterion and Sylow relative projectivity in characteristic `p`.
- `PaperLib.RepresentationTheory.Action.greenVertex_uniqueUpToConjugacy_pGroup`, `PaperLib.RepresentationTheory.Action.greenVertex_sylow_of_not_dvd_finrank`: Green's vertex theorem and `p'`-dimension Sylow vertex criterion.
- `PaperLib.RepresentationTheory.Action.greenSource_uniqueUpToNormalizerConjugacy`, `PaperLib.RepresentationTheory.Action.greenSource_conj_invariance`, `PaperLib.RepresentationTheory.Action.greenSource_not_dvd_finrank_of_not_dvd_finrank`: Green's source theorem, conjugacy invariance, and `p'`-dimension source criterion.
- `PaperLib.RepresentationTheory.Action.indecWithVertexSetoid_r_iff`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.mk_def`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.mk_eq_iff`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.out_finite`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.out_isGreenVertex`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.mk_out`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.nonempty_iso_out_mk`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.ind`, `PaperLib.RepresentationTheory.Action.IndecWithVertex.congrSubgroup_mk`: quotient API for `IndecWithVertex`.
- `PaperLib.RepresentationTheory.Action.greenCorrespondence_normalizer_bijection`, `PaperLib.RepresentationTheory.Action.greenCorrespondenceNormalizerEquiv_apply`, `PaperLib.RepresentationTheory.Action.greenCorrespondence_normalizer_bijection_mk_eq_iff`, `PaperLib.RepresentationTheory.Action.greenCorrespondence_normalizer_bijection_symm_mk_eq_iff`, `PaperLib.RepresentationTheory.Action.greenCorrespondence_retract_duality`, `PaperLib.RepresentationTheory.Action.greenCorrespondence_splitting_summary`: Green correspondence bijection, retract duality, and trivial-intersection splittings.
- `PaperLib.RepresentationTheory.Action.artinInduction_intClassFun_zpowers_invariant`, `PaperLib.RepresentationTheory.Action.indClassFun_one_eq_character_indFDRep_tensorUnit`, `PaperLib.RepresentationTheory.Action.artinInduction_cyclicCharacters_rational`, `PaperLib.RepresentationTheory.Action.artinInduction_cyclicCharacters_rational_indFDRep`, `PaperLib.RepresentationTheory.Action.artinInduction_cyclicCharacters_mem_ratSpan`: sharp rational Artin induction and `ℚ`-span characterization.
- `PaperLib.RepresentationTheory.Action.artinInduction_virtualChar_general`, `PaperLib.RepresentationTheory.Action.artinInduction_algebraicallyClosed_virtualChar`, `PaperLib.RepresentationTheory.Action.brauerInduction_elementary_virtualChar`: general, algebraically closed Artin, and Brauer elementary induction theorems.
- `PaperLib.RepresentationTheory.Action.exists_nontrivial_greenVertex_and_source_zmod_two`, `PaperLib.RepresentationTheory.Action.greenCorrespondence_permFinThree_zmod_two`, `PaperLib.RepresentationTheory.Action.permFinThreeSignRep_apply`, `PaperLib.RepresentationTheory.Action.permFinThreeSignFDRep_def`, `PaperLib.RepresentationTheory.Action.permFinThreeSignFDRep_character_apply`, `PaperLib.RepresentationTheory.Action.artinInduction_permFinThree_sign_sharpness`: concrete modular realizations and sharpness of the rational Artin multiplier on `S₃`.

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Induction and Coinduction Along Monoid Homomorphisms

`PaperLib.RepresentationTheory.Action.Induction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/Induction.lean) · 43 public theorems · 24 definitions · 893 lines

Given a category `V` and a monoid homomorphism `φ : G →* H`, this module establishes limit and colimit permanence of `Action.res V φ`, constructs categorical induction `PaperLib.Action.ind V φ` and coinduction `PaperLib.Action.coind V φ` via Kan extensions along `φ.toFunctor`, proves identity and transitivity coherence, and builds the computable equivariant-function coinduction model on `Type u`.

**Main definitions**

- `PaperLib.Action.resCompFunctorIsoWhiskeringLeft`, `PaperLib.Action.resIsoWhiskeringLeftConj`: whiskering comparison isomorphisms for `Action.res V φ`.
- `PaperLib.Action.ind`, `PaperLib.Action.indResAdjunction`, `PaperLib.Action.indResHomEquiv`, `PaperLib.Action.indIdIso`, `PaperLib.Action.indCompIso`: categorical induction, left adjunction `ind ⊣ res`, and identity/transitivity coherence.
- `PaperLib.Action.coind`, `PaperLib.Action.resCoindAdjunction`, `PaperLib.Action.resCoindHomEquiv`, `PaperLib.Action.coindIdIso`, `PaperLib.Action.coindCompIso`: categorical coinduction, right adjunction `res ⊣ coind`, and identity/transitivity coherence.
- `PaperLib.Action.CoindHom`, `PaperLib.Action.CoindHom.mk`, `PaperLib.Action.CoindHom.compHom`, `PaperLib.Action.CoindHom.rightMul`, `PaperLib.Action.coindTypeObj`, `PaperLib.Action.coindTypeFunctor`, `PaperLib.Action.resCoindTypeAdjunction`, `PaperLib.Action.coindIsoCoindType`, `PaperLib.Action.coindHomBotSubgroupEquivFun`, `PaperLib.Action.coindHomIdEquiv`, `PaperLib.Action.coindHomIdIntUnitsIntEquiv`: explicit equivariant-function coinduction model on `Type u`.

**Main results**

- `PaperLib.Action.res_comp_forget`, `PaperLib.Action.instReflectsIsomorphismsForget`, `PaperLib.Action.instReflectsIsomorphismsRes`, `PaperLib.Action.reflectsMonomorphisms_res`, `PaperLib.Action.reflectsEpimorphisms_res`, `PaperLib.Action.instPreservesLimitRes`, `PaperLib.Action.instReflectsLimitRes`, `PaperLib.Action.instPreservesColimitRes`, `PaperLib.Action.instReflectsColimitRes`: limit/colimit permanence and isomorphism/mono/epi reflection along `Action.res V φ`.
- `PaperLib.Action.projective_ind_obj`, `PaperLib.Action.injective_coind_obj`: preservation of projectives under induction and injectives under coinduction.
- `PaperLib.Action.natCard_coindHom_bot_intUnits_bool`: concrete cardinality witness on `ℤˣ`.

**Literature-linked results**

- *theorem, exact match* — Limit/colimit preservation and reflection for restriction, plus explicit Type-valued coinduction adjoint to restriction. (7 declarations; Mac Lane 1998; Riehl 2017; Weibel 1994)
- *theorem, exact match* — Compatibility of restriction with forgetful functors, reflection of monos/epis, and projective preservation under induction. (4 declarations; Mac Lane 1998; Riehl 2017; Weibel 1994)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Braid-Group Equivariance and Divided-Power Symmetric Square Equivalence

`PaperLib.RepresentationTheory.Action.KrammerBurauEquivariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/KrammerBurauEquivariance.lean) · 6 public theorems · 1 definitions · 517 lines

This module proves unconditionally under standard Lean axioms that the characteristic-free `R`-linear equivalence `TauCeti.BraidGroup.krammerSymmetricTensorsLinearEquiv` from `StrandPair n → R` to `TauCeti.symmetricTensors R (Fin (n - 1) → R)` is `TauCeti.BraidGroup n`-equivariant between the `t = 1` Lawrence–Krammer–Bigelow representation `TauCeti.BraidGroup.krammerModuleRep n q 1` and the divided-power symmetric square `(reducedBurauColRep n q).symmetricTensorsSubrep` over every commutative ring `R`, assembling the resulting representation equivalence `PaperLib.BraidGroup.krammerSymmetricTensorsEquiv` together with a characteristic-`2` `[Nontrivial]` witness over `ZMod 2`.

**Main definitions**

- `PaperLib.BraidGroup.krammerSymmetricTensorsEquiv`: characteristic-free `TauCeti.BraidGroup n` representation equivalence `(krammerModuleRep n q 1).Equiv (reducedBurauColRep n q).symmetricTensorsSubrep.toRepresentation` over any commutative ring `R`.

**Main results**

- `PaperLib.BraidGroup.krammerToSymmetricTensors_sigma`: generator equivariance of `krammerToSymmetricTensors n q` on every elementary braid generator `sigma i` and basis vector `Pi.single p 1`.
- `PaperLib.BraidGroup.krammerToSymmetricTensors_equivariant`: global `TauCeti.BraidGroup n`- equivariance of `krammerToSymmetricTensors n q` at `t = 1` over any commutative ring `R`.
- `PaperLib.BraidGroup.krammerSymmetricTensorsEquiv_toLinearEquiv`, `PaperLib.BraidGroup.krammerSymmetricTensorsEquiv_apply`, `PaperLib.BraidGroup.krammerSymmetricTensorsEquiv_symm_apply`: underlying linear equivalence and forward/inverse evaluation formulas for `krammerSymmetricTensorsEquiv`.
- `PaperLib.BraidGroup.krammerSymmetricTensorsEquiv_zmod_two_bijective`: characteristic-`2` `[Nontrivial]` witness over `ZMod 2` on `3` strands.

**Sources**: [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*; Bourbaki 1998, *Algebra. I. Chapters 1-3*


### Trace, Determinant, and Garside Twists of the Lawrence–Krammer–Bigelow Representation

`PaperLib.RepresentationTheory.Action.KrammerGarside` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/KrammerGarside.lean) · 11 public theorems · 7 definitions · 1,052 lines

This module establishes unconditionally under standard Lean axioms the block upper-triangular trace and determinant formulas for the elementary Lawrence–Krammer–Bigelow (LKB) operators and computes the exact action of the Garside positive half-twist `halfTwist n` (`t * q ^ n` times strand-pair reversal) and central full twist `fullTwist n` (scalar `t ^ 2 * q ^ (2 * n)`) on the LKB module over arbitrary commutative rings.

**Main results**

- Inside `PaperLib.BraidGroup`:
- `trace_krammerMatrix`: `(krammerMatrix q t i).trace = t * q ^ 2 + (n - 2) * (1 - q) + Nat.choose (n - 2) 2`.
- `det_krammerMatrix`, `det_krammerRep_zpow`, `det_krammerRep_units`, `det_krammerRep`: `(krammerMatrix q t i).det = t * q ^ 2 * (-q) ^ (n - 2)` and `det (krammerRep n q t b) = (t * q ^ 2 * (-q) ^ (n - 2)) ^ e(b)` for `2 ≤ n` (with `ℤ`-exponent form valid for all `n : ℕ`).
- `krammerModuleRep_halfTwist_single`, `krammerRep_halfTwist_mulVec_single`, `col_krammerRep_halfTwist`: `halfTwist n` sends each basis vector `v_{j, k}` to `(t * q ^ n) • v_{n - 1 - k, n - 1 - j}`.
- `coe_krammerRep_fullTwist`, `krammerModuleRep_fullTwist_apply`, `krammerRep_three_rat_fullTwist_ne_one`: `fullTwist n` acts by the scalar `t ^ 2 * q ^ (2 * n)`, together with a `[Nontrivial]` witness over `ℚ`.

**Sources**: Birman 1974, *Braids, Links, and Mapping Class Groups*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum groups*


### Trivial Categorical Actions, Invariants, and Coinvariants

`PaperLib.RepresentationTheory.Action.Trivial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Action/Trivial.lean) · 60 public theorems · 19 definitions · 944 lines

For an ambient category `V` and a monoid `G`, every object `X : V` carries a canonical trivial `G`-action `Action.trivial G X` sending every monoid element to `1 : End X`. This module introduces the `Prop`-valued mixin class `PaperLib.Action.IsTrivial`, promotes object-level trivial actions to the fully faithful functor `PaperLib.Action.trivialFunctor V G : V ⥤ Action V G`, characterizes its essential image, records its strict functorial identities and additive/linear/monoidal/braided structures, and constructs its right and left adjoints—categorical invariants `PaperLib.Action.invariantsFunctor V G` and categorical coinvariants `PaperLib.Action.coinvariantsFunctor V G`—over an arbitrary monoid `G`.

**Main definitions**

- `PaperLib.Action.IsTrivial`, `PaperLib.Action.isoTrivialOfIsTrivial`: trivial-action mixin `∀ g, A.ρ g = 1` and canonical isomorphism `A ≅ Action.trivial G A.V`.
- `PaperLib.Action.trivialFunctor`, `PaperLib.Action.trivialFunctorFullyFaithful`, `PaperLib.Action.trivialFunctorCompForgetIso`, `PaperLib.Action.trivialFunctorCompFunctorIsoConst`, `PaperLib.Action.trivialFunctorCoreMonoidal`: the fully faithful trivial-action functor `V ⥤ Action V G`, its canonical comparison isomorphisms, and its strong monoidal and braided structures.
- `PaperLib.CategoryTheory.SingleObj.instIsConnected`: connectedness of `SingleObj G` for every monoid `G`.
- `PaperLib.Action.invariantsFunctor`, `PaperLib.Action.invariantsπ`, `PaperLib.Action.invariantsLift`, `PaperLib.Action.invariantsAdjunction`, `PaperLib.Action.trivialInvariantsIso`, `PaperLib.Action.invariantsTypeEquivFixedPoints`: categorical invariants, limit projection (characterized by `PaperLib.Action.invariantsπ_def`), universal lift, right adjunction `trivialFunctor V G ⊣ invariantsFunctor V G`, unit isomorphism, and fixed-point bijection on `Type u`.
- `PaperLib.Action.coinvariantsFunctor`, `PaperLib.Action.coinvariantsι`, `PaperLib.Action.coinvariantsDesc`, `PaperLib.Action.coinvariantsAdjunction`, `PaperLib.Action.trivialCoinvariantsIso`, `PaperLib.Action.coinvariantsTypeEquivOrbitQuotient`: categorical coinvariants, colimit coprojection (characterized by `PaperLib.Action.coinvariantsι_def`), universal descent, left adjunction `coinvariantsFunctor V G ⊣ trivialFunctor V G`, counit isomorphism, and orbit-quotient bijection on `Type u`.

**Main results**

- `PaperLib.Action.isTrivial_congr`, `PaperLib.Action.isTrivial_iff_nonempty_iso_trivial`, `PaperLib.Action.isTrivial_res_iff_of_surjective`, `PaperLib.Action.isTrivial_mapAction_iff`, `PaperLib.Action.isTrivial_trivial_intUnits_int`, `PaperLib.Action.not_isTrivial_ofMulAction_intUnits_int`: isomorphism invariance, closure under restriction, pushforward, and tensor products, and `[Nontrivial]` `ℤˣ`-witnesses.
- `PaperLib.Action.essImage_trivialFunctor`, `PaperLib.Action.trivialFunctor_comp_forget`, `PaperLib.Action.trivialFunctor_comp_res`, `PaperLib.Action.comp_trivialFunctor_eq_trivialFunctor_comp_mapAction`: essential-image characterization and strict functorial identities of `PaperLib.Action.trivialFunctor`.
- `PaperLib.Action.invariantsπ_def`, `PaperLib.Action.invariants_hom_ext`, `PaperLib.Action.instMonoInvariantsπ`, `PaperLib.Action.coinvariantsι_def`, `PaperLib.Action.coinvariants_hom_ext`, `PaperLib.Action.instEpiCoinvariantsι`: definitional limit/colimit characterizations, extensionality, and monic/epic structural maps.

**Literature-linked results**

- *theorem, exact match* — Trivial action predicate and fully faithful functor, coinvariants left adjunction, and fixed-point / orbit-quotient identifications in Type. (6 declarations; Mac Lane 1998; Weibel 1994)
- *theorem, exact match* — Essential-image characterization of trivial actions, invariance along surjective monoid homomorphisms, and nontrivial Z^x-action witness. (3 declarations; Mac Lane 1998; Weibel 1994)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; Riehl 2017, *Category theory in context*


