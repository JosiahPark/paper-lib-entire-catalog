# Symbolic Dynamics — PrimitiveEmbedding – ZdEntropy

Area `PaperLib.Dynamics.SymbolicDynamics` of DeepMind's PaperLib: 101 modules, 4,748 public theorems, 1,112 definitions. This file is part 2 of 2 (38 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PrimitiveEmbedding` | 4 | Primitive Symbolic Embedding and Density of Conjugacy Classes in Totally Transitive SFTs |
| `PsiMixing` | 36 | Exponential $\psi$-Mixing, Multi-Block Factorization, and Countable Bernoulli Shifts |
| `Recognizability` | 18 | Recognizability of Free-Monoid Morphisms on Two-Sided Subshifts |
| `RegularToeplitz` | 38 | Universal Odometer, Regular Toeplitz Sequences, and Basic Properties |
| `Repetition` | 52 | Bugeaud--Kim Repetition Exponents and Prefix Factorizations |
| `RightClosing` | 82 | Asymptotic Pairs, Unstable Sets, Right-Closing Maps, and Lookahead Recoding |
| `ShiftMetric` | 30 | Shift Metric, Bousch Mañé Lemma, and Bressaud–Quas Approximation on Markov Shifts |
| `SlidingBlock` | 85 | Sliding-Block Codes and the Curtis–Hedlund–Lyndon Theorem |
| `Sofic` | 103 | Sofic Shifts, Labeled Markov Presentations, and Follower-Set Characterization |
| `SoficBowenFranks` | 61 | Edge Shifts, Perron–Frobenius Entropy, Strong Shift Equivalence, and Sofic Languages |
| `SoficShift` | 13 | Sofic Shifts, the Gromov–Weiss Theorem, and Gottschalk's Conjecture |
| `StronglyIrreducible` | 13 | Strongly Irreducible Group Subshifts |
| `Sturmian` | 33 | Mechanical Sturmian Sequences and Sturmian Subshifts |
| `SturmianFactor` | 9 | Sturmian Complexity, Unique Ergodicity, Zero Entropy, and Durand's Expansive Factor Theorem |
| `Subshift` | 94 | Subshift Lattice, Forbidden-Pattern Characterization, and Subshifts of Finite Type |
| `SubshiftAut` | 26 | Isomorphism Pullbacks of Subshifts and Subshift Automorphism Groups |
| `SyncCodebook` | 10 | Self-Synchronizing Return-Word Codebooks on Primitive Directed Graphs |
| `Toeplitz` | 23 | Toeplitz Points, Toeplitz Subshifts, and the Gottschalk–Hedlund Isochronous Criterion |
| `ToeplitzFactor` | 5 | Regular Toeplitz Dynamics: Unique Ergodicity, Zero Entropy, and Odometer Factor Theory |
| `ToeplitzMarkov` | 1 | Density of Universal Regular Toeplitz Subshifts in Infinite Irreducible Markov Shifts |
| `ToeplitzOdometer` | 28 | Toeplitz Subshifts, Essential Period Structures, and Maximal Equicontinuous Odometer Factors |
| `ToeplitzProducts` | 13 | Subshift Automorphism Countability, Periodic Toeplitz Subshifts, and Disjoint Products |
| `TopologicalMarkov` | 93 | Topological Markov Shifts and Higher-Block Presentations |
| `TopologicalPartition` | 36 | Topological Partitions, Symbolic Representations, and Markov Partitions |
| `Torus/RotationSet` | 37 | Misiurewicz–Ziemian, Pointwise, and Measure Rotation Sets on the Two-Torus |
| `TreeAutomaton` | 64 | Top-Down Tree Automata, Edge Automata, Higher-Block Tree-Shifts, and Tree-SFT Reduction |
| `TreeShift` | 68 | Tree-Shifts over Free Monoids, Combinatorial Ultrametric, and Finite-Type Characterizations |
| `TwoSidedEntropy` | 14 | Bowen–Dinaburg Topological Entropy and Fekete Growth for Two-Sided Subshifts |
| `UniqueErgodicity` | 49 | Two-Sided Subshifts: Language, Minimality, Oxtoby Unique Ergodicity, and Morse–Hedlund |
| `WangPeriodicity` | 21 | Double Periodicity of Periodic Finite Wang Tile Sets |
| `WangShift/Defs` | 113 | Wang Tiles, Wang Shifts, Aperiodicity, and 2×2 Arc-Consistency Pruning |
| `WangShift/Marker` | 55 | Multidimensional Marker Sets and Marker Desubstitution |
| `WangShift/Morphism` | 112 | Multidimensional and 2-Dimensional Words, Morphisms, Recognizability, and Aperiodicity |
| `WangShift/Substitutive` | 72 | 2D Domino Quotient Structures, Rule Composition, Substitutive Subshifts, and Minimality |
| `WangTiling` | 84 | Wang Tiles, Wang Shifts, and Aperiodicity |
| `WeightedDimension` | 58 | Weighted Subshift Pressure and the Bowen--Barreira Hausdorff Dimension Formula |
| `WordFrequency` | 70 | Empirical Word Frequencies, Right Feeble Specification, and Specification-Cycle Approximation |
| `ZdEntropy` | 63 | Multidimensional Symbolic Entropy on `ℤ^d` |

### Primitive Symbolic Embedding and Density of Conjugacy Classes in Totally Transitive SFTs

`PaperLib.Dynamics.SymbolicDynamics.PrimitiveEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/PrimitiveEmbedding.lean) · 4 public theorems · 0 definitions · 893 lines

This module proves the marker-based symbolic embedding and conjugacy-class density theorems for infinite totally transitive subsystems of two-sided topological Markov shifts (the symbolic engine behind Pavlov–Schmieding Theorems 6.4 and 6.8):

1. **Matching `n₀`-language embedding (`Dynamics.exists_conjugate_in_twoSidedMarkovShift_matching_biLanguage`)**: given finite discrete alphabets `A, B`, a transition relation `T : A → A → Prop`, an infinite totally transitive subsystem `W ∈ infiniteTotallyTransitiveSubsystems (twoSidedMarkovShift T)`, a language depth `n₀ : ℕ`, and any nonempty aperiodic subexponential-complexity two-sided subshift `S : Subshift B ℤ`, there exist a subsystem `Z : SubsystemSpace (twoSidedMarkovShift T)` and a topological conjugacy `φ : S ≃ₜ Z` intertwining `S.restrictShift (1 : ℤ)` and `Z.restrictHomeomorph` such that `(subshiftOfMarkovSubsystem Z).biLanguageOfLength n₀ = (subshiftOfMarkovSubsystem W).biLanguageOfLength n₀`.
2. **Hausdorff-distance approximation (`Dynamics.exists_conjugate_in_twoSidedMarkovShift_dist_lt`)**: for every `ε > 0`, produces `Z : SubsystemSpace (twoSidedMarkovShift T)` with `dist Z W < ε` and a topological conjugacy `φ : S ≃ₜ Z`.
3. **Density of conjugacy classes in `closure (infiniteTotallyTransitiveSubsystems (twoSidedMarkovShift T))` (`Dynamics.dense_conjugacyClass_in_infiniteTotallyTransitive_sft`)**: for any nonempty aperiodic totally transitive subexponential-complexity subshift `S : Subshift B ℤ`, the set of subsystems in `closure (infiniteTotallyTransitiveSubsystems (twoSidedMarkovShift T))` topologically conjugate to `S` is dense in `closure (infiniteTotallyTransitiveSubsystems (twoSidedMarkovShift T))`.
4. **Active nontrivial Sturmian witness (`Dynamics.exists_nontrivial_primitiveEmbedding_sturmian`)**: embeds the irrational Sturmian subshift of slope `√2 - 1` into `twoSidedShift Bool`.

**Main declarations**

- `Dynamics.exists_conjugate_in_twoSidedMarkovShift_matching_biLanguage`
- `Dynamics.exists_conjugate_in_twoSidedMarkovShift_dist_lt`
- `Dynamics.dense_conjugacyClass_in_infiniteTotallyTransitive_sft`
- `Dynamics.exists_nontrivial_primitiveEmbedding_sturmian`

**Literature-linked results**

- *theorem, close match* — Embedding of aperiodic subexponential subshifts into two-sided Markov shifts with prescribed finite-length language matching and density in the space of subshifts (cf. Krieger 1982). (4 declarations; Krieger 1982; Boyle 1983; Quas & Soo 2015; Lind & Marcus 1995)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Downarowicz 2011](https://doi.org/10.1017/cbo9780511976155), *Entropy in Dynamical Systems*; [Krieger 1982](https://doi.org/10.1017/s0143385700001516), *On the subsystems of topological Markov chains*; [Boyle 1983](https://doi.org/10.1017/s0143385700002133), *Lower entropy factors of sofic systems*; [Quas & Soo 2015](https://doi.org/10.1090/tran/6489), *Ergodic universality of some topological dynamical systems*


### Exponential $\psi$-Mixing, Multi-Block Factorization, and Countable Bernoulli Shifts

`PaperLib.Dynamics.SymbolicDynamics.PsiMixing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/PsiMixing.lean) · 36 public theorems · 11 definitions · 773 lines

This module develops multiplicative $\psi$-mixing and exponential $\psi$-mixing on one-sided topological Markov shifts `Dynamics.OneSidedMarkovSpace T` over arbitrary (in particular countable) alphabets `ι`, lifts cylinder mixing to arbitrary countable unions of equal-length cylinders and multi-block separated intersections (including complements), constructs countable-alphabet Bernoulli shift probability measures on `Dynamics.OneSidedMarkovSpace (FullRel ι)`, and supplies positive and negative sharpness witnesses.

**Main definitions**

- `PaperLib.Dynamics.IsPsiMixingWith`, `PaperLib.Dynamics.IsExpPsiMixing`: multiplicative and exponential $\psi$-mixing predicates on one-sided Markov shifts.
- `PaperLib.Dynamics.oneSidedFullEquiv`, `PaperLib.Dynamics.oneSidedFullMeasurableEquiv`, `PaperLib.Dynamics.discreteSymbolMeasure`, `PaperLib.Dynamics.bernoulliShiftMeasure`: countable-alphabet Bernoulli shift probability measures.
- `PaperLib.Dynamics.bernoulliFinTwoWeight`, `PaperLib.Dynamics.geometricNatWeight`, `PaperLib.Dynamics.swapRelAltZero`, `PaperLib.Dynamics.swapRelAltOne`, `PaperLib.Dynamics.swapRelPeriodTwoMeasure`: concrete mixing and non-mixing witnesses.

**Main results**

- `PaperLib.Dynamics.IsPsiMixingWith.measure_inter_preimage_le_of_cylinderUnion`, `PaperLib.Dynamics.IsPsiMixingWith.measure_iInter_shift_le_pow`, `PaperLib.Dynamics.IsPsiMixingWith.measure_iInter_shift_compl_le_pow`: countable cylinder-union lifting and multi-block separated factorization.
- `PaperLib.Dynamics.isProbabilityMeasure_bernoulliShiftMeasure`, `PaperLib.Dynamics.bernoulliShiftMeasure_cylinder`, `PaperLib.Dynamics.measurePreserving_oneSidedMarkovShift_bernoulliShiftMeasure`, `PaperLib.Dynamics.ergodic_oneSidedMarkovShift_bernoulliShiftMeasure`, `PaperLib.Dynamics.isPsiMixingWith_zero_bernoulliShiftMeasure`, `PaperLib.Dynamics.isExpPsiMixing_bernoulliShiftMeasure`: ergodicity and zero-rate exponential $\psi$-mixing of countable Bernoulli shifts.
- `PaperLib.Dynamics.isExpPsiMixing_bernoulliShiftMeasure_fin_two`, `PaperLib.Dynamics.isExpPsiMixing_bernoulliShiftMeasure_nat_geometric`, `PaperLib.Dynamics.not_isExpPsiMixing_swapRelPeriodTwoMeasure`: positive and negative sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Multiple-block intersection bounds from ψ-mixing, exact 0-ψ-mixing of finite and countable-alphabet Bernoulli shifts, and failure of exponential ψ-mixing on period-2 Markov shifts. (7 declarations; Bradley 2005; Blum, Hanson & Koopmans 1963; Rio 2017; Bowen 1975)

**Sources**: [Rio 2017](https://doi.org/10.1007/978-3-662-54323-8), *Asymptotic Theory of Weakly Dependent Random Processes*; [Bowen 1975](https://doi.org/10.1007/bfb0081279), *Equilibrium States and the Ergodic Theory of Anosov Diffeomorphisms*; [Baladi 2000](https://doi.org/10.1142/3657), *Positive Transfer Operators and Decay of Correlations*; [Bradley 2005](https://doi.org/10.1214/154957805100000104), *Basic Properties of Strong Mixing Conditions. A Survey and Some Open Questions*; [Blum, Hanson & Koopmans 1963](https://doi.org/10.1007/bf00535293), *On the strong law of large numbers for a class of stochastic processes*


### Recognizability of Free-Monoid Morphisms on Two-Sided Subshifts

`PaperLib.Dynamics.SymbolicDynamics.Recognizability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Recognizability.lean) · 18 public theorems · 6 definitions · 920 lines

Formalizes recognizability of non-erasing free-monoid morphisms on two-sided subshifts and its combinatorial characterizations:

- `IsRecognizableIn`, 1-based equivalence `isRecognizableIn_iff_oneBased`, subshift monotonicity `IsRecognizableIn.mono`, and bi-infinite injectivity equivalence `isRecognizableIn_iff_injective_of_isLetterToLetter` in the letter-to-letter case.
- Shift-orbit injectivity `IsShiftOrbitInjective` and shift-period preservation `IsShiftPeriodPreserving`, together with the Bédaride–Hilion–Lustig characterization `isRecognizableIn_iff_isShiftOrbitInjective_and_isShiftPeriodPreserving`.
- Canonical subdivision/letter-to-letter decomposition `SubdivLetter`, `subdivMorph`, `letterToLetterMorph`, recognizability of subdivision morphisms `isRecognizableIn_subdivMorph`, and the Mossé-type repetition-bound characterization `isRecognizableIn_iff_exists_isRepetitionBound`.

**Main declarations**

- `SymbolicDynamics.FullShift.IsRecognizableIn`, `SymbolicDynamics.FullShift.isRecognizableIn_def`, `SymbolicDynamics.FullShift.isRecognizableIn_iff`, `SymbolicDynamics.FullShift.isRecognizableIn_iff_oneBased`, `SymbolicDynamics.FullShift.IsRecognizableIn.mono`, `SymbolicDynamics.FullShift.isRecognizableIn_iff_injective_of_isLetterToLetter`.
- `SymbolicDynamics.FullShift.IsShiftOrbitInjective`, `SymbolicDynamics.FullShift.IsShiftPeriodPreserving`, `SymbolicDynamics.FullShift.isRecognizableIn_iff_isShiftOrbitInjective_and_isShiftPeriodPreserving` (shift-orbit/period characterization).
- `SymbolicDynamics.FullShift.SubdivLetter`, `SymbolicDynamics.FullShift.subdivMorph`, `SymbolicDynamics.FullShift.letterToLetterMorph`, `SymbolicDynamics.FullShift.letterToLetterMorph_comp_subdivMorph`, `SymbolicDynamics.FullShift.isRecognizableIn_subdivMorph`, `SymbolicDynamics.FullShift.isRecognizableIn_iff_exists_isRepetitionBound`.

**Literature-linked results**

- *theorem, exact match* — Equivalence of recognizability with shift-orbit injectivity plus period preservation, subdivision factoring, and finitary repetition-bound characterization. (5 declarations; Berthé, Steiner, Thuswaldner & Yassawi 2019; Béal, Perrin & Restivo 2023; Mossé 1992; Mossé 1996)

**Sources**: [Durand & Perrin 2022](https://doi.org/10.1017/9781108976039), *Dimension Groups and Dynamical Systems*; [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems - Spectral Analysis*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Berthé, Steiner, Thuswaldner & Yassawi 2019](https://doi.org/10.1017/etds.2017.144), *Recognizability for sequences of morphisms*; [Béal, Perrin & Restivo 2023](https://doi.org/10.1017/etds.2022.109), *Recognizability of morphisms*; [Mossé 1992](https://doi.org/10.1016/0304-3975(92)90357-l), *Puissance de mots et reconnaissabilité des points fixes d'une substitution*; [Mossé 1996](https://doi.org/10.24033/bsmf.2283), *Reconnaissabilité des substitutions et complexité des suites automatiques*; [Bezuglyi, Kwiatkowski & Medynets 2009](https://doi.org/10.1017/s0143385708000230), *Aperiodic substitution systems and their Bratteli diagrams*


### Universal Odometer, Regular Toeplitz Sequences, and Basic Properties

`PaperLib.Dynamics.SymbolicDynamics.RegularToeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/RegularToeplitz.lean) · 38 public theorems · 9 definitions · 640 lines

Flags: 1 formalization caveat

This module develops the universal odometer $\varprojlim_k \mathbb{Z}/(k+1)!\mathbb{Z}$ and the foundational theory of regular and universal regular Toeplitz sequences and subshifts: periodic parts, period structures, asymptotic density convergence, essential periods, minimality, and non-vacuity witnesses.

**Main declarations**

- `Dynamics.universalOdometer`, `Dynamics.universalOdometerAddOne`, `Dynamics.isMinimalSubset_universalOdometerAddOne`, `Dynamics.eq_zero_of_nsmul_eq_zero_universalOdometer`: the universal odometer $\varprojlim_k \mathbb{Z}/(k+1)!\mathbb{Z}$, its minimal continuous $+1$ translation, and torsion-freeness.
- `Dynamics.periodicPart`, `Dynamics.IsPeriodStructure`, `Dynamics.periodicDensity`, `Dynamics.tendsto_periodicPart_density`, `Dynamics.IsEssentialPeriod`, `Dynamics.IsRegularToeplitzSeq`, `Dynamics.IsUniversalRegularToeplitzSeq`, `Dynamics.IsRegularToeplitzSubshift`: periodic skeletons, asymptotic density convergence, essential periods, and regular/universal regular Toeplitz sequences and subshifts.
- `Dynamics.IsRegularToeplitzSubshift.isMinimal`: minimality of regular Toeplitz subshifts.
- `Dynamics.exists_nontrivial_isRegularToeplitzSeq`, `Dynamics.exists_nontrivial_not_isRegularToeplitzSeq`, `Dynamics.exists_nontrivial_isRegularToeplitzSubshift`, `Dynamics.exists_nontrivial_not_isRegularToeplitzSubshift`: non-vacuity and separation witnesses on `Bool`.

**Literature-linked results**

- *theorem, close match* — Minimality of the universal odometer and regular Toeplitz subshifts, periodic-density convergence, and non-vacuity witnesses. (6 declarations; Jacobs & Keane 1969; Downarowicz 2005; Williams 1984)

**Sources**: [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Petersen 1983](https://doi.org/10.1017/cbo9780511608728), *Ergodic Theory*; [Jacobs & Keane 1969](https://doi.org/10.1007/bf00537017), *0-1-sequences of Toeplitz type*; [Downarowicz 2005](https://doi.org/10.1090/conm/385/07188), *Survey of odometers and Toeplitz flows*; [Williams 1984](https://doi.org/10.1007/bf00534085), *Toeplitz minimal flows which are not uniquely ergodic*


### Bugeaud--Kim Repetition Exponents and Prefix Factorizations

`PaperLib.Dynamics.SymbolicDynamics.Repetition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Repetition.lean) · 52 public theorems · 6 definitions · 662 lines

This module develops the Bugeaud--Kim repetition function and repetition exponent on infinite words `ℕ → A`, eventual periodicity, word and sequence shuffles, and the combinatorial `W U V U` prefix factorization and even-length left-mismatch dichotomy theorems.

**Main declarations**

- `SymbolicDynamics.FullShift.HasDisjointRepeatAt`, `SymbolicDynamics.FullShift.firstDisjointRepeat`, `SymbolicDynamics.FullShift.repetitionExponent`: non-overlapping length-`n` repeats, first repeat index in `ℕ∞`, and repetition exponent in `ℝ≥0∞`.
- `SymbolicDynamics.FullShift.IsEventuallyPeriodic`, `SymbolicDynamics.FullShift.shuffleList`, `SymbolicDynamics.FullShift.shuffleSeq`: eventual periodicity and interleaved shuffles.
- `SymbolicDynamics.FullShift.exists_prefix_wuvu_of_repetitionExponent_lt_top`, `SymbolicDynamics.FullShift.exists_even_wuvu_dichotomy_of_repetitionExponent_lt_top`: `W U V U` prefix factorizations and Bugeaud's even-length left-mismatch dichotomy.

**Literature-linked results**

- *theorem, close match* — Pigeonhole finiteness of disjoint repeats over finite alphabets, repetition exponent 1 for eventually periodic words, and wuvu prefix-repetition dichotomy. (6 declarations; Bugeaud & Kim 2018; Carpi & de Luca 2000)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Bugeaud & Kim 2018](https://doi.org/10.1090/tran/7378), *A new complexity function, repetitions in Sturmian words, and irrationality exponents of Sturmian numbers*; [Carpi & de Luca 2000](https://doi.org/10.1007/pl00013299), *Special factors, periodicity, and an application to Sturmian words*


### Asymptotic Pairs, Unstable Sets, Right-Closing Maps, and Lookahead Recoding

`PaperLib.Dynamics.SymbolicDynamics.RightClosing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/RightClosing.lean) · 82 public theorems · 21 definitions · 1,244 lines

This module develops backward and forward asymptotic pairs on two-sided subshifts, unstable sets and their characterization under arbitrary compatible metrics over finite discrete alphabets, right-closing subshift morphisms, vertex-cardinality bounds on fibers of right-resolving label maps, finite-delay right-closing labeled directed multigraphs, single-shot `D`-lookahead recoding into right-resolving graphs, and right-resolving presentations of right-closing factor maps out of subshifts of finite type under standard Lean axioms.

**Main definitions**

- `SymbolicDynamics.FullShift.Subshift.IsBackwardAsymptotic`, `SymbolicDynamics.FullShift.Subshift.IsForwardAsymptotic`: backward and forward asymptotic equivalence relations on a two-sided subshift.
- `SymbolicDynamics.FullShift.Subshift.IsBackwardAsymptoticToSet`, `SymbolicDynamics.FullShift.Subshift.unstableSet`: backward asymptoticity to a subset and the unstable set `W^u(x)` of a configuration.
- `SymbolicDynamics.FullShift.Subshift.IsRightClosing`: right-closing maps between two-sided subshifts (injective on every unstable set).
- `SymbolicDynamics.FullShift.LabeledGraph.IsRightClosingWithDelay`: finite-delay right-closing property for labeled directed multigraphs.
- `SymbolicDynamics.FullShift.DelayLookaheadVertex`, `SymbolicDynamics.FullShift.DelayLookaheadEdge`, `SymbolicDynamics.FullShift.delayLookaheadGraph`, `SymbolicDynamics.FullShift.delayLookaheadEquiv`: single-shot `D`-lookahead right-resolving graph construction and its label-preserving topological conjugacy.
- `SymbolicDynamics.FullShift.delayOneGraph`: concrete essential labeled graph that is right-closing with delay `1` but not right-resolving.

**Main results**

- `SymbolicDynamics.FullShift.Subshift.exists_compatible_metricSpace`, `SymbolicDynamics.FullShift.Subshift.isBackwardAsymptotic_iff_tendsto_dist`, `SymbolicDynamics.FullShift.Subshift.isForwardAsymptotic_iff_tendsto_dist`: existence of a compatible metric on a discrete-alphabet subshift and characterization of asymptotic pairs under every compatible metric over a finite discrete alphabet.
- `SymbolicDynamics.FullShift.Subshift.isRightClosing_iff_injOn_unstableSet`, `SymbolicDynamics.FullShift.Subshift.IsRightClosing.comp`: unstable-set injectivity characterization and closure of right-closing morphisms under composition and conjugacy.
- `SymbolicDynamics.FullShift.LabeledGraph.IsRightResolving.isRightClosing_labelMap`, `SymbolicDynamics.FullShift.LabeledGraph.IsRightResolving.finite_preimage_labelMap`, `SymbolicDynamics.FullShift.LabeledGraph.IsRightResolving.natCard_preimage_labelMap_le`: right-closingness and vertex-cardinality fiber bounds for right-resolving presentations.
- `SymbolicDynamics.FullShift.LabeledGraph.isRightClosing_labelMap_iff_exists_delay`: compactness characterization of right-closing label maps on essential finite labeled graphs by existence of a uniform finite delay.
- `SymbolicDynamics.FullShift.delayLookaheadGraph_isRightResolving`, `SymbolicDynamics.FullShift.delayLookaheadGraph_isEssential`, `SymbolicDynamics.FullShift.delayLookaheadGraph_presentedShift`, `SymbolicDynamics.FullShift.exists_rightResolving_presentation_of_isRightClosing`: single-shot `D`-lookahead recoding into an essential right-resolving presentation and the right-resolving presentation theorem for right-closing factor maps from shifts of finite type.

**Literature-linked results**

- *theorem, exact match* — Unstable-set injectivity characterization of right-closing maps and lookahead construction converting any right-closing presentation into an equivalent right-resolving one. (7 declarations; Lind & Marcus 1995; Kitchens 1981; Nasu 1986; Boyle 1983)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Kitchens 1981](https://doi.org/10.1090/s0002-9939-1981-0630029-8), *An invariant for continuous factors of Markov shifts*; [Nasu 1986](https://doi.org/10.1017/s0143385700003448), *Topological conjugacy for sofic systems*; [Boyle 1983](https://doi.org/10.1017/s0143385700002133), *Lower entropy factors of sofic systems*


### Shift Metric, Bousch Mañé Lemma, and Bressaud–Quas Approximation on Markov Shifts

`PaperLib.Dynamics.SymbolicDynamics.ShiftMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/ShiftMetric.lean) · 30 public theorems · 4 definitions · 726 lines

Flags: 1 formalization caveat

This module equips the one-sided full shift `ℕ → A` with the canonical ultrametric $d_\alpha(x, y) = \alpha^{\mathrm{firstDiff}(x, y)}$ ($0 < \alpha < 1$) and develops the two analytic–combinatorial pillars underlying Contreras's (2016) Typical Periodic Optimization theorem on one-sided topological Markov shifts:

1. **Shift ultrametric $d_\alpha$**: `shiftDist`, `shiftMetricSpace` (via `MetricSpace.replaceTopology`, whose topology is definitionally `Pi.topologicalSpace`), and `lipschitzWith_shift_one` showing `shift 1` is `α⁻¹`-Lipschitz.
2. **Bousch's Lipschitz Mañé Lemma on one-sided Markov shifts**: `isRectifiableWith_iterate_markov` and `exists_coboundary_oneSidedMarkovShift`, producing a calibrated Lipschitz sub-action `w` with `f - β + w - w ∘ T ≤ 0` on any nonempty `oneSidedMarkovShift M`.
3. **Bressaud–Quas super-exponential periodic orbit approximation**: `kBlockMatrix` and `exists_periodicPt_superexp_approx`, finding periodic orbits `z` of period `q ≥ 1` with `q ^ D * ∑ i < q, (-g (T^[i] z)) ≤ η` for every `D : ℕ` and `η > 0`.

**Main declarations**

- `SymbolicDynamics.FullShift.shiftDist`, `SymbolicDynamics.FullShift.shiftMetricSpace`, `SymbolicDynamics.FullShift.lipschitzWith_shift_one`.
- `SymbolicDynamics.FullShift.infDistHolder`, `SymbolicDynamics.FullShift.infDistHolder_apply`, `SymbolicDynamics.FullShift.norm_infDistHolder_le_two`.
- `SymbolicDynamics.FullShift.isRectifiableWith_iterate_markov`, `SymbolicDynamics.FullShift.exists_coboundary_oneSidedMarkovShift`.
- `SymbolicDynamics.FullShift.kBlockMatrix`, `SymbolicDynamics.FullShift.exists_periodicPt_superexp_approx`.

**Literature-linked results**

- *theorem, close match* — Ultrametric topology compatibility, Mañé/Bousch coboundary reduction on one-sided Markov shifts, and superexponential periodic-orbit approximation. (5 declarations; Bousch 2000; Bousch 2001; Bressaud & Quas 2007; Contreras 2016)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Keller 1998](https://doi.org/10.1017/cbo9781107359987), *Equilibrium States in Ergodic Theory*; [Bousch 2000](https://doi.org/10.1016/s0246-0203(00)00132-1), *Le poisson n'a pas d'arêtes*; [Bousch 2001](https://doi.org/10.1016/s0012-9593(00)01062-4), *La condition de Walters*; [Contreras 2016](https://doi.org/10.1007/s00222-015-0638-0), *Ground states are generically a periodic orbit*; [Bressaud & Quas 2007](https://doi.org/10.1088/0951-7715/20/4/003), *Rate of approximation of minimizing measures*


### Sliding-Block Codes and the Curtis–Hedlund–Lyndon Theorem

`PaperLib.Dynamics.SymbolicDynamics.SlidingBlock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/SlidingBlock.lean) · 85 public theorems · 20 definitions · 1,011 lines

This module develops sliding-block codes, shift-equivariant morphisms, factor maps, topological conjugacies of subshifts, and the Curtis–Hedlund–Lyndon theorem over general monoids.

**Main declarations**

- `SymbolicDynamics.FullShift.mulSlidingBlockCode` / `slidingBlockCode`: global sliding-block code on `G → A` with finite window `U : Finset G` and local rule `f : (U → A) → B`.
- `SymbolicDynamics.FullShift.admissibleBlocks`: set of `U`-blocks occurring on `U` in configurations of `X : Set (G → A)`.
- `SymbolicDynamics.FullShift.MulSubshift.restrictedSlidingBlockCode` / `Subshift.restrictedSlidingBlockCode`: sliding-block code on a subshift `X` induced by a restricted local rule on `admissibleBlocks (X : Set (G → A)) U`.
- `SymbolicDynamics.FullShift.IsMulShiftEquivariant` / `IsShiftEquivariant`, `MulSubshift.IsMorphism` / `Subshift.IsMorphism`, and `MulSubshift.IsFactorMap` / `Subshift.IsFactorMap`: shift-equivariance, subshift morphisms, and surjective factor maps.
- `SymbolicDynamics.FullShift.MulSubshiftEquiv` / `SubshiftEquiv`: topological conjugacies between subshifts, closed under `refl`, `symm`, and `trans`.
- `SymbolicDynamics.FullShift.MulSubshift.imageOfMorphism` / `Subshift.imageOfMorphism`: factor subshift formed by the range of a continuous shift-equivariant map out of a subshift over a compact alphabet into a Hausdorff full shift.
- `SymbolicDynamics.FullShift.continuous_and_isMulShiftEquivariant_iff_restricted` / `continuous_and_isShiftEquivariant_iff_restricted` and `continuous_and_isMulShiftEquivariant_iff_exists_mulSlidingBlockCode` / `continuous_and_isShiftEquivariant_iff_exists_slidingBlockCode`: the Curtis–Hedlund–Lyndon theorem for restricted and ambient local rules, plus full-shift and morphism characterizations.
- `SymbolicDynamics.FullShift.parityBlockCode`, `bitFlipEquiv`, `freezeZeroMap`, `tailZeroDetector`, and `unboundedLookaheadMap`: non-vacuity and hypothesis-separation witnesses on `ℕ → Bool` and `ℕ → ℕ`.

**Literature-linked results**

- *theorem, exact match* — Curtis–Hedlund–Lyndon theorem for full shifts and subshifts over groups, plus counterexamples showing necessity of continuity, shift-equivariance, and finite alphabet. (7 declarations; Hedlund 1969; Lind & Marcus 1995; Ceccherini-Silberstein & Coornaert 2010)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*


### Sofic Shifts, Labeled Markov Presentations, and Follower-Set Characterization

`PaperLib.Dynamics.SymbolicDynamics.Sofic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Sofic.lean) · 103 public theorems · 21 definitions · 1,141 lines

This module develops sofic subshifts, `1`-block state-labeled topological Markov presentations, prefix languages, word follower sets, the Weiss--Krieger characterization of one-sided sofic shifts, closure properties of sofic shifts, edge-labeled multigraph presentations, and explicit separation witnesses establishing `{SFTs} ⊂ {Sofic shifts} ⊂ Subshifts` on `ℕ → Bool`.

**Main declarations**

- `SymbolicDynamics.FullShift.prefixWord`, `SymbolicDynamics.FullShift.MulSubshift.IsSofic`, and `SymbolicDynamics.FullShift.Subshift.IsSofic`: finite prefix words and sofic subshifts as factor images of subshifts of finite type over finite discrete alphabets.
- `SymbolicDynamics.FullShift.oneBlockCode`, `SymbolicDynamics.FullShift.labeledMarkovShift`, and `SymbolicDynamics.FullShift.labeledEdgeShift`: `1`-block codes and subshifts presented by vertex-labeled topological Markov shifts and edge-labeled directed multigraphs.
- `SymbolicDynamics.FullShift.prefixLanguage`, `SymbolicDynamics.FullShift.followerSet`, `SymbolicDynamics.FullShift.followerSetFamily`, and `SymbolicDynamics.FullShift.wordLeftQuotient`: prefix languages `L(Y)`, word follower sets `F_Y(u)`, follower-set families `𝒬_Y`, and single-symbol left quotients `a⁻¹ F`.
- `SymbolicDynamics.FullShift.kriegerState`, `SymbolicDynamics.FullShift.kriegerMatrix`, `SymbolicDynamics.FullShift.kriegerLabel`, `SymbolicDynamics.FullShift.oneBlockCode_kriegerLabel_image_eq`, and `SymbolicDynamics.FullShift.Subshift.isSofic_tfae`: Krieger's canonical follower-set presentation and the Weiss--Krieger equivalence.
- `SymbolicDynamics.FullShift.Subshift.IsSofic.sup`, `SymbolicDynamics.FullShift.Subshift.IsSofic.inf`, `SymbolicDynamics.FullShift.sunnySideUpSubshift_isSofic`, `SymbolicDynamics.FullShift.increasingGapSubshift`, `SymbolicDynamics.FullShift.not_increasingGapSubshift_isSofic`, and `SymbolicDynamics.FullShift.sft_ssubset_sofic_and_sofic_ssubset_univ`: union and intersection closure, strict soficity of `sunnySideUpSubshift`, non-soficity of `increasingGapSubshift`, and the strict hierarchy on `ℕ → Bool`.

**Literature-linked results**

- *theorem, exact match* — Weiss (1973) and Krieger (1984) follower-set finiteness, proof that the sunny-side-up shift is strictly sofic, and strict inclusion SFT ⊂ Sofic ⊂ Subshift. (8 declarations; Weiss 1973; Krieger 1984; Krieger 1987; Lind & Marcus 1995)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Weiss 1973](https://doi.org/10.1007/bf01295322), *Subshifts of finite type and sofic systems*; [Krieger 1984](https://doi.org/10.1007/bf02760631), *On sofic systems I*; [Krieger 1987](https://doi.org/10.1007/bf02790789), *On sofic systems II*; [Boyle, Pavlov & Schraudner 2010](https://doi.org/10.1090/s0002-9947-10-05003-8), *Multidimensional sofic shifts without separation and their factors*


### Edge Shifts, Perron–Frobenius Entropy, Strong Shift Equivalence, and Sofic Languages

`PaperLib.Dynamics.SymbolicDynamics.SoficBowenFranks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/SoficBowenFranks.lean) · 61 public theorems · 21 definitions · 1,473 lines

Directed multigraph edge shifts (`EdgeSubshiftFiniteType`) and SFT recoding, exact walk counting and Perron–Frobenius entropy (`sft_topologicalEntropy_eq_logSpectralRadius`), Williams strong shift equivalence (`StrongShiftEquiv`), conjugacy, zeta polynomial, periodic-point trace, and Bowen–Franks invariance, and regular forbidden/minimal forbidden languages and canonical syntactic monoids (`soficShift_tfae`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.SoficSturmianGarside.EdgeSubshiftFiniteType`: directed multigraph presenting two-sided and one-sided topological Markov edge shifts.
- `PaperLib.Dynamics.SoficSturmianGarside.matrixSpectralRadius`: real Perron–Frobenius spectral radius of a finite real matrix.
- `PaperLib.Dynamics.SoficSturmianGarside.ElementaryStrongShiftEquiv`, `PaperLib.Dynamics.SoficSturmianGarside.StrongShiftEquiv`: Williams strong shift equivalence on nonnegative integer matrices.
- `PaperLib.Dynamics.SoficSturmianGarside.dynamicalZetaPoly`, `PaperLib.Dynamics.SoficSturmianGarside.edgeShiftPeriodicPoints`: dynamical zeta denominator polynomial and `n`-periodic points of an edge shift.
- `PaperLib.Dynamics.SoficSturmianGarside.forbiddenLanguage`, `PaperLib.Dynamics.SoficSturmianGarside.minimalForbiddenLanguage`: forbidden and minimal forbidden languages of one-sided configuration sets.

**Main results**

- `PaperLib.Dynamics.SoficSturmianGarside.exists_edgeSubshiftFiniteType_conjugacy`: every finite two-sided SFT is conjugate to an edge shift.
- `PaperLib.Dynamics.SoficSturmianGarside.sft_topologicalEntropy_eq_logSpectralRadius`: topological entropy of an essential edge shift equals the logarithm of its adjacency spectral radius.
- `PaperLib.Dynamics.SoficSturmianGarside.strongShiftEquiv_nonempty_subshiftEquiv`, `PaperLib.Dynamics.SoficSturmianGarside.strongShiftEquiv_dynamicalZetaPoly`, `PaperLib.Dynamics.SoficSturmianGarside.strongShiftEquiv_preserves_bowenFranksGroup`: Williams conjugacy and invariance of the zeta polynomial, traces, and Bowen–Franks group.
- `PaperLib.Dynamics.SoficSturmianGarside.soficShift_tfae`: equivalence of soficity, regularity of prefix/forbidden/minimal forbidden languages, finiteness of the syntactic monoid, and labeled edge presentations.

**Literature-linked results**

- *theorem, close match* — Dynamical theorems and characterizations for directed multigraph edge shifts, Perron–Frobenius topological entropy, Williams strong shift equivalence, Bowen–Franks invariants, and sofic shifts. (9 declarations; Weiss 1973)
- *theorem, close match* — Dynamical theorems and characterizations for directed multigraph edge shifts, Perron–Frobenius topological entropy, Williams strong shift equivalence, Bowen–Franks invariants, and sofic shifts. (9 declarations; Williams 1973)
- *theorem, close match* — Dynamical theorems and characterizations for directed multigraph edge shifts, Perron–Frobenius topological entropy, Williams strong shift equivalence, Bowen–Franks invariants, and sofic shifts. (9 declarations; Bowen & Franks 1977)
- *theorem, close match* — Dynamical theorems and characterizations for directed multigraph edge shifts, Perron–Frobenius topological entropy, Williams strong shift equivalence, Bowen–Franks invariants, and sofic shifts. (9 declarations; Nasu 1986)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Weiss 1973](https://doi.org/10.1007/bf01295322), *Subshifts of finite type and sofic systems*; [Williams 1973](https://doi.org/10.2307/1970908), *Classification of Subshifts of Finite Type*; [Bowen & Franks 1977](https://doi.org/10.2307/1971159), *Homology for Zero-Dimensional Nonwandering Sets*; [Nasu 1986](https://doi.org/10.1017/s0143385700003448), *Topological conjugacy for sofic systems*


### Sofic Shifts, the Gromov–Weiss Theorem, and Gottschalk's Conjecture

`PaperLib.Dynamics.SymbolicDynamics.SoficShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/SoficShift.lean) · 13 public theorems · 2 definitions · 900 lines

Weiss's combinatorial proof of the Gromov–Weiss surjunctivity theorem for full shifts over sofic groups, the canonical formulation of Gottschalk's open conjecture, and the Curtis–Hedlund–Lyndon left-coset reduction of Gottschalk's conjecture to finitely generated (countable) groups across arbitrary universes. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Dynamics.ShiftSpace.isSurjunctive_of_isSofic`: the Gromov–Weiss theorem asserting that $(S^\Gamma, \Gamma)$ is surjunctive for every sofic group $\Gamma$ and finite discrete space $S$.
- `PaperLib.Dynamics.ShiftSpace.isSurjunctive_subgroup`, `PaperLib.Dynamics.ShiftSpace.isSurjunctive_of_forall_fg_subgroup`: subgroup monotonicity and finitely generated subgroup reduction for shift-space surjunctivity.
- `PaperLib.Dynamics.GottschalkConjectureFor`, `PaperLib.Dynamics.GottschalkConjecture`, `PaperLib.Dynamics.gottschalkConjecture_iff_shiftSpace`, `PaperLib.Dynamics.gottschalkConjecture_iff_forall_gottschalkConjectureFor`, `PaperLib.Dynamics.gottschalkConjecture_iff_fg`: canonical statement of Gottschalk's open conjecture and equivalent characterizations.
- `PaperLib.Dynamics.IsSurjunctive.of_gottschalkConjecture`, `PaperLib.Dynamics.gottschalkConjectureFor_of_isSofic`: universe-polymorphic conditional instantiation of `GottschalkConjecture` and unconditional validity on all sofic groups.

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Schmidt 1995](https://doi.org/10.1007/978-3-0348-0277-2), *Dynamical Systems of Algebraic Origin*; [Gottschalk 1973](https://doi.org/10.1007/bfb0061728), *Some general dynamical notions*; [Gromov 1999](https://doi.org/10.1007/pl00011162), *Endomorphisms of symbolic algebraic varieties*; [Weiss 2000](https://openalex.org/W157806836), *Sofic groups and dynamical systems*


### Strongly Irreducible Group Subshifts

`PaperLib.Dynamics.SymbolicDynamics.StronglyIrreducible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/StronglyIrreducible.lean) · 13 public theorems · 1 definitions · 332 lines

This module develops strongly irreducible multiplicative subshifts on the canonical carrier `SymbolicDynamics.FullShift.MulSubshift A G`, establishes their pointwise-separation characterization, proves closure and degenerate-regime properties (full shift, empty subshift, subsingleton subshifts, and subshifts over finite groups), proves invariance under group isomorphisms via `MulSubshift.comapMulEquiv`, and provides positive and negative separation examples over `Bool` and `Multiplicative ℤ` distinguishing strong irreducibility from finite type on infinite groups. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `SymbolicDynamics.FullShift.MulSubshift.IsStronglyIrreducible`: strong irreducibility (uniform finite-gap window gluing) for a multiplicative subshift `X : MulSubshift A G`.

**Main results**

- `SymbolicDynamics.FullShift.disjoint_mul_iff_inv_mul_notMem`, `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_def`, `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_iff`, `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_iff_disjoint_mul`: definitional and pointwise-set separation characterizations of strong irreducibility.
- `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_top`, `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_bot`, `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_of_subsingleton`, `SymbolicDynamics.FullShift.MulSubshift.isStronglyIrreducible_of_finite_group`, `SymbolicDynamics.FullShift.MulSubshift.comapMulEquiv_isStronglyIrreducible_iff`: closure under `⊤`, `⊥`, subsingleton subshifts, finite groups, and group-isomorphism pullbacks.
- `SymbolicDynamics.FullShift.isStronglyIrreducible_top_bool_multiplicative_int`, `SymbolicDynamics.FullShift.not_isStronglyIrreducible_constBoolSubshift`, `SymbolicDynamics.FullShift.constBoolSubshift_multiplicative_int_isOfFiniteType`, `SymbolicDynamics.FullShift.exists_sft_not_isStronglyIrreducible_bool_multiplicative_int`: concrete examples separating strong irreducibility from finite type on `Bool` and `Multiplicative ℤ`.

**Literature-linked results**

- *theorem, close match* — Strong irreducibility of full shifts, conjugacy invariance, and separation of general SFTs from strongly irreducible SFTs. (5 declarations; Ceccherini-Silberstein & Coornaert 2012; Lightwood 2003; Ceccherini-Silberstein & Coornaert 2010)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Ceccherini-Silberstein & Coornaert 2012](https://doi.org/10.1088/0951-7715/25/7/2119), *On the density of periodic configurations in strongly irreducible subshifts*; [Pavlov 2012](https://doi.org/10.1214/11-aop681), *Approximating the hard square entropy constant with probabilistic methods*; [Burton & Steif 1994](https://doi.org/10.1017/s0143385700007859), *Non-uniqueness of measures of maximal entropy for subshifts of finite type*; [Lightwood 2003](https://doi.org/10.1017/s014338570200130x), *Morphisms from non-periodic Z^2 subshifts I: constructing embeddings from homomorphisms*


### Mechanical Sturmian Sequences and Sturmian Subshifts

`PaperLib.Dynamics.SymbolicDynamics.Sturmian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Sturmian.lean) · 33 public theorems · 6 definitions · 1,323 lines

Flags: 1 formalization caveat

This module develops mechanical Sturmian sequences, Sturmian subshifts for irrational rotations `α ∈ (0, 1)`, their hull and circle-factor characterizations, minimality, and aperiodicity.

**Main declarations**

- `Dynamics.sturmianSeq`, `Dynamics.sturmianUpperSeq`, `Dynamics.sturmianSubshift`: lower and upper mechanical Sturmian sequences on `ℤ → Bool` and `Subshift.hull {sturmianSeq α 0}`.
- `Dynamics.sturmianSubshift_eq_range_union`, `Dynamics.isMinimalSubset_sturmianSubshift`, `Dynamics.aperiodic_sturmianSubshift`, `Dynamics.infinite_sturmianSubshift`: hull characterization, minimality, aperiodicity, and infiniteness for irrational `α ∈ Set.Ioo 0 1`.
- `Dynamics.sturmianPhaseMap`, `Dynamics.continuous_sturmianPhaseMap`, `Dynamics.surjective_sturmianPhaseMap`, `Dynamics.semiconj_sturmianPhaseMap`, `Dynamics.subsingleton_preimage_sturmianPhaseMap_of_not_mem_zmultiples`, `Dynamics.preimage_sturmianPhaseMap_zero_eq_pair`: the canonical almost two-to-one factor map onto `AddCircle (1 : ℝ)` intertwining the unit shift with `((α : AddCircle 1) + ·)`.
- `Dynamics.exists_nontrivial_sturmianSubshift_minimal_aperiodic`: `[Nontrivial]` witness on `Bool`.

**Literature-linked results**

- *theorem, exact match* — Morse–Hedlund (1940) structure of Sturmian subshifts: union of lower/upper mechanical orbits, 2-to-1 fiber on Z-multiples of α and 1-to-1 elsewhere, minimality, and aperiodicity. (8 declarations; Morse & Hedlund 1940; Paul 1974; Lothaire 2002)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Pytheas Fogg, Berthé, Ferenczi et al. 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Allouche & Shallit 2003](https://doi.org/10.1017/cbo9780511546563), *Automatic Sequences: Theory, Applications, Generalizations*; [Morse & Hedlund 1940](https://doi.org/10.2307/2371431), *Symbolic Dynamics II. Sturmian Trajectories*; [Paul 1974](https://doi.org/10.1007/bf01780578), *Minimal symbolic flows having minimal block growth*


### Sturmian Complexity, Unique Ergodicity, Zero Entropy, and Durand's Expansive Factor Theorem

`PaperLib.Dynamics.SymbolicDynamics.SturmianFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/SturmianFactor.lean) · 9 public theorems · 1 definitions · 1,394 lines

This module completes the dynamical and factor theory of mechanical Sturmian subshifts on top of `PaperLib.Dynamics.SymbolicDynamics.Sturmian`:

1. **Factor complexity `n + 1`**: for irrational `α ∈ Set.Ioo 0 1` and every `n : ℕ`, `(sturmianSubshift α).biComplexity n = n + 1` (`Dynamics.biComplexity_sturmianSubshift`).
2. **Zero topological entropy**: `Dynamics.coverEntropy_sturmianSubshift_eq_zero` proves that every Sturmian subshift of irrational slope `α ∈ (0, 1)` has zero Bowen–Dinaburg cover entropy.
3. **Unique and strict ergodicity**: `Dynamics.isUniquelyErgodic_sturmianSubshift` and `Dynamics.isStrictlyErgodic_sturmianSubshift` establish unique and strict ergodicity of `sturmianSubshift α` by lifting the normalized Haar measure `AddCircle.haarAddCircle` along a measurable section of `sturmianPhaseMap α` outside the countable split orbit.
4. **Durand's expansive factor rigidity theorem (Proposition 11)**: `Dynamics.bijective_of_factor_sturmianSubshift` and `Dynamics.homeomorphOfFactorSturmianSubshift` prove that if `(Y, f)` is an infinite compact metric two-sided expansive homeomorphism and `π : sturmianSubshift α → Y` is a continuous surjective factor map (`Semiconj π ((sturmianSubshift α).restrictShift 1) f`), then `π` itself is bijective, yielding a topological conjugacy `sturmianSubshift α ≃ₜ Y`.

**Main declarations**

- `Dynamics.biComplexity_sturmianSubshift`: `(sturmianSubshift α).biComplexity n = n + 1`.
- `Dynamics.coverEntropy_sturmianSubshift_eq_zero`: zero topological cover entropy of Sturmian subshifts.
- `Dynamics.isUniquelyErgodic_sturmianSubshift`, `Dynamics.isStrictlyErgodic_sturmianSubshift`: unique and strict ergodicity of Sturmian subshifts.
- `Dynamics.not_isTwoSidedExpansive_addLeft_addCircle`: left rotations on `AddCircle (1 : ℝ)` are never two-sided expansive.
- `Dynamics.bijective_of_factor_sturmianSubshift`, `Dynamics.homeomorphOfFactorSturmianSubshift`: Durand's Proposition 11 (coalescence / self-conjugacy of infinite expansive factors of Sturmian subshifts).
- `Dynamics.exists_factor_sturmianSubshift_not_injective_nonexpansive`: hypothesis-sharpness witness (`sturmianPhaseMap α` onto the infinite compact metric non-expansive irrational rotation on `AddCircle (1 : ℝ)` is surjective and non-injective).

**Literature-linked results**

- *theorem, exact match* — Exact Sturmian complexity p(n) = n + 1, zero entropy, strict ergodicity, and expansivity-driven factor rigidity contrasting with the non-expansive circle-rotation factor. (7 declarations; Morse & Hedlund 1940; Durand 2000; Paul 1974; Lothaire 2002)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Pytheas Fogg, Berthé, Ferenczi et al. 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems - Spectral Analysis*; [Morse & Hedlund 1940](https://doi.org/10.2307/2371431), *Symbolic Dynamics II. Sturmian Trajectories*; [Durand 2000](https://doi.org/10.1017/s0143385700000584), *Linearly recurrent subshifts have a finite number of non-periodic subshift factors*; [Paul 1974](https://doi.org/10.1007/bf01780578), *Minimal symbolic flows having minimal block growth*


### Subshift Lattice, Forbidden-Pattern Characterization, and Subshifts of Finite Type

`PaperLib.Dynamics.SymbolicDynamics.Subshift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Subshift.lean) · 94 public theorems · 10 definitions · 1,057 lines

This module extends `Mathlib.Dynamics.SymbolicDynamics.Basic` with the complete-lattice, topological, forbidden-pattern, and finite-type structure of subshifts over monoids and left-cancellative monoids.

**Main declarations**

- `SymbolicDynamics.FullShift.mapsTo_mulShift_closure` / `SymbolicDynamics.FullShift.mapsTo_shift_closure`: topological closure preserves shift invariance of configuration sets.
- `SymbolicDynamics.FullShift.MulSubshift.restrictShift` / `SymbolicDynamics.FullShift.Subshift.restrictShift`: continuous restriction of the shift action to a subshift.
- `SymbolicDynamics.FullShift.MulSubshift.ofInvariantClosure` / `SymbolicDynamics.FullShift.Subshift.ofInvariantClosure`: subshift formed by taking the closure of a shift-invariant set of configurations.
- `SymbolicDynamics.FullShift.MulSubshift.hull` / `SymbolicDynamics.FullShift.Subshift.hull`: smallest subshift containing an arbitrary set of configurations.
- `CompleteLattice (MulSubshift A G)` and `CompleteLattice (Subshift A G)`, together with `CompactSpace X` whenever `[CompactSpace A]`.
- `SymbolicDynamics.FullShift.forbiddenPatterns`: set of all finite patterns not occurring in the language of a set of configurations on their support.
- `SymbolicDynamics.FullShift.MulSubshift.ofForbidden_forbiddenPatterns` and `SymbolicDynamics.FullShift.isClosed_and_mapsTo_mulShift_iff_exists_mulForbidden`: characterization of closed shift-invariant subsets (subshifts) over discrete alphabets and left-cancellative monoids as sets avoiding a family of forbidden patterns.
- `SymbolicDynamics.FullShift.MulSubshift.IsOfFiniteType` / `SymbolicDynamics.FullShift.Subshift.IsOfFiniteType` and `SymbolicDynamics.FullShift.MulSubshift.HasWindow` / `SymbolicDynamics.FullShift.Subshift.HasWindow`: subshifts of finite type, equivalence with bounded-window presentations over finite alphabets, and closure under `⊤`, `⊥`, and `⊓`.
- `SymbolicDynamics.FullShift.goldenMeanSubshift` and `SymbolicDynamics.FullShift.sunnySideUpSubshift`: nonempty proper subshifts on `ℕ → Bool` separating `Subshift.IsOfFiniteType` from general subshifts.

**Literature-linked results**

- *theorem, close match* — Bounded-window characterization of SFTs and strict separation between the golden-mean SFT and the non-SFT sunny-side-up subshift. (6 declarations; Lind & Marcus 1995; Ceccherini-Silberstein & Coornaert 2010)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Morse & Hedlund 1938](https://doi.org/10.2307/2371264), *Symbolic Dynamics*


### Isomorphism Pullbacks of Subshifts and Subshift Automorphism Groups

`PaperLib.Dynamics.SymbolicDynamics.SubshiftAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/SubshiftAut.lean) · 26 public theorems · 4 definitions · 371 lines

This module develops pullback transport of finite patterns and multiplicative subshifts along monoid isomorphisms on `SymbolicDynamics.FullShift.MulSubshift A G`, together with the automorphism group structure on topological self-conjugacies `SymbolicDynamics.FullShift.MulSubshiftEquiv X X` and the right-translation embedding `G →* MulSubshiftEquiv (⊤ : MulSubshift A G) ⊤`.

**Main declarations**

- `SymbolicDynamics.FullShift.Pattern.comapEquiv`, `Pattern.comapEquiv_def`, `Pattern.comapEquiv_support`, `Pattern.comapEquiv_config`: pullback of finite patterns along an equivalence of index types.
- `SymbolicDynamics.FullShift.MulSubshift.comapMulEquiv`, `MulSubshift.comapMulEquiv_def`, `MulSubshift.mem_comapMulEquiv_iff`, `MulSubshift.comapMulEquiv_refl`, `MulSubshift.comapMulEquiv_trans`, `MulSubshift.comapMulEquiv_symm_comapMulEquiv`, `MulSubshift.comapMulEquiv_top`, `MulSubshift.comapMulEquiv_bot`, `MulSubshift.comapMulEquiv_nonempty_iff`, `MulSubshift.comapMulEquiv_ofForbidden`, `MulSubshift.comapMulEquiv_isOfFiniteType_iff`: contravariant pullback of subshifts along multiplicative isomorphisms, forbidden-pattern commutation, and finite-type invariance.
- `SymbolicDynamics.FullShift.MulSubshiftEquiv.instGroup`, `MulSubshiftEquiv.one_def`, `MulSubshiftEquiv.mul_def`, `MulSubshiftEquiv.inv_def`, `MulSubshiftEquiv.instFinite`: group structure on `MulSubshiftEquiv X X` and finiteness of `MulSubshiftEquiv X Y` over finite alphabets and finite monoids.
- `SymbolicDynamics.FullShift.rightMulAut`, `rightMulAut_def`, `coe_rightMulAut_apply`, `rightMulAut_injective`: right-translation homomorphism into `MulSubshiftEquiv ⊤ ⊤` and its injectivity over nontrivial alphabets.
- `SymbolicDynamics.FullShift.constBoolSubshift`, `constBoolSubshift_def`, `mem_constBoolSubshift_iff`, `witness_nontrivial_comapMulEquiv_multiplicative_int`, `witness_nontrivial_rightMulAut_zmod2`: constant binary subshift and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Preservation of forbidden-pattern presentations and finite-type property under group isomorphism pullback, and injectivity of the right-translation automorphism embedding. (5 declarations; Ceccherini-Silberstein & Coornaert 2010; Lind & Marcus 1995)

**Sources**: [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Boyle, Lind & Rudolph 1988](https://doi.org/10.1090/s0002-9947-1988-0927684-2), *The automorphism group of a shift of finite type*


### Self-Synchronizing Return-Word Codebooks on Primitive Directed Graphs

`PaperLib.Dynamics.SymbolicDynamics.SyncCodebook` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/SyncCodebook.lean) · 10 public theorems · 2 definitions · 1,029 lines

Given a finite nontrivial directed graph `(V, R)` whose indicator transition matrix `Matrix.transitionMatrix ℝ R` is primitive, this module constructs a self-synchronizing, covering, exact length-preserving injective codebook encoding all return words of lengths `g ∈ [N, 2 * N - 1]` for any subexponential-complexity two-sided subshift `S : Subshift B ℤ`:

1. **Primitive graph walk extraction (`Dynamics.exists_sync_blocks_of_isPrimitive`)**: every finite nontrivial primitive directed graph `(V, R)` admits a base vertex `v₀`, a mixing threshold `K ≥ 1`, a covering closed walk `Γ_cov` visiting every vertex of `V`, a distinguished vertex `v_out`, and two equal-length closed walks `C₀, C₁` of length `L ≥ 1` at `v₀` such that `v_out ∉ C₀` and `v_out ∈ C₁` (in particular `¬ (C₁ <:+: C₀ ++ C₀)`).
2. **Self-synchronizing codeword family (`Dynamics.syncCodeword`)**: setting `R_sync` strictly above the maximum possible `v_out`-free run inside the non-header portion of any codeword (`Γ_cov ++ C₁ ++ payload ++ bridge`), the header `syncWord := C₀^{R_sync} ++ C₁` occurs as a leftmost-anchorable marker inside any bi-infinite concatenation of codewords at a unique fixed offset from every codeword boundary:
- every codeword has `v_out`-free prefix `C₀^{R_sync}` followed by `C₁` (containing `v_out`);
- inside `Γ_cov ++ C₁ ++ payload ++ bridge`, every `C₀` payload bit is bracketed by `C₁` separators, so no `v_out`-free contiguous subword can reach length `R_sync * L`;
- consequently, in any bi-infinite concatenation of codewords, a coordinate `j` is the start of a codeword if and only if the `v_out`-free run ends at a fixed offset `j + R_sync * L + p₀` and extends at least `R_sync * L` steps to the left (`Dynamics.sync_cluster_iff_start`).
3. **Subexponential return-word encoding (`Dynamics.exists_sync_codebook_of_subexponential`)**: for any subexponential-complexity two-sided subshift `S` over a finite alphabet, for all sufficiently large `N` the exponentially abundant self-synchronizing codewords of each length `g ∈ [N, 2 * N - 1]` strictly outnumber `S.biComplexity g`, yielding an injective, exact length-preserving, covering, self-synchronizing codebook encoding every `S`-word of length `g ∈ [N, 2 * N - 1]`.

**Main declarations**

- `Dynamics.IsGraphWalk`: `R`-admissible walk `w : List V` from `u` to `v`.
- `Dynamics.exists_isGraphWalk_length_iff_pow_pos`: walk-length characterization via matrix powers.
- `Dynamics.exists_sync_blocks_of_isPrimitive`: extracts `v₀`, `K`, `L`, `v_out`, `Γ_cov`, `C₀`, `C₁` with `v_out ∉ C₀`, `v_out ∈ C₁`, and `¬ (C₁ <:+: C₀ ++ C₀)`.
- `Dynamics.exists_sync_codebook_of_subexponential`: constructs the self-synchronizing, covering, length-preserving injective return-word codebook for any subexponential-complexity subshift `S`.

**Literature-linked results**

- *theorem, close match* — Extraction of self-synchronizing covering walks in primitive directed graphs and length-preserving injective codebooks for subexponential-complexity subshifts. (3 declarations; Krieger 1982; Boyle 1983; Quas & Soo 2015; Lind & Marcus 1995)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Krieger 1982](https://doi.org/10.1017/s0143385700001516), *On the subsystems of topological Markov chains*; [Boyle 1983](https://doi.org/10.1017/s0143385700002133), *Lower entropy factors of sofic systems*; [Quas & Soo 2015](https://doi.org/10.1090/tran/6489), *Ergodic universality of some topological dynamical systems*


### Toeplitz Points, Toeplitz Subshifts, and the Gottschalk–Hedlund Isochronous Criterion

`PaperLib.Dynamics.SymbolicDynamics.Toeplitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Toeplitz.lean) · 23 public theorems · 4 definitions · 612 lines

This module develops the theory of bi-infinite Toeplitz points and Toeplitz subshifts over an arbitrary alphabet `α`, including common-period existence on finite coordinate sets, uniform recurrence and minimality of Toeplitz subshifts, the Gottschalk–Hedlund isochronous characterization of Toeplitz orbit closures, and nontrivial separation witnesses over `Bool`.

**Main declarations**

- `SymbolicDynamics.FullShift.IsToeplitzPoint`, `isToeplitzPoint_def`, `isToeplitzPoint_iff`, `IsToeplitzPoint.shift`, `isToeplitzPoint_shift_iff`, `isToeplitzPoint_const`, `IsToeplitzPoint.comp`, `IsToeplitzPoint.exists_common_period`, `IsToeplitzPoint.isUniformlyRecurrentBiInfinite`: bi-infinite Toeplitz sequences, shift invariance, finite common periods, and uniform recurrence.
- `SymbolicDynamics.FullShift.Subshift.IsToeplitz`, `Subshift.isToeplitz_def`, `Subshift.isToeplitz_iff`, `Subshift.isToeplitz_iff_exists_eq_hull`, `Subshift.IsToeplitz.nonempty`, `IsToeplitzPoint.isToeplitz_hull`, `isMinimalSubset_hull_of_isUniformlyRecurrentBiInfinite`, `Subshift.IsToeplitz.isMinimalSubset_restrictShift`: Toeplitz subshifts and topological minimality over discrete alphabets.
- `SymbolicDynamics.FullShift.isToeplitz_hull_of_forall_exists_arithProg`, `SymbolicDynamics.FullShift.forall_exists_arithProg_of_isToeplitz_hull`, `SymbolicDynamics.FullShift.isToeplitz_hull_iff_forall_exists_arithProg`: Gottschalk–Hedlund isochronous characterization of when `Subshift.hull {x}` is a Toeplitz subshift.
- `SymbolicDynamics.FullShift.isToeplitzPoint_altBool`, `SymbolicDynamics.FullShift.isToeplitz_hull_altBool`, `SymbolicDynamics.FullShift.isToeplitz_hull_const_false`, `SymbolicDynamics.FullShift.not_isToeplitzPoint_indicatorZero`, `SymbolicDynamics.FullShift.not_isToeplitz_hull_indicatorZero`: nontrivial positive and negative separation witnesses over `Bool`.

**Literature-linked results**

- *theorem, exact match* — Uniform recurrence and minimality of Toeplitz subshifts and the Gottschalk–Hedlund isochronous arithmetic-progression characterization. (6 declarations; Jacobs & Keane 1969; Downarowicz 2005; Gottschalk & Hedlund 1955; Markley & Paul 1979)

**Sources**: [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Petersen 1983](https://doi.org/10.1017/cbo9780511608728), *Ergodic Theory*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Jacobs & Keane 1969](https://doi.org/10.1007/bf00537017), *0-1-sequences of Toeplitz type*; [Downarowicz 2005](https://doi.org/10.1090/conm/385/07188), *Survey of odometers and Toeplitz flows*; [Markley & Paul 1979](https://doi.org/10.1007/bf02760887), *Almost automorphic symbolic minimal sets without unique ergodicity*


### Regular Toeplitz Dynamics: Unique Ergodicity, Zero Entropy, and Odometer Factor Theory

`PaperLib.Dynamics.SymbolicDynamics.ToeplitzFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/ToeplitzFactor.lean) · 5 public theorems · 0 definitions · 1,334 lines

This module develops the dynamical and factor theory of regular and universal regular Toeplitz sequences and subshifts on top of `PaperLib.Dynamics.SymbolicDynamics.RegularToeplitz`:

1. **Unique ergodicity and zero topological entropy**: every regular Toeplitz subshift over a finite discrete alphabet is uniquely ergodic (`Dynamics.IsRegularToeplitzSubshift.isUniquelyErgodic`) via Oxtoby's uniform word-frequency criterion, and has zero Bowen–Dinaburg topological cover entropy (`Dynamics.IsRegularToeplitzSubshift.coverEntropy_eq_zero`).
2. **Almost one-to-one universal odometer factor**: every universal regular Toeplitz subshift admits a continuous surjective factor map onto `Dynamics.universalOdometer` intertwining the unit left shift with `Dynamics.universalOdometerAddOne`, with a singleton fiber at the defining Toeplitz point (`Dynamics.IsUniversalRegularToeplitzSeq.exists_almostOneToOne_factor_universalOdometer`).
3. **Finite-to-one factor preservation**: if a minimal subshift factors almost one-to-one onto `Dynamics.universalOdometer` and admits a continuous surjective finite-to-one factor map onto a compact Hausdorff system `(Y, f)`, then the universal odometer factor descends to `Y` with a singleton fiber (`Dynamics.exists_factor_universalOdometer_of_finiteToOne_factor`), and every sliding-block image of a regular Toeplitz sequence is regular Toeplitz with the same period structure (`Dynamics.isRegularToeplitzSeq_of_slidingBlockCode`).

**Main declarations**

- `Dynamics.IsRegularToeplitzSubshift.isUniquelyErgodic`
- `Dynamics.IsRegularToeplitzSubshift.coverEntropy_eq_zero`
- `Dynamics.IsUniversalRegularToeplitzSeq.exists_almostOneToOne_factor_universalOdometer`
- `Dynamics.exists_factor_universalOdometer_of_finiteToOne_factor`
- `Dynamics.isRegularToeplitzSeq_of_slidingBlockCode`

**Literature-linked results**

- *theorem, exact match* — Jacobs–Keane (1969) / Downarowicz (2005) dynamical properties of regular Toeplitz subshifts: unique ergodicity, zero cover entropy, almost 1-to-1 odometer factor, and stability under sliding block codes. (5 declarations; Jacobs & Keane 1969; Downarowicz 2005; Williams 1984; Oxtoby 1952)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Downarowicz 2011](https://doi.org/10.1017/cbo9780511976155), *Entropy in Dynamical Systems*; [Jacobs & Keane 1969](https://doi.org/10.1007/bf00537017), *0-1-sequences of Toeplitz type*; [Downarowicz 2005](https://doi.org/10.1090/conm/385/07188), *Survey of odometers and Toeplitz flows*; [Williams 1984](https://doi.org/10.1007/bf00534085), *Toeplitz minimal flows which are not uniquely ergodic*; [Oxtoby 1952](https://doi.org/10.1090/s0002-9904-1952-09580-x), *Ergodic sets*


### Density of Universal Regular Toeplitz Subshifts in Infinite Irreducible Markov Shifts

`PaperLib.Dynamics.SymbolicDynamics.ToeplitzMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/ToeplitzMarkov.lean) · 1 public theorems · 4 definitions · 1,299 lines

This module constructs universal regular Toeplitz sequences inside any infinite irreducible two-sided topological Markov shift `twoSidedMarkovSubshift T` whose orbit closure matches all admissible words of any prescribed finite length `n₀`.

**Main declarations**

- `Dynamics.exists_universalRegularToeplitz_in_markov`: given a finite discrete alphabet `A`, an irreducible transition relation `T : A → A → Prop` with infinite `TwoSidedMarkovSpace T`, and `n₀ : ℕ`, produces a `T`-admissible universal regular Toeplitz sequence `z : ℤ → A` whose hull satisfies `(Subshift.hull {z}).biLanguageOfLength n₀ =` `(twoSidedMarkovSubshift T).biLanguageOfLength n₀`.

**Literature-linked results**

- *theorem, close match* — Construction of universal regular Toeplitz sequences inside any infinite irreducible two-sided Markov shift matching its admissible language up to any prescribed length n_0. (1 declaration; Downarowicz 2005; Jacobs & Keane 1969; Williams 1984; Lind & Marcus 1995)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Downarowicz 2005](https://doi.org/10.1090/conm/385/07188), *Survey of odometers and Toeplitz flows*; [Jacobs & Keane 1969](https://doi.org/10.1007/bf00537017), *0-1-sequences of Toeplitz type*; [Williams 1984](https://doi.org/10.1007/bf00534085), *Toeplitz minimal flows which are not uniquely ergodic*


### Toeplitz Subshifts, Essential Period Structures, and Maximal Equicontinuous Odometer Factors

`PaperLib.Dynamics.SymbolicDynamics.ToeplitzOdometer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/ToeplitzOdometer.lean) · 28 public theorems · 8 definitions · 1,182 lines

This module bridges bi-infinite Toeplitz sequences and subshifts (`SymbolicDynamics.FullShift.IsToeplitzPoint`, `Subshift.IsToeplitz`) with inverse-limit odometers (`PaperLib.Dynamics.InvLimOdometer`) and dynamical endomorphism/automorphism groups (`Dynamics.DynEnd`, `Dynamics.DynAut`):

1. **Shift Homeomorphisms and Conjugacy Invariants (`SymbolicDynamics.FullShift.Subshift`, `Dynamics`)**:
- `Subshift.restrictShiftHomeomorph`: the shift map $x \mapsto \sigma^g(x)$ on a subshift over an additive commutative group $G$, bundled as a homeomorphism $X \simeq_t X$.
- `Dynamics.Homeomorph.dynEndMulEquiv` and `Dynamics.Homeomorph.dynAutMulEquiv`: topological conjugacies of dynamical systems induce monoid and group isomorphisms on dynamical endomorphisms and automorphisms.
2. **Skeleton Maps and Essential Period Structures (`Dynamics`)**:
- `Dynamics.skeleton`: the $p$-periodic skeleton $S_p(x) \in (\mathcal{A} \cup \{?\})^{\mathbb{Z}}$ encoding $x_n$ for $n \in \mathrm{Per}_p(x)$ and $?$ (`none`) elsewhere.
- `Dynamics.isEssentialPeriod_iff_forall_periodicPart_ne`: characterization of essential periods by strict inclusion of periodic parts for proper divisors.
- `Dynamics.IsToeplitzPoint.exists_essentialPeriodStructure_one`: extraction of a dividing periodic structure $(p_k)_{k \in \mathbb{N}}$ of essential periods with $p_0 = 1$ covering $\mathbb{Z}$.
3. **Maximal Equicontinuous Odometer Factor of a Toeplitz Subshift (`Dynamics.toeplitzFactor`)**:
- `Dynamics.toeplitzOdometerSeq` and `Dynamics.toeplitzFactor`: continuous surjective semiconjugacy $\pi : (X, \sigma) \to (\widetilde{\mathbb{Z}}(s), +\tilde{1})$ sending the generating Toeplitz point $x$ to $0$, recovering the shifted skeleton identity $S_{p_k}(y) = \sigma^{j_k} S_{p_k}(x)$, almost one-to-one property, maximal equicontinuous factor property, and commutativity of $\mathrm{End}(X, \sigma)$ and $\mathrm{Aut}(X, \sigma)$.

**Main declarations**

- `SymbolicDynamics.FullShift.Subshift.restrictShiftHomeomorph`, `SymbolicDynamics.FullShift.Subshift.restrictShiftHomeomorph_zpow_apply`, `SymbolicDynamics.FullShift.Subshift.IsMinimalSubset.isMinimal_restrictShiftHomeomorph`, `SymbolicDynamics.FullShift.Subshift.IsToeplitz.isMinimal_restrictShiftHomeomorph`, `Dynamics.Homeomorph.dynEndMulEquiv`, `Dynamics.Homeomorph.dynAutMulEquiv`: shift homeomorphisms on subshifts and conjugacy invariance of endomorphism and automorphism groups.
- `Dynamics.skeleton`, `Dynamics.skeleton_shift`, `Dynamics.isEssentialPeriod_iff_forall_periodicPart_ne`, `Dynamics.exists_essentialPeriod_dvd_of_pos`, `Dynamics.IsToeplitzPoint.exists_essentialPeriodStructure_one`: skeleton maps and essential period structures.
- `Dynamics.toeplitzOdometerSeq`, `Dynamics.toeplitzFactor`, `Dynamics.continuous_toeplitzFactor`, `Dynamics.surjective_toeplitzFactor`, `Dynamics.semiconj_toeplitzFactor`, `Dynamics.toeplitzFactor_base`, `Dynamics.toeplitzFactor_fiber_zero`, `Dynamics.skeleton_eq_shift_of_mem_hull`, `Topology.IsAlmostOneToOne.of_isMinimal_singleton_fiber`, `Dynamics.isAlmostOneToOne_toeplitzFactor`, `Dynamics.isMaximalEquicontinuousFactor_toeplitzFactor`, `SymbolicDynamics.FullShift.Subshift.IsToeplitz.dynEnd_comm`, `SymbolicDynamics.FullShift.Subshift.IsToeplitz.dynAut_comm`: maximal equicontinuous odometer factor and commutativity of Toeplitz endomorphism and automorphism groups.

**Literature-linked results**

- *theorem, exact match* — Williams (1984) maximal equicontinuous odometer factor theorem and commutativity of End(X, σ) and Aut(X, σ) for every Toeplitz subshift. (8 declarations; Williams 1984; Downarowicz 2005; Cortez & Petite 2008; Donoso, Durand, Maass & Petite 2016)

**Sources**: [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Durand & Perrin 2022](https://doi.org/10.1017/9781108976039), *Dimension Groups and Dynamical Systems*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Williams 1984](https://doi.org/10.1007/bf00534085), *Toeplitz minimal flows which are not uniquely ergodic*; [Downarowicz 2005](https://doi.org/10.1090/conm/385/07188), *Survey of odometers and Toeplitz flows*; [Cortez & Petite 2008](https://doi.org/10.1112/jlms/jdn002), *G -odometers and their almost one-to-one extensions*; [Donoso, Durand, Maass & Petite 2016](https://doi.org/10.1017/etds.2015.70), *On automorphism groups of low complexity subshifts*


### Subshift Automorphism Countability, Periodic Toeplitz Subshifts, and Disjoint Products

`PaperLib.Dynamics.SymbolicDynamics.ToeplitzProducts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/ToeplitzProducts.lean) · 13 public theorems · 6 definitions · 632 lines

This module complements `PaperLib.Dynamics.SymbolicDynamics.ToeplitzOdometer` with three structural tools for two-sided symbolic dynamics and Toeplitz subshifts, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Countability of Subshift Automorphism Groups (`Subshift.countable_dynAut`)**: Every dynamical automorphism of a two-sided subshift over a finite discrete alphabet is determined by a finite sliding-block window and local rule (via the Curtis--Hedlund--Lyndon theorem), so `Dynamics.DynAut (X.restrictShiftHomeomorph 1)` is countable.
2. **Finite Primitive Periodic Toeplitz Subshifts (`Dynamics.periodicSequence`)**: Every $N$-periodic sequence $i \mapsto w(i \bmod N)$ generated by $w : \mathbb{Z}/N\mathbb{Z} \to A$ is a Toeplitz point of period $N$; when $N$ is an essential period over a discrete alphabet, its orbit closure $\overline{\mathcal{O}(w^\infty)}$ is topologically conjugate to $(\mathbb{Z}/N\mathbb{Z}, +1)$ and has dynamical automorphism group isomorphic to $\mathbb{Z}/N\mathbb{Z}$.
3. **Cartesian Product Subshifts (`Subshift.prodSubshift`)**: Realizes $X_1 \times X_2$ as a subshift over $A_1 \times A_2$ conjugate to the product shift, and proves that the product subshift of two Furstenberg-disjoint Toeplitz subshifts over compact discrete alphabets is again a Toeplitz subshift.

**Main definitions**

- `Dynamics.periodicSequence`: bi-infinite $N$-periodic sequence $i \mapsto w(i \bmod N)$ generated by $w : \mathbb{Z}/N\mathbb{Z} \to A$.
- `PaperLib.Dynamics.periodicSubshiftHomeomorph`: canonical homeomorphism `ZMod N ≃ₜ Subshift.hull ({periodicSequence N w} : Set (ℤ → A))` when $N$ is an essential period.
- `Dynamics.periodicSubshiftDynAutMulEquiv`: multiplicative group isomorphism `DynAut ((Subshift.hull {periodicSequence N w}).restrictShiftHomeomorph 1) ≃* Multiplicative (ZMod N)` when $N$ is an essential period.
- `SymbolicDynamics.FullShift.Subshift.prodSubshift`: Cartesian product subshift $X_1 \times X_2$ over the product alphabet $A_1 \times A_2$.
- `SymbolicDynamics.FullShift.Subshift.prodSubshiftHomeomorph`: canonical homeomorphism `(X₁ × X₂) ≃ₜ X₁.prodSubshift X₂`.

**Main results**

- `SymbolicDynamics.FullShift.Subshift.countable_dynAut`, `SymbolicDynamics.FullShift.Subshift.IsToeplitz.countable_dynAut`: countability of dynamical automorphism groups of two-sided subshifts and Toeplitz subshifts over finite discrete alphabets.
- `Dynamics.periodicSequence_apply`, `Dynamics.isToeplitzPoint_periodicSequence`, `Dynamics.shift_periodicSequence`: evaluation, Toeplitz property, and shift equivariance of periodic sequences.
- `PaperLib.Dynamics.periodicSubshiftHomeomorph_apply`, `PaperLib.Dynamics.semiconj_periodicSubshiftHomeomorph`: coordinate evaluation and shift semiconjugacy of `PaperLib.Dynamics.periodicSubshiftHomeomorph`.
- `PaperLib.Dynamics.periodicSubshiftDynAutMulEquiv_symm_apply`, `PaperLib.Dynamics.periodicSubshiftDynAutMulEquiv_apply_base`: explicit shift-action formulas for `Dynamics.periodicSubshiftDynAutMulEquiv`.
- `SymbolicDynamics.FullShift.Subshift.mem_prodSubshift_iff`, `SymbolicDynamics.FullShift.Subshift.prodSubshiftHomeomorph_apply`, `SymbolicDynamics.FullShift.Subshift.semiconj_prodSubshiftHomeomorph`: membership, evaluation, and shift semiconjugacy of Cartesian product subshifts.
- `SymbolicDynamics.FullShift.Subshift.IsToeplitz.prodSubshift`: the product subshift of two Furstenberg-disjoint Toeplitz subshifts over compact discrete alphabets is a Toeplitz subshift.

**Literature-linked results**

- *theorem, close match* — Countability of Aut(X, σ) for every finite-alphabet subshift, periodic Toeplitz conjugacy and automorphism group, and stability of Toeplitz subshifts under disjoint-period products. (8 declarations; Hedlund 1969; Cyr & Kra 2015; Donoso, Durand, Maass & Petite 2016; Downarowicz 2005)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Gottschalk & Hedlund 1955](https://doi.org/10.1090/coll/036), *Topological Dynamics*; [Cyr & Kra 2015](https://doi.org/10.1017/fms.2015.3), *The Automorphism Group of a Shift of Linear Growth: Beyond Transitivity*; [Donoso, Durand, Maass & Petite 2016](https://doi.org/10.1017/etds.2015.70), *On automorphism groups of low complexity subshifts*; [Downarowicz 2005](https://doi.org/10.1090/conm/385/07188), *Survey of odometers and Toeplitz flows*; [Hedlund 1969](https://doi.org/10.1007/bf01691062), *Endomorphisms and automorphisms of the shift dynamical system*


### Topological Markov Shifts and Higher-Block Presentations

`PaperLib.Dynamics.SymbolicDynamics.TopologicalMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/TopologicalMarkov.lean) · 93 public theorems · 21 definitions · 1,009 lines

Flags: 2 formalization caveats

This module develops `{0, 1}`-valued matrices, one-sided and two-sided topological Markov shifts, directed-multigraph edge shifts, higher-block presentations on `ℕ` and `ℤ`, and the topological conjugacy reduction of bounded-window and arbitrary subshifts of finite type to `1`-step topological Markov shifts.

**Main declarations**

- `Matrix.IsZeroOne`: `{0, 1}`-valued matrices over a type equipped with `0` and `1`.
- `SymbolicDynamics.FullShift.oneSidedMarkovShift`, `SymbolicDynamics.FullShift.twoSidedMarkovShift`, `SymbolicDynamics.FullShift.edgeTransitionMatrix`, `SymbolicDynamics.FullShift.oneSidedEdgeShift`, `SymbolicDynamics.FullShift.twoSidedEdgeShift`: one-sided and two-sided topological Markov shifts and edge shifts, with `{0, 1}` window presentations and finite-type properties.
- `SymbolicDynamics.FullShift.higherBlockMap`, `SymbolicDynamics.FullShift.twoSidedHigherBlockMap`, `SymbolicDynamics.FullShift.higherBlockProj`, `SymbolicDynamics.FullShift.twoSidedHigherBlockProj`, `SymbolicDynamics.FullShift.higherBlockOverlapSet`, `SymbolicDynamics.FullShift.twoSidedHigherBlockOverlapSet`, `SymbolicDynamics.FullShift.Subshift.higherBlock`, `SymbolicDynamics.FullShift.Subshift.twoSidedHigherBlock`, `SymbolicDynamics.FullShift.Subshift.higherBlockHomeomorph`, `SymbolicDynamics.FullShift.Subshift.twoSidedHigherBlockHomeomorph`: higher-block recodings, overlap consistency loci, and shift-equivariant homeomorphisms onto higher-block subshifts.
- `SymbolicDynamics.FullShift.combineHigherBlocks`, `SymbolicDynamics.FullShift.twoSidedCombineHigherBlocks`, `SymbolicDynamics.FullShift.sftMarkovMatrix`, `SymbolicDynamics.FullShift.twoSidedSftMarkovMatrix`, `SymbolicDynamics.FullShift.higherBlock_ofForbidden_eq_oneSidedMarkovShift`, `SymbolicDynamics.FullShift.twoSidedHigherBlock_ofForbidden_eq_twoSidedMarkovShift`, `SymbolicDynamics.FullShift.Subshift.IsOfFiniteType.exists_oneSidedMarkovShift_conjugacy`, `SymbolicDynamics.FullShift.Subshift.IsOfFiniteType.exists_twoSidedMarkovShift_conjugacy`: reduction of bounded-window and arbitrary SFTs on `ℕ` and `ℤ` to topological Markov shifts.

**Literature-linked results**

- *theorem, exact match* — Fundamental higher-block conjugacy theorem: every one-sided or two-sided shift of finite type is topologically conjugate to a 1-step topological Markov shift (Lind & Marcus, Thm. 2.3.2). (4 declarations; Lind & Marcus 1995; Kitchens 1998; Williams 1973; Adler, Goodwyn & Weiss 1977)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Kitchens 1998](https://doi.org/10.1007/978-3-642-58822-8), *Symbolic Dynamics: One-sided, Two-sided and Countable State Markov Shifts*; [Brin & Stuck 2002](https://doi.org/10.1017/cbo9780511755316), *Introduction to Dynamical Systems*; [Williams 1973](https://doi.org/10.2307/1970908), *Classification of Subshifts of Finite Type*; [Adler, Goodwyn & Weiss 1977](https://doi.org/10.1007/bf02761605), *Equivalence of topological Markov shifts*; [Lind 1984](https://doi.org/10.1017/s0143385700002443), *The entropies of topological Markov shifts and a related class of algebraic integers*; [Marcus 1979](https://doi.org/10.1007/bf01295238), *Factors and extensions of full shifts*


### Topological Partitions, Symbolic Representations, and Markov Partitions

`PaperLib.Dynamics.SymbolicDynamics.TopologicalPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/TopologicalPartition.lean) · 36 public theorems · 11 definitions · 838 lines

Flags: 1 formalization caveat

This module formalizes topological partitions of compact spaces equipped with group actions, allowed patterns, the induced symbolic subshift `PaperLib.Dynamics.TopologicalPartition.symbolicSubshift`, cylinder intersections, symbolic representations, Markov partitions, Labbé's minimality criterion for symbolic representations, the continuous equivariant factor map onto the base space, transfer of minimality and aperiodicity, and the side-partition refinement embedding into a Wang shift under standard Lean axioms.

**Main definitions**

- `PaperLib.Dynamics.TopologicalPartition`: partition of a topological space `M` into pairwise disjoint open atoms `{P_i}_{i ∈ ι}` whose closures cover `M`.
- `PaperLib.Dynamics.TopologicalPartition.IsRegularOpen`: predicate asserting `interior (closure (P_i)) = P_i` for every atom.
- `PaperLib.Dynamics.TopologicalPartition.boundary` and `PaperLib.Dynamics.TopologicalPartition.orbitBoundary`: the union of atom frontiers and its orbit preimage under a group action.
- `PaperLib.Dynamics.TopologicalPartition.IsAllowedPattern` and `PaperLib.Dynamics.TopologicalPartition.symbolicSubshift`: allowed finite patterns and the symbolic subshift `𝒳_{𝒫, R}`.
- `PaperLib.Dynamics.TopologicalPartition.cylinderAt`, `PaperLib.Dynamics.TopologicalPartition.GivesSymbolicRepresentation`, and `PaperLib.Dynamics.TopologicalPartition.IsMarkovPartition`: cylinder intersections, unique point coding, and Markov partitions.
- `PaperLib.Dynamics.TopologicalPartition.canonicalCoding` and `PaperLib.Dynamics.TopologicalPartition.symbolicFactorMap`: canonical coding off boundary orbits and the continuous, equivariant, surjective factor map `𝒳_{𝒫, R} → M`.

**Main results**

- `PaperLib.Dynamics.TopologicalPartition.dense_compl_orbitBoundary`: Baire residuality and density of the complement of the orbit boundary for finite partitions and countable actions.
- `PaperLib.Dynamics.TopologicalPartition.givesSymbolicRepresentation_of_isMinimal`: Labbé's minimality criterion ensuring a symbolic representation when an atom has trivial translation stabilizer.
- `PaperLib.Dynamics.TopologicalPartition.continuous_symbolicFactorMap`, `PaperLib.Dynamics.TopologicalPartition.surjective_symbolicFactorMap`, and `PaperLib.Dynamics.TopologicalPartition.injOn_symbolicFactorMap`: continuity, surjectivity, and injectivity off boundary orbits for the symbolic factor map.
- `PaperLib.Dynamics.TopologicalPartition.isMinimalSubshift_symbolicSubshift` and `PaperLib.Dynamics.TopologicalPartition.isAperiodicSubshift_symbolicSubshift`: inheritance of minimality and freeness from `(M, G)` to `𝒳_{𝒫, R}`.
- `PaperLib.Dynamics.TopologicalPartition.symbolicSubshift_le_wangShift`: inclusion `𝒳_{𝒫, R} ≤ Ω_T` when `𝒫` refines four shifted side partitions.

**Literature-linked results**

- *theorem, close match* — Baire residuality of the complement of the orbit boundary, Labbé's minimality/aperiodicity transfer for symbolic representations, and Wang-shift inclusion. (8 declarations; Adler 1998; Labbé 2021; Bowen 1970)

**Sources**: [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*; [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Adler 1998](https://doi.org/10.1090/s0273-0979-98-00737-x), *Symbolic dynamics and Markov partitions*; [Bowen 1970](https://doi.org/10.2307/2373370), *Markov Partitions for Axiom A Diffeomorphisms*; [Sinai 1968](https://doi.org/10.1007/bf01075361), *Markov partitions and C-diffeomorphisms*; [Labbé 2021](https://doi.org/10.5802/ahl.73), *Markov partitions for toral Z^2-rotations featuring Jeandel-Rao Wang shift and model sets*


### Misiurewicz–Ziemian, Pointwise, and Measure Rotation Sets on the Two-Torus

`PaperLib.Dynamics.SymbolicDynamics.Torus.RotationSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/Torus/RotationSet.lean) · 37 public theorems · 5 definitions · 730 lines

Building on planar integer lattice shifts, degree-one two-torus lifts, `ℤ²`-periodic observables, and `F`-invariant expectations (`PaperLib.Dynamics.Torus.Lift`), this module develops the theory of Misiurewicz–Ziemian, pointwise, invariant-expectation (measure), and torus rotation sets on the two-torus under standard Lean axioms:

- **Rotation sets and integral rotation vectors**: `PaperLib.Dynamics.mzRotationSet`, `PaperLib.Dynamics.pointwiseRotationSet`, `PaperLib.Dynamics.measureRotationSet`, `PaperLib.Dynamics.torusRotationSet`, and `PaperLib.Dynamics.IsTorusLift2D.torusRotationVector`.
- **Riesz–Markov–Kakutani identification**: identification of the measure rotation set with integral rotation vectors of descended-map-invariant Borel probability measures on `UnitAddTorus (Fin 2)` (`PaperLib.Dynamics.IsTorusLift2D.measureRotationSet_eq_measurePreserving`).
- **Periodic orbits and quantitative convergence**: rational rotation vectors of `(mod ℤ²)`-periodic orbits with an explicit `O(n⁻¹)` average-displacement convergence rate.
- **Compactness and the Misiurewicz–Ziemian convex-hull theorem**: compactness and nonemptiness of both rotation sets, Krylov–Bogoliubov weak-* inclusion, geometric Hahn–Banach separation, and the identity `measureRotationSet F = convexHull ℝ (mzRotationSet F)` via Carathéodory compactness.
- **Shift equivariance and planar translations**: equivariance under lattice shifts `intShift2D k`, lift-independence of `torusRotationSet`, and exact computation for translations and `id`.

**Main definitions**

- `PaperLib.Dynamics.mzRotationSet`: Misiurewicz–Ziemian rotation set `ρ_MZ(F)` of a planar map `F : ℝ × ℝ → ℝ × ℝ`.
- `PaperLib.Dynamics.pointwiseRotationSet`: pointwise rotation set `ρ_p(F)`.
- `PaperLib.Dynamics.measureRotationSet`: measure rotation set `ρ_m(F)` defined via `F`-invariant expectations.
- `PaperLib.Dynamics.torusRotationSet`: torus rotation set `ρ(F) = ρ_MZ(F) + ℤ²`.
- `PaperLib.Dynamics.IsTorusLift2D.torusRotationVector`: integral rotation vector of a Borel probability measure on `UnitAddTorus (Fin 2)` for a degree-one two-torus lift.

**Main results**

- `PaperLib.Dynamics.IsTorusLift2D.measureRotationSet_eq_measurePreserving`: Riesz–Markov–Kakutani characterization of `measureRotationSet F` via `descendMap`-invariant Borel probability measures.
- `PaperLib.Dynamics.mzRotationSet_subset_torusRotationSet`, `PaperLib.Dynamics.pointwiseRotationSet_subset_mzRotationSet`, `PaperLib.Dynamics.isClosed_mzRotationSet`, `PaperLib.Dynamics.convex_measureRotationSet`: basic inclusions, closedness of `mzRotationSet`, and convexity of `measureRotationSet`.
- `PaperLib.Dynamics.periodicOrbit_mem_measureRotationSet`, `PaperLib.Dynamics.IsTorusLift2D.norm_avgDisplacement2D_periodicOrbit_sub_le`, `PaperLib.Dynamics.periodicOrbit_mem_pointwiseRotationSet`, `PaperLib.Dynamics.periodicOrbit_mem_mzRotationSet`: periodic-orbit membership and `O(n⁻¹)` convergence of `avgDisplacement2D`.
- `PaperLib.Dynamics.IsTorusLift2D.isCompact_mzRotationSet`, `PaperLib.Dynamics.IsTorusLift2D.mzRotationSet_nonempty`, `PaperLib.Dynamics.IsTorusLift2D.mzRotationSet_subset_measureRotationSet`, `PaperLib.Dynamics.IsTorusLift2D.measureRotationSet_subset_closure_convexHull_mzRotationSet`, `PaperLib.Dynamics.IsTorusLift2D.measureRotationSet_eq_convexHull_mzRotationSet`, `PaperLib.Dynamics.IsTorusLift2D.isCompact_measureRotationSet`: compactness, nonemptiness, and the Misiurewicz–Ziemian convex-hull identity `ρ_m(F) = conv_ℝ(ρ_MZ(F))`.
- `PaperLib.Dynamics.mzRotationSet_intShift2D`, `PaperLib.Dynamics.torusRotationSet_intShift2D_eq`, `PaperLib.Dynamics.pointwiseRotationSet_add_const`, `PaperLib.Dynamics.mzRotationSet_add_const`, `PaperLib.Dynamics.measureRotationSet_add_const`: lattice-shift equivariance and translation rotation sets.

**Sources**: [Misiurewicz & Ziemian 1989](https://doi.org/10.1112/jlms/s2-40.3.490), *Rotation sets for maps of tori*; [Katok & Hasselblatt 1995](https://doi.org/10.1017/cbo9780511809187), *Introduction to the Modern Theory of Dynamical Systems*


### Top-Down Tree Automata, Edge Automata, Higher-Block Tree-Shifts, and Tree-SFT Reduction

`PaperLib.Dynamics.SymbolicDynamics.TreeAutomaton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/TreeAutomaton.lean) · 64 public theorems · 19 definitions · 933 lines

This module develops the foundational theory of top-down tree automata over `FreeMonoid ι`, edge tree automata, trimming of dead states, higher-block presentations of tree-shifts, and the topological conjugacy reducing any tree-shift of finite type over a finite alphabet to the accepted tree-shift of a trim edge tree automaton. All public declarations live in `namespace PaperLib.SymbolicDynamics.FullShift` and are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton`: top-down tree automaton over branching alphabet `ι`, state space `Q`, and label alphabet `A` given by a local transition set `transitions : Set (Q × A × (ι → Q))` and transition predicate `trans : Q → A → (ι → Q) → Prop`.
- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.IsComputationTree` and `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.Accepts`: valid state-labeled computation trees and accepted labeled trees `FreeMonoid ι → A`.
- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.IsTrim` and `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.CanExtend`: deadlock-freeness and state extendability to full computation trees.
- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.IsEdgeAutomaton`: edge tree automata whose labels uniquely determine parent and child states.
- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.acceptedTreeShift`: the tree-shift `MulSubshift A (FreeMonoid ι)` accepted by a finite-state top-down tree automaton.
- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.trim`: trimming to extendable states.
- `PaperLib.SymbolicDynamics.FullShift.higherBlockTreeMap`, `PaperLib.SymbolicDynamics.FullShift.higherBlockTreeProj`, `PaperLib.SymbolicDynamics.FullShift.higherBlockTreeShift`, and `PaperLib.SymbolicDynamics.FullShift.higherBlockTreeEquiv`: height-`n` higher-block tree-shift presentations and their canonical topological conjugacies `MulSubshiftEquiv`.
- `PaperLib.SymbolicDynamics.FullShift.goldenMeanTreeAutomaton`, `PaperLib.SymbolicDynamics.FullShift.GoldenMeanEdgeLabel`, and `PaperLib.SymbolicDynamics.FullShift.goldenMeanEdgeAutomaton`: concrete golden-mean tree automata and edge labels over `Bool`.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.IsEdgeAutomaton.unique_computationTree`: uniqueness of computation trees for edge tree automata.
- `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.isTrim_iff_forall_canExtend`, `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.isTrim_trim`, `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.IsEdgeAutomaton.trim`, and `PaperLib.SymbolicDynamics.FullShift.TopDownTreeAutomaton.acceptedTreeShift_trim`: characterization of trimness and invariance of the accepted tree-shift and edge property under trimming.
- `MulSubshift.IsOfFiniteType.exists_edgeTreeAutomaton_conjugacy` (in `PaperLib.SymbolicDynamics.FullShift`): conjugacy of any tree-shift of finite type over a finite alphabet to the accepted tree-shift of a trim edge tree automaton.
- `PaperLib.SymbolicDynamics.FullShift.acceptedTreeShift_goldenMeanTreeAutomaton` and `PaperLib.SymbolicDynamics.FullShift.exists_trim_isEdgeAutomaton_nonempty`: identification of the golden-mean tree-shift and nontriviality of trim edge tree automata.

**Literature-linked results**

- *theorem, exact match* — Preservation of accepted tree-shift under trimming and Aubrun–Béal (2012) higher-block conjugacy of every tree-SFT to a trim edge tree automaton. (5 declarations; Aubrun & Béal 2012; Aubrun & Béal 2010; Ban & Chang 2017)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Aubrun & Béal 2012](https://doi.org/10.1016/j.tcs.2012.07.020), *Tree-shifts of finite type*; [Aubrun & Béal 2010](https://doi.org/10.1007/978-3-642-13182-0_2), *Sofic and Almost of Finite Type Tree-Shifts*; [Ban & Chang 2017](https://doi.org/10.1090/tran/6906), *Tree-shifts: Irreducibility, mixing, and the chaos of tree-shifts*


### Tree-Shifts over Free Monoids, Combinatorial Ultrametric, and Finite-Type Characterizations

`PaperLib.Dynamics.SymbolicDynamics.TreeShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/TreeShift.lean) · 68 public theorems · 12 definitions · 1,101 lines

This module develops the topological, metric, and finite-type foundations of tree-shifts `SymbolicDynamics.FullShift.MulSubshift A (FreeMonoid ι)` over a finite branching alphabet `ι` and a discrete label alphabet `A`.

**Main declarations**

- `SymbolicDynamics.FullShift.wordsOfLength` and `SymbolicDynamics.FullShift.wordsLt`: finite sets of words in `FreeMonoid ι` of exact length `n` and of length strictly less than `n`, together with cardinality, inductive decomposition, monotonicity, and exhaustion lemmas.
- `SymbolicDynamics.FullShift.IsPrefixClosed`: prefix-closed subsets of `FreeMonoid ι`, including prefix-closedness of `wordsLt ι n`.
- `SymbolicDynamics.FullShift.treeDist` and `SymbolicDynamics.FullShift.treeMetricSpace`: combinatorial ultrametric `2 ^ (-(n : ℤ) - 1)` on labeled trees `FreeMonoid ι → A` whose induced topology is definitionally equal to the product topology when `ι` is finite and `A` is discrete, and whose open balls of radius `2 ^ (-(n : ℤ))` coincide with cylinders on `wordsLt ι n`.
- `SymbolicDynamics.FullShift.mapsTo_mulShift_of_forall_of` and `SymbolicDynamics.FullShift.MulSubshift.ofFreeMonoidGen`: construction of tree-shifts from invariance under the single-letter generator shifts `mulShift (FreeMonoid.of i)`.
- `SymbolicDynamics.FullShift.restrictBlock`, `SymbolicDynamics.FullShift.blocksOfHeight`, and `SymbolicDynamics.FullShift.blockCylinder`: restriction of labeled trees to bounded-height prefixes `wordsLt ι n`, admissible blocks of height `n`, clopen block cylinders forming a topological basis on any tree-shift, and identification with open `treeMetricSpace` balls.
- `SymbolicDynamics.FullShift.MulSubshift.isOfFiniteType_freeMonoid_iff_exists_prefixClosed`, `SymbolicDynamics.FullShift.MulSubshift.isOfFiniteType_freeMonoid_iff_exists_uniformHeight`, and `SymbolicDynamics.FullShift.MulSubshift.isOfFiniteType_freeMonoid_iff_exists_blocksOfHeight`: characterizations of tree-shifts of finite type over finite alphabets via prefix-closed forbidden patterns, uniform-height forbidden patterns on `wordsLt ι n`, and local admissibility of shifted `n`-blocks in `blocksOfHeight X n`.
- `SymbolicDynamics.FullShift.goldenMeanTreeShift` and `SymbolicDynamics.FullShift.sunnySideUpTreeShift`: nonempty proper tree-shifts on `FreeMonoid Bool → Bool` witnessing both finite-type and non-finite-type tree-shifts.

**Literature-linked results**

- *theorem, close match* — Metrization of the tree product topology and strict separation of tree-SFTs (golden-mean) from non-SFT tree-shifts (sunny-side-up). (6 declarations; Aubrun & Béal 2012; Ban & Chang 2017; Petersen & Salama 2018)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Aubrun & Béal 2012](https://doi.org/10.1016/j.tcs.2012.07.020), *Tree-shifts of finite type*; [Ban & Chang 2017](https://doi.org/10.1090/tran/6906), *Tree-shifts: Irreducibility, mixing, and the chaos of tree-shifts*; [Petersen & Salama 2018](https://doi.org/10.1016/j.tcs.2018.05.034), *Tree shift topological entropy*


### Bowen–Dinaburg Topological Entropy and Fekete Growth for Two-Sided Subshifts

`PaperLib.Dynamics.SymbolicDynamics.TwoSidedEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/TwoSidedEntropy.lean) · 14 public theorems · 1 definitions · 268 lines

Bridges the combinatorial factor language `Subshift.biLanguageOfLength` and factor complexity `Subshift.biComplexity` of two-sided subshifts `X : Subshift A ℤ` with the Bowen–Dinaburg topological entropy `Dynamics.coverEntropy (Dynamics.twoSidedShift A) (X : Set (ℤ → A))`, proved under standard Lean axioms:

- Explicit bijection `PaperLib.SymbolicDynamics.FullShift.Subshift.biLanguageOfLengthEquivTwoSidedWordSet` between length-`n` factors and `Dynamics.twoSidedWordSet`, yielding `PaperLib.SymbolicDynamics.FullShift.Subshift.biComplexity_eq_ncard_twoSidedWordSet`.
- Subadditivity `PaperLib.SymbolicDynamics.FullShift.Subshift.log_biComplexity_subadditive` of `n ↦ Real.log (X.biComplexity n)` and Fekete convergence `PaperLib.SymbolicDynamics.FullShift.Subshift.tendsto_log_biComplexity_div` to its infimum over `n ≥ 1`.
- Exact exponential word-complexity formulas `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_eq_expGrowthSup` and `coverEntropy_twoSidedShift_eq_expGrowthSup_biComplexity` (in `PaperLib.SymbolicDynamics.FullShift.Subshift`), and `EReal` convergence `PaperLib.SymbolicDynamics.FullShift.Subshift.tendsto_log_biComplexity_div_coverEntropy`.
- Nonnegativity, monotonicity, alphabet cardinality upper bound `log (#A)`, and exact evaluation `log 2` for the full two-sided binary shift `⊤ : Subshift Bool ℤ`.

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.Subshift.biLanguageOfLengthEquivTwoSidedWordSet`: explicit equivalence between length-`n` factors `X.biLanguageOfLength n` and `Dynamics.twoSidedWordSet (X : Set (ℤ → A)) n`.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.Subshift.biComplexity_eq_ncard_twoSidedWordSet`: factor complexity `X.biComplexity n` equals `(Dynamics.twoSidedWordSet (X : Set (ℤ → A)) n).ncard`.
- `PaperLib.SymbolicDynamics.FullShift.Subshift.log_biComplexity_subadditive`, `PaperLib.SymbolicDynamics.FullShift.Subshift.tendsto_log_biComplexity_div`: subadditivity and Fekete convergence of `n ↦ Real.log (X.biComplexity n) / n`.
- `PaperLib.SymbolicDynamics.FullShift.Subshift.image_twoSidedShift_eq`, `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_eq_expGrowthSup`, `coverEntropy_twoSidedShift_eq_expGrowthSup_biComplexity` (in `PaperLib.SymbolicDynamics.FullShift.Subshift`), `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_eq_sInf`, `PaperLib.SymbolicDynamics.FullShift.Subshift.tendsto_log_biComplexity_div_coverEntropy`: exact Bowen–Dinaburg topological entropy and factor-complexity growth identities.
- `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_nonneg`, `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_le_log_card`, `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_mono`, `PaperLib.SymbolicDynamics.FullShift.Subshift.coverEntropy_twoSidedShift_top_bool`: nonnegativity, monotonicity, alphabet cardinality bound, and exact `log 2` evaluation on the binary full shift.

**Literature-linked results**

- *theorem, exact match* — Fekete subadditivity limit and exact equality between Bowen–Dinaburg topological entropy and exponential factor-complexity growth for two-sided subshifts. (7 declarations; Adler, Konheim & McAndrew 1965; Bowen 1971; Fekete 1923; Lind & Marcus 1995)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Downarowicz 2011](https://doi.org/10.1017/cbo9780511976155), *Entropy in Dynamical Systems*; [Adler, Konheim & McAndrew 1965](https://doi.org/10.1090/s0002-9947-1965-0175106-9), *Topological entropy*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0274707-x), *Entropy for group endomorphisms and homogeneous spaces*; [Fekete 1923](https://doi.org/10.1007/bf01504345), *Über die Verteilung der Wurzeln bei gewissen algebraischen Gleichungen mit ganzzahligen Koeffizienten*


### Two-Sided Subshifts: Language, Minimality, Oxtoby Unique Ergodicity, and Morse–Hedlund

`PaperLib.Dynamics.SymbolicDynamics.UniqueErgodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/UniqueErgodicity.lean) · 49 public theorems · 8 definitions · 1,100 lines

Connects two-sided symbolic dynamics (`SymbolicDynamics.FullShift.Subshift α ℤ`), bi-infinite word combinatorics (`InfiniteWord`), minimality (`Dynamics.IsMinimalSubset`), and unique/strict ergodicity (`MeasureTheory.IsUniquelyErgodic`, `MeasureTheory.IsStrictlyErgodic`): two-sided languages/complexity and compactness extension (`Subshift.ofBiFactors`), minimality–uniform recurrence equivalences, Oxtoby's combinatorial criterion for unique/strict ergodicity, two-sided Morse–Hedlund finiteness and sublinear sharpness, and `Bool` witnesses.

**Main declarations**

- `mem_hull_singleton_iff`, `mem_hull_singleton_iff_biLanguage_subset`, `Subshift.biLanguageOfLength`, `Subshift.biLanguage`, `Subshift.biComplexity`, `Subshift.ofBiFactors`, `Subshift.nonempty_ofBiFactors`, `Subshift.exists_mem_ofBiFactors_biSlice_zero`, `Subshift.biLanguage_ofBiFactors`.
- `Subshift.isMinimalSubset_restrictShift_iff_forall_subshift`, `Subshift.isMinimalSubset_restrictShift_iff_biLanguage_eq`, `Subshift.isMinimalSubset_restrictShift_iff_forall_exists_infix`, `Subshift.isMinimalSubset_restrictShift_iff_forall_isUniformlyRecurrent`, `isUniformlyRecurrentBiInfinite_iff_isMinimalSubset_hull`.
- `Subshift.isUniquelyErgodic_restrictShift_iff_uniform_wordFrequency`, `Subshift.isUniquelyErgodic_restrictShift_iff_forall_eps`, `isUniquelyErgodic_hull_singleton_iff_uniform_wordFrequency`, `isUniquelyErgodic_hull_singleton_iff_forall_eps`, `Subshift.isStrictlyErgodic_restrictShift_iff`.
- `Subshift.biComplexity_eq_of_succ_eq`, `Subshift.finite_of_biComplexity_le`, `Subshift.bddAbove_range_biComplexity_of_le`, `not_asymptoticEquiv_biComplexity_of_sublinear_unbounded`.
- `isStrictlyErgodic_hull_const_false`, `not_isMinimalSubset_twoConstSubshift`, `not_isUniquelyErgodic_twoConstSubshift`.

**Literature-linked results**

- *theorem, exact match* — Gottschalk–Hedlund minimality characterization, Oxtoby's (1952) uniform word-frequency criterion for unique/strict ergodicity, and Morse–Hedlund (1938) eventual periodicity from p_X(n) &lt;= n. (6 declarations; Oxtoby 1952; Morse & Hedlund 1938; Furstenberg 1961; Veech 1969)

**Sources**: [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Einsiedler & Ward 2010](https://doi.org/10.1007/978-0-85729-021-2), *Ergodic Theory*; [Furstenberg 1981](https://doi.org/10.1515/9781400855162), *Recurrence in Ergodic Theory and Combinatorial Number Theory*; [Queffélec 2010](https://doi.org/10.1007/978-3-642-11212-6), *Substitution Dynamical Systems - Spectral Analysis*; [Morse & Hedlund 1938](https://doi.org/10.2307/2371264), *Symbolic Dynamics*; [Oxtoby 1952](https://doi.org/10.1090/s0002-9904-1952-09580-x), *Ergodic sets*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Furstenberg 1961](https://doi.org/10.2307/2372899), *Strict Ergodicity and Transformation of the Torus*; [Veech 1969](https://doi.org/10.1090/s0002-9947-1969-0240056-x), *Strict ergodicity in zero dimensional dynamical systems and the Kronecker-Weyl theorem 𝑚𝑜𝑑2*


### Double Periodicity of Periodic Finite Wang Tile Sets

`PaperLib.Dynamics.SymbolicDynamics.WangPeriodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WangPeriodicity.lean) · 21 public theorems · 3 definitions · 507 lines

This module proves under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) that any finite Wang tile set `T : Set (WangTile I J)` admitting a periodic valid tiling of `ℤ × ℤ` also admits a valid tiling with two linearly independent periods (equivalently, a valid tiling invariant under both `(p, 0)` and `(0, p)` for some integer `p > 0`). Consequently, for finite Wang tile sets, having no periodic tiling is equivalent to having no valid tiling with linearly independent periods. We also construct the infinite vertical-counter Wang tile set `Dynamics.infiniteVerticalCounterWangSet : Set (WangTile Unit ℤ)` showing that finiteness of `T` cannot be dropped.

**Main definitions**

- `Dynamics.infiniteVerticalCounterTile`: vertical-counter tile `⟨(), y + 1, (), y⟩` over horizontal color `Unit` and vertical color `ℤ`.
- `Dynamics.infiniteVerticalCounterWangSet`: infinite vertical-counter Wang tile set `{⟨(), y + 1, (), y⟩ | y : ℤ}`.
- `Dynamics.infiniteVerticalCounterConfig`: `(1, 0)`-periodic configuration `(x, y) ↦ ⟨(), y + 1, (), y⟩`.

**Main results**

- `Dynamics.WangSet.exists_hasIndependentPeriods_of_hasPeriodicTiling`, `Dynamics.WangSet.exists_hasIndependentPeriods_of_finite`: every finite Wang tile set with a periodic valid tiling admits a valid tiling with linearly independent periods.
- `Dynamics.WangSet.hasPeriodicTiling_iff_exists_hasIndependentPeriods`, `Dynamics.WangSet.hasPeriodicTiling_iff_exists_pos_axis_periods`: equivalence between periodic tilings, tilings with linearly independent periods, and square-torus periodic tilings for finite Wang tile sets.
- `Dynamics.WangSet.hasNoPeriodicTiling_iff_forall_not_hasIndependentPeriods`, `Dynamics.WangSet.hasNoPeriodicTiling_of_forall_not_hasIndependentPeriods`, `Dynamics.WangSet.isAperiodic_iff_forall_not_hasIndependentPeriods`: characterizations of non-periodicity and aperiodicity of finite Wang tile sets via linearly independent periods.
- `Dynamics.infinite_infiniteVerticalCounterWangSet`, `Dynamics.isWangTiling_infiniteVerticalCounterConfig`, `Dynamics.hasPeriodicTiling_infiniteVerticalCounterWangSet`, `Dynamics.not_hasIndependentPeriods_infiniteVerticalCounterWangSet`, `Dynamics.not_exists_hasIndependentPeriods_infiniteVerticalCounterWangSet`: sharpness witness showing that an infinite Wang tile set can admit a `(1, 0)`-periodic valid tiling while admitting no valid tiling with linearly independent periods.

**Literature-linked results**

- *theorem, exact match* — Equivalence between singly periodic and doubly/axis-aligned periodic tilings for finite Wang sets (Wang 1961 / Berger 1966) and sharpness via an infinite counterexample. (7 declarations; Berger 1966; Robinson 1971; Kari 1996; Jeandel & Rao 2021)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Berger 1966](https://doi.org/10.1090/memo/0066), *The undecidability of the domino problem*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*; [Kari 1996](https://doi.org/10.1016/0012-365x(95)00120-l), *A small aperiodic set of Wang tiles*; [Jeandel & Rao 2021](https://doi.org/10.19086/aic.18614), *An aperiodic set of 11 Wang tiles*


### Wang Tiles, Wang Shifts, Aperiodicity, and 2×2 Arc-Consistency Pruning

`PaperLib.Dynamics.SymbolicDynamics.WangShift.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WangShift/Defs.lean) · 113 public theorems · 34 definitions · 1,462 lines

Develops Wang tiles over vertical (east/west) and horizontal (north/south) color alphabets `V` and `H`, valid tilings `ℤ × ℤ → ι` and matching configurations `ℤ × ℤ → WangTile V H`, indexed and protoset Wang shifts (`wangShift`, `wangProtosetShift`), finite-type domino and protoset presentations, equivalences inducing topological conjugacies, `2 × 2` arc-consistency pruning, aperiodic and minimal subshifts, and concrete witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.WangTile`, `WangTile.right`, `WangTile.top`, `WangTile.left`, `WangTile.bottom`, `WangTile.equivProd`, `WangTile.tupleEquiv`: two-alphabet Wang tiles with finiteness and Hausdorff/discrete topological instances.
- `PaperLib.SymbolicDynamics.FullShift.WangTile.IsTiling`, `PaperLib.SymbolicDynamics.FullShift.IsMatchingWangConfig`: edge-matching predicates for indexed tilings and tile configurations.
- `PaperLib.SymbolicDynamics.FullShift.wangShift`, `wangProtosetShift`, `wangProtosetShiftEquivWangShift`: indexed and protoset Wang shifts and their conjugacy.
- `PaperLib.SymbolicDynamics.FullShift.WangTile.horizDominoPattern`, `vertDominoPattern`, `horizMismatchPatterns`, `vertMismatchPatterns`: domino patterns and mismatch sets.
- `PaperLib.SymbolicDynamics.FullShift.WangTile.Equiv`, `WangTile.Equiv.toSubshiftEquiv`: tile-and-color bijections and induced `SubshiftEquiv` conjugacies.
- `PaperLib.SymbolicDynamics.FullShift.Block2x2`, `WangTile.valid2x2`, `WangTile.prune2x2Step`: `2 × 2` blocks, valid `2 × 2` blocks, and arc-consistency pruning step.
- `PaperLib.SymbolicDynamics.FullShift.IsAperiodicSubshift`, `IsAperiodicProtoset`, `IsMinimalSubshift`: shift freeness, aperiodic finite protosets, and minimal subshifts.
- `PaperLib.SymbolicDynamics.FullShift.checkerTiles`, `checkerConfig`, `checkerFlipEquiv`, `incompatibleOneTile`, `deadEndTwoTiles`, `translationTiles`: positive and negative witnesses.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.wangShift_hasWindow`, `wangShift_isOfFiniteType`, `wangProtosetShift_eq_inf_ofForbidden`, `wangProtosetShift_isOfFiniteType`: finite-window and subshift-of-finite-type characterizations for indexed and protoset Wang shifts.
- `PaperLib.SymbolicDynamics.FullShift.WangTile.Equiv.coe_toSubshiftEquiv_eq_slidingBlockCode`: realization of Wang-tile equivalences as `1`-block sliding-block conjugacies.
- `PaperLib.SymbolicDynamics.FullShift.block2x2_mem_iterate_prune2x2Step`, `wangShift_eq_bot_of_iterate_prune2x2Step_eq_empty`: preservation of realizable `2 × 2` blocks under iterated pruning and emptiness certificate.
- `PaperLib.SymbolicDynamics.FullShift.IsAperiodicSubshift.mono`, `not_isAperiodicProtoset_empty`, `isMinimalSubshift_iff_nonempty_forall`, `IsMinimalSubshift.eq_of_le`: monotonicity, emptiness, and minimality characterizations.

**Literature-linked results**

- *theorem, close match* — Closedness, finite-type domino and protoset presentations, conjugacy between indexed and protoset Wang shifts, induced sliding-block conjugacies from tile/color bijections, emptiness via 2x2 arc-consistency pruning, and basic properties and witnesses for aperiodic/minimal subshifts. (17 declarations; Berger 1966; Robinson 1971; Jeandel & Rao 2021; Labbé 2019)

**Sources**: [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Pytheas Fogg, Berthé, Ferenczi et al. 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Berger 1966](https://doi.org/10.1090/memo/0066), *The undecidability of the domino problem*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*; [Jeandel & Rao 2021](https://doi.org/10.19086/aic.18614), *An aperiodic set of 11 Wang tiles*; [Labbé 2019](https://doi.org/10.1007/s10711-018-0384-8), *A self-similar aperiodic set of 19 Wang tiles*


### Multidimensional Marker Sets and Marker Desubstitution

`PaperLib.Dynamics.SymbolicDynamics.WangShift.Marker` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WangShift/Marker.lean) · 55 public theorems · 16 definitions · 890 lines

Develops the `d`-dimensional theory of marker sets and marker desubstitution for subshifts over `ℤ^d` (Labbé, 2019, 2021): merging each marker hyperplane with its adjacent non-marker layer on the right or left yields a closed, shift-invariant preimage subshift and a positive, injective, recognizable substitution rule whose shift closure recovers `X` under standard Lean axioms.

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.IsMarkerSet`: directional marker subsets of an alphabet.
- `PaperLib.SymbolicDynamics.FullShift.WordRule.preimageSubshift`, `markerWord1`, `markerWord2`: preimage subshifts under `d`-dimensional word rules and `1 × 1`/`1 × 2` marker words.
- `PaperLib.SymbolicDynamics.FullShift.MarkerRightAlphabet`, `markerRightRule`, `markerRightSubshift`, `MarkerLeftAlphabet`, `markerLeftRule`, `markerLeftSubshift`: right and left marker desubstitution alphabets, rules, and preimage subshifts.
- `PaperLib.SymbolicDynamics.FullShift.altColSubshift`, `altColConfig`, `constTrueSubshift`: alternating-column and constant-true witnesses.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.IsMarkerSet.layer_iff`, `PaperLib.SymbolicDynamics.FullShift.IsMarkerSet.not_mem_add_single`, `PaperLib.SymbolicDynamics.FullShift.IsMarkerSet.ssubset_univ`: layer invariance, non-adjacency, and properness of marker sets.
- `PaperLib.SymbolicDynamics.FullShift.exists_markerDesubstitution_right`, `PaperLib.SymbolicDynamics.FullShift.exists_markerDesubstitution_left`: right and left multidimensional marker desubstitution theorems.
- `PaperLib.SymbolicDynamics.FullShift.isMarkerSet_altColSubshift`, `PaperLib.SymbolicDynamics.FullShift.not_isMarkerSet_constTrueSubshift`: positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Labbé marker desubstitution theorem proving that any Z^d subshift admitting a coordinate marker subset is the shift closure of a recognizable right or left 1x2 domino substitution rule. (6 declarations; Labbé 2019)

**Sources**: [Pytheas Fogg, Berthé, Ferenczi et al. 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Labbé 2019](https://doi.org/10.1007/s00454-019-00153-3), *Substitutive Structure of Jeandel–Rao Aperiodic Tilings*


### Multidimensional and 2-Dimensional Words, Morphisms, Recognizability, and Aperiodicity

`PaperLib.Dynamics.SymbolicDynamics.WangShift.Morphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WangShift/Morphism.lean) · 112 public theorems · 48 definitions · 1,478 lines

This module develops `d`-dimensional and `2`-dimensional rectangular words (`WordND`, `Word2D`), axis concatenation and subwords, factorial languages, morphisms, letter-rule compatibility and configuration expansion (`IsRuleCompatible`, `axisPartition`, `WordRule.applyConfig`), `2`-dimensional word expansion and iteration (`WordRule.applyWord2D`, `WordRule.iterWord2D`), shift closures, expansiveness, self-similarity, recognizability, aperiodicity from recognizability and two-step expansion (`stronglyAperiodic_of_recognizable_of_two_step_ge_two`), coordinate transfer between `ℤ × ℤ` and `Fin 2 → ℤ` subshifts, and concrete positive, negative, and non-vacuity witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.WordND`, `Word2D`, `Word2D.width`, `Word2D.height`, `Word2D.mk2D`, `Word2D.entry2D`, `Word2D.singleton`, `Word2D.ofListCols`: rectangular words and constructors.
- `PaperLib.SymbolicDynamics.FullShift.WordND.concat`, `Word2D.hConcat`, `Word2D.vConcat`, `WordND.IsSubword`, `IsFactorialND`, `IsFactorial2D`, `IsMorphismOn`: concatenation, subwords, factorial languages, and morphisms.
- `PaperLib.SymbolicDynamics.FullShift.WordRule`, `WordRule2D`, `IsPosRule`, `IsRuleCompatible`, `axisPartition`, `WordRule.applyConfig`, `IsWordCompatible2D`, `WordRule.applyWord2D`, `WordRule.iterWord2D`: substitution rules, axis partitions, configuration and word expansion.
- `PaperLib.SymbolicDynamics.FullShift.WordRule.shiftClosure`, `IsExpansive2D`, `IsSelfSimilar`, `IsCenteredPreimage`, `IsRecognizableOn`, `WordRule.twoStepSide`: dynamical shift closures, expansiveness, self-similarity, and recognizability.
- `PaperLib.SymbolicDynamics.FullShift.z2EquivFin2`, `configZ2EquivFin2`, `subshiftZ2ToFin2`, `subshiftFin2ToZ2`, `IsRuleCompatible2D`, `WordRule.applyConfig2D`: coordinate transfer between `ℤ × ℤ` and `Fin 2 → ℤ`.
- `PaperLib.SymbolicDynamics.FullShift.constIdRule`, `constZeroRule2x2`, `pd2DRule`, `pd2DSubshift`: positive, negative, and non-vacuity witnesses.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.axisPartition_cell_unique`, `PaperLib.SymbolicDynamics.FullShift.WordRule.shift_applyConfig`: unique cell decomposition and shift equivariance for compatible positive rules.
- `PaperLib.SymbolicDynamics.FullShift.stronglyAperiodic_of_recognizable_of_two_step_ge_two`: strong `ℤ²`-aperiodicity from self-similarity, recognizability, and two-step expansion `≥ 2`.
- `PaperLib.SymbolicDynamics.FullShift.pd2DSubshift_isSelfSimilar`, `PaperLib.SymbolicDynamics.FullShift.pd2DSubshift_isRecognizableOn`, `PaperLib.SymbolicDynamics.FullShift.pd2DSubshift_stronglyAperiodic`: verification on the `2D` period-doubling subshift.

**Literature-linked results**

- *theorem, close match* — Unique axis-partition cell decomposition for compatible positive rules, deduction of strong Z^2 aperiodicity from self-similarity, recognizability, and two-step expansion >= 2, and verification on the 2D period-doubling subshift. (7 declarations; Mozes 1989)
- *theorem, close match* — Variable-shape rectangular 2D morphism composition and recognizability framework for self-similar Wang shifts. (3 declarations; Labbé 2019)

**Sources**: [Pytheas Fogg, Berthé, Ferenczi et al. 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Mozes 1989](https://doi.org/10.1007/bf02793412), *Tilings, substitution systems and dynamical systems generated by them*; [Labbé 2019](https://doi.org/10.1007/s10711-018-0384-8), *A self-similar aperiodic set of 19 Wang tiles*


### 2D Domino Quotient Structures, Rule Composition, Substitutive Subshifts, and Minimality

`PaperLib.Dynamics.SymbolicDynamics.WangShift.Substitutive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WangShift/Substitutive.lean) · 72 public theorems · 21 definitions · 1,488 lines

Develops horizontal/vertical domino equivalence relations and quotient structure morphisms (`horizStruct`, `vertStruct`), `2`-dimensional word-rule composition (`WordRule.comp2D`) with compatibility, axis-partition, configuration-expansion, shift-closure, and recognizability transfer, equivalence-induced `1 × 1` rules (`WordRule.ofEquiv2D`) and Wang-tile transfer, substitutive languages and subshifts (`WordRule.substitutiveSubshift`), primitivity (`IsPrimitive2D`), orbit-density/window characterizations and coordinate transfer of minimality (`isMinimalSubshift_iff_dense_orbit`, `isMinimalSubshift_iff_forall_finset`), `eq_substitutiveSubshift_and_isMinimal`, and positive/negative witnesses (`thueMorse2DRule`, `constZeroRule2x2`).

**Main definitions**

- `PaperLib.SymbolicDynamics.FullShift.vertDomino`, `horizDomino`, `colAdj`, `rowAdj`, `colEquiv`, `rowEquiv`, `colSetoid`, `rowSetoid`, `piCol`, `piRow`, `horizStruct`, `vertStruct`: domino adjacency relations, generated equivalence relations, and quotient structure morphisms.
- `PaperLib.SymbolicDynamics.FullShift.WordRule.comp2D`, `PaperLib.SymbolicDynamics.FullShift.WordRule.ofEquiv2D`, `PaperLib.SymbolicDynamics.FullShift.WordRule.iterRule2D`: `2`-dimensional rule composition, equivalence-induced `1 × 1` relabeling rules, and iterated endomorphism rules.
- `PaperLib.SymbolicDynamics.FullShift.extractWord2D`, `PaperLib.SymbolicDynamics.FullShift.WordRule.substitutiveLanguage`, `PaperLib.SymbolicDynamics.FullShift.WordRule.substitutiveSubshift`, `PaperLib.SymbolicDynamics.FullShift.IsPrimitive2D`: extracted rectangular words, substitutive languages/subshifts, and primitivity.
- `PaperLib.SymbolicDynamics.FullShift.thueMorse2DRule`: `2 × 2` Thue–Morse witness rule.

**Main results**

- `PaperLib.SymbolicDynamics.FullShift.colEquiv_bot_row`, `rowEquiv_left_col`, `width_applyWord2D_eq_length_horizStruct`, `height_applyWord2D_eq_length_vertStruct`: domino quotient morphism compatibility and dimension identities.
- `PaperLib.SymbolicDynamics.FullShift.WordRule.applyConfig_comp2D`, `PaperLib.SymbolicDynamics.FullShift.WordRule.shiftClosure_comp2D`, `PaperLib.SymbolicDynamics.FullShift.IsRecognizableOn.comp2D`: expansion, shift-closure, and recognizability composition theorems.
- `PaperLib.SymbolicDynamics.FullShift.WangTile.Equiv.shiftClosure_fin2`, `PaperLib.SymbolicDynamics.FullShift.WangTile.Equiv.isRecognizableOn_fin2`: Wang-tile transfer via `1 × 1` rules.
- `PaperLib.SymbolicDynamics.FullShift.isMinimalSubshift_iff_dense_orbit`, `PaperLib.SymbolicDynamics.FullShift.isMinimalSubshift_iff_forall_finset`, `PaperLib.SymbolicDynamics.FullShift.isMinimalSubshift_subshiftZ2ToFin2_iff`: minimality characterizations and `ℤ × ℤ` / `Fin 2 → ℤ` transfer.
- `PaperLib.SymbolicDynamics.FullShift.eq_substitutiveSubshift_and_isMinimal`, `PaperLib.SymbolicDynamics.FullShift.isMinimalSubshift_thueMorse2DRule`, `PaperLib.SymbolicDynamics.FullShift.not_isPrimitive2D_constZeroRule2x2`: substitutive subshift characterization, minimality under primitivity, and positive/negative witnesses.

**Literature-linked results**

- *theorem, close match* — Associative shift-closure and recognizability composition for 2D substitution rules, Gottschalk finite-window recurrence characterization of minimality, minimality of primitive 2D substitutive subshifts, and verification for the 2D Thue–Morse substitution. (7 declarations; Mozes 1989)

**Sources**: [Pytheas Fogg, Berthé, Ferenczi et al. 2002](https://doi.org/10.1007/b13861), *Substitutions in Dynamics, Arithmetics and Combinatorics*; [Labbé 2019](https://doi.org/10.1007/s00454-019-00153-3), *Substitutive Structure of Jeandel–Rao Aperiodic Tilings*; [Mozes 1989](https://doi.org/10.1007/bf02793412), *Tilings, substitution systems and dynamical systems generated by them*


### Wang Tiles, Wang Shifts, and Aperiodicity

`PaperLib.Dynamics.SymbolicDynamics.WangTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WangTiling.lean) · 84 public theorems · 21 definitions · 783 lines

This module develops the foundational symbolic-dynamical theory of Wang tiles and Wang tilings on $\mathbb{Z}^2 = \mathbb{Z} \times \mathbb{Z}$, built directly on `SymbolicDynamics.FullShift.Subshift` and `SymbolicDynamics.FullShift.Subshift.IsOfFiniteType`.

**Main declarations**

- `Dynamics.WangTile`, `Dynamics.WangTile.prodEquiv`, `Dynamics.WangTile.map`: Wang tiles over `I` and `J`, discrete topology, quadruple equivalence, finiteness instances, and color relabeling.
- `Dynamics.IsWangConfig`, `Dynamics.IsWangTiling`, `Dynamics.wangSubshift`, `Dynamics.wangTileSubshift`, `Dynamics.wangTileSubshiftHomeomorph`: admissible configurations, valid `T`-tilings, ambient and tile-alphabet Wang subshifts, and shift-equivariant conjugacy.
- `Dynamics.hasWindow_wangTileSubshift`, `Dynamics.isOfFiniteType_wangTileSubshift`, `Dynamics.hasWindow_wangSubshift`, `Dynamics.isOfFiniteType_wangSubshift`: nearest-neighbor window presentations and finite-type structure of Wang subshifts.
- `Dynamics.IsPeriodicConfig`, `Dynamics.shift_nsmul_eq`, `Dynamics.shift_neg_eq`, `Dynamics.shift_zsmul_eq`, `Dynamics.HasIndependentPeriods`, `Dynamics.hasIndependentPeriods_iff_exists_pos_axis_periods`: periodic configurations, integer period multiples, and square-grid characterization of linearly independent periods on `ℤ × ℤ`.
- `SymbolicDynamics.FullShift.Subshift.IsAperiodic`, `Dynamics.WangSet.HasPeriodicTiling`, `Dynamics.WangSet.HasNoPeriodicTiling`, `Dynamics.WangSet.IsAperiodic`, `Dynamics.wangSet_isAperiodic_iff_wangSubshift`, `Dynamics.wangSet_isAperiodic_iff_wangTileSubshift`: aperiodic subshifts, equivariant transfer, and equivalence of Wang-set aperiodicity with both Wang subshifts.
- `Dynamics.unitWangSet`, `Dynamics.mismatchedWangSet`, `Dynamics.checkerboardWangSet`: positive monochromatic, mismatched empty-shift, and non-constant periodic checkerboard witnesses.

**Literature-linked results**

- *theorem, close match* — Finite-type presentation of Wang tile subshifts, equivalence of tileset and subshift aperiodicity, and explicit periodic/unsolvable/checkerboard witnesses. (7 declarations; Berger 1966; Robinson 1971; Kari 1996)

**Sources**: [Baake & Grimm 2013](https://doi.org/10.1017/cbo9781139025256), *Aperiodic Order*; [Ceccherini-Silberstein & Coornaert 2010](https://doi.org/10.1007/978-3-642-14034-1), *Cellular Automata and Groups*; [Lind & Marcus 1995](https://doi.org/10.1017/9781108899727), *An Introduction to Symbolic Dynamics and Coding*; [Berger 1966](https://doi.org/10.1090/memo/0066), *The undecidability of the domino problem*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*; [Kari 1996](https://doi.org/10.1016/0012-365x(95)00120-l), *A small aperiodic set of Wang tiles*; [Culik 1996](https://doi.org/10.1016/s0012-365x(96)00118-5), *An aperiodic set of 13 Wang tiles*


### Weighted Subshift Pressure and the Bowen--Barreira Hausdorff Dimension Formula

`PaperLib.Dynamics.SymbolicDynamics.WeightedDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WeightedDimension.lean) · 58 public theorems · 4 definitions · 1,466 lines

Flags: 2 formalization caveats

This module develops weighted prefix partition sums, subadditive weighted subshift pressure, and the Bowen--Barreira Hausdorff dimension formula under standard Lean axioms for one-sided subshifts `X ⊆ ℕ → A` over a finite alphabet `A` equipped with inhomogeneous contraction weights `r : A → ℝ`, together with bi-Lipschitz coding transfer into arbitrary metric spaces, the full-shift Moran--Hutchinson equation, and concrete positive and zero dimension witnesses on `ℕ → Bool`.

**Main declarations**

- `SymbolicDynamics.FullShift.weightedPrefixSum`: weighted prefix partition sum `Z_X(r, s, n) = ∑_{w ∈ P_n(X)} (wordWeight r w)^s` and submultiplicativity.
- `SymbolicDynamics.FullShift.weightedSubshiftPressure`: weighted subshift pressure `P_X(r, s) = inf_{n ≥ 1} (log Z_X(r, s, n) / n)` (and `0` on `∅`), Fekete limit, cover-entropy specialization, Lipschitz regularity, strict antitonicity, and coercivity.
- `SymbolicDynamics.FullShift.weightedSubshiftDim`: Bowen--Barreira root `s_X(r) = inf {s ≥ 0 | P_X(r, s) ≤ 0}`, unique pressure zero, and zero-entropy characterization.
- `SymbolicDynamics.FullShift.dimH_weightedSym_eq_weightedSubshiftDim`, `SymbolicDynamics.FullShift.Subshift.dimH_weightedSym_eq`, and `SymbolicDynamics.FullShift.dimH_image_eq_weightedSubshiftDim_of_biLipschitz`: exact Hausdorff dimension formula in `PiNat.weightedSymMetricSpace r hr0 hr1`, bi-Lipschitz transfer, full-shift Moran--Hutchinson formulas, and binary witnesses.

**Literature-linked results**

- *theorem, exact match* — Bowen's equation dim_H(X) = s* with P_X(s*) = 0, Moran's equation ∑ r_a^s = 1 on the full shift, and bi-Lipschitz transfer to self-similar sets. (8 declarations; Bowen 1979; Barreira 1996; Moran 1946; Feng & Huang 2012)

**Sources**: [Pesin 1997](https://doi.org/10.7208/chicago/9780226662237.001.0001), *Dimension Theory in Dynamical Systems*; [Barreira 2011](https://doi.org/10.1007/978-3-0348-0206-2), *Thermodynamic Formalism and Applications to Dimension Theory*; [Falconer 2003](https://doi.org/10.1002/0470013850), *Fractal Geometry*; [Bowen 1979](https://doi.org/10.1007/bf02684767), *Hausdorff dimension of quasi-circles*; [Barreira 1996](https://doi.org/10.1017/s0143385700010117), *A non-additive thermodynamic formalism and applications to dimension theory of hyperbolic dynamical systems*; [Moran 1946](https://doi.org/10.1017/s0305004100022684), *Additive functions of intervals and Hausdorff measure*; [Feng & Huang 2012](https://doi.org/10.1016/j.jfa.2012.07.010), *Variational principles for topological entropies of subsets*


### Empirical Word Frequencies, Right Feeble Specification, and Specification-Cycle Approximation

`PaperLib.Dynamics.SymbolicDynamics.WordFrequency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/WordFrequency.lean) · 70 public theorems · 9 definitions · 1,372 lines

Flags: 1 formalization caveat

This module develops normalized Hamming distances on finite words, word cylinders on one-sided subshifts, the right feeble specification property, empirical word-occurrence counts and quasi-regular / measure-generic sets with their $\boldsymbol{\Pi}^0_3$ Borel upper bounds, uniqueness of Borel probability measures on non-empty admissible cylinders, and the shift-invariant specification-cycle frequency approximation lemma.

**Main declarations**

- `SymbolicDynamics.FullShift.hammingCount`, `SymbolicDynamics.FullShift.normHammingDist`: coordinate mismatch count and normalized Hamming distance on `List A`, together with symmetry and single-letter modification bounds.
- `SymbolicDynamics.FullShift.Subshift.subshiftCylinder`, `SymbolicDynamics.FullShift.Subshift.HasRightFeebleSpecificationOn`, `SymbolicDynamics.FullShift.Subshift.HasRightFeebleSpecification`, and `SymbolicDynamics.FullShift.exists_two_point_subshift_vacuous_without_nonempty`: subshift word cylinders `[w]_X`, the right feeble specification property on `Subshift A ℕ`, and the two-point constant subshift witness showing sharpness of `G.Nonempty`.
- `SymbolicDynamics.FullShift.wordOccCountSeq`, `SymbolicDynamics.FullShift.wordOccCountList`, `SymbolicDynamics.FullShift.Subshift.quasiRegularSet`, and `SymbolicDynamics.FullShift.Subshift.genericPoints`: empirical word-occurrence counts along infinite sequences and finite words, additivity/concatenation/Hamming perturbation bounds, and $\boldsymbol{\Pi}^0_3$ membership of `X.quasiRegularSet` and `X.genericPoints ν`.
- `SymbolicDynamics.FullShift.Subshift.exists_nonempty_list_measure_subshiftCylinder_ne` and `SymbolicDynamics.FullShift.Subshift.exists_spec_cycle_of_measurePreserving`: separation of distinct Borel probability measures on non-empty admissible cylinders and uniform-length specification-cycle approximation of shift-invariant cylinder measures.

**Literature-linked results**

- *theorem, close match* — Hamming stability of word counts, Borel Pi^0_3 membership of quasi-regular and generic-point sets, and specification-cycle construction. (7 declarations; Airey, Jackson, Kwietniak & Mance 2020; Ki & Linton 1994; Gelfert & Kwietniak 2018; Kechris 1995)

**Sources**: [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Denker, Grillenberger & Sigmund 1976](https://doi.org/10.1007/bfb0082364), *Ergodic Theory on Compact Spaces*; [Walters 1982](https://doi.org/10.1007/978-1-4612-5775-2), *An Introduction to Ergodic Theory*; [Airey, Jackson, Kwietniak & Mance 2020](https://doi.org/10.1090/tran/8001), *Borel complexity of sets of normal numbers via generic points in subshifts with specification*; [Sigmund 1974](https://doi.org/10.1090/s0002-9947-1974-0352411-x), *On dynamical systems with the specification property*; [Bowen 1971](https://doi.org/10.1090/s0002-9947-1971-0282372-0), *Periodic points and measures for Axiom A diffeomorphisms*; [Fan, Liao & Peyrière 2008](https://doi.org/10.3934/dcds.2008.21.1103), *Generic points in systems of specification and Banach valued Birkhoff ergodic average*; [Ki & Linton 1994](https://doi.org/10.4064/fm-144-2-163-179), *Normal numbers and subsets of N with given densities*; [Gelfert & Kwietniak 2018](https://doi.org/10.1017/etds.2016.97), *On density of ergodic measures and generic points*


### Multidimensional Symbolic Entropy on `ℤ^d`

`PaperLib.Dynamics.SymbolicDynamics.ZdEntropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/SymbolicDynamics/ZdEntropy.lean) · 63 public theorems · 11 definitions · 1,428 lines

Flags: 2 formalization caveats

This module develops the box-based topological entropy and measure-theoretic entropy for `ℤ^d`-subshifts `SymbolicDynamics.FullShift.Subshift A (Fin d → ℤ)` over a finite discrete alphabet `A`.

**Main declarations**

- `SymbolicDynamics.FullShift.ergBox`, `SymbolicDynamics.FullShift.statBox` — the boxes `[0, n - 1]^d ∩ ℤ^d` and `[-n, n]^d ∩ ℤ^d`.
- `SymbolicDynamics.FullShift.zdBoxPatterns`, `SymbolicDynamics.FullShift.zdLanguageCard`, `SymbolicDynamics.FullShift.zdTopEntropy` — finite box languages and topological entropy `h_top(X₀)`.
- `SymbolicDynamics.FullShift.tendsto_boxSubadditive_div` — multidimensional box Fekete limit theorem for translation-invariant subadditive set functions on `Finset (Fin d → ℤ)`.
- `SymbolicDynamics.FullShift.zdTopEntropy_lt_log_card_of_ne_top` — every proper nonempty `ℤ^d`-subshift has topological entropy strictly less than `log |A|`.
- `SymbolicDynamics.FullShift.boxCylinder`, `SymbolicDynamics.FullShift.boxPartition`, `SymbolicDynamics.FullShift.IsZdShiftInvariant`, `SymbolicDynamics.FullShift.zdMeasureEntropy` — cylinder partitions, `ℤ^d`-shift invariance, and measure-theoretic entropy `h(μ)`.
- `SymbolicDynamics.FullShift.zdMeasureEntropy_convex_comb` — affinity of `zdMeasureEntropy`.
- `SymbolicDynamics.FullShift.zdUniformMeasure`, `SymbolicDynamics.FullShift.eq_zdUniformMeasure_of_zdMeasureEntropy_eq_log_card` — uniform Bernoulli product measure and uniqueness of the measure of maximal entropy on the full shift.

**Literature-linked results**

- *theorem, exact match* — Box-limit existence for Z^d topological and measure entropy, variational inequality h_μ &lt;= h_top, strict entropy drop for proper subshifts, and uniqueness of the uniform maximal-entropy measure. (7 declarations; Ornstein & Weiss 1987; Lindenstrauss & Weiss 2000; Ruelle 2004; Kerr & Li 2016)

**Sources**: [Ruelle 2004](https://doi.org/10.1017/cbo9780511617546), *Thermodynamic Formalism*; [Kerr & Li 2016](https://doi.org/10.1007/978-3-319-49847-8), *Ergodic Theory*; [Downarowicz 2011](https://doi.org/10.1017/cbo9780511976155), *Entropy in Dynamical Systems*; [Ollagnier 1985](https://doi.org/10.1007/bfb0101575), *Ergodic Theory and Statistical Mechanics*; [Ornstein & Weiss 1987](https://doi.org/10.1007/bf02790325), *Entropy and isomorphism theorems for actions of amenable groups*; [Lindenstrauss & Weiss 2000](https://doi.org/10.1007/bf02810577), *Mean topological dimension*


