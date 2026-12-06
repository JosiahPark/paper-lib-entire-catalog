# Mutual Information

Area `PaperLib.InformationTheory.MutualInformation` of DeepMind's PaperLib: 22 modules, 991 public theorems, 143 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ChainDpiFano` | 102 | Discrete Mutual Information, Chain Rules, Markov Data Processing, and Fano's Inequality |
| `CommonInformation/Basic` | 67 | Discrete Laws, Uniform Quantization, and Rényi Information Dimension |
| `CommonInformation/Wyner` | 26 | Wyner's Common Information |
| `DirectedInformation/Basic` | 55 | Directed Information with Forward Channel Delays: Definitions and Basic Properties |
| `DirectedInformation/ChainRules` | 10 | Directed Information: Conservation Laws, Chain Rules, and Examples |
| `HanShearerSubmodularity` | 38 | Han's Inequality, Shearer's Lemma, and Entropic Submodularity |
| `NoisyBoolean/Defs` | 107 | Noisy Boolean Hypercube Entropy, Mutual Information, and the Courtade–Kumar Conjecture |
| `NoisyBoolean/NearDictator` | 21 | High-Degree Fourier Weight, Extreme-Bias Mutual Information, and Near-Dictator Stability |
| `NoisyBoolean/Pillars` | 10 | Samorodnitsky's Near-Dictatorship Mutual-Information Bound |
| `PartialInformation/CommonInfo` | 43 | Deterministic Refinement, Gács–Körner Common Information, and Set-Intersection Redundancy |
| `PartialInformation/Decomposition` | 36 | Trivariate Partial Information Decomposition and Bottleneck Channels |
| `PartialInformation/WynerCommonInfo` | 89 | Wyner's Common Information and Exact Common Entropy |
| `SubmodularInformation/Basic` | 43 | Submodular Information Measures and Conditional Mutual Information |
| `SubmodularInformation/Independence` | 67 | Six Combinatorial Independence Relations and Hierarchy |
| `SubmodularInformation/MultiSet` | 23 | Multi-Set Submodular Independence and Total Correlation |
| `TotalCorrelation/Basic` | 45 | Conditional Mutual Information, Conditional Multi-Information, and Capacity–Redundancy |
| `TotalCorrelation/Discrete` | 27 | Discrete Total Correlation, Conditional Total Correlation, and Extended-Real Bridge |
| `TotalCorrelation/Gaussian` | 13 | Multivariate Gaussian Total Correlation and Conditional Total Correlation |
| `TotalCorrelation/LinearGaussian` | 13 | Linear-Gaussian Channel Capacity Bounds and Rank–Trace Spectral Majorization |
| `UsableInformation/Basic` | 61 | Generalized V-Information and Optional Ignorance |
| `UsableInformation/Empirical` | 43 | Empirical Estimation of Generalized V-Information |
| `UsableInformation/Predictive` | 52 | Predictive V-Entropy, Predictive V-Information, and Shannon Recovery |

### Discrete Mutual Information, Chain Rules, Markov Data Processing, and Fano's Inequality

`PaperLib.InformationTheory.MutualInformation.ChainDpiFano` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/ChainDpiFano.lean) · 102 public theorems · 9 definitions · 1,486 lines

Natural-base and base-2 discrete Shannon entropy, conditional entropy, mutual information $I(X; Y) = D_{\mathrm{KL}}(P_{XY} \Vert P_X \otimes P_Y)$, and conditional mutual information $I(X; Y \mid Z)$ for finite-valued random variables on `P : PMF Ω`, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.MutualInfoChain.discreteEntropy`, `PaperLib.InformationTheory.MutualInfoChain.discreteCondEntropy`, `PaperLib.InformationTheory.MutualInfoChain.discreteMutualInfo`, `PaperLib.InformationTheory.MutualInfoChain.discreteCondMutualInfo`, `PaperLib.InformationTheory.MutualInfoChain.discreteErrorProb`: discrete information functionals and estimation error probability.
- `PaperLib.InformationTheory.MutualInfoChain.IsMarkovTriple`: discrete Markov chain triple $X \to Y \to Z$.

**Main results**

- KL/independence bridges, entropy and mutual-information chain rules, Markov data processing inequality, input concavity and channel convexity, memoryless tensorization, product superadditivity, and sharp/weakened Fano bounds.

**Literature-linked results**

- *theorem, close match* — KL-divergence and independence characterizations, chain rules, Markov data processing inequality, concavity/convexity, and memoryless channel tensorization. (92 declarations; Shannon 1948)
- *theorem, close match* — Sharp binary-entropy Fano inequality and weakened log(|α| - 1) lower bounds on estimation error probability. (10 declarations; Han & Verdú 1994)

**Sources**: [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*; [Han & Verdú 1994](https://doi.org/10.1109/18.335943), *Generalizing the Fano inequality*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Discrete Laws, Uniform Quantization, and Rényi Information Dimension

`PaperLib.InformationTheory.MutualInformation.CommonInformation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/CommonInformation/Basic.lean) · 67 public theorems · 9 definitions · 1,262 lines

Flags: 2 formalization caveats

Foundational measure-theoretic infrastructure for common information dimension:

1. **Discrete probability laws and countable-support Shannon entropy**: `IsDiscreteLaw`, `HasFiniteDiscreteEntropy`, `PMF` bridge, product/pi additivity, pushforward contraction, and finite-fiber entropy bounds.
2. **Element-wise uniform quantization**: `quantize` on `EuclideanSpace ℝ ι` and `quantizeReal` on `ℝ`, measurability, `1 / m` error, countable range, and `IsDiscreteLaw`.
3. **Rényi information dimension and multivariate Gaussians**: `HasRenyiInfoDim` and `HasRenyiInfoDimReal`, uniqueness, 1D Gaussian dimension (`1` for `v > 0`, `0` for `v = 0`), product additivity, linear/affine quantization bounds, `HasRenyiInfoDim (multivariateGaussian m S) (S.rank : ℝ)`, and `[Nontrivial]` witnesses.

**Main declarations**

- `PaperLib.InformationTheory.IsDiscreteLaw`, `PaperLib.InformationTheory.HasFiniteDiscreteEntropy`, `PaperLib.InformationTheory.IsDiscreteLaw.toPMF`, `PaperLib.InformationTheory.shannonEntropy_prod_of_isDiscreteLaw`, `PaperLib.InformationTheory.shannonEntropy_pi_of_isDiscreteLaw`, `PaperLib.InformationTheory.shannonEntropy_map_le_of_isDiscreteLaw`, `PaperLib.InformationTheory.shannonEntropy_le_map_add_log_card`, `PaperLib.InformationTheory.quantize`, `PaperLib.InformationTheory.quantizeReal`, `PaperLib.InformationTheory.measurable_quantize`, `PaperLib.InformationTheory.abs_quantize_sub_le`, `PaperLib.InformationTheory.countable_range_quantize`, `PaperLib.InformationTheory.isDiscreteLaw_map_quantize`, `PaperLib.InformationTheory.HasRenyiInfoDim`, `PaperLib.InformationTheory.HasRenyiInfoDimReal`, `PaperLib.InformationTheory.HasRenyiInfoDim.unique`, `PaperLib.InformationTheory.hasRenyiInfoDimReal_gaussianReal_pos`, `PaperLib.InformationTheory.hasRenyiInfoDimReal_gaussianReal_zero`, `PaperLib.InformationTheory.hasRenyiInfoDim_map_toLp_pi`, `PaperLib.InformationTheory.shannonEntropy_map_linear_quantize_le`, `PaperLib.InformationTheory.hasRenyiInfoDim_multivariateGaussian`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Rényi 1959](https://doi.org/10.1007/bf02063299), *On the dimension and entropy of probability distributions*; [Wu & Verdú 2010](https://doi.org/10.1109/tit.2010.2050803), *Rényi Information Dimension: Fundamental Limits of Almost Lossless Analog Compression*


### Wyner's Common Information

`PaperLib.InformationTheory.MutualInformation.CommonInformation.Wyner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/CommonInformation/Wyner.lean) · 26 public theorems · 3 definitions · 1,342 lines

Conditional-independence couplings and **Wyner's common information** $C_W(X; Y) = \inf_{X \perp Y \mid W} I(X, Y; W)$ on standard Borel spaces under standard Lean axioms.

**Main declarations**

- `PaperLib.InformationTheory.IsCondIndepCoupling`, `PaperLib.InformationTheory.isCondIndepCoupling_def`, `PaperLib.InformationTheory.isCondIndepCoupling_iff`: conditional-independence coupling predicate.
- `PaperLib.InformationTheory.wynerCommonInfo`, `PaperLib.InformationTheory.wynerCommonInfo_def`, `PaperLib.InformationTheory.wynerCommonInfo_le_of_isCondIndepCoupling`, `PaperLib.InformationTheory.le_wynerCommonInfo`, `PaperLib.InformationTheory.wynerCommonInfo_zero`, `PaperLib.InformationTheory.wynerCommonInfo_dirac`, `PaperLib.InformationTheory.wynerCommonInfo_prod`.
- `PaperLib.InformationTheory.mutualInfoRV_le_of_condIndepFun`, `PaperLib.InformationTheory.mutualInfo_le_wynerCommonInfo`, `PaperLib.InformationTheory.wynerCommonInfo_eq_zero_iff`, `PaperLib.InformationTheory.wynerCommonInfo_le_shannonEntropy_fst`, `PaperLib.InformationTheory.wynerCommonInfo_le_shannonEntropy_snd`.
- `PaperLib.InformationTheory.wynerCommonInfo_comp_le`, `PaperLib.InformationTheory.wynerCommonInfo_map_equiv`, `PaperLib.InformationTheory.wynerCommonInfo_swap`, `PaperLib.InformationTheory.wynerCommonInfo_prod_le_add`, `PaperLib.InformationTheory.wynerCommonInfo_pi_le_sum`.
- `PaperLib.InformationTheory.condJoint`, `PaperLib.InformationTheory.condJoint_def`, `PaperLib.InformationTheory.condJoint_zero`, `PaperLib.InformationTheory.wynerCommonInfo_le_cond_add_shannonEntropy`, `PaperLib.InformationTheory.mul_wynerCommonInfo_cond_prod_le`.
- `PaperLib.InformationTheory.wynerCommonInfo_uniformBool_prod`, `PaperLib.InformationTheory.wynerCommonInfo_uniformBoolMeasure_prod`, `PaperLib.InformationTheory.wynerCommonInfo_diagonalBoolMeasure`, `PaperLib.InformationTheory.exists_wynerCommonInfo_zero_and_pos`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Wyner 1975](https://doi.org/10.1109/tit.1975.1055346), *The common information of two dependent random variables*; [Tyagi 2013](https://doi.org/10.1109/tit.2013.2264355), *Common Information and Secret Key Capacity*


### Directed Information with Forward Channel Delays: Definitions and Basic Properties

`PaperLib.InformationTheory.MutualInformation.DirectedInformation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/DirectedInformation/Basic.lean) · 55 public theorems · 10 definitions · 801 lines

This module defines measure-theoretic directed information with arbitrary non-negative forward channel delays on discrete-time stochastic processes valued in standard Borel spaces, built directly on conditional mutual information (`InformationTheory.condMutualInfoRV`).

**Main definitions**

- `PaperLib.InformationTheory.signalPrefix`, `PaperLib.InformationTheory.signalPrefixRestrict`, `PaperLib.InformationTheory.prefixSnocEquiv`, `PaperLib.InformationTheory.prefixProdEquiv`: $1$-indexed $m$-step process prefixes $X^m = (X(1), \ldots, X(m))$ with time-varying signal spaces, coordinate truncation, and measurable splitting/pairing equivalences.
- `PaperLib.InformationTheory.zeroConsPrefixSeq`, `PaperLib.InformationTheory.zeroConsProcess`: one-step causal shift $y_0 * Y$ and its $m$-step prefix $(y_0, Y(1), \ldots, Y(m - 1))$.
- `PaperLib.InformationTheory.directedInfo`, `PaperLib.InformationTheory.masseyDirectedInfo`, `PaperLib.InformationTheory.condDirectedInfo`, `PaperLib.InformationTheory.causallyCondDirectedInfo`: delayed directed information, Massey's zero-delay directed information, conditioned directed information, and Kramer's causally-conditioned directed information.

**Main results**

- `PaperLib.InformationTheory.signalPrefix_def`, `PaperLib.InformationTheory.signalPrefix_apply`, `PaperLib.InformationTheory.measurable_signalPrefix`, `PaperLib.InformationTheory.prefixSnocEquiv_apply`, `PaperLib.InformationTheory.prefixSnocEquiv_symm_apply`, `PaperLib.InformationTheory.prefixProdEquiv_apply`, `PaperLib.InformationTheory.prefixProdEquiv_symm_apply`, `PaperLib.InformationTheory.zeroConsProcess_one`, `PaperLib.InformationTheory.zeroConsProcess_of_ne_one`, `PaperLib.InformationTheory.signalPrefix_zeroConsProcess_eq`: unfolding, measurability, and causal-shift identities for process prefixes.
- `PaperLib.InformationTheory.directedInfo_anti_delay`, `PaperLib.InformationTheory.condDirectedInfo_anti_delay`, `PaperLib.InformationTheory.causallyCondDirectedInfo_anti_delay_left`: antitonicity in forward channel delay.
- `PaperLib.InformationTheory.condMutualInfoRV_signalPrefix_eq_sum`, `PaperLib.InformationTheory.mutualInfoRV_signalPrefix_eq_sum`, `PaperLib.InformationTheory.condDirectedInfo_le_condMutualInfoRV`, `PaperLib.InformationTheory.directedInfo_le_mutualInfoRV`, `PaperLib.InformationTheory.masseyDirectedInfo_le_mutualInfoRV`: chain-rule telescoping of trajectory mutual information and causal upper bounds.
- `PaperLib.InformationTheory.directedInfo_eq_zero_of_le_delay`, `PaperLib.InformationTheory.directedInfo_eq_zero_of_indepFun`, `PaperLib.InformationTheory.directedInfo_eq_zero_of_condIndepFun`, `PaperLib.InformationTheory.causallyCondDirectedInfo_eq_zero_of_condIndepFun`, `PaperLib.InformationTheory.directedInfo_eq_zero_of_comp`: vanishing criteria under large delays, independence, conditional independence, and deterministic transitions.

**Sources**: [Massey & Massey 2005](https://doi.org/10.1109/isit.2005.1523313), *Conservation of mutual and directed information*; [Tatikonda & Mitter 2009](https://doi.org/10.1109/tit.2008.2008147), *The Capacity of Channels With Feedback*; [Quinn, Kiyavash & Coleman 2015](https://doi.org/10.1109/tit.2015.2478440), *Directed Information Graphs*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*


### Directed Information: Conservation Laws, Chain Rules, and Examples

`PaperLib.InformationTheory.MutualInformation.DirectedInformation.ChainRules` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/DirectedInformation/ChainRules.lean) · 10 public theorems · 0 definitions · 701 lines

This module establishes the conditioned and unconditioned Massey–Massey conservation laws relating zero-delay directed information to mutual information, joint-input chain rules for delayed and causally-conditioned directed information, and explicit binary separation examples.

**Main results**

- `PaperLib.InformationTheory.condDirectedInfo_add_zeroCons_eq_condMutualInfoRV`, `PaperLib.InformationTheory.masseyDirectedInfo_add_zeroCons_eq_mutualInfoRV`, `PaperLib.InformationTheory.masseyDirectedInfo_eq_mutualInfoRV_of_reverse_eq_zero`, `PaperLib.InformationTheory.masseyDirectedInfo_eq_mutualInfoRV_of_condIndepFun`: the conditioned and unconditioned Massey–Massey conservation laws $I(X^k \to Y^k) + I((y_0 * Y^{k - 1}) \to X^k) = I_P(X^k; Y^k)$ and absence-of-feedback identities.
- `PaperLib.InformationTheory.directedInfo_prod_left`, `PaperLib.InformationTheory.masseyDirectedInfo_prod_left`, `PaperLib.InformationTheory.condDirectedInfo_prod_left`, `PaperLib.InformationTheory.causallyCondDirectedInfo_prod_left`, `PaperLib.InformationTheory.causallyCondDirectedInfo_eq_directedInfo_sub`: joint-input chain rules and difference formula for causally-conditioned directed information.
- `PaperLib.InformationTheory.exists_directedInfo_lt_mutualInfoRV_and_delay_gap`: explicit binary separation examples exhibiting a strict feedback gap $I(X^2 \to Y^2) < I_P(X^2; Y^2)$ and a strict forward-delay gap $I_1(X^2 \to Y^2) < I_0(X^2 \to Y^2)$.

**Sources**: [Massey & Massey 2005](https://doi.org/10.1109/isit.2005.1523313), *Conservation of mutual and directed information*; [Tatikonda & Mitter 2009](https://doi.org/10.1109/tit.2008.2008147), *The Capacity of Channels With Feedback*; [Quinn, Kiyavash & Coleman 2015](https://doi.org/10.1109/tit.2015.2478440), *Directed Information Graphs*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Polyanskiy & Wu 2025](https://doi.org/10.1017/9781108966351), *Information Theory: From Coding to Learning*


### Han's Inequality, Shearer's Lemma, and Entropic Submodularity

`PaperLib.InformationTheory.MutualInformation.HanShearerSubmodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/HanShearerSubmodularity.lean) · 38 public theorems · 6 definitions · 865 lines

Coordinate-subset joint Shannon entropy on discrete probability mass functions without ambient measurable-space structure, Fujishige's three entropic polymatroid axioms with the exact conditional mutual information submodularity identity, Han's monotone decreasing normalized slice-entropy inequality, the Chung–Graham–Frankl–Shearer fractional-covering entropy lemma, and combinatorial and fractional Loomis–Whitney projection bounds.

**Main definitions**

- `PaperLib.InformationTheory.MutualInfoChain.pmfSubsetEntropy`, `PaperLib.InformationTheory.MutualInfoChain.coordSubsetEntropy`: product-law and coordinate-subset joint Shannon entropies.
- `PaperLib.InformationTheory.MutualInfoChain.normalizedSliceEntropy`: normalized $k$-slice average entropy.

**Main results**

- `PaperLib.InformationTheory.MutualInfoChain.coordSubsetEntropy_eq_subsetEntropyReal`, `PaperLib.InformationTheory.MutualInfoChain.coordSubsetEntropy_eq_subsetEntropyRVReal`: measure-theoretic bridges.
- `PaperLib.InformationTheory.MutualInfoChain.subsetEntropy_empty`, `PaperLib.InformationTheory.MutualInfoChain.subsetEntropy_mono`, `PaperLib.InformationTheory.MutualInfoChain.subsetEntropy_union_add_inter_eq`, `PaperLib.InformationTheory.MutualInfoChain.subsetEntropy_submodular`, `PaperLib.InformationTheory.MutualInfoChain.subsetEntropy_isPolymatroid_submodular`: Fujishige's entropic polymatroid axioms and exact conditional mutual information identity.
- `PaperLib.InformationTheory.MutualInfoChain.hanInequality_step`, `PaperLib.InformationTheory.MutualInfoChain.hanInequality_normalized_subsetEntropy`, `PaperLib.InformationTheory.MutualInfoChain.hanInequality_univ_le_leaveOneOut`: Han's normalized slice-entropy inequalities.
- `PaperLib.InformationTheory.MutualInfoChain.shearerWeightedEntropy_le`, `PaperLib.InformationTheory.MutualInfoChain.shearerUniformEntropy_le_div`, `PaperLib.InformationTheory.MutualInfoChain.shearerEntropyLemma_and_loomisWhitney`: Shearer's fractional-cover entropy lemma and Loomis–Whitney projection bounds.

**Literature-linked results**

- *theorem, close match* — Subset entropy identities and Han's monotone decreasing inequality for normalized k-slice average entropies. (28 declarations; Han 1978)
- *theorem, close match* — Fujishige's entropic polymatroid axioms (normalization, monotonicity, submodularity) via nonnegativity of conditional mutual information. (4 declarations; Fujishige 1978)
- *theorem, close match* — Chung-Graham-Frankl-Shearer fractional-covering entropy lemma and combinatorial/fractional Loomis-Whitney projection bounds. (6 declarations; Chung, Graham, Frankl & Shearer 1986)

**Sources**: [Han 1978](https://doi.org/10.1016/s0019-9958(78)90275-9), *Nonnegative entropy measures of multivariate symmetric correlations*; [Fujishige 1978](https://doi.org/10.1016/s0019-9958(78)91063-x), *Polymatroidal dependence structure of a set of random variables*; [Chung, Graham, Frankl & Shearer 1986](https://doi.org/10.1016/0097-3165(86)90019-1), *Some intersection theorems for ordered sets and graphs*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Noisy Boolean Hypercube Entropy, Mutual Information, and the Courtade–Kumar Conjecture

`PaperLib.InformationTheory.MutualInformation.NoisyBoolean.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/NoisyBoolean/Defs.lean) · 107 public theorems · 14 definitions · 983 lines

Base-2 binary Shannon entropy $H(p)$, Binary Symmetric Channel capacity $C_{\mathrm{BSC}}(\alpha) = 1 - H(\alpha)$, the base-2 $t \log_2 t$ functional and hypercube functional entropy $\mathrm{Ent}(f)$, the Binary Symmetric Channel noise operator $T_\alpha = T_{1 - 2\alpha}^{\mathrm{OU}}$, noisy mutual information $I(b(X); Y)$ in both $\{-1, 1\}$-valued and $\{0, 1\}$-indicator representations, coordinate-wise conditional entropy $H(b(X) \mid Y_i)$ and mutual information $I(b(X); Y_i)$, the open Courtade–Kumar conjecture predicates, unconditional base cases, and hypothesis-sharpness counterexamples.

**Main declarations**

- `PaperLib.BooleanFunction.binaryEntropyBits`, `PaperLib.BooleanFunction.bscCapacity`: base-2 binary Shannon entropy $H(p) = h_{\mathrm{nat}}(p) / \ln 2$ and Binary Symmetric Channel capacity $C_{\mathrm{BSC}}(\alpha) = 1 - H(\alpha)$, together with boundary evaluations at $0, 1, 1/2$, reflection symmetry $p \leftrightarrow 1 - p$, range bounds on $[0, 1]$ and $\mathbb{R}$, strict concavity, monotonicity on $[0, 1/2]$ and $[1/2, 1]$, and derivatives away from $\{0, 1\}$.
- `PaperLib.BooleanFunction.mulLog2`, `PaperLib.BooleanFunction.cubeFuncEntropy`: the base-2 functional $\phi(t) = t \log_2 t$ and hypercube functional entropy $\mathrm{Ent}(f) = \mathbb{E}[\phi(f)] - \phi(\mathbb{E}[f])$, multiplicative derivation law $\phi(ab) = a\phi(b) + b\phi(a)$, convexity on $[0, \infty)$, global quadratic upper bound $\phi(t) \le ((t - 1) + (t - 1)^2) / \ln 2$, scale homogeneity $\mathrm{Ent}(c f) = c\,\mathrm{Ent}(f)$, Jensen nonnegativity $\mathrm{Ent}(f) \ge 0$, and variance upper bound $\mathrm{Ent}(f) \le \mathbb{E}[(f - 1)^2] / \ln 2$ for unit-mean functions.
- `PaperLib.BooleanFunction.bscNoiseOp`, `PaperLib.BooleanFunction.bscNoiseOp_eq_sum_hammingDist`, `PaperLib.BooleanFunction.noisyMutualInfo`, `PaperLib.BooleanFunction.noisyIndicatorMutualInfo`, `PaperLib.BooleanFunction.noisyIndicatorMutualInfo_eq_binaryEntropyBits_sub`, `PaperLib.BooleanFunction.noisyIndicatorMutualInfo_half_one_add_eq_noisyMutualInfo`, `PaperLib.BooleanFunction.noisyMutualInfo_eq_noisyIndicatorMutualInfo`: the $\mathrm{BSC}(\alpha)$ noise operator $T_\alpha = T_{1 - 2\alpha}$, spectral multiplier and Hamming-distance transition kernel formulas, and equivalence between $\{-1, 1\}$-valued noisy mutual information and the $\{0, 1\}$-indicator functional-entropy sum $\mathrm{Ent}(T_\alpha f) + \mathrm{Ent}(T_\alpha(1 - f))$.
- `PaperLib.BooleanFunction.coordCondEntropyAux`, `PaperLib.BooleanFunction.coordMutualInfoAux`, `PaperLib.BooleanFunction.coordCondEntropy`, `PaperLib.BooleanFunction.coordMutualInfo`, `PaperLib.BooleanFunction.sumCoordMutualInfo`: single-coordinate conditional entropy $H(b(X) \mid Y_i)$, coordinate mutual information $I(b(X); Y_i)$, and total coordinate mutual information $\sum_{i \in \iota} I(b(X); Y_i)$.
- `PaperLib.BooleanFunction.CourtadeKumarConjectureAt`, `PaperLib.BooleanFunction.CourtadeKumarConjecture`, `PaperLib.BooleanFunction.courtadeKumarConjectureAt_iff_forall_fintype`, `PaperLib.BooleanFunction.courtadeKumarConjecture_iff_forall_fintype`, `PaperLib.BooleanFunction.noisyMutualInfo_dictatorship`, `PaperLib.BooleanFunction.noisyMutualInfo_neg_dictatorship`, `PaperLib.BooleanFunction.noisyMutualInfo_const_one`, `PaperLib.BooleanFunction.noisyMutualInfo_const_neg_one`, `PaperLib.BooleanFunction.courtadeKumarConjectureAt_half`, `PaperLib.BooleanFunction.courtadeKumarConjectureAt_zero`, `PaperLib.BooleanFunction.noisyMutualInfo_le_bscCapacity_of_card_le_one`, `PaperLib.BooleanFunction.exists_not_isBoolValued_noisyMutualInfo_gt_bscCapacity`, `PaperLib.BooleanFunction.exists_coordMutualInfoAux_sum_gt_bscCapacity`: canonical `Prop` predicates for the Courtade–Kumar conjecture, equivalence across all finite coordinate types, exact evaluations on dictatorships and constants, unconditional proofs at $\alpha \in \{0, 1/2\}$ and $|\iota| \le 1$, and sharpness counterexamples when `IsBoolValued` or Parseval's constraint is dropped.

**Literature-linked results**

- *theorem, exact match* — Defines bit-normalized binary entropy, BSC capacity, cube functional entropy, BSC noise operator T_alpha, noisy mutual information, and coordinate-wise mutual information. (9 declarations; Kumar & Courtade 2013; Samorodnitsky 2016; O'Donnell 2014)
- *theorem, exact match* — Formalizes the open Courtade–Kumar Most Informative Boolean Function conjecture at fixed noise alpha and uniformly over all alpha in [0, 1]. (2 declarations; Kumar & Courtade 2013; Samorodnitsky 2016)
- *theorem, close match* — Proves Fourier action of the BSC noise operator, dictatorship attainment, boundary cases alpha in {0, 1/2}, and the degree &lt;= 1 Courtade–Kumar bound. (9 declarations; Kumar & Courtade 2013; Anantharam, Gohari, Kamath & Nair 2013; Samorodnitsky 2016)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kumar & Courtade 2013](https://doi.org/10.48550/arxiv.1302.2512), *Which Boolean Functions are Most Informative?*; [Samorodnitsky 2016](https://doi.org/10.1109/tit.2016.2584625), *On the Entropy of a Noisy Function*; [Anantharam, Gohari, Kamath & Nair 2013](https://doi.org/10.1109/allerton.2013.6736499), *On hypercontractivity and the mutual information between Boolean functions*


### High-Degree Fourier Weight, Extreme-Bias Mutual Information, and Near-Dictator Stability

`PaperLib.InformationTheory.MutualInformation.NoisyBoolean.NearDictator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/NoisyBoolean/NearDictator.lean) · 21 public theorems · 1 definitions · 798 lines

High-degree Walsh–Fourier weight $\xi(f) = \sum_{|S| \ge 2} \widehat{f}(S)^2$, the single-coordinate spectral junta representation of coordinate-wise mutual information, the Pinsker lower bound on Binary Symmetric Channel capacity and unconditional Courtade–Kumar bound in the extreme-bias regime, the Chang–Talagrand logarithmic level-$1$ inequality, and Samorodnitsky's refined Friedgut–Kalai–Naor near-dictator Fourier approximation bounds.

**Main declarations**

- `PaperLib.BooleanFunction.highDegFourierWeight`, `PaperLib.BooleanFunction.highDegFourierWeight_eq_zero_iff`, `PaperLib.BooleanFunction.cubeExpect_sq_add_fourierWeight_one_add_highDeg`, `PaperLib.BooleanFunction.IsBoolValued.highDegFourierWeight_eq`, `PaperLib.BooleanFunction.highDegFourierWeight_eq_of_zero_one`, `PaperLib.BooleanFunction.highDegFourierWeight_eq_four_mul_indicator`, `PaperLib.BooleanFunction.highDegFourierWeight_comp_equiv`: high-degree Walsh–Fourier weight, degree-$\le 1$ characterization, Parseval decompositions, indicator scaling, and coordinate reindexing.
- `PaperLib.BooleanFunction.coordCondEntropy_eq_cubeExpect_juntaProj`, `PaperLib.BooleanFunction.coordMutualInfo_eq_noisyMutualInfo_juntaProj`: coordinate conditional entropy and mutual information as noisy singleton-junta quantities on $P_{\{i\}} b$.
- `PaperLib.BooleanFunction.bscCapacity_ge_sq_div_two_log_two`, `PaperLib.BooleanFunction.cubeFuncEntropy_bscNoiseOp_le_mul_log_of_zero_one_valued`, `PaperLib.BooleanFunction.noisyIndicatorMutualInfo_le_bscCapacity_of_cubeExpect_le`, `PaperLib.BooleanFunction.noisyMutualInfo_le_bscCapacity_of_abs_cubeExpect_ge`: Pinsker capacity bound, hypercontractive indicator entropy bound, and extreme-bias Courtade–Kumar theorem.
- `PaperLib.BooleanFunction.fourierWeight_one_le_mul_sq_log_of_zero_one_valued`, `PaperLib.BooleanFunction.exists_signed_dictator_fourier_bounds`: Chang–Talagrand level-$1$ inequality and Samorodnitsky's refined Friedgut–Kalai–Naor near-dictator Fourier bounds.

**Literature-linked results**

- *theorem, exact match* — Defines the high-degree Walsh–Fourier weight xi(f) summing squared Fourier coefficients of degree strictly greater than 1. (1 declaration; Samorodnitsky 2016)
- *theorem, exact match* — Proves the extreme-bias Courtade–Kumar theorem, Chang–Talagrand level-1 logarithmic inequality, and Samorodnitsky's refined FKN near-dictator Fourier bounds. (9 declarations; Samorodnitsky 2016; Kumar & Courtade 2013; Anantharam, Gohari, Kamath & Nair 2013)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Samorodnitsky 2016](https://doi.org/10.1109/tit.2016.2584625), *On the Entropy of a Noisy Function*; [Kumar & Courtade 2013](https://doi.org/10.48550/arxiv.1302.2512), *Which Boolean Functions are Most Informative?*; [Anantharam, Gohari, Kamath & Nair 2013](https://doi.org/10.1109/allerton.2013.6736499), *On hypercontractivity and the mutual information between Boolean functions*


### Samorodnitsky's Near-Dictatorship Mutual-Information Bound

`PaperLib.InformationTheory.MutualInformation.NoisyBoolean.Pillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/NoisyBoolean/Pillars.lean) · 10 public theorems · 1 definitions · 1,327 lines

This file proves monotonicity of the logarithmic defect moduli $t \mapsto t \ln(1 / t)$ and $t \mapsto t \sqrt{\ln(1 / t)}$ on $[0, e^{-1}]$, Samorodnitsky's near-dictatorship mutual-information theorem (Samorodnitsky, *IEEE Trans. Inform. Theory* 62(10), 5446–5464, 2016) via codimension-one slice decomposition, Chang–Talagrand level-$1$ defect control, chi-square divergence, and a pointwise single-bit BSC data-processing deficit bound, together with sign-free, multiplicative-defect, and $\{0, 1\}$-indicator corollaries, zero-tail base cases, and hypothesis-sharpness counterexamples.

**Main results**

- `PaperLib.BooleanFunction.mul_log_inv_mono`, `PaperLib.BooleanFunction.mul_sqrt_log_inv_mono`: monotonicity of $t \mapsto t \ln(1 / t)$ and $t \mapsto t \sqrt{\ln(1 / t)}$ on $[0, e^{-1}]$.
- `PaperLib.BooleanFunction.samorodnitsky_near_dictator_noisyMutualInfo_le_bscCapacity`: Samorodnitsky's near-dictatorship mutual-information bound.
- `PaperLib.BooleanFunction.samorodnitsky_near_dictator_abs_noisyMutualInfo_le_bscCapacity`, `PaperLib.BooleanFunction.samorodnitsky_near_dictator_defect_params_le_bscCapacity`, `PaperLib.BooleanFunction.samorodnitsky_near_dictator_indicator_le_bscCapacity`: sign-free, multiplicative-defect $(\alpha_{\mathrm{def}}, \beta)$, and $\{0, 1\}$-indicator corollaries.
- `PaperLib.BooleanFunction.noisyMutualInfo_le_bscCapacity_of_highDegFourierWeight_eq_zero`, `PaperLib.BooleanFunction.exists_highDegFourierWeight_eq_zero_and_dictator_defect_zero`, `PaperLib.BooleanFunction.exists_boolValued_far_from_dictator_defect_gt_inv_exp_one`, `PaperLib.BooleanFunction.exists_not_isBoolValued_highDegFourierWeight_zero_gt_bscCapacity`: unconditional base-case and hypothesis-sharpness results.

**Literature-linked results**

- *theorem, exact match* — Proves Samorodnitsky's (2016) near-dictatorship mutual-information bound I(b(X); Y) &lt;= C_BSC(alpha) for near-dictator Boolean functions under standard Lean axioms. (1 declaration; Samorodnitsky 2016)
- *theorem, close match* — Proves sign-free, defect-parameter, and {0,1}-indicator variants of Samorodnitsky's near-dictatorship bound together with the unconditional zero-tail base case. (7 declarations; Samorodnitsky 2016; Kumar & Courtade 2013)

**Sources**: [O'Donnell 2014](https://doi.org/10.1017/cbo9781139814782), *Analysis of Boolean Functions*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Samorodnitsky 2016](https://doi.org/10.1109/tit.2016.2584625), *On the Entropy of a Noisy Function*; [Kumar & Courtade 2013](https://doi.org/10.48550/arxiv.1302.2512), *Which Boolean Functions are Most Informative?*


### Deterministic Refinement, Gács–Körner Common Information, and Set-Intersection Redundancy

`PaperLib.InformationTheory.MutualInformation.PartialInformation.CommonInfo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/PartialInformation/CommonInfo.lean) · 43 public theorems · 9 definitions · 1,027 lines

Deterministic refinement preorder on discrete finite-valued random variables, data-processing monotonicity, Gács–Körner common information, preorder and deterministic set-intersection redundant information, Williams–Beer redundancy axioms, Gács–Körner tightness, and strict target-asymmetry witnesses, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.detRefines`: deterministic refinement preorder $X \sqsubset_P Y$.
- `PaperLib.InformationTheory.preorderSetIntersectionRedSet`, `PaperLib.InformationTheory.preorderSetIntersectionRed`: preorder set-intersection redundancy.
- `PaperLib.InformationTheory.setIntersectionRedSet`, `PaperLib.InformationTheory.setIntersectionRed`: deterministic set-intersection redundancy.
- `PaperLib.InformationTheory.gacsKornerCommonInfoSet`, `PaperLib.InformationTheory.gacsKornerCommonInfo`: Gács–Körner common information.
- `PaperLib.InformationTheory.IsGacsKornerTight`: Gács–Körner tightness of a variable family.

**Main results**

- `PaperLib.InformationTheory.detRefines_refl`, `PaperLib.InformationTheory.detRefines_trans`, `PaperLib.InformationTheory.detRefines_const_left`, `PaperLib.InformationTheory.detRefines_comp_self`, `PaperLib.InformationTheory.detRefines_eval_pi`, `PaperLib.InformationTheory.detRefines_comp_equiv_left`, `PaperLib.InformationTheory.detRefines_comp_equiv_right`, `PaperLib.InformationTheory.toReal_mutualInfoRV_eq_shannonEntropyRVReal_of_detRefines`, `PaperLib.InformationTheory.toReal_mutualInfoRV_le_of_detRefines`: preorder laws and data-processing monotonicity under deterministic refinement.
- `PaperLib.InformationTheory.preorderSetIntersectionRed_union_eq`, `PaperLib.InformationTheory.bddAbove_setIntersectionRedSet`, `PaperLib.InformationTheory.nonempty_setIntersectionRedSet`, `PaperLib.InformationTheory.setIntersectionRed_nonneg`, `PaperLib.InformationTheory.setIntersectionRed_le_shannonEntropyRVReal`, `PaperLib.InformationTheory.setIntersectionRed_le_mutualInfoRV`, `PaperLib.InformationTheory.bddAbove_gacsKornerCommonInfoSet`, `PaperLib.InformationTheory.nonempty_gacsKornerCommonInfoSet`, `PaperLib.InformationTheory.gacsKornerCommonInfo_nonneg`, `PaperLib.InformationTheory.gacsKornerCommonInfo_le_shannonEntropyRVReal`, `PaperLib.InformationTheory.mem_setIntersectionRedSet_of_detRefines`, `PaperLib.InformationTheory.le_setIntersectionRed_of_detRefines`, `PaperLib.InformationTheory.mem_gacsKornerCommonInfoSet_of_detRefines`, `PaperLib.InformationTheory.le_gacsKornerCommonInfo_of_detRefines`: bounds and feasibility lemmas for set-intersection redundancy and Gács–Körner common information.
- `PaperLib.InformationTheory.setIntersectionRed_comp_equiv`, `PaperLib.InformationTheory.gacsKornerCommonInfo_comp_equiv`, `PaperLib.InformationTheory.setIntersectionRed_singleton`, `PaperLib.InformationTheory.setIntersectionRed_mono_surjective`, `PaperLib.InformationTheory.setIntersectionRed_mono_castSucc`, `PaperLib.InformationTheory.setIntersectionRed_eq_gacsKornerCommonInfo`, `PaperLib.InformationTheory.gacsKornerCommonInfo_le_setIntersectionRed_erase`, `PaperLib.InformationTheory.setIntersectionRed_erase_eq_of_isGacsKornerTight`: Williams–Beer axioms, target-inclusion identity, and Gács–Körner tightness consequences.
- `PaperLib.InformationTheory.exists_bool_gacsKornerCommonInfo_zero_and_pos`, `PaperLib.InformationTheory.exists_bool_setIntersectionRed_target_asymm`: binary benchmarks and strict target-asymmetry witness.

**Literature-linked results**

- *theorem, exact match* — Defines Gács–Körner common information and Gács–Körner tightness of a joint random variable family. (2 declarations; El Gamal & Kim 2010; Salamatian, Cohen & Médard 2016; Csiszár & Körner 2011)
- *theorem, close match* — Proves data-processing monotonicity under deterministic refinement, upper bounds on Gács–Körner common information, and equivalence with target-inclusive set-intersection redundancy. (9 declarations; El Gamal & Kim 2010; Salamatian, Cohen & Médard 2016; Williams & Beer 2010)

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [El Gamal & Kim 2010](https://doi.org/10.48550/arxiv.1001.3404), *Lecture Notes on Network Information Theory*; [Salamatian, Cohen & Médard 2016](https://doi.org/10.48550/arxiv.1604.03877), *Maximum Entropy Functions: Approximate Gacs-Korner for Distributed Compression*; [Williams & Beer 2010](https://doi.org/10.48550/arxiv.1004.2515), *Nonnegative Decomposition of Multivariate Information*


### Trivariate Partial Information Decomposition and Bottleneck Channels

`PaperLib.InformationTheory.MutualInformation.PartialInformation.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/PartialInformation/Decomposition.lean) · 36 public theorems · 6 definitions · 1,084 lines

Trivariate partial information decomposition (PID) atoms—unique information, synergistic information, total correlation, co-information (intersection information), and external information—together with joint mutual information and joint entropy decompositions, target-symmetry transfer under Gács–Körner common information and Gács–Körner tightness, direct vanishing laws, and minimal-sufficient deterministic bottleneck channel theorems.

**Main definitions**

- `PaperLib.InformationTheory.uniqueInfo`, `PaperLib.InformationTheory.synergisticInfo`, `PaperLib.InformationTheory.totalCorrelation`, `PaperLib.InformationTheory.coInformation`, `PaperLib.InformationTheory.externalInfo`, `PaperLib.InformationTheory.TripleCodomain`: trivariate PID atoms, multivariate total correlation, co-information, external information, and 3-way dependent codomain family.

**Main results**

- `PaperLib.InformationTheory.uniqueInfo_add_red`, `PaperLib.InformationTheory.uniqueInfo_nonneg_of_le`, `PaperLib.InformationTheory.uniqueInfo_le_mutualInfoRV`, `PaperLib.InformationTheory.uniqueInfo_comm`: unique information laws.
- `PaperLib.InformationTheory.synergisticInfo_add_uniqueInfo`, `PaperLib.InformationTheory.synergisticInfo_add_red_add_uniqueInfo`, `PaperLib.InformationTheory.synergisticInfo_eq_red_sub_coInformation`, `PaperLib.InformationTheory.synergisticInfo_swap_left`, `PaperLib.InformationTheory.synergisticInfo_swap_target_left`, `PaperLib.InformationTheory.synergisticInfo_swap_target_right`: synergy decompositions and symmetries.
- `PaperLib.InformationTheory.coInformation_eq_mutualInfoRV_sub_condMutualInfoRVReal`, `PaperLib.InformationTheory.coInformation_perm`, `PaperLib.InformationTheory.externalInfo_nonneg`, `PaperLib.InformationTheory.externalInfo_le_shannonEntropyRVReal`: co-information permutation symmetry and external information bounds.
- `PaperLib.InformationTheory.uniqueInfo_gacsKornerCommonInfo_symm`, `PaperLib.InformationTheory.synergisticInfo_gacsKornerCommonInfo_perm`, `PaperLib.InformationTheory.setIntersectionRed_erase_fin3_eq_of_isGacsKornerTight`, `PaperLib.InformationTheory.uniqueInfo_setIntersectionRed_symm_of_isGacsKornerTight`, `PaperLib.InformationTheory.synergisticInfo_setIntersectionRed_perm_of_isGacsKornerTight`: target-symmetry transfer under Gács–Körner common information and tightness.
- `PaperLib.InformationTheory.shannonEntropyRVReal_triple_eq_pid`, `PaperLib.InformationTheory.totalCorrelation_eq_pid`, `PaperLib.InformationTheory.coInformation_eq_pid`: trivariate joint entropy, total correlation, and co-information decompositions.
- `PaperLib.InformationTheory.eq_zero_of_mutualInfoRV_eq_zero`, `PaperLib.InformationTheory.eq_zero_of_condEntropyRVReal_eq_zero`, `PaperLib.InformationTheory.detRefines_of_condMutualInfoRVReal_eq_zero`, `PaperLib.InformationTheory.shannonEntropyRVReal_bottleneck_eq_mutualInfoRV`, `PaperLib.InformationTheory.shannonEntropyRVReal_discarded_eq_condEntropyRVReal`, `PaperLib.InformationTheory.shannonEntropyRVReal_stacked_bottleneck_eq_gacsKornerCommonInfo`: direct vanishing laws and minimal-sufficient deterministic bottleneck theorems.

**Literature-linked results**

- *theorem, exact match* — Defines partial information decomposition atoms (unique and synergistic information), Watanabe total correlation, McGill co-information, and external information. (5 declarations; Williams & Beer 2010; Watanabe 1960; McGill 1954)
- *theorem, exact match* — Proves the Williams–Beer PID identities, permutation symmetry of co-information, triple entropy and total correlation decompositions, and Markov bottleneck formulas. (10 declarations; Williams & Beer 2010; Watanabe 1960; McGill 1954; Dawid 1979)

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Williams & Beer 2010](https://doi.org/10.48550/arxiv.1004.2515), *Nonnegative Decomposition of Multivariate Information*; [Watanabe 1960](https://doi.org/10.1147/rd.41.0066), *Information Theoretical Analysis of Multivariate Correlation*; [McGill 1954](https://doi.org/10.1007/bf02289159), *Multivariate information transmission*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*


### Wyner's Common Information and Exact Common Entropy

`PaperLib.InformationTheory.MutualInformation.PartialInformation.WynerCommonInfo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/PartialInformation/WynerCommonInfo.lean) · 89 public theorems · 12 definitions · 1,053 lines

Wyner's common information $J(X; Y)$ and exact common entropy $G(X; Y)$ for discrete joint probability mass functions on finite product alphabets $X \times Y$ in base-$2$ bits, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.InformationTheory.pmfShannonEntropyBase2`, `PaperLib.InformationTheory.pmfMutualInfoBase2`, `PaperLib.InformationTheory.condEntropyBase2Joint`, `PaperLib.InformationTheory.pmfJointMutualInfoBase2`: base-$2$ PMF Shannon entropy, mutual information, joint conditional entropy $H_2(X, Y \mid W)$, and joint mutual information $I_2((X, Y); W)$.
- `PaperLib.InformationTheory.IsAdmissibleAux`: Markov-chain admissibility predicate $X - W - Y$ requiring `(X, Y)`-marginal $p$ and conditional factorization given $W$.
- `PaperLib.InformationTheory.fstProjAux`, `PaperLib.InformationTheory.sndProjAux`: canonical coordinate-projection admissible auxiliaries $W = X$ and $W = Y$.
- `PaperLib.InformationTheory.pmfWynerCommonInfoBase2Set`, `PaperLib.InformationTheory.pmfWynerCommonInfoBase2`: Wyner's achievable mutual-information set and Wyner's common information $J(p) = \inf_{X - W - Y} I_2((X, Y); W)$.
- `PaperLib.InformationTheory.commonEntropySet`, `PaperLib.InformationTheory.commonEntropy`: achievable auxiliary-entropy set and exact common entropy $G(p) = \inf_{X - W - Y} H_2(W)$.

**Main results**

- `PaperLib.InformationTheory.condProb_eq_prod_of_isAdmissibleAux`, `PaperLib.InformationTheory.fiberCond_map_fst_eq_prod_of_isAdmissibleAux`, `PaperLib.InformationTheory.isAdmissibleAux_iff_condMutualInfoRVReal_eq_zero`: fiberwise product-law and vanishing conditional mutual information $I(X; Y \mid W) = 0$ characterizations of `PaperLib.InformationTheory.IsAdmissibleAux`.
- `PaperLib.InformationTheory.le_pmfWynerCommonInfoBase2_of_forall_type`, `PaperLib.InformationTheory.le_commonEntropy_of_forall_type`: universal alphabet-transfer lower-bound principles across arbitrary finite auxiliary universes.
- `PaperLib.InformationTheory.pmfWynerCommonInfoBase2_nonneg`, `PaperLib.InformationTheory.pmfMutualInfoBase2_le_pmfWynerCommonInfoBase2`, `PaperLib.InformationTheory.pmfWynerCommonInfoBase2_le_commonEntropy`, `PaperLib.InformationTheory.commonEntropy_le_min_entropy`, `PaperLib.InformationTheory.pmfWynerCommonInfoBase2_le_min_entropy`: fundamental sandwich inequalities $0 \le I_2(p) \le J(p) \le G(p) \le \min(H_2(X), H_2(Y))$.
- `PaperLib.InformationTheory.pmfWynerCommonInfoBase2_map_swap`, `PaperLib.InformationTheory.commonEntropy_map_swap`, `PaperLib.InformationTheory.pmfWynerCommonInfoBase2_map_prodCongr`, `PaperLib.InformationTheory.commonEntropy_map_prodCongr`: coordinate-swap symmetry and product-bijection invariance.
- `PaperLib.InformationTheory.pmfWynerCommonInfoBase2_prod`, `PaperLib.InformationTheory.commonEntropy_prod`, `PaperLib.InformationTheory.exists_bool_pmfWynerCommonInfoBase2_zero_and_one`: product vanishing and binary separation witnesses attaining $(0, 0)$ and $(1, 1)$.

**Literature-linked results**

- *theorem, exact match* — Defines base-2 Wyner's common information as the infimum of I_2(X,Y; W) over admissible Markov-factoring auxiliaries. (2 declarations; Kumar, Li & El Gamal 2014; El Gamal & Kim 2010)
- *theorem, close match* — Proves nonnegativity, upper bound by exact common entropy G(X; Y), lower bound I(X; Y) &lt;= J(X; Y), product vanishing, and binary witnesses. (9 declarations; Kumar, Li & El Gamal 2014; El Gamal & Kim 2010)

**Sources**: [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kumar, Li & El Gamal 2014](https://doi.org/10.1109/isit.2014.6874815), *Exact common information*; [El Gamal & Kim 2010](https://doi.org/10.48550/arxiv.1001.3404), *Lecture Notes on Network Information Theory*


### Submodular Information Measures and Conditional Mutual Information

`PaperLib.InformationTheory.MutualInformation.SubmodularInformation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/SubmodularInformation/Basic.lean) · 43 public theorems · 5 definitions · 455 lines

Submodular conditional mutual information, submodular mutual information, chain rules, nonnegativity and monotonicity under submodularity, combinatorial data-processing inequalities, weighted and unweighted set-cover representations, capped cardinality rank functions, and the equivalence between `InformationTheory.IsPolymatroidRank` and `IsPolymatroidFn`.

**Main definitions**

- `PaperLib.InformationTheory.submodCondMutualInfo`, `PaperLib.InformationTheory.submodMutualInfo`: submodular conditional and unconditional mutual information for set functions `Finset E → K`.
- `PaperLib.InformationTheory.setCoverFn`, `PaperLib.InformationTheory.cardSetCoverFn`, `PaperLib.InformationTheory.cappedCardFn`: weighted and unweighted set-cover rank functions and capped cardinality rank functions.

**Main results**

- `PaperLib.InformationTheory.submodMutualInfo_union_right_sub`, `PaperLib.InformationTheory.submodCondMutualInfo_nonneg_of_disjoint`, `PaperLib.InformationTheory.submodCondMutualInfo_nonneg`, `PaperLib.InformationTheory.submodMutualInfo_le_of_cond_eq_zero`, `PaperLib.InformationTheory.submodMutualInfo_le_of_cond_eq_zero_of_disjoint`: chain rule, nonnegativity, monotonicity, and combinatorial data-processing inequalities.
- `PaperLib.InformationTheory.isPolymatroidFn_setCoverFn`, `PaperLib.InformationTheory.submodMutualInfo_setCoverFn`, `PaperLib.InformationTheory.submodCondMutualInfo_setCoverFn`, `PaperLib.InformationTheory.isPolymatroidFn_cardSetCoverFn`, `PaperLib.InformationTheory.isPolymatroidFn_cappedCardFn`: polymatroid properties and closed-form mutual information formulas for set-cover and capped-cardinality functions.
- `PaperLib.InformationTheory.IsPolymatroidRank.isPolymatroidFn`, `PaperLib.InformationTheory.isPolymatroidRank_iff_isPolymatroidFn`: equivalence between real polymatroid rank functions and general polymatroid functions.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Han 1978](https://doi.org/10.1016/s0019-9958(78)90275-9), *Nonnegative entropy measures of multivariate symmetric correlations*


### Six Combinatorial Independence Relations and Hierarchy

`PaperLib.InformationTheory.MutualInformation.SubmodularInformation.Independence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/SubmodularInformation/Independence.lean) · 67 public theorems · 9 definitions · 858 lines

Partial modularity, the six combinatorial independence classes (`SubmodJointIndep`, `SubmodMarginalIndep`, `SubmodPairwiseIndep`, `SubmodSubsetMarginalIndep`, `SubmodModularIndep`, `SubmodSubsetModularIndep`), conditional joint independence (`SubmodCondJointIndep`), the full implication hierarchy on normalized submodular functions, the exact `SubmodModularIndep ↔ SubmodJointIndep ∧ SubmodSubsetModularIndep` characterization, collapse theorems for modular and nonnegative-weight set-cover functions, and concrete polymatroid counterexamples for all seven reverse non-implications.

**Main definitions**

- `PaperLib.InformationTheory.IsSubmodModularOn`: partial modularity condition `\mathcal{M}(S₁, S₂)`.
- `PaperLib.InformationTheory.SubmodJointIndep`, `PaperLib.InformationTheory.SubmodMarginalIndep`, `PaperLib.InformationTheory.SubmodPairwiseIndep`, `PaperLib.InformationTheory.SubmodSubsetMarginalIndep`, `PaperLib.InformationTheory.SubmodModularIndep`, `PaperLib.InformationTheory.SubmodSubsetModularIndep`: the six combinatorial independence relations between finite subsets.
- `PaperLib.InformationTheory.SubmodCondJointIndep`: submodular conditional joint independence given a conditioning subset `C`.

**Main results**

- `PaperLib.InformationTheory.SubmodModularIndep.subsetModularIndep`, `PaperLib.InformationTheory.SubmodModularIndep.jointIndep`, `PaperLib.InformationTheory.SubmodSubsetModularIndep.marginalIndep`, `PaperLib.InformationTheory.SubmodJointIndep.marginalIndep`, `PaperLib.InformationTheory.SubmodJointIndep.marginalIndep_of_monotone`, `PaperLib.InformationTheory.SubmodMarginalIndep.subsetMarginalIndep`, `PaperLib.InformationTheory.SubmodMarginalIndep.subsetMarginalIndep_of_monotone`, `PaperLib.InformationTheory.submodMarginalIndep_iff_subsetMarginalIndep`, `PaperLib.InformationTheory.SubmodSubsetMarginalIndep.pairwiseIndep`, `PaperLib.InformationTheory.SubmodMarginalIndep.pairwiseIndep`, `PaperLib.InformationTheory.submodModularIndep_iff_jointIndep_and_subsetModularIndep`: implication hierarchy and exact characterization of modular independence.
- `PaperLib.InformationTheory.submodModularIndep_of_modular`, `PaperLib.InformationTheory.submodPairwiseIndep_setCoverFn_iff`, `PaperLib.InformationTheory.SubmodPairwiseIndep.jointIndep_of_setCoverFn`, `PaperLib.InformationTheory.submodJointIndep_tfae_of_setCoverFn`: collapse theorems for normalized modular functions and nonnegative-weight set-cover functions.
- `PaperLib.InformationTheory.exists_polymatroid_jointIndep_not_subsetModularIndep`, `PaperLib.InformationTheory.exists_polymatroid_jointIndep_not_modularIndep`, `PaperLib.InformationTheory.exists_polymatroid_subsetModularIndep_not_modularIndep`, `PaperLib.InformationTheory.exists_polymatroid_subsetModularIndep_not_jointIndep`, `PaperLib.InformationTheory.exists_polymatroid_marginalIndep_not_subsetModularIndep`, `PaperLib.InformationTheory.exists_polymatroid_marginalIndep_not_jointIndep`, `PaperLib.InformationTheory.exists_polymatroid_pairwiseIndep_not_marginalIndep`: concrete polymatroid rank counterexamples refuting all seven reverse implications.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Multi-Set Submodular Independence and Total Correlation

`PaperLib.InformationTheory.MutualInformation.SubmodularInformation.MultiSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/SubmodularInformation/MultiSet.lean) · 23 public theorems · 4 definitions · 492 lines

Multi-set submodular total correlation, mutual and pairwise independence of finite set families, nonnegativity and the implication from mutual independence to pairwise independence, multi-set submodular mutual information via alternating inclusion–exclusion, exact evaluation on weighted set-cover functions, and finite polymatroid counterexamples.

**Main declarations**

- `PaperLib.InformationTheory.submodTotalCorr`, `PaperLib.InformationTheory.SubmodMutuallyIndep`, `PaperLib.InformationTheory.SubmodPairwiseSetIndep`: multi-set submodular total correlation, mutual independence, and pairwise independence for finite indexed set families.
- `PaperLib.InformationTheory.submodTotalCorr_nonneg_of_pairwiseDisjoint`, `PaperLib.InformationTheory.submodTotalCorr_nonneg`, `PaperLib.InformationTheory.SubmodMutuallyIndep.pairwiseSetIndep_of_pairwiseDisjoint`, `PaperLib.InformationTheory.SubmodMutuallyIndep.pairwiseSetIndep`: nonnegativity of total correlation and implication from mutual independence to pairwise independence for pairwise disjoint or monotone submodular families.
- `PaperLib.InformationTheory.exists_polymatroid_pairwiseSetIndep_not_mutuallyIndep`: concrete `Fin 3` separation witness showing pairwise independence does not imply mutual independence.
- `PaperLib.InformationTheory.submodMultiMutualInfo`, `PaperLib.InformationTheory.submodMultiMutualInfo_pair`, `PaperLib.InformationTheory.submodMultiMutualInfo_setCoverFn`, `PaperLib.InformationTheory.submodMultiMutualInfo_setCoverFn_eq_zero_iff`, `PaperLib.InformationTheory.submodMultiMutualInfo_setCoverFn_eq_zero_of_pair_zero`, `PaperLib.InformationTheory.exists_cardSetCoverFn_multiMutualInfo_zero_not_pairwiseSetIndep`: multi-set submodular mutual information, binary reduction, weighted set-cover evaluation, and concrete `Fin 3` counterexample showing vanishing multi-set mutual information does not imply pairwise or mutual independence.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Watanabe 1960](https://doi.org/10.1147/rd.41.0066), *Information Theoretical Analysis of Multivariate Correlation*; [Han 1978](https://doi.org/10.1016/s0019-9958(78)90275-9), *Nonnegative entropy measures of multivariate symmetric correlations*


### Conditional Mutual Information, Conditional Multi-Information, and Capacity–Redundancy

`PaperLib.InformationTheory.MutualInformation.TotalCorrelation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/TotalCorrelation/Basic.lean) · 45 public theorems · 4 definitions · 1,222 lines

This module extends `InformationTheory.condMutualInfoRV` from `PaperLib.InformationTheory.KullbackLeibler.ConditionalMutualInfo` with its `condDistrib` integral representation (`PaperLib.InformationTheory.condMutualInfoRV_eq_lintegral_condDistrib`), develops measure-theoretic conditional multi-information (conditional total correlation) $I_{\mathrm{tot}, P}(Y \mid W)$ on standard Borel spaces via regular conditional distributions, together with finite product Markov kernels (`PaperLib.InformationTheory.kernelPi'`), exact chain rules in $\mathbb{R}_{\ge 0}^\infty$ without finiteness hypotheses, conditional data-processing inequalities, the general Capacity–Redundancy identity, and the cluster-partition grouping identity.

**Main declarations**

- `PaperLib.InformationTheory.kernelPiFin`, `PaperLib.InformationTheory.kernelPi'`, `PaperLib.InformationTheory.kernelPi_apply'`: finite indexed product of Markov kernels.
- `PaperLib.InformationTheory.condMutualInfoRV_eq_lintegral_condDistrib`, `PaperLib.InformationTheory.condMutualInfoRV_comp_equiv_left'`, `PaperLib.InformationTheory.condMutualInfoRV_comp_equiv_right'`, `PaperLib.InformationTheory.condMutualInfoRV_comp_equiv_cond`, `PaperLib.InformationTheory.condMutualInfoRV_comp_self_left`, `PaperLib.InformationTheory.condMutualInfoRV_comp_self_right`: `condDistrib` integral representation, equivalence invariance, and deterministic vanishing of conditional mutual information.
- `PaperLib.InformationTheory.condMultiInfoRV`, `PaperLib.InformationTheory.condMultiInfoRV_def`, `PaperLib.InformationTheory.condMultiInfoRV_eq_zero_iff_condDistrib`, `PaperLib.InformationTheory.condMultiInfoRV_eq_zero_iff_iCondIndepFun`: conditional multi-information (total correlation) and characterization of conditional mutual independence.
- `PaperLib.InformationTheory.mutualInfoRV_prod_left`, `PaperLib.InformationTheory.condMutualInfoRV_prod_left'`, `PaperLib.InformationTheory.condMutualInfoRV_le_mutualInfoRV_prod`: exact unconditional and conditional chain rules in $\mathbb{R}_{\ge 0}^\infty$.
- `PaperLib.InformationTheory.condMutualInfoRV_le_of_condIndepFun`, `PaperLib.InformationTheory.condMutualInfoRV_pi_le_sum_of_iCondIndepFun`: conditional data-processing and subadditivity inequalities.
- `PaperLib.InformationTheory.sum_mutualInfoRV_add_condMultiInfoRV`, `PaperLib.InformationTheory.sum_condMutualInfoRV_add_condMultiInfoRV`, `PaperLib.InformationTheory.sum_mutualInfoRV_le_add_multiInfo`, `PaperLib.InformationTheory.sum_condMutualInfoRV_le_add_condMultiInfoRV`: general measure-theoretic Capacity–Redundancy identities and upper bounds.
- `PaperLib.InformationTheory.multiInfo_eq_multiInfo_grouping_add_sum`, `PaperLib.InformationTheory.condMultiInfoRV_eq_condMultiInfoRV_grouping_add_sum`: exact partition grouping identities for total correlation and conditional total correlation.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Watanabe 1960](https://doi.org/10.1147/rd.41.0066), *Information Theoretical Analysis of Multivariate Correlation*; [Han 1978](https://doi.org/10.1016/s0019-9958(78)90275-9), *Nonnegative entropy measures of multivariate symmetric correlations*


### Discrete Total Correlation, Conditional Total Correlation, and Extended-Real Bridge

`PaperLib.InformationTheory.MutualInformation.TotalCorrelation.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/TotalCorrelation/Discrete.lean) · 27 public theorems · 3 definitions · 937 lines

Specializations of real-valued discrete total correlation `InformationTheory.totalCorrelationReal` and `InformationTheory.totalCorrelationRVReal` (from `PaperLib.InformationTheory.Entropy.TotalCorrelation`) to full finite products (`Finset.univ`), real-valued conditional total correlation `PaperLib.InformationTheory.condTotalCorrelationRVReal`, finiteness and exact bridges to the extended-nonnegative functionals `InformationTheory.multiInfo` and `PaperLib.InformationTheory.condMultiInfoRV`, independence characterizations, discrete Capacity–Redundancy identities, and cluster-partition grouping formulas.

**Main declarations**

- `PaperLib.InformationTheory.totalCorrelationReal_univ`, `PaperLib.InformationTheory.totalCorrelationRVReal_univ`, `PaperLib.InformationTheory.totalCorrelationRVReal_eq_totalCorrelationReal`: full-product specializations and pushforward identification of real-valued discrete total correlation.
- `PaperLib.InformationTheory.condTotalCorrelationRVReal`, `PaperLib.InformationTheory.condTotalCorrelationRVReal_def`, `PaperLib.InformationTheory.condTotalCorrelationRVReal_const_right`: real-valued discrete conditional total correlation of random variables.
- `PaperLib.InformationTheory.multiInfo_ne_top_of_fintype`, `PaperLib.InformationTheory.totalCorrelationReal_eq_zero_iff`, `PaperLib.InformationTheory.totalCorrelationRVReal_nonneg`, `PaperLib.InformationTheory.totalCorrelationRVReal_eq_zero_iff_iIndepFun`: finiteness and mutual independence characterization.
- `PaperLib.InformationTheory.condMutualInfoRV_ne_top_of_fintype`, `PaperLib.InformationTheory.toReal_condMutualInfoRV_eq_condMutualInfoRVReal'`, `PaperLib.InformationTheory.condMultiInfoRV_ne_top_of_fintype`, `PaperLib.InformationTheory.toReal_condMultiInfoRV_eq_condTotalCorrelationRVReal`: finiteness and exact real-value bridges for conditional mutual information and conditional total correlation.
- `PaperLib.InformationTheory.condTotalCorrelationRVReal_nonneg`, `PaperLib.InformationTheory.condTotalCorrelationRVReal_eq_zero_iff_iCondIndepFun`: nonnegativity and conditional mutual independence characterization.
- `PaperLib.InformationTheory.sum_toReal_mutualInfoRV_add_condTotalCorrelationRVReal`, `PaperLib.InformationTheory.sum_condMutualInfoRVReal_add_condTotalCorrelationRVReal`: discrete Capacity–Redundancy identities and upper bounds.
- `PaperLib.InformationTheory.totalCorrelationReal_eq_grouping_add_sum`, `PaperLib.InformationTheory.totalCorrelationRVReal_eq_grouping_add_sum`, `PaperLib.InformationTheory.condTotalCorrelationRVReal_eq_grouping_add_sum`: discrete partition grouping identities.
- `PaperLib.InformationTheory.exists_totalCorrelationReal_pos_and_zero`, `PaperLib.InformationTheory.exists_condTotalCorrelationRVReal_pos_and_zero`: explicit positive and zero examples for discrete total correlation and conditional total correlation.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*; [Watanabe 1960](https://doi.org/10.1147/rd.41.0066), *Information Theoretical Analysis of Multivariate Correlation*


### Multivariate Gaussian Total Correlation and Conditional Total Correlation

`PaperLib.InformationTheory.MutualInformation.TotalCorrelation.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/TotalCorrelation/Gaussian.lean) · 13 public theorems · 0 definitions · 436 lines

Closed-form log-determinant formulas for the total correlation and conditional total correlation of nondegenerate multivariate Gaussian laws $\mathcal{N}(m, \Sigma)$, together with correlation determinant identities and log-determinant concavity tangent inequalities for positive-definite matrices.

**Main declarations**

- `PaperLib.Matrix.det_covToCorr`, `PaperLib.Matrix.neg_half_log_det_covToCorr`: determinant and log-determinant identities for the correlation matrix `Matrix.covToCorr S`.
- `PaperLib.Matrix.PosDef.log_det_le_trace_sub_card`, `PaperLib.Matrix.PosDef.log_det_sub_le_trace_inv_mul_sub`, `PaperLib.Matrix.PosSemidef.det_one_add`, `PaperLib.Matrix.PosSemidef.zero_le_log_det_one_add_le_trace`: log-determinant concavity tangent and eigenvalue product identities.
- `PaperLib.InformationTheory.integrable_quad_form_of_memLp`, `PaperLib.InformationTheory.integral_quad_form_sub_of_memLp`: integrability and expectation of shifted Hermitian quadratic forms.
- `PaperLib.InformationTheory.multiInfo_multivariateGaussian_ne_top`, `PaperLib.InformationTheory.toReal_multiInfo_multivariateGaussian`, `PaperLib.InformationTheory.toReal_multiInfo_multivariateGaussian_eq_neg_half_log_det_covToCorr`: closed-form total correlation of $\mathcal{N}(m, \Sigma)$ ($\Sigma \succ 0$).
- `PaperLib.InformationTheory.condMultiInfoRV_sumEquivProd_multivariateGaussian_ne_top`, `PaperLib.InformationTheory.toReal_condMultiInfoRV_sumEquivProd_multivariateGaussian`: closed-form conditional total correlation of jointly Gaussian blocks via the Schur complement.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Watanabe 1960](https://doi.org/10.1147/rd.41.0066), *Information Theoretical Analysis of Multivariate Correlation*


### Linear-Gaussian Channel Capacity Bounds and Rank–Trace Spectral Majorization

`PaperLib.InformationTheory.MutualInformation.TotalCorrelation.LinearGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/TotalCorrelation/LinearGaussian.lean) · 13 public theorems · 2 definitions · 1,422 lines

Unconditional and conditional Gaussian maximum-entropy mutual-information upper bounds for linear-Gaussian channels $Z = A U + \xi$ ($\xi \sim \mathcal{N}(0, \sigma^2 I_m)$ independent of $U$ or $(U, W)$), exact Gaussian attainment, and rank–trace / top-$r$ eigenvalue majorization upper bounds for $\frac{1}{2}\log\det(I_m + M)$.

**Main declarations**

- `PaperLib.InformationTheory.linearGaussianKernel'`: Markov kernel $u \mapsto \mathcal{N}(A u, \sigma^2 I_m)$ of an additive white Gaussian noise linear channel.
- `PaperLib.InformationTheory.klDiv_compProd_linearGaussianKernel_eq`: golden-formula KL divergence identity for a linear-Gaussian channel.
- `PaperLib.InformationTheory.mutualInfo_compProd_linearGaussianKernel_le`, `PaperLib.InformationTheory.mutualInfoRV_linearGaussian_ne_top`, `PaperLib.InformationTheory.toReal_mutualInfoRV_linearGaussian_le`, `PaperLib.InformationTheory.toReal_mutualInfoRV_linearGaussian_eq_of_hasGaussianLaw`: finiteness, Gaussian maximum-entropy capacity bound $I_P(U; Z)_{\mathbb{R}} \le \frac{1}{2}\log\det(I_m + \sigma^{-2} A \Sigma_U A^\top)$, and exact attainment when $U$ has a Gaussian law.
- `PaperLib.InformationTheory.expectedCondCov`, `PaperLib.InformationTheory.posSemidef_expectedCondCov`, `PaperLib.InformationTheory.condMutualInfoRV_linearGaussian_ne_top`, `PaperLib.InformationTheory.toReal_condMutualInfoRV_linearGaussian_le`: conditional expected covariance $\overline{\Sigma}_{U \mid W} = \mathbb{E}[\mathrm{Cov}_P(U \mid W)]$ and conditional linear-Gaussian capacity bound $I_P(U; Z \mid W)_{\mathbb{R}} \le \frac{1}{2}\log\det(I_m + \sigma^{-2} A \overline{\Sigma}_{U \mid W} A^\top)$.
- `PaperLib.Matrix.PosSemidef.half_log_det_one_add_le_rank_mul_log`, `PaperLib.Matrix.PosSemidef.half_log_det_one_add_gram_le_rank_mul_log_eigenvalues₀_zero`, `PaperLib.Matrix.PosSemidef.half_log_det_one_add_gram_le_sum_eigenvalues₀`: rank–trace and top-$r$ sorted-eigenvalue spectral majorization bounds for $\frac{1}{2}\log\det(I_m + M)$.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Generalized V-Information and Optional Ignorance

`PaperLib.InformationTheory.MutualInformation.UsableInformation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/UsableInformation/Basic.lean) · 61 public theorems · 17 definitions · 1,016 lines

This module develops the measure-theoretic foundations of decoder families with optional ignorance, generalized $\mathcal{V}$-utility, and generalized $\mathcal{V}$-information on arbitrary measurable spaces.

**Main declarations**

- Optional ignorance: `PaperLib.InformationTheory.HasOptionalIgnorance`, `PaperLib.InformationTheory.HasCondOptionalIgnorance`, `PaperLib.InformationTheory.HasStrongCondOptionalIgnorance`, `PaperLib.InformationTheory.hasOptionalIgnorance_univ`, `PaperLib.InformationTheory.hasOptionalIgnorance_union`, `PaperLib.InformationTheory.hasOptionalIgnorance_measurable`, `PaperLib.InformationTheory.hasCondOptionalIgnorance_univ`, `PaperLib.InformationTheory.hasCondOptionalIgnorance_union`, `PaperLib.InformationTheory.hasCondOptionalIgnorance_measurable`, `PaperLib.InformationTheory.hasCondOptionalIgnorance_unit_iff`, `PaperLib.InformationTheory.hasStrongCondOptionalIgnorance_measurable`, `PaperLib.InformationTheory.exists_hasOptionalIgnorance_bool`, `PaperLib.InformationTheory.exists_not_hasOptionalIgnorance_bool`.
- Generalized $\mathcal{V}$-utilities and $\mathcal{V}$-information: `PaperLib.InformationTheory.decoderUtilityBase`, `PaperLib.InformationTheory.decoderUtility`, `PaperLib.InformationTheory.genVUtilityBase`, `PaperLib.InformationTheory.genVUtility`, `PaperLib.InformationTheory.genVInfo`, `PaperLib.InformationTheory.genVInfoRV`, `PaperLib.InformationTheory.condDecoderUtilityBase`, `PaperLib.InformationTheory.condDecoderUtility`, `PaperLib.InformationTheory.condGenVUtilityBase`, `PaperLib.InformationTheory.condGenVUtility`, `PaperLib.InformationTheory.condGenVInfo`, `PaperLib.InformationTheory.condGenVInfoRV`.
- Boundedness, monotonicity, nonnegativity, affine equivariance, and `Unit` reduction: `PaperLib.InformationTheory.bddAbove_decoderUtility_of_le`, `PaperLib.InformationTheory.bddAbove_decoderUtilityBase_of_le`, `PaperLib.InformationTheory.bddAbove_condDecoderUtility_of_le`, `PaperLib.InformationTheory.bddAbove_condDecoderUtilityBase_of_le`, `PaperLib.InformationTheory.genVUtility_mem_Icc`, `PaperLib.InformationTheory.genVInfo_mem_Icc`, `PaperLib.InformationTheory.condGenVUtility_mem_Icc`, `PaperLib.InformationTheory.condGenVInfo_mem_Icc`, `PaperLib.InformationTheory.genVUtility_mono`, `PaperLib.InformationTheory.genVUtilityBase_mono`, `PaperLib.InformationTheory.condGenVUtility_mono`, `PaperLib.InformationTheory.condGenVUtilityBase_mono`, `PaperLib.InformationTheory.genVInfo_nonneg`, `PaperLib.InformationTheory.condGenVInfo_nonneg`, `PaperLib.InformationTheory.genVInfo_const_mul`, `PaperLib.InformationTheory.genVInfo_add_const`, `PaperLib.InformationTheory.condGenVInfo_const_mul`, `PaperLib.InformationTheory.condGenVInfo_add_const`, `PaperLib.InformationTheory.condGenVInfo_unit_eq_genVInfo`.
- Independence vanishing and binary classification total-variation identity: `PaperLib.InformationTheory.genVInfo_eq_zero_of_prod`, `PaperLib.InformationTheory.genVInfoRV_eq_zero_of_indepFun`, `PaperLib.InformationTheory.condGenVInfo_eq_zero_of_prod`, `PaperLib.InformationTheory.condGenVInfoRV_eq_zero_of_indepFun_prod`, `PaperLib.InformationTheory.condGenVInfo_eq_zero_of_condIndep_fintype`, `PaperLib.InformationTheory.accuracyUtility`, `PaperLib.InformationTheory.binaryJointMeasure`, `PaperLib.InformationTheory.isProbabilityMeasure_binaryJointMeasure`, `PaperLib.InformationTheory.binaryAccuracy_genVUtilityBase_eq_half`, `PaperLib.InformationTheory.binaryAccuracy_genVUtility_eq_half_add_half_probTvDist`, `PaperLib.InformationTheory.binaryAccuracy_genVInfo_eq_half_probTvDist`.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Vajda 1989](https://openalex.org/W1552416095), *Theory of Statistical Inference and Information*; [Xu, Zhao, Song et al. 2020](https://doi.org/10.48550/arxiv.2002.10689), *A Theory of Usable Information Under Computational Constraints*; [DeGroot 1962](https://doi.org/10.1214/aoms/1177704567), *Uncertainty, Information, and Sequential Experiments*


### Empirical Estimation of Generalized V-Information

`PaperLib.InformationTheory.MutualInformation.UsableInformation.Empirical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/UsableInformation/Empirical.lean) · 43 public theorems · 7 definitions · 700 lines

Flags: 3 formalization caveats

This module develops finite-sample empirical estimators for conditional generalized $\mathcal{V}$-utility and clamped conditional generalized $\mathcal{V}$-information on arbitrary measurable spaces, together with their exact representation as population generalized $\mathcal{V}$-quantities under the empirical sample measure.

**Main declarations**

- Empirical utilities, $\mathcal{V}$-utilities, and unclamped/clamped empirical $\mathcal{V}$-information: `PaperLib.InformationTheory.empUtilityBase`, `PaperLib.InformationTheory.empUtility`, `PaperLib.InformationTheory.empUtility_single`, `PaperLib.InformationTheory.empVUtilityBase`, `PaperLib.InformationTheory.empVUtilityRaw`, `PaperLib.InformationTheory.empVUtility`, `PaperLib.InformationTheory.empGenVInfoRaw`, `PaperLib.InformationTheory.empGenVInfo`, `PaperLib.InformationTheory.empGenVInfo_eq_max_empGenVInfoRaw_zero`.
- Empirical sample measure and population bridge: `PaperLib.InformationTheory.empSampleMeasure`, `PaperLib.InformationTheory.empSampleMeasure_single`, `PaperLib.InformationTheory.isFiniteMeasure_empSampleMeasure`, `PaperLib.InformationTheory.isProbabilityMeasure_empSampleMeasure`, `PaperLib.InformationTheory.condDecoderUtilityBase_empSampleMeasure_eq`, `PaperLib.InformationTheory.condDecoderUtility_empSampleMeasure_eq`, `PaperLib.InformationTheory.condGenVUtilityBase_empSampleMeasure_eq`, `PaperLib.InformationTheory.condGenVUtilityRaw_empSampleMeasure_eq`, `PaperLib.InformationTheory.condGenVInfo_empSampleMeasure_eq`, `PaperLib.InformationTheory.condGenVInfo_empSampleMeasure_single_eq`, `PaperLib.InformationTheory.condDecoderUtilityBase_empSampleMeasure_eq_of_measurable`, `PaperLib.InformationTheory.condDecoderUtility_empSampleMeasure_eq_of_measurable`, `PaperLib.InformationTheory.condGenVUtilityBase_empSampleMeasure_eq_of_measurable`, `PaperLib.InformationTheory.condGenVUtilityRaw_empSampleMeasure_eq_of_measurable`, `PaperLib.InformationTheory.condGenVInfo_empSampleMeasure_eq_of_measurable`.
- Nonnegativity, optional-ignorance invariance, boundedness, and concrete witnesses: `PaperLib.InformationTheory.empGenVInfo_nonneg`, `PaperLib.InformationTheory.empVUtilityBase_le_raw_of_hasCondOptionalIgnorance`, `PaperLib.InformationTheory.empVUtility_eq_raw_of_hasCondOptionalIgnorance`, `PaperLib.InformationTheory.empGenVInfo_eq_raw_of_hasCondOptionalIgnorance`, `PaperLib.InformationTheory.empGenVInfo_eq_condGenVInfo_of_hasCondOptionalIgnorance`, `PaperLib.InformationTheory.empGenVInfo_eq_condGenVInfo_of_measurable`, `PaperLib.InformationTheory.bddAbove_empUtilityBase_of_le`, `PaperLib.InformationTheory.bddAbove_empUtility_of_le`, `PaperLib.InformationTheory.empVUtilityBase_mem_Icc`, `PaperLib.InformationTheory.empVUtilityRaw_mem_Icc`, `PaperLib.InformationTheory.empVUtility_mem_Icc`, `PaperLib.InformationTheory.empGenVInfoRaw_mem_Icc`, `PaperLib.InformationTheory.empGenVInfo_mem_Icc`, `PaperLib.InformationTheory.exists_empGenVInfo_pos`, `PaperLib.InformationTheory.exists_empVUtilityRaw_lt_base`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Xu, Zhao, Song et al. 2020](https://doi.org/10.48550/arxiv.2002.10689), *A Theory of Usable Information Under Computational Constraints*; [Ethayarajh, Choi & Swayamdipta 2021](https://doi.org/10.48550/arxiv.2110.08420), *Understanding Dataset Difficulty with V-Usable Information*


### Predictive V-Entropy, Predictive V-Information, and Shannon Recovery

`PaperLib.InformationTheory.MutualInformation.UsableInformation.Predictive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/MutualInformation/UsableInformation/Predictive.lean) · 52 public theorems · 12 definitions · 1,107 lines

This module develops extended and real-valued predictive $\mathcal{V}$-entropy, predictive $\mathcal{V}$-information (both unconditional and conditional), the log-utility reduction from generalized $\mathcal{V}$-information (for probability-mass-function and density-valued decoders), and finite-alphabet recovery of Shannon entropy, conditional Shannon entropy, and Shannon mutual information. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.InformationTheory.negLogMass`: extended nonnegative negative log-likelihood $\ell(q, y) = (-\log q(y))_+ \in [0, \infty]$.
- `PaperLib.InformationTheory.ePredVEntropyBase`, `PaperLib.InformationTheory.ePredVEntropy`, `PaperLib.InformationTheory.predVEntropyBase`, `PaperLib.InformationTheory.predVEntropy`, `PaperLib.InformationTheory.predVInfo`: extended and real-valued unconditional predictive $\mathcal{V}$-entropies and predictive $\mathcal{V}$-information.
- `PaperLib.InformationTheory.eCondPredVEntropyBase`, `PaperLib.InformationTheory.eCondPredVEntropy`, `PaperLib.InformationTheory.condPredVEntropyBase`, `PaperLib.InformationTheory.condPredVEntropy`, `PaperLib.InformationTheory.condPredVInfo`: extended and real-valued conditional predictive $\mathcal{V}$-entropies and conditional predictive $\mathcal{V}$-information.

**Main results**

- `PaperLib.InformationTheory.negLogMass_apply_of_ne_zero`, `PaperLib.InformationTheory.negLogMass_apply_zero`, `PaperLib.InformationTheory.negLogMass_ne_top_iff`, `PaperLib.InformationTheory.toReal_negLogMass`: evaluation, finiteness, and real projection of `negLogMass`.
- `PaperLib.InformationTheory.ePredVEntropyBase_anti`, `PaperLib.InformationTheory.ePredVEntropy_anti`, `PaperLib.InformationTheory.predVEntropyBase_anti`, `PaperLib.InformationTheory.predVEntropy_anti`, `PaperLib.InformationTheory.eCondPredVEntropyBase_anti`, `PaperLib.InformationTheory.eCondPredVEntropy_anti`, `PaperLib.InformationTheory.condPredVEntropyBase_anti`, `PaperLib.InformationTheory.condPredVEntropy_anti`: antitonicity in the predictive family.
- `PaperLib.InformationTheory.ePredVEntropy_le_ePredVEntropyBase`, `PaperLib.InformationTheory.predVInfo_nonneg`, `PaperLib.InformationTheory.eCondPredVEntropy_le_eCondPredVEntropyBase`, `PaperLib.InformationTheory.condPredVInfo_nonneg`, `PaperLib.InformationTheory.ePredVEntropy_eq_ePredVEntropyBase_of_prod`, `PaperLib.InformationTheory.predVInfo_eq_zero_of_prod`, `PaperLib.InformationTheory.ePredVEntropy_eq_ePredVEntropyBase_of_prod_countable`, `PaperLib.InformationTheory.predVInfo_eq_zero_of_prod_countable`, `PaperLib.InformationTheory.eCondPredVEntropy_eq_eCondPredVEntropyBase_of_prod`, `PaperLib.InformationTheory.condPredVInfo_eq_zero_of_prod`: optional-ignorance bounds and vanishing under product probability measures.
- `PaperLib.InformationTheory.genVUtilityBase_log_eq_neg_predVEntropyBase`, `PaperLib.InformationTheory.genVUtility_log_eq_neg_predVEntropy`, `PaperLib.InformationTheory.genVInfo_log_eq_predVInfo`, `PaperLib.InformationTheory.condGenVUtilityBase_log_eq_neg_condPredVEntropyBase`, `PaperLib.InformationTheory.condGenVUtility_log_eq_neg_condPredVEntropy`, `PaperLib.InformationTheory.condGenVInfo_log_eq_condPredVInfo`, `PaperLib.InformationTheory.condGenVUtilityBase_log_density_eq`, `PaperLib.InformationTheory.condGenVUtility_log_density_eq`, `PaperLib.InformationTheory.condGenVInfo_log_density_eq`, `PaperLib.InformationTheory.exists_condGenVInfo_log_density_pos`: log-utility reductions from generalized $\mathcal{V}$-information and positive log-density separation on `Bool`.
- `PaperLib.InformationTheory.ePredVEntropyBase_univ_eq_shannonEntropy`, `PaperLib.InformationTheory.predVEntropyBase_univ_eq_shannonEntropyReal`, `PaperLib.InformationTheory.ePredVEntropy_univ_eq_ofReal_condEntropyReal`, `PaperLib.InformationTheory.predVEntropy_univ_eq_condEntropyReal`, `PaperLib.InformationTheory.predVInfo_univ_eq_toReal_mutualInfo`, `PaperLib.InformationTheory.exists_predVInfo_bool_pos_and_zero`, `PaperLib.InformationTheory.exists_predVInfo_bool_restricted_zero`: finite-alphabet Shannon recovery and Boolean separation results.

**Sources**: [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*; [Shannon 1948](https://doi.org/10.1002/j.1538-7305.1948.tb01338.x), *A Mathematical Theory of Communication*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


