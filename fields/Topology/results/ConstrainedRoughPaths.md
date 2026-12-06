# Constrained Rough Paths

Area `PaperLib.Topology.ConstrainedRoughPaths` of DeepMind's PaperLib: 8 modules, 432 public theorems, 60 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChenGroup` | 83 | The Step-Two Chen Group, Multiplicative Increments, and the Geometric Locus |
| `Control` | 38 | Simplex Superadditive Control Functions and Additive Increment Uniqueness |
| `LevelSet` | 63 | Quadratic Level-Set Tangential Constraints and Skorokhod Rough Lifts |
| `RoughPathSpace` | 45 | Complete Metric Spaces of Constrained Rough Paths, Homogeneous Gauge, and Lift Rigidity |
| `Skorokhod` | 31 | One-Dimensional Skorokhod Reflection, Regularity, and Critical Hölder Discontinuity |
| `SkorokhodLift` | 26 | Bundled Skorokhod-Constrained Geometric Rough Path Lifts |
| `TwoBarrierSkorokhod` | 84 | Two-Barrier Skorokhod Reflection on Compact Intervals and Half-Lines |
| `TwoParamHolder` | 62 | Two-Parameter Hölder Spaces |

### The Step-Two Chen Group, Multiplicative Increments, and the Geometric Locus

`PaperLib.Topology.ConstrainedRoughPaths.ChenGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/ChenGroup.lean) · 83 public theorems · 10 definitions · 895 lines

This module develops the step-two Chen group law on a direct-sum product $V \times W$ associated with a bilinear map $B : V \to_R V \to_R W$, Chen-multiplicative two-parameter maps and their basepoint-pinned single-parameter characterizations, the geometric step-two shuffle locus $\{p \in V \times W \mid p_2 + \sigma(p_2) = B(p_1, p_1)\}$, and the central fiber action of $\sigma$-antisymmetric area elements $\{a \in W \mid a + \sigma(a) = 0\}$.

**Main declarations**

- `RoughPath.chenMul`, `RoughPath.chenInv`: the step-two Chen multiplication $(x, \mathbb{X}) \star_B (y, \mathbb{Y}) = (x + y, \mathbb{X} + \mathbb{Y} + B(x, y))$ and step-two Chen inversion $(x, \mathbb{X})^{-1_B} = (-x, -\mathbb{X} + B(x, x))$ on $V \times W$, together with associativity, identity, inverse, cancellation, and continuity laws (`RoughPath.continuous_chenMul`, `RoughPath.continuous_chenInv`, `RoughPath.continuous_chenMul_clm`, `RoughPath.continuous_chenInv_clm`).
- `RoughPath.IsChenMultiplicativeOn`, `RoughPath.IsChenMultiplicative`: Chen-multiplicativity of a two-parameter map $Z : T \times T \to V \times W$ on $S \subseteq T$ or globally on $T$, with automatic diagonal vanishing (`RoughPath.IsChenMultiplicativeOn.diag_eq_zero`), time-reversal inversion (`RoughPath.IsChenMultiplicativeOn.swap_eq_chenInv`), and first-level Chasles additivity (`RoughPath.IsChenMultiplicativeOn.fst_add`).
- `RoughPath.chenIncrement`, `RoughPath.isChenMultiplicativeOn_iff_eq_chenIncrement`, `RoughPath.isChenMultiplicative_iff_eq_chenIncrement`: the pinned increment $(\delta_B \gamma)(s, t) = \gamma(s)^{-1_B} \star_B \gamma(t)$ of a single-parameter curve $\gamma : T \to V \times W$ and the equivalence between Chen-multiplicativity and representation as $\delta_B(Z(t_0, \cdot))$.
- `RoughPath.IsGeometricStepTwo`, `RoughPath.IsAntisymmetricStepTwo`: the step-two shuffle relation $p_2 + \sigma(p_2) = B(p_1, p_1)$ and the $\sigma$-antisymmetric area relation $a + \sigma(a) = 0$, together with subgroup closure (`RoughPath.IsGeometricStepTwo.chenMul`, `RoughPath.isGeometricStepTwo_chenInv_iff`), central antisymmetric fiber action (`RoughPath.chenMul_zero_fst_comm`, `RoughPath.isGeometricStepTwo_chenMul_zero_fst_iff`, `RoughPath.IsGeometricStepTwo.sub_snd_isAntisymmetricStepTwo`), and topological closedness (`RoughPath.isClosed_setOf_isGeometricStepTwo`).
- `RoughPath.finTwoOuterProd`, `RoughPath.finTwoTranspose`, `RoughPath.finTwoSkewMatrix`, `RoughPath.exists_chenMul_ne_comm`, `RoughPath.exists_isChenMultiplicative_ne_zero`, `RoughPath.exists_not_isChenMultiplicative`, `RoughPath.exists_isGeometricStepTwo_ne_zero`, `RoughPath.exists_not_isGeometricStepTwo`, `RoughPath.exists_isAntisymmetricStepTwo_ne_zero`, `RoughPath.exists_not_isAntisymmetricStepTwo`: domain-authentic nontrivial witnesses over any nontrivial commutative ring $R$ on $R^2 \times M_2(R)$.

**Sources**: [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Simplex Superadditive Control Functions and Additive Increment Uniqueness

`PaperLib.Topology.ConstrainedRoughPaths.Control` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/Control.lean) · 38 public theorems · 6 definitions · 644 lines

This module develops nonnegative superadditive control functions on preorders and linear orders, canonical time and cumulative $1$-variation controls, closure properties under nonnegative linear combinations, monotone reparametrizations, and superlinear real powers, superlinear uniqueness of additive two-parameter increments under small-mesh vanishing or continuity, and sharpness against discontinuous jump controls.

**Main declarations**

- `RoughPath.IsControlOn`, `RoughPath.IsControl`: superadditive nonnegative control predicates on a subset $S \subseteq \alpha$ or on all of $\alpha$, with `RoughPath.isControlOn_def`, `RoughPath.isControl_def`, `RoughPath.isControlOn_iff`, `RoughPath.isControl_iff`, `RoughPath.IsControl.isControlOn`, `RoughPath.IsControlOn.diag_eq_zero`, `RoughPath.IsControlOn.superadditive`, `RoughPath.IsControlOn.mono`, `RoughPath.IsControlOn.mono_endpoints`, and `RoughPath.IsControlOn.sum_range_le`.
- `RoughPath.isControlOn_zero`, `RoughPath.isControl_zero`, `RoughPath.IsControlOn.add`, `RoughPath.IsControlOn.smul`, `RoughPath.IsControlOn.comp_monotoneOn`, `RoughPath.IsControlOn.rpow`, `RoughPath.IsControl.rpow`: closure of controls under zero, addition, scalar multiplication, monotone pullbacks, and powers $p \ge 1$.
- `RoughPath.timeControl`, `RoughPath.variationControl`: the Euclidean time control $(s, t) \mapsto \max(t - s, 0)$ and the cumulative $1$-variation control induced by `eVariationOn`, together with `RoughPath.isControl_timeControl`, `RoughPath.isControlOn_timeControl`, `LocallyBoundedVariationOn.isControlOn_variationControl`, and `LocallyBoundedVariationOn.edist_le_variationControl`.
- `RoughPath.eq_zero_of_additive_of_control_rpow_le`, `RoughPath.eq_zero_of_additive_of_continuousOn_control_rpow_le`, `RoughPath.eq_zero_of_additive_of_rpow_sub_le`: vanishing of additive Banach-valued increments $\Xi(s, t)$ satisfying $\|\Xi(s, t)\| \le C \,\omega(s, t)^\theta$ for $\theta > 1$.
- `RoughPath.stepControl`, `RoughPath.stepIncrement`, `RoughPath.exists_discontinuous_control_nonzero_additive`, `RoughPath.not_isControlOn_const_one_Icc`, `RoughPath.not_isControl_const_one_real`: discontinuous jump-control counterexample showing sharpness of the small-mesh/continuity hypothesis, and positive/negative non-vacuity witnesses on $\mathbb{R}$.

**Sources**: [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*


### Quadratic Level-Set Tangential Constraints and Skorokhod Rough Lifts

`PaperLib.Topology.ConstrainedRoughPaths.LevelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/LevelSet.lean) · 63 public theorems · 8 definitions · 995 lines

This module develops step-two rough path constraints in both smooth quadric level-set geometry and unilateral boundary reflection on $[0, \infty)$. Given a bilinear map $B : V \to_R V \to_R W$, a transpose-compatible linear endomorphism $\sigma : W \to_R W$, and a $\sigma$-invariant linear functional $\widehat{Q} : W \to_R F$, we construct the induced symmetric bilinear form $Q(u, v) = \widehat{Q}(B(u, v))$, establish the universal rough Taylor–Itô level-set identity for Chen-multiplicative two-parameter maps, prove the equivalence between quadric level-set invariance $Q(x(t), x(t)) = c$ and the balanced step-two rough tangential constraint $Q(x(s), (Z(s, t))_1) + \widehat{Q}((Z(s, t))_2) = 0$ on $\mathcal{G}_{B,\sigma}$, separate geometric Stratonovich and non-geometric Itô-compensated circle rough paths on $S^1 \subseteq \mathbb{R}^2$, and construct the canonical scalar geometric rough path lift of the one-dimensional Skorokhod reflection map together with its $(\alpha, 2\alpha)$-Hölder and subcritical $(\beta, 2\beta)$-Hölder interpolation estimates.

**Main declarations**

- `RoughPath.anchoredTrace`: anchored first-level trajectory $x(t) = x_0 + (Z(t_0, t))_1$ of a two-parameter map $Z : T \times T \to V \times W$, with basepoint evaluation (`RoughPath.IsChenMultiplicativeOn.anchoredTrace_basepoint`) and Chasles increment identity (`RoughPath.IsChenMultiplicativeOn.anchoredTrace_add_fst`).
- `RoughPath.quadricForm`, `RoughPath.quadricForm_symm`: the bilinear form $Q(u, v) = \widehat{Q}(B(u, v))$ induced by $B$ and $\widehat{Q}$, and its symmetry when $\sigma(B(u, v)) = B(v, u)$ and $\widehat{Q} \circ \sigma = \widehat{Q}$.
- `RoughPath.IsRoughTangentialOn`, `RoughPath.IsRoughTangential`: the step-two rough tangential constraint $Q(x(s), (Z(s, t))_1) + \widehat{Q}((Z(s, t))_2) = 0$ on $S \subseteq T$ or globally on $T$.
- `RoughPath.quadricForm_anchoredTrace_sub`, `RoughPath.forall_quadricForm_anchoredTrace_eq_iff_isRoughTangentialOn`, `RoughPath.forall_quadricForm_anchoredTrace_eq_iff_isRoughTangentialOn_real`: the universal rough Taylor–Itô level-set identity and the equivalence between level-set membership and the rough tangential constraint for geometric Chen-multiplicative rough paths.
- `RoughPath.unitCirclePath`, `RoughPath.circleStratonovichStepTwo`, `RoughPath.circleItoStepTwo`: explicit Stratonovich and Itô-compensated step-two lifts over the unit circle $S^1 \subseteq \mathbb{R}^2$, showing that the Stratonovich lift is geometric and rough tangential whereas the Itô-compensated lift retains the same $S^1$-valued trace while leaving the geometric locus and incurring normal curvature residual $-(t - s)$.
- `RoughPath.skorokhodStepTwoLift`, `RoughPath.isChenMultiplicative_skorokhodStepTwoLift`, `RoughPath.isGeometricStepTwo_skorokhodStepTwoLift`, `RoughPath.abs_fst_skorokhodStepTwoLift_le`, `RoughPath.abs_snd_skorokhodStepTwoLift_le`, `RoughPath.abs_fst_skorokhodStepTwoLift_sub_le`, `RoughPath.abs_snd_skorokhodStepTwoLift_sub_le`: the canonical scalar geometric rough path lift of `RoughPath.skorokhodReflect` and its Hölder and subcritical Hölder stability bounds.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Skorokhod 1961](https://doi.org/10.1137/1106035), *Stochastic Equations for Diffusion Processes in a Bounded Region*


### Complete Metric Spaces of Constrained Rough Paths, Homogeneous Gauge, and Lift Rigidity

`PaperLib.Topology.ConstrainedRoughPaths.RoughPathSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/RoughPathSpace.lean) · 45 public theorems · 14 definitions · 969 lines

This module assembles the inhomogeneous, weakly geometric, and state-constrained anchored $\alpha$-Hölder step-two rough path spaces as closed (hence complete) metric subspaces of two-parameter Hölder Banach products (`RoughPath.TwoParamHolderSpace`), establishes topological equivalence with the homogeneous $\alpha$-Hölder root gauge $\|X\|_\alpha + \sqrt{\|\mathbb{X}\|_{2\alpha}}$, proves nonlinearity of the Chen rough path locus on $[0, 1]$, and contrasts Young-regime ($\alpha > 1/2$) lift uniqueness with critical ($\alpha = 1/2$) Lévy-area non-uniqueness on $\mathbb{R}^2$.

**Main declarations**

- `RoughPath.HolderRoughPath`, `RoughPath.GeometricHolderRoughPath`, `RoughPath.ConstrainedHolderRoughPath`, `RoughPath.ConstrainedGeometricRoughPath`: inhomogeneous, weakly geometric, and $K$-constrained anchored $\alpha$-Hölder step-two rough path spaces, along with closedness of their defining sets (`RoughPath.isClosed_holderRoughPathSet`, `RoughPath.isClosed_geometricHolderRoughPathSet`, `RoughPath.IsClosed.isClosed_constrainedHolderRoughPathSet`, `RoughPath.IsClosed.isClosed_constrainedGeometricRoughPathSet`), completeness, and nonlinearity (`RoughPath.exists_holderRoughPath_add_not_mem`, `RoughPath.exists_add_not_isChenMultiplicative_on_Icc`).
- `RoughPath.homogeneousGauge`, `RoughPath.tendsto_iff_tendsto_homogeneousGauge_sub`: the homogeneous root gauge $\|X\|_\alpha + \sqrt{\|\mathbb{X}\|_{2\alpha}}$ and equivalence between convergence in the inhomogeneous product norm and convergence to zero of the homogeneous gauge of differences.
- `RoughPath.HolderRoughPath.ext_of_one_lt_two_mul`, `RoughPath.outerProdCLM`, `RoughPath.transposeCLM`, `RoughPath.levyAreaGeometricRoughPath`, `RoughPath.levyAreaGeometricRoughPath_injective`: Young-regime lift uniqueness for $2\alpha > 1$ on $[a, b]$ versus the injective one-parameter family of pure Lévy-area geometric rough paths with zero first-level increment at the critical exponent $\alpha = 1/2$ on $[0, 1]$.
- `RoughPath.exists_mem_geometricHolderRoughPathSet_ne_zero`, `RoughPath.exists_mem_holderRoughPathSet_ne_zero`, `RoughPath.exists_not_mem_holderRoughPathSet`, `RoughPath.exists_not_mem_geometricHolderRoughPathSet`: domain-authentic positive and negative nontriviality witnesses on $[0, 1]$ with values in $\mathbb{R}^2 \times M_2(\mathbb{R})$.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*


### One-Dimensional Skorokhod Reflection, Regularity, and Critical Hölder Discontinuity

`PaperLib.Topology.ConstrainedRoughPaths.Skorokhod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/Skorokhod.lean) · 31 public theorems · 3 definitions · 808 lines

Flags: 1 formalization caveat

This module develops the deterministic one-dimensional Skorokhod reflection problem on `[0, \infty)` for real-valued paths over compact time intervals `[a, b]`, together with its uniform Lipschitz bounds, Hölder and bounded-variation preservation, Hölder interpolation estimates, and sharp critical discontinuity in the homogeneous $\alpha$-Hölder rough-path topology.

**Main declarations**

- `RoughPath.skorokhodRegulator`: running boundary regulator $\ell_t = \sup_{s \in [a, t]} \max(0, -x_s)$ associated with an unconstrained path $x : \mathbb{R} \to \mathbb{R}$.
- `RoughPath.skorokhodReflect`: Skorokhod reflected path $z_t = x_t + \ell_t$.
- `RoughPath.IsSkorokhodSolutionOn`: predicate characterizing solutions $(z, \ell)$ to the one-dimensional Skorokhod reflection problem driven by $x$ on $[a, b]$.
- `RoughPath.skorokhodRegulator_le_of_nonneg_monotoneOn`, `RoughPath.skorokhodReflect_le_of_nonneg_monotoneOn`: universal minimality of the Skorokhod regulator and reflected path among non-negative monotone regulators dominating $-x$.
- `RoughPath.continuousOn_skorokhodRegulator`, `RoughPath.continuousOn_skorokhodReflect`, `RoughPath.isSkorokhodSolutionOn_skorokhodReflect`, `RoughPath.IsSkorokhodSolutionOn.eq_skorokhodRegulator`, `RoughPath.IsSkorokhodSolutionOn.eq_skorokhodReflect`: continuity, existence, and uniqueness of continuous Skorokhod solutions on $[a, b]$.
- `RoughPath.abs_skorokhodRegulator_sub_le`, `RoughPath.abs_skorokhodReflect_sub_le`, `RoughPath.exists_skorokhodReflect_lip_two_sharp`: uniform Lipschitz constants $1$ for the regulator and $2$ for the reflected map, together with sharpness of the constant $2$.
- `RoughPath.HolderOnWith.skorokhodRegulator`, `RoughPath.HolderOnWith.skorokhodReflect`, `RoughPath.eVariationOn_skorokhodRegulator_Icc`, `RoughPath.boundedVariationOn_skorokhodRegulator_Icc`: preservation of $\alpha$-Hölder regularity and exact total variation of the monotone regulator on $[a, b]$.
- `RoughPath.holderOnWith_of_dist_le_of_holderOnWith`, `RoughPath.holderOnWith_skorokhodReflect_sub_of_abs_sub_le`: metric $\beta$-Hölder interpolation for $\beta \le \alpha$ and deduced sub-critical continuity of Skorokhod differences.
- `RoughPath.exists_const_shift_skorokhod_holder_lower_bound`: critical $C^\alpha$-discontinuity witness exhibiting constant shifts of the cusp $-\lvert t \rvert^\alpha$ whose reflected difference retains $\alpha$-Hölder seminorm at least $1$ as the uniform perturbation tends to $0$.

**Sources**: [Skorokhod 1961](https://doi.org/10.1137/1106035), *Stochastic Equations for Diffusion Processes in a Bounded Region*; [Dupuis & Ishii 1991](https://doi.org/10.1080/17442509108833688), *On lipschitz continuity of the solution mapping to the skorokhod problem, with applications*


### Bundled Skorokhod-Constrained Geometric Rough Path Lifts

`PaperLib.Topology.ConstrainedRoughPaths.SkorokhodLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/SkorokhodLift.lean) · 26 public theorems · 2 definitions · 648 lines

This module bridges the scalar step-two Skorokhod lift `RoughPath.skorokhodStepTwoLift` on $[a, b]$ into the $[0, \infty)$-constrained anchored weakly geometric $\alpha$-Hölder rough path space `RoughPath.ConstrainedGeometricRoughPath`, constructs its exponent-monotonicity lift at any $\beta \le \alpha$, and establishes quantitative metric stability together with subcritical ($\beta < \alpha$) convergence along arbitrary filters under uniform convergence on bounded $\alpha$-Hölder balls.

**Main declarations**

- `RoughPath.twoParamHolderWith_fst_skorokhodStepTwoLift`, `RoughPath.twoParamHolderWith_snd_skorokhodStepTwoLift`, `RoughPath.twoParamHolderWith_fst_skorokhodStepTwoLift_of_le`, `RoughPath.twoParamHolderWith_snd_skorokhodStepTwoLift_of_le`: two-parameter $(\alpha, 2\alpha)$- and $(\beta, 2\beta)$-Hölder bounds on `Set.Icc a b` for `RoughPath.skorokhodStepTwoLift`.
- `RoughPath.mem_constrainedGeometricRoughPathSet_of_skorokhodStepTwoLift`: membership in `RoughPath.constrainedGeometricRoughPathSet` for any $(\gamma, 2\gamma)$-Hölder increment pair representing `RoughPath.skorokhodStepTwoLift` anchored at $\mathcal{R}_a(x)(a)$ with constraint set $[0, \infty)$.
- `RoughPath.skorokhodConstrainedGeometricRoughPath`: the bundled $[0, \infty)$-constrained anchored weakly geometric $\alpha$-Hölder rough path lift of a $(C, \alpha)$-Hölder path $x$ on $[a, b]$, with component evaluation `@[simp]` lemmas, trace recovery, and norm bounds $2 C$ and $2 C^2$.
- `RoughPath.skorokhodConstrainedGeometricRoughPathOfLe`: the bundled $\beta$-Hölder lift at any $\beta \le \alpha$, agreeing pointwise with `RoughPath.skorokhodConstrainedGeometricRoughPath` on the anchor and both rough path levels.
- `RoughPath.norm_fst_skorokhodConstrainedGeometricRoughPathOfLe_sub_le`, `RoughPath.norm_snd_skorokhodConstrainedGeometricRoughPathOfLe_sub_le`, `RoughPath.dist_skorokhodConstrainedGeometricRoughPathOfLe_le`, `RoughPath.tendsto_skorokhodConstrainedGeometricRoughPathOfLe`: quantitative metric stability in $\mathscr{C}_{g, [0, \infty)}^\beta([a, b], a, B, \mathrm{id}_{\mathbb{R}})$ and subcritical ($\beta < \alpha$) `Filter.Tendsto` convergence under uniform convergence across bounded $\alpha$-Hölder balls.
- `RoughPath.instNontrivialSkorokhodConstrainedGeometricRoughPath`, `RoughPath.exists_skorokhodConstrainedGeometricRoughPath_ne_on_Icc`: `Nontrivial` instance and nontriviality witness on $[0, 1]$ exhibiting two $(1, \alpha)$-Hölder paths with identical initial anchor whose bundled Skorokhod rough path lifts are distinct.

**Sources**: [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Skorokhod 1961](https://doi.org/10.1137/1106035), *Stochastic Equations for Diffusion Processes in a Bounded Region*; [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*


### Two-Barrier Skorokhod Reflection on Compact Intervals and Half-Lines

`PaperLib.Topology.ConstrainedRoughPaths.TwoBarrierSkorokhod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/TwoBarrierSkorokhod.lean) · 84 public theorems · 9 definitions · 1,483 lines

Flags: 3 formalization caveats

This module develops the deterministic one-dimensional two-barrier Skorokhod reflection problem on a non-degenerate compact state interval $[\alpha, \beta]$ ($\alpha < \beta$) over compact time intervals $[a, b]$ ($a \le b$) and the non-negative half-line $\mathbb{R}_{\ge 0}$, together with sharp $(1, 2)$-Lipschitz uniform stability bounds, full regulator uniqueness, global half-line Stieltjes boundary-support integrals, and filtration adaptedness preservation.

**Main declarations**

- `RoughPath.IsTwoBarrierSkorokhodOn`: predicate characterizing solutions $(z, \ell^+, \ell^-)$ to the two-barrier Skorokhod problem on $[\alpha, \beta]$ over $[a, b]$ with instantaneous initial projection $\ell^+_a = \max(0, \alpha - x_a)$ and $\ell^-_a = \max(0, x_a - \beta)$.
- `RoughPath.IsTwoBarrierSkorokhodOn.abs_net_regulator_sub_le`, `RoughPath.IsTwoBarrierSkorokhodOn.abs_reflect_sub_le`: sharp $1$-Lipschitz net-regulator bound and $2$-Lipschitz reflected-path bound in the uniform norm over $[a, t]$.
- `RoughPath.IsTwoBarrierSkorokhodOn.eq_of_continuousOn`: full uniqueness of continuous solutions $(z, \ell^+, \ell^-)$ on $[a, b]$ when $\alpha < \beta$.
- `RoughPath.twoBarrierReflectOn`, `RoughPath.twoBarrierRegPosOn`, `RoughPath.twoBarrierRegNegOn`: canonical two-barrier reflected path and lower/upper boundary regulators on $[a, b]$.
- `RoughPath.twoBarrierReflect`, `RoughPath.twoBarrierRegPos`, `RoughPath.twoBarrierRegNeg`, `RoughPath.twoBarrierStieltjesPos`, `RoughPath.twoBarrierStieltjesNeg`: global half-line reflection operators on $\mathbb{R}_{\ge 0}$ and bundled `StieltjesFunction ℝ≥0` regulators.
- `RoughPath.setIntegral_comp_twoBarrierReflect_pos`, `RoughPath.setIntegral_comp_twoBarrierReflect_neg`, `RoughPath.setIntegral_indicator_singleton_twoBarrierReflect_pos`, `RoughPath.setIntegral_indicator_singleton_twoBarrierReflect_neg`: exact Stieltjes boundary-support integral identities on $(0, T]$.
- `RoughPath.StronglyAdapted.twoBarrierReflect`, `RoughPath.StronglyAdapted.twoBarrierRegPos`, `RoughPath.StronglyAdapted.twoBarrierRegNeg`: preservation of `MeasureTheory.StronglyAdapted` for continuous processes indexed by $\mathbb{R}_{\ge 0}$.

**Sources**: [Skorokhod 1961](https://doi.org/10.1137/1106035), *Stochastic Equations for Diffusion Processes in a Bounded Region*; [Dupuis & Ishii 1991](https://doi.org/10.1080/17442509108833688), *On lipschitz continuity of the solution mapping to the skorokhod problem, with applications*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*


### Two-Parameter Hölder Spaces

`PaperLib.Topology.ConstrainedRoughPaths.TwoParamHolder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/ConstrainedRoughPaths/TwoParamHolder.lean) · 62 public theorems · 8 definitions · 669 lines

Flags: 1 formalization caveat

This module constructs the Banach space of two-parameter $\gamma$-Hölder maps $A : T \times T \to E$ over a pseudometric space $T$ with values in a real normed space $E$, equipped with the optimal $\gamma$-Hölder norm $\|A\|_\gamma$. Unlike single-parameter Hölder spaces—which require quotienting by constants or pinning at a basepoint—two-parameter $\gamma$-Hölder maps vanish automatically along the diagonal whenever $\gamma > 0$ (and are bounded when $\gamma = 0$), so $\|A\|_\gamma$ is directly a norm that is complete whenever $E$ is complete.

**Main declarations**

- `RoughPath.TwoParamHolderWith`, `RoughPath.MemTwoParamHolder`, `RoughPath.nnTwoParamHolderNorm`, `RoughPath.twoParamHolderSubmodule`: two-parameter $\gamma$-Hölder regularity $\|A(s, t)\| \le C \, d(s, t)^\gamma$, optimal constant `nnTwoParamHolderNorm`, sharp attainment (`RoughPath.MemTwoParamHolder.twoParamHolderWith_nnTwoParamHolderNorm`, `RoughPath.nnTwoParamHolderNorm_le_iff`), and the $\mathbb{R}$-submodule of two-parameter $\gamma$-Hölder maps.
- `RoughPath.TwoParamHolderSpace`: the normed (and Banach when $E$ is complete) space of two-parameter $\gamma$-Hölder maps, with `FunLike`, `@[ext]`, `NormedAddCommGroup`, `NormedSpace ℝ`, `CompleteSpace`, `RoughPath.TwoParamHolderSpace.norm_apply_le`, `RoughPath.TwoParamHolderSpace.diag_eq_zero`, and continuous evaluation `RoughPath.TwoParamHolderSpace.evalCLM`.
- `RoughPath.exists_twoParamHolderWith_ne_zero`, `RoughPath.exists_memTwoParamHolder_ne_zero`, `RoughPath.exists_twoParamHolderSpace_ne_zero`, `RoughPath.not_memTwoParamHolder_const_one_of_pos`, `RoughPath.exists_not_twoParamHolderWith`: domain-authentic positive and negative nontriviality witnesses on $\mathbb{R}$.

**Sources**: [Friz & Victoir 2010](https://doi.org/10.1017/cbo9780511845079), *Multidimensional Stochastic Processes as Rough Paths*; [Friz & Hairer 2014](https://doi.org/10.1007/978-3-319-08332-2), *A Course on Rough Paths*; [Lyons 1998](https://doi.org/10.4171/rmi/240), *Differential equations driven by rough signals*


