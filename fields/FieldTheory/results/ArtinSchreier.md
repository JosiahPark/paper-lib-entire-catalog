# Artin Schreier

Area `PaperLib.FieldTheory.ArtinSchreier` of DeepMind's PaperLib: 6 modules, 247 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveHilbert90Witt/ArtinSchreierCorrespondence` | 56 | Additive Hilbert's Theorem 90 and the Artin–Schreier Correspondence |
| `CompanionTrace` | 1 | Trace of Powers in Generalized Artin–Schreier Extensions |
| `GaloisTraceInterop/AdditiveHilbert90Classification` | 58 | Additive Hilbert's Theorem 90, Cyclic `p`-Extensions, and Artin–Schreier Duality |
| `SchmidWittPairingCyclic/SchmidWittDuality` | 10 | Schmid–Witt Residue Symbol Pairing over `k⸨X⸩` and Cyclic `p^n`-Tower Witnesses |
| `SchmidWittPairingCyclic/WittCyclicDuality` | 68 | Artin–Schreier–Witt Cyclic `p^n`-Extensions and Pontryagin Duality |
| `WittVectorCyclicPnTheory/WittFrobeniusDuality` | 54 | Artin–Schreier–Witt Theory, Cyclic `p^n`-Extension Duality, and Characteristic-`p` `cd_p ≤ 1` |

### Additive Hilbert's Theorem 90 and the Artin–Schreier Correspondence

`PaperLib.FieldTheory.ArtinSchreier.AdditiveHilbert90Witt.ArtinSchreierCorrespondence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/ArtinSchreier/AdditiveHilbert90Witt/ArtinSchreierCorrespondence.lean) · 56 public theorems · 15 definitions · 1,419 lines

Core Artin–Schreier theory in prime characteristic `p` under standard Lean axioms, built directly on `ExpChar.artinSchreierHom` (`PaperLib.Algebra.CharP.ArtinSchreier`), `Polynomial.artinSchreierPoly` (`PaperLib.AlgebraicGeometry.FiniteEtale.ArtinSchreier.Algebra`), `TauCeti.FieldTheory.ArtinSchreier.Basic`, and `Mathlib`:

1. **Operator kernel, `(ZMod p)`-linearity, and cokernel**: `(ZMod p)`-linear map `artinSchreierHomLinearMap` of `ExpChar.artinSchreierHom`, `ker ℘ ≃+ ZMod p` (`artinSchreierHomKerEquivZMod`), and the `(ZMod p)`-vector space `ArtinSchreierCoker K p`.
2. **Polynomial dichotomy & cyclic Galois action**: `Polynomial.artinSchreierPoly p a` (`X ^ p - X - C a`) is exclusively irreducible (cyclic degree-`p` Galois) or splits completely over `K` (`a ∈ (ExpChar.artinSchreierHom K p).range`).
3. **Additive Hilbert's Theorem 90**: `Algebra.trace K L β = 0 ↔ ∃ γ, β = σ γ - γ` for finite cyclic Galois `L / K`, and cyclic degree-`p` Artin–Schreier classification.
4. **Perfect pairing & correspondence**: `Gal(L/K) × W → ZMod p`, `Gal ≃* Multiplicative (Dual W)`, `[K(℘⁻¹(W)) : K] = p ^ dim W`, `elemAbelianPOrderIso`, and witnesses over `ZMod 2`, `ZMod 3`, and degree-`4` cyclic `𝔽₁₆ / 𝔽₂`.

**Public declarations** (extracted from source; the module docstring lists none)

`artinSchreierHom_zmodCast_mul`, `artinSchreierHomLinearMap`, `artinSchreierHomLinearMap_def`, `artinSchreierHomLinearMap_apply`, `artinSchreierHom_ker_eq_primeField`, `artinSchreierHom_mem_ker_iff`, `artinSchreierHom_eq_iff`, `artinSchreierHomKerEquivZMod`, `artinSchreierHomKerEquivZMod_symm_apply`, `zmodCast_artinSchreierHomKerEquivZMod`, `artinSchreierHom_natCard_ker`, `ArtinSchreierCoker`, `artinSchreierCoker_def`, `artinSchreierCokerMk`, `artinSchreierCokerMk_def`, `artinSchreierCokerMk_surjective`, `artinSchreierCokerMk_eq_zero_iff`, `artinSchreierCokerMk_eq_iff`, `artinSchreierCokerMk_zmodCast_mul`, `artinSchreierPoly_splits_iff`, `artinSchreierPoly_irred_iff`, `artinSchreierPoly_irred_or_splits`, `artinSchreierPoly_adjoin_cyclicGalois`, `artinSchreierPolyAdjoinGalEquiv`, `artinSchreierPolyAdjoinGalEquiv_symm_apply_gen`, `artinSchreierPoly_adjoinRoot_cyclicGalois`, `artinSchreierPolyAdjoinRootGalEquiv`, `artinSchreierPolyAdjoinRootGalEquiv_symm_apply_root`, `additiveHilbert90_cyclicTraceZero`, `additiveHilbert90_cyclicP_artinSchreierClassification`, `additiveHilbert90_cyclicP_iff_exists_artinSchreierGen`, `artinSchreierHasRootsIn`, `artinSchreierHasRootsIn_iff`, `artinSchreierHasRootsIn_forall_rep`, `artinSchreierPairing_indep`, `artinSchreierPairing`, `artinSchreierPairing_spec`, `artinSchreierPairing_eq_of_apply`, `artinSchreierPairing_one`, `artinSchreierPairing_mul` …

**Literature-linked results**

- *theorem, exact match* — Artin–Schreier polynomial dichotomy: X^p - X - a is either irreducible and separable or splits completely over K. (3 declarations; Lang 2002)
- *theorem, exact match* — Additive Hilbert's Theorem 90 for finite cyclic Galois extensions and classification of cyclic degree-p extensions in characteristic p. (3 declarations; Lang 2002)
- *theorem, close match* — Artin–Schreier perfect pairing and order-preserving Galois correspondence for finite elementary abelian p-extensions. (4 declarations; Lang 2002; Bourbaki 1990)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Trace of Powers in Generalized Artin–Schreier Extensions

`PaperLib.FieldTheory.ArtinSchreier.CompanionTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/ArtinSchreier/CompanionTrace.lean) · 1 public theorems · 0 definitions · 199 lines

This module computes the algebra trace of powers `u ^ s` (`0 ≤ s < Q`) for a commutative `F₀`-algebra `K` admitting a power basis `1, u, …, u ^ (Q - 1)` whose generator `u` satisfies the generalized Artin–Schreier relation `u ^ Q = (-a) • u + algebraMap F₀ K b` with `Q > 1` and `(Q : F₀) = 0`.

**Main results**

- `PaperLib.FieldTheory.trace_pow_artinSchreier_eq`: for `0 ≤ s < Q`, `Algebra.trace F₀ K (u ^ s) = if s = Q - 1 then a else 0`.

**Literature-linked results**

- *theorem, close match* — Trace of powers u^s (0 ≤ s &lt; Q) in a power-basis extension satisfying u^Q = (-a)·u + b when Q = 0 in the base ring: Tr(u^(Q-1)) = a and Tr(u^s) = 0 for s &lt; Q - 1. (1 declaration; Lang 2002; Stichtenoth 2009)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Stichtenoth 2009](https://doi.org/10.1007/978-3-540-76878-4), *Algebraic Function Fields and Codes*


### Additive Hilbert's Theorem 90, Cyclic `p`-Extensions, and Artin–Schreier Duality

`PaperLib.FieldTheory.ArtinSchreier.GaloisTraceInterop.AdditiveHilbert90Classification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/ArtinSchreier/GaloisTraceInterop/AdditiveHilbert90Classification.lean) · 58 public theorems · 8 definitions · 1,452 lines

This module bridges `TauCeti.FieldTheory.ArtinSchreier.Basic`, `TauCeti.FieldTheory.ArtinSchreier.Additive`, `PaperLib.Algebra.CharP.ArtinSchreier`, and `PaperLib.FieldTheory.Galois.ArtinSchreier` to establish five pillars of Artin–Schreier Galois theory:

1. **Prime-field kernel of `℘(x) = x ^ p - x` and additive-polynomial bridge**: identifies `(ExpChar.artinSchreierHom K p).ker` with the prime additive subgroup `primeFieldAddSubgroup K p = (ZMod.castHom dvd_rfl K).range.toAddSubgroup`, packages the additive equivalence `artinSchreierKerAddEquivZMod : ker ≃+ ZMod p`, computes `(primeFieldAddSubgroup K p).additivePolynomial = X ^ p - X`, and bridges `AddSubgroup.artinSchreierTranslationHom` with `TauCeti.ArtinSchreier.translationHom`.
2. **Irreducible-vs-completely-split dichotomy for `X ^ p - X - a`**: equivalences between splitting, membership in `(ExpChar.artinSchreierHom K p).range`, existence of a root in `K`, irreducibility, and non-vanishing in `Field.ArtinSchreierCoker K p`, culminating in the exclusive dichotomy `artinSchreierPoly_irred_or_splits_bridge`.
3. **Additive Hilbert's Theorem 90 and cyclic `p`-extension classification**: defines `galDiffLinearMap K L σ : L →ₗ[K] L` (`x ↦ σ x - x`), proves `additiveHilbert90_cyclic` for arbitrary finite cyclic Galois extensions in any characteristic via `IsGalois.exists_normalBasis_trace_eq_one`, establishes exactness `additiveHilbert90_cyclicP_exact` for cyclic degree-`p` extensions in characteristic `p`, and classifies degree-`p` Galois extensions and `Multiplicative (ZMod p)`-Galois extensions as Artin–Schreier extensions (`exists_artinSchreier_gen_of_finrank_eq_prime`, `exists_artinSchreier_gen_of_gal_equiv_zmod`).
4. **Artin–Schreier duality**: defines `IsFiniteElemAbelianPExt K Ω p E`, `artinSchreierField K Ω p W`, and `artinSchreierSubspace K Ω p E`, and constructs the order isomorphism `elementaryAbelianPSubgroupsBijection` between finite-dimensional `(ZMod p)`-subspaces of `Field.ArtinSchreierCoker K p` and finite elementary abelian `p`-extensions of `K` inside a separably closed field `Ω`, together with degree (`p ^ dim W`) and Galois-group (`Fin (dim W) → Multiplicative (ZMod p)`) identifications.
5. **Non-vacuity witnesses**: explicit positive and negative witnesses for `IsFiniteElemAbelianPExt` over `ZMod 2` (including `⊥`, a degree-`2` Artin–Schreier extension in `AlgebraicClosure (ZMod 2)`, and failure of exponent `2` on `GaloisField 2 4`) and the dichotomy witness over `ZMod 2`.

**Main declarations**

- `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierOp_addMonoidHom_ker_eq_zmodP`, `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierKerAddEquivZMod`, `PaperLib.FieldTheory.ArtinSchreierInterop.primeFieldAddSubgroup`, `PaperLib.FieldTheory.ArtinSchreierInterop.additivePolynomial_primeFieldAddSubgroup`, `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierTranslationHom_primeField_eq`
- `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierPoly_splits_iff_mem_range`, `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierPoly_irred_iff_notMem_range`, `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierPoly_irred_or_splits_bridge`
- `PaperLib.FieldTheory.ArtinSchreierInterop.galDiffLinearMap`, `PaperLib.FieldTheory.ArtinSchreierInterop.additiveHilbert90_cyclic`, `PaperLib.FieldTheory.ArtinSchreierInterop.additiveHilbert90_cyclicP_exact`, `PaperLib.FieldTheory.ArtinSchreierInterop.exists_artinSchreier_gen_of_finrank_eq_prime`, `PaperLib.FieldTheory.ArtinSchreierInterop.exists_artinSchreier_gen_of_gal_equiv_zmod`
- `PaperLib.FieldTheory.ArtinSchreierInterop.IsFiniteElemAbelianPExt`, `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierField`, `PaperLib.FieldTheory.ArtinSchreierInterop.artinSchreierSubspace`, `PaperLib.FieldTheory.ArtinSchreierInterop.elementaryAbelianPSubgroupsBijection`, `PaperLib.FieldTheory.ArtinSchreierInterop.finrank_elementaryAbelianPSubgroupsBijection`, `PaperLib.FieldTheory.ArtinSchreierInterop.gal_elementaryAbelianPSubgroupsBijection`
- `PaperLib.FieldTheory.ArtinSchreierInterop.isFiniteElemAbelianPExt_bot_zmod_two`, `PaperLib.FieldTheory.ArtinSchreierInterop.exists_nontrivial_isFiniteElemAbelianPExt_zmod_two`, `PaperLib.FieldTheory.ArtinSchreierInterop.not_isFiniteElemAbelianPExt_galoisField_two_four`

**Literature-linked results**

- *theorem, exact match* — Additive Hilbert 90 exact sequence and Artin–Schreier classification of cyclic degree-p Galois extensions. (5 declarations; Lang 2002)
- *theorem, close match* — Order-isomorphic bijection between finite 𝔽_p-subspaces of K/℘(K) and finite elementary abelian p-extensions. (2 declarations; Lang 2002; Bourbaki 1990)

**Sources**: [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; Bourbaki 1990, *Algebra. II. Chapters 4--7*


### Schmid–Witt Residue Symbol Pairing over `k⸨X⸩` and Cyclic `p^n`-Tower Witnesses

`PaperLib.FieldTheory.ArtinSchreier.SchmidWittPairingCyclic.SchmidWittDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/ArtinSchreier/SchmidWittPairingCyclic/SchmidWittDuality.lean) · 10 public theorems · 13 definitions · 1,400 lines

The Schmid–Witt residue symbol pairing `[·, ·)_n : W_n(k⸨X⸩)/℘ W_n(k⸨X⸩) × k⸨X⸩ˣ → ℤ/p^nℤ` over finite-residue Laurent series fields `k⸨X⸩` of characteristic `p`, its compatibility with truncation, Frobenius, Verschiebung, length-1 Artin–Schreier residues, unramified and Teichmüller evaluations, and unconditional non-vacuity witnesses attaining exact order `p ^ n`. All results use standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`schmidWittSymbol`, `schmidWittRes`, `schmidWittRes_add_left`, `schmidWittRes_mul_right`, `schmidWittRes_cokerTruncate`, `schmidWittRes_cokerVerschiebung`, `schmidWittRes_lengthOne`, `schmidWittRes_unramified`, `schmidWittRes_aswPrimeHom`, `schmidWittRes_teichmuller_self`, `schmidWittRes_zmod_invX_oneSubX`, `wittField_nonVacuous_exactOrder`

**Literature-linked results**

- *theorem, close match* — Schmid–Witt residue symbol pairing W_n(k((X)))/℘W_n(k((X))) × k((X))ˣ → ℤ/p^nℤ and its length-1 residue, unramified vanishing, and Teichmüller self-annihilation properties. (5 declarations; Schmid 1937; Witt 1937)

**Sources**: Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic number theory*; [Schmid 1937](https://doi.org/10.1515/crll.1937.176.161), *Zur Arithmetik der zyklischen p-Körper.*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad pn. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p.*


### Artin–Schreier–Witt Cyclic `p^n`-Extensions and Pontryagin Duality

`PaperLib.FieldTheory.ArtinSchreier.SchmidWittPairingCyclic.WittCyclicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/ArtinSchreier/SchmidWittPairingCyclic/WittCyclicDuality.lean) · 68 public theorems · 28 definitions · 1,402 lines

Cyclic `ℤ/p^nℤ`-Artin–Schreier–Witt theory over fields of prime characteristic `p`: exactness of `0 → W_n(𝔽_p) → W_n(K) --(F - 1)--> W_n(K)`, additive Hilbert 90, Pontryagin duality for continuous Galois characters into `ZMod (p ^ n)`, and the cyclic `p^n`-tower subfield correspondence, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`aswFrobMinusId`, `aswFrobMinusId_def`, `aswFrobMinusId_apply`, `aswFpInclusion`, `aswFpInclusion_def`, `aswPrimeHom`, `aswPrimeHom_def`, `aswPrimeHom_apply`, `aswFpInclusion_eq_comp`, `aswPrimeHom_injective`, `aswFpInclusion_injective`, `map_aswPrimeHom`, `truncate_aswPrimeHom`, `frobeniusEnd_aswPrimeHom`, `ker_aswFrobMinusId_eq_range_aswPrimeHom`, `exact_aswPrimeHom_aswFrobMinusId`, `truncate_aswFrobMinusId`, `map_aswFrobMinusId`, `aswFrobMinusId_verschiebung`, `aswFrobMinusId_verschiebungIterate`, `aswFrobMinusId_surjective_of_isSepClosed`, `artinSchreierWittFrobMinusId_exactFpKernel`, `AswCoker`, `aswCoker_def`, `truncatedWittVector_charP_pow`, `aswCokerMk`, `aswCokerMk_def`, `aswCokerMk_surjective`, `aswCokerMk_eq_zero_iff`, `aswCokerMk_eq_iff`, `zmodPowMulP`, `zmodPowMulP_def`, `zmodPowMulP_injective`, `verschiebung_aswPrimeHom`, `cokerTruncate`, `cokerTruncate_mk`, `cokerTruncate_surjective`, `cokerTruncate_rfl`, `cokerTruncate_comp`, `cokerVerschiebung` …

**Literature-linked results**

- *theorem, close match* — Witt's Artin–Schreier–Witt exact sequence 0 → W_n(𝔽_p) → W_n(K) → W_n(K), Witt additive Hilbert 90, Pontryagin duality for continuous ℤ/p^nℤ Galois characters, and the cyclic p^n-tower correspondence. (9 declarations; Witt 1937)

**Sources**: Serre 1968, *Corps locaux*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad pn. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p.*


### Artin–Schreier–Witt Theory, Cyclic `p^n`-Extension Duality, and Characteristic-`p` `cd_p ≤ 1`

`PaperLib.FieldTheory.ArtinSchreier.WittVectorCyclicPnTheory.WittFrobeniusDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/FieldTheory/ArtinSchreier/WittVectorCyclicPnTheory/WittFrobeniusDuality.lean) · 54 public theorems · 18 definitions · 1,398 lines

Over a field `K` of prime characteristic `p`, the truncated Witt-vector Artin–Schreier–Witt operator `wp_n(x) = F_n(x) - x` fits into an `AbsoluteGaloisGroup K`-equivariant short exact sequence `0 → ZMod (p ^ n) → W_n(K^sep) → W_n(K^sep) → 0` of discrete Galois modules. Combined with all-degree continuous additive vanishing for `W_n(K^sep)` (proved by induction on `n` via the Verschiebung–truncation tower `0 → W_1(K^sep) → W_{n+1}(K^sep) → W_n(K^sep) → 0`), this establishes:

1. `PaperLib.FieldTheory.BlumCasusWitt.wittArtinSchreierOp_additiveExact_frobSubId`: short exactness and Galois equivariance of `0 → ZMod (p ^ n) → W_n(K^sep) →[F_n - id] W_n(K^sep) → 0` with `W_n(ZMod p) ≃+* ZMod (p ^ n)`.
2. `PaperLib.FieldTheory.BlumCasusWitt.artinSchreierWitt_cyclicPn_pontryaginDual`: all-degree Witt additive Hilbert 90, the `ZMod (p ^ n)`-linear isomorphisms `W_n(K) / wp_n(W_n(K)) ≃ₗ H¹(G_K, ZMod (p ^ n)) ≃ₗ Hom_cont(G_K, ZMod (p ^ n))`, and the cyclic degree-`p^n` Galois extension classification.
3. `PaperLib.FieldTheory.BlumCasusWitt.charP_cohomologicalPDimension_atMostOne`: vanishing of `H²(G_K, ZMod (p ^ n))` for all `n : ℕ`, vanishing of `H^{q+2}(G_K, 𝔽_p)`, and `cd_p(G_K) ≤ 1`.
4. Explicit length-`2` Witt addition and Artin–Schreier–Witt coordinate formulas (`truncatedWittVector_add_coeff_one`, `artinSchreierWitt_lengthTwo_iff`, `truncatedWittVector_charTwo_add_coeff_one`, `artinSchreierWitt_charTwo_lengthTwo_iff`) together with concrete witnesses on `ZMod p` and `SeparableClosure (ZMod p)`.

**Public declarations** (extracted from source; the module docstring lists none)

`wittArtinSchreierOp`, `wittArtinSchreierOp_def`, `wittArtinSchreierOp_apply`, `map_wittArtinSchreierOp`, `primeWittInclusion`, `primeWittInclusion_injective`, `ArtinSchreierWittQuotient`, `artinSchreierWittQuotientMk`, `artinSchreierWittQuotientMk_surjective`, `artinSchreierWittQuotientMk_eq_zero_iff`, `exact_primeWittInclusion_wittArtinSchreierOp`, `wittArtinSchreierOp_zmod_eq_zero`, `artinSchreierWittQuotientZModLinearEquiv`, `wittArtinSchreierOp_surjective_of_isSepClosed`, `WittGaloisModule`, `WittGaloisModule.ext`, `WittGaloisModule.val_zero`, `WittGaloisModule.val_add`, `WittGaloisModule.val_neg`, `WittGaloisModule.val_sub`, `WittGaloisModule.equivTruncatedWitt`, `WittGaloisModule.equivTruncatedWitt_apply`, `WittGaloisModule.equivTruncatedWitt_symm_apply`, `WittGaloisModule.val_smul`, `wittPrimeIncl`, `val_wittPrimeIncl`, `smul_wittPrimeIncl`, `wittPrimeIncl_equivariant`, `wittPrimeIncl_injective`, `wittArtinSchreierSepEnd`, `val_wittArtinSchreierSepEnd`, `wittArtinSchreierSepEnd_equivariant`, `wittArtinSchreierSepEnd_surjective`, `wittArtinSchreierSequence_exact`, `wittArtinSchreierShortExact`, `wittArtinSchreierShortExact_incl`, `wittArtinSchreierShortExact_proj`, `wittArtinSchreierOp_additiveExact_frobSubId`, `wittGaloisModuleOneEquiv`, `subsingleton_continuousCohomology_succ_wittGaloisModule` …

**Literature-linked results**

- *theorem, close match* — Galois-equivariant truncated Artin–Schreier–Witt short exact sequence, all-degree continuous Witt additive Hilbert 90, and cyclic p^n Pontryagin duality W_n(K)/℘W_n(K) ≃ H¹(G_K, ℤ/p^nℤ). (3 declarations; Witt 1937; Neukirch, Schmidt & Wingberg 2008)
- *theorem, exact match* — Vanishing of H^{q+2}(G_K, 𝔽_p) and cohomological p-dimension bound cd_p(G_K) ≤ 1 for fields of characteristic p. (4 declarations; Serre 1997; Neukirch, Schmidt & Wingberg 2008)

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad pn. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p.*


