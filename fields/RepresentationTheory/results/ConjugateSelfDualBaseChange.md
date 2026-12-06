# Conjugate Self Dual Base Change

Area `PaperLib.RepresentationTheory.ConjugateSelfDualBaseChange` of DeepMind's PaperLib: 2 modules, 81 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SatakeOrbit` | 14 | Satake Parameter Weyl-Orbit Quotients, Character Rigidity, and Inverse $L$-Polynomials |
| `UnramifiedBaseChange` | 67 | Local Unramified Base Change for Quasi-Split Unitary Groups |

### Satake Parameter Weyl-Orbit Quotients, Character Rigidity, and Inverse $L$-Polynomials

`PaperLib.RepresentationTheory.ConjugateSelfDualBaseChange.SatakeOrbit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ConjugateSelfDualBaseChange/SatakeOrbit.lean) · 14 public theorems · 7 definitions · 369 lines

This module builds the Weyl-orbit Satake parameter quotient, Satake character map, orbit rigidity over integral domains, and Weyl-invariant Satake inverse $L$-polynomials directly on top of the spherical Hecke algebra invariants `HeckeCosetModule.wInvariantSubalgebra`, `HeckeCosetModule.wOrbitChar`, and `HeckeCosetModule.wOrbitAlgHom` from `PaperLib.RepresentationTheory.Reductive.Satake`.

**Main declarations**

- `ConjugateSelfDualBaseChange.satakeOrbitSetoid`, `ConjugateSelfDualBaseChange.SatakeOrbit`, `ConjugateSelfDualBaseChange.SatakeOrbit.mk`: the quotient `(Λ →* Sˣ) / W` of dual-torus characters modulo the contragredient `W`-action `HeckeCosetModule.wOrbitChar`.
- `ConjugateSelfDualBaseChange.satakeCharHom`: the Satake algebra-character map sending a `W`-orbit `SatakeOrbit W Λ S` to `wInvariantSubalgebra W R Λ →ₐ[R] S`.
- `ConjugateSelfDualBaseChange.wOrbitAlgHom_eq_iff`, `ConjugateSelfDualBaseChange.satakeCharHom_injective`: Weyl-orbit rigidity over any integral domain `k` proved via prime avoidance on `W`-norms in `MonoidAlgebra k Λ`.
- `ConjugateSelfDualBaseChange.satakeInvLPoly`, `ConjugateSelfDualBaseChange.satakeOrbitInvLPoly`: automorphic inverse $L$-polynomials $\prod_{i \in I} (1 - \chi(\mu_i) X) \in k[X]$ and their descent to `SatakeOrbit W Λ k`.
- `ConjugateSelfDualBaseChange.exists_nontrivial_satakeOrbit_and_separation`: concrete non-vacuity witness showing nontrivial `W`-orbit identification and character separation.
- All results in this module are proved unconditionally from standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Weyl-orbit Satake parameter quotient, spherical Hecke character homomorphism, and Satake inverse L-polynomial. (4 declarations; Satake 1963; Bump 2013)
- *theorem, exact match* — Orbit equality criterion, character rigidity separating distinct Weyl orbits over integral domains, and Weyl invariance of Satake inverse L-polynomials. (3 declarations; Satake 1963; Bump 2013)

**Sources**: [Bump 2013](https://doi.org/10.1007/978-1-4614-8024-2), *Lie Groups*; [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*


### Local Unramified Base Change for Quasi-Split Unitary Groups

`PaperLib.RepresentationTheory.ConjugateSelfDualBaseChange.UnramifiedBaseChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/ConjugateSelfDualBaseChange/UnramifiedBaseChange.lean) · 67 public theorems · 31 definitions · 1,324 lines

This module establishes the local unramified foundations for conjugate self-dual base change from quasi-split unitary groups $U_{E/F}(n)$ to $\mathrm{Res}_{E/F} \mathrm{GL}_n$:

1. **Twisted involution and conjugate self-duality parity**: the alternating anti-diagonal matrix $J_n \in \mathrm{GL}_n(R)$ satisfies $J_n^T = (-1)^{n-1} J_n$, inducing the involutive automorphism $\theta_n(g) = J_n (\sigma(g^{-1}))^T J_n^{-1}$ of $\mathrm{GL}_n(E)$ whose fixed-point subgroup is the quasi-split unitary group $U_{E/F}(n)$, together with the alternating parity sign $\varepsilon_n = (-1)^{n-1}$ separating conjugate-orthogonal ($n$ odd) from conjugate-symplectic ($n$ even) parameters.
2. **Relative Weyl group**: the hyperoctahedral group `SignedPerm m` of order $m! \cdot 2^m$ acting on the relative coweight lattice $\mathbb{Z}^m$ ($m = \lfloor n/2 \rfloor$).
3. **Split local unramified base change**: $s \mapsto (s, s^\vee)$ maps $\mathrm{GL}_n(F_v)$ Satake parameters bijectively onto conjugate-self-dual pairs, dual to the spherical Hecke transfer $p_1 \otimes p_2 \mapsto p_1 \cdot p_2^\vee$, preserving twisted inverse $L$-polynomials.
4. **Inert local unramified base change**: for any twist scalar $\eta \in S^\times$ ($\eta = 1$ standard, $\eta = -1$ $\mu$-twisted), constructs `inertBaseChangeSatake` and its dual spherical Hecke algebra homomorphism `inertHeckeTransfer`, proves self-duality of the image when $\eta^2 = 1$, and establishes exact equality of twisted inverse $L$-polynomials.

**Public declarations** (extracted from source; the module docstring lists none)

`conjugateSelfDualSign`, `conjugateSelfDualSign_def`, `conjugateSelfDualSign_zero`, `conjugateSelfDualSign_one`, `conjugateSelfDualSign_two`, `conjugateSelfDualSign_three`, `conjugateSelfDualSign_sq`, `conjugateSelfDualSign_odd`, `conjugateSelfDualSign_even`, `factorTwistSign`, `factorTwistSign_def`, `factorTwistSign_self`, `factorTwistSign_sq`, `conjugateSelfDualSign_mul_factorTwistSign`, `antiDiagAltMatrix`, `antiDiagAltMatrix_def`, `antiDiagAltMatrix_apply`, `antiDiagAltMatrix_transpose`, `antiDiagAltMatrix_mul_self`, `antiDiagAltMatrix_mul_transpose`, `antiDiagAltMatrix_transpose_mul`, `antiDiagAltGL`, `antiDiagAltGL_val`, `antiDiagAltGL_inv_val`, `antiDiagAltMatrix_map`, `conjTransposeInvEquiv`, `thetaInvolution`, `thetaInvolution_val`, `thetaInvolution_involutive`, `thetaInvolution_symm`, `quasiSplitUnitaryGroup`, `mem_quasiSplitUnitaryGroup_iff`, `mem_quasiSplitUnitaryGroup_iff_form`, `signedPerm_smul_toAdd_apply`, `GLSatakeParam`, `UnitarySatakeParam`, `stdCoweight`, `stdCoweight_toAdd_apply`, `perm_smul_stdCoweight`, `eq_prod_stdCoweight_zpow` …

**Literature-linked results**

- *theorem, exact match* — Pinned outer involution theta on GL_n, quasi-split unitary group, inert coweight/Satake base-change maps, spherical Hecke transfer homomorphism, and base-change inverse L-polynomial. (8 declarations; Satake 1963; Labesse 2018; Mok 2014)
- *theorem, exact match* — Conjugate self-duality of inert base-change Satake parameters, compatibility with spherical Hecke transfer, and matching of local unramified inverse L-polynomials. (4 declarations; Satake 1963; Labesse 2018; Mok 2014)

**Sources**: [Labesse 2018](https://doi.org/10.24033/ast.435), *Cohomologie, stabilisation et changement de base*; [Kottwitz & Shelstad 2018](https://doi.org/10.24033/ast.433), *Foundations of twisted endoscopy*; [Rogawski 1990](https://openalex.org/W1563952581), *Automorphic representations of unitary groups in three variables*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*


