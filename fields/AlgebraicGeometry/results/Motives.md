# Motives

Area `PaperLib.AlgebraicGeometry.Motives` of DeepMind's PaperLib: 24 modules, 1,080 public theorems, 416 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BigradedSphere` | 51 | Bigraded Motivic Spheres and Voevodsky Connectivity |
| `GaloisDescent` | 59 | Finite-Group Invariants, Galois Descent, Artin Motives, and Weight-Projector Uniqueness |
| `JannsenLemma` | 33 | Signed Graded Realizations, Trace Radicals, and Jannsen's Algebraic Semisimplicity Lemma |
| `KimuraClosure` | 29 | Kimura Tensor and Biproduct Closure |
| `KimuraNilpotence` | 31 | Kimura–O'Sullivan–André–Kahn Nilpotence, Conservativity, and Idempotent Lifting |
| `LefschetzEquivalence` | 57 | Projective Cellular Scissor Decompositions and Lefschetz Equivalence |
| `MilnorKTheory` | 73 | Graded Milnor $K$-Theory, Tame Residue Homomorphisms, and Weight-$1$ Higher Chow Groups |
| `MotivicIntegrationLogarithmic/MotivicZeta/ZetaSeries` | 21 | Logarithmic Motivic Zeta Series, Denef–Loeser Rationality, and Star-Subdivision Invariance |
| `NagataHigman` | 22 | Characteristic-Zero Nagata–Higman Ideal Nilpotence and Newton–Hensel Idempotent Lifting |
| `NegligibleIdeal` | 49 | Numerical Negligible Tensor Ideals and Jannsen's Semisimplicity Theorem for Pure Motives |
| `NoriDiagram/Basic` | 13 | Nori's Diagram Endomorphism Algebras, Finiteness, and Comodule Corestriction |
| `NoriDiagram/Coalgebra` | 19 | Nori's Diagram Endomorphism Coalgebra, Functoriality, and Canonical Lift |
| `NoriDiagram/Universal` | 14 | Nori's Universal Coalgebra Comparison Theorem and Pure vs Mixed Witnesses |
| `PointedSplitting` | 41 | Spanier--Whitehead Duality, Homotopy Rational Points, and Pointed Biproduct Splittings |
| `ProjectiveChowMotive/BraidedKaroubi` | 78 | Braided, Symmetric, Linear, and Pivotal Structures on Karoubi Envelopes |
| `ProjectiveChowMotive/LefschetzCancellation` | 26 | Lefschetz Tensor Cancellation and Iterated Right Lefschetz Powers |
| `ProjectiveChowMotive/ManinDecomposition` | 99 | Manin's Identity Principle and Orthogonal Projector Decompositions |
| `ProjectiveChowMotive/PoincareDuality` | 9 | Motivic Poincaré Duality Shifts and Twisted Hom Gradings |
| `ProjectiveChowMotive/ProjectiveBundleMotive` | 82 | Grothendieck–Manin Projective Bundle Motive Decomposition |
| `ProjectiveChowMotive/TateTwist` | 36 | Formal Tate-Twist Category and Stabilization Autoequivalences |
| `PureMotive` | 64 | Pure Graded Motives, Tate Twists, and Manin's Identity Principle |
| `SemisimpleKaroubi` | 25 | Von Neumann Regularity, Karoubi Envelopes, and Semisimple Endomorphism Algebras |
| `SymmetricProjector` | 96 | Symmetric Tensor Projectors, Kimura Finite-Dimensionality, and André–Kahn Partial Traces |
| `TateCategory` | 53 | Abstract Tate Motive Categories, Split Tate Rank, Multiplicity, and Reduced Motives |

### Bigraded Motivic Spheres and Voevodsky Connectivity

`PaperLib.AlgebraicGeometry.Motives.BigradedSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/BigradedSphere.lean) · 51 public theorems · 27 definitions · 823 lines

This module formalizes bigraded motivic sphere families $S^{p,q} = S_s^{p-q} \wedge \mathbb{G}_m^{\wedge q}$ in monoidal categories, two-sided smash invertibility and tensor self-equivalences $\mathcal{C} \simeq \mathcal{C}$, Voevodsky's connectivity property $\mathrm{Hom}(S^{0,0}, S^{p,q}) = 0$ for $p > q$, Picard line-bundle spheres in `Discrete (LineBundleClass X)` on schemes specialized to Serre's twisting sheaf $\mathcal{O}_{\mathbb{P}^1_K}(1)$ and the relative differentials bundle $\Omega^1_{\mathbb{P}^1_K/K} \cong \mathcal{O}_{\mathbb{P}^1_K}(-2)$ over $\mathbb{P}^1_K = \mathrm{Proj}\,K[X_0, X_1]$, and global-section cochain-complex realizations over $\mathrm{Mod}_{\Gamma(X, \top)}$ on nonempty schemes (including the affine line $\mathbb{A}^1_K = \mathrm{Spec}(K[X])$).

**Main definitions**

- `PaperLib.AlgebraicGeometry.BigradedSphere`, `PaperLib.AlgebraicGeometry.BigradedSphere.simplicialCircle`, `PaperLib.AlgebraicGeometry.BigradedSphere.gmSphere`, `PaperLib.AlgebraicGeometry.BigradedSphere.tateSphere`, `PaperLib.AlgebraicGeometry.BigradedSphere.tensorSphereEquivalence`: bigraded motivic spheres and smash-product self-equivalences.
- `PaperLib.AlgebraicGeometry.BigradedSphere.HasVoevodskyConnectivity`: Voevodsky's connectivity property.
- `PaperLib.AlgebraicGeometry.picardBigradedSphere`, `PaperLib.AlgebraicGeometry.projLineTwistingSheaf`, `PaperLib.AlgebraicGeometry.projLineTwistingClass`, `PaperLib.AlgebraicGeometry.projLineTateBigradedSphere`: Picard line-bundle spheres and Serre's twisting sheaf on $\mathbb{P}^1_K$.
- `PaperLib.AlgebraicGeometry.schemeGlobalSphere`, `PaperLib.AlgebraicGeometry.schemeGlobalBigradedSphere`, `PaperLib.AlgebraicGeometry.trivialBigradedSphere`: global-section cochain-complex realizations.

**Main results**

- `PaperLib.AlgebraicGeometry.projLineTwistingSheaf_mk_eq_zpow`, `PaperLib.AlgebraicGeometry.projLineTwistingClass_ne_one`, `PaperLib.AlgebraicGeometry.lineBundleClass_relativeDifferentials_projectiveLine`, `PaperLib.AlgebraicGeometry.not_nonempty_projLineTateBigradedSphere_zero_iso_tate`: twisting and canonical classes on $\mathbb{P}^1_K$ and non-triviality of the Tate sphere.
- `PaperLib.AlgebraicGeometry.hasVoevodskyConnectivity_schemeGlobalBigradedSphere`, `PaperLib.AlgebraicGeometry.exists_hasVoevodskyConnectivity_affineLine`, `PaperLib.AlgebraicGeometry.exists_not_hasVoevodskyConnectivity_affineLine`: connectivity and non-tautology realizations on nonempty schemes and $\mathbb{A}^1_K$.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Cisinski & Déglise 2019](https://doi.org/10.1007/978-3-030-33242-6), *Triangulated Categories of Mixed Motives*


### Finite-Group Invariants, Galois Descent, Artin Motives, and Weight-Projector Uniqueness

`PaperLib.AlgebraicGeometry.Motives.GaloisDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/GaloisDescent.lean) · 59 public theorems · 37 definitions · 1,404 lines

1. Reynolds idempotents, `fixedObj`, universal Hom/Chow equivalences, biproducts, towers, and monoidal / sign-involution vanishing.

**Main declarations**

- `CategoryTheory.reynoldsProjector`, `CategoryTheory.fixedObj`, `CategoryTheory.fixedObjIncl`, `CategoryTheory.fixedObjProj`, `CategoryTheory.homInvariants`, `CategoryTheory.coHomInvariants`, `CategoryTheory.homFixedObjLinearEquiv`, `CategoryTheory.fixedObjHomLinearEquiv`, `CategoryTheory.chowHomFixedObjLinearEquiv`, `CategoryTheory.chowCohomFixedObjLinearEquiv`, `CategoryTheory.fixedObjIsoOfEquivariantIso`, `CategoryTheory.fixedObjBiprodIso`, `CategoryTheory.fixedObjProdIso`, `CategoryTheory.isZero_fixedObj_of_exists_neg_id`, `CategoryTheory.fixedObjTensorIsoOfTrivialLeft`
- `CategoryTheory.IsGaloisDescentFunctor`, `CategoryTheory.galoisInvariantHom`, `CategoryTheory.galoisMapLinearEquiv`, `CategoryTheory.isIso_of_map_isIso`, `CategoryTheory.isoOfEquivariantIso`, `CategoryTheory.existsUnique_idempotent_descent`, `CategoryTheory.existsUnique_directSum_descent`
- `CategoryTheory.unitBiprodFunctor`, `CategoryTheory.actionOnUnitBiprodFunctor`, `CategoryTheory.IsTrivializedBy`, `CategoryTheory.regularFDRep`, `CategoryTheory.artinFiberFunctor`, `CategoryTheory.fullyFaithfulArtinFiberFunctor`, `CategoryTheory.artinEquivalence`
- `CategoryTheory.eq_of_sum_pow_smul_eq`, `CategoryTheory.intertwine_of_sum_pow_smul_intertwine`, `CategoryTheory.complete_orthogonal_of_mul_sum_pow_smul`, `CategoryTheory.isCompleteOrthogonalProjectors_of_comp_sum_pow_smul`

**Literature-linked results**

- *theorem, close match* — Proves universal invariant/coinvariant equivalences, idempotent and direct-sum Galois descent, full faithfulness of finite-group representation realizations, and Vandermonde uniqueness of weight projectors. (59 declarations; Scholl 1994; André 2004; Jannsen 1992)

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*; [Jannsen 1992](https://doi.org/10.1007/bf01231898), *Motives, numerical equivalence, and semi-simplicity*


### Signed Graded Realizations, Trace Radicals, and Jannsen's Algebraic Semisimplicity Lemma

`PaperLib.AlgebraicGeometry.Motives.JannsenLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/JannsenLemma.lean) · 33 public theorems · 7 definitions · 972 lines

This module formalizes the characteristic-free algebraic core of Uwe Jannsen's 1992 theorem on pure motives modulo numerical equivalence. Given a field extension $F \hookrightarrow K$, an $F$-algebra $A$, finite-dimensional $K$-vector spaces $(V_i)_{i \in I}$, $F$-algebra homomorphisms $\sigma_i : A \to \mathrm{End}_K(V_i)$, weights $w_i \in K$, and $\tau : A \to F$ realized by $\iota(\tau(a)) = \sum_{i \in I} w_i \, \mathrm{tr}_K(\sigma_i(a))$, we prove shifted Vandermonde power-sum cancellation, eigenvalue power-sum trace identities, homological kernel containment, the Betti-squared bound $\mathrm{dim}_F(A / \mathrm{rad}(\tau)) \le \sum_{i \in I} (\mathrm{dim}_K V_i)^2$, and semisimplicity of $A / \mathrm{rad}(\tau)$.

**Main definitions**

- `PaperLib.LinearMap.IsWeightedTraceRealization`: weighted graded trace realization predicate.
- `PaperLib.LinearMap.mulOpposite`, `PaperLib.LinearMap.quotientTraceRadicalOpAlgEquiv`: opposite-algebra transport and quotient isomorphism.

**Main results**

- `PaperLib.Finset.eq_zero_of_forall_sum_mul_pow_eq_zero_Ico`, `PaperLib.Fintype.eq_zero_of_forall_sum_mul_pow_eq_zero_Ico`: shifted Vandermonde power-sum cancellation.
- `PaperLib.Module.End.exists_trace_pow_eq_sum_pow`, `PaperLib.LinearMap.algebraMap_trace_pow_eq_trace_baseChange`: eigenvalue power-sum trace formula and scalar extension of traces of powers.
- `PaperLib.LinearMap.IsWeightedTraceRealization.mul_comm`, `PaperLib.LinearMap.IsWeightedTraceRealization.iInf_ker_le_traceRadical`, `PaperLib.LinearMap.IsWeightedTraceRealization.finiteDimensional_quotient`, `PaperLib.LinearMap.IsWeightedTraceRealization.finrank_quotient_le_sum_sq`: automatic traciality, homological kernel inclusion, finite-dimensionality, and Betti-squared dimension bound.
- `PaperLib.LinearMap.IsWeightedTraceRealization.apply_eq_zero_of_isNilpotent_mk`, `PaperLib.LinearMap.IsWeightedTraceRealization.eq_bot_of_forall_isNilpotent_left`, `PaperLib.LinearMap.IsWeightedTraceRealization.eq_bot_of_forall_isNilpotent_right`, `PaperLib.LinearMap.IsWeightedTraceRealization.jacobson_quotient_eq_bot`, `PaperLib.LinearMap.IsWeightedTraceRealization.isSemisimpleRing_quotient`: Jannsen's algebraic semisimplicity theorem.
- `PaperLib.LinearMap.IsWeightedTraceRealization.isSemisimpleRing_quotient_of_mulOpposite`: contravariant realization transport.
- `PaperLib.LinearMap.isSemisimpleRing_quotient_of_alternating_trace`, `PaperLib.LinearMap.finrank_quotient_le_sum_sq_of_alternating_trace`: alternating cohomological super-trace specialization.
- `PaperLib.AlgebraicGeometry.exists_isWeightedTraceRealization_rat`, `PaperLib.AlgebraicGeometry.exists_not_isWeightedTraceRealization_rat`: nontrivial positive and negative realization examples.

**Sources**: [Jannsen 1992](https://doi.org/10.1007/bf01231898), *Motives, numerical equivalence, and semi-simplicity*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*; [Huber & Müller-Stach 2017](https://doi.org/10.1007/978-3-319-50926-6), *Periods and Nori Motives*


### Kimura Tensor and Biproduct Closure

`PaperLib.AlgebraicGeometry.Motives.KimuraClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/KimuraClosure.lean) · 29 public theorems · 5 definitions · 1,339 lines

This module establishes the categorical closure of Kimura–O'Sullivan finite-dimensional objects under tensor products (via central Specht idempotents in `ℚ[S_n]`) and finite biproducts (Kimura Proposition 5.10), together with the tensor-power vanishing theorem for morphisms between even and odd objects (Kimura Proposition 6.1).

**Main declarations**

- `TauCeti.tensorPowMapTuple`, `TauCeti.tensorPowMap_add_eq_sum_tensorPowMapTuple`, `TauCeti.tensorPowMapTuple_eq_zero_of_card_eq`, `TauCeti.tensorPowTensorIso`, `TauCeti.tensorPowPermAlgHom`, `TauCeti.tensorPowMap_comp_tensorPowPermAlgHom`
- `TauCeti.antisymmetrizer_eq_zero_of_le`, `TauCeti.symmetrizer_eq_zero_of_le`
- `TauCeti.antisymmetrizer_tensor_eq_zero_of_antisymmetrizer`, `TauCeti.symmetrizer_tensor_eq_zero_of_antisymmetrizer_symmetrizer`, `TauCeti.antisymmetrizer_tensor_eq_zero_of_symmetrizer`
- `TauCeti.IsEvenlyFiniteDim.tensor_even`, `TauCeti.IsEvenlyFiniteDim.tensor_odd`, `TauCeti.IsOddlyFiniteDim.tensor_even`, `TauCeti.IsOddlyFiniteDim.tensor_odd`
- `TauCeti.antisymmetrizer_biprod_eq_zero`, `TauCeti.symmetrizer_biprod_eq_zero`
- `TauCeti.tensorPowMap_eq_zero_of_antisymmetrizer_symmetrizer`, `TauCeti.tensorPowMap_eq_zero_of_symmetrizer_antisymmetrizer`

**Literature-linked results**

- *theorem, exact match* — Proves closure of evenly and oddly finite-dimensional objects under tensor products and finite biproducts and Kimura's tensor-power vanishing theorem for morphisms of opposite parity. (29 declarations; Kimura 2004; André, Kahn & O'Sullivan 2002; André 2004)

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kimura 2004](https://doi.org/10.1007/s00208-004-0577-3), *Chow groups are finite dimensional, in some sense*; [André, Kahn & O'Sullivan 2002](https://doi.org/10.48550/arxiv.math/0203273), *Nilpotence, radicaux et structures monoïdales*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Kimura–O'Sullivan–André–Kahn Nilpotence, Conservativity, and Idempotent Lifting

`PaperLib.AlgebraicGeometry.Motives.KimuraNilpotence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/KimuraNilpotence.lean) · 31 public theorems · 7 definitions · 902 lines

This module establishes the categorical biproduct nilpotence, conservativity, and Newton–Hensel orthogonal idempotent-lifting calculus for `TauCeti.MorphismIdeal` and `PaperLib.CategoryTheory.negligibleIdeal`, and combines it with André–Kahn partial-trace power vanishing and the Dubnov–Ivanov–Nagata–Higman theorem to prove the Kimura–O'Sullivan–André–Kahn theorem:

- **General morphism-ideal biproduct bounds, conservativity, and idempotent lifting**: `PaperLib.CategoryTheory.MorphismIdeal.isNilpotentOfBound_of_iso_biprod` proves the $2 N_+ N_-$ pigeonhole sign-insertion bound across binary biproducts, while `PaperLib.CategoryTheory.MorphismIdeal.isZero_iff_isZero_quotientFunctor_obj`, `PaperLib.CategoryTheory.MorphismIdeal.isIso_iff_isIso_quotientFunctor_map`, and `PaperLib.CategoryTheory.MorphismIdeal.exists_orthogonal_idempotent_lift` establish zero-object conservativity, isomorphism conservativity, and strict orthogonal idempotent lifting modulo nil corner ideals.
- **Kimura–O'Sullivan–André–Kahn pure-parity and mixed-parity nilpotence**: `PaperLib.CategoryTheory.isNilpotentOfBound_negligibleEndTwoSidedIdeal_of_symmetrizer_eq_zero`, `PaperLib.CategoryTheory.isNilpotentOfBound_negligibleEndTwoSidedIdeal_of_parity_biprod`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.exists_isNilpotentOfBound_negligibleEndTwoSidedIdeal`, and `PaperLib.CategoryTheory.isNilpotentOfBound_negligibleEndTwoSidedIdeal_of_antisymmetrizer_eq_zero` establish ideal nilpotence $\mathcal{N}(X, X)^{2^{\max(d, 1)} - 1} = 0$ on pure-parity objects and $\mathcal{N}(X, X)^{2 N_+ N_-} = 0$ on mixed-parity Kimura finite-dimensional objects.
- **Conservativity, phantom vanishing, and idempotent lifting on Kimura objects**: `PaperLib.CategoryTheory.IsKimuraFiniteDim.isZero_tfae`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.isIso_iff_isIso_toNumericalQuotient_map`, and `PaperLib.CategoryTheory.IsKimuraFiniteDim.exists_orthogonal_idempotent_lift_toNumericalQuotient`.

**Main declarations**

- `PaperLib.CategoryTheory.MorphismIdeal.isNilpotentOfBound_of_iso`, `PaperLib.CategoryTheory.MorphismIdeal.isNilpotentOfBound_biprod`, `PaperLib.CategoryTheory.MorphismIdeal.isNilpotentOfBound_of_iso_biprod`
- `PaperLib.CategoryTheory.MorphismIdeal.isZero_iff_isZero_quotientFunctor_obj`, `PaperLib.CategoryTheory.MorphismIdeal.isZero_iff_id_mem_hom`, `PaperLib.CategoryTheory.MorphismIdeal.isIso_iff_isIso_quotientFunctor_map`, `PaperLib.CategoryTheory.MorphismIdeal.exists_orthogonal_idempotent_lift`
- `PaperLib.CategoryTheory.negligibleEndTwoSidedIdeal`, `PaperLib.CategoryTheory.isNilpotentOfBound_negligibleEndTwoSidedIdeal_of_symmetrizer_eq_zero`, `PaperLib.CategoryTheory.isNilpotentOfBound_negligibleEndTwoSidedIdeal_of_parity_biprod`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.exists_isNilpotentOfBound_negligibleEndTwoSidedIdeal`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.isNilpotent_of_mem_negligibleEndTwoSidedIdeal`, `PaperLib.CategoryTheory.isNilpotentOfBound_negligibleEndTwoSidedIdeal_of_antisymmetrizer_eq_zero`
- `PaperLib.CategoryTheory.IsKimuraFiniteDim.isZero_iff_isZero_toNumericalQuotient_obj`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.isZero_iff_id_mem_negligibleIdeal`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.isZero_tfae`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.isIso_iff_isIso_toNumericalQuotient_map`, `PaperLib.CategoryTheory.IsKimuraFiniteDim.exists_orthogonal_idempotent_lift_toNumericalQuotient`

**Literature-linked results**

- *theorem, exact match* — Proves the Kimura–O'Sullivan–André–Kahn nilpotence theorem for negligible endomorphisms, zero/isomorphism conservativity, and orthogonal idempotent lifting modulo numerical equivalence. (31 declarations; Kimura 2004; André, Kahn & O'Sullivan 2002; André 2004)

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kimura 2004](https://doi.org/10.1007/s00208-004-0577-3), *Chow groups are finite dimensional, in some sense*; [André, Kahn & O'Sullivan 2002](https://doi.org/10.48550/arxiv.math/0203273), *Nilpotence, radicaux et structures monoïdales*; [Jannsen 1992](https://doi.org/10.1007/bf01231898), *Motives, numerical equivalence, and semi-simplicity*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Projective Cellular Scissor Decompositions and Lefschetz Equivalence

`PaperLib.AlgebraicGeometry.Motives.LefschetzEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/LefschetzEquivalence.lean) · 57 public theorems · 19 definitions · 909 lines

This module formalizes open-closed scheme scissor decompositions, projective Lefschetz sums, cellular hyperplane excision and Grothendieck classes of standard projective spaces over fields, and the ring-theoretic and motivic calculus of Lefschetz ($\mathbb{L}$-) equivalence:

- **Scissor decompositions, projective sums, and $L$-equivalence**: `IsScissorDecomposition`, `projectiveLefschetzSum` ($P_n(L) = \sum_{k = 0}^n L^k$), `IsLefschetzEquivAt`, `IsLefschetzEquiv`, and `IsMotivicLefschetzEquiv`.
- **Projective hyperplane excision and cellular class formulas**: `FiniteTypeOver.projectiveSpace`, `projectiveHyperplaneImmersion`, `projectiveLastChart`, `projectiveLastChartImmersion`, `projectiveLastChartIsoAffineSpace` ($D_+(X_{n + 1}) \cong \mathbb{A}^{n + 1}_{\mathrm{Spec}\,K}$), `grothendieckClass_affineSpace`, `grothendieckClass_projectiveSpace`, and finite-field point counts (`pointCountRingHom_projectiveSpace`, `injective_grothendieckClass_projectiveSpace`).
- **Congruence, localization kernel, zero-divisors, blowups, and cancellation**: `lefschetzRingCon`, `isLefschetzEquiv_iff_algebraMap_eq`, `isMotivicLefschetzEquiv_iff_algebraMap_eq`, `mem_nonZeroDivisors_iff_isLefschetzEquiv_iff_eq`, `exists_ne_and_isLefschetzEquiv_iff_exists_ne_zero_and_mul_eq_zero`, `sub_one_mul_blowup_sub`, `blowup_codim_two_projectivePlane`, `grothendieckClass_pullbackObj_projectiveLine`, `isLefschetzEquiv_of_quadricFibration`, and `isLefschetzEquivAt_of_quadricFibration_eq`.

**Main declarations**

- `AlgebraicGeometry.IsScissorDecomposition`, `AlgebraicGeometry.projectiveLefschetzSum`, `AlgebraicGeometry.IsLefschetzEquivAt`, `AlgebraicGeometry.IsLefschetzEquiv`, `AlgebraicGeometry.IsMotivicLefschetzEquiv`
- `AlgebraicGeometry.FiniteTypeOver.projectiveSpace`, `AlgebraicGeometry.projectiveHyperplaneImmersion`, `AlgebraicGeometry.projectiveLastChart`, `AlgebraicGeometry.projectiveLastChartImmersion`, `AlgebraicGeometry.projectiveLastChartIsoAffineSpace`, `AlgebraicGeometry.isScissorDecomposition_projectiveHyperplane_lastChart`
- `AlgebraicGeometry.grothendieckClass_affineSpace`, `AlgebraicGeometry.grothendieckClass_projectiveSpace`, `AlgebraicGeometry.pointCountRingHom_projectiveSpace`, `AlgebraicGeometry.injective_grothendieckClass_projectiveSpace`
- `AlgebraicGeometry.lefschetzRingCon`, `AlgebraicGeometry.isLefschetzEquiv_iff_algebraMap_eq`, `AlgebraicGeometry.isMotivicLefschetzEquiv_iff_algebraMap_eq`, `AlgebraicGeometry.mem_nonZeroDivisors_iff_isLefschetzEquiv_iff_eq`, `AlgebraicGeometry.exists_ne_and_isLefschetzEquiv_iff_exists_ne_zero_and_mul_eq_zero`, `AlgebraicGeometry.sub_one_mul_blowup_sub`, `AlgebraicGeometry.grothendieckClass_pullbackObj_projectiveLine`, `AlgebraicGeometry.isLefschetzEquiv_of_quadricFibration`, `AlgebraicGeometry.isLefschetzEquivAt_of_quadricFibration_eq`

**Literature-linked results**

- *theorem, close match* — Proves projective-space cellular class formulas, finite-field point-count injectivity, zero-divisor characterizations of L-equivalence, codimension-two blowup identities, and quadric-fibration L-equivalences. (57 declarations; Larsen & Lunts 2003; Borisov 2017; Bittner 2004)

**Sources**: [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Larsen & Lunts 2003](https://doi.org/10.17323/1609-4514-2003-3-1-85-95), *Motivic Measures and Stable Birational Geometry*; [Borisov 2017](https://doi.org/10.1090/jag/701), *The class of the affine line is a zero divisor in the Grothendieck ring*; [Bittner 2004](https://doi.org/10.1112/s0010437x03000617), *The universal Euler characteristic for varieties of characteristic zero*


### Graded Milnor $K$-Theory, Tame Residue Homomorphisms, and Weight-$1$ Higher Chow Groups

`PaperLib.AlgebraicGeometry.Motives.MilnorKTheory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/MilnorKTheory.lean) · 73 public theorems · 44 definitions · 1,128 lines

For a field $F$, we construct Milnor's graded $K$-ring $K_*^{\mathrm{M}}(F)$ as the quotient of $T_{\mathbb{Z}}(\mathrm{Add}(F^\times))$ by the homogeneous Steinberg ideal generated in degree $2$ by $\iota([a])\iota([1 - a])$, establish $K_0^{\mathrm{M}}(F) \simeq_+ \mathbb{Z}$, $K_1^{\mathrm{M}}(F) \simeq_+ \mathrm{Add}(F^\times)$, the universal Steinberg property of $K_2^{\mathrm{M}}(F)$, graded skew-commutativity, surjectivity of the DVR tame residue map $\bar{\partial}_R : K_2^{\mathrm{M}}(K) \twoheadrightarrow \mathrm{Add}(\kappa^\times)$, infinitude of $K_2^{\mathrm{M}}(\mathbb{Q})$, nontriviality of $K_n^{\mathrm{M}}(\mathbb{Q})$ for all $n \ge 0$ via the surjective real-sign map onto $(\mathbb{Z}/2\mathbb{Z})[t]$, and the weight-$1$ Nesterenko--Suslin--Totaro isomorphism $\mathrm{CH}^1(\mathrm{Spec}\,F, 1) \simeq_\times F^\times$.

**Main declarations**

- `TauCeti.steinbergHomogeneousIdeal`, `TauCeti.MilnorKRing`, `TauCeti.milnorKGrading`, `TauCeti.MilnorKGroup`, `TauCeti.milnorSymbol`, `TauCeti.milnorSymbolOne`, `TauCeti.milnorSymbolTwo`, `TauCeti.milnorKZeroAddEquiv`, `TauCeti.milnorKOneAddEquiv`, `TauCeti.milnorKTwoHomEquiv`, `TauCeti.mul_comm_of_mem_milnorKGrading`, `TauCeti.milnorKTameHom`, `TauCeti.milnorKTameHom_surjective`, `TauCeti.ratPrimeTameHom`, `TauCeti.milnorKRingSignHom`, `TauCeti.milnorKRingSignHom_surjective`, `TauCeti.admissibleSimplexOne`, `TauCeti.admissibleSimplexTwo`, `TauCeti.HigherChowCycleOne`, `TauCeti.higherChowBoundaryOne`, `TauCeti.HigherChowOne`, `TauCeti.higherChowOneMulEquivUnits`, `TauCeti.higherChowOneAddEquivMilnorKOne`.

**Literature-linked results**

- *theorem, exact match* — Proves low-degree Steinberg presentations, graded skew-commutativity, surjectivity of DVR tame symbols, nonvanishing of K_n^M(Q), and the Nesterenko–Suslin–Totaro weight-1 higher Chow isomorphism. (73 declarations; Milnor 1970; Totaro 1992; Bloch 1986)

**Sources**: [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Totaro 1992](https://doi.org/10.1007/bf01771011), *Milnor K-theory is the simplest part of algebraic K-theory*; [Bloch 1986](https://doi.org/10.1016/0001-8708(86)90081-2), *Algebraic cycles and higher K-theory*


### Logarithmic Motivic Zeta Series, Denef–Loeser Rationality, and Star-Subdivision Invariance

`PaperLib.AlgebraicGeometry.Motives.MotivicIntegrationLogarithmic.MotivicZeta.ZetaSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/MotivicIntegrationLogarithmic/MotivicZeta/ZetaSeries.lean) · 21 public theorems · 6 definitions · 727 lines

This module develops the formal power-series generating formalism of logarithmic motivic integration over any commutative ring `R` equipped with a unit Lefschetz motive `L : Rˣ` and a finite index set `I` of simple normal crossings boundary components with divisor multiplicities `N : I → ℕ` and logarithmic discrepancies `ν : I → ℕ`. All results are proved unconditionally under standard Lean axioms:

- **Single-branch factors & geometric inversion**: construction of `PaperLib.PowerSeries.logBranchFactor` `F_i(T) = ∑_{k=1}^∞ ((L⁻¹)^{ν_i})^k T^{k N_i}` and the geometric inversion identity `(1 - (L⁻¹)^{ν_i} T^{N_i}) · F_i(T) = (L⁻¹)^{ν_i} T^{N_i}`.
- **Interior tropical cone expansion**: finite support `PaperLib.PowerSeries.interiorContactTuples` and `PaperLib.PowerSeries.interiorContactFinset` computing the `m`-th coefficient of `∏ i ∈ J, F_i(T)`.
- **Logarithmic motivic zeta series & Denef–Loeser rationality**: definition of `PaperLib.PowerSeries.logMotivicZeta` `Z_log(c, N, ν; T)`, its constant and degree-`m` coefficients, and the rationality identity `Δ_{N, ν}(T) · Z_log(c, N, ν; T) = P_log(c, N, ν; T)`.
- **Barycentric star-subdivision invariance**: projective and contact torus exponent recombination and exact invariance of `(L - 1)^{|I|} ∏ i, F_i(T)` under barycentric blowup via `barycentricInteriorEquiv`.

**Main definitions**

- `PaperLib.PowerSeries.logBranchFactor`: single-branch logarithmic factor `F_i(T) = ∑_{k=1}^∞ ((L⁻¹)^{ν_i})^k T^{k N_i}` in `PowerSeries R`.
- `PaperLib.PowerSeries.interiorContactTuples`: set of interior contact tuples `k : I → ℕ` supported on `J : Finset I` with `∑ i ∈ J, k i * N i = m`.
- `PaperLib.PowerSeries.interiorContactFinset`: `Finset` realization of `PaperLib.PowerSeries.interiorContactTuples` inside `{0, ..., m}^I`.
- `PaperLib.PowerSeries.logMotivicZeta`: Denef–Loeser logarithmic motivic zeta series `Z_log(c, N, ν; T) = ∑_{J ⊆ I} c(J) (L - 1)^{|J|} ∏_{i ∈ J} F_i(T)`.

**Main results**

- `PaperLib.PowerSeries.coeff_logBranchFactor`, `PaperLib.PowerSeries.constantCoeff_logBranchFactor`, `PaperLib.PowerSeries.coeff_logBranchFactor_mul_pos`, `PaperLib.PowerSeries.coeff_logBranchFactor_of_not_dvd`: coefficient API for `PaperLib.PowerSeries.logBranchFactor`.
- `PaperLib.PowerSeries.one_sub_mul_logBranchFactor`: single-branch geometric inversion in `PowerSeries R`.
- `PaperLib.PowerSeries.finite_interiorContactTuples`, `PaperLib.PowerSeries.coeff_prod_logBranchFactor`: finiteness of interior contact tuples and finite tropical cone expansion of `∏ i ∈ J, F_i(T)`.
- `PaperLib.PowerSeries.constantCoeff_logMotivicZeta`, `PaperLib.PowerSeries.coeff_logMotivicZeta`, `PaperLib.PowerSeries.coeff_logMotivicZeta_of_pos`, `PaperLib.PowerSeries.logMotivicZeta_zero_strata`, `PaperLib.PowerSeries.denefLoeserDenominator_mul_logMotivicZeta`: constant/positive-degree coefficient expansions and the Denef–Loeser rationality identity.
- `PaperLib.PowerSeries.pow_sub_one_projective_mul_contact`, `PaperLib.PowerSeries.prod_logBranchFactor_eq_sum_barycentric`, `PaperLib.PowerSeries.sum_barycentric_blowup_logBranchFactor`: torus weight recombination, barycentric tropical series partition, and logarithmic blowup invariance.

**Sources**: [Denef & Loeser 1999](https://doi.org/10.1007/s002220050284), *Germs of arcs on singular algebraic varieties and motivic integration*; Bourbaki 1990, *Algebra. II. Chapters 4-7*


### Characteristic-Zero Nagata–Higman Ideal Nilpotence and Newton–Hensel Idempotent Lifting

`PaperLib.AlgebraicGeometry.Motives.NagataHigman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/NagataHigman.lean) · 22 public theorems · 6 definitions · 533 lines

This module proves the characteristic-zero Dubnov–Ivanov–Nagata–Higman theorem for two-sided ideals of associative $\mathbb{Q}$-algebras together with cubic Newton–Hensel idempotent lifting modulo nil two-sided ideals:

- **Word-product nilpotence and Nagata–Higman**: bounded word-product vanishing `TwoSidedIdeal.IsNilpotentOfBound` ($J^N = 0$) on arbitrary (possibly noncommutative) rings, tuple equivalence, monotonicity, ring-isomorphism and quotient transport, and `TwoSidedIdeal.isNilpotentOfBound_nagata_higman` ($x^n = 0$ on $J$ for $n \ge 1$ implies $J^{2^n - 1} = 0$ over $\mathbb{Q}$), with `[Nontrivial]` noncommutative upper-triangular $3 \times 3$ matrix witnesses (`strictUpperIdeal3Rat`) and negative witness `⊤ : TwoSidedIdeal ℚ`.
- **Cubic Newton–Hensel idempotent lifting**: `TwoSidedIdeal.exists_idempotent_lift_of_isNilpotent` lifts any idempotent modulo a nil two-sided ideal $J$ via $a_{k + 1} = 3 a_k^2 - 2 a_k^3$.

**Main declarations**

- `TwoSidedIdeal.IsNilpotentOfBound`, `TwoSidedIdeal.isNilpotentOfBound_iff_ofFn`, `TwoSidedIdeal.IsNilpotentOfBound.mono`, `TwoSidedIdeal.isNilpotentOfBound_quotient_iff`
- `TwoSidedIdeal.list_prod_eq_zero_of_pow_eq_zero`, `TwoSidedIdeal.ofFn_prod_eq_zero_of_pow_eq_zero`, `TwoSidedIdeal.isNilpotentOfBound_nagata_higman`, `TwoSidedIdeal.isNilpotent_of_pow_eq_zero_on_ideal`
- `TwoSidedIdeal.UpperTriangular3Rat`, `TwoSidedIdeal.strictUpperIdeal3Rat`, `TwoSidedIdeal.isNilpotentOfBound_strictUpperIdeal3Rat_seven`, `TwoSidedIdeal.not_isNilpotentOfBound_strictUpperIdeal3Rat_two`, `TwoSidedIdeal.not_isNilpotentOfBound_top_rat`
- `TwoSidedIdeal.exists_idempotent_lift_of_isNilpotent`

**Literature-linked results**

- *theorem, exact match* — Proves the characteristic-zero Dubnov–Ivanov–Nagata–Higman bound 2^n - 1 for two-sided nil ideals of Q-algebras and cubic Newton–Hensel idempotent lifting. (22 declarations; Higman 1956; Kimura 2004)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Higman 1956](https://doi.org/10.1017/s0305004100030899), *On a conjecture of Nagata*; [Kimura 2004](https://doi.org/10.1007/s00208-004-0577-3), *Chow groups are finite dimensional, in some sense*


### Numerical Negligible Tensor Ideals and Jannsen's Semisimplicity Theorem for Pure Motives

`PaperLib.AlgebraicGeometry.Motives.NegligibleIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/NegligibleIdeal.lean) · 49 public theorems · 17 definitions · 994 lines

This module constructs the categorical numerical (negligible) tensor ideal `PaperLib.CategoryTheory.negligibleIdeal` inside any preadditive spherical pivotal rigid monoidal category, proves André–Kahn maximality whenever `IsSimpleRing (End (𝟙_ C))` (in particular, for any division ring `End (𝟙_ C)`), verifies unconditional nondegeneracy of the descended trace pairing on `PaperLib.CategoryTheory.NumericalQuotient C`, and proves Jannsen's semisimplicity theorem for `PaperLib.CategoryTheory.PseudoAbelianNumericalQuotient C`.

**Main definitions**

- `PaperLib.CategoryTheory.MonoidalIdeal.instPartialOrder`, `PaperLib.CategoryTheory.MonoidalIdeal.instOrderTop`, `PaperLib.CategoryTheory.MonoidalIdeal.instOrderBot`.
- `PaperLib.CategoryTheory.MonoidalQuotient.instPivotalCategory`, `PaperLib.CategoryTheory.MonoidalQuotient.instSphericalCategory`, `PaperLib.CategoryTheory.MonoidalQuotient.instIsPivotalToMonoidalQuotient`.
- `PaperLib.CategoryTheory.negligibleIdeal`, `PaperLib.CategoryTheory.NumericalQuotient`, `PaperLib.CategoryTheory.toNumericalQuotient`, `PaperLib.CategoryTheory.PseudoAbelianNumericalQuotient`.
- `PaperLib.CategoryTheory.categoricalTraceLinearMap`, `PaperLib.CategoryTheory.numericalQuotientEndAlgEquiv`.
- `PaperLib.CategoryTheory.pseudoAbelianNumericalQuotientAbelian`, `PaperLib.CategoryTheory.numericalQuotientAbelianOfIsIdempotentComplete`.

**Main results**

- `PaperLib.CategoryTheory.MonoidalIdeal.eq_top_iff_id_tensorUnit_mem`, `PaperLib.CategoryTheory.MonoidalQuotient.trace_toMonoidalQuotient_map`, `PaperLib.CategoryTheory.forall_trace_comp_eq_zero_iff_numericalQuotient`.
- `PaperLib.CategoryTheory.id_tensorUnit_notMem_iff_le_negligibleIdeal`, `PaperLib.CategoryTheory.ne_top_iff_le_negligibleIdeal`, `PaperLib.CategoryTheory.isCoatom_negligibleIdeal`.
- `PaperLib.CategoryTheory.isFiniteSemisimpleCategory_pseudoAbelianNumericalQuotient`, `PaperLib.CategoryTheory.jannsen_semisimplicity_of_algEquiv`.
- `PaperLib.CategoryTheory.negligibleIdeal_fgModuleCatRat_eq_bot`, `PaperLib.CategoryTheory.bot_lt_negligibleIdeal_fdRepZMod2`, `PaperLib.CategoryTheory.isFiniteSemisimpleCategory_pseudoAbelianNumericalQuotient_fdRepZMod2`.

**Sources**: [Jannsen 1992](https://doi.org/10.1007/bf01231898), *Motives, numerical equivalence, and semi-simplicity*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*


### Nori's Diagram Endomorphism Algebras, Finiteness, and Comodule Corestriction

`PaperLib.AlgebraicGeometry.Motives.NoriDiagram.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/NoriDiagram/Basic.lean) · 13 public theorems · 4 definitions · 326 lines

For any quiver `V` and representation `T : Prefunctor V (SemimoduleCat R)` (or `ModuleCat R`) over a commutative semiring or commutative ring `R`, this file constructs Nori's diagram endomorphism subalgebra, proves its contravariant restriction functoriality and two-sided Noetherian finiteness, and establishes the `R`-linear and exact structure of comodule corestriction on `TauCeti.FGComoduleCat`.

**Main declarations**

- `PaperLib.CategoryTheory.semimoduleDiagramEndSubalgebra`, `PaperLib.CategoryTheory.diagramEndSubalgebra`: the `R`-subalgebra of `∀ v : V, Module.End R (T.obj v)` consisting of vertex endomorphism families commuting with every arrow of `T`.
- `PaperLib.CategoryTheory.diagramEndEvalAlgHom`: the vertex evaluation `R`-algebra homomorphism `diagramEndSubalgebra R T →ₐ[R] Module.End R (T.obj v)`.
- `PaperLib.CategoryTheory.diagramEndRestrictAlgHom`: contravariant restriction along a quiver prefunctor `Φ : Prefunctor V₁ V₂`, with `diagramEndRestrictAlgHom_id` and `diagramEndRestrictAlgHom_comp`.
- `PaperLib.CategoryTheory.instModuleFiniteDiagramEndSubalgebra`, `PaperLib.CategoryTheory.moduleFinite_diagramEndSubalgebra_of_projective`, `PaperLib.CategoryTheory.instIsNoetherianRingDiagramEndSubalgebra`, `PaperLib.CategoryTheory.instIsNoetherianRingMulOppositeDiagramEndSubalgebra`: module finiteness and left and right Noetherianity of `diagramEndSubalgebra R T` over a Noetherian commutative ring.
- `PaperLib.CategoryTheory.instLinearComoduleCat`, `PaperLib.CategoryTheory.instLinearFGComoduleCat`, `PaperLib.CategoryTheory.instAdditiveCorestrictFGComoduleCat`, `PaperLib.CategoryTheory.instLinearCorestrictFGComoduleCat`, `PaperLib.CategoryTheory.forget₂_moduleCat_corestrict`, `PaperLib.CategoryTheory.instPreservesFiniteLimitsCorestrictFGComoduleCat`, `PaperLib.CategoryTheory.instPreservesFiniteColimitsCorestrictFGComoduleCat`: `R`-linear and exact structure of `TauCeti.FGComoduleCat.corestrict`.

**Sources**: [Huber & Müller-Stach 2017](https://doi.org/10.1007/978-3-319-50926-6), *Periods and Nori Motives*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Nori's Diagram Endomorphism Coalgebra, Functoriality, and Canonical Lift

`PaperLib.AlgebraicGeometry.Motives.NoriDiagram.Coalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/NoriDiagram/Coalgebra.lean) · 19 public theorems · 15 definitions · 518 lines

For any quiver `V` with finite vertex set and representation `T : Prefunctor V (ModuleCat k)` with finite-dimensional fibers over a field `k`, this file constructs Nori's dual diagram endomorphism coalgebra `PaperLib.CategoryTheory.noriCoalgebra` and finite diagram category `PaperLib.CategoryTheory.noriDiagramCat`, proves covariant functoriality along quiver morphisms (`PaperLib.CategoryTheory.noriCoalgebraMap`, `PaperLib.CategoryTheory.noriDiagramMapFunctor`), and constructs the canonical comodule diagram factorization `PaperLib.CategoryTheory.noriDiagramLift` through `PaperLib.CategoryTheory.noriDiagramCat`.

**Main declarations**

- `PaperLib.CategoryTheory.noriCoalgebra`, `PaperLib.CategoryTheory.noriDiagramCat`: Nori's diagram endomorphism coalgebra `TauCeti.ConvolutionDual k (diagramEndSubalgebra k T)` and its abelian category of finite-dimensional right comodules `TauCeti.FGComoduleCat k (noriCoalgebra k T)`.
- `PaperLib.CategoryTheory.noriCoalgebraMap`, `PaperLib.CategoryTheory.noriDiagramMapFunctor`, `PaperLib.CategoryTheory.instAdditiveNoriDiagramMapFunctor`, `PaperLib.CategoryTheory.instLinearNoriDiagramMapFunctor`, `PaperLib.CategoryTheory.instPreservesFiniteLimitsNoriDiagramMapFunctor`, `PaperLib.CategoryTheory.instPreservesFiniteColimitsNoriDiagramMapFunctor`, `PaperLib.CategoryTheory.noriDiagramMapFunctor_id`, `PaperLib.CategoryTheory.noriDiagramMapFunctor_forget₂`: covariant coalgebra functoriality `noriCoalgebra k (Φ ⋙q T) →ₗc[k] noriCoalgebra k T` and the induced exact `k`-linear functor on `TauCeti.FGComoduleCat` commuting strictly with `forget₂` to `ModuleCat k`.
- `PaperLib.CategoryTheory.diagramEndConvDualAlgEquiv`, `PaperLib.CategoryTheory.noriVertexComodule`, `PaperLib.CategoryTheory.tensorComponent_noriVertexComodule`, `PaperLib.CategoryTheory.noriVertexObj`, `PaperLib.CategoryTheory.noriArrowHom`, `PaperLib.CategoryTheory.noriDiagramLift`, `PaperLib.CategoryTheory.noriDiagramLift_forget₂`: double-dual identification `diagramEndSubalgebra k T ≃ₐ[k] WithConv (Module.Dual k (noriCoalgebra k T))` and canonical factorization of `T` through `noriDiagramCat k T`.

**Sources**: [Huber & Müller-Stach 2017](https://doi.org/10.1007/978-3-319-50926-6), *Periods and Nori Motives*; [Deligne & Milne 1982](https://doi.org/10.1007/978-3-540-38955-2_4), *Tannakian Categories*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Nori's Universal Coalgebra Comparison Theorem and Pure vs Mixed Witnesses

`PaperLib.AlgebraicGeometry.Motives.NoriDiagram.Universal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/NoriDiagram/Universal.lean) · 14 public theorems · 14 definitions · 634 lines

For any field `k`, finite-vertex quiver `V`, arbitrary (not necessarily finite-dimensional) `k`-coalgebra `H`, and diagram `F : Prefunctor V (FGComoduleCat k H)` of finite-dimensional right `H`-comodules, this file proves Nori's universal coalgebra comparison theorem (`PaperLib.CategoryTheory.existsUnique_noriUniversalCoalgHom`) and constructs concrete two-vertex diagram witnesses separating semisimple disconnected pure diagrams (`k × k`) from non-semisimple mixed extension diagrams (the 3-dimensional upper-triangular matrix algebra).

**Main declarations**

- `PaperLib.CategoryTheory.fgComoduleUnderlyingDiagram`, `PaperLib.CategoryTheory.fgComoduleUnderlyingDiagram_def`, `PaperLib.CategoryTheory.instFiniteDimensionalFGComoduleUnderlyingDiagram`: the underlying `k`-vector space quiver representation `ω_H ∘ F` of a diagram of finite-dimensional right `H`-comodules.
- `PaperLib.CategoryTheory.comoduleConvDiagramAlgHom`, `PaperLib.CategoryTheory.comoduleConvDiagramAlgHom_apply`: canonical convolution-algebra action `WithConv (Module.Dual k H) →ₐ[k] diagramEndSubalgebra k (fgComoduleUnderlyingDiagram k H F)`.
- `PaperLib.CategoryTheory.noriUniversalCoalgHom`, `PaperLib.CategoryTheory.apply_noriUniversalCoalgHom`, `PaperLib.CategoryTheory.corestrict_noriVertexComodule_noriUniversalCoalgHom`, `PaperLib.CategoryTheory.corestrict_noriVertexObj_noriUniversalCoalgHom`, `PaperLib.CategoryTheory.corestrict_noriDiagramLift_obj_eq`, `PaperLib.CategoryTheory.corestrict_noriDiagramLift_map_hom_eq`, `PaperLib.CategoryTheory.noriUniversalCoalgHom_unique`, `PaperLib.CategoryTheory.existsUnique_noriUniversalCoalgHom`: Nori's universal coalgebra comparison homomorphism `noriCoalgebra k T →ₗc[k] H` and its existence and uniqueness theorem.
- `PaperLib.CategoryTheory.pureDisconnectedDiagram`, `PaperLib.CategoryTheory.instFiniteDimensionalPureDisconnectedDiagramObj`, `PaperLib.CategoryTheory.pureDiagramEndAlgEquiv`, `PaperLib.CategoryTheory.finrank_pureDiagramEnd`, `PaperLib.CategoryTheory.instIsSemisimpleRingPureDiagramEnd`, `PaperLib.CategoryTheory.mixedExtensionDiagram`, `PaperLib.CategoryTheory.instFiniteDimensionalMixedExtensionDiagramObj`, `PaperLib.CategoryTheory.mixedDiagramEndAlgEquiv`, `PaperLib.CategoryTheory.finrank_mixedDiagramEnd`, `PaperLib.CategoryTheory.not_isSemisimpleRing_mixedDiagramEnd`: concrete 2-vertex witnesses contrasting the 2-dimensional semisimple pure algebra `k × k` with the 3-dimensional non-semisimple upper-triangular algebra of a mixed extension diagram.

**Sources**: [Huber & Müller-Stach 2017](https://doi.org/10.1007/978-3-319-50926-6), *Periods and Nori Motives*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Spanier--Whitehead Duality, Homotopy Rational Points, and Pointed Biproduct Splittings

`PaperLib.AlgebraicGeometry.Motives.PointedSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/PointedSplitting.lean) · 41 public theorems · 31 definitions · 893 lines

This module develops contravariant Spanier--Whitehead duality in closed monoidal categories, sections up to homotopy (`PaperLib.AlgebraicGeometry.IsRationalPointUpToHomotopy`), and pointed direct-sum splittings (`PaperLib.AlgebraicGeometry.PointedSplitting`) in preadditive categories with inline biproduct identities, functoriality under additive functors and left tensoring, and Spanier--Whitehead dual decompositions. On the geometric side, we instantiate these notions on canonical `Scheme` and `TauCeti` carriers via neutral sections of group schemes and abelian varieties, the infinity section and chart evaluation sections on $\mathbb{P}^1_R = \mathrm{Proj}\,\mathrm{Sym}_R(R^2)$, pointless affine quadratic extensions over $\mathbb{Q}$, and anti-diagonal pointed splittings in $\mathrm{Mod}_{\Gamma(X, \top)}$.

**Main definitions**

- `PaperLib.AlgebraicGeometry.spanierWhiteheadDual`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualObj`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualMap`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualIso`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualUnitIso`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualBiprodIso`, `PaperLib.AlgebraicGeometry.instMonoidalClosedDiscreteGroup`: contravariant Spanier--Whitehead duality $D(E) = \underline{\mathrm{Hom}}(E, \mathbb{I})$, unit and equivalence identifications, biproduct compatibility, and the closed monoidal structure on `Discrete G`.
- `PaperLib.AlgebraicGeometry.IsRationalPointUpToHomotopy`, `PaperLib.AlgebraicGeometry.IsRationalPointUpToHomotopy.toSplitEpi`, `PaperLib.AlgebraicGeometry.IsRationalPointUpToHomotopy.toRetract`: sections up to homotopy and bridges to `CategoryTheory.SplitEpi` and `CategoryTheory.Retract`.
- `PaperLib.AlgebraicGeometry.PointedSplitting`, `PaperLib.AlgebraicGeometry.PointedSplitting.splittingIso`, `PaperLib.AlgebraicGeometry.PointedSplitting.splittingIsoSymm`, `PaperLib.AlgebraicGeometry.PointedSplitting.ofBiprod`, `PaperLib.AlgebraicGeometry.PointedSplitting.map`, `PaperLib.AlgebraicGeometry.PointedSplitting.tensorLeft`, `PaperLib.AlgebraicGeometry.PointedSplitting.spanierWhiteheadDual`, `PaperLib.AlgebraicGeometry.PointedSplitting.dualUnitSplittingIso`: pointed biproduct splittings, canonical biproduct decompositions, functoriality, and Spanier--Whitehead dual splittings.
- `PaperLib.AlgebraicGeometry.projLinePointSection`, `PaperLib.AlgebraicGeometry.schemeGlobalPointedSplitting`: geometric rational-point sections on $\mathbb{P}^1_K$ and anti-diagonal pointed splittings in $\mathrm{Mod}_{\Gamma(X, \top)}$.

**Main results**

- `PaperLib.AlgebraicGeometry.spanierWhiteheadDualMap_id`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualMap_comp`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualMap_zero`, `PaperLib.AlgebraicGeometry.spanierWhiteheadDualMap_add`: contravariant functoriality and additivity of Spanier--Whitehead duality.
- `PaperLib.AlgebraicGeometry.exists_isRationalPointUpToHomotopy_iff_isSplitEpi`: equivalence between sections up to homotopy and `CategoryTheory.IsSplitEpi`.
- `PaperLib.AlgebraicGeometry.isRationalPointUpToHomotopy_grpObjUnit`, `PaperLib.AlgebraicGeometry.isRationalPointUpToHomotopy_abelianVarietyZeroSection`, `PaperLib.AlgebraicGeometry.isRationalPointUpToHomotopy_infinitySection`, `PaperLib.AlgebraicGeometry.isRationalPointUpToHomotopy_projLinePointSection`, `PaperLib.AlgebraicGeometry.not_exists_isRationalPointUpToHomotopy_spec_quad_rat`: canonical `Scheme` and `TauCeti` rational-point and obstruction results.
- `PaperLib.AlgebraicGeometry.isRationalPointUpToHomotopy_schemeGlobal`, `PaperLib.AlgebraicGeometry.not_isRationalPointUpToHomotopy_schemeGlobalInclReduced`, `PaperLib.AlgebraicGeometry.projLineDiagHom_comp_foldHom_ne_zero`: non-degeneracy and orthogonality results for global-section module splittings.

**Sources**: [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Mac Lane & Moerdijk 1994](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic*; [Cisinski & Déglise 2019](https://doi.org/10.1007/978-3-030-33242-6), *Triangulated Categories of Mixed Motives*; [Morel & Voevodsky 1999](https://doi.org/10.1007/bf02698831), *A1-homotopy theory of schemes*; [Hoyois 2016](https://doi.org/10.1016/j.aim.2016.09.031), *The six operations in equivariant motivic homotopy theory*


### Braided, Symmetric, Linear, and Pivotal Structures on Karoubi Envelopes

`PaperLib.AlgebraicGeometry.Motives.ProjectiveChowMotive.BraidedKaroubi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/ProjectiveChowMotive/BraidedKaroubi.lean) · 78 public theorems · 11 definitions · 1,131 lines

For a monoidal category `C`, `TauCeti` endows the idempotent completion `Karoubi C` with its factorwise monoidal structure (`Karoubi.instMonoidalCategory`), makes `toKaroubi C : C ⥤ Karoubi C` strong monoidal (`toKaroubiMonoidal`), transfers rigidity (`Karoubi.instRigidCategory`), and equips `Karoubi C` with `R`-linear hom-modules (`instLinearKaroubi`).

**Main definitions**

- `PaperLib.CategoryTheory.Idempotents.Karoubi.braidingIso`: cut-down braiding isomorphism on `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.instBraidedCategory`: braided monoidal structure on `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.toKaroubiBraided`: braided strong monoidal structure on `toKaroubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.instSymmetricCategory`: symmetric monoidal structure on `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.symmetricCategoryOfKaroubi`: reflection of symmetry from `Karoubi C` to `C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.instMonoidalLinear`: monoidal `R`-linear structure on `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.instHasBinaryBiproductsOfFinite`, `PaperLib.CategoryTheory.Idempotents.Karoubi.instHasZeroObjectOfFinite`: scoped binary biproduct and zero-object instances on `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.pivotalCompIso`, `PaperLib.CategoryTheory.Idempotents.Karoubi.pivotalNatIso`, `PaperLib.CategoryTheory.Idempotents.Karoubi.instPivotalCategory`, `PaperLib.CategoryTheory.Idempotents.instIsPivotalToKaroubi`, `PaperLib.CategoryTheory.Idempotents.Karoubi.instSphericalCategory`: pivotal and spherical structures on `Karoubi C` and `toKaroubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.fstBiprodFactor`: rank-`1` formal direct factor in `Karoubi (FGModuleCat.{0} ℚ)`.
- `PaperLib.CategoryTheory.GradedLine`: `ℤ`-graded scalar-braided line category over a commutative ring `R` with braiding parameter `q : Rˣ`.

**Main results**

- `PaperLib.CategoryTheory.Idempotents.Karoubi.braiding_swap_eq_id_karoubi_iff`: `Karoubi C` has an involutive braiding if and only if `C` does.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.drinfeldIso_hom_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.drinfeldIso_inv_f`: underlying morphisms of the Drinfeld isomorphism on `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.instPivotalCategory_eq_symmetricPivotalCategory`: coherence between the transferred pivotal structure and `TauCeti.symmetricPivotalCategory`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.rightTrace_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.leftTrace_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.rightDim_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.leftDim_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.trace_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.quantumDim_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.quantumDim_orthogonal_add_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.trace_f_of_symmetric`, `PaperLib.CategoryTheory.Idempotents.Karoubi.quantumDim_f_of_symmetric`: trace and quantum dimension formulas for formal direct factors in `Karoubi C`.
- `PaperLib.CategoryTheory.Idempotents.Karoubi.quantumDim_fstBiprodFactor_f`, `PaperLib.CategoryTheory.Idempotents.Karoubi.fstBiprodFactor_not_iso_ambient`: separation witness for proper projector summands in `Karoubi (FGModuleCat.{0} ℚ)`.
- `PaperLib.CategoryTheory.GradedLine.braiding_karoubi_symm_iff_sq_eq_one`, `PaperLib.CategoryTheory.GradedLine.not_braiding_symm_karoubi_two`: separation witness between braided and symmetric Karoubi envelopes.

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*


### Lefschetz Tensor Cancellation and Iterated Right Lefschetz Powers

`PaperLib.AlgebraicGeometry.Motives.ProjectiveChowMotive.LefschetzCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/ProjectiveChowMotive/LefschetzCancellation.lean) · 26 public theorems · 11 definitions · 432 lines

Formalizes Lefschetz tensor cancellation (`PaperLib.CategoryTheory.HasLefschetzCancellation`), iterated right tensor powers (`PaperLib.CategoryTheory.rightTensorIter`), and level-shift bijections (`PaperLib.CategoryTheory.rightTensorIterHomEquiv`, `PaperLib.CategoryTheory.rightTensorIterHomAddEquiv`, `PaperLib.CategoryTheory.rightTensorIterHomLinearEquiv`), together with domain-authentic positive and negative witnesses on $\mathbb{N}$-graded $\mathbb{Q}$-vector spaces and $\mathrm{Mod}_\mathbb{Q}$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.HasLefschetzCancellation`: typeclass expressing bijectivity of right whiskering `(- ▷ L)` on every hom-set of a monoidal category `C`.
- `PaperLib.CategoryTheory.HasLefschetzCancellation.fullyFaithful`, `PaperLib.CategoryTheory.tensorRightEquivalenceOfTensorInverse`: full-faithfulness structure on `tensorRight L` and autoequivalence induced by a two-sided tensor inverse.
- `PaperLib.CategoryTheory.rightTensorIter`, `PaperLib.CategoryTheory.rightTensorIterFunctor`, `PaperLib.CategoryTheory.HasLefschetzCancellation.fullyFaithfulRightTensorIterFunctor`: iterated right tensor powers `X ⊗ L^{[k]}`, endofunctors, and full faithfulness.
- `PaperLib.CategoryTheory.rightTensorIterHomEquiv`, `PaperLib.CategoryTheory.rightTensorIterHomAddEquiv`, `PaperLib.CategoryTheory.rightTensorIterHomLinearEquiv`: canonical level-shift bijections and their additive and `R`-linear upgrades.
- `PaperLib.CategoryTheory.gradedDegOneQ`: degree-`1` concentrated rational vector space $\mathbb{Q}[1]$ in `GradedObject ℕ (ModuleCat ℚ)`.

**Main results**

- `PaperLib.CategoryTheory.hasLefschetzCancellation_iff`, `PaperLib.CategoryTheory.hasLefschetzCancellation_iff_fullyFaithful`: characterizations of Lefschetz tensor cancellation via bijectivity of right whiskering and full faithfulness of `tensorRight L`.
- `PaperLib.CategoryTheory.HasLefschetzCancellation.of_isEquivalence_tensorRight`, `PaperLib.CategoryTheory.HasLefschetzCancellation.of_tensorInverse`, `PaperLib.CategoryTheory.HasLefschetzCancellation.of_rightTensorInverse_braided`: sufficient conditions from tensor equivalences, two-sided inverses, and braided right inverses.
- `PaperLib.CategoryTheory.rightTensorIter_add`, `PaperLib.CategoryTheory.rightTensorIterHomEquiv_comp`, `PaperLib.CategoryTheory.rightTensorIterHomEquiv_add`: associativity and functoriality of iterated right tensor powers and level-shift bijections.
- `PaperLib.CategoryTheory.isZero_tensorGradedDegOneQ_zero`, `PaperLib.CategoryTheory.hasLefschetzCancellation_gradedDegOneQ`, `PaperLib.CategoryTheory.not_hasLefschetzCancellation_zero_moduleCatQ`: positive and negative domain-authentic witnesses on `GradedObject ℕ (ModuleCat ℚ)` and `ModuleCat ℚ`.

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*


### Manin's Identity Principle and Orthogonal Projector Decompositions

`PaperLib.AlgebraicGeometry.Motives.ProjectiveChowMotive.ManinDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/ProjectiveChowMotive/ManinDecomposition.lean) · 99 public theorems · 24 definitions · 1,062 lines

Following Manin's *Correspondences, Motifs and Monoidal Transformations* (§3), this module converts universal functorial hom-group decompositions in preadditive categories into canonical split biproduct systems, biproduct isomorphisms, and complete mutually orthogonal projector decompositions in `M` and in its Karoubi envelope `Karoubi M`, together with the rigid monoidal base-change form of Manin's identity principle. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.covariantYonedaSum`, `PaperLib.CategoryTheory.IsCovariantYonedaDecomp`, `PaperLib.CategoryTheory.contravariantYonedaSum`, `PaperLib.CategoryTheory.IsContravariantYonedaDecomp`, `PaperLib.CategoryTheory.IsSplitBiproductDecomp`, `PaperLib.CategoryTheory.IsCompleteOrthogonalProjectors`: representable direct-sum systems and complete mutually orthogonal projector families.
- `PaperLib.CategoryTheory.IsCovariantYonedaDecomp.proj`, `PaperLib.CategoryTheory.IsContravariantYonedaDecomp.incl`, `PaperLib.CategoryTheory.IsSplitBiproductDecomp.covariantHomAddEquiv`, `PaperLib.CategoryTheory.IsSplitBiproductDecomp.contravariantHomAddEquiv`, `PaperLib.CategoryTheory.IsSplitBiproductDecomp.biproductIso`: canonical complements, hom-group equivalences, and biproduct isomorphisms.
- `PaperLib.CategoryTheory.karoubiProjectorSummand`, `PaperLib.CategoryTheory.karoubiProjectorInl`, `PaperLib.CategoryTheory.karoubiProjectorFst`, `PaperLib.CategoryTheory.karoubiCompleteProjectorIso`, `PaperLib.CategoryTheory.IsSplitBiproductDecomp.karoubiSummandIso`: Karoubi projector summands and canonical decomposition `⨁ i, (X, p i) ≅ (toKaroubi M).obj X` without ambient finite biproducts in `M`.
- `PaperLib.CategoryTheory.leftDualUnitHomEquiv`: left-dual unit adjunction equivalence `(S ⟶ X) ≃ (𝟙_ M ⟶ (ᘁS) ⊗ X)`.
- `PaperLib.CategoryTheory.ratProdManinIncl`, `PaperLib.CategoryTheory.ratProdManinProj`, `PaperLib.CategoryTheory.ratProdManinProjector`, `PaperLib.CategoryTheory.zmodTwoSignFDRep`: concrete rational-module and finite-group representation witnesses.

**Main results**

- `PaperLib.CategoryTheory.isIso_iff_forall_postcomp_bijective`, `PaperLib.CategoryTheory.isIso_iff_forall_precomp_bijective`: Yoneda reflection of isomorphisms.
- `PaperLib.CategoryTheory.isCovariantYonedaDecomp_iff_exists_isSplitBiproductDecomp`, `PaperLib.CategoryTheory.isCovariantYonedaDecomp_iff_isIso_biproduct_desc`, `PaperLib.CategoryTheory.isContravariantYonedaDecomp_iff_exists_isSplitBiproductDecomp`, `PaperLib.CategoryTheory.isContravariantYonedaDecomp_iff_isIso_biproduct_lift`: covariant and contravariant Manin direct-sum criteria and canonical biproduct isomorphisms.
- `PaperLib.CategoryTheory.IsSplitBiproductDecomp.isCompleteOrthogonalProjectors`, `PaperLib.CategoryTheory.isSplitBiproductDecomp_karoubiProjector`, `PaperLib.CategoryTheory.hasBiproduct_karoubiProjectorSummand`: Karoubi projector decompositions and unconditional biproduct existence.
- `PaperLib.CategoryTheory.isIso_iff_forall_unit_whiskerLeft_postcomp_bijective`, `PaperLib.CategoryTheory.isIso_iff_forall_family_whiskerLeft_postcomp_bijective`, `PaperLib.CategoryTheory.isCovariantYonedaDecomp_iff_forall_family_whiskerLeft_bijective`, `PaperLib.CategoryTheory.isIso_biproduct_desc_iff_forall_family_whiskerLeft_bijective`: rigid monoidal base-change form of Manin's identity principle and direct-sum decompositions.
- `PaperLib.CategoryTheory.isSplitBiproductDecomp_ratProdManin`, `PaperLib.CategoryTheory.not_isIso_zero_zmodTwoSignFDRep`, `PaperLib.CategoryTheory.bijective_unit_whiskerLeft_zero_zmodTwoSignFDRep`, `PaperLib.CategoryTheory.not_bijective_sign_whiskerLeft_zero_zmodTwoSignFDRep`: nontrivial positive/negative witnesses on `ModuleCat ℚ` and sharpness of universal monoidal base change in `FDRep ℚ (Multiplicative (ZMod 2))`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*; [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*


### Motivic Poincaré Duality Shifts and Twisted Hom Gradings

`PaperLib.AlgebraicGeometry.Motives.ProjectiveChowMotive.PoincareDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/ProjectiveChowMotive/PoincareDuality.lean) · 9 public theorems · 19 definitions · 306 lines

Formalizes $\mathbb{Z}$-indexed Tate twist families (`PaperLib.AlgebraicGeometry.TateLineBundle`), duals and adjunction bijections for twisted objects $(X(m))^\vee \cong X^\vee(-m)$, motivic Poincaré duality shifts $X^\vee \cong X(d)$ (`PaperLib.AlgebraicGeometry.TateLineBundle.HasMotivicPoincareDuality`) with Chow-motive hom-degree bijections and tensor/twist dimension laws, and domain-authentic positive and negative witnesses on `PaperLib.CategoryTheory.GradedLine ℚ 1`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.TateLineBundle`, `PaperLib.AlgebraicGeometry.trivialTateLineBundle`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistObj`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistZeroIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistAddIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.lineTensorNegIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.negTensorLineIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistHomShiftEquiv`.
- `PaperLib.AlgebraicGeometry.TateLineBundle.lineRightDualIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistedRightDualIsoLeft`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistedRightDualIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistedHomUnitEquiv`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistedHomUnitLeftDualEquiv`.
- `PaperLib.AlgebraicGeometry.TateLineBundle.HasMotivicPoincareDuality`, `PaperLib.AlgebraicGeometry.TateLineBundle.poincareDualityHomEquiv`, `PaperLib.AlgebraicGeometry.TateLineBundle.tensorPoincareDualityIso`, `PaperLib.AlgebraicGeometry.TateLineBundle.twistPoincareDualityIso`.
- `PaperLib.CategoryTheory.GradedLine.exactPairingNeg`, `PaperLib.CategoryTheory.GradedLine.instHasRightDual`, `PaperLib.CategoryTheory.GradedLine.instHasLeftDual`, `PaperLib.CategoryTheory.GradedLine.instRigidCategory`, `PaperLib.CategoryTheory.GradedLine.degreeTateLineBundle`.

**Main results**

- `PaperLib.AlgebraicGeometry.TateLineBundle.hasLefschetzCancellation_line`: every Tate object $T_m$ satisfies Lefschetz tensor cancellation.
- `PaperLib.AlgebraicGeometry.TateLineBundle.HasMotivicPoincareDuality.tensor`: motivic Poincaré duality is closed under tensor products with additive dimension $d_X + d_Y$.
- `PaperLib.AlgebraicGeometry.TateLineBundle.HasMotivicPoincareDuality.twist`: motivic Poincaré duality shifts dimension from $d_X$ to $d_X - 2k$ under twisting by $k$.
- `PaperLib.CategoryTheory.GradedLine.hasMotivicPoincareDuality_neg_two_mul`, `PaperLib.CategoryTheory.GradedLine.not_hasMotivicPoincareDuality_one_zero`: positive and negative nontrivial witnesses for motivic Poincaré duality on `GradedLine ℚ 1`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*


### Grothendieck–Manin Projective Bundle Motive Decomposition

`PaperLib.AlgebraicGeometry.Motives.ProjectiveChowMotive.ProjectiveBundleMotive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/ProjectiveChowMotive/ProjectiveBundleMotive.lean) · 82 public theorems · 16 definitions · 1,077 lines

Following Manin's *Correspondences, Motifs and Monoidal Transformations* (§7) and Fulton's *Intersection Theory* (§3.2–3.3), this module constructs the explicit Horner dual basis $(\eta_{c, i})_{0 \le i < r}$ for the tautological powers $(\xi_c^j)_{0 \le j < r}$ in Grothendieck's projective bundle algebra $A_c = R[X]/(P_c(X))$, proves unimodularity of the Poincaré trace pairing $(u, v) \mapsto \pi_*(u \cdot v)$ and complete mutual orthogonality of the projectors $E_{c, i}(z) = \pi_*(\eta_{c, i} \cdot z)\,\xi_c^i$, establishes the categorical split biproduct and spherical quantum-dimension formulas, and specializes to twisted Leray–Hirsch modules $A_c \otimes_R M$ and `TauCeti.AlgebraicGeometry.Chow.ChowGroup`. All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.AlgebraicGeometry.ProjectiveBundle.chernPolyCoeff`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerDualPoly`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerDualClass`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerProjector`: Chern polynomial coefficients, Horner dual polynomials and classes, and projective-bundle projector endomorphisms.
- `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerDualCoordEquiv`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerDualBasis`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.poincareTraceBilin`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.poincareTraceDualEquiv`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.projectiveBundleDiag`: Horner dual free $R$-basis, unimodular symmetric Poincaré trace pairing, dual-module equivalence, and diagonal class.
- `PaperLib.AlgebraicGeometry.ProjectiveBundle.tautologicalPowSpanEquiv`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerProjectorRangeEquiv`: rank-one line and projector-image identifications with $R$.
- `PaperLib.AlgebraicGeometry.ProjectiveBundle.lerayHirschIncl`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerTensorProj`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.chowLerayHirschIncl`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.chowHornerTensorProj`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.intTwistedRankTwoChern`: twisted module and Chow-group Leray–Hirsch maps and rank-two integral Chern witness.

**Main results**

- `PaperLib.AlgebraicGeometry.ProjectiveBundle.X_pow_mul_hornerDualPoly`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.relPushforward_hornerDualClass_mul_pow`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.relPushforward_hornerDualClass_zero`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.relPushforward_hornerDualClass_zero_mul_pow`: upper-tail division identity, exact Kronecker duality pairing, and top excess Horner formulas.
- `PaperLib.AlgebraicGeometry.ProjectiveBundle.isSymm_poincareTraceBilin`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.nondegenerate_poincareTraceBilin`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.isSymmetricFrobeniusFunctional_relPushforward`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.rid_lTensor_poincareTrace_projectiveBundleDiag`: Poincaré trace nondegeneracy, symmetric Frobenius functional bridge, and diagonal contraction.
- `PaperLib.AlgebraicGeometry.ProjectiveBundle.isCompleteOrthogonalProjectors_hornerProjector`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.trace_hornerProjector`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.trace_id_grothendieckChernPoly`, `PaperLib.CategoryTheory.quantumDim_tensorPow`, `PaperLib.CategoryTheory.IsSplitBiproductDecomp.quantumDim_eq_sum_of_iso_tensorPow`, `PaperLib.CategoryTheory.IsCovariantYonedaDecomp.quantumDim_eq_sum_of_iso_tensorPow`: complete orthogonal projectors, algebraic traces, and spherical quantum-dimension formulas.
- `PaperLib.AlgebraicGeometry.ProjectiveBundle.isSplitBiproductDecomp_lerayHirsch`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.isCompleteOrthogonalProjectors_horner_rTensor`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.isSplitBiproductDecomp_chowLerayHirsch`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.hornerDualClass_intTwistedChern_zero_ne`, `PaperLib.AlgebraicGeometry.ProjectiveBundle.specRatTwistedChowZeroNeUntwisted`: twisted module and Chow-group decompositions and rank-two positive/negative witnesses (including `not_isCompleteOrthogonalProjectors_untwisted_intTwistedRankTwoChern`).

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*; [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*


### Formal Tate-Twist Category and Stabilization Autoequivalences

`PaperLib.AlgebraicGeometry.Motives.ProjectiveChowMotive.TateTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/ProjectiveChowMotive/TateTwist.lean) · 36 public theorems · 17 definitions · 1,092 lines

Constructs the formal Tate-twist category `Tate(C, L)` (`PaperLib.CategoryTheory.TateTwistCat`) of a monoidal category `(C, ⊗, 𝟙_ C)` along an object `L : C` satisfying `PaperLib.CategoryTheory.HasLefschetzCancellation`, proves level-independence of stabilized hom sets (`PaperLib.CategoryTheory.tateHomEquiv`), establishes preadditive, `R`-linear, finite-biproduct, and idempotent-completeness permanence, constructs the group of Tate shift autoequivalences (`PaperLib.CategoryTheory.tateShiftFunctor`, `PaperLib.CategoryTheory.tateShiftEquivalence`) and Lefschetz absorption isomorphisms (`PaperLib.CategoryTheory.tensorLefschetzTateIso`), and separates `HasLefschetzCancellation` from tensor invertibility on `GradedObject ℕ (ModuleCat ℚ)`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.tateMinOffset`, `PaperLib.CategoryTheory.tateSrcExp`, `PaperLib.CategoryTheory.tateTgtExp`: minimal nonnegative stabilization offsets and canonical source/target exponents for formal Tate twists.
- `PaperLib.CategoryTheory.TateTwistCat`: objects `(X, m)` of the formal Tate-twist category `Tate(C, L)`, with categorical, preadditive, and `R`-linear structures.
- `PaperLib.CategoryTheory.rightTensorLevelShiftEquiv`, `PaperLib.CategoryTheory.tateComp`, `PaperLib.CategoryTheory.tateHomEquiv`, `PaperLib.CategoryTheory.tateHomAddEquiv`, `PaperLib.CategoryTheory.tateHomLinearEquiv`: common-offset level transport, composition, and level-independent hom bijections (plus additive and `R`-linear upgrades).
- `PaperLib.CategoryTheory.untwistedToTate`, `PaperLib.CategoryTheory.untwistedToTateFullyFaithful`, `PaperLib.CategoryTheory.tateShiftFunctor`, `PaperLib.CategoryTheory.tateShiftEquivalence`: untwisted fully faithful embedding and integer Tate shift autoequivalences.
- `PaperLib.CategoryTheory.rightTensorIterTateIso`, `PaperLib.CategoryTheory.tensorLefschetzTateIso`, `PaperLib.CategoryTheory.tensorLefschetzTateNatIso`, `PaperLib.CategoryTheory.lefschetzTateIsoUnitNegOne`: Lefschetz absorption isomorphisms in `TateTwistCat C L`.

**Main results**

- `PaperLib.CategoryTheory.TateTwistCat.instCategory`, `PaperLib.CategoryTheory.TateTwistCat.instPreadditive`, `PaperLib.CategoryTheory.TateTwistCat.instLinear`, `PaperLib.CategoryTheory.TateTwistCat.instHasZeroObject`, `PaperLib.CategoryTheory.TateTwistCat.instHasBinaryBiproducts`, `PaperLib.CategoryTheory.TateTwistCat.instHasFiniteBiproducts`, `PaperLib.CategoryTheory.TateTwistCat.instIsIdempotentComplete`: categorical and additive/Karoubi permanence properties of `TateTwistCat C L`.
- `PaperLib.CategoryTheory.tateHomEquiv_canonical`, `PaperLib.CategoryTheory.tateHomEquiv_id`, `PaperLib.CategoryTheory.tateHomEquiv_shift`, `PaperLib.CategoryTheory.tateHomEquiv_comp`: unitality, shift compatibility, and functoriality of `tateHomEquiv`.
- `PaperLib.CategoryTheory.tateShiftFunctor_zero`, `PaperLib.CategoryTheory.tateShiftFunctor_add`, `PaperLib.CategoryTheory.isEquivalence_untwistedToTate`: strict group laws for Tate shift autoequivalences and equivalence criterion when `tensorRight L` is an equivalence.
- `PaperLib.CategoryTheory.not_essSurj_untwistedToTate_gradedDegOneQ`, `PaperLib.CategoryTheory.instNontrivialTateTwistCat`: separation between Lefschetz cancellation and tensor invertibility on `GradedObject ℕ (ModuleCat ℚ)`, and unconditional nontriviality.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Pure Graded Motives, Tate Twists, and Manin's Identity Principle

`PaperLib.AlgebraicGeometry.Motives.PureMotive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/PureMotive.lean) · 64 public theorems · 25 definitions · 972 lines

For a semiring `R` and an internally `ℤ`-graded `R`-linear preadditive category `C` (`PaperLib.CategoryTheory.GradedLinear R ℤ C`), restricting `GradedShiftClosure ℤ C` to degree-`0` morphisms and taking the Karoubi envelope yields Grothendieck's pure motives `PureMotive R C`:

1. **Degree-zero slices, effective/pure motives, and Tate twists**: `DegreeZeroSlice R ι C` over any `[Semiring R]` and `[AddMonoid ι]` (via `GradedLinear.neg_mem_homPiece`), `inclusion`, `mapGraded`, `EffectiveMotive`, `PureMotive`, `ofObjShift`, `ofObj`, and `tateTwist`.
2. **Effective embedding and Tate twist autoequivalences**: fully faithful `R`-linear `fromEffective`, `tateTwistZeroIso`, `tateTwistCompIso`, `tateTwistEquivalence`, `homOfObjShiftTateTwistLinearEquiv`, and `[Nontrivial R]` witnesses on `ModuleCat R`.
3. **Retract-biproduct spans and Manin's identity principle**: `InRetractBiproductSpan G`, closure properties, vanishing and isomorphism criteria (`eq_zero_iff`, `isIso_iff`), `Karoubi (Mat_ A)` specialization, and positive/negative witnesses on `ModuleCat ℤ`.
4. **Additive pure motives and split Tate rank uniqueness**: `AdditivePureMotive R C`, `dualBasisBiproductIso`, and split Tate rank uniqueness (`card_fiber_eq_of_biproduct_iso`, `card_eq_of_biproduct_iso`) over `[CommRing R] [Nontrivial R]`.

**Main declarations**

- `DegreeZeroSlice`, `DegreeZeroSlice.inclusion`, `DegreeZeroSlice.mapGraded`, `EffectiveMotive`, `PureMotive`, `PureMotive.ofObjShift`, `PureMotive.ofObj`, `PureMotive.fromEffective`
- `PureMotive.tateTwist`, `PureMotive.tateTwistZeroIso`, `PureMotive.tateTwistCompIso`, `PureMotive.tateTwistEquivalence`, `PureMotive.homOfObjShiftTateTwistLinearEquiv`
- `InRetractBiproductSpan`, `InRetractBiproductSpan.eq_zero_iff`, `InRetractBiproductSpan.isIso_iff`, `inRetractBiproductSpan_karoubi_mat`
- `AdditivePureMotive`, `AdditivePureMotive.ofObjShift`, `AdditivePureMotive.tateTwist`, `AdditivePureMotive.dualBasisBiproductIso`, `AdditivePureMotive.card_fiber_eq_of_biproduct_iso`, `AdditivePureMotive.card_eq_of_biproduct_iso`

**Literature-linked results**

- *theorem, close match* — Proves full faithfulness of effective motive embeddings, Tate twist groupoid coherences, Manin's identity principle for vanishing and isomorphisms, and split Tate rank uniqueness. (64 declarations; Manin 1968; Scholl 1994; André 2004)

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Von Neumann Regularity, Karoubi Envelopes, and Semisimple Endomorphism Algebras

`PaperLib.AlgebraicGeometry.Motives.SemisimpleKaroubi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/SemisimpleKaroubi.lean) · 25 public theorems · 6 definitions · 987 lines

This module formalizes (under standard Lean axioms) the categorical mechanism turning an idempotent-complete additive category with semisimple endomorphism rings into a finite-semisimple abelian category, together with its permanence under passage to the Karoubi envelope.

**Main definitions**

- `PaperLib.CategoryTheory.IsVonNeumannRegularCategory`, `PaperLib.CategoryTheory.HasSemisimpleEnd`: categorical von Neumann regularity of all morphisms and semisimplicity of all endomorphism rings.
- `PaperLib.CategoryTheory.normalMonoOfMonoOfIsVonNeumannRegular`, `PaperLib.CategoryTheory.normalEpiOfEpiOfIsVonNeumannRegular`, `PaperLib.CategoryTheory.abelianOfIsVonNeumannRegular`: split normal monomorphisms, split normal epimorphisms, and the split abelian category structure on an idempotent-complete von Neumann regular preadditive category with finite biproducts.
- `PaperLib.CategoryTheory.Idempotents.karoubiAbelianOfHasSemisimpleEnd`: abelian category structure on `Karoubi D` when `D` has finite biproducts and semisimple endomorphism rings.

**Main results**

- `PaperLib.CategoryTheory.isVonNeumannRegularCategory_iff`, `PaperLib.CategoryTheory.IsVonNeumannRegularCategory.of_equivalence`, `PaperLib.CategoryTheory.Equivalence.isVonNeumannRegularCategory_iff`, `PaperLib.CategoryTheory.hasSemisimpleEnd_iff`, `PaperLib.CategoryTheory.HasSemisimpleEnd.of_fullyFaithful`, `PaperLib.CategoryTheory.HasSemisimpleEnd.of_equivalence`, `PaperLib.CategoryTheory.Equivalence.hasSemisimpleEnd_iff`: characterizations and invariance across functors and equivalences.
- `PaperLib.IsSemisimpleRing.exists_mul_mul_self`, `PaperLib.IsSemisimpleRing.exists_mulOpposite_ringEquiv_pi_matrix_divisionRing`, `PaperLib.IsIdempotentElem.corner_ideal_eq_span_idempotent`, `PaperLib.IsIdempotentElem.isSemisimpleRing_corner`, `PaperLib.CategoryTheory.Idempotents.Karoubi.isSemisimpleRing_end`: von Neumann regularity, opposite-ring Artin--Wedderburn decomposition, and corner-ring / Karoubi endomorphism semisimplicity.
- `PaperLib.CategoryTheory.isVonNeumannRegularCategory_iff_forall_end`, `PaperLib.CategoryTheory.HasSemisimpleEnd.isVonNeumannRegularCategory`, `PaperLib.CategoryTheory.IsVonNeumannRegularCategory.isSplitMono_of_mono`, `PaperLib.CategoryTheory.IsVonNeumannRegularCategory.isSplitEpi_of_epi`, `PaperLib.CategoryTheory.IsVonNeumannRegularCategory.splitMonoCategory`, `PaperLib.CategoryTheory.IsVonNeumannRegularCategory.splitEpiCategory`, `PaperLib.CategoryTheory.hasKernel_of_isVonNeumannRegular`, `PaperLib.CategoryTheory.hasCokernel_of_isVonNeumannRegular`: reduction of categorical von Neumann regularity to endomorphism rings and split kernels/cokernels.
- `PaperLib.CategoryTheory.isFiniteSemisimpleCategory_of_hasSemisimpleEnd`, `PaperLib.CategoryTheory.hasSemisimpleEnd_of_isFiniteSemisimpleCategory`, `PaperLib.CategoryTheory.hasSemisimpleEnd_iff_nonempty_abelian_and_isFiniteSemisimpleCategory`, `PaperLib.CategoryTheory.hasSemisimpleEnd_iff_isFiniteSemisimpleCategory`: Jannsen's categorical semisimplicity equivalence.
- `PaperLib.CategoryTheory.Idempotents.hasSemisimpleEnd_karoubi_iff`, `PaperLib.CategoryTheory.Idempotents.isFiniteSemisimpleCategory_karoubi`: permanence of semisimple endomorphism rings and finite semisimplicity under `Karoubi D`.
- `PaperLib.CategoryTheory.instNontrivialFGModuleCatRat`, `PaperLib.CategoryTheory.instHasSemisimpleEndFGModuleCatRat`, `PaperLib.CategoryTheory.instIsVonNeumannRegularCategoryFGModuleCatRat`, `PaperLib.CategoryTheory.instNontrivialModuleCatInt`, `PaperLib.CategoryTheory.not_hasSemisimpleEnd_moduleCatInt`, `PaperLib.CategoryTheory.not_isVonNeumannRegularCategory_moduleCatInt`: nontrivial positive and negative categorical witnesses.

**Sources**: [Jannsen 1992](https://doi.org/10.1007/bf01231898), *Motives, numerical equivalence, and semi-simplicity*; [Goodearl 1979](https://openalex.org/W1603686988), *Von Neumann regular rings*; [Balmer & Schlichting 2001](https://doi.org/10.1006/jabr.2000.8529), *Idempotent Completion of Triangulated Categories*; [Grothendieck 1957](https://doi.org/10.2748/tmj/1178244839), *Sur quelques points d'algèbre homologique, I*; [Kashiwara & Schapira 2005](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*


### Symmetric Tensor Projectors, Kimura Finite-Dimensionality, and André–Kahn Partial Traces

`PaperLib.AlgebraicGeometry.Motives.SymmetricProjector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/SymmetricProjector.lean) · 96 public theorems · 17 definitions · 1,024 lines

Symmetric-group action on `TauCeti.tensorPow` via `TauCeti.permCoxeterSystem`, rational symmetrizers and antisymmetrizers, symmetric and exterior powers in `Karoubi C`, Kimura–O'Sullivan finite-dimensionality predicates, and right partial trace power identities on `negligibleIdeal`.

**Main declarations**

- `TauCeti.adjBraidingSwapHom`, `TauCeti.adjBraidingSwap`, `TauCeti.tensorPowPermEnd`, `TauCeti.tensorPowPerm`, `TauCeti.permShiftSucc`: Coxeter `S_n`-action and `0`-fixing shift.
- `TauCeti.symmetrizer`, `TauCeti.antisymmetrizer`: rational symmetrizer and antisymmetrizer.
- `CategoryTheory.Idempotents.Karoubi.symPower`, `CategoryTheory.Idempotents.Karoubi.extPower`: symmetric and exterior powers in `Karoubi C`.
- `TauCeti.IsEvenlyFiniteDim`, `TauCeti.IsOddlyFiniteDim`, `TauCeti.IsKimuraFiniteDim`: Kimura–O'Sullivan finite-dimensionality predicates, permanence, and `[Nontrivial]` witnesses.
- `TauCeti.rightPartialTrace`: `ℚ`-linear right partial trace, tower/tensor/cyclicity/Fubini/swap identities, André–Kahn–Kimura power identities, and pure-parity vanishing corollaries.

**Literature-linked results**

- *theorem, exact match* — Proves idempotence and orthogonality of symmetrizers and antisymmetrizers, permanence of Kimura finite-dimensionality, André–Kahn partial-trace power identities, and pure-parity vanishing corollaries. (96 declarations; Kimura 2004; André, Kahn & O'Sullivan 2002; André 2004)

**Sources**: [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kimura 2004](https://doi.org/10.1007/s00208-004-0577-3), *Chow groups are finite dimensional, in some sense*; [André, Kahn & O'Sullivan 2002](https://doi.org/10.48550/arxiv.math/0203273), *Nilpotence, radicaux et structures monoïdales*; [André 2004](https://openalex.org/W1621521790), *Une introduction aux motifs (motifs purs, motifs mixtes, périodes)*


### Abstract Tate Motive Categories, Split Tate Rank, Multiplicity, and Reduced Motives

`PaperLib.AlgebraicGeometry.Motives.TateCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Motives/TateCategory.lean) · 53 public theorems · 31 definitions · 971 lines

Flags: 2 formalization caveats

Abstract categorical framework for Tate motives (`TateMotiveCategory`, `AdditivePureMotive` realization), split Tate rank and twist multiplicities (`IsSplitTate`, `tateRank`, `tateMultiplicity`, Hom finiteness), multiplicity and upper/lower/outer retract calculus, reduced motives via `TauCeti.MorphismIdeal`, and concrete `[Nontrivial]` witnesses.

**Main declarations**

- `TateMotiveCategory`, `tateObj`, `chowCohom`, `chowHom`, `tateObjZeroIso`, `tateShiftTateObjIso`, `tateShiftMapEquiv`, `tateObjEndLinearEquiv`, `additivePureMotiveTateMotiveCategory`
- `IsSplitTate`, `card_fiber_eq_of_tateBiproduct_iso`, `card_eq_of_tateBiproduct_iso`, `tateRank`, `tateRank_def`, `tateMultiplicity`, `tateMultiplicity_def`, `finite_hom_of_isSplitTate`, `finite_end_of_isSplitTate`
- `IsUpper`, `IsLower`, `IsOuter`, `motiveMult`, `motiveComult`, `degreeMap`, `codegreeMap`, `isUpperRetract_tfae`, `isLowerRetract_tfae`, `isUpperRetract_zeroCycles_tfae`, `isLowerRetract_codim_tfae`, `nontrivial_chowCohom_iff_exists_eq`, `nontrivial_chowHom_iff_exists_eq`, `isUpper_iff_tateMultiplicity_zero_pos`, `isLower_iff_tateMultiplicity_dim_pos`
- `reducedFunctor`, `reducedKaroubiFunctor`, `finite_end_reducedKaroubi_of_finite_end`, `additivePureMotiveModuleCatTateMotiveCategory`, `tateCategory_rat_splitTate_and_outer_witness`

**Literature-linked results**

- *theorem, close match* — Proves split Tate rank and multiplicity invariance, Hom finiteness over finite coefficient rings, TFAE characterizations of upper and lower Tate retracts, and endomorphism finiteness in reduced Karoubi categories. (53 declarations; Elman, Karpenko & Merkurjev 2008; Manin 1968; Scholl 1994)

**Sources**: [Elman, Karpenko & Merkurjev 2008](https://doi.org/10.1090/coll/056), *The Algebraic and Geometric Theory of Quadratic Forms*; [Murre, Nagel & Peters 2013](https://doi.org/10.1090/ulect/061), *Lectures on the Theory of Pure Motives*; [Manin 1968](https://doi.org/10.1070/sm1968v006n04abeh001070), *Correspondences, motifs and monoidal transformations*; [Scholl 1994](https://doi.org/10.1090/pspum/055.1/1265529), *Classical motives*


