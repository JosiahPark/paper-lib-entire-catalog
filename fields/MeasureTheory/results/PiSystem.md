# Pi System

Area `PaperLib.MeasureTheory.PiSystem` of DeepMind's PaperLib: 3 modules, 77 public theorems, 10 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `FunctionalMonotoneClass/ProductUniqueness` | 31 | Functional Monotone Classes and Uniqueness on Product Spaces |
| `MonotoneClass/DynkinMonotoneClass` | 22 | Sierpiński–Dynkin `π`-`λ` and Functional Monotone Class Theorems |
| `StandardBorelDisintegrate/RokhlinKernelDisintegration` | 24 | Countable `π`-Systems, Rokhlin Disintegration, and Blackwell's Borel Isomorphism |

### Functional Monotone Classes and Uniqueness on Product Spaces

`PaperLib.MeasureTheory.PiSystem.FunctionalMonotoneClass.ProductUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/PiSystem/FunctionalMonotoneClass/ProductUniqueness.lean) · 31 public theorems · 2 definitions · 1,144 lines

This module develops functional monotone class systems (in the sense of Dellacherie–Meyer and Sharpe) and derives sharp uniqueness criteria from generating `π`-systems for signed measures, complex measures, Markov and finite transition kernels, conditional expectations, and arbitrary or countable infinite product probability measures under `PaperLib.MeasureTheory.PiSystem`. Internal non-vacuity checks accompany the main theorems, together with a four-point sharpness counterexample showing that the `π`-system hypothesis cannot be dropped.

**Main definitions**

- `PaperLib.MeasureTheory.PiSystem.IsFunctionalMonotoneClass`: real vector space of functions `α → ℝ` containing the constant function `1` and closed under uniformly bounded monotone increasing pointwise limits of nonnegative sequences.
- `PaperLib.MeasureTheory.PiSystem.piSystemRectangles`: the generating `π`-system of finite measurable rectangles `Set.pi (S : Set ι) A` built from coordinate `π`-systems `C i`.

**Main results**

- `PaperLib.MeasureTheory.PiSystem.functionalMonotoneClass_of_piSystem`: indicator `π`-system form of the functional monotone class theorem.
- `PaperLib.MeasureTheory.PiSystem.functionalMonotoneClass_boundedMeasurable`: multiplicative (Dellacherie–Meyer / Sharpe) functional monotone class theorem for bounded measurable functions.
- `PaperLib.MeasureTheory.PiSystem.functionalMonotoneClass_nonneg_measurable`: monotone cone version for arbitrary (possibly unbounded) nonnegative measurable functions.
- `PaperLib.MeasureTheory.PiSystem.functionalMonotoneClass_complex_of_piSystem` and `PaperLib.MeasureTheory.PiSystem.functionalMonotoneClass_complex_boundedMeasurable`: complex-valued functional monotone class theorems via real and imaginary parts.
- `PaperLib.MeasureTheory.PiSystem.signedMeasure_eq_of_piSystem_eq` and `PaperLib.MeasureTheory.PiSystem.complexMeasure_eq_of_piSystem_eq`: uniqueness of signed and complex measures agreeing on a generating `π`-system and on `Set.univ`.
- `PaperLib.MeasureTheory.PiSystem.markovKernel_eq_of_piSystem_eq`, `PaperLib.MeasureTheory.PiSystem.finiteKernel_eq_of_piSystem_eq`, and `PaperLib.MeasureTheory.PiSystem.kernel_eq_of_piSystem_exhaustion`: uniqueness of Markov, finite, and `σ`-finite transition kernels.
- `PaperLib.MeasureTheory.PiSystem.condExp_ae_eq_of_piSystem_setIntegral_eq` and `PaperLib.MeasureTheory.PiSystem.condExp_eq_of_piSystem_setIntegral_eq`: uniqueness of conditional expectations from set integrals over a generating `π`-system.
- `PaperLib.MeasureTheory.PiSystem.isPiSystem_piSystemRectangles`, `PaperLib.MeasureTheory.PiSystem.generateFrom_piSystemRectangles_eq_pi`, `PaperLib.MeasureTheory.PiSystem.probMeasure_infinitePi_eq_of_piSystem_eq`, and `PaperLib.MeasureTheory.PiSystem.probMeasure_infinitePiNat_eq_of_piSystem_eq`: uniqueness of arbitrary and countable infinite product probability measures.
- `PaperLib.MeasureTheory.PiSystem.exists_two_probMeasures_eq_on_nonPiSystem_generating`: sharpness counterexample on `Fin 4` showing failure of uniqueness without the `π`-system assumption.

**Literature-linked results**

- *theorem, exact match* — Functional monotone class predicate and generating pi-system of finite cylinder rectangles on arbitrary products. (2 declarations; Dellacherie & Meyer 1978; Kallenberg 2021)
- *theorem, exact match* — Functional monotone class theorem (indicator and multiplicative forms) and pi-system uniqueness for signed/complex measures, transition kernels, conditional expectations, and infinite product probability measures. (10 declarations; Dellacherie & Meyer 1978; Kallenberg 2021; Bogachev 2007)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Dynkin 1960](https://doi.org/10.1016/c2013-0-08192-3), *Theory of Markov Processes*


### Sierpiński–Dynkin `π`-`λ` and Functional Monotone Class Theorems

`PaperLib.MeasureTheory.PiSystem.MonotoneClass.DynkinMonotoneClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/PiSystem/MonotoneClass/DynkinMonotoneClass.lean) · 22 public theorems · 4 definitions · 1,266 lines

This module develops the Sierpiński–Dynkin `π`-`λ` theorem, Halmos's set monotone class theorem, and both the indicator and multiplicative (Dellacherie–Meyer) forms of the functional monotone class theorem, together with their principal applications across measure theory, probability theory, and ergodic theory:

- `dynkin_pi_lambda`: Sierpiński–Dynkin `π`-`λ` theorem for `IsPiSystem` and `MeasurableSpace.DynkinSystem`.
- `setMonotoneClass_of_algebra`: Halmos's set monotone class theorem for an algebra of sets.
- `functionalMonotoneClass_bounded` and `functionalMonotoneClass_bounded_of_tendsto`: functional monotone class theorems for bounded measurable real-valued functions via dyadic approximation.
- `functionalMonotoneClass_multiplicative`: multiplicative (Dellacherie–Meyer) functional monotone class theorem proved via Weierstrass polynomial approximation and monotone shifts.
- `finiteMeasure_ext_of_piSystem`, `probMeasure_ext_of_piSystem`, and `finiteMeasure_ext_of_piSystem_sigmaFinite`: `π`-system uniqueness criteria for finite, probability, and `σ`-finite measures.
- `setIntegral_eq_of_piSystem`, `ae_eq_of_setIntegral_eq_of_piSystem`, and `ae_eq_condExp_of_piSystem`: `π`-system criteria for set integrals, almost everywhere equality, and conditional expectation.
- `indepFun_pi_iff_piSystem`, `indepFun_tuple_iff_piSystem_prod`, and `indepFun_pair_iff_piSystem`: `π`-system criteria for mutual and pairwise independence of random variables.
- `indepFun_pi_real_iff_Iic`, `indepFun_tuple_real_iff_Iic`, `indepFun_pi_euclidean_iff_Iic`, and `indepFun_tuple_euclidean_iff_Iic`: cumulative distribution function independence criteria on `ℝ` and `Fin d → ℝ`.
- `measurePreserving_iff_piSystem_preimage` and `measurePreserving_iff_piSystem_preimage_of_exhaustion`: `π`-system criteria for measure-preserving maps.

**Public declarations** (extracted from source; the module docstring lists none)

`dynkin_pi_lambda`, `setMonotoneClass_of_algebra`, `functionalMonotoneClass_bounded`, `functionalMonotoneClass_bounded_of_tendsto`, `functionalMonotoneClass_multiplicative`, `finiteMeasure_ext_of_piSystem`, `probMeasure_ext_of_piSystem`, `finiteMeasure_ext_of_piSystem_sigmaFinite`, `setIntegral_eq_of_piSystem`, `ae_eq_of_setIntegral_eq_of_piSystem`, `ae_eq_condExp_of_piSystem`, `indepFun_pi_iff_piSystem`, `indepFun_tuple_iff_piSystem_prod`, `indepFun_pair_iff_piSystem`, `indepFun_pi_real_iff_Iic`, `indepFun_tuple_real_iff_Iic`, `indepFun_pi_euclidean_iff_Iic`, `indepFun_tuple_euclidean_iff_Iic`, `measurePreserving_iff_piSystem_preimage`, `measurePreserving_iff_piSystem_preimage_of_exhaustion`, `exists_nonvacuous_piSystem_monotoneClass_witness`, `exists_nonvacuous_indepFun_measurePreserving_witness`

**Literature-linked results**

- *theorem, exact match* — Dynkin's pi-lambda theorem, Halmos's set monotone class theorem, Dellacherie-Meyer multiplicative functional monotone class theorem, and pi-system criteria for measure equality, independence, and measure-preserving transformations. (10 declarations; Dynkin 1960; Halmos 1950; Dellacherie & Meyer 1978; Kallenberg 2021)

**Sources**: [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Dellacherie & Meyer 1978](https://doi.org/10.1016/s0304-0208(08)x7141-5), *Probabilities and Potential*; [Dynkin 1960](https://doi.org/10.1016/c2013-0-08192-3), *Theory of Markov Processes*; [Cohn 2013](https://doi.org/10.1007/978-1-4614-6956-8), *Measure Theory*


### Countable `π`-Systems, Rokhlin Disintegration, and Blackwell's Borel Isomorphism

`PaperLib.MeasureTheory.PiSystem.StandardBorelDisintegrate.RokhlinKernelDisintegration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/MeasureTheory/PiSystem/StandardBorelDisintegrate/RokhlinKernelDisintegration.lean) · 24 public theorems · 4 definitions · 900 lines

This module develops four interconnected results of Borel probability theory and descriptive measure theory under standard Lean axioms:

1. **Countable `π`-system kernel uniqueness**: On a countably generated measurable space, two finite or Markov kernels agree almost everywhere as soon as they agree on every set of a countable generating `π`-system (or have identical set-integrals on generating `π`-systems). This yields a `π`-system characterization and almost-everywhere uniqueness theorem for the conditional expectation kernel `ProbabilityTheory.condExpKernel`.
2. **Rokhlin regular conditional probability disintegration**: On a standard Borel space `X` with a measurable factor map `π : X → Y` into a countably separated measurable space `Y`, every Borel probability measure `μ` admits a measurable disintegration `p : Y → ProbabilityMeasure X` with `μ.map (fun x ↦ (π x, x)) = (μ.map π) ⊗ₘ κ`, proper fiber concentration `(p y : Measure X) (π ⁻¹' {y}) = 1` for `(μ.map π)`-a.e. `y`, agreement with `condExpKernel μ (MeasurableSpace.comap π _)`, and a.e.-uniqueness among all measurable `ProbabilityMeasure`-valued disintegrating maps.
3. **Blackwell's theorem and Kuratowski–Blackwell Borel isomorphism**: A Borel subset of a standard Borel space is measurable with respect to a countably generated sub-`σ`-algebra `m₀` if and only if it is saturated with respect to the atoms of `m₀`. Consequently, every countably separated sub-`σ`-algebra of a standard Borel space equals the full Borel `σ`-algebra, every uncountable standard Borel space is Borel-isomorphic to `cantorSet` (in addition to `ℕ → Bool` and `ℝ` from Mathlib), and regular conditional probability kernels transport naturally along Borel isomorphisms.
4. **Non-degenerate positive and negative examples**: Concrete examples on `ℝ × ℝ` verifying non-constant regular conditional probability disintegration and showing that a kernel failing the rectangular `π`-system identity is not a.e. equal to `condExpKernel`.

**Main definitions**

- `PaperLib.MeasureTheory.regularCondProbKernel`: canonical regular conditional probability kernel along a measurable map `π : X → Y`.
- `PaperLib.MeasureTheory.regularCondProbMap`: regular conditional probability kernel viewed as a measurable map `Y → ProbabilityMeasure X`.
- `PaperLib.MeasureTheory.standardBorelIsoCantorSet`: Borel isomorphism from an uncountable standard Borel space to the middle-thirds Cantor set `cantorSet`.

**Main results**

- `PaperLib.MeasureTheory.kernel_ae_eq_of_piSystem`, `PaperLib.MeasureTheory.markovKernel_ae_eq_of_piSystem`, `PaperLib.MeasureTheory.kernel_ae_eq_of_setLIntegral_piSystem`, `PaperLib.MeasureTheory.markovKernel_ae_eq_of_setLIntegral_piSystem`, `PaperLib.MeasureTheory.countablePiSystem_determines_condExpKernel`, `PaperLib.MeasureTheory.countablePiSystem_condExpKernel_ae_eq_iff`
- `PaperLib.MeasureTheory.regularCondProbKernel_fiber_ae_eq_one`, `PaperLib.MeasureTheory.regularCondProbKernel_ae_eq_condExpKernel`, `PaperLib.MeasureTheory.regularCondProbKernel_map_measurableEquiv`, `PaperLib.MeasureTheory.standardBorel_regularCondProb_disintegration`
- `PaperLib.MeasureTheory.blackwell_measurableSet_iff_saturated`, `PaperLib.MeasureTheory.blackwell_subSigmaAlgebra_eq_of_separatesPoints`, `PaperLib.MeasureTheory.blackwell_subSigmaAlgebra_eq_of_countablySeparated`, `PaperLib.MeasureTheory.blackwellIsomorphism_uncountablePolish_borel`

**Literature-linked results**

- *theorem, exact match* — Regular conditional probability disintegration kernel and canonical Borel isomorphism from uncountable standard Borel spaces to the Cantor set. (3 declarations; Kallenberg 2021; Kechris 1995; Bogachev 2007)
- *theorem, exact match* — Almost-everywhere uniqueness of kernels from a countable generating pi-system and existence of fiber-supported regular conditional probability disintegration on standard Borel spaces. (6 declarations; Kallenberg 2021; Bogachev 2007)
- *theorem, exact match* — Blackwell's theorem on countably generated sub-sigma-algebras of standard Borel spaces and the Kuratowski-Blackwell Borel isomorphism theorem for uncountable Polish spaces. (4 declarations; Blackwell 1956; Kechris 1995; Kallenberg 2021)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of modern probability*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Blackwell 1956](https://doi.org/10.1525/9780520350670-004), *On a class of probability spaces*


