# Set Valued Martingale

Area `PaperLib.Probability.SetValuedMartingale` of DeepMind's PaperLib: 7 modules, 137 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 56 | Set-Valued Random Variables, $L^p$ Selections, and Decomposability |
| `BochnerReflexive` | 21 | Bochner–Phillips `L²` Reflexivity and Assani–Klei Weak Compactness |
| `CondExp` | 25 | Aumann Expectation, Set-Valued Conditional Expectation, and Set-Valued Martingales |
| `Decomposable` | 5 | Hiai–Umegaki Decomposability–Selection Theorem and Castaing $L^p$ Representations |
| `MartingaleSelection` | 5 | Tychonoff Martingale Selection and Martingale Selector Density |
| `Representation` | 4 | Stochastic Integral Representation Theorems for Set-Valued Martingales and Submartingales |
| `StochasticIntegral` | 21 | Generalized Set-Valued Stochastic Integrals and Submartingale Representation |

### Set-Valued Random Variables, $L^p$ Selections, and Decomposability

`PaperLib.Probability.SetValuedMartingale.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/Basic.lean) · 56 public theorems · 14 definitions · 862 lines

Flags: 1 formalization caveat

This module develops the foundational set-valued measurability and $L^p$-selection infrastructure for Banach-valued correspondences: the standard hierarchy of nonempty closed, closed convex, bounded closed convex, and compact convex subsets together with the set norm $\|C\| = \sup\{\|x\| : x \in C\}$; closed-hit measurability vs. Effros measurability of random closed sets; $L^p$-selection sets $S_F^p(\mathcal{A})$ and $L^p$-integrable boundedness; measurable indicator pasting `MeasureTheory.piecewiseLp`, $\mathcal{A}$-decomposability, and decomposable hulls and closures; and `[Nontrivial]` positive and negative decomposability witnesses on $[0, 1]$ with Lebesgue measure separating closed convex subspaces from decomposable selection sets.

**Main declarations**

- `SetValuedMap.IsClosedNonempty`, `SetValuedMap.IsClosedConvexNonempty`, `SetValuedMap.IsBoundedClosedConvexNonempty`, `SetValuedMap.IsCompactConvexNonempty`, `SetValuedMap.setNorm`: standard hierarchy of nonempty closed, closed convex, bounded closed convex, and compact convex subsets of a normed space together with the set norm $\|C\| = \sup\{\|x\| : x \in C\}$.
- `MeasureTheory.IsClosedHitMeasurable`, `MeasureTheory.IsRandomSet`, `MeasureTheory.IsClosedHitRandomSet`, `MeasureTheory.IsClosedHitMeasurable.isEffrosMeasurable`, `MeasureTheory.IsEffrosMeasurable.isClosedHitMeasurable_of_isCompact`, `MeasureTheory.isClosedHitMeasurable_iff_isEffrosMeasurable`, `MeasureTheory.isClosedHitRandomSet_iff_isRandomSet`: Effros random closed sets, closed-hit measurability, unconditional implication from closed-hit to Effros measurability on pseudometric spaces, converse for compact-valued correspondences, and full equivalence over complete $s$-finite measure spaces.
- `MeasureTheory.lpSelections`, `MeasureTheory.IsIntegrablyBounded`, `MeasureTheory.isClosed_lpSelections`, `MeasureTheory.convex_lpSelections`, `MeasureTheory.IsIntegrablyBounded.lpSelections_nonempty`: $L^p$-selection sets $S_F^p(\mathcal{A})$, integrable boundedness, closedness, convexity, and Kuratowski–Ryll-Nardzewski nonemptiness.
- `MeasureTheory.piecewiseLp`, `MeasureTheory.IsDecomposable`, `MeasureTheory.decomposableHull`, `MeasureTheory.decomposableClosure`, `MeasureTheory.isDecomposable_decomposableHull`, `MeasureTheory.isDecomposable_closure`, `MeasureTheory.isDecomposable_decomposableClosure`, `MeasureTheory.isDecomposable_lpSelections`: measurable indicator pasting in $L^p$, $\mathcal{A}$-decomposability, and decomposable hulls and closures.
- `MeasureTheory.isDecomposable_lpSelections_unitInterval`, `MeasureTheory.not_isDecomposable_aeConst_unitInterval`: `[Nontrivial]` positive and negative decomposability witnesses on $[0, 1]$ with Lebesgue measure.

**Sources**: [Hiai & Umegaki 1977](https://doi.org/10.1016/0047-259x(77)90037-9), *Integrals, conditional expectations, and martingales of multivalued functions*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Aumann 1965](https://doi.org/10.1016/0022-247x(65)90049-1), *Integrals of set-valued functions*


### Bochner–Phillips `L²` Reflexivity and Assani–Klei Weak Compactness

`PaperLib.Probability.SetValuedMartingale.BochnerReflexive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/BochnerReflexive.lean) · 21 public theorems · 3 definitions · 1,486 lines

This module establishes two pillars of infinite-dimensional set-valued martingale theory under standard Lean axioms:

1. **Bochner–Phillips `L²` duality and reflexivity**:
- Pointwise evaluation pairing `MeasureTheory.Lp.toDualBochnerL2 : Lp (StrongDual ℝ F) 2 μ →ₗᵢ[ℝ] StrongDual ℝ (Lp F 2 μ)` is a linear isometry for arbitrary `(α, μ)` and real normed spaces `F`.
- When `μ` is `σ`-finite and `F` is a separable real normed space whose continuous dual `StrongDual ℝ F` is also separable, `MeasureTheory.Lp.toDualBochnerL2_surjective` yields `MeasureTheory.Lp.dualBochnerL2Equiv`.
- When `E` is a separable reflexive real Banach space and `μ` is `σ`-finite, `StrongDual ℝ E` is separable via `NormedSpace.separableSpace_of_separableSpace_strongDual`, and iterating `dualBochnerL2Equiv` proves reflexivity of `Lp E 2 μ` (`MeasureTheory.Lp.surjective_inclusionInDoubleDual_two_of_separable_reflexive`).
2. **Weak compactness and Assani–Klei conditional-expectation closedness in `Lp E 1 P`**:
- Weak compactness of closed, convex, bounded sets in reflexive real normed spaces and norm-closedness of convex weakly compact images under continuous linear maps.
- **Assani–Klei theorem**: on a finite measure space `(Ω, P)` with values in a separable reflexive real Banach space `E`, for any integrable `ρ : Ω → ℝ`, a.e. closed, convex, `ρ`-bounded `F : Ω → Set E`, and `𝒜, ℬ ≤ mΩ`, the `𝒜`-measurable selection set is weakly compact in `Lp E 1 P`, and its `condExpL1CLM E hℬ P` image is weakly compact and norm-closed.

**Main declarations**

- `MeasureTheory.Lp.toDualBochnerL2`, `MeasureTheory.Lp.toDualBochnerL2_def`, `MeasureTheory.Lp.toDualBochnerL2_apply`, `MeasureTheory.Lp.toDualBochnerL2_surjective`.
- `MeasureTheory.Lp.dualBochnerL2Equiv`, `MeasureTheory.Lp.dualBochnerL2Equiv_def`, `MeasureTheory.Lp.dualBochnerL2Equiv_apply`, `MeasureTheory.Lp.coe_dualBochnerL2Equiv`, `MeasureTheory.Lp.dualBochnerL2Equiv_symm_toDualBochnerL2`, `MeasureTheory.Lp.toDualBochnerL2_dualBochnerL2Equiv_symm`, `MeasureTheory.Lp.integral_dualBochnerL2Equiv_symm_apply`.
- `MeasureTheory.Lp.surjective_inclusionInDoubleDual_two_of_separable_reflexive`.
- `NormedSpace.isCompact_toWeakSpace_of_surjective_inclusionInDoubleDual`, `ContinuousLinearMap.continuous_weakSpace`, `ContinuousLinearMap.isCompact_toWeakSpace_image`, `ContinuousLinearMap.isClosed_image_of_isCompact_toWeakSpace`.
- `MeasureTheory.Lp.isCompact_toWeakSpace_ae_mem`, `MeasureTheory.Lp.isCompact_toWeakSpace_aestronglyMeasurable_ae_mem`, `MeasureTheory.Lp.isCompact_toWeakSpace_condExpL1CLM_image`, `MeasureTheory.Lp.isClosed_condExpL1CLM_image`.
- `MeasureTheory.Lp.surjective_inclusionInDoubleDual_Lp_two_pi_fin_two_Icc`, `MeasureTheory.Lp.nontrivial_and_not_uniformConvexSpace_pi_fin_two_witness`, `MeasureTheory.Lp.not_surjective_inclusionInDoubleDual_Lp_two_lp_one_dirac`.

**Sources**: [Diestel & Uhl 1977](https://doi.org/10.1090/surv/015), *Vector Measures*; [Assani & Klei 1982](https://zbmath.org/0489.46028), *Parties decomposables compactes de L1(E)*; [Ghoussoub & Saab 1984](https://doi.org/10.2140/pjm.1984.110.65), *Weak compactness in spaces of Bochner integrable functions and the Radon-Nikodým property*


### Aumann Expectation, Set-Valued Conditional Expectation, and Set-Valued Martingales

`PaperLib.Probability.SetValuedMartingale.CondExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/CondExp.lean) · 25 public theorems · 7 definitions · 999 lines

Flags: 2 formalization caveats

This module develops Aumann's set-valued integral and expectation, Hiai and Umegaki's set-valued conditional expectation $\mathbb{E}[F \mid \mathcal{A}]$ via decomposable closure in $L^1(\Omega, P; E)$, closure-free $L^1$ and $L^p$ selection formulas in reflexive Banach spaces via the Assani–Klei theorem, Molchanov's singleton degeneracy theorem for Aumann expectations and singleton-origin set-valued martingales, Tychonoff backward-limit existence of global martingale selections for reflexive integrably bounded set-valued submartingales, and Castaing-type decomposable-closure density of martingale selectors (both for set-valued submartingales across $0 \le r \le t$ and Kisielewicz's density theorem for square-integrably bounded set-valued martingales).

**Main declarations**

- `MeasureTheory.lpAumannIntegral`, `MeasureTheory.setExpectation`: $L^1$-selection Aumann integral $\int_\Omega F\,dP = \{\int_\Omega f\,dP \mid f \in S_F^1(m_\Omega)\}$ and set-valued expectation $\mathbb{E}[F] = \overline{\int_\Omega F\,dP}$.
- `MeasureTheory.condExpSelectionImage`, `MeasureTheory.exists_setCondExp`, `MeasureTheory.setCondExp`, `MeasureTheory.isRandomSet_setCondExp`, `MeasureTheory.lpSelections_one_setCondExp`, `MeasureTheory.setCondExp_unique_ae`: set-valued conditional expectation $\mathbb{E}[F \mid \mathcal{A}]$ characterized uniquely up to $P$-null sets by $S_{\mathbb{E}[F \mid \mathcal{A}]}^1(\mathcal{A}) = \overline{\{\mathbb{E}[f \mid \mathcal{A}] \mid f \in S_F^1(m_\Omega)\}}$, together with `MeasureTheory.isClosedConvexNonempty_setCondExp` when $F$ has convex fibers.
- `MeasureTheory.lpSelections_one_setCondExp_eq_image`, `MeasureTheory.lpSelections_setCondExp_eq_condExp_image`: closure-free $L^1$ and $L^p$ selection characterizations of $\mathbb{E}[F \mid \mathcal{A}]$ in reflexive separable Banach spaces.
- `MeasureTheory.IsSetValuedMartingale`, `MeasureTheory.IsSetValuedSubmartingale`, `MeasureTheory.IsSetValuedSupermartingale`: adapted set-valued martingales, submartingales, and supermartingales with respect to a filtration $\mathcal{F}_\bullet$.
- `MeasureTheory.setExpectation_eq_singleton_iff`, `MeasureTheory.IsSetValuedMartingale.exists_martingale_eq_singleton_of_bot_eq_singleton`: Molchanov's singleton expectation criterion and collapse of singleton-origin set-valued martingales to single-valued martingales.

**Sources**: [Aumann 1965](https://doi.org/10.1016/0022-247x(65)90049-1), *Integrals of set-valued functions*; [Hiai & Umegaki 1977](https://doi.org/10.1016/0047-259x(77)90037-9), *Integrals, conditional expectations, and martingales of multivalued functions*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*; [Kisielewicz 2013](https://doi.org/10.1007/978-1-4614-6756-4), *Stochastic Differential Inclusions and Applications*


### Hiai–Umegaki Decomposability–Selection Theorem and Castaing $L^p$ Representations

`PaperLib.Probability.SetValuedMartingale.Decomposable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/Decomposable.lean) · 5 public theorems · 2 definitions · 874 lines

This module proves Hiai and Umegaki's decomposability characterization of nonempty norm-closed subsets of $L^p(\Omega, \mathcal{A}, P; E)$ ($1 \le p < \infty$), Castaing's $L^p$ representation theorem (giving everywhere $\mathcal{A}$-strongly measurable $L^p$-selections dense in each fiber and generating $S_F^p(\mathcal{A})$ by $\mathcal{A}$-decomposable closure), the convex-valued refinement producing $F(\omega) \in \mathcal{K}_{\mathrm{c}}(E)$ for convex decomposable closed sets, and almost-everywhere uniqueness of random closed sets determined by their $L^p$-selections.

**Main declarations**

- `MeasureTheory.exists_isRandomSet_lpSelections_self_eq_iff`: Hiai–Umegaki theorem over the ambient $\sigma$-algebra $m_\Omega$.
- `MeasureTheory.exists_isRandomSet_lpSelections_eq_iff`: Hiai–Umegaki theorem over an arbitrary sub-$\sigma$-algebra $\mathcal{A} \le m_\Omega$.
- `MeasureTheory.exists_lp_castaing_seq`: Castaing's $L^p$ representation theorem for random closed sets with nonempty $S_F^p(\mathcal{A})$.
- `MeasureTheory.exists_isRandomSet_convex_lpSelections_eq`: convex-valued Hiai–Umegaki selection theorem producing $F(\omega) \in \mathcal{K}_{\mathrm{c}}(E)$ everywhere.
- `MeasureTheory.lpSelections_eq_iff_ae_eq`: almost-everywhere uniqueness of random closed sets with equal nonempty $L^p$-selection sets.

**Sources**: [Hiai & Umegaki 1977](https://doi.org/10.1016/0047-259x(77)90037-9), *Integrals, conditional expectations, and martingales of multivalued functions*; [Castaing & Valadier 1977](https://doi.org/10.1007/bfb0087685), *Convex Analysis and Measurable Multifunctions*


### Tychonoff Martingale Selection and Martingale Selector Density

`PaperLib.Probability.SetValuedMartingale.MartingaleSelection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/MartingaleSelection.lean) · 5 public theorems · 1 definitions · 750 lines

This module proves the martingale selection and selector-density theorems for set-valued submartingales and martingales in separable reflexive real Banach spaces:

1. **Tychonoff Martingale Selection (`MeasureTheory.IsSetValuedSubmartingale.exists_martingale_selection_from`, `MeasureTheory.IsSetValuedMartingale.exists_martingale_selection_through`)**: given a filtration $\mathbb{F} = (\mathcal{F}_t)_{t \in \iota}$ indexed by a linearly ordered set $\iota$, a separable reflexive real Banach space $E$, $1 \le p < \infty$, an $L^p$-integrably bounded set-valued $\mathbb{F}$-submartingale $F = (F_t)_{t \in \iota}$, an anchor time $r \in \iota$, and $\xi \in S_{F_r}^p(\mathcal{F}_r)$, constructs an $E$-valued $L^p$-integrable $\mathbb{F}$-martingale $(M_t)_{t \in \iota}$ with $M_r = \xi$ $P$-a.s. and $M_t(\omega) \in F_t(\omega)$ $P$-a.s. for all $t \ge r$ (and for all $t \in \iota$ when $F$ is a set-valued martingale).
2. **Submartingale Castaing Martingale-Selector System (`MeasureTheory.IsSetValuedSubmartingale.exists_castaing_martingale_family`)**: constructs a doubly indexed countable family $(f_{r, t}^k)_{r, t \ge 0,\, k \in \mathbb{N}}$ of $E$-valued $L^p$-martingales such that $f_{r, t}^k \in S_{F_t}^p(\mathcal{F}_t)$ for $r \le t$, $F_t(\omega) = \overline{\{f_{t, t}^k(\omega) : k \in \mathbb{N}\}}$ everywhere, and $S_{F_t}^p(\mathcal{F}_t) = \overline{\mathrm{dec}}_{\mathcal{F}_t}\{[f_{r, t}^k] : 0 \le r \le t,\, k \in \mathbb{N}\}$.
3. **Kisielewicz's Martingale Selector Density (`MeasureTheory.martingaleSelectionsL2`, `IsSetValuedMartingale.lpSelections_two_eq_decomposableClosure_martingaleSelectionsL2`)**: for an $L^2$-integrably bounded set-valued $\mathbb{F}$-martingale $M = (M_t)_{t \in \iota}$, the time-$t$ cross-section of all $L^2$-integrable $\mathbb{F}$-martingale selections of $M$ has $\mathcal{F}_t$-decomposable closure equal to $S_{M_t}^2(\mathcal{F}_t)$.

**Main declarations**

- `MeasureTheory.IsSetValuedSubmartingale.exists_martingale_selection_from`
- `MeasureTheory.IsSetValuedMartingale.exists_martingale_selection_through`
- `MeasureTheory.IsSetValuedSubmartingale.exists_castaing_martingale_family`
- `MeasureTheory.martingaleSelectionsL2`
- `MeasureTheory.IsSetValuedMartingale.` `lpSelections_two_eq_decomposableClosure_martingaleSelectionsL2`

**Sources**: [Kisielewicz 2013](https://doi.org/10.1007/978-1-4614-6756-4), *Stochastic Differential Inclusions and Applications*; [Hiai & Umegaki 1977](https://doi.org/10.1016/0047-259x(77)90037-9), *Integrals, conditional expectations, and martingales of multivalued functions*; [Assani & Klei 1982](https://zbmath.org/0489.46028), *Parties decomposables compactes de L1(E)*


### Stochastic Integral Representation Theorems for Set-Valued Martingales and Submartingales

`PaperLib.Probability.SetValuedMartingale.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/Representation.lean) · 4 public theorems · 0 definitions · 385 lines

This module proves the stochastic integral representation theorems for set-valued martingales and submartingales taking values in a separable real Hilbert space $H$:

1. **Set-valued martingale representation on $H \times \mathcal{L}_{\mathbb{F}}^2(H)$ (`MeasureTheory.IsSetValuedMartingale.exists_extSetValuedItoIntegral_ae_eq`)**: for any $L^2$-integrably bounded set-valued $\mathbb{F}$-martingale $M = (M_t)_{t \ge 0}$, there exists a nonempty family $\mathcal{G} \subseteq H \times \mathcal{L}_{\mathbb{F}}^2(H)$ (arising from the $L^2$-martingale selectors $\mathrm{MS}^2(M)$) such that $M_t = \int_\Theta^t \mathcal{G}\,dB_\tau$ $P$-a.s. for every $t \ge 0$, together with the zero-origin specialization (`MeasureTheory.IsSetValuedMartingale.exists_setValuedItoIntegral_ae_eq_of_zero`) $M_t = \int_0^t G\,dB_\tau$ $P$-a.s. when $M_0 = \{0\}$ $P$-a.s.
2. **Set-valued submartingale representation (`MeasureTheory.IsSetValuedSubmartingale.exists_extSetValuedItoIntegral_ae_eq`, `MeasureTheory.IsSetValuedSubmartingale.exists_setValuedItoIntegral_ae_eq`)**: for any $L^2$-integrably bounded set-valued $\mathbb{F}$-submartingale $F = (F_t)_{t \ge 0}$ admitting a Castaing representation $F_t(\omega) = \overline{\{f_t^k(\omega) : k \in \mathbb{N}\}}$ whose conditional expectations satisfy $\mathbb{E}[f_t^k \mid \mathcal{F}_s] \in S_{F_s}(\mathcal{F}_s)$ for all $s < t$ and $k \in \mathbb{N}$, there exists a nonempty family $\mathcal{G} \subseteq H \times \mathcal{L}_{\mathbb{F}}^2(H)$ such that $F_t = \int_\Theta^t \mathcal{G}\,dB_\tau$ $P$-a.s. for every $t \ge 0$; when in addition $F_0 = \{0\}$ $P$-a.s., $F_t = \int_0^t G\,dB_\tau$ $P$-a.s. for every $t \ge 0$.

**Main declarations**

- `MeasureTheory.IsSetValuedMartingale.exists_extSetValuedItoIntegral_ae_eq`
- `MeasureTheory.IsSetValuedMartingale.exists_setValuedItoIntegral_ae_eq_of_zero`
- `MeasureTheory.IsSetValuedSubmartingale.exists_extSetValuedItoIntegral_ae_eq`
- `MeasureTheory.IsSetValuedSubmartingale.exists_setValuedItoIntegral_ae_eq`

**Sources**: [Kisielewicz 2013](https://doi.org/10.1007/978-1-4614-6756-4), *Stochastic Differential Inclusions and Applications*; [Jung & Kim 2003](https://doi.org/10.1081/sap-120019292), *On Set-Valued Stochastic Integrals*


### Generalized Set-Valued Stochastic Integrals and Submartingale Representation

`PaperLib.Probability.SetValuedMartingale.StochasticIntegral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SetValuedMartingale/StochasticIntegral.lean) · 21 public theorems · 6 definitions · 1,321 lines

Flags: 2 formalization caveats

This module develops the generalized set-valued Brownian Itô stochastic integral $\int_0^t \mathcal{G}\,dB_\tau$ and extended set-valued Brownian Itô stochastic integral $\int_\Theta^t \mathcal{G}\,dB_\tau$ on $H \times \mathcal{L}_{\mathbb{F}}^2(H)$ in a separable real Hilbert space $H$, together with:

1. **Existence, uniqueness, and decomposable-closure selection characterization** (`MeasureTheory.extSetValuedItoIntegral`, `MeasureTheory.setValuedItoIntegral`, `MeasureTheory.lpSelections_two_extSetValuedItoIntegral`, `MeasureTheory.lpSelections_two_setValuedItoIntegral`).
2. **Product decomposition and the set-valued submartingale property** (`MeasureTheory.extSetValuedItoIntegral_zero_singleton_prod`, `MeasureTheory.extSetValuedItoIntegral_singleton_prod_ae_eq`, `MeasureTheory.isDecomposable_condExp_image_extSetValuedItoIntegral`, `MeasureTheory.isSetValuedSubmartingale_extSetValuedItoIntegral`, `MeasureTheory.isSetValuedSubmartingale_setValuedItoIntegral`).
3. **Global multidimensional Hilbert-space $L^2$-martingale representation** (`ProbabilityTheory.IsFilteredIndepPreBrownian` `.exists_global_multiHilbertBrownianIntegrable_martingale_ae_eq`).
4. **Set-valued martingale and submartingale stochastic integral representation theorems** (`MeasureTheory.IsSetValuedMartingale.exists_extSetValuedItoIntegral_ae_eq`, `MeasureTheory.IsSetValuedMartingale.exists_setValuedItoIntegral_ae_eq_of_zero`, `MeasureTheory.IsSetValuedSubmartingale.exists_extSetValuedItoIntegral_ae_eq`, `MeasureTheory.IsSetValuedSubmartingale.exists_setValuedItoIntegral_ae_eq`).

**Main declarations**

- `MeasureTheory.lpSelections_eq_decomposableClosure_of_castaing`
- `MeasureTheory.ExtHilbertBrownianIntegrable`
- `MeasureTheory.extHilbertIto`
- `MeasureTheory.extHilbertItoLp`
- `MeasureTheory.extSetValuedItoIntegral`
- `MeasureTheory.isRandomSet_extSetValuedItoIntegral`
- `MeasureTheory.lpSelections_two_extSetValuedItoIntegral`
- `MeasureTheory.extSetValuedItoIntegral_unique_ae`
- `MeasureTheory.setValuedItoIntegral`
- `MeasureTheory.isRandomSet_setValuedItoIntegral`
- `MeasureTheory.lpSelections_two_setValuedItoIntegral`
- `MeasureTheory.extSetValuedItoIntegral_zero_singleton_prod`
- `MeasureTheory.extSetValuedItoIntegral_singleton_prod_ae_eq`
- `MeasureTheory.isClosedConvexNonempty_ae_extSetValuedItoIntegral`
- `MeasureTheory.isDecomposable_condExp_image_extSetValuedItoIntegral`
- `MeasureTheory.lpSelections_two_extSetValuedItoIntegral_subset_condExp_image`
- `MeasureTheory.isSetValuedSubmartingale_extSetValuedItoIntegral`
- `MeasureTheory.isSetValuedSubmartingale_setValuedItoIntegral`
- `ProbabilityTheory.IsFilteredIndepPreBrownian` `.exists_global_multiHilbertBrownianIntegrable_martingale_ae_eq`
- `MeasureTheory.IsSetValuedMartingale.exists_extSetValuedItoIntegral_ae_eq`
- `MeasureTheory.IsSetValuedMartingale.exists_setValuedItoIntegral_ae_eq_of_zero`
- `MeasureTheory.IsSetValuedSubmartingale.exists_extSetValuedItoIntegral_ae_eq`
- `MeasureTheory.IsSetValuedSubmartingale.exists_setValuedItoIntegral_ae_eq`

**Sources**: [Kisielewicz 2013](https://doi.org/10.1007/978-1-4614-6756-4), *Stochastic Differential Inclusions and Applications*; [Jung & Kim 2003](https://doi.org/10.1081/sap-120019292), *On Set-Valued Stochastic Integrals*; [Hiai & Umegaki 1977](https://doi.org/10.1016/0047-259x(77)90037-9), *Integrals, conditional expectations, and martingales of multivalued functions*


