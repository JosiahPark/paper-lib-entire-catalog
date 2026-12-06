# Galois Cohomology

Area `PaperLib.FieldTheory.GaloisCohomology` of DeepMind's PaperLib: 8 modules, 349 public theorems, 65 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Additive` | 34 | Additive Galois Cohomology and All-Degree Tate and Continuous Vanishing |
| `ArtinSchreier` | 72 | Cohomological Artin–Schreier Theory and Characteristic-`p` Cohomological Dimension |
| `CohomologicalDimension` | 50 | Cohomological Dimension of Fields, Brauer Torsion, and Real Closed Rigidity |
| `ConjContinuousHom` | 27 | Pointed Conjugacy Classification of Trivial Continuous Nonabelian Cohomology |
| `FiniteField` | 42 | Galois Cohomology and Profinite Structure over Finite Fields |
| `NonabelianHilbert90` | 46 | Continuous Nonabelian Hilbert's Theorem 90 for General and Special Linear Groups |
| `Sha1Omega` | 31 | Locally Trivial Almost-Everywhere Galois Cohomology and Tame Bicyclic Images |
| `SubgroupReduction` | 47 | Normal Subgroup Reduction, Direct Products, and Twisting in Nonabelian Cohomology |

### Additive Galois Cohomology and All-Degree Tate and Continuous Vanishing

`PaperLib.FieldTheory.GaloisCohomology.Additive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/Additive.lean) · 34 public theorems · 5 definitions · 701 lines

For a finite Galois extension `L / K` with Galois group `G = Gal(L/K)`, the normal basis theorem identifies `L` `K[G]`-linearly (and hence `ℤ[G]`-linearly) with the coinduced module `Coind_{⊥}^G(K) = Map(G, K)` from the trivial subgroup via inverted normal-basis coordinates. By Shapiro's lemma for coinduction from the trivial subgroup, all positive-degree group cohomology groups `H^{n+1}(Gal(L/K), L)` and all Tate cohomology groups `Ĥ^r(Gal(L/K), L)` (`r : ℤ`) vanish, yielding a cohomological proof of surjectivity of the Galois trace sum from degree `r = 0`. Passing to the filtered colimit over open normal subgroups `U ◁_o Gal(L/K)` extends positive-degree continuous additive vanishing `H^{n+1}_cont(Gal(L/K), L) = 0` to arbitrary (possibly infinite) Galois extensions `L / K` in full `Type u` generality, as well as to every closed subgroup `H ≤ G_K` of the absolute Galois group acting on `SeparableClosure K`.

**Main declarations**

- `TauCeti.galoisLinearRep`, `TauCeti.galoisLinearRep_ρ_apply`: the `K`-linear Galois representation of `Gal(L/K)` on `L` via `σ • x = σ x`.
- `TauCeti.normalBasisCoindLinearEquiv`, `TauCeti.normalBasisCoindIso`: the explicit `K`-linear `Gal(L/K)`-equivariant normal-basis coinduction isomorphism `galoisLinearRep K L ≅ Rep.coindBot K Gal(L/K) K`.
- `TauCeti.ofAlgebraAutCoindLinearEquiv`, `TauCeti.ofAlgebraAutCoindIso`: the `ℤ`-linear `Gal(L/K)`-equivariant normal-basis coinduction isomorphism `Rep.ofAlgebraAut K L ≅ Rep.coindBot ℤ Gal(L/K) K`.
- `TauCeti.isZero_groupCohomology_galoisLinearRep_succ`, `TauCeti.isZero_groupCohomology_ofAlgebraAut_succ`: positive-degree group cohomology vanishing `H^{n+1}(Gal(L/K), L) = 0` over `K` and over `ℤ`.
- `TauCeti.isZero_tateCohomology_galoisLinearRep`, `TauCeti.isZero_tateCohomology_ofAlgebraAut`: all-degree Tate cohomology vanishing `Ĥ^r(Gal(L/K), L) = 0` (`r : ℤ`) over `K` and over `ℤ`.
- `TauCeti.exists_sum_gal_eq_algebraMap`: cohomological surjectivity of Galois trace sums across arbitrary universes deduced from `Ĥ^0(Gal(L/K), L) = 0`.
- `TauCeti.locallyCompactSpace_gal`: local compactness of `Gal(L/K)` with the Krull topology for any Galois extension `L / K`.
- `TauCeti.subsingleton_continuousCohomology_succ_forcedDiscrete`, `TauCeti.isZero_continuousCohomology_succ_forcedDiscrete`: all-degree continuous additive vanishing `H^{n+1}_cont(Gal(L/K), L) = 0` for arbitrary Galois extensions `L / K`.
- `TauCeti.subsingleton_H2_forcedDiscrete`, `TauCeti.exists_continuous_d1_eq_of_isCocycle₂`: vanishing of explicit `H^2_cont(Gal(L/K), L)` and continuous `1`-cochain primitives for continuous `2`-cocycles.
- `TauCeti.subsingleton_continuousCohomology_succ_forcedDiscrete_of_isClosed`, `TauCeti.isZero_continuousCohomology_succ_forcedDiscrete_of_isClosed`, `TauCeti.subsingleton_continuousCohomology_succ_separableClosure`, `TauCeti.isZero_continuousCohomology_succ_separableClosure`: all-degree continuous additive vanishing for closed subgroups `H ≤ AbsoluteGaloisGroup K` and for `AbsoluteGaloisGroup K` acting on `SeparableClosure K`.
- `TauCeti.nontrivial_continuousCohomology_zero_forcedDiscrete`, `TauCeti.nontrivial_gal_complex_real`, `TauCeti.nontrivial_continuousCohomology_zero_complex`: boundary non-vacuity witnesses showing that degree-`0` continuous additive cohomology `H^0_cont(Gal(L/K), L)` (and specifically `H^0_cont(Gal(ℂ/ℝ), ℂ)`) is nontrivial while all positive degrees `n + 1 ≥ 1` vanish.

**Literature-linked results**

- *theorem, exact match* — Additive Galois cohomology vanishing (Noether's additive Hilbert 90 in all positive degrees, all-degree Tate vanishing via normal basis coinduction, surjectivity of trace, and profinite continuous colimit vanishing). (8 declarations; Serre 1968; Neukirch, Schmidt & Wingberg 2008; Serre 1997)

**Sources**: Serre 1968, *Corps locaux*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Cohomological Artin–Schreier Theory and Characteristic-`p` Cohomological Dimension

`PaperLib.FieldTheory.GaloisCohomology.ArtinSchreier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/ArtinSchreier.lean) · 72 public theorems · 12 definitions · 1,017 lines

Over a field `K` of prime characteristic `p`, `μ_p(K^sep) = 1` (`TauCeti.subsingleton_kummerCoeff_of_charP`), so Kummer theory at exponent `p` is replaced by the Artin–Schreier short exact sequence `0 → ZMod p → SeparableClosure K → SeparableClosure K → 0` of discrete `AbsoluteGaloisGroup K`-modules via `c ↦ (ZMod.cast c : K^sep)` and `wp(x) = x ^ p - x`. Combining this sequence with continuous additive vanishing yields, under standard Lean axioms: (1) invariant identification `K ≃+ H⁰(G_K, K^sep)` and `DiscreteShortExact` models; (2) the root-displacement cocycle, connecting homomorphism `K →+ H¹(G_K, ZMod p)`, `𝔽_p`-linear cokernel isomorphisms onto `H¹`, continuous characters, and `cohomFp`, restriction naturality, and `IsArtinSchreierClosed` criteria; and (3) higher `𝔽_p`-cohomology vanishing on closed subgroups of `G_K`, the Witt–Serre bound `cd_p(G_K) ≤ 1`, projectivity of `G_K(p)`, and the `cd_p(G_K(p)) ∈ {0, 1}` dichotomy.

**Main definitions**

- `PaperLib.FieldTheory.GaloisCohomology.baseFieldEquivForcedDiscreteInvariants`: canonical additive isomorphism `K ≃+ H0 (AbsoluteGaloisGroup K) (ForcedDiscrete (SeparableClosure K))`.
- `PaperLib.FieldTheory.GaloisCohomology.artinSchreierCoeffIncl`, `PaperLib.FieldTheory.GaloisCohomology.artinSchreierSepEnd`: the equivariant prime-field inclusion and Artin–Schreier endomorphism on `ForcedDiscrete (SeparableClosure K)`.
- `PaperLib.FieldTheory.GaloisCohomology.artinSchreierShortExact`: the Artin–Schreier short exact sequence of discrete `AbsoluteGaloisGroup K`-modules for any trivial `G_K`-action on `ZMod p`.
- `PaperLib.FieldTheory.GaloisCohomology.artinSchreierCocycle`, `PaperLib.FieldTheory.GaloisCohomology.artinSchreierCocycleClass`: the root-displacement `1`-cocycle `g ↦ g θ - θ` and its root-independent class in `H1 (AbsoluteGaloisGroup K) (ZMod p)`.
- `PaperLib.FieldTheory.GaloisCohomology.artinSchreierMap`, `PaperLib.FieldTheory.GaloisCohomology.artinSchreierClassMap`: the connecting homomorphism `K →+ H1 (AbsoluteGaloisGroup K) (ZMod p)` and its quotient descent from `Field.ArtinSchreierCoker K p`.
- `PaperLib.FieldTheory.GaloisCohomology.artinSchreierIso`, `PaperLib.FieldTheory.GaloisCohomology.artinSchreierContinuousDualIso`, `PaperLib.FieldTheory.GaloisCohomology.artinSchreierCohomFpIso`: canonical `ZMod p`-linear isomorphisms identifying `Field.ArtinSchreierCoker K p` with `H1 (AbsoluteGaloisGroup K) (ZMod p)`, `continuousZModDual p (AbsoluteGaloisGroup K)`, and `cohomFp p (AbsoluteGaloisGroup K) 1`.

**Main results**

- All public declarations live in namespace `PaperLib.FieldTheory.GaloisCohomology`:
- `map_pow_sub_eq_algebraMap`, `explicitMap1_artinSchreierMap`, `explicitMap1_artinSchreierIso`, `explicitMap1_absoluteGaloisGroupMap_zmod_eq`: root transport, restriction naturality, and embedding independence along characteristic-`p` field extensions.
- `isArtinSchreierClosed_iff_subsingleton_artinSchreierCoker`, `isArtinSchreierClosed_iff_subsingleton_H1`, `isArtinSchreierClosed_iff_subsingleton_cohomFp_one`: cohomological characterizations of Artin–Schreier closed fields.
- `subsingleton_cohomFp_succ_succ_of_charP_of_isClosed`, `subsingleton_cohomFp_succ_succ_absoluteGaloisGroup_of_charP`, `subsingleton_cohomFp_succ_succ_fieldAbsoluteGaloisGroup_of_charP`: vanishing of `H^{n+2}_cont(H, 𝔽_p)` for closed subgroups `H ≤ G_K` and for `G_K`.
- `cohomologicalDimensionAt_absoluteGaloisGroup_le_one_of_charP`, `cohomologicalDimensionAt_fieldAbsoluteGaloisGroup_le_one_of_charP`: the Witt–Serre bound `cd_p(G_K) ≤ 1`.
- `cohomologicalDimensionAt_absoluteGaloisGroupProP_le_one_of_charP`, `isProjective_absoluteGaloisGroupProP_of_charP`, `cohomologicalDimensionAt_absoluteGaloisGroupProP_eq_zero_iff`, `cohomologicalDimensionAt_absoluteGaloisGroupProP_eq_zero_iff_subsingleton`, `cohomologicalDimensionAt_absoluteGaloisGroupProP_eq_one_iff`: pro-`p` cohomological dimension, projectivity, and the `{0, 1}` Artin–Schreier closedness dichotomy for `G_K(p)`.

**Sources**: Serre 1968, *Corps locaux*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Cohomological Dimension of Fields, Brauer Torsion, and Real Closed Rigidity

`PaperLib.FieldTheory.GaloisCohomology.CohomologicalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/CohomologicalDimension.lean) · 50 public theorems · 1 definitions · 888 lines

For a field $K$ with absolute Galois group $G_K = \mathrm{Gal}(K^{\mathrm{sep}} / K)$ (`TauCeti.AbsoluteGaloisGroup K`, canonically isomorphic to `Field.absoluteGaloisGroup K`), this module establishes the Galois-cohomological dimension criteria:

1. **Zero cohomological dimension, separably $p$-closed, and separably closed fields**: $\mathrm{cd}_p(G_K) = 0$ iff $p \nmid [G_K : U]$ for all open $U \le_o G_K$ iff $p \nmid [L : K]$ for all finite separable $L / K$; $K$ is separably $p$-closed iff $G_K$ is pro-$p$ iff (for prime $p$) $\mathrm{cd}_\ell(G_K) = 0$ for all primes $\ell \ne p$; and $K$ is separably closed iff $\mathrm{cd}(G_K) = 0$.
2. **Serre's Brauer criterion for $\mathrm{cd}_\ell(G_K) \le 1$**: for a prime $\ell$ invertible in $K$, $\mathrm{cd}_\ell(G_K) \le 1$ iff $H^2_{\mathrm{cont}}(H, (K^{\mathrm{sep}})^\times)[\ell] = 0$ for all closed $H \le G_K$ iff $\mathrm{Br}(L)\{\ell\} = \bot$ for all separable algebraic extensions $L / K$.
3. **Albert's $p$-torsion theorem in characteristic $p$**: over a perfect field $K$ of prime characteristic $p$, $u \mapsto u^p$ is a $G_K$-equivariant automorphism of $(K^{\mathrm{sep}})^\times$, multiplication by $p$ is bijective on $H^n_{\mathrm{cont}}(G_K, (K^{\mathrm{sep}})^\times)$ for all $n \ge 0$, $x \mapsto x^p$ is bijective on $\mathrm{Br}(K)$, and $\mathrm{Br}(K)\{p\} = \bot$.
4. **Real closed fields**: over a real closed field $R$, $\mathrm{cd}_p(G_R) = 0$ for every odd prime $p$, whereas $\mathrm{cd}_2(G_R) = \top$ and $\mathrm{cd}(G_R) = \top$.

**Main declarations**

- `TauCeti.cohomologicalDimensionAt_eq_zero_iff_not_dvd_index`, `TauCeti.cohomologicalDimensionAt_absoluteGaloisGroup_eq_zero_tfae`, `TauCeti.cohomologicalDimensionAt_absoluteGaloisGroup_eq_zero_iff_forall_isSeparable`: open-subgroup and finite-separable-extension characterizations of $\mathrm{cd}_p = 0$.
- `TauCeti.isSepPClosed_iff_isProP_absoluteGaloisGroup`, `TauCeti.isProP_iff_forall_prime_ne_cohomologicalDimensionAt_eq_zero`, `TauCeti.isSepPClosed_iff_forall_cohomologicalDimensionAt_eq_zero`, `TauCeti.cohomologicalDimension_congr`, `TauCeti.isSepClosed_iff_cohomologicalDimension_absoluteGaloisGroup_eq_zero`: characterizations of `Field.IsSepPClosed` and `IsSepClosed`, and topological-group-isomorphism invariance of total cohomological dimension.
- `TauCeti.cohomologicalDimensionAt_absoluteGaloisGroup_le_one_tfae`, `TauCeti.cohomologicalDimensionAt_absoluteGaloisGroup_le_one_iff_forall_isClosed_H2`, `TauCeti.cohomologicalDimensionAt_absoluteGaloisGroup_le_one_iff_primaryComponent`: Serre's Brauer criterion for $\mathrm{cd}_\ell(G_K) \le 1$.
- `TauCeti.unitsCoeffPowEquivOfPerfect`, `TauCeti.bijective_nsmul_continuousCohomology_unitsCoeff_of_perfectField`, `TauCeti.bijective_pow_brauerGroup_of_perfectField`, `TauCeti.brauerPrimaryComponent_eq_bot_of_charP_of_perfectField`: Albert's $p$-divisibility and $p$-torsion vanishing theorem in characteristic $p$.
- `TauCeti.cohomologicalDimensionAt_absoluteGaloisGroup_of_isRealClosed_of_ne_two`, `TauCeti.cohomologicalDimensionAt_two_absoluteGaloisGroup_of_isRealClosed`, `TauCeti.cohomologicalDimension_absoluteGaloisGroup_of_isRealClosed`: cohomological dimension of real closed fields and nontrivial witnesses on $\mathbb{C}$, $\mathbb{R}$, and $\mathbb{Z}/p\mathbb{Z}$.

**Literature-linked results**

- *theorem, exact match* — Exact equivalences cd_p(G_K)=0 ↔ separably p'-closed, cd(G_K)=0 ↔ separably closed, Serre's criterion cd_p(G_K) ≤ 1 ↔ trivial p-primary Brauer groups of algebraic extensions, and cd_2(G_R)=∞ vs cd_l(G_R)=0 (l≠2). (8 declarations; Serre 1997; Gille & Szamuely 2006)

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; Serre 1968, *Corps locaux*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*


### Pointed Conjugacy Classification of Trivial Continuous Nonabelian Cohomology

`PaperLib.FieldTheory.GaloisCohomology.ConjContinuousHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/ConjContinuousHom.lean) · 27 public theorems · 7 definitions · 311 lines

When a topological group $G$ acts trivially on a topological group $\Gamma$ ($g \cdot \gamma = \gamma$), continuous $1$-cocycles $G \to \Gamma$ coincide with continuous group homomorphisms $G \to_{\mathrm{cont}} \Gamma$, and the nonabelian coboundary relation reduces to $\Gamma$-conjugacy $\psi(g) = \gamma^{-1} \varphi(g) \gamma$. This module constructs the pointed quotient set `TauCeti.NonabelianH1.ConjContinuousHom G Γ` of $\Gamma$-conjugacy classes of continuous homomorphisms, establishes the canonical pointed bijection `TauCeti.NonabelianH1.conjContinuousHomEquivNonabelianH1` onto `TauCeti.NonabelianH1 G Γ`, and exhibits a non-basepoint cohomology class in `NonabelianH1 (Multiplicative (ZMod 2)) (Equiv.Perm (Fin 3))`.

**Main declarations**

- `TauCeti.NonabelianH1.IsConjContinuousHom`, `TauCeti.NonabelianH1.conjContinuousHomSetoid`, `TauCeti.NonabelianH1.ConjContinuousHom`, `TauCeti.NonabelianH1.ConjContinuousHom.mk`: $\Gamma$-conjugacy relation, setoid, and pointed quotient set of continuous homomorphisms $G \to_{\mathrm{cont}} \Gamma$.
- `TauCeti.NonabelianH1.cocycleEquivContinuousMonoidHom`: canonical bijection between continuous $1$-cocycles `Cocycle G Γ` and `G →ₜ* Γ` under a trivial $G$-action.
- `TauCeti.NonabelianH1.conjContinuousHomEquivNonabelianH1`, `TauCeti.NonabelianH1.nontrivial_of_exists_continuousMonoidHom_ne_one`: canonical pointed bijection `ConjContinuousHom G Γ ≃ NonabelianH1 G Γ` and non-triviality criterion.
- `TauCeti.NonabelianH1.nontrivial_zmodTwo_permFinThree`: active `[Nontrivial]` witness on `Multiplicative (ZMod 2)` and `Equiv.Perm (Fin 3)`.

**Literature-linked results**

- *theorem, exact match* — Pointed bijection between continuous homomorphisms Hom_cont(G, Γ) modulo Γ-conjugacy and nonabelian H^1_cont(G, Γ) under trivial action. (5 declarations; Serre 1997; Gille & Szamuely 2006)

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Giraud 1971](https://mathscinet.ams.org/mathscinet-getitem?mr=MR344253), *Cohomologie non abelienne*


### Galois Cohomology and Profinite Structure over Finite Fields

`PaperLib.FieldTheory.GaloisCohomology.FiniteField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/FiniteField.lean) · 42 public theorems · 9 definitions · 1,013 lines

For a finite field $K$ of cardinality $q = |K|$, the absolute arithmetic Frobenius automorphism $\mathrm{Frob}_K : K^{\mathrm{sep}} \to K^{\mathrm{sep}}$, $x \mapsto x^q$, generates a dense infinite-order cyclic subgroup of the absolute Galois group $G_K = \mathrm{Gal}(K^{\mathrm{sep}} / K)$ and identifies $G_K$ (as well as $\mathrm{Gal}(\overline{K} / K)$) canonically with the profinite integers $\widehat{\mathbb{Z}}$ as topological groups.

**Main definitions**

- `PaperLib.FieldTheory.GaloisCohomology.absoluteFrobenius`: the arithmetic Frobenius automorphism $x \mapsto x^{|K|}$ in `TauCeti.AbsoluteGaloisGroup K`.
- `PaperLib.FieldTheory.GaloisCohomology.absoluteGaloisGroupEquivZHat`, `PaperLib.FieldTheory.GaloisCohomology.fieldAbsoluteGaloisGroupEquivZHat`: canonical topological group isomorphisms `AbsoluteGaloisGroup K ≃ₜ* zHat` and `Field.absoluteGaloisGroup K ≃ₜ* zHat` sending arithmetic Frobenius to `TauCeti.zHat.gen`.
- `PaperLib.FieldTheory.GaloisCohomology.cohomFpOneAbsoluteGaloisEquivZMod`: canonical `ZMod ℓ`-linear equivalence $H^1_{\mathrm{cont}}(G_K, \mathbb{F}_\ell) \simeq \mathbb{Z}/\ell\mathbb{Z}$.
- `PaperLib.FieldTheory.GaloisCohomology.frobeniusDiff`, `PaperLib.FieldTheory.GaloisCohomology.FrobeniusCoinvariants`, `PaperLib.FieldTheory.GaloisCohomology.frobEvalH1Hom`, `PaperLib.FieldTheory.GaloisCohomology.frobEvalH1Equiv`, `PaperLib.FieldTheory.GaloisCohomology.frobEvalH1EquivOfFinite`: Frobenius difference map $m \mapsto \mathrm{Frob}_K \cdot m - m$, coinvariant quotient $M / (\mathrm{Frob}_K - 1)M$, cocycle evaluation homomorphism, and torsion isomorphism.

**Main results**

- `PaperLib.FieldTheory.GaloisCohomology.fixedField_zpowers_absoluteFrobenius`, `PaperLib.FieldTheory.GaloisCohomology.topologicalClosure_zpowers_absoluteFrobenius`, `PaperLib.FieldTheory.GaloisCohomology.orderOf_restrictNormalHom_absoluteFrobenius`, `PaperLib.FieldTheory.GaloisCohomology.not_isOfFinOrder_absoluteFrobenius`: fixed field, density, finite-level order, and infinite order of arithmetic Frobenius.
- `PaperLib.FieldTheory.GaloisCohomology.restrictNormalHom_absoluteGaloisGroupEquivZHat_symm`, `PaperLib.FieldTheory.GaloisCohomology.mem_fixingSubgroup_absoluteGaloisGroupEquivZHat_symm_iff`: finite-level restriction compatibility of `G_K ≃ₜ* zHat`.
- Cohomological dimension $\mathrm{cd}_\ell(G_K) = 1$, $\mathrm{cd}(G_K) = 1$, and $\dim_{\mathbb{F}_\ell} H^1_{\mathrm{cont}}(G_K, \mathbb{F}_\ell) = 1$: `PaperLib.FieldTheory.GaloisCohomology.cohomologicalDimensionAt_absoluteGaloisGroup_of_finite`, `PaperLib.FieldTheory.GaloisCohomology.cohomologicalDimensionAt_fieldAbsoluteGaloisGroup_of_finite` (and `PaperLib.FieldTheory.GaloisCohomology.cohomologicalDimension_absoluteGaloisGroup_of_finite`, `PaperLib.FieldTheory.GaloisCohomology.cohomologicalDimension_fieldAbsoluteGaloisGroup_of_finite`, `PaperLib.FieldTheory.GaloisCohomology.finrank_cohomFp_one_absoluteGaloisGroup_of_finite`).
- `PaperLib.FieldTheory.GaloisCohomology.frobEvalH1Hom_injective`, `PaperLib.FieldTheory.GaloisCohomology.frobEvalH1Hom_surjective_of_isAddTorsion`, `PaperLib.FieldTheory.GaloisCohomology.not_surjective_frobEvalH1Hom_ulift_int_of_smul_eq_self`: unconditional injectivity of Frobenius evaluation, surjectivity on discrete torsion modules, and sharpness on trivial torsion-free `ULift ℤ`.
- Vanishing of $H^{n+2}_{\mathrm{cont}}(G_K, M)$ for every discrete continuous torsion $G_K$-module $M$: `PaperLib.FieldTheory.GaloisCohomology.subsingleton_continuousCohomology_succ_succ_of_isAddTorsion` and `PaperLib.FieldTheory.GaloisCohomology.isZero_continuousCohomology_succ_succ_of_isAddTorsion`.

**Sources**: Serre 1968, *Corps locaux*


### Continuous Nonabelian Hilbert's Theorem 90 for General and Special Linear Groups

`PaperLib.FieldTheory.GaloisCohomology.NonabelianHilbert90` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/NonabelianHilbert90.lean) · 46 public theorems · 12 definitions · 788 lines

For a Galois extension $L / K$ (finite or infinite) with profinite Galois group $\mathrm{Gal}(L / K)$ and a finite index set $\iota$, this module establishes the continuous nonabelian Galois cohomology of $\mathrm{GL}_\iota(L)$ and $\mathrm{SL}_\iota(L)$:

1. **Discrete Galois action on $\mathrm{GL}_\iota$ and $\mathrm{SL}_\iota$**: Discrete coefficient groups `TauCeti.GLCoeff` and `TauCeti.SLCoeff`, isomorphisms `TauCeti.GLCoeff.mulEquiv` and `TauCeti.SLCoeff.mulEquiv`, pushforwards `TauCeti.glCoeffMap` and `TauCeti.slCoeffMap`, equivariant inclusion `TauCeti.slToGLHom` and determinant `TauCeti.glDetHom`, open-stabilizer continuity instances over algebraic extensions, and fixed subgroup equivalences `TauCeti.glFixedPointsEquiv`, `TauCeti.slFixedPointsEquiv`, `TauCeti.glClosedSubgroupFixedPointsEquiv`, and `TauCeti.slClosedSubgroupFixedPointsEquiv`.
2. **Continuous nonabelian Hilbert's Theorem 90 for $\mathrm{GL}_\iota$ and $\mathrm{SL}_\iota$**: Every continuous $1$-cocycle $\mathrm{Gal}(L / K) \to \mathrm{GL}_\iota(L)$ or $\mathrm{SL}_\iota(L)$ (for arbitrary finite $\iota$, including empty $\iota$) is a coboundary, yielding `Subsingleton` and `Unique` instances on `NonabelianH1 Gal(L/K) (GLCoeff ι L)` and `NonabelianH1 Gal(L/K) (SLCoeff ι L)`, specializations to `AbsoluteGaloisGroup K`, and concrete `[Nontrivial]` matrix witnesses over $\mathbb{C} / \mathbb{R}$.

**Main declarations**

- `TauCeti.GLCoeff`, `TauCeti.SLCoeff`, `TauCeti.GLCoeff.mulEquiv`, `TauCeti.SLCoeff.mulEquiv`, `TauCeti.glCoeffMap`, `TauCeti.slCoeffMap`, `TauCeti.slToGLHom`, `TauCeti.glDetHom`: discrete general and special linear Galois coefficient groups and equivariant structure maps.
- `TauCeti.GLCoeff.isOpen_stabilizer`, `TauCeti.GLCoeff.instContinuousSMul`, `TauCeti.SLCoeff.isOpen_stabilizer`, `TauCeti.SLCoeff.instContinuousSMul`: open point stabilizers and continuity of the Krull Galois action over algebraic extensions.
- `TauCeti.mem_fixedPoints_glCoeff_iff`, `TauCeti.mem_fixedPoints_slCoeff_iff`, `TauCeti.glFixedPointsEquiv`, `TauCeti.slFixedPointsEquiv`, `TauCeti.glClosedSubgroupFixedPointsEquiv`, `TauCeti.slClosedSubgroupFixedPointsEquiv`: Galois descent on fixed-point matrix subgroups.
- `TauCeti.exists_inv_mul_smul_of_cocycle_glCoeff`, `TauCeti.NonabelianH1.instSubsingletonGLCoeff`, `TauCeti.NonabelianH1.instUniqueGLCoeff`, `TauCeti.NonabelianH1.subsingleton_absoluteGaloisGroup_glCoeff`, `TauCeti.exists_inv_mul_smul_of_cocycle_slCoeff`, `TauCeti.NonabelianH1.instSubsingletonSLCoeff`, `TauCeti.NonabelianH1.instUniqueSLCoeff`, `TauCeti.NonabelianH1.subsingleton_absoluteGaloisGroup_slCoeff`: continuous nonabelian Hilbert's Theorem 90 for $\mathrm{GL}_\iota$ and $\mathrm{SL}_\iota$.
- `TauCeti.GLCoeff.nontrivial_fin_two_complex`, `TauCeti.NonabelianH1.subsingleton_complex_glCoeff_fin_two`: concrete `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Nonabelian Hilbert's Theorem 90 for general and special linear groups: continuous H^1(Gal(L/K), GL_ι(L)) = 1 and H^1(Gal(L/K), SL_ι(L)) = 1 for finite or infinite Galois extensions. (7 declarations; Serre 1997; Gille & Szamuely 2006; Serre 1968)

**Sources**: Serre 1968, *Corps locaux*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*


### Locally Trivial Almost-Everywhere Galois Cohomology and Tame Bicyclic Images

`PaperLib.FieldTheory.GaloisCohomology.Sha1Omega` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/Sha1Omega.lean) · 31 public theorems · 3 definitions · 1,149 lines

Over a number field $K$, the subgroup $\Sha^1_\omega(K, M) \le H^1_{\mathrm{cont}}(G_K, M)$ consists of cohomology classes whose restriction to the local absolute Galois group $G_{K_v}$ vanishes at all finite places $v$ of $K$ outside a finite exceptional set. On the local side, continuous quotients of the absolute Galois group of a nonarchimedean local field $F$ whose images have order prime to the residue characteristic kill wild inertia and factor through Iwasawa's metacyclic profinite group $\langle \sigma, \tau \mid \sigma \tau \sigma^{-1} = \tau^q \rangle$, becoming abelian and bicyclic whenever $q \equiv 1 \pmod{n}$ (in particular when $\mu_n \subseteq F^\times$).

**Main declarations**

- `TauCeti.pullbackDistribMulAction`, `TauCeti.pullbackContinuousSMul`, `TauCeti.localCohomologyRes`, `TauCeti.localCohomologyRes_mk`, `TauCeti.localCohomologyRes_eq_zero_iff`, `TauCeti.localCohomologyRes_eq_zero_iff_of_bijective`, `TauCeti.kummerCoeffBaseChange_bijective`: pullback Galois action, local restriction of degree-$1$ continuous cohomology at finite places of a number field, its embedding-independence for vanishing, and Kummer coefficient base-change bijectivity.
- `TauCeti.sha1Omega`, `TauCeti.sha1Omega_def`, `TauCeti.mem_sha1Omega_iff`, `TauCeti.mem_sha1Omega_iff_exists`, `TauCeti.mem_sha1Omega_kummerCoeff_iff`, `TauCeti.kummerMap_mem_sha1Omega_iff`: the almost-everywhere locally trivial cohomology subgroup $\Sha^1_\omega(K, M)$ and its local-global Kummer criterion.
- `TauCeti.continuousMonoidHom_eq_one_of_locallyTrivial_almostEverywhere`, `TauCeti.continuousMonoidHom_eq_one_of_forall_locallyTrivial_almostEverywhere`: Chebotarev local-global triviality for continuous homomorphisms into discrete groups.
- `TauCeti.sha1Omega_eq_bot_of_trivialAction`, `TauCeti.subsingleton_sha1Omega_of_trivialAction`, `TauCeti.sha1Omega_addMonoidHom_kummerCoeff_eq_bot`, `TauCeti.sha1Omega_internalHom_kummerCoeff_eq_bot`: vanishing of $\Sha^1_\omega(K, M)$ for trivial Galois actions and cyclotomic Cartier duals.
- `TauCeti.nontrivial_H1_rat_zmodTwo`, `TauCeti.sha1Omega_rat_zmodTwo_eq_bot`, `TauCeti.sixteen_kummerClass_mem_sha1Omega`, `TauCeti.sixteen_kummerClass_ne_zero`, `TauCeti.nontrivial_sha1Omega_rat_kummerCoeff_eight`: non-vacuity and sharpness witnesses over $\mathbb{Q}$, including the Grunwald--Wang class $[16] \in \Sha^1_\omega(\mathbb{Q}, \mu_8)$.
- `TauCeti.continuousMonoidHom_eq_one_on_wildInertiaSubgroup`, `TauCeti.exists_iwasawaGroup_hom_range_eq`, `TauCeti.natCard_residueField_modEq_one_of_isPrimitiveRoot`, `TauCeti.exists_comm_closure_pair_range_eq_of_isNonarchimedeanLocalField`, `TauCeti.exists_comm_closure_pair_range_eq_of_isPrimitiveRoot`, `TauCeti.isMulCommutative_range_of_isNonarchimedeanLocalField`: tame factorization through `TauCeti.IwasawaGroup` and bicyclic commutativity of prime-to-$p$ local Galois images.
- `TauCeti.mul_comm_of_mem_closure_pair`, `TauCeti.alternatingMap_eq_zero_of_comm_of_closure_pair`, `TauCeti.alternatingMap_eq_zero_on_span_pair`, `TauCeti.alternatingMap_eq_zero_of_tameBicyclic`: vanishing of alternating $2$-forms on commuting bicyclic images.

**Literature-linked results**

- *theorem, close match* — Sha^1_ω(K, M) kernel of almost-everywhere local restriction, Wang's degree-8 Z/8Z witness Sha^1_ω(Q, μ_8) ≠ 0, Iwasawa metacyclic tame Galois quotients over nonarchimedean local fields, and vanishing of alternating pairings on tame bicyclic quotients. (8 declarations; Neukirch, Schmidt & Wingberg 2008; Serre 1968)

**Sources**: [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Cassels 1986](https://doi.org/10.1017/cbo9781139171885), *Local Fields*


### Normal Subgroup Reduction, Direct Products, and Twisting in Nonabelian Cohomology

`PaperLib.FieldTheory.GaloisCohomology.SubgroupReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/GaloisCohomology/SubgroupReduction.lean) · 47 public theorems · 16 definitions · 1,187 lines

This module develops structural reduction tools for continuous nonabelian first cohomology `TauCeti.NonabelianH1`:

1. **Subgroup and normal quotient actions**: For a topological group `Γ` acting continuously by group automorphisms on a topological group `A`, any `Γ`-stable subgroup `H ≤ A` inherits a continuous `MulDistribMulAction Γ H` (`subgroupMulDistribMulAction`, `subgroupContinuousSMul`) and induces `subgroupInclMap : NonabelianH1 Γ H → NonabelianH1 Γ A`. Likewise, any `Γ`-stable normal subgroup `N ≤ A` induces `quotientMulDistribMulAction : MulDistribMulAction Γ (A ⧸ N)` and, for any topology on `A ⧸ N` making `QuotientGroup.mk' N` continuous, `quotientMkContinuousMonoidHom : A →ₜ* (A ⧸ N)` and `quotientMap : NonabelianH1 Γ A → NonabelianH1 Γ (A ⧸ N)`.
2. **Normal subgroup reduction**: For `Γ`-stable subgroups `N ≤ H ≤ A` with `N` normal, a cohomology class in `NonabelianH1 Γ A` lies in the image of `NonabelianH1 Γ H` if and only if its image in `NonabelianH1 Γ (A ⧸ N)` lies in the image of `NonabelianH1 Γ (H.map (QuotientGroup.mk' N))` (`mem_range_subgroupInclMap_iff_quotientMap`).
3. **Direct-product preservation**: Pointed bijection `prodEquiv : NonabelianH1 Γ (A₁ × A₂) ≃ NonabelianH1 Γ A₁ × NonabelianH1 Γ A₂` and compatibility with product subgroups `H₁.prod H₂` (`mem_range_subgroupInclMap_prod_iff`).
4. **Cocycle twisting**: For a continuous `1`-cocycle `f : Cocycle Γ A`, the twisted `Γ`-group `Twisted f` with action `γ • x = f γ * (γ • x) * (f γ)⁻¹` gives canonical bijections `twistedCocycleEquiv f : Cocycle Γ (Twisted f) ≃ Cocycle Γ A` and `twistedH1Equiv f : NonabelianH1 Γ (Twisted f) ≃ NonabelianH1 Γ A` sending `1` to `mk f`, compatible with subgroup reduction (`mem_range_subgroupInclMap_twistedSubgroup_iff`).
5. **Active `[Nontrivial]` witnesses**: Positive reduction and negative obstruction witnesses for `Multiplicative (ZMod 2)` acting trivially on `Equiv.Perm (Fin 4)` with normal subgroup `alternatingGroup (Fin 4)`.

**Main declarations**

- `TauCeti.NonabelianH1.subgroupMulDistribMulAction`, `TauCeti.NonabelianH1.subgroupContinuousSMul`, `TauCeti.NonabelianH1.subgroupInclMap`, `TauCeti.NonabelianH1.mem_range_subgroupInclMap_iff`.
- `TauCeti.NonabelianH1.quotientMulDistribMulAction`, `TauCeti.NonabelianH1.quotientContinuousSMul`, `TauCeti.NonabelianH1.quotientMkContinuousMonoidHom`, `TauCeti.NonabelianH1.quotientMap`.
- `TauCeti.NonabelianH1.mem_range_subgroupInclMap_iff_quotientMap`.
- `TauCeti.NonabelianH1.prodCocycleEquiv`, `TauCeti.NonabelianH1.prodEquiv`, `TauCeti.NonabelianH1.mem_range_subgroupInclMap_prod_iff`.
- `TauCeti.NonabelianH1.Twisted`, `TauCeti.NonabelianH1.twistedCocycleEquiv`, `TauCeti.NonabelianH1.twistedH1Equiv`, `TauCeti.NonabelianH1.twistedSubgroup`, `TauCeti.NonabelianH1.mem_range_subgroupInclMap_twistedSubgroup_iff`.

**Literature-linked results**

- *theorem, exact match* — Exactness of H^1(Γ, H) -> H^1(Γ, A) -> H^1(Γ, A/N) (for N ≤ H normal), product preservation, and twisting bijection H^1(Γ, A^c) ≃ H^1(Γ, A). (7 declarations; Serre 1997; Gille & Szamuely 2006)

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Giraud 1971](https://mathscinet.ams.org/mathscinet-getitem?mr=MR344253), *Cohomologie non abelienne*


