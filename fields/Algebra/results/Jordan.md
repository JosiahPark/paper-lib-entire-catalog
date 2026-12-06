# Jordan

Area `PaperLib.Algebra.Jordan` of DeepMind's PaperLib: 28 modules, 1,403 public theorems, 294 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlbertNilpotency` | 7 | Albert's Nilpotency Theorem for Finite-Dimensional Commutative Jordan Algebras |
| `Bimodule` | 35 | Jordan Actions, Jordan Bimodules, and Subalgebra Inheritance |
| `CentralExtension` | 69 | Second Cohomology and Central Extensions of Commutative Jordan Algebras |
| `CocycleRadical` | 62 | Cocycle Radicals, Automorphism Actions, and Central Components of Jordan Algebras |
| `Derivation` | 124 | Inner Derivations, Structure Lie Algebras, and Tits–Kantor–Koecher Construction |
| `EuclideanSpectral/Basic` | 58 | Euclidean Jordan Algebras, Peirce Subalgebras, and the Spectral Theorem |
| `EuclideanSpectral/Commutation` | 59 | Jordan Automorphisms, Inner Derivation Exponentials, and the Weakly Spectral Commutation Principle |
| `EuclideanSpectral/Eigenvalue` | 50 | Ordered Eigenvalue Map, Majorization, Lipschitzness, and Directional Derivatives |
| `EuclideanSpectral/Frames` | 45 | Simultaneous Diagonalization, Diagonal Maps, Jordan Frames, and Concrete Models |
| `EuclideanSpectral/IndexedProduct` | 62 | Finite Indexed Products of Euclidean Jordan Algebras and Block-Diagonal Matrices |
| `EuclideanSpectral/Product` | 63 | Binary Products of Euclidean Jordan Algebras |
| `EuclideanSpectral/QuadraticCone` | 75 | Symmetric Cones as Proper Cones, Interior, Square Roots, and Quadratic Representation |
| `EuclideanSpectral/RankTrace` | 19 | Rank Invariance, Canonical Trace, and Canonical Inner Product of Euclidean Jordan Algebras |
| `EuclideanSpectral/SimpleFactor` | 17 | Simple Decomposition and Primitive Trace Constancy in Euclidean Jordan Algebras |
| `EuclideanSpectral/SpectralSubdiff` | 58 | Strong Operator Commutation, Spectral Strict Convexity, and Baes's Subdifferential Formula |
| `EuclideanSpectral/SymmetricCone` | 43 | Symmetric Cones of Squares, Spectral Radius, and Symmetric Matrix Models |
| `Extension` | 40 | Direct Products and Extensions of Commutative Jordan Algebras |
| `Factorization` | 38 | Jordan Algebra Factorizations, Canonical Matched Pairs, and Bicrossed Morphisms |
| `FormallyReal` | 59 | Formally Real and Euclidean Jordan Algebras |
| `Isotope` | 88 | McCrimmon Homotopes, Isotopes, and Structure Symmetries of Jordan Algebras |
| `JBAlgebra` | 84 | Jordan–Banach Algebras, JB-Algebras, Quadratic Operators, and Closed Jordan Subalgebras |
| `JBFunctionalCalculus` | 18 | Continuous Functional Calculus in Unital JB-Algebras |
| `JBOperatorConvex` | 32 | Real Powers and Operator Convexity in Unital JB-Algebras |
| `JBOrderCone` | 19 | Positive Cone, Ordered Banach Space Structure, and Quadratic Operator Positivity in JB-Algebras |
| `MatchedPair` | 63 | Matched Pairs, Bicrossed Products, and Semidirect Extensions of Jordan Algebras |
| `OrbitCriterion` | 7 | Bilinear Transport, Central-Component Criteria, and Orbit Equivalence of Jordan Extensions |
| `QuadraticOperator` | 88 | Quadratic Operators, Macdonald's Fundamental Formula, and Jordan Inverses |
| `SkjelbredSund` | 21 | Skjelbred--Sund Classification of Finite-Dimensional Nilpotent Jordan Algebras |

### Albert's Nilpotency Theorem for Finite-Dimensional Commutative Jordan Algebras

`PaperLib.Algebra.Jordan.AlbertNilpotency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/AlbertNilpotency.lean) · 7 public theorems · 2 definitions · 917 lines

This module establishes Albert's nilpotency criteria for finite-dimensional commutative Jordan algebras over fields of characteristic zero (with preliminary results over arbitrary fields or commutative rings with `2` invertible), using only standard Lean axioms.

**Main definitions**

- None; all results are stated on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers.

**Main results**

- `PaperLib.CommJordan.exists_isIdempotentElem_of_forall_rightMulPow_ne_zero`: every non-nil element of a finite-dimensional power-associative algebra generates a nonzero idempotent.
- `PaperLib.CommJordan.isNilpotent_mulLeft_of_rightMulPow_eq_zero`: in a commutative Jordan algebra with `2` invertible, every nil element has nilpotent left multiplication operator.
- `PaperLib.CommJordan.isNilpotent_of_forall_isNilpotent_mulLeft`: Albert's nilpotency theorem — a finite-dimensional commutative Jordan algebra over a field of characteristic zero whose left multiplication operators are all nilpotent is nilpotent.
- `PaperLib.CommJordan.isNilpotent_of_forall_isIdempotentElem_eq_zero`: a finite-dimensional commutative Jordan algebra over a field of characteristic zero with no nonzero idempotents is nilpotent.
- `PaperLib.CommJordan.two_mul_trace_mulLeft_eq_of_isIdempotentElem`: for an idempotent $e$, $2\,\mathrm{tr}(L_e) = 2\dim J_1(e) + \dim J_{1/2}(e)$.
- `PaperLib.CommJordan.trace_mulLeft_ne_zero_of_isIdempotentElem`: in characteristic zero, every nonzero idempotent has nonzero left-multiplication trace.
- `PaperLib.CommJordan.isNilpotent_of_forall_trace_mulLeft_eq_zero`: in characteristic zero, a finite-dimensional commutative Jordan algebra with $\mathrm{tr}(L_x) = 0$ for all $x$ is nilpotent.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Albert's Nilpotency Theorem for Finite-Dimensional Commutative Jordan Algebras. (7 declarations; Albert 1947; Jacobson 1968; Schafer 1966)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Schafer 1966](https://openalex.org/W1554315206), *An Introduction to Nonassociative Algebras*; [Albert 1947](https://doi.org/10.2307/1969128), *A Structure Theory for Jordan Algebras*


### Jordan Actions, Jordan Bimodules, and Subalgebra Inheritance

`PaperLib.Algebra.Jordan.Bimodule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/Bimodule.lean) · 35 public theorems · 7 definitions · 492 lines

Foundational representation theory of commutative Jordan algebras over arbitrary commutative rings `R`:

1. **Left and right Jordan actions**: `CommJordan.IsRightAction` ($(x \triangleleft a^2) \triangleleft a = (x \triangleleft a) \triangleleft a^2$) and `CommJordan.IsLeftAction` ($a \triangleright (a^2 \triangleright x) = a^2 \triangleright (a \triangleright x)$) for `R`-bilinear maps, flip equivalence between left and right actions, and canonical left actions `CommJordan.regLeftAction` on $A$ and `CommJordan.dualLeftAction` on $A^* = \mathrm{Hom}_R(A, R)$.
2. **Jordan bimodules**: `CommJordan.IsBimodule` encoding symmetry ($x a = a x$), Jordan action compatibility ($a(a^2 x) = a^2(x a)$), and the bimodule identity $(a^2 b)x - a^2(b x) = 2[(a b)(a x) - a(b(a x))]$, together with the regular Jordan bimodule `CommJordan.isBimodule_reg` when `2` is invertible in `R`.
3. **Subalgebra inheritance and abelian Jordan synonym**: `NonUnitalSubalgebra.toNonUnitalNonAssocCommRing`, `NonUnitalSubalgebra.instIsCommJordan`, and the zero-multiplication type wrapper `CommJordan.Abelian`.
4. **Nontrivial positive and negative witnesses**: regular and dual left actions and regular bimodules on the nonassociative simple spin factor `SpinFactor (dotBilin ℚ)`, contrasted with bilinear maps failing `IsLeftAction` / `IsRightAction` and a left Jordan action failing the third Jordan bimodule axiom.

**Main declarations**

- `CommJordan.IsRightAction`, `CommJordan.isRightAction_def`, `CommJordan.isRightAction_iff`, `CommJordan.IsRightAction.apply`, `CommJordan.isRightAction_zero`
- `CommJordan.IsLeftAction`, `CommJordan.isLeftAction_def`, `CommJordan.isLeftAction_iff`, `CommJordan.IsLeftAction.apply`, `CommJordan.isLeftAction_zero`, `CommJordan.isRightAction_iff_isLeftAction_flip`, `CommJordan.isLeftAction_iff_isRightAction_flip`
- `CommJordan.regLeftAction`, `CommJordan.isLeftAction_regLeftAction`, `CommJordan.dualLeftAction`, `CommJordan.isLeftAction_dualLeftAction`
- `CommJordan.IsBimodule`, `CommJordan.isBimodule_def`, `CommJordan.isBimodule_iff`, `CommJordan.IsBimodule.symm_action`, `CommJordan.IsBimodule.isLeftAction`, `CommJordan.IsBimodule.isRightAction`, `CommJordan.IsBimodule.bim3`, `CommJordan.isBimodule_zero`, `CommJordan.isBimodule_reg`
- `CommJordan.Abelian`, `CommJordan.Abelian.toLinearEquiv`, `NonUnitalSubalgebra.toNonUnitalNonAssocCommRing`, `NonUnitalSubalgebra.instIsCommJordan`
- `CommJordan.exists_nonzero_isLeftAction_dual_spinFactor_rat`, `CommJordan.exists_not_isLeftAction_spinFactor_rat`, `CommJordan.exists_isLeftAction_not_isBimodule_rat`

**Literature-linked results**

- *theorem, exact match* — Extraction of one-sided Jordan actions from a bimodule and regularity of the canonical self-bimodule structure. (3 declarations; Jacobson 1968)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*


### Second Cohomology and Central Extensions of Commutative Jordan Algebras

`PaperLib.Algebra.Jordan.CentralExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/CentralExtension.lean) · 69 public theorems · 22 definitions · 1,140 lines

Over an arbitrary commutative ring `R`, this module develops Jordan 2-cocycles, coboundaries, second cohomology `H2`, central extension algebras `J_θ`, section recovery, and cocycle linearization:

1. **Jordan 2-cocycles, coboundaries, and $H^2$**: `CommJordan.IsJordanCocycle`, `CommJordan.cocycleSubmodule` ($Z^2(J, V)$), `CommJordan.coboundaryBilin`, `CommJordan.coboundaryHom` ($\delta : C^1(J, V) \to Z^2(J, V)$), `CommJordan.coboundarySubmodule`, `CommJordan.H2` ($H^2(J, V) = Z^2(J, V) \mathbin{/} \delta C^1(J, V)$), and the coboundary dimension formula $\dim \delta C^1(J, V) = \dim J^2 \cdot \dim V$ over fields.
2. **Central extension construction and section recovery**: `CommJordan.BilinExt` (bilinear product extensions characterizing $Z^2(J, V)$ via `IsCommJordan`), `CommJordan.CentralExt` ($J_\theta$), `CommJordan.shearEquiv` (isomorphisms induced by coboundaries), `CommJordan.sectionCocycle`, `CommJordan.centralExtEquivOfSection`, and decomposition of Jordan algebras over a field as central extensions of `J ⧸ Z(J)` by `Z(J)`.
3. **Linearization of Jordan 2-cocycles**: `CommJordan.IsLinearizedJordanCocycle`, forward implication when `2` is invertible, converse when `3` is invertible, and a characteristic-`3` sharpness counterexample on `ZMod 3`.

**Main declarations**

- `CommJordan.IsJordanCocycle`, `CommJordan.cocycleSubmodule`, `CommJordan.coboundaryBilin`, `CommJordan.coboundaryHom`, `CommJordan.coboundarySubmodule`, `CommJordan.H2`, `CommJordan.H2.mk`, `CommJordan.finrank_coboundarySubmodule_eq_mul`, `CommJordan.finrank_coboundarySubmodule`
- `CommJordan.BilinExt`, `CommJordan.isJordanCocycle_iff_bilinExt`, `CommJordan.CentralExt`, `CommJordan.CentralExt.inl`, `CommJordan.CentralExt.proj`, `CommJordan.CentralExt.isCentralExtension_centralExt`, `CommJordan.shearEquiv`, `CommJordan.isEquivExtension_of_h2_eq`, `CommJordan.centralExtZeroEquivProdAlg`, `CommJordan.centralExtCoboundaryEquivProdAlg`, `CommJordan.isTrivialExtension_centralExt_coboundary`, `CommJordan.sectionCocycleBilin`, `CommJordan.sectionCocycle`, `CommJordan.centralExtEquivOfSection`, `CommJordan.isCentralExtension_ideal_quotient`, `CommJordan.annihilatorIdeal`, `CommJordan.exists_centralExt_algEquiv_quotient`, `CommJordan.exists_centralExt_algEquiv_quotient_annihilator`, `CommJordan.finrank_quotient_annihilatorIdeal_lt`
- `CommJordan.IsLinearizedJordanCocycle`, `CommJordan.isLinearizedJordanCocycle_of_isJordanCocycle`, `CommJordan.isJordanCocycle_of_isLinearizedJordanCocycle`, `CommJordan.not_isJordanCocycle_of_isLinearized_zmod3`

**Literature-linked results**

- *theorem, exact match* — Cocycle identity for extension sections, realization of an algebra as a central extension of its quotient by the annihilator, and equivalence with linearized cocycles. (4 declarations; Jacobson 1968; Kashuba & Martin 2017)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Kashuba & Martin 2017](https://doi.org/10.1016/j.jpaa.2017.04.018), *Geometric classification of nilpotent Jordan algebras of dimension five*


### Cocycle Radicals, Automorphism Actions, and Central Components of Jordan Algebras

`PaperLib.Algebra.Jordan.CocycleRadical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/CocycleRadical.lean) · 62 public theorems · 24 definitions · 1,378 lines

Reusable theory of cocycle radicals, automorphism actions on second Jordan cohomology, automorphism groups of central extensions, central components, descendants, and coordinate decompositions over commutative rings and fields:

1. **Nilpotency equivalences**: `NonAssocAlgebra.annihilator_ne_bot_of_isRightNilpotent`, `NonAssocAlgebra.isRightNilpotent_iff_isNilpotent_of_finiteDimensional`, and `NonAssocAlgebra.annihilator_ne_bot_of_isNilpotent`.
2. **Cocycle, class, and subspace radicals**: `CommJordan.cocycleRadical` ($\theta^\perp$), `CommJordan.classRadical` ($Z(J) \cap [\theta]^\perp$), `CommJordan.subspaceRadical` ($Z(J) \cap W^\perp$), the annihilator of `CentralExt θ`, quotient recovery `CentralExt.quotientAnnihilatorEquiv`, and the sharpness witness `CommJordan.exists_subspaceRadical_bot_forall_classRadical_ne_bot_rat`.
3. **Automorphism actions and transport**: `CommJordan.actBilin`, `CommJordan.actCocycle`, `CommJordan.actH2`, `CommJordan.postcompBilin`, `CommJordan.comapBilin`, `CommJordan.CentralExt.equivOfEquiv`, and equivariance of radicals under `Aut(J)`.
4. **Automorphisms of central extensions, central components, and descendants**: `CommJordan.CentralExt.autEquiv`, `CommJordan.HasCentralComponent`, `CommJordan.hasCentralComponent_iff_not_annihilator_le_squareSubmodule`, `CommJordan.IsDescendant`, `CommJordan.IsStepDescendant`, `CommJordan.coordCocycle`, `CommJordan.piCocycle`, and `CommJordan.coordSpan`.

**Main declarations**

- `NonAssocAlgebra.annihilator_ne_bot_of_isRightNilpotent`, `NonAssocAlgebra.isRightNilpotent_iff_isNilpotent_of_finiteDimensional`, `NonAssocAlgebra.annihilator_ne_bot_of_isNilpotent`
- `CommJordan.cocycleRadical`, `CommJordan.classRadical`, `CommJordan.subspaceRadical`, `CommJordan.CentralExt.annihilator_eq`, `CommJordan.CentralExt.annihilator_eq_ker_proj_iff`, `CommJordan.CentralExt.finrank_annihilator_eq`, `CommJordan.CentralExt.quotientAnnihilatorEquiv`
- `CommJordan.actBilin`, `CommJordan.actCocycle`, `CommJordan.actH2`, `CommJordan.postcompBilin`, `CommJordan.postcompCocycle`, `CommJordan.comapBilin`, `CommJordan.comapCocycle`, `CommJordan.CentralExt.equivOfEquiv`, `CommJordan.subspaceRadical_map_actH2`, `CommJordan.CentralExt.autEquiv`, `CommJordan.isNilpotent_centralExt_of_isNilpotent`
- `CommJordan.HasCentralComponent`, `CommJordan.hasCentralComponent_iff_not_annihilator_le_squareSubmodule`, `CommJordan.IsDescendant`, `CommJordan.IsStepDescendant`, `CommJordan.coordCocycle`, `CommJordan.piCocycle`, `CommJordan.coordSpan`, `CommJordan.annihilator_inf_cocycleRadical_eq_subspaceRadical`, `CommJordan.exists_subspaceRadical_bot_forall_classRadical_ne_bot_rat`

**Literature-linked results**

- *theorem, exact match* — Nilpotency stability of central extensions, annihilator criterion for central components, and intersection characterization of subspace radicals. (4 declarations; Kashuba & Martin 2017; Jacobson 1968)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Kashuba & Martin 2017](https://doi.org/10.1016/j.jpaa.2017.04.018), *Geometric classification of nilpotent Jordan algebras of dimension five*


### Inner Derivations, Structure Lie Algebras, and Tits–Kantor–Koecher Construction

`PaperLib.Algebra.Jordan.Derivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/Derivation.lean) · 124 public theorems · 20 definitions · 1,145 lines

For a commutative Jordan algebra `J` over a commutative ring `R` with `2` invertible, we develop:

1. **Inner derivations**: `CommJordan.innerDerivationBilin`, derivation calculus on `quadOp`, `polarizedQuadOp`, `triple`, and `tripleMulOp`, and `CommJordan.innerDerivationIdeal`.
2. **Paired structure Lie algebra**: `CommJordan.structureLieAlgebra`, swap involution `CommJordan.structureSwapEquiv`, embeddings, inner structure pairs, and unital rigidity.
3. **Tits–Kantor–Koecher Lie algebra**: `CommJordan.TKKLieAlgebra` on $J \oplus \mathfrak{str}_R(J) \oplus J$, grading, involution, triple recovery, and $\mathfrak{sl}_2$-triples.

**Main declarations**

- `CommJordan.innerDerivationBilin`, `CommJordan.innerDerivationIdeal`, `CommJordan.innerDerivationIdeal_induction`, `CommJordan.lie_derivation_quadOp`, `CommJordan.derivation_apply_triple`, `CommJordan.lie_derivation_tripleMulOp`, `CommJordan.lie_derivation_jordanInnerDerivation`
- `CommJordan.structureLieAlgebra`, `CommJordan.structureSwapEquiv`, `CommJordan.derivationToStructureLieHom`, `CommJordan.lie_mulLeft_tripleMulOp`, `CommJordan.mulLeftToStructureLinearMap`, `CommJordan.lie_tripleMulOp_tripleMulOp`, `CommJordan.innerStructurePair`, `CommJordan.innerStructureBilin`, `CommJordan.structureLieAlgebra_snd_apply`, `CommJordan.structureLieAlgebra_fst_injective`
- `CommJordan.TKKLieAlgebra`, `CommJordan.TKKLieAlgebra.gradeNeg`, `CommJordan.TKKLieAlgebra.gradeZero`, `CommJordan.TKKLieAlgebra.gradePos`, `CommJordan.TKKLieAlgebra.swapEquiv`, `CommJordan.TKKLieAlgebra.lie_lie_inlNeg`, `CommJordan.TKKLieAlgebra.lie_lie_inlNeg_eq_invOf_two_smul_triple`, `CommJordan.TKKLieAlgebra.two_smul_lie_lie_inlNeg`, `CommJordan.TKKLieAlgebra.gradingElem`, `CommJordan.TKKLieAlgebra.sl2E`, `CommJordan.TKKLieAlgebra.sl2F`, `CommJordan.TKKLieAlgebra.sl2H`, `CommJordan.TKKLieAlgebra.sl2H_eq_two_smul_gradingElem`

**Literature-linked results**

- *theorem, exact match* — 3-grading bracket relations and canonical sl_2-triple commutator identities inside the Tits-Kantor-Koecher Lie algebra. (5 declarations; Tits 1962; Koecher 1967; Koecher 1999)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Koecher 1999](https://doi.org/10.1007/bfb0096285), *The Minnesota Notes on Jordan Algebras and Their Applications*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Tits 1962](https://doi.org/10.1016/s1385-7258(62)50051-6), *Une classe d'algèbres de Lie en relation avec les algèbres de Jordan*; [Koecher 1967](https://doi.org/10.2307/2373242), *Imbedding of Jordan Algebras into Lie Algebras. I*


### Euclidean Jordan Algebras, Peirce Subalgebras, and the Spectral Theorem

`PaperLib.Algebra.Jordan.EuclideanSpectral.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/Basic.lean) · 58 public theorems · 10 definitions · 1,129 lines

Foundational theory of finite-dimensional Euclidean Jordan algebras over `ℝ` (Faraut–Korányi, *Analysis on Symmetric Cones*, Chapters III–IV):

1. **Euclidean Jordan algebras**: `CommJordan.EuclideanJordanAlgebra J` equips a unital commutative Jordan algebra over `ℝ` with a compatible real inner product satisfying `⟪x * y, z⟫_ℝ = ⟪x, y * z⟫_ℝ`. We bridge to `CommJordan.IsEuclideanTraceForm` via `innerTrace`, deduce `IsFormallyReal J`, and prove symmetry of `LinearMap.mulLeft ℝ x` and `quadOp ℝ x`.
2. **Peirce decomposition and Peirce subalgebras**: for any idempotent `c : J`, the Peirce spaces `peirceOne ℝ c`, `peirceHalf ℝ c`, `peirceZero ℝ c` are pairwise orthogonal submodules summing to `⊤`, with orthogonal projections `quadOp ℝ c` (`peirceProjOne ℝ c`) and `quadOp ℝ (1 - c)` (`peirceProjZero ℝ c`). The Peirce 1-subalgebra `PeirceOne hc` (with identity `c`) is canonically a `EuclideanJordanAlgebra`.
3. **Primitive idempotents and Jordan frames**: `IsPrimitiveIdempotent c`, equivalence with `peirceOne ℝ c = Submodule.span ℝ {c}`, and bundled `JordanFrame J r` with orthogonality, linear independence, and permutation reindexing.
4. **Spectral theorem and unique idempotent sums**: every element `x : J` admits a spectral decomposition into pairwise orthogonal primitive idempotents summing to `1`, and for every `α : ℝ` the sum of idempotents with eigenvalue `α` is independent of the decomposition.

**Main declarations**

- `CommJordan.EuclideanJordanAlgebra`, `CommJordan.innerTrace`, `CommJordan.isEuclideanTraceForm_innerTrace`, `CommJordan.EuclideanJordanAlgebra.isFormallyReal`
- `CommJordan.EuclideanJordanAlgebra.isSymmetric_mulLeft`, `CommJordan.EuclideanJordanAlgebra.isSymmetric_quadOp`, `CommJordan.quadOp_eq_starProjection_peirceOne`, `CommJordan.quadOp_one_sub_eq_starProjection_peirceZero`, `CommJordan.PeirceOne`
- `CommJordan.IsPrimitiveIdempotent`, `CommJordan.isPrimitiveIdempotent_iff_peirceOne_eq_span`, `CommJordan.JordanFrame`
- `CommJordan.exists_spectral_decomp_distinct`, `CommJordan.exists_jordanFrame_spectral_decomp`, `CommJordan.spectral_idempotent_sum_eq`, `CommJordan.exists_jordanFrame`

**Literature-linked results**

- *theorem, exact match* — First and second spectral theorems (distinct-eigenvalue and Jordan-frame decompositions) and rank-one characterization of primitive idempotents. (4 declarations; Faraut & Korányi 1994; Jordan, von Neumann & Wigner 1934)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Koecher 1999](https://doi.org/10.1007/bfb0096285), *The Minnesota Notes on Jordan Algebras and Their Applications*; [Jordan, von Neumann & Wigner 1934](https://doi.org/10.2307/1968117), *On an Algebraic Generalization of the Quantum Mechanical Formalism*


### Jordan Automorphisms, Inner Derivation Exponentials, and the Weakly Spectral Commutation Principle

`PaperLib.Algebra.Jordan.EuclideanSpectral.Commutation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/Commutation.lean) · 59 public theorems · 13 definitions · 777 lines

Automorphism group theory, inner-derivation one-parameter flows, weakly spectral sets and functions, and the Gowda–Jeong commutation principle in Euclidean Jordan algebras (Faraut–Korányi, *Analysis on Symmetric Cones*, Chapters III–IV; Gowda–Jeong 2017):

1. **Jordan algebra automorphisms `JordanAut J`**: bundled `ℝ`-linear bijections preserving Jordan multiplication, equipped with `Group`, `EquivLike`, `LinearEquivClass`, `MulEquivClass`, `@[ext]`, and actions on primitive idempotents and Jordan frames (`map_isPrimitiveIdempotent`, `mapJordanFrame`). Under `[FiniteDimensional ℝ J]` every automorphism preserves `jordanTrace J` (`jordanTrace_map`), and under `[IsCanonicalTraceInner J]` it is an orthogonal linear isometry (`inner_map_map`, `norm_map`, `toLinearIsometryEquiv`).
2. **Exponentials of derivations and inner-derivation flows `expInnerDeriv`**: for any derivation `D : TauCeti.derivationLieAlgebra ℝ J` on a finite-dimensional Euclidean Jordan algebra `J`, the operator exponential `NormedSpace.exp (t • D.toContinuousLinearMap)` is a Jordan algebra automorphism (`expDeriv`), proved via the vanishing derivative of `t ↦ exp ((1 - t) • D) (exp (t • D) x * exp (t • D) y)`. Specializing to inner derivations `TauCeti.jordanInnerDerivation ℝ u v` yields the one-parameter flow `expInnerDeriv u v t` with velocity `TauCeti.jordanInnerDerivation ℝ u v x` at `t = 0` (`hasDerivAt_expInnerDeriv`).
3. **Weakly spectral sets/functions and operator commutation identity**: `IsWeaklySpectralSet Ω` (`∀ A : JordanAut J, A '' Ω = Ω`) and `IsWeaklySpectralFun F` (`∀ A : JordanAut J, ∀ x : J, F (A x) = F x`), together with the skew-symmetry identity `inner_jordanInnerDerivation_eq` and the characterization `operatorCommute_iff_inner_jordanInnerDerivation_eq_zero`: `OperatorCommute x y ↔ ∀ u v : J, ⟪y, (TauCeti.jordanInnerDerivation ℝ u v) x⟫_ℝ = 0`.
4. **Gowda–Jeong weakly spectral commutation principle**: if `Ω` is weakly spectral, `F : J → ℝ` is weakly spectral, `Θ : J → ℝ` has Fréchet derivative `innerSL ℝ g` (equivalently `HasGradientAt Θ g x₀`) at `x₀ ∈ Ω`, and `x₀` is a local minimizer, local maximizer, or local extremum of `x ↦ Θ x + F x` on `Ω`, then `OperatorCommute x₀ g`. Concrete `[Nontrivial]` positive and negative witnesses are provided on `DiagJordan 2`.

**Main declarations**

- `CommJordan.JordanAut`, `CommJordan.JordanAut.instGroup`, `CommJordan.JordanAut.map_isPrimitiveIdempotent`, `CommJordan.JordanAut.mapJordanFrame`, `CommJordan.JordanAut.jordanTrace_map`, `CommJordan.JordanAut.inner_map_map`, `CommJordan.JordanAut.toLinearIsometryEquiv`
- `CommJordan.expDeriv`, `CommJordan.expInnerDeriv`, `CommJordan.hasDerivAt_expInnerDeriv`
- `CommJordan.IsWeaklySpectralSet`, `CommJordan.IsWeaklySpectralFun`, `CommJordan.inner_jordanInnerDerivation_eq`, `CommJordan.operatorCommute_iff_inner_jordanInnerDerivation_eq_zero`
- `CommJordan.operatorCommute_of_isLocalMinOn_weaklySpectral`, `CommJordan.operatorCommute_of_isLocalMaxOn_weaklySpectral`, `CommJordan.operatorCommute_of_isLocalExtrOn_weaklySpectral`, `CommJordan.operatorCommute_of_hasGradientAt_isLocalMinOn_weaklySpectral`, `CommJordan.operatorCommute_of_hasGradientAt_isLocalMaxOn_weaklySpectral`

**Literature-linked results**

- *theorem, close match* — Operator commutation principle showing that local extrema of differentiable plus weakly spectral objectives on weakly spectral sets operator-commute with the gradient. (3 declarations; Faraut & Korányi 1994; Baes 2007; Sun & Sun 2008)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Koecher 1999](https://doi.org/10.1007/bfb0096285), *The Minnesota Notes on Jordan Algebras and Their Applications*; [Gowda, Sznajder & Tao 2004](https://doi.org/10.1016/j.laa.2004.03.028), *Some P-properties for linear transformations on Euclidean Jordan algebras*; [Baes 2007](https://doi.org/10.1016/j.laa.2006.11.025), *Convexity and differentiability properties of spectral functions and spectral mappings on Euclidean Jordan algebras*; [Sun & Sun 2008](https://doi.org/10.1287/moor.1070.0300), *Löwner's Operator and Spectral Functions in Euclidean Jordan Algebras*


### Ordered Eigenvalue Map, Majorization, Lipschitzness, and Directional Derivatives

`PaperLib.Algebra.Jordan.EuclideanSpectral.Eigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/Eigenvalue.lean) · 50 public theorems · 9 definitions · 1,479 lines

Spectral eigenvalue analysis on finite-dimensional Euclidean Jordan algebras `J` equipped with the canonical trace inner product `[IsCanonicalTraceInner J]` (Faraut–Korányi, *Analysis on Symmetric Cones*; Baes, *Convexity and Differentiability Properties of Spectral Functions and Spectral Mappings on Euclidean Jordan Algebras*; Gowda; Lourenço–Takeda):

1. **Idempotent inner products, `PeirceOne` canonical trace inner product, and `eigvals`**:
- For any two idempotents `c, d : J`, `⟪c, d⟫_ℝ = ‖peirceProjOne ℝ c d‖ ^ 2 + (1 / 2) * ‖peirceProjHalf ℝ c d‖ ^ 2 ≥ 0`, yielding `IsCanonicalTraceInner (PeirceOne hc)` for every idempotent `c`.
- The ordered eigenvalue map `eigvals : J → EuclideanSpace ℝ (Fin (jordanRank J))` satisfies frame independence (`eigvals_eq_diag_of_mem_frames`), `eigvals_Diag`, `norm_eigvals`, `sum_eigvals`, positive homogeneity, negation reversal, identity shifts, and invariance under unital Jordan algebra automorphisms (`eigvals_map_of_jordanAut`).
2. **Diagonal majorization, Fan–Theobald–von Neumann inequality, and `1`-Lipschitzness**:
- Doubly stochasticity of `(⟪F.idem i, G.idem j⟫_ℝ)_{i,j}` yields Gowda's diagonal majorization `diag_majorizedBy_eigvals` (`diag x F ≺ eigvals x`) and permutation-orbit convex-hull membership `diag_mem_convexHull_perm_eigvals`.
- Abel summation from diagonal majorization yields the Fan–Theobald–von Neumann inequality `inner_le_inner_eigvals` (`⟪x, y⟫_ℝ ≤ ⟪eigvals x, eigvals y⟫_ℝ`) and `1`-Lipschitzness `norm_eigvals_sub_le` / `lipschitzWith_one_eigvals`.
3. **Spectral blocks, Baes's directional derivative, Bouligand remainder, and block majorization**:
- Eigenvalue blocks `eigvalBlock`, relative indices `relIndex`, frame-independent spectral idempotents `spectralIdem`, and `jordanRank (PeirceOne (spectralIdem_isIdempotent x p)) = (eigvalBlock x p).card`.
- Using the inner-derivation exponential automorphism `exp(-D(z))` to eliminate off-diagonal Peirce perturbations to second order, we prove the quadratic remainder bound `exists_quadratic_remainder_eigvalsDirDeriv`, the Bouligand uniform first-order limit `isLittleO_eigvals_sub_dirDeriv` / `tendsto_inv_norm_smul_eigvals_sub_dirDeriv`, Baes's directional derivative theorem `tendsto_eigvals_dirDeriv` / `tendsto_eigvals_apply_dirDeriv`, and stabilizer-orbit convex-hull containment `diag_mem_convexHull_stabPerm_eigvalsDirDeriv`.
4. **Concrete `[Nontrivial]` witnesses**: explicit evaluation of `eigvals` and `eigvalsDirDeriv` on `DiagJordan 2`.

**Main declarations**

- `CommJordan.inner_isIdempotentElem_eq_norm_sq_peirceProj`, `CommJordan.inner_nonneg_of_isIdempotentElem`, `CommJordan.PeirceOne.instIsCanonicalTraceInner`
- `CommJordan.eigvals`, `CommJordan.eigvals_antitone`, `CommJordan.eigvals_eq_diag_of_mem_frames`, `CommJordan.eigvals_Diag`, `CommJordan.norm_eigvals`, `CommJordan.sum_eigvals`, `CommJordan.eigvals_smul_nonneg`, `CommJordan.eigvals_neg`, `CommJordan.eigvals_add_smul_one`, `CommJordan.eigvals_map_of_jordanAut`
- `CommJordan.diag_majorizedBy_eigvals`, `CommJordan.diag_mem_convexHull_perm_eigvals`, `CommJordan.inner_le_inner_eigvals`, `CommJordan.norm_eigvals_sub_le`, `CommJordan.lipschitzWith_one_eigvals`
- `CommJordan.eigvalBlock`, `CommJordan.relIndex`, `CommJordan.spectralIdem`, `CommJordan.jordanRank_peirceOne_spectralIdem`, `CommJordan.quadOpPeirceOne`, `CommJordan.eigvalsDirDeriv`
- `CommJordan.exists_quadratic_remainder_eigvalsDirDeriv`, `CommJordan.isLittleO_eigvals_sub_dirDeriv`, `CommJordan.tendsto_inv_norm_smul_eigvals_sub_dirDeriv`, `CommJordan.tendsto_eigvals_dirDeriv`, `CommJordan.tendsto_eigvals_apply_dirDeriv`, `CommJordan.diag_mem_convexHull_stabPerm_eigvalsDirDeriv`
- `CommJordan.DiagJordan.eigvals_fin2_witness`, `CommJordan.DiagJordan.eigvalsDirDeriv_one_fin2`

**Literature-linked results**

- *theorem, exact match* — First-order directional differentiability of the ordered eigenvalue map and stabilizer-permutation Schur-Horn majorization of its directional derivative. (3 declarations; Baes 2007; Sun & Sun 2008)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Baes 2007](https://doi.org/10.1016/j.laa.2006.11.025), *Convexity and differentiability properties of spectral functions and spectral mappings on Euclidean Jordan algebras*; [Sun & Sun 2008](https://doi.org/10.1287/moor.1070.0300), *Löwner's Operator and Spectral Functions in Euclidean Jordan Algebras*


### Simultaneous Diagonalization, Diagonal Maps, Jordan Frames, and Concrete Models

`PaperLib.Algebra.Jordan.EuclideanSpectral.Frames` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/Frames.lean) · 45 public theorems · 11 definitions · 1,048 lines

Simultaneous diagonalization, diagonalization maps `diag` / `Diag`, ordered Jordan frame sets `frames` / `commonFrames`, and canonical finite-dimensional Euclidean Jordan algebra models (Faraut–Korányi, *Analysis on Symmetric Cones*, Lemma X.2.2; Baes, *Convexity and Differentiability Properties of Spectral Functions and Spectral Mappings on Euclidean Jordan Algebras*):

1. **Operator commutativity and simultaneous diagonalization**: `OperatorCommute x y := Commute (LinearMap.mulLeft ℝ x) (LinearMap.mulLeft ℝ y)` holds if and only if `x` and `y` are simultaneously diagonalized by a common Jordan frame (`operatorCommute_iff_exists_common_jordanFrame`).
2. **Diagonal extraction `diag` and diagonal reconstruction `Diag`**: for a Jordan frame `F : JordanFrame J r`, `diag z F : EuclideanSpace ℝ (Fin r)` has entries `⟪z, F.idem i⟫_ℝ` and `Diag u F := ∑ i, u.ofLp i • F.idem i`. Under `[IsCanonicalTraceInner J]`, we prove `diag_Diag`, `inner_Diag_eq`, `norm_Diag`, `norm_diag_le`, and `diag_mul_Diag`.
3. **Ordered frame sets `frames` and `commonFrames`**: `frames x` consists of Jordan frames of length `jordanRank J` that diagonalize `x` with non-increasing eigenvalues (`Antitone (diag x F).ofLp`), and `commonFrames x y` consists of those in `frames x` that also diagonalize `y`. We prove `frames_nonempty`, `commonFrames_nonempty_iff : (commonFrames x y).Nonempty ↔ OperatorCommute x y`, and closure under linear combinations.
4. **Canonical `[Nontrivial]` models**:
- `ℝ` (`instEuclideanJordanAlgebraReal`, `jordanRank_real : jordanRank ℝ = 1`, `instIsCanonicalTraceInnerReal`);
- `DiagJordan r` (the rank-`r` commutative associative Euclidean Jordan algebra on `EuclideanSpace ℝ (Fin r)` with coordinatewise multiplication, satisfying `jordanRank (DiagJordan r) = r` and `IsCanonicalTraceInner (DiagJordan r)`).

**Main declarations**

- `CommJordan.OperatorCommute`, `CommJordan.operatorCommute_iff`, `CommJordan.operatorCommute_iff_exists_common_jordanFrame`
- `CommJordan.diag`, `CommJordan.Diag`, `CommJordan.diag_Diag`, `CommJordan.inner_Diag_eq`, `CommJordan.norm_Diag`, `CommJordan.norm_diag_le`, `CommJordan.diag_mul_Diag`
- `CommJordan.frames`, `CommJordan.commonFrames`, `CommJordan.frames_nonempty`, `CommJordan.commonFrames_nonempty_iff`, `CommJordan.mem_commonFrames_add_smul`
- `CommJordan.instEuclideanJordanAlgebraReal`, `CommJordan.jordanRank_real`, `CommJordan.instIsCanonicalTraceInnerReal`
- `CommJordan.DiagJordan`, `CommJordan.DiagJordan.jordanRank_diagJordan`, `CommJordan.DiagJordan.instIsCanonicalTraceInnerDiagJordan`

**Literature-linked results**

- *theorem, exact match* — Simultaneous diagonalization characterization via operator commutation and rank formula for DiagJordan. (3 declarations; Faraut & Korányi 1994)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Gowda, Sznajder & Tao 2004](https://doi.org/10.1016/j.laa.2004.03.028), *Some P-properties for linear transformations on Euclidean Jordan algebras*


### Finite Indexed Products of Euclidean Jordan Algebras and Block-Diagonal Matrices

`PaperLib.Algebra.Jordan.EuclideanSpectral.IndexedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/IndexedProduct.lean) · 62 public theorems · 10 definitions · 856 lines

This module constructs finite indexed Cartesian products (`CommJordan.PiJordan`) of Euclidean Jordan algebras over `ℝ` with the $L^2$ inner product, establishes their spectral, trace, determinant, quadratic-representation, square-root, and symmetric-cone product laws, and specializes to block-diagonal symmetric matrices (`CommJordan.SymmBlockProduct`) together with the Jordan rank of `CommJordan.SymmMatrix`.

**Main declarations**

- **Finite indexed product (`CommJordan.PiJordan`)**: `PiJordan`, `coord`, `mkPi`, `single`, `single_def`, `coord_single_self`, `coord_single_of_ne`, `coord_single`, `instEuclideanJordanAlgebra`, `toLpLinearIsometryEquiv`, `instFiniteDimensional`, `instNontrivial`, `isPrimitiveIdempotent_iff`, `instIsCanonicalTraceInner`, `JordanFrame.piEquiv`, `JordanFrame.piEquiv_def`, `JordanFrame.pi`, `JordanFrame.pi_def`, `JordanFrame.pi_idem_apply`, `JordanFrame.pi_idem_symm`, `jordanRank_eq_sum`, `jordanTrace_eq_sum`, `quadOp_coord`, `mem_symmetricCone_iff`, `mem_interior_symmetricCone_iff`, `coneIso`, `maxAbsSpectralVal_eq_fold`, `jordanSqrt_coord_of_mem`, `jordanInvSqrt_coord_of_mem_interior`, `jordanDet_eq_prod`, `minEigval_eq_inf'`, `maxEigval_eq_sup'`.
- **Symmetric-matrix block specialization**: `SymmMatrix.jordanRank_eq`, `SymmBlockProduct`, `SymmBlockProduct.mem_symmetricCone_iff`, `SymmBlockProduct.mem_interior_symmetricCone_iff`, `jordanRank_symmBlockProduct`.

**Literature-linked results**

- *theorem, exact match* — Product determinant formula, min/max eigenvalue reduction across factors, and rank additivity for block-diagonal symmetric matrices. (4 declarations; Faraut & Korányi 1994)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Faybusovich 1997](https://doi.org/10.1023/a:1009701824047), *Euclidean Jordan Algebras and Interior-Point Algorithms*


### Binary Products of Euclidean Jordan Algebras

`PaperLib.Algebra.Jordan.EuclideanSpectral.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/Product.lean) · 63 public theorems · 7 definitions · 787 lines

This module constructs binary (`CommJordan.ProdJordan`) Cartesian products of Euclidean Jordan algebras over `ℝ` with the $L^2$ inner product and establishes their spectral, trace, determinant, quadratic-representation, square-root, and symmetric-cone product laws.

**Main declarations**

- **Binary product (`CommJordan.ProdJordan`)**: `ProdJordan`, `fst`, `snd`, `mkProd`, `instEuclideanJordanAlgebra`, `toLpLinearIsometryEquiv`, `instFiniteDimensional`, `instNontrivialLeft`, `instNontrivialRight`, `isPrimitiveIdempotent_iff`, `instIsCanonicalTraceInner`, `JordanFrame.prod`, `JordanFrame.prod_def`, `JordanFrame.prod_idem`, `jordanRank_prodJordan`, `jordanTrace_eq`, `quadOp_eq`, `mem_symmetricCone_iff`, `mem_interior_symmetricCone_iff`, `coneIso`, `maxAbsSpectralVal_eq`, `jordanSqrt_mkProd_of_mem`, `jordanInvSqrt_mkProd_of_mem_interior`, `jordanDet_eq`, `minEigval_eq`, `maxEigval_eq`.

**Literature-linked results**

- *theorem, exact match* — Factorwise characterizations of the symmetric cone, canonical trace, determinant, and square root on binary products. (4 declarations; Faraut & Korányi 1994)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*


### Symmetric Cones as Proper Cones, Interior, Square Roots, and Quadratic Representation

`PaperLib.Algebra.Jordan.EuclideanSpectral.QuadraticCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/QuadraticCone.lean) · 75 public theorems · 9 definitions · 1,410 lines

Flags: 4 formalization caveats

This module develops the interior geometry, canonical spectral functionals, unique cone square roots and inverse square roots, quadratic-representation homogeneity, and symmetric-matrix specialization for the symmetric cone `CommJordan.symmetricCone J` of a finite-dimensional Euclidean Jordan algebra `J` over `ℝ` (Faraut–Korányi, *Analysis on Symmetric Cones*, Chapters III and X):

1. **`ProperCone` bridge (`CommJordan.ejaSymmetricProperCone`)**: Bundles `symmetricCone J` as a `ProperCone ℝ J` and proves self-duality (`innerDual`, `IsSelfDual`), solidity (`IsSolid`), regularity (`IsRegular`), and `(1 : J) ∈ interior K`.
2. **Interior characterizations, Jordan invertibility, determinant, and extreme eigenvalues**:
- Equivalence of `z ∈ interior (symmetricCone J : Set J)` with strict positivity `0 < ⟪z, w⟫_ℝ` against nonzero `w ∈ symmetricCone J`, strict positivity against nonzero idempotents, strict positivity of eigenvalues in every (equivalently some) Jordan frame, and `z ∈ symmetricCone J ∧ IsJordanInvertible ℝ z`.
- Interior openness along `+ t • 1` (`t > 0`) and density `closure (interior K) = K`.
- Under `[IsCanonicalTraceInner J]`: eigenvalue positivity on `eigvals z`, Jordan determinant `jordanDet x = ∏ i, (eigvals x).ofLp i` (with frame independence, unit/scaling laws, and cone positivity/nonnegativity), and extreme eigenvalues `minEigval x`, `maxEigval x`.
3. **Unique cone square root and inverse square root**: Uniqueness of square roots inside `symmetricCone J`, canonical square root `jordanSqrt x`, and canonical inverse square root `jordanInvSqrt x` satisfying `U_{x^{-1/2}}(x) = 1` and `U_{x^{1/2}}(1) = x`.
4. **Quadratic representation and homogeneity of `ejaSymmetricProperCone J`**: Continuous linear operator `ejaQuadOpCLM v` (self-adjoint in `J →L[ℝ] J`), continuous linear equivalence `ejaQuadOpCLE` for Jordan-invertible elements, invariance of `interior K` and `K` under `quadOp ℝ v` via connectedness along `(1 - t) • 1 + t • v`, cone automorphisms `quadOpConeAut hv`, homogeneity `isHomogeneous_ejaSymmetricProperCone`, and symmetry `isSymmetricCone_ejaSymmetricProperCone`.
5. **Real symmetric matrix extensions (`CommJordan.SymmMatrix`)**: Canonical trace inner product instance `SymmMatrix.instIsCanonicalTraceInner`, matrix congruence formula `SymmMatrix.quadOp_apply : (quadOp ℝ V X).val = V.val * X.val * V.val`, and positive definiteness interior characterization `SymmMatrix.mem_interior_symmetricCone_iff`.

**Main declarations**

- `CommJordan.ejaSymmetricProperCone`, `CommJordan.ejaSymmetricProperCone_def`, `CommJordan.mem_ejaSymmetricProperCone_iff`, `CommJordan.innerDual_ejaSymmetricProperCone`, `CommJordan.isSelfDual_ejaSymmetricProperCone`, `CommJordan.isSolid_ejaSymmetricProperCone`, `CommJordan.isRegular_ejaSymmetricProperCone`, `CommJordan.one_mem_interior_symmetricCone`
- `CommJordan.mem_interior_symmetricCone_iff_forall_mem_inner_pos`, `CommJordan.mem_interior_symmetricCone_iff_forall_isIdempotentElem`, `CommJordan.mem_interior_symmetricCone_iff_forall_jordanFrame`, `CommJordan.mem_interior_symmetricCone_iff_exists_jordanFrame`, `CommJordan.mem_interior_symmetricCone_iff_and_isJordanInvertible`, `CommJordan.add_smul_one_mem_interior_of_mem_symmetricCone`, `CommJordan.closure_interior_symmetricCone_eq`, `CommJordan.mem_interior_symmetricCone_iff_eigvals_pos`
- `CommJordan.jordanDet`, `CommJordan.jordanDet_def`, `CommJordan.jordanDet_eq_prod_of_jordanFrame`, `CommJordan.jordanDet_one`, `CommJordan.jordanDet_zero`, `CommJordan.jordanDet_smul`, `CommJordan.jordanDet_pos_of_mem_interior`, `CommJordan.jordanDet_nonneg_of_mem_symmetricCone`
- `CommJordan.minEigval`, `CommJordan.maxEigval`, `CommJordan.minEigval_zero`, `CommJordan.maxEigval_zero`, `CommJordan.minEigval_one`, `CommJordan.maxEigval_one`, `CommJordan.minEigval_le_eigvals`, `CommJordan.eigvals_le_maxEigval`, `CommJordan.minEigval_le_maxEigval`, `CommJordan.mem_symmetricCone_iff_minEigval_nonneg`, `CommJordan.mem_interior_symmetricCone_iff_minEigval_pos`, `CommJordan.maxAbsSpectralVal_eq_max_eigvals`, `CommJordan.maxAbsSpectralVal_eq_maxEigval_of_mem_symmetricCone`, `CommJordan.minEigval_add_smul_one`, `CommJordan.maxEigval_add_smul_one`
- `CommJordan.eq_of_mul_self_eq_of_mem_symmetricCone`, `CommJordan.jordanSqrt`, `CommJordan.jordanSqrt_mem_symmetricCone`, `CommJordan.jordanSqrt_mul_self`, `CommJordan.eq_jordanSqrt_of_mem_symmetricCone`, `CommJordan.jordanSqrt_eq_sum_of_jordanFrame`, `CommJordan.jordanSqrt_one`, `CommJordan.jordanSqrt_zero`, `CommJordan.jordanSqrt_smul_nonneg`, `CommJordan.jordanSqrt_mem_interior_iff`, `CommJordan.isJordanInvertible_jordanSqrt_of_mem_interior`, `CommJordan.jordanInvSqrt`, `CommJordan.jordanInvSqrt_mem_interior`, `CommJordan.jordanInvSqrt_eq_sum_of_jordanFrame`, `CommJordan.jordanInvSqrt_one`, `CommJordan.jordanInvSqrt_zero`, `CommJordan.jordanInvSqrt_mul_jordanSqrt`, `CommJordan.quadOp_jordanInvSqrt_self`, `CommJordan.quadOp_jordanSqrt_one`
- `CommJordan.ejaQuadOpCLM`, `CommJordan.isSelfAdjoint_ejaQuadOpCLM`, `CommJordan.adjoint_ejaQuadOpCLM`, `CommJordan.ejaQuadOpCLE`, `CommJordan.quadOp_mem_interior_symmetricCone_of_mem_interior`, `CommJordan.quadOp_mem_symmetricCone_of_mem`, `CommJordan.quadOp_mem_symmetricCone_iff_of_mem_interior`, `CommJordan.quadOp_mem_interior_symmetricCone_iff_of_mem_interior`, `CommJordan.quadOp_image_symmetricCone_eq`, `CommJordan.quadOpConeAut`, `CommJordan.quadOpConeAut_apply`, `CommJordan.quadOpConeAut_symm_apply`, `CommJordan.isHomogeneous_ejaSymmetricProperCone`, `CommJordan.isSymmetricCone_ejaSymmetricProperCone`
- `CommJordan.SymmMatrix.instNontrivial`, `CommJordan.SymmMatrix.instIsCanonicalTraceInner`, `CommJordan.SymmMatrix.quadOp_apply`, `CommJordan.SymmMatrix.mem_interior_symmetricCone_iff`

**Literature-linked results**

- *theorem, exact match* — Transitivity of quadratic-representation cone automorphisms, homogeneity, and self-duality (Koecher-Vinberg direction) of the cone of squares. (3 declarations; Faraut & Korányi 1994)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Faybusovich 1997](https://doi.org/10.1023/a:1009701824047), *Euclidean Jordan Algebras and Interior-Point Algorithms*


### Rank Invariance, Canonical Trace, and Canonical Inner Product of Euclidean Jordan Algebras

`PaperLib.Algebra.Jordan.EuclideanSpectral.RankTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/RankTrace.lean) · 19 public theorems · 7 definitions · 555 lines

Constancy of rank, canonical Jordan trace, and canonical trace inner-product characterization for finite-dimensional Euclidean Jordan algebras over `ℝ` (Faraut–Korányi, *Analysis on Symmetric Cones*, Chapters III–IV):

1. **Rank invariance**: every Jordan frame in a finite-dimensional Euclidean Jordan algebra `J` has the same cardinality `jordanRank J` (`jordanFrame_card_eq`, `jordanFrame_card_eq_rank`), proved by decomposing `J` into simple central factors and using constancy of `tr(L_c)` on each simple factor.
2. **Canonical trace**: `jordanTrace J : J →ₗ[ℝ] ℝ` is a Euclidean trace form (`isEuclideanTraceForm_jordanTrace`) that evaluates to `1` on every primitive idempotent (`jordanTrace_of_isPrimitiveIdempotent`) and sums spectral coefficients on every Jordan frame (`jordanTrace_sum_jordanFrame`).
3. **Canonical trace inner product**: `IsCanonicalTraceInner J` (`⟪x, y⟫_ℝ = jordanTrace (x * y)`) holds if and only if every primitive idempotent has unit norm (`isCanonicalTraceInner_iff_norm_primitive`).

**Main declarations**

- `CommJordan.jordanRank`, `CommJordan.jordanFrame_card_eq`, `CommJordan.jordanFrame_card_eq_rank`, `CommJordan.exists_jordanFrame_rank`, `CommJordan.exists_jordanFrame_spectral_decomp_rank`
- `CommJordan.jordanTrace`, `CommJordan.jordanTrace_of_isPrimitiveIdempotent`, `CommJordan.jordanTrace_sum_jordanFrame`, `CommJordan.jordanTrace_one`, `CommJordan.isEuclideanTraceForm_jordanTrace`
- `CommJordan.IsCanonicalTraceInner`, `CommJordan.isCanonicalTraceInner_iff_norm_primitive`

**Literature-linked results**

- *theorem, exact match* — Constancy of Jordan frame cardinality, unit trace on primitive idempotents, associativity/positivity of the canonical trace form, and unit-norm primitive criterion. (4 declarations; Faraut & Korányi 1994)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*


### Simple Decomposition and Primitive Trace Constancy in Euclidean Jordan Algebras

`PaperLib.Algebra.Jordan.EuclideanSpectral.SimpleFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/SimpleFactor.lean) · 17 public theorems · 2 definitions · 1,176 lines

Purely algebraic decomposition of finite-dimensional Euclidean Jordan algebras into simple ideals and constancy of `tr(L_c)` across primitive idempotents of a simple factor (Faraut–Korányi, *Analysis on Symmetric Cones*, Chapters III–IV):

1. **Jordan reflections and trace invariance**: for any `u : J` with `u * u = 1`, the quadratic operator `quadOp ℝ u` is a Jordan automorphism (`quadOp_mul_of_mul_self_eq_one`) preserving `LinearMap.trace ℝ J (LinearMap.mulLeft ℝ ·)`.
2. **Central idempotents and simple decomposition**: an idempotent `z` is central iff `peirceHalf ℝ z = ⊥`; every finite-dimensional Euclidean Jordan algebra decomposes into pairwise orthogonal minimal central idempotents `1 = z₁ + ... + z_m` with each `PeirceOne (hz k).1` simple, and every primitive idempotent lies in a unique simple factor.
3. **Constancy of `tr(L_c)` on primitive idempotents of a simple algebra**:
- Connectedness of the Peirce `1/2`-graph on any Jordan frame of a simple algebra;
- Orthogonal primitive idempotents connected by `0 ≠ w ∈ J_{1/2}(c) ∩ J_{1/2}(d)` are exchanged by a Jordan reflection `U_u`;
- Any two primitive idempotents `c, d` in a simple algebra satisfy `tr(L_c) = tr(L_d)` via the quadratic reflection built from `c - d`.

**Main declarations**

- `CommJordan.quadOp_mul_of_mul_self_eq_one`, `CommJordan.trace_mulLeft_quadOp_of_mul_self_eq_one`
- `CommJordan.IsCentralIdempotent`, `CommJordan.IsSimpleEuclideanJordan`
- `CommJordan.exists_simple_central_decomp`
- `CommJordan.trace_mulLeft_eq_of_isPrimitive_simple`

**Literature-linked results**

- *theorem, exact match* — Direct-sum decomposition into simple Euclidean Jordan ideals and equality of left-multiplication traces on primitive idempotents within a simple factor. (2 declarations; Faraut & Korányi 1994; Jordan, von Neumann & Wigner 1934)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Jordan, von Neumann & Wigner 1934](https://doi.org/10.2307/1968117), *On an Algebraic Generalization of the Quantum Mechanical Formalism*


### Strong Operator Commutation, Spectral Strict Convexity, and Baes's Subdifferential Formula

`PaperLib.Algebra.Jordan.EuclideanSpectral.SpectralSubdiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/SpectralSubdiff.lean) · 58 public theorems · 3 definitions · 1,431 lines

Spectral subdifferential calculus, strong operator commutation, and spectral strict convexity on finite-dimensional Euclidean Jordan algebras `J` carrying `[IsCanonicalTraceInner J]` (Baes 2007; Gowda 2019; Jeong–Sossa 2024; Lourenço–Takeda 2020):

1. **Eigenvalue additivity majorization**: `majorizedBy_eigvals_add`, showing that `eigvals (x + y)` is majorized by `eigvals x + eigvals y` for all `x, y : J`.
2. **Strong operator commutation (`StronglyOperatorCommute`)**: simultaneous diagonalization by a common ordered frame `F ∈ frames x ∩ frames y`, with full 3-way equivalence to `⟪x, y⟫_ℝ = ⟪eigvals x, eigvals y⟫_ℝ` and `eigvals (x + y) = eigvals x + eigvals y`.
3. **Permutation-invariant spectral convexity and strictly convex norms**: `IsPermInvariantFun`, exact equivalence between `ConvexOn ℝ Set.univ (f ∘ eigvals)` and `ConvexOn ℝ Set.univ f`, `StrictConvexOn ℝ Set.univ (f ∘ eigvals)` and `StrictConvexOn ℝ Set.univ f`, norm axioms, and `Convex.IsStrictlyConvexNorm (f ∘ eigvals) ↔ Convex.IsStrictlyConvexNorm f`.
4. **Baes's subdifferential formula and convex exactness**: for permutation-invariant convex `f`, `innerFrechetSubdiff`, `innerLimitingSubdiff`, `VariationalAnalysis.clarkeGradSubdiff`, and the global convex subdifferential coincide for `F := f ∘ eigvals` and equal `{v : J | StronglyOperatorCommute x v ∧ ∀ u, ⟪eigvals v, u - eigvals x⟫_ℝ ≤ f u - f x₀}` where `x₀ = eigvals x`.
5. **Eigenvalue strict monotonicity and transitivity**: subgradients of strictly convex spectral functions and strictly convex spectral norms preserve strict eigenvalue ordering, yielding transitivity of operator commutation across a strongly commuting monotone bridge (`operatorCommute_of_stronglyOperatorCommute_of_eigvals_mono`).
6. **Schatten $p$-norm and `[Nontrivial]` witnesses on `DiagJordan 2`**: `schattenNorm p`, strict convexity for `1 < p < ⊤`, failure at `p = 1` and `p = ⊤`, and separation witnesses for strong commutation, Baes's subdifferential formula, and non-transitivity.

**Main declarations**

- `CommJordan.majorizedBy_eigvals_add`
- `CommJordan.StronglyOperatorCommute`, `CommJordan.stronglyOperatorCommute_def`, `CommJordan.stronglyOperatorCommute_iff`, `CommJordan.StronglyOperatorCommute.refl`, `CommJordan.StronglyOperatorCommute.symm`, `CommJordan.StronglyOperatorCommute.smul_nonneg`, `CommJordan.StronglyOperatorCommute.operatorCommute`, `CommJordan.StronglyOperatorCommute.inner_eq_inner_eigvals`, `CommJordan.StronglyOperatorCommute.eigvals_add_eq`, `CommJordan.stronglyOperatorCommute_iff_inner_eq_inner_eigvals`, `CommJordan.stronglyOperatorCommute_iff_eigvals_add_eq`
- `CommJordan.IsPermInvariantFun`, `CommJordan.isPermInvariantFun_def`, `CommJordan.isPermInvariantFun_iff`, `CommJordan.isWeaklySpectralFun_comp_eigvals`, `CommJordan.convexOn_comp_eigvals_iff`, `CommJordan.strictConvexOn_comp_eigvals_iff`, `CommJordan.forall_nonneg_comp_eigvals_iff`, `CommJordan.forall_pos_of_ne_zero_comp_eigvals_iff`, `CommJordan.forall_smul_comp_eigvals_iff`, `CommJordan.forall_add_le_comp_eigvals_iff_of_smul_nonneg`, `CommJordan.isStrictlyConvexNorm_comp_eigvals_iff`
- `CommJordan.innerFrechetSubdiff_comp_eigvals_eq_convexSubdiff`, `CommJordan.innerLimitingSubdiff_comp_eigvals_eq_convexSubdiff`, `CommJordan.clarkeGradSubdiff_comp_eigvals_eq_convexSubdiff`, `CommJordan.mem_convexSubdiff_comp_eigvals_iff`, `CommJordan.mem_innerLimitingSubdiff_comp_eigvals_iff`, `CommJordan.mem_clarkeGradSubdiff_comp_eigvals_iff`
- `CommJordan.eigvals_strict_mono_of_strictConvexOn`, `CommJordan.eigvals_strict_mono_of_isStrictlyConvexNorm`, `CommJordan.eigvals_strict_mono_of_strictConvexOn_clarke`, `CommJordan.eigvals_strict_mono_of_isStrictlyConvexNorm_clarke`, `CommJordan.operatorCommute_of_stronglyOperatorCommute_of_eigvals_mono`
- `CommJordan.schattenNorm`, `CommJordan.schattenNorm_def`, `CommJordan.schattenNorm_two`, `CommJordan.isWeaklySpectralFun_schattenNorm`, `CommJordan.isStrictlyConvexNorm_schattenNorm`, `CommJordan.not_isStrictlyConvexNorm_schattenNorm_one`
- `CommJordan.DiagJordan.exists_stronglyOperatorCommute_diagJordanTwo`, `CommJordan.DiagJordan.exists_operatorCommute_not_stronglyOperatorCommute_diagJordanTwo`, `CommJordan.DiagJordan.exists_schattenNorm_one_non_strict_diagJordanTwo`, `CommJordan.DiagJordan.exists_baes_subdiff_separation_diagJordanTwo`, `CommJordan.DiagJordan.exists_stronglyOperatorCommute_nonTransitive_diagJordanTwo`, `CommJordan.DiagJordan.exists_active_witness_transitivity_diagJordanTwo`

**Literature-linked results**

- *theorem, exact match* — Convexity of Jordan Schatten p-norms, strict convexity for 1 &lt; p &lt; infinity, and non-strictness at p = 1 and p = infinity. (4 declarations; Baes 2007)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Baes 2007](https://doi.org/10.1016/j.laa.2006.11.025), *Convexity and differentiability properties of spectral functions and spectral mappings on Euclidean Jordan algebras*; [Sun & Sun 2008](https://doi.org/10.1287/moor.1070.0300), *Löwner's Operator and Spectral Functions in Euclidean Jordan Algebras*


### Symmetric Cones of Squares, Spectral Radius, and Symmetric Matrix Models

`PaperLib.Algebra.Jordan.EuclideanSpectral.SymmetricCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/EuclideanSpectral/SymmetricCone.lean) · 43 public theorems · 4 definitions · 933 lines

Convex cone geometry, spectral radius bounds, compact separation, and concrete matrix models for finite-dimensional Euclidean Jordan algebras over `ℝ` (Faraut–Korányi, *Analysis on Symmetric Cones*, Chapter III):

1. **Symmetric cone of squares (`CommJordan.symmetricCone`)**: On any finite-dimensional Euclidean Jordan algebra `J` (without requiring `IsCanonicalTraceInner J`), the cone of squares `{z : J | ∃ u : J, u * u = z}` coincides with:
- conical combinations of primitive idempotents in some (equivalently every) spectral Jordan frame of `z`;
- `{z : J | ∀ c : J, IsIdempotentElem c → 0 ≤ ⟪z, c⟫_ℝ}`;
- `{z : J | ∀ w : J, 0 ≤ ⟪z, w * w⟫_ℝ}`. Consequently `symmetricCone J` is a closed, salient, self-dual pointed convex cone (`mem_symmetricCone_iff_forall_mem_inner_nonneg`, `isClosed_symmetricCone`, `salient_symmetricCone`), and under `[IsCanonicalTraceInner J]` membership is equivalent to nonnegativity of `eigvals z` (`mem_symmetricCone_iff_eigvals_nonneg`).
2. **Idempotent norm lower bound, spectral radius, and compact negative-eigenvalue separation**:
- Continuity of bilinear Jordan multiplication yields a uniform positive lower bound `μ > 0` on `‖c‖ ^ 2` across all nonzero idempotents `c : J` (`exists_pos_forall_norm_sq_ge_of_isIdempotentElem`), while any Jordan frame `F` satisfies `∑ i, ‖F.idem i‖ ^ 2 = ‖(1 : J)‖ ^ 2` (`sum_norm_sq_idem`).
- `maxAbsSpectralVal x` computes the maximum absolute eigenvalue of `x` independently of the spectral Jordan frame (`maxAbsSpectralVal_eq_fold_of_jordanFrame`), vanishes iff `x = 0`, is absolutely homogeneous (`maxAbsSpectralVal_smul`), satisfies a linear norm bound (`exists_pos_forall_maxAbsSpectralVal_le_mul_norm`), and agrees with the maximum absolute entry of `eigvals x` under `[IsCanonicalTraceInner J]` (`maxAbsSpectralVal_eq_fold_eigvals`).
- Any compact set `S ⊆ J` disjoint from `symmetricCone J` has a uniform strictly negative eigenvalue bound `-α < 0` in every Jordan-frame decomposition (`exists_pos_neg_eigenvalue_of_isCompact_disjoint_symmetricCone`).
3. **Concrete models (`DiagJordan r` and real symmetric matrices `SymmMatrix n`)**:
- Coordinatewise characterizations of `symmetricCone (DiagJordan r)` and `maxAbsSpectralVal` on `DiagJordan r`.
- `CommJordan.SymmMatrix n` equips real `n × n` symmetric matrices (`[Fintype n]`, without requiring `[DecidableEq n]`) with the symmetrized Jordan product `A * B = (1 / 2) • (A B + B A)` and trace inner product `⟪A, B⟫_ℝ = (A B).trace`, instantiating `EuclideanJordanAlgebra (SymmMatrix n)` and `FiniteDimensional ℝ (SymmMatrix n)` and identifying `symmetricCone (SymmMatrix n)` with `Matrix.PosSemidef` (`SymmMatrix.mem_symmetricCone_iff`), together with positive and negative separation witnesses on `SymmMatrix (Fin 2)`.

**Main declarations**

- `CommJordan.inner_mul_self_isIdempotentElem_eq`, `CommJordan.inner_mul_self_isIdempotentElem_nonneg`, `CommJordan.exists_mul_self_iff_forall_inner_mul_self_nonneg`
- `CommJordan.symmetricCone`, `CommJordan.symmetricCone_def`, `CommJordan.mem_symmetricCone_iff`, `CommJordan.mul_self_mem_symmetricCone`, `CommJordan.one_mem_symmetricCone`, `CommJordan.isIdempotentElem_mem_symmetricCone`, `CommJordan.mem_symmetricCone_iff_forall_isIdempotentElem`, `CommJordan.mem_symmetricCone_iff_forall_jordanFrame`, `CommJordan.mem_symmetricCone_iff_exists_jordanFrame`, `CommJordan.mem_symmetricCone_iff_forall_inner_mul_self_nonneg`, `CommJordan.mem_symmetricCone_iff_forall_mem_inner_nonneg`, `CommJordan.isClosed_symmetricCone`, `CommJordan.salient_symmetricCone`, `CommJordan.mem_symmetricCone_iff_eigvals_nonneg`
- `CommJordan.exists_pos_forall_norm_sq_ge_of_isIdempotentElem`, `CommJordan.sum_norm_sq_idem`, `CommJordan.maxAbsSpectralVal`, `CommJordan.maxAbsSpectralVal_eq_fold_of_jordanFrame`, `CommJordan.abs_le_maxAbsSpectralVal_of_jordanFrame`, `CommJordan.maxAbsSpectralVal_nonneg`, `CommJordan.maxAbsSpectralVal_eq_zero_iff`, `CommJordan.maxAbsSpectralVal_smul`, `CommJordan.exists_pos_forall_maxAbsSpectralVal_le_mul_norm`, `CommJordan.maxAbsSpectralVal_eq_fold_eigvals`, `CommJordan.exists_pos_neg_eigenvalue_of_isCompact_disjoint_symmetricCone`
- `CommJordan.DiagJordan.mem_symmetricCone_iff`, `CommJordan.DiagJordan.maxAbsSpectralVal_eq`
- `CommJordan.SymmMatrix`, `CommJordan.SymmMatrix.instEuclideanJordanAlgebra`, `CommJordan.SymmMatrix.instFiniteDimensional`, `CommJordan.SymmMatrix.mem_symmetricCone_iff`, `CommJordan.SymmMatrix.one_fin2_mem_symmetricCone`, `CommJordan.SymmMatrix.diagonal_one_neg_one_notMem_symmetricCone`

**Literature-linked results**

- *theorem, exact match* — Identification of the cone of squares in SymmMatrix with positive semidefinite real symmetric matrices. (2 declarations; Faraut & Korányi 1994)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*


### Direct Products and Extensions of Commutative Jordan Algebras

`PaperLib.Algebra.Jordan.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/Extension.lean) · 40 public theorems · 13 definitions · 638 lines

Over an arbitrary commutative ring `R`, this module develops direct products and extensions of commutative non-associative and Jordan `R`-algebras:

1. **Direct product algebras**: `CommJordan.ProdAlg L M` ($L \oplus M$) with componentwise operations, `IsCommJordan` inheritance, canonical inclusions `inl`, `inr`, projections `fstHom`, `sndHom`, and swap isomorphism `comm`.
2. **Extensions and equivalence**: `CommJordan.IsExtension`, `CommJordan.isExtension_iff_exact`, `CommJordan.IsEquivExtension` (equivalence relation lemmas), `CommJordan.IsTrivialExtension`, `CommJordan.IsSplitExtension`, `CommJordan.IsCentralExtension`, triviality of the kernel multiplication in any central extension (`IsCentralExtension.mul_eq_zero`), first isomorphism theorem `quotientKerEquivOfSurjective`, and equivalence between trivial extensions and `ProdAlg L M` (`isTrivialExtension_iff_isEquivExtension_prodAlg`).

**Main declarations**

- `CommJordan.ProdAlg`, `CommJordan.ProdAlg.inl`, `CommJordan.ProdAlg.inr`, `CommJordan.ProdAlg.fstHom`, `CommJordan.ProdAlg.sndHom`, `CommJordan.ProdAlg.comm`, `CommJordan.ProdAlg.toProdLinearEquiv`
- `CommJordan.IsExtension`, `CommJordan.isExtension_iff_exact`, `CommJordan.isExtension_prodAlg_inl_sndHom`, `CommJordan.isExtension_prodAlg_inr_fstHom`
- `CommJordan.IsEquivExtension`, `CommJordan.isEquivExtension_refl`, `CommJordan.isEquivExtension_symm`, `CommJordan.isEquivExtension_trans`
- `CommJordan.IsTrivialExtension`, `CommJordan.IsSplitExtension`, `CommJordan.IsCentralExtension`, `CommJordan.IsTrivialExtension.isSplitExtension`, `CommJordan.IsCentralExtension.mul_eq_zero`, `CommJordan.quotientKerEquivOfSurjective`, `CommJordan.isTrivialExtension_iff_isEquivExtension_prodAlg`

**Literature-linked results**

- *theorem, exact match* — Exactness characterization of Jordan extensions and equivalence of trivial extensions with direct product extensions. (3 declarations; Jacobson 1968)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*


### Jordan Algebra Factorizations, Canonical Matched Pairs, and Bicrossed Morphisms

`PaperLib.Algebra.Jordan.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/Factorization.lean) · 38 public theorems · 12 definitions · 859 lines

Over an arbitrary commutative ring `R`, this module formalizes factorizations of commutative Jordan algebras into complementary subalgebras, induced canonical matched pairs, and the classification of morphisms between bicrossed products under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CommJordan.canonicalRightAction`, `CommJordan.canonicalLeftAction`, `CommJordan.canonicalBicrossedEquiv`: canonical matched-pair actions and algebra equivalence `S ⋈ T ≃ₙₐ[R] E` induced by complementary non-unital subalgebras `S` and `T` of `E`.
- `NonUnitalAlgHom.rangeEquivOfInjective`, `CommJordan.inducedRightAction`, `CommJordan.inducedLeftAction`, `CommJordan.inducedBicrossedEquiv`: matched-pair actions and algebra equivalence transported along injective embeddings with complementary ranges.
- `CommJordan.FactorizesThrough`: predicate asserting that `E` decomposes as a direct sum of complementary non-unital subalgebras isomorphic to `A` and `V`.
- `CommJordan.IsBicrossedHomQuadruple`: compatibility conditions `(C1)`–`(C6)` for a quadruple of linear maps `(r, s, t, q)`.
- `CommJordan.Bicrossed.homOfQuadruple`, `CommJordan.Bicrossed.quadrupleOfHom`, `CommJordan.Bicrossed.homEquiv`: canonical bijection between bicrossed-product algebra homomorphisms and compatible quadruples of linear maps.

**Main results**

- `CommJordan.isMatchedPair_canonical`, `CommJordan.existsUnique_isMatchedPair_of_isCompl_subalgebra`: existence and uniqueness of the canonical matched pair associated to complementary subalgebras.
- `CommJordan.isMatchedPair_induced`, `CommJordan.existsUnique_isMatchedPair_of_isCompl_range`: existence and uniqueness of the induced matched pair for injective embeddings with complementary ranges.
- `CommJordan.factorizesThrough_bicrossed`, `CommJordan.factorizesThrough_iff_exists_bicrossedEquiv`: factorization theorem characterizing decompositions of a commutative Jordan algebra through bicrossed products.
- `CommJordan.Bicrossed.isBicrossedHomQuadruple_quadrupleOfHom`, `CommJordan.Bicrossed.nonempty_algEquiv_iff_exists_quadruple`: morphism and isomorphism classification for bicrossed products of Jordan algebras.
- `CommJordan.exists_nontrivial_bicrossedHom_rat`, `CommJordan.exists_quadruple_not_isBicrossedHom_rat`: examples and counterexamples over `ℚ`.

**Literature-linked results**

- *theorem, close match* — Factorization characterization via unique matched pairs and classification of homomorphisms and isomorphisms between bicrossed products of Jordan algebras via compatible map quadruples. (6 declarations; Agore & Militaru 2013; Takeuchi 1981)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Agore & Militaru 2013](https://doi.org/10.1007/s00605-013-0537-7), *Extending structures for Lie algebras*; [Majid 1990](https://doi.org/10.2140/pjm.1990.141.311), *Matched pairs of Lie groups associated to solutions of the Yang-Baxter equations*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of hopf algebras*


### Formally Real and Euclidean Jordan Algebras

`PaperLib.Algebra.Jordan.FormallyReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/FormallyReal.lean) · 59 public theorems · 4 definitions · 868 lines

Formally real and Euclidean commutative Jordan algebras over commutative rings, Peirce $1/2$ cubic laws and strict Peirce nondegeneracy, associative and Euclidean trace forms, operator adjointness, Peirce trace orthogonality, orthogonal idempotents, and Euclidean spin-factor and matrix models:

1. **Peirce $1/2$ cubic law and strict formal-real nondegeneracy**: for an idempotent $e = e \circ e$ in a commutative Jordan `R`-algebra with `Invertible (2 : R)`, every $x \in J_{1/2}(e)$ satisfies $U_x(e) = P_0(e)(x \circ x)$ and $2(P_0(e)(x \circ x) \circ x) = x \circ (x \circ x) = 2(P_1(e)(x \circ x) \circ x)$. When `J` is formally real (`IsFormallyReal J`), cubes satisfy $x \circ (x \circ x) = 0 \iff x = 0$, both Peirce components $P_1(e)(x \circ x)$ and $P_0(e)(x \circ x)$ are nonzero for every nonzero $x \in J_{1/2}(e)$, neither `0` nor `1` has a nonzero Peirce $1/2$-space, and finite sums of idempotents vanish if and only if each summand vanishes.
2. **Associative and Euclidean trace forms**: `CommJordan.IsAssocTraceForm` characterizes linear functionals $\tau \colon J \to R$ satisfying $\tau((x \circ y) \circ z) = \tau(x \circ (y \circ z))$, `CommJordan.traceBilinForm` constructs the symmetric bilinear pairing $\langle x, y \rangle_\tau = \tau(x \circ y)$, and `CommJordan.IsEuclideanTraceForm` equips ordered commutative rings with positive-definite associative trace functionals.
3. **Adjointness, Peirce orthogonality, formal reality, and orthogonal idempotents**: associative trace forms make $L_x$ and $U_x$ self-adjoint, annihilate inner derivations (`D ↦ 0` under $\tau$ and skew-adjointness on $\langle \cdot, \cdot \rangle_\tau$), pair $V_{x, w}$ with $V_{w, x}$, and render $J_1(e)$, $J_{1/2}(e)$, and $J_0(e)$ pairwise orthogonal with Pythagorean square-trace decomposition. Over strictly ordered commutative rings, any Euclidean trace form forces `IsFormallyReal J`, nondegeneracy of $\langle \cdot, \cdot \rangle_\tau$, strict trace positivity $\tau(e) > 0$ on nonzero idempotents, and `R`-linear independence of pairwise orthogonal nonzero idempotents.
4. **Euclidean spin-factor model and matrix separation witnesses**: the scalar projection `CommJordan.spinScalarTrace` on `SpinFactor B` is an associative trace form whenever `B` is symmetric, becomes a Euclidean trace form on `SpinFactor (dotBilin R)` over any strictly ordered commutative ring `R` (yielding `IsFormallyReal (SpinFactor (dotBilin R))`), whereas the symmetrized matrix Jordan algebra `(Matrix (Fin 2) (Fin 2) R)ˢʸᵐ` is never formally real over a nontrivial commutative ring with `Invertible (2 : R)`.

**Main declarations**

- `CommJordan.quadOp_idempotent_of_mem_peirceHalf`, `CommJordan.two_smul_peirceProjZero_mul_self_mul_of_mem_peirceHalf`, `CommJordan.two_smul_peirceProjOne_mul_self_mul_of_mem_peirceHalf`, `CommJordan.peirceProjOne_mul_self_mul_eq_peirceProjZero_of_mem_peirceHalf`
- `CommJordan.mul_mul_self_eq_zero_iff`, `CommJordan.peirceProjOne_mul_self_eq_zero_iff_of_mem_peirceHalf`, `CommJordan.peirceProjZero_mul_self_eq_zero_iff_of_mem_peirceHalf`, `CommJordan.peirceProjOne_mul_self_ne_zero_of_mem_peirceHalf`, `CommJordan.peirceProjZero_mul_self_ne_zero_of_mem_peirceHalf`, `CommJordan.exists_ne_zero_smul_peirce_mul_self_of_mem_peirceHalf`, `CommJordan.eq_zero_and_eq_zero_of_isIdempotentElem_add_eq_zero`, `CommJordan.isIdempotentElem_add_of_mul_eq_zero`, `CommJordan.sum_isIdempotentElem_eq_zero_iff`
- `CommJordan.IsAssocTraceForm`, `CommJordan.traceBilinForm`, `CommJordan.IsEuclideanTraceForm`
- `CommJordan.IsAssocTraceForm.isAdjointPair_mulLeft`, `CommJordan.IsAssocTraceForm.isAdjointPair_quadOp`, `CommJordan.IsAssocTraceForm.isAdjointPair_tripleMulOp`, `CommJordan.IsAssocTraceForm.apply_eq_zero_of_mem_innerDerivationIdeal`, `CommJordan.IsAssocTraceForm.traceBilinForm_add_of_mem_innerDerivationIdeal`, `CommJordan.IsAssocTraceForm.apply_jordanInnerDerivation_eq_zero`, `CommJordan.IsAssocTraceForm.traceBilinForm_jordanInnerDerivation_add`, `CommJordan.IsAssocTraceForm.traceBilinForm_eq_zero_of_mem_peirceOne_of_mem_peirceZero`, `CommJordan.IsAssocTraceForm.traceBilinForm_eq_zero_of_mem_peirceOne_of_mem_peirceHalf`, `CommJordan.IsAssocTraceForm.traceBilinForm_eq_zero_of_mem_peirceZero_of_mem_peirceHalf`, `CommJordan.IsAssocTraceForm.trace_mul_self_eq_add_peirce`
- `CommJordan.IsEuclideanTraceForm.isFormallyReal`, `CommJordan.IsEuclideanTraceForm.separatingLeft`, `CommJordan.IsEuclideanTraceForm.separatingRight`, `CommJordan.IsEuclideanTraceForm.trace_pos_of_isIdempotentElem`, `CommJordan.IsEuclideanTraceForm.linearIndependent_of_pairwise_orthogonal_idempotents`
- `CommJordan.spinScalarTrace`, `CommJordan.isAssocTraceForm_spinScalarTrace`, `CommJordan.spinScalarTrace_dotBilin_mul_self`, `CommJordan.isEuclideanTraceForm_spinScalarTrace_dotBilin`, `CommJordan.instIsFormallyRealSpinFactorDotBilin`, `CommJordan.exists_not_isAssocTraceForm_spinFactor_dotBilin`, `CommJordan.exists_isEuclideanTraceForm_spinFactor_dotBilin`, `CommJordan.exists_not_isEuclideanTraceForm_spinFactor_dotBilin`, `CommJordan.not_isFormallyReal_symAlg_matrix_fin_two`

**Literature-linked results**

- *theorem, exact match* — Formal reality from a Euclidean trace form, linear independence of pairwise orthogonal idempotents, and Euclidean trace form on real spin factors. (3 declarations; Faraut & Korányi 1994; Jordan, von Neumann & Wigner 1934)

**Sources**: [Faraut & Korányi 1994](https://doi.org/10.1093/oso/9780198534778.001.0001), *Analysis on Symmetric Cones*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Springer & Veldkamp 2000](https://doi.org/10.1007/978-3-662-12622-6), *Octonions, Jordan Algebras and Exceptional Groups*; [Jordan, von Neumann & Wigner 1934](https://doi.org/10.2307/1968117), *On an Algebraic Generalization of the Quantum Mechanical Formalism*


### McCrimmon Homotopes, Isotopes, and Structure Symmetries of Jordan Algebras

`PaperLib.Algebra.Jordan.Isotope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/Isotope.lean) · 88 public theorems · 17 definitions · 975 lines

Deformed operator products, homotopes, and unital isotopes of commutative Jordan algebras over commutative rings, following M. Koecher and K. McCrimmon:

1. **McCrimmon $u$-homotope carrier**: over any commutative ring `R` and commutative nonassociative `R`-algebra `J` (without assuming `Invertible (2 : R)` or `IsCommJordan J`), we define `CommJordan.JordanHomotope R u` ($J^{(u)}$) with deformed multiplication $x \circ_u y = V_{x, u}(y) = (x \circ u) \circ y + (y \circ u) \circ x - (x \circ y) \circ u$, equipping $J^{(u)}$ with `NonUnitalNonAssocCommRing`, `Module R`, `SMulCommClass`, `IsScalarTower`, and `R`-linear equivalence `JordanHomotope.toJordanLinearEquiv`.
2. **Homotope operators, commutative Jordan identity, and transitivity**: when `IsCommJordan J` and `Invertible (2 : R)`, we prove $x \circ_u x = U_x(u)$, the operator composition laws $U^{(u)}_x = U_x U_u$, $U^{(u)}_{x, z} = U_{x, z} U_u$, and $V^{(u)}_{x, y} = V_{x, U_u(y)}$, deduce `IsCommJordan (JordanHomotope R u)`, and establish iterated homotope transitivity `JordanHomotope.iteratedHomotopeRingEquiv` ($(J^{(u)})^{(v)} \simeq J^{(U_u(v))}$) alongside `JordanHomotope.homotopeOneRingEquiv` ($J^{(1)} \simeq J$).
3. **Unital isotopes, invertibility, recovery of $J$, and structure symmetries**: for `hu : IsJordanInvertible R u` in a unital commutative Jordan `R`-algebra with `Invertible (2 : R)`, we define the unital `R`-algebra `CommJordan.JordanIsotope R hu` with multiplicative identity `hu.inv`, prove `isJordanInvertible_isotope_iff` with explicit inverse $U_{u^{-1}}(x^{-1})$, recover $J$ via `JordanHomotope.iteratedIsotopeRecoverRingEquiv`, and construct the structure homomorphism `quadOpHomotopeRingHom` ($U_w \colon J^{(U_w(u))} \to J^{(u)}$) and isomorphisms `quadOpHomotopeRingEquiv`, `quadOpIsotopeRingEquiv`, and `quadOpMulSelfIsotopeRingEquiv`, together with non-vacuity and separation witnesses on `SpinFactor (dotBilin R)`.

**Main declarations**

- `CommJordan.JordanHomotope`, `CommJordan.JordanHomotope.ofJordan`, `CommJordan.JordanHomotope.toJordan`, `CommJordan.JordanHomotope.toJordanLinearEquiv`
- `CommJordan.JordanHomotope.quadOp_homotope_val`, `CommJordan.JordanHomotope.quadOp_homotope_eq`, `CommJordan.JordanHomotope.polarizedQuadOp_homotope_val`, `CommJordan.JordanHomotope.tripleMulOp_homotope_val`, `CommJordan.JordanHomotope.instIsCommJordan`
- `CommJordan.JordanHomotope.iteratedHomotopeRingEquiv`, `CommJordan.JordanHomotope.homotopeOneRingEquiv`, `CommJordan.JordanHomotope.iteratedIsotopeRecoverRingEquiv`
- `CommJordan.JordanIsotope`, `CommJordan.JordanIsotope.ofJordan`, `CommJordan.JordanIsotope.toJordan`, `CommJordan.isJordanInvertible_isotope_iff`, `CommJordan.quadOpHomotopeRingHom`, `CommJordan.quadOpHomotopeRingEquiv`, `CommJordan.quadOpIsotopeRingEquiv`, `CommJordan.quadOpMulSelfIsotopeRingEquiv`

**Literature-linked results**

- *theorem, exact match* — Structural isotope isomorphism induced by U_u, invertibility of squares, and non-trivial shifted-identity spin-factor isotope. (3 declarations; McCrimmon 2004; Jacobson 1968)

**Sources**: [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [Koecher 1999](https://doi.org/10.1007/bfb0096285), *The Minnesota Notes on Jordan Algebras and Their Applications*


### Jordan–Banach Algebras, JB-Algebras, Quadratic Operators, and Closed Jordan Subalgebras

`PaperLib.Algebra.Jordan.JBAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/JBAlgebra.lean) · 84 public theorems · 23 definitions · 1,340 lines

Foundational theory of non-unital and unital Jordan–Banach algebras over `𝕜 ∈ {ℝ, ℂ}` and real $JB$-algebras, unifying power-associativity, bounded Jordan multiplication and triple/quadratic operators, closed Jordan subalgebras, Neumann-series Jordan invertibility, and single-generated associative subalgebras (Alfsen–Shultz, *Geometry of State Spaces of Operator Algebras*, Chapter 1; Hanche-Olsen–Størmer, *Jordan Operator Algebras*, Chapter 3). All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CommJordan.NonUnitalJordanBanachAlgebra`, `PaperLib.CommJordan.JordanBanachAlgebra`: complete normed commutative Jordan algebras over `𝕜` (`[RCLike 𝕜]`) with submultiplicative Jordan product `‖a * b‖ ≤ ‖a‖ * ‖b‖` (without requiring `‖(1 : A)‖ ≤ 1` in the unital class).
- `PaperLib.CommJordan.NonUnitalJBAlgebra`, `PaperLib.CommJordan.JBAlgebra`: real Jordan–Banach algebras satisfying the $C^*$-square identity `‖a * a‖ = ‖a‖ ^ 2` and positivity-norm inequality `‖a * a‖ ≤ ‖a * a + b * b‖`.
- `PaperLib.CommJordan.jordanTriple`, `PaperLib.CommJordan.jordanTripleMidLM`: normalized Jordan triple product $\{x, y, z\} = (x \circ y) \circ z + (y \circ z) \circ x - (x \circ z) \circ y$.
- `PaperLib.JordanBanach.mulLeftCLM`, `PaperLib.JordanBanach.mulCLM`, `PaperLib.JordanBanach.quadOpCLM`, `PaperLib.JordanBanach.jordanTripleMidCLM`, `PaperLib.CommJordan.quadOpCLM`, `PaperLib.CommJordan.quadOpCLE`: continuous linear and bilinear Jordan operators and bounded quadratic inverses $U_a^{-1} = U_{a^{-1}}$.
- `PaperLib.CommJordan.ClosedJordanSubalgebra`, `PaperLib.CommJordan.ClosedJordanSubalgebra.adjoin`, `PaperLib.CommJordan.ClosedJordanSubalgebra.adjoinTwo`, `PaperLib.CommJordan.singleGenSubalgebra`: closed unital Jordan subalgebras and closed single-generated associative subalgebras.
- `PaperLib.CommJordan.instJBAlgebraReal`, `PaperLib.CommJordan.instJBAlgebraSelfAdjoint`, `PaperLib.JordanBanach.instJordanBanachAlgebraComplex`, `PaperLib.JordanBanach.jordanBanachAlgebraComplexReal`: concrete scalar and $C^*$-self-adjoint instances.

**Main results**

- `PaperLib.JordanBanach.isPowerAssociative`, `PaperLib.JordanBanach.continuous_mul`, `PaperLib.JordanBanach.norm_rightMulPow_le`, `PaperLib.JordanBanach.norm_unitalMulPow_le_of_pos`, `PaperLib.JordanBanach.norm_unitalMulPow_le`, `PaperLib.JordanBanach.norm_quadOp_le_three`, `PaperLib.JordanBanach.norm_jordanTriple_le`: power-associativity, joint continuity of Jordan multiplication, power norm bounds, and elementary quadratic/triple operator bounds.
- `PaperLib.CommJordan.JBAlgebra.norm_one_le`, `PaperLib.CommJordan.JBAlgebra.norm_one`, `PaperLib.CommJordan.jb_norm_one`, `PaperLib.CommJordan.jb_continuous_mul`: unit-norm and continuity consequences in JB-algebras.
- `PaperLib.CommJordan.isJordanInverse_iff_mul_eq_one_and_sq_mul_eq_self`, `PaperLib.CommJordan.isJordanInvertible_one_sub_of_norm_lt_one`, `PaperLib.CommJordan.singleGenSubalgebra_mul_assoc`, `PaperLib.CommJordan.norm_one_sub_sq_le_one`, `PaperLib.CommJordan.isJordanInvertible_one_add_sq`: Jordan inverse characterization, Neumann series invertibility, associativity of single-generated subalgebras, Alfsen–Shultz Lemma 1.6, and invertibility of $1 + x^2$.
- `PaperLib.JordanBanach.not_jbAlgebra_norm_mul_self_le_add_complex`: witness separating real Jordan–Banach algebras from JB-algebras.

**Literature-linked results**

- *theorem, exact match* — Proves power-associativity, continuous quadratic and triple operator bounds, closed subalgebra inheritance, Neumann-series Jordan invertibility, associativity of single-generated subalgebras, Alfsen-Shultz Lemma 1.6, invertibility of 1 + x^2, and complex counterexample. (84 declarations; Alfsen & Shultz 2003; Hanche-Olsen & Størmer 1984; Alfsen, Shultz & Størmer 1978; Wright 1977)

**Sources**: [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Hanche-Olsen & Størmer 1984](https://openalex.org/W659231075), *Jordan Operator Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Alfsen, Shultz & Størmer 1978](https://doi.org/10.1016/0001-8708(78)90044-0), *A Gelfand-Neumark theorem for Jordan algebras*; [Wright 1977](https://doi.org/10.1307/mmj/1029001946), *Jordan C*-algebras*


### Continuous Functional Calculus in Unital JB-Algebras

`PaperLib.Algebra.Jordan.JBFunctionalCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/JBFunctionalCalculus.lean) · 18 public theorems · 16 definitions · 1,474 lines

Gelfand–Naimark continuous functional calculus for single-generated closed associative subalgebras of a unital $JB$-algebra over $\mathbb{R}$ (Alfsen–Shultz, *Geometry of State Spaces of Operator Algebras*, Chapter 1; Hanche-Olsen–Størmer, *Jordan Operator Algebras*, Chapter 3):

1. **Jordan spectrum**: `CommJordan.jbSpectrum a` is a nonempty compact subset of $[-\|a\|, \|a\|]$, defined as the real spectrum of `a` inside the closed associative subalgebra generated by `a`.
2. **Continuous functional calculus**: `CommJordan.jbCfcHom a` is the unique isometric unital algebra homomorphism $C(\mathrm{Sp}(a), \mathbb{R}) \toₗᵢ[\mathbb{R}] A$ with image inside `CommJordan.singleGenSubalgebra a` sending the coordinate function to `a`, satisfying the spectral mapping theorem $\mathrm{Sp}(\Phi_a(f)) = f(\mathrm{Sp}(a))$; `CommJordan.jbCfc a f : A` extends this to scalar functions `f : ℝ → ℝ` continuous on `CommJordan.jbSpectrum a`, obeying the composition law $g(f(a)) = (g \circ f)(a)$.

**Main declarations**

- `CommJordan.jbSpectrum`, `CommJordan.jbSpectrum_nonempty`, `CommJordan.isCompact_jbSpectrum`, `CommJordan.mem_jbSpectrum_norm_le`, `CommJordan.instCompactSpaceJbSpectrum`, `CommJordan.instNonemptyJbSpectrum`
- `CommJordan.jbCfcHom`, `CommJordan.jbCfcHom_one`, `CommJordan.jbCfcHom_mul`, `CommJordan.jbCfcHom_id`, `CommJordan.jbCfcHom_mem_singleGenSubalgebra`, `CommJordan.jbCfcHom_unique`, `CommJordan.jbSpectrum_jbCfcHom`
- `CommJordan.jbCfc`, `CommJordan.jbCfc_apply_of_continuousOn`, `CommJordan.jbCfc_one`, `CommJordan.jbCfc_id`, `CommJordan.jbCfc_mem_singleGenSubalgebra`, `CommJordan.jbCfc_add`, `CommJordan.jbCfc_smul`, `CommJordan.jbCfc_mul`, `CommJordan.jbSpectrum_jbCfc`, `CommJordan.jbCfc_comp`

**Literature-linked results**

- *theorem, exact match* — Uniqueness, spectral mapping theorem, and composition law for the continuous functional calculus in unital JB-algebras. (3 declarations; Alfsen & Shultz 2003; Hanche-Olsen & Størmer 1984; Alfsen, Shultz & Størmer 1978)

**Sources**: [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Hanche-Olsen & Størmer 1984](https://openalex.org/W659231075), *Jordan Operator Algebras*; [Alfsen, Shultz & Størmer 1978](https://doi.org/10.1016/0001-8708(78)90044-0), *A Gelfand-Neumark theorem for Jordan algebras*


### Real Powers and Operator Convexity in Unital JB-Algebras

`PaperLib.Algebra.Jordan.JBOperatorConvex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/JBOperatorConvex.lean) · 32 public theorems · 6 definitions · 1,270 lines

Real power calculus and operator convexity in a nontrivial unital $JB$-algebra over $\mathbb{R}$ (Alfsen–Shultz, *Geometry of State Spaces of Operator Algebras*, §1.3; Hanche-Olsen–Størmer, *Jordan Operator Algebras*, §3.3; Wang–Wang, *An extension of the weighted geometric mean in unital JB-algebras*):

1. **Continuous functional calculus for real powers**: `CommJordan.jbRpow a r` ($a^r$ for $a \ge 0, r \ge 0$ and for $a > 0, r \in \mathbb{R}$), power identities $a^{r+s} = a^r \circ a^s$, $(a^r)^s = a^{rs}$, $(a^r)^{-1} = a^{-r} = (a^{-1})^r$, and quadratic power action $U_{a^r}(a^s) = a^{2r+s}$.
2. **Operator monotonicity, concavity, and convexity**: `CommJordan.IsOperatorMonotoneOn`, `CommJordan.IsOperatorConcaveOn`, `CommJordan.IsOperatorConvexOn`, inversion formula $(U_a(b))^{-1} = U_{a^{-1}}(b^{-1})$, and operator convexity of $a \mapsto a^{-1}$ on $A_+^\times$.
3. **Integral representations and operator convexity of fractional powers**: lifting scalar integral representations (`Real.exists_measure_rpow_eq_integral_rpowIntegrand₀₁` and `Real.exists_measure_rpow_eq_integral_rpowIntegrand₁₂`) to $JB$-algebras via Bochner integration and closed convex cone invariance (`FractionalEvolution.integral_mem_closed_convexCone`), establishing operator convexity of $a \mapsto a^r$ for $r \in [1, 2]$ on $A_+$ and for $r \in [-1, 0]$ on $A_+^\times$, as well as operator concavity for $r \in [0, 1]$ on $A_+$.

**Main declarations**

- `CommJordan.jbPositiveCone`, `CommJordan.IsJBPosInvertible.isJBPositive`, `CommJordan.IsJBPosInvertible.isJordanInvertible`
- `CommJordan.jbRpow`, `CommJordan.jbRpow_zero`, `CommJordan.jbRpow_one`, `CommJordan.jbRpow_two`, `CommJordan.jbRpow_neg_one`, `CommJordan.jbRpow_mem_singleGenSubalgebra`, `CommJordan.jbRpow_nonneg`, `CommJordan.jbRpow_posInvertible`, `CommJordan.jbRpow_add`, `CommJordan.jbRpow_add_of_nonneg`, `CommJordan.jbRpow_mul`, `CommJordan.jbRpow_mul_of_nonneg`, `CommJordan.jbRpow_inv`, `CommJordan.jbRpow_inv_eq_inv_jbRpow`, `CommJordan.quadOp_jbRpow_apply_jbRpow`, `CommJordan.quadOp_jbRpow_half_one`, `CommJordan.quadOp_jbRpow_neg_half_self`
- `CommJordan.IsOperatorMonotoneOn`, `CommJordan.IsOperatorConcaveOn`, `CommJordan.IsOperatorConvexOn`, `CommJordan.isOperatorConvexOn_iff_neg_concave`, `CommJordan.IsOperatorConvexOn.add`, `CommJordan.IsOperatorConvexOn.smul`
- `CommJordan.isJordanInvertible_quadOp_inv`, `CommJordan.inv_anti_of_posInvertible`, `CommJordan.isOperatorConvexOn_inv`
- `CommJordan.isOperatorConcaveOn_jbRpow_Icc_zero_one`, `CommJordan.isOperatorConvexOn_jbRpow_Icc_one_two`, `CommJordan.isOperatorConvexOn_jbRpow_Icc_neg_one_zero`

**Literature-linked results**

- *theorem, exact match* — Order-reversing and operator convexity of Jordan inversion, operator concavity of x^p for p in [0, 1], and operator convexity for p in [1, 2]. (4 declarations; Löwner 1934; Alfsen & Shultz 2003; Bhatia 1997)

**Sources**: [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Hanche-Olsen & Størmer 1984](https://openalex.org/W659231075), *Jordan Operator Algebras*; [Bhatia 1997](https://doi.org/10.1007/978-1-4612-0653-8), *Matrix Analysis*; [Löwner 1934](https://doi.org/10.1007/bf01170633), *Über monotone Matrixfunktionen*


### Positive Cone, Ordered Banach Space Structure, and Quadratic Operator Positivity in JB-Algebras

`PaperLib.Algebra.Jordan.JBOrderCone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/JBOrderCone.lean) · 19 public theorems · 2 definitions · 846 lines

Order structure of a unital $JB$-algebra over $\mathbb{R}$ (Alfsen–Shultz, *Geometry of State Spaces of Operator Algebras*, Chapter 1, §1.3; Hanche-Olsen–Størmer, *Jordan Operator Algebras*, Chapter 3, §3.3):

1. **Positive cone and strictly positive elements**: `CommJordan.IsJBPositive a` ($a \ge 0$, defined by $\|\,\|a\|\cdot 1 - a\| \le \|a\|$) and `CommJordan.IsJBPosInvertible a` ($a > 0$, meaning $a \ge 0$ and $a$ is Jordan-invertible), together with spectral and square characterizations ($\mathrm{Sp}(a) \subseteq [0, \infty) \iff a \ge 0 \iff \exists x, a = x^2$).
2. **Closed proper convex cone and scoped order instances**: `CommJordan.isJBPositive_add`, `CommJordan.isJBPositive_smul`, `CommJordan.isJBPositive_antisymm`, `CommJordan.isClosed_isJBPositive`, and `scoped[CommJordan.JBOrder]` instances equipping `A` with `PartialOrder`, `IsOrderedAddMonoid`, `PosSMulStrictMono ℝ`, and `OrderClosedTopology`.
3. **Jacobson spectrum symmetry and positivity of quadratic operators**: `CommJordan.isJordanInvertible_one_add_quadOp_mul_self_iff` and `CommJordan.quadOp_nonneg` ($b \ge 0 \implies U_a(b) \ge 0$) as well as `CommJordan.quadOp_posInvertible` ($b > 0 \wedge a \text{ invertible} \implies U_a(b) > 0$).

**Main declarations**

- `CommJordan.IsJBPositive`, `CommJordan.IsJBPosInvertible`
- `CommJordan.isJBPositive_iff_jbSpectrum_subset_Ici`, `CommJordan.isJBPositive_iff_exists_sq`, `CommJordan.isJBPositive_of_jbCfc`, `CommJordan.isJBPosInvertible_iff_jbSpectrum_subset_Ioi`, `CommJordan.isJBPosInvertible_iff_exists_isJordanInvertible_sq`, `CommJordan.IsJBPosInvertible.exists_pos_smul_one_le`
- `CommJordan.isJBPositive_zero`, `CommJordan.isJBPositive_one`, `CommJordan.isJBPositive_sq`, `CommJordan.isJBPositive_smul`, `CommJordan.isJBPositive_add`, `CommJordan.isJBPositive_antisymm`, `CommJordan.isClosed_isJBPositive`, `CommJordan.isJBPositive_of_add_pos_smul_one`
- `CommJordan.JBOrder.instPartialOrderJBAlgebra`, `CommJordan.JBOrder.instIsOrderedAddMonoidJBAlgebra`, `CommJordan.JBOrder.instPosSMulStrictMonoJBAlgebra`, `CommJordan.JBOrder.instOrderClosedTopologyJBAlgebra`
- `CommJordan.isJordanInvertible_one_add_quadOp_mul_self_iff`, `CommJordan.quadOp_nonneg`, `CommJordan.quadOp_posInvertible`

**Literature-linked results**

- *theorem, exact match* — Characterization of positivity via squares and spectra, convex cone closure under addition, and positivity preservation of U_a. (5 declarations; Alfsen & Shultz 2003; Hanche-Olsen & Størmer 1984)

**Sources**: [Alfsen & Shultz 2003](https://doi.org/10.1007/978-1-4612-0019-2), *Geometry of State Spaces of Operator Algebras*; [Hanche-Olsen & Størmer 1984](https://openalex.org/W659231075), *Jordan Operator Algebras*


### Matched Pairs, Bicrossed Products, and Semidirect Extensions of Jordan Algebras

`PaperLib.Algebra.Jordan.MatchedPair` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/MatchedPair.lean) · 63 public theorems · 15 definitions · 1,355 lines

Over an arbitrary commutative ring `R`, this module develops:

1. **Matched pairs of commutative Jordan algebras**: `CommJordan.IsMatchedPair` for `R`-bilinear maps `actR : V →ₗ[R] A →ₗ[R] V` and `actL : V →ₗ[R] A →ₗ[R] A`, pairing a right action of `A` on `V` and a left action of `V` on `A` via the six compatibility identities `(MP1)`–`(MP6)` (note: `(MP4)` carries the homogeneous degree-$(2, 0, 1, 1)$ term $(y \triangleright (x \triangleright a)) a$).
2. **Bicrossed products**: the bilinear operation `CommJordan.bicrossedMul` and bundled carrier `CommJordan.Bicrossed actR actL` ($A \bowtie V$) with canonical embeddings `inl`, `inr`, complementary ranges `isCompl_range_inl_range_inr`, and the characterization `CommJordan.isMatchedPair_iff_isCommJordan_bicrossed`: $A \bowtie V$ is a commutative Jordan algebra if and only if $(A, V, \triangleleft, \triangleright)$ is a matched pair.
3. **Semidirect products, null split extensions, and split monomorphisms**: `CommJordan.IsLeftSemidirectPair` (`(L1)`–`(L3)`), `CommJordan.IsRightSemidirectPair` (`(R1)`–`(R3)`), the null split extension of a Jordan algebra by a Jordan bimodule (`CommJordan.IsBimodule.isRightSemidirectPair_abelian`), and the equivalence between right semidirect products and split monomorphisms of Jordan algebras (`NonUnitalAlgHom.splitEquivRightSemidirect`).
4. **Nontrivial positive and negative witnesses**: an explicit $5$-dimensional nonassociative Jordan matched pair over `ℚ` with both `actR ≠ 0` and `actL ≠ 0`, contrasted with actions satisfying `IsRightAction` and `IsLeftAction` that fail `IsMatchedPair`.

**Main declarations**

- `CommJordan.IsMatchedPair`, `CommJordan.isMatchedPair_def`, `CommJordan.isMatchedPair_iff`, `CommJordan.isMatchedPair_zero`
- `CommJordan.bicrossedMul`, `CommJordan.Bicrossed`, `CommJordan.Bicrossed.toProdEquiv`, `CommJordan.Bicrossed.inl`, `CommJordan.Bicrossed.inr`, `CommJordan.Bicrossed.isCompl_range_inl_range_inr`, `CommJordan.IsMatchedPair.isCommJordan_bicrossed`, `CommJordan.isMatchedPair_iff_isCommJordan_bicrossed`
- `CommJordan.IsLeftSemidirectPair`, `CommJordan.isLeftSemidirectPair_iff_isMatchedPair_zero`, `CommJordan.isLeftSemidirectPair_iff_isCommJordan`
- `CommJordan.IsRightSemidirectPair`, `CommJordan.isRightSemidirectPair_iff_isMatchedPair_zero`, `CommJordan.isRightSemidirectPair_iff_isCommJordan`
- `CommJordan.IsBimodule.abelianRightAction`, `CommJordan.IsBimodule.isRightSemidirectPair_abelian`, `CommJordan.IsBimodule.isCommJordan_nullSplitExt`
- `CommJordan.Bicrossed.fstHomOfActLZero`, `CommJordan.Bicrossed.ker_fstHomOfActLZero`, `CommJordan.Bicrossed.isTwoSidedIdealSubmodule_range_inr_of_actL_zero`, `NonUnitalAlgHom.kerSubalgebra`, `NonUnitalAlgHom.splitRightAction`, `NonUnitalAlgHom.isRightSemidirectPair_splitRightAction`, `NonUnitalAlgHom.splitEquivRightSemidirect`
- `CommJordan.exists_nonzero_isMatchedPair_rat`, `CommJordan.exists_actions_not_isMatchedPair_rat`

**Literature-linked results**

- *theorem, close match* — Characterization of semidirect pairs as Jordan bicrossed products and the classical split-null extension theorem for Jordan bimodules. (3 declarations; Agore & Militaru 2013; Jacobson 1968)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Agore & Militaru 2013](https://doi.org/10.1007/s00605-013-0537-7), *Extending structures for Lie algebras*; [Majid 1990](https://doi.org/10.2140/pjm.1990.141.311), *Matched pairs of Lie groups associated to solutions of the Yang-Baxter equations*; [Takeuchi 1981](https://doi.org/10.1080/00927878108822621), *Matched pairs of groups and bismash products of hopf algebras*


### Bilinear Transport, Central-Component Criteria, and Orbit Equivalence of Jordan Extensions

`PaperLib.Algebra.Jordan.OrbitCriterion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/OrbitCriterion.lean) · 7 public theorems · 3 definitions · 638 lines

Reusable theory of Jordan structures and linear transport on `LinearMap.BilinAlg`, quotient-annihilator central extension realizations, and cohomological criteria for central components and isomorphism of central extensions of commutative Jordan algebras:

1. **Jordan structures and linear transport on `LinearMap.BilinAlg`**: commutative Jordan ring constructors (`CommJordan.bilinAlgCommRingOfSymm`, `CommJordan.bilinAlgIsCommJordanOf`) and linear-equivalence transport (`CommJordan.transportMul`, `CommJordan.transportAlgEquiv`).
2. **Coordinate central-extension realization** (`CommJordan.CentralExt.exists_equiv_fin_quotient_annihilator`): every Jordan `K`-algebra `J` with `s`-dimensional annihilator is isomorphic to `CentralExt θ` for some `θ : cocycleSubmodule K (J ⧸ annihilatorIdeal K J) (Fin s → K)` with `Z(J ⧸ Z(J)) ∩ θ^⊥ = ⊥`.
3. **Central-component criterion** (`CommJordan.CentralExt.hasCentralComponent_iff_not_linearIndependent`): when `Z(J) ∩ θ^⊥ = ⊥`, `CentralExt θ` has a nonzero central component iff the coordinate classes `[θᵢ] ∈ H²(J, K)` are linearly dependent.
4. **Isomorphism criterion** (`CommJordan.CentralExt.equiv_iff_exists_aut_map_coordSpan`): two central-component-free central extensions `CentralExt θ` and `CentralExt θ'` are isomorphic iff their coordinate spans `coordSpan θ` and `coordSpan θ'` lie in the same `Aut(J)`-orbit in `H²(J, K)`.

**Main declarations**

- `CommJordan.bilinAlgCommRingOfSymm`, `CommJordan.bilinAlgIsCommJordanOf`, `CommJordan.transportMul`, `CommJordan.transportAlgEquiv`
- `CommJordan.CentralExt.exists_equiv_fin_quotient_annihilator`
- `CommJordan.CentralExt.hasCentralComponent_iff_not_linearIndependent`
- `CommJordan.CentralExt.equiv_iff_exists_aut_map_coordSpan`

**Literature-linked results**

- *theorem, exact match* — Cohomological linear-independence criterion for absence of central components and automorphism-orbit equivalence of central extensions. (3 declarations; Kashuba & Martin 2017)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Kashuba & Martin 2017](https://doi.org/10.1016/j.jpaa.2017.04.018), *Geometric classification of nilpotent Jordan algebras of dimension five*


### Quadratic Operators, Macdonald's Fundamental Formula, and Jordan Inverses

`PaperLib.Algebra.Jordan.QuadraticOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/QuadraticOperator.lean) · 88 public theorems · 5 definitions · 969 lines

Operator calculus of commutative Jordan algebras over commutative rings (Jacobson, McCrimmon):

1. **Polarized quadratic and triple multiplication operators**: over `[CommRing R]` and `[NonUnitalNonAssocCommRing J]` (without `Invertible (2 : R)` or `IsCommJordan J`), we define `CommJordan.polarizedQuadOp` ($U_{x, z} = U_{x+z} - U_x - U_z$), `CommJordan.tripleMulOp` ($V_{x, y} = L_{x \circ y} + [L_x, L_y]$), their `R`-bilinear bundlings `polarizedQuadOpBilin` and `tripleMulOpBilin`, and unital specializations.
2. **Commutation and polarized operator identities**: over commutative Jordan `R`-algebras we prove $L_x U_x = U_x L_x$, $U_x(x) = x \circ (x \circ x)$, and $V_{x, y} \pm V_{y, x}$ without `Invertible (2 : R)`, and with `Invertible (2 : R)` we prove anticommutator/commutator shifting, $U_{x \circ x} = U_x^2$, and symmetric composition laws (valid in characteristic `3`).
3. **Macdonald's fundamental formula**: with `Invertible (2 : R)`, we prove $U_{U_x(y)} = U_x U_y U_x$, $U_{U_x(y), U_x(z)} = U_x U_{y, z} U_x$, and triple-product composition laws.
4. **Operator characterization and algebra of Jordan inverses**: over unital commutative Jordan `R`-algebras with `Invertible (2 : R)`, we prove `List.TFAE` between `IsJordanInvertible R x`, `IsUnit (quadOp R x)`, surjectivity of `quadOp R x`, and $1 \in \mathrm{range}(U_x)$, uniqueness and `IsJordanInvertible.inv`, operator inverse and commutation laws, symmetry, `quadOp` and unit-scalar closure, and witnesses on `SpinFactor (dotBilin R)`.

**Main declarations**

- `CommJordan.polarizedQuadOp`, `CommJordan.polarizedQuadOpBilin`, `CommJordan.tripleMulOp`, `CommJordan.tripleMulOpBilin`
- `CommJordan.commute_mulLeft_quadOp`, `CommJordan.quadOp_mul_self`, `CommJordan.quadOp_mul_mulLeft_add_mulLeft_mul_quadOp`, `CommJordan.two_smul_polarizedQuadOp_mul_mulLeft_mul_quadOp_add`, `CommJordan.two_smul_tripleMulOp_mul_quadOp`
- `CommJordan.quadOp_quadOp`, `CommJordan.polarizedQuadOp_quadOp`, `CommJordan.triple_quadOp_quadOp`
- `CommJordan.isJordanInvertible_tfae`, `CommJordan.IsJordanInverse.unique`, `CommJordan.IsJordanInvertible.inv`, `CommJordan.isJordanInvertible_quadOp_iff`

**Literature-linked results**

- *theorem, exact match* — Quadratic-operator invertibility identities, equivalent criteria for Jordan invertibility (unit/surjective U_a), and invertibility of U_a(b). (3 declarations; Macdonald 1960; Jacobson 1968; McCrimmon 2004)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Macdonald 1960](https://doi.org/10.1112/plms/s3-10.1.395), *Jordan Algebras with Three Generators*


### Skjelbred--Sund Classification of Finite-Dimensional Nilpotent Jordan Algebras

`PaperLib.Algebra.Jordan.SkjelbredSund` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/Jordan/SkjelbredSund.lean) · 21 public theorems · 18 definitions · 1,275 lines

Reusable theory completing the Jordan analogue of the Skjelbred--Sund method for finite-dimensional nilpotent commutative Jordan algebras over an arbitrary field `K`:

1. **Central-component decomposition and cancellation**: `CommJordan.hasCentralComponent_iff_exists_prodAlg_abelian`, `CommJordan.hasCentralComponent_nilpotent_iff`, `CommJordan.equiv_of_prodAlg_abelian_equiv`, `CommJordan.equiv_abelian_of_finrank_eq_one`, and `CommJordan.one_le_finrank_annihilator_lt_of_not_hasCentralComponent`.
2. **Allowable subspaces and fixed-quotient Skjelbred--Sund bijection**: `CommJordan.CommJordanAlg`, `CommJordan.allowableSubspaces`, `CommJordan.autOrbitSetoid`, `CommJordan.cocycleOfAllowable`, `CommJordan.FixedQuotientExtension`, and `CommJordan.extOfAllowableEquiv`.
3. **Global Skjelbred--Sund classification bijection**: `CommJordan.FiniteNilpotentJordan`, `CommJordan.NoCentralCompNilpotentJordan`, universe-lowering constructors `.ofUniversal`, `CommJordan.skjelbredSundEquiv`, and a sharp two-orbit rational witness `CommJordan.skjelbredSund_dim_three_rank_one_rat`.

**Main declarations**

- `CommJordan.hasCentralComponent_iff_exists_prodAlg_abelian`, `CommJordan.hasCentralComponent_nilpotent_iff`, `CommJordan.equiv_of_prodAlg_abelian_equiv`, `CommJordan.equiv_abelian_of_finrank_eq_one`, `CommJordan.one_le_finrank_annihilator_lt_of_not_hasCentralComponent`
- `CommJordan.CommJordanAlg`, `CommJordan.CommJordanAlg.isoSetoid`, `CommJordan.allowableSubspaces`, `CommJordan.autOrbitSetoid`, `CommJordan.cocycleOfAllowable`, `CommJordan.FixedQuotientExtension`, `CommJordan.fixedQuotientSetoid`, `CommJordan.extOfAllowableEquiv`
- `CommJordan.FiniteNilpotentJordan`, `CommJordan.finiteNilpotentJordanSetoid`, `CommJordan.FiniteNilpotentJordan.ofUniversal`, `CommJordan.NoCentralCompNilpotentJordan`, `CommJordan.noCentralCompNilpotentJordanSetoid`, `CommJordan.NoCentralCompNilpotentJordan.ofUniversal`, `CommJordan.skjelbredSundEquiv`, `CommJordan.skjelbredSund_dim_three_rank_one_rat`

**Literature-linked results**

- *theorem, exact match* — Absence of central components for allowable subspaces, orbit-isomorphism correspondence, and explicit dimension-3 classification witness over Q. (4 declarations; Kashuba & Martin 2017)

**Sources**: [Jacobson 1968](https://doi.org/10.1090/coll/039), *Structure and Representations of Jordan Algebras*; [McCrimmon 2004](https://doi.org/10.1007/b97489), *A Taste of Jordan Algebras*; [Kashuba & Martin 2017](https://doi.org/10.1016/j.jpaa.2017.04.018), *Geometric classification of nilpotent Jordan algebras of dimension five*


