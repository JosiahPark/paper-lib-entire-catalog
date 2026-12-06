# Polyhedral FEM

Area `PaperLib.NumericalAnalysis.PolyhedralFEM` of DeepMind's PaperLib: 7 modules, 113 public theorems, 21 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AveragedTaylor` | 9 | Ball-Averaged Taylor Polynomials on Polyhedral Cells |
| `BrambleHilbert` | 2 | Polyhedral Bramble--Hilbert Approximation in Integer and Fractional Sobolev Norms |
| `CellProjection` | 9 | Cellwise $L^2$ Orthogonal Polynomial Projection on Polyhedral Meshes |
| `FractionalSobolev` | 9 | Three-Dimensional Fractional Sobolev Seminorms and $H^\sigma$ Ball-Average Estimates |
| `FractionalTrace` | 3 | Fractional $H^\sigma$ ($\sigma \in (1/2, 1)$) Polyhedral Face Trace Approximation |
| `Mesh` | 77 | Conforming Polyhedral Meshes, Cellwise Gauss--Green, and Face Jumps |
| `TraceInverse` | 4 | Polyhedral $H^1$ Trace and Polynomial Inverse Inequalities |

### Ball-Averaged Taylor Polynomials on Polyhedral Cells

`PaperLib.NumericalAnalysis.PolyhedralFEM.AveragedTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/AveragedTaylor.lean) · 9 public theorems · 2 definitions · 1,085 lines

Flags: 1 formalization caveat

Defines the ball-averaged Taylor polynomial $P_k(u)$ of degree at most $k$ on an inscribed ball $B(x_K, r_B) \subseteq K$ and establishes its polynomial membership, integral remainder representation, derivative shift identity, affine change-of-variables bounds on convex cells, and integer-order $L^2(K)$ approximation estimate under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.ballAvgTaylorPoly`, `NumericalAnalysis.PolyhedralFEM.ballAvgTaylorPoly_def`: ball-averaged Taylor polynomial $P_k(u)$ on $B(x_K, r_B)$.
- `NumericalAnalysis.PolyhedralFEM.ballAvgTaylorPoly_mem_polyFunSubmodule`: $P_k(u)$ belongs to `Module.polyFunSubmodule (EuclideanSpace ℝ (Fin d)) k`.
- `NumericalAnalysis.PolyhedralFEM.sub_ballAvgTaylorPoly_eq_integral`: integral Taylor remainder formula for $u(x) - P_k(u)(x)$.
- `NumericalAnalysis.PolyhedralFEM.fderiv_ballAvgTaylorPoly_zero`, `NumericalAnalysis.PolyhedralFEM.fderiv_ballAvgTaylorPoly_succ`: Fréchet derivative shift identities for $P_k(u)$.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_ball_comp_affine_le`, `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_cell_comp_affine_le`: change of variables along convex interpolants $y + \tau (x - y) \in K$.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.ballAvgTaylorPoly_rem_l2_le_of_kernel_bound`, `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.exists_ballAvgTaylorPoly_l2_le`: $L^2(K)$ remainder bounds for $u - P_k(u)$.

**Literature-linked results**

- *theorem, exact match* — Proves polynomial membership, integral remainder identity, derivative commutation, and integer-order L^2(K) approximation bounds on convex polyhedral cells. (5 declarations; Dupont & Scott 1980; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Polyhedral Bramble--Hilbert Approximation in Integer and Fractional Sobolev Norms

`PaperLib.NumericalAnalysis.PolyhedralFEM.BrambleHilbert` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/BrambleHilbert.lean) · 2 public theorems · 1 definitions · 1,376 lines

Derives integer-order ($1 \le r \le m + 1$) and three-dimensional fractional-order ($t \in (1/2, m + 1]$) polyhedral Bramble--Hilbert error bounds for the cellwise $L^2(K)$ orthogonal polynomial projection `PolyhedralMesh.cellL2Proj` from `TraceInverse`, `CellProjection`, `AveragedTaylor`, `FractionalSobolev`, and `FractionalTrace` under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.exists_cellL2Proj_integer_bound`: integer-order polyhedral Bramble--Hilbert $L^2(K)$, $H^1(K)$, and face trace approximation estimates.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.exists_cellL2Proj_fractional_bound`: three-dimensional fractional-order polyhedral Bramble--Hilbert approximation estimate across integer and non-integer Sobolev orders $t \in (1/2, m + 1]$.

**Literature-linked results**

- *theorem, close match* — Establishes integer-order and 3D fractional-order polyhedral Bramble-Hilbert error bounds (including broken gradient and face trace terms) for cellwise L^2 orthogonal polynomial projection. (2 declarations; Bramble & Hilbert 1970; Dekel & Leviatan 2004; Dupont & Scott 1980)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Bramble & Hilbert 1970](https://doi.org/10.1137/0707006), *Estimation of Linear Functionals on Sobolev Spaces with Application to Fourier Transforms and Spline Interpolation*; [Dekel & Leviatan 2004](https://doi.org/10.1137/s0036141002417589), *The Bramble–Hilbert Lemma for Convex Domains*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Cellwise $L^2$ Orthogonal Polynomial Projection on Polyhedral Meshes

`PaperLib.NumericalAnalysis.PolyhedralFEM.CellProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/CellProjection.lean) · 9 public theorems · 1 definitions · 323 lines

Formalizes the cellwise $L^2(K)$ orthogonal polynomial projection $Q_{m,K}$ onto $\mathcal{P}_m(\mathbb{R}^d)$ on cells of a conforming polyhedral mesh and establishes its variational orthogonality, polynomial reproduction, $L^2(K)$ contraction, best-approximation property, and basic cell-volume bounds under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.cellL2Proj`, `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.cellL2Proj_def`: cellwise $L^2(K)$ orthogonal polynomial projection onto `Module.polyFunSubmodule`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_cellL2Proj_mul`: variational $L^2(K)$-orthogonality of `cellL2Proj`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.cellL2Proj_of_mem`: polynomial reproduction on `Module.polyFunSubmodule`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_cellL2Proj_sq_le`: $L^2(K)$ contraction of `cellL2Proj`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_sub_cellL2Proj_sq_le_of_mem`: $L^2(K)$ best-approximation property of `cellL2Proj`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.closure_cell_subset_closedBall`, `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.cell_volume_real_le`: diameter ball containment and volume bound for shape-regular polyhedral cells.

**Literature-linked results**

- *theorem, close match* — Proves variational orthogonality, polynomial reproduction, L^2 contraction, and best-approximation optimality of cellL2Proj. (4 declarations; Cangiani, Georgoulis & Houston 2014; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; Rudin 1991, *Functional Analysis*; [Cangiani, Georgoulis & Houston 2014](https://doi.org/10.1142/s0218202514500146), *hp-Version discontinuous Galerkin methods on polygonal and polyhedral meshes*


### Three-Dimensional Fractional Sobolev Seminorms and $H^\sigma$ Ball-Average Estimates

`PaperLib.NumericalAnalysis.PolyhedralFEM.FractionalSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/FractionalSobolev.lean) · 9 public theorems · 2 definitions · 640 lines

Defines the three-dimensional Gagliardo--Slobodeckij seminorm square `sobolevSlobodeckijSq` and arbitrary-order fractional Sobolev seminorm square `sobolevSeminormSq`, establishes product integrability of difference-quotient kernels on polyhedral cells, proves directional derivative monotonicity and spherical face-measure bounds, and derives the $H^\sigma(K)$ ($\sigma \in (0, 1)$) $L^2(K)$ approximation bound for the constant ball-averaged Taylor polynomial under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.sobolevSlobodeckijSq`, `NumericalAnalysis.PolyhedralFEM.sobolevSlobodeckijSq_def`: three-dimensional Gagliardo--Slobodeckij seminorm square for $s \in (0, 1)$.
- `NumericalAnalysis.PolyhedralFEM.sobolevSeminormSq`, `NumericalAnalysis.PolyhedralFEM.sobolevSeminormSq_def`, `NumericalAnalysis.PolyhedralFEM.sobolevSeminormSq_of_nat`, `NumericalAnalysis.PolyhedralFEM.sobolevSeminormSq_eq_sobolevSlobodeckijSq_of_lt_one`: three-dimensional Sobolev seminorm square $|u|_{H^t(K)}^2$ for $t \ge 0$.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.integrable_slobodeckij_prod`, `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.integrable_seminorm_prod`: product integrability of fractional difference-quotient kernels on `M.cell K ×ˢ M.cell K`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.sobolevSeminormSq_fderiv_apply_le`: directional derivative monotonicity $|D_v u|_{H^{r_0 + \sigma}(K)}^2 \le |u|_{H^{r_0 + 1 + \sigma}(K)}^2$ for unit vectors $v$.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.hausdorffMeasure_face_inter_closedBall_le`: quadratic area bound $\mathcal{H}^2(e \cap \overline{B(z_0, R)}) \le 4\omega_2 R^2$ on polyhedral faces.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.ballAvgTaylorPoly_zero_l2_le`: fractional $H^\sigma(K)$ ($\sigma \in (0, 1)$) $L^2(K)$ error bound for `ballAvgTaylorPoly 0`.

**Literature-linked results**

- *theorem, close match* — Proves consistency with integer Sobolev seminorms, derivative monotonicity, and fractional H^sigma(K) L^2 error bounds for zero-degree ball-averaged Taylor polynomials. (4 declarations; Di Nezza, Palatucci & Valdinoci 2011; Dupont & Scott 1980)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Bergh & Löfström 1976](https://doi.org/10.1007/978-3-642-66451-9), *Interpolation Spaces*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Dupont & Scott 1980](https://doi.org/10.1090/s0025-5718-1980-0559195-7), *Polynomial Approximation of Functions in Sobolev Spaces*


### Fractional $H^\sigma$ ($\sigma \in (1/2, 1)$) Polyhedral Face Trace Approximation

`PaperLib.NumericalAnalysis.PolyhedralFEM.FractionalTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/FractionalTrace.lean) · 3 public theorems · 0 definitions · 1,316 lines

Establishes the scale-invariant $L^\infty(\overline{B(x_K, h_K)})^2 \le C_{\mathrm{sup}} h_K^{-d} \|q\|_{L^2(K)}^2$ polynomial inverse estimate, proves the dyadic homothetic ball-averaging $H^\sigma(K)$ ($\sigma \in (1/2, 1)$) face trace approximation bound for `ballAvgTaylorPoly 0`, and deduces the combined cell and face $H^\sigma(K)$ approximation bound for the cellwise $L^2(K)$ orthogonal polynomial projection `PolyhedralMesh.cellL2Proj` under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.exists_polyFunSubmodule_supNormOn_sq_le`: scale-invariant $L^\infty$--$L^2(K)$ inverse inequality on `Module.polyFunSubmodule`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.ballAvgTaylorPoly_zero_face_trace_le`: dyadic ball-averaging $H^\sigma(K)$ ($\sigma \in (1/2, 1)$) face trace bound for `ballAvgTaylorPoly 0`.
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.exists_cellL2Proj_zero_frac_bound`: combined cell and face $H^\sigma(K)$ ($\sigma \in (1/2, 1)$) error bound for `PolyhedralMesh.cellL2Proj`.

**Literature-linked results**

- *theorem, close match* — Proves scale-invariant L^infty-L^2 polynomial inverse bounds and fractional H^sigma (sigma in (1/2, 1)) polyhedral face trace approximation estimates. (3 declarations; Di Nezza, Palatucci & Valdinoci 2011; Cangiani, Georgoulis & Houston 2014)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Di Nezza, Palatucci & Valdinoci 2011](https://doi.org/10.1016/j.bulsci.2011.12.004), *Hitchhiker's guide to the fractional Sobolev spaces*; [Cangiani, Georgoulis & Houston 2014](https://doi.org/10.1142/s0218202514500146), *hp-Version discontinuous Galerkin methods on polygonal and polyhedral meshes*


### Conforming Polyhedral Meshes, Cellwise Gauss--Green, and Face Jumps

`PaperLib.NumericalAnalysis.PolyhedralFEM.Mesh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/Mesh.lean) · 77 public theorems · 15 definitions · 1,270 lines

Flags: 3 formalization caveats

Formalizes $d$-dimensional conforming polyhedral finite element meshes (`PolyhedralMesh`) on domains $\Omega \subseteq \mathbb{R}^d$ ($d \ge 1$) in Lean with standard axioms, without affine reference mappings or TPFA two-point center orthogonality:

- Conforming polyhedral meshes (`PolyhedralMesh`), cell diameters (`cellDiam`), global mesh size (`meshSize`), opposite outward normals (`outNormal_int_neg`), inscribed-ball shape regularity (`IsShapeRegular`), $\rho \le 1/2$ and facet cone-height bounds, and cellwise $C^1$ Gauss--Green.
- Interior neighbor involution (`neighborCell`), two-sided face jumps (`faceJump`) and averages (`faceAvg`), single-valued jump vanishing, global antisymmetric face cancellation, and broken boundary jump/average pairing laws (general bilinear, normal flux, and 3D cross product).
- Forgetful coercion `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.toConformingPolyhedralMesh` and uniform cubic mesh `uniformCubeMesh` on $(0, 1)^d$ with mesh size $\sqrt{d}/N$ and $\bigl(1/(2\sqrt{d}), 2d\bigr)$-shape regularity.

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh`, `PolyhedralMesh.cellDiam`, `PolyhedralMesh.meshSize`, `PolyhedralMesh.IsShapeRegular`
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.outNormal_int_neg`, `PolyhedralMesh.IsShapeRegular.le_half`, `PolyhedralMesh.IsShapeRegular.cone_height_ge`, `PolyhedralMesh.IsShapeRegular.exists_ball_and_cone_height`, `PolyhedralMesh.setIntegral_cell_trace_fderiv`, `PolyhedralMesh.setIntegral_cell_fderiv_apply`
- `PolyhedralMesh.neighborCell`, `PolyhedralMesh.faceJump`, `PolyhedralMesh.faceAvg`, `PolyhedralMesh.faceJump_add_faceAvg`, `PolyhedralMesh.sum_cellFaces_eq_zero_of_antisymm`, `PolyhedralMesh.sum_cellFaces_setIntegral_faceAvg_eq_faceJump`
- `PaperLib.NumericalAnalysis.TPFA.AdmissibleMesh.toConformingPolyhedralMesh`, `uniformCubeMesh`, `uniformCubeMesh_meshSize`, `uniformCubeMesh_isShapeRegular`

**Literature-linked results**

- *theorem, close match* — Proves cellwise Gauss-Green divergence identities, face-count and inscribed-ball bounds under polyhedral shape regularity, and broken DG magic jump-average summation formulas. (5 declarations; Cangiani, Georgoulis & Houston 2014; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Cangiani, Georgoulis & Houston 2014](https://doi.org/10.1142/s0218202514500146), *hp-Version discontinuous Galerkin methods on polygonal and polyhedral meshes*


### Polyhedral $H^1$ Trace and Polynomial Inverse Inequalities

`PaperLib.NumericalAnalysis.PolyhedralFEM.TraceInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/PolyhedralFEM/TraceInverse.lean) · 4 public theorems · 0 definitions · 625 lines

Establishes the Rellich--Payne $H^1(K)$ face trace inequality and scale-invariant polynomial gradient and face trace inverse inequalities on shape-regular cells of a conforming polyhedral mesh $\mathcal{T} = (\mathcal{M}, \mathcal{E})$ in $\mathbb{R}^d$ ($d \ge 1$) under standard Lean axioms:

- **Polyhedral Rellich--Payne $H^1(K)$ face trace inequality**: for any cell $K \in \mathcal{M}$ containing an open Euclidean ball $B(x_K, \rho h_K) \subseteq K$ ($\rho > 0$), any face $\sigma \in \mathcal{E}_K$, and any $\varphi \in C^1(\mathbb{R}^d; \mathbb{R})$, $$\int_\sigma |\varphi(y)|^2\,d\mathcal{H}^{d-1}(y) \le \frac{d + 1}{\rho}\, h_K^{-1} \int_K |\varphi(x)|^2\,dx + \frac{1}{\rho}\, h_K \int_K \|D\varphi(x)\|^2\,dx,$$ together with the direct corollary under `PolyhedralMesh.IsShapeRegular`.
- **Scale-invariant polynomial gradient and face trace inverse inequalities**: for every spatial dimension $d \ge 1$, shape-regularity parameter $\rho > 0$, and polynomial degree $m \in \mathbb{N}$, there exist constants $C_{\mathrm{inv}}(d, \rho, m) > 0$ and $C_{\mathrm{tr}}(d, \rho, m) > 0$ independent of $K$ and $h_K$ such that for every $q \in \mathcal{P}_m(\mathbb{R}^d)$, $$\int_K \|Dq(x)\|^2\,dx \le C_{\mathrm{inv}}\, h_K^{-2} \int_K |q(x)|^2\,dx, \qquad \int_\sigma |q(y)|^2\,d\mathcal{H}^{d-1}(y) \le C_{\mathrm{tr}}\, h_K^{-1} \int_K |q(x)|^2\,dx.$$

**Main declarations**

- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_face_sq_le_of_contDiff`
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_face_sq_le_of_isShapeRegular`
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh` `.setIntegral_cell_fderiv_norm_sq_le_of_mem_polyFunSubmodule`
- `NumericalAnalysis.PolyhedralFEM.PolyhedralMesh.setIntegral_face_sq_le_of_mem_polyFunSubmodule`

**Literature-linked results**

- *theorem, exact match* — Proves the polyhedral Rellich-Payne H^1(K) face trace inequality and scale-invariant polynomial gradient and face trace inverse inequalities on shape-regular polyhedral cells. (4 declarations; Cangiani, Georgoulis & Houston 2014; Brenner & Scott 2007)

**Sources**: [Brenner & Scott 2007](https://doi.org/10.1007/978-0-387-75934-0), *The Mathematical Theory of Finite Element Methods*; [Cangiani, Georgoulis & Houston 2014](https://doi.org/10.1142/s0218202514500146), *hp-Version discontinuous Galerkin methods on polygonal and polyhedral meshes*


