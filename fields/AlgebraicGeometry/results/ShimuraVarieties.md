# Shimura Varieties

Area `PaperLib.AlgebraicGeometry.ShimuraVarieties` of DeepMind's PaperLib: 9 modules, 645 public theorems, 194 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdelicQuotient` | 68 | Adelic Shimura Quotients, Hecke Correspondences, and Borel Neatness |
| `CongruenceSubgroupBailyBorel/CongruenceSubgroupGenus` | 74 | Congruence Subgroup Indices, Cusp Widths, Elliptic Points, and Riemann–Hurwitz Genus |
| `DeligneAxioms` | 95 | Hodge Cocharacters and Deligne's Symplectic-Hermitian Axioms |
| `DeligneTorusMumfordTate/DeligneTorusHodgeCocharacterReflexAlgebra` | 69 | Deligne Torus Cocharacters, Cartan Involution Positivity, and Reflex Field Algebra |
| `DiagonalPullbackTorus` | 111 | Formal-Torus Pullback and Invariant Derivations Along Unitary Doubling Embeddings |
| `MonodromyLie` | 45 | Open-Subgroup Conjugation Normalizers, Character Weight Spaces, and Graded Lie Algebras |
| `ProfiniteTorsor` | 41 | Profinite Orbit Exhaustion, Coprime Pro-p Goursat, and Etale Smooth-Component Bijections |
| `ReflexField` | 77 | CM Types, Shimura–Taniyama Reflex Fields, and Reflex Torus Norms |
| `SiegelModular` | 65 | The Siegel Modular Action, Automorphy Factors, and Period Equivariance |

### Adelic Shimura Quotients, Hecke Correspondences, and Borel Neatness

`PaperLib.AlgebraicGeometry.ShimuraVarieties.AdelicQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/AdelicQuotient.lean) · 68 public theorems · 21 definitions · 1,030 lines

This module formalizes adelic Shimura double quotients, unconditional double-coset component and fiber decompositions, level-tower projections, Hecke correspondence spans, and Borel neatness on arithmetic subgroups of `GL(I, ℤ)`:

1. **Hecke levels and coset fiber degrees** (`Subgroup`): `K.heckeInterLevel g`, `K.adelicHeckeDegree g`, and exact fiber cardinality on `Gf ⧸ K.heckeInterLevel g → Gf ⧸ K`.
2. **Adelic Shimura quotients, fibers, and Hecke spans** (`TauCeti`): `adelicShimuraSetoid`, `AdelicShimuraQuotient`, `adelicCongruenceSubgroup` (with restricted-product specialization), `adelicRightTrans`, `adelicTowerProj`, `adelicComponentMap`, `adelicComponentFiberEquiv`, `adelicShimuraQuotientEquivSigma`, and `adelicHeckeShiftEquiv`.
3. **Borel neatness and Jordan separation** (`Matrix.GeneralLinearGroup`): `eigenvalueUnits`, `IsBorelNeatElem`, `IsBorelNeat`, torsion-freeness and free actions, neatness of `principalCongruenceSubgroupZMod I N` (`3 ≤ N`), sharpness at `N = 2`, and `jordanNegUnipotent`.

**Main declarations**

- `Subgroup.heckeInterLevel`, `Subgroup.adelicHeckeDegree`, `Subgroup.card_fiber_quotientMapOfLE_heckeInterLevel`.
- `TauCeti.adelicShimuraSetoid`, `TauCeti.AdelicShimuraQuotient`, `TauCeti.adelicShimuraMk`, `TauCeti.adelicCongruenceSubgroup`, `TauCeti.adelicCongruenceSubgroup_rationalDiagonal_integralSubgroup_one`, `TauCeti.adelicRightTrans`, `TauCeti.adelicTowerProj`, `TauCeti.adelicComponentMap`, `TauCeti.adelicComponentEquivOfUnique`, `TauCeti.adelicComponentFiberEquiv`, `TauCeti.adelicShimuraQuotientEquivSigma`, `TauCeti.adelicShimuraQuotientEquivSigmaOut`, `TauCeti.card_fiber_adelicTowerProj_le`, `TauCeti.adelicHeckeShiftEquiv`, `TauCeti.adelicTowerProj_comp_adelicHeckeShiftEquiv`.
- `Matrix.GeneralLinearGroup.eigenvalueUnits`, `Matrix.GeneralLinearGroup.IsBorelNeatElem`, `Matrix.GeneralLinearGroup.IsBorelNeat`, `Matrix.GeneralLinearGroup.IsBorelNeat.isMulTorsionFree`, `Matrix.GeneralLinearGroup.IsBorelNeat.stabilizer_eq_bot_of_finite_stabilizer`, `Matrix.GeneralLinearGroup.isBorelNeat_principalCongruenceSubgroupZMod`, `Matrix.GeneralLinearGroup.not_isBorelNeat_principalCongruenceSubgroupZMod_fin_two_two`, `Matrix.GeneralLinearGroup.jordanNegUnipotent`, `Matrix.GeneralLinearGroup.isMulTorsionFree_zpowers_jordanNegUnipotent`, `Matrix.GeneralLinearGroup.infinite_zpowers_jordanNegUnipotent`, `Matrix.GeneralLinearGroup.not_isBorelNeat_zpowers_jordanNegUnipotent`.

**Sources**: [Deligne, Milne, Ogus & Shih 1982](https://doi.org/10.1007/978-3-540-38955-2), *Hodge Cycles, Motives, and Shimura Varieties*; [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; Shimura 1971, *Introduction to the arithmetic theory of automorphic functions*; [Deligne 1971](https://doi.org/10.1007/bfb0058700), *Travaux de Shimura*; [Deligne 1979](https://doi.org/10.1090/pspum/033.2/546620), *Variétés de Shimura: interprétation modulaire, et techniques de construction de modèles canoniques*; [Baily & Borel 1966](https://doi.org/10.2307/1970457), *Compactification of Arithmetic Quotients of Bounded Symmetric Domains*


### Congruence Subgroup Indices, Cusp Widths, Elliptic Points, and Riemann–Hurwitz Genus

`PaperLib.AlgebraicGeometry.ShimuraVarieties.CongruenceSubgroupBailyBorel.CongruenceSubgroupGenus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/CongruenceSubgroupBailyBorel/CongruenceSubgroupGenus.lean) · 74 public theorems · 10 definitions · 1,372 lines

This module develops the arithmetic and geometric invariants of the classical congruence subgroups $\Gamma(N) \le \Gamma_1(N) \le \Gamma_0(N) \le \mathrm{SL}_2(\mathbb{Z})$ and the compactified modular curve $X_0(N)$, proved under standard Lean axioms.

**Main declarations**

- `AlgebraicGeometry.MilnorMumfordCongruence.congruenceSubgroup_chain`, `AlgebraicGeometry.MilnorMumfordCongruence.sl2ZModHom`, `AlgebraicGeometry.MilnorMumfordCongruence.ker_sl2ZModHom`, `AlgebraicGeometry.MilnorMumfordCongruence.sl2ZModHom_surjective`, `AlgebraicGeometry.MilnorMumfordCongruence.upperTransvection`, `AlgebraicGeometry.MilnorMumfordCongruence.lowerTransvection`, `AlgebraicGeometry.MilnorMumfordCongruence.sl2Z_transvection_closure_eq_top`, `AlgebraicGeometry.MilnorMumfordCongruence.sl2ZMod_transvection_closure_eq_top`: the congruence subgroup chain, the mod-$N$ reduction homomorphism $\mathrm{SL}_2(\mathbb{Z}) \to \mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$ with kernel $\Gamma(N)$, Whitehead–Bruhat elementary transvection factorizations, and surjectivity onto $\mathrm{SL}_2(\mathbb{Z}/N\mathbb{Z})$.
- `AlgebraicGeometry.MilnorMumfordCongruence.congruenceGamma0_index_dedekindPsi`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma_index_rat`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma1_index_rat`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma1_relIndex_gamma0`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma_relIndex_gamma1`: exact index formulas in $\mathbb{N}$ and $\mathbb{Q}$ for $\Gamma_0(N)$, $\Gamma_1(N)$, and $\Gamma(N)$, together with the relative indices $[\Gamma_0(N):\Gamma_1(N)] = \varphi(N)$ and $[\Gamma_1(N):\Gamma(N)] = N$.
- `AlgebraicGeometry.MilnorMumfordCongruence.gamma0CuspCount`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma0CuspWidth`, `AlgebraicGeometry.MilnorMumfordCongruence.cuspCount_gamma0_eq_sum_totient`, `AlgebraicGeometry.MilnorMumfordCongruence.sum_gamma0CuspWidth_eq_dedekindPsi`, `AlgebraicGeometry.MilnorMumfordCongruence.cuspCount_gamma0_prime`: cusp widths $N / \gcd(d^2, N)$ for $\Gamma_0(N)$, the cusp count formula $\nu_\infty(\Gamma_0(N)) = \sum_{d \mid N} \varphi(\gcd(d, N/d))$, and the sum-of-cusp-widths identity $\sum_{d \mid N} \varphi(\gcd(d, N/d)) \cdot (N / \gcd(d^2, N)) = \psi(N)$.
- `AlgebraicGeometry.MilnorMumfordCongruence.gamma0OrderTwoCount`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma0OrderThreeCount`, `AlgebraicGeometry.MilnorMumfordCongruence.orderTwoEllipticCount_gamma0_prod_formula`, `AlgebraicGeometry.MilnorMumfordCongruence.orderThreeEllipticCount_gamma0_prod_formula`: coprime multiplicativity, prime-power Legendre-symbol formulas, and full Euler-product formulas for the elliptic point counts $\nu_2(\Gamma_0(N))$ and $\nu_3(\Gamma_0(N))$.
- `AlgebraicGeometry.MilnorMumfordCongruence.gamma0Genus`, `AlgebraicGeometry.MilnorMumfordCongruence.modularCurveX0_ellipticPoints_cuspCount_genus`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma0Genus_smallPrimes`, `AlgebraicGeometry.MilnorMumfordCongruence.gamma0Genus_composite_witnesses`: the rational Riemann–Hurwitz genus formula for $X_0(N)$ and explicit prime and composite evaluations.

**Sources**: [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; Shimura 1971, *Introduction to the arithmetic theory of automorphic functions*


### Hodge Cocharacters and Deligne's Symplectic-Hermitian Axioms

`PaperLib.AlgebraicGeometry.ShimuraVarieties.DeligneAxioms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/DeligneAxioms.lean) · 95 public theorems · 20 definitions · 1,116 lines

This module formalizes the complex cocharacter factorization of Deligne's torus representation and Deligne's symplectic-Hermitian axioms (SV1)--(SV2) on the endomorphism Lie algebra of a polarized pure Hodge structure, without extraneous finite-dimensionality assumptions:

1. **Hodge, conjugate, and weight cocharacters**: `Hodge.HodgeStructureOn.hodgeCochar` ($\mu_H$) acts on `hs.piece p` by $z^p$, `Hodge.HodgeStructureOn.conjHodgeCochar` ($\overline{\mu}_H$) acts by $z^{n-p}$, and `Hodge.HodgeStructureOn.weightCochar` ($w_H$) acts globally by $z^{-n}$, paired with `Hodge.cocharWeightSpace` and `Hodge.cocharFiltration`.
2. **Bidegree factorization, independence, and filtration recovery**: `Hodge.HodgeStructureOn.hodgeCochar` and `Hodge.HodgeStructureOn.conjHodgeCochar` commute, intertwine $\omega$ with conjugation on $\mathbb{C}^\times$, factor `hs.deligneTorusRep` and `(Hodge.HodgeStructureOn.weightCochar hs)⁻¹`, satisfy `Hodge.iSupIndep_cocharWeightSpace`, recover `hs.piece` and `hs.F` (making `Hodge.HodgeStructureOn.hodgeCochar` injective), and intertwine `IsTypedMorphism r hs₁ hs₂ f` up to $z^r$.
3. **Weil adjoint, Cartan conjugation, and Deligne Lie subalgebras**: `Hodge.HodgeStructureOn.weilAdjoint` acts by $(-1)^r$ on `(hs.internalHom hs).piece r`; `Hodge.Polarization.cartanConj` ($\theta_P$) is an antilinear Lie involution preserving `P.infinitesimalIsometries` so $-\theta_P(X)$ is the positive `P.hodgeForm` adjoint, splitting $\mathfrak{g}_{\mathbb{C}} = \mathfrak{g}_u \oplus i \mathfrak{g}_u$ via `Hodge.Polarization.compactRealForm` and forcing $\mathfrak{m} = \mathfrak{m}^{-1, 1} \oplus \mathfrak{m}^{0, 0} \oplus \mathfrak{m}^{1, -1}$ on every `Hodge.Polarization.IsDeligneLieSubalgebra P m`.
4. **Automaticity at Hodge level `≤ 1` and level-`3` sharpness**: `hs.hodgeLevel ≤ 1` implies `Hodge.Polarization.IsDeligneLieSubalgebra P P.infinitesimalIsometries` (realized nontrivially on `StandardWeightOne (Fin 1)`), whereas a weight-`1`, Hodge-level-`3` polarization on $(\mathbb{Z}^2, J_1)$ with $H^{2,-1} = \mathbb{C}(1, i)$ and $H^{-1,2} = \mathbb{C}(1, -i)$ has nontrivial Lie-closed sub-Hodge `infinitesimalIsometries` failing horizontality.

**Main declarations**

- `Hodge.HodgeStructureOn.hodgeCocharEnd`, `Hodge.HodgeStructureOn.hodgeCochar`, `Hodge.HodgeStructureOn.conjHodgeCocharEnd`, `Hodge.HodgeStructureOn.conjHodgeCochar`, `Hodge.HodgeStructureOn.weightCochar`, `Hodge.cocharWeightSpace`, `Hodge.cocharFiltration`, `Hodge.iSupIndep_cocharWeightSpace`, `Hodge.HodgeStructureOn.hodgeCochar_injective`.
- `Hodge.HodgeStructureOn.weilAdjoint`, `Hodge.Polarization.cartanConj`, `Hodge.Polarization.subspaceCompactRealForm`, `Hodge.Polarization.compactRealForm`, `Hodge.Polarization.IsDeligneLieSubalgebra`.
- `Hodge.Polarization.hodgeForm_apply_add_cartanConj`, `Hodge.Polarization.neg_cartanConj_comp_self_eq_zero_iff`, `Hodge.Polarization.isCompl_compactRealForm_submoduleOf`, `Hodge.Polarization.IsDeligneLieSubalgebra.eq_sup_inf_piece`, `Hodge.Polarization.isDeligneLieSubalgebra_infinitesimalIsometries_of_hodgeLevel_le_one`, `Hodge.isDeligneLieSubalgebra_standardWeightOne`, `Hodge.levelThreeWeightOnePolarization`, `Hodge.not_isDeligneLieSubalgebra_levelThreeWeightOne`.

**Sources**: [Deligne, Milne, Ogus & Shih 1982](https://doi.org/10.1007/978-3-540-38955-2), *Hodge Cycles, Motives, and Shimura Varieties*; [Deligne 1979](https://doi.org/10.1090/pspum/033.2/546620), *Variétés de Shimura: interprétation modulaire, et techniques de construction de modèles canoniques*; [Deligne 1971](https://doi.org/10.1007/bfb0058700), *Travaux de Shimura*


### Deligne Torus Cocharacters, Cartan Involution Positivity, and Reflex Field Algebra

`PaperLib.AlgebraicGeometry.ShimuraVarieties.DeligneTorusMumfordTate.DeligneTorusHodgeCocharacterReflexAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/DeligneTorusMumfordTate/DeligneTorusHodgeCocharacterReflexAlgebra.lean) · 69 public theorems · 49 definitions · 1,326 lines

Algebraic theory of Deligne's torus $\mathbb{S}$, rationally polarized pure Hodge representations (`PolarizedDeligneRep` / `DeligneTorusRepDatum`), Cartan involution positivity, Tannakian Mumford–Tate and Hodge groups, reflex-field Galois stabilizers, and non-degenerate witnesses, all proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`deligneComplexEmbed`, `deligneComplexEmbed_apply`, `deligneComplexEmbed_injective`, `deligneCharEval`, `deligneCharEval_apply`, `deligneCharEval_comp_embed_apply`, `deligneCharEval_comp_embed_injective`, `deligneHodgeCochar`, `deligneHodgeCochar_apply`, `deligneConjHodgeCochar`, `deligneConjHodgeCochar_apply`, `deligneWeightCochar`, `coe_deligneWeightCochar_apply`, `deligneCharCocharPairing`, `deligneCharCocharPairing_apply`, `deligneHodgeCochar_mul_conjHodgeCochar_star`, `deligneHodgeCochar_mul_conjHodgeCochar_ofReal`, `PolarizedDeligneRep`, `DeligneTorusRepDatum`, `ofIntegral`, `torusRep`, `hodgeCochar`, `conjHodgeCochar`, `weightCochar`, `rationalWeightCochar`, `rationalWeightCochar_apply`, `Q`, `hodgeForm`, `hodgeForm_apply`, `hodgeForm_self_pos`, `Q_weilOperator_self_pos_of_mem_realPoints`, `weilAdjoint`, `cartanInvolution`, `cartanInvolution_apply`, `cartanInvolution_cartanInvolution`, `infinitesimalIsometries`, `mem_infinitesimalIsometries_iff`, `realInfinitesimalIsometries`, `mem_realInfinitesimalIsometries_iff`, `conj_mem_infinitesimalIsometries` …

**Sources**: [Deligne, Milne, Ogus & Shih 1982](https://doi.org/10.1007/978-3-540-38955-2), *Hodge Cycles, Motives, and Shimura Varieties*; [Shimura 1998](https://doi.org/10.1515/9781400883943), *Abelian Varieties with Complex Multiplication and Modular Functions*; [Deligne 1979](https://doi.org/10.1090/pspum/033.2/546620), *Variétés de Shimura: interprétation modulaire, et techniques de construction de modèles canoniques*; [Kottwitz 1992](https://doi.org/10.1090/s0894-0347-1992-1124982-1), *Points on Some Shimura Varieties Over Finite Fields*


### Formal-Torus Pullback and Invariant Derivations Along Unitary Doubling Embeddings

`PaperLib.AlgebraicGeometry.ShimuraVarieties.DiagonalPullbackTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/DiagonalPullbackTorus.lean) · 111 public theorems · 37 definitions · 1,386 lines

Explicit formal-torus coordinate pullback, cocharacter saturation, and invariant Serre-Tate differential operator intertwining along the unitary doubling PEL Shimura embedding `Sh(GU(r, s)) × Sh(GU(s, r)) ↪ Sh(GU(r + s, r + s))`, following B. Moonen (*Compos. Math.* 114, 1998, Section 4; *J. Algebraic Geom.* 7, 1998, Theorems 3.7 and 4.3), R. Noot (*J. Algebraic Geom.* 5, 1996), and E. Eischen, M. Harris, J.-S. Li, and C. Skinner (*Forum Math. Pi* 8, e9, 2020, Section 3.2).

**Main definitions and results**

- `DoublingRankPair`, `IsCanonicalRank`, `doublingIndexEquiv`, `doublingHermitianDiag`: canonical rank bounds (`16 ≤ (r + s) ^ 2`) and neutral Hermitian signature matrix.
- `doublingCocharIncl`, `doublingCharPullback`, `offDiagProj`, `IsDoublingSaturated`: split cocharacter/character exact sequence and `ℤ`-sublattice saturation.
- `diagTorusPullback`, `diagTorusSection`, `torusMulLaw`, `torusInvariantDeriv`, `iteratedTorusDeriv`, `mahlerOriginJet`, `torusCharSeries`, `DoublingJetTerm`: formal torus `MvPowerSeries` pullback, prime kernel, tangential derivation intertwining, normal jet extraction, character eigenvalues, and `(2, 2)` sharpness counterexamples.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Formal-Torus Pullback and Invariant Derivations Along Unitary Doubling Embeddings. (111 declarations; Moonen 2004; Katz 1978)

**Sources**: [Lan 2013](https://doi.org/10.23943/princeton/9780691156545.001.0001), *Arithmetic Compactifications of PEL-Type Shimura Varieties*; [Moonen 2004](https://doi.org/10.1016/j.ansens.2003.04.004), *Serre–Tate theory for moduli spaces of PEL type*; [Katz 1978](https://doi.org/10.1007/bf01390187), *p-Adic L-functions for CM fields*


### Open-Subgroup Conjugation Normalizers, Character Weight Spaces, and Graded Lie Algebras

`PaperLib.AlgebraicGeometry.ShimuraVarieties.MonodromyLie` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/MonodromyLie.lean) · 45 public theorems · 17 definitions · 1,197 lines

This module develops reusable algebraic and topological Lie-group infrastructure for monodromy Lie algebras normalized by arithmetic groups and character-graded cocharacter filtrations:

1. **Open-subgroup conjugation normalizers** (`Subgroup`, `LieSubalgebra`): the conjugated intersection `Subgroup.conjInter U γ = U ⊓ U.comap (MulAut.conj γ).toMonoidHom`, topological openness in `U ⊓ P`, the adjoint Lie normalizer `LieSubalgebra.adNormalizer 𝔪 Ad`, and the open-subgroup Lie functoriality theorem `LieSubalgebra.le_adNormalizer_of_isOpen` proving that if `lieOf` is monotone, `Ad`-equivariant, and invariant under open restriction inside `U ⊓ P`, then `P ≤ (lieOf (U ⊓ P)).adNormalizer Ad`.
2. **Character weight spaces and `T`-invariant subquotients** (`Module`): `Module.charWeightSpace` over commutative semirings and monoids, unconditional `iSupIndep_charWeightSpace` over any field `k`, exact decomposition `W = ⨆ χ ∈ Φ, (W ⊓ Module.charWeightSpace ρ χ)` for `T`-invariant subspaces, and absence of nonzero `T`-fixed vectors in any subquotient `W₁ ⧸ W₂.submoduleOf W₁` when `1 ∉ Φ`.
3. **Cocharacter-graded Lie subalgebras** (`LieSubalgebra`): bracket multiplicativity on character weight spaces, the parabolic (`0 ≤ (μ χ).toAdd`), Levi (`(μ χ).toAdd = 0`), and unipotent (`0 < (μ χ).toAdd`) Lie subalgebras for a spanning weight set `Φ` and cocharacter pairing `μ : (T →* kˣ) →* Multiplicative ℤ`, absence of nonzero `T`-trivial subquotients on the unipotent Lie subalgebra, minuscule abelianity when `|(μ χ).toAdd| ≤ 1`, and dimension additivity over finite-dimensional Lie algebras.
4. **Concrete `[Nontrivial]` and sharpness witnesses** (`Matrix`): the `ℚˣ`-conjugation action on `Matrix (Fin 2) (Fin 2) ℚ` with weights `{id, 1, inv}` and `2`-adic cocharacter pairing `padicValRat 2 (χ 2)`, witnessing nontrivial abelian `1`-dimensional unipotent subalgebra with zero `ℚˣ`-trivial subquotients, contrasted with nonzero fixed vectors in the Levi subalgebra (`1 ∈ Φ`) and non-abelianity of the parabolic subalgebra.

**Main declarations**

- `Subgroup.conjInter`, `Subgroup.mem_conjInter_iff`, `Subgroup.map_conj_conjInter`, `Subgroup.isOpen_conjInter`, `Subgroup.map_conj_inf_conjInter_le`, `Subgroup.isOpen_subgroupOf_conjInter`.
- `LieSubalgebra.adNormalizer`, `LieSubalgebra.mem_adNormalizer_iff`, `LieSubalgebra.mem_adNormalizer_iff_le`, `LieSubalgebra.le_adNormalizer_of_isOpen`.
- `Module.charWeightSpace`, `Module.mem_charWeightSpace_iff`, `Module.iSupIndep_charWeightSpace`, `Module.eq_biSup_inf_charWeightSpace_of_invariant`, `Module.forall_sub_mem_charWeightSpace_iff`, `Module.subquotientRep`, `Module.eq_zero_of_forall_subquotientRep_eq_self`.
- `LieEquiv.toEndHom`, `LieSubalgebra.bracket_mem_charWeightSpace`, `LieSubalgebra.cocharGradedLieSubalgebra`, `LieSubalgebra.cocharParabolicLieSubalgebra`, `LieSubalgebra.cocharLeviLieSubalgebra`, `LieSubalgebra.cocharUnipotentLieSubalgebra`, `LieSubalgebra.smul_mem_cocharUnipotentLieSubalgebra`, `LieSubalgebra.eq_zero_of_forall_subquotientRep_eq_self_unipotent`, `LieSubalgebra.isLieAbelian_cocharUnipotentLieSubalgebra`, `LieSubalgebra.finrank_cocharUnipotentLieSubalgebra`.
- `Matrix.gl2Ad`, `Matrix.gl2CocharPairing`, `Matrix.nontrivial_gl2CocharUnipotent`, `Matrix.isLieAbelian_gl2CocharUnipotent`, `Matrix.finrank_gl2CocharUnipotent`, `Matrix.eq_zero_of_forall_gl2Ad_eq_self_mem_gl2CocharUnipotent`, `Matrix.exists_nonzero_fixed_gl2CocharLevi`, `Matrix.not_isLieAbelian_gl2CocharParabolic`.

**Sources**: [Borel 1969](https://openalex.org/W2038659128), *Introduction aux groupes arithmétiques*; [Humphreys 1972](https://doi.org/10.1007/978-1-4612-6398-2), *Introduction to Lie Algebras and Representation Theory*; [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Deligne 1971](https://doi.org/10.1007/bfb0058700), *Travaux de Shimura*


### Profinite Orbit Exhaustion, Coprime Pro-p Goursat, and Etale Smooth-Component Bijections

`PaperLib.AlgebraicGeometry.ShimuraVarieties.ProfiniteTorsor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/ProfiniteTorsor.lean) · 41 public theorems · 14 definitions · 1,165 lines

This module develops reusable topological-group, profinite, and scheme-theoretic infrastructure for continuous compact and profinite actions on component sets and etale correspondences over regular bases:

1. **Compact topological group orbit homeomorphisms and stabilizer quotients** (`MulAction`): closedness and closed-embedding property of `MulAction.ofQuotientStabilizer`, canonical homeomorphisms `G ⧸ MulAction.stabilizer G x ≃ₜ MulAction.orbit G x`, closed-subgroup restriction `U ⧸ MulAction.stabilizer U x ≃ₜ MulAction.orbit U x`, openness of the orbit map for compact transitive actions, and clopenness of open-subgroup orbits.
2. **Directed open-subgroup exhaustion on compact spaces** (`MulAction`): if a directed family of open subgroups covers `G` and `G` acts continuously and transitively on a compact Hausdorff space `P` (or with open orbit maps on a compact space `P`, allowing empty `P`), then some subgroup in the family already acts transitively on `P`.
3. **Coprime pro-`p` product surjectivity and finite-quotient triviality** (`Subgroup`, `MulAction`): finite coprime Goursat theorem for products of `p_i`-groups, profinite extension to closed subgroups of arbitrary products of pro-`p_i` profinite groups with pairwise coprime `p_i`, and triviality of continuous actions on finite discrete spaces when every open normal subgroup equals `⊤`.
4. **Etale correspondence invariance of smooth loci and component bijections** (`Algebra`, `AlgebraicGeometry`, `TopologicalSpace`): descent of `Algebra.Smooth` along faithfully flat target extensions, invariance of `Scheme.Hom.smoothLocus` under etale pullbacks and etale correspondences, identification of connected and irreducible components when connected open subsets are irreducible (and on locally Noetherian schemes with domain stalks or regular targets), and irreducible-component bijections along dense open subsets meeting every component (including the smooth locus of a reduced scheme locally of finite type over a perfect field).
5. **Nontrivial positive and negative separation witnesses**: a concrete coprime product on `Multiplicative (ZMod 2)` and `Multiplicative (ZMod 3)` generated by `(1, 1)` via profinite Goursat, and a sharpness counter-witness on `Fin 2 → Multiplicative (ZMod 2)` showing failure when the coprimality hypothesis is dropped.

**Main declarations**

- `MulAction.isClosedMap_ofQuotientStabilizer`, `MulAction.isClosedEmbedding_ofQuotientStabilizer`, `MulAction.orbitQuotientStabilizerHomeomorph`, `MulAction.orbitQuotientStabilizerHomeomorphSubgroup`, `MulAction.isOpen_orbit_of_isOpenMap`, `MulAction.isClopen_orbit_of_isOpen`, `MulAction.isOpenMap_smul_of_isPretransitive`.
- `MulAction.exists_isPretransitive_of_directed_isOpen`, `MulAction.exists_isPretransitive_of_directed_isOpen_of_compact`.
- `Subgroup.eq_top_of_forall_surjective_isPGroup`, `Subgroup.eq_top_of_isClosed_of_forall_surjective_isProP`, `TauCeti.forall_normal_isOpen_eq_top_iff_forall_openNormalSubgroup_eq_top`, `MulAction.smul_eq_self_of_forall_openNormalSubgroup_eq_top`, `MulAction.subsingleton_of_forall_openNormalSubgroup_eq_top`.
- `Algebra.Smooth.of_smooth_of_faithfullyFlat`, `AlgebraicGeometry.Scheme.Hom.preimage_smoothLocus_of_etale`, `AlgebraicGeometry.Scheme.Hom.preimage_smoothLocus_eq_of_etale_correspondence`, `AlgebraicGeometry.Scheme.Hom.image_preimage_smoothLocus_subset_of_etale_correspondence`, `AlgebraicGeometry.Scheme.Hom.smooth_of_comp_of_etale_of_surjective`.
- `TopologicalSpace.irreducibleComponent_eq_connectedComponent`, `TopologicalSpace.connectedComponentsEquivIrreducibleComponents`, `AlgebraicGeometry.Scheme.locallyConnectedSpace_of_isLocallyNoetherian`, `AlgebraicGeometry.Scheme.connectedComponentsEquivIrreducibleComponentsOfIsDomainStalk`, `AlgebraicGeometry.Scheme.Hom.connectedComponentsEquivIrreducibleComponentsSmoothLocus`, `TopologicalSpace.irreducibleComponentsEquivOfDenseOpen`, `AlgebraicGeometry.Scheme.Hom.irreducibleComponentsEquivSmoothLocusOfPerfectField`, `AlgebraicGeometry.Scheme.Hom.irreducibleSpace_of_connectedSpace_smoothLocus_of_perfectField`.

**Sources**: [Ribes & Zalesskii 2010](https://doi.org/10.1007/978-3-642-01642-4), *Profinite Groups*; [Milne 1980](https://doi.org/10.1515/9781400883981), *Étale Cohomology*; [Görtz & Wedhorn 2020](https://doi.org/10.1007/978-3-658-30733-2), *Algebraic Geometry I: Schemes*; [Grothendieck & Dieudonné 1967](https://doi.org/10.1007/bf02732123), *Éléments de géométrie algébrique : IV. Étude locale des schémas et des morphismes de schémas, Quatrième partie*


### CM Types, Shimura–Taniyama Reflex Fields, and Reflex Torus Norms

`PaperLib.AlgebraicGeometry.ShimuraVarieties.ReflexField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/ReflexField.lean) · 77 public theorems · 13 definitions · 1,012 lines

This module formalizes number-field CM types, finite group-theoretic and Galois-lifted CM types, reflex stabilizers, reflex intermediate fields, Galois CM traces, multiplicative reflex norms, and the primitivity dichotomy between cyclic quartic and biquadratic CM groups:

1. **Number-field CM types and CM traces** (`NumberField.IsCMField`): the fixed-point-free conjugation involution `conjEmbedding K` on `K →+* ℂ` (compatible with `TauCeti`'s `complexConjugationAt`), `IsCMType K Φ`, `cmTrace Φ : K →ₗ[ℚ] ℂ`, `traceReflexSubfield Φ`, existence of CM types, `2 * Φ.card = Module.finrank ℚ K`, conjugation equivariance, and `cmTrace Φ x + conj (cmTrace Φ x) = algebraMap ℚ ℂ (Algebra.trace ℚ K x)`.
2. **Group-theoretic lifted CM types and duality** (`Subgroup`): `H.IsLiftedCMType ρ S`, `reflexStabilizer S`, `rightCMStabilizer S`, `H.IsPrimitiveLiftedCMType ρ S`, `2 * Nat.card S = Nat.card G`, `ρ ∉ reflexStabilizer S`, dual lifted CM types `(reflexStabilizer S).IsLiftedCMType ρ S⁻¹`, and `reflexStabilizer S⁻¹ = rightCMStabilizer S`.
3. **Reflex fields, Galois CM traces, and reflex norms** (`IntermediateField`): `reflexField S = fixedField (reflexStabilizer S)`, biduality `reflexField S⁻¹ ≤ fixedField H` with primitivity equality criterion, coset evaluation `cosetAlgHom H`, `galoisCMTrace H S` with Dedekind character-independence characterization of `reflexStabilizer S` and generation `adjoin F (Set.range (galoisCMTrace H S)) = reflexField S`, and `reflexNorm` / `reflexNormUnits` satisfying `(reflexNorm hS y : L) * ρ (reflexNorm hS y : L) = algebraMap F L (Algebra.norm F y)`.
4. **Primitivity dichotomy**: primitive lifted CM type with trivial reflex stabilizer on `Multiplicative (ZMod 4)`, versus order-`2` reflex stabilizers and universal non-primitivity on `Multiplicative (ZMod 2 × ZMod 2)`.

**Main declarations**

- `NumberField.IsCMField.conjEmbedding`, `NumberField.IsCMField.IsCMType`, `NumberField.IsCMField.cmTrace`, `NumberField.IsCMField.traceReflexSubfield`, `NumberField.IsCMField.exists_isCMType`, `NumberField.IsCMField.IsCMType.two_mul_card`, `NumberField.IsCMField.cmTrace_complexConj`, `NumberField.IsCMField.IsCMType.cmTrace_add_conj_eq_trace`.
- `Subgroup.IsLiftedCMType`, `Subgroup.reflexStabilizer`, `Subgroup.rightCMStabilizer`, `Subgroup.IsPrimitiveLiftedCMType`, `Subgroup.reflexStabilizer_inv`, `Subgroup.IsLiftedCMType.two_mul_card`, `Subgroup.IsLiftedCMType.rho_notMem_reflexStabilizer`, `Subgroup.IsLiftedCMType.inv`, `Subgroup.isPrimitiveLiftedCMType_cyclicQuartic`, `Subgroup.reflexStabilizer_cyclicQuartic_eq_bot`, `Subgroup.exists_isLiftedCMType_kleinFour`, `Subgroup.card_reflexStabilizer_kleinFour_eq_two`, `Subgroup.not_isPrimitiveLiftedCMType_kleinFour`.
- `IntermediateField.reflexField`, `IntermediateField.reflexField_inv_le_fixedField`, `IntermediateField.reflexField_inv_eq_fixedField_iff`, `IntermediateField.cosetAlgHom`, `IntermediateField.galoisCMTrace`, `IntermediateField.mem_reflexStabilizer_iff_forall_galoisCMTrace`, `IntermediateField.adjoin_range_galoisCMTrace_eq_reflexField`, `IntermediateField.reflexNorm`, `IntermediateField.reflexNormUnits`, `IntermediateField.reflexNorm_mul_rho_eq_prod_quotient`, `IntermediateField.reflexNorm_mul_rho_eq_norm`.

**Sources**: [Shimura 1998](https://doi.org/10.1515/9781400883943), *Abelian Varieties with Complex Multiplication and Modular Functions*; Shimura 1971, *Introduction to the arithmetic theory of automorphic functions*; [Deligne, Milne, Ogus & Shih 1982](https://doi.org/10.1007/978-3-540-38955-2), *Hodge Cycles, Motives, and Shimura Varieties*


### The Siegel Modular Action, Automorphy Factors, and Period Equivariance

`PaperLib.AlgebraicGeometry.ShimuraVarieties.SiegelModular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ShimuraVarieties/SiegelModular.lean) · 65 public theorems · 13 definitions · 988 lines

Flags: 1 formalization caveat

For a finite index type `I`, this module develops the fractional linear action of `TauCeti.GLSymplectic I ℝ` on `Matrix.SiegelUpperHalfSpace I`, the `GL I ℂ`-valued factor of automorphy and its `1`-cocycle law, transitivity and unitary stabilizer `Matrix.unitaryGroup I ℂ` at `Complex.I • 1`, and `Sp_{2I}(ℤ)`-equivariance of `StandardWeightOne.siegelPeriodEquiv I`.

**Main declarations**

- `Matrix.siegelNumer`, `Matrix.siegelDenom`, `Matrix.siegelTransform`: automorphy blocks `A τ + B`, `C τ + D`, and fractional linear transform `(A τ + B)(C τ + D)⁻¹`.
- `Matrix.siegelDenom_transpose_mul_siegelNumer`, `Matrix.isUnit_siegelDenom`, `Matrix.isSiegelUpperHalf_siegelTransform`: symplectic Hermitian identities, invertibility of `C τ + D`, imaginary-part transformation, and preservation of Siegel space.
- `TauCeti.GLSymplectic.upperUnipotent`, `Matrix.SiegelUpperHalfSpace.siegelAct`, `Matrix.SiegelUpperHalfSpace.instMulAction`, `Matrix.SiegelUpperHalfSpace.automorphyFactor`: upper unipotents, left action, `1`-cocycle law, and standard generator formulas.
- `Matrix.PosDef.sqrtGL`, `Matrix.SiegelUpperHalfSpace.transitivityElem`, `Matrix.SiegelUpperHalfSpace.instIsPretransitive`, `Matrix.SiegelUpperHalfSpace.stabilizerImagOneMulEquivUnitary`: positive-definite square root in `GL I ℝ`, transitivity on Siegel space, and unitary basepoint stabilizer `U_I(ℂ)`.
- `TauCeti.Hodge.StandardWeightOne.spIntEquivIsometryGroup`, `TauCeti.Hodge.StandardWeightOne.siegelPeriodEquiv_map_intCast_smul`, `TauCeti.Hodge.StandardWeightOne.stabilizerSpIntEquiv`, `TauCeti.Hodge.StandardWeightOne.finite_stabilizer_spInt`: `Sp_{2I}(ℤ) ≃* Aut(ℤ^{I ⊕ I}, Q_I)`, period-domain equivariance, and finite arithmetic isotropy.

**Sources**: [Freitag 1983](https://doi.org/10.1007/978-3-642-68649-8), *Siegelsche Modulfunktionen*; Shimura 1971, *Introduction to the arithmetic theory of automorphic functions*; [Deligne, Milne, Ogus & Shih 1982](https://doi.org/10.1007/978-3-540-38955-2), *Hodge Cycles, Motives, and Shimura Varieties*; [Deligne 1979](https://doi.org/10.1090/pspum/033.2/546620), *Variétés de Shimura: interprétation modulaire, et techniques de construction de modèles canoniques*


