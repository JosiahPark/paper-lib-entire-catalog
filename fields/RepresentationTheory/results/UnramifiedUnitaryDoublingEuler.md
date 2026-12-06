# Unramified Unitary Doubling Euler

Area `PaperLib.RepresentationTheory.UnramifiedUnitaryDoublingEuler` of DeepMind's PaperLib: 3 modules, 54 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CayleyDoublingEmbedding` | 32 | General-Rank Cayley Doubling Embeddings and Unramified Local Involutive Rings |
| `InertSiegelIwasawa` | 13 | Inert Siegel Iwasawa Decomposition and Quasi-Split Unitary Compact Subgroups |
| `SplitSiegelIwasawa` | 9 | Split Siegel Iwasawa Decomposition and Doubling Compact Compatibility |

### General-Rank Cayley Doubling Embeddings and Unramified Local Involutive Rings

`PaperLib.RepresentationTheory.UnramifiedUnitaryDoublingEuler.CayleyDoublingEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/UnramifiedUnitaryDoublingEuler/CayleyDoublingEmbedding.lean) · 32 public theorems · 11 definitions · 658 lines

This module develops the general-rank Cayley transform, Garrett doubling embeddings, and split/inert unramified local involutive ring structures over non-Archimedean local fields, proved unconditionally from standard Lean axioms:

1. **General-$n$ Cayley doubling embedding**: for any invertible skew-Hermitian matrix $H$ over an involutive commutative ring $(E, \star)$ and any trace-one element $\delta \in E$ ($\delta + \delta^\star = 1$, valid in all residue characteristics including $2$), constructs the Cayley transform $S(H, \delta) \in \mathrm{GL}_{2n}(E)$ and the injective doubling homomorphism `UnitaryDoubling.cayleyDoublingEmbed : U H × U H →* unitaryGroupNN n E`.
2. **Split and inert unramified local involutive rings**: connects `UnitarySimilitude.SwapProd F` (split place $E_v \simeq F_v \times F_v$, $\delta = (1, 0)$, unitary group $\simeq \mathrm{GL}_n$) and unramified quadratic local field extensions $E/F$ (inert place, $\delta \in \mathcal{O}_E$ from residue trace surjectivity).

**Public declarations** (extracted from source; the module docstring lists none)

`cayleyDoublingMatrix`, `cayleyDoublingMatrix_def`, `cayleyDoublingGL`, `coe_cayleyDoublingGL`, `coe_cayleyDoublingGL_inv`, `cayleyDoublingMatrix_mul_splitSkewForm_mul_conjTranspose`, `blockDiagPairGL`, `coe_blockDiagPairGL`, `blockDiagPairGL_mul`, `cayleyDoublingEmbed`, `cayleyDoublingEmbed_coe`, `cayleyDoublingEmbed_injective`, `cayleyDoublingEmbed_diag_eq`, `cayleyDoublingEmbed_diag_mem_siegelParabolic`, `cayleyDoublingEmbed_one_mul_cayleyInv`, `cayleyDoublingEmbed_one_mul_cayleyInv_bottom`, `splitTraceOne`, `fst_splitTraceOne`, `snd_splitTraceOne`, `splitTraceOne_add_star`, `swapProdIntegerSubring`, `mem_swapProdIntegerSubring_iff`, `star_mem_swapProdIntegerSubring`, `splitTraceOne_mem_swapProdIntegerSubring`, `splitUnitaryForm`, `coe_splitUnitaryForm`, `conjTranspose_splitUnitaryForm`, `splitUnitaryEquivGL`, `splitUnitaryEquivGL_apply`, `splitUnitaryEquivGL_symm_coe`, `splitUnitaryEquivGL_mem_integral_iff`, `splitSkewFormGL`, `coe_splitSkewFormGL`, `splitSkewForm_swapProd_eq`, `unitaryGroupNNSwapProdEquiv`, `unitaryGroupNNSwapProdEquiv_apply`, `unitaryGroupNNSwapProdEquiv_symm_coe`, `involutiveStarRing`, `involutiveStarRing_star`, `gal_mem_integerRing_iff` …

**Literature-linked results**

- *theorem, exact match* — Skew-Hermitian congruence identity transforming splitSkewForm to diag(H, -H), injectivity of cayleyDoublingEmbed, and split unitary isomorphism U(J_n)(F x F) ~= GL_n(F). (32 declarations; Piatetski-Shapiro & Rallis 1987; Lapid & Rallis 2005; Mok 2014)

**Sources**: [Gelbart, Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078125), *Explicit Constructions of Automorphic L-Functions*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Borel 1991](https://doi.org/10.1007/978-1-4612-0941-6), *Linear Algebraic Groups*; [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*


### Inert Siegel Iwasawa Decomposition and Quasi-Split Unitary Compact Subgroups

`PaperLib.RepresentationTheory.UnramifiedUnitaryDoublingEuler.InertSiegelIwasawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/UnramifiedUnitaryDoublingEuler/InertSiegelIwasawa.lean) · 13 public theorems · 3 definitions · 904 lines

This module develops the inert-place compact open subgroups $K_{2n}, K_n$, the canonical integral skew-Hermitian form $H_n \in \mathrm{GL}_n(\mathcal{O}_E)$ valid in all residue characteristics (including $2$), the identification with `ConjugateSelfDualBaseChange.quasiSplitUnitaryGroup`, Cayley doubling integrality compatibility, the inert Siegel Iwasawa decomposition $\mathrm{U}(n, n)(E) = P_S(E) \cdot K_{2n}$, and uniqueness of the Levi determinant valuation over unramified quadratic extensions of non-Archimedean local fields, proved unconditionally from standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`inertSiegelCompact`, `inertUnitaryCompact`, `mem_inertSiegelCompact_iff`, `mem_inertUnitaryCompact_iff`, `canonicalInertSkewForm`, `canonicalInertSkewForm_def`, `canonicalInertSkewForm_even`, `canonicalInertSkewForm_odd`, `canonicalInertSkewForm_even_conjTranspose`, `exists_skew_unit_mem_integerRing`, `canonicalInertSkewForm_conjTranspose`, `canonicalInertSkewForm_mem_integral`, `u_canonicalInertSkewForm_eq_quasiSplitUnitaryGroup`, `cayleyDoublingEmbed_inert_mem_compact`, `exists_inert_siegel_iwasawa`, `inert_siegel_iwasawa_levi_det_valuation`

**Literature-linked results**

- *theorem, exact match* — Cayley doubling integral compatibility in residue characteristic != 2 and unconditional Siegel Iwasawa decomposition U(n, n)(E/F) = P_S(E) * K_{2n} with unique Levi determinant valuation. (13 declarations; Piatetski-Shapiro & Rallis 1987; Lapid & Rallis 2005; Satake 1963; Mok 2014)

**Sources**: [Gelbart, Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078125), *Explicit Constructions of Automorphic L-Functions*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Mok 2014](https://doi.org/10.1090/memo/1108), *Endoscopic Classification of representations of Quasi-Split Unitary Groups*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*


### Split Siegel Iwasawa Decomposition and Doubling Compact Compatibility

`PaperLib.RepresentationTheory.UnramifiedUnitaryDoublingEuler.SplitSiegelIwasawa` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RepresentationTheory/UnramifiedUnitaryDoublingEuler/SplitSiegelIwasawa.lean) · 9 public theorems · 3 definitions · 534 lines

This module develops the split-place compact open subgroups $K_{2n}, K_n$, Cayley doubling integrality compatibility, the split Siegel Iwasawa decomposition $\mathrm{U}(n, n)(F \times F) = P_S(F \times F) \cdot K_{2n}$, and uniqueness of the Levi determinant valuation over non-Archimedean local fields, proved unconditionally from standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`cayleyDoublingGL_split_mem_integral`, `splitSiegelCompact`, `splitUnitaryCompact`, `mem_splitSiegelCompact_iff`, `mem_splitUnitaryCompact_iff`, `mem_splitUnitaryCompact_iff_equiv`, `cayleyDoublingEmbed_split_mem_compact`, `unitaryGroupNNSwapProdEquiv_mem_integral_iff`, `symm_unitaryGroupNNSwapProdEquiv_mem_siegelParabolic_of_toBlocks₂₁`, `exists_split_siegel_iwasawa`, `split_siegel_iwasawa_levi_det_valuation`

**Literature-linked results**

- *theorem, exact match* — Unconditional integrality of the split Cayley transform, doubling compact preservation K_n x K_n -> K_{2n}, and split Siegel Iwasawa decomposition U(n, n)(F x F) = P_S(F x F) * K_{2n}. (9 declarations; Piatetski-Shapiro & Rallis 1987; Lapid & Rallis 2005; Satake 1963)

**Sources**: [Gelbart, Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078125), *Explicit Constructions of Automorphic L-Functions*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Piatetski-Shapiro & Rallis 1987](https://doi.org/10.1007/bfb0078126), *L-functions for the classical groups*; [Lapid & Rallis 2005](https://doi.org/10.1515/9783110892703.309), *On the local factors of representations of classical groups*; [Satake 1963](https://doi.org/10.1007/bf02684781), *Theory of spherical functions on reductive algebraic groups over p-adic fields*


