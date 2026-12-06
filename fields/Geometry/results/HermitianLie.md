# Hermitian Lie

Area `PaperLib.Geometry.HermitianLie` of DeepMind's PaperLib: 7 modules, 300 public theorems, 87 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 72 | Hermitian Structures, Unitary Frames, and Structure Constants on Metric Lie Algebras |
| `Connections` | 107 | Hermitian Connections, Curvature, and Bismut Identities on Metric Lie Algebras |
| `FlatGauduchon` | 9 | Algebraic Rigidity of Flat $t$-Gauduchon Connections and Sharpness Witnesses |
| `Forms` | 19 | Special Hermitian Forms and Kähler / Pluriclosed (SKT) Criteria |
| `GauduchonForms` | 8 | Gauduchon, Balanced, Top Holomorphic, and Astheno-Kähler Identities |
| `Model` | 20 | Structure Constants and Universal Realization of Hermitian Metric Lie Algebras |
| `OddDeriv` | 65 | Odd Graded Derivations, Unitary Coframe, and Kähler Form |

### Hermitian Structures, Unitary Frames, and Structure Constants on Metric Lie Algebras

`PaperLib.Geometry.HermitianLie.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/Basic.lean) · 72 public theorems · 10 definitions · 961 lines

Algebraic Hermitian geometry of real metric Lie algebras `(L, ⟪·, ·⟫_ℝ)` equipped with an integrable orthogonal complex structure `J`:

1. **`LieAlgebra.HermitianStructure`**: extends `TauCeti.AlmostComplexStructure L` with integrability (`nijenhuis = 0`) and orthogonality (`⟪J x, J y⟫_ℝ = ⟪x, y⟫_ℝ`), attaching the holomorphic and antiholomorphic complex Lie subalgebras `J.holSubalgebra` and `J.antiholSubalgebra` of `ℂ ⊗[ℝ] L` together with the complex splitting and half-dimension identity.
2. **`LieAlgebra.complexMetric` and `LieAlgebra.HermitianStructure.UnitaryFrame`**: the `ℂ`-bilinear extension of `⟪·, ·⟫_ℝ` to `ℂ ⊗[ℝ] L`, its symmetry, conjugation equivariance, isotropy on `(1, 0)`- and `(0, 1)`-subalgebras, positive-definiteness of `u ↦ complexMetric L u (tmulConj L u)`, unitary `(1, 0)`-frames `J.UnitaryFrame n`, expansion formulas, Gram–Schmidt existence in dimension `2 * n`, and the simply transitive action of `Matrix.unitaryGroup (Fin n) ℂ` on frames.
3. **Structure constants `structC`, `structD`, Jacobi/Bianchi identities, and unimodularity**: the `(1, 0)`- and mixed-type structure constants `C^j_{ik} = g(⁅e_i, e_k⁆, ē_j)` and `D^j_{ik} = g(⁅ē_j, e_k⁆, e_i)`, bracket expansions, unitary transformation laws, the three first-order Jacobi/Bianchi identities (`bianchi_CC`, `bianchi_CD`, `bianchi_CDbar`), the unimodularity criterion `IsUnimodular ℝ L ↔ ∀ i, ∑ r, (C^r_{ri} + D^r_{ri}) = 0`, and the abelian characterization.

**Main declarations**

- `LieAlgebra.HermitianStructure`, `LieAlgebra.HermitianStructure.isComplexLieStructure`, `LieAlgebra.HermitianStructure.holSubalgebra`, `LieAlgebra.HermitianStructure.antiholSubalgebra`, `LieAlgebra.HermitianStructure.isComplexSplitting_holSubalgebra`, `LieAlgebra.HermitianStructure.two_mul_finrank_holSubalgebra`.
- `LieAlgebra.complexMetric`, `LieAlgebra.complexMetric_tmul`, `LieAlgebra.complexMetric_symm`, `LieAlgebra.complexMetric_tmulConj_tmulConj`, `LieAlgebra.complexMetric_eq_zero_of_mem_holSubalgebra`, `LieAlgebra.complexMetric_self_tmulConj_eq_zero_iff`.
- `LieAlgebra.HermitianStructure.UnitaryFrame`, `LieAlgebra.HermitianStructure.UnitaryFrame.bar`, `LieAlgebra.HermitianStructure.UnitaryFrame.eq_sum_hol`, `LieAlgebra.HermitianStructure.UnitaryFrame.eq_sum_frame`, `LieAlgebra.HermitianStructure.exists_unitaryFrame`, `LieAlgebra.HermitianStructure.UnitaryFrame.rotate`, `LieAlgebra.HermitianStructure.UnitaryFrame.exists_unitary_rotate_eq`.
- `LieAlgebra.HermitianStructure.UnitaryFrame.structC`, `LieAlgebra.HermitianStructure.UnitaryFrame.structD`, `LieAlgebra.HermitianStructure.UnitaryFrame.lie_frame_frame`, `LieAlgebra.HermitianStructure.UnitaryFrame.lie_frame_bar`, `LieAlgebra.HermitianStructure.UnitaryFrame.lie_bar_bar`, `LieAlgebra.HermitianStructure.UnitaryFrame.structC_rotate`, `LieAlgebra.HermitianStructure.UnitaryFrame.structD_rotate`, `LieAlgebra.HermitianStructure.UnitaryFrame.bianchi_CC`, `LieAlgebra.HermitianStructure.UnitaryFrame.bianchi_CD`, `LieAlgebra.HermitianStructure.UnitaryFrame.bianchi_CDbar`, `LieAlgebra.HermitianStructure.UnitaryFrame.isUnimodular_iff_sum_structC_add_structD`, `LieAlgebra.HermitianStructure.UnitaryFrame.isLieAbelian_iff_structC_structD_eq_zero`.

**Literature-linked results**

- *theorem, close match* — Establishes basic properties of invariant Hermitian structures, complexified brackets and metrics, and unitary frame and coframe transformations on Lie algebras. (72 declarations; Salamon 2001)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Salamon 2001](https://doi.org/10.1016/s0022-4049(00)00033-5), *Complex structures on nilpotent Lie algebras*


### Hermitian Connections, Curvature, and Bismut Identities on Metric Lie Algebras

`PaperLib.Geometry.HermitianLie.Connections` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/Connections.lean) · 107 public theorems · 32 definitions · 1,466 lines

Algebraic Hermitian connection theory on real metric Lie algebras `(L, ⟪·, ·⟫_ℝ)` equipped with an integrable orthogonal complex structure `J : LieAlgebra.HermitianStructure L`:

1. **Chern, Bismut, and `t`-Gauduchon connections and torsion**: `chernGamma`, `chernTorsion`, `bismutGamma`, `gauduchonGamma`, `gauduchonEta`, `canonicalZeta`, and `divD`, with unimodular identities `gauduchonEta_eq_divD` and `canonicalZeta_eq_neg_sum_structC`.
2. **Hermitian curvature, Chern curvature, Ricci tensors, and scalar curvatures**: `(1, 1)` and `(2, 0)` curvature components `connCurv11` and `connCurv20`, `chernCurv`, `chernCurv_20_eq_zero`, `chernRic1`, `chernRic2`, `chernRic3`, `chernScalar`, `alteredScalar`, and unimodular contraction identities including the sign theorem for symmetric and skew-symmetric `D`.
3. **Covariant derivatives of torsion, Bismut curvature, and fundamental Bismut identities**: `torsionCovDerivHol`, `torsionCovDerivAntihol`, `chernTorsionCovDerivAntihol_eq_chernCurv_sub`, `bismutCurv11`, `bismutCurv20`, `bismutRic11`, `bismutRic20`, `bismutScalar`, `sktTensor`, `bismutTorsionCovDerivHol_cyclic`, `bismutCurv20_eq`, `bismutCurv20_eq_zero_iff`, `bismutCurv11_sub_swap_eq`, and `isBKL_of_isBTP_and_isSKT`.
4. **Unitary transformation laws and frame-independent geometric predicates**: transformation laws under `e.rotate U` and frame-independent predicates `IsKahler`, `IsBalanced`, `IsPluriclosed`, `IsChernFlat`, `IsChernKahlerLike`, `IsBismutRicciFlat`, `IsBismutTorsionParallel`, and `IsBismutKahlerLike` on `J`, each with its single-frame equivalence `is*_iff_of_frame`.

**Main declarations**

- `UnitaryFrame`: `chernGamma`, `chernTorsion`, `bismutGamma`, `gauduchonGamma`, `gauduchonEta`, `canonicalZeta`, `divD`, `connCurv11`, `connCurv20`, `chernCurv`, `chernCurv_20_eq_zero`, `chernRic1`, `chernRic2`, `chernRic3`, `chernScalar`, `alteredScalar`, `sum_structD_mul_star_swap_of_isUnimodular`, `chernScalar_of_structD_symm`, `chernScalar_of_structD_skew`, `torsionCovDerivHol`, `torsionCovDerivAntihol`, `chernTorsionCovDerivAntihol_eq_chernCurv_sub`, `bismutCurv11`, `bismutCurv20`, `bismutRic11`, `bismutRic20`, `bismutScalar`, `sktTensor`, `bismutTorsionCovDerivHol_cyclic`, `bismutCurv20_eq`, `bismutCurv20_eq_zero_iff`, `bismutCurv11_sub_swap_eq`, `isBKL_of_isBTP_and_isSKT`.
- `HermitianStructure`: `IsKahler`, `IsBalanced`, `IsPluriclosed`, `IsChernFlat`, `IsChernKahlerLike`, `IsBismutRicciFlat`, `IsBismutTorsionParallel`, `IsBismutKahlerLike`.

**Literature-linked results**

- *theorem, close match* — Proves unitary-frame invariance and structural identities relating Chern and Bismut torsion and curvature tensors together with Kähler, balanced, pluriclosed, and Kähler-like characterizations. (82 declarations; Yang & Zheng 2018)
- *theorem, close match* — Proves interpolation formulas, frame-rotation covariance, and flatness and Kähler-like rigidity relations along the Gauduchon line of canonical Hermitian connections on Lie algebras. (107 declarations; Angella, Otal, Ugarte & Villacampa 2022)

**Sources**: [Besse 1987](https://doi.org/10.1007/978-3-540-74311-8), *Einstein Manifolds*; [Yang & Zheng 2018](https://doi.org/10.4310/cag.2018.v26.n5.a7), *On curvature tensors of Hermitian manifolds*; [Angella, Otal, Ugarte & Villacampa 2022](https://doi.org/10.4310/cag.2022.v30.n5.a2), *On Gauduchon connections with Kähler-like curvature*


### Algebraic Rigidity of Flat $t$-Gauduchon Connections and Sharpness Witnesses

`PaperLib.Geometry.HermitianLie.FlatGauduchon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/FlatGauduchon.lean) · 9 public theorems · 2 definitions · 428 lines

Algebraic rigidity of Hermitian metric Lie algebras admitting a unitary frame in which the $t$-Gauduchon connection vanishes for some $t \in \mathbb{R} \setminus \{0, 2\}$, together with concrete unimodular sharpness witnesses at the two exceptional values $t = 0$ and $t = 2$:

1. **Flat $t$-Gauduchon algebraic rigidity (`FlatGauduchonRigidity`)**: If the $t$-Gauduchon connection coefficients $\Gamma^{(t), j}_{ik} = (1 - t/2) D^j_{ik} + (t/2)(-C^j_{ik} + D^j_{ki})$ vanish in a unitary frame `e : J.UnitaryFrame n` for some $t \in \mathbb{R} \setminus \{0, 2\}$, then `D` is skew-symmetric in its lower indices, `C = (2 * (1 - t) / t) * D`, every quadratic contraction `∑ r, D^r_{ij} D^l_{rk}` vanishes, the trace `∑ r, D^r_{rk}` vanishes via nilpotency (`T_k^2 = 0`), and the contraction identity `‖D‖^2 + (c - 1)|ζ|^2 = 0` forces `D = 0`, `C = 0`, and `IsLieAbelian L`.
2. **Sharpness at $t = 0$ and $t = 2$ (`SharpnessWitnesses`)**: Realized as unimodular instances of `HermitianLieModel` via `heisenberg3Constants` (3-dimensional complex Heisenberg algebra, $t = 0$) and `u2Constants` ($\mathfrak{u}(2) \cong \mathfrak{su}(2) \oplus \mathfrak{u}(1)$ with Samelson complex structure, $t = 2$).

**Main declarations**

- `LieAlgebra.HermitianStructure.UnitaryFrame.structD_skew_of_gauduchonGamma`, `LieAlgebra.HermitianStructure.UnitaryFrame.structC_eq_of_gauduchonGamma`, `LieAlgebra.HermitianStructure.UnitaryFrame.sum_structD_mul_eq_zero_of_proportional`, `LieAlgebra.HermitianStructure.UnitaryFrame.trace_structD_eq_zero_of_proportional`, `LieAlgebra.HermitianStructure.UnitaryFrame.normSq_structD_contraction_of_proportional`, `LieAlgebra.HermitianStructure.UnitaryFrame.structC_structD_eq_zero_of_skew_and_proportional`, `LieAlgebra.HermitianStructure.UnitaryFrame.eq_zero_of_gauduchonGamma_eq_zero`.
- `LieAlgebra.heisenberg3Constants`, `LieAlgebra.u2Constants`, `LieAlgebra.flatGauduchon_sharp_zero_witness`, `LieAlgebra.flatGauduchon_sharp_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves that non-Kähler flat Gauduchon connections on Hermitian Lie algebras occur only at the Chern and Bismut endpoints, with sharpness witnessed on the complex Heisenberg and u(2) models. (9 declarations; Angella, Otal, Ugarte & Villacampa 2022)
- *theorem, close match* — Establishes unitary-frame structure-constant obstructions forcing vanishing torsion for flat canonical Hermitian connections away from the Chern and Bismut parameters. (5 declarations; Yang & Zheng 2018)

**Sources**: [Kobayashi & Nomizu 1996](https://openalex.org/W1481420904), *Foundations of Differential Geometry*; [Angella, Otal, Ugarte & Villacampa 2022](https://doi.org/10.4310/cag.2022.v30.n5.a2), *On Gauduchon connections with Kähler-like curvature*; [Yang & Zheng 2018](https://doi.org/10.4310/cag.2018.v26.n5.a7), *On curvature tensors of Hermitian manifolds*


### Special Hermitian Forms and Kähler / Pluriclosed (SKT) Criteria

`PaperLib.Geometry.HermitianLie.Forms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/Forms.lean) · 19 public theorems · 4 definitions · 788 lines

Explicit form calculus on the complexified Chevalley–Eilenberg exterior algebra `ExteriorAlgebra ℂ (Module.Dual ℂ (ℂ ⊗[ℝ] L))` of a Hermitian metric Lie algebra `(L, J, ⟪·, ·⟫_ℝ)` with unitary frame `e : J.UnitaryFrame n`:

1. **Special Hermitian forms**:
- Gauduchon torsion `(1, 0)`-form `e.etaForm`, canonical `(1, 0)`-form `e.zetaForm`, conjugate canonical `(0, 1)`-form `e.zetaBarForm`, and top holomorphic `(n, 0)`-form `e.topHolForm`.
2. **Formulas for `∂ω`, `∂̄ω`, `i ∂∂̄ω`, Kähler, and pluriclosed (SKT) criteria**:
- Exact formulas `I_smul_del_kahlerForm`, `del_kahlerForm`, `dbar_kahlerForm`, and Kähler vanishing criteria `del_kahlerForm_eq_zero_iff` and `ceDeriv_kahlerForm_eq_zero_iff` (`dω = 0 ↔ T = 0`).
- Exact formulas `I_smul_del_dbar_kahlerForm_skew` and `I_smul_del_dbar_kahlerForm`, together with the pluriclosed (SKT) vanishing criterion `del_dbar_kahlerForm_eq_zero_iff`.

**Main declarations**

- `LieAlgebra.HermitianStructure.UnitaryFrame.etaForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.zetaForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.zetaBarForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.topHolForm`.
- `LieAlgebra.HermitianStructure.UnitaryFrame.I_smul_del_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.dbar_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_kahlerForm_eq_zero_iff`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv_kahlerForm_eq_zero_iff`.
- `LieAlgebra.HermitianStructure.UnitaryFrame.I_smul_del_dbar_kahlerForm_skew`, `LieAlgebra.HermitianStructure.UnitaryFrame.I_smul_del_dbar_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_dbar_kahlerForm_eq_zero_iff`.

**Literature-linked results**

- *theorem, close match* — Proves Chevalley-Eilenberg differential formulas and coframe wedge-product identities for invariant forms on Hermitian Lie algebras. (19 declarations; Salamon 2001)

**Sources**: [Wells 1980](https://doi.org/10.1007/978-1-4757-3946-6), *Differential Analysis on Complex Manifolds*; [Salamon 2001](https://doi.org/10.1016/s0022-4049(00)00033-5), *Complex structures on nilpotent Lie algebras*


### Gauduchon, Balanced, Top Holomorphic, and Astheno-Kähler Identities

`PaperLib.Geometry.HermitianLie.GauduchonForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/GauduchonForms.lean) · 8 public theorems · 3 definitions · 1,068 lines

Power-of-Kähler-form and top holomorphic form identities on a Hermitian metric Lie algebra `(L, J, ⟪·, ·⟫_ℝ)` with unitary frame `e : J.UnitaryFrame n`:

1. **Top holomorphic form Maurer–Cartan identity (`ceDeriv_topHolForm`)**:
- `d(φ_0 ∧ ⋯ ∧ φ_{n-1}) = ζ̄ ∧ φ_0 ∧ ⋯ ∧ φ_{n-1}`.
2. **Balanced and Gauduchon torsion identities (`del_kahlerForm_pow_pred`, balanced criteria)**:
- `∂(ω^{n-1}) = -η ∧ ω^{n-1}`.
- `∂(ω^{n-1}) = 0 ↔ η = 0` and `d(ω^{n-1}) = 0 ↔ η = 0`.
3. **Automatic unimodular Gauduchon theorem (`del_dbar_kahlerForm_pow_pred_of_isUnimodular`)**:
- Every Hermitian structure on a unimodular finite-dimensional real metric Lie algebra satisfies `∂∂̄(ω^{n-1}) = 0`.
4. **Astheno-Kähler Leibniz expansion (`del_dbar_kahlerForm_pow_sub_two`)**:
- `∂∂̄(ω^{n-2}) = (n - 2) • (∂∂̄ω ∧ ω^{n-3} + (n - 3) • (∂ω ∧ ∂̄ω ∧ ω^{n-4}))` for `n ≥ 2`.

**Main declarations**

- `LieAlgebra.HermitianStructure.UnitaryFrame.del_topHolForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.dbar_topHolForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv_topHolForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_kahlerForm_pow_pred`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_kahlerForm_pow_pred_eq_zero_iff`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv_kahlerForm_pow_pred_eq_zero_iff`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_dbar_kahlerForm_pow_pred_of_isUnimodular`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_dbar_kahlerForm_pow_sub_two`.

**Literature-linked results**

- *theorem, close match* — Proves coframe identities characterizing balanced, pluriclosed (SKT), and Gauduchon exterior-derivative conditions on invariant Hermitian Lie algebras. (8 declarations; Fino & Vezzoni 2015)

**Sources**: [Moroianu 2007](https://doi.org/10.1017/cbo9780511618666), *Lectures on Kähler Geometry*; [Fino & Vezzoni 2015](https://doi.org/10.1090/proc/12954), *On the existence of balanced and SKT metrics on nilmanifolds*


### Structure Constants and Universal Realization of Hermitian Metric Lie Algebras

`PaperLib.Geometry.HermitianLie.Model` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/Model.lean) · 20 public theorems · 19 definitions · 1,154 lines

Universal realization of complex structure-constant tensors `(C, D)` as genuine `2 * n`-dimensional real metric Lie algebras with integrable orthogonal complex structure and standard unitary frame:

1. **Structure constants (`LieAlgebra.HermitianLieConstants` and `UnitaryFrame.toHermitianLieConstants`)**: Every pair of complex tensors `C D : Fin n → Fin n → Fin n → ℂ` satisfying skew-symmetry of `C` in its lower indices together with the three first Bianchi / Jacobi identities (`bianchi_CC`, `bianchi_CD`, `bianchi_CDbar`) forms a `HermitianLieConstants n`, and every unitary frame `e : J.UnitaryFrame n` extracts one via `e.toHermitianLieConstants`.
2. **Universal realization (`LieAlgebra.HermitianLieModel`, `hermitianStructure`, `stdFrame`)**: Every `K : HermitianLieConstants n` is realized as a genuine `2 * n`-dimensional real metric Lie algebra `HermitianLieModel K` (carried by `EuclideanSpace ℂ (Fin n)` with real inner product `⟪x, y⟫_ℝ = ∑ i, (y i * star (x i)).re`), equipped with the canonical integrable orthogonal complex structure `hermitianStructure K` (`x ↦ Complex.I • x`) and unitary `(1, 0)`-frame `stdFrame K` satisfying `(stdFrame K).structC = K.C`, `(stdFrame K).structD = K.D`, `(stdFrame K).toHermitianLieConstants = K`, the unimodularity criterion `isUnimodular_iff`, and the abelian characterization `isLieAbelian_iff`.

**Main declarations**

- `LieAlgebra.HermitianLieConstants`, `LieAlgebra.HermitianLieConstants.ext`, `LieAlgebra.HermitianLieConstants.C_self`, `LieAlgebra.HermitianStructure.UnitaryFrame.toHermitianLieConstants`, `LieAlgebra.HermitianStructure.UnitaryFrame.toHermitianLieConstants_C`, `LieAlgebra.HermitianStructure.UnitaryFrame.toHermitianLieConstants_D`.
- `LieAlgebra.HermitianLieModel`, `LieAlgebra.HermitianLieModel.toEuclidean`, `LieAlgebra.HermitianLieModel.ofEuclidean`, `LieAlgebra.HermitianLieModel.ext`, `LieAlgebra.HermitianLieModel.toEuclidean_ofEuclidean`, `LieAlgebra.HermitianLieModel.ofEuclidean_toEuclidean`, `LieAlgebra.HermitianLieModel.modelBracket`, `LieAlgebra.HermitianLieModel.euclideanEquiv`, `LieAlgebra.HermitianLieModel.finrank_eq_two_mul`, `LieAlgebra.HermitianLieModel.inner_eq_sum`, `LieAlgebra.HermitianLieModel.toEuclidean_lie`, `LieAlgebra.HermitianLieModel.mulI`, `LieAlgebra.HermitianLieModel.hermitianStructure`, `LieAlgebra.HermitianLieModel.stdBasisReal`, `LieAlgebra.HermitianLieModel.stdBasisImag`, `LieAlgebra.HermitianLieModel.stdFrameVec`, `LieAlgebra.HermitianLieModel.stdFrame`, `LieAlgebra.HermitianLieModel.structC_stdFrame`, `LieAlgebra.HermitianLieModel.structD_stdFrame`, `LieAlgebra.HermitianLieModel.toHermitianLieConstants_stdFrame`, `LieAlgebra.HermitianLieModel.isUnimodular_iff`, `LieAlgebra.HermitianLieModel.isLieAbelian_iff`.

**Literature-linked results**

- *theorem, close match* — Verifies the Lie bracket axioms, integrability of the complex structure, Hermiticity of the metric, and recovery of prescribed unitary-frame structure constants in the model. (20 declarations; Angella, Otal, Ugarte & Villacampa 2022)

**Sources**: [Varadarajan 1984](https://doi.org/10.1007/978-1-4612-1126-6), *Lie Groups, Lie Algebras, and Their Representations*; [Angella, Otal, Ugarte & Villacampa 2022](https://doi.org/10.4310/cag.2022.v30.n5.a2), *On Gauduchon connections with Kähler-like curvature*


### Odd Graded Derivations, Unitary Coframe, and Kähler Form

`PaperLib.Geometry.HermitianLie.OddDeriv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/HermitianLie/OddDeriv.lean) · 65 public theorems · 17 definitions · 927 lines

Universal odd graded derivations on `ExteriorAlgebra R V` and the complexified Chevalley–Eilenberg exterior calculus on a Hermitian metric Lie algebra `(L, J, ⟪·, ·⟫_ℝ)` with unitary frame `e : J.UnitaryFrame n`:

1. **Universal odd graded derivations (`ExteriorAlgebra.oddDeriv`)**:
- Construction of an odd graded derivation of degree `+1` on `ExteriorAlgebra R V` from any linear map `δ₁ : V →ₗ[R] ExteriorAlgebra R V` whose image commutes with generators, via a `2 × 2` matrix lift, yielding the graded Leibniz rule `oddDeriv_mul`, anticommutation with `CliffordAlgebra.involute` (`involute_oddDeriv`), and power rule `oddDeriv_pow_of_even_commute`.
2. **Unitary coframe and Chevalley–Eilenberg / Dolbeault operators**:
- Dual unitary coframe `e.coframe i` (`φ_i`), conjugate coframe `e.coframeBar i` (`φ̄_i`), their exterior-algebra embeddings `e.form i`, `e.formBar i`, and `2n`-element coframe basis `e.coframeBasis`.
- Dolbeault operators `e.del` (`∂`) and `e.dbar` (`∂̄`), total Chevalley–Eilenberg differential `e.ceDeriv = e.del + e.dbar`, Maurer–Cartan structure equations `ceDeriv_form` and `ceDeriv_formBar`, and intrinsic pairing `evalTwoForm_ceDeriv_ι` (`(d α)(u, v) = -α ⁅u, v⁆`).
3. **Kähler form and power rules**:
- Fundamental `(1, 1)`-form `e.kahlerForm = Complex.I • ∑ j, e.form j * e.formBar j`, unitary rotation invariance `kahlerForm_rotate`, frame independence `kahlerForm_eq_kahlerForm`, even parity `involute_kahlerForm`, centrality `commute_kahlerForm`, and power rules `del_kahlerForm_pow`, `dbar_kahlerForm_pow`, and `ceDeriv_kahlerForm_pow`.

**Main declarations**

- `ExteriorAlgebra.oddDeriv`, `ExteriorAlgebra.oddDeriv_ι`, `ExteriorAlgebra.oddDeriv_one`, `ExteriorAlgebra.oddDeriv_algebraMap`, `ExteriorAlgebra.oddDeriv_mul`, `ExteriorAlgebra.mul_ι_comm_of_two`, `ExteriorAlgebra.mul_ι_anticomm_of_three`, `ExteriorAlgebra.three_mul_three_anticomm`, `ExteriorAlgebra.involute_oddDeriv`, `ExteriorAlgebra.oddDeriv_pow_of_even_commute`.
- `LieAlgebra.HermitianStructure.UnitaryFrame.coframe`, `LieAlgebra.HermitianStructure.UnitaryFrame.coframeBar`, `LieAlgebra.HermitianStructure.UnitaryFrame.coframeBasis`, `LieAlgebra.HermitianStructure.UnitaryFrame.form`, `LieAlgebra.HermitianStructure.UnitaryFrame.formBar`, `LieAlgebra.HermitianStructure.UnitaryFrame.del`, `LieAlgebra.HermitianStructure.UnitaryFrame.dbar`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_add_dbar`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv_form`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv_formBar`, `LieAlgebra.HermitianStructure.UnitaryFrame.evalVec`, `LieAlgebra.HermitianStructure.UnitaryFrame.evalTwoForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.evalTwoForm_ceDeriv_ι`.
- `LieAlgebra.HermitianStructure.UnitaryFrame.kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.kahlerForm_rotate`, `LieAlgebra.HermitianStructure.UnitaryFrame.kahlerForm_eq_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.involute_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.commute_kahlerForm`, `LieAlgebra.HermitianStructure.UnitaryFrame.del_kahlerForm_pow`, `LieAlgebra.HermitianStructure.UnitaryFrame.dbar_kahlerForm_pow`, `LieAlgebra.HermitianStructure.UnitaryFrame.ceDeriv_kahlerForm_pow`.

**Literature-linked results**

- *theorem, close match* — Establishes graded Leibniz rules, square-zero criteria generated in degree one, and explicit unitary-coframe differential formulas for invariant forms on Hermitian Lie algebras. (65 declarations; Salamon 2001)

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Salamon 2001](https://doi.org/10.1016/s0022-4049(00)00033-5), *Complex structures on nilpotent Lie algebras*


