# Haar Factorization

Area `PaperLib.Probability.HaarFactorization` of DeepMind's PaperLib: 3 modules, 137 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 79 | Generalized Householder Reflectors, Replacements, and Block Embeddings |
| `GaussianReplacement` | 19 | Conditional Gaussian Matrix Replacement and Conjugation Invariance |
| `HaarMeasure` | 39 | Stabilizer Factorizations and Recursive Haar Measure Decomposition on Unitary Groups |

### Generalized Householder Reflectors, Replacements, and Block Embeddings

`PaperLib.Probability.HaarFactorization.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HaarFactorization/Basic.lean) · 79 public theorems · 10 definitions · 1,078 lines

Algebraic, unitary, suffix-zeroing, and measurability calculus for single-coordinate and suffix elimination projections (`singleZeroProj`, `suffixProj`), row/column replacement (`rowReplace`, `colReplace`), block-tail unitary embeddings (`blockTailMatrix`, `blockTailUnitary`), generalized Householder reflectors (`genHouseholder`), and the Householder stabilizer decomposition on `Matrix.unitaryGroup (Fin (m + 1)) 𝕜` over `RCLike 𝕜`.

**Main declarations**

- `ProbabilityTheory.singleZeroProj`, `ProbabilityTheory.suffixProj`: coordinate and prefix elimination projections (`I - e_k e_kᴴ` and `diag(0_r, I_{n-r})`).
- `ProbabilityTheory.rowReplace`, `ProbabilityTheory.colReplace`: row and column replacement operators and their rank-one matrix decompositions (`rowReplace_eq_vecMulVec_add`, `colReplace_eq_vecMulVec_add`).
- `ProbabilityTheory.vecTail`, `ProbabilityTheory.blockTailMatrix`, `ProbabilityTheory.blockTailUnitary`: suffix vector slicing and block-diagonal unitary embeddings `diag(I_r, B)`.
- `ProbabilityTheory.genHouseholder`, `ProbabilityTheory.genHouseholderUnitary`: generalized Householder reflector `H_k(v) = diag(I_k, H(v[k:n]))` with suffix-zeroing, commutation, symmetry over `ℝ`, and measurability lemmas.
- `ProbabilityTheory.exists_cornerBlockSucc_eq_householderUnit_mul`: stabilizer factorization `U * (householderUnit g)ᴴ = (householderUnit (U *ᵥ g))ᴴ * cornerBlockSucc 1 R`.

**Literature-linked results**

- *theorem, close match* — Idempotence and self-adjointness of suffix projections, rank-one update formulas and measurability of row/column replacements, unitarity and suffix-zeroing action of generalized Householder reflectors, and recursive unitary block factorizations. (79 declarations; Mezzadri 2007; Diaconis & Shahshahani 1987)

**Sources**: [Mezzadri 2007](https://arxiv.org/abs/math-ph/0609050), *How to generate random matrices from the classical compact groups*; [Diaconis & Shahshahani 1987](https://doi.org/10.1017/s0269964800000255), *The Subgroup Algorithm for Generating Uniform Random Variables*; [Meckes 2019](https://doi.org/10.1017/9781108303453), *The Random Matrix Theory of the Classical Compact Groups*


### Conditional Gaussian Matrix Replacement and Conjugation Invariance

`PaperLib.Probability.HaarFactorization.GaussianReplacement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HaarFactorization/GaussianReplacement.lean) · 19 public theorems · 0 definitions · 459 lines

Zero non-degeneracy, complex-conjugation (`star`) and conjugate-transpose invariance, conditional row/column replacement identities via Fubini product factorizations, and combined random unitary/orthogonal invariance for i.i.d. real and complex Gaussian matrix laws.

**Main declarations**

- `ProbabilityTheory.nullSingletonClass_stdRealVecMeasure`, `ProbabilityTheory.nullSingletonClass_stdComplexGaussian`, `ProbabilityTheory.nullSingletonClass_stdComplexVecMeasure`, `ProbabilityTheory.stdRealVecMeasure_singleton_zero`, `ProbabilityTheory.stdComplexVecMeasure_singleton_zero`: non-degeneracy of real and complex standard Gaussian vectors at zero.
- `ProbabilityTheory.map_star_stdComplexGaussian`, `ProbabilityTheory.map_star_stdComplexVecMeasure`, `ProbabilityTheory.map_conjTranspose_matMeasure`: complex conjugation invariance on vectors and conjugate-transpose invariance on i.i.d. product matrix measures.
- `ProbabilityTheory.map_rowReplace_matMeasure`, `ProbabilityTheory.map_colReplace_matMeasure`, `ProbabilityTheory.map_prod_snd_rowReplace`, `ProbabilityTheory.map_prod_snd_colReplace`: unconditional and conditional row/column replacement invariance on `matMeasure`.
- `ProbabilityTheory.map_prod_snd_colReplace_mul`, `ProbabilityTheory.map_prod_snd_mul_rowReplace`, `ProbabilityTheory.map_prod_snd_colReplace_mul_real`, `ProbabilityTheory.map_prod_snd_mul_rowReplace_real`, `ProbabilityTheory.map_prod_snd_colReplace_mul_complex`, `ProbabilityTheory.map_prod_snd_mul_rowReplace_complex`, `ProbabilityTheory.map_prod_snd_mul_rowReplace_star_complex`: combined conditional Gaussian replacement followed by right or left measurable unitary transformation.

**Literature-linked results**

- *theorem, close match* — Atomlessness at zero, complex-conjugation and conjugate-transpose invariance of standard real and complex Gaussian vector and matrix measures, and Fubini distributional invariance under independent Gaussian row and column replacements. (19 declarations; Mezzadri 2007)

**Sources**: [Mezzadri 2007](https://arxiv.org/abs/math-ph/0609050), *How to generate random matrices from the classical compact groups*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*


### Stabilizer Factorizations and Recursive Haar Measure Decomposition on Unitary Groups

`PaperLib.Probability.HaarFactorization.HaarMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/HaarFactorization/HaarMeasure.lean) · 39 public theorems · 5 definitions · 1,026 lines

Bundled unitary Householder reflectors (`householderUnitUnitary`), explicit measurable stabilizer blocks (`stabilizerBlock`), reindexing equivalences on `Matrix.unitaryGroup`, the Stewart--Mezzadri single-step Haar factorization over `ℝ` and `ℂ`, conditional stage-`r` tail factorizations with `blockTailUnitary` gluing identities, and vector-tail Gaussian pushforwards.

**Main declarations**

- `ProbabilityTheory.householderUnitUnitary`, `ProbabilityTheory.stabilizerBlock`, `ProbabilityTheory.stabilizerBlock_mul_eq`: bundled unitary Householder reflector and explicit measurable stabilizer block satisfying `U * (householderUnitUnitary g)⁻¹ = (householderUnitUnitary (U.1 *ᵥ g))⁻¹ * cornerBlockOneUnitary m (stabilizerBlock U g)`.
- `ProbabilityTheory.unitaryGroupReindex`, `ProbabilityTheory.map_unitaryGroupReindex_haarProb`: continuous group isomorphism reindexing unitary matrices along `α ≃ β` and preserving `TauCeti.haarProb`.
- `ProbabilityTheory.map_householderUnitUnitary_inv_mul_cornerBlockOneUnitary_mul_eq_haarProb`, `ProbabilityTheory.map_mul_cornerBlockOneUnitary_mul_householderUnitUnitary_eq_haarProb`: deterministic Stewart--Mezzadri Haar factorizations in both orientations over `RCLike 𝕜`.
- `ProbabilityTheory.map_prod_snd_householderUnitUnitary_inv_mul_cornerBlockOneUnitary_mul`, `ProbabilityTheory.map_prod_snd_mul_cornerBlockOneUnitary_mul_householderUnitUnitary`: Fubini conditional Stewart--Mezzadri Haar factorizations.
- `ProbabilityTheory.map_vecTail_pi`, `ProbabilityTheory.map_vecTail_stdRealVecMeasure`, `ProbabilityTheory.map_vecTail_stdComplexVecMeasure`: Gaussian tail projection pushforwards.
- `ProbabilityTheory.tailHouseholderUnitary`, `ProbabilityTheory.tailBlockOneUnitary`, `ProbabilityTheory.map_prod_snd_tail_householder_haar`, `ProbabilityTheory.map_prod_snd_tail_householder_haar_right`: stage-`r` conditional Householder--Haar expansion in `U(n - r)` with `blockTailUnitary` gluing into `U(n)`.

**Literature-linked results**

- *theorem, close match* — Diaconis-Shahshahani recursive Haar measure factorization on orthogonal and unitary groups via random Gaussian Householder reflectors and corner-embedded subgroup Haar measures. (40 declarations; Mezzadri 2007; Diaconis & Shahshahani 1987)

**Sources**: [Mezzadri 2007](https://arxiv.org/abs/math-ph/0609050), *How to generate random matrices from the classical compact groups*; [Diaconis & Shahshahani 1987](https://doi.org/10.1017/s0269964800000255), *The Subgroup Algorithm for Generating Uniform Random Variables*; [Meckes 2019](https://doi.org/10.1017/9781108303453), *The Random Matrix Theory of the Classical Compact Groups*


