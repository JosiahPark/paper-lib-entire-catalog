# Selection

Area `PaperLib.MeasureTheory.Selection` of DeepMind's PaperLib: 5 modules, 104 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HyperplaneSelection` | 5 | Borel Selection of Dominating Hyperplanes |
| `JankovVonNeumannFilippov/FilippovImplicitSelection` | 31 | Effros Measurability, Castaing Representations, Measurable Maximum, and Filippov Selection |
| `KuratowskiRyllNardzewski/CastaingSelection` | 32 | Kuratowski–Ryll-Nardzewski Selection, Castaing Representation, and Filippov's Lemma |
| `LowerSemicontinuousMin` | 3 | Parametric Fatou Lower Semicontinuity and Measurable Argmin Selection |
| `MeasurableMultifunction/KuratowskiRyllNardzewski` | 33 | Weakly Measurable Multifunctions, Kuratowski–Ryll-Nardzewski Selection, and Filippov's Lemma |

### Borel Selection of Dominating Hyperplanes

`PaperLib.MeasureTheory.Selection.HyperplaneSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Selection/HyperplaneSelection.lean) · 5 public theorems · 0 definitions · 835 lines

This module proves Clerico's Borel hyperplane selection theorem (Clerico, *Borel Selection of Dominating Hyperplanes*, 2026, Corollary 3) unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), together with its finite-dimensional inner-product corollary and domain-authentic positive and sharpness witnesses.

**Main declarations**

- `PaperLib.Convex.exists_supNormBall_dotProduct_ge_iff`: finite-dimensional sup-norm ball domination criterion via `(m + 1)`-point convex combinations.
- `PaperLib.MeasureTheory.exists_measurable_dotProduct_hyperplane_selection`: Borel selection of a dominating hyperplane in `Fin m → ℝ`.
- `PaperLib.MeasureTheory.exists_measurable_inner_hyperplane_selection`: Borel selection of a dominating hyperplane in a finite-dimensional real inner-product space `E`.
- `PaperLib.Convex.exists_supNormBall_dotProduct_ge_fin_one_sharp`, `PaperLib.MeasureTheory.exists_not_measurable_hyperplane_selection_without_upperSemianalytic`: sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Clerico's Borel hyperplane selection theorem (and inner-product corollary), convex sup-norm domination duality, quadratic witness, and sharpness counterexample without upper semi-analyticity. (5 declarations; Clerico 2026; Rockafellar 1970)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Clerico 2026](https://doi.org/10.48550/arxiv.2603.19973), *Borel selection of dominating hyperplanes*


### Effros Measurability, Castaing Representations, Measurable Maximum, and Filippov Selection

`PaperLib.MeasureTheory.Selection.JankovVonNeumannFilippov.FilippovImplicitSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Selection/JankovVonNeumannFilippov/FilippovImplicitSelection.lean) · 31 public theorems · 1 definitions · 1,201 lines

This module develops the measurable-selection toolkit for correspondences (set-valued maps) into Polish and separable metric spaces under standard Lean axioms, covering Castaing representations, distance-function characterizations of Effros weak measurability, Carathéodory joint measurability and image preservation, Jankov–von Neumann measurable projection and uniformization, the Aliprantis–Border measurable maximum theorem, and Filippov's implicit measurable-control selection lemma.

**Main results**

- `PaperLib.MeasureTheory.Selection.castaingRepresentation_iff_closedEffrosMeas`: Castaing representation characterizing Effros weak measurability of nonempty closed-valued correspondences into Polish Borel spaces.
- `PaperLib.MeasureTheory.Selection.measurable_infDist_of_isEffrosMeasurable`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_of_forall_measurable_infDist`, `PaperLib.MeasureTheory.Selection.effrosMeasurable_iff_forall_measurable_infDist`, `PaperLib.MeasureTheory.Selection.effrosMeasurable_tfae_infDist_castaing`: distance-function characterization and three-way `List.TFAE` equivalence for Effros weak measurability on separable and complete separable metric spaces.
- `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_closure`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_iUnion`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_inter_isOpen`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_comp_measurable`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_Icc`: stability of Effros measurability under topological closure, countable unions, open intersections, measurable pullbacks, and moving compact intervals.
- `PaperLib.MeasureTheory.Selection.measurable_caratheodory_uncurry`, `PaperLib.MeasureTheory.Selection.measurable_comp_of_caratheodory`, `PaperLib.MeasureTheory.Selection.measurable_infDist_comp_of_isEffrosMeasurable`, `PaperLib.MeasureTheory.Selection.measurableSet_mem_of_isEffrosMeasurable`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_image_caratheodory`, `PaperLib.MeasureTheory.Selection.measurableSet_mem_image_caratheodory`: Carathéodory joint measurability, pointwise membership loci, and image correspondences.
- `PaperLib.MeasureTheory.Selection.measurableProjection_analytic_nullMeasurable`, `PaperLib.MeasureTheory.Selection.measurableProjection_analytic_of_complete`, `PaperLib.MeasureTheory.Selection.jankovVonNeumann_measurableSelection_ae_on_proj`, `PaperLib.MeasureTheory.Selection.jankovVonNeumann_measurableSelection_ae`, `PaperLib.MeasureTheory.Selection.jankovVonNeumann_measurableSelection_on_proj_of_complete`, `PaperLib.MeasureTheory.Selection.jankovVonNeumann_measurableSelection_of_complete`: Jankov–von Neumann measurable projection and uniformization theorems over general and complete `SFinite` measure spaces.
- `PaperLib.MeasureTheory.Selection.measurable_sInf_caratheodoryIntegrand`, `PaperLib.MeasureTheory.Selection.measurable_sSup_caratheodoryIntegrand`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_argmin_caratheodoryIntegrand`, `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_argmax_caratheodoryIntegrand`, `PaperLib.MeasureTheory.Selection.measurableArgmin_caratheodoryIntegrand_exists`, `PaperLib.MeasureTheory.Selection.measurableArgmax_caratheodoryIntegrand_exists`: Aliprantis–Border measurable maximum, argmin/argmax correspondences, and everywhere measurable optimal selectors.
- `PaperLib.MeasureTheory.Selection.isEffrosMeasurable_filippovFiber`, `PaperLib.MeasureTheory.Selection.filippovImplicitLemma_compactControl_select`, `PaperLib.MeasureTheory.Selection.filippovImplicitLemma_ae_compactControl_select`: Filippov's implicit measurable-control selection lemma everywhere and `μ`-almost everywhere without completeness of `μ`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*


### Kuratowski–Ryll-Nardzewski Selection, Castaing Representation, and Filippov's Lemma

`PaperLib.MeasureTheory.Selection.KuratowskiRyllNardzewski.CastaingSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Selection/KuratowskiRyllNardzewski/CastaingSelection.lean) · 32 public theorems · 7 definitions · 1,162 lines

This module develops the measurable selection theory of set-valued maps (multifunctions) $F : \Omega \to \mathcal{P}(X)$ from a measurable space into a metric or Polish Borel space under `PaperLib.MeasureTheory.Selection`:

1. **Weakly (Effros) measurable and closed-measurable multifunctions**: definitions, projection and closure properties (constants, singletons, pointwise closures, countable unions, measurable precomposition, $\sigma$-algebra monotonicity), and the implication from closed-hitting to open-hitting measurability in pseudo-metric spaces.
2. **Metric characterizations**: equivalence of weak measurability with measurability of hitting events for open balls centered along a countable dense sequence with positive rational radii, and equivalence with measurability of the distance functions $\omega \mapsto \mathrm{dist}(x, F(\omega))$ in separable metric spaces.
3. **Kuratowski–Ryll-Nardzewski measurable selection theorem**: an explicit lexicographic `Nat.find` construction on $2^{-n}$-balls producing a Cauchy sequence of measurable approximate selectors converging pointwise to a measurable selector in complete separable metric spaces (`PaperLib.MeasureTheory.Selection.kuratowskiRyllNardzewski_cauchy_sequence`), complementing `TauCeti.exists_measurable_forall_mem` on general Polish Borel spaces.
4. **Castaing's dense countable representation theorem and graph measurability**: equivalence between weak measurability and existence of a countable dense sequence of measurable selectors for nonempty closed-valued multifunctions into Polish Borel spaces, together with measurability of the multifunction graph in the product $\sigma$-algebra.
5. **Carathéodory maps and Filippov's implicit measurable inverse lemma**: superposition measurability for Carathéodory maps $g(\omega, u(\omega))$, weak measurability of compact solution fibers $\{u \in F(\omega) \mid g(\omega, u) = y(\omega)\}$, and existence of measurable implicit inverses.
6. **Internal non-vacuity and sharpness checks**: concrete examples on $\mathbb{R}$ and pullback $\sigma$-algebra counterexamples showing that weak measurability cannot be omitted.

**Main definitions**

- `PaperLib.MeasureTheory.Selection.IsWeaklyMeasurableMultifunction`: open-hitting (weak / Effros) measurability of a multifunction into a topological space.
- `PaperLib.MeasureTheory.Selection.IsClosedMeasurableMultifunction`: closed-hitting measurability of a multifunction into a topological space.
- `PaperLib.MeasureTheory.Selection.IsCastaingSequence`: dense countable sequence of measurable selectors representing a multifunction pointwise by closure.
- `PaperLib.MeasureTheory.Selection.IsCaratheodoryMap`: maps measurable in the first variable and continuous in the second variable.

**Main results**

- `PaperLib.MeasureTheory.Selection.IsClosedMeasurableMultifunction.isWeaklyMeasurable`, `PaperLib.MeasureTheory.Selection.isClosedMeasurableMultifunction_const`, `PaperLib.MeasureTheory.Selection.isClosedMeasurableMultifunction_singleton`: closed-hitting producers and implication to weak measurability.
- `PaperLib.MeasureTheory.Selection.isWeaklyMeasurableMultifunction_iff_measurable_ball_hit`, `PaperLib.MeasureTheory.Selection.isWeaklyMeasurableMultifunction_iff_measurable_infDist`: rational-ball and distance-function characterizations of weak measurability.
- `PaperLib.MeasureTheory.Selection.kuratowskiRyllNardzewski_cauchy_sequence`: direct $2^{-n}$-ball lexicographic Cauchy construction for Kuratowski–Ryll-Nardzewski selection.
- `PaperLib.MeasureTheory.Selection.castaingRepresentation_iff_weaklyMeasurable`, `PaperLib.MeasureTheory.Selection.castaingRepresentation_iff_exists_isCastaingSequence`, `PaperLib.MeasureTheory.Selection.measurableSet_graph_of_weaklyMeasurable`: Castaing representation and graph measurability.
- `PaperLib.MeasureTheory.Selection.measurable_caratheodory_comp`, `PaperLib.MeasureTheory.Selection.isWeaklyMeasurableMultifunction_compact_fiber`, `PaperLib.MeasureTheory.Selection.filippov_implicitMeasurable_selector`: Carathéodory superposition measurability and Filippov's implicit measurable selection lemma.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Parametric Fatou Lower Semicontinuity and Measurable Argmin Selection

`PaperLib.MeasureTheory.Selection.LowerSemicontinuousMin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Selection/LowerSemicontinuousMin.lean) · 3 public theorems · 2 definitions · 387 lines

This module proves textbook results on lower semicontinuity of parametric Lebesgue integrals, coercive minimization on $\mathbb{R}$, and Borel measurable argmin selection for jointly lower semicontinuous extended-nonnegative kernels on $\mathbb{R} \times \mathbb{R}$ (proved directly from Mathlib via Kuratowski--Ryll-Nardzewski Cauchy ball refinement under standard Lean axioms):

- `PaperLib.MeasureTheory.Selection.lowerSemicontinuous_lintegral_of_continuous`: parametric Fatou lower semicontinuity for functions continuous in the parameter and measurable in the integration variable.
- `PaperLib.MeasureTheory.Selection.exists_isMinOn_univ_of_coercive`: global minimum attainment on $\mathbb{R}$ for coercive lower semicontinuous functions into $[0, \infty]$.
- `PaperLib.MeasureTheory.Selection.exists_measurable_isMinOn_real_of_lowerSemicontinuous`: Borel measurable argmin selector for jointly lower semicontinuous kernels $G : \mathbb{R} \times \mathbb{R} \to [0, \infty]$ with nonempty fiberwise minimizer sets.

**Public declarations** (extracted from source; the module docstring lists none)

`lowerSemicontinuous_lintegral_of_continuous`, `exists_isMinOn_univ_of_coercive`, `exists_measurable_isMinOn_real_of_lowerSemicontinuous`

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Weakly Measurable Multifunctions, Kuratowski–Ryll-Nardzewski Selection, and Filippov's Lemma

`PaperLib.MeasureTheory.Selection.MeasurableMultifunction.KuratowskiRyllNardzewski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/Selection/MeasurableMultifunction/KuratowskiRyllNardzewski.lean) · 33 public theorems · 6 definitions · 922 lines

This module develops the theory of weakly measurable (Effros-measurable) set-valued maps, closed-measurable set-valued maps, their distance-function characterization, an explicit Cauchy ball-refinement proof of the Kuratowski–Ryll-Nardzewski measurable selection theorem on complete separable metric spaces and Polish Borel spaces, the Castaing representation theorem, Carathéodory maps and joint measurability, Filippov's implicit measurable selection lemma for compact-valued multifunctions, and measurable graph corollaries.

**Main definitions**

- Inside `PaperLib.MeasureTheory.Selection.MeasurableMultifunction`:
- `IsWeaklyMeasurableMultifunction`: weak (open-hitting) measurability of `F : Ω → Set X`.
- `IsClosedMeasurableMultifunction`: closed-hitting measurability of `F : Ω → Set X`.
- `IsCastaingRepresentation`: countable dense sequence of measurable selectors of `F`.
- `IsCaratheodory`: maps `g : Ω → U → Y` measurable in `ω` and continuous in `u`.

**Main results**

- Inside `PaperLib.MeasureTheory.Selection.MeasurableMultifunction`:
- `isWeaklyMeasurableMultifunction_iff_isEffrosMeasurable`, `isWeaklyMeasurableMultifunction_const`, `isWeaklyMeasurableMultifunction_singleton`, `IsWeaklyMeasurableMultifunction.closure`, `IsWeaklyMeasurableMultifunction.iUnion`, `IsWeaklyMeasurableMultifunction.comp_measurable`, `IsClosedMeasurableMultifunction.isWeaklyMeasurable`: equivalence with `MeasureTheory.IsEffrosMeasurable`, closure properties of weak measurability, and the implication from closed-hitting to weak measurability in pseudo-metric spaces.
- `isWeaklyMeasurableMultifunction_iff_measurable_infDist`, `IsWeaklyMeasurableMultifunction.measurable_infDist`: distance-function characterization of weak measurability in separable metric spaces.
- `kuratowskiRyllNardzewski_cauchy_refinement`, `kuratowskiRyllNardzewski_exists_selector`: explicit recursive first-hitting-time Cauchy ball refinement and the Kuratowski–Ryll-Nardzewski measurable selection theorem.
- `IsCastaingRepresentation.isWeaklyMeasurable`, `castaingRepresentation_iff_weaklyMeasurable`: Castaing representation for nonempty closed-valued weakly measurable multifunctions into Polish Borel spaces.
- `measurable_caratheodory_comp`, `isWeaklyMeasurableMultifunction_compact_fiber`, `filippov_implicit_measurable_selection`: Carathéodory joint measurability and Filippov's implicit measurable selection lemma.
- `measurableSet_graph_of_isWeaklyMeasurable`: measurability of the graph of a closed-valued weakly measurable multifunction into a Polish Borel space.
- `not_exists_measurable_selection_singleton_comap_sq`: counterexample showing the singleton multifunction fails to admit a measurable selector under the pullback σ-algebra of `x ↦ x ^ 2`.

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


