# Noncommutative

Area `PaperLib.AlgebraicGeometry.Noncommutative` of DeepMind's PaperLib: 9 modules, 497 public theorems, 264 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CohomologicalProperness` | 47 | Cohomologically Proper Differential Graded Categories and Homological Euler Pairings |
| `PointModule` | 41 | Ideal Criteria, Connected-Graded Coincidence, and Multilinearizations for Point Modules |
| `PointModule/Basic` | 61 | Point Modules of Non-Connected Graded Algebras and Auxiliary Quiver Representations |
| `PointStack` | 22 | Point Stack Presentations, Gluing Squares, and Connected-Graded Coarse Moduli |
| `PointStack/Basic` | 69 | Multilinearizations, Point Schemes, and Quotient Point Stacks |
| `PointStack/Connected` | 16 | Connected-Graded Point Schemes, Coarse Moduli Spaces, and Witnesses |
| `QuadraticAlgebra` | 99 | Quadratic Quotient Algebras, Quadratic Zhang Twists, and Twisting Sequences |
| `SerreQuotient` | 64 | Right-Bounded Graded Torsion and the Artin–Zhang Projective Quotient Category |
| `ZhangTwist` | 78 | Zhang Twists of Graded Algebras and Equivalence of Graded Module Categories |

### Cohomologically Proper Differential Graded Categories and Homological Euler Pairings

`PaperLib.AlgebraicGeometry.Noncommutative.CohomologicalProperness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/CohomologicalProperness.lean) · 47 public theorems · 14 definitions · 895 lines

For a differential graded category `C` over a commutative ring `R` (`TauCeti.DGCategory R C`), objects `X, Y : C` have Hom complex `dgHomComplex R X Y` and cohomological support `dgCohomologicalSupport R X Y : Set ℤ` recording the degrees `n : ℤ` where `(dgHomComplex R X Y).homology n` is nontrivial. `C` is **cohomologically proper** over `R` (`TauCeti.IsCohomologicallyProper R C`) when every support is finite and every cohomology module is finitely generated over `R`; over a field `K`, this guards `dgTotalHomRank K X Y : ℕ` and `dgEulerPairing K X Y : ℤ`.

**Main declarations**

- `TauCeti.dgCohomologicalSupport`, `TauCeti.IsCohomologicallyProper`, and `TauCeti.dgCohomologicalSupportFinset`: cohomological support and cohomological properness.
- `TauCeti.dgTotalHomRank` and `TauCeti.dgEulerPairing`: total Hom cohomology rank and homological Euler pairing over a field `K`, guarded by `[IsCohomologicallyProper K C]`.
- `TauCeti.finite_dgCohomologicalSupport_and_finite_homology_iff`, `TauCeti.isCohomologicallyProper_iff_finite_directSum`, and `TauCeti.dgTotalHomRank_eq_finrank_directSum`: total direct-sum cohomology characterizations.
- `TauCeti.dgPrecompCochainMap`, `TauCeti.dgPostcompCochainMap`, `TauCeti.DGHomotopyCategory.homCohomologyPrecomp`, `TauCeti.DGHomotopyCategory.homCohomologyPostcomp`, and `TauCeti.dgHomCohomologyEquivOfHomotopyIso`: `H⁰(C)` actions and isomorphism equivalences.
- `CategoryTheory.EnrichedFunctor.IsQuasiFullyFaithful.isCohomologicallyProper_source`, `CategoryTheory.EnrichedFunctor.IsQuasiEquivalence.isCohomologicallyProper_iff`, and `TauCeti.isCohomologicallyProper_op_iff`: quasi-equivalence, `H⁰`, and opposite invariance.
- `TauCeti.isDGAlgebra_trivialGrading_zero`, `TauCeti.dgSingleObjTrivialZeroHomologyZeroEquiv`, `TauCeti.nontrivial_dgHomComplex_homology_zero_dgSingleObj_field`, `TauCeti.instIsCohomologicallyProperDGSingleObjField`, and `TauCeti.not_isCohomologicallyProper_dgSingleObj_polynomial`: single-object `B K` vs. `B K[X]`.

**Sources**: [Toën 2006](https://doi.org/10.1007/s00222-006-0025-y), *The homotopy theory of dg-categories and derived Morita theory*; [Toën & Vaquié 2007](https://doi.org/10.1016/j.ansens.2007.05.001), *Moduli of objects in dg-categories*; [Keller 2007](https://doi.org/10.4171/022-2/8), *On differential graded categories*; [Tabuada 2015](https://doi.org/10.1090/ulect/063), *Noncommutative Motives*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*


### Ideal Criteria, Connected-Graded Coincidence, and Multilinearizations for Point Modules

`PaperLib.AlgebraicGeometry.Noncommutative.PointModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/PointModule.lean) · 41 public theorems · 18 definitions · 1,313 lines

Re-exports `PaperLib.AlgebraicGeometry.Noncommutative.PointModule.Basic` and establishes:

1. **Ideal and combinatorial degree criteria (`inWeightIdeal`, `outWeightIdeal`)**: characterizing truncated weak and strong `R`-point modules via unit generation of incoming and outgoing arrow weight ideals (`isTruncatedWeakPointModule_iff_inWeightIdeal`, `isTruncatedStrongPointModule_iff_outWeightIdeal`), and over a field via nonzero in-degree in columns `1..d` and nonzero out-degree in columns `0..d-1` of `ModuleAuxQuiver` (`isTruncatedWeakPointModule_iff_inDegree_ne_zero`, `isTruncatedStrongPointModule_iff_outDegree_ne_zero`).
2. **Connected-graded coincidence (`isTruncatedStrongPointModule_of_subsingleton`)**: when `Q` has at most one vertex (`Subsingleton Q`), every truncated weak `R`-point module over an arbitrary commutative `k`-algebra `R` is automatically strong, proved via Zariski localization to the free rank-1 case and the ideal criterion.
3. **Multilinearizations of quiver relations (`AuxArrowVar`, `multilinPath`, `multilinPoly`, `topMultilinPoly`, `multilinIdeal`)**: polynomial multilinearizations `ml_i^d(s)` and `s̃` in `MvPolynomial (AuxArrowVar Q d) k`, evaluation compatibility with `shiftEndoPow` and `unwrapElement` (`aeval_multilinPoly_smul_eq_shiftEndoPow_action`, `aeval_topMultilinPoly_smul_eq_unwrapElement_action`), and vanishing on modules annihilating `I` (`aeval_multilinPoly_eq_zero_of_mem_ideal`, `multilinIdeal_le_ker_aeval`).
4. **Weighted-quiver module constructor and `[Nontrivial]` witnesses**: general construction `WeightedMod w` building a width `d + 1` graded `RQ`-module from prescribed arrow weights `w` with `auxWeight (weightedTriv w) k a = w k a`, together with `[Nontrivial]` witnesses separating weak from strong point modules on the 2-vertex quantum-plane McKay quiver and witnessing connected-graded coincidence on the 2-loop quiver.

**Main declarations**

- `TauCeti.PathAlgebra.inWeightIdeal`, `TauCeti.PathAlgebra.outWeightIdeal`, `TauCeti.PathAlgebra.isTruncatedWeakPointModule_iff_inWeightIdeal`, `TauCeti.PathAlgebra.isTruncatedStrongPointModule_iff_outWeightIdeal`, `TauCeti.PathAlgebra.isTruncatedWeakPointModule_iff_inDegree_ne_zero`, `TauCeti.PathAlgebra.isTruncatedStrongPointModule_iff_outDegree_ne_zero`.
- `TauCeti.PathAlgebra.isTruncatedStrongPointModule_of_subsingleton`.
- `TauCeti.PathAlgebra.AuxArrowVar`, `TauCeti.PathAlgebra.auxArrowVar`, `TauCeti.PathAlgebra.multilinPath`, `TauCeti.PathAlgebra.multilinPoly`, `TauCeti.PathAlgebra.topMultilinPoly`, `TauCeti.PathAlgebra.multilinIdeal`, `TauCeti.PathAlgebra.auxWeightEval`, `TauCeti.PathAlgebra.aeval_multilinPath_smul_eq_action`, `TauCeti.PathAlgebra.aeval_multilinPoly_smul_eq_shiftEndoPow_action`, `TauCeti.PathAlgebra.aeval_topMultilinPoly_smul_eq_unwrapElement_action`, `TauCeti.PathAlgebra.aeval_multilinPoly_eq_zero_of_mem_ideal`, `TauCeti.PathAlgebra.multilinIdeal_le_ker_aeval`.
- `TauCeti.PathAlgebra.WeightedMod`, `TauCeti.PathAlgebra.weightedPiece`, `TauCeti.PathAlgebra.weightedActionHom`, `TauCeti.PathAlgebra.weightedTriv`, `TauCeti.PathAlgebra.auxWeight_weightedTriv`, `TauCeti.PathAlgebra.quantumPlane_strong_pointModule_witness`, `TauCeti.PathAlgebra.quantumPlane_weak_not_strong_witness`, `TauCeti.PathAlgebra.TwoLoopQuiver`, `TauCeti.PathAlgebra.connectedGraded_strong_witness`.

**Sources**: [Artin, Tate & Van den Bergh 2007](https://doi.org/10.1007/978-0-8176-4574-8_3), *Some Algebras Associated to Automorphisms of Elliptic Curves*; [Artin, Tate & Van den Bergh 1991](https://doi.org/10.1007/bf01243916), *Modules over regular algebras of dimension 3*; [Stafford & Van den Bergh 2001](https://doi.org/10.1090/s0273-0979-01-00894-1), *Noncommutative curves and noncommutative surfaces*; [Polishchuk & Positselski 2005](https://doi.org/10.1090/ulect/037), *Quadratic Algebras*; [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*


### Point Modules of Non-Connected Graded Algebras and Auxiliary Quiver Representations

`PaperLib.AlgebraicGeometry.Noncommutative.PointModule.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/PointModule/Basic.lean) · 61 public theorems · 32 definitions · 1,135 lines

Locally free rank-1 modules over commutative rings, weak, strong, and classical truncated point modules for quiver algebras `A = kQ / I`, the truncated dual module `PointDual` over `Qᵒᵖ`, the equivalence between width `d + 1` graded `RQ`-modules annihilating `I` and `RQ^{(d)}`-modules annihilating `I^{(d)}`, and weighted and unweighted auxiliary quivers `Q_M^{wt}` and `Q_M`.

**Main declarations**

- `TauCeti.PathAlgebra.IsLocallyFreeRankOne`, `TauCeti.PathAlgebra.isLocallyFreeRankOne_iff_invertible`, `TauCeti.PathAlgebra.isLocallyFreeRankOne_self`, `TauCeti.PathAlgebra.isLocallyFreeRankOne_dual`, `TauCeti.PathAlgebra.isLocallyFreeRankOne_baseChange`, `TauCeti.PathAlgebra.isLocallyFreeRankOne_iff_finrank_eq_one`: Zariski-locally free rank-1 modules and equivalence with `Module.Invertible`.
- `TauCeti.PathAlgebra.baseChangeHom`, `TauCeti.PathAlgebra.baseChangeIdeal`, `TauCeti.PathAlgebra.QuotientAlg`, `TauCeti.PathAlgebra.quotientAlgMk`, `TauCeti.PathAlgebra.AnnihilatesIdeal`, `TauCeti.PathAlgebra.quotientAlgActionHom`, `TauCeti.PathAlgebra.opIdeal`: base change `kQ →ₐ[k] RQ`, quotient algebra `RQ ⧸ I_R`, and opposite ideals.
- `TauCeti.PathAlgebra.vertexPiece`, `TauCeti.PathAlgebra.IsGeneratedInDegreeZero`, `TauCeti.PathAlgebra.IsTruncatedClassicalPointModule`, `TauCeti.PathAlgebra.IsTruncatedWeakPointModule`, `TauCeti.PathAlgebra.PointDual`, `TauCeti.PathAlgebra.pointDualPiece`, `TauCeti.PathAlgebra.pointDualVertexPieceEquiv`, `TauCeti.PathAlgebra.IsTruncatedStrongPointModule`, `TauCeti.PathAlgebra.isTruncatedStrongPointModule_iff_weak_and_dual_gen`: vertex-graded pieces, classical, weak, and strong truncated point modules, and truncated duality.
- `TauCeti.PathAlgebra.forgetAuxPath`, `TauCeti.PathAlgebra.auxActionAlgHom`, `TauCeti.PathAlgebra.auxModule`, `TauCeti.PathAlgebra.isGradedHom_iff_auxLinear`, `TauCeti.PathAlgebra.auxActionAlgHom_shiftEndoPow_unwrapElement`, `TauCeti.PathAlgebra.annihilates_unwrapIdeal`: `RQ^{(d)}`-module structure and relation unwrapping.
- `TauCeti.PathAlgebra.VertexTriv`, `TauCeti.PathAlgebra.gaugeUnit`, `TauCeti.PathAlgebra.auxWeight`, `TauCeti.PathAlgebra.auxWeight_gauge`, `TauCeti.PathAlgebra.ModuleAuxQuiver`, `TauCeti.PathAlgebra.moduleAuxQuiverChangeTriv`, `TauCeti.PathAlgebra.dualTriv`, `TauCeti.PathAlgebra.auxWeight_pointDual`, `TauCeti.PathAlgebra.moduleAuxQuiverDualVertexEquiv`, `TauCeti.PathAlgebra.moduleAuxQuiverDualArrowEquiv`: arrow weights, gauge rescaling, support auxiliary quivers, and duality `Q_{M^∨} ≅ Q_Mᵒᵖ`.

**Sources**: [Artin, Tate & Van den Bergh 2007](https://doi.org/10.1007/978-0-8176-4574-8_3), *Some Algebras Associated to Automorphisms of Elliptic Curves*; [Artin, Tate & Van den Bergh 1991](https://doi.org/10.1007/bf01243916), *Modules over regular algebras of dimension 3*; [Stafford & Van den Bergh 2001](https://doi.org/10.1090/s0273-0979-01-00894-1), *Noncommutative curves and noncommutative surfaces*; [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*


### Point Stack Presentations, Gluing Squares, and Connected-Graded Coarse Moduli

`PaperLib.AlgebraicGeometry.Noncommutative.PointStack` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/PointStack.lean) · 22 public theorems · 32 definitions · 1,443 lines

Continuing `PointStack/Basic.lean`, for a quiver `Q` and a two-sided ideal `I` of `kQ`, this module establishes:

1. the fiberwise rank-one quiver representation presentation of `weakPointStack` and `strongPointStack`;
2. scheme-theoretic sufficiency of top degree-`d` multilinearizations for the strong point scheme `U_d(A)`;
3. equivariant truncation morphisms on weak and strong point schemes/prestacks and 2-Cartesian gluing equivalences when `I` is generated in degrees `≤ N`;
4. for connected-graded `kQ / I` (`[Unique Q]`), equality `weakPointScheme = strongPointScheme`, diagonal stabilizer of the vertex-torus action, freeness of the rigidified `𝔾_m^d`-action, the glued point scheme `Γ_{A, d}` (`connectedPointScheme`), and its universal categorical and coarse moduli properties;
5. concrete `[Nontrivial]` witnesses (positive locus/coarse-moduli witnesses and hypothesis- sharpness witnesses for multi-vertex quivers and unrigidified torus stabilizers).

**Main declarations**

- `TauCeti.AlgebraicGeometry.IsWeakAuxQuiverRep`, `TauCeti.AlgebraicGeometry.IsStrongAuxQuiverRep`, `TauCeti.AlgebraicGeometry.weakPointStackToRep`, `TauCeti.AlgebraicGeometry.strongPointStackToRep`, `TauCeti.AlgebraicGeometry.weakPointStackToRepFullyFaithful`, `TauCeti.AlgebraicGeometry.strongPointStackToRepFullyFaithful`, `TauCeti.AlgebraicGeometry.isEquivalence_weakPointStackToRep_of_trivial`, `TauCeti.AlgebraicGeometry.isEquivalence_strongPointStackToRep_of_trivial`.
- `TauCeti.AlgebraicGeometry.classicTopIdeal`, `TauCeti.AlgebraicGeometry.mem_strongPointLocus_iff_topMultilinPoly`, `TauCeti.AlgebraicGeometry.strongPointSchemeIsoClassic`.
- `TauCeti.AlgebraicGeometry.weakPointTruncMap`, `TauCeti.AlgebraicGeometry.strongPointTruncMap`, `TauCeti.AlgebraicGeometry.isEquivariant_weakPointTruncMap`, `TauCeti.AlgebraicGeometry.isEquivariant_strongPointTruncMap`, `TauCeti.AlgebraicGeometry.weakTruncStackMap`, `TauCeti.AlgebraicGeometry.strongTruncStackMap`, `TauCeti.AlgebraicGeometry.weakPointStackGluingFunctor`, `TauCeti.AlgebraicGeometry.strongPointStackGluingFunctor`, `TauCeti.AlgebraicGeometry.isEquivalence_weakPointStackGluingFunctor`, `TauCeti.AlgebraicGeometry.isEquivalence_strongPointStackGluingFunctor`.
- `TauCeti.AlgebraicGeometry.weakPointScheme_eq_strongPointScheme_of_subsingleton`, `TauCeti.AlgebraicGeometry.stabilizer_strongPointScheme_eq_diagonal`, `TauCeti.AlgebraicGeometry.isFreeAction_rigidTorus_strongPointScheme`, `TauCeti.AlgebraicGeometry.connectedPointScheme`, `TauCeti.AlgebraicGeometry.connectedPointQuotientToScheme`, `TauCeti.AlgebraicGeometry.isCategoricalModuli_connectedPointQuotientToScheme`, `TauCeti.AlgebraicGeometry.isCoarseModuli_connectedPointQuotientToScheme`.
- `TauCeti.AlgebraicGeometry.nontrivial_strongPointLocus_twoLoop`, `TauCeti.AlgebraicGeometry.nonempty_connectedPointScheme_twoLoop`, `TauCeti.AlgebraicGeometry.weakPointLocus_ne_strongPointLocus_witness`, `TauCeti.AlgebraicGeometry.not_isFreeAction_fullTorus_strongPointScheme_twoLoop`.

**Sources**: [Artin, Tate & Van den Bergh 2007](https://doi.org/10.1007/978-0-8176-4574-8_3), *Some Algebras Associated to Automorphisms of Elliptic Curves*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Stafford & Van den Bergh 2001](https://doi.org/10.1090/s0273-0979-01-00894-1), *Noncommutative curves and noncommutative surfaces*


### Multilinearizations, Point Schemes, and Quotient Point Stacks

`PaperLib.AlgebraicGeometry.Noncommutative.PointStack.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/PointStack/Basic.lean) · 69 public theorems · 41 definitions · 1,389 lines

For a quiver `Q`, a two-sided ideal `I` of `kQ`, and a truncation width `d`, this module develops the multilinearization gauge invariance and unwrapping equivalence (building directly on `TauCeti.PathAlgebra.AuxArrowVar`, `multilinPath`, `multilinPoly`, and `topMultilinPoly` from `PointModule.lean`), the quasi-affine weak and strong point schemes `U_d^w(A)` and `U_d(A)` with their Noetherianity and functor-of-points equivalences, the vertex-torus gauge action and quotient point prestacks `[U_d^w(A) / 𝔾_m^{|Q_0|(d+1)}]^pre` and `[U_d(A) / 𝔾_m^{|Q_0|(d+1)}]^pre`, and their presentation inside the rank-one quiver representation stack `ℛ_{Q^{(d)}}`.

**Main declarations**

- `TauCeti.AlgebraicGeometry.multilinAuxPath`, `TauCeti.AlgebraicGeometry.multilinAuxElem`, `TauCeti.AlgebraicGeometry.multilinPoly_succ_eq_multilinAuxElem`, `TauCeti.AlgebraicGeometry.topMultilinPoly_eq_multilinAuxElem`, `TauCeti.AlgebraicGeometry.multilinIdeal`, `TauCeti.AlgebraicGeometry.torusScale`, `TauCeti.AlgebraicGeometry.torusGaugeAlgEquiv`, `TauCeti.AlgebraicGeometry.torusGaugeAlgEquiv_mem_multilinIdeal`, `TauCeti.AlgebraicGeometry.eval₂Hom_multilinIdeal_eq_zero_iff_unwrapIdeal`, `TauCeti.AlgebraicGeometry.eval₂Hom_multilinIdeal_eq_zero_of_span`.
- `TauCeti.AlgebraicGeometry.auxRepScheme`, `TauCeti.AlgebraicGeometry.auxRelScheme`, `TauCeti.AlgebraicGeometry.inStepOpen`, `TauCeti.AlgebraicGeometry.outStepOpen`, `TauCeti.AlgebraicGeometry.inOpenOpens`, `TauCeti.AlgebraicGeometry.outOpenOpens`, `TauCeti.AlgebraicGeometry.weakPointScheme`, `TauCeti.AlgebraicGeometry.strongPointScheme`, `TauCeti.AlgebraicGeometry.weakPointToSpec`, `TauCeti.AlgebraicGeometry.strongPointToSpec`, `TauCeti.AlgebraicGeometry.strongPointToWeak`, `TauCeti.AlgebraicGeometry.isNoetherian_weakPointScheme`, `TauCeti.AlgebraicGeometry.isNoetherian_strongPointScheme`, `TauCeti.AlgebraicGeometry.WeakPointLocus`, `TauCeti.AlgebraicGeometry.StrongPointLocus`, `TauCeti.AlgebraicGeometry.weakPointSchemeHomEquiv`, `TauCeti.AlgebraicGeometry.strongPointSchemeHomEquiv`.
- `TauCeti.AlgebraicGeometry.instPresheafActionWeakPointScheme`, `TauCeti.AlgebraicGeometry.instPresheafActionStrongPointScheme`, `TauCeti.AlgebraicGeometry.weakPointStack`, `TauCeti.AlgebraicGeometry.strongPointStack`.

**Sources**: [Artin, Tate & Van den Bergh 2007](https://doi.org/10.1007/978-0-8176-4574-8_3), *Some Algebras Associated to Automorphisms of Elliptic Curves*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Laumon & Moret-Bailly 2000](https://doi.org/10.1007/978-3-540-24899-6), *Champs algébriques*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Connected-Graded Point Schemes, Coarse Moduli Spaces, and Witnesses

`PaperLib.AlgebraicGeometry.Noncommutative.PointStack.Connected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/PointStack/Connected.lean) · 16 public theorems · 36 definitions · 1,479 lines

Continuing `PointStack/Basic.lean`, in the connected-graded setting (`[Subsingleton Q]` / `[Unique Q]`): (1) `weakPointScheme` and `strongPointScheme` coincide, the vertex-torus stabilizer is the diagonal subgroup, and the rigidified `𝔾_m^d`-action is free; (2) the glued point scheme `Γ_{A, d}` (`connectedPointScheme`) is a categorical and `isSpecAlgClosedField`-coarse moduli space; and (3) `[Nontrivial]` witnesses prove non-vacuity and sharpness.

**Main declarations**

- `TauCeti.AlgebraicGeometry.inOpenOpens_eq_outOpenOpens_of_subsingleton`, `TauCeti.AlgebraicGeometry.weakPointScheme_eq_strongPointScheme_of_subsingleton`, `TauCeti.AlgebraicGeometry.stabilizer_strongPointScheme_eq_diagonal`, `TauCeti.AlgebraicGeometry.rigidTorusPresheaf`, `TauCeti.AlgebraicGeometry.rigidTorusToFull`, `TauCeti.AlgebraicGeometry.instPresheafActionRigidStrongPointScheme`, `TauCeti.AlgebraicGeometry.isFreeAction_rigidTorus_strongPointScheme`.
- `TauCeti.AlgebraicGeometry.ConnLoop`, `TauCeti.AlgebraicGeometry.ConnChartIdx`, `TauCeti.AlgebraicGeometry.connChartIdeal`, `TauCeti.AlgebraicGeometry.ConnChartAlg`, `TauCeti.AlgebraicGeometry.connOverlapElem`, `TauCeti.AlgebraicGeometry.ConnOverlapAlg`, `TauCeti.AlgebraicGeometry.connTransitionHom`, `TauCeti.AlgebraicGeometry.connTransitionAlgEquiv`, `TauCeti.AlgebraicGeometry.connectedPointGlueData`, `TauCeti.AlgebraicGeometry.connectedPointScheme`, `TauCeti.AlgebraicGeometry.connectedPointToSpec`, `TauCeti.AlgebraicGeometry.connectedChartι`, `TauCeti.AlgebraicGeometry.strongPointToConnected`, `TauCeti.AlgebraicGeometry.strongPointToConnected_smul`, `TauCeti.AlgebraicGeometry.connectedPointQuotientToScheme`, `TauCeti.AlgebraicGeometry.isCategoricalModuli_connectedPointQuotientToScheme`, `TauCeti.AlgebraicGeometry.bijective_connectedPointQuotientToScheme_spec_field`, `TauCeti.AlgebraicGeometry.isCoarseModuli_connectedPointQuotientToScheme`.
- `TauCeti.AlgebraicGeometry.nontrivial_strongPointLocus_twoLoop`, `TauCeti.AlgebraicGeometry.nonempty_connectedPointScheme_twoLoop`, `TauCeti.AlgebraicGeometry.weakPointLocus_ne_strongPointLocus_witness`, `TauCeti.AlgebraicGeometry.not_isFreeAction_fullTorus_strongPointScheme_twoLoop`.

**Sources**: [Artin, Tate & Van den Bergh 2007](https://doi.org/10.1007/978-0-8176-4574-8_3), *Some Algebras Associated to Automorphisms of Elliptic Curves*; [Olsson 2016](https://doi.org/10.1090/coll/062), *Algebraic Spaces and Stacks*; [Rogalski & Zhang 2006](https://doi.org/10.1007/s00209-006-0964-4), *Canonical maps to twisted rings*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*


### Quadratic Quotient Algebras, Quadratic Zhang Twists, and Twisting Sequences

`PaperLib.AlgebraicGeometry.Noncommutative.QuadraticAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/QuadraticAlgebra.lean) · 99 public theorems · 41 definitions · 1,468 lines

Associative quadratic quotient algebras `T_k(V) / (R)` over any commutative ring `k`, internal `ℤ`-grading, graded isomorphisms, quadratic Zhang twists bridged to `GradedAlgebra.ZhangTwist` and `TauCeti.GradedModuleCat.zhangTwistGradedModuleEquiv`, `ℤ`-twisting sequences inducing graded module category equivalences, non-automorphism counterexamples, and three-variable matrix coordinates.

**Main declarations**

- `GradedAlgebra.tensorSquareToTensorAlgebra`, `GradedAlgebra.quadraticIdeal`, `GradedAlgebra.QuadraticQuotient`, `GradedAlgebra.QuadraticQuotient.mkAlgHom`, `GradedAlgebra.QuadraticQuotient.ι`, `GradedAlgebra.QuadraticQuotient.liftAlgHom`, `GradedAlgebra.QuadraticQuotient.algHom_ext`: quadratic quotient `T_k(V) / (R)`.
- `GradedAlgebra.degOneGrading`, `GradedAlgebra.isHomogeneous_quadraticIdeal`, `GradedAlgebra.quadraticQuotientPiece`, `GradedAlgebra.QuadraticQuotient.ι_injective`, `GradedAlgebra.QuadraticQuotient.mkAlgHom_tensorSquare_eq_zero_iff`: internal `ℤ`-grading, degree-1 injectivity, and degree-2 relation recovery.
- `GradedAlgebra.mapRel`, `GradedAlgebra.diagMapRel`, `GradedAlgebra.twistRel`, `GradedAlgebra.IsQuadraticGradedIso`, `GradedAlgebra.quadraticQuotientGradedEquivOfDiagMapRel`, `GradedAlgebra.nonempty_gradedAlgEquiv_quadraticQuotient_iff`: relation actions and graded isomorphisms.
- `GradedAlgebra.quadraticGradedAut`, `GradedAlgebra.quadraticGradedAut.toGradedAlgEquiv`, `GradedAlgebra.quadraticTwistGradedAlgEquiv`, `GradedAlgebra.quadraticTwistGradedModuleEquiv`, `GradedAlgebra.IsZTwistSeq`, `GradedAlgebra.IsQuadraticMoritaEquiv`, `GradedAlgebra.gradedModuleCatEquivOfZTwistSeq`, `GradedAlgebra.not_isQuadraticMoritaEquiv_counterexample`: Zhang twists and `ℤ`-twisting.
- `GradedAlgebra.genX`, `GradedAlgebra.genY`, `GradedAlgebra.genZ`, `GradedAlgebra.relSpan3`, `GradedAlgebra.evalCoordPair`, `GradedAlgebra.tensorToMatrix3`, `GradedAlgebra.matrixToTensor3`, `GradedAlgebra.tensorToMatrix3Equiv`, `GradedAlgebra.det_tensorToMatrix3_congr`, `GradedAlgebra.exists_quadraticGradedAut_isQuadraticGradedIso_twistRel_iff`: `3 × 3` matrices.

**Sources**: [Polishchuk & Positselski 2005](https://doi.org/10.1090/ulect/037), *Quadratic Algebras*; [Priddy 1970](https://doi.org/10.1090/s0002-9947-1970-0265437-8), *Koszul Resolutions*; [Beilinson, Ginzburg & Soergel 1996](https://doi.org/10.1090/s0894-0347-96-00192-0), *Koszul Duality Patterns in Representation Theory*; [Zhang 1996](https://doi.org/10.1112/plms/s3-72.2.281), *Twisted Graded Algebras and Equivalences of Graded Categories*; [Bondal & Polishchuk 1994](https://doi.org/10.1070/im1994v042n02abeh001536), *Homological properties of associative algebras: the method of helices*; [Loday & Vallette 2012](https://doi.org/10.1007/978-3-642-30362-3), *Algebraic Operads*; [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*


### Right-Bounded Graded Torsion and the Artin–Zhang Projective Quotient Category

`PaperLib.AlgebraicGeometry.Noncommutative.SerreQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/SerreQuotient.lean) · 64 public theorems · 23 definitions · 1,013 lines

Let `k` be a commutative ring and `A` a `ℤ`-graded `k`-algebra (`𝒜 : ℤ → Submodule k A`). Following Artin and Zhang, this module develops the Serre class of right-bounded modules in `TauCeti.GradedModuleCat 𝒜`, constructs the projective quotient category `Tail 𝒜` and its exact additive localization functor `tailQ 𝒜`, proves Artin–Zhang tail isomorphisms and descent of right-boundedness-preserving additive equivalences (`tailShift` and `tailZhangTwistEquiv`), and gives `[Nontrivial]` separation witnesses over `k[X]`.

**Main definitions**

- `TauCeti.GradedModuleCat.isRightBounded`, `TauCeti.GradedModuleCat.IsTailTorsion`: right-bounded `ObjectProperty` and tail-torsion predicate on `GradedModuleCat 𝒜`.
- `TauCeti.GradedModuleCat.tailSubmodule`, `TauCeti.GradedModuleCat.tailObj`, `TauCeti.GradedModuleCat.tailι`: degree-`≥ d` tail submodule, graded object, and monomorphism.
- `TauCeti.GradedModuleCat.Tail`, `TauCeti.GradedModuleCat.tailQ`, `TauCeti.GradedModuleCat.instIsSerreClassIsRightBounded`, `TauCeti.GradedModuleCat.instAbelianTail`: projective quotient category `Tail 𝒜`, exact `k`-linear localization functor `tailQ 𝒜`, Serre class instance, and abelian structure.
- `TauCeti.GradedModuleCat.tailObjIso`, `TauCeti.GradedModuleCat.tailObjComparisonIso`, `TauCeti.GradedModuleCat.tailEquivOfGradedEquiv`, `TauCeti.GradedModuleCat.tailShift`, `TauCeti.GradedModuleCat.tailZhangTwistEquiv`: tail isomorphisms, equivalence descent, twisting shifts, and Zhang twist invariance of `Tail`.
- `TauCeti.GradedModuleCat.polynomialIntGrade`, `TauCeti.GradedModuleCat.polynomialQuotientXObj`: `ℤ`-grading on `k[X]` and degree-`0` quotient module `k[X] ⧸ (X)`.

**Main results**

- `TauCeti.GradedModuleCat.isRightBounded_of_isZero`, `TauCeti.GradedModuleCat.isRightBounded_of_mono`, `TauCeti.GradedModuleCat.isRightBounded_of_epi`, `TauCeti.GradedModuleCat.isRightBounded_X₂_of_shortExact`, `TauCeti.GradedModuleCat.isRightBounded_shiftObj_iff`, `TauCeti.GradedModuleCat.isRightBounded_shiftPow_iff`: Serre class closure and shift invariance.
- `TauCeti.GradedModuleCat.isZero_tailQ_obj_iff`, `TauCeti.GradedModuleCat.mono_tailQ_map_iff`, `TauCeti.GradedModuleCat.epi_tailQ_map_iff`, `TauCeti.GradedModuleCat.isIso_tailQ_map_iff`, `TauCeti.GradedModuleCat.isTailTorsion_of_isRightBounded`: exactness and zero/isomorphism criteria in `Tail 𝒜`, plus tail-torsion implication.
- `TauCeti.GradedModuleCat.isIso_tailQ_map_of_piece_bijective`, `TauCeti.GradedModuleCat.isIso_tailQ_map_tailι`, `TauCeti.GradedModuleCat.tailEquivOfGradedEquivCommIso`, `TauCeti.GradedModuleCat.tailShiftCommIso`, `TauCeti.GradedModuleCat.tailZhangTwistCommIso`: Artin–Zhang tail isomorphism theorem and descended equivalence commutation isomorphisms.
- `TauCeti.GradedModuleCat.not_isZero_polynomialQuotientXObj`, `TauCeti.GradedModuleCat.isZero_tailQ_polynomialQuotientXObj`, `TauCeti.GradedModuleCat.not_isRightBounded_polynomialRegular`, `TauCeti.GradedModuleCat.not_isTailTorsion_polynomialRegular`, `TauCeti.GradedModuleCat.not_isZero_tailQ_polynomialRegular`: separation witnesses over `k[X]`.

**Sources**: [Artin & Zhang 1994](https://doi.org/10.1006/aima.1994.1087), *Noncommutative Projective Schemes*; [Gabriel 1962](https://doi.org/10.24033/bsmf.1583), *Des catégories abéliennes*; [Verevkin 1992](https://doi.org/10.1090/trans2/151/02), *On a noncommutative analogue of the category of coherent sheaves on a projective scheme*; [Yekutieli & Zhang 1997](https://doi.org/10.1090/s0002-9939-97-03782-9), *Serre duality for noncommutative projective schemes*; [Zhang 1996](https://doi.org/10.1112/plms/s3-72.2.281), *Twisted Graded Algebras and Equivalences of Graded Categories*; [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*; [McConnell & Robson 2001](https://doi.org/10.1090/gsm/030), *Noncommutative Noetherian Rings*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


### Zhang Twists of Graded Algebras and Equivalence of Graded Module Categories

`PaperLib.AlgebraicGeometry.Noncommutative.ZhangTwist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Noncommutative/ZhangTwist.lean) · 78 public theorems · 27 definitions · 1,150 lines

J. J. Zhang's theory of twisted graded algebras, inverse and automorphism twisting systems, domain permanence, equivalence of graded module categories, and quantum projective coordinate algebras.

**Main declarations**

- `GradedAlgebra.IsZhangTwist`, `GradedAlgebra.IsInvertibleZhangTwist`, `GradedAlgebra.ZhangTwist`, `GradedAlgebra.toZhangTwist`, `GradedAlgebra.ofZhangTwist`, `GradedAlgebra.zhangTwistPiece`, `GradedAlgebra.zhangTwistPieceLinearEquiv`: Zhang twisting systems, `A^τ`, and piece equivalences.
- `GradedAlgebra.isZhangTwist_iterate`, `GradedAlgebra.isInvertibleZhangTwist_zpow`, `GradedAlgebra.zhangTwistInv`, `GradedAlgebra.zhangTwistSymmAlgEquiv`, `GradedAlgebra.noZeroDivisors_zhangTwist`, `GradedAlgebra.isDomain_zhangTwist`: automorphism and inverse twisting systems `(A^τ)^{τ⁻¹} ≃ₐ[R] A` and domain permanence.
- `TauCeti.GradedModuleCat.zhangTwistGradedModuleObj`, `TauCeti.GradedModuleCat.zhangTwistGradedModuleFunctor`, `TauCeti.GradedModuleCat.zhangTwistGradedModuleEquiv`: Zhang's `k`-linear equivalence of graded module categories; `GradedAlgebra.mvPolynomialScaleAlgEquiv`, `GradedAlgebra.QuantumProjCoord`: quantum projective coordinate algebras.

**Sources**: [Zhang 1996](https://doi.org/10.1112/plms/s3-72.2.281), *Twisted Graded Algebras and Equivalences of Graded Categories*; [Artin & Zhang 1994](https://doi.org/10.1006/aima.1994.1087), *Noncommutative Projective Schemes*; [Levasseur 1992](https://doi.org/10.1017/s0017089500008843), *Some properties of non-commutative regular graded rings*; [Stafford & Van den Bergh 2001](https://doi.org/10.1090/s0273-0979-01-00894-1), *Noncommutative curves and noncommutative surfaces*; [Polishchuk & Positselski 2005](https://doi.org/10.1090/ulect/037), *Quadratic Algebras*; [Năstăsescu & Van Oystaeyen 1982](https://doi.org/10.1016/s0924-6509(08)x7017-5), *Graded Ring Theory*; [Goodearl & Warfield 2004](https://doi.org/10.1017/cbo9780511841699), *An Introduction to Noncommutative Noetherian Rings*


