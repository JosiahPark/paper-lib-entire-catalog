# PaperLib Catalog

A catalog and list of the results in [PaperLib](https://github.com/google-deepmind/formal-papers), the
shared Lean 4 library behind Google DeepMind's formal-papers project, across all of its mathematical
fields.

This is an unofficial index. It describes the upstream repository as of commit
[`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886)
(5 December 2026) and contains no Lean source itself.

**Jump to:** [Fields and results](#fields-and-results) ·
[Analysis of the contents](ANALYSIS.md) ·
[Full list](RESULTS.md) ·
[Megatheorems](MEGATHEOREMS.md) ·
[Instructions](INSTRUCTIONS.md) ·
[What is here](#what-is-here) ·
[Data files](#data-files) ·
[License](#license)

<!-- stats:start -->
| | |
|---|---:|
| Fields | 30 |
| Lean modules | 84,004 |
| Areas (top-level directories and files) | 2,438 |
| Public theorems and lemmas | 3,019,580 |
| of which named in their docstring | 261,726 |
| Theorems and lemmas including private ones | 3,862,585 |
| Definitions, structures and classes | 655,506 |
| Lines of Lean | 79,966,008 |
| Distinct books and papers cited in the annotations | 47,941 |
| Megatheorems (stated, not proved) | 567 |
| Results tagged as depending on a megatheorem | 3,821 |
<!-- stats:end -->

> [!WARNING]
> PaperLib was written autonomously by AI systems and its maintainers say they expect mistakes. Lean
> checks each proof, but nobody has checked that each statement says what its name claims.
> [Read this before relying on a result](#read-this-before-relying-on-a-result).

## Fields and results

One row per field of PaperLib. The field name links to that field's own page, which has a table of
results with one row per area and up to five named theorems in each.

The last column shows three named theorems from the field, each linked to its Lean statement. They
are the highest-scoring picks of an automatic selection that ranks the names PaperLib's own
docstrings give to theorems ([`scripts/headline.py`](scripts/headline.py)). They are a sample, not a
ranking by importance, and whether a Lean statement matches the classical theorem of that name has
not been checked. Each is an ordinary theorem in the source, neither a megatheorem nor tagged as
depending on one; this catalog did not compile the library, so that rests on upstream's tagging.

<!-- fields-table:start -->
| Field | Areas | Modules | Public theorems | Megatheorems | A few named results |
|---|---:|---:|---:|---:|---|
| [**Algebra**](fields/Algebra/README.md) | 103 | 3,339 | 170,325 | 14 | [Lam–Leroy Skew Factor Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/OreExtension/Division.lean#L571)<br>[Radon–Hurwitz existence theorem for symmetric Clifford systems](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/HsiangAlgebra/CliffordSystem.lean#L1340)<br>[Borcea–Brändén Theorem on Linear Real-Stability Preservers](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/MvPolynomial/RealStability/WeylStability.lean#L745) |
| [**Algebraic Geometry**](fields/AlgebraicGeometry/README.md) | 144 | 3,149 | 99,653 | 35 | [Abhyankar–Moh–Suzuki Epimorphism Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/AffineSurfaceFibration/AbhyankarMohSuzuki.lean#L325)<br>[Kodaira–Akizuki–Nakano Vanishing Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Cohomology/KodairaAkizukiNakano.lean#L651)<br>[Cafure–Matera Explicit Affine Hypersurface Point-Count Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/LangWeilHypersurface/CafureMatera.lean#L400) |
| [**Algebraic Topology**](fields/AlgebraicTopology/README.md) | 51 | 1,242 | 48,847 | 9 | [Bestvina–Mess Boundary Cohomology Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/Cohomology/BestvinaMess.lean#L244)<br>[Alexander–Newman Edge-Move Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/AlexanderNewman.lean#L791)<br>[Bagchi–Datta combinatorial sphere recognition theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/SimplicialComplex/BagchiDatta.lean#L784) |
| [**Analysis**](fields/Analysis/README.md) | 317 | 18,940 | 575,642 | 108 | [DiPerna–Lions Renormalization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonlinearKineticDecoupling/TransportRenormalization.lean#L722)<br>[Bourgain–Demeter ℓ² paraboloid decoupling theorem on Schwartz space](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/NonlinearKineticDecoupling/PeriodicStrichartz.lean#L1030)<br>[Chen–Chen Tauber–Wiener Operator Universal Approximation Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Analysis/Approximation/OperatorApproximation/BranchTrunk.lean#L759) |
| [**Category Theory**](fields/CategoryTheory/README.md) | 50 | 1,218 | 52,756 | 2 | [Tambara–Yamagami Pentagon Coherence Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Monoidal/TambaraYamagami.lean#L1238)<br>[Bénabou–Roubaud Effective Descent Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/RegularCategory/EffectiveEpi/Descent.lean#L619)<br>[Gabriel–Ulmer Duality Headline Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/GabrielUlmerOrthogonal/GabrielUlmerDuality.lean#L1267) |
| [**Combinatorics**](fields/Combinatorics/README.md) | 192 | 8,534 | 329,366 | 45 | [Erdős–Ko–Rado Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SetFamily/ErdosKoRado.lean#L513)<br>[Erdős–Gallai path theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ExtremalGraphTheory/BondySimonovits.lean#L113)<br>[Szemerédi–Trotter Point–Line Incidence Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PlanarIncidence/SzemerediTrotter.lean#L810) |
| [**Computability**](fields/Computability/README.md) | 39 | 1,519 | 57,420 | 9 | [Hindley–Rosen Commutation Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/TermRewriting/ConfluenceCriticalPairs/NewmanKnuthBendixRpo.lean#L247)<br>[Cook–Levin Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/Complexity/CookLevin/Reduction.lean#L143)<br>[Universal Martin-Löf Test Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Computability/AlgorithmicRandomness/UniversalTest.lean#L580) |
| [**Condensed**](fields/Condensed/README.md) | 10 | 45 | 2,135 |  | [Grothendieck–Pietsch nuclearity theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Nuclear/TraceClassNuclearFrechet/KotheNuclearFrechet.lean#L1092)<br>[Nöbeling–Specker duality theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Solid/SolidNullSequenceTensor/SolidIntMeasures.lean#L869)<br>[Filtered Cutoff Colimit & Pyknotic Stabilization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Condensed/Pyknotic/CutoffCardinalSiteChange/CutoffKanComparison.lean#L1329) |
| [**Data**](fields/Data/README.md) | 30 | 201 | 12,459 |  | [Crittenden–Vanden Eynden Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Int/ArithmeticProgressionCover.lean#L219)<br>[Glaisher's theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Nat/Popcount.lean#L385)<br>[Fox's Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Prod/StoreComonadLens.lean#L693) |
| [**Dynamics**](fields/Dynamics/README.md) | 89 | 2,772 | 97,537 | 26 | [Hutchinson–Barnsley Compact Attractor Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/IteratedFunctionSystem/HutchinsonMoranOSC/ContractionOperator.lean#L188)<br>[Green–Tao theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/NilfactorGowers/GreenTao.lean#L364)<br>[Masur–Veech Geodesic Strong Mixing Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/HomogeneousTeichmullerRigidity/MasurVeechProof.lean#L455) |
| [**Field Theory**](fields/FieldTheory/README.md) | 27 | 421 | 13,574 | 1 | [Ax–Grothendieck theorem for affine space](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/IsAlgClosed/AxGrothendieck.lean#L724)<br>[Blessenohl–Johnsen Completely Normal Basis Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/Finite/CompletelyNormalBasis.lean#L60)<br>[Hasse–Witt / Cartier rank theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/FunctionField/PRank.lean#L693) |
| [**Geometry**](fields/Geometry/README.md) | 104 | 5,075 | 174,310 | 75 | [Aubin–Yau Positive-Coefficient Complex Monge–Ampère Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexGeometricAnalysis/MongeAmpere.lean#L327)<br>[Bando–Mabuchi Uniqueness Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/ComplexGeometricAnalysis/BandoMabuchi.lean#L240)<br>[Cartan–Hadamard bijectivity theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Riemannian/HadamardManifold.lean#L857) |
| [**Group Theory**](fields/GroupTheory/README.md) | 97 | 2,278 | 90,802 | 51 | [Burger–Mozes Local-to-Global Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/AsymptoticRigidity/TreeRigidity.lean#L917)<br>[Elek–Szabó extension theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/Sofic/Permanence.lean#L677)<br>[Kaloujnine–Krasner Universal Extension Embedding Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/GroupTheory/WreathProduct/KaloujnineKrasnerLamplighter/KaloujnineKrasnerGrowth.lean#L170) |
| [**Information Theory**](fields/InformationTheory/README.md) | 34 | 1,787 | 63,051 | 1 | [Kasami–Lin–Peterson theorem (1968)](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Coding/ReedMullerDistance.lean#L803)<br>[Delsarte's duality theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Coding/RankMetricCode/Basic.lean#L985)<br>[Graham–Sloane existence theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/Coding/GrahamSloane.lean#L239) |
| [**Knot Theory**](fields/KnotTheory/README.md) | 36 | 406 | 16,094 | 9 | [Bar-Natan's Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Vassiliev/BarNatanChordSTUJacobi/JacobiDiagram.lean#L1104)<br>[Toyoda–Bruck Equivalence Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Quandle/LatinMedialInnDisplace/LatinMedialQuandle.lean#L1006)<br>[Gordon's Ribbon Concordance Surjectivity Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/KnotTheory/Slice/GordonRibbon.lean#L91) |
| [**Linear Algebra**](fields/LinearAlgebra/README.md) | 74 | 1,902 | 82,085 | 1 | [Storme–Sziklai Rédei-Type Line-Multiplicity Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/LinearSet/StormeSziklai.lean#L234)<br>[Berger–Wang spectral theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Matrix/JointSpectralContinuity.lean#L694)<br>[Sylvester–Franke theorem for compound matrices](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Determinant/Compound.lean#L308) |
| [**Logic**](fields/Logic/README.md) | 31 | 630 | 42,648 | 1 | [Goldblatt–Thomason Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Modal/KripkeGoldblattThomason.lean#L336)<br>[Kirby–Paris Hydra termination theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Arithmetic/FastGrowingWainerKetSolov/WainerHydraHierarchy.lean#L1218)<br>[Kruskal–Buchholz Termination Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/ProofTheory/LexicographicPathOrder/Basic.lean#L550) |
| [**Low-Dimensional Topology**](fields/LowDimTopology/README.md) | 21 | 162 | 7,844 | 12 | [Perron–Frobenius stretch factor theorem for smooth recurrent train tracks](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/MappingClassGroup/NielsenThurstonPerronFrob/PseudoAnosovDilatation.lean#L556)<br>[Brieskorn–Hirzebruch Dedekind sum formula](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Plumbing/HirzebruchJungDuality.lean#L500)<br>[Keen–Halpern–Buser Hyperbolic Collar Lemma](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LowDimTopology/Surface/HyperbolicCollarMcShane/CollarPantsIdentity.lean#L545) |
| [**Measure Theory**](fields/MeasureTheory/README.md) | 19 | 1,173 | 39,500 | 7 | [Daniell–Stone representation theorem on integration lattices](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Integral/DaniellStone.lean#L898)<br>[Chewi–Pooladian Entropic Contraction Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/OptimalTransport/EntropicContraction.lean#L567)<br>[Lorentz–Luxemburg Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Function/BanachFunctionSpace/FatouKoethe.lean#L1332) |
| [**Model Theory**](fields/ModelTheory/README.md) | 41 | 670 | 28,410 | 2 | [Büchi–Bruyère theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Buchi/Definability.lean#L1145)<br>[Feferman–Vaught Theorem for direct powers](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Semantics/TarskiUnionpreservation/KeislerSandwichVaught.lean#L1057)<br>[Keisler–Shelah Ultrapower Isomorphism Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/ModelTheory/Saturation/KeislerShelah.lean#L1035) |
| [**Number Theory**](fields/NumberTheory/README.md) | 184 | 6,520 | 204,283 | 75 | [Pila–Wilkie (2006) Rational Point Counting Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Transcendental/PilaWilkie/ReparameterizationCore.lean#L238)<br>[Brauer–Siegel theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ClassFieldHecke/BrauerSiegel.lean#L526)<br>[Near-Steinberg shifting theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularForms/GhostShiftingToolbox.lean#L746) |
| [**Numerical Analysis**](fields/NumericalAnalysis/README.md) | 49 | 2,218 | 102,497 | 2 | [Bauer–Fike eigenvalue perturbation theorem in every induced ℓᵖ norm](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/LinearAlgebra/EigenPerturbation/BauerFikeBrauerOstrowski.lean#L215)<br>[Fox–Parker aliasing theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/Approximation/ChebyshevAliasing/FoxParker.lean#L403)<br>[Babuška–Aziz Petrov–Galerkin Quasi-Optimality Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FiniteElement/SaddlePoint/PetrovGalerkin.lean#L169) |
| [**Optimization**](fields/Optimization/README.md) | 109 | 3,446 | 136,768 | 4 | [Dennis–Moré theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/BFGSConvergence.lean#L530)<br>[Ghouila–Houri theorem in row-bipartition form](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/IntegerProgramming/EquitableBicoloring.lean#L717)<br>[Taylor–Hendrickx–Glineur interpolation theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Convex/ConvexInterpolation/Interpolation.lean#L481) |
| [**Order**](fields/Order/README.md) | 54 | 858 | 50,135 | 4 | [Hofmann–Mislove Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Domain/HofmannMislove.lean#L1010)<br>[Emerson–Jutla Parity-Game Evaluation Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/FixedPoint/BekicMuCalculus.lean#L1229)<br>[Doignon–Ducamp–Falmagne Biorder Representation Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/Interval/BiorderRepresentation.lean#L285) |
| [**Probability**](fields/Probability/README.md) | 155 | 7,806 | 214,167 | 42 | [Sanov's large deviation theorem on Polish Borel spaces](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/LargeDeviations/SanovPolish.lean#L695)<br>[Neyman–Pearson Existence Theorem at Every Significance Level](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Decision/NeymanPearson.lean#L667)<br>[Kolmogorov–Chentsov Hölder Modification Theorem on Compact Intervals](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticProcess/KolmogorovContinuity/Modification.lean#L101) |
| [**Representation Theory**](fields/RepresentationTheory/README.md) | 92 | 1,571 | 60,581 | 6 | [Hodge–Riemann Continuity Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/GeometricKazhdanLusztig/SoergelHodge/Lefschetz.lean#L1136)<br>[Crawley-Boevey (1993) / Ringel (1994) Left Mutation Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Quiver/ExceptionalSequence/Mutation.lean#L287)<br>[Heckenberger–Schneider Weyl groupoid simplicity theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/NicholsAlgebraClassification/HeckenbergerTable.lean#L879) |
| [**Ring Theory**](fields/RingTheory/README.md) | 135 | 2,262 | 89,988 | 6 | [Chevalley–Shephard–Todd theorem in characteristic zero](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/Invariant/ReflectionInvariants.lean#L612)<br>[Eagon–Northcott perfection theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/CohenMacaulay/EagonNorthcott/Theorem.lean#L785)<br>[Drazin's double-commutant theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/GeneralizedInverse/Drazin.lean#L194) |
| [**Set Theory**](fields/SetTheory/README.md) | 22 | 591 | 25,052 | 2 | [Arsenin–Kunugui Uniformization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Descriptive/ArseninKunugui/Pillar.lean#L47)<br>[Bartoszyński–Hrušák Theorem for the Asymptotic Density-Zero Ideal](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cardinal/BartoszynskiAdditivity.lean#L348)<br>[Miller–Truss Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/Cofinality/BartoszynskiSlalomCichon.lean#L1176) |
| [**Statistics**](fields/Statistics/README.md) | 48 | 1,227 | 44,315 |  | [Lehmann–Scheffé UMVUE theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/GaussianCompleteness.lean#L913)<br>[Neyman–Fisher Factorization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Sufficiency/LehmannScheffe.lean#L502)<br>[Pokorný–Laketa–Nagy (2022) Minimization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Depth/HalfspaceDepth/FlagHalfspace.lean#L1204) |
| [**Topology**](fields/Topology/README.md) | 81 | 2,042 | 87,336 | 18 | [Dehn–Lickorish Finite Dehn Twist Generation Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/TwistGeneration.lean#L96)<br>[Dixmier–Malliavin Smooth Factorization Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/LocallyCompactGroupLie/DixmierMalliavin.lean#L864)<br>[Hatcher–Thurston Pants Complex Connectivity Theorem](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/SurfaceMappingClass/PantsComplex.lean#L166) |
<!-- fields-table:end -->

`PaperLib/Meta`, 13 files of Lean tooling (the megatheorem command, attributes and linters), is left out.

## What is here

| Path | Contents |
|---|---|
| [`ANALYSIS.md`](ANALYSIS.md) | A statistical analysis of the library: size by field, public and private theorems, reliance on unproved results, the cited literature, named theorems, dependencies and caveats. |
| [`INSTRUCTIONS.md`](INSTRUCTIONS.md) | How to find a result, judge how far to trust it, use it in Lean, query the data, publish the search pages and rebuild. |
| [`RESULTS.md`](RESULTS.md) | Index of the list of results, by field. |
| `fields/<Field>/README.md` | The field's table of results: one row per area, with named theorems. |
| `fields/<Field>/RESULTS.md`, `fields/<Field>/results/` | The field's list of results. Every module appears once, with its description, main declarations, literature notes and sources. |
| [`MEGATHEOREMS.md`](MEGATHEOREMS.md) | Every literature result that PaperLib takes as an axiom, by field. |
| `fields/<Field>/data/` | The field's data as CSV and gzipped JSON Lines. |
| [`data/`](data) | Totals per field, and the cited works across all fields. |
| [`docs/`](docs) | Search pages: a landing page and one searchable catalog per field. |
| [`scripts/`](scripts) | The scripts that produced everything above. `scripts/update.sh` reruns them against a newer PaperLib and `scripts/check.py` verifies the result. |

## Read this before relying on a result

PaperLib's formalizations, documentation and annotations were generated autonomously by AI systems,
and the upstream README says its maintainers expect mistakes. Three consequences for anyone using
this catalog:

- **Proved does not mean faithful.** Lean checks each proof, but a definition or theorem statement
  can still differ from the mathematics it is named after. The titles, descriptions and literature
  notes reproduced here are the library's own claims about itself.
- **Megatheorems are not proved.** They are literature results backed by a private Lean axiom. A
  mis-stated megatheorem would not be caught by Lean, and anything tagged `megatheorem_corollary`
  inherits that risk. Entries that involve one are flagged.
- **Caveats are recorded upstream.** Where the annotation files note that a Lean definition departs
  from the textbook one (for example a function totalized to return 0 outside its domain), the
  module is flagged and the notes are in the field's `data/modules.jsonl.gz` and on its search page.

Check the statement in the Lean source before citing or building on anything listed here.

## Browsing

**The list.** Start at [`RESULTS.md`](RESULTS.md) or at a field in the table above. Each module
entry looks like this:

> ### Riesz–Thorin Complex Interpolation for Bochner Sequence Spaces
> `PaperLib.Analysis.Interpolation.BochnerRieszThorin` · source · 40 public theorems · 17 definitions · 1,476 lines
>
> Complex Riesz–Thorin interpolation for unweighted and weighted Bochner sequence spaces over ℂ …
>
> **Main declarations** — the declaration groups named in the module's header comment
>
> **Literature-linked results** — what the annotation files say each group of theorems formalizes
>
> **Sources** — the cited books and papers, with DOI links

**The search pages.** `docs/` is a static site with one searchable catalog per field. Serve it
locally:

```bash
# from a clone of this repository
python3 -m http.server --directory docs 8000
# then open http://localhost:8000
```

It can also be served by GitHub Pages from the `docs/` folder of the `main` branch. Within a field,
search covers titles, descriptions, declaration names, literature notes and cited authors, and
ignores case, accents and dash style, so `hormander` finds Hörmander and `riesz-thorin` finds
Riesz–Thorin. Each field is searched on its own page; there is no search across fields.

## Data files

Each field has the same set of files in `fields/<Field>/data/`:

| File | One row is | Contents |
|---|---|---|
| `areas.csv` | an area | Module, theorem and definition counts. |
| `modules.csv` | a module | Name, title, counts, flags, source link. |
| `modules.jsonl.gz` | a module, in full | Description, main sections, counts, megatheorems, caveats, cited works, PaperLib imports. |
| `results.jsonl.gz` | a literature-linked group of declarations | Kind (theorem, definition, conjecture), match relation, note, every declaration name, cited works. |
| `named_results.csv.gz` | a public theorem with a name in its docstring | Declaration, title, source line and link; megatheorems are flagged. |
| `works.csv` | a cited book or paper | DOI link and the number of modules citing it. |
| `megatheorems.csv` | a megatheorem | Declaration, title, module and sources. |
| `stats.json`, `picks.json` | | The field's headline counts, and its three results shown in the table above. |

The top-level [`data/`](data) folder has `fields.csv` (the counts per field), `stats.json` (the
totals shown at the top of this page) and `works.csv` (every cited work with the number of modules
and fields citing it). A work's `id` is its DOI where it has one.

## Using a result in Lean

Each entry gives the module name, so the import line is, for example,
`import PaperLib.Analysis.Interpolation.BochnerRieszThorin`. Upstream's own template for downstream projects
(`scripts/new_work.py`) pins PaperLib like this:

```toml
[[require]]
name = "PaperLib"
git = "https://github.com/google-deepmind/formal-papers"
rev = "91adefe6461210c45db016e24d90cbff62062886"
```

That stanza is quoted from upstream and has not been built as part of this project. See the
upstream README for toolchain, cache and build instructions.

## How it was built

Nothing was compiled. The scripts read the repository as text, one field at a time:

1. `scripts/extract.py` reads each `.lean` file of a field and its annotation sidecar in
   `annotations/PaperLib/`. From the Lean file it takes the header docstring (title, description,
   "Main declarations" sections), counts declarations by keyword after removing comments, and
   records `megatheorem` commands and `@[megatheorem_corollary]` tags. It tracks `public section`
   scopes to decide which declarations each module exports, and records every declaration whose
   docstring opens with a bold title, with its line number. From the sidecar it takes the cited
   works, the per-record notes and the caveats.
2. `scripts/build.py` turns those records into the field's Markdown lists, data exports, table of
   results and search-page data. It calls `scripts/headline.py` to choose the named results.
3. `scripts/assemble.py` embeds the page metadata into `scripts/index.template.html`.
4. `scripts/aggregate.py` writes the files that span all fields, including the two generated blocks
   at the top of this README, and `scripts/analyze.py` writes [`ANALYSIS.md`](ANALYSIS.md).

`scripts/update.sh` runs all of them and puts the output in place:

```bash
git clone --depth 1 https://github.com/google-deepmind/formal-papers /tmp/formal-papers
scripts/update.sh /tmp/formal-papers
```

Run against the commit above, it reproduces the committed files exactly. See
[`INSTRUCTIONS.md`](INSTRUCTIONS.md) for what to update by hand afterwards.

Because the counts come from a text scan, they can differ slightly from what Lean itself would
report. Three points on how they are defined and checked:

- **Public means exported.** Every PaperLib file uses Lean's module system, where a declaration is
  private to its file unless it is marked `public`, or sits inside a `public section` and is not
  marked `private`. The scripts follow those scopes.
- **Cited works are merged cautiously.** Within a field, a citation without a DOI is folded into a
  DOI-bearing one only when title, first author and year all agree and the match is unique.
  Different editions of a book remain separate entries.
- **What was verified.** `scripts/check.py` recounts the data of every field, confirms the numbers
  quoted here and in `INSTRUCTIONS.md`, and checks every link in every table of results against
  the source: the linked line is the declaration, its docstring carries the title shown, the module
  exports it, and it is not tagged as depending on a megatheorem.

Known gaps: where a module has no header docstring its title is derived from the file name, and
where it has no "Main declarations" section the list shows up to 40 public declaration names read
from the source instead; [`ANALYSIS.md`](ANALYSIS.md) says how often each happens. The display names
of fields and areas are PaperLib's directory names with spaces added, apart from a few in Analysis
that are spelled out by hand (for example `CStarAlgebra` as "C*-Algebra").

## License

- **Scripts and original documentation:** [MIT](LICENSE).
- **Catalog content derived from PaperLib** (the lists, the data files, the tables of results and the
  search pages' data): [Apache 2.0](LICENSE-APACHE), copyright 2026 Google LLC and the PaperLib
  contributors. [`NOTICE`](NOTICE) says what was derived and how.

Not affiliated with or endorsed by Google or Google DeepMind.
