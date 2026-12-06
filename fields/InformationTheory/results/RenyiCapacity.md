# Renyi Capacity

Area `PaperLib.InformationTheory.RenyiCapacity` of DeepMind's PaperLib: 7 modules, 153 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 30 | Discrete Channel Rényi Capacities: Foundations and Sibson Mutual Information |
| `Continuity` | 10 | Boundary Continuity of Rényi Channel Capacity at Orders $0$ and $\infty$ |
| `Endpoints` | 53 | Endpoint Rényi Capacities and Fractional Packing Duality |
| `InformationRadius` | 8 | Information Radius Representation Across All Extended Rényi Orders |
| `Minimax` | 16 | Sibson Tilted Output Distributions, KKT Optimality, and Csiszár Minimax Duality |
| `Product` | 6 | Tensor Product Channels and Additivity of Rényi Channel Capacity |
| `Variational` | 30 | Young–Legendre Power Duality and Arimoto Variational Formulas |

### Discrete Channel Rényi Capacities: Foundations and Sibson Mutual Information

`PaperLib.InformationTheory.RenyiCapacity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/Basic.lean) · 30 public theorems · 4 definitions · 697 lines

This module develops natural-logarithm Shannon capacity $C_{\mathrm{nat}}(W)$ built on `InformationTheory.channelMutualInfoNat`, the kernel bridge connecting discrete channels with measure-theoretic Rényi divergence and Sibson mutual information, the finite-alphabet channel Sibson mutual information $I_\alpha(p, W)$ with closed-form properties, and the extended-order Rényi channel capacity $R_\alpha(W) = \sup_{p \in \mathrm{PMF}(X)} I_\alpha(p, W)$ for $\alpha \in [0, \infty]$.

**Main declarations**

- `InformationTheory.natInfoCapacity`, `InformationTheory.natInfoCapacity_def`, `InformationTheory.bddAbove_range_channelMutualInfoNat`, `InformationTheory.channelMutualInfoNat_le_natInfoCapacity`, `InformationTheory.natInfoCapacity_eq_log_two_mul_infoCapacity`, `InformationTheory.natInfoCapacity_nonneg`, `InformationTheory.exists_isMaxOn_channelMutualInfoNat`: natural-logarithm Shannon capacity $C_{\mathrm{nat}}(W)$ over `InformationTheory.channelMutualInfoNat` and attainment on $\mathrm{PMF}(X)$.
- `InformationTheory.comp_discreteChannelToKernel`, `InformationTheory.compProd_discreteChannelToKernel`: composition and semidirect product bridges for `discreteChannelToKernel` on `DiscreteChannel`.
- `InformationTheory.channelSibsonMutualInfo`, `InformationTheory.channelSibsonMutualInfo_def`, `InformationTheory.ofReal_channelSibsonMutualInfo`, `InformationTheory.channelSibsonMutualInfo_eq_toReal_sibsonMutualInfo`, `InformationTheory.sibsonPartitionSum`, `InformationTheory.sibsonPartitionSum_def`, `InformationTheory.sibsonPartitionSum_pos`, `InformationTheory.channelSibsonMutualInfo_ofReal_eq`, `InformationTheory.channelSibsonMutualInfo_nonneg`, `InformationTheory.channelSibsonMutualInfo_le_log_card_right`, `InformationTheory.channelSibsonMutualInfo_le_log_card_left`, `InformationTheory.channelSibsonMutualInfo_pure`, `InformationTheory.channelSibsonMutualInfo_mono`: finite-alphabet channel Sibson mutual information $I_\alpha(p, W)$ and its analytic properties.
- `InformationTheory.renyiCapacity`, `InformationTheory.renyiCapacity_def`, `InformationTheory.bddAbove_range_channelSibsonMutualInfo`, `InformationTheory.channelSibsonMutualInfo_le_renyiCapacity`, `InformationTheory.renyiCapacity_nonneg`, `InformationTheory.renyiCapacity_le_log_card`, `InformationTheory.renyiCapacity_le_log_card_left`, `InformationTheory.renyiCapacity_eq_zero_of_isEmpty`, `InformationTheory.renyiCapacity_mono`, `InformationTheory.exists_isMaxOn_channelSibsonMutualInfo_of_pos`: extended-order Rényi channel capacity $R_\alpha(W)$ across $\alpha \in [0, \infty]$.

**Literature-linked results**

- *theorem, exact match* — Bridges finite-alphabet channel Sibson MI with measure-level sibsonMutualInfo and proves nonnegativity, min(log|X|, log|Y|) upper bounds, monotonicity in α ∈ [0, ∞], and attainment of an optimal input PMF for α > 0. (6 declarations; Csiszár 1995)

**Sources**: [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*; [Nakiboğlu 2019](https://doi.org/10.1109/tit.2018.2861002), *The Rényi Capacity and Center*


### Boundary Continuity of Rényi Channel Capacity at Orders $0$ and $\infty$

`PaperLib.InformationTheory.RenyiCapacity.Continuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/Continuity.lean) · 10 public theorems · 1 definitions · 397 lines

This module establishes quantitative bounds and boundary limit theorems for the finite-alphabet Rényi channel capacity $R_\alpha(W)$ at the two extreme orders $\alpha = 0$ and $\alpha = \infty$:

1. **Minimum Positive Transition Weight and Right-Continuity at $\alpha = 0$**: defining the minimum positive transition probability $w_{\min}(W) \in (0, 1]$, we prove the quantitative subcritical upper bound $$I_\alpha(p, W) \le I_0(p, W) + \frac{\alpha}{1 - \alpha} \bigl(-\log w_{\min}(W) + \log |Y|\bigr)$$ for all $0 < \alpha < 1$, deduce $R_0(W) \le R_\alpha(W) \le R_0(W) + \frac{\alpha}{1 - \alpha} (-\log w_{\min}(W) + \log |Y|)$, and conclude right-continuity $\lim_{\alpha \downarrow 0} R_\alpha(W) = R_0(W)$ both along $\alpha \in \mathbb{R}_{>0}$ and along $\alpha \in (0, \infty]$.
2. **Limit at $\alpha = \infty$**: comparing $I_\alpha(U_X, W)$ under the uniform input distribution with $R_\infty(W) = \log \sum_{y \in Y} \max_{x \in X} W(y \mid x)$, we prove $\lim_{\alpha \to \infty} R_\alpha(W) = R_\infty(W)$ both along $\alpha \in \mathbb{R}$ and along $\alpha \in [0, \infty]$.

**Main declarations**

- `InformationTheory.minPosTransitionProb`, `InformationTheory.minPosTransitionProb_def`, `InformationTheory.minPosTransitionProb_pos`, `InformationTheory.minPosTransitionProb_le_one`, `InformationTheory.minPosTransitionProb_le`: minimum positive transition weight $w_{\min}(W)$ of a discrete channel.
- `InformationTheory.channelSibsonMutualInfo_le_zero_add`, `InformationTheory.renyiCapacity_le_zero_add`, `InformationTheory.tendsto_renyiCapacity_ofReal_nhdsGT_zero`, `InformationTheory.tendsto_renyiCapacity_nhdsGT_zero`: quantitative order-$0$ sandwich and right-continuity $\lim_{\alpha \downarrow 0} R_\alpha(W) = R_0(W)$.
- `InformationTheory.tendsto_renyiCapacity_ofReal_atTop`, `InformationTheory.tendsto_renyiCapacity_nhdsLT_top`: limit at infinity $\lim_{\alpha \to \infty} R_\alpha(W) = R_\infty(W)$.

**Literature-linked results**

- *theorem, exact match* — Proves the quantitative upper bound via w_min(W), right-continuity lim_{α ↓ 0} R_α(W) = R₀(W), and left-continuity lim_{α → ∞} R_α(W) = R_∞(W). (5 declarations; Nakiboğlu 2019)

**Sources**: [Nakiboğlu 2019](https://doi.org/10.1109/tit.2018.2861002), *The Rényi Capacity and Center*; [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*


### Endpoint Rényi Capacities and Fractional Packing Duality

`PaperLib.InformationTheory.RenyiCapacity.Endpoints` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/Endpoints.lean) · 53 public theorems · 6 definitions · 1,457 lines

This module evaluates the channel Sibson mutual information $I_\alpha(p, W)$ and Rényi channel capacity $R_\alpha(W)$ at the three boundary and critical orders $\alpha \in \{1, \infty, 0\}$ and establishes Shannon–Lovász–Csiszár–Körner hypergraph linear-programming duality at order zero:

1. **Order $\alpha = 1$**: $I_1(p, W) = I_{\mathrm{nat}}(p, W) = (\log 2)\, I(p, W)$, the Kullback–Leibler Pythagorean decomposition $D_1(p \ltimes W \Vert p \times q) = D_1(p W \Vert q) + I_{\mathrm{nat}}(p, W)$ with unique attainment at $q = p W$, and equality $R_1(W) = C_{\mathrm{nat}}(W) = (\log 2)\, C(W)$ with simplex attainment.
2. **Order $\alpha = \infty$**: $I_\infty(p, W) = \log \sum_{y \in Y} \max_{x \in \mathrm{supp}(p)} W(y \mid x)$, unique attainment at the tilted output distribution `sibsonInfTiltedPMF p W`, and closed-form capacity $R_\infty(W) = \log \sum_{y \in Y} \max_{x \in X} W(y \mid x)$ attained by every strictly positive input distribution.
3. **Order $\alpha = 0$ and Fractional Packing Duality**: $I_0(p, W) = -\log \max_{y \in Y} w_p(y)$ where $w_p(y) = \sum_{x : W(y \mid x) > 0} p(x)$, simplex continuity, the minimax formula $R_0(W) = -\log \min_{p \in \mathrm{PMF}(X)} \max_{y \in Y} w_p(y)$, strong LP duality $\alpha(W) \le \alpha^*(W) = \tau^*(W) \le \chi_{\mathrm{cov}}(W) \le |Y|$ proved via Hahn–Banach hyperplane separation in `EuclideanSpace ℝ Y`, the logarithmic identifications $R_0(W) = \log \alpha^*(W) = \log \tau^*(W)$, and positivity criteria for $R_0(W) > 0$.

**Main declarations**

- `InformationTheory.channelSibsonMutualInfo_one_eq_channelMutualInfoNat`, `InformationTheory.channelSibsonMutualInfo_one_eq_log_two_mul`, `InformationTheory.renyiDiv_one_compProd_prod_eq_add`, `InformationTheory.renyiDiv_one_compProd_prod_eq_iff`, `InformationTheory.renyiCapacity_one_eq_natInfoCapacity`, `InformationTheory.renyiCapacity_one_eq_log_two_mul_infoCapacity`, `InformationTheory.exists_isMaxOn_channelSibsonMutualInfo_one`: order-$1$ identifications, Pythagorean decomposition, and capacity attainment.
- `InformationTheory.sibsonInfTiltedPMF`, `InformationTheory.sibsonInfTiltedPMF_def`, `InformationTheory.sibsonInfTiltedPMF_apply`, `InformationTheory.channelSibsonMutualInfo_top_eq`, `InformationTheory.renyiDiv_top_compProd_prod_eq_iff`, `InformationTheory.renyiCapacity_top_eq_log_sum_sup`, `InformationTheory.channelSibsonMutualInfo_top_eq_renyiCapacity_top_of_pos`: order-$\infty$ evaluation, unique tilted-output attainment, and positive-support capacity attainment.
- `InformationTheory.channelZeroWeight`, `InformationTheory.channelZeroWeight_def`, `InformationTheory.channelSibsonMutualInfo_zero_eq`, `InformationTheory.continuousOn_channelSibsonMutualInfo_zero`, `InformationTheory.continuous_channelSibsonMutualInfo_zero`, `InformationTheory.renyiCapacity_zero_eq_neg_log_min_max`, `InformationTheory.exists_isMaxOn_channelSibsonMutualInfo_zero`: order-$0$ output-neighborhood weight evaluation, continuity, and minimax capacity attainment.
- `InformationTheory.fractionalPackingNumber`, `InformationTheory.fractionalPackingNumber_def`, `InformationTheory.fractionalTransversalNumber`, `InformationTheory.fractionalTransversalNumber_def`, `InformationTheory.zeroErrorIndependenceNumber`, `InformationTheory.zeroErrorIndependenceNumber_def`, `InformationTheory.outputCoverNumber`, `InformationTheory.outputCoverNumber_def`, `InformationTheory.fractionalPackingNumber_eq_fractionalTransversalNumber`, `InformationTheory.one_le_zeroErrorIndependenceNumber`, `InformationTheory.zeroErrorIndependenceNumber_le_fractionalPackingNumber`, `InformationTheory.fractionalTransversalNumber_le_outputCoverNumber`, `InformationTheory.outputCoverNumber_le_card`, `InformationTheory.renyiCapacity_zero_eq_log_fractionalPackingNumber`, `InformationTheory.renyiCapacity_zero_eq_log_fractionalTransversalNumber`, `InformationTheory.renyiCapacity_zero_pos_iff`: fractional packing and transversal LP duality and order-zero Rényi capacity characterizations.

**Literature-linked results**

- *theorem, exact match* — Proves R₁(W) = C_nat(W), the order-∞ log-sum-max formula, R₀(W) = log τ*(W) via fractional packing/transversal LP duality, and the complete TFAE characterization of R₀(W) > 0. (5 declarations; Csiszár 1995)

**Sources**: [Lovász 1979](https://doi.org/10.1109/tit.1979.1055985), *On the Shannon capacity of a graph*; [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*; [Csiszár & Körner 2011](https://doi.org/10.1017/cbo9780511921889), *Information Theory: Coding Theorems for Discrete Memoryless Systems*


### Information Radius Representation Across All Extended Rényi Orders

`PaperLib.InformationTheory.RenyiCapacity.InformationRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/InformationRadius.lean) · 8 public theorems · 0 definitions · 813 lines

This module completes the minimax information-radius characterization of finite-alphabet Rényi channel capacity across the entire extended interval $\alpha \in [0, \infty]$:

**Main declarations**

- `InformationTheory.isMaxOn_channelSibsonMutualInfo_one_iff_kkt`: Kemperman's KKT optimality criterion at $\alpha = 1$.
- `InformationTheory.isMinOn_iSup_renyiDiv_one_iff_eq_channelOutputPMF`: unique minimax output attainment at $q^* = p^* W$ for $\alpha = 1$.
- `InformationTheory.isMinOn_iSup_renyiDiv_top_iff_eq_sibsonInfTiltedPMF`: unique minimax output attainment at `sibsonInfTiltedPMF (PMF.uniformFintype X) W` for $\alpha = \infty$.
- `InformationTheory.exists_isMaxOn_iInf_output_zero`, `InformationTheory.renyiCapacity_zero_eq_neg_log_iSup_iInf_output`: attainment and logarithmic maximin formula $R_0(W) = -\log \max_q \min_x \sum_{y : W(y \mid x) > 0} q(y)$ at $\alpha = 0$.
- `InformationTheory.ofReal_renyiCapacity_eq_iInf_iSup_renyiDiv`, `InformationTheory.renyiCapacity_eq_toReal_iInf_iSup_renyiDiv`, `InformationTheory.exists_isMinOn_iSup_renyiDiv`: unified information-radius identity and output-center attainment across all $\alpha \in [0, \infty]$.

**Literature-linked results**

- *theorem, exact match* — Completes the minimax information-radius identity across all extended orders α ∈ [0, ∞], including endpoint KKT/center characterizations at α = 0, 1, ∞ and existence of a minimizing Rényi center q*. (7 declarations; Csiszár 1995)

**Sources**: [Sibson 1969](https://doi.org/10.1007/bf00537520), *Information radius*; [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*


### Sibson Tilted Output Distributions, KKT Optimality, and Csiszár Minimax Duality

`PaperLib.InformationTheory.RenyiCapacity.Minimax` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/Minimax.lean) · 16 public theorems · 1 definitions · 1,386 lines

This module develops the Sibson output geometry and minimax theory of finite-alphabet Rényi channel capacity $R_\alpha(W)$:

1. **Sibson Tilted PMF and KKT Optimality**: the discrete tilted output distribution $q_{\alpha, p}^*$, Pythagorean decomposition and unique attainment of $I_\alpha(p, W)$, Karush–Kuhn–Tucker optimality conditions, and uniqueness of the capacity-achieving output law.
2. **Csiszár Minimax Duality and Exponential Rényi Centers**: input-supremum reduction across all extended orders $\alpha \in [0, \infty]$, Csiszár's minimax identity, unique output minimizer characterization, and exponential Rényi-center representations in both $0 < \alpha < 1$ and $\alpha > 1$ (including full output domination in the supercritical regime).

**Main declarations**

- `InformationTheory.sibsonTiltedPMF`, `InformationTheory.sibsonTiltedPMF_def`, `InformationTheory.sibsonTiltedPMF_apply`, `InformationTheory.toReal_sibsonTiltedPMF_apply`, `InformationTheory.sibsonTiltedPMF_toMeasure_eq`, `InformationTheory.renyiDiv_compProd_prod_eq_add_sibson_pmf`, `InformationTheory.renyiDiv_compProd_prod_eq_channelSibsonMutualInfo_iff`, `InformationTheory.isMaxOn_channelSibsonMutualInfo_iff_kkt`, `InformationTheory.sibsonTiltedPMF_eq_of_isMaxOn`: Sibson tilted PMF, KKT optimality, and uniqueness of the optimal output law.
- `InformationTheory.iSup_pmf_renyiDiv_eq_iSup_input`, `InformationTheory.renyiCapacity_eq_iInf_iSup_renyiDiv_of_pos`, `InformationTheory.isMinOn_iSup_renyiDiv_iff_eq_sibsonTiltedPMF`, `InformationTheory.exists_renyiCenter_of_lt_one`, `InformationTheory.exp_sub_one_mul_renyiCapacity_eq_iSup_iInf`, `InformationTheory.exists_renyiCenter_of_one_lt`, `InformationTheory.exp_sub_one_mul_renyiCapacity_eq_iInf_iSup`, `InformationTheory.ennreal_exp_sub_one_mul_renyiCapacity_eq_iInf_iSup`: Csiszár minimax duality and exponential Rényi-center representations.

**Literature-linked results**

- *theorem, exact match* — Proves the discrete Sibson identity, KKT characterization of maximizing inputs, uniqueness of the optimal Sibson-tilted output PMF, minimax equality R_α(W) = inf_q sup_x D_α(W(·|x) ‖ q) for positive finite orders, and existence of Rényi centers for both α &lt; 1 and α > 1. (7 declarations; Csiszár 1995)

**Sources**: [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*; [Nakiboğlu 2019](https://doi.org/10.1109/tit.2018.2861002), *The Rényi Capacity and Center*; [Sibson 1969](https://doi.org/10.1007/bf00537520), *Information radius*


### Tensor Product Channels and Additivity of Rényi Channel Capacity

`PaperLib.InformationTheory.RenyiCapacity.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/Product.lean) · 6 public theorems · 0 definitions · 677 lines

This module establishes exact additivity of both Sibson mutual information and extended-order Rényi channel capacity on the canonical independent parallel product `channelProd W₁ W₂` across all orders $\alpha \in [0, \infty]$:

1. **Product Channel and Sibson Mutual Information**: for $W_1 : X_1 \to \mathcal{P}(Y_1)$ and $W_2 : X_2 \to \mathcal{P}(Y_2)$, `channelProd W₁ W₂` satisfies $$I_\alpha(p_1 \times p_2, W_1 \times W_2) = I_\alpha(p_1, W_1) + I_\alpha(p_2, W_2)$$ for all $\alpha \in [0, \infty]$.
2. **Additivity of Rényi Channel Capacity**: for nonempty finite input alphabets $X_1, X_2$, $$R_\alpha(W_1 \times W_2) = R_\alpha(W_1) + R_\alpha(W_2)$$ across every extended order $\alpha \in [0, \infty]$ ($\alpha = 0$ via fractional transversal duality, $\alpha = 1$ via subadditivity of Shannon channel capacity, $\alpha \in (0, 1) \cup (1, \infty)$ via Csiszár minimax duality and tensorization of Rényi divergence, and $\alpha = \infty$ via the column-maximum closed form).
3. **Additivity on $n$-Fold Memoryless Extensions**: for every $n \in \mathbb{N}$ and every finite-alphabet channel $W$, $$R_\alpha(W^{\otimes n}) = n \, R_\alpha(W)$$ for all $\alpha \in [0, \infty]$.

**Main declarations**

- `InformationTheory.channelProd_apply_pair`, `InformationTheory.toReal_channelProd_apply`: pointwise transition evaluations for `channelProd W₁ W₂`.
- `InformationTheory.channelSibsonMutualInfo_channelProd`: additivity of Sibson mutual information on product inputs and product channels for all $\alpha \in [0, \infty]$.
- `InformationTheory.renyiCapacity_channelProd`: additivity $R_\alpha(W_1 \times W_2) = R_\alpha(W_1) + R_\alpha(W_2)$ for all $\alpha \in [0, \infty]$.
- `InformationTheory.renyiCapacity_congr_equiv`, `InformationTheory.renyiCapacity_dmcExtend`: equivalence invariance and $n$-fold memoryless additivity $R_\alpha(W^{\otimes n}) = n \, R_\alpha(W)$ for all $\alpha \in [0, \infty]$.

**Literature-linked results**

- *theorem, exact match* — Proves entrywise product-channel evaluation, additivity of Sibson mutual information on product inputs, exact additivity R_α(W₁ × W₂) = R_α(W₁) + R_α(W₂), invariance under input/output bijections, and n-fold DMC scaling R_α(W^{⊗ n}) = n R_α(W). (5 declarations; Csiszár 1995)

**Sources**: [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*; [Nakiboğlu 2019](https://doi.org/10.1109/tit.2018.2861002), *The Rényi Capacity and Center*


### Young–Legendre Power Duality and Arimoto Variational Formulas

`PaperLib.InformationTheory.RenyiCapacity.Variational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/InformationTheory/RenyiCapacity/Variational.lean) · 30 public theorems · 3 definitions · 976 lines

This module develops the convex-analytic variational framework for finite-alphabet Rényi channel capacity $R_\alpha(W)$ across finite non-unit orders $\alpha \in (0, 1) \cup (1, \infty)$:

1. **Young–Legendre Power Duality**: scalar Young–Legendre conjugate inequalities and variational identities in both $r > 1$ and $0 < r < 1$, together with simplex Hölder–Legendre representations on nonempty finite alphabets in $\mathbb{R}$ and $[0, \infty]$.
2. **Norm-Power and Arimoto Variational Formulas**: optimization of $Z_\alpha(p, W)$ over $\mathrm{PMF}(X)$ and Arimoto's two-variable variational representations over $(p, V)$.

**Main declarations**

- `InformationTheory.young_inequality_rpow`, `InformationTheory.young_inequality_rpow_eq_iff`, `InformationTheory.rpow_eq_iSup_legendre`, `InformationTheory.young_inequality_rpow_lt_one`, `InformationTheory.young_inequality_rpow_lt_one_eq_iff`, `InformationTheory.rpow_eq_legendre_of_lt_one_of_pos`, `InformationTheory.rpow_eq_iInf_legendre_of_lt_one`, `InformationTheory.sum_mul_rpow_le_of_lt_one`, `InformationTheory.exists_isMaxOn_sum_mul_rpow_of_lt_one`, `InformationTheory.rpow_sum_rpow_inv_eq_iSup_of_lt_one`, `InformationTheory.le_sum_mul_rpow_of_one_lt`, `InformationTheory.exists_isMinOn_sum_mul_rpow_of_one_lt`, `InformationTheory.rpow_sum_rpow_inv_eq_iInf_of_one_lt`, `InformationTheory.exists_ennreal_sum_mul_rpow_eq_of_one_lt`, `InformationTheory.ennreal_rpow_sum_rpow_inv_eq_iInf_of_one_lt`: Young–Legendre power duality and simplex Hölder–Legendre representations.
- `InformationTheory.isMaxOn_channelSibsonMutualInfo_iff_isMinOn_sibsonPartitionSum_of_lt_one`, `InformationTheory.isMaxOn_channelSibsonMutualInfo_iff_isMaxOn_sibsonPartitionSum_of_one_lt`, `InformationTheory.exists_isMinOn_sibsonPartitionSum_of_lt_one`, `InformationTheory.renyiCapacity_eq_log_iInf_sibsonPartitionSum_of_lt_one`, `InformationTheory.exists_isMaxOn_sibsonPartitionSum_of_one_lt`, `InformationTheory.renyiCapacity_eq_log_iSup_sibsonPartitionSum_of_one_lt`, `InformationTheory.arimotoObjective`, `InformationTheory.arimotoObjective_def`, `InformationTheory.earimotoObjective`, `InformationTheory.earimotoObjective_def`, `InformationTheory.exists_earimotoObjective_eq_of_lt_one`, `InformationTheory.ofReal_sibsonPartitionSum_eq_iInf_earimotoObjective_of_lt_one`, `InformationTheory.sibsonPartitionSum_eq_iInf_arimotoObjective_of_lt_one`, `InformationTheory.sibsonPartitionSum_eq_iSup_arimotoObjective_of_one_lt`, `InformationTheory.earimoto_variational_lt_one`, `InformationTheory.arimoto_variational_lt_one`, `InformationTheory.arimoto_variational_one_lt`: norm-power and Arimoto variational formulas.

**Literature-linked results**

- *theorem, exact match* — Proves Young and Legendre–Fenchel power inequalities and establishes the exact Arimoto variational representations of the Sibson partition sum and Rényi capacity for both α ∈ (0, 1) and α > 1. (8 declarations; Csiszár 1995)

**Sources**: [Csiszár 1995](https://doi.org/10.1109/18.370121), *Generalized cutoff rates and Rényi's information measures*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nakiboğlu 2019](https://doi.org/10.1109/tit.2018.2861002), *The Rényi Capacity and Center*


