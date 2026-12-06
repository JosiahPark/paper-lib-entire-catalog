# Hida Ordinary Klingen Congruence

Area `PaperLib.NumberTheory.HidaOrdinaryKlingenCongruence` of DeepMind's PaperLib: 4 modules, 194 public theorems, 64 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CongruenceModuleDuality` | 68 | Hecke-Equivariant Ordinary Sequences, Congruence Module Pushouts, and Hida Duality |
| `HidaOrdinaryIdempotent` | 70 | Hida's Ordinary Projector on Profinite and Adically Complete Modules |
| `KlingenCuspCongruence` | 23 | Ribet–Wiles–Skinner–Urban Cusp-Form Lifting and Height-One Eisenstein Congruences |
| `OrdinaryEisensteinCongruence` | 33 | Ordinary Hida Klingen Eisenstein Congruences and Characteristic Ideal Bounds |

### Hecke-Equivariant Ordinary Sequences, Congruence Module Pushouts, and Hida Duality

`PaperLib.NumberTheory.HidaOrdinaryKlingenCongruence.CongruenceModuleDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HidaOrdinaryKlingenCongruence/CongruenceModuleDuality.lean) · 68 public theorems · 30 definitions · 1,057 lines

This module builds the algebraic congruence and duality toolkit bridging Hida's ordinary projector (`PaperLib.NumberTheory.HidaOrdinaryKlingenCongruence.HidaOrdinaryIdempotent`) with Eisenstein congruence ideals and Hida duality:

1. **Hecke-equivariant ordinary submodules**: for any commutative $R$-algebra $T$ commuting with a distinguished operator $u$, `HidaOrdinary.adicOrdinaryHeckeSubmodule` promotes `adicOrdinarySubmodule I u` to a `Submodule T M` without introducing orphan instances, preserving `Module.Finite R` and `Module.IsTorsionFree R`; `adicOrdinaryHeckeMap_exact` lifts $T$-equivariant short exact sequences $0 \to S \to M \to C \to 0$ to $0 \to S^{\mathrm{ord}} \to M^{\mathrm{ord}} \to C^{\mathrm{ord}} \to 0$, and `isAdicComplete_prod` preserves $I$-adic completeness on products.
2. **Cuspidal Hecke quotient and Eisenstein ideal pushout**: defines the representation `heckeActionHom : T →ₐ[R] Module.End R S`, its image `cuspHeckeSubalgebra`, the surjective cuspidal projection `cuspHeckeHom : T →ₐ[R] cuspHeckeSubalgebra`, the Eisenstein ideal `eisensteinIdeal χ := ker χ`, the cuspidal Eisenstein ideal `cuspidalEisensteinIdeal π_S χ := π_S(ker χ)`, the Hecke congruence ideal `heckeCongruenceIdeal π_S χ := χ(ker π_S) ⊆ R`, and the pushout isomorphism `eisensteinQuotientAlgEquiv : (T_S ⧸ cuspidalEisensteinIdeal π_S χ) ≃ₐ[R] (R ⧸ heckeCongruenceIdeal π_S χ)`.
3. **Hida duality pairing and module-level congruence isomorphism**: defines `heckePairing (a₀ : M →ₗ[R] R) : M →ₗ[R] Module.Dual R T`, proves eigenform pairing identities, constructs the module-level congruence pushout equivalences `congruenceModuleEquiv`, `congruenceModuleProdEquivLeft`, `congruenceModuleProdEquivRight`, and kernel-to-congruence equivalences, exhibits a `[Nontrivial]` concrete witness over `ℤ`, and provides the split congruence algebra `CongruenceSplitRing R ϖ` with projections `congruenceSplitFstAlgHom` and `congruenceSplitSndAlgHom`.

**Public declarations** (extracted from source; the module docstring lists none)

`adicOrdinaryHeckeSubmodule`, `adicOrdinaryHeckeSubmodule_restrictScalars`, `mem_adicOrdinaryHeckeSubmodule_iff`, `adicOrdinaryHeckeSubmoduleLinearEquiv`, `adicOrdinaryHeckeSubmoduleLinearEquiv_apply`, `moduleFinite_adicOrdinaryHeckeSubmodule`, `isTorsionFree_adicOrdinaryHeckeSubmodule`, `adicOrdinaryHeckeMap`, `adicOrdinaryHeckeMap_apply`, `adicOrdinaryHeckeMap_exact`, `isAdicComplete_prod`, `heckeActionHom`, `heckeActionHom_apply`, `ker_heckeActionHom`, `cuspHeckeSubalgebra`, `cuspHeckeSubalgebra_def`, `mem_cuspHeckeSubalgebra_iff`, `cuspHeckeHom`, `cuspHeckeHom_apply`, `cuspHeckeHom_surjective`, `ker_cuspHeckeHom`, `cuspHeckeQuotientEquivRange`, `cuspHeckeQuotientEquivRange_mk`, `eisensteinIdeal`, `eisensteinIdeal_def`, `mem_eisensteinIdeal_iff`, `algHom_surjective_of_algebra`, `cuspidalEisensteinIdeal`, `cuspidalEisensteinIdeal_def`, `heckeCongruenceIdeal`, `heckeCongruenceIdeal_def`, `mem_cuspidalEisensteinIdeal_iff`, `mem_heckeCongruenceIdeal_iff`, `eisensteinQuotientAlgEquiv`, `eisensteinQuotientAlgEquiv_mk`, `eisensteinQuotientAlgEquiv_symm_mk`, `kerHeckeCongruenceLinearEquiv`, `kerHeckeCongruenceLinearEquiv_apply`, `heckePairing`, `heckePairing_apply` …

**Literature-linked results**

- *theorem, close match* — Establishes exactness of Hecke-equivariant ordinary sequences, Eisenstein quotient pushout isomorphisms, eigenform duality identities, and module-level congruence equivalences. (68 declarations; Hida 1986; Hida 1986; Mazur 1977; Wiles 1988)

**Sources**: [Hida 2011](https://doi.org/10.1142/8277), *Geometric Modular Forms and Elliptic Curves*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Hida 1986](https://doi.org/10.24033/asens.1507), *Iwasawa modules attached to congruences of cusp forms*; [Hida 1986](https://doi.org/10.1007/bf01390329), *Galois representations into GL2 (Z p [[X]]) attached to ordinary cusp forms*; [Mazur 1977](https://doi.org/10.1007/bf02684339), *Modular curves and the Eisenstein ideal*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*


### Hida's Ordinary Projector on Profinite and Adically Complete Modules

`PaperLib.NumberTheory.HidaOrdinaryKlingenCongruence.HidaOrdinaryIdempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HidaOrdinaryKlingenCongruence/HidaOrdinaryIdempotent.lean) · 70 public theorems · 13 definitions · 1,483 lines

This module develops Hida's ordinary idempotent projector $e_{\mathrm{ord}} = \lim_{n \to \infty} u^{n!}$ in four layers:

1. **Finite-type factorial stabilization**: on any finite set $Q$ and self-map $u : Q \to Q$, the iterates $u^{[n!]}$ stabilize at $n = |Q|$ (`iterate_factorial_eq_iterate_card_factorial`), yielding an idempotent `u^[Nat.card Q !]` whose restriction to its range is bijective with explicit inverse `u^[(Nat.card Q + 1)! - 1]`.
2. **Profinitely locally finite operators**: for a Hausdorff complete uniform $R$-module $M$ with a neighborhood basis of $u$-invariant open submodules of finite quotient (`HidaOrdinary.IsProfinitelyLocallyFinite`), `(fun n ↦ u^[n!] x)` and `(fun n ↦ u^[n! - 1] x)` converge to continuous $R$-linear endomorphisms `HidaOrdinary.hidaOrdinaryProjector` ($e_{\mathrm{ord}}$) and `HidaOrdinary.hidaOrdinaryInverse`, yielding:
- idempotence, commutativity with every continuous endomorphism commuting with $u$, and uniqueness;
- invertible restriction `HidaOrdinary.ordinaryContinuousEquiv` on $M^{\mathrm{ord}} = \mathrm{range}(e_{\mathrm{ord}})$ and characterization $M^{\mathrm{ord}} = \bigcap_{k \ge 1} \mathrm{range}(u^k)$;
- topological nilpotence of $u$ on $\ker(e_{\mathrm{ord}})$ and the direct sum decomposition $M = M^{\mathrm{ord}} \oplus \ker(e_{\mathrm{ord}})$;
- functoriality and exactness of $M \mapsto M^{\mathrm{ord}}$ on short exact sequences.
3. **Adically complete Noetherian modules**: for any Noetherian ring $R$ with an ideal $I$ such that $R \mathbin{/} I$ is finite (e.g., $\mathbb{Z}_p$, $\mathcal{O}_K$, or $\mathcal{O}_K\llbracket T_1, \dots, T_d \rrbracket$), any finitely generated $I$-adically complete $R$-module $M$ satisfies $\mathrm{Finite}(M \mathbin{/} I^k M)$, giving the purely algebraic projector `HidaOrdinary.adicOrdinaryProjector`, invertibility on the ordinary submodule, and exactness of the ordinary-part functor.
4. **Concrete witness**: explicit realization on $\mathbb{Z}_p \times \mathbb{Z}_p$ with $u(x, y) = (x, p y)$, verifying $e_{\mathrm{ord}}(x, y) = (x, 0)$ with nontrivial ordinary and nilpotent summands.

**Public declarations** (extracted from source; the module docstring lists none)

`iterate_factorial_eq_iterate_card_factorial`, `iterate_factorial_idem`, `iterate_factorial_apply_factorial_sub_one`, `iterate_factorial_sub_one_eq_iterate_succ`, `iterate_succ_factorial_sub_one`, `iterate_factorial_sub_one_apply`, `iterate_factorial_eq_self_of_mem_range_pow`, `linearMap_pow_factorial_idem`, `linearMap_pow_eq_zero_of_pow_factorial_eq_zero`, `IsProfinitelyLocallyFinite`, `isProfinitelyLocallyFinite_def`, `isProfinitelyLocallyFinite_of_compactModule`, `IsProfinitelyLocallyFinite.restrict`, `IsProfinitelyLocallyFinite.quotient`, `hidaOrdinaryProjector`, `hidaOrdinaryInverse`, `tendsto_iterate_factorial_hidaOrdinaryProjector`, `tendsto_iterate_factorial_sub_one_hidaOrdinaryInverse`, `hidaOrdinaryProjector_apply`, `hidaOrdinaryInverse_apply`, `comp_hidaOrdinaryProjector_of_semiconj`, `comp_hidaOrdinaryInverse_of_semiconj`, `comp_hidaOrdinaryProjector_comm`, `apply_hidaOrdinaryProjector_comm`, `comp_hidaOrdinaryInverse_comm`, `u_comp_hidaOrdinaryInverse_eq`, `hidaOrdinaryInverse_comp_u_eq`, `hidaOrdinaryProjector_comp_self`, `hidaOrdinaryProjector_apply_hidaOrdinaryProjector`, `isIdempotentElem_hidaOrdinaryProjector`, `hidaOrdinaryProjector_comp_hidaOrdinaryInverse`, `hidaOrdinaryInverse_comp_hidaOrdinaryProjector`, `ordinarySubmodule`, `mem_ordinarySubmodule_iff`, `isClosed_ordinarySubmodule`, `mem_ordinarySubmodule_iff_forall_mem_range_pow`, `ordinaryContinuousEquiv`, `tendsto_iterate_zero_of_mem_ker`, `tendsto_iterate_sub_hidaOrdinaryProjector_zero`, `isCompl_ordinarySubmodule_ker` …

**Literature-linked results**

- *theorem, close match* — Proves factorial-iterate stabilization on finite quotients, convergence, idempotence, invertibility on the ordinary part, topological nilpotence on the kernel, and exactness of the ordinary-part functor. (73 declarations; Hida 1986; Hida 1986; Wiles 1988)

**Sources**: [Hida 2011](https://doi.org/10.1142/8277), *Geometric Modular Forms and Elliptic Curves*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Hida 1986](https://doi.org/10.1007/bf01390329), *Galois representations into GL2 (Z p [[X]]) attached to ordinary cusp forms*; [Hida 1986](https://doi.org/10.24033/asens.1507), *Iwasawa modules attached to congruences of cusp forms*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*


### Ribet–Wiles–Skinner–Urban Cusp-Form Lifting and Height-One Eisenstein Congruences

`PaperLib.NumberTheory.HidaOrdinaryKlingenCongruence.KlingenCuspCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HidaOrdinaryKlingenCongruence/KlingenCuspCongruence.lean) · 23 public theorems · 3 definitions · 813 lines

This module establishes the abstract algebraic mechanism producing cuspidal Eisenstein congruences and Iwasawa characteristic-ideal divisibilities from boundary-vanishing Eisenstein eigenforms:

1. **Cusp-form lifting and congruence ideal containment**: given a $T$-equivariant short exact sequence $0 \to S \xrightarrow{\iota} M \xrightarrow{\mathrm{res}} C \to 0$, a surjective cuspidal Hecke projection $\pi_S : T \twoheadrightarrow T_S$, a character $\chi : T \to_R R$, and a $\chi$-eigenform $E \in M$ whose boundary satisfies $\mathrm{res}(E) \in J \cdot C$, `HidaOrdinary.exists_cuspForm_sub_mem_smul_top` lifts $E$ modulo $J$ to a cusp form $f \in S$ with $\iota(f) - E \in J \cdot M$. When an $R$-linear functional $a_0 : M \to_R R$ is primitive modulo $J$ at $E$ (`IsUnit (Ideal.Quotient.mk J (a₀ E))`), `HidaOrdinary.cuspFormLiftCongruence` proves `heckeCongruenceIdeal π_S χ ≤ J` and `HidaOrdinary.cuspEisensteinQuotientSurj` constructs a surjective $R$-algebra map $(T_S / I_S) \twoheadrightarrow R / J$. Under principal torsion-freeness on $C$, `HidaOrdinary.cuspForm_heckeCongruence_of_span_singleton` yields the internal congruence $\pi_S(t) \cdot f - \chi(t) \cdot f \in (L) \cdot S$.
2. **Ordinary eigenvector lifting**: `HidaOrdinary.adicOrdinaryProjector_eq_self_of_unit_smul` proves that any $u$-eigenvector with unit eigenvalue $\alpha \in R^\times$ lies in `adicOrdinarySubmodule I u`.
3. **Skinner–Urban Proposition 12.4 (height-one length and characteristic-ideal bounds)**: combining `eisensteinQuotientAlgEquiv` with height-one localization at DVR primes and `TauCeti.Iwasawa.charIdeal_le_span_singleton_iff_length`, `HidaOrdinary.heightOneLength_cuspidalEisenstein_ge` proves $\mathrm{ord}_P(L_{\mathrm{Eis}}) \le \mathrm{length}_{A_P}((T_S / I_S)_P)$, and `HidaOrdinary.charIdeal_cuspidalEisenstein_le` deduces $\mathrm{char}_A(T_S / I_S) \le (L_{\mathrm{Eis}})$ over any Noetherian UFD $A$.
4. **Concrete nontrivial witness**: realizes the exact sequence on the congruence lattice $M = \{(x, y) \in \mathbb{Z}^2 \mid p \mid x - y\}$ with $E = (p, 0)$ and primitive functional $a_0(x, y) = (x - y)/p$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_cuspForm_sub_mem_smul_top`, `exists_cuspForm_a₀_congr`, `exists_cuspForm_sub_eq_neg_smul_of_mem_span_singleton`, `range_inter_span_singleton_smul_eq_map`, `cuspForm_heckeCongruence_of_span_singleton`, `cuspFormLiftCongruence`, `cuspEisensteinQuotientSurj`, `cuspEisensteinQuotientSurj_def`, `cuspEisensteinQuotientSurj_surjective`, `cuspEisensteinQuotientSurj_mk`, `adicOrdinaryProjector_eq_self_of_unit_smul`, `mem_adicOrdinarySubmodule_of_unit_smul`, `mem_adicOrdinaryHeckeSubmodule_of_unit_smul`, `comap_cuspidalEisensteinIdeal_eq_heckeCongruenceIdeal`, `moduleFinite_cuspidalEisensteinQuotient`, `isTorsion_cuspidalEisensteinQuotient_of_exists_ker_ne_zero`, `le_length_localizedModule_quotient_of_le_heightOneIdealOrder`, `heightOneLength_cuspidalEisenstein_ge`, `charIdeal_cuspidalEisenstein_le`, `primitiveCoeffIdeal`, `primitiveCoeffIdeal_def`, `eval_mem_primitiveCoeffIdeal`, `charIdeal_cuspidalEisenstein_le_of_primitiveCoeffIdeal`, `charIdeal_cuspidalEisenstein_le_of_isCoprime_primitiveCoeffIdeal`, `cuspFormLift_int_witness`

**Literature-linked results**

- *theorem, close match* — Proves cusp-form lifting from boundary vanishing, Hecke congruence ideal bounds, ordinary unit-eigenvector retention, and height-one length and Iwasawa characteristic-ideal divisibilities. (23 declarations; Ribet 1976; Mazur & Wiles 1984; Wiles 1988; Skinner & Urban 2013)

**Sources**: [Hida 2011](https://doi.org/10.1142/8277), *Geometric Modular Forms and Elliptic Curves*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Mazur & Wiles 1984](https://doi.org/10.1007/bf01388599), *Class fields of abelian extensions of Q*; [Wiles 1988](https://doi.org/10.1007/bf01394275), *On ordinary λ-adic representations associated to modular forms*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Hida 1986](https://doi.org/10.24033/asens.1507), *Iwasawa modules attached to congruences of cusp forms*


### Ordinary Hida Klingen Eisenstein Congruences and Characteristic Ideal Bounds

`PaperLib.NumberTheory.HidaOrdinaryKlingenCongruence.OrdinaryEisensteinCongruence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/HidaOrdinaryKlingenCongruence/OrdinaryEisensteinCongruence.lean) · 33 public theorems · 18 definitions · 1,478 lines

This module combines the adic Hida ordinary projector (`HidaOrdinary.adicOrdinaryProjector`, `HidaOrdinary.adicOrdinaryHeckeSubmodule`) with cuspidal congruence lifting and characteristic-ideal divisibility (`HidaOrdinary.cuspFormLiftCongruence`, `HidaOrdinary.charIdeal_cuspidalEisenstein_le`) to prove end-to-end ordinary Klingen Eisenstein congruence theorems over `I`-adically complete Noetherian rings and Noetherian UFDs:

1. **Ordinary projections and end-to-end congruence theorems**: `HidaOrdinary.adicOrdinaryHeckeProj` maps boundary spaces into `adicOrdinaryHeckeSubmodule`, `HidaOrdinary.heckeCongruenceIdeal_le_of_submodule` relates congruence ideals along submodule annihilator quotients, and `HidaOrdinary.ordinary_klingen_congruence_of_adically_complete`, `HidaOrdinary.ordinary_klingen_heightOneLength_ge_of_adically_complete`, `HidaOrdinary.ordinary_klingen_charIdeal_le_of_adically_complete`, and `HidaOrdinary.ordinary_klingen_charIdeal_le_of_primitiveCoeffIdeal` deduce cuspidal Hecke algebra surjections, height-one length bounds, and characteristic-ideal divisibilities on `S^ord`.
2. **Weight-12 Ramanujan congruence witness modulo `691`**: `HidaOrdinary.eisensteinTwelve`, `HidaOrdinary.eisensteinTwelve_def`, `HidaOrdinary.e₄Cube`, `HidaOrdinary.e₄Cube_def`, `HidaOrdinary.qExpansion_e₄Cube`, `HidaOrdinary.eisenstein_twelve_eq_E4_cube_sub_discriminant`, `HidaOrdinary.heckeTLevelOne_eisensteinTwelve`, `HidaOrdinary.ramanujan_tau_mod_691`, `HidaOrdinary.sixNineOne_dvd_ramanujanTau_sub_sigma`, `HidaOrdinary.heckeTLevelOne_e₄Cube`, `HidaOrdinary.finite_padicInt_quot_maxIdeal`, and `HidaOrdinary.weight12OrdinaryKlingen_mod_691_witness`.
3. **Two-variable Iwasawa congruence witness over `ℤ_[p]⟦X⟧`**: `HidaOrdinary.finite_iwasawa_quot_maxIdeal` and `HidaOrdinary.iwasawaOrdinaryKlingen_charIdeal_witness` at the arithmetic weight-3 height-one prime `(X - p)` where Hida's ordinary projector annihilates a non-ordinary summand.

**Public declarations** (extracted from source; the module docstring lists none)

`adicOrdinaryHeckeProj`, `adicOrdinaryHeckeProj_def`, `adicOrdinaryHeckeProj_apply`, `adicOrdinaryHeckeProj_eq_map`, `heckeCongruenceIdeal_le_of_submodule`, `ordinary_klingen_congruence_of_adically_complete`, `ordinary_klingen_heightOneLength_ge_of_adically_complete`, `ordinary_klingen_charIdeal_le_of_adically_complete`, `ordinary_klingen_charIdeal_le_of_primitiveCoeffIdeal`, `congruenceSplitProdAlgHom`, `congruenceSplitProdAlgHom_def`, `congruenceSplitProdAlgHom_apply`, `congruenceSplitProdModule`, `congruenceSplitProdModule_def`, `congruenceSplitProdModule_smul`, `congruenceSplitProdTower`, `congruenceSplitCuspModule`, `congruenceSplitCuspModule_def`, `congruenceSplitCuspModule_smul`, `congruenceSplitCuspTower`, `eisensteinTwelve`, `eisensteinTwelve_def`, `e₄Cube`, `e₄Cube_def`, `qExpansion_e₄Cube`, `eisenstein_twelve_eq_E4_cube_sub_discriminant`, `heckeTLevelOne_eisensteinTwelve`, `ramanujan_tau_mod_691`, `sixNineOne_dvd_ramanujanTau_sub_sigma`, `heckeTLevelOne_e₄Cube`, `finite_padicInt_quot_maxIdeal`, `weight12OrdinaryKlingen_mod_691_witness`, `finite_iwasawa_quot_maxIdeal`, `congruenceSplitExtCuspAlgHom`, `congruenceSplitExtCuspAlgHom_def`, `congruenceSplitExtCuspAlgHom_apply`, `congruenceSplitExtCuspModule`, `congruenceSplitExtCuspModule_def`, `congruenceSplitExtCuspModule_smul`, `congruenceSplitExtCuspTower` …

**Literature-linked results**

- *theorem, close match* — Proves end-to-end ordinary Klingen-Eisenstein congruence theorems, Iwasawa characteristic-ideal bounds over adically complete Noetherian UFDs, and the weight-12 modulo-691 Ramanujan congruence witness. (33 declarations; Skinner & Urban 2013; Hida 1986; Hida 1986; Ribet 1976)

**Sources**: [Hida 2011](https://doi.org/10.1142/8277), *Geometric Modular Forms and Elliptic Curves*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Skinner & Urban 2013](https://doi.org/10.1007/s00222-013-0448-1), *The Iwasawa Main Conjectures for GL2*; [Hida 1986](https://doi.org/10.1007/bf01390329), *Galois representations into GL2 (Z p [[X]]) attached to ordinary cusp forms*; [Hida 1986](https://doi.org/10.24033/asens.1507), *Iwasawa modules attached to congruences of cusp forms*; [Ribet 1976](https://doi.org/10.1007/bf01403065), *A modular construction of unramified p-extensions of Q(μ_p)*; [Mazur 1977](https://doi.org/10.1007/bf02684339), *Modular curves and the Eisenstein ideal*


