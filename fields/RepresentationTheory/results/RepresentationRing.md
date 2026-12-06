# Representation Ring

Area `PaperLib.RepresentationTheory.RepresentationRing` of DeepMind's PaperLib: 7 modules, 401 public theorems, 79 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Augmentation` | 78 | Augmentation, Contragredient Duality, Scalar Extension, and Adic Completion of $R_k(G)$ |
| `CharacterPairing` | 49 | Character Pairing, Frobenius Reciprocity, Orthogonality, and Artin–Brauer Ideals in $R_k(G)$ |
| `LambdaRing` | 22 | Exterior-Power λ-Structure and Adams Character Theorem on $R_k(G)$ |
| `Mackey` | 34 | Conjugation Invariance, Transitivity, and Mackey's Double-Coset Calculus in Representation Rings |
| `PreLambdaRing` | 60 | Pre-λ-Rings, Formal λ-Series, and Adams Operations |
| `PrimeSpectrum` | 77 | The Prime Spectrum of the Representation Ring and the Cyclotomic Galois Action |
| `SymmetricPower` | 81 | Symmetric-Power Operations, Exponential Adams Series, and Schur Projectors |

### Augmentation, Contragredient Duality, Scalar Extension, and Adic Completion of $R_k(G)$

`PaperLib.RepresentationTheory.RepresentationRing.Augmentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/Augmentation.lean) · 78 public theorems · 16 definitions · 957 lines

This module develops virtual dimension, the prime augmentation ideal, contragredient duality, scalar extension, and $I_k(G)$-adic completion on the representation ring $R_k(G)$ (`TauCeti.repRing k G`) of a monoid or group $G$ over a field $k$:

1. **Virtual dimension and canonical splitting**: $\varepsilon_{k, G} : R_k(G) \to+* \mathbb{Z}$ (`TauCeti.repRingRank`), prime kernel $I_k(G)$ (`TauCeti.repRingAugIdeal`) generated additively by $\widetilde{[V]} = [V] - \dim_k V$ (`TauCeti.repRingReducedOf`), characteristic zero of $R_k(G)$, $R_k(G) / I_k(G) \simeq+* \mathbb{Z}$ (`TauCeti.repRingQuotAugIdealRingEquiv`), $R_k(G) \simeq+ \mathbb{Z} \times I_k(G)$ (`TauCeti.repRingSplitAugEquiv`), character value at $1 \in G$, restriction/induction variance, subsingleton-monoid isomorphism (`TauCeti.repRingRankRingEquiv`), and nontriviality of $I_k(G)$ from linear characters.
2. **Contragredient involution (`TauCeti.repRingDual`)**: involutive ring automorphism $(-)^* : R_k(G) \simeq+* R_k(G)$ for a group $G$, preserving rank and $I_k(G)$, inverting group elements in characters, and commuting with `TauCeti.repRingRes` and `TauCeti.repRingInd`.
3. **Scalar extension (`TauCeti.repRingBaseChange`)**: $\mathrm{bc}_{k'/k} : R_k(G) \to+* R_{k'}(G)$, satisfying identity and tower laws, preserving rank and $I_k(G)$, intertwining characters via `algebraMap k k'`, commuting with `TauCeti.repRingRes`, `TauCeti.repRingDual`, and `TauCeti.repRingInd`, and injective for finite groups in characteristic zero.
4. **$I_k(G)$-adic completion and $C_2$ separation (`TauCeti.repRingAdicCompletion`, `TauCeti.toRepRingAdicCompletion`, `TauCeti.repRingAdicCompletionRingEquiv`, `TauCeti.repRingZModTwoSignReduced`)**: specialization of `RingHom.AdicCompletion` to `TauCeti.repRingRank k G` and explicit computation on $C_2 = \mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z})$ over $\mathbb{Q}$ proving $e^2 = -2e$, $I_{\mathbb{Q}}(C_2) = (e)$, $I_{\mathbb{Q}}(C_2)^{n+1} = ((-2)^n e)$, and $\ker(j_{\mathbb{Q}, C_2}) = 0$.

**Main declarations**

- `TauCeti.repRingRank`, `TauCeti.repRingAugIdeal`, `TauCeti.repRingReducedOf`, `TauCeti.instCharZeroRepRing`, `TauCeti.repRingQuotAugIdealRingEquiv`, `TauCeti.instIsPrimeRepRingAugIdeal`, `TauCeti.repRingSplitAugEquiv`, `TauCeti.repRingRankRingEquiv`
- `TauCeti.repRingDual`, `TauCeti.repRingBaseChange`, `TauCeti.repRingBaseChange_injective`
- `TauCeti.repRingAdicCompletion`, `TauCeti.toRepRingAdicCompletion`, `TauCeti.repRingAdicCompletionRingEquiv`, `TauCeti.repRingZModTwoSignChar`, `TauCeti.repRingZModTwoSignReduced`, `TauCeti.repRingAugIdeal_zmod_two_eq_span`, `TauCeti.repRingAugIdeal_zmod_two_pow_succ`, `TauCeti.ker_toRepRingAdicCompletion_zmod_two`

**Literature-linked results**

- *theorem, exact match* — Augmentation-ideal characterization and Hausdorffness (injectivity into the I-adic completion) for R(ℤ/2ℤ) (Atiyah-Segal completion perspective). (4 declarations; Atiyah 1961; Serre 1977)

**Sources**: [Atiyah 1961](https://doi.org/10.1007/bf02698718), *Characters and cohomology of finite groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*


### Character Pairing, Frobenius Reciprocity, Orthogonality, and Artin–Brauer Ideals in $R_k(G)$

`PaperLib.RepresentationTheory.RepresentationRing.CharacterPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/CharacterPairing.lean) · 49 public theorems · 3 definitions · 733 lines

This module develops the contragredient character pairing, Frobenius reciprocity, simple-class orthonormality, characteristic-zero positive-definite integrality and norm-one irreducibility, and family induction ideals (Artin and Brauer theorems) on the representation ring $R_k(G)$ (`TauCeti.repRing k G`):

1. **Class-function character map and contragredient pairing (`TauCeti.repRingToClassFunction`, `TauCeti.repRingPairing`)**: the additive homomorphism $\widetilde{\chi}_{k, G} : R_k(G) \to+ \mathrm{CF}_k(G)$ compatible with restriction (`ClassFunction.comap`), contragredient duality (`ClassFunction.invMap`), and scalar extension (`ClassFunction.map`), together with the biadditive normalized character pairing $\langle x, y \rangle_G = |G|^{-1} \sum_{g \in G} \chi_{k, G}(x)(g)\,\chi_{k, G}(y)(g^{-1})$ for finite groups $G$.
2. **Adjunctions, orthonormality, and characteristic-zero positivity (`TauCeti.repRingPairing_mul_left`, `TauCeti.repRingPairing_repRingInd_left`, `TauCeti.existsUnique_natCast_eq_repRingPairing_self`, `TauCeti.exists_simple_of_repRingPairing_self_eq_one`)**: symmetry, contragredient invariance, tensor-dual adjunction $\langle x z, y \rangle_G = \langle x, y z^* \rangle_G$, scalar-extension invariance, Frobenius reciprocity $\langle \mathrm{Ind}_S^G w, y \rangle_G = \langle w, \mathrm{Res}_S^G y \rangle_S$, intertwiner and invariant dimension formulas on object classes, orthonormality and $\mathbb{Z}$-linear independence of simple classes, and—over **arbitrary** fields of characteristic zero via `AlgebraicClosure k`—unique natural-number self-pairings, anisotropy $\langle x, x \rangle_G = 0 \iff x = 0$, nondegeneracy, and norm-one irreducibility.
3. **Subgroup-family induction ideals and Artin–Brauer theorems (`TauCeti.repRingFamilyIndIdeal`, `TauCeti.natCard_nsmul_mem_repRingFamilyIndIdeal_isCyclic`, `TauCeti.repRingFamilyIndIdeal_isElementary_eq_top`)**: the ideal $I_{\mathcal{F}}(G) = \bigsqcup_{S \in \mathcal{F}} \mathrm{im}(\mathrm{Ind}_S^G) \trianglelefteq R_k(G)$, exact bridge to `TauCeti.ClassFunction.indVirtualCharacters`, Artin's theorem $|G| \cdot x \in I_{\mathrm{cyc}}(G)$, Brauer's theorem $I_{\mathrm{elem}}(G) = \top$ and local character characterization, and unconditional separation $I_{\mathrm{cyc}}(V_4) \subsetneq \top = I_{\mathrm{elem}}(V_4)$ on the Klein four-group $V_4 = \mathrm{Multiplicative}(\mathbb{Z}/2\mathbb{Z} \times \mathbb{Z}/2\mathbb{Z})$ over every field $k$.

**Main declarations**

- `TauCeti.repRingToClassFunction`, `TauCeti.repRingPairing`: bundled class-function character map and biadditive contragredient pairing on `TauCeti.repRing k G`.
- `TauCeti.repRingPairing_mul_left`, `TauCeti.repRingPairing_repRingInd_left`, `TauCeti.repRingPairing_of_of_eq_finrank`, `TauCeti.repRingPairing_of_simple_orthonormal`, `TauCeti.linearIndependent_int_of_simple`: tensor-dual adjunction, Frobenius reciprocity, intertwiner dimension, simple orthonormality, and $\mathbb{Z}$-linear independence.
- `TauCeti.existsUnique_natCast_eq_repRingPairing_self`, `TauCeti.repRingPairing_self_eq_zero_iff`, `TauCeti.eq_zero_of_forall_repRingPairing_eq_zero`, `TauCeti.exists_simple_of_repRingPairing_self_eq_one`: characteristic-zero positivity and norm-one irreducibility over arbitrary characteristic-zero fields.
- `TauCeti.repRingFamilyIndIdeal`, `TauCeti.map_repRingCharacter_repRingFamilyIndIdeal`, `TauCeti.natCard_nsmul_mem_repRingFamilyIndIdeal_isCyclic`, `TauCeti.repRingFamilyIndIdeal_isElementary_eq_top`, `TauCeti.mem_range_repRingCharacter_iff_forall_isElementary`, `TauCeti.repRingFamilyIndIdeal_kleinFour_isCyclic_ne_top`, `TauCeti.repRingFamilyIndIdeal_kleinFour_isElementary_eq_top`: family induction ideals, Artin and Brauer induction theorems in $R_k(G)$, and Klein four-group separation.

**Literature-linked results**

- *theorem, exact match* — Frobenius reciprocity, Schur orthonormality in R_k(G), Artin's induction theorem (|G| · 1 in the cyclic induction ideal), Brauer's induction and characterization theorems (elementary induction ideal equals ⊤), and Klein-four strict separation. (7 declarations; Serre 1977; Isaacs 1976; Artin 1931)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Isaacs 1976](https://doi.org/10.1016/s0079-8169(08)x6037-4), *Character Theory of Finite Groups*; [Artin 1931](https://doi.org/10.1515/crll.1931.164.1), *Die gruppentheoretische Struktur der Diskriminanten algebraischer Zahlkörper.*


### Exterior-Power λ-Structure and Adams Character Theorem on $R_k(G)$

`PaperLib.RepresentationTheory.RepresentationRing.LambdaRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/LambdaRing.lean) · 22 public theorems · 13 definitions · 717 lines

Building on `PaperLib.RepresentationTheory.RepresentationRing.PreLambdaRing` and `PaperLib.RepresentationTheory.RepresentationRing.Augmentation`, this module establishes the equivariant Whitney sum isomorphism for exterior powers, the canonical exterior-power `PreLambdaRing` structure on `TauCeti.repRing k G`, the universal Adams character formula in arbitrary characteristic, and the characteristic-zero finite-group `IsAdamsLambdaRing` theorem:

1. **Equivariant Whitney sum isomorphism and principal-minor trace identity**: over any commutative ring $R$ and monoid $G$, `TauCeti.exteriorPower.directSumWedgeTensorEquiv` and `Representation.exteriorPowerProdEquiv` construct the $R[G]$-equivariant isomorphism $\bigoplus_{i = 0}^n \bigl(\bigwedge_R^i M \otimes_R \bigwedge_R^{n - i} N\bigr) \xrightarrow{\sim} \bigwedge_R^n(M \times N)$, and `LinearMap.coeff_reverse_charpoly_eq_sign_trace_exteriorPower` identifies the coefficients of $\det(I - t f)$ with signed exterior-power traces.
2. **Canonical `PreLambdaRing` structure on $R_k(G)$**: `FDRep.exteriorPower` descends via `TauCeti.SplitK0.lift` to the unique `PreLambdaRing (TauCeti.repRing k G)` with $\lambda^n([V]) = \bigl[\bigwedge_k^n V\bigr]$, satisfying dimension vanishing for $n > \dim_k V$, virtual-dimension binomial evaluation $\varepsilon_{k, G}(\lambda^n([V])) = \binom{\dim_k V}{n}$ (`TauCeti.repRingRank_lambda_of`), and naturality under `TauCeti.repRingRes` (`repRingRes_lambda`, `repRingRes_adamsOp`).
3. **Universal Adams character law and characteristic-zero Adams $\lambda$-ring theorem**: combining the pre-$\lambda$-ring Newton recurrence with Newton's matrix trace identities proves $\chi_{k, G}(\psi^n(x))(g) = \chi_{k, G}(x)(g^n)$ (`TauCeti.repRingCharacter_adamsOp_apply`) for every field $k$, monoid $G$, and $n \ge 1$. For a finite group $G$ in characteristic zero, character injectivity upgrades `TauCeti.repRing k G` to an `IsAdamsLambdaRing` with exponent laws $\psi^{|G|}(x) = \varepsilon_{k, G}(x) \cdot 1$ (`TauCeti.repRing_adamsOp_natCard`) and $\psi^{|G| + 1}(x) = x$ (`TauCeti.repRing_adamsOp_natCard_add_one`).

**Main declarations**

- `TauCeti.exteriorPower.directSumWedgeTensorEquiv`, `Representation.exteriorPowerProdEquiv`, `LinearMap.coeff_reverse_charpoly_eq_sign_trace_exteriorPower`
- `FDRep.exteriorPower`, `FDRep.finrank_exteriorPower`, `FDRep.exteriorPowerZeroIso`, `FDRep.exteriorPowerOneIso`, `FDRep.exteriorPowerMapIso`, `FDRep.exteriorPowerActionResIso`
- `TauCeti.repRing_exteriorPower_biprod`, `TauCeti.repRingLambdaLift`, `TauCeti.instPreLambdaRingRepRing`, `TauCeti.repRing_lambda_of`, `TauCeti.repRing_preLambdaRing_unique`, `TauCeti.repRing_lambda_of_eq_zero_of_finrank_lt`, `TauCeti.repRingRank_lambda_of`, `TauCeti.repRingRes_lambda`, `TauCeti.repRingRes_adamsOp`
- `TauCeti.repRingCharacter_adamsOp_apply`, `TauCeti.repRingCharacter_adamsOp_natCard_apply`, `TauCeti.instIsAdamsLambdaRingRepRing`, `TauCeti.repRing_adamsOp_natCard`, `TauCeti.repRing_adamsOp_natCard_add_one`, `TauCeti.isAdamsLambdaRing_repRing_rat_perm_fin_two`

**Literature-linked results**

- *theorem, exact match* — Characteristic-polynomial formula for exterior-power characters, uniqueness of the λ-structure on R_k(G), and the Adams character identity χ(ψ^n(x))(g) = χ(x)(g^n). (7 declarations; Atiyah & Tall 1969; Knutson 1973; Adams 1962; Serre 1977)

**Sources**: [Atiyah & Tall 1969](https://doi.org/10.1016/0040-9383(69)90015-9), *Group representations, λ-rings and the J-homomorphism*; [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; [Adams 1962](https://doi.org/10.2307/1970213), *Vector Fields on Spheres*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*


### Conjugation Invariance, Transitivity, and Mackey's Double-Coset Calculus in Representation Rings

`PaperLib.RepresentationTheory.RepresentationRing.Mackey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/Mackey.lean) · 34 public theorems · 10 definitions · 986 lines

Let `k` be an arbitrary field and `G` an arbitrary group. This module develops the characteristic-free calculus of restriction (`TauCeti.repRingRes`) and finite-index subgroup induction (`TauCeti.repRingInd`) on the split Grothendieck representation ring `TauCeti.repRing`:

1. **Inner conjugation, tower transitivity, and subgroup conjugation**: inner automorphisms act trivially on `repRing k G`, and `repRingInd` satisfies top-subgroup identity, subgroup congruence, tower transitivity along `K ≤ H ≤ G`, and `s H s⁻¹` conjugation invariance across arbitrary universes.
2. **Mackey summands and characteristic-free Mackey decomposition**: `repRingMackeySummand` is invariant across `(K, H)`-double-coset representatives, and `Res_K^G(Ind_H^G x)` decomposes over `K \ G / H` without characteristic or ambient-finiteness hypotheses, specializing to the normal-subgroup Clifford sum over `G ⧸ H`.
3. **Mackey tensor-product formula and non-normal `S₃` witness**: products `(Ind_H^G x) * (Ind_K^G y)` expand over `K \ G / H`, and the index-`3` transposition subgroup of `S₃` yields `|H \ S₃ / H| = 2` with `Res_H^{S₃}(Ind_H^{S₃} 1) = 1 + Ind_⊥^H 1` over any field.

**Main declarations**

- `TauCeti.repRingRes_conj`, `TauCeti.repRingRes_conj_apply`, `TauCeti.repRingRes_eq_of_isConjHom`: inner conjugation acts trivially on `repRing k G`.
- `TauCeti.repRingInd_top_repRingRes`, `TauCeti.repRingInd_top_one`, `TauCeti.repRingInd_congr`, `TauCeti.repRingInd_trans`, `TauCeti.repRingInd_map_subtype`, `TauCeti.indFDRepConjIso`, `TauCeti.repRingInd_conj`: top-subgroup identity, tower transitivity, and subgroup conjugation invariance of `repRingInd`.
- `TauCeti.repRingMackeySummand`, `TauCeti.repRingMackeySummand_eq_of_doubleCoset_eq`, `TauCeti.repRingRes_repRingInd_mackey`, `TauCeti.repRingRes_repRingInd_of_normal`: Mackey summand homomorphism, double-coset invariance, characteristic-free Mackey decomposition, and Clifford specialization.
- `TauCeti.mackeyAmbientToH`, `TauCeti.repRingInd_mul_repRingInd`, `TauCeti.symThreeTranspositionSubgroup`, `TauCeti.repRingRes_repRingInd_symThreeTransposition_one`: Mackey tensor-product formula and non-normal `S₃` witness.

**Literature-linked results**

- *theorem, exact match* — Characteristic-free Mackey double-coset formula Res_K^G Ind_H^G x = ∑_{K s H} Ind_{K ∩ s H s⁻¹}^K Res(c_s x), normal-subgroup Clifford sum, and product formula for induced virtual representations. (5 declarations; Mackey 1951; Dress 1973; Serre 1977)

**Sources**: [Mackey 1951](https://doi.org/10.2307/2372309), *On Induced Representations of Groups*; [Dress 1973](https://doi.org/10.1007/bfb0073727), *Contributions to the theory of induced representations*; [Bouc 2010](https://doi.org/10.1007/978-3-642-11297-3), *Biset Functors for Finite Groups*; [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; Curtis & Reiner 1981, *Methods of Representation Theory, Vol. I*


### Pre-λ-Rings, Formal λ-Series, and Adams Operations

`PaperLib.RepresentationTheory.RepresentationRing.PreLambdaRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/PreLambdaRing.lean) · 60 public theorems · 15 definitions · 630 lines

This module develops the universal formal-power-series calculus of pre-$\lambda$-rings and Adams operations over arbitrary commutative rings:

1. **Pre-$\lambda$-rings and exponential $\lambda$-series**: `PreLambdaRing` equips a commutative ring $R$ with operations $\lambda^n : R \to R$ satisfying $\lambda^0(x) = 1$, $\lambda^1(x) = x$, and $\lambda^n(x + y) = \sum_{i + j = n} \lambda^i(x)\lambda^j(y)$. The total and signed generating series `lambdaSeries` ($\lambda_t(x)$) and `signedLambdaSeries` ($\tilde{\lambda}_t(x)$) have constant term $1$ and lift to explicit units `lambdaUnits` and `signedLambdaUnits` in $R[[t]]^\times$, defining the additive-to-multiplicative homomorphism `lambdaUnitsAddHom`.
2. **Adams power-sum series and Newton recurrence**: the logarithmic derivative $\Psi_t(x) = -t \bigl(\frac{d}{dt}\tilde{\lambda}_t(x)\bigr)\tilde{\lambda}_t(x)^{-1}$ (`adamsSeries`) defines additive Adams operations $\psi^n : R \to R$ (`adamsOp`, `adamsAddHom`) via `PowerSeries.derivative.leibniz`, satisfying Newton's recurrence `sum_signed_lambda_mul_adamsOp`, explicit recurrences `adamsOp_succ_eq` and `adamsOp_eq_of_pos`, low-degree formulas ($\psi^1, \psi^2, \psi^3$), the line-element power formula `adamsOp_eq_pow_of_lambda_eq_zero`, and ring-homomorphism naturality `map_adamsOp_of_map_lambda`.
3. **Adams $\lambda$-rings and separation witness**: `IsAdamsLambdaRing` axiomatizes unitality, multiplicativity, and composition of $\psi^n$ ($n \ge 1$), packaging each $\psi^n$ into a ring endomorphism `adamsRingHom : R →+* R`, and `QuadLambdaInt` ($\lambda_t^{\mathrm{quad}}(m) = (1 + t + t^2)^m \in \mathbb{Z}[[t]]^\times$) separates `PreLambdaRing` from `IsAdamsLambdaRing` on a nontrivial commutative ring ($\psi^2(1) = -1 \ne 1$).

**Main declarations**

- `PreLambdaRing`, `PreLambdaRing.lambdaSeries`, `PreLambdaRing.signedLambdaSeries`, `PreLambdaRing.lambdaUnits`, `PreLambdaRing.signedLambdaUnits`, `PreLambdaRing.lambdaUnitsAddHom`
- `PreLambdaRing.adamsSeries`, `PreLambdaRing.adamsOp`, `PreLambdaRing.adamsAddHom`, `PreLambdaRing.sum_signed_lambda_mul_adamsOp`, `PreLambdaRing.adamsOp_succ_eq`, `PreLambdaRing.adamsOp_eq_pow_of_lambda_eq_zero`, `PreLambdaRing.map_adamsOp_of_map_lambda`
- `IsAdamsLambdaRing`, `isAdamsLambdaRing_iff`, `PreLambdaRing.adamsRingHom`, `QuadLambdaInt`, `QuadLambdaInt.adamsOp_two_one`, `QuadLambdaInt.not_isAdamsLambdaRing`

**Literature-linked results**

- *theorem, exact match* — Exponential additivity λ_t(x + y) = λ_t(x) λ_t(y), multiplicativity and composition laws for Adams operations, and separation between pre-λ-rings and λ-rings. (4 declarations; Knutson 1973; Atiyah & Tall 1969; Yau 2010)

**Sources**: [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; [Atiyah & Tall 1969](https://doi.org/10.1016/0040-9383(69)90015-9), *Group representations, λ-rings and the J-homomorphism*; [Yau 2010](https://doi.org/10.1142/7664), *Lambda-Rings*; [Adams 1962](https://doi.org/10.2307/1970213), *Vector Fields on Spheres*


### The Prime Spectrum of the Representation Ring and the Cyclotomic Galois Action

`PaperLib.RepresentationTheory.RepresentationRing.PrimeSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/PrimeSpectrum.lean) · 77 public theorems · 13 definitions · 1,426 lines

For a finite group $G$ and a field $K$, every virtual character value $\chi_{K, G}(x)(s)$ lies in the ring of algebraic integers $\mathcal{O}_K$ of $K$. Evaluation at $s \in G$ defines ring homomorphisms $\mathrm{ev}_s : R_K(G) \to+* \mathcal{O}_K$ and $\phi_s : \mathcal{O}_K \otimes_{\mathbb{Z}} R_K(G) \to+* \mathcal{O}_K$, giving prime ideals $P_{s, \mathfrak{q}} = \phi_s^{-1}(\mathfrak{q})$ and $\mathfrak{p}_{s, \mathfrak{q}} = \mathrm{ev}_s^{-1}(\mathfrak{q})$ for $\mathfrak{q} \in \mathrm{Spec}(\mathcal{O}_K)$.

**Main declarations**

- `TauCeti.repRingEvalInt`, `TauCeti.repRingToTensor`, `TauCeti.repRingTensorEval`, `TauCeti.repRingTensorPrime`, `TauCeti.repRingPrime`: integral character evaluation, extended evaluation, and prime ideals $P_{s, \mathfrak{q}}$ and $\mathfrak{p}_{s, \mathfrak{q}}$.
- `TauCeti.existsUnique_repRingCharacter_of_isPrimitiveRoot`, `TauCeti.repRingBaseChange_bijective_of_isPrimitiveRoot`, `TauCeti.repRingEquivOfIsPrimitiveRoot`, `TauCeti.repRingEquivOfIsPrimitiveRoot_toRingHom`, `TauCeti.repRingEquivOfIsPrimitiveRoot_apply`, `TauCeti.repRingCharacter_repRingEquivOfIsPrimitiveRoot_symm_apply`, `TauCeti.repRingEquivOfIsPrimitiveRoot_of`: Brauer splitting ring isomorphism $R_K(G) \simeq+* R_L(G)$ with explicit forward map `TauCeti.repRingBaseChange L`.
- `TauCeti.galActIntRing`, `TauCeti.galActRepRingTensor`, `TauCeti.galActSpecIntRing`, `TauCeti.galActSpecIntRing_symm`, `TauCeti.galActSpecRepRingTensor`, `TauCeti.galActSpecRepRingTensor_symm`, `TauCeti.map_repRingEvalInt_eq_of_map_zeta`, `TauCeti.galActIntRing_repRingEvalInt`, `TauCeti.galActSpecRepRingTensor_repRingTensorPrime`, `TauCeti.repRingEvalInt_sub_pFreePart_mem`, `TauCeti.repRingTensorPrime_pFreePart_eq`: Galois actions, eigenspace power-map law, Galois equivariance, and Frobenius $p$-regular congruence.
- `TauCeti.repRingToTensor_injective`, `TauCeti.fixedPoints_galActRepRingTensor_eq_range`, `TauCeti.isIntegral_repRingToTensor`, `TauCeti.comap_repRingToTensor_surjective`, `TauCeti.comap_repRingToTensor_eq_iff`, `TauCeti.isMaximal_repRingTensorPrime_of_ne_bot`: fixed-subring theorem, integrality, $\Gamma$-orbit space, and maximality over nonzero primes.
- `TauCeti.exists_eq_repRingTensorPrime`, `TauCeti.exists_eq_repRingPrime`, `TauCeti.repRingTensorPrime_le_iff`, `TauCeti.repRingTensorPrime_eq_iff`, `TauCeti.repRingTensorPrime_bot_eq_iff`, `TauCeti.repRingTensorPrime_eq_iff_of_charP`, `TauCeti.isMin_repRingTensorPrime_bot`, `TauCeti.repRingPrime_eq_iff`, `TauCeti.repRingPrime_bot_eq_iff`, `TauCeti.spec_repRing_and_galois_action`: structure theorem for $\mathrm{Spec}(\mathcal{O}_K \otimes_{\mathbb{Z}} R_K(G))$ and $\mathrm{Spec}(R_K(G))$.
- `TauCeti.repRingTensorPrime_zmod_three_pairwise_ne`, `TauCeti.galActSpecRepRingTensor_zmod_three_nontrivial`, `TauCeti.repRingPrime_zmod_three_orbit_collapse`, `TauCeti.exists_prime_zmod_three_collapse_and_separation`: concrete $C_3$ witnesses.

**Literature-linked results**

- *theorem, exact match* — Surjectivity of (s, 𝔮) ↦ P_{s, 𝔮}, p-regularity equivalence in characteristic p, minimal prime classification, and cyclotomic Galois orbit identification of Spec(R_K(G)) (Serre 1977). (8 declarations; Serre 1977; Atiyah 1961)

**Sources**: [Serre 1977](https://doi.org/10.1007/978-1-4684-9458-7), *Linear Representations of Finite Groups*; [Atiyah 1961](https://doi.org/10.1007/bf02698718), *Characters and cohomology of finite groups*


### Symmetric-Power Operations, Exponential Adams Series, and Schur Projectors

`PaperLib.RepresentationTheory.RepresentationRing.SymmetricPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/RepresentationRing/SymmetricPower.lean) · 81 public theorems · 9 definitions · 812 lines

Building on `PaperLib.RepresentationTheory.RepresentationRing.PreLambdaRing` and symmetric-group character orthogonality, this module develops:

1. **Symmetric-power operations**: over a commutative pre-$\lambda$-ring $R$, $S^n(x) = (-1)^n \lambda^n(-x)$ (`PreLambdaRing.symOp`) assemble into $\sigma_t(x) = \tilde{\lambda}_t(-x) = \tilde{\lambda}_t(x)^{-1}$ (`PreLambdaRing.symSeries`, `PreLambdaRing.symUnits`), satisfying $\sigma_t(x + y) = \sigma_t(x)\sigma_t(y)$, $\sigma_t(x)\tilde{\lambda}_t(x) = 1$, $t \frac{d}{dt}\sigma_t(x) = \sigma_t(x)\Psi_t(x)$, Newton's recurrence for $S^n$, low-degree formulas, and ring-homomorphism naturality.
2. **Exponential Adams identity**: over a $\mathbb{Q}$-algebra pre-$\lambda$-ring $R$, $L_t(x) = \sum_{n = 1}^\infty \frac{1}{n}\psi^n(x) t^n$ (`PreLambdaRing.adamsLogSeries`) satisfies $t \frac{d}{dt} L_t(x) = \Psi_t(x)$ (`PreLambdaRing.derivative_adamsLogSeries`) and $\sigma_t(x) = \exp(L_t(x))$ (`PreLambdaRing.symSeries_eq_subst_exp`).
3. **Cycle-product Adams operations and Schur projectors**: for $\sigma \in S_n$, $\psi_\sigma(x) = \prod_{k \in \mathrm{parts}(\sigma)} \psi^k(x)$ (`PreLambdaRing.adamsCycleProd`) is a class function with $\psi_1(x) = x^n$ and $\psi_\sigma(x) = \psi^n(x)$ on $n$-cycles ($n \ge 1$). Over a $\mathbb{Q}$-algebra, $S^\alpha(x) = \frac{1}{n!} \sum_{\sigma \in S_n} \chi^\alpha(\sigma) \psi_\sigma(x)$ (`PreLambdaRing.schurProjector`) satisfies and is uniquely characterized by $\sum_{\alpha \vdash n} \chi^\alpha(\sigma) S^\alpha(x) = \psi_\sigma(x)$, evaluating at $n = 0, 1, 2$ to $1$, $x$, $S^2(x)$, and $\lambda^2(x)$.
4. **Concrete examples**: `QuadLambdaInt` shows $S^2 \neq \lambda^2$ in general, and `PreLambdaRing.BinomialRat` supplies a $\mathbb{Q}$-algebra pre-$\lambda$-ring with $\lambda_t(q) = (1 + t)^q$, distinguishing $S^{(2)}$ from $S^{(1,1)}$ and demonstrating the $n \ge 1$ hypothesis in `PreLambdaRing.adamsCycleProd_indiscrete`.

**Main declarations**

- `PreLambdaRing.symOp`, `PreLambdaRing.symSeries`, `PreLambdaRing.symUnits`, `PreLambdaRing.symOp_add`, `PreLambdaRing.symSeries_add`, `PreLambdaRing.symSeries_mul_signedLambdaSeries`, `PreLambdaRing.symSeries_mul_adamsSeries`, `PreLambdaRing.sum_symOp_mul_adamsOp`, `PreLambdaRing.map_symOp_of_map_lambda`
- `PreLambdaRing.adamsLogSeries`, `PreLambdaRing.derivative_adamsLogSeries`, `PreLambdaRing.symSeries_eq_subst_exp`, `PreLambdaRing.signedLambdaSeries_eq_subst_exp`
- `PreLambdaRing.adamsCycleProd`, `PreLambdaRing.adamsCycleProd_eq_of_isConj`, `PreLambdaRing.adamsCycleProd_one`, `PreLambdaRing.adamsCycleProd_indiscrete`, `PreLambdaRing.map_adamsCycleProd_of_map_lambda`
- `PreLambdaRing.schurProjector`, `PreLambdaRing.sum_spechtChar_mul_schurProjector`, `PreLambdaRing.eq_schurProjector_of_sum_spechtChar_eq`, `PreLambdaRing.sum_spechtChar_eq_adamsCycleProd_iff`, `PreLambdaRing.existsUnique_sum_spechtChar_eq_adamsCycleProd`, `PreLambdaRing.schurProjector_zero`, `PreLambdaRing.schurProjector_one`, `PreLambdaRing.schurProjector_indiscrete_two`, `PreLambdaRing.schurProjector_ones_two`
- `PreLambdaRing.BinomialRat`, `PreLambdaRing.symOp_two_ne_lambda_two_quadLambdaInt`

**Literature-linked results**

- *theorem, exact match* — Fundamental identity σ_t(x) λ_{-t}(x) = 1, Newton-Adams differential identity t σ'_t(x) = σ_t(x) Ψ_t(x), and Schur-projector evaluations. (5 declarations; Knutson 1973; Macdonald 1995; Atiyah & Tall 1969)

**Sources**: [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group: Representations, Combinatorial Algorithms, and Symmetric Functions*; [Atiyah & Tall 1969](https://doi.org/10.1016/0040-9383(69)90015-9), *Group representations, λ-rings and the J-homomorphism*


