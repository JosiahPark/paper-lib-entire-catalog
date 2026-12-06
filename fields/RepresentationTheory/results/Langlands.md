# Langlands

Area `PaperLib.RepresentationTheory.Langlands` of DeepMind's PaperLib: 8 modules, 560 public theorems, 147 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AbelianReciprocity` | 68 | Local Langlands Reciprocity for $\mathrm{GL}_1$, Unramified Characters, and Weil Scale Transfers |
| `DoubleAffineWeyl` | 115 | Symplectic Pairings, Joint Weyl Actions, and Double-Affine Weyl Groups |
| `DualGroup` | 82 | Dual Based Root Data, L-Group Extensions, and Langlands Parameters |
| `GSp4Endoscopy` | 83 | Endoscopy, Centralizers, and Conjugacy Rigidity for $\mathrm{GSp}_4$ |
| `LFactor` | 23 | Weil–Deligne Unramified Monodromy Submodules and Inverse Local L-Polynomials |
| `SatakeParameter` | 38 | Langlands Dual Tori, Satake Parameter Rigidity, and Automorphic L-Polynomials |
| `TameWeilCohomology` | 81 | Tame Weil Cohomology, Euler–Poincaré Vanishing, and Steinberg Acyclicity |
| `WeilDeligne` | 70 | Weil–Deligne Representations and Tate–Deligne Automatic Nilpotency |

### Local Langlands Reciprocity for $\mathrm{GL}_1$, Unramified Characters, and Weil Scale Transfers

`PaperLib.RepresentationTheory.Langlands.AbelianReciprocity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/AbelianReciprocity.lean) · 68 public theorems · 11 definitions · 782 lines

Continuous characters of a topological group $G$ into any commutative $T_1$ topological group $A$ factor uniquely through $G^{\mathrm{ab}}_{\mathrm{top}} = G / \overline{[G, G]}$. For a nonarchimedean local field $K$ of characteristic zero, combining this duality with local Weil reciprocity $\mathrm{Art}_K : K^\times \xrightarrow{\sim} W_K^{\mathrm{ab}}$ gives the rank-one Local Langlands Correspondence $(K^\times \to_{\mathrm{cts}} A) \xrightarrow{\sim} (W_K \to_{\mathrm{cts}} A)$, matching Artin symbols, unramified characters, and valuation/degree characters. Without characteristic restrictions on $K$, the $q$-scaled Weil norm character $\omega_{K, q}(w) = q^{-\deg_K(w)}$ is unramified with open kernel in $W_K$, defines a smooth rank-one representation, and satisfies $\omega_{K, q} \circ \tau_{L/K} = \omega_{L, q^f}$ along finite extensions $L/K$ of residue degree $f = f(L/K)$.

**Main declarations**

- `TopologicalAbelianization.continuousMonoidHomMulEquiv`: group isomorphism `(TopologicalAbelianization G →ₜ* A) ≃* (G →ₜ* A)` with inverse `TopologicalAbelianization.lift`.
- `Representation.stabilizerSubgroup_ofLinearCharacter_one`, `Representation.isSmooth_ofLinearCharacter_of_isOpen_ker`, `Representation.isSmooth_ofLinearCharacter_iff`, `Representation.isSmooth_ofLinearCharacter_iff_continuous`, `Representation.isAdmissible_ofLinearCharacter_iff`: open-kernel and discrete-continuity criteria for smoothness and admissibility of `Representation.ofLinearCharacter`.
- `TauCeti.ClassFieldTheory.localLanglandsGL1`, `TauCeti.ClassFieldTheory.IsUnramifiedLocalChar`, `TauCeti.ClassFieldTheory.IsUnramifiedWeilChar`, `TauCeti.ClassFieldTheory.weilNormChar`: rank-one Local Langlands Correspondence, unramifiedness predicates, and scaled Weil norm characters, together with `isUnramifiedWeilChar_localLanglandsGL1_iff`, `localLanglandsGL1_comp_normalizedValuation`, and `weilNormChar_comp_weilTransfer`.
- `TauCeti.ClassFieldTheory.padicThreeUnramifiedSignChar`, `TauCeti.ClassFieldTheory.padicThreeRamifiedQuadChar`, `TauCeti.ClassFieldTheory.exists_nontrivial_unramified_local_and_weil_char`, `TauCeti.ClassFieldTheory.exists_nontrivial_ramified_local_and_weil_char`, `TauCeti.ClassFieldTheory.not_isSmooth_ofLinearCharacter_id_padicThreeUnits`: domain-authentic nontrivial unramified, ramified, and non-smooth witnesses over `ℚ_[3]`.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*


### Symplectic Pairings, Joint Weyl Actions, and Double-Affine Weyl Groups

`PaperLib.RepresentationTheory.Langlands.DoubleAffineWeyl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/DoubleAffineWeyl.lean) · 115 public theorems · 30 definitions · 1,024 lines

Given a commutative ring `R`, `R`-modules `M, N`, and `B : M →ₗ[R] N →ₗ[R] R`, the product `M × N` carries the canonical alternating form `ω_B((x₁, y₁), (x₂, y₂)) = B x₁ y₂ - B x₂ y₁`. The coordinate swap `(x, y) ↦ (y, x)` is anti-symplectic (`ω_{B.flip} ∘ swap = -ω_B`), whereas the symplectic Fourier swap `(x, y) ↦ (y, -x)` is symplectic of order `4` (`J² = -id`). The axes `M × {0}` and `{0} × N` are isotropic and are Lagrangian iff `B` is right- or left-separating respectively; the graph of `f : M →ₗ[R] N` is isotropic iff `B x (f y) = B y (f x)` for all `x, y : M`.

**Main declarations**

- `LinearMap.symplecticForm`, `LinearMap.isAlt_symplecticForm`, `LinearMap.nondegenerate_symplecticForm_iff`: canonical alternating bilinear form on `M × N`.
- `LinearMap.symplecticFourierEquiv`, `LinearMap.symplecticForm_symplecticFourierEquiv`, `LinearMap.symplecticForm_prodComm`, `LinearMap.symplecticFourierEquiv_trans_four`: order-4 symplectic Fourier swap vs anti-symplectic coordinate swap.
- `LinearMap.symplecticOrtho`, `LinearMap.IsSymplecticIsotropic`, `LinearMap.IsSymplecticLagrangian`, `LinearMap.isSymplecticLagrangian_range_inl_iff`, `LinearMap.isSymplecticLagrangian_range_inr_iff`, `LinearMap.isSymplecticIsotropic_graph_iff`, `LinearMap.isSymplecticLagrangian_graph_iff`: orthogonality, coordinate axes, and graphs.
- `RootPairing.weylWeightAut`, `RootPairing.weylCoweightAut`, `RootPairing.weylJointLinearEquiv`, `RootPairing.weylJointAut`, `RootPairing.symplecticForm_weylJointLinearEquiv`, `RootPairing.symplecticFourierEquiv_weylJointLinearEquiv`, `RootPairing.prodComm_weylJointLinearEquiv`: joint Weyl action and symplectic invariance.
- `RootPairing.weightAffineWeylGroup`, `RootPairing.dualAffineWeylGroup`, `RootPairing.doubleAffineWeylGroup`, embeddings/projections, and Langlands flips `RootPairing.affineWeylFlip`, `RootPairing.dualAffineWeylFlip`, `RootPairing.doubleAffineWeylFlip`, `RootPairing.doubleAffineWeylFourierFlip`.
- `RootPairing.jointWeylSetoid`, `RootPairing.JointWeylQuotient`, `RootPairing.JointWeylQuotient.pairing`, `RootPairing.jointWeylQuotientFlip`, `RootPairing.jointWeylQuotientFourierFlip`: joint Weyl-orbit quotient and dual bijections.
- `LinearMap.exists_nontrivial_isSymplecticIsotropic_and_not`, `LinearMap.exists_nontrivial_isSymplecticLagrangian_and_not`, `LinearMap.exists_nontrivial_symplecticGraph_isotropic_and_not`, `RootPairing.exists_nontrivial_doubleAffineWeylGroup_flips`: `[Nontrivial]` witnesses.

**Sources**: [Cherednik 2005](https://doi.org/10.1017/cbo9780511546501), *Double Affine Hecke Algebras*; [MacDonald 2003](https://doi.org/10.1017/cbo9780511542824), *Affine Hecke Algebras and Orthogonal Polynomials*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*; [Cherednik 1995](https://doi.org/10.2307/2118632), *Double Affine Hecke Algebras and Macdonald's Conjectures*


### Dual Based Root Data, L-Group Extensions, and Langlands Parameters

`PaperLib.RepresentationTheory.Langlands.DualGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/DualGroup.lean) · 82 public theorems · 15 definitions · 808 lines

The algebraic architecture of the Langlands program associates to a based root datum `(P, b)` its dual based root datum `(P.flip, b.flip)`, transports group actions on `(P, b)` via the contragredient automorphism isomorphism `RootPairing.Equiv.autFlip`, and assembles a dual group `H` with a Galois or Weil group `Γ` into the semidirect `L`-group `H ⋊[φ] Γ`. Admissible homomorphisms into `H ⋊[φ] Γ` over `π : W →* Γ` are governed by crossed `1`-cocycles `W → H`, with `H`-conjugacy matching crossed cohomology and `L`-morphisms inducing functorial transfer of parameters.

**Main declarations**

- `RootPairing.map_autFlip_weylGroup`, `RootPairing.weylGroupFlip`: contragredient isomorphism `P.weylGroup ≃* P.flip.weylGroup` restricting `RootPairing.Equiv.autFlip P`.
- `RootPairing.Base.mem_basedAut_autFlip_iff`, `RootPairing.Base.map_autFlip_basedAut`, `RootPairing.Base.basedAutFlip`, `RootPairing.Base.dualBasedAction`: contragredient isomorphism `b.basedAut ≃* b.flip.basedAut` and dual based action `Γ →* b.flip.basedAut`.
- `RootPairing.Base.weylGroupFlip_conjWeylGroup`, `RootPairing.Base.weylBasedSemidirectFlip`, `RootPairing.Base.autFlip_semidirectProductMulEquiv`: conjugation equivariance, semidirect duality isomorphism, and compatibility square with `b.semidirectProductMulEquiv`.
- `SemidirectProduct.IsLHom`, `SemidirectProduct.IsCrossedCocycle`, `SemidirectProduct.cocycleOfLHom`, `SemidirectProduct.lHomOfCocycle`, `SemidirectProduct.lHomEquivCocycle`, `SemidirectProduct.lHomOneEquivMonoidHom`: `L`-homomorphisms, crossed `1`-cocycles, Borel's bijection, and its `φ = 1` specialization.
- `SemidirectProduct.AreDualConjugate`, `SemidirectProduct.AreCrossedCohomologous`, `SemidirectProduct.areDualConjugate_lHomOfCocycle_iff`, `SemidirectProduct.areCrossedCohomologous_cocycleOfLHom_iff`: `H`-conjugacy, crossed cohomology, equivalence-relation laws, and exact correspondence.
- `SemidirectProduct.dualGroupHomOfLMorphism`, `SemidirectProduct.existsUnique_dualGroupHomOfLMorphism`, `SemidirectProduct.IsLHom.comp_of_lMorphism`, `SemidirectProduct.AreDualConjugate.comp_of_lMorphism`: functoriality along `L`-morphisms.
- `SemidirectProduct.exists_nontrivial_isCrossedCocycle_and_not_isCrossedCocycle`, `SemidirectProduct.exists_nontrivial_isLHom_and_not_isLHom`, `SemidirectProduct.exists_nontrivial_isLHom_not_areDualConjugate`, `RootPairing.exists_nontrivial_weylGroupFlip`: domain-authentic nontrivial witnesses.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; Bourbaki 1998, *Lie groups and Lie algebras. Chapters 1–3*; [Borel 1979](https://doi.org/10.1090/pspum/033.2/546608), *Automorphic 𝐿-functions*; [Kottwitz 1984](https://doi.org/10.1215/s0012-7094-84-05129-9), *Stable trace formula: Cuspidal tempered terms*


### Endoscopy, Centralizers, and Conjugacy Rigidity for $\mathrm{GSp}_4$

`PaperLib.RepresentationTheory.Langlands.GSp4Endoscopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/GSp4Endoscopy.lean) · 83 public theorems · 35 definitions · 1,070 lines

Foundations of $\mathrm{GSp}_4$-endoscopy on `SiegelGSp4.GSp4` and `TauCeti.GLSymplecticFin`: Pfaffian determinant–similitude identity $\det(g) = \nu(g)^2$, central scalars `scalarCenter`, the endoscopic group `GSpin4` with embedding `gspin4ToGSp4` and split representation `stdRep`, centralizers and endoscopic character table, Schur's-lemma centralizer theorems and Gan–Takeda conjugacy rigidity over algebraically closed fields, the twisted outer involution $\sigma$ on $\mathrm{GL}_4(R) \times R^\times$, and nontrivial witnesses over $\mathbb{Q}$.

**Main declarations**

- `SiegelGSp4.det_eq_similitude_sq`, `SiegelGSp4.glDet_eq_similitude_sq`, `SiegelGSp4.sympJ4`, `SiegelGSp4.scalarCenter`, `SiegelGSp4.GSpin4`, `SiegelGSp4.gspin4ToGSp4`, `SiegelGSp4.stdRep`, `SiegelGSp4.gl2Rep`, `SiegelGSp4.stdRepGSpin4EquivProd`.
- `SiegelGSp4.gsp4Centralizer`, `SiegelGSp4.sp4Centralizer`, `SiegelGSp4.EndoscopicCentralizer`, `SiegelGSp4.endoscopicCenterDiag`, `SiegelGSp4.endoscopicComponentMap`, `SiegelGSp4.endoscopicCentralizerToGSp4`, `SiegelGSp4.endoCharPlus`–`SiegelGSp4.endoCharTwo`.
- `SiegelGSp4.gsp4Centralizer_eq_range_scalarCenter_of_isSimple`, `SiegelGSp4.sp4Centralizer_eq_pm_one_of_isSimple`, `SiegelGSp4.gsp4CentralizerGSpin4Equiv`, `SiegelGSp4.sp4Centralizer_gspin4_iff`, `SiegelGSp4.sp4ComponentMap`.
- `SiegelGSp4.AreGSp4Conjugate`, `SiegelGSp4.areGSp4Conjugate_of_stdRep_equiv_stable`, `SiegelGSp4.areGSp4Conjugate_of_stdRep_equiv_endoscopic`, `SiegelGSp4.twistedGL4Involution`, `SiegelGSp4.twistedGL4Involution_involutive`, `SiegelGSp4.twistedGL4Involution_fixed_iff`.

**Sources**: [Weissauer 2009](https://doi.org/10.1007/978-3-540-89306-6), *Endoscopy for GSp(4) and the Cohomology of Siegel Modular Threefolds*; [Roberts & Schmidt 2007](https://doi.org/10.1007/978-3-540-73324-9), *Local Newforms for GSp(4)*; [Gan & Takeda 2011](https://doi.org/10.4007/annals.2011.173.3.12), *The local Langlands conjecture for GSp(4)*


### Weil–Deligne Unramified Monodromy Submodules and Inverse Local L-Polynomials

`PaperLib.RepresentationTheory.Langlands.LFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/LFactor.lean) · 23 public theorems · 6 definitions · 369 lines

For a normal inertia subgroup $I \trianglelefteq W$, a $\chi$-monodromy pair $(\rho, N)$, and a Frobenius lift $\Phi \in W$, the unramified monodromy-invariant submodule $V^I_{N=0} = V^I \cap \ker(N)$ is $W$-invariant and carries the restricted Frobenius endomorphism $\rho(\Phi)|_{V^I_{N=0}}$, depending only on the coset $\Phi I \in W / I$. When $V^I_{N=0}$ is finitely generated and projective over $k$, its reversed characteristic polynomial defines the Weil–Deligne inverse local $L$-polynomial $P_I(\rho, N, \Phi; T) \in k[T]$, which has constant coefficient $1$ (hence is invertible in $k\llbracket T \rrbracket$), commutes with arbitrary commutative base change, is invariant under Weil–Deligne equivalence, and is multiplicative on direct sums with finite free unramified monodromy submodules.

**Main declarations**

- `Representation.unramifiedMonodromySubmodule`, `Representation.frobeniusUnramifiedEndo`, `Representation.weilDeligneInvLFactor`: unramified monodromy-invariant submodule $V^I_{N=0}$, restricted Frobenius endomorphism, and inverse local $L$-polynomial.
- `Representation.isUnit_coe_powerSeries_weilDeligneInvLFactor`, `Representation.projectiveCharpolyRev_baseChange_frobeniusUnramifiedEndo`, `Representation.Equiv.unramifiedMonodromyLinearEquiv`, `Representation.Equiv.weilDeligneInvLFactor_eq`, `Representation.unramifiedMonodromyProdLinearEquiv`, `Representation.weilDeligneInvLFactor_prod`: formal power series invertibility, scalar extension, isomorphism invariance, and direct-sum multiplicativity.
- `Representation.steinbergUnramifiedLinearEquiv`, `Representation.weilDeligneInvLFactor_steinbergRep`, `Representation.natDegree_weilDeligneInvLFactor_steinbergRep`: degree-$1$ Steinberg inverse local $L$-polynomial evaluation $1 - 2 X \in \mathbb{Q}[X]$.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*; [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*


### Langlands Dual Tori, Satake Parameter Rigidity, and Automorphic L-Polynomials

`PaperLib.RepresentationTheory.Langlands.SatakeParameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/SatakeParameter.lean) · 38 public theorems · 16 definitions · 683 lines

For an unramified reductive group with coweight monoid or lattice `Λ` and Weyl group `W`, the Satake isomorphism identifies the spherical Hecke algebra with the Weyl-invariant monoid algebra `HeckeCosetModule.wInvariantSubalgebra W k Λ`. Dual-torus points `χ : Λ →* kˣ` carry the contragredient `W`-action `HeckeCosetModule.wOrbitChar` by group automorphisms, descending to the Satake parameter quotient `HeckeCosetModule.SatakeParameter W Λ k = (Λ →* kˣ) / W` and the Satake character map `HeckeCosetModule.satakeCharHom`.

**Main declarations**

- `HeckeCosetModule.dualTorusMulAut`, `HeckeCosetModule.satakeOrbitSetoid`, `HeckeCosetModule.SatakeParameter`, `HeckeCosetModule.satakeCharHom`, `HeckeCosetModule.sphericalSatakeCharHom`: contragredient `W`-action by group automorphisms on `Λ →* Sˣ`, Satake parameter quotient, and Satake algebra-character maps.
- `SemidirectProduct.unramifiedLHomEquivDualTorus`: bijection between split unramified `L`-homomorphisms `Multiplicative ℤ →* (Λ →* kˣ) ⋊[1] Unit` and dual-torus points `Λ →* kˣ`.
- `HeckeCosetModule.wOrbitAlgHom_eq_iff`, `HeckeCosetModule.satakeCharHom_injective`, `HeckeCosetModule.comp_satakeCharHom_injective`, `HeckeCosetModule.sphericalSatakeCharHom_injective`: Satake parameter Weyl-orbit rigidity over an integral domain `k` and injectivity into spherical Hecke algebra characters.
- `HeckeCosetModule.satakeInvLPoly`, `HeckeCosetModule.satakeInvLPoly_sumElim`, `HeckeCosetModule.satakeInvLPoly_inv`, `HeckeCosetModule.satakeInvLPoly_wOrbitChar`, `HeckeCosetModule.satakeParameterInvLPoly`: automorphic Satake inverse `L`-polynomials, Euler multiplicativity, and `W`-orbit descent.
- `HeckeCosetModule.unramifiedSatakeRep`, `HeckeCosetModule.isWeilDeligne_unramifiedSatakeRep_zero`, `HeckeCosetModule.unramifiedMonodromySubmodule_unramifiedSatakeRep_eq_top`, `HeckeCosetModule.unramifiedSatakeSubmoduleLinearEquiv`, `HeckeCosetModule.weilDeligneInvLFactor_unramifiedSatakeRep`: diagonal unramified Galois/Weil representation on `I → k` and exact matching of Weil–Deligne and Satake inverse `L`-polynomials.
- `HeckeCosetModule.exists_nontrivial_satakeOrbit_and_separation`, `HeckeCosetModule.satakeInvLPoly_pgl2Witness`, `HeckeCosetModule.weilDeligneInvLFactor_pgl2Witness`: domain-authentic `[Nontrivial]` witnesses for Satake orbit equivalence, orbit separation, and degree-`2` `L`-factor matching.

**Sources**: [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*; [Borel 1979](https://doi.org/10.1090/pspum/033.2/546608), *Automorphic 𝐿-functions*


### Tame Weil Cohomology, Euler–Poincaré Vanishing, and Steinberg Acyclicity

`PaperLib.RepresentationTheory.Langlands.TameWeilCohomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/TameWeilCohomology.lean) · 81 public theorems · 23 definitions · 962 lines

Flags: 1 formalization caveat

This module develops the explicit two-step cochain complex computing the cohomology of a tame local Weil group presentation $\langle \sigma, \tau \mid \sigma^{-1} \tau \sigma = \tau^q \rangle$ acting on a $k$-module $V$, together with its Euler–Poincaré characteristic vanishing, a cohomological-dimension-$2$ spectral-sequence nonvanishing criterion, and the total acyclicity of the tame Steinberg extension $0 \to \mathbf{1}(1) \to E_q \to \mathbf{1} \to 0$.

**Main declarations**

- `Representation.IsTameWeilPair`, `Representation.tameNormOp`, `Representation.IsTameWeilPair.square_comm`: tame Weil pair relation, norm operator, and fundamental square commutativity.
- `Representation.tameWeilD0`, `Representation.tameWeilD1`, `Representation.IsTameWeilPair.d1_comp_d0_eq_zero`, `Representation.tameWeilH0`, `Representation.tameWeilH1`, `Representation.tameWeilH2`, `Representation.tameWeilH0Equiv`, `Representation.tameWeilH1Equiv`, `Representation.tameWeilH2Equiv`: two-step cochain complex, cohomology modules, and equivariant linear-equivalence functoriality.
- `Representation.IsTameWeilPair.finrank_tameWeilH1_eq_add`, `Representation.IsTameWeilPair.eulerChar_tameWeil_eq_zero`, `Representation.IsTameWeilPair.nontrivial_tameWeilH1_of_nontrivial_H0_or_H2`: Euler–Poincaré characteristic vanishing and $H^1$-nonvanishing over a field.
- `Representation.tameWeilIncomingD2`, `Representation.tameWeilE3`, `Representation.tameWeilE3OneEquivE2One`, `Representation.exists_nontrivial_tameWeilE2_and_E3_one`: cohomological-dimension-$2$ spectral-sequence degeneration on the $p = 1$ column and nonvanishing criterion.
- `Representation.tameSteinbergSigma`, `Representation.tameSteinbergTau`, `Representation.tameSteinbergSub`, `Representation.isTameWeilPair_tameSteinberg`, `Representation.tameSteinberg_sub_invariant`, `Representation.tameSteinberg_quot_trivial`, `Representation.tameSteinberg_finrank_all_zero`, `Representation.tameSplit_finrank_eq`, `Representation.not_isTameWeilPair_swap_diag`: tame Steinberg extension, total acyclicity, sharp split witness, and `[Nontrivial]` negative witness.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*


### Weil–Deligne Representations and Tate–Deligne Automatic Nilpotency

`PaperLib.RepresentationTheory.Langlands.WeilDeligne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/Langlands/WeilDeligne.lean) · 70 public theorems · 11 definitions · 708 lines

This module develops monodromy operators, Weil–Deligne representations, Tate–Deligne automatic nilpotency, and tensor-contragredient operations for representations of a group or monoid $W$ relative to a scale character $\chi : W \to k^\times$.

**Main declarations**

- `Representation.IsMonodromy`, `Representation.IsWeilDeligne`, `Representation.IsSmoothWeilDeligne`, `Representation.smoothMonodromyEndo`, `Representation.IsWeilDeligne.smoothRep`: $\chi$-monodromy, Weil–Deligne, and smooth restriction.
- `Representation.IsMonodromy.projectiveCharpolyRev_eq_one`, `Representation.IsMonodromy.charpoly_eq_X_pow_finrank`, `Representation.IsMonodromy.pow_finrank_eq_zero`, `Representation.IsMonodromy.isNilpotent_of_pow_ne_one`, `Representation.IsMonodromy.isWeilDeligne_of_pow_ne_one`, `Representation.IsMonodromy.isWeilDeligne_of_not_isOfFinOrder`, `Representation.IsMonodromy.trace_pow_eq_zero`: Tate–Deligne automatic nilpotency.
- `Representation.IntertwiningMap.IsWeilDeligneHom`, `Representation.Equiv.isMonodromy_iff`, `Representation.Equiv.isWeilDeligne_iff`, `Representation.isMonodromy_prod_iff`, `Representation.isWeilDeligne_prod_iff`, `Representation.weilDeligneTensorEndo`, `Representation.IsMonodromy.tprod`, `Representation.IsWeilDeligne.tprod`, `Representation.isMonodromy_charTwist_iff`, `Representation.isWeilDeligne_charTwist_iff`, `Representation.weilDeligneDualEndo`, `Representation.IsMonodromy.dual`, `Representation.IsWeilDeligne.dual`, `Representation.dualContractLeft`, `Representation.isWeilDeligneHom_dualContractLeft`: morphisms and tensor-contragredient calculus.
- `Representation.steinbergScaleChar`, `Representation.steinbergRep`, `Representation.steinbergMonodromy`, `Representation.isWeilDeligne_steinbergRep`, `Representation.not_isMonodromy_steinbergRep_id`: `[Nontrivial]` Steinberg witnesses.

**Sources**: [Bushnell & Henniart 2006](https://doi.org/10.1007/3-540-31511-x), *The Local Langlands Conjecture for GL(2)*; [Deligne 2009](https://doi.org/10.1007/978-3-540-37855-6_7), *Les Constantes des Equations Fonctionnelles des Fonctions L*; [Tate 1979](https://doi.org/10.1090/pspum/033.2/546607), *Number theoretic background*


