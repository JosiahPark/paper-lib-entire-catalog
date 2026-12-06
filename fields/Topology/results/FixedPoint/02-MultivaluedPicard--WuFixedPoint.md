# Fixed Point — MultivaluedPicard – WuFixedPoint

Area `PaperLib.Topology.FixedPoint` of DeepMind's PaperLib: 97 modules, 5,221 public theorems, 643 definitions. This file is part 2 of 2 (35 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MultivaluedPicard` | 64 | Strict Fixed Points, Admissible Perturbations, and Multivalued Ćirić–Picard Operators |
| `MultivaluedWardowski` | 130 | Multivalued Wardowski Contractions, Generalized Ćirić–Acar Gauges, and Integral-Type Extensions |
| `MultivaluedWellPosed` | 76 | Strict Multivalued Fixed Points, Weakly Picard Operators, and Endpoint Well-Posedness |
| `Nadler` | 120 | Closed-Bounded Hyperspaces, Multivalued Contractions, and Nadler's Fixed-Point Theorem |
| `OrbitLipschitz` | 102 | Orbit Lipschitzian Semigroup Actions and Left-Ideal Preorders |
| `OrbitalCompleteness` | 68 | Orbital Completeness and Ćirić Quasi-Contractions |
| `OrderedPicard` | 43 | Picard Operators and Ordered Comparison Principles |
| `Ostrowski` | 70 | Completeness of the Closed-Bounded Hyperspace and Ostrowski Contraction Stability |
| `PerimetricNonexpansive` | 62 | Edelstein Triangle-Perimeter Contractions and Perimetric Nonexpansive Mappings |
| `PhiContraction` | 60 | Metric $(\phi, F)$-Contractions, Piri–Kumam Functions, and Wardowski's Theorem |
| `PicardOperator` | 40 | Picard and Weakly Picard Operators |
| `PolynomialContraction` | 112 | Polynomial, Path-Averaged, and Path-Averaged Polynomial Contractions |
| `PresicContraction` | 58 | Prešić's Fixed-Point Theorem, Invariant Subsets, and Two-Step Witnesses |
| `PresicSequence` | 61 | Prešić Multi-Step Sequences, Telescoping Bridges, and Characteristic Roots |
| `ProbabilityMeasure` | 10 | Kakutani–Fan–Glicksberg and Tychonoff Theorems on Probability Measures |
| `PropertyEA` | 79 | Jungck Noncompatibility, Property (E.A), and Alber–Guerre-Delabrière Weak Contractions |
| `PropertyP` | 35 | Property (P) for Sequences and Directed Nets |
| `Rakotch` | 105 | Rakotch Contractions, Monotone Gauge Envelopes, and Separating Witnesses |
| `ReflexiveKakutani` | 26 | Reflexive Product Spaces, Weak Angelicity, and the Kakutani–Ky Fan Fixed-Point Theorem |
| `RootSelector` | 41 | Closed-Ball Fixed-Point Selectors and Shifted Root Localization |
| `Rus` | 31 | Rus's Two-Metric Fixed-Point Theorem |
| `SeqWeakCompatible` | 61 | Common Fixed Points, Antony Sequential Weak Compatibility, and Compatibility Hierarchy |
| `SimulationFunction` | 60 | Coincidence Points, Non-Cauchy Subsequences, and Simulation Functions |
| `SinghContraction` | 51 | Singh Iterated Kannan Contractions |
| `StdSimplexKKM` | 68 | Coordinate Simplex Faces, KKM Covers, and Gale's Colorful KKM on `StdSimplex` |
| `Suzuki` | 51 | Suzuki's Generalized Banach Contraction Principle |
| `TContraction` | 92 | Sequential Convergence, $T$-Contractions, and $T$-Contractive Mappings |
| `ThetaPhiContraction` | 136 | $\Theta$-$\Phi$ Auxiliary Functions and Zheng–Cai–Wang Fixed-Point Theorems |
| `TransferFixedPoint` | 5 | Transfer Open-Valued Fixed-Point Theorems and Product Correspondence Fixed Points |
| `TrianglePerimeter` | 88 | Metric Triangle Perimeters and Petrov's Triangle-Perimeter Contractions |
| `TychonoffBox` | 17 | Tychonoff–Brouwer Fixed Point Theorem for Coordinate Boxes |
| `Wardowski` | 84 | Wardowski Functions and Wardowski's Fixed-Point Theorem |
| `WeakContraction` | 84 | Jungck Weakly Compatible Pairs, Rhoades Weak Contractions, and Beg–Abbas Common Fixed Points |
| `WeakPProperty` | 26 | Sankar Raj's $P$-Property, Weak $P$-Property, and Proximal Limit Extraction |
| `WuFixedPoint` | 18 | Michael's Compact-Metrizable Selection, Wu's Fixed-Point Theorem, and Reich's Conjecture |

### Strict Fixed Points, Admissible Perturbations, and Multivalued Ćirić–Picard Operators

`PaperLib.Topology.FixedPoint.MultivaluedPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/MultivaluedPicard.lean) · 64 public theorems · 9 definitions · 1,146 lines

This module develops reusable theory for set-valued iterates (`Function.setValuedIter`), Rus–Berinde admissible operator perturbations (`Function.IsAdmissiblePerturbMap`, `Function.admissiblePerturb`) together with Takahashi convex perturbations and fixed-point / strict fixed-point (`Function.IsStrictMultivaluedFixedPt`, `Function.strictMultivaluedFixedPoints`) invariance, extended Hausdorff singleton/union estimates, general Cauchy–Toeplitz convolution decay, multivalued Picard and strong retraction-displacement (`Ψ`-MP) operators, quasi-contractions, and Ćirić-type multivalued fixed-point and retraction-displacement principles.

**Main declarations**

- `Function.setValuedIter`, `Function.IsStrictMultivaluedFixedPt.setValuedIter_eq_singleton`: set-valued Picard iterates and strict fixed-point iterate invariance.
- `Function.IsAdmissiblePerturbMap`, `Function.admissiblePerturb`, `Function.IsAdmissiblePerturbMap.multivaluedFixedPoints_eq`, `Function.IsAdmissiblePerturbMap.strictMultivaluedFixedPoints_eq`, `Metric.TakahashiConvexStructure.isAdmissiblePerturbMap`, `Convex.isAdmissiblePerturbMap_affine`: admissible perturbations and fixed-point invariance.
- `Metric.hausdorffEDist_singleton_right_eq_iSup`, `Metric.hausdorffEDist_singleton_right_le_iff`, `Metric.edist_le_of_infEDist_add_hausdorffEDist_singleton`, `Metric.hausdorffEDist_iUnion_singleton_right_mono`, `Metric.hausdorffEDist_iUnion_singleton_right_le`, `Metric.tendsto_sum_range_mul_zero_of_summable`: extended Hausdorff singleton/union estimates and Cauchy–Toeplitz convolution decay.
- `Metric.IsMultivaluedPicard`, `Metric.IsPsiMultivaluedPicard`, `Metric.IsMultivaluedQuasiContraction`, `Metric.IsWeakMultivaluedQuasiContraction`, `Metric.IsMultivaluedCiricWith`: Picard, strong retraction-displacement, quasi-contraction, and multivalued Ćirić contraction predicates.
- `Metric.IsMultivaluedCiricWith.hausdorffEDist_singleton_le`, `Metric.IsMultivaluedCiricWith.strictMultivaluedFixedPoints_eq_singleton`, `Metric.IsMultivaluedCiricWith.tendsto_setValuedIter`, `Metric.IsMultivaluedCiricWith.retraction_displacement`, `Metric.IsMultivaluedCiricWith.isPsiMultivaluedPicard`: Ćirić fixed-point, iteration, and retraction-displacement theorems, plus positive and negative witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves fixed-point/endpoint invariance under admissible perturbations and uniqueness of strict endpoints for multivalued Ćirić operators. (4 declarations; Rus, Petruşel & Sîntămărian 2002; Ćirić 1974; Berinde 2007)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Takahashi 2000](https://openalex.org/W584768994), *Nonlinear Functional Analysis: Fixed Point Theory and Its Applications*; [Rus, Petruşel & Sîntămărian 2002](https://doi.org/10.1016/s0362-546x(02)00288-2), *Data dependence of the fixed point set of some multivalued weakly Picard operators*; [Ćirić 1974](https://doi.org/10.1090/s0002-9939-1974-0356011-2), *A generalization of Banach’s contraction principle*; [Rus 2001](https://openalex.org/W2740440386), *Weakly Picard operators and applications*


### Multivalued Wardowski Contractions, Generalized Ćirić–Acar Gauges, and Integral-Type Extensions

`PaperLib.Topology.FixedPoint.MultivaluedWardowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/MultivaluedWardowski.lean) · 130 public theorems · 8 definitions · 1,145 lines

This module develops multivalued Wardowski contraction classes on pseudometric and metric spaces: Altun multivalued $F$-contractions on $CB(X)$ together with single-valued and logarithmic Nadler bridges; the Ćirić–Acar generalized multivalued gauge $M_T(x, y)$ and generalized multivalued $F$-contractions; positive Lebesgue-integrable kernels `IsPositiveIntegralKernel` and Sekman generalized multivalued integral-type $F$-contractions on $K(X)$ specializing at $\varphi = 1$ to compact-valued Altun contractions; and `[Nontrivial]` positive, negative, and separating witnesses on $\mathbb{R}$.

**Main declarations**

- `Metric.IsMultivaluedFContractionWith`, `Metric.IsMultivaluedFContraction`, `IsFContractionWith.isMultivaluedFContractionWith_singleton`, `Metric.IsMultivaluedContractionWith.isMultivaluedFContractionWith_log`: Altun multivalued $F$-contractions on pseudometric and metric spaces, single-valued bridges, and logarithmic Nadler bridges.
- `Metric.multivaluedCiricMax`, `Metric.IsGenMultivaluedFContractionWith`, `Metric.IsGenMultivaluedFContraction`, `Metric.IsMultivaluedFContractionWith.isGenMultivaluedFContractionWith`: Ćirić–Acar generalized quantity $M_T(x, y)$, generalized multivalued $F$-contractions, and hierarchy bridges from Altun contractions.
- `IsPositiveIntegralKernel`, `Metric.IsGenMultivaluedIntegralFContractionWith`, `Metric.IsGenMultivaluedIntegralFContraction`, `Metric.isGenMultivaluedIntegralFContractionWith_const_one_iff`: positive integral kernels on $[0, \infty)$, Sekman generalized multivalued integral-type $F$-contractions, and specialization at $\varphi \equiv 1$.
- `Metric.isMultivaluedFContractionWith_Icc_half`, `Metric.isGenMultivaluedFContractionWith_step_real`, `Metric.not_isGenMultivaluedIntegralFContraction_singleton_real`: `[Nontrivial]` positive, negative, and separating witnesses on $\mathbb{R}$.

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Altun, Mınak & Dağ 2015](https://openalex.org/W3194917684), *Multivalued F-contractions on complete metric spaces*; [Sgroi & Vetro 2013](https://doi.org/10.2298/fil1307259s), *Multi-valued F-contractions and the solutions of certain functional and integral equations*; [Wardowski 2012](https://doi.org/10.1186/1687-1812-2012-94), *Fixed points of a new type of contractive mappings in complete metric spaces*; [Altun, Mınak & Olgun 2016](https://doi.org/10.15388/na.2016.2.4), *Fixed points of multivalued nonlinear F-contractions on complete metric spaces*; [Altun, Durmaz, Mınak & Romaguera 2016](https://doi.org/10.2298/fil1602441a), *Multivalued almost F-contractions on complete metric spaces*; [Branciari 2002](https://doi.org/10.1155/s0161171202007524), *A fixed point theorem for mappings satisfying a general contractive condition of integral type*; [Nadler 1969](https://doi.org/10.2140/pjm.1969.30.475), *Multi-valued contraction mappings*


### Strict Multivalued Fixed Points, Weakly Picard Operators, and Endpoint Well-Posedness

`PaperLib.Topology.FixedPoint.MultivaluedWellPosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/MultivaluedWellPosed.lean) · 76 public theorems · 8 definitions · 863 lines

This module develops fixed-point sets $\mathrm{Fix}(T)$ and strict fixed-point (endpoint) sets $\mathrm{SFix}(T)$ of multivalued mappings, closed-valued and nonempty-closed-valued regularity classes ($\mathcal{CL}(X)$), singleton Pompeiu–Hausdorff boundedness and zero-distance characterizations, multivalued weakly Picard ($\mathcal{MWP}$) operators together with the Nadler-to-$\mathcal{MWP}$ bridge on complete metric spaces, endpoint well-posedness with respect to the Pompeiu–Hausdorff distance (`Metric.IsMultivaluedWellPosedOn`, `Metric.IsMultivaluedWellPosed`), real `hausdorffDist` characterizations and Petrușel–Rus endpoint well-posedness for multivalued contractions admitting a strict fixed point, and concrete `[Nontrivial]` separating and positive witnesses on $\mathbb{R}$.

**Main declarations**

- `Function.multivaluedFixedPoints`, `Function.IsStrictMultivaluedFixedPt`, `Function.strictMultivaluedFixedPoints`: multivalued fixed-point set $\mathrm{Fix}(T)$, strict fixed points (endpoints) $T(x) = \{x\}$, strict fixed-point set $\mathrm{SFix}(T)$, inclusion $\mathrm{SFix}(T) \subseteq \mathrm{Fix}(T)$, and singleton bridges to `Function.fixedPoints`.
- `Metric.IsClosedValued`, `Metric.IsNonemptyClosedValued`, `Metric.isBounded_of_hausdorffEDist_singleton_ne_top`, `IsClosed.eq_singleton_iff_hausdorffEDist_zero`, `Metric.tendsto_hausdorffEDist_zero_iff_tendsto_hausdorffDist_zero`: closed-valuedness classes and singleton Pompeiu–Hausdorff boundedness, zero-distance, and convergence equivalences.
- `Metric.IsMultivaluedWeaklyPicard`, `Metric.IsMultivaluedContractionWith.isMultivaluedWeaklyPicard`, `Metric.IsMultivaluedContraction.isMultivaluedWeaklyPicard`: multivalued weakly Picard ($\mathcal{MWP}$) operators and the Nadler-to-$\mathcal{MWP}$ theorem on complete metric spaces.
- `Metric.IsMultivaluedWellPosedOn`, `Metric.IsMultivaluedWellPosed`, `Metric.IsClosedBoundedValued.isMultivaluedWellPosedOn_iff`, `Metric.IsClosedBoundedValued.isMultivaluedWellPosed_iff`, `Metric.IsMultivaluedContractionWith.isMultivaluedWellPosed`: endpoint well-posedness with respect to the Pompeiu–Hausdorff distance, real `hausdorffDist` equivalences on $CB(X)$-valued maps, and endpoint well-posedness of contractions admitting a strict fixed point.
- `Metric.isMultivaluedWeaklyPicard_Icc_half`, `Metric.not_isMultivaluedWellPosed_Icc_half`, `Metric.isMultivaluedContractionWith_closedBall_abs_half`, `Metric.isMultivaluedWellPosed_closedBall_abs_half`: `[Nontrivial]` witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves Nadler-to-MWP orbit convergence and endpoint characterization via Hausdorff distance. (4 declarations; Rus, Petruşel & Sîntămărian 2002; Nadler 1969)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Rus, Petruşel & Sîntămărian 2002](https://doi.org/10.1016/s0362-546x(02)00288-2), *Data dependence of the fixed point set of some multivalued weakly Picard operators*; [Rus 2001](https://openalex.org/W2740440386), *Weakly Picard operators and applications*; [Dey, Fierro & Saha 2018](https://doi.org/10.1007/s11784-018-0538-1), *Well-posedness of fixed point problems*; [Nadler 1969](https://doi.org/10.2140/pjm.1969.30.475), *Multi-valued contraction mappings*


### Closed-Bounded Hyperspaces, Multivalued Contractions, and Nadler's Fixed-Point Theorem

`PaperLib.Topology.FixedPoint.Nadler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/Nadler.lean) · 120 public theorems · 12 definitions · 1,196 lines

This module develops the closed-bounded hyperspace $CB(X)$ (`Metric.ClosedBoundeds`) of a pseudometric space equipped with the Hausdorff pseudometric (and metric when $X$ is a metric space), its open-thickening infimum characterization of Hausdorff distance, join-semilattice and closedness properties, isometric embeddings from `TopologicalSpace.NonemptyCompacts` and into `TopologicalSpace.Closeds`, the classical minimax representation of the Hausdorff distance, completeness preservation (`Metric.ClosedBoundeds.instCompleteSpace`) and two-way permanence equivalences (total boundedness, compactness, and properness), Dubé's point-to-set Hausdorff inequality and approximation lemmas, closed-bounded-valued and compact-valued multivalued mappings, multivalued fixed points (`Function.IsMultivaluedFixedPt`), multivalued contractions (`Metric.IsMultivaluedContractionWith`, `Metric.IsMultivaluedContraction`), Nadler's multivalued fixed-point theorem on nonempty complete metric spaces, and concrete `[Nontrivial]` positive and negative witnesses on $\mathbb{R}$.

**Main declarations**

- `Metric.IsClosedBounded`, `Metric.ClosedBoundeds`, `Metric.ClosedBoundeds.instPseudoMetricSpace`, `Metric.ClosedBoundeds.instMetricSpace`, `Metric.ClosedBoundeds.instSemilatticeSup`, `Metric.ClosedBoundeds.instInhabited`, `Metric.ClosedBoundeds.instIsEmpty`, `Metric.ClosedBoundeds.nonempty_iff`, `Metric.ClosedBoundeds.lipschitz_sup`, `Metric.ClosedBoundeds.isClosed_range_singleton`, `Metric.ClosedBoundeds.isClosed_range_toCloseds`, `TopologicalSpace.NonemptyCompacts.isometry_toClosedBoundeds`, `TopologicalSpace.NonemptyBoundedCloseds`, `Metric.ClosedBoundeds.dist_eq_max_sSup_infDist`: the closed-bounded hyperspace $CB(X)$ (with backward-compatible alias `TopologicalSpace.NonemptyBoundedCloseds`), its Hausdorff metric/pseudometric and semilattice structures, closed range properties, canonical embeddings, and minimax distance formula.
- `Metric.isGLB_hausdorffDist_thickening`, `Metric.hausdorffDist_eq_sInf_thickening`, `Metric.ClosedBoundeds.edist_eq_iInf_thickening`, `Metric.ClosedBoundeds.isGLB_dist_thickening`, `Metric.ClosedBoundeds.dist_eq_sInf_thickening`, `Metric.hausdorffEDist_Icc_Ioo_zero_one`, `Metric.hausdorffEDist_univ_singleton_real`: open-thickening infimum characterizations of the Hausdorff distance and real-line necessity benchmarks.
- `Metric.ClosedBoundeds.instCompleteSpace`, `Metric.ClosedBoundeds.totallyBounded_subsets_of_totallyBounded`, `Metric.ClosedBoundeds.totallyBounded_univ_iff`, `Metric.ClosedBoundeds.isometryEquivNonemptyCompacts`, `Metric.ClosedBoundeds.instCompactSpace`, `Metric.ClosedBoundeds.compactSpace_iff`, `Metric.ClosedBoundeds.instProperSpace`, `Metric.ClosedBoundeds.properSpace_iff`, `Metric.ClosedBoundeds.properSpace_real`, `Metric.ClosedBoundeds.not_compactSpace_real`: completeness preservation, two-way metric permanence equivalences (total boundedness, compactness, properness), and real-line separation witnesses.
- `Metric.infDist_eq_sInf_image`, `Metric.IsClosedBounded.infDist_le_hausdorffDist_of_mem`, `Metric.ClosedBoundeds.infDist_le_dist_of_mem`, `Metric.IsClosedBounded.exists_dist_lt_of_hausdorffDist_lt`, `Metric.ClosedBoundeds.exists_dist_lt_of_dist_lt`, `Metric.IsClosedBounded.mem_iff_infDist_zero`, `Metric.ClosedBoundeds.mem_iff_infDist_zero`: point-to-set distance identity, Dubé's inequality, $\varepsilon$-approximation, and closed-set zero-distance membership.
- `Metric.IsClosedBoundedValued`, `Metric.IsCompactValued`, `Function.IsMultivaluedFixedPt`, `Metric.IsMultivaluedContractionWith`, `ContractingWith.isMultivaluedContractionWith_singleton`, `Metric.IsMultivaluedContraction`, `ContractingWith.isMultivaluedContraction_singleton`: multivalued regularity predicates, fixed points, contractions, and single-valued Banach bridges.
- `Metric.IsMultivaluedContractionWith.exists_fixedPt`, `Metric.IsMultivaluedContraction.exists_fixedPt`: Nadler's fixed-point theorem on nonempty complete metric spaces and `[Nontrivial]` witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Open-thickening characterizations of Hausdorff distance, 1-Lipschitz join, closed isometric embeddings, and two-way permanence equivalences for completeness, total boundedness, compactness, and properness on ClosedBoundeds. (14 declarations; Michael 1951; Beer 1993; Burago, Burago & Ivanov 2001)
- *theorem, exact match* — Proves Dube's Hausdorff inequalities, Nadler's (1969) multivalued contraction fixed-point theorem on complete metric spaces, and single-valued Banach bridges. (7 declarations; Nadler 1969; Goebel & Kirk 1990; Granas & Dugundji 2003)

**Sources**: [Michael 1951](https://doi.org/10.1090/s0002-9947-1951-0042109-4), *Topologies on spaces of subsets*; [Beer 1993](https://doi.org/10.1007/978-94-015-8149-3), *Topologies on Closed and Closed Convex Sets*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Nadler 1969](https://doi.org/10.2140/pjm.1969.30.475), *Multi-valued contraction mappings*


### Orbit Lipschitzian Semigroup Actions and Left-Ideal Preorders

`PaperLib.Topology.FixedPoint.OrbitLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/OrbitLipschitz.lean) · 102 public theorems · 18 definitions · 1,186 lines

This module develops semigroup action orbits, their adjoined-identity extension via `WithOne`, single-map iteration orbits as canonical `Multiplicative ℕ+` actions, orbit and strong-orbit Lipschitzian conditions on pseudometric spaces, encompassing criteria under left-ideal inclusion $S s \subseteq s S$, and left-ideal preorders with tail subsemigroups.

**Main definitions**

- `Metric.withOneAct`: explicit action of `WithOne S` extending `[SMul S X]` without global `SMul` diamonds.
- `Metric.actionOrbit`, `Metric.IsCommonFixedPt`: semigroup action orbits `{x} ∪ {s • x | s : S}` and common fixed points.
- `Metric.subsemigroupAction`, `Metric.pnatAction`: explicit subsemigroup action restriction and the canonical `Multiplicative ℕ+` action generated by iterating a self-map.
- `Metric.iterOrbit`: single-mapping iteration orbit `{x} ∪ {T^[n] x | n : ℕ+}`.
- `Metric.IsLipschitzAction`, `Metric.IsOrbitLipschitzAction`, `Metric.IsStrongOrbitLipschitzAction`, `Metric.IsUniformlyLipschitz`, `Metric.IsOrbitNonexpansive`, `Metric.IsOrbitUniformlyLipschitz`: uniform, orbit, and strong-orbit Lipschitzian predicates on pseudometric spaces.
- `Metric.semigroupPow`: positive-integer powers in an arbitrary magma or semigroup.
- `Metric.leftIdealPreorder`, `Metric.tailSubsemigroup`: left-ideal preorder `t ∈ S¹ * s` and tail subsemigroup `S¹ * t`.
- `Metric.ioiOneMul`, `Metric.ioiOneAdd`: multiplicative and additive subsemigroups `(1, ∞) ⊆ ℝ`.
- `Metric.orbitFlipMap`: discontinuous separating self-map on `[0, 1]`.

**Main results**

- `Metric.actionOrbit_eq_range_withOneAct`, `Metric.actionOrbit_smul_subset`, `Metric.isCommonFixedPt_iff_actionOrbit_eq_singleton`, `Metric.iterOrbit_eq_range_iterate`, `Metric.iterOrbit_eq_actionOrbit`, `Metric.isCommonFixedPt_pnatAction_iff`: orbit and adjoined-identity API.
- `Metric.isLipschitzAction_iff_dist`, `Metric.IsOrbitLipschitzAction.dist_le_of_isBounded`, `Metric.IsStrongOrbitLipschitzAction.relRadius_le_of_isBounded`, `Metric.isOrbitLipschitzAction_iff_dist_of_isBounded`, `Metric.isStrongOrbitLipschitzAction_iff_relRadius_of_isBounded`: real-distance bridges on bounded orbits.
- `Metric.IsLipschitzAction.isOrbitLipschitzAction`, `Metric.IsStrongOrbitLipschitzAction.isOrbitLipschitzAction`, `Metric.IsOrbitNonexpansive.isOrbitUniformlyLipschitz_one`: hierarchy among Lipschitzian conditions.
- `Metric.IsOrbitUniformlyLipschitz.isStrongOrbitLipschitzAction_pnatAction`, `Metric.IsOrbitLipschitzAction.isStrongOrbitLipschitzAction_of_mul_subset`, `Metric.IsOrbitLipschitzAction.isStrongOrbitLipschitzAction_of_commSemigroup`, `Metric.IsOrbitLipschitzAction.isStrongOrbitLipschitzAction_of_group`, `Metric.IsOrbitLipschitzAction.isStrongOrbitLipschitzAction_of_leftQuasiComm`, `Metric.IsOrbitLipschitzAction.isStrongOrbitLipschitzAction_of_rightQuasiComm`, `Metric.IsOrbitLipschitzAction.isStrongOrbitLipschitzAction_of_normal_subsemigroup`: encompassing criteria equating orbit and strong-orbit Lipschitzian actions.
- `Metric.leftIdealPreorder_isDirectedOrder_of_isTotal`, `Metric.actionOrbit_mono`, `Metric.actionOrbit_smul_eq`, `Metric.isCommonFixedPt_of_isCommonFixedPt_tailSubsemigroup`: directedness under totality, orbit monotonicity, and tail-subsemigroup common-fixed-point reduction.
- `Metric.leftIdealPreorder_isTotal_of_group`, `Metric.leftIdealPreorder_isTotal_pnat`, `Metric.leftIdealPreorder_isTotal_Ioi_one_mul`, `Metric.not_isTotal_leftIdealPreorder_Ioi_one_add`, `Metric.leftIdealPreorder_isDirectedOrder_Ioi_one_add`, `Metric.isUniformlyLipschitz_half`, `Metric.isOrbitUniformlyLipschitz_orbitFlipMap`, `Metric.not_isUniformlyLipschitz_orbitFlipMap`, `Metric.not_isOrbitUniformlyLipschitz_orbitFlipMap_of_lt_two`: order-theoretic and metric-Lipschitzian witnesses and separating counterexamples.

**Literature-linked results**

- *theorem, exact match* — Proves equivalence of orbit and strong-orbit Lipschitz conditions under left-ideal inclusion and tail-subsemigroup common fixed points. (3 declarations; Souza, Espínola & Japón 2024)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Takahashi 2000](https://openalex.org/W584768994), *Nonlinear Functional Analysis: Fixed Point Theory and Its Applications*; [Souza, Espínola & Japón 2024](https://doi.org/10.12775/tmna.2023.058), *Orbital Lipschitzian mappings and semigroup actions on metric spaces*


### Orbital Completeness and Ćirić Quasi-Contractions

`PaperLib.Topology.FixedPoint.OrbitalCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/OrbitalCompleteness.lean) · 68 public theorems · 7 definitions · 856 lines

Orbits and finite orbit prefixes of a self-map $T : X \to X$, $T$-orbital completeness in uniform and pseudometric spaces, finite-orbit diameter attainment, separating examples on incomplete metric spaces, and Ćirić's (1974) fixed-point theorems for single-valued quasi-contractions and iterated quasi-contractions.

**Main declarations**

- `Function.finiteOrbit`, `Function.orbit`: finite orbit prefixes $O_T(x, n) = \{x, \dots, T^n x\}$ and full forward orbits $O_T(x, +\infty) = \{T^k x : k \in \mathbb{N}\}$ together with membership, monotonicity, finiteness, and boundedness APIs.
- `Metric.exists_dist_eq_diam_finiteOrbit`, `Metric.diam_finiteOrbit_le_iff`: finite-orbit diameter characterization and attainment.
- `Metric.IsOrbitallyComplete`, `Metric.isOrbitallyComplete_of_completeSpace`, `Metric.IsOrbitallyComplete.iterate`, `Metric.isOrbitallyComplete_const`, `Metric.isOrbitallyComplete_const_Ioo_not_completeSpace`, `Metric.isOrbitallyComplete_const_Ioo`: $T$-orbital completeness, completeness and iterate transfer, and a non-complete orbitally complete witness on $(0, 1) \subseteq \mathbb{R}$.
- `Metric.ciricQuasiMax`, `Metric.IsCiricQuasiContractionWith`, `Metric.IsCiricQuasiContraction`, `Metric.IsCiricQuasiContractionWith.existsUnique_fixedPt`, `Metric.IsCiricQuasiContractionWith.fixedPoint`, `Metric.IsCiricQuasiContractionWith.tendsto_iterate`, `Metric.IsCiricQuasiContractionWith.dist_iterate_fixedPoint_le`, `Metric.IsCiricQuasiContractionWith.existsUnique_fixedPt_of_iterate`: Ćirić's (1974) quasi-contractions and fixed-point theorems (Theorems 1 and 2 of Ćirić, 1974).

**Literature-linked results**

- *theorem, exact match* — Proves Ćirić's (1974) fixed-point theorem and quantitative error bounds on T-orbitally complete spaces. (5 declarations; Ćirić 1974)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Ćirić 1974](https://doi.org/10.1090/s0002-9939-1974-0356011-2), *A generalization of Banach’s contraction principle*


### Picard Operators and Ordered Comparison Principles

`PaperLib.Topology.FixedPoint.OrderedPicard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/OrderedPicard.lean) · 43 public theorems · 5 definitions · 476 lines

This module develops topological Picard operators (`IsPicardOperator`), connects Banach contractions (`ContractingWith`) on nonempty complete metric spaces to Picard operators, proves sharp order-comparison theorems for monotone Picard operators using closed upper and lower order-intervals (as well as the `[OrderClosedTopology]` specialization), and provides both a positive `[OrderClosedTopology]` witness on $[0, 1]$ and a metric-complete sharpness counterexample demonstrating that closedness of $[u, \infty)$ is essential.

**Main declarations**

- `FixedPoint.IsPicardOperator`, `FixedPoint.isPicardOperator_iff`, `FixedPoint.IsPicardOperator.existsUnique_fixedPt`, `FixedPoint.IsPicardOperator.fixedPoint`, `FixedPoint.IsPicardOperator.fixedPoint_def`, `FixedPoint.IsPicardOperator.isFixedPt_fixedPoint`, `FixedPoint.IsPicardOperator.mem_fixedPoints_fixedPoint`, `FixedPoint.IsPicardOperator.eq_fixedPoint_of_isFixedPt`, `FixedPoint.IsPicardOperator.fixedPoints_eq_singleton`, `FixedPoint.IsPicardOperator.tendsto_iterate_fixedPoint`: definition and core API for Picard operators on topological spaces.
- `ContractingWith.isPicardOperator`, `ContractingWith.fixedPoint_eq_contractingFixedPoint`: bridge from Banach contractions on nonempty complete metric spaces to `FixedPoint.IsPicardOperator`.
- `FixedPoint.IsPicardOperator.le_fixedPoint_of_le_apply`, `FixedPoint.IsPicardOperator.le_of_le_apply_of_isFixedPt`, `FixedPoint.IsPicardOperator.le_fixedPoint_of_le_apply'`, `FixedPoint.IsPicardOperator.le_of_le_apply_of_isFixedPt'`, `FixedPoint.IsPicardOperator.fixedPoint_le_of_apply_le`, `FixedPoint.IsPicardOperator.le_of_apply_le_of_isFixedPt`, `FixedPoint.IsPicardOperator.fixedPoint_le_of_apply_le'`, `FixedPoint.IsPicardOperator.le_of_apply_le_of_isFixedPt'`, `FixedPoint.IsPicardOperator.fixedPoint_mem_Icc_of_le_apply_of_apply_le`, `FixedPoint.IsPicardOperator.fixedPoint_mem_Icc_of_le_apply_of_apply_le'`: sharp ordered Picard comparison theorems and their `[OrderClosedTopology]` specializations.
- `FixedPoint.unitIntervalAffineMap`, `FixedPoint.contractingWith_unitIntervalAffineMap`, `FixedPoint.isPicardOperator_unitIntervalAffineMap`, `FixedPoint.monotone_unitIntervalAffineMap`, `FixedPoint.zero_le_fixedPoint_unitIntervalAffineMap`, `FixedPoint.fixedPoint_mem_Icc_unitIntervalAffineMap`, `FixedPoint.fixedPoint_unitIntervalAffineMap`: positive `[OrderClosedTopology]` witness on `Set.Icc (0 : ℝ) 1`.
- `FixedPoint.DetachedTopUnitInterval`, `FixedPoint.DetachedTopUnitInterval.affineMap`, `FixedPoint.DetachedTopUnitInterval.contractingWith_affineMap`, `FixedPoint.DetachedTopUnitInterval.isPicardOperator_affineMap`, `FixedPoint.DetachedTopUnitInterval.fixedPoint_affineMap`, `FixedPoint.DetachedTopUnitInterval.monotone_affineMap`, `FixedPoint.DetachedTopUnitInterval.zero_le_affineMap_zero`, `FixedPoint.DetachedTopUnitInterval.not_zero_le_fixedPoint_affineMap`, `FixedPoint.DetachedTopUnitInterval.not_isClosed_Ici_zero`, `FixedPoint.exists_ordered_picard_sharpness_witness`: sharpness counterexample on $[0, 1]$ with $1$ detached from the partial order.

**Literature-linked results**

- *theorem, exact match* — Proves order-preserving comparison and invariant-interval localization principles for Picard operators. (5 declarations; Rus 2001; Ran & Reurings 2004; Gnana Bhaskar & Lakshmikantham 2006)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Rus 2001](https://openalex.org/W2740440386), *Weakly Picard operators and applications*; [Rus 2003](https://openalex.org/W44733268), *Picard operators and applications*; [Ran & Reurings 2004](https://doi.org/10.1090/s0002-9939-03-07220-4), *A fixed point theorem in partially ordered sets and some applications to matrix equations*; [Gnana Bhaskar & Lakshmikantham 2006](https://doi.org/10.1016/j.na.2005.10.017), *Fixed point theorems in partially ordered metric spaces and applications*


### Completeness of the Closed-Bounded Hyperspace and Ostrowski Contraction Stability

`PaperLib.Topology.FixedPoint.Ostrowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/Ostrowski.lean) · 70 public theorems · 5 definitions · 910 lines

This module extends `PaperLib.Topology.FixedPoint.Nadler` in two directions:

1. **Closed singleton embedding, compactness embeddings, and sequential limits on `Metric.ClosedBoundeds X`**: closed topological embedding of $X$ via singletons into `Metric.ClosedBoundeds X`; characterization of the closure of `TopologicalSpace.NonemptyCompacts X` inside `Metric.ClosedBoundeds X` as the locus of totally bounded sets; closedness of the image of `NonemptyCompacts.toClosedBoundeds` if and only if $X$ is complete together with an explicit counterexample on $(0, 1] \subseteq \mathbb{R}$; the canonical isometric equivalence `NonemptyCompacts X ≃ᵢ Metric.ClosedBoundeds X` when $X$ is compact; and the sequential point-membership characterization of Hausdorff limits together with a sharpness counterexample on $\mathbb{R}$ when closedness is omitted.
2. **Ostrowski's theorem (1967) on round-off stability of contractive iterations**: step recurrence, zero-indexed reindexing, and asymptotic decay of contractive error convolutions $\sum_{i=1}^k r^{k-i} \delta_i$; exact comparison of approximate orbits against Picard orbits on pseudometric spaces; quantitative Ostrowski fixed-point error bounds and asymptotic convergence on pseudometric spaces (around an explicit fixed point) and nonempty complete metric spaces (around `ContractingWith.fixedPoint`); and positive subgeometric and sharpness counterexample witnesses on $\mathbb{R}$.

**Main declarations**

- `Metric.ClosedBoundeds.isClosedEmbedding_singleton`, `Metric.ClosedBoundeds.completeSpace_iff`: closed topological embedding of $X$ into $CB(X)$ via singletons and two-way completeness equivalence between $CB(X)$ and $X$.
- `TopologicalSpace.NonemptyCompacts.mem_range_toClosedBoundeds_iff`, `TopologicalSpace.NonemptyCompacts.mem_closure_range_toClosedBoundeds_iff`, `TopologicalSpace.NonemptyCompacts.isClosed_range_toClosedBoundeds`, `TopologicalSpace.NonemptyCompacts.isClosed_range_toClosedBoundeds_iff`, `TopologicalSpace.NonemptyCompacts.not_isClosed_range_toClosedBoundeds_Ioc`, `TopologicalSpace.NonemptyCompacts.toClosedBoundedsIsometryEquiv`: compactness and total boundedness characterizations inside $CB(X)$, closedness under completeness, counterexample on `Set.Ioc (0 : ℝ) 1`, and compact-space isometric equivalence $K(X) \simeq_{\mathrm{i}} CB(X)$.
- `Metric.mem_closure_iff_exists_tendsto_of_hausdorffEDist_tendsto_zero`, `IsClosed.mem_iff_exists_tendsto_of_hausdorffEDist_tendsto_zero`, `Metric.ClosedBoundeds.mem_iff_exists_tendsto_of_tendsto`, `TopologicalSpace.NonemptyCompacts.mem_iff_exists_tendsto_of_tendsto`: point-membership characterization of sequential Hausdorff limits and closedness-sharpness witness on $\mathbb{R}$.
- `Metric.tendsto_sum_Icc_pow_sub_mul_zero_of_succ`, `Metric.tendsto_sum_Icc_pow_sub_mul_zero`, `LipschitzWith.ostrowski_dist_iterate_le`, `LipschitzWith.ostrowski_dist_isFixedPt_le`, `ContractingWith.ostrowski_dist_iterate_le`, `ContractingWith.ostrowski_dist_fixedPoint_le`, `ContractingWith.ostrowski_tendsto_fixedPoint`: discrete geometric convolution decay, exact Picard-orbit comparison, Ostrowski's stability inequality, and asymptotic convergence of approximate contractive iterations with positive and sharpness counterexamples on $\mathbb{R}$.

**Literature-linked results**

- *theorem, close match* — Proves completeness and closed-embedding properties of CB(X) and compact hyperspaces. (3 declarations; Nadler 1969; Goebel & Kirk 1990; Engelking 1989)
- *theorem, exact match* — Proves Ostrowski's (1967) stability theorem for approximate iterations of contractions. (4 declarations; Ostrowski 1967; Berinde 2007)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Nadler 1969](https://doi.org/10.2140/pjm.1969.30.475), *Multi-valued contraction mappings*; Engelking 1989, *General Topology*; [Ostrowski 1967](https://doi.org/10.1002/zamm.19670470202), *The Round‐off Stability of Iterations*


### Edelstein Triangle-Perimeter Contractions and Perimetric Nonexpansive Mappings

`PaperLib.Topology.FixedPoint.PerimetricNonexpansive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PerimetricNonexpansive.lean) · 62 public theorems · 4 definitions · 998 lines

This module extends metric triangle-perimeter theory (`PaperLib.Topology.FixedPoint.TrianglePerimeter`) and uniformly convex Banach fixed-point theory (`PaperLib.Analysis.FixedPoint.BrowderGohdeKirk`) in three directions:

- Petrov's period-two converse: any triangle-perimeter contraction (or Edelstein triangle-perimeter contraction) admitting a fixed point has no periodic points of minimal period $2$, yielding an exact characterization of fixed-point existence on nonempty complete metric spaces.
- Bey–Petrov–Salimov's (2025) Edelstein-type triangle-perimeter contractions (`PaperLib.Topology.FixedPoint.IsEdelsteinTrianglePerimeterContraction`), their automatic continuity, the sharp fixed-point cardinality bound $|\mathrm{Fix}(T)| \le 2$, and the orbit-subsequence fixed-point theorem on metric spaces without completeness, together with its compact-space corollary.
- Perimetric nonexpansive mappings (`PaperLib.Topology.FixedPoint.IsPerimetricNonexpansive` and `PaperLib.Topology.FixedPoint.IsPerimetricNonexpansiveOn`), automatic continuity on metric spaces and subsets, closedness of fixed-point loci, collapse to `IsNonexpansiveOn` on convex subsets of normed spaces, fixed-point existence on compact convex subsets without prime-period-$2$ points in arbitrary normed spaces, unconditional fixed-point existence on nonempty closed bounded convex subsets of uniformly convex Banach and Hilbert spaces, and concrete separating examples.

**Main definitions**

- `IsEdelsteinTrianglePerimeterContraction`: strict triangle-perimeter contraction predicate $p(Tx, Ty, Tz) < p(x, y, z)$ on pairwise distinct points of a pseudometric space.
- `IsPerimetricNonexpansive`: global perimetric nonexpansiveness $p(Tx, Ty, Tz) \le p(x, y, z)$ on pairwise distinct points of a pseudometric space.
- `IsPerimetricNonexpansiveOn`: subset perimetric nonexpansiveness on a subset $C \subseteq X$.
- `threePointPerimetricMap`: concrete self-map on $\{0, 1, 2\} \subseteq \mathbb{R}$ separating perimetric nonexpansiveness from nonexpansiveness and quasi-nonexpansiveness.

**Main results**

- `IsEdelsteinTrianglePerimeterContraction.minimalPeriod_ne_two_of_isFixedPt`, `IsTrianglePerimeterContractionWith.exists_isFixedPt_iff_forall_minimalPeriod_ne_two`, `IsTrianglePerimeterContraction.exists_isFixedPt_iff_forall_minimalPeriod_ne_two`: Petrov's period-two converse and exact fixed-point characterization on nonempty complete metric spaces.
- `IsEdelsteinTrianglePerimeterContraction.continuous`, `IsEdelsteinTrianglePerimeterContraction.encard_fixedPoints_le_two`, `IsEdelsteinTrianglePerimeterContraction.isFixedPt_of_tendsto_subseq`, `IsEdelsteinTrianglePerimeterContraction.exists_isFixedPt_of_compactSpace`: continuity, cardinality bound $|\mathrm{Fix}(T)| \le 2$, and Bey–Petrov–Salimov's orbit-subsequence and compact-space fixed-point theorems.
- `IsPerimetricNonexpansiveOn.dist_le_of_accPt`, `IsPerimetricNonexpansive.continuous`, `IsPerimetricNonexpansiveOn.continuousOn`, `IsPerimetricNonexpansiveOn.isClosed_fixedPointsOn`, `isNonexpansiveOn_iff_isPerimetricNonexpansiveOn`, `isNonexpansiveOn_iff_isPerimetricNonexpansiveOn_of_rclike`: accumulation-point nonexpansiveness, automatic continuity, closed fixed-point loci, and convexity collapse over $\mathbb{R}$ and `RCLike 𝕜`.
- `IsPerimetricNonexpansiveOn.exists_isFixedPt_of_isCompact_of_convex`, `IsPerimetricNonexpansiveOn.exists_isFixedPt_of_isCompact_of_convex_of_rclike`, `IsPerimetricNonexpansiveOn.nonempty_fixedPointsOn_of_uniformConvexSpace`, `IsPerimetricNonexpansiveOn.nonempty_fixedPointsOn_of_innerProductSpace`, `IsPerimetricNonexpansiveOn.nonempty_fixedPointsOn_of_innerProductSpace_of_rclike`: fixed-point theorems on compact convex domains and on bounded closed convex domains in uniformly convex Banach and Hilbert spaces.
- `exists_isPerimetricNonexpansiveOn_not_isNonexpansiveOn_not_isQuasiNonexpansiveOn`: three-point example separating perimetric nonexpansiveness from nonexpansiveness and quasi-nonexpansive mappings.

**Literature-linked results**

- *theorem, close match* — Proves fixed-point existence and cardinality &lt;= 2 bounds for Edelstein-type triangle-perimeter contractions and period-two characterization. (3 declarations; Petrov 2023; Edelstein 1962)
- *theorem, exact match* — Proves Browder–Göhde–Kirk and Schauder-type fixed-point theorems for perimetric nonexpansive mappings. (4 declarations; Banerjee, Garai, Mondal & Dey 2025; Kirk 1965)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Petrov 2023](https://doi.org/10.1007/s11784-023-01078-4), *Fixed point theorem for mappings contracting perimeters of triangles*; [Banerjee, Garai, Mondal & Dey 2025](https://doi.org/10.48550/arxiv.2508.06821), *On a novel approach to nonexpansive mappings*; [Edelstein 1962](https://doi.org/10.1112/jlms/s1-37.1.74), *On Fixed and Periodic Points Under Contractive Mappings*; [Kirk 1965](https://doi.org/10.2307/2313345), *A Fixed Point Theorem for Mappings which do not Increase Distances*


### Metric $(\phi, F)$-Contractions, Piri–Kumam Functions, and Wardowski's Theorem

`PaperLib.Topology.FixedPoint.PhiContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PhiContraction.lean) · 60 public theorems · 5 definitions · 705 lines

This module develops Piri–Kumam continuous auxiliary functions on $(0, \infty)$, positive control functions $\phi$ with positive right-hand lower limits (`Filter.liminf` in `EReal`), single-valued metric $(\phi, F)$-contractions in the sense of Wardowski, and Wardowski's fixed-point and global Picard convergence theorem on nonempty complete metric spaces.

**Main definitions**

- `FixedPoint.IsPiriKumamFunction`: Piri–Kumam continuous auxiliary functions on $(0, \infty)$.
- `FixedPoint.IsPhiControl`: right-hand positive control functions $\phi$ on $(0, \infty)$ with strictly positive `EReal`-valued `Filter.liminf` as $s \to \alpha^+$.
- `FixedPoint.IsWardowskiPhiPair`: pairs $(F, \phi)$ consisting of a Wardowski function $F$ and a right-hand positive control $\phi \in \Phi$.
- `FixedPoint.IsMetricPhiFContraction`, `FixedPoint.IsMetricPhiFContraction.fixedPoint`: metric $(\phi, F)$-contractions and their distinguished fixed point on nonempty complete metric spaces.

**Main results**

- `FixedPoint.isPiriKumamFunction_iff_tendsto_nhdsWithin`, `FixedPoint.isPiriKumamFunction_of_isWardowskiFunction`, `FixedPoint.isPiriKumamFunction_real_log`, `FixedPoint.not_isPiriKumamFunction_const`: filter characterization, Wardowski bridge, logarithmic example, and constant counterexample for Piri–Kumam functions.
- `FixedPoint.isPhiControl_iff_exists_pos_lower_bound`, `FixedPoint.IsPhiControl.exists_pos_le_of_tendsto_of_eventually_ge`, `FixedPoint.IsPhiControl.tendsto_liminf_pos`, `FixedPoint.isPhiControl_of_continuousOn`, `FixedPoint.isPhiControl_const`, `FixedPoint.isPhiControl_inv_add_const`, `FixedPoint.isPhiControl_inv_one_add`, `FixedPoint.isPhiControl_inv_two_add`, `FixedPoint.isPhiControl_id`, `FixedPoint.not_isPhiControl_const_nonpos`: local lower-bound characterization, sequential positivity along limits from above, examples, and asymptotic decay lemmas.
- `FixedPoint.tendsto_zero_of_isWardowskiFunction_phi_add_le`, `FixedPoint.IsWardowskiPhiPair.tendsto_zero_of_phi_add_le`, `FixedPoint.IsPiriKumamFunction.tendsto_zero_of_phi_add_le`: asymptotic decay $u_n \to 0$ under $\phi(u_n) + F(u_{n+1}) \le F(u_n)$.
- `FixedPoint.IsMetricPhiFContraction.of_isFContractionWith`, `FixedPoint.IsMetricPhiFContraction.dist_lt_of_ne`, `FixedPoint.IsMetricPhiFContraction.dist_le`, `FixedPoint.IsMetricPhiFContraction.continuous`, `FixedPoint.IsMetricPhiFContraction.cauchySeq_iterate`, `FixedPoint.IsMetricPhiFContraction.existsUnique_fixedPt`, `FixedPoint.IsMetricPhiFContraction.tendsto_iterate`, `FixedPoint.isMetricPhiFContraction_half_real`: bridge from constant-shift $F$-contractions, nonexpansiveness, continuity, Cauchyness of Picard orbits, Wardowski's fixed-point theorem, global Picard convergence, and a concrete halving witness on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves fixed-point existence, uniqueness, and Picard convergence for generalized (phi, F)-contractions. (3 declarations; Piri & Kumam 2014; Wardowski 2012)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Piri & Kumam 2014](https://doi.org/10.1186/1687-1812-2014-210), *Some fixed point theorems concerning F-contraction in complete metric spaces*; [Wardowski 2012](https://doi.org/10.1186/1687-1812-2012-94), *Fixed points of a new type of contractive mappings in complete metric spaces*


### Picard and Weakly Picard Operators

`PaperLib.Topology.FixedPoint.PicardOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PicardOperator.lean) · 40 public theorems · 5 definitions · 646 lines

This module develops the general theory of Picard operators, weakly Picard operators, and orbitally continuous self-maps on topological and metric spaces (Rus 1979, 2001, 2002; Wang–Zhou–Medved 2012), verified under standard Lean axioms.

**Main declarations**

- `Metric.IsPicardOperator`, `Metric.IsWeaklyPicardOperator`, `Metric.weaklyPicardLimit`, `Metric.IsOrbitallyContinuous`: core predicates, the asymptotic retraction `T^∞`, and orbital continuity.
- `Metric.isPicardOperator_of_contractingWith`, `Metric.isWeaklyPicardOperator_of_contractingWith`: Banach contractions on nonempty complete metric spaces are Picard operators.
- `Metric.isWeaklyPicardOperator_iff_exists_partition`, `Metric.isWeaklyPicardOperator_iff_exists_setPartition`: Rus's partition characterization of weakly Picard operators on Hausdorff spaces into `T`-invariant Picard fibers.
- `Metric.dist_fixedPoint_le_of_contractingWith`, `Metric.dist_fixedPoint_le_of_contractingWith_complete`: data dependence for fixed points of contractions.
- `Metric.isWeaklyPicardOperator_of_dist_iterate_two_le`, `Metric.dist_weaklyPicardLimit_le_of_dist_iterate_two_le`, `Metric.hausdorffEDist_fixedPoints_le_of_dist_iterate_two_le`, `Metric.hausdorffDist_fixedPoints_le_of_dist_iterate_two_le`: graphic contractions are weakly Picard with quantitative retraction estimates and Pompeiu–Hausdorff data dependence.
- `Metric.isPicardOperator_half_real`, `Metric.isWeaklyPicardOperator_id_real`, `Metric.not_isPicardOperator_id_real`, `Metric.not_isWeaklyPicardOperator_discontinuous_graphic_contraction`, `Metric.hausdorffDist_fixedPoints_sharp_witness`: sharpness and separating witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves invariant-partition characterizations and data-dependence Hausdorff bounds for weakly Picard operators. (4 declarations; Rus 2001; Rus 2003; Wang, Zhou & Medveď 2011)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Rus 2001](https://openalex.org/W2740440386), *Weakly Picard operators and applications*; [Rus 2003](https://openalex.org/W44733268), *Picard operators and applications*; [Wang, Zhou & Medveď 2011](https://doi.org/10.1016/j.jmaa.2011.11.059), *Picard and weakly Picard operators technique for nonlinear differential equations in Banach spaces*


### Polynomial, Path-Averaged, and Path-Averaged Polynomial Contractions

`PaperLib.Topology.FixedPoint.PolynomialContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PolynomialContraction.lean) · 112 public theorems · 13 definitions · 1,381 lines

Polynomial contraction energies, polynomial contractions, path-averaged contractions, path-averaged polynomial contractions, hierarchy and Banach specialization bridges, shifted-tail summability and geometric iterate decay, unique fixed-point and global Picard convergence theorems on nonempty complete metric spaces, comparison and two-way separation against Dass–Gupta rational contractions (`PaperLib.Topology.FixedPoint.AdmissibleContraction`), and discrete/real separating and sharpness witnesses. All results are proved unconditionally under standard Lean axioms.

**Main declarations**

- `PaperLib.polyContractionEnergy`, `PaperLib.IsWeakPAPolynomialContractionWith`, `PaperLib.IsPolynomialContractionWith`, `PaperLib.IsPolynomialContraction`: pointwise degree-$r$ polynomial distance energy $\sum_{i=0}^r a_i(x, y) d(x, y)^i$, raw weak path-averaged polynomial contractions without a uniform positive lower bound, and non-degenerate polynomial contractions on pseudometric spaces.
- `PaperLib.IsPathAveragedContractionWith`, `PaperLib.IsPathAveragedContraction`: path-averaged contractions with factor $\alpha \in [0, 1)$ controlling Cesàro path sums $\sum_{k=0}^{n-1} d(T^{[k+1]} x, T^{[k+1]} y)$ for $n \ge N$.
- `PaperLib.IsPAPolynomialContractionWith`, `PaperLib.IsPAPolynomialContraction`: non-degenerate path-averaged polynomial contractions unifying polynomial contractions ($N = 1$), path-averaged contractions ($r = 1$), and Banach contractions (`ContractingWith`).
- `PaperLib.IsPAPolynomialContractionWith.sum_range_energy_le`, `PaperLib.IsPAPolynomialContractionWith.summable_energy`, `PaperLib.IsPAPolynomialContractionWith.tsum_shift_le`, `PaperLib.IsPAPolynomialContractionWith.energy_iterate_le`, `PaperLib.IsPAPolynomialContractionWith.dist_iterate_le_of_lowerBound`, `PaperLib.IsPAPolynomialContractionWith.cauchySeq_iterate`: shifted-tail summability, exponential tail decay, and Cauchy property of all Picard orbits.
- `PaperLib.IsPAPolynomialContractionWith.existsUnique_fixedPt`, `PaperLib.IsPAPolynomialContractionWith.paPolynomialFixedPoint`, `PaperLib.IsPAPolynomialContractionWith.tendsto_iterate_paPolynomialFixedPoint`: existence, uniqueness, and global Picard convergence for continuous path-averaged polynomial contractions, together with corollaries (`PaperLib.IsPolynomialContractionWith.polynomialFixedPoint`, `PaperLib.IsPathAveragedContractionWith.pathAveragedWithFixedPoint`, `PaperLib.IsPathAveragedContraction.pathAveragedFixedPoint`, and existential versions) for polynomial and path-averaged contractions.
- `PaperLib.IsPAPolynomialContractionWith.paPolynomialFixedPoint_eq_dassGupta_fixedPoint`, `PaperLib.ContractingWith.paPolynomialFixedPoint_eq_dassGupta_fixedPoint`, `PaperLib.not_isDassGuptaContraction_paPolyThreePointMap`, `PaperLib.exists_isPAPolynomialContraction_not_isDassGuptaContraction`, `PaperLib.exists_isDassGuptaContraction_not_continuous`: agreement bridge on common contractions (in particular Banach contractions) and two-way separation between continuous path-averaged polynomial contractions and Dass–Gupta rational contractions (`IsDassGuptaContraction`).
- `PaperLib.paPolyThreePointMap`, `PaperLib.exists_isPAPolynomialContraction_not_contractingWith`, `PaperLib.exists_continuous_isWeakPAPolynomialContractionWith_no_fixedPt`: three-point discrete separating witness and fixed-point-free sharpness counterexample on $\mathbb{R}$ with strictly positive coefficient $a_1(x, y) = \exp(-(x + y))$.

**Literature-linked results**

- *theorem, exact match* — Proves fixed-point existence, uniqueness, and Picard convergence for polynomial, path-averaged, and PA-polynomial contractions. (5 declarations; Jleli, Păcurar & Samet 2025; Fabiano 2025; Ampadu & Fabiano 2026)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Jleli, Păcurar & Samet 2025](https://doi.org/10.1515/dema-2025-0098), *Fixed point results for contractions of polynomial type*; [Fabiano 2025](https://doi.org/10.48550/arxiv.2510.03820), *Fixed Point Theorem for Path-Averaged Contractions in Complete b-Metric Spaces*; [Ampadu & Fabiano 2026](https://doi.org/10.34198/ejms.16326.36.531536), *Path Averaged Polynomial Contractions: A New Generalization of Polynomial Contractions, Path-Averaged Contractions, and Banach Contractions*; [Dass & Gupta 1975](https://zbmath.org/?q=an%3A0371.54074), *An extension of Banach contraction principle through rational expression*


### Prešić's Fixed-Point Theorem, Invariant Subsets, and Two-Step Witnesses

`PaperLib.Topology.FixedPoint.PresicContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PresicContraction.lean) · 58 public theorems · 9 definitions · 788 lines

This module establishes the $k = 1$ equivalence between Prešić contractions and Banach contractions, Prešić's fixed-point and multi-step iterative convergence theorem with diagonal and characteristic- root geometric error bounds on nonempty complete metric spaces, Prešić contractions on complete invariant subsets, and concrete $k = 2$ affine, critical-boundary, and off-diagonal discontinuous witnesses on $\mathbb{R}$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.IsPresicContraction.fixedPoint`: unique Prešić fixed point of a Prešić contraction on a nonempty complete metric space.
- `PaperLib.IsPresicInvariant`, `PaperLib.IsPresicInvariant.restrictMap`, `PaperLib.IsPresicContractionOn`: Prešić-invariant subsets, induced subtype operators, and Prešić contractions on subsets.
- `PaperLib.PresicWitnesses.affinePresicWeights`, `PaperLib.PresicWitnesses.affinePresicMap`, `PaperLib.PresicWitnesses.shiftAvgPresicWeights`, `PaperLib.PresicWitnesses.shiftAvgPresicMap`, `PaperLib.PresicWitnesses.offDiagJumpPresicMap`: concrete $k = 2$ affine, critical-boundary, and off-diagonal discontinuous operators on $\mathbb{R}$.

**Main results**

- `PaperLib.IsPresicContraction.contractingWith_presicDiag`, `PaperLib.contractingWith_iff_isPresicContraction_one`, `PaperLib.isSomePresicContraction_one_iff_exists_contractingWith`, `PaperLib.isSomePresicContraction_comp_eval_zero_iff`: Banach contraction bridge and exact equivalence for $k = 1$.
- `PaperLib.IsPresicContraction.eq_of_isPresicFixedPoint`, `PaperLib.IsPresicContraction.apply_eq_of_sum_eq_zero`: uniqueness of Prešić fixed points and constancy when $\sum_{i=0}^{k-1} \alpha_i = 0$.
- `PaperLib.IsPresicContraction.isPresicFixedPoint_fixedPoint`, `PaperLib.IsPresicContraction.fixedPoint_unique`, `PaperLib.IsPresicContraction.existsUnique_isPresicFixedPoint`, `PaperLib.IsSomePresicContraction.existsUnique_isPresicFixedPoint`, `PaperLib.IsPresicContraction.tendsto_iterate_presicDiag`, `PaperLib.IsPresicContraction.dist_fixedPoint_le`, `PaperLib.IsPresicContraction.apriori_dist_iterate_presicDiag_le`, `PaperLib.IsPresicContraction.aposteriori_dist_iterate_presicDiag_le`, `PaperLib.IsPresicContraction.tendsto_presicSeq`, `PaperLib.IsSomePresicContraction.tendsto_presicSeq`, `PaperLib.IsPresicContraction.dist_presicSeq_fixedPoint_le_of_char_le`, `PaperLib.IsPresicContraction.dist_presicSeq_fixedPoint_le`, `PaperLib.IsPresicContraction.exists_dist_presicSeq_fixedPoint_le`, `PaperLib.IsPresicContraction.presicSeq_add_eq_fixedPoint_of_sum_eq_zero`: Prešić's fixed-point theorem, diagonal Picard convergence, multi-step convergence, and geometric error bounds.
- `PaperLib.IsPresicInvariant.iterate_presicDiag_mem`, `PaperLib.IsPresicInvariant.presicSeq_mem`, `PaperLib.isPresicContraction_restrictMap_iff`, `PaperLib.isPresicContractionOn_univ_iff`, `PaperLib.IsPresicContraction.isPresicContractionOn`, `PaperLib.IsPresicContractionOn.existsUnique_isPresicFixedPoint`, `PaperLib.IsPresicContractionOn.tendsto_iterate_presicDiag`, `PaperLib.IsPresicContractionOn.tendsto_presicSeq`: invariance and Prešić's fixed-point theorem on complete invariant subsets.
- `PaperLib.PresicWitnesses.isPresicContraction_affinePresicMap`, `PaperLib.PresicWitnesses.fixedPoint_affinePresicMap`, `PaperLib.PresicWitnesses.tendsto_presicSeq_affinePresicMap`, `PaperLib.PresicWitnesses.isPresicContractionOn_affinePresicMap_Icc`, `PaperLib.PresicWitnesses.not_isPresicContractionOn_affinePresicMap_unitIcc`, `PaperLib.PresicWitnesses.not_isSomePresicContraction_shiftAvgPresicMap`, `PaperLib.PresicWitnesses.isPresicContraction_offDiagJumpPresicMap`, `PaperLib.PresicWitnesses.not_continuousAt_offDiagJumpPresicMap`, `PaperLib.PresicWitnesses.not_continuous_offDiagJumpPresicMap`: concrete $2$-step affine, critical-boundary fixed-point-free, and off-diagonal discontinuous witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves Prešić's (1965) multi-step fixed-point theorem, characteristic-root geometric error bounds, and k=1 Banach equivalence. (7 declarations; Prešić 1965; Ćirić & Prešić 2007; Banach 1922)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Prešić 1965](https://zbmath.org/?q=an%3A0134.04205), *Sur une classe d'inéquations aux différences finies et sur la convergence de certaines suites*; [Ćirić & Prešić 2007](https://openalex.org/W34096310), *On Prešić type generalization of the Banach contraction mapping principle*; [Banach 1922](https://doi.org/10.4064/fm-3-1-133-181), *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales*


### Prešić Multi-Step Sequences, Telescoping Bridges, and Characteristic Roots

`PaperLib.Topology.FixedPoint.PresicSequence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PresicSequence.lean) · 61 public theorems · 11 definitions · 833 lines

This module develops diagonal mappings and Prešić fixed points of $k$-ary operators $T : (\mathrm{Fin}\,k \to X) \to X$, the sliding-window shift operator and multi-step iterative sequence $x_{n+k} = T(x_n, \dots, x_{n+k-1})$, Prešić $k$-step contractions on pseudometric spaces, the telescoping Lipschitz bridge to the diagonal self-mapping and continuity at diagonal tuples, existence and uniqueness of the positive root $\theta \in (0, 1)$ of Prešić's characteristic equation $\sum_{i=0}^{k-1} \alpha_i \theta^i = \theta^k$, and geometric step decay and the Cauchy property of multi-step iterative sequences.

**Main declarations**

- `presicDiag`, `IsPresicFixedPoint`, `presicStep`, `presicSeq`: diagonal self-map, Prešić fixed points, sliding-window shift on $\mathrm{Fin}\,k \to X$, and multi-step iterative sequence.
- `IsPresicContraction`, `IsSomePresicContraction`, `IsPresicContraction.dist_presicDiag_le`, `IsPresicContraction.lipschitzWith_presicDiag`, `IsPresicContraction.continuousAt_const`: Prešić $k$-step contraction predicates, diagonal telescoping Lipschitz bound, and continuity at diagonal tuples.
- `presicCharPoly`, `existsUnique_pos_char_root`, `presicInitBound`, `IsPresicContraction.charFactor`, `IsPresicContraction.dist_presicSeq_succ_le`, `IsPresicContraction.cauchySeq_presicSeq`: Prešić's characteristic polynomial root, initial scaling bound, geometric step decay, and Cauchy property of multi-step sequences.

**Literature-linked results**

- *theorem, exact match* — Proves existence/uniqueness of the positive root in (0, 1) of Prešić's characteristic polynomial and Cauchy convergence of Prešić sequences. (4 declarations; Prešić 1965; Ćirić & Prešić 2007)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Prešić 1965](https://zbmath.org/?q=an%3A0134.04205), *Sur une classe d'inéquations aux différences finies et sur la convergence de certaines suites*; [Ćirić & Prešić 2007](https://openalex.org/W34096310), *On Prešić type generalization of the Banach contraction mapping principle*


### Kakutani–Fan–Glicksberg and Tychonoff Theorems on Probability Measures

`PaperLib.Topology.FixedPoint.ProbabilityMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/ProbabilityMeasure.lean) · 10 public theorems · 1 definitions · 244 lines

This module embeds the space $\mathcal{P}(\Omega)$ of Borel probability measures (`MeasureTheory.ProbabilityMeasure`, equipped with the topology of weak convergence) into the weak-$*$ dual $(C_b(\Omega; \mathbb{R})^*, w^*)$ (`WeakDual ℝ (Ω →ᵇ ℝ)`) via bounded continuous integration, proves continuity, injectivity, and convexity preservation of the embedding, and deduces the set-valued Kakutani–Fan–Glicksberg and single-valued Tychonoff fixed-point theorems on weakly compact convex sets of probability measures.

**Main declarations**

- `MeasureTheory.ProbabilityMeasure.toWeakDualBCF`, `MeasureTheory.ProbabilityMeasure.toWeakDualBCF_apply`: canonical weak-$*$ integration functional mapping $\mu \in \mathcal{P}(\Omega)$ to $f \mapsto \int_\Omega f\,\mathrm{d}\mu$ in `WeakDual ℝ (Ω →ᵇ ℝ)`.
- `weakDual_locallyConvexSpace`, `continuous_toWeakDualBCF`, `injective_toWeakDualBCF`, `convex_image_toWeakDualBCF_of_convex_toMeasure`, `convex_image_toWeakDualBCF_iff`: Hausdorff local convexity of `WeakDual`, weak continuity, injectivity on Borel spaces with outer approximation of closed sets, and characterization of $\mathbb{R}_{\ge 0}$-convexity of underlying measures.
- `exists_isKakutaniFixedPtOn_probabilityMeasure`, `exists_isKakutaniFixedPtOn_probabilityMeasure_of_upperHemicontinuousOn`, `exists_isFixedPt_probabilityMeasure`: set-valued Kakutani–Fan–Glicksberg and single-valued Tychonoff fixed-point theorems on `MeasureTheory.ProbabilityMeasure`.

**Literature-linked results**

- *theorem, close match* — Proves the Kakutani–Fan–Glicksberg and Schauder–Tychonoff fixed-point theorems on spaces of Borel probability measures. (5 declarations; Fan 1952; Glicksberg 1952; Tychonoff 1935; Billingsley 1999)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; [Fan 1952](https://doi.org/10.1073/pnas.38.2.121), *Fixed-point and Minimax Theorems in Locally Convex Topological Linear Spaces*; [Glicksberg 1952](https://doi.org/10.1090/s0002-9939-1952-0046638-5), *A further generalization of the Kakutani fixed theorem, with application to Nash equilibrium points*; [Tychonoff 1935](https://doi.org/10.1007/bf01472256), *Ein Fixpunktsatz*


### Jungck Noncompatibility, Property (E.A), and Alber–Guerre-Delabrière Weak Contractions

`PaperLib.Topology.FixedPoint.PropertyEA` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PropertyEA.lean) · 79 public theorems · 14 definitions · 840 lines

This module develops three foundational components of metric and topological fixed-point theory for single self-maps and pairs of self-maps:

1. **Common fixed points, coincidence bridges, property (E.A), and Jungck noncompatibility**: common fixed points (`Function.IsCommonFixedPt`) and coincidence bridges for Jungck–Rhoades weak compatibility (`Function.WeaklyCompatible` from `PaperLib.Topology.FixedPoint.WeakContraction`, paired with `Function.IsCoincidencePt` from `PaperLib.Topology.FixedPoint.SimulationFunction`), Aamri–El Moutawakil's topological property (E.A) (`Topology.HasPropertyEA`, 2002), and Jungck's metric/pseudometric noncompatibility (`Metric.IsNoncompatiblePair`, 1986), together with the exact logical equivalence between noncompatibility and the negation of sequential compatibility (`Function.MetricCompatible` from `PaperLib.Topology.FixedPoint.JungckContraction`), the Hausdorff dichotomy for noncompatibility on $\mathbb{R}$, and the implication from noncompatibility to property (E.A).
2. **Weak control functions, single-map and relative weak contractions, and Boyd–Wong contractions**: continuous positive control functions on $\mathbb{R}_{\ge 0}$ (`Metric.IsWeakControl`) with canonical linear, monomial, and rational models, single-map and relative Alber–Guerre-Delabrière / Rhoades weak contractions (`Metric.IsWeaklyContractiveWith`, `Metric.IsWeaklyContractive`, `Metric.IsWeaklyContractiveWithRel`, `Metric.IsWeaklyContractiveRel`), and Boyd–Wong single-map and relative contractions (`Metric.IsBoydWongContractiveWith`, `Metric.IsBoydWongContractive`, `Metric.IsBoydWongContractiveWithRel`, `Metric.IsBoydWongContractiveRel`) together with their exact reduction to weak contractions via $\varphi(t) = t - \psi(t)$.
3. **Coincidence promotion, asymptotic-regularity-to-Cauchy principle, Rhoades's fixed-point theorem, and sharpness witnesses**: promotion of any coincidence point to the unique common fixed point for weakly compatible, relatively weakly contractive pairs; monotonicity, asymptotic regularity, and Cauchyness of weakly contractive sequences on pseudometric spaces; Rhoades's fixed-point and global Picard convergence theorem on nonempty complete metric spaces (with Boyd–Wong's corollary); and the nonlinear non-Banach witness $x \mapsto x / (1 + x)$ on $\mathbb{R}_{\ge 0}$ alongside translation sharpness $x \mapsto x + 1$ on $\mathbb{R}$.

**Main declarations**

- `Function.IsCommonFixedPt`, `Function.isCoincidencePt_comm`, `Function.WeaklyCompatible.commute_of_isCoincidencePt`, `Function.WeaklyCompatible.isCoincidencePt_apply`: common fixed points and coincidence-point bridges for `Function.WeaklyCompatible`.
- `Topology.HasPropertyEA`: Aamri–El Moutawakil property (E.A) on topological spaces.
- `Metric.IsNoncompatiblePair`, `Metric.isNoncompatiblePair_iff_not_metricCompatible`, `Metric.isNoncompatiblePair_iff_limit_ne_zero_or_not_exists`, `Metric.IsNoncompatiblePair.hasPropertyEA`: Jungck noncompatibility and its equivalence and implication hierarchy.
- `Metric.IsWeakControl`, `Metric.isWeakControl_const_mul`, `Metric.isWeakControl_const_mul_pow`, `Metric.isWeakControl_sq_div_one_add`: continuous positive control functions and canonical models.
- `Metric.IsWeaklyContractiveWith`, `Metric.IsWeaklyContractive`, `Metric.IsWeaklyContractiveWithRel`, `Metric.IsWeaklyContractiveRel`: single-map and relative Alber–Guerre-Delabrière / Rhoades weak contractions.
- `Metric.IsWeaklyContractiveRel.eq_of_isCommonFixedPt`, `Metric.IsWeaklyContractiveRel.isCommonFixedPt_of_isCoincidencePt`, `Metric.IsWeaklyContractiveRel.existsUnique_commonFixedPt_of_exists_isCoincidencePt`: coincidence-to-common-fixed-point promotion and uniqueness.
- `Metric.IsWeakControl.tendsto_dist_succ_zero_of_step_le`, `Metric.IsWeakControl.cauchySeq_of_dist_succ_le`: step-decay and Cauchy principles for weakly contractive sequences on pseudometric spaces.
- `Metric.IsWeaklyContractive.existsUnique_fixedPt`, `Metric.IsWeaklyContractive.fixedPoint`, `Metric.IsWeaklyContractive.tendsto_iterate`: Rhoades's fixed-point and global Picard convergence theorems.
- `Metric.IsBoydWongContractiveWith`, `Metric.IsBoydWongContractive`, `Metric.IsBoydWongContractiveWithRel`, `Metric.IsBoydWongContractiveRel`, `Metric.IsBoydWongContractiveWithRel.isWeaklyContractiveWithRel`, `Metric.IsBoydWongContractive.existsUnique_fixedPt`: Boyd–Wong contractions and their reduction to weak contractions.
- `Metric.nnrealFracMap`, `Metric.isWeaklyContractiveWith_nnrealFracMap`, `Metric.not_contractingWith_nnrealFracMap`, `Metric.not_isWeaklyContractive_add_one`: nonlinear non-Banach witness and translation sharpness.

**Literature-linked results**

- *theorem, exact match* — Proves common fixed-point and single-map existence theorems under property (E.A) and weak contractivity. (4 declarations; Aamri & El Moutawakil 2002; Rhoades 2001; Beg & Abbas 2006)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Aamri & El Moutawakil 2002](https://doi.org/10.1016/s0022-247x(02)00059-8), *Some new common fixed point theorems under strict contractive conditions*; [Jungck 1986](https://doi.org/10.1155/s0161171286000935), *Compatible mappings and common fixed points*; [Jungck & Rhoades 1998](https://zbmath.org/?q=an%3A0904.54034), *Fixed points for set valued functions without continuity*; [Alber & Guerre-Delabriere 1997](https://doi.org/10.1007/978-3-0348-8910-0_2), *Principle of Weakly Contractive Maps in Hilbert Spaces*; [Rhoades 2001](https://doi.org/10.1016/s0362-546x(01)00388-1), *Some theorems on weakly contractive maps*; [Boyd & Wong 1969](https://doi.org/10.1090/s0002-9939-1969-0239559-9), *On nonlinear contractions*; [Beg & Abbas 2006](https://doi.org/10.1155/fpta/2006/74503), *Coincidence point and invariant approximation for mappings satisfying generalized weak contractive condition*


### Property (P) for Sequences and Directed Nets

`PaperLib.Topology.FixedPoint.PropertyP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/PropertyP.lean) · 35 public theorems · 4 definitions · 920 lines

A pseudometric space $(X, d)$ satisfies *sequential property (P)* (`Metric.HasSeqPropertyP`) if every pair of bounded sequences $(x_n)_{n \in \mathbb{N}}$ and $(z_n)_{n \in \mathbb{N}}$ with $z_n \in \mathrm{ad}(\{x_m : m \ge n\})$ for all $n$ admits a point $w \in \bigcap_{n \in \mathbb{N}} \mathrm{ad}(\{z_m : m \ge n\})$ satisfying $$ \limsup_{n \to \infty} d(w, x_n) \le \limsup_{m \to \infty} \limsup_{n \to \infty} d(z_m, x_n), $$ and satisfies *net property (P)* (`Metric.HasNetPropertyP`) when the analogous condition holds over every nonempty directed preordered index set.

**Main definitions**

- `Metric.HasSeqPropertyP`: sequential property (P) of Lim–Xu on a pseudometric space.
- `Metric.HasNetPropertyP`: directed-net property (P) over nonempty directed preorders.

**Main results**

- `Metric.hasSeqPropertyP_def`, `Metric.hasSeqPropertyP_iff`, `Metric.hasNetPropertyP_def`, `Metric.hasNetPropertyP_iff`, `Metric.HasNetPropertyP.toSeq`, `Metric.HasNetPropertyP.hasSeqPropertyP`: unfolding characterizations and net-to-sequence specialization.
- `Metric.admissibleHull_image_isometryEquiv`, `Metric.IsometryEquiv.hasNetPropertyP`, `Metric.IsometryEquiv.hasSeqPropertyP`, `Metric.IsometryEquiv.hasNetPropertyP_iff`, `Metric.IsometryEquiv.hasSeqPropertyP_iff`, `Metric.hasNetPropertyP_of_subsingleton`, `Metric.hasSeqPropertyP_of_subsingleton`: isometric invariance and subsingleton base cases.
- `Metric.limsup_dist_triangle`, `Metric.lipschitzWith_limsup_dist`, `Metric.limsup_dist_eq_ciInf_relRadius`, `Metric.convexOn_limsup_dist`: asymptotic radius calculus for bounded nets.
- `Metric.completeSpace_of_hasSeqPropertyP`, `Metric.completeSpace_of_hasNetPropertyP`: completeness of any metric space satisfying sequential or net property (P).
- `Metric.hasNetPropertyP_of_properSpace`, `Metric.hasSeqPropertyP_of_properSpace`, `Metric.hasNetPropertyP_of_compactSpace`, `Metric.hasSeqPropertyP_of_compactSpace`, `Metric.hasNetPropertyP_real`, `Metric.hasSeqPropertyP_real`: property (P) for proper and compact pseudometric spaces and $\mathbb{R}$.
- `Metric.hasNetPropertyP_of_isClosed_convex_of_reflexive`, `Metric.hasSeqPropertyP_of_isClosed_convex_of_reflexive`, `Metric.hasNetPropertyP_of_reflexive`, `Metric.hasSeqPropertyP_of_reflexive`, `Metric.hasNetPropertyP_of_isClosed_convex_of_uniformConvexSpace`, `Metric.hasSeqPropertyP_of_isClosed_convex_of_uniformConvexSpace`: property (P) on norm-closed convex subsets of reflexive and uniformly convex Banach spaces.
- `Metric.not_hasSeqPropertyP_lp_top`, `Metric.not_hasNetPropertyP_lp_top`, `Metric.not_hasSeqPropertyP_Ioc`, `Metric.not_hasNetPropertyP_Ioc`: negative counterexamples separating $\ell^\infty(\mathbb{N})$ and $(0, 1]$ from property (P).

**Literature-linked results**

- *theorem, exact match* — Proves that property (P) implies completeness and holds on proper metric spaces and closed convex sets in reflexive Banach spaces. (4 declarations; Lim & Xu 1994; Souza, Espínola & Japón 2024)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Takahashi 2000](https://openalex.org/W584768994), *Nonlinear Functional Analysis: Fixed Point Theory and Its Applications*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Lim & Xu 1994](https://doi.org/10.1016/0362-546x(94)90116-3), *Fixed point theorems for asymptotically nonexpansive mappings*; [Souza, Espínola & Japón 2024](https://doi.org/10.12775/tmna.2023.058), *Orbital Lipschitzian mappings and semigroup actions on metric spaces*


### Rakotch Contractions, Monotone Gauge Envelopes, and Separating Witnesses

`PaperLib.Topology.FixedPoint.Rakotch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/Rakotch.lean) · 105 public theorems · 11 definitions · 1,060 lines

This module develops Rakotch's (1962) nonlinear contractions governed by real gauges $\psi : \mathbb{R} \to \mathbb{R}$ with nonincreasing secant slopes $\psi(t) / t < 1$ on $(0, \infty)$, including supremum slopes $\sigma(\psi) = \sup_{t > 0} \psi(t) / t$, vertical scaling and the equivalence with the two-case scaling criterion, finite pointwise maxima of Rakotch gauges, regularization via the monotone envelope $\widehat{\psi}(t) = \sup_{u \in (0, t]} \psi(u)$ into Matkowski–Rus comparison functions, bridges to Banach, Matkowski, and Geraghty contractions, Rakotch's fixed-point theorem on nonempty complete metric spaces, and concrete non-Banach and non-monotone separating witnesses.

**Main declarations**

- `FixedPoint.IsPsiContraction`, `FixedPoint.IsRakotchGauge`, `FixedPoint.rakotchSupSlope`, `FixedPoint.rakotchScale_cond_iff`, `FixedPoint.supRakotchGauge`: $\psi$-contractions, Rakotch gauges, supremum slopes, vertical scaling equivalence, and closure under finite pointwise maxima.
- `FixedPoint.rakotchEnvelope`, `FixedPoint.monotone_rakotchEnvelope`, `FixedPoint.isRakotchGauge_rakotchEnvelope`, `FixedPoint.rakotchSupSlope_rakotchEnvelope`, `FixedPoint.isComparisonFunction_rakotchEnvelope`, `FixedPoint.isGeraghtyFunction_div`: monotone envelope regularization and bridges to Matkowski–Rus comparison functions and Geraghty's class $\mathcal{P}$.
- `FixedPoint.IsRakotchContractionWith`, `FixedPoint.IsRakotchContraction`, `ContractingWith.isRakotchContraction`, `FixedPoint.IsRakotchContractionWith.existsUnique_fixedPt`, `FixedPoint.IsRakotchContractionWith.fixedPoint`, `FixedPoint.IsRakotchContraction.existsUnique_fixedPt`, `FixedPoint.IsRakotchContraction.fixedPoint`, `FixedPoint.IsRakotchContraction.tendsto_iterate`: Rakotch contractions, hierarchy bridges, and Rakotch's fixed-point theorem.
- `FixedPoint.isRakotchGauge_div_one_add`, `FixedPoint.invOneAddIccMap`, `FixedPoint.fixedPoint_invOneAddIccMap`, `FixedPoint.not_exists_banach_contraction_invOneAddIccMap`, `FixedPoint.clampedInvOneAdd`, `FixedPoint.isRakotchGauge_div_one_add_sq`, `FixedPoint.not_monotoneOn_div_one_add_sq`: rational non-Banach contraction witnesses on $[0, 1]$ and $\mathbb{R}$, tail Lipschitz bounds, and non-monotone gauge witness.

**Literature-linked results**

- *theorem, exact match* — Proves Rakotch's (1962) fixed-point theorem, monotone envelope reduction, and global Picard convergence. (4 declarations; Rakotch 1962)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Rakotch 1962](https://doi.org/10.1090/s0002-9939-1962-0148046-1), *A note on contractive mappings*


### Reflexive Product Spaces, Weak Angelicity, and the Kakutani–Ky Fan Fixed-Point Theorem

`PaperLib.Topology.FixedPoint.ReflexiveKakutani` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/ReflexiveKakutani.lean) · 26 public theorems · 3 definitions · 956 lines

This module develops reflexivity for binary products of normed spaces, product homeomorphisms and convergence characterizations in the weak topology, weak angelicity (converting weak sequential closure inside a weakly compact ambient set into weak topological closure and compactness), sequentially weakly closed correspondence graphs, and the Kakutani–Ky Fan fixed-point theorem in reflexive real normed spaces (and their binary products) deduced from Fan–Glicksberg.

**Main declarations**

- `FixedPoint.surjective_inclusionInDoubleDual_prod`, `FixedPoint.surjective_inclusionInDoubleDual_prod_iff`: reflexivity of binary products of normed spaces.
- `FixedPoint.weakSpaceProdEquiv`, `FixedPoint.weakSpaceProdEquiv_def`, `FixedPoint.weakSpaceProdEquiv_apply`, `FixedPoint.weakSpaceProdEquiv_symm_apply`, `FixedPoint.tendsto_toWeakSpace_prod_iff`, `FixedPoint.isCompact_toWeakSpace_prod`: canonical homeomorphism between `WeakSpace 𝕜 (E × F)` and `WeakSpace 𝕜 E × WeakSpace 𝕜 F`, componentwise weak convergence, and weak compactness of product sets.
- `FixedPoint.isClosed_toWeakSpace_of_isWeakSeqClosed_subset`, `FixedPoint.isCompact_toWeakSpace_of_isWeakSeqClosed_subset`, `FixedPoint.isClosed_toWeakSpace_of_isWeakSeqClosed_of_isBounded`, `FixedPoint.isCompact_toWeakSpace_of_isWeakSeqClosed_of_isBounded`: weak angelicity inside weakly compact sets and weak compactness of bounded sequentially weakly closed sets in reflexive spaces.
- `FixedPoint.IsWeakSeqClosedGraphOn`, `FixedPoint.isWeakSeqClosedGraphOn_def`, `FixedPoint.isWeakSeqClosedGraphOn_iff`, `FixedPoint.isWeakSeqClosedGraphOn_iff_of_isWeakSeqClosed`, `FixedPoint.isWeakSeqClosed_correspondenceGraphOn`, `FixedPoint.hasClosedGraphOn_toWeakSpace_iff_isWeakSeqClosedGraphOn`, `FixedPoint.hasClosedGraphOn_toWeakSpace_of_isWeakSeqClosedGraphOn`: sequentially weakly closed correspondence graphs and conversion to topological `HasClosedGraphOn` on `WeakSpace ℝ Y`.
- `FixedPoint.exists_isKakutaniFixedPtOn_of_isCompact_toWeakSpace`, `FixedPoint.exists_isKakutaniFixedPtOn_of_reflexive`, `FixedPoint.exists_isKakutaniFixedPtOn_of_reflexive_prod`: the Kakutani–Ky Fan fixed-point theorem in reflexive real normed spaces and binary products thereof.
- `FixedPoint.exists_isKakutaniFixedPtOn_prod_lp_two_witness`, `FixedPoint.kakutani_shift_counterexample_lp_two`, `FixedPoint.sqrt_nat_lp_single_two_isWeakSeqClosed_not_isClosed`, `FixedPoint.not_exists_isKakutaniFixedPtOn_Icc_nonconvex_values`: infinite-dimensional non-vacuity and sharpness witnesses on `ℓ²(ℕ)`, `ℓ²(ℕ) × ℓ²(ℕ)`, and `[-1, 1]`.

**Literature-linked results**

- *theorem, exact match* — Proves the Kakutani–Ky Fan fixed-point theorem on bounded weakly closed convex subsets of reflexive spaces and their binary products. (3 declarations; Fan 1952; Glicksberg 1952; Granas & Dugundji 2003)

**Sources**: [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Conway 1990, *A course in functional analysis.*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Fan 1952](https://doi.org/10.1073/pnas.38.2.121), *Fixed-point and Minimax Theorems in Locally Convex Topological Linear Spaces*; [Glicksberg 1952](https://doi.org/10.1090/s0002-9939-1952-0046638-5), *A further generalization of the Kakutani fixed theorem, with application to Nash equilibrium points*; [Fabian, Habala, Hájek et al. 2010](https://doi.org/10.1007/978-1-4419-7515-7), *Banach Space Theory: The Basis for Linear and Nonlinear Analysis*


### Closed-Ball Fixed-Point Selectors and Shifted Root Localization

`PaperLib.Topology.FixedPoint.RootSelector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/RootSelector.lean) · 41 public theorems · 4 definitions · 639 lines

This module develops canonical closed-ball fixed-point selectors `PaperLib.Topology.FixedPoint.closedBallFixedPoint` and shifted root selectors `PaperLib.Topology.FixedPoint.selectedRoot` around a base point $\beta_0 \in E$, unifying Banach contraction existence and uniqueness with finite-dimensional Brouwer fixed-point selection, shifted Temam acute-angle root localization via `PaperLib.Topology.FixedPoint.shiftedResidualStep`, and concrete one- and two-dimensional evaluations (`PaperLib.Topology.FixedPoint.coupledSpiralOp`).

**Main definitions**

- `PaperLib.Topology.FixedPoint.closedBallFixedPoint`: canonical selector returning a fixed point of $T : E \to E$ inside $\overline{B}(0, r)$ when one exists, and $0$ otherwise.
- `PaperLib.Topology.FixedPoint.selectedRoot`: shifted root selector $\beta_0 + \mathrm{closedBallFixedPoint}(r, T)$ around a base point $\beta_0 \in E$.
- `PaperLib.Topology.FixedPoint.shiftedResidualStep`: residual fixed-point step $d \mapsto d - P(\beta_0 + d)$ converting zeros of $P$ near $\beta_0$ into displacement fixed points.
- `PaperLib.Topology.FixedPoint.coupledSpiralOp`: two-dimensional coupled cubic rotational operator on `EuclideanSpace ℝ (Fin 2)` with skew-symmetric cubic cancellation.

**Main results**

- `PaperLib.Topology.FixedPoint.closedBallFixedPoint_mem_closedBall_of_exists`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_eq_of_exists`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_of_not_exists`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_eq_of_unique`: existence, fixed-point, fallback, and uniqueness specifications for `closedBallFixedPoint`.
- `PaperLib.Topology.FixedPoint.exists_fixedPoint_closedBall_of_contractingWith`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_mem_closedBall_of_contractingWith`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_eq_of_contractingWith`, `PaperLib.Topology.FixedPoint.eq_closedBallFixedPoint_of_contractingWith`: Banach contraction existence, localization, and uniqueness on $\overline{B}(0, r)$.
- `PaperLib.Topology.FixedPoint.closedBallFixedPoint_mem_closedBall_of_continuousOn`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_eq_of_continuousOn`, `PaperLib.Topology.FixedPoint.selectedRoot_sub_mem_closedBall_of_continuousOn`, `PaperLib.Topology.FixedPoint.selectedRoot_sub_fixedPoint_of_continuousOn`: finite-dimensional Brouwer fixed-point selection on $\overline{B}(0, r)$.
- `PaperLib.Topology.FixedPoint.norm_selectedRoot_sub_le_of_inner_pos_on_sphere`, `PaperLib.Topology.FixedPoint.apply_selectedRoot_eq_zero_of_inner_pos_on_sphere`: shifted Temam acute-angle root localization and exact root selection via `selectedRoot` and `shiftedResidualStep`.
- `PaperLib.Topology.FixedPoint.closedBallFixedPoint_affine_half`, `PaperLib.Topology.FixedPoint.selectedRoot_affine_half`, `PaperLib.Topology.FixedPoint.closedBallFixedPoint_add_two_eq_zero`, `PaperLib.Topology.FixedPoint.selectedRoot_add_two_eq_self`, `PaperLib.Topology.FixedPoint.exists_selectedRoot_sub_ne_zero`, `PaperLib.Topology.FixedPoint.norm_selectedRoot_coupledSpiralOp_sub_le`, `PaperLib.Topology.FixedPoint.coupledSpiralOp_selectedRoot_sub_eq_zero`, `PaperLib.Topology.FixedPoint.selectedRoot_coupledSpiralOp_sub_ofLp_zero_ne_zero`, `PaperLib.Topology.FixedPoint.selectedRoot_coupledSpiralOp_sub_ofLp_one_ne_zero`, `PaperLib.Topology.FixedPoint.exists_selectedRoot_coupled_two_dim`: concrete one- and two-dimensional evaluations and non-vacuity theorems.

**Sources**: [Banach 1922](https://doi.org/10.4064/fm-3-1-133-181), *Sur les opérations dans les ensembles abstraits et leur application aux équations intégrales*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Temam 2001](https://doi.org/10.1090/chel/343), *Navier-Stokes Equations: Theory and Numerical Analysis*


### Rus's Two-Metric Fixed-Point Theorem

`PaperLib.Topology.FixedPoint.Rus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/Rus.lean) · 31 public theorems · 4 definitions · 419 lines

This module formalizes Rus's two-metric fixed-point theorem (`FixedPoint.IsRusContraction`, 1977), quantitative Picard orbit convergence and a priori / a posteriori error estimates, the embedding of Maia two-metric contractions into Rus contractions, and an incomplete-metric separating example that is neither a Banach contraction nor a Maia contraction. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `FixedPoint.IsRusContraction`: Rus two-metric contraction predicate pairing a complete ambient metric $d$ with an auxiliary contractive metric $\rho$ via $d(Tx, Ty) \le \xi \, \rho(x, y)$ and $\rho(Tx, Ty) \le \nu \, \rho(x, y)$.
- `FixedPoint.IsRusContraction.fixedPoint`: distinguished unique fixed point of a Rus two-metric contraction on a nonempty complete metric space $(X, d)$.
- `FixedPoint.rusEmbed`, `FixedPoint.rusBrokenMetric`: scaled piecewise-affine embedding and incomplete auxiliary metric $\rho_R = \frac{1}{2} \rho$ on $\mathbb{R}$.

**Main results**

- `FixedPoint.IsRusContraction.of_isMaiaContraction`, `FixedPoint.IsRusContraction.of_contractingWith`: bridges from Maia contractions and Mathlib `ContractingWith` contractions in $(X, \rho)$ to `FixedPoint.IsRusContraction`.
- `FixedPoint.IsRusContraction.existsUnique_fixedPt`, `FixedPoint.existsUnique_fixedPt_of_dist_le_mul_metric`, `FixedPoint.IsRusContraction.fixedPoints_eq_singleton`: Rus's two-metric fixed-point theorem.
- `FixedPoint.IsRusContraction.dist_iterate_succ_le_pow_mul`, `FixedPoint.IsRusContraction.tendsto_iterate`, `FixedPoint.IsRusContraction.apriori_dist_iterate_succ_le`, `FixedPoint.IsRusContraction.aposteriori_dist_iterate_succ_le`: Picard orbit convergence and quantitative a priori and a posteriori error estimates in $(X, d)$.
- `FixedPoint.not_completeSpace_rusBrokenMetric`, `FixedPoint.not_dist_le_rusBrokenMetric`, `FixedPoint.isRusContraction_maiaWitnessMap_rusBrokenMetric`, `FixedPoint.not_isMaiaContraction_maiaWitnessMap_rusBrokenMetric`, `FixedPoint.exists_nontrivial_isRusContraction_not_maia`, `FixedPoint.not_isRusContraction_id`, `FixedPoint.exists_not_isRusContraction`: incomplete-metric example separating Rus contractions from Banach and Maia contractions, together with a non-example.

**Literature-linked results**

- *theorem, close match* — Proves Rus's two-metric fixed-point theorem, embedding of Maia contractions, and quantitative Picard error bounds. (5 declarations; Rus 2003; Maia 1968; Berinde 2007)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Agarwal, Meehan & O'Regan 2001](https://doi.org/10.1017/cbo9780511543005), *Fixed Point Theory and Applications*; [Rus 2003](https://openalex.org/W44733268), *Picard operators and applications*; [Maia 1968](https://openalex.org/W3160654971), *Un'osservazione sulle contrazioni metriche*


### Common Fixed Points, Antony Sequential Weak Compatibility, and Compatibility Hierarchy

`PaperLib.Topology.FixedPoint.SeqWeakCompatible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/SeqWeakCompatible.lean) · 61 public theorems · 6 definitions · 641 lines

This module complements `PaperLib.Topology.FixedPoint.JungckContraction`, `PaperLib.Topology.FixedPoint.WeakContraction`, `PaperLib.Topology.FixedPoint.SimulationFunction`, and `PaperLib.Topology.FixedPoint.PropertyEA` with:

1. **Coincidence sets, common fixed-point sets, and coincidence-value promotion**: `Function.coincidencePts`, `Function.commonFixedPts` (building on `Function.IsCommonFixedPt` from `PaperLib.Topology.FixedPoint.PropertyEA`), and bridges from `Function.WeaklyCompatible` to `Function.IsPointOfCoincidence` and unique common fixed points (Abbas–Jungck).
2. **Antony sequential weak compatibility**: `IsSeqWeakCompatible` on general topological spaces, showing that every Jungck metric-compatible pair (`Function.MetricCompatible`) is sequentially weak compatible in both orders, and every sequentially weak compatible pair on a $T_1$ topological space is weakly compatible (`Function.WeaklyCompatible`).
3. **Antony's separating counterexample on `ℝ`**: explicit piecewise-affine self-maps `antonyMapT` and `antonyMapA` demonstrating that `IsSeqWeakCompatible` is strictly weaker than `Function.MetricCompatible`, is asymmetric in its ordered pair of maps, and is strictly stronger than `Function.WeaklyCompatible`.

**Main declarations**

- `Function.coincidencePts`, `Function.commonFixedPts`.
- `Function.WeaklyCompatible.apply_eq_of_eq`, `Function.WeaklyCompatible.isCoincidencePt_of_isPointOfCoincidence`, `Function.WeaklyCompatible.existsUnique_isCommonFixedPt`.
- `IsSeqWeakCompatible`, `Function.MetricCompatible.isSeqWeakCompatible`, `IsSeqWeakCompatible.weaklyCompatible`, `IsSeqWeakCompatible.weaklyCompatible'`.
- `antonyMapT`, `antonyMapA`, `not_metricCompatible_antonyMap`, `isSeqWeakCompatible_antonyMapT_antonyMapA`, `not_isSeqWeakCompatible_antonyMapA_antonyMapT`, `weaklyCompatible_antonyMapA_antonyMapT`, `existsUnique_isCommonFixedPt_antonyMap`.

**Literature-linked results**

- *theorem, exact match* — Proves the compatibility hierarchy: commuting => metric compatible => sequentially weakly compatible => weakly compatible. (3 declarations; Antony & Subrahmanyam 1992; Jungck & Rhoades 1998; Abbas & Jungck 2007)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Antony & Subrahmanyam 1992](https://zbmath.org/?q=an%3A1406.54023), *Common fixed points and weak compatibility*; [Jungck & Rhoades 1998](https://zbmath.org/?q=an%3A0904.54034), *Fixed points for set valued functions without continuity*; [Abbas & Jungck 2007](https://doi.org/10.1016/j.jmaa.2007.09.070), *Common fixed point results for noncommuting mappings without continuity in cone metric spaces*


### Coincidence Points, Non-Cauchy Subsequences, and Simulation Functions

`PaperLib.Topology.FixedPoint.SimulationFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/SimulationFunction.lean) · 60 public theorems · 6 definitions · 704 lines

This module develops general coincidence points, points of coincidence, and weak compatibility for pairs of mappings (`Function.IsCoincidencePt`, `Function.IsPointOfCoincidence`, `Function.AreWeaklyCompatible`) together with the Abbas–Jungck common fixed-point reduction, Radenović–Chandok's five-limit subsequence extraction lemma for non-Cauchy sequences with vanishing consecutive displacements (`exists_subseq_five_dist_tendsto_of_not_cauchySeq`), property $C_G$ (`HasCGProperty`), simulation functions (`IsSimulationFunction`), and $C_G$-simulation functions (`IsCGSimulationFunction`), together with canonical subtractive, linear, and rational witnesses and separation examples.

**Main declarations**

- `Function.IsCoincidencePt`, `Function.IsPointOfCoincidence`, `Function.AreWeaklyCompatible`, `Function.AreWeaklyCompatible.isFixedPt_of_unique_isPointOfCoincidence`, `Function.AreWeaklyCompatible.existsUnique_common_fixedPt`: coincidence points, weak compatibility, and the Abbas–Jungck common fixed-point theorem.
- `exists_subseq_five_dist_tendsto_of_not_cauchySeq`: strictly monotone subsequence extraction yielding all five limit distances equal to $\varepsilon > 0$ for non-Cauchy sequences with $d(x_n, x_{n+1}) \to 0$.
- `HasCGProperty`, `hasCGProperty_sub`, `hasCGProperty_div_one_add_one`, `not_hasCGProperty_div_one_add_zero`: Radenović–Chandok property $C_G$ with parameter $c_G \ge 0$.
- `ereal_limsup_lt_iff_exists_lt_eventually_le`, `IsSimulationFunction`, `IsCGSimulationFunction`, `isCGSimulationFunction_sub_zero_iff`, `isSimulationFunction_mul_sub`, `isSimulationFunction_div_one_add_sub`, `isCGSimulationFunction_div_one_add_sub_one`: non-totalized extended-real `limsup` bridge, simulation functions, $C_G$-simulation functions, and separating families.

**Literature-linked results**

- *theorem, exact match* — Proves the Abbas–Jungck coincidence-point-to-common-fixed-point promotion lemma. (2 declarations; Abbas & Jungck 2007)
- *theorem, exact match* — Proves the defining limsup and comparison inequalities for simulation and (C_G)-simulation functions. (2 declarations; Khojasteh, Shukla & Radenovic 2015; Radenović & Chandok 2018)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Agarwal, Meehan & O'Regan 2001](https://doi.org/10.1017/cbo9780511543005), *Fixed Point Theory and Applications*; [Abbas & Jungck 2007](https://doi.org/10.1016/j.jmaa.2007.09.070), *Common fixed point results for noncommuting mappings without continuity in cone metric spaces*; [Jungck & Rhoades 1998](https://zbmath.org/?q=an%3A0904.54034), *Fixed points for set valued functions without continuity*; [Khojasteh, Shukla & Radenovic 2015](https://doi.org/10.2298/fil1506189k), *A new approach to the study of fixed point theory for simulation functions*; [Radenović & Chandok 2018](https://doi.org/10.2298/fil1801141r), *Simulation type functions and coincidence points*


### Singh Iterated Kannan Contractions

`PaperLib.Topology.FixedPoint.SinghContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/SinghContraction.lean) · 51 public theorems · 4 definitions · 606 lines

Iterated Kannan contractions (Singh contractions), where an iterate $T^{[p]}$ ($p \ge 1$) of a self-mapping $T : X \to X$ satisfies Kannan's contraction inequality with parameter $a \in [0, 1/2)$ on a pseudometric space or a forward-invariant subset. All theorems in this module are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `FixedPoint.IsSinghContraction`, `FixedPoint.isSinghContraction_iff`, `FixedPoint.isSinghContraction_iff_isKannanContraction`, `FixedPoint.isSinghContraction_one_iff`, `FixedPoint.IsSinghContraction.of_dist_iterate_le_mul`, `FixedPoint.IsSinghContraction.of_dist_le_mul`, `FixedPoint.IsSinghContraction.of_contractingWith`: Singh iterated Kannan contractions, equivalences with Kannan contractions on $T^{[p]}$ and at $p = 1$, and bridges from Lipschitz and Banach contractions.
- `FixedPoint.IsSinghContraction.eq_of_isFixedPt`, `FixedPoint.IsSinghContraction.cauchySeq_iterate_pow`, `FixedPoint.IsSinghContraction.fixedPoint`, `FixedPoint.IsSinghContraction.existsUnique_fixedPt`, `FixedPoint.IsSinghContraction.tendsto_iterate_pow`, `FixedPoint.IsSinghContraction.tendsto_iterate`, `FixedPoint.IsSinghContraction.apriori_dist_iterate_pow_le`: uniqueness, Cauchy sub-orbits, Singh's fixed-point theorem, global Picard orbit convergence, and a priori block error bounds.
- `FixedPoint.IsSinghContraction.not_isExpansiveWith`, `FixedPoint.IsSinghContraction.of_isExpansiveWith_rightInverse`, `FixedPoint.IsSinghContraction.fixedPoint_eq_isExpansiveWith_fixedPoint`, `FixedPoint.IsSinghContraction.exists_rightInverse_isSinghContraction_fixedPoint_eq`: disjointness of Singh contractions from $q$-expansive mappings on nontrivial metric spaces and inverse-duality fixed-point bridges to `IsExpansiveWith.fixedPoint`.
- `FixedPoint.IsSinghContractionOn`, `FixedPoint.isSinghContractionOn_univ_iff`, `FixedPoint.IsSinghContractionOn.of_dist_le_mul`, `FixedPoint.IsSinghContractionOn.existsUnique_fixedPt`, `FixedPoint.IsSinghContractionOn.existsUnique_fixedPt_of_isClosed`, `FixedPoint.IsSinghContractionOn.tendsto_iterate`: invariant-subset Singh contractions, complete and closed subset fixed-point theorems, and subset orbit convergence.
- `FixedPoint.singhNonKannanMap`, `FixedPoint.isSinghContraction_singhNonKannanMap`, `FixedPoint.not_isKannanContraction_singhNonKannanMap`, `FixedPoint.exists_nontrivial_isSinghContraction_not_kannan`, `FixedPoint.not_isSinghContraction_id`, `FixedPoint.exists_not_isSinghContraction`, `FixedPoint.exists_nontrivial_complete_singh_half_fixedPt_free`: discontinuous non-Kannan witnesses on $\mathbb{R}$, non-contraction witnesses, and threshold sharpness at $a = 1/2$.

**Literature-linked results**

- *theorem, broader than source* — Proves fixed-point existence, uniqueness, and full-orbit convergence for iterated Kannan contractions. (4 declarations; Kannan 1969; Sehgal 1969; Berinde 2007)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Kannan 1969](https://doi.org/10.1080/00029890.1969.12000228), *Some Results on Fixed Points--II*; [Sehgal 1969](https://doi.org/10.1090/s0002-9939-1969-0250292-x), *A fixed point theorem for mappings with a contractive iterate*


### Coordinate Simplex Faces, KKM Covers, and Gale's Colorful KKM on `StdSimplex`

`PaperLib.Topology.FixedPoint.StdSimplexKKM` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/StdSimplexKKM.lean) · 68 public theorems · 8 definitions · 734 lines

This module develops coordinate faces of TauCeti's canonical probability simplex `Convexity.StdSimplex`, open and closed Knaster–Kuratowski–Mazurkiewicz (KKM) covers on `Convexity.StdSimplex ℝ ι`, active-support characterizations and index-equivalence transport along `Equiv.stdSimplexHomeomorph`, closed-cover shrinking of open KKM covers via metric distance-to-complement gauges, Gale's (1984) colorful KKM theorem and the closed and open KKM intersection theorems on `Convexity.StdSimplex ℝ ι`, and concrete examples and sharpness constructions.

**Main declarations**

- `Convexity.StdSimplex.face`: coordinate face `{x | ∀ j ∉ s, x.weights j = 0}` of `Convexity.StdSimplex 𝕜 ι` spanned by `s : Finset ι`, with `face_empty`, `face_univ`, `face_mono`, `face_inter`, `mem_of_mem_face_of_pos`, `single_mem_face_iff`, `face_nonempty_iff`, `range_map_subtype_eq_face`, `isClosed_face`, and `isCompact_face`.
- `Convexity.StdSimplex.IsOpenKKMCover`, `Convexity.StdSimplex.IsClosedKKMCover`: open and closed KKM covers of `Convexity.StdSimplex ℝ ι`, active-support characterizations, boundary-exclusion constructors, reindexing invariance under `Equiv.stdSimplexHomeomorph`, and closed-cover shrinking `Convexity.StdSimplex.IsOpenKKMCover.exists_isClosedKKMCover_subset`.
- `Convexity.StdSimplex.exists_perm_nonempty_iInter_of_fintype_isClosedKKMCover`, `Convexity.StdSimplex.exists_perm_nonempty_iInter_of_fintype_isOpenKKMCover`, `Convexity.StdSimplex.exists_perm_nonempty_iInter_of_isClosedKKMCover`, `Convexity.StdSimplex.exists_perm_nonempty_iInter_of_isOpenKKMCover`, `Convexity.StdSimplex.IsClosedKKMCover.nonempty_iInter`, `Convexity.StdSimplex.nonempty_iInter_of_isClosedKKMCover`, `Convexity.StdSimplex.IsOpenKKMCover.nonempty_iInter`, `Convexity.StdSimplex.nonempty_iInter_of_isOpenKKMCover`: Gale's colorful KKM theorem and the closed and open KKM intersection theorems on `Convexity.StdSimplex ℝ ι`.
- `Convexity.StdSimplex.openPosWeightCover`, `Convexity.StdSimplex.closedBarycentricCover`, `Convexity.StdSimplex.openStrictMajorityFamily`, `Convexity.StdSimplex.colorfulSharpnessFamily`: canonical positive, singleton-intersection, non-KKM, and single-color sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Gale's colorful KKM theorem and classical closed/open KKM intersection theorems on StdSimplex. (4 declarations; Gale 1984; Knaster, Kuratowski & Mazurkiewicz 1929)

**Sources**: [Border 1985](https://doi.org/10.1017/cbo9780511625756), *Fixed Point Theorems with Applications to Economics and Game Theory*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Knaster, Kuratowski & Mazurkiewicz 1929](https://doi.org/10.4064/fm-14-1-132-137), *Ein Beweis des Fixpunktsatzes für n-dimensionale Simplexe*; [Gale 1984](https://doi.org/10.1007/bf01769865), *Equilibrium in a discrete exchange economy with money*


### Suzuki's Generalized Banach Contraction Principle

`PaperLib.Topology.FixedPoint.Suzuki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/Suzuki.lean) · 51 public theorems · 5 definitions · 799 lines

Suzuki's three-branch control function $\theta : [0, 1) \to (1/2, 1]$, analytical range, antitonicity, continuity, and quadratic threshold properties of $\theta$, $r$-Suzuki contractions (`Metric.IsSuzukiContractionWith`) and Suzuki contractions (`Metric.IsSuzukiContraction`) on pseudometric and metric spaces, Suzuki's fixed-point theorem on nonempty complete metric spaces with geometric Picard orbit convergence, and discontinuous separating and fixed-point-free witnesses on $\mathbb{R}$.

**Main declarations**

- `Metric.suzukiTheta`, `Metric.suzukiTheta_le_one`, `Metric.half_lt_suzukiTheta`, `Metric.antitoneOn_suzukiTheta`, `Metric.continuousOn_suzukiTheta`, `Metric.suzukiTheta_mul_sq_add_le_one`: Suzuki's piecewise control function $\theta$ and its order, topological, and algebraic threshold properties on $[0, 1)$.
- `Metric.IsSuzukiContractionWith`, `Metric.IsSuzukiContraction`, `ContractingWith.isSuzukiContractionWith`, `ContractingWith.isSuzukiContraction`: Suzuki contractions on pseudometric spaces and bridges from Banach contractions.
- `Metric.IsSuzukiContractionWith.cauchySeq_iterate`, `Metric.IsSuzukiContractionWith.dist_limit_apply_le_of_ne`, `Metric.IsSuzukiContractionWith.isFixedPt_of_tendsto_iterate`, `Metric.IsSuzukiContractionWith.existsUnique_fixedPt`, `Metric.IsSuzukiContractionWith.fixedPoint`, `Metric.IsSuzukiContractionWith.dist_iterate_le_pow_mul`, `Metric.IsSuzukiContractionWith.tendsto_iterate`, `Metric.IsSuzukiContraction.existsUnique_fixedPt`, `Metric.IsSuzukiContraction.exists_unique_fixedPt_and_tendsto_iterate`: Suzuki's fixed-point and Picard convergence theorems.
- `Metric.suzukiDiscontinuousMap`, `Metric.isSuzukiContractionWith_suzukiDiscontinuousMap`, `Metric.not_continuous_suzukiDiscontinuousMap`, `Metric.not_contractingWith_suzukiDiscontinuousMap`, `Metric.not_isSuzukiContraction_id_real`, `Metric.not_isSuzukiContraction_add_one_real`: discontinuous $(1/2)$-Suzuki contraction separating Suzuki contractions from Banach contractions, and non-examples on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves Suzuki's (2008) generalized Banach contraction fixed-point theorem and Picard iteration convergence. (3 declarations; Suzuki 2007)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Suzuki 2007](https://doi.org/10.1090/s0002-9939-07-09055-7), *A generalized Banach contraction principle that characterizes metric completeness*


### Sequential Convergence, $T$-Contractions, and $T$-Contractive Mappings

`PaperLib.Topology.FixedPoint.TContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/TContraction.lean) · 92 public theorems · 10 definitions · 933 lines

Reusable Layer 3 fixed-point infrastructure for sequentially and subsequentially convergent maps between topological spaces, $T$-contractions and $T$-contractive mappings valued in pseudometric and metric spaces, the Beiranvand--Moradi--Omid--Pazandeh fixed-point theorems for $T$-contractions and compact-domain $T$-contractive mappings, iterate lifting for fixed points and orbit convergence, and separating witnesses on $\mathbb{R}$ and $[0, 1]$.

**Main declarations**

- `IsSequentiallyConvergent`, `IsSubsequentiallyConvergent`, `IsSequentiallyConvergent.isSubsequentiallyConvergent`, `isSequentiallyConvergent_id`, `isSubsequentiallyConvergent_id`, `IsSequentiallyConvergent.comp`, `IsSubsequentiallyConvergent.comp_left`, `isSubsequentiallyConvergent_of_seqCompactSpace`, `isSequentiallyConvergent_of_continuous_injective`, `not_isSequentiallyConvergent_const_zero_unitInterval`: sequential and subsequential convergence.
- `IsTContractionWith`, `IsTContraction`, `IsTContractive`, `isTContractionWith_id_iff`, `isTContractive_id_iff`, `isTContraction_iff_exists_pos`, `ContractingWith.isTContractionWith`, `IsTContractionWith.isTContractive`, `IsTContractive.dist_le`: $T$-contractions and $T$-contractive mappings.
- `IsTContractionWith.dist_le_add_div_one_sub`, `IsTContractionWith.dist_iterate_succ_le`, `IsTContractionWith.dist_iterate_le_add_pow`, `IsTContractionWith.cauchySeq_comp_iterate`, `IsTContractionWith.eq_of_isFixedPt`, `IsTContractionWith.existsUnique_fixedPt`, `IsTContractionWith.fixedPoint`, `IsTContractionWith.tendsto_iterate_of_isSequentiallyConvergent`, `IsTContraction.existsUnique_fixedPt`, `IsTContraction.fixedPoint`, `IsTContraction.tendsto_iterate_of_isSequentiallyConvergent`: Beiranvand--Moradi--Omid--Pazandeh fixed-point theorem for $T$-contractions.
- `IsTContractive.continuous_of_seqCompactSpace`, `IsTContractive.existsUnique_fixedPt_of_compactSpace`, `IsTContractive.fixedPoint`, `IsTContractive.tendsto_iterate_of_compactSpace`: automatic continuity, fixed points, and orbit convergence for $T$-contractive mappings.
- `Function.existsUnique_isFixedPt_of_iterate`, `Function.tendsto_iterate_of_iterate`, `IsTContractionWith.existsUnique_fixedPt_of_iterate`, `IsTContractive.existsUnique_fixedPt_of_iterate_of_compactSpace`, `isTContractionWith_id_half`, `not_isTContraction_id`, `tContractionWitnessT`, `tContractionWitnessS`, `exists_nontrivial_isTContraction`, `exists_not_isTContraction`: iterate lifting and witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves the Beiranvand–Moradi–Omid–Pazandeh T-contraction and compact T-contractive fixed-point theorems. (4 declarations; Beiranvand, Moradi, Omid & Pazandeh 2009)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Beiranvand, Moradi, Omid & Pazandeh 2009](https://doi.org/10.48550/arxiv.0903.1504), *Two Fixed-Point Theorems For Special Mappings*


### $\Theta$-$\Phi$ Auxiliary Functions and Zheng–Cai–Wang Fixed-Point Theorems

`PaperLib.Topology.FixedPoint.ThetaPhiContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/ThetaPhiContraction.lean) · 136 public theorems · 9 definitions · 1,328 lines

This module develops the Jleli–Samet and Zheng–Cai–Wang auxiliary function families on $(0, \infty)$ and $[1, \infty)$ under standard Lean axioms, together with the continuous boundary extension `thetaZeroExt` to $[0, \infty)$, existential $\theta$-$\phi$ contractions, explicit Zheng–Cai–Wang metric $(\theta, \varphi)$-contractions via the generalized displacement `zhengN`, fixed-point uniqueness, global Picard convergence on nonempty complete metric spaces, the Banach contraction bridge, and concrete models alongside separating counterexamples.

**Main definitions**

- `PaperLib.FixedPoint.IsWeakThetaFunction`: nondecreasing auxiliary family $\Theta_{\mathrm{weak}}$ on $(0, \infty)$ with $x_n \to 0 \iff \theta(x_n) \to 1$.
- `PaperLib.FixedPoint.IsThetaFunction`: strict auxiliary family $\Theta$ on $(0, \infty)$.
- `PaperLib.FixedPoint.thetaZeroExt`: zero-boundary extension $\theta_0$ of $\theta$ to $[0, \infty)$.
- `PaperLib.FixedPoint.IsPhiFunction`: Zheng–Cai–Wang comparison family $\Phi$ on $[1, \infty)$.
- `PaperLib.FixedPoint.IsThetaPhiContraction`: existential $\theta$-$\phi$ contraction predicate.
- `PaperLib.FixedPoint.zhengN`, `PaperLib.FixedPoint.IsMetricThetaPhiContraction`: generalized orbital displacement $N_T(a, b)$ and explicit metric $(\theta, \varphi)$-contractions.
- `PaperLib.FixedPoint.IsThetaPhiContraction.fixedPoint`, `PaperLib.FixedPoint.IsMetricThetaPhiContraction.fixedPoint`: distinguished unique fixed points.

**Main results**

- `PaperLib.FixedPoint.IsThetaFunction.isWeakThetaFunction`, `PaperLib.FixedPoint.IsWeakThetaFunction.tendsto_nhdsWithin_zero`, `PaperLib.FixedPoint.isWeakThetaFunction_of_tendsto_nhdsWithin`, `PaperLib.FixedPoint.IsThetaFunction.strictMonoOn_thetaZeroExt`, `PaperLib.FixedPoint.IsWeakThetaFunction.continuousOn_thetaZeroExt`: boundary limit and extension regularity for $\Theta_{\mathrm{weak}}$ and $\Theta$.
- `PaperLib.FixedPoint.IsPhiFunction.apply_lt_self`, `PaperLib.FixedPoint.IsPhiFunction.map_one`, `PaperLib.FixedPoint.IsPhiFunction.apply_le_self`, `PaperLib.FixedPoint.IsPhiFunction.continuousAt_of_one_lt`: structural properties of $\Phi$.
- `PaperLib.FixedPoint.IsThetaPhiContraction.existsUnique_fixedPt`, `PaperLib.FixedPoint.IsThetaPhiContraction.tendsto_iterate`, `PaperLib.ContractingWith.isThetaPhiContraction`, `PaperLib.FixedPoint.IsThetaPhiContraction.exists_isMetricThetaPhiContraction`: fixed-point theorem, Banach specialization, and embedding into metric $(\theta, \varphi)$-contractions.
- `PaperLib.FixedPoint.IsMetricThetaPhiContraction.existsUnique_fixedPt`, `PaperLib.FixedPoint.IsMetricThetaPhiContraction.tendsto_iterate`: Zheng–Cai–Wang metric $(\theta, \varphi)$-contraction fixed-point theorem and Picard convergence.
- `PaperLib.FixedPoint.isThetaFunction_exp`, `PaperLib.FixedPoint.isThetaFunction_exp_sqrt`, `PaperLib.FixedPoint.isThetaFunction_sqrt_add_one`, `PaperLib.FixedPoint.isPhiFunction_rpow`, `PaperLib.FixedPoint.isPhiFunction_linear`, `PaperLib.FixedPoint.isPhiFunction_add_one_div_two`, `PaperLib.FixedPoint.isThetaPhiContraction_half`, `PaperLib.FixedPoint.isMetricThetaPhiContraction_half_exp_rpow`, `PaperLib.FixedPoint.fixedPoint_half_exp_rpow_eq_zero`: models and separating non-examples.

**Literature-linked results**

- *theorem, exact match* — Proves structural properties of Theta_weak, Theta, and Phi, fixed-point uniqueness, orbit Cauchyness, and the Zheng–Cai–Wang fixed-point theorems for existential and metric (theta, phi)-contractions along with Banach and existential embeddings. (23 declarations; Zheng, Cai & Wang 2017; Jleli & Samet 2014)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Kirk & Shahzad 2014](https://doi.org/10.1007/978-3-319-10927-5), *Fixed Point Theory in Distance Spaces*; [Jleli & Samet 2014](https://doi.org/10.1186/1029-242x-2014-38), *A new generalization of the Banach contraction principle*; [Zheng, Cai & Wang 2017](https://doi.org/10.22436/jnsa.010.05.32), *New fixed point theorems for theta-phi contraction in complete metric spaces*


### Transfer Open-Valued Fixed-Point Theorems and Product Correspondence Fixed Points

`PaperLib.Topology.FixedPoint.TransferFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/TransferFixedPoint.lean) · 5 public theorems · 0 definitions · 595 lines

This module develops fixed-point theorems for correspondences with open lower sections or open subsets of lower sections (Ansari–Yao and Tarafdar) in real topological vector spaces, characterizes transfer open-valued lower-section correspondences, and proves Wu's product fixed-point theorem for lower hemicontinuous correspondences into compact metrizable subsets of Hausdorff locally convex real topological vector spaces. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `TopologicalSpace.transferOpenValued_lowerSection_iff_eq_iUnion_interior`: equivalence between `TransferOpenValued` on lower sections with nonempty values and covering $X$ by the interiors of lower sections.
- `TopologicalSpace.exists_fixedPoint_of_eq_iUnion_interior_lowerSection`, `TopologicalSpace.exists_fixedPoint_of_transferOpenValued_lowerSection`: Ansari–Yao fixed-point theorem on nonempty compact convex subsets of real topological vector spaces.
- `TopologicalSpace.exists_pi_fixedPoint_of_open_subset_lowerSection`: Tarafdar's product fixed-point theorem for correspondences whose lower sections contain an open cover of the product domain.
- `TopologicalSpace.exists_pi_fixedPoint_of_lowerHemicontinuous`: Wu's product fixed-point theorem for lower hemicontinuous correspondences whose closed convex hulls lie in correspondences taking values in compact metrizable subsets of Hausdorff locally convex spaces.

**Literature-linked results**

- *theorem, exact match* — Proves the Ansari–Yao fixed-point theorem for transfer open-valued lower-section correspondences. (2 declarations; Ansari & Yao 1999; Tarafdar 1987)
- *theorem, exact match* — Proves Tarafdar's and Wu's product fixed-point theorems for open-lower-section and lower-hemicontinuous correspondences. (2 declarations; Tarafdar 1987; Wu 1997; Ansari & Yao 1999)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Yuan 1999](https://openalex.org/W2117464176), *KKM Theory and Applications in Nonlinear Analysis*; [Ansari & Yao 1999](https://doi.org/10.1017/s0004972700033116), *A fixed point theorem and its applications to a system of variational inequalities*; [Tarafdar 1987](https://doi.org/10.1016/0022-247x(87)90198-3), *A fixed point theorem equivalent to the Fan-Knaster-Kuratowski-Mazurkiewicz theorem*; [Wu 1997](https://doi.org/10.1090/s0002-9939-97-03903-8), *A new fixed point theorem and its applications*


### Metric Triangle Perimeters and Petrov's Triangle-Perimeter Contractions

`PaperLib.Topology.FixedPoint.TrianglePerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/TrianglePerimeter.lean) · 88 public theorems · 6 definitions · 872 lines

Reusable metric infrastructure for the triangle perimeter functional $p(x, y, z) = d(x, y) + d(y, z) + d(x, z)$, orbit injectivity for three-point strictly decreasing functionals, and Petrov's (2023) mappings contracting perimeters of triangles, including automatic continuity, Picard orbit convergence in the absence of periodic points of prime period $2$, the sharp cardinality bound $|\mathrm{Fix}(T)| \le 2$, collapse to Banach contractions at accumulation points and on perfect spaces, and finite three-point equilateral separating witnesses.

**Main declarations**

- `trianglePerimeter`, `trianglePerimeter_def`, `trianglePerimeter_comm_left`, `trianglePerimeter_comm_right`, `trianglePerimeter_comm_outer`, `trianglePerimeter_rotate`, `continuous_trianglePerimeter`, `trianglePerimeter_le_add_six_mul`, `tendsto_trianglePerimeter_of_tendsto`, `tendsto_trianglePerimeter_apply_of_continuousAt`: metric triangle perimeter functional and its symmetry, perturbation, and limit API.
- `iterate_ne_iterate_succ_of_not_isFixedPt`, `iterate_ne_iterate_add_two_of_not_isFixedPt_of_minimalPeriod_ne_two`, `strictAnti_triple_of_not_isFixedPt_of_minimalPeriod_ne_two`, `injective_iterate_of_strictAnti_triple`, `injective_iterate_of_not_isFixedPt_of_minimalPeriod_ne_two`: reusable three-point orbit injectivity helpers.
- `IsTrianglePerimeterContractionWith`, `IsTrianglePerimeterContraction`, `forall_trianglePerimeter_le_mul_iff_forall_dist_le_mul`, `IsTrianglePerimeterContractionWith.dist_le_mul_of_accPt`, `IsTrianglePerimeterContractionWith.continuous`, `IsTrianglePerimeterContractionWith.cauchySeq_iterate_of_not_isFixedPt`, `IsTrianglePerimeterContractionWith.exists_isFixedPt_tendsto_iterate`, `IsTrianglePerimeterContractionWith.exists_isFixedPt`, `IsTrianglePerimeterContractionWith.encard_fixedPoints_le_two`, `IsTrianglePerimeterContractionWith.ncard_fixedPoints_le_two`: Petrov's triangle-perimeter contractions and fixed-point theorem.
- `IsTrianglePerimeterContractionWith.contractingWith_of_perfectSpace`, `IsTrianglePerimeterContraction.isEdelsteinContractive_of_perfectSpace`, `EquilateralThreePoint`, `equilateralTwoFixedMap`, `equilateralPeriodTwoMap`: perfect-space collapse and equilateral separating and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Petrov's (2023) fixed-point existence theorem, cardinality &lt;= 2 bound on fixed points, and uniqueness in perfect spaces. (4 declarations; Petrov 2023; Edelstein 1962)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Petrov 2023](https://doi.org/10.1007/s11784-023-01078-4), *Fixed point theorem for mappings contracting perimeters of triangles*; [Edelstein 1962](https://doi.org/10.1112/jlms/s1-37.1.74), *On Fixed and Periodic Points Under Contractive Mappings*


### Tychonoff–Brouwer Fixed Point Theorem for Coordinate Boxes

`PaperLib.Topology.FixedPoint.TychonoffBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/TychonoffBox.lean) · 17 public theorems · 1 definitions · 288 lines

This module develops closed coordinate boxes `FixedPoint.coordBox` in arbitrary real product spaces `ι → ℝ` and proves the Tychonoff–Brouwer fixed point theorem for continuous self-maps of compact coordinate boxes by finite-dimensional Brouwer approximation and compactness.

**Main declarations**

- `FixedPoint.coordBox`, `FixedPoint.coordBox_def`, `FixedPoint.mem_coordBox_iff`, `FixedPoint.isClosed_coordBox`, `FixedPoint.isCompact_coordBox`, `FixedPoint.convex_coordBox`, `FixedPoint.coordBox_nonempty_iff`, `FixedPoint.coordBox_nonempty`: coordinate boxes in `ι → ℝ` and their topological, convexity, and nonemptiness API.
- `FixedPoint.exists_finset_fixedPt_coordBox`: simultaneous finite-coordinate fixed point inside a coordinate box via finite-dimensional Brouwer fixed point (`TauCeti.brouwerFixedPoint_compactConvex`).
- `FixedPoint.exists_fixedPt_coordBox`, `FixedPoint.exists_fixedPt_pi_Icc`: Tychonoff–Brouwer fixed point theorems for continuous self-maps of nonempty compact coordinate boxes `coordBox a b` and uniform cubes `[m, M]^ι`.
- `FixedPoint.exists_fixedPt_coordBox_shift_witness`, `FixedPoint.not_exists_fixedPt_coordBox_without_mapsTo`, `FixedPoint.not_exists_fixedPt_coordBox_without_continuousOn`, `FixedPoint.not_exists_fixedPt_pi_Ici_shift`: non-vacuity witness on `ℕ → ℝ` and sharpness counterexamples for self-mapping, continuity, and boundedness hypotheses.

**Literature-linked results**

- *theorem, exact match* — Proves the Tychonoff–Brouwer fixed-point theorem for continuous self-maps on compact coordinate boxes. (3 declarations; Tychonoff 1935; Brouwer 1911)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Engelking 1989, *General Topology*; [Tychonoff 1935](https://doi.org/10.1007/bf01472256), *Ein Fixpunktsatz*; [Brouwer 1911](https://doi.org/10.1007/bf01456931), *Über Abbildung von Mannigfaltigkeiten*


### Wardowski Functions and Wardowski's Fixed-Point Theorem

`PaperLib.Topology.FixedPoint.Wardowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/Wardowski.lean) · 84 public theorems · 9 definitions · 839 lines

This module develops Wardowski's auxiliary function family $\mathcal{F}$ on $(0, \infty)$, canonical logarithmic and reciprocal-root Wardowski models alongside elementary counterexamples, single-valued Wardowski $F$-contractions on pseudometric and metric spaces, the bridge from Banach's `ContractingWith` to logarithmic $F$-contractions, and Wardowski's fixed-point and global Picard convergence theorem on nonempty complete metric spaces.

**Main declarations**

- `IsWardowskiFunction`, `isWardowskiFunction_iff_tendsto_nhdsWithin`: Wardowski's family $\mathcal{F}$ on $(0, \infty)$, equivalence with strict monotonicity plus punctured right-hand divergence to $-\infty$ and sublinear power-scaling decay, congruence on $(0, \infty)$, and comparison lemmas.
- `wardowskiF1`, `wardowskiF2`, `wardowskiF3`, `wardowskiF4`: canonical Wardowski functions $x \mapsto \ln x$, $x \mapsto \ln x + x$, $x \mapsto -1/\sqrt{x}$, and $x \mapsto \ln(x^2 + x)$, together with non-Wardowski witnesses (`id`, constants, `Real.exp`).
- `IsFContractionWith`, `IsFContraction`, `ContractingWith.isFContractionWith_log`, `ContractingWith.isFContraction_log`: single-valued Wardowski $F$-contractions on pseudometric and metric spaces, continuity, fixed-point uniqueness, and the Banach contraction bridge.
- `IsFContractionWith.cauchySeq_iterate`, `IsFContractionWith.existsUnique_fixedPt`, `IsFContraction.existsUnique_fixedPt`, `IsFContraction.fixedPoint`, `IsFContraction.tendsto_iterate`: Wardowski's fixed-point theorem, global Picard convergence, and nontrivial witnesses on $\mathbb{R}$.

**Literature-linked results**

- *theorem, exact match* — Proves Wardowski's (2012) fixed-point theorem and global Picard orbit convergence. (4 declarations; Wardowski 2012)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Wardowski 2012](https://doi.org/10.1186/1687-1812-2012-94), *Fixed points of a new type of contractive mappings in complete metric spaces*


### Jungck Weakly Compatible Pairs, Rhoades Weak Contractions, and Beg–Abbas Common Fixed Points

`PaperLib.Topology.FixedPoint.WeakContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/WeakContraction.lean) · 84 public theorems · 9 definitions · 807 lines

This module develops Jungck's weak compatibility for pairs of self-mappings, the Alber–Guerre- Delabrière / Rhoades control function class $\Psi$ (`IsWeakContractionFun`) with its sequence convergence and Cauchy extraction lemmas, Rhoades's weakly contractive mappings on subsets and global metric spaces together with Rhoades's rational non-Banach witness on $[0, \infty)$, and the Beg–Abbas fixed-point theorem for weakly contractive and weakly compatible pairs of self-mappings.

**Main declarations**

- `Function.WeaklyCompatible`, `Function.WeaklyCompatible.restrict`: Jungck's weak compatibility condition, symmetry, identity laws, relation to `Function.Commute`, and invariant-subset restriction.
- `IsWeakContractionFun`, `IsWeakContractionFun.antitone_and_tendsto_zero_of_le_sub`, `IsWeakContractionFun.cauchySeq_of_dist_succ_le_sub`: control functions $\psi : \mathbb{R} \to \mathbb{R}$ continuous, monotone, positive on $(0, \infty)$, vanishing at $0$, and diverging to $\infty$, with canonical models (`c * t`, `t ^ 2 / (1 + t)`) and negative witnesses (`0`, `1`, `min t 1`).
- `IsWeaklyContractiveOn`, `IsWeaklyContractive`, `ContractingWith.isWeaklyContractive`, `IsWeaklyContractive.existsUnique_fixedPt`, `IsWeaklyContractive.fixedPoint`, `IsWeaklyContractive.tendsto_iterate`, `IsWeaklyContractiveOn.existsUnique_fixedPt`, `rhoadesRationalMap`: Rhoades's weakly contractive fixed-point principle on complete metric spaces and complete subsets, plus the non-Banach witness $x \mapsto x / (1 + x)$ on $[0, \infty)$.
- `IsWeaklyContractiveWrt`, `IsWeaklyContractiveWrt.existsUnique_commonFixedPt`, `absDivDoubleMap`, `doubleAbsMap`, `exists_nontrivial_isWeaklyContractiveWrt_commonFixedPt`: Beg–Abbas weakly contractive pairs, existence and uniqueness of a common fixed point under weak compatibility and range completeness, and a concrete nontrivial non-commuting witness.

**Literature-linked results**

- *theorem, exact match* — Proves Rhoades's weakly contractive fixed-point theorem and Beg–Abbas's common fixed-point theorem. (4 declarations; Rhoades 2001; Beg & Abbas 2006; Alber & Guerre-Delabriere 1997)

**Sources**: [Berinde 2007](https://doi.org/10.1007/978-3-540-72234-2), *Iterative Approximation of Fixed Points*; [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Alber & Guerre-Delabriere 1997](https://doi.org/10.1007/978-3-0348-8910-0_2), *Principle of Weakly Contractive Maps in Hilbert Spaces*; [Rhoades 2001](https://doi.org/10.1016/s0362-546x(01)00388-1), *Some theorems on weakly contractive maps*; [Beg & Abbas 2006](https://doi.org/10.1155/fpta/2006/74503), *Coincidence point and invariant approximation for mappings satisfying generalized weak contractive condition*


### Sankar Raj's $P$-Property, Weak $P$-Property, and Proximal Limit Extraction

`PaperLib.Topology.FixedPoint.WeakPProperty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/WeakPProperty.lean) · 26 public theorems · 2 definitions · 409 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module extends `PaperLib.Topology.FixedPoint.BestProximity` with:

1. **Sankar Raj's $P$-property and Zhang--Su--Cheng's weak $P$-property**: `Metric.HasPProperty` and `Metric.HasWeakPProperty` on pairs of subsets $(A, B)$ in a pseudometric space, their proximal-subset nonemptiness and distance comparison APIs, the implication `HasPProperty → HasWeakPProperty`, and self-pair instances on metric spaces.
2. **Approximate compactness limit extraction**: closedness-to-approximate-compactness criterion and sequential proximal limit membership lemmas `Metric.IsApproximativelyCompactWRT.exists_mem_proximalSubset_of_tendsto` and `Metric.IsApproximativelyCompactWRT.exists_mem_proximalSubset_right_of_tendsto`.
3. **Interval and discrete witnesses on $\mathbb{R}$**: concrete examples verifying the $P$-property on $([0, 1], [2, 3])$, refuting the weak $P$-property on $(\{-1, 1\}, \{0\})$, and strictly separating `HasWeakPProperty` from `HasPProperty` on $(\{0\}, \{-1, 1\})$.

**Main definitions**

- `Metric.HasPProperty`: Sankar Raj's $P$-property for a pair of subsets $(A, B)$ in a pseudometric space.
- `Metric.HasWeakPProperty`: Zhang--Su--Cheng's weak $P$-property for a pair of subsets $(A, B)$ in a pseudometric space.

**Main results**

- `Metric.hasPProperty_def`, `Metric.hasPProperty_iff`, `Metric.HasPProperty.nonempty_proximalSubset`, `Metric.HasPProperty.nonempty_proximalSubset_right`, `Metric.HasPProperty.dist_eq`, `Metric.hasPProperty_self`: characterization and basic API for `Metric.HasPProperty`.
- `Metric.hasWeakPProperty_def`, `Metric.hasWeakPProperty_iff`, `Metric.HasWeakPProperty.nonempty_proximalSubset`, `Metric.HasWeakPProperty.nonempty_proximalSubset_right`, `Metric.HasPProperty.hasWeakPProperty`, `Metric.HasWeakPProperty.dist_le`, `Metric.hasWeakPProperty_self`: characterization, implication from the $P$-property, and basic API for `Metric.HasWeakPProperty`.
- `IsClosed.isApproximativelyCompactWRT_of_subseq`, `Metric.IsApproximativelyCompactWRT.exists_mem_proximalSubset_of_tendsto`, `Metric.IsApproximativelyCompactWRT.exists_mem_proximalSubset_right_of_tendsto`: closed subsequence equivalence and proximal-subset limit extraction under approximate compactness.
- `Metric.proximalSubset_Icc_zero_one_two_three`, `Metric.proximalSubset_Icc_two_three_zero_one`, `Metric.hasPProperty_Icc_zero_one_two_three`, `Metric.hasWeakPProperty_Icc_zero_one_two_three`, `Metric.setInfDist_pair_neg_one_one_singleton_zero`, `Metric.not_hasWeakPProperty_pair_neg_one_one_singleton_zero`, `Metric.not_hasPProperty_pair_neg_one_one_singleton_zero`, `Metric.setInfDist_singleton_zero_pair_neg_one_one`, `Metric.hasWeakPProperty_singleton_zero_pair_neg_one_one`, `Metric.not_hasPProperty_singleton_zero_pair_neg_one_one`: concrete witnesses and strict separation between `Metric.HasWeakPProperty` and `Metric.HasPProperty`.

**Literature-linked results**

- *theorem, close match* — Proves proximal limit extraction under approximate compactness. (2 declarations; Eldred & Veeramani 2006; Sankar Raj 2011; Suzuki 2013)

**Sources**: [Goebel & Kirk 1990](https://doi.org/10.1017/cbo9780511526152), *Topics in Metric Fixed Point Theory*; [Agarwal, Meehan & O'Regan 2001](https://doi.org/10.1017/cbo9780511543005), *Fixed Point Theory and Applications*; [Sankar Raj 2011](https://doi.org/10.1016/j.na.2011.04.052), *A best proximity point theorem for weakly contractive non-self-mappings*; [Suzuki 2013](https://doi.org/10.1186/1687-1812-2013-259), *The existence of best proximity points with the weak P-property*; [Abkar & Gabeleh 2013](https://doi.org/10.1155/2013/189567), *A Note on Some Best Proximity Point Theorems Proved under P-Property*; [Eldred & Veeramani 2006](https://doi.org/10.1016/j.jmaa.2005.10.081), *Existence and convergence of best proximity points*


### Michael's Compact-Metrizable Selection, Wu's Fixed-Point Theorem, and Reich's Conjecture

`PaperLib.Topology.FixedPoint.WuFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/FixedPoint/WuFixedPoint.lean) · 18 public theorems · 4 definitions · 1,083 lines

Flags: states conjecture(s)

This module develops lower-hemicontinuous convex-hull selection and fixed-point infrastructure in locally convex real topological vector spaces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Paracompactness and normality of convex hulls of compact sets**: for every compact subset $D \subseteq E$ of a real topological vector space $E$, $\mathrm{conv}(D)$ is $\sigma$-compact, and its subspace is therefore Lindelöf, paracompact, and normal.
2. **Lower hemicontinuity permanence**: `LowerHemicontinuous` and `LowerHemicontinuousOn` are preserved under pointwise topological closure and pointwise real convex hull.
3. **Michael's continuous selection theorem into compact metrizable subsets**: any lower hemicontinuous correspondence from a paracompact Hausdorff space $Z$ (or a paracompact Hausdorff subset $K \subseteq Z$) with nonempty closed convex values contained in a compact metrizable subset $D_0 \subseteq E$ of a locally convex real topological vector space $E$ admits a continuous selection.
4. **Xian Wu's collective fixed-point theorem (1997)**: on an arbitrary product $X = \prod_{i \in I} X_i$ of convex subsets of Hausdorff locally convex real topological vector spaces with nonempty compact metrizable subsets $D_i \subseteq X_i$, lower hemicontinuous correspondences $S_i$ and correspondences $T_i$ with $\overline{\mathrm{conv}}(S_i(x)) \subseteq T_i(x) \subseteq D_i$ admit a collective fixed point $\bar{x} \in \prod_{i \in I} D_i$ satisfying $\bar{x}_i \in T_i(\bar{x})$ for all $i \in I$.
5. **Reich's 1976 lower semicontinuous fixed-point conjecture**: states `ReichLSCFixedPointConjecture` as a `Prop`, proves the metrizable case unconditionally via Michael selection and Tychonoff's theorem, and provides a non-compact positive Wu witness on $\mathbb{R}$ together with a sharpness counterexample on $\{-1, 1\} \subseteq \mathbb{R}$.

**Main definitions**

- `ReichLSCFixedPointConjecture`: Reich's 1976 lower semicontinuous fixed-point conjecture for nonempty compact convex subsets of Hausdorff locally convex real topological vector spaces.
- `wuPositiveWitnessS`, `wuPositiveWitnessT`: non-compact two-point correspondence on $\mathbb{R}$ and its closed convex hull.
- `wuSharpnessWitnessS`: lower hemicontinuous correspondence in $\{-1, 1\}$ without a fixed point, showing necessity of the closed-convex-hull hypothesis.

**Main results**

- `isSigmaCompact_convexHull_of_isCompact`, `paracompactSpace_subtype_convexHull_of_isCompact`, `normalSpace_subtype_convexHull_of_isCompact`: $\sigma$-compactness, paracompactness, and normality of convex hulls of compact sets in real topological vector spaces.
- `LowerHemicontinuousOn.closure`, `LowerHemicontinuous.closure`, `LowerHemicontinuousOn.convexHull`, `LowerHemicontinuous.convexHull`: stability of lower hemicontinuity under closure and convex hull.
- `exists_continuous_approx_selection_of_paracompactSpace`, `exists_continuous_selection_of_lowerHemicontinuous_isCompact_metrizable`, `exists_continuousOn_selection_of_lowerHemicontinuousOn_isCompact_metrizable`: Michael's approximate and exact continuous selection theorems into compact metrizable convex-hull targets.
- `exists_isFixedPt_of_continuousOn_mapsTo_isCompact`, `metrizableSpace_component_of_metrizableSpace_pi`, `exists_forall_mem_of_lowerHemicontinuousOn_isCompact_metrizable`: compact-range Tychonoff fixed-point lemma, product-to-factor metrizability transfer, and Wu's collective fixed-point theorem.
- `reichLSCFixedPointConjecture_def`, `reichLSCFixedPointConjecture_iff`, `exists_isKakutaniFixedPtOn_of_lowerHemicontinuousOn_isCompact_metrizable`, `exists_wuPositiveWitness_fixedPt`, `not_exists_wuSharpnessWitness_fixedPt`: Reich's 1976 conjecture characterization, unconditional metrizable theorem, and non-compact positive and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Michael's approximate and exact continuous selection theorems into compact metrizable convex sets. (3 declarations; Michael 1956; Granas & Dugundji 2003)
- *theorem, exact match* — Proves Xian Wu's (1997) collective fixed-point theorem and the compact metrizable case of Reich's conjecture. (2 declarations; Wu 1997; Michael 1956)
- *conjecture, exact match* — Formulates Reich's 1976 lower semicontinuous fixed-point conjecture for compact convex sets in Hausdorff locally convex spaces. (1 declaration; Reich 1976; Park 1993; Azé & Corvellec 2019)

**Sources**: [Granas & Dugundji 2003](https://doi.org/10.1007/978-0-387-21593-8), *Fixed Point Theory*; [Bourbaki 1987](https://doi.org/10.1007/978-3-642-61715-7), *Topological Vector Spaces. Chapters 1–5*; Engelking 1989, *General Topology*; [Michael 1956](https://doi.org/10.2307/1969615), *Continuous Selections. I*; [Wu 1997](https://doi.org/10.1090/s0002-9939-97-03903-8), *A new fixed point theorem and its applications*; [Reich 1976](https://doi.org/10.1080/00029890.1976.11994096), *The Fixed Point Property for Non-Expansive Mappings*; [Park 1993](https://doi.org/10.1006/jmaa.1993.1126), *Some Remarks on Fixed Points of Lower Semicontinuous Multifunctions*; [Azé & Corvellec 2019](https://doi.org/10.1007/s10013-019-00334-w), *A Contribution to Reich’s Conjecture*


