# Enumerative

Area `PaperLib.AlgebraicGeometry.Enumerative` of DeepMind's PaperLib: 24 modules, 1,401 public theorems, 215 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GromovWitten/GiventalAction` | 63 | Givental--Teleman Semisimple CohFT Graph-Sum Action and Gauge Rescaling |
| `GromovWitten/KontsevichRecursion` | 65 | Kontsevich's Rational Plane Curve Recursion from the $\mathbb{P}^2$ WDVV Equations |
| `GromovWitten/MixedKappaPsi` | 56 | Mixed $\kappa_1$--$\psi$ Correlators, Shifted Amplitudes, and Positive Kernel Recursions |
| `GromovWitten/PotentialRing` | 59 | Gromov–Witten Prepotentials, the WDVV Equations, and Quantum Cohomology |
| `GromovWitten/QuantumProjectiveLine` | 63 | Classical Cubic Prepotentials and Quantum Cohomology of the Projective Line |
| `GromovWitten/VirtualDimension` | 92 | Virtual Dimension Calculus, Nodal Boundary Defects, and Genus-Zero Descendants |
| `GromovWitten/WittenKontsevich` | 29 | Higher-Genus Witten--Kontsevich Descendant Correlators and the DVV Recursion |
| `HankelDeterminant` | 55 | Hankel Porteous Determinants, Unitriangular Twist Invariance, and Toeplitz Duality |
| `KontsevichFormula` | 24 | Kontsevich's Rational Plane Curve Recursion and WDVV Theorem for `ℙ²` |
| `LineSchubertDegree` | 61 | Plücker Degrees of Schubert Cycles and Line Grassmannian Binomial Formulas |
| `OliveiraCatalan` | 43 | Two-Row Grassmannian Schubert Calculus and Oliveira's Alternating Catalan Formula |
| `PfaffianDegree` | 53 | Staircase Young Diagrams and the Harris–Tu Skew-Symmetric Pfaffian Degree Formula |
| `PlaneCurve` | 77 | Plücker Dual Curve Formulas, Blowup Segre Integrals, and Steiner's $3264$ Conics |
| `PorteousFormula` | 34 | Thom–Porteous Degeneracy Classes, Kempf–Laksov Pushforward, and Catalan Pencils |
| `QuantumCohomology` | 29 | Genus-Zero `ψ`-Classes, Virtual Dimensions, and WDVV Quantum Products |
| `QuantumKTheory/AdamsCycleTrace` | 100 | Adams Operations, Filtered λ-Algebras, Cycle-Index Traces, and Unipotent Horn Expansions |
| `QuantumKTheory/CyclotomicFraction` | 32 | Cyclotomic Partial Fractions, Root-of-Unity Evaluations, and Shifted Pole Projections |
| `QuantumKTheory/GenusZeroCorrelator` | 65 | Genus-Zero K-Theoretic Correlators and Formal Lagrange Inversion |
| `QuantumKTheory/MatrixSeriesInversion` | 37 | Matrix Formal Power Series Coefficient Extraction and Neumann Series Inversion |
| `QuantumKTheory/OrdinaryJFunction` | 24 | Exact Ordinary Genus-Zero K-Theoretic J-Function and Two-Way Range Theorem |
| `QuantumKTheory/RatFuncPolarization` | 110 | Rational Function Polarization, Localizations, and Adams Automorphisms |
| `QuantumKTheory/SymplecticLoop` | 99 | Givental Symplectic Loop Space for Quantum K-Theory |
| `SchubertDegree` | 33 | Grassmannian Plücker Degrees, Catalan Line Counts, and Lines on Hypersurfaces |
| `WDVVFrobeniusPotential/FrobeniusDubrovinConnection` | 98 | Graded WDVV Equations, Dubrovin Pencil Connection, and Quasihomogeneity |

### Givental--Teleman Semisimple CohFT Graph-Sum Action and Gauge Rescaling

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.GiventalAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/GiventalAction.lean) · 63 public theorems · 19 definitions · 1,359 lines

Formalization of the Givental--Teleman graph-sum action on semisimple cohomological field theories over an arbitrary commutative $\mathbb{Q}$-algebra `R`, finite semisimple basis index type `B`, and finite marking index type `ι`, following (`\label{sec:ag-gw-givental-action}`).

**Main declarations**

- `PaperLib.AlgebraicGeometry.GiventalFlag`, `PaperLib.AlgebraicGeometry.giventalFlagVertex`, `PaperLib.AlgebraicGeometry.vertexFlags`, `PaperLib.AlgebraicGeometry.vertexModuliDim`, `PaperLib.AlgebraicGeometry.card_vertexFlags`, `PaperLib.AlgebraicGeometry.sum_card_vertexFlags`, `PaperLib.AlgebraicGeometry.sum_eulerChar_eq`, `PaperLib.AlgebraicGeometry.sum_moduliDim_add_card_edge`, `PaperLib.AlgebraicGeometry.sum_vertexModuliDim_add_card_edge`, `PaperLib.AlgebraicGeometry.sum_vertexEulerChar_of_isStable`, `PaperLib.AlgebraicGeometry.card_halfEdgeAut_eq_one_of_card_vertex_eq_one_of_card_edge_eq_zero`
- `PaperLib.AlgebraicGeometry.IsSymplecticRMatrix`, `PaperLib.AlgebraicGeometry.giventalEdgeCoeff`, `PaperLib.AlgebraicGeometry.giventalEdgeSeries`, `PaperLib.AlgebraicGeometry.giventalEdgeCoeff_mul_add_coeff`, `PaperLib.AlgebraicGeometry.giventalEdgeSeries_mul_add`, `PaperLib.AlgebraicGeometry.giventalEdgeCoeff_symm`, `PaperLib.AlgebraicGeometry.map_giventalEdgeCoeff`
- `PaperLib.AlgebraicGeometry.GiventalAction`, `PaperLib.AlgebraicGeometry.GiventalAction.map`, `PaperLib.AlgebraicGeometry.GiventalAction.ofRMatrix`, `PaperLib.AlgebraicGeometry.giventalVertexContTrunc`, `PaperLib.AlgebraicGeometry.giventalVertexCont`, `PaperLib.AlgebraicGeometry.giventalVertexCont_eq_trunc`, `PaperLib.AlgebraicGeometry.giventalVertexCont_eq_zero_of_sum_gt`, `PaperLib.AlgebraicGeometry.giventalVertexCont_eq_zero_of_unstable`, `PaperLib.AlgebraicGeometry.giventalFlagBox`, `PaperLib.AlgebraicGeometry.giventalGraphFlagCont`, `PaperLib.AlgebraicGeometry.giventalGraphFlagSupport_finite`, `PaperLib.AlgebraicGeometry.giventalGraphCont`, `PaperLib.AlgebraicGeometry.giventalGraphCont_eq_of_le`, `PaperLib.AlgebraicGeometry.giventalGraphCont_eq_of_uniform_bound`, `PaperLib.AlgebraicGeometry.giventalGraphCont_of_not_isStable`, `PaperLib.AlgebraicGeometry.giventalSumGraphCont`
- `PaperLib.AlgebraicGeometry.map_giventalGraphCont`, `PaperLib.AlgebraicGeometry.map_giventalSumGraphCont`, `PaperLib.AlgebraicGeometry.giventalGraphCont_eq_of_iso`, `PaperLib.AlgebraicGeometry.giventalSumGraphCont_eq_of_iso`, `PaperLib.AlgebraicGeometry.mul_pow_giventalVertexCont_rescale`, `PaperLib.AlgebraicGeometry.giventalGraphFlagCont_rescale`, `PaperLib.AlgebraicGeometry.giventalGraphCont_rescale`, `PaperLib.AlgebraicGeometry.giventalSumGraphCont_rescale`, `PaperLib.AlgebraicGeometry.giventalGraphCont_rescale_of_sq_eq_neg_one`, `PaperLib.AlgebraicGeometry.giventalGraphCont_mem_subalgebra`, `PaperLib.AlgebraicGeometry.giventalSumGraphCont_mem_subalgebra`, `PaperLib.AlgebraicGeometry.giventalGraphCont_singleVertex_zero_three`, `PaperLib.AlgebraicGeometry.giventalGraphCont_singleVertex_one_one`

**Sources**: [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Givental 2001](https://doi.org/10.17323/1609-4514-2001-1-4-551-568), *Gromov-Witten Invariants and Quantization of Quadratic Hamiltonians*; [Teleman 2011](https://doi.org/10.1007/s00222-011-0352-5), *The structure of 2D semi-simple field theories*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Dubrovin 1996](https://doi.org/10.1007/bfb0094793), *Geometry of 2D topological field theories*


### Kontsevich's Rational Plane Curve Recursion from the $\mathbb{P}^2$ WDVV Equations

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.KontsevichRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/KontsevichRecursion.lean) · 65 public theorems · 9 definitions · 1,021 lines

On $\mathbb{P}^2$ with basis $(1, H, H^2)$, coordinates $(t_0, t_1, t_2)$ on `Fin 3`, and anti-diagonal Poincaré pairing $\eta_{\mathbb{P}^2}$, the genus-zero Gromov–Witten prepotential is $\Phi_F = \frac{1}{2} t_0^2 t_2 + \frac{1}{2} t_0 t_1^2 + F(t_1, t_2)$, with quantum series $F_a(t_1, t_2) = \sum_{d = 1}^\infty a_d \exp(d t_1) \frac{t_2^{3d - 1}}{(3d - 1)!}$. We formalize Kontsevich's PDE operator $\mathcal{W}$, quadratic weight $K(d_1, d_2)$, curve counts $N_d$ ($N_1, \dots, N_6$, quartic cancellation, positivity, $((d - 1)!)^2$ growth), and the two-way equivalence between the $81$ WDVV equations on $\mathbb{P}^2$, $\mathcal{W}(F) = 0$, and Kontsevich's degree recursion.

**Main declarations**

- `PaperLib.AlgebraicGeometry.kontsevichWDVVOp`, `PaperLib.AlgebraicGeometry.kontsevichWeight`, `PaperLib.AlgebraicGeometry.kontsevichCurveCount`: Kontsevich–WDVV PDE operator, quadratic weight $K(d_1, d_2) \in \mathbb{Z}$, and rational plane curve counts $N_d \in \mathbb{Z}$.
- `PaperLib.AlgebraicGeometry.kontsevichWeight_add_symm_mul_factorial`, `PaperLib.AlgebraicGeometry.two_le_kontsevichWeight_add_symm`, `PaperLib.AlgebraicGeometry.one_le_kontsevichCurveCount`, `PaperLib.AlgebraicGeometry.kontsevichCurveCount_lt_succ`, `PaperLib.AlgebraicGeometry.factorial_sq_le_kontsevichCurveCount`: quartic cancellation, kernel positivity, positivity, strict monotonicity, and $((d - 1)!)^2$ growth (with $N_2, \dots, N_6$).
- `PaperLib.AlgebraicGeometry.p2PoincareMetric`, `PaperLib.AlgebraicGeometry.isPoincareMetric_p2PoincareMetric`, `PaperLib.AlgebraicGeometry.p2Prepotential`, `PaperLib.AlgebraicGeometry.satisfiesFlatIdentity_p2Prepotential`, `PaperLib.AlgebraicGeometry.satisfiesWDVV_p2Prepotential_iff`: $\mathbb{P}^2$ metric, prepotential, flat identity, and 81-equation `SatisfiesWDVV` equivalence with `kontsevichWDVVOp F = 0`.
- `PaperLib.AlgebraicGeometry.p2QuantumSeries`, `PaperLib.AlgebraicGeometry.coeff_kontsevichWDVVOp_p2QuantumSeries`, `PaperLib.AlgebraicGeometry.kontsevichWDVVOp_p2QuantumSeries_eq_zero_iff`, `PaperLib.AlgebraicGeometry.p2Prepotential_p2QuantumSeries_wdvv_iff`, `PaperLib.AlgebraicGeometry.kontsevichWDVVOp_p2QuantumSeries_kontsevichCurveCount`, `PaperLib.AlgebraicGeometry.kontsevichWDVVOp_p2QuantumSeries_const_one_ne_zero`: quantum generating series, two-way recurrence equivalence, uniqueness under $a_1 = 1$, and witnesses.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*


### Mixed $\kappa_1$--$\psi$ Correlators, Shifted Amplitudes, and Positive Kernel Recursions

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.MixedKappaPsi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/MixedKappaPsi.lean) · 56 public theorems · 7 definitions · 1,150 lines

This module builds the combinatorial and algebraic framework connecting higher-genus Witten--Kontsevich pure-$\psi$ descendant correlators to normalized correlators, shifted amplitudes along general background weights, positive kernel recursions, and mixed $\kappa_1$--$\psi$ Weil--Petersson intersection brackets. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`wittenKontsevichPsi_nonneg`, `wittenKontsevichWeightedPsi`, `wittenKontsevichWeightedPsi_def`, `wittenKontsevichWeightedPsi_nonneg`, `wittenKontsevichWeightedPsi_of_unstable`, `wittenKontsevichWeightedPsi_of_sum_ne`, `wittenKontsevichWeightedPsi_zero_three`, `wittenKontsevichWeightedPsi_one_one`, `wittenKontsevichWeightedPsi_cons_zero`, `wittenKontsevichWeightedPsi_cons_one`, `wittenKontsevichNormPsi`, `wittenKontsevichNormPsi_def`, `wittenKontsevichNormPsi_eq_weighted`, `wittenKontsevichNormPsi_nonneg`, `wittenKontsevichNormPsi_of_unstable`, `wittenKontsevichNormPsi_of_sum_ne`, `wittenKontsevichNormPsi_zero_three`, `wittenKontsevichNormPsi_one_one`, `wittenKontsevichNormPsi_two_four`, `wittenKontsevichNormPsi_two_two_two`, `wittenKontsevichNormPsiFun`, `wittenKontsevichNormPsiFun_def`, `wittenKontsevichNormPsiFun_of_unstable`, `wittenKontsevichNormPsiFun_of_sum_ne`, `wittenKontsevichNormPsiFun_comp_equiv`, `shiftedPsiAmplitude`, `shiftedPsiAmplitude_def`, `shiftedPsiAmplitude_of_unstable`, `shiftedPsiAmplitude_of_sum_gt`, `shiftedPsiAmplitude_nonneg`, `shiftedPsiAmplitude_of_sum_eq`, `shiftedPsiAmplitude_zero_three`, `shiftedPsiAmplitude_one_one_one`, `shiftedPsiAmplitude_one_one_zero`, `listSubseq`, `listSubseq_def`, `length_listSubseq`, `listSubseq_empty`, `listSubseq_nil`, `sum_listSubseq_add_compl` …

**Sources**: [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Kaufmann, Manin & Zagier 1996](https://doi.org/10.1007/bf02101297), *Higher Weil–Petersson volumes of moduli spaces of stable n-pointed curves*; [Liu & Xu 2008](https://doi.org/10.1093/imrn/rnn148), *Recursion Formulae of Higher Weil-Petersson Volumes*; [Faber 1999](https://doi.org/10.1007/978-3-322-90172-9_6), *A Conjectural Description of the Tautological Ring of the Moduli Space of Curves*; [Looijenga 1995](https://doi.org/10.1007/bf01884306), *On the tautological ring of ℳ g*; [Kontsevich 1992](https://doi.org/10.1007/bf02099526), *Intersection theory on the moduli space of curves and the matrix airy function*; [Dijkgraaf, Verlinde & Verlinde 1991](https://doi.org/10.1016/0550-3213(91)90199-8), *Loop equations and Virasoro constraints in non-perturbative two-dimensional quantum gravity*


### Gromov–Witten Prepotentials, the WDVV Equations, and Quantum Cohomology

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.PotentialRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/PotentialRing.lean) · 59 public theorems · 10 definitions · 909 lines

This module formalizes Dubrovin's Frobenius-manifold prepotential calculus and the Kontsevich–Manin algebraic structure of genus-zero quantum cohomology over multivariate formal power series rings `MvPowerSeries B R`.

**Main declarations**

- `PaperLib.MvPowerSeries.pderiv_comm`: formal partial derivations on `MvPowerSeries σ R` commute pairwise over any commutative semiring `R`.
- `PaperLib.AlgebraicGeometry.gwThirdDeriv`, `PaperLib.AlgebraicGeometry.gwThirdDeriv_X_mul_X_mul_X`, `PaperLib.AlgebraicGeometry.IsPoincareMetric`, `PaperLib.AlgebraicGeometry.poincarePairing`, `PaperLib.AlgebraicGeometry.gwStructureConst`, `PaperLib.AlgebraicGeometry.quantumMul`, `PaperLib.AlgebraicGeometry.SatisfiesWDVV`, `PaperLib.AlgebraicGeometry.satisfiesWDVV_zero`, `PaperLib.AlgebraicGeometry.SatisfiesFlatIdentity`: third-derivative tensors, Poincaré metrics and pairings, quantum structure constants and product, and the WDVV and flat-identity PDE predicates.
- `PaperLib.AlgebraicGeometry.quantumMul_comm`, `PaperLib.AlgebraicGeometry.poincarePairing_quantumMul_single`, `PaperLib.AlgebraicGeometry.poincarePairing_quantumMul_assoc`, `PaperLib.AlgebraicGeometry.quantumMul_assoc_iff_satisfiesWDVV`, `PaperLib.AlgebraicGeometry.quantumMul_assoc_iff_single`, `PaperLib.AlgebraicGeometry.quantumMul_left_id_iff_satisfiesFlatIdentity`, `PaperLib.AlgebraicGeometry.quantumMul_id_iff_satisfiesFlatIdentity`: commutativity, Frobenius invariance, and two-way WDVV associativity and flat-identity equivalences.
- `PaperLib.AlgebraicGeometry.QuantumCohomology`, `PaperLib.AlgebraicGeometry.QuantumCohomology.nontrivial`, `PaperLib.AlgebraicGeometry.gwFrobeniusFunctional`, `PaperLib.AlgebraicGeometry.isSymmetricFrobeniusFunctional_gwFrobeniusFunctional`: bundled quantum cohomology commutative algebra, nontriviality witness, and `TauCeti` symmetric Frobenius functional.
- `PaperLib.AlgebraicGeometry.nonAssocPrepotential`, `PaperLib.AlgebraicGeometry.not_satisfiesWDVV_nonAssocPrepotential`, `PaperLib.AlgebraicGeometry.not_assoc_quantumMul_nonAssocPrepotential`: explicit separating witness on `Fin 2` over `ℚ` failing WDVV and associativity.

**Sources**: [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Dubrovin 1996](https://doi.org/10.1007/bfb0094793), *Geometry of 2D topological field theories*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*


### Classical Cubic Prepotentials and Quantum Cohomology of the Projective Line

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.QuantumProjectiveLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/QuantumProjectiveLine.lean) · 63 public theorems · 12 definitions · 776 lines

This module instantiates the Gromov–Witten prepotential and WDVV framework from `PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.PotentialRing` on classical cubic prepotentials and on the big and small quantum cohomology algebras of the projective line $\mathbb{P}^1$.

**Main declarations**

- `PaperLib.MvPowerSeries.expVar`, `PaperLib.MvPowerSeries.coeff_expVar`, `PaperLib.MvPowerSeries.pderiv_expVar_self`, `PaperLib.MvPowerSeries.pderiv_expVar_of_ne`: formal exponential series $\exp(t_i)$ in `MvPowerSeries B R` over a `ℚ`-algebra `R` and its formal partial derivatives.
- `PaperLib.AlgebraicGeometry.classicalCubicPotential`, `PaperLib.AlgebraicGeometry.gwThirdDeriv_classicalCubicPotential`, `PaperLib.AlgebraicGeometry.gwStructureConst_classicalCubicPotential`, `PaperLib.AlgebraicGeometry.satisfiesWDVV_classicalCubicPotential`, `PaperLib.AlgebraicGeometry.satisfiesFlatIdentity_classicalCubicPotential`: classical cubic prepotential and recovery of classical Frobenius-algebra structure constants, WDVV, and flat identity.
- `PaperLib.AlgebraicGeometry.p1PoincareMetric`, `PaperLib.AlgebraicGeometry.isPoincareMetric_p1PoincareMetric`, `PaperLib.AlgebraicGeometry.p1BigPrepotential`, `PaperLib.AlgebraicGeometry.satisfiesFlatIdentity_p1BigPrepotential`, `PaperLib.AlgebraicGeometry.quantumMul_p1BigPrepotential_one_one`, `PaperLib.AlgebraicGeometry.satisfiesWDVV_p1BigPrepotential`: anti-diagonal Poincaré metric and big quantum prepotential of $\mathbb{P}^1$ over a `ℚ`-algebra `R`.
- `PaperLib.AlgebraicGeometry.SmallQuantumP1`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.nontrivial`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.isSymmetricFrobeniusFunctional_traceFunctional`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.quotientAlgEquiv`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.not_isReduced_rat_zero`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.isReduced_rat_one`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.idempotentPos`, `PaperLib.AlgebraicGeometry.SmallQuantumP1.idempotentNeg`: small quantum cohomology algebra of $\mathbb{P}^1$, nontriviality witness, symmetric Frobenius trace, polynomial quotient presentation $R[X]/(X^2 - q) \simeq_R (R^2, \star_q)$, and reducedness / idempotent contrast at $q = 0$ vs. $q = 1$.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Dubrovin 1996](https://doi.org/10.1007/bfb0094793), *Geometry of 2D topological field theories*; [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*


### Virtual Dimension Calculus, Nodal Boundary Defects, and Genus-Zero Descendants

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.VirtualDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/VirtualDimension.lean) · 92 public theorems · 8 definitions · 990 lines

This module formalizes the expected and dual-graph virtual dimension calculus of prestable maps in Gromov--Witten theory, exact boundary codimension defect identities across clutching, self-gluing, partial normalization, marked-point forgetting, and map-aware stabilization, Calabi--Yau threefold rigidity, and Witten's genus-zero string, dilaton, and multinomial theorems for gravitational $\psi$-class descendant correlators on $\overline{\mathcal{M}}_{0,n}$, following:

1. **Expected and graph virtual dimensions (`\label{def:ag-gw-virtual-dim}`)**: `PaperLib.AlgebraicGeometry.expectedVirtualDim`, `PaperLib.DualGraph.DegreeDecoration.virtualDim`, `PaperLib.DualGraph.DegreeDecoration.reindex`, and `PaperLib.AlgebraicGeometry.IsCalabiYauThreeIndex`.
2. **Boundary defect laws, stabilization invariance, and Calabi--Yau rigidity (`\label{thm:ag-gw-graph-boundary-vdim}`)**: point target and two-way Calabi--Yau characterizations, external clutching and self-clutching diagonal defects, partial normalization Euler-characteristic and cutting identities, forgetful shift, map-aware stabilization invariance, and `[Nontrivial]` two-vertex witnesses.
3. **Genus-zero gravitational descendant correlators (`\label{def:ag-gw-psi-correlator}`, `\label{thm:ag-gw-string-dilaton}`)**: `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator`, selection rule, bijection invariance, three-point normalization, Witten's string and dilaton equations, polymorphic and `Fin n` uniqueness from the string equation, and concrete evaluations on `Fin 3`, `Fin 4`, `Fin 5`, and `Fin 6`.

**Main declarations**

- `PaperLib.AlgebraicGeometry.expectedVirtualDim`, `PaperLib.AlgebraicGeometry.IsCalabiYauThreeIndex`, `PaperLib.AlgebraicGeometry.forall_expectedVirtualDim_eq_zero_iff`
- `PaperLib.DualGraph.DegreeDecoration.virtualDim`, `PaperLib.DualGraph.DegreeDecoration.reindex`, `PaperLib.DualGraph.DegreeDecoration.forall_virtualDim_eq_card_iff`, `PaperLib.DualGraph.DegreeDecoration.virtualDim_clutch_add`, `PaperLib.DualGraph.DegreeDecoration.virtualDim_selfClutch_add`
- `PaperLib.DualGraph.sum_one_sub_arithmeticGenus_cutComponent`, `PaperLib.DualGraph.DegreeDecoration.sum_virtualDim_cutComponent`, `PaperLib.DualGraph.DegreeDecoration.virtualDim_forgetMarking`, `PaperLib.DualGraph.DegreeDecoration.StabilizationStep.virtualDim_eq`, `PaperLib.DualGraph.DegreeDecoration.virtualDim_eq_of_reflTransGen_stabilizationStep`, `PaperLib.DualGraph.singleVertex`, `PaperLib.DualGraph.twoVertexTree`, `PaperLib.DualGraph.twoVertexLineDecoration`
- `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator`, `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator_pos_iff`, `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator_comp_equiv`, `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator_of_card_eq_three`, `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator_string`, `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator_dilaton`, `PaperLib.AlgebraicGeometry.eq_cast_genusZeroPsiCorrelator_of_string`, `PaperLib.AlgebraicGeometry.eq_cast_genusZeroPsiCorrelator_fin_of_string`

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Behrend & Fantechi 1997](https://doi.org/10.1007/s002220050136), *The intrinsic normal cone*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*; [Witten 1990](https://doi.org/10.4310/sdg.1990.v1.n1.a5), *Two-dimensional gravity and intersection theory on moduli space*


### Higher-Genus Witten--Kontsevich Descendant Correlators and the DVV Recursion

`PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.WittenKontsevich` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/GromovWitten/WittenKontsevich.lean) · 29 public theorems · 3 definitions · 843 lines

This module formalizes higher-genus gravitational $\psi$-class intersection numbers $\langle \tau_{d_1} \cdots \tau_{d_n} \rangle_g \in \mathbb{Q}$ on the Deligne--Mumford moduli stacks $\overline{\mathcal{M}}_{g,n}$ of stable pointed curves via the Dijkgraaf--Verlinde--Verlinde (DVV) Virasoro recursion, following (`\label{sec:ag-gw-witten-kontsevich}`).

**Main declarations**

- `PaperLib.AlgebraicGeometry.sortedSubmultiset`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsiFun`
- `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_of_unstable`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_of_sum_ne`
- `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_zero_three`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_one_one`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_one_zero_two`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_one_one_one`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_two_four`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_two_two_three`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_two_two_two`
- `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_cons_zero`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_cons_one`, `PaperLib.AlgebraicGeometry.mul_wittenKontsevichPsi_cons_of_forall_le`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsi_dvv_of_forall_le`
- `PaperLib.AlgebraicGeometry.wittenKontsevichPsiFun_comp_equiv`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsiFun_of_unstable`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsiFun_of_sum_ne`, `PaperLib.AlgebraicGeometry.wittenKontsevichPsiFun_zero_eq_genusZeroPsiCorrelator`

**Sources**: [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Witten 1990](https://doi.org/10.4310/sdg.1990.v1.n1.a5), *Two-dimensional gravity and intersection theory on moduli space*; [Kontsevich 1992](https://doi.org/10.1007/bf02099526), *Intersection theory on the moduli space of curves and the matrix airy function*; [Dijkgraaf, Verlinde & Verlinde 1991](https://doi.org/10.1016/0550-3213(91)90199-8), *Loop equations and Virasoro constraints in non-perturbative two-dimensional quantum gravity*


### Hankel Porteous Determinants, Unitriangular Twist Invariance, and Toeplitz Duality

`PaperLib.AlgebraicGeometry.Enumerative.HankelDeterminant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/HankelDeterminant.lean) · 55 public theorems · 10 definitions · 948 lines

Flags: 1 formalization caveat

This module develops the universal formal power-series algebra underlying the Thom–Porteous determinantal formula over an arbitrary commutative ring $R$, corresponding to parts (a)–(b) of Definition `\label{def:enum-porteous-determinant}` and the universal power-series identities of Theorem:

1. **Expected determinantal codimension and Hankel Porteous determinants** (`\label{def:enum-porteous-determinant}` (a)–(b)): expected determinantal codimension $(e - r)(f - r)$ and its Grassmannian kernel-resolution identity $(e - r) f - (e - r) r$; signed integer-indexed power-series coefficient lookup `PowerSeries.coeffInt`; and the $p \times p$ Hankel Porteous matrix `PowerSeries.porteousMatrix` and determinant `PowerSeries.porteousDet`, together with low-order formulas and ring-homomorphism functoriality.
2. **Universal unitriangular twist invariance** (`\label{thm:enum-porteous-twist-and-duality}` (a)): the explicit linear unit $1 + l X \in R\llbracket X \rrbracket^\times$ (`oneAddLinearUnit`), the zero-constant-term substitution series $X (1 + l X)^{-1}$ (`twistSubstSeries`), the $(p, q)$-twisted power series $\widetilde{Q}_l(X) = (1 + l X)^{q - p} Q(X / (1 + l X))$ (`porteousTwist`), explicit upper-unitriangular matrices `porteousTwistLeft` and `porteousTwistRight`, the characteristic-free Vandermonde matrix factorization $M^{(p)}_q(\widetilde{Q}_l) = U_L(l) \, M^{(p)}_q(Q) \, U_R(l)$, and determinant twist invariance $\Delta^{(p)}_q(\widetilde{Q}_l) = \Delta^{(p)}_q(Q)$.
3. **Complementary Toeplitz duality** (`\label{thm:enum-porteous-twist-and-duality}` (b)): the dual-inverse formal power series $Q(-X)^{-1}$ (`dualInvSeries`) for $Q(0) = 1$ and the complementary Toeplitz block-elimination identity $\Delta^{(q)}_p(Q(-X)^{-1}) = \Delta^{(p)}_q(Q(X))$.

**Main declarations**

- `AlgebraicGeometry.expectedDegeneracyCodim`, `AlgebraicGeometry.grassmannianResolutionCodim_eq_expectedDegeneracyCodim`, `AlgebraicGeometry.grassmannianResolutionCodim_nat_eq_expectedDegeneracyCodim`
- `PowerSeries.coeffInt`, `PowerSeries.porteousMatrix`, `PowerSeries.porteousDet`, `PowerSeries.map_porteousDet`
- `PowerSeries.oneAddLinearUnit`, `PowerSeries.twistSubstSeries`, `PowerSeries.porteousTwist`, `PowerSeries.porteousTwistLeft`, `PowerSeries.porteousTwistRight`, `PowerSeries.det_porteousTwistLeft`, `PowerSeries.det_porteousTwistRight`, `PowerSeries.porteousMatrix_porteousTwist`, `PowerSeries.porteousDet_porteousTwist`
- `PowerSeries.dualInvSeries`, `PowerSeries.porteousDet_dualInvSeries`, `PowerSeries.porteousDet_witness_nontrivial`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.HankelDeterminant` (Enumerative.HankelDeterminant). (15 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.HankelDeterminant` (Enumerative.HankelDeterminant). (15 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.HankelDeterminant` (Enumerative.HankelDeterminant). (15 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.HankelDeterminant` (Enumerative.HankelDeterminant). (10 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Porteous 1971](https://doi.org/10.1007/bfb0066829), *Simple singularities of maps*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*


### Kontsevich's Rational Plane Curve Recursion and WDVV Theorem for `ℙ²`

`PaperLib.AlgebraicGeometry.Enumerative.KontsevichFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/KontsevichFormula.lean) · 24 public theorems · 5 definitions · 894 lines

This module establishes Kontsevich's theorem equating Witten–Dijkgraaf–Verlinde–Verlinde (WDVV) associativity of the formal genus-zero Gromov–Witten potential of $\mathbb{P}^2$ with the quadratic recursion for the number $N_d$ of degree-$d$ rational plane curves through $3d - 1$ general points, together with symmetrized positivity:

- **Symmetrized Kontsevich kernel and recursion**: `AlgebraicGeometry.kontsevichCurveCount_of_two_le`, `AlgebraicGeometry.kontsevichCurveCount_def`, `AlgebraicGeometry.kontsevichSymmKernel`, `AlgebraicGeometry.mul_kontsevichSymmKernel`, `AlgebraicGeometry.kontsevichSymmKernel_pos`, and `AlgebraicGeometry.two_mul_kontsevichCurveCount` (over `PaperLib.AlgebraicGeometry.kontsevichCurveCount` and its low-degree evaluations from `PaperLib.AlgebraicGeometry.Enumerative.GromovWitten.KontsevichRecursion`).
- **Formal Gromov–Witten potential of `ℙ²` and Kontsevich's WDVV equivalence**: `AlgebraicGeometry.planePoincareMetric`, `AlgebraicGeometry.planeGWPotential`, `AlgebraicGeometry.planeGWThirdDeriv`, `AlgebraicGeometry.satisfiesWDVV_planeGWThirdDeriv_iff`, and `AlgebraicGeometry.satisfiesWDVV_planeGWThirdDeriv_iff_eq_kontsevichCurveCount`.

**Main declarations**

- `AlgebraicGeometry.kontsevichCurveCount_of_two_le`, `AlgebraicGeometry.kontsevichCurveCount_def`, `AlgebraicGeometry.kontsevichSymmKernel`, `AlgebraicGeometry.mul_kontsevichSymmKernel`, `AlgebraicGeometry.kontsevichSymmKernel_pos`, `AlgebraicGeometry.two_mul_kontsevichCurveCount`.
- `AlgebraicGeometry.planePoincareMetric`, `AlgebraicGeometry.planeGWPotential`, `AlgebraicGeometry.planeGWThirdDeriv`, `AlgebraicGeometry.satisfiesWDVV_planeGWThirdDeriv_iff`, `AlgebraicGeometry.satisfiesWDVV_planeGWThirdDeriv_iff_eq_kontsevichCurveCount`, `AlgebraicGeometry.satisfiesTensorWDVV_planeGWThirdDeriv_kontsevich`, `AlgebraicGeometry.not_satisfiesTensorWDVV_planeGWThirdDeriv_truncOne`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.KontsevichFormula` (Enumerative.KontsevichFormula). (15 declarations; Kontsevich & Manin 1994; Fulton & Pandharipande 1997; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.KontsevichFormula` (Enumerative.KontsevichFormula). (9 declarations; Kontsevich & Manin 1994; Fulton & Pandharipande 1997; Witten 1990)

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*; [Witten 1990](https://doi.org/10.4310/sdg.1990.v1.n1.a5), *Two-dimensional gravity and intersection theory on moduli space*


### Plücker Degrees of Schubert Cycles and Line Grassmannian Binomial Formulas

`PaperLib.AlgebraicGeometry.Enumerative.LineSchubertDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/LineSchubertDegree.lean) · 61 public theorems · 3 definitions · 637 lines

Flags: 1 formalization caveat

Characteristic-free enumerative Plücker degree theory for arbitrary Schubert cycles in Grassmannians `Gr(k, k + m)` and closed-form hook-length and binomial Plücker degrees for two-row Schubert cycles `Σ_{a, b}` in Grassmannians of lines `𝔾(1, N) ≅ Gr(2, N + 1)` (`m = N - 1`).

**Main declarations**

- `MvPolynomial.schubertCyclePluckerDegree`, `MvPolynomial.chowPluckerDegree`, `MvPolynomial.lineSchubertPluckerDegreeNat`.
- `MvPolynomial.schubertCyclePluckerDegree_bot`, `MvPolynomial.schubertCyclePluckerDegree_boxTop`, `MvPolynomial.schubertCyclePluckerDegree_eq_zero_of_not_fitsInBox`, `MvPolynomial.schubertCyclePluckerDegree_eq_standardCount_dual`, `MvPolynomial.map_schubertCyclePluckerDegree`, `MvPolynomial.chowPluckerDegree_schubertClass`, `MvPolynomial.chowPluckerDegree_twoRowClass`.
- `YoungDiagram.prod_hookLength_twoRowDiagram`, `TauCeti.standardCount_twoRowDiagram_mul_factorial`, `TauCeti.standardCount_twoRowDiagram_mul_succ`, `TauCeti.standardCount_twoRowDiagram_mul_succ_eq_choose_left`, `TauCeti.succ_dvd_choose_mul_sub_twoRow`, `TauCeti.standardCount_twoRowDiagram`, `TauCeti.cast_standardCount_twoRowDiagram`.
- `YoungDiagram.prod_hookLength_twoRowDiagram_dual_line`, `MvPolynomial.standardCount_twoRowDiagram_dual_eq_lineSchubertPluckerDegreeNat`, `MvPolynomial.lineSchubertPluckerDegreeNat_mul_hookLength_prod`, `MvPolynomial.lineSchubertPluckerDegreeNat_mul_sub`, `MvPolynomial.sub_dvd_choose_mul_lineSchubertPluckerDegree`, `MvPolynomial.schubertCyclePluckerDegree_twoRowDiagram`, `MvPolynomial.schubertCyclePluckerDegree_twoRowDiagram_eq_div`, `MvPolynomial.schubertCyclePluckerDegree_twoRowDiagram_rat`, `MvPolynomial.schubertCyclePluckerDegree_twoRowDiagram_eq_factorial_div_hookProd`.
- Closed-form `@[simp]` Plücker degree evaluations on `𝔾(1, 5)` (`N = 5`, `m = 4`) for all `15` pairs `0 ≤ b ≤ a ≤ 4`: `lineSchubertPluckerDegreeNat_five_*` and `schubertCyclePluckerDegree_four_twoRow_*`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.LineSchubertDegree` (Enumerative.LineSchubertDegree). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.LineSchubertDegree` (Enumerative.LineSchubertDegree). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.LineSchubertDegree` (Enumerative.LineSchubertDegree). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.LineSchubertDegree` (Enumerative.LineSchubertDegree). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.LineSchubertDegree` (Enumerative.LineSchubertDegree). (1 declaration; Kleiman & Laksov 1972; Kempf & Laksov 1974)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*


### Two-Row Grassmannian Schubert Calculus and Oliveira's Alternating Catalan Formula

`PaperLib.AlgebraicGeometry.Enumerative.OliveiraCatalan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/OliveiraCatalan.lean) · 43 public theorems · 2 definitions · 646 lines

Characteristic-free Schubert calculus on Grassmannians of lines `Gr(2, m + 2)` over an arbitrary commutative ring `R`. We introduce totalized two-row Young diagrams `twoRowDiagram a b` (row lengths `a` and `min a b`) and their Schubert classes `twoRowClass R m a b ∈ S_{2, m}(R)`, establish the two-row Giambelli formula and key algebraic relations among `σ_1, σ_2, σ_3, σ_4, σ_{1, 1}, σ_{3, 1}`, prove the column-shift rule `σ_{a, b} * σ_{1, 1} = σ_{a + 1, b + 1}`, and derive Oliveira's alternating Catalan intersection formula `deg_{2, m}(σ_1^{2 k} σ_2^{m - k}) = ∑_{i = 0}^{m - k} (-1)^i \binom{m - k}{i} C_{m - i}` together with codimension vanishing and self-dual fourth-power degree evaluations `deg_{2, 2(a + b)}(σ_{a, b}^4) = a - b + 1`.

**Main declarations**

- `YoungDiagram.twoRowDiagram`, `YoungDiagram.rowLen_twoRowDiagram`, `YoungDiagram.colLen_twoRowDiagram`, `YoungDiagram.card_twoRowDiagram`, `YoungDiagram.fitsInBox_twoRowDiagram_iff`, `YoungDiagram.twoRowDiagram_zero`, `YoungDiagram.twoRowDiagram_self`, `YoungDiagram.twoRowDiagram_boxTop`, `YoungDiagram.twoRowDiagram_dual`.
- `MvPolynomial.twoRowClass`, `MvPolynomial.twoRowClass_zero_right`, `MvPolynomial.twoRowClass_eq_zero_of_gt`, `MvPolynomial.twoRowClass_eq_giambelli`, `MvPolynomial.schubertDegree_twoRowClass`.
- `MvPolynomial.twoRowClass_mul_one_one`, `MvPolynomial.twoRowClass_mul_one_one_pow`, `MvPolynomial.twoRowClass_one_one_pow`, `MvPolynomial.twoRowClass_one_one`, `MvPolynomial.specialSchubertClass_two_eq`, `MvPolynomial.twoRowClass_three_one`, `MvPolynomial.specialSchubertClass_four_add_twoRowClass_three_one`, `MvPolynomial.specialSchubertClass_three_eq`, `MvPolynomial.specialSchubertClass_four_add_twoRowClass_three_one_eq`.
- `MvPolynomial.schubertDegree_specialOne_pow_mul_oneOne_pow`, `MvPolynomial.schubertDegree_specialOne_pow_mul_oneOne_pow_eq_zero`, `MvPolynomial.specialOne_pow_mul_specialTwo_pow_eq_sum`, `MvPolynomial.schubertDegree_specialOne_pow_mul_specialTwo_pow`, `MvPolynomial.schubertDegree_specialOne_pow_mul_specialTwo_pow_eq_zero`, `MvPolynomial.schubertDegree_specialOne_pow_mul_specialTwo_pow_two_mul`, `MvPolynomial.schubertDegree_specialOne_sq_mul_specialTwo_two`.
- `MvPolynomial.specialSchubertClass_sq_eq_sum`, `MvPolynomial.schubertDegree_twoRowClass_pow_four`, `MvPolynomial.schubertDegree_specialTwo_pow_four_four`, `MvPolynomial.schubertDegree_twoRowClass_three_one_pow_four`, `MvPolynomial.schubertDegree_specialFour_pow_four`, `MvPolynomial.schubertDegree_specialOne_sq_mul_specialTwo_ne_zero`, `MvPolynomial.schubertDegree_eight_pow_four_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.OliveiraCatalan` (Enumerative.OliveiraCatalan). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.OliveiraCatalan` (Enumerative.OliveiraCatalan). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.OliveiraCatalan` (Enumerative.OliveiraCatalan). (13 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*


### Staircase Young Diagrams and the Harris–Tu Skew-Symmetric Pfaffian Degree Formula

`PaperLib.AlgebraicGeometry.Enumerative.PfaffianDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/PfaffianDegree.lean) · 53 public theorems · 4 definitions · 846 lines

Flags: 1 formalization caveat

This module develops the closed hook-length theory of staircase Young diagrams $\delta_p = (p, p - 1, \dots, 1)$ and establishes the Harris–Tu degree formula for degeneracy loci of skew-symmetric matrices of rank at most $2 r$ in $\mathbb{P}^{\binom{n}{2} - 1}$:

1. **Staircase Young diagrams and hook lengths** (`YoungDiagram.staircase`): `(i, j) ∈ staircase p ↔ i + j < p`, self-conjugacy, closed row/column lengths and cell count $\binom{p + 1}{2}$, exact hook length $2 (p - i - j) - 1$, specialization of `TauCeti.card_boundedSSYT_mul_prod_hookLength` and `TauCeti.eval_one_diagramSchurPoly_eq_prod_div`, and $2$-adic divisibility `YoungDiagram.two_pow_choose_dvd_prod_content_staircase`.
2. **Harris–Tu Pfaffian degree formula**: projective dimension `skewSymProjectiveDim`, codimension `skewSymDegeneracyCodim` $\binom{n - 2 r}{2}$, and degree `skewSymDegeneracyDegree` for $n \times n$ skew-symmetric matrices of rank $\le 2 r$, proved to be an exact integer quotient in $\mathbb{N}$ via the $2^{\binom{n - 2 r}{2}}$ bridge to `TauCeti.BoundedSSYT` and `TauCeti.diagramSchurPoly`.
3. **Specializations and threefold numerics**: $r = 0$ (degree $1$), $r = 1$ (Plücker degree `catalan (n - 2)`), corank $k \le 3$ ($n / 2$, $(n - 1) n (n + 1) / 24$, $\deg \mathrm{Gr}(2, 5) = 5$, $\deg \mathrm{Gr}(2, 7) = 42$, $\deg \mathrm{Pfaff}(7) = 14$), Rødland and Kanazawa–Miura threefold numerics, and `[Nontrivial]` / `[CharZero]` witnesses.

**Main declarations**

- `YoungDiagram.staircase`, `YoungDiagram.mem_staircase_iff`, `YoungDiagram.staircase_transpose`, `YoungDiagram.rowLen_staircase`, `YoungDiagram.colLen_staircase`, `YoungDiagram.card_staircase`, `YoungDiagram.hookLength_staircase`, `YoungDiagram.card_boundedSSYT_staircase_mul_prod_hookLength`, `YoungDiagram.eval_one_diagramSchurPoly_staircase_eq_prod_div`, `YoungDiagram.card_boundedSSYT_staircase_mul_prod_choose`, `YoungDiagram.two_pow_choose_dvd_prod_content_staircase`, `YoungDiagram.two_pow_choose_dvd_card_boundedSSYT_staircase`
- `AlgebraicGeometry.skewSymProjectiveDim`, `AlgebraicGeometry.skewSymDegeneracyCodim`, `AlgebraicGeometry.skewSymDegeneracyDegree`, `AlgebraicGeometry.prod_central_choose_dvd_prod_choose`, `AlgebraicGeometry.skewSymDegeneracyDegree_mul_prod_choose`, `AlgebraicGeometry.cast_skewSymDegeneracyDegree_mul_prod_choose`, `AlgebraicGeometry.skewSymDegeneracyDegree_eq_prod_div`, `AlgebraicGeometry.two_pow_mul_skewSymDegeneracyDegree_eq_card_boundedSSYT`, `AlgebraicGeometry.cast_two_pow_mul_skewSymDegeneracyDegree_eq_eval_one_diagramSchurPoly`
- Specializations and witnesses: `skewSymDegeneracyDegree_zero_right`, `skewSymDegeneracyDegree_one_right`, `skewSymDegeneracyDegree_of_sub_eq_two`, `skewSymDegeneracyDegree_of_sub_eq_three`, `rodland_pfaffian_calabiYau_numerics`, `kanazawaMiura_completeIntersection_numerics`, `skewSymDegeneracyDegree_witness_nontrivial`, `skewSymDegeneracyDegree_witness_charZero`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PfaffianDegree` (Enumerative.PfaffianDegree). (15 declarations; Harris & Tu 1984; Józefiak, Lascoux & Pragacz 1982)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PfaffianDegree` (Enumerative.PfaffianDegree). (15 declarations; Harris & Tu 1984; Józefiak, Lascoux & Pragacz 1982)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PfaffianDegree` (Enumerative.PfaffianDegree). (15 declarations; Harris & Tu 1984; Józefiak, Lascoux & Pragacz 1982)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PfaffianDegree` (Enumerative.PfaffianDegree). (8 declarations; Harris & Tu 1984; Józefiak, Lascoux & Pragacz 1982)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Harris & Tu 1984](https://doi.org/10.1007/bf01388639), *Chern numbers of kernel and cokernel bundles*; [Józefiak, Lascoux & Pragacz 1982](https://doi.org/10.1070/im1982v018n03abeh001400), *Classes of determinantal varieties associated with symmetric and skew-symmetric matrices*


### Plücker Dual Curve Formulas, Blowup Segre Integrals, and Steiner's $3264$ Conics

`PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/PlaneCurve.lean) · 77 public theorems · 14 definitions · 961 lines

This module formalizes classical enumerative geometry in the projective plane $\mathbb{P}^2$, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): Plücker's biduality calculus relating the degree, geometric genus, ordinary nodes, ordinary cusps, total inflection points, and bitangents of a plane curve (together with scheme-theoretic bridges to the cohomological genus `AlgebraicGeometry.Scheme.genus` of smooth projective plane curves and the Klein quartic in `TauCeti`), Fulton's blowup Segre intersection functional on polynomial extensions $A[E]$ over Grothendieck projective bundle algebras, and Chasles's resolution of Steiner's five-conic tangency problem ($3264$ smooth conics tangent to five general conics) on the blowup of $\mathbb{P}^5$ along the Veronese surface of double lines.

**Main definitions**

- `AlgebraicGeometry.pluckerDualClass`, `AlgebraicGeometry.pluckerFlexCount`, `AlgebraicGeometry.pluckerBitangentCount`, `AlgebraicGeometry.IsPluckerAdmissible`, `AlgebraicGeometry.pluckerDualEquiv`: Plücker's dual degree $d^\vee$, inflection count $f_{\mathrm{Pl}}$, bitangent count $b_{\mathrm{Pl}}$, genus–singularity admissibility relation $2g + 2\delta + 2\kappa = (d - 1)(d - 2)$ over $\mathbb{Z}$, and projective biduality as an explicit involution on $\mathbb{Z} \times \mathbb{Z} \times \mathbb{Z}$.
- `AlgebraicGeometry.ProjectiveBundle.blowupMonomialIntegral`, `AlgebraicGeometry.ProjectiveBundle.blowupMonomialLinearMap`, `AlgebraicGeometry.ProjectiveBundle.blowupIntegral`: Fulton's piecewise Segre-class integral of $a \cdot E^k$ and its $R$-linear extension $\int_{\mathrm{Bl}} : A[E] \to_R R$ for an arbitrary codimension-$r$ center with normal Chern tuple $c_N : \mathrm{Fin}\, r \to B$.
- `AlgebraicGeometry.ProjectiveBundle.veronesePullback`, `AlgebraicGeometry.ProjectiveBundle.veroneseNormalChern`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral`, `AlgebraicGeometry.ProjectiveBundle.conicPointClass`, `AlgebraicGeometry.ProjectiveBundle.conicLineClass`, `AlgebraicGeometry.ProjectiveBundle.conicTangencyClass`: the Veronese blowup model of complete conics over any commutative ring $R$.

**Main results**

- `AlgebraicGeometry.even_pluckerDualClass_mul_sub_pluckerFlexCount`, `AlgebraicGeometry.two_mul_pluckerBitangentCount`, `AlgebraicGeometry.existsUnique_two_mul_eq_plucker`: parity of the Plücker bitangent numerator and exact division by $2$ over $\mathbb{Z}$.
- `AlgebraicGeometry.pluckerDualClass_zero_zero`, `AlgebraicGeometry.pluckerFlexCount_zero_zero`, `AlgebraicGeometry.two_mul_pluckerBitangentCount_zero_zero`, `AlgebraicGeometry.plucker_smooth_conic`, `AlgebraicGeometry.plucker_smooth_cubic`, `AlgebraicGeometry.plucker_smooth_quartic`: smooth-curve formulas and evaluations for conics, cubics, and quartics ($28$ bitangents).
- `TauCeti.AlgebraicGeometry.projectivePlaneCurve.isPluckerAdmissible_genus`, `TauCeti.AlgebraicGeometry.projectivePlaneCurve.isPluckerAdmissible_kleinQuartic`: scheme-level Plücker admissibility of the cohomological genus $\dim_k H^1(C, \mathcal{O}_C)$ for any smooth projective plane curve of degree $d \ge 1$ over a field $k$, specialized to the Klein quartic away from characteristic $7$.
- `AlgebraicGeometry.pluckerDualClass_bidual`, `AlgebraicGeometry.pluckerFlexCount_bidual`, `AlgebraicGeometry.pluckerBitangentCount_bidual`, `AlgebraicGeometry.pluckerDualEquiv_involutive`, `AlgebraicGeometry.isPluckerAdmissible_bidual_iff`: Plücker biduality involution and invariance of admissibility.
- `AlgebraicGeometry.ProjectiveBundle.veronese_normal_chern_relation`, `AlgebraicGeometry.ProjectiveBundle.segreClass_veroneseNormalChern_zero`, `AlgebraicGeometry.ProjectiveBundle.segreClass_veroneseNormalChern_one`, `AlgebraicGeometry.ProjectiveBundle.segreClass_veroneseNormalChern_two`: Veronese normal Chern relation and Segre classes $(1, -9H, 51H^2)$.
- `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_pow_five_zero`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_pow_four_one`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_pow_three_two`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_pow_two_three`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_pow_one_four`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_pow_zero_five`: exceptional monomial integrals $(1, 0, 0, 4, 18, 51)$.
- `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_char_five_zero`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_char_four_one`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_char_three_two`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_char_two_three`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_char_one_four`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_char_zero_five`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_point_line_duality`: the six characteristic numbers $(1, 2, 4, 4, 2, 1)$ of complete conics and projective duality $p \leftrightarrow l$.
- `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_six_smul_point_pow_five`, `AlgebraicGeometry.ProjectiveBundle.completeConicIntegral_conicTangencyClass_pow_five`: Steiner's naive count $7776$ and Chasles–Steiner's five-conic count $\int_{\mathrm{Bl}} t^5 = 3264$.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` (Enumerative.PlaneCurve). (15 declarations; Fulton 1998; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` (Enumerative.PlaneCurve). (15 declarations; Fulton 1998; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` (Enumerative.PlaneCurve). (15 declarations; Fulton 1998; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` (Enumerative.PlaneCurve). (15 declarations; Fulton 1998; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` (Enumerative.PlaneCurve). (15 declarations; Fulton 1998; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PlaneCurve` (Enumerative.PlaneCurve). (2 declarations; Fulton 1998; Kleiman & Laksov 1972)

**Sources**: [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Hartshorne 1977](https://doi.org/10.1007/978-1-4757-3849-0), *Algebraic Geometry*; [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*


### Thom–Porteous Degeneracy Classes, Kempf–Laksov Pushforward, and Catalan Pencils

`PaperLib.AlgebraicGeometry.Enumerative.PorteousFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/PorteousFormula.lean) · 34 public theorems · 6 definitions · 637 lines

This module develops the intersection-theoretic Thom–Porteous formula, its line-bundle twist and dual-bundle symmetries, Kempf–Laksov corank-one projective-bundle pushforward, Jacobi–Trudi rectangular Schur specialization, and the Castelnuovo–Kleiman–Laksov Brill–Noether Catalan count over an arbitrary commutative ring $R$, corresponding to parts (c)–(d) of Definition `\label{def:enum-porteous-determinant}`, the bundle corollaries of Theorem `\label{thm:enum-porteous-twist-and-duality}`, and Theorem:

1. **Relative Chern series, Thom–Porteous degeneracy classes, and rank-twisted Chern tuples** (`\label{def:enum-porteous-determinant}` (c)–(d)): relative Chern formal power series `AlgebraicGeometry.ProjectiveBundle.relChernSeries`, Thom–Porteous degeneracy classes `AlgebraicGeometry.ProjectiveBundle.porteousClass`, rank-$e$ twisted Chern polynomials `AlgebraicGeometry.ProjectiveBundle.rankTwistChernPoly`, and rank-twisted Chern tuples `AlgebraicGeometry.ProjectiveBundle.rankTwistChern` (reconciled with `AlgebraicGeometry.ProjectiveBundle.twistChern`).
2. **Simultaneous line-bundle twist invariance and dual bundle symmetry** (`\label{thm:enum-porteous-twist-and-duality}`): power-series substitution identities for `rankTwistChern` and `dualChern` yielding $\mathrm{Port}_r(c_{\mathcal{E}} \otimes_{\mathrm{rk}} l, c_{\mathcal{F}} \otimes_{\mathrm{rk}} l) = \mathrm{Port}_r(c_{\mathcal{E}}, c_{\mathcal{F}})$ and $\mathrm{Port}_r(c_{\mathcal{F}}^\vee, c_{\mathcal{E}}^\vee) = \mathrm{Port}_r(c_{\mathcal{E}}, c_{\mathcal{F}})$.
3. **Kempf–Laksov corank-one pushforward, Jacobi–Trudi Schur specialization, and Brill–Noether Catalan numbers** (`\label{thm:enum-porteous-kempf-laksov-and-catalan}`): recovery of $\mathrm{Port}_{e - 1}(c_{\mathcal{E}}, c_{\mathcal{F}})$ via Grothendieck relative pushforward $\pi_*$ on $\mathrm{AdjoinRoot}(P_{c_{\mathcal{E}}^\vee})$; evaluation of $\Delta^{(p)}_q(\prod_i (1 - x_i X)^{-1})$ as the rectangular Schur polynomial `TauCeti.diagramSchurPoly k R (YoungDiagram.BoxDiagram.boxTop p q).1`; and the genus-$2k$ theta-series evaluation $\Delta^{(2)}_k(\exp(\theta X)) = \theta^{2k} / (k! (k + 1)!)$ recovering the Catalan number $C_k$.

**Main declarations**

- `AlgebraicGeometry.ProjectiveBundle.relChernSeries`, `AlgebraicGeometry.ProjectiveBundle.porteousClass`, `AlgebraicGeometry.ProjectiveBundle.rankTwistChernPoly`, `AlgebraicGeometry.ProjectiveBundle.rankTwistChern`, `AlgebraicGeometry.ProjectiveBundle.rankTwistChern_eq_twistChern`
- `AlgebraicGeometry.ProjectiveBundle.totalChernSeries_rankTwistChern`, `AlgebraicGeometry.ProjectiveBundle.relChernSeries_rankTwistChern`, `AlgebraicGeometry.ProjectiveBundle.porteousClass_rankTwistChern`, `AlgebraicGeometry.ProjectiveBundle.totalChernSeries_dualChern`, `AlgebraicGeometry.ProjectiveBundle.relChernSeries_dualChern`, `AlgebraicGeometry.ProjectiveBundle.porteousClass_dualChern`
- `AlgebraicGeometry.ProjectiveBundle.relPushforward_topChern_eq_porteousClass_pred`
- `AlgebraicGeometry.ProjectiveBundle.porteousClass_witness_nontrivial`
- `PowerSeries.hsymmGenSeries`, `PowerSeries.porteousDet_hsymmGenSeries_eq_diagramSchurPoly`, `PowerSeries.thetaExpSeries`, `PowerSeries.porteousDet_thetaExpSeries_two`, `PowerSeries.factorial_mul_coeff_porteousDet_thetaExpSeries_two`, `PowerSeries.factorial_mul_coeff_porteousDet_thetaExpSeries_two_low`

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PorteousFormula` (Enumerative.PorteousFormula). (15 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PorteousFormula` (Enumerative.PorteousFormula). (15 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.PorteousFormula` (Enumerative.PorteousFormula). (4 declarations; Porteous 1971; Kempf & Laksov 1974; Kleiman & Laksov 1972)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Porteous 1971](https://doi.org/10.1007/bfb0066829), *Simple singularities of maps*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*


### Genus-Zero `ψ`-Classes, Virtual Dimensions, and WDVV Quantum Products

`PaperLib.AlgebraicGeometry.Enumerative.QuantumCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumCohomology.lean) · 29 public theorems · 5 definitions · 682 lines

Flags: 1 formalization caveat

This module develops virtual dimension numerics for prestable maps, Witten's genus-zero `ψ`-class multinomial calculus on $\overline{\mathcal{M}}_{0, n}$ with its string and dilaton recursions, and associative Frobenius quantum multiplication governed by the Witten–Dijkgraaf–Verlinde–Verlinde (WDVV) equations over arbitrary commutative rings:

- **Stable-map virtual dimension and prestable projective invariants**: `AlgebraicGeometry.stableMapVirtualDim` and `TauCeti.AlgebraicGeometry.PrestableMap.projectiveVirtualDim`, invariant under prestable-map isomorphisms and base-field extensions.
- **Genus-zero `ψ`-class intersection numbers, string/dilaton equations, and uniqueness**: `AlgebraicGeometry.genusZeroPsiIntegral`, `AlgebraicGeometry.genusZeroPsiIntegral_cons_zero`, `AlgebraicGeometry.genusZeroPsiIntegral_cons_one`, and recursive uniqueness `AlgebraicGeometry.eq_cast_genusZeroPsiIntegral_of_string`.
- **Quantum multiplication and algebraic WDVV associativity equivalence**: `AlgebraicGeometry.tensorQuantumMul`, `AlgebraicGeometry.SatisfiesTensorWDVV`, `AlgebraicGeometry.tensorQuantumMul_assoc_iff_satisfiesTensorWDVV`, and nontrivial positive and negative witnesses on `Fin 3 → R`.

**Main declarations**

- `AlgebraicGeometry.stableMapVirtualDim`, `TauCeti.AlgebraicGeometry.PrestableMap.projectiveVirtualDim`, `TauCeti.AlgebraicGeometry.PrestableMap.projectiveVirtualDim_eq_of_iso`, `TauCeti.AlgebraicGeometry.PrestableMap.projectiveVirtualDim_pullback`.
- `AlgebraicGeometry.genusZeroPsiIntegral`, `AlgebraicGeometry.prod_factorial_mul_genusZeroPsiIntegral`, `AlgebraicGeometry.genusZeroPsiIntegral_comp_perm`, `AlgebraicGeometry.genusZeroPsiIntegral_cons_zero`, `AlgebraicGeometry.genusZeroPsiIntegral_cons_one`, `AlgebraicGeometry.eq_cast_genusZeroPsiIntegral_of_string`.
- `AlgebraicGeometry.tensorQuantumMul`, `AlgebraicGeometry.SatisfiesTensorWDVV`, `AlgebraicGeometry.tensorQuantumMul_comm`, `AlgebraicGeometry.tensorQuantumMul_single_zero_left`, `AlgebraicGeometry.tensorQuantumMul_assoc_iff_satisfiesTensorWDVV`, `AlgebraicGeometry.tensorQuantumMul_assoc_iff_satisfiesTensorWDVV_of_isUnit_det`, `AlgebraicGeometry.exists_satisfiesTensorWDVV_fin_three`, `AlgebraicGeometry.exists_not_satisfiesTensorWDVV_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.QuantumCohomology` (Enumerative.QuantumCohomology). (15 declarations; Kontsevich & Manin 1994; Fulton & Pandharipande 1997; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.QuantumCohomology` (Enumerative.QuantumCohomology). (14 declarations; Kontsevich & Manin 1994; Fulton & Pandharipande 1997; Witten 1990)

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Fulton & Pandharipande 1997](https://doi.org/10.1090/pspum/062.2/1492534), *Notes on stable maps and quantum cohomology*; [Witten 1990](https://doi.org/10.4310/sdg.1990.v1.n1.a5), *Two-dimensional gravity and intersection theory on moduli space*


### Adams Operations, Filtered λ-Algebras, Cycle-Index Traces, and Unipotent Horn Expansions

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.AdamsCycleTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/AdamsCycleTrace.lean) · 100 public theorems · 21 definitions · 1,405 lines

Reusable algebraic infrastructure for Adams operations on commutative $\mathbb{Q}$-algebras, filtered convergent $\lambda$-algebras, symmetric-group cycle-index traces, and unipotent elementary fraction expansions, proved `sorry`-free under standard Lean axioms:

1. **Wilkerson-type equivalence**: `PaperLib.PreLambdaRing.ofAdams` constructs a `PreLambdaRing R` from a family $\psi : \mathbb{N} \to (R \to+* R)$ with $\psi_1 = \mathrm{id}_R$, recovering $\psi_n$ as `adamsOp n` ($n \ge 1$) and `IsAdamsLambdaRing R` when $\psi_m \circ \psi_n = \psi_{m n}$. Canonical instances are provided on $\mathbb{Q}$, Novikov power series $\Lambda\llbracket Q \rrbracket$ (specializing to $\mathbb{Q}\llbracket t \rrbracket$), and completed symmetric functions `MvPowerSeries ℕ+ ℚ` ($\mathbb{Q}\llbracket p_1, p_2, \dots \rrbracket$).
2. **Filtered $\lambda$-algebras, nilpotent exponentials, and Möbius inversion**: predicates `PaperLib.Ideal.IsMultIdealFiltration`, `PaperLib.Ideal.IsAdamsFiltered`, and `PaperLib.Ideal.IsAdamsConvergent`, a graded sufficiency theorem verified on `PaperLib.Ideal.powerSeriesOrder` and `PaperLib.Ideal.weightedIdeal`, separation witnesses, mutually inverse `PaperLib.Ideal.nilpExp` / `PaperLib.Ideal.nilpLog` on nilpotent ideals, and cutoff-independent Dirichlet–Möbius inversion and Adams shift identity for `PaperLib.PreLambdaRing.adamsDivisorSum`.
3. **Symmetric-group cycle-index trace & Pólya–Plethystic identity**: `PaperLib.Equiv.Perm.adamsCycleTrace` via `Equiv.Perm.fullCycleType` (without `[DecidableEq α]`), proved via an explicit cycle-decomposition bijection on `Equiv.Perm (Fin (n + 1))` to have generating series equal to `PowerSeries.plethysticExpWith`.
4. **Unipotent elementary fraction expansion**: `PaperLib.AlgebraicGeometry.unipotentHornSeries` inverts $1 - q \zeta L$ over any commutative ring when $(1 - q \zeta)\,\mathrm{inv} = 1$ and $(L - 1)^N = 0$.

**Main definitions**

- `PaperLib.PreLambdaRing.ofAdams`, `PaperLib.PreLambdaRing.novikovAdamsHom`, `PaperLib.PreLambdaRing.instPreLambdaRingRat`, `PaperLib.PreLambdaRing.instPreLambdaRingPowerSeries`, `PaperLib.PreLambdaRing.symmAdamsHom`, `PaperLib.PreLambdaRing.instPreLambdaRingMvPowerSeriesPNat`
- `PaperLib.Ideal.IsMultIdealFiltration`, `PaperLib.Ideal.IsAdamsFiltered`, `PaperLib.Ideal.IsAdamsConvergent`, `PaperLib.Ideal.powerSeriesOrder`, `PaperLib.Ideal.pnatWeight`, `PaperLib.Ideal.weightedIdeal`, `PaperLib.Ideal.nilpExp`, `PaperLib.Ideal.nilpLog`, `PaperLib.PreLambdaRing.adamsDivisorSum`, `PaperLib.PreLambdaRing.adamsMoebiusSum`
- `PaperLib.Equiv.Perm.adamsCycleTrace`
- `PaperLib.AlgebraicGeometry.unipotentHornSeries`

**Main results**

- `PaperLib.PreLambdaRing.adamsOp_ofAdams`, `PaperLib.PreLambdaRing.isAdamsLambdaRing_ofAdams`, `PaperLib.PreLambdaRing.instIsAdamsLambdaRingRat`, `PaperLib.PreLambdaRing.instIsAdamsLambdaRingPowerSeries`, `PaperLib.PreLambdaRing.instIsAdamsLambdaRingMvPowerSeriesPNat`
- `PaperLib.Ideal.isAdamsConvergent_of_graded`, `PaperLib.Ideal.isAdamsConvergent_powerSeriesOrder`, `PaperLib.Ideal.isAdamsConvergent_weightedIdeal`, `PaperLib.Ideal.nilpExp_add`, `PaperLib.Ideal.nilpLog_nilpExp`, `PaperLib.Ideal.nilpExp_nilpLog`, `PaperLib.PreLambdaRing.exists_cutoff_adamsDivisorSum_inv`, `PaperLib.PreLambdaRing.inv_natCast_smul_adamsOp_adamsDivisorSum`
- `PaperLib.Equiv.Perm.fullCycleType_sumCongr`, `PaperLib.Equiv.Perm.cycleIndex_eq_subst_exp`, `PaperLib.Equiv.Perm.adamsCycleTrace_generatingSeries_eq_plethysticExpWith`
- `PaperLib.AlgebraicGeometry.one_sub_mul_unipotentHornSeries`, `PaperLib.AlgebraicGeometry.one_sub_mul_unipotentHornSeries_eq_one`, `PaperLib.AlgebraicGeometry.isUnit_one_sub_mul_of_unipotent`, `PaperLib.AlgebraicGeometry.unipotentHornSeries_eq_of_le`

**Sources**: [Knutson 1973](https://openalex.org/W593680020), *Lambda-Rings and the Representation Theory of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Wilkerson 1982](https://doi.org/10.1080/00927878208822717), *Lambda-rings, binomial domains, and vector bundles over CP(infinity)*; [Atiyah & Tall 1969](https://doi.org/10.1016/0040-9383(69)90015-9), *Group representations, lambda-rings and the J-homomorphism*; [Coates & Givental 2007](https://doi.org/10.4007/annals.2007.165.15), *Quantum Riemann-Roch, Lefschetz and Serre*


### Cyclotomic Partial Fractions, Root-of-Unity Evaluations, and Shifted Pole Projections

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.CyclotomicFraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/CyclotomicFraction.lean) · 32 public theorems · 3 definitions · 904 lines

Flags: 2 formalization caveats

Reusable cyclotomic partial-fraction and root-of-unity evaluation infrastructure on `K[X]`, `RatFunc K`, and `LaurentSeries K`, proved under standard Lean axioms:

1. **Cyclotomic non-unit root products**: factorizations of `1 - X ^ r` and `∑_{j < r} X ^ j` over `IsPrimitiveRoot ζ r`, evaluation `∏_{1 ≤ k < r} (1 - ζ ^ k) = r`, and inverse-power evaluation.
2. **Root-of-unity power sums at `q = 1`**: closed forms for `∑_{1 ≤ k < r} (1 - ζ^k)⁻¹`, `∑_{1 ≤ k < r} ((1 - ζ^k)^2)⁻¹`, and `∑_{1 ≤ k < r} ζ^k / (1 - ζ^k)^2`.
3. **Partial fractions of `(1 - X ^ r)^{-m}` (`m = 1, 2, 3`) and multiple-cover kernels**: `PaperLib.RatFunc.quadraticMultipleCoverKernel`, `PaperLib.RatFunc.cubicMultipleCoverKernel`, and `PaperLib.RatFunc.reducedSubmodule K` membership.
4. **Shifted `(1 - X)` multiplication and `locAtOneHom` projections**: arbitrary-order pole-order reduction, `PaperLib.RatFunc.polarPlusProj`/`PaperLib.RatFunc.polarMinusProj` splitting, and `LaurentSeries.integralProj` constant-term extraction.

**Main definitions**

- `PaperLib.RatFunc.quadraticMultipleCoverKernel`, `PaperLib.RatFunc.cubicMultipleCoverKernel`: quadratic and cubic universal multiple-cover kernels in `RatFunc K`.

**Main results**

- `PaperLib.IsPrimitiveRoot.one_sub_X_pow_eq_prod`, `PaperLib.IsPrimitiveRoot.geom_sum_X_eq_prod_Ico`, `PaperLib.IsPrimitiveRoot.prod_Ico_one_sub_pow`, `PaperLib.IsPrimitiveRoot.prod_Ico_inv_one_sub_pow_pow`, `PaperLib.IsPrimitiveRoot.sum_Ico_inv_one_sub_pow`, `PaperLib.IsPrimitiveRoot.sum_Ico_inv_one_sub_pow_sq`, `PaperLib.IsPrimitiveRoot.sum_Ico_pow_div_one_sub_pow_sq`.
- `PaperLib.RatFunc.inv_one_sub_C_mul_X_pow_mem_reducedSubmodule`, `PaperLib.RatFunc.inv_one_sub_X_pow_pow_mem_reducedSubmodule`, `PaperLib.RatFunc.inv_one_sub_X_pow_eq_sum`, `PaperLib.RatFunc.inv_one_sub_X_pow_sq_eq_sum`, `PaperLib.RatFunc.inv_one_sub_X_pow_cube_eq_sum`, `PaperLib.RatFunc.quadraticMultipleCoverKernel_one`, `PaperLib.RatFunc.quadraticMultipleCoverKernel_mem_reducedSubmodule`, `PaperLib.RatFunc.quadraticMultipleCoverKernel_eq_sum`, `PaperLib.RatFunc.cubicMultipleCoverKernel_one`, `PaperLib.RatFunc.cubicMultipleCoverKernel_mem_reducedSubmodule`, `PaperLib.RatFunc.cubicMultipleCoverKernel_eq_sum`.
- `PaperLib.RatFunc.one_sub_X_mul_inv_one_sub_C_mul_X_pow`, `PaperLib.RatFunc.one_sub_X_mul_inv_one_sub_C_mul_X_pow_mem_reducedSubmodule`, `PaperLib.RatFunc.polarPlusProj_one_sub_X_mul_inv_one_sub_C_mul_X`, `PaperLib.RatFunc.polarMinusProj_one_sub_X_mul_inv_one_sub_C_mul_X`, `PaperLib.RatFunc.polarPlusProj_one_sub_X_mul_inv_one_sub_C_mul_X_pow`, `PaperLib.RatFunc.polarMinusProj_one_sub_X_mul_inv_one_sub_C_mul_X_pow`, `PaperLib.RatFunc.polarPlusProj_one_sub_X_mul_poleSum`, `PaperLib.RatFunc.polarMinusProj_one_sub_X_mul_poleSum`, `PaperLib.RatFunc.locAtOneHom_inv_one_sub_C_mul_X_pow_mem_lattice_zero`, `PaperLib.RatFunc.locAtOneHom_polarMinusProj_one_sub_X_mul_poleSum`, `PaperLib.RatFunc.one_sub_X_mul_poleSum_at_one`, `PaperLib.RatFunc.coeff_zero_integralProj_locAtOneHom_sum_poleSum`.

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Coates & Givental 2007](https://doi.org/10.4007/annals.2007.165.15), *Quantum Riemann-Roch, Lefschetz and Serre*; [Givental 2000](https://doi.org/10.1307/mmj/1030132720), *On the WDVV equation in quantum K-theory*; [Lee 2004](https://doi.org/10.1215/s0012-7094-04-12131-1), *Quantum K-theory, I: Foundations*


### Genus-Zero K-Theoretic Correlators and Formal Lagrange Inversion

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.GenusZeroCorrelator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/GenusZeroCorrelator.lean) · 65 public theorems · 5 definitions · 1,180 lines

This module formalizes genus-zero ordinary K-theoretic correlators of a point on $\overline{\mathcal{M}}_{0, n}$, the genus-zero K-theoretic descendant potential and its exact string PDE, and formal Lagrange--Bürmann inversion over nilpotent ideals in commutative $\mathbb{Q}$-algebras. All declarations are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.genusZeroKCorrelator`: the genus-zero K-theoretic multinomial correlator $\langle (L_1 - 1)^{k_1}, \dots, (L_n - 1)^{k_n} \rangle_{0, n} \in \mathbb{N}$.
- `PaperLib.AlgebraicGeometry.genusZeroKPotential`: the multivariate formal power series descendant potential $\mathcal{F}_0^K \in \mathbb{Q}[\![t_0, t_1, \dots]\!]$.
- `PaperLib.AlgebraicGeometry.borelSeries`: the Borel transform of a formal power series over a commutative $\mathbb{Q}$-algebra, dividing the $k$-th coefficient by $k!$.
- `PaperLib.AlgebraicGeometry.evalNilp`: truncated evaluation of a formal power series at a nilpotent element.
- `PaperLib.AlgebraicGeometry.lagrangeFixedPoint`: the $N$-fold Picard iterate solving $\tau = h|_N(\tau)$ over a nilpotent ideal $J$ with $J^N = \bot$.

**Main results**

- `PaperLib.AlgebraicGeometry.genusZeroKCorrelator_pos_iff`, `PaperLib.AlgebraicGeometry.genusZeroKCorrelator_comp_equiv`, `PaperLib.AlgebraicGeometry.genusZeroKCorrelator_eq_psi_of_sum_eq`: selection rule, $S_n$-invariance, three-point normalization, and boundary agreement with `PaperLib.AlgebraicGeometry.genusZeroPsiCorrelator`.
- `PaperLib.AlgebraicGeometry.genusZeroKCorrelator_string`, `PaperLib.AlgebraicGeometry.eq_cast_genusZeroKCorrelator_of_string`: exact K-theoretic string equation and recursive uniqueness in any commutative semiring.
- `PaperLib.AlgebraicGeometry.coeff_genusZeroKPotential_eq_correlator_div`, `PaperLib.AlgebraicGeometry.coeff_pderiv_zero_genusZeroKPotential`: bridge between the descendant potential and correlators, and the exact K-theoretic genus-zero string PDE.
- `PaperLib.AlgebraicGeometry.lagrangeFixedPoint_eq`, `PaperLib.AlgebraicGeometry.lagrangeFixedPoint_unique`, `PaperLib.AlgebraicGeometry.lagrange_inversion_nilp`: fixed-point existence/uniqueness and the formal Lagrange--Bürmann inversion formula over nilpotent ideals via algebraic Laurent residues.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Stanley 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Lee 2004](https://doi.org/10.1215/s0012-7094-04-12131-1), *Quantum K-theory, I: Foundations*; [Givental 2000](https://doi.org/10.1307/mmj/1030132720), *On the WDVV equation in quantum K-theory*; [Gessel 1987](https://doi.org/10.1016/0097-3165(87)90013-6), *A combinatorial proof of the multivariable Lagrange inversion formula*


### Matrix Formal Power Series Coefficient Extraction and Neumann Series Inversion

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.MatrixSeriesInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/MatrixSeriesInversion.lean) · 37 public theorems · 6 definitions · 628 lines

Flags: 1 formalization caveat

Reusable matrix-valued formal power series calculus over an arbitrary commutative ring `R` and finite index type `B`, proved using only standard Lean axioms:

1. **Degreewise coefficient extraction and constant-matrix lifting**: `PaperLib.Matrix.coeffPowerSeries d M` extracts the degree-`d` coefficient matrix of `M : Matrix B B (PowerSeries R)`, satisfying `R`-linearity (`zero`, `add`, `smul`, `sum`, `neg`, `sub`), `coeffPowerSeries_one`, and the matrix Cauchy product formula `coeffPowerSeries_mul`. The ring homomorphism `PaperLib.Matrix.powerSeriesC : Matrix B B R →+* Matrix B B (PowerSeries R)` embeds constant matrices entrywise via `PowerSeries.C`.
2. **Matrix geometric / Neumann series inversion**: Given an invertible base matrix `g : Matrix B B R` (`hg : IsUnit g.det`) and a perturbation `F' : Matrix B B (PowerSeries R)` with zero constant term (`hF'`), `PaperLib.Matrix.geomSeriesInv` constructs `(powerSeriesC g + F')⁻¹` entrywise so that its degree-`d` coefficient matrix equals $\sum_{m=0}^{d} (-1)^m g^{-1} (F' g^{-1})^m \big|_{q^d}$, proves two-sided inversion `mul_geomSeriesInv` and `geomSeriesInv_mul`, unitness `isUnit_powerSeriesC_add`, uniqueness of one-sided inverses `eq_geomSeriesInv_of_mul_eq_one`, and the explicit bilinear contraction formula `sum_mul_geomSeriesInv_mul_eq` for vectors `u, v : B → PowerSeries R`.
3. **Concrete `[Nontrivial R]` witnesses**: An explicit `Fin 2` upper-triangular unipotent plus lower-shear witness verifying nontrivial invertibility and degree-1 expansion, alongside negative witnesses on `Fin 2` where a nonzero constant term in `F'` destroys invertibility.

**Main definitions**

- `PaperLib.Matrix.coeffPowerSeries`: degree-`d` coefficient matrix of a matrix of formal power series.
- `PaperLib.Matrix.powerSeriesC`: ring homomorphism embedding constant matrices into `Matrix B B (PowerSeries R)` entrywise via `PowerSeries.C`.
- `PaperLib.Matrix.geomSeriesInv`: matrix Neumann geometric-series inverse of `powerSeriesC g + F'`.
- `PaperLib.Matrix.upperTriangularTwo`, `PaperLib.Matrix.lowerShearTwo`: concrete `2 × 2` test matrices over `R` and `PowerSeries R`.

**Main results**

- `PaperLib.Matrix.ext_coeffPowerSeries`, `PaperLib.Matrix.coeffPowerSeries_zero`, `PaperLib.Matrix.coeffPowerSeries_add`, `PaperLib.Matrix.coeffPowerSeries_smul`, `PaperLib.Matrix.coeffPowerSeries_sum`, `PaperLib.Matrix.coeffPowerSeries_neg`, `PaperLib.Matrix.coeffPowerSeries_sub`, `PaperLib.Matrix.coeffPowerSeries_one`, `PaperLib.Matrix.coeffPowerSeries_mul`: linearity, extensionality, and Cauchy product formula.
- `PaperLib.Matrix.coeffPowerSeries_powerSeriesC`, `PaperLib.Matrix.powerSeriesC_mul`, `PaperLib.Matrix.powerSeriesC_one`, `PaperLib.Matrix.coeffPowerSeries_powerSeriesC_mul`, `PaperLib.Matrix.coeffPowerSeries_mul_powerSeriesC`: constant-matrix embedding lemmas.
- `PaperLib.Matrix.coeffPowerSeries_geomSeriesInv`, `PaperLib.Matrix.coeffPowerSeries_zero_geomSeriesInv`, `PaperLib.Matrix.mul_geomSeriesInv`, `PaperLib.Matrix.geomSeriesInv_mul`, `PaperLib.Matrix.isUnit_powerSeriesC_add`, `PaperLib.Matrix.eq_geomSeriesInv_of_mul_eq_one`, `PaperLib.Matrix.eq_geomSeriesInv_of_eq_one_mul`, `PaperLib.Matrix.geomSeriesInv_zero`, `PaperLib.Matrix.coeff_sum_mul_geomSeriesInv_mul`, `PaperLib.Matrix.sum_mul_geomSeriesInv_mul_eq`: Neumann-series inversion, uniqueness, and bilinear contraction formula.
- `PaperLib.Matrix.isUnit_det_upperTriangularTwo`, `PaperLib.Matrix.isUnit_powerSeriesC_upperTriangularTwo_add_shear`, `PaperLib.Matrix.not_isUnit_powerSeriesC_one_add_neg_one`, `PaperLib.Matrix.not_isUnit_powerSeriesC_one_add_projZero`: positive and negative `Fin 2` witnesses over any nontrivial commutative ring.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Brewer 1981](https://openalex.org/W595528308), *Power series over commutative rings*; [Lee 2004](https://doi.org/10.1215/s0012-7094-04-12131-1), *Quantum K-theory, I: Foundations*


### Exact Ordinary Genus-Zero K-Theoretic J-Function and Two-Way Range Theorem

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.OrdinaryJFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/OrdinaryJFunction.lean) · 24 public theorems · 6 definitions · 1,437 lines

This module formalizes the ordinary genus-zero K-theoretic $J$-function of a point and the Coates--Givental / Y.-P. Lee exact closed-form factorization and two-way range characterization over nilpotent ideals in commutative $\mathbb{Q}$-algebras. All declarations are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.AlgebraicGeometry.nilpExpPole`: truncated polar exponential $\exp_N(\tau / (1 - q)) = \exp_N(-\tau / u) \in A(\!(u)\!)$ over a commutative $\mathbb{Q}$-algebra $A$.
- `PaperLib.AlgebraicGeometry.expPoleSeries`: formal generating series $\exp(-w / u) \in A(\!(u)\!)[\![w]\!]$.
- `PaperLib.AlgebraicGeometry.polarTerm`: the $n$-th polar correlator term $\langle t(L_1 - 1), \dots, t(L_n - 1), (1 - q L_{n+1})^{-1} \rangle_{0, n + 1} \in A(\!(u)\!)$.
- `PaperLib.AlgebraicGeometry.ordinaryJ`: the ordinary genus-zero K-theoretic $J$-function of a point, $\mathcal{J}_{\mathrm{pt}}^{\mathrm{ord}}(t) \in A(\!(u)\!)$.
- `PaperLib.AlgebraicGeometry.ordinaryJFactor`: the power-series factor $p_t(u) = 1 - \sum_{m \ge 0} (h^{(m+1)})|_N(\tau)\,u^m \in A[\![u]\!]$ in the closed form of $\mathcal{J}_{\mathrm{pt}}^{\mathrm{ord}}(t)$.

**Main results**

- `PaperLib.AlgebraicGeometry.nilpExpPole_add`, `PaperLib.AlgebraicGeometry.nilpExpPole_neg_mul`, `PaperLib.AlgebraicGeometry.nilpExpPole_eq_of_le`, `PaperLib.AlgebraicGeometry.map_nilpExpPole`: additive exponential law, inverse law, cutoff stability, and functoriality for `nilpExpPole`.
- `PaperLib.AlgebraicGeometry.smul_polarTerm_eq`, `PaperLib.AlgebraicGeometry.map_ordinaryJ`, `PaperLib.AlgebraicGeometry.ordinaryJ_eq_of_le`: Borel-transformed exponential cancellation identity, $\mathbb{Q}$-algebra functoriality, and nilpotency-bound stability.
- `PaperLib.AlgebraicGeometry.ordinaryJ_eq_exp_mul`, `PaperLib.AlgebraicGeometry.ordinaryJ_C`: exact closed-form factorization $\mathcal{J}_{\mathrm{pt}}^{\mathrm{ord}}(t) = (-u)\,\exp_N(\tau/(-u))\,p_t(u)$ and its constant-input specialization.
- `PaperLib.AlgebraicGeometry.mem_range_ordinaryJ_iff`, `PaperLib.AlgebraicGeometry.eq_of_neg_X_mul_nilpExpPole_mul_eq`: exact two-way range characterization on $J[\![u]\!]$ and uniqueness of the $(\tau, p)$ factorization.
- `PaperLib.AlgebraicGeometry.zero_notMem_range_ordinaryJ`, `PaperLib.AlgebraicGeometry.exists_mem_cone_notMem_range_ordinaryJ`: zero exclusion and strict containment inside the swept cone over any nontrivial commutative $\mathbb{Q}$-algebra.

**Sources**: [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Guest 1997](https://doi.org/10.1017/cbo9781139174848), *Harmonic Maps, Loop Groups, and Integrable Systems*; [Givental 2000](https://doi.org/10.1307/mmj/1030132720), *On the WDVV equation in quantum K-theory*; [Lee 2004](https://doi.org/10.1215/s0012-7094-04-12131-1), *Quantum K-theory, I: Foundations*; [Coates & Givental 2007](https://doi.org/10.4007/annals.2007.165.15), *Quantum Riemann-Roch, Lefschetz and Serre*


### Rational Function Polarization, Localizations, and Adams Automorphisms

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.RatFuncPolarization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/RatFuncPolarization.lean) · 110 public theorems · 19 definitions · 1,192 lines

Flags: 1 formalization caveat

Reusable algebraic infrastructure on `RatFunc K`, `PowerSeries K`, and `LaurentSeries K`, proved under standard Lean axioms:

1. **Canonical polarization `RatFunc K = K_+ ⊕ K_-`** over any field `K`: `PaperLib.RatFunc.laurentPolyAlgHom` embeds `K[T;T⁻¹]` into `K⟮X⟯` (`PaperLib.RatFunc.laurentPolySubmodule K`), complementary to `PaperLib.RatFunc.reducedSubmodule K` (regular at `0`, vanishing at `∞`), giving `PaperLib.RatFunc.isCompl_laurentPoly_reduced`, projections `PaperLib.RatFunc.polarPlusProj` / `PaperLib.RatFunc.polarMinusProj`, and `PaperLib.RatFunc.polarizationEquiv : K⟮X⟯ ≃ₗ[K] K[T;T⁻¹] × K_-`.
2. **Localization ring homomorphisms `RatFunc K →+* LaurentSeries K`** at `ζ⁻¹ ∈ Kˣ`: `PaperLib.RatFunc.shiftLaurentHom`, `PaperLib.RatFunc.locAtOneHom`, regularity/unit criteria, exact pole-splitting and cotangent-twist pole cancellation (`CharZero K`), and a negative witness over `ℚ`.
3. **Adams scaling automorphisms** `q ↦ q^m` and `q ↦ q^{1/m}` (`1 ≤ m`, `CharZero K`) on `PowerSeries K` (`PaperLib.PowerSeries.qPowSubst`, `PaperLib.PowerSeries.qRootSeries`, `PaperLib.PowerSeries.qRootSubst`, `PaperLib.PowerSeries.adamsSubstEquiv`) and `LaurentSeries K` (`PaperLib.LaurentSeries.adamsEquiv`), plus principal-part identities at roots of unity.

**Main definitions**

- `PaperLib.RatFunc.laurentPolyAlgHom`, `PaperLib.RatFunc.laurentPolySubalgebra`, `PaperLib.RatFunc.laurentPolySubmodule`, `PaperLib.RatFunc.laurentPolyEquiv`, `PaperLib.RatFunc.reducedSubmodule`, `PaperLib.RatFunc.polarPlusProj`, `PaperLib.RatFunc.polarMinusProj`, `PaperLib.RatFunc.polarizationEquiv`.
- `PaperLib.RatFunc.shiftPolyHom`, `PaperLib.RatFunc.shiftLaurentHom`, `PaperLib.RatFunc.locAtOneHom`.
- `PaperLib.PowerSeries.qPowSubst`, `PaperLib.PowerSeries.adamsCoord`, `PaperLib.PowerSeries.qRootSeries`, `PaperLib.PowerSeries.qRootSubst`, `PaperLib.PowerSeries.adamsSubstEquiv`, `PaperLib.LaurentSeries.adamsEquiv`.

**Main results**

- `PaperLib.RatFunc.isCompl_laurentPoly_reduced`: canonical direct-sum splitting `RatFunc K = K_+ ⊕ K_-`.
- `PaperLib.RatFunc.shiftLaurentHom_div_mem_powerSeries`, `PaperLib.RatFunc.shiftLaurentHom_inv_one_sub_X_pow_isUnit`, `PaperLib.RatFunc.inv_one_sub_X_pow_sub_div_one_sub`, `PaperLib.RatFunc.locAtOneHom_inv_one_sub_X_pow_sub_div_one_sub`, `PaperLib.RatFunc.cotangentTwist_pair_regular`, `PaperLib.RatFunc.inv_one_sub_X_shift_not_mem_laurentPoly`, `PaperLib.RatFunc.mem_laurentPolySubmodule_of_forall_shiftLaurentHom_mem_powerSeries`.
- `PaperLib.PowerSeries.qRootSeries_eq_binomialSeries`, `PaperLib.LaurentSeries.inv_one_sub_one_add_X_pow_sub_mem_powerSeries`, `PaperLib.LaurentSeries.inv_one_sub_adamsEquiv_symm_sub_mem_powerSeries`, `PaperLib.LaurentSeries.adamsEquiv_symm_shiftLaurentHom_inv_one_sub_X_pow_mul`, `PaperLib.LaurentSeries.adamsEquiv_symm_shiftLaurentHom_inv_one_sub_X_pow_isUnit`.
- `PaperLib.LaurentSeries.adamsEquiv_symm_shiftLaurentHom_inv_one_sub_X_pow_mul_sub_mem_powerSeries`

**Sources**: [Guest 1997](https://doi.org/10.1017/cbo9781139174848), *Harmonic Maps, Loop Groups, and Integrable Systems*; [Knutson 1973](https://openalex.org/W593680020), *Lambda-Rings and the Representation Theory of the Symmetric Group*; [Givental & Lee 2003](https://doi.org/10.1007/s00222-002-0250-y), *Quantum K-theory on flag manifolds, finite-difference Toda lattices and quantum groups*; [Coates & Givental 2007](https://doi.org/10.4007/annals.2007.165.15), *Quantum Riemann-Roch, Lefschetz and Serre*; [Lee 2004](https://doi.org/10.1215/s0012-7094-04-12131-1), *Quantum K-theory, I: Foundations*


### Givental Symplectic Loop Space for Quantum K-Theory

`PaperLib.AlgebraicGeometry.Enumerative.QuantumKTheory.SymplecticLoop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/QuantumKTheory/SymplecticLoop.lean) · 99 public theorems · 13 definitions · 1,329 lines

Formal loop-space symplectic geometry underlying genus-0 permutation-equivariant and fake quantum K-theory in local coordinate $u = q - 1$, where $R\llbracket X \rrbracket$ models formal power series in $u = q - 1$ and $R((X)) = \mathrm{HahnSeries}\;\mathbb{Z}\;R$ models formal Laurent series near $q = 1$:

1. **The $q \mapsto q^{-1}$ involution**: Over any commutative ring $R$ (no field or characteristic assumptions), `PaperLib.PowerSeries.oneAddXInv` $= (1 + u)^{-1}$ and `PaperLib.PowerSeries.invQSeries` $= -u (1 + u)^{-1}$ induce ring-automorphism involutions `PaperLib.PowerSeries.invQEquiv R` and `PaperLib.LaurentSeries.invQEquiv R` representing $f(q) \mapsto f(q^{-1})$.
2. **Scalar Givental residue symplectic form**: Over any commutative ring $R$, $$\Omega(f, g) := -\bigl(\mathrm{invQEquiv}\;R\;f \cdot g \cdot \mathrm{oneAddXInv}\;R\bigr) .\mathrm{coeff}\;(-1)$$ satisfies exact change-of-variables residue invariance (`PaperLib.LaurentSeries.coeff_neg_one_invQEquiv_mul_oneAddXInv`), is skew-symmetric and alternating (including characteristic $2$), has normalization $\Omega(1, -u^{-1}) = 1$, evaluates on monomials as $\Omega(u^a, u^{-b}) = (-1)^b \binom{b - 1}{a}$ ($b \ge 1$), is nondegenerate, and makes `LaurentSeries.polarSubmodule R R` ($\hat{\mathcal{K}}_-$) and `TauCeti.LaurentSeries.lattice R R 0` ($\hat{\mathcal{K}}_+$) complementary exact Lagrangian submodules.
3. **Vector-valued Givental symplectic form**: For an $R$-algebra $K_0$ and functional $\varphi : K_0 \to_R R$, the basis-free tensor form $\Omega^X(a \otimes f, c \otimes g) = \varphi(a c)\,\Omega(f, g)$ on $K_0 \otimes_R R((X))$ is alternating whenever $\varphi(a c) = \varphi(c a)$ (in particular for symmetric Frobenius functionals). The complementary submodules $\hat{\mathcal{K}}_-^X$ and $\hat{\mathcal{K}}_+^X$ are always isotropic, and given either a finite symmetric dual basis over a commutative ring $R$ or a finite-dimensional symmetric Frobenius algebra over a field $K$, $\Omega^X$ is nondegenerate and both submodules are exact Lagrangian. Geometric specializations verify $X = \mathrm{pt}$ ($K_0 = \mathbb{Q}$) and $X = \mathbb{P}^1$ ($K_0 = \mathbb{Q}[\varepsilon]$ with Euler characteristic $\chi(a + b\varepsilon) = a + b$), alongside separation checks over $\mathbb{Z}$ and $\mathbb{Z}/2\mathbb{Z}$.

**Main definitions**

- `PaperLib.PowerSeries.oneAddXInv`, `PaperLib.PowerSeries.invQSeries`, `PaperLib.PowerSeries.invQEquiv`: the $q \mapsto q^{-1}$ involution on formal power series.
- `PaperLib.LaurentSeries.invQRingHom`, `PaperLib.LaurentSeries.invQEquiv`: localization of the $q \mapsto q^{-1}$ involution to formal Laurent series.
- `PaperLib.LaurentSeries.giventalSymplecticForm`: scalar Givental residue symplectic form on $R((X))$.
- `PaperLib.AlgebraicGeometry.holomorphicLoopSubmodule`, `PaperLib.AlgebraicGeometry.polarLoopSubmodule`, `PaperLib.AlgebraicGeometry.giventalVectorSymplecticForm`: loop-space polarization and vector-valued Givental symplectic form on $K_0 \otimes_R R((X))$.
- `PaperLib.AlgebraicGeometry.p1EulerChar`, `PaperLib.AlgebraicGeometry.p1Basis`, `PaperLib.AlgebraicGeometry.p1DualBasis`: $K^0(\mathbb{P}^1) \otimes \mathbb{Q}$ Euler characteristic and Poincaré-dual basis.

**Main results**

- `PaperLib.LaurentSeries.coeff_neg_one_invQEquiv_mul_oneAddXInv`, `PaperLib.LaurentSeries.giventalSymplecticForm_swap`, `PaperLib.LaurentSeries.giventalSymplecticForm_self`, `PaperLib.LaurentSeries.giventalSymplecticForm_one_neg_inv_X`, `PaperLib.LaurentSeries.giventalSymplecticForm_single_nat_neg`, `PaperLib.LaurentSeries.orthogonal_lattice_zero_eq`, `PaperLib.LaurentSeries.orthogonal_polarSubmodule_eq`, `PaperLib.LaurentSeries.isLagrangian_lattice_zero`, `PaperLib.LaurentSeries.isLagrangian_polarSubmodule`, `PaperLib.LaurentSeries.giventalSymplecticForm_nondegenerate`
- `PaperLib.AlgebraicGeometry.isCompl_polarLoopSubmodule_holomorphicLoopSubmodule`, `PaperLib.AlgebraicGeometry.sum_apply_mul_smul_eq_self`, `PaperLib.AlgebraicGeometry.orthogonal_holomorphicLoopSubmodule_eq_of_dualBasis`, `PaperLib.AlgebraicGeometry.orthogonal_polarLoopSubmodule_eq_of_dualBasis`, `PaperLib.AlgebraicGeometry.giventalVectorSymplecticForm_nondegenerate_of_dualBasis`, `PaperLib.AlgebraicGeometry.orthogonal_holomorphicLoopSubmodule_eq`, `PaperLib.AlgebraicGeometry.orthogonal_polarLoopSubmodule_eq`, `PaperLib.AlgebraicGeometry.giventalVectorSymplecticForm_nondegenerate`
- Specializations and separation results: `PaperLib.LaurentSeries.giventalSymplecticForm_int_separation`, `PaperLib.LaurentSeries.not_isLagrangian_bot_int`, `PaperLib.LaurentSeries.not_isLagrangian_top_int`, `PaperLib.AlgebraicGeometry.isSymmetricFrobeniusFunctional_id_rat`, `PaperLib.AlgebraicGeometry.isSymmetricFrobeniusFunctional_p1EulerChar`, `PaperLib.AlgebraicGeometry.giventalVectorSymplecticForm_p1_nondegenerate`

**Sources**: [Guest 1997](https://doi.org/10.1017/cbo9781139174848), *Harmonic Maps, Loop Groups, and Integrable Systems*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Givental 2000](https://doi.org/10.1307/mmj/1030132720), *On the WDVV equation in quantum K-theory*; [Givental & Lee 2003](https://doi.org/10.1007/s00222-002-0250-y), *Quantum K-theory on flag manifolds, finite-difference Toda lattices and quantum groups*; [Coates & Givental 2007](https://doi.org/10.4007/annals.2007.165.15), *Quantum Riemann-Roch, Lefschetz and Serre*


### Grassmannian Plücker Degrees, Catalan Line Counts, and Lines on Hypersurfaces

`PaperLib.AlgebraicGeometry.Enumerative.SchubertDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/SchubertDegree.lean) · 33 public theorems · 8 definitions · 935 lines

Characteristic-free enumerative Schubert calculus on Grassmannians and Fano schemes of lines on projective hypersurfaces. Over any commutative ring `R`, we define the Grassmannian Plücker degree `deg_{Pl}(k, m; R) = deg_{k, m}(σ_1^{k m})`, the tautological symmetric-power top Chern polynomial `P_d(x_0, x_1) = ∏_{j = 0}^d ((d - j) x_0 + j x_1) ∈ Λ_2(R)` of `Sym^d S^∨`, the Fano line-incidence class `γ_{m, d}(R) ∈ S_{2, m}(R)`, and the enumerative line count `L_{m, d}(R) = deg_{2, m}(γ_{m, d}(R))`.

**Main declarations**

- `MvPolynomial.schubertPluckerDegree`, `MvPolynomial.fanoSymPowerPoly`, `MvPolynomial.fanoLineClass`, `MvPolynomial.fanoLineCount`.
- `YoungDiagram.card_eq_succ_and_interlacedBy_iff`, `YoungDiagram.existsUnique_isCorner_erase_eq`, `YoungDiagram.fitsInBox_erase`.
- `MvPolynomial.specialSchubertClass_one_pow`, `MvPolynomial.specialSchubertClass_one_pow_eq_zero`, `MvPolynomial.schubertPluckerDegree_eq_standardCount_boxTop`, `TauCeti.standardCount_boxTop_mul_prod_hookLength`, `TauCeti.standardCount_boxTop_mul_prod_factorial`, `TauCeti.standardCount_boxTop_two_eq_catalan`, `MvPolynomial.schubertPluckerDegree_two_eq_catalan`, `MvPolynomial.schubertPluckerDegree_two_two`.
- `MvPolynomial.isHomogeneous_coe_fanoSymPowerPoly`, `MvPolynomial.finrank_homogeneousSubmodule_fin_two_eq_deg_fanoSymPowerPoly`, `MvPolynomial.fanoLineCount_eq_zero_of_ne`, `MvPolynomial.fanoLineClass_one_one`, `MvPolynomial.fanoLineCount_one_one`, `MvPolynomial.fanoLineClass_two_three`, `MvPolynomial.fanoLineCount_two_three`, `MvPolynomial.fanoLineClass_three_five`, `MvPolynomial.fanoLineCount_three_five`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.SchubertDegree` (Enumerative.SchubertDegree). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.SchubertDegree` (Enumerative.SchubertDegree). (15 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.SchubertDegree` (Enumerative.SchubertDegree). (3 declarations; Kleiman & Laksov 1972; Kempf & Laksov 1974)

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Eisenbud & Harris 2016](https://doi.org/10.1017/cbo9781139062046), *3264 and All That*; [Kleiman & Laksov 1972](https://doi.org/10.1080/00029890.1972.11993188), *Schubert Calculus*; [Kempf & Laksov 1974](https://doi.org/10.1007/bf02392111), *The determinantal formula of Schubert calculus*


### Graded WDVV Equations, Dubrovin Pencil Connection, and Quasihomogeneity

`PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/Enumerative/WDVVFrobeniusPotential/FrobeniusDubrovinConnection.lean) · 98 public theorems · 17 definitions · 1,374 lines

Formalization of the $\mathbb{Z}/2$-graded Frobenius algebra characterization of WDVV, Dubrovin–Givental's meromorphic pencil connection and spectral flatness, Euler quasihomogeneity, and realizations on $\mathbb{P}^2$ and super-graded $T^2$, under standard Lean axioms.

**Main declarations**

- Signs, WDVV & prepotentials: `wdvvSign`, `SatisfiesWDVVEquation`, `prepotentialThirdDeriv`, `satisfiesWDVVEquation_prepotential_iff_algebraicGeometry`.
- Big quantum algebra: `bigQuantumStructureConst`, `bigQuantumProduct`, `bigPoincarePairing`, `inv_metric_even_of_parity`, `wdvv_iff_bigQuantumProduct_associative`.
- Dubrovin pencil: `bigQuantumMulOp`, `dubrovinPencilConnection`, `dubrovinCurvature`, `dubrovinCurvature_eq_spectral_sum`, `dubrovinPencilConnection_flat_iff_wdvv`.
- Quasihomogeneity & witnesses: `eulerDeriv`, `IsQuasihomogeneousPotential`, `eulerDeriv_bigQuantumStructureConst`, `p2_kontsevich_curve_counts`, `p2_dubrovinPencilConnection_flat`, `t2_satisfiesWDVVEquation`, `not_satisfiesWDVVEquation_nonAssocPrepotential`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (15 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (15 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (15 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (15 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (15 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (15 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)
- *theorem, close match* — Proved theorems and structural identities in `PaperLib.AlgebraicGeometry.Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection` (Enumerative.WDVVFrobeniusPotential.FrobeniusDubrovinConnection). (8 declarations; Dubrovin 1996; Kontsevich & Manin 1994; Witten 1990)

**Sources**: [Manin 1999](https://doi.org/10.1090/coll/047), *Frobenius Manifolds, Quantum Cohomology, and Moduli Spaces*; [Cox & Katz 1999](https://doi.org/10.1090/surv/068), *Mirror Symmetry and Algebraic Geometry*; [Dubrovin 1996](https://doi.org/10.1007/bfb0094793), *Geometry of 2D topological field theories*; [Kontsevich & Manin 1994](https://doi.org/10.1007/bf02101490), *Gromov-Witten classes, quantum cohomology, and enumerative geometry*; [Witten 1990](https://doi.org/10.4310/sdg.1990.v1.n1.a5), *Two-dimensional gravity and intersection theory on moduli space*


