# Endoscopic Orbital Stabilization

Area `PaperLib.RepresentationTheory.EndoscopicOrbitalStabilization` of DeepMind's PaperLib: 2 modules, 69 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KottwitzTamagawaRatio` | 31 | Kottwitz Tamagawa Numbers and Endoscopic Coefficients for Unitary Groups |
| `UnitaryDualCenter` | 38 | Unitary Dual Centers, Connected Components, and Vanishing of Tate–Shafarevich Kernels |

### Kottwitz Tamagawa Numbers and Endoscopic Coefficients for Unitary Groups

`PaperLib.RepresentationTheory.EndoscopicOrbitalStabilization.KottwitzTamagawaRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/EndoscopicOrbitalStabilization/KottwitzTamagawaRatio.lean) · 31 public theorems · 17 definitions · 942 lines

Flags: 2 formalization caveats

Computes Kottwitz's Tamagawa number invariant $\tau(G) = \frac{|\pi_0(Z(\widehat{G})^\Gamma)|}{|\ker^1(F, Z(\widehat{G}))|}$, endoscopic centralizers and outer automorphism groups $\mathrm{Out}_G(H)$, and endoscopic stabilization coefficients $\iota(G, H) = \tau(G)\,\tau(H)^{-1}\,|\mathrm{Out}_G(H)|^{-1}$ for unitary groups $U_{E/F}(n)$, $U_{E/F}(n_1) \times U_{E/F}(n_2)$, and twisted base change $(\mathrm{Res}_{E/F}\mathrm{GL}_n, \theta)$ unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `AutomorphicForm.endoscopicDualEmbed`, `AutomorphicForm.endoscopicSignMatrix`, `AutomorphicForm.centralizer_endoscopicSignMatrix_eq_range`, `AutomorphicForm.EndoscopicDualAut`, `AutomorphicForm.EndoscopicOutGroup`, `AutomorphicForm.subsingleton_endoscopicOutGroup_of_ne`, `AutomorphicForm.natCard_endoscopicOutGroup_eq_two`.
- `AutomorphicForm.kottwitzTamagawaFromDual`, `AutomorphicForm.unitaryTamagawa`, `AutomorphicForm.prodUnitaryTamagawa`, `AutomorphicForm.twistedResGLTamagawa`, `AutomorphicForm.kottwitzEndoscopicCoeff`, `AutomorphicForm.unitaryEndoscopicCoeff`, `AutomorphicForm.twistedResGLEndoscopicCoeff`, and witnesses for $U(1)$–$U(4)$.

**Literature-linked results**

- *theorem, exact match* — Dual endoscopic embedding, outer automorphism group Out_G(H), Kottwitz Tamagawa number invariant, and endoscopic coefficient ι(G, H) = τ(G) τ(H)^{-1} |Out_G(H)|^{-1}. (10 declarations; Kottwitz 1988; Kottwitz 1984; Kottwitz & Shelstad 2018)
- *theorem, exact match* — Exact Kottwitz Tamagawa numbers τ(U(n)) = 2, τ(U(n_1) × U(n_2)) = 4, τ(Res GL_n) = 1, |Out_G(H)| = 2 for equal splits, and exact endoscopic coefficients 1, 1/2, 1/4. (8 declarations; Kottwitz 1988; Kottwitz 1986; Rogawski 1990; Mok 2014)

**Sources**: [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*; [Kottwitz 1988](https://doi.org/10.2307/2007007), *Tamagawa Numbers*; [Kottwitz 1984](https://doi.org/10.1215/s0012-7094-84-05129-9), *Stable trace formula: Cuspidal tempered terms*; [Kottwitz 1986](https://doi.org/10.1007/bf01458611), *Stable trace formula: Elliptic singular terms*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*


### Unitary Dual Centers, Connected Components, and Vanishing of Tate–Shafarevich Kernels

`PaperLib.RepresentationTheory.EndoscopicOrbitalStabilization.UnitaryDualCenter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/EndoscopicOrbitalStabilization/UnitaryDualCenter.lean) · 38 public theorems · 16 definitions · 1,285 lines

Constructs the pinned Langlands dual group $({}^L U(n))$-involution on $\mathrm{GL}_n(\mathbb{C})$, computes $|\pi_0(Z(\widehat{G})^\Gamma)|$ for $G = U_{E/F}(n)$, $U_{E/F}(n_1) \times U_{E/F}(n_2)$, and $\mathrm{Res}_{E/F}\mathrm{GL}_n$ ($2$, $4$, and $1$ respectively), and proves Kottwitz's vanishing theorem $\ker^1(F, Z(\widehat{G})) = 0$ via Chebotarev density unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `AutomorphicForm.unitaryDualAntiDiag`, `AutomorphicForm.unitaryDualPinnedInvolution`, `AutomorphicForm.center_gl_eq_range_scalar`, `AutomorphicForm.dualCenterFixed`, `AutomorphicForm.natCard_connectedComponents_dualCenterFixed`, `AutomorphicForm.natCard_connectedComponents_prodDualCenterFixed`, `AutomorphicForm.natCard_connectedComponents_resGLDualCenterFixed`.
- `AutomorphicForm.quadGalSign`, `AutomorphicForm.UnitaryDualCenterPoint`, `AutomorphicForm.ker1UnitaryDualCenter_eq_bot`, `AutomorphicForm.ker1ProdUnitaryDualCenter_eq_bot`, `AutomorphicForm.ResGLDualCenterPoint`, `AutomorphicForm.ker1ResGLDualCenter_eq_bot`.

**Literature-linked results**

- *theorem, exact match* — Pinned Langlands dual involution on GL_n(C), Galois-fixed dual centers Z(Ĝ)^Γ, and local-global Tate-Shafarevich kernels ker^1(F, Z(Ĝ)). (7 declarations; Kottwitz 1984; Kottwitz 1988; Rogawski 1990)
- *theorem, exact match* — Computation of |π_0(Z(Ĝ)^Γ)| for U(n), U(n_1) × U(n_2), and Res_{E/F} GL_n, and Kottwitz's vanishing theorem ker^1(F, Z(Ĝ)) = 1. (6 declarations; Kottwitz 1984; Kottwitz 1988; Rogawski 1990)

**Sources**: [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Kottwitz 1984](https://doi.org/10.1215/s0012-7094-84-05129-9), *Stable trace formula: Cuspidal tempered terms*; [Kottwitz 1988](https://doi.org/10.2307/2007007), *Tamagawa Numbers*


