# Whitening

Area `PaperLib.Statistics.Whitening` of DeepMind's PaperLib: 5 modules, 152 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 58 | Whitening Matrices, Variance–Correlation Decomposition, and Cross-Moments |
| `PCAOptimality` | 17 | Compression Majorization Optimality of PCA and PCA-cor Whitening |
| `Procedures` | 29 | Canonical Whitening Procedures and Cholesky Triangular Uniqueness |
| `RotationalFreedom` | 29 | Rotational Freedom in Whitening and Positive-Definite Uniqueness |
| `ZCAOptimality` | 19 | Unique Trace and Least-Squares Optimality of ZCA and ZCA-cor Whitening |

### Whitening Matrices, Variance–Correlation Decomposition, and Cross-Moments

`PaperLib.Statistics.Whitening.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Whitening/Basic.lean) · 58 public theorems · 9 definitions · 574 lines

Flags: 1 formalization caveat

Foundational definitions and algebraic identities for whitening (sphering) transformations of a positive-definite covariance matrix $\Sigma \in \mathbb{R}^{\iota \times \iota}$.

**Main declarations**

- `Matrix.IsWhiteningMatrix`: predicate `W * Σ * Wᵀ = 1` characterizing matrices `W` that sphere a covariance matrix `Σ` to the identity covariance, together with the precision Gram equivalence `IsWhiteningMatrix Σ W ↔ Wᵀ * W = Σ⁻¹` for positive-definite `Σ`.
- `Matrix.varDiag`, `Matrix.varDiagSqrt`, `Matrix.varDiagInvSqrt`: the diagonal variance matrix $V = \mathrm{diag}(\Sigma_{ii})$, its positive square root $V^{1/2}$, and its inverse square root $V^{-1/2}$.
- `Matrix.covSqrt` and `Matrix.posDefInvSqrt`: the unique positive-semidefinite symmetric matrix square root $\Sigma^{1/2}$ and positive-definite inverse square root $\Sigma^{-1/2}$.
- `Matrix.covToCorr`: the correlation matrix $P = V^{-1/2} \Sigma V^{-1/2}$, proved positive definite, standardized (`Matrix.IsStandardized`), in `Matrix.elliptope` on `Fin d`, and satisfying the reconstruction identity $V^{1/2} P V^{1/2} = \Sigma$.
- `Matrix.whitenCrossCov` and `Matrix.whitenCrossCorr`: the cross-covariance matrix $\Phi = W \Sigma$ and cross-correlation matrix $\Psi = W \Sigma V^{-1/2}$ between whitened and original coordinates, together with the squared multiple-correlation column-sum identity $\Psi^T \Psi = P$ and $\sum_i \Psi_{ij}^2 = 1$.
- `Matrix.exists_nontrivial_whiteningMatrix_witnesses`: `[Nontrivial]` positive and negative witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Equivalence W Sigma W^T = I &lt;-> W^T W = Sigma^{-1}, positive definiteness and elliptope membership of covToCorr, and column-sum identity Psi^T Psi = P for whitened-to-original cross-correlations. (58 declarations; Eldar & Oppenheim 2003; Hyvärinen, Karhunen & Oja 2001; Horn & Johnson 2012)

**Sources**: [Hyvärinen, Karhunen & Oja 2001](https://doi.org/10.1002/0471221317), *Independent Component Analysis*; [Jolliffe 2002](https://doi.org/10.1007/b98835), *Principal Component Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Eldar & Oppenheim 2003](https://doi.org/10.1109/tit.2003.813507), *MMSE whitening and subspace whitening*


### Compression Majorization Optimality of PCA and PCA-cor Whitening

`PaperLib.Statistics.Whitening.PCAOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Whitening/PCAOptimality.lean) · 17 public theorems · 2 definitions · 442 lines

Prefix-sum compression majorization optimality of PCA whitening via cross-covariance squared row sums $h_1(Q_1) = \mathrm{diag}(Q_1 \Sigma Q_1^T)$, scale-invariant compression optimality of PCA-cor whitening via cross-correlation squared row sums $h_2(Q_2) = \mathrm{diag}(Q_2 P Q_2^T)$, uniqueness of the sorted eigenvalue profile, and sign-diagonal uniqueness characterizations under strictly decreasing eigenvalues.

**Main declarations**

- `Matrix.pcaCompVec` and `Matrix.pcaCorrCompVec`: row-sum compression profiles $h_1(Q_1)_i = (Q_1 \Sigma Q_1^T)_{ii} = \sum_j \Phi_{ij}^2$ and $h_2(Q_2)_i = (Q_2 P Q_2^T)_{ii} = \sum_j \Psi_{ij}^2$, with trace-conservation laws $\sum_i h_1(Q_1)_i = \mathrm{tr}(\Sigma)$ and $\sum_i h_2(Q_2)_i = d$.
- `Matrix.IsSortedEigenDecomp.pcaCompVec_prefix_sum_le`, `Matrix.IsSortedEigenDecomp.lam_unique`, and `Matrix.PosDef.pcaWhiten_compression_optimal`: $W^{\mathrm{PCA}}$ achieves the unique antitone eigenvalue profile $\lambda$, simultaneously maximizing every Ky Fan prefix sum $\sum_{i < k} h_1(Q_1)_i \le \sum_{i < k} \lambda_i$ ($k \le d$) and $\max_i h_1(Q_1)_i \le \lambda_0$.
- `Matrix.PosDef.pcaCorrWhiten_compression_optimal`: $W^{\mathrm{PCA\text{-}cor}}$ achieves the antitone correlation eigenvalue profile $\theta$, maximizing all prefix sums $\sum_{i < k} h_2(Q_2)_i \le \sum_{i < k} \theta_i$ and $\max_i h_2(Q_2)_i \le \theta_0$.
- `Matrix.IsSortedEigenDecomp.pcaCompVec_eq_iff_exists_sign_diag` and `Matrix.PosDef.pcaCorrCompVec_eq_iff_exists_sign_diag`: `StrictAnti` uniqueness up to row signs $Q_1 = \mathrm{diag}(\pm 1) U^T$ ($Q_2 = \mathrm{diag}(\pm 1) G^T$).

**Literature-linked results**

- *theorem, close match* — Trace conservation, Ky Fan prefix-sum majorization optimality of PCA and PCA-cor whitening over the orthogonal group O(iota), and sign-diagonal uniqueness under distinct eigenvalues. (17 declarations; Fan 1949; Eldar & Oppenheim 2003; Jolliffe 2002; Horn & Johnson 2012)

**Sources**: [Jolliffe 2002](https://doi.org/10.1007/b98835), *Principal Component Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hyvärinen, Karhunen & Oja 2001](https://doi.org/10.1002/0471221317), *Independent Component Analysis*; [Eldar & Oppenheim 2003](https://doi.org/10.1109/tit.2003.813507), *MMSE whitening and subspace whitening*; [Fan 1949](https://doi.org/10.1073/pnas.35.11.652), *On a Theorem of Weyl Concerning Eigenvalues of Linear Transformations I*


### Canonical Whitening Procedures and Cholesky Triangular Uniqueness

`PaperLib.Statistics.Whitening.Procedures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Whitening/Procedures.lean) · 29 public theorems · 7 definitions · 649 lines

Flags: 1 formalization caveat

Definitions and structural identities for the five canonical whitening procedures: ZCA-Mahalanobis, PCA, Cholesky, ZCA-cor, and PCA-cor whitening.

**Main declarations**

- `Matrix.zcaWhiten`: ZCA-Mahalanobis whitening matrix $W^{\mathrm{ZCA}} = \Sigma^{-1/2}$ with its cross-moment and orthogonal-factor identities (`Matrix.PosDef.zcaWhiten_spec`).
- `Matrix.IsSortedEigenDecomp` and `Matrix.pcaWhiten`: sorted orthogonal eigendecomposition $\Sigma = U \Lambda U^T$ ($\Lambda_{ii}$ antitone) and PCA whitening $W^{\mathrm{PCA}} = \Lambda^{-1/2} U^T$, including canonical existence on `Fin d`, the rotation link $W^{\mathrm{ZCA}} = U W^{\mathrm{PCA}}$, and cross-moment formulas (`Matrix.PosDef.pcaWhiten_spec`).
- `Matrix.choleskyPrecFactor` and `Matrix.choleskyWhiten`: the unique lower-triangular positive-diagonal Cholesky factor $L$ of $\Sigma^{-1}$ ($L L^T = \Sigma^{-1}$) and Cholesky whitening matrix $W^{\mathrm{Chol}} = L^T$, together with QR factorization of $W^{\mathrm{ZCA}}$, scale invariance, exact characterization by lower-triangular positive-diagonal $\Phi$ or $\Psi$, and unit top-coordinate cross-correlation $\Psi_{\top, \top} = 1$.
- `Matrix.zcaCorrWhiten` and `Matrix.pcaCorrWhiten`: ZCA-cor whitening $W^{\mathrm{ZCA\text{-}cor}} = P^{-1/2} V^{-1/2}$ and PCA-cor whitening $W^{\mathrm{PCA\text{-}cor}} = \Theta^{-1/2} G^T V^{-1/2}$, with $W^{\mathrm{ZCA\text{-}cor}} = G W^{\mathrm{PCA\text{-}cor}}$ and cross-moment identities.

**Literature-linked results**

- *theorem, close match* — Whitening validity, cross-covariance/cross-correlation formulas, orthogonal rotation links between ZCA and PCA (and ZCA-cor and PCA-cor), and unique lower-triangular positive-diagonal characterization of Cholesky whitening. (29 declarations; Eldar & Oppenheim 2003; Hyvärinen, Karhunen & Oja 2001; Jolliffe 2002; Horn & Johnson 2012)

**Sources**: [Hyvärinen, Karhunen & Oja 2001](https://doi.org/10.1002/0471221317), *Independent Component Analysis*; [Jolliffe 2002](https://doi.org/10.1007/b98835), *Principal Component Analysis*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Eldar & Oppenheim 2003](https://doi.org/10.1109/tit.2003.813507), *MMSE whitening and subspace whitening*


### Rotational Freedom in Whitening and Positive-Definite Uniqueness

`PaperLib.Statistics.Whitening.RotationalFreedom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Whitening/RotationalFreedom.lean) · 29 public theorems · 3 definitions · 502 lines

Polar and correlation-standardized orthogonal parameterizations of all whitening matrices for a positive-definite covariance matrix $\Sigma$, invariance of the singular-value factor, the orthogonal linking matrix $A = P^{-1/2} V^{-1/2} \Sigma^{1/2} = P^{1/2} V^{1/2} \Sigma^{-1/2}$, and symmetry and positive-definiteness uniqueness characterizations of $W$, $\Phi$, and $\Psi$.

**Main declarations**

- `Matrix.whitenRotCov`: the polar orthogonal factor $Q_1 = W \Sigma^{1/2}$, inducing an exact bijection between whitening matrices $W$ of $\Sigma$ and orthogonal matrices $Q_1 \in O(\iota)$ via $W = Q_1 \Sigma^{-1/2}$ and $\Phi = Q_1 \Sigma^{1/2}$.
- `Matrix.whitenRotCorr`: the correlation-standardized orthogonal factor $Q_2 = W V^{1/2} P^{1/2}$, inducing an exact bijection between whitening matrices $W$ of $\Sigma$ and $Q_2 \in O(\iota)$ via $W = Q_2 P^{-1/2} V^{-1/2}$ and $\Psi = Q_2 P^{1/2}$.
- `Matrix.whitenLinkOrth`: the orthogonal linking matrix $A = P^{-1/2} V^{-1/2} \Sigma^{1/2} = P^{1/2} V^{1/2} \Sigma^{-1/2}$ satisfying $Q_1 = Q_2 A$ and $Q_2 = Q_1 A^T$.
- `Matrix.PosDef.isWhiteningMatrix_and_posDef_iff`, `Matrix.PosDef.isWhiteningMatrix_and_posDef_whitenCrossCov_iff`, and `Matrix.PosDef.isWhiteningMatrix_and_posDef_whitenCrossCorr_iff`: positive-definite and positive-semidefinite uniqueness characterizations.

**Literature-linked results**

- *theorem, close match* — Exact bijection between whitening matrices of Sigma and O(iota) in both covariance and correlation frames, orthogonality of the linking matrix A, and positive-definite uniqueness of W, Phi, and Psi. (29 declarations; Eldar & Oppenheim 2003; Horn & Johnson 2012; Hyvärinen, Karhunen & Oja 2001)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hyvärinen, Karhunen & Oja 2001](https://doi.org/10.1002/0471221317), *Independent Component Analysis*; [Eldar & Oppenheim 2003](https://doi.org/10.1109/tit.2003.813507), *MMSE whitening and subspace whitening*


### Unique Trace and Least-Squares Optimality of ZCA and ZCA-cor Whitening

`PaperLib.Statistics.Whitening.ZCAOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Whitening/ZCAOptimality.lean) · 19 public theorems · 2 definitions · 442 lines

Unique cross-covariance trace and least-squares adjustment optimality of ZCA-Mahalanobis whitening $W^{\mathrm{ZCA}} = \Sigma^{-1/2}$, unique cross-correlation trace and scale-invariant least-squares adjustment optimality of ZCA-cor whitening $W^{\mathrm{ZCA\text{-}cor}} = P^{-1/2} V^{-1/2}$, and strict anisotropic separation on `Fin 2`.

**Main declarations**

- `Matrix.PosDef.trace_orthogonal_mul_le` and `Matrix.PosDef.trace_orthogonal_mul_eq_iff_eq_one`: for any positive-definite real matrix $M$ and any orthogonal matrix $Q \in O(\iota)$, $\mathrm{tr}(Q M) \le \mathrm{tr}(M)$ with equality if and only if $Q = I$.
- `Matrix.zcaTraceObj`, `Matrix.PosDef.whitenCrossCov_trace_le`, `Matrix.PosDef.whitenCrossCov_trace_eq_max_iff`, and `Matrix.PosDef.zcaLeastSquaresObj_ge`: among all whitening matrices $W$ of $\Sigma$, $\mathrm{tr}(\Phi)$ is uniquely maximized (and $d - 2\,\mathrm{tr}(\Phi) + \mathrm{tr}(V)$ uniquely minimized) at $W = \Sigma^{-1/2}$.
- `Matrix.zcaCorrTraceObj`, `Matrix.PosDef.whitenCrossCorr_trace_le`, `Matrix.PosDef.whitenCrossCorr_trace_eq_max_iff`, and `Matrix.PosDef.zcaCorrLeastSquaresObj_ge`: among all whitening matrices $W$ of $\Sigma$, $\mathrm{tr}(\Psi)$ is uniquely maximized (and $2d - 2\,\mathrm{tr}(\Psi)$ uniquely minimized) at $W = P^{-1/2} V^{-1/2}$.
- `Matrix.exists_nontrivial_zca_and_zcaCorr_strict_opt_witness`: `[Nontrivial]` witness on `Fin 2` exhibiting strict separation between the ZCA and ZCA-cor maximizers on anisotropic covariances.

**Literature-linked results**

- *theorem, exact match* — Von Neumann/polar orthogonal trace inequality tr(Q M) &lt;= tr(M) with equality iff Q = I for M > 0, establishing unique trace maximization and L^2 proximity optimality of ZCA and ZCA-cor whitening. (19 declarations; Eldar & Oppenheim 2003; Hyvärinen, Karhunen & Oja 2001; Horn & Johnson 2012)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hyvärinen, Karhunen & Oja 2001](https://doi.org/10.1002/0471221317), *Independent Component Analysis*; [Eldar & Oppenheim 2003](https://doi.org/10.1109/tit.2003.813507), *MMSE whitening and subspace whitening*


