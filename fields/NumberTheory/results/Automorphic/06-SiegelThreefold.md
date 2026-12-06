# Automorphic — SiegelThreefold

Area `PaperLib.NumberTheory.Automorphic` of DeepMind's PaperLib: 387 modules, 16,703 public theorems, 5,812 definitions. This file is part 6 of 7 (17 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SiegelThreefold/SiegelReducibleBase` | 11 | Coalescent Reducible Deformation Base, Cotangent--Derivation Duality, and Congruence Bounds |
| `SiegelThreefold/SiegelSatakeStrata` | 70 | Satake--Baily--Borel Boundary Stratification and Tits Building of $\mathrm{Sp}_4$ |
| `SiegelThreefold/SiegelSturmBound` | 34 | Genus-$2$ Sturm Trace Truncation Box, Free Integral Lattices, and Congruence Detection |
| `SiegelThreefold/SiegelSympLie` | 39 | Symplectic Lie Algebra $\mathfrak{sp}_4$, Trace Pairing, and Split Regular Semisimple Tori |
| `SiegelThreefold/SiegelThetaChar` | 28 | Affine-Symplectic Action of $\mathrm{Sp}_{4}(\mathbb{F}_{2}) \cong S_{6}$ on Theta Characteristics |
| `SiegelThreefold/SiegelThetaLift` | 73 | Weil Representation and Siegel--Weil Theta Kernel for $(\mathrm{O}(V), \mathrm{Sp}_4)$ |
| `SiegelThreefold/SiegelThetaOps` | 88 | Genus-Two Theta Characteristics, Weil Pairing, Göpel Tetrads, and Rosenhain Systems |
| `SiegelThreefold/SiegelTransportBase` | 12 | Universe-Polymorphic Field Transport for $S$-Ramified Galois Groups and `plusTateShafarevich` |
| `SiegelThreefold/SiegelTwistNonvanishing` | 39 | Fundamental-Discriminant Siegel Nonvanishing, Katsurada Series, and Mod-`ℓ` Half-Integral Twists |
| `SiegelThreefold/SiegelUpperHalf` | 22 | Genus-2 Siegel Upper Half-Space, Symplectic Block Action, and Automorphy Cocycle |
| `SiegelThreefold/SiegelVectorWeight` | 42 | Vector-Valued Regular-Weight $(2m + 2, 3)$ Genus-2 Siegel Modular Forms |
| `SiegelThreefold/SiegelWittOperator` | 50 | Diagonal Embedding $\mathbb{H}_1^2 \hookrightarrow \mathbb{H}_2$ and Witt Restriction |
| `SiegelThreefold/SpinorHeckeQuartic` | 47 | Degree-4 Symplectic Spinor Hecke Polynomials, Satake Factorization, and Weil Purity |
| `SiegelThreefold/SymplecticAdequateBase` | 39 | Symplectic Group $\mathrm{GSp}_4$, Square-Zero Smoothness, and Symplectic Adequacy |
| `SiegelThreefold/SymplecticDefBase` | 45 | Symplectic Adjoint Lie Algebra, Conjugation Split, and Regular Crystalline Hodge Filtration |
| `SiegelThreefold/SymplecticLocalDef` | 19 | Framed Fixed-Similitude $\mathrm{GSp}_4$-Deformation Rings and Complete Obstruction Theory |
| `SiegelThreefold/UnramifiedSelmerBase` | 11 | Unramified Locally-Trivial Selmer Structures and DVR Fitting-Length Helpers |

### Coalescent Reducible Deformation Base, Cotangent--Derivation Duality, and Congruence Bounds

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelReducibleBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelReducibleBase.lean) · 11 public theorems · 13 definitions · 746 lines

Establishes the foundational commutative-algebraic layer for coalescent reducible deformation-to- Hecke systems over a discrete valuation ring $\mathcal{O}$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Coalescent Reducible Systems and Cotangent Functoriality**: defines the pure-data carrier `CoalescentReducibleRing` and compatibility predicate `IsCoalescentReducibleRing` for a reducible deformation ring $R$ with Eisenstein augmentation $\pi_R : R \to_{\mathcal{O}} \mathcal{O}$ ($I_R = \ker \pi_R$) surjecting onto a modular Hecke algebra $\mathbb{T}$ with compatible augmentation $\pi_{\mathbb{T}} : \mathbb{T} \to_{\mathcal{O}} \mathcal{O}$ ($\pi_{\mathbb{T}} \circ \phi = \pi_R$). Constructs the canonical surjection $\Phi_R = I_R / I_R^2 \twoheadrightarrow I_{\mathbb{T}} / I_{\mathbb{T}}^2 = \Phi_{\mathbb{T}}$, proving length monotonicity $\mathrm{length}_{\mathcal{O}}(\Phi_{\mathbb{T}}) \le \mathrm{length}_{\mathcal{O}}(\Phi_R)$ and congruence ideal inclusion $\eta_R \le \eta_{\mathbb{T}}$.
2. **Cotangent--Derivation Tangent Equivalence and Divisible Matlis Selmer Bound**: proves the canonical isomorphism $\mathrm{Hom}_{\mathcal{O}}(\Phi_A, M) \simeq \mathrm{Der}_{\mathcal{O}}(A, M_{\lambda})$ (`augCotangentDualEquivDerivation`) and proves that any $\mathcal{O}$-module embedding into the divisible Matlis dual $\mathrm{Hom}_{\mathcal{O}}(\Phi_R, \mathrm{Frac}(\mathcal{O}) / \mathcal{O})$ has length bounded by $\mathrm{length}_{\mathcal{O}}(\Phi_R)$ in $\mathbb{N}\infty$.
3. **Unconditional Wiles--Lenstra Cotangent Congruence Inequality**: proves `dvr_congruence_length_le_idealCotangent`, showing $\mathrm{length}_{\mathcal{O}}(\mathcal{O} / \eta_{\mathbb{T}}) \le \mathrm{length}_{\mathcal{O}}(\Phi_{\mathbb{T}})$ for every finite free $\mathcal{O}$-algebra $\mathbb{T}$ of arbitrary rank over a discrete valuation ring $\mathcal{O}$ via Smith normal form, Nakayama's lemma, and adjugate annihilation.

**Main definitions**

- `CoalescentReducibleRing`, `IsCoalescentReducibleRing`, `CoalescentReducibleRing.cotangentMap`.
- `augDerivationSubmodule`, `augCotangentDualEquivDerivation`, `ReducibleDivisibleQuot`.

**Main results**

- `CoalescentReducibleRing.cotangentMap_surjective`, `CoalescentReducibleRing.length_cotangentT_le_cotangentR`, `CoalescentReducibleRing.congruenceIdealR_le_congruenceIdealT`, `CoalescentReducibleRing.length_congruenceT_le_congruenceR`.
- `selmer_length_le_cotangentR_of_injective_dual`.
- `dvr_congruence_length_le_idealCotangent`.

**Sources**: [Wiles 1995](https://doi.org/10.2307/2118559), *Modular Elliptic Curves and Fermat's Last Theorem*; [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*


### Satake--Baily--Borel Boundary Stratification and Tits Building of $\mathrm{Sp}_4$

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelSatakeStrata` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelSatakeStrata.lean) · 70 public theorems · 50 definitions · 1,449 lines

Boundary geometry of the genus-$2$ Siegel modular threefold $\mathcal{A}_2^* = \mathcal{A}_2 \sqcup \mathcal{A}_1 \sqcup \mathcal{A}_0$: the concrete symplectic group $\mathrm{Sp}_4(R)$ on $R^{\mathrm{Fin}\,2 \oplus \mathrm{Fin}\,2}$, the spherical Tits building $\Delta(\mathrm{Sp}_4, K)$ of isotropic lines, Lagrangian planes, and isotropic flags in $K^4$, the standard Siegel parabolic $P_S$, Klingen parabolic $P_K$, and Borel subgroup $B = P_S \cap P_K$ with their strict incidence poset, explicit Levi quotients ($M_S \simeq \mathrm{GL}_2$, $M_K \simeq \mathrm{SL}_2 \times \mathbb{G}_m$) and unipotent radicals ($N_S \simeq \mathrm{Sym}_2$, $N_K \simeq \mathrm{Heis}_3$), Witt transitivity over arbitrary fields $K$, integral transitivity of $\mathrm{Sp}_4(\mathbb{Z})$ on rational isotropic flags, and the Satake--Baily--Borel stratification $\mathcal{A}_2^* = \mathcal{A}_2 \sqcup \mathcal{A}_1 \sqcup \mathcal{A}_0$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `satakeSympJ`, `satakeOmega`, `SatakeSp4`: standard split symplectic form $J_2$ on $R^{\mathrm{Fin}\,2 \oplus \mathrm{Fin}\,2}$ and $\mathrm{Sp}_4(R)$ with `ofBlocks` and `mapRingHom`.
- `IsSatakeIsotropic`, `satakeOrth`, `SatakeIsoLine`, `SatakeLagrangian`, `SatakeIsoFlag`, `SatakeIsoSubspace`: isotropic subspaces, symplectic orthogonality, and Tits building poset.
- `siegelParabolic`, `satakeKlingenParabolic`, `borelParabolic`: standard parabolics stabilizing $P_0 = \langle e_1, e_2 \rangle$, $L_0 = \langle e_2 \rangle$, and $L_0 \subset P_0$.
- `siegelLeviEmbed`, `siegelLeviProj`, `siegelUnipotent`, `siegelUnipotentEmbed`, `klingenLeviEmbed`, `satakeKlingenLeviProj`, `klingenUnipotent`, `klingenHeisenberg`, `satakeSL2PairEmbed`: Levi quotients, unipotent radicals, and diagonal $\mathrm{SL}_2^2$.
- `SatakeCuspStratum`, `satakeStratumOfIsoSubspace`: Satake--Baily--Borel stratification $\mathcal{A}_2^* = \mathcal{A}_2 \sqcup \mathcal{A}_1 \sqcup \mathcal{A}_0$.

**Main results**

- `SatakeSp4.mulVec_preserves_omega`, `SatakeSp4.block_relations`, `finrank_add_finrank_satakeOrth`, `finrank_le_two_of_isSatakeIsotropic`, `exists_lagrangian_of_isoLine`, `exists_two_isoLines_of_lagrangian`.
- `mem_siegelParabolic_iff`, `mem_klingenParabolic_iff`, `mem_borelParabolic_iff_fix_flag`, `parabolic_diamond_strict`, `siegelParabolic_levi_decomp`, `siegelUnipotent_comm`, `klingenHeisenberg_mul`, `klingenHeisenberg_commutator`, `klingenParabolic_levi_decomp`.
- `sp4_transitive_isoFlag`, `sp4_transitive_isoLine`, `sp4_transitive_lagrangian`, `sp4_int_transitive_primitive_vec`, `sp4_int_transitive_rat_isoFlag`, `same_stratum_iff_sp4_int_orbit`.

**Sources**: [Baily & Borel 1966](https://doi.org/10.2307/1970457), *Compactification of Arithmetic Quotients of Bounded Symmetric Domains*; [Satake 1960](https://doi.org/10.2307/1969880), *On Representations and Compactifications of Symmetric Riemannian Spaces*; [Satake 1981](https://doi.org/10.1515/9781400856800), *Algebraic Structures of Symmetric Domains*; [Tits 1974](https://doi.org/10.1007/978-3-540-38349-9), *Buildings of Spherical Type and Finite BN-Pairs*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Faltings & Chai 1990](https://doi.org/10.1007/978-3-662-02632-8), *Degeneration of Abelian Varieties*


### Genus-$2$ Sturm Trace Truncation Box, Free Integral Lattices, and Congruence Detection

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelSturmBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelSturmBound.lean) · 34 public theorems · 10 definitions · 1,156 lines

Formalizes the finite half-integral trace truncation box `sturmBox B := {T : HalfIntSym2Pos | T.n + T.m ≤ B}` and its strictly positive-definite cuspidal sub-box `sturmSiegelPosDefBox B`, proves exact explicit cubic cardinality bounds `(sturmBox B).card ≤ (B + 1)^2 * (4 * B + 1) ≤ 5 * (B + 1)^3`, establishes finite-dimensionality over arbitrary fields and finite-generation plus freeness over arbitrary principal ideal domains (including $\mathbb{Z}$) with explicit rank bounds $5 d (B + 1)^3$ (and $10 m (B + 1)^3$ for regular vector weight $(2m + 2, 3)$), proves global Sturm prime-power congruence detection modulo $\varpi^e$ across all Fourier indices, and certifies concrete zero-hypothesis ground realizations and sharpness.

**Main definitions**

- `sturmBox`, `sturmSiegelPosDefBox`: finite trace-$B$ half-integral positive semi-definite and strictly positive-definite matrix boxes inside $\Lambda_2^+$.
- `SturmSiegelVecQExp`: rank-$d$ vector-valued formal genus-$2$ Siegel $q$-expansions `Fin d → SiegelQExp R`.
- `sturmSiegelVecTrunc`, `sturmSiegelPosDefTrunc`: $R$-linear Sturm truncation maps onto `sturmBox B → Fin d → R` and `sturmSiegelPosDefBox B → Fin d → R`.
- `SturmSiegelIsCuspidalVec`: vector-valued cuspidality predicate.
- `sturmSiegelIntegralLattice`: $\mathcal{O}$-integral lattice inside a $K$-subspace of formal vector-valued $q$-expansions along an injective ring homomorphism $\iota : \mathcal{O} \to K$.
- `SturmSiegelHasModSturm`: mod-$\varpi$ Sturm saturation / vanishing criterion on an $\mathcal{O}$-submodule of formal vector-valued $q$-expansions.
- `sturmSiegelDeltaVec`: singleton Fourier-mode vector-valued $q$-expansion used in ground realizations and sharpness constructions.

**Main results**

- `sturmSiegel_mem_sturmBox`, `sturmSiegel_mem_posDefBox`, `sturmSiegel_abs_r_le_of_mem`: exact box membership and off-diagonal bound $|r| \le B \le 2B$.
- `sturmSiegel_card_sturmBox_chain`, `sturmSiegel_card_posDefBox_le_cube`: exact cubic cardinality bounds `(sturmBox B).card ≤ (B + 1)^2 * (4 * B + 1) ≤ 5 * (B + 1)^3`.
- `sturmSiegel_finiteDimensional_of_injective`, `sturmSiegel_finrank_regularWeight_le`, `sturmSiegel_submodule_finiteDimensional`: unconditional finite-dimensionality over any field $K$ with explicit bound `Module.finrank K V ≤ 5 * d * (B + 1)^3`.
- `sturmSiegel_pid_finite_free_of_injective`, `sturmSiegel_int_finite_free_of_injective`, `sturmSiegel_integralLattice_finite_free`: finite generation, freeness, and cubic rank bound over any PID $\mathcal{O}$ and over $\mathbb{Z}$.
- `sturmSiegel_congruence_pow`, `sturmSiegel_injective_of_hasModSturm_pid`, `sturmSiegel_congruence_of_split`: global prime-power $\varpi^e$ and ideal congruence detection at all positive-definite Fourier indices $T$.
- `sturmSiegel_card_low_bounds`, `sturmSiegel_ground_int_lattice_B1`, `sturmSiegel_ground_cusp_lattice_B2`, `sturmSiegel_sharpness_general`, `sturmSiegel_sharpness_cuspidal`, `sturmSiegel_sharpness_mod_saturation`: concrete zero-hypothesis realizations at $B = 1, 2, 3$ and sharpness theorems.

**Sources**: [Faltings & Chai 1990](https://doi.org/10.1007/978-3-662-02632-8), *Degeneration of Abelian Varieties*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*


### Symplectic Lie Algebra $\mathfrak{sp}_4$, Trace Pairing, and Split Regular Semisimple Tori

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelSympLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelSympLie.lean) · 39 public theorems · 16 definitions · 976 lines

Develops the linear-algebraic and Lie-theoretic foundations for $\mathrm{Sp}_4 \le \mathrm{GSp}_4$ and the $10$-dimensional symplectic Lie algebra $\mathfrak{sp}_4$ with respect to the standard block symplectic form $J = \begin{pmatrix} 0 & I_2 \\ -I_2 & 0 \end{pmatrix}$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Standard Symplectic Form, Groups $\mathrm{Sp}_4 \le \mathrm{GSp}_4$, and $10$-Dimensional Lie Algebra $\mathfrak{sp}_4$**: defines `gsp4BigImgStdJ`, `gsp4BigImgSp4Subgroup` (coinciding with `TauCeti.GLSymplecticFin 2`), `gsp4BigImgGsp4Subgroup` with constructive similitude character `gsp4BigImgSimilitudeHom` and odd-similitude conjugation `gsp4BigImgOddConjMat`, and the symplectic Lie algebra `gsp4BigImgSp4Lie`, establishing `Module.finrank k (sp4Lie k) = 10`, trace-zero containment `sp4Lie k ≤ sl_4(k)`, Lie-bracket and $\mathrm{GSp}_4$-conjugation closure, and the trace-preserving symplectic Lie projection `gsp4BigImgSp4LieProj`.
2. **Trace Pairing Non-Degeneracy**: defines `gsp4BigImgTracePairing` (`(X, Y) ↦ tr(X Y)`), proves symmetry, $\mathrm{GSp}_4$-invariance, the exact non-degeneracy criterion `(gsp4BigImgTracePairing k).Nondegenerate ↔ (2 : k) ≠ 0`, and all characteristic guards (`2, 3, 4, 5, 6, 7 ≠ 0`) for primes $\ell \ge 11$.
3. **Regular Semisimple Symplectic Tori and Cartan Centralizer**: constructs diagonal symplectic tori `gsp4BigImgTorusMat a b = diag(a, b, a⁻¹, b⁻¹)`, proves existence of regular semisimple elements with $4$ pairwise distinct eigenvalues both from `5 ≤ |kˣ|` and explicitly via `(a, b) = (2, 3)` for every field of characteristic $\ell \ge 11$, and proves that the centralizer in $\mathfrak{sp}_4(k)$ equals the $2$-dimensional Cartan subalgebra `gsp4BigImgCartanSubalg`.

**Public declarations** (extracted from source; the module docstring lists none)

`gsp4BigImgStdJ`, `gsp4BigImg_stdJ_eq`, `gsp4BigImg_stdJ_eq_neg_JFin`, `gsp4BigImg_stdJ_transpose`, `gsp4BigImg_stdJ_mul_self`, `gsp4BigImg_stdJ_det`, `gsp4BigImgStdJGL`, `gsp4BigImg_stdJGL_val`, `gsp4BigImgSp4Subgroup`, `gsp4BigImg_mem_sp4Subgroup_iff`, `gsp4BigImg_sp4Subgroup_eq_GLSymplecticFin`, `gsp4BigImg_stdJGL_mem_sp4Subgroup`, `gsp4BigImgGsp4Subgroup`, `gsp4BigImg_mem_gsp4Subgroup_iff`, `gsp4BigImg_sp4Subgroup_le_gsp4`, `gsp4BigImgSimilitudeVal`, `gsp4BigImg_similitudeVal_eq`, `gsp4BigImgSimilitudeHom`, `gsp4BigImg_similitude_apply`, `gsp4BigImg_mem_ker_similitudeHom_iff`, `gsp4BigImgOddConjMat`, `gsp4BigImg_oddConjMat_mem_and_similitude`, `gsp4BigImgSp4Lie`, `gsp4BigImg_mem_sp4Lie_iff`, `gsp4BigImgSp4LieEquivFin10`, `gsp4BigImg_finrank_sp4Lie`, `gsp4BigImg_trace_eq_zero`, `gsp4BigImg_sp4Lie_le_traceZero`, `gsp4BigImg_lieBracket_mem`, `gsp4BigImg_conj_mem_sp4Lie`, `gsp4BigImgSp4LieProj`, `gsp4BigImg_sp4LieProj_self_and_trace`, `gsp4BigImg_sp4LieProj_surjective`, `gsp4BigImgTracePairing`, `gsp4BigImg_tracePairing_apply`, `gsp4BigImg_tracePairing_isSymm`, `gsp4BigImg_tracePairing_conj`, `gsp4BigImg_tracePairing_coord_formula`, `gsp4BigImg_tracePairing_nondegenerate_iff`, `gsp4BigImg_char_guards_of_ge_eleven` …

**Sources**: [Thorne, Guralnick, Herzig & Taylor 2012](https://doi.org/10.1017/s1474748012000023), *On the automorphy of l-adic Galois representations with small residual image*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Calegari & Geraghty 2017](https://doi.org/10.1007/s00222-017-0749-x), *Modularity lifting beyond the Taylor-Wiles method*; [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*


### Affine-Symplectic Action of $\mathrm{Sp}_{4}(\mathbb{F}_{2}) \cong S_{6}$ on Theta Characteristics

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelThetaChar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelThetaChar.lean) · 28 public theorems · 8 definitions · 772 lines

Builds on `SiegelThetaOps` to establish the symplectic symmetry group of genus-$2$ theta characteristics (Igusa, *Theta Functions*, Ch. V, §6; Bruinier–van der Geer–Harder–Zagier):

1. **Affine-Symplectic Action**: defines $M \cdot m = M m + \delta(M)$ with $\delta(M) = (\mathrm{diag}(A B^{\top}), \mathrm{diag}(C D^{\top}))$, proves $q(\delta(M)) = 0$ and parity preservation $q(M \cdot m) = q(m)$, constructs the `MulAction`, and shows invariance of triple bits, Göpel tetrads (even and mixed), and Rosenhain systems.
2. **Symplectic Transvections and $\mathrm{Sp}_{4}(\mathbb{F}_{2}) \simeq^{*} S_{6}$**: defines $T_{v}(x) = x + \langle x, v \rangle v$, proves $T_{o_{1} + o_{2}}$ induces the transposition $(o_{1}\;o_{2})$ on the $6$ odd characteristics, and proves `sp4ZMod2EquivPermFin6 : symplecticGroup (Fin 2) (ZMod 2) ≃* Equiv.Perm (Fin 6)` (order $720$).
3. **Transitivity**: proves $\mathrm{Sp}_{4}(\mathbb{F}_{2})$ acts transitively on the $6$ odd characteristics, $10$ even characteristics, $15$ even Göpel tetrads, $45$ mixed Göpel tetrads, and $15$ non-all-odd Rosenhain fundamental systems.

**Public declarations** (extracted from source; the module docstring lists none)

`sp4ZMod2Shift`, `sp4ZMod2Act`, `thetaParityBit_sp4ZMod2Shift`, `thetaParityBit_sp4ZMod2Act`, `sp4ZMod2Act_preserves_even`, `sp4ZMod2Act_preserves_odd`, `sp4ZMod2Act_one`, `sp4ZMod2Act_mul`, `sp4ZMod2Act_add_lin`, `sp4ZMod2Act_add_diff`, `thetaTripleBit_sp4ZMod2Act`, `sp4ZMod2Act_add3`, `sp4ZMod2Act_bijective`, `sp4ZMod2Act_preserves_gopelTetrad`, `sp4ZMod2Act_preserves_evenGopelTetrad`, `sp4ZMod2Act_preserves_mixedGopelTetrad`, `sp4ZMod2Act_preserves_rosenhain`, `sp4ZMod2ToPermOdd`, `sp4ZMod2ToPermEven`, `symplecticTransvectionMat`, `symplecticTransvectionMat_mem`, `symplecticTransvection`, `sp4ZMod2Act_symplecticTransvection`, `sp4ZMod2ToPermOdd_transvection_eq_swap`, `sp4ZMod2ToPermOdd_injective`, `sp4ZMod2ToPermOdd_surjective`, `sp4ZMod2EquivPermOdd`, `sp4ZMod2EquivPermFin6`, `card_sp4ZMod2`, `sp4ZMod2Act_oddCharFin6`, `sp4ZMod2Act_symm_permFin6`, `sp4ZMod2_transitive_odd`, `sp4ZMod2_transitive_even`, `sp4ZMod2_transitive_evenGopelTetrads`, `sp4ZMod2_transitive_nonOddRosenhain`, `sp4ZMod2_transitive_mixedGopelTetrads`

**Sources**: [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*


### Weil Representation and Siegel--Weil Theta Kernel for $(\mathrm{O}(V), \mathrm{Sp}_4)$

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelThetaLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelThetaLift.lean) · 73 public theorems · 35 definitions · 1,400 lines

Standalone textbook foundations of the genus-$2$ Weil representation and Siegel--Weil theta correspondence for the dual reductive pair $(\mathrm{O}(V), \mathrm{Sp}_4)$ over an even-dimensional quadratic space $(V, Q)$ of dimension $2m$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ThetaLiftHalfInt`, `ThetaLiftHalfInt.disc`, `ThetaLiftHalfInt.IsPosSemiDef`, `ThetaLiftHalfInt.IsPosDef`, `ThetaLiftHalfInt.toRealMat`, `ThetaLiftHalfInt.gl2Act`: half-integral binary forms $\Lambda_2$, Sylvester positivity, and $\mathrm{GL}_2$ action.
- `thetaLiftDoubledGram`, `thetaLiftMomentForm`, `thetaLiftRightAct`, `thetaLiftSymTrace`, `thetaLiftSiegelLevi`, `thetaLiftSiegelUnip`, `thetaLiftWeylElem`: quadratic moment map and Siegel parabolic generators in `Matrix.symplecticGroup (Fin 2) R`.
- `ThetaLiftSchwartz`, `thetaLiftSchwartzInner`, `thetaLiftWeilOrtho`, `thetaLiftWeilLevi`, `thetaLiftWeilUnip`, `thetaLiftWeilWeyl`: Schwartz--Bruhat space $\mathcal{S}(V^2)$ and Weil representation operators.
- `ThetaLiftEvenLattice`, `thetaLiftRepFinset`, `thetaLiftRepCount`, `ThetaLiftUpperHalf`, `thetaLiftExpKernel`, `thetaLiftWeightedCoeff`, `thetaLiftThetaKernel`, `thetaLiftGenusAvg`: even positive-definite lattices, representation counts, Siegel--Weil kernel, and genus average.

**Main results**

- `thetaLift_doubledGram_ortho`, `thetaLift_doubledGram_rightAct`, `thetaLift_posDef_disc_nonneg`, `thetaLift_posDef_disc_pos_iff`, `thetaLiftSiegelLevi_conj_unip`: moment-map equivariance and Siegel parabolic relations.
- `thetaLiftWeilOrtho_comm_levi`, `thetaLiftWeilOrtho_comm_unip`, `thetaLiftWeilOrtho_comm_weyl`, `thetaLiftWeilLevi_comp_unip`, `thetaLiftSchwartzInner_ortho`, `thetaLiftSchwartzInner_unip`, `thetaLiftSchwartzInner_levi`: dual reductive pair commutation, Siegel parabolic Weil laws, and unitarity on $\mathcal{S}(V^2)$.
- `thetaLiftRepCount_pos_iff`, `thetaLiftRepCount_zero`, `thetaLiftRepCount_gl2Act`, `thetaLift_norm_expKernel_lt_one`, `thetaLiftWeightedCoeff_pos_iff`, `thetaLiftGenusAvg_pos_iff`, `thetaLift_ground_diag2_rep_pos`, `thetaLift_ground_diag2_sharpness_neg`: representation invariance, exponential decay on $\mathbb{H}_2$, Siegel--Weil positivity, and rank-$4$ realization.

**Sources**: [Weil 1964](https://doi.org/10.1007/bf02391012), *Sur certains groupes d'opérateurs unitaires*; [Weil 1965](https://doi.org/10.1007/bf02391774), *Sur la formule de Siegel dans la théorie des groupes classiques*; [Kudla & Rallis 1994](https://doi.org/10.2307/2118540), *A Regularized Siegel-Weil Formula: The First Term Identity*


### Genus-Two Theta Characteristics, Weil Pairing, Göpel Tetrads, and Rosenhain Systems

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelThetaOps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelThetaOps.lean) · 88 public theorems · 43 definitions · 1,122 lines

Formalizes the foundational combinatorics and symplectic geometry of genus-$2$ half-integer theta characteristics (Igusa, *Theta Functions*, Ch. V, §6; Bruinier–van der Geer–Harder–Zagier):

1. **Theta Characteristics and Arf Parity**: defines `ThetaChar2 := (ZMod 2 × ZMod 2) × (ZMod 2 × ZMod 2)`, Arf parity $q(m) = m' \cdot m''$ and sign $e(m) = (-1)^{m' \cdot m''}$, proving exact counts of $10$ even and $6$ odd characteristics and the Arf sum $\sum_{m} e(m) = 4$.
2. **Weil Pairing and Polarization**: defines $\langle m, n \rangle = m' \cdot n'' + m'' \cdot n'$ and proves bilinearity, nondegeneracy, and $q(m + n) = q(m) + q(n) + \langle m, n \rangle$.
3. **Syzygetic/Azygetic Triples, Göpel Tetrads, and Rosenhain Systems**: proves $60$ syzygetic and $60$ azygetic even triples, $15$ Lagrangian Göpel subgroups, $60$ Göpel tetrads ($15$ all-even, $45$ mixed, $0$ all-odd), and $16$ Rosenhain fundamental systems (translates of the $6$ odd characteristics), together with the odd-triple and syntheme bijections.

**Public declarations** (extracted from source; the module docstring lists none)

`ThetaChar2`, `thetaCharToVec`, `vecToThetaChar`, `thetaCharToVec_inl_zero`, `thetaCharToVec_inl_one`, `thetaCharToVec_inr_zero`, `thetaCharToVec_inr_one`, `vecToThetaChar_eq`, `vecToThetaChar_thetaCharToVec`, `thetaCharToVec_vecToThetaChar`, `thetaCharEquivVec`, `thetaCharToVec_add`, `thetaCharToVec_zero`, `thetaCharToVec_smul`, `vecToThetaChar_add`, `vecToThetaChar_zero`, `thetaChar2_add_self`, `thetaChar2_add_cancel_left`, `thetaChar2_add_cancel_right`, `thetaChar2_add_cancel_pair`, `card_thetaChar2`, `thetaParityBit`, `thetaParityBit_eq`, `thetaParityBit_zero`, `thetaParityBit_smul`, `thetaParitySign`, `IsEvenThetaChar`, `IsOddThetaChar`, `isEvenThetaChar_iff`, `isOddThetaChar_iff`, `EvenThetaChar2`, `OddThetaChar2`, `evenThetaChars`, `oddThetaChars`, `mem_evenThetaChars`, `mem_oddThetaChars`, `isOddThetaChar_iff_not_even`, `thetaParitySign_sq`, `thetaParitySign_eq_one_iff`, `thetaParitySign_eq_neg_one_iff` …

**Sources**: [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*


### Universe-Polymorphic Field Transport for $S$-Ramified Galois Groups and `plusTateShafarevich`

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelTransportBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelTransportBase.lean) · 12 public theorems · 8 definitions · 1,355 lines

Establishes explicit universe-polymorphic transport of CM number-field arithmetic, maximal $S$-ramified Galois groups, locally trivial divisible Shafarevich--Tate $\mathbb{Z}_\ell$-modules, and conjugate-self-dual plus-Shafarevich modules across arbitrary $\mathbb{Q}$-algebra equivalences `e : E₁ ≃ₐ[ℚ] E₂` (`E₁ : Type u`, `E₂ : Type v`), proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Field-Isomorphism Invariance of CM and Abelian Arithmetic**:
- Transports `NumberField`, `IsCMField`, `IsAbelianGalois ℚ`, `Module.finrank ℚ`, `(NumberField.discr _).natAbs`, and prime-divisor sets `primesAboveSet` across `e : E₁ ≃ₐ[ℚ] E₂`, proving exact complex-conjugation equivariance `e (IsCMField.complexConj E₁ x) = IsCMField.complexConj E₂ (e x)`.
2. **Continuous Transport of Maximal $S$-Ramified Galois Groups**:
- Proves that the algebraic-closure isomorphism underlying `absoluteGaloisGroupMapEquiv` maps `unramifiedOutsideMaximalField E₁ S₁` onto `unramifiedOutsideMaximalField E₂ S₂` by transporting finite Galois subextensions and formal unramifiedness of localizations across commuting squares of ring isomorphisms.
- Descends `absoluteGaloisGroupMapEquiv` to the continuous group isomorphism `fieldTransportUnramifiedGaloisEquiv : G_{E₂, S₂} ≃ₜ* G_{E₁, S₁}` intertwining `unramifiedOutsideMk` and `unramifiedOutsideCyclotomicChar`.
3. **$\mathbb{Z}_\ell$-Linear Transport of `tateShafarevichPadicMod` and `plusTateShafarevich`**:
- Combines `HeightOneSpectrum.adicCompletionCongr` with conjugation invariance of explicit first continuous cohomology (`ContCohomology.explicitMap1_eq_of_conj`) to construct the explicit $\mathbb{Z}_\ell$-linear equivalence `fieldTransportTateShaModEquiv`.
- Proves that the induced global $H^1$ isomorphism intertwines `galInflationLinearMap` on the nose and intertwines `cmConjGalH1` via inner conjugation by a cyclotomically trivial element of `Field.absoluteGaloisGroup E₁`, yielding `fieldTransportPlusShaEquiv : plusTateShafarevich ℓ E₁ S₁ hS₁ e_wt ≃ₗ[ℤ_[ℓ]] plusTateShafarevich ℓ E₂ S₂ hS₂ e_wt` and exact invariance of `Finite`, `Module.length ℤ_[ℓ]`, `Module.length ℤ_[ℓ] < ⊤`, and `ENat.toNat (Module.length ℤ_[ℓ] ...)`.

**Main definitions**

- `fieldTransportUnramifiedGaloisEquiv`: continuous isomorphism `unramifiedOutsideGaloisGroup E₂ S₂ ≃ₜ* unramifiedOutsideGaloisGroup E₁ S₁` induced by `e : E₁ ≃ₐ[ℚ] E₂`.
- `fieldTransportTateShaModEquiv`: $\mathbb{Z}_\ell$-linear equivalence between `tateShafarevichPadicMod` carriers across `e : E₁ ≃ₐ[ℚ] E₂`.
- `fieldTransportGalDivisibleH1Equiv`: $\mathbb{Z}_\ell$-linear equivalence between `galDivisiblePadicH1` carriers across `e : E₁ ≃ₐ[ℚ] E₂`.
- `fieldTransportPlusShaEquiv`: $\mathbb{Z}_\ell$-linear equivalence between `plusTateShafarevich` submodules across `e : E₁ ≃ₐ[ℚ] E₂`.

**Main results**

- `fieldTransport_numberField`, `fieldTransport_isCMField`, `fieldTransport_complexConj_comm`, `fieldTransport_isAbelianGalois`, `fieldTransport_finrank_eq`, `fieldTransport_natAbs_discr_eq`, `fieldTransport_mem_primesAboveSet_iff`: transport of CM/abelian field structure, complex conjugation, degree, discriminant, and finite places above $n$.
- `fieldTransport_unramifiedOutsideGaloisEquiv_mk`, `fieldTransport_unramifiedOutsideCyclotomicChar_eq`: compatibility of the $S$-ramified Galois transport with `unramifiedOutsideMk` and `unramifiedOutsideCyclotomicChar`.
- `fieldTransport_galInflation_comm`, `fieldTransport_cmConjGalH1_comm`, `fieldTransport_plusTateShafarevich_invariants`: intertwining of inflation and complex-conjugation involutions on $H^1$, and exact invariance of finiteness and $\mathbb{Z}_\ell$-length of `plusTateShafarevich`.

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Washington 1997](https://doi.org/10.1007/978-1-4612-1934-7), *Introduction to Cyclotomic Fields*; [Soulé 1979](https://doi.org/10.1007/bf01406843), *K-théorie des anneaux d'entiers de corps de nombres et cohomologie étale*


### Fundamental-Discriminant Siegel Nonvanishing, Katsurada Series, and Mod-`ℓ` Half-Integral Twists

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelTwistNonvanishing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelTwistNonvanishing.lean) · 39 public theorems · 16 definitions · 1,049 lines

Formalizes the arithmetic foundations of Garrett--Böcherer / Katsurada / Ono--Skinner mod-`ℓ` fundamental-discriminant nonvanishing for genus-`2` Siegel modular forms, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Fundamental Positive-Definite Matrices and Katsurada Local Siegel Series**: defines `siegelMatContent`, `IsFundamentalPosDefMat` (via Mathlib's `Int.IsFundamentalDiscr`), the explicit canonical discriminant realization `canonicalFundMat`, the exact quadratic discriminant conductor valuation `quadConductorVal`, and the genus-`2` Katsurada--Kitaoka local correction polynomial `katsuradaLocalPoly`. Proves unconditionally that every fundamental matrix `T` is primitive (`siegelMatContent T = 1`), has `quadConductorVal p T.disc4 = 0` at every prime `p`, has trivial Katsurada correction polynomial `F_p(T, X) = 1`, and reduces the unramified local Siegel series at every prime `p ∤ T.disc4` to the exact quadratic-character Euler factor `1 - χ_{-D}(p) p X`.
2. **Half-Integral-Weight Kohnen Plus-Space, Quadratic Twists, and Mod-`ℓ` Nonvanishing**: defines the pure-data half-integral-weight Fourier expansion carrier `HalfIntWeightQExp`, Kohnen plus-space support `IsKohnenPlusSupported`, quadratic twist operators `twistQExp` and `quadTwistQExp`, Hecke `U_{p^2}` (`heckeUpSq`), coprime/square/fundamental sifting operators (`siftCoprime`, `siftSquare`, `siftFundamentalCoprime`), and mod-`𝔪` reduction. Proves the mod-`𝔪` Ono--Skinner fundamental-support unit theorem, square-sifting criterion, and quadratic twist unit preservation.
3. **Elementary Coprime Fundamental-Discriminant Existence and Prescribed Legendre Signs**: proves Euclid's theorem for infinitely many primes `q ≡ 3 [MOD 4]` above any bound `B`, constructs infinitely many (and an effectively bounded minimal) coprime fundamental discriminants and matrices `T ∈ Λ₂^{>0}` with `Nat.Coprime T.disc4 (2 * M₀ * ℓ)`, and constructs CRT residue classes realizing arbitrary prescribed local Legendre signs at finitely many odd primes.

**Main definitions**

- `siegelMatContent`, `IsFundamentalPosDefMat`, `canonicalFundMat`: content `gcd(n, |r|, m)`, fundamental positive-definite matrix predicate, and canonical matrix of discriminant `D`.
- `quadConductorVal`, `katsuradaLocalPoly`, `siegelLocalQuadFactor`: exact quadratic conductor valuation, genus-`2` Katsurada--Kitaoka local polynomial `F_p(T, X)`, and quadratic Euler factor.
- `HalfIntWeightQExp`, `IsKohnenPlusSupported`, `twistQExp`, `quadTwistQExp`, `heckeUpSq`, `siftCoprime`, `siftSquare`, `siftFundamentalCoprime`, `minimalCoprimeFundDiscr`.

**Main results**

- `isFundamentalPosDefMat_iff`, `isFundamentalPosDefMat_of_coprime_two_iff`, `IsFundamentalPosDefMat.isPrimitive`, `isFundamentalPosDefMat_canonicalFundMat`.
- `quadConductorVal_eq_zero_of_isFundamentalDiscr`, `katsuradaLocalPoly_eq_one_of_isFundamentalPosDefMat`, `siegelLocalSeries_unramified_factor_of_isFundamentalPosDefMat`.
- `exists_coprime_fundamental_unit_of_mod_ne_zero`, `exists_fundamental_unit_of_square_sifted_support`, `isUnit_quadTwistQExp_of_coprime_unit`.
- `exists_prime_mod_four_eq_three_gt`, `exists_coprime_fundamental_discr_gt`, `exists_infinitely_many_coprime_fundamental_mats`, `minimalCoprimeFundDiscr_spec`, `exists_crt_disc_with_prescribed_legendre_signs`.

**Sources**: [Katsurada 1999](https://doi.org/10.1353/ajm.1999.0013), *An explicit formula for Siegel series*; [Kohnen 1980](https://doi.org/10.1007/bf01420529), *Modular forms of half-integral weight on Gamma_0(4)*; [Ono & Skinner 1998](https://doi.org/10.2307/121015), *Fourier coefficients of half-integral weight modular forms modulo l*; [Waldspurger 1981](https://zbmath.org/0431.10015), *Sur les coefficients de Fourier des formes modulaires de poids demi-entier*


### Genus-2 Siegel Upper Half-Space, Symplectic Block Action, and Automorphy Cocycle

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelUpperHalf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelUpperHalf.lean) · 22 public theorems · 14 definitions · 647 lines

This module constructs the genus-$2$ Siegel upper half-space $\mathbb{H}_2$, block-matrix representations of $\mathrm{Sp}_4(R)$ and its Siegel ($\Gamma_0^{(2)}(N)$) and Borel--Iwahori ($\Gamma_B^{(2)}(N)$) congruence subgroups, invertibility of the automorphy factor $C Z + D \in \mathrm{GL}_2(\mathbb{C})$, the symplectic Möbius action $\gamma \cdot Z = (A Z + B)(C Z + D)^{-1}$ on $\mathbb{H}_2$, and the exact automorphy cocycle law $J(\gamma_1 \gamma_2, Z) = J(\gamma_1, \gamma_2 \cdot Z) J(\gamma_2, Z)$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `IsSiegelUpperHalf2`, `SiegelUpperHalfSpace2`, `siegelBasePoint`: symmetric complex $2 \times 2$ matrices with positive-definite imaginary part, and the base point $i I_2 \in \mathbb{H}_2$.
- `Sp4Block`, `IsSp4Block`, `Sp4Block.one`, `Sp4Block.negOne`, `Sp4Block.mul`, `Sp4Block.map`: pure-data $2 \times 2$ block matrices, symplectic defining relations, and block multiplication.
- `IsGamma0Siegel`, `IsGammaBorelSiegel`: Siegel congruence subgroup $\Gamma_0^{(2)}(N)$ and Borel--Iwahori congruence subgroup $\Gamma_B^{(2)}(N) \le \Gamma_0^{(2)}(N)$.
- `automorphyMat`, `automorphyFactorGL`, `siegelAct`: automorphy matrix $C Z + D$, its unit realization in $\mathrm{GL}_2(\mathbb{C})$, and the Möbius action on $\mathbb{H}_2$.

**Main results**

- `isSp4Block_one_and_negOne`, `isSp4Block_mul`, `negOne_mem_gammaBorelSiegel`, `gammaBorel_diag11_unit`: algebraic closure of $\mathrm{Sp}_4$ blocks and invertibility of the Borel diagonal entry $D_{1, 1} \bmod N$.
- `det_automorphyMat_ne_zero`: unconditional nonvanishing $\det(C Z + D) \ne 0$ for all $\gamma \in \mathrm{Sp}_4(\mathbb{R})$ and $Z \in \mathbb{H}_2$.
- `siegelAct_one`, `siegelAct_and_factor_neg_one`, `automorphyFactorGL_and_siegelAct_mul`: identity, central negation, associativity, and exact $\mathrm{Sp}_4$ automorphy cocycle law.

**Literature-linked results**

- *theorem, close match* — Automorphy invertibility, preservation of the Siegel upper half-space, Borel diagonal invertibility, and cocycle associativity. (6 declarations; Freitag 1983; Krieg 1990)

**Sources**: [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Shimura 1971](https://zbmath.org/?q=an%3A0221.10029), *Introduction to the Arithmetic Theory of Automorphic Functions*; [Krieg 1990](https://doi.org/10.1090/memo/0435), *Hecke algebras*


### Vector-Valued Regular-Weight $(2m + 2, 3)$ Genus-2 Siegel Modular Forms

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelVectorWeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelVectorWeight.lean) · 42 public theorems · 20 definitions · 1,209 lines

This module develops the algebraic representation theory of the automorphy factor $\rho_{2m + 2, 3} = \mathrm{Sym}^{2m - 1}(\mathbb{C}^2) \otimes \det^3$ ($m \ge 1$), the vector-valued Siegel slash action and central parity obstruction, the regular Hodge--Tate spectrum, the Tsushima--Wakatsuki polynomial dimension envelope, and finite free integral `q`-expansion lattices for genus-$2$ Siegel modular forms of regular weight $(2m + 2, 3)$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `symPowMat`: explicit binomial matrix of the $d$-th symmetric power $\mathrm{Sym}^d(g)$ on homogeneous degree-$d$ binary polynomials over any commutative ring `R`.
- `SymPowVec`, `symPowOddMat`, `symPowDetMat`, `symPowDetRepRing`, `symPowDetRep`, `symPowDetHom`: $(2m)$-dimensional carrier $\mathrm{Fin}(2m) \to \mathbb{C}$ and algebraic automorphy representation $\rho_{2m + 2, 3} = \mathrm{Sym}^{2m - 1} \otimes \det^3$ on $\mathrm{GL}_2$.
- `siegelVecSlash`, `IsVecSiegelTransform`: vector-valued Siegel slash action $(F \mid_{\rho_m} \gamma)(Z) = \rho_{2m + 2, 3}(C Z + D)^{-1} F(\gamma \cdot Z)$ and transformation law with character $\chi$.
- `siegelBorelLevelIndex`, `tsushimaWeylPoly`, `tsushimaDimBound`: exact Borel congruence index formula, Tsushima Weyl-volume polynomial, and Tsushima--Wakatsuki polynomial upper envelope.
- `VecWeightQExp`, `IsCuspidalVecQExp`, `halfIntSym2PosBox`, `vecQExpTrunc`: vector-valued formal genus-$2$ `q`-expansion module $R^{2m}\llbracket \Lambda_2^+ \rrbracket$, cuspidality, and finite-box truncation map.

**Main results**

- `symPowMat_mul`, `symPowDetRep_mul`, `symPowDetRep_neg_one`: full multiplicativity of $\mathrm{Sym}^{2m - 1} \otimes \det^3$ and exact central parity $\rho_{2m + 2, 3}(-I_2) = -\mathrm{id}$.
- `siegelVecSlash_one`, `siegelVecSlash_mul`, `siegelVecSlash_neg_one`: right group action (cocycle) law and central sign flip for the vector-valued Siegel slash operator.
- `central_parity_of_ne_zero`, `vecSiegel_eq_zero_of_even_character`, `vecSiegel_odd_nebentypus_parity`, `vecSiegel_eq_zero_of_det_nebentypus`: odd nebentypus parity necessity ($\psi(-1) = -1$) and sharp vanishing obstructions for even characters and determinant characters on $\Gamma_0^{(2)}(N)$.
- `regularWeight_hodgeTate_spectrum`, `tsushimaDimBound_le_poly`, `vecQExp_finiteDimensional_of_trunc_inj`, `vecQExp_lattice_finite_free_of_trunc_inj`: regular Hodge--Tate profile $(0, 1, 2m + 1, 2m + 2)$, Tsushima envelope $\le 4 (N (2m + 1))^6$, and finite free integral `q`-expansion lattices.
- Ground matrix realizations at $m = 1$ (weight $(4, 3)$, $\dim = 2$), $m = 2$ (weight $(6, 3)$, $\dim = 4$), and $m = 4$ (weight $(10, 3)$, $\dim = 8$), plus parity sharpness contrasts.

**Literature-linked results**

- *theorem, close match* — Multiplicativity and central parity obstruction, regular Hodge-Tate spectrum, Tsushima polynomial dimension envelope, finite free integral q-expansion lattices, and ground realizations. (10 declarations; Weissauer 2009; Taylor 1991)

**Sources**: [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Weissauer 2009](https://doi.org/10.1007/978-3-540-89306-6), *Endoscopy for GSp(4) and the Cohomology of Siegel Modular Threefolds*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*


### Diagonal Embedding $\mathbb{H}_1^2 \hookrightarrow \mathbb{H}_2$ and Witt Restriction

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SiegelWittOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SiegelWittOperator.lean) · 50 public theorems · 12 definitions · 1,374 lines

Classical theory of the diagonal Humbert surface $H_1 = \{z = 0\} \subset \mathbb{H}_2$ and the Witt restriction operator $W : M_k(\Gamma_2) \to \mathrm{Sym}^2(M_k(\Gamma_1))$: the diagonal embeddings $\mathbb{H}_1 \times \mathbb{H}_1 \hookrightarrow \mathbb{H}_2$ and $\mathrm{SL}_2 \times \mathrm{SL}_2 \hookrightarrow \mathrm{Sp}_4$ with automorphy-factor factorization, the bivariate elliptic modular ring `BiEllipticExp` and its symmetric subalgebra $\mathrm{Sym}^2$, the explicit Witt Fourier-coefficient convolution $c_{n_1, n_2}(W f) = \sum_{r^2 \le 4 n_1 n_2} a(n_1, r/2, n_2)$, compatibility of $W$ with the swap involution $\tau_1 \leftrightarrow \tau_2$, the Siegel $\Phi$-operator, and Fourier--Jacobi expansions, the higher $z$-Taylor moments along $H_1$ with the exact Leibniz rule and automatic order-$\ge 2$ vanishing for even weights, integral-domain cancellation on $M_\bullet(\Gamma_2)$, the $\chi_{10}$ divisibility characterization of $\ker(W)$, and the analytic Humbert-surface vanishing theorem, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `wittUpperHalfEmbed`, `wittAutomorphyMat`: diagonal embedding $\mathbb{H}_1 \times \mathbb{H}_1 \hookrightarrow \mathbb{H}_2$ and automorphy factor $C Z + D$.
- `BiEllipticExp`, `BiEllipticExp.swap`, `symBiEllipticSubmodule`, `ellipticTensor`: bivariate elliptic modular $q$-expansions, $\tau_1 \leftrightarrow \tau_2$ involution, symmetric subalgebra $\mathrm{Sym}^2$, and tensor product $f \otimes g$.
- `wittOperator`, `wittKernel`: Witt restriction operator $W$ and its kernel $\ker(W)$.
- `humbertTaylorCoeff`: $j$-th $z$-Taylor moment along the Humbert surface $H_1 = \{z = 0\}$.

**Main results**

- `wittUpperHalfEmbed_injective`, `wittUpperHalfEmbed_swap`, `satakeSL2PairEmbed_injective`, `det_wittAutomorphyMat_diag`: diagonal embedding geometry and automorphy factorization.
- `wittOperator_swap`, `wittOperator_mem_sym`, `wittOperator_mul`, `wittOperator_evalRightZero`, `wittOperator_evalLeftZero`, `wittOperator_eq_zero_of_odd`, `eval_wittUpperHalfEmbed`: algebraic and analytic structure of $W : M_k(\Gamma_2) \to \mathrm{Sym}^2(M_k(\Gamma_1))$.
- `wittKernel_le_cuspSubmodule`, `humbertTaylorCoeff_parity_vanish`, `humbertTaylorCoeff_mul`, `humbertTaylorCoeff_two_of_ker`, `SiegelModularExp.mul_eq_zero_iff`, `chi10_divisibility_properties`, `wittOperator_eq_zero_iff_eval_diag_eq_zero`: Humbert surface vanishing, Igusa quadratic leading-term factorization, and $\chi_{10}$ divisibility.

**Sources**: [Igusa 1962](https://doi.org/10.2307/2372812), *On Siegel Modular Forms of Genus Two*; [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*; [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; [Bruinier, van der Geer, Harder & Zagier 2008](https://doi.org/10.1007/978-3-540-74119-0), *The 1-2-3 of Modular Forms*; [Klingen 1990](https://doi.org/10.1017/cbo9780511619878), *Introductory Lectures on Siegel Modular Forms*; [Eichler & Zagier 1985](https://doi.org/10.1007/978-1-4684-9162-3), *The Theory of Jacobi Forms*


### Degree-4 Symplectic Spinor Hecke Polynomials, Satake Factorization, and Weil Purity

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SpinorHeckeQuartic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SpinorHeckeQuartic.lean) · 47 public theorems · 23 definitions · 1,495 lines

This module develops the algebraic and analytic theory of degree-4 symplectic spinor Hecke polynomials over arbitrary commutative rings, their universal realization as characteristic polynomials of `GSp_4` similitude matrices, their factorization over symplectic Satake quadruples, and punctual Weil purity / Ramanujan--Petersson temperedness.

**Main definitions**

- `siegelMotivicWeight`: the genus-2 motivic weight `w = 2 * m + 2` at half-weight parameter `m`.
- `spinorHeckePolySimilitude`, `spinorHeckePolyWeight`, `spinorHeckePoly`: the monic quartic spinor Hecke polynomial `X^4 - A(q) X^3 + B(q) X^2 - ν(q) A(q) X + ν(q)^2` in general similitude and motivic weight `w = 2 * m + 2` forms, together with the inverse spinor Euler factor `spinorInvLFactor`.
- `IsSymplecticSatakePair`, `IsUnitSymplecticSatake`, `satakeTrace`, `satakeExtTrace2`: genus-2 symplectic Satake quadruples `(β₀, β₁, β₂, β₃)` with `β₀ β₃ = β₁ β₂` and their elementary symmetric trace formulas.
- `symplecticJ4`, `IsSymplecticSimilitude4`, `pfaffian4`, `exteriorTrace2`: anti-diagonal `4 × 4` symplectic similitude form, Cayley Pfaffian polynomial, and second exterior trace.
- `IsQuarticWeilPure`: punctual Weil purity of weight `2 * m + 2` for the complex roots of a quartic spinor Hecke polynomial under an embedding `ι : K →+* ℂ`.
- `temperedSpinorMatrix5`, `saitoKurokawaPoly`: concrete tempered `GSp_4(ℤ)` realization at `q = 5, m = 0` and general Saito--Kurokawa CAP spinor polynomial family.
- `cycleMin5`, `cycleLen5`, `cycleWord5`, `taylorPermProd5`, `taylorPseudoChar5`: Taylor's degree-$4$ alternating $S_5$-sum identity operator on functions $G \to R$.

**Main results**

- **Palindromic self-duality**: `palindromic_reflect_spinorHeckePolySimilitude`, `palindromic_reflect_spinorHeckePoly`, and `palindromic_eval_units_spinorHeckePolySimilitude`.
- **Symplectic Satake factorization and Joukowsky resolvent**: `spinorHeckePolySimilitude_eq_prod_of_satake`, `spinorHeckePoly_eq_prod_of_unit_satake`, and `exists_symplectic_roots_spinorHeckePolySimilitude`.
- **Universal `GSp_4` characteristic polynomial**: `det_eq_pfaffian4_conj_symplecticJ4`, `charpoly_of_isSymplecticSimilitude4`, and `symplectic_inv_traces` over any commutative ring.
- **Punctual Weil purity and Ramanujan--Petersson temperedness**: `ramanujan_satake_of_isQuarticWeilPure`, `isQuarticWeilPure_iff_exists_unit_satake`, and `isIntegral_trace_of_isIntegral_spinor_roots`.
- **Tempered realization and Saito--Kurokawa CAP counterexamples**: `temperedSpinorMatrix5_properties`, `saitoKurokawaPoly_eq_mul`, `saitoKurokawa_not_weilPure`, and `exists_saitoKurokawa_ramanujan_counterexample`.
- **Taylor degree-$4$ $S_5 = 0$ identity**: `taylorPseudoChar5_matrixTrace_eq_zero`, proving universally over any commutative ring that the trace of any $4$-dimensional matrix representation satisfies Taylor's $S_5$ vanishing identity.

**Sources**: [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*; [Hida 2000](https://doi.org/10.1017/cbo9780511526046), *Modular Forms and Galois Cohomology*


### Symplectic Group $\mathrm{GSp}_4$, Square-Zero Smoothness, and Symplectic Adequacy

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SymplecticAdequateBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SymplecticAdequateBase.lean) · 39 public theorems · 16 definitions · 1,422 lines

This module builds the group-theoretic, Lie-algebraic, and big-image foundations for symplectic Ramakrishna and Khare--Wintenberger adequate lifting into $\mathrm{GSp}_4$, using the anti-diagonal alternating form $J_4$ (`SymplecticSpinorCharpoly.symplecticJ4`) under strictly standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `gsp4Subgroup`, `gsp4SimilitudeHom`, `sp4Subgroup`: the general symplectic group $\mathrm{GSp}_4(R) \le \mathrm{GL}_4(R)$, its constructive similitude character $\nu \colon \mathrm{GSp}_4(R) \to R^\times$, and its kernel $\mathrm{Sp}_4(R)$.
- `similitudeScaling`, `gsp4Map`, `sp4Map`, `gsp4RepToPseudoRep4`: diagonal similitude scaling $\mathrm{diag}(\nu, \nu, 1, 1)$, base-change homomorphisms along ring homomorphisms, and the canonical bridge to `EichlerShimuraQuartic.SymplecticPseudoRep4`.
- `sp4SubgroupEquivGLSymplecticFin`: explicit conjugation isomorphism $\mathrm{Sp}_4(R) \simeq^* \mathrm{TauCeti.GLSymplecticFin}\ 2\ R$.
- `gsp4AdjointAct`, `sp4LieProj`, `gsp4AdjFixed`: the adjoint action of $\mathrm{GSp}_4(R)$ on $\mathfrak{sp}_4(R)$, the trace-preserving symplectic Lie projection $A \mapsto \frac{1}{2}(A + J_4 A^T J_4)$, and invariants $H^0(\Gamma, \mathfrak{sp}_4)$.
- `IsSymplecticAdequate`, `sp4TorusGL`: Thorne adequacy (`IsThorneAdequate ℓ Γ`) inside $\mathrm{GSp}_4(\mathbb{F}_\ell)$ for $\ell > 10$ and split diagonal symplectic tori.

**Main results**

- `sp4Map_quotient_mk_surjective_of_sq_eq_bot`, `exists_gsp4_lift_with_similitude_of_sq_eq_bot`: formal smoothness of $\mathrm{Sp}_4$ and fixed-similitude square-zero lifting for $\mathrm{GSp}_4$ over arbitrary commutative rings.
- `commutator_sp4Subgroup_and_simple_psp4`: perfection of $\mathrm{Sp}_4(K)$ and simplicity of $\mathrm{PSp}_4(K)$ over any field $K$ with $2 \ne 0$.
- `coprimeSpan_sp4Subgroup_eq_top`, `isSymplecticAdequate_sp4Subgroup`, `isSymplecticAdequate_gsp4Subgroup`: unconditional adequacy of $\mathrm{Sp}_4(\mathbb{F}_\ell)$ and $\mathrm{GSp}_4(\mathbb{F}_\ell)$ for every prime $\ell \ge 11$.
- `symplecticAdequate_irred_cent_and_adjFixed`, `sp4LieProj_coprimeElems_span_top`, `isSymplecticAdequate_mono`, `isSymplecticAdequate_conj`, `isSymplecticAdequate_of_disjoint_galois`, `isSymplecticAdequate_solvable_tower`, `isSymplecticAdequate_of_lift_reduction`: big-image preservation and adjoint invariant vanishing.

**Sources**: [Weissauer 2009](https://doi.org/10.1007/978-3-540-89306-6), *Endoscopy for GSp(4) and the Cohomology of Siegel Modular Threefolds*; [Roberts & Schmidt 2007](https://doi.org/10.1007/978-3-540-73324-9), *Local Newforms for GSp(4)*; [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Chenevier 2014](https://doi.org/10.1017/cbo9781107446335.008), *The p-adic analytic space of pseudocharacters of a profinite group and pseudorepresentations over arbitrary rings*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Cornell, Silverman & Stevens 1997](https://doi.org/10.1007/978-1-4612-1974-3), *Modular Forms and Fermat’s Last Theorem*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Taylor & Wiles 1995](https://doi.org/10.2307/2118560), *Ring-Theoretic Properties of Certain Hecke Algebras*; [Wiles 1995](https://doi.org/10.2307/2118559), *Modular Elliptic Curves and Fermat's Last Theorem*


### Symplectic Adjoint Lie Algebra, Conjugation Split, and Regular Crystalline Hodge Filtration

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SymplecticDefBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SymplecticDefBase.lean) · 45 public theorems · 21 definitions · 1,212 lines

Foundational Lie-algebraic, Hodge-theoretic, and adjoint-module layer for fixed-similitude $\mathrm{GSp}_4$-Galois deformation rings over complete discrete valuation rings, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Symplectic Lie Algebra, CHT Polarized Identification, and Complex Conjugation Split**: proves `symplecticJ4_transpose`, `symplecticJ4_mul_self`, and the exact identification `sp4LieSubmodule_eq_chtAdjointFixed` bridging `SiegelBorelContraction.sp4LieSubmodule` with `DisconnectedPolarizedGroup.ConjugateDualPairing.chtAdjointFixed (symplecticJ4GL R)`; defines the unfixed-similitude Lie algebra `gsp4LieSubmodule` ($\dim = 11$, $\dim^+ = 5$); and proves `sp4Adjoint_complexConj_plus_minus_finranks` ($\dim \mathfrak{sp}_4 = 10$, $\dim \mathfrak{sp}_4^+ = 4$, $\dim \mathfrak{sp}_4^- = 6$, and complementarity) for both canonical odd symplectic conjugations `sympConjMat` and `klingenConjMat`.
2. **Regular Fontaine--Laffaille / Crystalline Filtration and Local Smoothness**: defines `siegelRegularWeight m = (2m + 2, 3)` with spinor Hodge--Tate weights `(0, 1, 2m + 1, 2m + 2)`, constructs `sp4HodgeFil`, `gsp4HodgeFil`, `sp4SiegelParabolic`, and `sp4Cartan`, proves `sp4HodgeFil_regular_finranks` ($\dim \mathrm{Fil}^0 = 6$, $\dim \mathrm{Fil}^1 = 4$, $\dim(\mathfrak{sp}_4/\mathrm{Fil}^0) = 4 = \dim(\mathfrak{sp}_4/\mathfrak{p}_{\mathrm{Siegel}}) + 1 = \dim \mathfrak{sp}_4^+$, and $\dim(\mathfrak{sp}_4/\mathrm{Fil}^1) = 6 = \dim(\mathfrak{sp}_4/\mathfrak{p}_{\mathrm{Siegel}}) + 1 + \dim \mathfrak{t}$), establishes Taylor--Wiles $\ell_0 = 0$ balance `sp4_taylorWiles_balance_of_regularWt`, and proves `localSymplecticSmooth_of_unobstructed` for smooth local crystalline, Steinberg, and unramified rings.
3. **Symplectic Adjoint Continuous $G$-Module and Framing Gap**: constructs the $10$-dimensional $G$-module `Sp4AdjointModule`, its $G$-equivariant inclusion `sp4AdjointIncl` and retraction `sp4AdjointProj` (for `2 ≠ 0`), discrete continuity `isDiscreteContGModule_sp4AdjointModule`, and the exact framing dimension identity `symplecticFramedTangentDim_add_invariants`.

**Public declarations** (extracted from source; the module docstring lists none)

`symplecticJ4_entries`, `symplecticJ4_mul_apply`, `mul_symplecticJ4_apply`, `symplecticJ4_transpose`, `symplecticJ4_mul_self`, `symplecticJ4GL`, `symplecticJ4GL_val`, `symplecticJ4GL_inv_val`, `sp4LieSubmodule_eq_chtAdjointFixed`, `map_symplecticJ4`, `isSymplecticSimilitude4_one`, `isSymplecticSimilitude4_mul`, `isSymplecticSimilitude4_inv`, `isSymplecticSimilitude4_map`, `gsp4LieSubmodule`, `scalar_mem_gsp4LieSubmodule`, `sp4LieSubmodule_le_gsp4LieSubmodule`, `sympConjMat`, `klingenConjMat`, `sympConjMat_mul_self`, `klingenConjMat_mul_self`, `isSymplecticSimilitude4_sympConjMat`, `isSymplecticSimilitude4_klingenConjMat`, `sp4ComplexConjPlus`, `sp4ComplexConjMinus`, `gsp4ComplexConjPlus`, `mem_sp4ComplexConjPlus_iff`, `mem_sp4ComplexConjMinus_iff`, `sp4CoordEquiv`, `sp4CoordEquiv_apply_val`, `finrank_sp4Submodule_of_coordMask`, `sp4Adjoint_complexConj_plus_minus_finranks`, `gsp4SplitEquiv`, `finrank_gsp4LieSubmodule_and_plus`, `siegelRegularWeight`, `isRegularWt_siegelRegularWeight_iff`, `spinHodge_entries`, `spinHodge_siegelRegularWeight`, `sp4HodgeFil`, `gsp4HodgeFil` …

**Sources**: [Fulton & Harris 2004](https://doi.org/10.1007/978-1-4612-0979-9), *Representation Theory: A First Course*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Fontaine 1982](https://doi.org/10.2307/2007012), *Sur certains types de représentations p-adiques du groupe de Galois d'un corps local; construction d'un anneau de Barsotti-Tate*; [Taylor 1991](https://doi.org/10.1215/s0012-7094-91-06312-x), *Galois representations associated to Siegel modular forms of low weight*; [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*


### Framed Fixed-Similitude $\mathrm{GSp}_4$-Deformation Rings and Complete Obstruction Theory

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.SymplecticLocalDef` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/SymplecticLocalDef.lean) · 19 public theorems · 12 definitions · 1,158 lines

Constructs the fixed-similitude framed $\mathrm{GSp}_4$-Galois deformation functor $D^{\square, \mathrm{GSp}_4, \nu}_{\bar{\rho}}$ and universal complete Noetherian local deformation ring $R^{\square, \mathrm{GSp}_4, \nu}(\bar{\rho})$ via Schlessinger's criterion, proves Cayley--Hensel small-extension lifting and complete $H^2_{\mathrm{cont}}(G, \mathfrak{sp}_4)$ obstruction theory, and deduces cohomological power-series presentations, DVR Krull dimension bounds, and unobstructed formal smoothness under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Cyclotomic Similitude and Framed Functor**: defines `symplecticCyclotomicSimilitude` ($\nu_m = \chi_{\mathrm{cyc}}^{2m+2}$), `IsAdicContinuousSimilitude`, `SymplecticFramedLift`, `symplecticFramedDeformationFunctor`, Schlessinger `(H0)` and pullback preservation, the exact tangent equivalence `symplecticFramedTangentEquiv` into $Z^1_{\mathrm{cont}}(G, \mathfrak{sp}_4(\bar{\rho}))$, `(H3)` under Mazur's $\Phi_p$, the universal ring `symplecticFramedDeformationRing`, `symplecticFramedDeformationIso`, and the closed-immersion morphism `mazurToSymplecticFramedCNLHom`.
2. **Cayley--Hensel Lifting, Obstruction Presentations, and Krull Bounds**: proves `exists_symplecticLift_of_annihilated`, constructs `symplecticFramedObstructionTheory` and proves completeness `isComplete_symplecticFramedObstructionTheory`, and deduces `exists_presentation_symplecticFramedDeformationRing`, `symplecticKlingen_krullDim_lower_bound`, and `symplecticFramed_unobstructed_smooth`.

**Public declarations** (extracted from source; the module docstring lists none)

`symplecticCyclotomicSimilitude`, `symplecticCyclotomicSimilitude_apply`, `residualSimilitude`, `residualSimilitude_apply`, `IsAdicContinuousSimilitude`, `isAdicContinuousSimilitude_of_discrete`, `isAdicContinuousSimilitude_cyclotomic`, `SymplecticFramedLift`, `SymplecticFramedLift.map`, `SymplecticFramedLift.map_toContFramedLift`, `SymplecticFramedLift.map_id`, `SymplecticFramedLift.map_comp`, `symplecticFramedDeformationFunctor`, `symplecticFramedDeformationFunctor_obj`, `symplecticFramedDeformationFunctor_map_apply`, `symplecticToGL4FramedNatTrans`, `hasSchlessingerH0_symplecticFramed`, `isSymplecticSimilitude4_of_pullback`, `preservesSchlessingerPullbacks_symplecticFramed`, `symplecticFramedTangentEquiv`, `hasSchlessingerH3_symplecticFramed`, `symplecticFramedDeformationRing`, `symplecticFramedDeformationIso`, `finrank_reducedCotangent_symplecticFramedDeformationRing`, `mazurToSymplecticFramedCNLHom`, `exists_symplecticLift_of_annihilated`, `symplecticFramedObstructionTheory`, `isComplete_symplecticFramedObstructionTheory`, `exists_presentation_symplecticFramedDeformationRing`, `symplecticKlingen_krullDim_lower_bound`, `symplecticFramed_unobstructed_smooth`

**Sources**: [Mazur 1989](https://doi.org/10.1007/978-1-4613-9649-9_7), *Deforming Galois Representations*; [Clozel, Harris & Taylor 2008](https://doi.org/10.1007/s10240-008-0016-1), *Automorphy for some l -adic lifts of automorphic mod l Galois representations*; [Kisin 2009](https://doi.org/10.1090/s0894-0347-09-00628-6), *Moduli of finite flat group schemes, and modularity*; [Taylor & Wiles 1995](https://doi.org/10.2307/2118560), *Ring-Theoretic Properties of Certain Hecke Algebras*


### Unramified Locally-Trivial Selmer Structures and DVR Fitting-Length Helpers

`PaperLib.NumberTheory.Automorphic.SiegelThreefold.UnramifiedSelmerBase` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Automorphic/SiegelThreefold/UnramifiedSelmerBase.lean) · 11 public theorems · 5 definitions · 676 lines

Develops canonical Galois-stable $S$-unramified locally-trivial `SelmerStructure`s on `galDivisibleTateH1`, the involution-odd `Gal(E/ℚ)`-action `galConjPlusSelmerHom` on `plusSelmerSubmodule`, the tempered genus-$2$ spinor trace predicate `IsTemperedSpinorTrace`, and elementary DVR Fitting-ideal / finite-length cardinality identities (`dvr_fittingIdeal_zero_eq_maximalIdeal_pow`, `local_natCard_eq_residue_pow_length`, `padicInt_natCard_quot_maximalIdeal`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`placeInertiaSubgroup`, `unramifiedLocallyTrivialSelmer`, `unramifiedLocallyTrivialSelmer_groupHom`, `unramifiedLocallyTrivialSelmer_localCondition_of_mem`, `unramifiedLocallyTrivialSelmer_localCondition_of_notMem`, `unramifiedLocallyTrivialSelmer_smul_mem`, `unramifiedLocallyTrivialSelmer_gal_mem`, `unramifiedLocallyTrivialSelmer_smul_and_gal_invariant`, `IsTemperedSpinorTrace`, `arthurWeissauerParamBase`, `galConjPlusSelmerHom`, `galConjPlusSelmerHom_complexConj`, `finite_of_length_lt_top`, `dvr_fittingIdeal_zero_eq_maximalIdeal_pow`, `local_natCard_eq_residue_pow_length`, `padicInt_natCard_quot_maximalIdeal`

**Literature-linked results**

- *theorem, exact match* — Canonical S-unramified locally-trivial Selmer structures, plus-Selmer Galois action, tempered spinor trace predicate, and DVR Fitting-length cardinality identities (standard Lean axioms only). (16 declarations; source)

**Sources**: source


