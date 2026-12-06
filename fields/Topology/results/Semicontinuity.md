# Semicontinuity

Area `PaperLib.Topology.Semicontinuity` of DeepMind's PaperLib: 22 modules, 1,308 public theorems, 117 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaireApproximation` | 64 | Baire Lipschitz Approximation and Finite-Measure Integral Representation |
| `BergeMaximum` | 107 | Berge's Marginal Semicontinuity, Continuity, and Maximum Theorems |
| `ContinuousMajorant` | 54 | Continuous Majorant Cones and Semicontinuous Majorant Interpolation |
| `Envelope` | 120 | Semicontinuous Envelopes, Local Boundedness, and Dense Extensions |
| `GammaMonotone` | 66 | Monotone `Γ`-Convergence and Monotone Mosco Variational Convergence |
| `GammaRemarks` | 28 | Coercivity, Extended-Nonnegative Bridges, and Structural `Γ`-Limit Inequalities |
| `GammaTopology` | 38 | The Topology of `Γ`-Convergence on Lower Semicontinuous Functionals (Dal Maso Chapter 10) |
| `HalfRelaxedLimit` | 32 | Barles–Perthame Half-Relaxed Semilimits and Locally Uniform Convergence |
| `KatetovTong` | 8 | Katětov–Tong Insertion and Countable Semicontinuous Approximations |
| `LevelSetHausdorff` | 20 | Half-Berge Semicontinuity, Cluster-Point Hausdorff Convergence, and Superlevel Continuity |
| `MaximumTheorem` | 62 | Feasible Path Transfer Lower Semicontinuity, Maximum Theorems, and Product Correspondences |
| `ObstaclePenalty` | 19 | Parametric Compact Suprema and Penalized Obstacle Semicontinuity |
| `Pseudocontinuity` | 164 | Pseudo-Continuous Functions, Extreme Value Attainment, and Cotrina's Berge Theorems |
| `QuasiContinuous` | 49 | Quasi-Continuous Correspondences and Čoban–Kenderov–Revalski Generic Upper Semicontinuity |
| `SetValued/Basic` | 40 | Set-Valued Mappings: Closed Graphs, Local Boundedness, and Connected Images |
| `SetValued/BergeMaximum` | 37 | Sequential/Metric Hemicontinuity and Berge's Maximum Theorem |
| `SetValued/CompactRange` | 14 | Closed-Graph Upper Hemicontinuity under Compact Range and Compact Images |
| `SetValued/ConstraintMaps` | 37 | Set-Valued Intersections, Lechicki–Spakowski Theorem, and Parametric Constraint Mappings |
| `SignEnvelope` | 96 | Half-Line Indicators and Semicontinuous Sign Envelopes |
| `StrongLscMollifier` | 58 | Strongly Lower Semicontinuous Functions and Mollifier Epi-Convergence |
| `ThickeningMaximum` | 80 | Berge's Maximum Theorem (Upper Semicontinuity), Real Infima, and Metric Criteria |
| `TransferContinuity` | 115 | Transfer Continuities, Transfer Closed-Valuedness, and Generalized Weierstrass Theorems |

### Baire Lipschitz Approximation and Finite-Measure Integral Representation

`PaperLib.Topology.Semicontinuity.BaireApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/BaireApproximation.lean) · 64 public theorems · 4 definitions · 694 lines

Flags: 2 formalization caveats

This module develops Baire's monotone Lipschitz continuous approximation theorem for real-valued upper and lower semicontinuous functions on pseudometric spaces, together with finite-measure Bochner integral convergence and continuous majorant/minorant extremal representations.

**Main declarations**

- `baireSupApprox`, `baireInfApprox`, `baireSupApprox_neg`, `baireInfApprox_neg`: penalized Lipschitz supremum/infimum approximants and negation duality.
- `baireSupApproxContinuousMap`, `baireInfApproxContinuousMap`, `baireInfApprox_eq_lscApproxAux_succ`: bundled continuous approximants and bridge to `TauCeti.lscApproxAux`.
- `tendsto_baireSupApprox`, `tendsto_baireInfApprox`, `eq_sInf_continuousMajorantSet`, `eq_sSup_continuousMinorantSet`, `UpperSemicontinuous.eq_sInf_continuousMajorantSet`, `LowerSemicontinuous.eq_sSup_continuousMinorantSet`: pointwise convergence and extremal formulas.
- `tendsto_integral_baireSupApprox`, `tendsto_integral_baireInfApprox`, `UpperSemicontinuous.integral_eq_sInf_continuousMajorantSet`, `LowerSemicontinuous.integral_eq_sSup_continuousMinorantSet`: finite-measure Bochner integral convergence and extremal representations.
- `baireSupApprox_indUpperPos_zero_neg_quarter`, `baireSupApprox_indUpperPos_three_neg_quarter`, `sInf_integral_dirac_Icc_origin_indicator`: concrete step-function and Dirac-measure witnesses.

**Literature-linked results**

- *theorem, close match* — Monotone Lipschitz convergence, continuous majorant/minorant inf/sup representations, and finite-measure Bochner integral convergence. (10 declarations; Rockafellar & Wets 1998; Cobzaş, Miculescu & Nicolae 2019; Bogachev 2007; McShane 1934)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory. Vol. I, II*; [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Cobzaş, Miculescu & Nicolae 2019](https://doi.org/10.1007/978-3-030-16489-8), *Lipschitz Functions*


### Berge's Marginal Semicontinuity, Continuity, and Maximum Theorems

`PaperLib.Topology.Semicontinuity.BergeMaximum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/BergeMaximum.lean) · 107 public theorems · 6 definitions · 1,241 lines

Flags: 2 formalization caveats

This module develops the topological and variational theory of parametric marginal value functions and extremizer correspondences after Berge (*Topological Spaces*, 1963) and Aliprantis--Border (*Infinite Dimensional Analysis*, 3rd ed., 2006) on arbitrary topological spaces without separation or metrizability hypotheses:

1. **Marginal value functions and extremizer correspondences**: `correspondenceSup`, `correspondenceInf`, `correspondenceArgmax`, and `correspondenceArgmin`, singleton evaluations, negation dualities, feasible-set monotonicity, Hausdorff-free fiberwise Weierstrass attainment and compactness, and the pseudometric Lipschitz diameter oscillation bound.
2. **Closed-graph and sublevel upper hemicontinuity into compact sets**: Wallace's generalized tube lemma on `s × K` yields `UpperHemicontinuousOn T s` whenever `T` maps `s` into a compact set `K` with closed restricted graph in `s × K`, and hence upper hemicontinuity of parametric sublevel correspondences `x ↦ {y ∈ K | g x y ≤ h x}`.
3. **Berge's marginal semicontinuity, continuity, and extremizer theorems**: directional marginal semicontinuity for `correspondenceSup` and `correspondenceInf`, two-sided marginal continuity (including constant compact-domain specializations), and upper hemicontinuity of `correspondenceArgmax` and `correspondenceArgmin`.
4. **Sharpness witnesses on `Set.Icc (0 : ℝ) 1`**: explicit nonempty compact convex-valued correspondences `bergeUpperWitness` and `bergeLowerWitness` showing that neither `LowerHemicontinuousAt` nor `UpperHemicontinuousAt` can be omitted.

**Main declarations**

- `correspondenceSup`, `correspondenceInf`, `correspondenceArgmax`, `correspondenceArgmin`, `correspondenceInf_eq_neg_correspondenceSup`, `correspondenceSup_eq_neg_correspondenceInf`, `correspondenceArgmin_eq_correspondenceArgmax_neg`, `correspondenceSup_mono`, `correspondenceInf_anti`.
- `isCompact_correspondenceArgmax_of_upperSemicontinuousOn`, `nonempty_correspondenceArgmax_of_upperSemicontinuousOn`, `mem_correspondenceArgmax_iff_eq_correspondenceSup`, `isCompact_correspondenceArgmin_of_lowerSemicontinuousOn`, `nonempty_correspondenceArgmin_of_lowerSemicontinuousOn`, `mem_correspondenceArgmin_iff_eq_correspondenceInf`, `correspondenceSup_sub_correspondenceInf_le_mul_diam`.
- `upperHemicontinuousOn_of_isCompact_of_isClosed_graph`, `upperHemicontinuous_of_isCompact_of_isClosed_graph`, `upperHemicontinuousOn_sublevel_of_isCompact`, `upperHemicontinuousOn_sublevel_of_isCompact_of_continuousOn`.
- `upperSemicontinuousWithinAt_correspondenceSup`, `upperSemicontinuousOn_correspondenceSup`, `lowerSemicontinuousWithinAt_correspondenceSup`, `lowerSemicontinuousOn_correspondenceSup`, `lowerSemicontinuousOn_correspondenceSup_of_isCompact`, `lowerSemicontinuousWithinAt_correspondenceInf`, `lowerSemicontinuousOn_correspondenceInf`, `upperSemicontinuousWithinAt_correspondenceInf`, `upperSemicontinuousOn_correspondenceInf`, `upperSemicontinuousOn_correspondenceInf_of_isCompact`.
- `continuousWithinAt_correspondenceSup`, `continuousWithinAt_correspondenceInf`, `continuousOn_correspondenceSup`, `continuousOn_correspondenceInf`, `continuousOn_correspondenceSup_const`, `continuousOn_correspondenceInf_const`, `upperHemicontinuousWithinAt_correspondenceArgmax`, `upperHemicontinuousOn_correspondenceArgmax`, `upperHemicontinuousWithinAt_correspondenceArgmin`, `upperHemicontinuousOn_correspondenceArgmin`.
- `bergeUpperWitness`, `upperHemicontinuous_bergeUpperWitness`, `not_lowerSemicontinuousAt_correspondenceSup_bergeUpperWitness`, `bergeLowerWitness`, `lowerHemicontinuous_bergeLowerWitness`, `not_upperSemicontinuousAt_correspondenceSup_bergeLowerWitness`.

**Literature-linked results**

- *theorem, exact match* — Closed-graph upper hemicontinuity, marginal semicontinuity/continuity, and Berge's maximum theorem for extremizer correspondences. (10 declarations; Berge 1997; Aliprantis & Border 2006; Rockafellar & Wets 1998)

**Sources**: Berge 1997, *Topological Spaces*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Continuous Majorant Cones and Semicontinuous Majorant Interpolation

`PaperLib.Topology.Semicontinuity.ContinuousMajorant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/ContinuousMajorant.lean) · 54 public theorems · 7 definitions · 632 lines

This module develops continuous majorant and minorant cones in $C(X, \mathbb{R})$ for arbitrary functions $g : X \to \mathbb{R}$ on a topological space $X$, together with normal-space and compact-normal-space continuous majorant interpolation across decompositions $X = U \sqcup A$ with closed $A \subseteq X$ and $U = X \setminus A$.

**Main declarations**

- `continuousMajorantSet`, `continuousMinorantSet`: cones of continuous majorants and minorants in $C(X, \mathbb{R})$, with negation duality, order monotonicity, additive/conic closure, and evaluation bounds.
- `UpperSemicontinuous.bddAbove_range`, `LowerSemicontinuous.bddBelow_range`: compactness bounds for real-valued semicontinuous functions on compact spaces.
- `IsContinuousMajorantInterpolant`, `isContinuousMajorantInterpolant_iff_sSup`: totalized-value-safe continuous majorant interpolation predicate and its guarded `sSup` characterization.
- `exists_isContinuousMajorantInterpolant_of_normalSpace`, `exists_isContinuousMajorantInterpolant`, `continuousMajorantInterpolant`: existence and chosen interpolant on normal and compact normal spaces.
- `iccClosedRight`, `iccOpenFarLeft`, `iccRightIndicator`, `exists_isContinuousMajorantInterpolant_iccRightIndicator`, `not_isContinuousMajorantInterpolant_iccRightIndicator_zero`, `exists_not_isContinuousMajorantInterpolant_iccRightIndicator`: concrete non-vacuity and non-tautology witnesses on $[-1, 1]$.

**Literature-linked results**

- *theorem, close match* — Normal and compact-normal continuous majorant interpolation for bounded upper semicontinuous functions continuous on X \ A. (4 declarations; Katětov 1951; Tong 1952; Engelking 1989; Rudin 1987)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Katětov 1951](https://doi.org/10.4064/fm-38-1-85-91), *On Real-Valued Functions in Topological Spaces*; [Tong 1952](https://doi.org/10.1215/s0012-7094-52-01928-5), *Some characterizations of normal and perfectly normal spaces*; Rudin 1987, *Real and Complex Analysis*


### Semicontinuous Envelopes, Local Boundedness, and Dense Extensions

`PaperLib.Topology.Semicontinuity.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/Envelope.lean) · 120 public theorems · 8 definitions · 1,052 lines

Flags: 2 formalization caveats

Complete-lattice neighborhood semicontinuous envelopes, constant-sequence `Γ`-relaxation, neighborhood-wise local boundedness into normed carriers (`TauCeti.IsLocallyBoundedOn` bridge), relative upper/lower semicontinuous envelopes on subsets, dense-subset semicontinuous extensions, and a compact metric counterexample to open-dense domain invariance without continuity.

**Main declarations**

- `upperSemicontinuous_iInf_nhds`, `iSup_iInf_nhds_le`, `le_iInf_iSup_nhds`, `isGreatest_iSup_iInf_nhds`, `isLeast_iInf_iSup_nhds`, `gammaLiminf_const`, `isGreatest_gammaLiminf_const`, `tendstoGamma_const_iff_eq_gammaLiminf_const`.
- `IsLocallyBoundedOn`, `isLocallyBoundedOn_empty`, `IsLocallyBoundedOn.mono`, `IsLocallyBoundedOn.neg`, `IsLocallyBoundedOn.add`, `IsLocallyBoundedOn.sub`, `IsLocallyBoundedOn.smul`, `IsLocallyBoundedOn.tauCeti_isLocallyBoundedOn`, `IsLocallyBoundedOn.exists_nonneg_norm_le_of_isCompact`.
- `uscNbhdSet`, `lscNbhdSet`, `uscEnvelope`, `lscEnvelope`, `uscEnvelope_neg`, `lscEnvelope_neg`, `upperSemicontinuousOn_uscEnvelope`, `lowerSemicontinuousOn_lscEnvelope`, `uscEnvelope_le_of_upperSemicontinuousOn`, `le_lscEnvelope_of_lowerSemicontinuousOn`, `uscEnvelope_eqOn_iff_upperSemicontinuousOn`, `lscEnvelope_eqOn_iff_lowerSemicontinuousOn`.
- `uscEnvelope_eq_sInf_nhds`, `lscEnvelope_eq_sSup_nhds`, `lscEnvelope_le_uscEnvelope_of_dense`, `upperSemicontinuous_uscEnvelope_of_dense`, `lowerSemicontinuous_lscEnvelope_of_dense`, `isLeast_uscEnvelope_majorant_of_dense`, `isLeast_uscEnvelope_extension_of_upperSemicontinuousOn`, `uscEnvelope_add_continuous_of_dense`, `uscEnvelope_eq_of_dense_subset_of_continuousOn`, `uscEnvelope_iccPuncturedSet_ne_uscEnvelope_univ`.

**Literature-linked results**

- *theorem, exact match* — Complete-lattice semicontinuous regularization, constant-sequence Gamma-limits, dense semicontinuous extensions, and counterexample. (9 declarations; Rockafellar & Wets 1998; Dal Maso 1993; Bourbaki 1966)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*


### Monotone `Γ`-Convergence and Monotone Mosco Variational Convergence

`PaperLib.Topology.Semicontinuity.GammaMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/GammaMonotone.lean) · 66 public theorems · 3 definitions · 1,147 lines

This module develops monotone `Γ`-convergence in general topological spaces together with monotone Mosco convergence and variational minimizer convergence in real normed and reflexive normed spaces (where the weak topology is generally not first-countable):

1. **Monotone and antitone `liminf` / `limsup` identities in complete lattices**:
- For `Monotone u` (`u : ℕ → α`), `liminf u atTop = ⨆ n, u n` and `limsup u atTop = ⨆ n, u n`.
- For `Antitone u` (`u : ℕ → α`), `liminf u atTop = ⨅ n, u n` and `limsup u atTop = ⨅ n, u n`.
2. **Topological monotone nondecreasing `Γ`-convergence** (`Monotone F`):
- Unconditionally on any topological space `X`, `gammaLiminf F x = gammaLimsup F x = ⨆ n, gammaLiminf (fun _ ↦ F n) x`.
- On any `[FirstCountableTopology X]`, `TendstoGamma F (fun x ↦ ⨆ n, gammaLiminf (fun _ ↦ F n) x)`.
- When `∀ n, LowerSemicontinuous (F n)` (without any first-countability hypothesis), `TendstoGamma F (fun x ↦ ⨆ n, F n x)`.
3. **Topological monotone nonincreasing `Γ`-convergence** (`Antitone F`):
- Unconditionally on any topological space `X`, `gammaLiminf F x = gammaLimsup F x = gammaLiminf (fun _ y ↦ ⨅ n, F n y) x`, which is the greatest lower semicontinuous minorant of `fun y ↦ ⨅ n, F n y`.
- On any `[FirstCountableTopology X]`, `TendstoGamma F (gammaLiminf (fun _ y ↦ ⨅ n, F n y))`.
- When `LowerSemicontinuous (fun y ↦ ⨅ n, F n y)` (without any first-countability hypothesis), `TendstoGamma F (fun y ↦ ⨅ n, F n y)`.
4. **Monotone Mosco convergence and reflexive minimizer convergence**:
- `PaperLib.Semicontinuity.isWeakSeqLowerSemicontinuousOn_iSup` for indexed pointwise suprema on subsets `C ⊆ E`.
- `PaperLib.Semicontinuity.tendstoMosco_of_monotone_of_isWeakSeqLowerSemicontinuous`: if `Monotone F` and each `F n` is sequentially weakly lower semicontinuous on a real seminormed space `E`, then `TendstoMosco F (fun x ↦ ⨆ n, F n x)` (even when `WeakSpace ℝ E` is not first-countable), with a convex-epigraph corollary and an antitone-constraint indicator version `PaperLib.Semicontinuity.tendstoMosco_ite_of_antitone` for `C n` sequentially weakly closed.
- `PaperLib.Semicontinuity.isUniformNormCoercive_of_monotone`: `Monotone F` and `IsNormCoercive (F 0)` imply `IsUniformNormCoercive F`.
- Reflexive minimizer and compact-embedding convergence theorems (both subsequential without uniqueness under feasibility `∃ z, (⨆ n, F n z) < ⊤`, and full-sequence under unique global minimizer).
5. **Examples and counterexamples**:
- `PaperLib.Semicontinuity.tentSeq` on `ℝ`: `Antitone` and continuous, yet `⨅ n, tentSeq n` is discontinuous at `0` and strictly exceeds `gammaLiminf tentSeq` at `0` (`0 < 1`).
- `PaperLib.Semicontinuity.bumpSeq` on `ℝ`: `Monotone` and fails to be lower semicontinuous at `0`, `Γ`-converging to `0` while `⨆ n, bumpSeq n 0 = 1`.
- `PaperLib.Semicontinuity.l2PenaltySeq` on `ℓ²(ℕ) = lp (fun _ : ℕ ↦ ℝ) 2`: non-constant monotone sequence of convex, weakly sequentially LSC, coercive functionals on an infinite-dimensional Hilbert space whose Mosco limit uniquely attains its minimum at `0`, with unique minimizers converging to `0`.

**Main definitions**

- `PaperLib.Semicontinuity.tentSeq`: shrinking antitone continuous tent sequence on `ℝ`.
- `PaperLib.Semicontinuity.bumpSeq`: monotone sequence of indicator bumps at `0` on `ℝ`.
- `PaperLib.Semicontinuity.l2PenaltySeq`: monotone quadratic penalty sequence on `ℓ²(ℕ)`.

**Main results**

- `PaperLib.Semicontinuity.liminf_eq_iSup_of_monotone`, `PaperLib.Semicontinuity.limsup_eq_iSup_of_monotone`, `PaperLib.Semicontinuity.limsup_eq_iInf_of_antitone`, `PaperLib.Semicontinuity.liminf_eq_iInf_of_antitone`: complete-lattice `liminf`/`limsup` identities for monotone and antitone sequences.
- `PaperLib.Semicontinuity.gammaLiminf_eq_iSup_gammaLiminf_const`, `PaperLib.Semicontinuity.gammaLimsup_eq_iSup_gammaLiminf_const`, `PaperLib.Semicontinuity.gammaLiminf_eq_gammaLimsup_of_monotone`, `PaperLib.Semicontinuity.lowerSemicontinuous_iSup_gammaLiminf_const`, `PaperLib.Semicontinuity.tendstoGamma_of_monotone`, `PaperLib.Semicontinuity.gammaLiminf_eq_iSup_of_monotone_of_lowerSemicontinuous`, `PaperLib.Semicontinuity.gammaLimsup_eq_iSup_of_monotone_of_lowerSemicontinuous`, `PaperLib.Semicontinuity.tendstoGamma_of_monotone_of_lowerSemicontinuous`: topological monotone nondecreasing `Γ`-convergence with and without first-countability.
- `PaperLib.Semicontinuity.gammaLiminf_eq_gammaLiminf_const_iInf`, `PaperLib.Semicontinuity.gammaLimsup_eq_gammaLiminf_const_iInf`, `PaperLib.Semicontinuity.gammaLiminf_eq_gammaLimsup_of_antitone`, `PaperLib.Semicontinuity.isGreatest_gammaLiminf_of_antitone`, `PaperLib.Semicontinuity.tendstoGamma_of_antitone`, `PaperLib.Semicontinuity.gammaLiminf_eq_iInf_of_antitone_of_lowerSemicontinuous`, `PaperLib.Semicontinuity.gammaLimsup_eq_iInf_of_antitone_of_lowerSemicontinuous`, `PaperLib.Semicontinuity.tendstoGamma_of_antitone_of_lowerSemicontinuous`: topological antitone `Γ`-convergence and lower semicontinuous relaxation characterization.
- `PaperLib.Semicontinuity.isWeakSeqLowerSemicontinuousOn_iSup`, `PaperLib.Semicontinuity.tendstoMosco_of_monotone_of_isWeakSeqLowerSemicontinuous`, `PaperLib.Semicontinuity.tendstoMosco_of_monotone_of_convex_epigraph`, `PaperLib.Semicontinuity.isWeakSeqLowerSemicontinuous_ite_of_isWeakSeqClosed`, `PaperLib.Semicontinuity.tendstoMosco_ite_of_antitone`, `PaperLib.Semicontinuity.tendstoMosco_ite_const_of_antitone`, `PaperLib.Semicontinuity.isUniformNormCoercive_of_monotone`: monotone Mosco convergence and uniform coercivity.
- `PaperLib.Semicontinuity.exists_subseq_isMinOn_toWeakSpace_of_monotone`, `PaperLib.Semicontinuity.exists_subseq_map_isMinOn_of_monotone`, `PaperLib.Semicontinuity.exists_subseq_map_isMinOn_of_monotone_of_isNormCoercive`, `PaperLib.Semicontinuity.tendsto_toWeakSpace_of_monotone_of_unique_isMinOn`, `PaperLib.Semicontinuity.tendsto_map_of_monotone_of_unique_isMinOn`, `PaperLib.Semicontinuity.tendsto_map_of_monotone_of_unique_isMinOn_of_isNormCoercive`: subsequential and full-sequence minimizer convergence on reflexive normed spaces.
- `PaperLib.Semicontinuity.not_lowerSemicontinuousAt_iInf_tentSeq_zero`, `PaperLib.Semicontinuity.tendstoGamma_tentSeq_zero`, `PaperLib.Semicontinuity.gammaLiminf_tentSeq_zero_lt_iInf`, `PaperLib.Semicontinuity.not_lowerSemicontinuousAt_bumpSeq_zero`, `PaperLib.Semicontinuity.not_tendstoGamma_bumpSeq_iSup`, `PaperLib.Semicontinuity.tendstoMosco_l2PenaltySeq`, `PaperLib.Semicontinuity.tendsto_toWeakSpace_l2PenaltySeq_minimizers`, `PaperLib.Semicontinuity.not_finiteDimensional_l2`: sharpness counterexamples and an infinite-dimensional example on `ℓ²(ℕ)`.

**Literature-linked results**

- *theorem, exact match* — Gamma-convergence and Mosco convergence of monotone/antitone sequences of functionals and minimizer convergence. (7 declarations; Dal Maso 1993; Braides 2002; Rockafellar & Wets 1998)

**Sources**: [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Coercivity, Extended-Nonnegative Bridges, and Structural `Γ`-Limit Inequalities

`PaperLib.Topology.Semicontinuity.GammaRemarks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/GammaRemarks.lean) · 28 public theorems · 1 definitions · 608 lines

This module extends `TauCeti.Topology.Semicontinuity.GammaConvergence` and `PaperLib.Topology.Semicontinuity.Envelope` with four reusable components for variational `Γ`-convergence:

1. **Coercivity of `[0, ∞]`-valued functionals** (`IsCoerciveFunctional`): precompactness of finite sublevel sets (`∀ t : ℝ≥0∞, t ≠ ⊤ → IsCompact (closure {x | f x ≤ t})`), together with its equivalence to compact containment in `R1Space` and inheritance from `TauCeti.Equicoercive` to `TauCeti.gammaLiminf` and `TauCeti.gammaLimsup`.
2. **`ℝ≥0∞ ↔ EReal` coercion bridges**: exact commutation of `(↑) : ℝ≥0∞ → EReal` with nonempty infima, suprema, `liminf`, `limsup`, `TauCeti.gammaLiminf`, `TauCeti.gammaLimsup`, `TauCeti.TendstoGamma`, and `TauCeti.Equicoercive` for `F : ℕ → X → ℝ≥0∞`.
3. **Extremal and topological inequalities for `Γ`-limits**:
- Greatest / least lower semicontinuous functional characterizations of `TauCeti.gammaLiminf` and `TauCeti.gammaLimsup`;
- Open-set inequality `limsup (fun n ↦ ⨅ y ∈ O, F n y) atTop ≤ ⨅ y ∈ O, gammaLimsup F y` for open `O` (with an explicit counterexample on `ℝ` refuting the false `gammaLiminf` variant);
- Compact-set inequality `⨅ y ∈ K, gammaLiminf F y ≤ liminf (fun n ↦ ⨅ y ∈ K, F n y) atTop` for compact `K` unconditionally on every topological space (without `FirstCountableTopology`), together with an explicit counterexample on `ℝ` refuting the reversed inequality;
- Closed-set inequality `⨅ y ∈ C, gammaLiminf F y ≤ liminf (fun n ↦ ⨅ y ∈ C, F n y) atTop` for closed `C` under `Equicoercive F` (unconditionally in `R1Space`, and on first-countable spaces without `R1Space`).
4. **Local uniform lower bounds and unique-minimizer convergence**:
- Local uniform lower bound: if `c < gammaLiminf F x`, then there exist an open neighborhood `U` of `x` and `n₀ : ℕ` with `∀ n ≥ n₀, ∀ y ∈ U, c < F n y`;
- Dal Maso's unique-minimizer convergence theorem: if `F` is equicoercive, `TendstoGamma F f`, `u n` minimizes `F n`, and `x₀` is the unique global minimizer of `f` on a `T2Space` `FirstCountableTopology`, then `Tendsto u atTop (𝓝 x₀)`.

**Main declarations**

- `TauCeti.IsCoerciveFunctional`, `TauCeti.isCoerciveFunctional_def`, `TauCeti.isCoerciveFunctional_iff`, `TauCeti.isCoerciveFunctional_iff_exists_isCompact`, `TauCeti.Equicoercive.isCoerciveFunctional_gammaLiminf`, `TauCeti.Equicoercive.isCoerciveFunctional_gammaLimsup`, `TauCeti.exists_isCoerciveFunctional_real`, `TauCeti.exists_not_isCoerciveFunctional_real`.
- `TauCeti.gammaLiminf_coe_ennreal_eq`, `TauCeti.gammaLimsup_coe_ennreal_eq`, `TauCeti.tendstoGamma_coe_ennreal_iff`, `TauCeti.equicoercive_coe_ennreal_iff`, `TauCeti.equicoercive_coe_ennreal_iff_nnreal`.
- `TauCeti.isGreatest_gammaLiminf`, `TauCeti.isLeast_gammaLimsup`, `TauCeti.limsup_biInf_isOpen_le_biInf_gammaLimsup`, `TauCeti.exists_not_limsup_biInf_isOpen_le_biInf_gammaLiminf`, `TauCeti.biInf_gammaLiminf_le_liminf_biInf_isCompact`, `TauCeti.exists_not_liminf_biInf_isCompact_le_biInf_gammaLiminf`, `TauCeti.biInf_gammaLiminf_le_liminf_biInf_isClosed_of_equicoercive`, `TauCeti.biInf_gammaLiminf_le_liminf_biInf_isClosed_of_equicoercive_of_firstCountable`.
- `TauCeti.exists_isOpen_mem_forall_ge_lt_of_lt_gammaLiminf`, `TauCeti.TendstoGamma.tendsto_of_unique_isMinOn`.

**Literature-linked results**

- *theorem, exact match* — Coercivity inheritance under Gamma-limits, equicoercive infimum inequalities, and unique minimizer convergence. (6 declarations; Dal Maso 1993; Braides 2002; Rockafellar & Wets 1998)

**Sources**: [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### The Topology of `Γ`-Convergence on Lower Semicontinuous Functionals (Dal Maso Chapter 10)

`PaperLib.Topology.Semicontinuity.GammaTopology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/GammaTopology.lean) · 38 public theorems · 7 definitions · 927 lines

This module constructs the canonical bundled space `LSCMap Y` of lower semicontinuous functionals `Y → ℝ≥0∞` on an arbitrary topological space `Y`, equips it with the **Dal Maso Chapter 10 topology of `Γ`-convergence**, and develops its compactness, separation, sequential convergence, second-countability, and metrizability theory:

1. **Bundled lower semicontinuous functionals (`LSCMap Y`)**: `FunLike`, `@[ext]`, `@[simp]` evaluation API, constant maps (`LSCMap.const`), and closed-set indicator maps (`LSCMap.indicatorClosed`).
2. **Dal Maso's `Γ`-convergence topology**: generated by the subbasis of sets
- `gammaSubbasisUpper K t := {f : LSCMap Y | (t : ℝ≥0∞) < ⨅ y ∈ K, f y}` (`IsCompact K`, `t : ℝ≥0`),
- `gammaSubbasisLower U t := {f : LSCMap Y | ⨅ y ∈ U, f y < (t : ℝ≥0∞)}` (`IsOpen U`, `t : ℝ≥0`).
3. **Dal Maso Theorem 10.6 (unconditional `T1Space` and `CompactSpace`)**: for every topological space `Y`, `LSCMap Y` with the `Γ`-convergence topology is `T1Space` and `CompactSpace` (via ultrafilter limits `Φ U := (F.map fun f ↦ ⨅ y ∈ U, f y).lim` in compact `ℝ≥0∞` and `f₀ y := ⨆ U ∈ 𝓝 y, Φ U`).
4. **Sequential convergence = `Γ`-convergence**: on any `[FirstCountableTopology Y]`, `Tendsto f atTop (𝓝 g)` in `LSCMap Y` holds if and only if `TauCeti.TendstoGamma (fun n y ↦ (f n y : EReal)) (fun y ↦ (g y : EReal))`.
5. **Dal Maso Propositions 10.17 and 10.19**: when `[LocallyCompactSpace Y] [T2Space Y] [SecondCountableTopology Y]`, the entire space `LSCMap Y` is `T2Space`, `SecondCountableTopology`, and `MetrizableSpace`.
6. **Dal Maso Theorem 10.22 (equicoercive metrizability)**: when `Y` is a second-countable `R1Space` (in particular, any second-countable pseudometrizable or metric space) and `S : Set (LSCMap Y)` is Dal Maso equicoercive (`LSCMap.IsEquicoerciveSet S`), its closure `closure S` is compact, `T2Space`, and `SecondCountableTopology`, hence `MetrizableSpace (closure S)` and `MetrizableSpace S`.
7. **Concrete examples on `ℝ`**: `[Nontrivial (LSCMap ℝ)]`, examples of equicoercive and non-equicoercive subsets of `LSCMap ℝ`, and a convergent sequence of constant functionals.

**Main declarations**

- `LSCMap`, `LSCMap.ext`, `LSCMap.lowerSemicontinuous`, `LSCMap.const`, `LSCMap.indicatorClosed`, `LSCMap.gammaSubbasisUpper`, `LSCMap.gammaSubbasisLower`, `LSCMap.gammaSubbasis`, `LSCMap.instTopologicalSpace`, `LSCMap.instT1Space`, `LSCMap.instCompactSpace`, `LSCMap.isCompact_closure`.
- `LSCMap.tendsto_iff_tendstoGamma`, `LSCMap.tendsto_iff_gammaLiminf_eq_and_gammaLimsup_eq`.
- `LSCMap.t2Space_of_locallyCompact`, `LSCMap.secondCountableTopology_of_locallyCompact`, `LSCMap.metrizableSpace_of_locallyCompact`.
- `LSCMap.IsEquicoerciveSet`, `LSCMap.isEquicoerciveSet_def`, `LSCMap.isEquicoerciveSet_iff`, `LSCMap.IsEquicoerciveSet.isEquicoerciveSet_closure`, `LSCMap.IsEquicoerciveSet.t2Space`, `LSCMap.IsEquicoerciveSet.t2Space_closure`, `LSCMap.IsEquicoerciveSet.secondCountableTopology`, `LSCMap.IsEquicoerciveSet.secondCountableTopology_closure`, `LSCMap.IsEquicoerciveSet.metrizableSpace_closure`, `LSCMap.IsEquicoerciveSet.metrizableSpace`, `LSCMap.exists_isEquicoerciveSet_real`, `LSCMap.exists_not_isEquicoerciveSet_real`, `LSCMap.tendsto_const_real_example`.

**Literature-linked results**

- *theorem, exact match* — Compactness, equivalence of topological convergence with Gamma-convergence, Hausdorffness, second countability, and metrizability on LSC(Y). (6 declarations; Dal Maso 1993; Braides 2002; Rockafellar & Wets 1998)

**Sources**: [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Braides 2002](https://doi.org/10.1093/acprof:oso/9780198507840.001.0001), *Gamma-Convergence for Beginners*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Barles–Perthame Half-Relaxed Semilimits and Locally Uniform Convergence

`PaperLib.Topology.Semicontinuity.HalfRelaxedLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/HalfRelaxedLimit.lean) · 32 public theorems · 3 definitions · 597 lines

Flags: 2 formalization caveats

This module develops the Barles–Perthame upper and lower half-relaxed semilimits (`upperHalfRelaxedLimit` and `lowerHalfRelaxedLimit`) of a family of real-valued functions `v : ι → X → ℝ` along a filter `l : Filter ι` (in particular, `l = 𝓝[>] (0 : ℝ)` for singular perturbation families $V^\varepsilon$ as $\varepsilon \to 0^+$), together with the fundamental equivalence between coincidence of the half-relaxed semilimits and locally uniform convergence on compact subsets (Bardi–Capuzzo-Dolcetta, *Optimal Control and Viscosity Solutions of Hamilton–Jacobi–Bellman Equations*, Lemma V.1.9).

**Main declarations**

- `IsLocallyBoundedAlong`, `isLocallyBoundedAlong_def`, `isLocallyBoundedAlong_iff`: filter-localized boundedness of a family `v : ι → X → ℝ` near every point of a set `s : Set X`.
- `upperHalfRelaxedLimit`, `upperHalfRelaxedLimit_def`, `upperHalfRelaxedLimit_apply`: upper half-relaxed semilimit `v^*(x) = ⨅ (U ∈ 𝓝 x) (A ∈ l), sSup {v i y | i ∈ A ∧ y ∈ U}`.
- `lowerHalfRelaxedLimit`, `lowerHalfRelaxedLimit_def`, `lowerHalfRelaxedLimit_apply`: lower half-relaxed semilimit `v_*(x) = ⨆ (U ∈ 𝓝 x) (A ∈ l), sInf {v i y | i ∈ A ∧ y ∈ U}`.
- `upperHalfRelaxedLimit_neg`, `lowerHalfRelaxedLimit_neg`: negation duality.
- `lowerHalfRelaxedLimit_le_upperHalfRelaxedLimit`: ordering `v_* ≤ v^*` under local boundedness and `[l.NeBot]`.
- `upperHalfRelaxedLimit_le_of_eventually_le`, `le_lowerHalfRelaxedLimit_of_eventually_le`, `upperHalfRelaxedLimit_mono`, `lowerHalfRelaxedLimit_mono`, `upperHalfRelaxedLimit_const`, `lowerHalfRelaxedLimit_const`: monotonicity, comparison against continuous envelopes, and evaluation on constant families.
- `upperSemicontinuousOn_upperHalfRelaxedLimit`, `lowerSemicontinuousOn_lowerHalfRelaxedLimit`: semicontinuity of the half-relaxed semilimits.
- `exists_tendsto_of_upperHalfRelaxedLimit`, `exists_tendsto_of_lowerHalfRelaxedLimit`: sequential attainment of `v^*(x)` and `v_*(x)` on first-countable spaces along countably generated filters.
- `tendstoUniformlyOn_of_lowerHalfRelaxedLimit_eq_upperHalfRelaxedLimit`, `lowerHalfRelaxedLimit_eq_of_tendstoUniformlyOn`, `upperHalfRelaxedLimit_eq_of_tendstoUniformlyOn`, `tendstoUniformlyOn_compact_iff_halfRelaxedLimit_eq`: Bardi–Capuzzo-Dolcetta Lemma V.1.9 — on an open set `Ω`, if `v` is locally bounded along a nontrivial filter `l`, then `v_* = v^* = w` on `Ω` holds if and only if `w` is continuous on `Ω` and `v` converges uniformly to `w` on every compact subset `K ⊆ Ω`.
- `exists_halfRelaxedLimit_ne_and_continuous_witness`: nontrivial sharpness witness separating pointwise convergence from locally uniform convergence (where `v_* < v^*` at `0`).

**Literature-linked results**

- *theorem, exact match* — Semicontinuity of half-relaxed semilimits and characterization of locally uniform convergence on compact sets. (6 declarations; Barles & Perthame 1987; Bardi & Capuzzo-Dolcetta 1997; Rockafellar & Wets 1998)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Barles & Perthame 1987](https://doi.org/10.1051/m2an/1987210405571), *Discontinuous solutions of deterministic optimal stopping time problems*


### Katětov–Tong Insertion and Countable Semicontinuous Approximations

`PaperLib.Topology.Semicontinuity.KatetovTong` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/KatetovTong.lean) · 8 public theorems · 7 definitions · 912 lines

This module develops Tong's monotone-sandwich continuous insertion theorem on arbitrary topological spaces, the Katětov–Tong insertion theorem for upper and lower semicontinuous functions on normal spaces, and Tong's characterization of perfectly normal spaces via monotone sequences of continuous functions.

**Main results**

- `exists_continuous_between_of_antitone_monotone`: Tong's insertion theorem on an arbitrary topological space `X` for an antitone sequence `u : ℕ → C(X, ℝ)` and a monotone sequence `v : ℕ → C(X, ℝ)` satisfying `⨅ n, u n x ≤ ⨆ n, v n x` pointwise.
- `exists_continuous_Icc_between_of_antitone_monotone`, `exists_continuous_ereal_between_of_antitone_monotone`: `[0, 1]`-valued and `EReal`-valued forms of Tong's monotone-sandwich insertion theorem.
- `exists_continuous_Icc_between_of_normalSpace`, `exists_continuous_ereal_between_of_normalSpace`, `exists_continuous_between_of_normalSpace`: the Katětov–Tong insertion theorem on a `NormalSpace` for `[0, 1]`-valued, `EReal`-valued, and `ℝ`-valued upper and lower semicontinuous functions `g ≤ h`.
- `UpperSemicontinuous.exists_antitone_continuous_iInf_eq`, `LowerSemicontinuous.exists_monotone_continuous_iSup_eq`: Tong's monotone continuous approximation theorems for semicontinuous functions on a `PerfectlyNormalSpace`.

**Literature-linked results**

- *theorem, exact match* — Katětov-Tong continuous insertion theorem on normal spaces and Tong's monotone continuous approximation on perfectly normal spaces. (8 declarations; Katětov 1951; Tong 1952; Engelking 1989)

**Sources**: Engelking 1989, *General Topology*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Katětov 1951](https://doi.org/10.4064/fm-38-1-85-91), *On Real-Valued Functions in Topological Spaces*; [Tong 1952](https://doi.org/10.1215/s0012-7094-52-01928-5), *Some characterizations of normal and perfectly normal spaces*


### Half-Berge Semicontinuity, Cluster-Point Hausdorff Convergence, and Superlevel Continuity

`PaperLib.Topology.Semicontinuity.LevelSetHausdorff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/LevelSetHausdorff.lean) · 20 public theorems · 2 definitions · 613 lines

This module develops half-Berge semicontinuity and continuity for correspondence infima and compact suprema, singleton cluster-point Hausdorff convergence, Dyckerhoff (2016) Theorems 3.2, 4.4, and 4.5 on strict monotonicity and uniform Hausdorff continuity of superlevel sets, and nontrivial positive and negative witnesses on `Set.Icc (0 : ℝ) 1`.

**Main definitions**

- `Topology.IsStrictlyMonotoneLevels`: strict level-monotonicity condition `{x | α ≤ D x} = closure {x | α < D x}` for all `α ∈ Set.Ioo m M`.
- `Topology.flatPlateauIccZeroOne`: continuous piecewise-linear plateau function on `Set.Icc (0 : ℝ) 1` witnessing failure of `Topology.IsStrictlyMonotoneLevels`.

**Main results**

- `Topology.upperSemicontinuous_sInf_image_of_lowerHemicontinuous`, `Topology.lowerSemicontinuousAt_sInf_image_of_upperHemicontinuous`, `Topology.continuousAt_sInf_image_of_isContinuousCorrespondence`: half-Berge semicontinuity and continuity for correspondence infima.
- `Topology.continuousAt_iSup_of_continuousAt`, `Topology.mem_argmax_of_tendsto_of_continuousAt`: continuity of compact suprema and limit-point maximality of argmax sequences.
- `Metric.tendsto_hausdorffDist_singleton_of_forall_subset_nhds`, `Metric.tendsto_hausdorffDist_singleton_of_clusterPoints`: Hausdorff convergence to a singleton via neighborhood absorption and unique cluster points.
- `Metric.hausdorffDist_le_max_of_subset`, `Metric.tendsto_hausdorffDist_superlevel_of_isStrictlyMonotoneLevels`, `Metric.tendsto_uniform_hausdorffDist_superlevel`: sandwich bound, pointwise Hausdorff continuity of superlevel sets, and uniform Hausdorff convergence under uniform perturbations.
- `Topology.isStrictlyMonotoneLevels_coe_iccZeroOne`, `Topology.exists_isStrictlyMonotoneLevels_iccZeroOne`, `Topology.not_isStrictlyMonotoneLevels_flatPlateauIccZeroOne`, `Metric.tendsto_uniform_hausdorffDist_superlevel_coe_iccZeroOne`, `Metric.not_tendsto_hausdorffDist_superlevel_flatPlateauIccZeroOne`, `Topology.exists_not_isStrictlyMonotoneLevels_iccZeroOne`: sharp positive and negative witnesses on `Set.Icc (0 : ℝ) 1`.

**Literature-linked results**

- *theorem, exact match* — Half-Berge marginal infimum semicontinuity and Dyckerhoff Hausdorff convergence of superlevel sets under uniform convergence. (7 declarations; Dyckerhoff 2016; Aliprantis & Border 2006; Rockafellar & Wets 1998)

**Sources**: [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dyckerhoff 2016](https://doi.org/10.48550/arxiv.1611.08721), *Convergence of depths and depth-trimmed regions*


### Feasible Path Transfer Lower Semicontinuity, Maximum Theorems, and Product Correspondences

`PaperLib.Topology.Semicontinuity.MaximumTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/MaximumTheorem.lean) · 62 public theorems · 7 definitions · 1,160 lines

This module develops the topological theory of feasible path transfer lower semicontinuity (Tian–Zhou), the maximizing correspondence `MaximumTheorem.correspondenceArgmax`, the Tian–Zhou maximum theorem, Berge's maximum theorem, Aliprantis–Border product upper hemicontinuity (via Wallace's tube lemma on finite compact products), compactness of image unions of compact-valued upper hemicontinuous correspondences, and separation and non-vacuity witnesses.

**Main declarations**

- `MaximumTheorem.IsFeasiblePathTransferLscOn`, `MaximumTheorem.isFeasiblePathTransferLscOn_def`, `MaximumTheorem.isFeasiblePathTransferLscOn_iff`, `MaximumTheorem.IsFeasiblePathTransferLsc`, `MaximumTheorem.isFeasiblePathTransferLsc_def`, `MaximumTheorem.isFeasiblePathTransferLsc_iff`, `MaximumTheorem.isFeasiblePathTransferLscOn_univ_iff`, `MaximumTheorem.isFeasiblePathTransferLscOn_iff_mem_nhds`, `MaximumTheorem.isFeasiblePathTransferLscOn_iff_eventually`, `MaximumTheorem.isFeasiblePathTransferLscOn_iff_subtype`, `MaximumTheorem.IsFeasiblePathTransferLscOn.mono`, `MaximumTheorem.IsFeasiblePathTransferLsc.isFeasiblePathTransferLscOn`, `MaximumTheorem.IsFeasiblePathTransferLscOn.of_lowerHemicontinuousOn_of_lowerSemicontinuousOn`, `MaximumTheorem.IsFeasiblePathTransferLscOn.of_lowerHemicontinuousOn_of_lowerSemicontinuous`, `MaximumTheorem.IsFeasiblePathTransferLsc.of_lowerHemicontinuous_of_lowerSemicontinuous`: feasible path transfer lower semicontinuity on subsets and globally, its neighborhood and subtype characterizations, and sufficiency from classical lower hemicontinuity and lower semicontinuity.
- `MaximumTheorem.correspondenceArgmax`, `MaximumTheorem.correspondenceArgmax_def`, `MaximumTheorem.mem_correspondenceArgmax_iff`, `MaximumTheorem.correspondenceArgmax_subset`, `MaximumTheorem.correspondenceArgmax_empty`, `MaximumTheorem.convex_correspondenceArgmax_of_quasiconcaveOn_subset`, `MaximumTheorem.convex_correspondenceArgmax_of_quasiconcaveOn`, `MaximumTheorem.convex_correspondenceArgmax_of_quasiconcaveOn_univ`: the maximizing correspondence, its membership and empty-fiber API, and convexity under quasiconcavity.
- `MaximumTheorem.correspondenceArgmax_nonempty`, `MaximumTheorem.correspondenceArgmax_nonempty_of_upperSemicontinuous`, `MaximumTheorem.isCompact_correspondenceArgmax`, `MaximumTheorem.isCompact_correspondenceArgmax_of_upperSemicontinuous`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_of_feasiblePathTransferLscOn`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_of_upperSemicontinuous`, `MaximumTheorem.upperHemicontinuous_correspondenceArgmax_of_feasiblePathTransferLsc`: the Tian–Zhou maximum theorem (nonemptiness, compactness, and upper hemicontinuity of `MaximumTheorem.correspondenceArgmax`).
- `MaximumTheorem.upperHemicontinuous_correspondenceArgmax_of_continuous`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_of_continuousOn`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_of_continuous`, `MaximumTheorem.upperHemicontinuous_correspondenceArgmax_snd_of_continuous`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_snd_of_continuousOn`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_snd_of_continuous`: Berge's maximum theorem for continuous correspondences and jointly or single-variable continuous objectives.
- `UpperHemicontinuousOn.prod`, `UpperHemicontinuous.prod`, `UpperHemicontinuousOn.pi`, `UpperHemicontinuous.pi`, `UpperHemicontinuousOn.isCompact_biUnion`, `UpperHemicontinuous.isCompact_biUnion`: Aliprantis–Border product upper hemicontinuity for binary and arbitrary indexed products and compactness of image unions over compact domains.
- `MaximumTheorem.fptCounterexampleFun`, `MaximumTheorem.fptCounterexampleMap`, `MaximumTheorem.isFeasiblePathTransferLscOn_fptCounterexample`, `MaximumTheorem.not_lowerSemicontinuousWithinAt_fptCounterexampleFun_zero`, `MaximumTheorem.not_lowerSemicontinuousAt_fptCounterexampleFun_zero`, `MaximumTheorem.not_lowerHemicontinuousOn_fptCounterexampleMap`, `MaximumTheorem.tianZhouWitnessMap`, `MaximumTheorem.tianZhouWitnessFun`, `MaximumTheorem.upperHemicontinuousOn_tianZhouWitnessMap`, `MaximumTheorem.not_lowerHemicontinuousOn_tianZhouWitnessMap`, `MaximumTheorem.upperSemicontinuous_tianZhouWitnessFun`, `MaximumTheorem.not_lowerSemicontinuousAt_tianZhouWitnessFun_zero`, `MaximumTheorem.isFeasiblePathTransferLscOn_tianZhouWitness`, `MaximumTheorem.correspondenceArgmax_tianZhouWitness_eq`, `MaximumTheorem.upperHemicontinuousOn_correspondenceArgmax_tianZhouWitness`: separation counterexample and concrete nontrivial non-vacuity witness on `[0, 1]`.

**Literature-linked results**

- *theorem, exact match* — Tian-Zhou generalized maximum theorem under feasible path transfer lsc and Aliprantis-Border product upper hemicontinuity. (9 declarations; Tian & Zhou 1995; Aliprantis & Border 2006; Berge 1997)

**Sources**: [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; Berge 1997, *Topological Spaces*; [Tian & Zhou 1995](https://doi.org/10.1016/0304-4068(94)00687-6), *Transfer continuities, generalizations of the Weierstrass and maximum theorems: A full characterization*


### Parametric Compact Suprema and Penalized Obstacle Semicontinuity

`PaperLib.Topology.Semicontinuity.ObstaclePenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/ObstaclePenalty.lean) · 19 public theorems · 0 definitions · 276 lines

This module establishes two complementary semicontinuity principles for variational suprema and obstacle comparison functionals:

1. **Parametric suprema over compact product factors**: dualizing `TauCeti.Topology.Semicontinuity.CompactInfimum` into any conditionally complete linear order, an upper semicontinuous function on a nonempty compact space attains its supremum and satisfies the strict upper-bound characterization `⨆ x, f x < b ↔ ∀ x, f x < b`, while the partial supremum `y ↦ ⨆ x, f (x, y)` over a compact first factor preserves joint upper semicontinuity and (in an order topology) joint continuity.
2. **Penalized obstacle functionals and jump-discontinuity attainment**: nonnegative scalar multiples preserve lower and upper semicontinuity on subsets of `ℝ`-valued functions, truncated affine-scaled obstacle terms `x ↦ max (-B) (μ * (g x + φ x))` are lower semicontinuous, and penalized couplings `x ↦ f x - max (-B) (μ * (g x + φ x)) - ψ x` are upper semicontinuous and attain their maxima on nonempty compact sets. Concrete instantiations on `Set.Icc (-1 : ℝ) 1` with `indUpperPos` attain their unique global maximum `2` at the jump discontinuity `0`.

**Main declarations**

- `UpperSemicontinuous.exists_iSup_eq`: on a nonempty compact space, an upper semicontinuous function into a conditionally complete linear order attains its supremum.
- `UpperSemicontinuous.ciSup_lt_iff`: on a nonempty compact space, a strict upper bound holds for the supremum of an upper semicontinuous function if and only if it holds pointwise.
- `UpperSemicontinuous.iSup_of_compactSpace`: the partial supremum `y ↦ ⨆ x, f (x, y)` of a jointly upper semicontinuous function over a compact first factor is upper semicontinuous.
- `Continuous.iSup_of_compactSpace`: the partial supremum `y ↦ ⨆ x, f (x, y)` of a jointly continuous function into an order topology over a compact first factor is continuous.
- `lowerSemicontinuousOn_const_mul_of_nonneg`, `upperSemicontinuousOn_const_mul_of_nonneg`: nonnegative scalar multiplication preserves lower and upper semicontinuity on subsets.
- `lowerSemicontinuousOn_max_const_mul`: lower semicontinuity of the truncated affine-scaled obstacle functional `x ↦ max (-B) (μ * (g x + φ x))`.
- `upperSemicontinuousOn_sub_max_const_mul_of_continuousOn`, `upperSemicontinuousOn_sub_max_const_mul`, `exists_isMaxOn_sub_max_const_mul`: upper semicontinuity and compact maximum attainment for `x ↦ f x - max (-B) (μ * (g x + φ x)) - ψ x`.
- `upperSemicontinuousOn_indUpperPos_sub_max_neg_indUpperPos`, `exists_isMaxOn_indUpperPos_sub_max_neg_indUpperPos`, `indUpperPos_sub_max_neg_indUpperPos_zero`, `indUpperPos_sub_max_neg_indUpperPos_lt_two_of_ne_zero`, `indUpperPos_sub_max_neg_indUpperPos_lt_of_ne_zero`, `isMaxOn_indUpperPos_sub_max_neg_indUpperPos_zero`, `isGreatest_image_indUpperPos_sub_max_neg_indUpperPos`, `isMaxOn_indUpperPos_sub_max_neg_indUpperPos_iff`, `existsUnique_isMaxOn_indUpperPos_sub_max_neg_indUpperPos`: concrete discontinuous step-function instantiation on `Set.Icc (-1 : ℝ) 1` attaining its unique maximum `2` at `0`.

**Literature-linked results**

- *theorem, close match* — Compact attainment of upper semicontinuous suprema and penalized obstacle semicontinuity and maximization. (7 declarations; Rockafellar & Wets 1998; Bardi & Capuzzo-Dolcetta 1997)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*


### Pseudo-Continuous Functions, Extreme Value Attainment, and Cotrina's Berge Theorems

`PaperLib.Topology.Semicontinuity.Pseudocontinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/Pseudocontinuity.lean) · 164 public theorems · 12 definitions · 1,391 lines

This module develops the topological and variational theory of upper, lower, and two-sided pseudo-continuous real-valued functions in the sense of Morgan and Scalzo (*J. Math. Econ.* **43** (2007), 174–183) and Cotrina (*Minimax Theory Appl.* **7** (2022), 267–282).

**Main declarations**

- `IsUpperPseudocontinuousAt`, `IsUpperPseudocontinuousOn`, `IsUpperPseudocontinuous`, `IsLowerPseudocontinuousAt`, `IsLowerPseudocontinuousOn`, `IsLowerPseudocontinuous`, `IsPseudocontinuousAt`, `IsPseudocontinuousOn`, `IsPseudocontinuous`: pointwise, relative, and global upper, lower, and two-sided pseudo-continuity for `f : X → ℝ`.
- `isUpperPseudocontinuous_domRestrict_iff`, `isLowerPseudocontinuous_domRestrict_iff`, `isPseudocontinuous_domRestrict_iff`, `IsUpperPseudocontinuous.comp_continuous`, `IsLowerPseudocontinuous.comp_continuous`, `IsPseudocontinuous.comp_continuous`, `StrictMono.comp_isPseudocontinuous`, `isUpperPseudocontinuous_iff_isOpen_lt`, `isUpperPseudocontinuous_iff_isClosed_le`, `isLowerPseudocontinuous_iff_isOpen_gt`, `isLowerPseudocontinuous_iff_isClosed_le`: subspace restriction, continuous precomposition, strictly monotone postcomposition, and range-indexed level-set characterizations.
- `isPseudocontinuous_iff_exists_nhds_lt`, `isPseudocontinuousOn_iff_exists_nhdsWithin_lt`: Morgan--Scalzo pairwise neighborhood separation characterization of pseudo-continuity.
- `UpperSemicontinuous.isUpperPseudocontinuous`, `LowerSemicontinuous.isLowerPseudocontinuous`, `Continuous.isPseudocontinuous`, `morganScalzoStep`, `isPseudocontinuous_morganScalzoStep`, `not_upperSemicontinuousAt_morganScalzoStep_zero`, `not_upperSemicontinuous_morganScalzoStep`, `exists_isPseudocontinuous_not_upperSemicontinuous`: classical bridges and the Morgan--Scalzo discontinuous step-function strictness witness.
- `IsLowerPseudocontinuousOn.isCompact_argmin`, `IsLowerPseudocontinuousOn.exists_isMinOn`, `IsLowerPseudocontinuous.exists_isMinOn`, `IsUpperPseudocontinuousOn.isCompact_argmax`, `IsUpperPseudocontinuousOn.exists_isMaxOn`, `IsUpperPseudocontinuous.exists_isMaxOn`: Hausdorff-free Weierstrass extreme value attainment and compactness of extremizer sets.
- `IsCompact.biUnion_of_upperHemicontinuousOn`, `IsCompact.iUnion_of_upperHemicontinuous`: compactness of the image of a compact set under an upper hemicontinuous compact-valued correspondence without separation axioms.
- `pseudocontinuousArgmin`, `pseudocontinuousArgmax`, `convex_pseudocontinuousArgmin`, `convex_pseudocontinuousArgmax`, `nonempty_pseudocontinuousArgmin`, `isCompact_pseudocontinuousArgmin`, `upperHemicontinuousOn_pseudocontinuousArgmin`, `upperHemicontinuous_pseudocontinuousArgmin`, `nonempty_pseudocontinuousArgmax`, `isCompact_pseudocontinuousArgmax`, `upperHemicontinuousOn_pseudocontinuousArgmax`, `upperHemicontinuous_pseudocontinuousArgmax`: Cotrina's pseudo-continuous Berge minimum and maximum theorems (and concrete discontinuous step-function instantiations).

**Literature-linked results**

- *theorem, exact match* — Open-level characterizations, extreme value attainment, and Cotrina's Berge theorem for pseudo-continuous functions. (8 declarations; Morgan & Scalzo 2007; Cotrina 2022; Aliprantis & Border 2006)

**Sources**: [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; Berge 1997, *Topological Spaces*; [Morgan & Scalzo 2007](https://doi.org/10.1016/j.jmateco.2006.10.004), *Pseudocontinuous functions and existence of Nash equilibria*; [Cotrina 2022](https://doi.org/10.48550/arxiv.2201.03507), *Remarks on Pseudo-continuity*


### Quasi-Continuous Correspondences and Čoban–Kenderov–Revalski Generic Upper Semicontinuity

`PaperLib.Topology.Semicontinuity.QuasiContinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/QuasiContinuous.lean) · 49 public theorems · 4 definitions · 939 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module develops quasi-continuous set-valued maps (`PaperLib.SetValuedMap.IsQuasiContinuous`), subspace openness (`PaperLib.SetValuedMap.IsOpenIntoSubspace`), the closed-graph property of compact-valued upper hemicontinuous correspondences (`PaperLib.UpperHemicontinuous.isClosed_graph`), and the Čoban–Kenderov–Revalski generic single-valuedness, compact-valuedness, and upper hemicontinuity theorems on Baire spaces (`PaperLib.SetValuedMap.exists_isGδ_dense_singleton_upperHemicontinuousAt` and `PaperLib.SetValuedMap.exists_isGδ_dense_isCompact_upperHemicontinuousAt_of_isGδ_stoneCechUnit`), together with Čech-completeness sufficient conditions for locally compact and completely metrizable subspaces, multi-valued positive witnesses on `ℝ`, and a rational-fiber sharpness counterexample over `ℚ`.

**Main definitions**

- `PaperLib.SetValuedMap.IsQuasiContinuous`: quasi-continuity of a correspondence `Φ : Z → Set T`.
- `PaperLib.SetValuedMap.IsOpenIntoSubspace`: openness of a correspondence `Φ : Z → Set T` into a subspace `G ⊆ T`.
- `PaperLib.SetValuedMap.signJumpCorrespondence`: multi-valued sign-jump correspondence on `ℝ`.
- `PaperLib.SetValuedMap.ratFibers`: rational-fiber correspondence `ℝ → Set ℚ`.

**Main results**

- `PaperLib.SetValuedMap.isQuasiContinuous_of_prod_open`, `PaperLib.Continuous.isQuasiContinuous_singleton`: product-rectangle reduction for quasi-continuity and continuous singleton correspondences.
- `PaperLib.SetValuedMap.isOpenIntoSubspace_of_forall_mem_exists_open`, `PaperLib.SetValuedMap.isOpenIntoSubspace_of_prod_open`, `PaperLib.IsOpenMap.isOpenIntoSubspace_singleton`: ambient-neighborhood, product-rectangle, and open-map criteria for subspace openness.
- `PaperLib.UpperHemicontinuous.isClosed_graph`: closed-graph lemma for compact-valued upper hemicontinuous correspondences into Hausdorff spaces.
- `PaperLib.SetValuedMap.exists_isGδ_dense_singleton_upperHemicontinuousAt`: Čoban–Kenderov–Revalski generic single-valuedness and upper hemicontinuity on a dense `Gδ` subset of a Baire domain when the target subspace `G` admits a dense completely metrizable subset.
- `PaperLib.SetValuedMap.isGδ_range_stoneCechUnit_of_locallyCompactSpace`, `PaperLib.SetValuedMap.isGδ_range_stoneCechUnit_of_isCompletelyMetrizableSpace`: Čech-completeness of locally compact Tychonoff and completely metrizable spaces.
- `PaperLib.SetValuedMap.exists_isGδ_dense_isCompact_upperHemicontinuousAt_of_isGδ_stoneCechUnit`, `PaperLib.SetValuedMap.exists_isGδ_dense_isCompact_upperHemicontinuousAt_of_locallyCompactSpace`: Čoban–Kenderov–Revalski generic nonempty compact-valuedness and upper hemicontinuity on a dense `Gδ` subset of a Baire domain.
- `PaperLib.SetValuedMap.not_exists_isGδ_dense_subset_dom_ratFibers`, `PaperLib.SetValuedMap.not_exists_dense_isCompletelyMetrizableSpace_rat`, `PaperLib.SetValuedMap.not_exists_dense_isGδ_stoneCechUnit_rat`: rational-fiber sharpness counterexamples refuting both generic theorems without target completeness.

**Literature-linked results**

- *theorem, exact match* — Čoban-Kenderov-Revalski generic single-valuedness and upper hemicontinuity theorems on dense G_delta sets. (5 declarations; Čoban, Kenderov & Revalski 1989; Kempisty 1932; Holá, Holý & Moors 2021; Beer 1988)

**Sources**: [Holá, Holý & Moors 2021](https://doi.org/10.1515/9783110750188), *USCO and Quasicontinuous Mappings*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical Descriptive Set Theory*; [Čoban, Kenderov & Revalski 1989](https://doi.org/10.1112/s0025579300013152), *Generic well-posedness of optimization problems in topological spaces*; [Kempisty 1932](https://doi.org/10.4064/fm-19-1-184-197), *Sur les fonctions quasicontinues*; [Beer 1988](https://doi.org/10.1016/0362-546x(88)90020-x), *On a generic optimization theorem of Petar Kenderov*


### Set-Valued Mappings: Closed Graphs, Local Boundedness, and Connected Images

`PaperLib.Topology.Semicontinuity.SetValued.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/SetValued/Basic.lean) · 40 public theorems · 10 definitions · 607 lines

This module develops foundational topological APIs for set-valued mappings (correspondences) `S : X → Set Y` restricted to a subset `A : Set X`:

- **Core operations (`PaperLib.SetValued`)**: effective domain `PaperLib.SetValued.domOn`, subset image `PaperLib.SetValued.imageOn`, restricted graph `PaperLib.SetValued.graphOn`, inverse mapping `PaperLib.SetValued.invOn`, and lower inverse image `PaperLib.SetValued.preimageOn`, together with characterization lemmas and closed-graph / closed-value properties.
- **Local boundedness and upper hemicontinuity**: `PaperLib.SetValued.IsLocallyBoundedWithinAt` and `PaperLib.SetValued.IsLocallyBoundedOn`, together with the closed-graph criterion `PaperLib.SetValued.upperHemicontinuousWithinAt_of_isClosed_graphOn` (Auslender–Teboulle Theorem 1.4.1): on a first-countable space `X` and proper metric space `Y`, a set-valued mapping with closed graph over `A` that is locally bounded at `x₀ ∈ A` within `A` is upper hemicontinuous at `x₀` within `A`.
- **Connectedness of images**: `PaperLib.SetValued.isPreconnected_imageOn` and `PaperLib.SetValued.isConnected_imageOn` (Naccache 1978, Warburton 1983, Hiriart-Urruty 1985): if `domOn A S` is (pre)connected, `S` has (pre)connected values on `domOn A S`, and `S` is upper hemicontinuous on `domOn A S`, then `imageOn A S` is (pre)connected.

**Main definitions**

- `PaperLib.SetValued.domOn`, `PaperLib.SetValued.imageOn`, `PaperLib.SetValued.graphOn`, `PaperLib.SetValued.invOn`, `PaperLib.SetValued.preimageOn`.
- `PaperLib.SetValued.IsLocallyBoundedWithinAt`, `PaperLib.SetValued.IsLocallyBoundedOn`.
- `PaperLib.SetValued.intervalShiftMap`, `PaperLib.SetValued.reciprocalZeroMap`, `PaperLib.SetValued.doubletonMap`.

**Main results**

- `PaperLib.SetValued.imageOn_domOn`, `PaperLib.SetValued.isClosed_apply_of_isClosed_graphOn`, `PaperLib.SetValued.isClosed_graphOn_invOn`.
- `PaperLib.SetValued.isLocallyBoundedWithinAt_of_isBounded_imageOn`, `PaperLib.SetValued.upperHemicontinuousWithinAt_of_isClosed_graphOn`, `PaperLib.SetValued.upperHemicontinuousOn_of_isClosed_graphOn`.
- `PaperLib.SetValued.isPreconnected_imageOn`, `PaperLib.SetValued.isConnected_imageOn`.
- `PaperLib.SetValued.exists_nontrivial_closedGraph_locallyBounded_connectedImage`, `PaperLib.SetValued.exists_closedGraph_not_upperHemicontinuousAt`, `PaperLib.SetValued.exists_upperHemicontinuous_disconnected_imageOn`.

**Literature-linked results**

- *theorem, exact match* — Auslender-Teboulle closed-graph upper hemicontinuity criterion under local boundedness into a proper metric space, connectedness of images of connected sets under upper hemicontinuous connected-valued correspondences, and the unbounded reciprocal counterexample t ↦ {1/t}. (5 declarations; Auslender & Teboulle 2003; Aubin & Frankowska 2009)

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Auslender & Teboulle 2003](https://doi.org/10.1007/b97594), *Asymptotic Cones and Functions in Optimization and Variational Inequalities*; [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Rockafellar 1969](https://doi.org/10.1307/mmj/1029000324), *Local boundedness of nonlinear, monotone operators.*


### Sequential/Metric Hemicontinuity and Berge's Maximum Theorem

`PaperLib.Topology.Semicontinuity.SetValued.BergeMaximum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/SetValued/BergeMaximum.lean) · 37 public theorems · 2 definitions · 1,078 lines

Flags: 1 formalization caveat

This module develops sequential and metric characterizations of lower and upper hemicontinuity together with Berge's Maximum Theorem (Aliprantis–Border Theorem 17.31) and continuous selection theorems for strictly quasiconvex and strictly convex parametric objectives:

- **Sequential and metric characterizations of hemicontinuity**:
- `PaperLib.SetValued.lowerHemicontinuousWithinAt_iff_seq`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_iff_seq_of_nonempty`, `PaperLib.SetValued.lowerHemicontinuousAt_iff_seq`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_iff_metric`, `PaperLib.SetValued.lowerHemicontinuousAt_iff_metric`.
- Compact-valued characterizations `PaperLib.SetValued.upperHemicontinuousWithinAt_iff_seq_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousAt_iff_seq_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousWithinAt_iff_metric_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousAt_iff_metric_of_isCompact`.
- **Value function and minimizer correspondence**: `PaperLib.SetValued.valueOn` and `PaperLib.SetValued.minimizersOn`, with membership characterizations, attainment (`PaperLib.SetValued.nonempty_minimizersOn_of_isCompact`), and compactness/closedness of optimal sets (`PaperLib.SetValued.isCompact_minimizersOn_of_isCompact`, `PaperLib.SetValued.isClosed_minimizersOn_of_isClosed`).
- **Berge's Maximum Theorem**:
- Lower semicontinuity of the optimal value under upper hemicontinuity and compact values (`PaperLib.SetValued.lowerSemicontinuousWithinAt_valueOn_of_upperHemicontinuousWithinAt`), upper semicontinuity of the optimal value under lower hemicontinuity (`PaperLib.SetValued.upperSemicontinuousWithinAt_valueOn_of_lowerHemicontinuousWithinAt`), and joint continuity (`PaperLib.SetValued.continuousWithinAt_valueOn_of_continuousWithinAt`, `PaperLib.SetValued.continuousOn_valueOn`).
- Upper hemicontinuity of the minimizer correspondence (`PaperLib.SetValued.upperHemicontinuousWithinAt_minimizersOn`, `PaperLib.SetValued.upperHemicontinuousOn_minimizersOn`).
- Continuity of unique minimizer selectors (`PaperLib.SetValued.continuousWithinAt_selector_of_subsingleton_minimizersOn`, `PaperLib.SetValued.continuousOn_selector_of_subsingleton_minimizersOn`) and specializations to strictly quasiconvex and strictly convex objectives (`PaperLib.SetValued.continuousWithinAt_selector_of_strictQuasiconvexOn`, `PaperLib.SetValued.continuousOn_selector_of_strictQuasiconvexOn`, `PaperLib.SetValued.continuousWithinAt_selector_of_strictConvexOn`, `PaperLib.SetValued.continuousOn_selector_of_strictConvexOn`).

**Main definitions**

- `PaperLib.SetValued.valueOn`, `PaperLib.SetValued.minimizersOn`.

**Main results**

- `PaperLib.SetValued.lowerHemicontinuousWithinAt_iff_seq`, `PaperLib.SetValued.lowerHemicontinuousAt_iff_seq`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_iff_metric`, `PaperLib.SetValued.upperHemicontinuousWithinAt_iff_seq_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousWithinAt_iff_metric_of_isCompact`.
- `PaperLib.SetValued.nonempty_minimizersOn_of_isCompact`, `PaperLib.SetValued.isCompact_minimizersOn_of_isCompact`.
- `PaperLib.SetValued.lowerSemicontinuousWithinAt_valueOn_of_upperHemicontinuousWithinAt`, `PaperLib.SetValued.upperSemicontinuousWithinAt_valueOn_of_lowerHemicontinuousWithinAt`, `PaperLib.SetValued.continuousWithinAt_valueOn_of_continuousWithinAt`, `PaperLib.SetValued.continuousOn_valueOn`, `PaperLib.SetValued.upperHemicontinuousWithinAt_minimizersOn`, `PaperLib.SetValued.upperHemicontinuousOn_minimizersOn`.
- `PaperLib.SetValued.continuousWithinAt_selector_of_subsingleton_minimizersOn`, `PaperLib.SetValued.continuousOn_selector_of_subsingleton_minimizersOn`, `PaperLib.SetValued.continuousWithinAt_selector_of_strictQuasiconvexOn`, `PaperLib.SetValued.continuousOn_selector_of_strictQuasiconvexOn`, `PaperLib.SetValued.continuousWithinAt_selector_of_strictConvexOn`, `PaperLib.SetValued.continuousOn_selector_of_strictConvexOn`.

**Literature-linked results**

- *theorem, exact match* — Sequential characterizations of lower and compact-valued upper hemicontinuity, Berge's Maximum Theorem (continuity of valueOn and compact-valued upper hemicontinuity of minimizersOn), and continuity of unique minimizer selectors under strict (quasi)convexity. (6 declarations; Aliprantis & Border 2014; Aubin & Frankowska 2009)

**Sources**: [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*; [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*


### Closed-Graph Upper Hemicontinuity under Compact Range and Compact Images

`PaperLib.Topology.Semicontinuity.SetValued.CompactRange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/SetValued/CompactRange.lean) · 14 public theorems · 2 definitions · 421 lines

This module establishes the compact-range closed-graph upper hemicontinuity theorems for set-valued mappings `S : X → Set Y` between general topological spaces (Berge, *Topological Spaces*, Chapter VI, §1; Aubin–Frankowska, *Set-Valued Analysis*, Proposition 1.4.8), together with compact-image preservation (Aubin–Frankowska, Proposition 1.4.9) and non-proper metric-space witnesses:

- **Compact-range closed-graph theorems**: `PaperLib.SetValued.upperHemicontinuousWithinAt_of_isClosed_graphOn_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousAt_of_isClosed_graphOn_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousOn_of_isClosed_graphOn_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousOn_of_isClosed_graphOn_of_subset_isCompact`, and `PaperLib.SetValued.upperHemicontinuous_of_isClosed_graphOn_of_subset_isCompact` deduce upper hemicontinuity from closedness of `graphOn A S` and compactness of an enclosing set `K ⊆ Y`, requiring zero metric, properness, countability, or separation hypotheses on `X` or `Y`.
- **Compact fibers and compact-image preservation**: `PaperLib.SetValued.isCompact_apply_of_isClosed_graphOn_of_subset_isCompact` and `PaperLib.SetValued.isCompact_imageOn_of_upperHemicontinuousOn` show that closed-graph compact-range correspondences have compact fibers and that upper hemicontinuous compact-valued correspondences preserve compact sets.
- **Sharpness witnesses on `Set.Ioi (0 : ℝ)`**: `PaperLib.SetValued.not_properSpace_Ioi`, `PaperLib.SetValued.compactRangeIntervalMap`, `PaperLib.SetValued.boundedNonCompactMap`, `PaperLib.SetValued.exists_nonProper_closedGraph_compactRange_upperHemicontinuous`, and `PaperLib.SetValued.exists_closedGraph_bounded_not_upperHemicontinuousAt` exhibit a genuinely set-valued compact-range correspondence into the non-proper metric space `(0, ∞)` and prove that global metric boundedness with closed graph and nonempty compact fibers does not suffice for upper hemicontinuity when `Y` is not proper.

**Main definitions**

- `PaperLib.SetValued.compactRangeIntervalMap`, `PaperLib.SetValued.boundedNonCompactMap`.

**Main results**

- `PaperLib.SetValued.upperHemicontinuousWithinAt_of_isClosed_graphOn_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousAt_of_isClosed_graphOn_of_isCompact`, `PaperLib.SetValued.upperHemicontinuousOn_of_isClosed_graphOn_of_isCompact`.
- `PaperLib.SetValued.upperHemicontinuousOn_of_isClosed_graphOn_of_subset_isCompact`, `PaperLib.SetValued.upperHemicontinuous_of_isClosed_graphOn_of_subset_isCompact`, `PaperLib.SetValued.isCompact_apply_of_isClosed_graphOn_of_subset_isCompact`.
- `PaperLib.SetValued.isCompact_imageOn_of_upperHemicontinuousOn`.
- `PaperLib.SetValued.not_properSpace_Ioi`, `PaperLib.SetValued.exists_nonProper_closedGraph_compactRange_upperHemicontinuous`, `PaperLib.SetValued.exists_closedGraph_bounded_not_upperHemicontinuousAt`.

**Literature-linked results**

- *theorem, exact match* — Berge / Aubin-Frankowska compact-range closed-graph theorem for upper hemicontinuity, preservation of compact images by compact-valued upper hemicontinuous correspondences, and non-proper bounded counterexample. (5 declarations; Aubin & Frankowska 2009; Aliprantis & Border 2014)

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Aliprantis & Border 2014](https://doi.org/10.1007/978-3-662-03961-8), *Infinite Dimensional Analysis: A Hitchhiker's Guide*


### Set-Valued Intersections, Lechicki–Spakowski Theorem, and Parametric Constraint Mappings

`PaperLib.Topology.Semicontinuity.SetValued.ConstraintMaps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/SetValued/ConstraintMaps.lean) · 37 public theorems · 7 definitions · 1,459 lines

This module develops intersection permanence for upper and lower hemicontinuity together with feasibility stability for parametric inequality constraint mappings:

- **Upper hemicontinuity of intersections**:
- `PaperLib.SetValued.upperHemicontinuousWithinAt_inter_of_isClosed` and `PaperLib.SetValued.upperHemicontinuousWithinAt_biInter_of_isClosed`: in a normal space, finite intersections of upper hemicontinuous correspondences with closed values at `x₀` remain upper hemicontinuous at `x₀` within `A`.
- `PaperLib.SetValued.upperHemicontinuousWithinAt_inter_of_isCompact_of_isClosed_graphOn` and `PaperLib.SetValued.upperHemicontinuousWithinAt_inter_of_isClosed_graphOn_of_isCompact`: if `U₁` is upper hemicontinuous at `x₀` within `A` with compact value `U₁ x₀` and `graphOn A U₂` is closed in `X × Y`, then `x ↦ U₁ x ∩ U₂ x` is upper hemicontinuous at `x₀` within `A`.
- **Lechicki–Spakowski intersection theorem for lower hemicontinuity (1985, Theorem B)**:
- Pointwise and uniform local convexity predicates `PaperLib.SetValued.IsLocallyConvex` and `PaperLib.SetValued.IsLocallyConvexWithinAt`, together with the clopenness accessibility lemma `PaperLib.SetValued.IsLocallyConvex.subset_closure_interior_of_isConnected`.
- Multilinear barycentric cube interpolation and Brouwer-degree perturbation covering, yielding `PaperLib.SetValued.lowerHemicontinuousWithinAt_biInter_of_locallyConvex` and `PaperLib.SetValued.lowerHemicontinuousWithinAt_biInter_of_convex`: in a finite-dimensional real normed space `E`, finite intersections of lower hemicontinuous correspondences with convex (or locally convex with connected intersection) values near `x₀` within `A` whose intersection at `x₀` has nonempty interior are lower hemicontinuous at `x₀` within `A`.
- **Parametric inequality constraint mappings (Still Lemmas 5.2 and 5.7)**:
- `PaperLib.SetValued.ineqConstraintSet` and `PaperLib.SetValued.scalarIneqSet`, with membership, closedness, and convexity APIs.
- **Upper hemicontinuity and local boundedness (Still Lemma 5.7)**: `PaperLib.SetValued.isLocallyBoundedWithinAt_ineqConstraintSet`, `PaperLib.SetValued.upperHemicontinuousWithinAt_ineqConstraintSet`, and `PaperLib.SetValued.upperHemicontinuousWithinAt_scalarIneqSet`.
- **Lower hemicontinuity and interior feasibility under strict feasibility (Still Lemma 5.2)**: `PaperLib.SetValued.nonempty_interior_ineqConstraintSet`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_ineqConstraintSet`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_scalarIneqSet`, and `PaperLib.SetValued.eventually_nonempty_and_isCompact_ineqConstraintSet`.
- **Sharpness counterexamples**:
- `PaperLib.SetValued.exists_nonconvex_escapingRay_not_upperHemicontinuousAt` (`g(x, u) = (u^2 - 1)(1 - xu)` with escaping ray `[x⁻¹, ∞)` showing convexity cannot be omitted in Still Lemma 5.7).
- `PaperLib.SetValued.exists_convex_compact_nonemptyInterior_not_lowerHemicontinuousAt` (explicit continuous `g : ℝ × ℝ → ℝ` with compact convex nonempty-interior sublevel sets `[0, 2]` at `0` and `[1, 2]` for `x ≠ 0` failing `LowerHemicontinuousAt` at `0` when strict feasibility fails).
- `PaperLib.SetValued.exists_locallyConvex_disconnected_inter_not_lowerHemicontinuousAt` (showing connectedness/accessibility of the intersection at `x₀` is essential in the locally convex case).

**Main definitions**

- `PaperLib.SetValued.IsLocallyConvex`, `PaperLib.SetValued.IsLocallyConvexWithinAt`.
- `PaperLib.SetValued.ineqConstraintSet`, `PaperLib.SetValued.scalarIneqSet`.

**Main results**

- `PaperLib.SetValued.upperHemicontinuousWithinAt_inter_of_isClosed`, `PaperLib.SetValued.upperHemicontinuousWithinAt_biInter_of_isClosed`, `PaperLib.SetValued.upperHemicontinuousWithinAt_inter_of_isCompact_of_isClosed_graphOn`.
- `PaperLib.SetValued.isLocallyConvex_of_convex`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_biInter_of_convex`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_biInter_of_locallyConvex`.
- `PaperLib.SetValued.isLocallyBoundedWithinAt_ineqConstraintSet`, `PaperLib.SetValued.upperHemicontinuousWithinAt_ineqConstraintSet`, `PaperLib.SetValued.nonempty_interior_ineqConstraintSet`, `PaperLib.SetValued.lowerHemicontinuousWithinAt_ineqConstraintSet`.
- `PaperLib.SetValued.exists_nonconvex_escapingRay_not_upperHemicontinuousAt`, `PaperLib.SetValued.exists_convex_compact_nonemptyInterior_not_lowerHemicontinuousAt`, `PaperLib.SetValued.exists_locallyConvex_disconnected_inter_not_lowerHemicontinuousAt`.

**Literature-linked results**

- *theorem, exact match* — Closed/compact-graph intersection theorems for upper hemicontinuity, the Lechicki-Spakowski (1985) lower-hemicontinuous intersection theorem under local convexity and interior-closure regularity, and upper/lower hemicontinuity of Slater-regular convex inequality constraint mappings. (5 declarations; Lechicki & Spakowski 1985; Aubin & Frankowska 2009; Auslender & Teboulle 2003)

**Sources**: [Aubin & Frankowska 2009](https://doi.org/10.1007/978-0-8176-4848-0), *Set-Valued Analysis*; [Auslender & Teboulle 2003](https://doi.org/10.1007/b97594), *Asymptotic Cones and Functions in Optimization and Variational Inequalities*; [Lechicki & Spakowski 1985](https://doi.org/10.1090/s0002-9939-1985-0796459-2), *A Note on Intersection of Lower Semicontinuous Multifunctions*


### Half-Line Indicators and Semicontinuous Sign Envelopes

`PaperLib.Topology.Semicontinuity.SignEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/SignEnvelope.lean) · 96 public theorems · 6 definitions · 590 lines

This module defines the four half-line indicator functions on `ℝ` (`indUpperPos`, `indUpperNeg`, `indLowerPos`, `indLowerNeg`) together with the upper and lower semicontinuous sign envelopes `signStar` and `signLower`. It develops their evaluation rules, binary range characterizations, partition-of-unity and difference identities, reflection dualities, pointwise order and absolute-value bounds, global upper and lower semicontinuity on `ℝ`, and complete discontinuity witnesses for all six functions and their negations at `0` within `Set.Icc (-1 : ℝ) 1`, on `Set.Icc (-1 : ℝ) 1`, and on `ℝ`.

**Main declarations**

- `indUpperPos`, `indUpperNeg`, `indLowerPos`, `indLowerNeg`: indicators of `[0, ∞)`, `(-∞, 0)`, `(0, ∞)`, and `(-∞, 0]` on `ℝ`.
- `signStar`, `signLower`: upper and lower semicontinuous sign envelopes on `ℝ`, taking values `1` and `-1` with `signLower 0 = -1 < 1 = signStar 0` and agreeing away from `0`.
- `indUpperPos_eq_zero_or_one`, `indUpperNeg_eq_zero_or_one`, `indLowerPos_eq_zero_or_one`, `indLowerNeg_eq_zero_or_one`, `signStar_eq_neg_one_or_one`, `signLower_eq_neg_one_or_one`: binary `{0, 1}` and `{-1, 1}` value characterizations.
- `indUpperPos_add_indUpperNeg`, `indLowerPos_add_indLowerNeg`, `indUpperPos_sub_indUpperNeg`, `indLowerPos_sub_indLowerNeg`: complementary indicator sums and sign-envelope difference decompositions.
- `indUpperPos_neg`, `indLowerNeg_neg`, `indUpperNeg_neg`, `indLowerPos_neg`, `signStar_neg`, `signLower_neg`: reflection dualities under `s ↦ -s`.
- `upperSemicontinuous_indUpperPos`, `lowerSemicontinuous_indUpperNeg`, `lowerSemicontinuous_indLowerPos`, `upperSemicontinuous_indLowerNeg`, `upperSemicontinuous_signStar`, `lowerSemicontinuous_signLower`, `lowerSemicontinuous_neg_indUpperPos`: global semicontinuity on `ℝ`.
- `not_continuousWithinAt_indUpperPos_zero`, `not_continuousWithinAt_indUpperNeg_zero`, `not_continuousWithinAt_indLowerPos_zero`, `not_continuousWithinAt_indLowerNeg_zero`, `not_continuousWithinAt_signStar_zero`, `not_continuousWithinAt_signLower_zero` (together with negated, `ContinuousOn (Set.Icc (-1 : ℝ) 1)`, and global `Continuous` counterparts): complete discontinuity witnesses for all six functions and their negations.

**Literature-linked results**

- *theorem, close match* — Upper and lower semicontinuity, partition identities, and discontinuity at 0 of sign envelopes. (10 declarations; Rockafellar & Wets 1998; Bourbaki 1966)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Bourbaki 1966](https://zbmath.org/?q=an%3A0301.54001), *Elements of mathematics. General topology. Part 1*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*


### Strongly Lower Semicontinuous Functions and Mollifier Epi-Convergence

`PaperLib.Topology.Semicontinuity.StrongLscMollifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/StrongLscMollifier.lean) · 58 public theorems · 5 definitions · 863 lines

Flags: 1 formalization caveat

Following Ermoliev, Norkin, and Wets (1995), a real-valued function $f : E \to \mathbb{R}$ is *strongly lower semicontinuous* at $x$ if it is lower semicontinuous at $x$ and $f(x)$ is attained as the limit of $f(u_k)$ along a sequence $u_k \to x$ of continuity points of $f$. Unlike classical lower semicontinuity alone—which permits isolated downward spikes invisible to Lebesgue integration— strong lower semicontinuity ensures that mollifications $f_\theta(x) = \int_E f(x + z)\,\psi_\theta(z)\,\mathrm{d}z$ epi-converge ($\Gamma$-converge) to $f$ as $\theta \to 0^+$.

**Main declarations**

- `Topology.IsStronglyLowerSemicontinuousAt`, `Topology.IsStronglyLowerSemicontinuousOn`, `Topology.IsStronglyLowerSemicontinuous`: strong lower semicontinuity and calculus under continuous addition and continuous monotone postcomposition.
- `Topology.IsMollifierFamily`, `Topology.mollifyKernel`, `Topology.mollifyKernel_eq_integral_sub`, `Topology.integrable_mul_mollifier_of_bdd`, `Topology.isMollifierFamily_rescaled`: normalized mollifier families, mollified averages, translation invariance, and rescaled kernels.
- `Topology.IsMollifierFamily.tendsto_mollifyKernel_of_continuousAt`, `Topology.IsMollifierFamily.tendstoGamma_mollifyKernel`, `Topology.IsMollifierFamily.iInf_le_liminf_iInf_mollifyKernel_of_isCompact`, `Topology.IsMollifierFamily.tendsto_iInf_mollifyKernel_of_isCompact`, `Topology.IsMollifierFamily.tendsto_iInf_mollifyKernel_of_compactSpace`: continuity-point convergence, Ermoliev--Norkin--Wets $\Gamma$-convergence, and compact infimum convergence.
- `Topology.isStronglyLowerSemicontinuous_indicator_Ioi`, `Topology.not_isStronglyLowerSemicontinuousAt_neg_indicator_singleton_zero`: real-line witnesses.

**Literature-linked results**

- *theorem, exact match* — Epi-convergence (Gamma-convergence) and infimum convergence of mollified strongly lsc functions, with downward-spike counterexample. (6 declarations; Ermoliev, Norkin & Wets 1995; Rockafellar & Wets 1998; Dal Maso 1993)

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Dal Maso 1993](https://doi.org/10.1007/978-1-4612-0327-8), *An Introduction to Γ-Convergence*; [Ermoliev, Norkin & Wets 1995](https://doi.org/10.1137/s0363012992238369), *The Minimization of Semicontinuous Functions: Mollifier Subgradients*


### Berge's Maximum Theorem (Upper Semicontinuity), Real Infima, and Metric Criteria

`PaperLib.Topology.Semicontinuity.ThickeningMaximum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/ThickeningMaximum.lean) · 80 public theorems · 4 definitions · 1,212 lines

This module develops the upper semicontinuity half of Berge's maximum theorem (Berge, *Topological Spaces*, Theorem 2, p. 116) directly on Mathlib's `UpperHemicontinuousWithinAt` / `UpperHemicontinuousOn` / `UpperHemicontinuousAt` / `UpperHemicontinuous` correspondences and `UpperSemicontinuous*` objectives, together with infimum stability for real-valued upper semicontinuous families and the metric-thickening characterization of upper hemicontinuity into compact metric spaces:

1. **Berge's upper semicontinuity theorem (`EReal`, complete densely ordered lattices, and `ℝ`)**:
- `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_iSup` and its `EReal` specialization `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_iSup_ereal` (together with `On`, `At`, and global variants): if `Γ` is upper hemicontinuous at `x₀` within `S`, `Γ x₀` is compact (possibly empty), and `φ` is upper semicontinuous within `S ×ˢ Set.univ` at `(x₀, y)` for each `y ∈ Γ x₀`, then `x ↦ ⨆ y ∈ Γ x, φ (x, y)` is upper semicontinuous within `S` at `x₀`.
- `UpperHemicontinuousWithinAt.eventually_bddAbove_image`, `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_sSup`, and `On` / `At` / global `sSup` counterparts for `ℝ`-valued objectives, guarded against totalized empty/unbounded real suprema, plus product (`E × P`) and constant-compact-set corollaries.
2. **Infimum stability of real-valued upper semicontinuous families**:
- `upperSemicontinuousWithinAt_iInf_real`, `upperSemicontinuousAt_iInf_real`, `upperSemicontinuousOn_iInf_real`, `upperSemicontinuous_iInf_real` for nonempty indexed families bounded below at `x₀` and locally bounded below, along with `sInf` and `{ε : ℝ // 0 < ε}` specializations.
3. **Metric-thickening characterization and compact interval correspondences**:
- `IsClosed.exists_thickening_subset_open`, `upperHemicontinuousWithinAt_iff_forall_thickening`, `upperHemicontinuousAt_iff_forall_thickening`, `upperHemicontinuousAt_iff_seq_thickening_of_isCompact`, and `upperHemicontinuousAt_iff_seq_thickening` (sequential `Metric.thickening` characterization of upper hemicontinuity into a compact metric space under first-countability).
- `upperHemicontinuousWithinAt_Icc`, `upperHemicontinuousAt_Icc`, `upperHemicontinuousOn_Icc`, `upperHemicontinuous_Icc`: moving interval correspondences `x ↦ Set.Icc (a x) (b x)` with lower semicontinuous left endpoint and upper semicontinuous right endpoint.
4. **Non-vacuity and hypothesis-sharpness witnesses**:
- Moving interval `Γ(x) = [0, (1 + x) / 2]` on `[0, 1]` with both continuous and discontinuous upper semicontinuous objectives.
- Sharpness witness 1: necessity of compactness of `Γ x₀` (`Γ(x) = Set.univ`, `φ(x, y) = -(x * y - 1)^2` in `ℝ` and `EReal`).
- Sharpness witness 2: necessity of upper hemicontinuity of `Γ` (jumping singleton in `Set.Icc (0 : ℝ) 1`).
- Sharpness witness 3: necessity of `x₀ ∈ S` or `BddAbove` at `x₀` for totalized real `sSup` in `UpperHemicontinuousWithinAt`.

**Main declarations**

- `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_iSup`, `UpperHemicontinuousOn.upperSemicontinuousOn_iSup`, `UpperHemicontinuousAt.upperSemicontinuousAt_iSup`, `UpperHemicontinuous.upperSemicontinuous_iSup`, `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_iSup_ereal`, `UpperHemicontinuousOn.upperSemicontinuousOn_iSup_ereal`, `UpperHemicontinuousAt.upperSemicontinuousAt_iSup_ereal`, `UpperHemicontinuous.upperSemicontinuous_iSup_ereal`.
- `UpperHemicontinuousWithinAt.eventually_bddAbove_image`, `UpperHemicontinuousAt.eventually_bddAbove_image`, `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_sSup_of_bddAbove`, `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_sSup`, `UpperHemicontinuousWithinAt.upperSemicontinuousWithinAt_sSup_of_uscAt`, `UpperHemicontinuousOn.upperSemicontinuousOn_sSup`, `UpperHemicontinuousOn.upperSemicontinuousOn_sSup_of_uscOn`, `UpperHemicontinuousOn.upperSemicontinuousOn_sSup_of_continuousOn`, `UpperHemicontinuousAt.upperSemicontinuousAt_sSup`, `UpperHemicontinuous.upperSemicontinuous_sSup`, `UpperHemicontinuous.upperSemicontinuous_sSup_of_usc`, `UpperHemicontinuous.upperSemicontinuous_sSup_of_continuous`, `UpperHemicontinuousAt.upperSemicontinuousAt_sSup_prod_snd`, `UpperHemicontinuous.upperSemicontinuous_sSup_prod_snd`, `IsCompact.upperSemicontinuousWithinAt_sSup`, `IsCompact.upperSemicontinuousOn_sSup`, `IsCompact.upperSemicontinuousAt_sSup`, `IsCompact.upperSemicontinuous_sSup`, `IsCompact.continuous_sSup_uncurry`.
- `Semicontinuity.upperSemicontinuousWithinAt_iInf_real`, `Semicontinuity.upperSemicontinuousAt_iInf_real`, `Semicontinuity.upperSemicontinuousOn_iInf_real`, `Semicontinuity.upperSemicontinuous_iInf_real`, `Semicontinuity.upperSemicontinuousWithinAt_sInf_real`, `Semicontinuity.upperSemicontinuousAt_sInf_real`, `Semicontinuity.upperSemicontinuousOn_sInf_real`, `Semicontinuity.upperSemicontinuous_sInf_real`, `Semicontinuity.upperSemicontinuousWithinAt_iInf_pos_real`, `Semicontinuity.upperSemicontinuousAt_iInf_pos_real`, `Semicontinuity.upperSemicontinuousOn_iInf_pos_real`, `Semicontinuity.upperSemicontinuous_iInf_pos_real`.
- `IsClosed.exists_thickening_subset_open`, `Semicontinuity.upperHemicontinuousWithinAt_iff_forall_thickening`, `Semicontinuity.upperHemicontinuousAt_iff_forall_thickening`, `Semicontinuity.upperHemicontinuousAt_iff_seq_thickening_of_isCompact`, `Semicontinuity.upperHemicontinuousAt_iff_seq_thickening`, `Semicontinuity.upperHemicontinuousWithinAt_iff_seq_thickening`, `Semicontinuity.upperHemicontinuousWithinAt_Icc`, `Semicontinuity.upperHemicontinuousAt_Icc`, `Semicontinuity.upperHemicontinuousOn_Icc`, `Semicontinuity.upperHemicontinuous_Icc`.
- `Semicontinuity.movingInterval`, `Semicontinuity.upperHemicontinuous_movingInterval`, `Semicontinuity.upperSemicontinuous_sSup_movingInterval_step`, `Semicontinuity.noncompactWitnessObj`, `Semicontinuity.not_upperSemicontinuousAt_sSup_noncompactWitnessObj`, `Semicontinuity.not_upperSemicontinuousAt_iSup_ereal_noncompactWitnessObj`, `Semicontinuity.jumpCorrespondence`, `Semicontinuity.not_upperHemicontinuousAt_jumpCorrespondence_zero`, `Semicontinuity.not_upperSemicontinuousAt_sSup_jumpCorrespondence`, `Semicontinuity.not_upperSemicontinuousAt_iSup_ereal_jumpCorrespondence`, `Semicontinuity.unboundedBoundaryObj`, `Semicontinuity.not_upperSemicontinuousWithinAt_sSup_unboundedBoundaryObj`.

**Literature-linked results**

- *theorem, exact match* — Upper semicontinuity of marginal suprema and real infima, metric thickening characterization of upper hemicontinuity, and sharpness witnesses. (7 declarations; Berge 1997; Aliprantis & Border 2006; Rockafellar & Wets 1998)

**Sources**: Berge 1997, *Topological Spaces*; [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Transfer Continuities, Transfer Closed-Valuedness, and Generalized Weierstrass Theorems

`PaperLib.Topology.Semicontinuity.TransferContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Semicontinuity/TransferContinuity.lean) · 115 public theorems · 10 definitions · 1,116 lines

This module develops Tian--Zhou transfer upper, weakly upper, lower, and weakly lower continuous maps (*J. Math. Econ.* **24** (1995), 281--303), superlevel characterizations via transfer closed-valued correspondences (`TransferClosedValued`), and bridges to classical semicontinuity and Morgan--Scalzo pseudo-continuity.

**Main declarations**

- `Topology.IsTransferUpperContinuousOn`, `Topology.IsTransferUpperContinuous`, `Topology.IsTransferWeaklyUpperContinuousOn`, `Topology.IsTransferWeaklyUpperContinuous`, `Topology.IsTransferLowerContinuousOn`, `Topology.IsTransferLowerContinuous`, `Topology.IsTransferWeaklyLowerContinuousOn`, `Topology.IsTransferWeaklyLowerContinuous`: relative and global transfer continuities for `f : X → β` into a preorder `β`, with `_def`, `_iff`, `_univ_iff`, `_domRestrict_iff`, order-dual, negation, constant, surjective continuous precomposition, and strictly monotone postcomposition APIs.
- `CompactSpace.nonempty_iInter_of_transferClosedValued`, `Topology.transferClosedValued_superlevel_iff`, `Topology.transferClosedValued_superlevel_domRestrict_iff`, `Topology.transferClosedValued_sublevel_iff`: finite-intersection compactness for `TransferClosedValued` correspondences and superlevel/sublevel characterizations of transfer continuities.
- `IsCompact.exists_isMaxOn_iff_isTransferWeaklyUpperContinuousOn`, `Topology.exists_isMaxOn_iff_isTransferWeaklyUpperContinuous`, `IsCompact.exists_isMinOn_iff_isTransferWeaklyLowerContinuousOn`, `Topology.exists_isMinOn_iff_isTransferWeaklyLowerContinuous`, plus `WithBot ℝ`, `EReal`, and `ℝ` specializations: Tian--Zhou generalized Weierstrass extreme value theorem.
- `UpperSemicontinuousOn.isTransferUpperContinuousOn`, `UpperSemicontinuous.isTransferUpperContinuous`, `IsUpperPseudocontinuousOn.isTransferUpperContinuousOn`, `IsUpperPseudocontinuous.isTransferUpperContinuous`, `Topology.isTransferUpperContinuous_of_forall_isUpperPseudocontinuousAt`: semicontinuity and pseudo-continuity bridges.
- `Topology.dirichletIndicator`, `Topology.isTransferWeaklyUpperContinuousOn_dirichletIndicator`, `Topology.not_upperSemicontinuousOn_dirichletIndicator`, `Topology.not_isTransferUpperContinuousOn_dirichletIndicator`, `Topology.transferNonHereditary`, `Topology.isTransferUpperContinuousOn_transferNonHereditary`, `Topology.isTransferUpperContinuous_transferNonHereditary`, `Topology.not_isTransferWeaklyUpperContinuousOn_transferNonHereditary`, `Topology.not_isUpperPseudocontinuous_transferNonHereditary`, `Topology.exists_isTransferUpperContinuous_not_isUpperPseudocontinuous`: separating and non-hereditariness witnesses.

**Literature-linked results**

- *theorem, exact match* — Tian-Zhou characterization of compact Weierstrass attainment via transfer weak upper/lower continuity and strict separation witnesses. (7 declarations; Tian & Zhou 1995; Cotrina 2022; Aliprantis & Border 2006)

**Sources**: [Aliprantis & Border 2006](https://doi.org/10.1007/3-540-29587-9), *Infinite Dimensional Analysis*; Berge 1997, *Topological Spaces*; [Tian & Zhou 1995](https://doi.org/10.1016/0304-4068(94)00687-6), *Transfer continuities, generalizations of the Weierstrass and maximum theorems: A full characterization*; [Cotrina 2022](https://doi.org/10.48550/arxiv.2201.03507), *Remarks on Pseudo-continuity*


