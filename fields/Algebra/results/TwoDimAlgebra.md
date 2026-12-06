# Two Dim Algebra

Area `PaperLib.Algebra.TwoDimAlgebra` of DeepMind's PaperLib: 8 modules, 871 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 176 | Foundations of Two-Dimensional Non-Associative Algebras |
| `CanonicalForms` | 397 | Canonical Structure-Constants Forms of Two-Dimensional Algebras |
| `ClassificationCharNe` | 6 | Classification of Two-Dimensional Algebras in Characteristic `≠ 2, 3` |
| `ClassificationCharThree` | 5 | Classification of Two-Dimensional Non-Associative Algebras in Characteristic `3` |
| `ClassificationCharTwo` | 7 | Classification of Two-Dimensional Non-Associative Algebras in Characteristic `2` |
| `ClassificationReal` | 124 | Classification of Two-Dimensional Algebras over Real Quadratically and Cubically Closed Fields |
| `Ideals` | 92 | Ideal Systems, Simplicity, and Left Quasiunits of Two-Dimensional Algebras |
| `Subalgebras` | 64 | One-Dimensional Subalgebras and Nonzero Idempotents of Two-Dimensional Algebras |

### Foundations of Two-Dimensional Non-Associative Algebras

`PaperLib.Algebra.TwoDimAlgebra.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/Basic.lean) · 176 public theorems · 42 definitions · 1,326 lines

General non-associative algebra substructures and invariants (`NonAssocAlgebra`), together with two-dimensional structure-constants algebras (`TwoDimAlgebra.StructMatrix`, `StructMatrix.Alg`), the abstract basis bridge (`ofBasis`, `ofBasisAlgEquiv`, `exists_algEquiv_structMatrix`), the `GL (Fin 2) F` change-of-basis action (`changeBasis`), and `GL₂`-covariant trace vectors and trace determinant.

**Main declarations**

- `NonAssocAlgebra.nontrivialSubalgebras`, `NonAssocAlgebra.nontrivialSubalgebrasEquiv`, `NonAssocAlgebra.encard_nontrivialSubalgebras_congr`
- `NonAssocAlgebra.IsNonzeroIdempotent`, `NonAssocAlgebra.nonzeroIdempotents`, `NonAssocAlgebra.nonzeroIdempotentsEquiv`, `NonAssocAlgebra.encard_nonzeroIdempotents_congr`
- `NonAssocAlgebra.IsLeftIdealSubmodule`, `NonAssocAlgebra.IsRightIdealSubmodule`, `NonAssocAlgebra.IsTwoSidedIdealSubmodule`, `NonAssocAlgebra.nontrivialLeftIdeals`, `NonAssocAlgebra.nontrivialRightIdeals`, `NonAssocAlgebra.nontrivialTwoSidedIdeals`, and transport / `Set.encard` invariance
- `NonAssocAlgebra.IsNonZeroMul`, `NonAssocAlgebra.IsSimple`, `NonAssocAlgebra.isSimple_iff_nontrivialTwoSidedIdeals_eq_empty`, `NonAssocAlgebra.IsLeftQuasiunit`, `NonAssocAlgebra.leftQuasiunits`, `NonAssocAlgebra.leftQuasiunitsEquiv`, `NonAssocAlgebra.encard_leftQuasiunits_congr`, `NonAssocAlgebra.nonempty_leftQuasiunits_congr`
- `TwoDimAlgebra.StructMatrix`, `TwoDimAlgebra.StructMatrix.Alg`, `TwoDimAlgebra.kronPairVec`, `TwoDimAlgebra.StructMatrix.toMatrix2x4`, `TwoDimAlgebra.StructMatrix.stdBasis`, `TwoDimAlgebra.StructMatrix.finrank_alg`, `TwoDimAlgebra.StructMatrix.spanE2`, `TwoDimAlgebra.StructMatrix.spanVec`, `TwoDimAlgebra.StructMatrix.ofBasis`, `TwoDimAlgebra.StructMatrix.ofBasisAlgEquiv`, `TwoDimAlgebra.exists_algEquiv_structMatrix`
- `TwoDimAlgebra.gl2Mk`, `TwoDimAlgebra.StructMatrix.changeBasis`, `TwoDimAlgebra.StructMatrix.changeBasisAlgEquiv`, `TwoDimAlgebra.StructMatrix.nonempty_algEquiv_iff_exists_changeBasis`, `TwoDimAlgebra.StructMatrix.leftTrace₁`, `TwoDimAlgebra.StructMatrix.leftTrace₂`, `TwoDimAlgebra.StructMatrix.rightTrace₁`, `TwoDimAlgebra.StructMatrix.rightTrace₂`, `TwoDimAlgebra.StructMatrix.traceDet`, and their `GL₂`-covariance theorems

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*


### Canonical Structure-Constants Forms of Two-Dimensional Algebras

`PaperLib.Algebra.TwoDimAlgebra.CanonicalForms` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/CanonicalForms.lean) · 397 public theorems · 39 definitions · 1,458 lines

Flags: 1 formalization caveat

Explicit canonical structure-constants matrices (`mscA1`–`mscA12` and characteristic `2` / `3` variants) for nontrivial two-dimensional non-associative algebras over a field `F`, inductive classification tags (`CanonicalFormCharNe`, `CanonicalFormCharTwo`, `CanonicalFormCharThree`) with their canonical equivalence relations (`SameClass`), non-zero multiplication and sign-flip equivalences, and complete pairwise non-isomorphism (uniqueness) theorems in all characteristics.

**Main declarations**

- Canonical matrices over `[CommRing R]` / `[Field F]`: `mscA1`–`mscA12`, `mscA3Char2`, `mscA5Char2`, `mscA6Char2`, `mscA7Char2`, `mscA8Char2`, `mscA9Char2`, `mscA10Char2`, `mscA11Char2`, `mscA5Char3`, `mscA11Char3`, with entry, trace, trace-determinant, and `isNonZeroMul` APIs
- Sign-flip equivalences: `mscA2_changeBasis_diagNeg`, `mscA6_changeBasis_diagNeg`, `mscA2NegBeta1AlgEquiv`, `mscA6NegBeta1AlgEquiv`
- Classification tags & uniqueness:
- `CanonicalFormCharNe`, `CanonicalFormCharNe.toStructMatrix`, `CanonicalFormCharNe.SameClass`, `CanonicalFormCharNe.algEquiv_of_sameClass`, `CanonicalFormCharNe.sameClass_of_algEquiv`, `CanonicalFormCharNe.nonempty_algEquiv_iff_sameClass`
- `CanonicalFormCharTwo`, `CanonicalFormCharTwo.toStructMatrix`, `CanonicalFormCharTwo.eq_of_algEquiv`, `CanonicalFormCharTwo.nonempty_algEquiv_iff_eq`
- `CanonicalFormCharThree`, `CanonicalFormCharThree.toStructMatrix`, `CanonicalFormCharThree.SameClass`, `CanonicalFormCharThree.algEquiv_of_sameClass`, `CanonicalFormCharThree.sameClass_of_algEquiv`, `CanonicalFormCharThree.nonempty_algEquiv_iff_sameClass`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*


### Classification of Two-Dimensional Algebras in Characteristic `≠ 2, 3`

`PaperLib.Algebra.TwoDimAlgebra.ClassificationCharNe` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/ClassificationCharNe.lean) · 6 public theorems · 1 definitions · 553 lines

Proves the complete Ahmed–Bekbaev–Rakhimov classification of nontrivial two-dimensional non-associative algebras over any quadratically and cubically closed field `F` of characteristic `≠ 2, 3`: every such algebra is isomorphic to `c.toStructMatrix.Alg` for a canonical form `c : StructMatrix.CanonicalFormCharNe F`, uniquely up to `StructMatrix.CanonicalFormCharNe.SameClass`.

**Main declarations**

- `TwoDimAlgebra.StructMatrix.exists_changeBasis_mscA1_of_traceDet_ne_zero`
- `TwoDimAlgebra.StructMatrix.exists_changeBasis_canonicalFormCharNe`
- `TwoDimAlgebra.StructMatrix.exists_algEquiv_canonicalFormCharNe`
- `TwoDimAlgebra.StructMatrix.exists_algEquiv_and_sameClass_canonicalFormCharNe`
- `TwoDimAlgebra.exists_algEquiv_canonicalFormCharNe`
- `TwoDimAlgebra.exists_algEquiv_and_sameClass_canonicalFormCharNe`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*


### Classification of Two-Dimensional Non-Associative Algebras in Characteristic `3`

`PaperLib.Algebra.TwoDimAlgebra.ClassificationCharThree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/ClassificationCharThree.lean) · 5 public theorems · 0 definitions · 623 lines

Complete Ahmed–Bekbaev–Rakhimov classification of nontrivial two-dimensional non-associative algebras over any quadratically and cubically closed field `F` of characteristic `3` (`(3 : F) = 0`), establishing both existence of a canonical `GL (Fin 2) F` basis reduction and uniqueness up to `CanonicalFormCharThree.SameClass` across all three trace strata:

- **Stratum I** (`M.traceDet ≠ 0`): reduces to `A_{1,3}(α₁, α₂, α₄, β₁)` (`mscA1`).
- **Stratum II** (`M.traceDet = 0`, nonzero trace vector):
- nonzero right trace reduces to `A_{2,3}` (`mscA2`), `A_{3,3}` (`mscA3`), `A_{4,3}` (`mscA4`), or `A_{5,3}` (`mscA5Char3`);
- zero right trace and nonzero left trace reduces to `A_{6,3}` (`mscA6`), `A_{7,3}` (`mscA7`), or `A_{8,3}` (`mscA8`) (with no sporadic `A_9` since `1 - 3 α₁ = 1 ≠ 0` in characteristic `3`).
- **Stratum III** (all four traces zero, nonzero multiplication): reduces to `A_{9,3}` (`mscA11`), `A_{10,3}` (`mscA10`), `A_{11,3}` (`mscA11Char3`), or `A_{12,3}` (`mscA12`).

**Main declarations**

- `TwoDimAlgebra.StructMatrix.exists_changeBasis_canonicalFormCharThree`
- `TwoDimAlgebra.StructMatrix.exists_algEquiv_canonicalFormCharThree`
- `TwoDimAlgebra.StructMatrix.exists_algEquiv_and_sameClass_canonicalFormCharThree`
- `TwoDimAlgebra.exists_algEquiv_canonicalFormCharThree`
- `TwoDimAlgebra.exists_algEquiv_and_sameClass_canonicalFormCharThree`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*


### Classification of Two-Dimensional Non-Associative Algebras in Characteristic `2`

`PaperLib.Algebra.TwoDimAlgebra.ClassificationCharTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/ClassificationCharTwo.lean) · 7 public theorems · 1 definitions · 759 lines

Complete Ahmed–Bekbaev–Rakhimov classification of nontrivial two-dimensional non-associative algebras over any quadratically and cubically closed field `F` of characteristic `2` (`(2 : F) = 0`), decomposed by the `GL₂(F)`-invariant trace strata:

- **Stratum I** (`M.traceDet ≠ 0`): every structure matrix reduces via `changeBasis` to `mscA1 α₁ α₂ α₄ β₁` (`CanonicalFormCharTwo.a1`).
- **Stratum II** (`M.traceDet = 0`, not all traces zero):
- Right-trace nonzero branch (`rightTrace₁ ≠ 0 ∨ rightTrace₂ ≠ 0`): reduces to `mscA2` (`a2`), `mscA3Char2` (`a3`), `mscA4` (`a4`), or `mscA5Char2` (`a5`), with an explicit Remark 2.4 reduction and uniqueness theorem (`StructMatrix.existsUnique_mscA3Char2_of_stratumII_alpha4_eq_zero`) showing why `α₁` is preserved and `β₁` vanishes in `mscA3Char2`.
- Right-trace zero, left-trace nonzero branch: reduces to `mscA6Char2` (`a6`), `mscA7Char2` (`a7`), `mscA8Char2` (`a8`), or `mscA9Char2` (`a9`).
- **Stratum III** (all four traces zero, `NonAssocAlgebra.IsNonZeroMul M.Alg`): commutative traceless algebras reduce via cubic and quadratic roots to `mscA10Char2` (`a10`), `mscA11Char2` (`a11`), or `mscA12` (`a12`).

**Main declarations**

- `TwoDimAlgebra.StructMatrix.changeBasis_lowerTri_α₁_eq_of_two_eq_zero`
- `TwoDimAlgebra.StructMatrix.existsUnique_mscA3Char2_of_stratumII_alpha4_eq_zero`
- `TwoDimAlgebra.StructMatrix.exists_changeBasis_canonicalFormCharTwo`
- `TwoDimAlgebra.StructMatrix.exists_algEquiv_canonicalFormCharTwo`
- `TwoDimAlgebra.StructMatrix.existsUnique_algEquiv_canonicalFormCharTwo`
- `TwoDimAlgebra.exists_algEquiv_canonicalFormCharTwo`
- `TwoDimAlgebra.existsUnique_algEquiv_canonicalFormCharTwo`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*


### Classification of Two-Dimensional Algebras over Real Quadratically and Cubically Closed Fields

`PaperLib.Algebra.TwoDimAlgebra.ClassificationReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/ClassificationReal.lean) · 124 public theorems · 13 definitions · 936 lines

Defines sign-flipped matrices (`mscA2Neg`, `mscA6Neg`, `mscA11Neg`), 15 real canonical forms (`CanonicalFormReal`) with `IsNormalized` and `SameClass`, ordered-field uniqueness, `IsRealQuadCubicClosedField` (`ℝ`/`ℚ` witnesses), and complete classification theorems.

**Main declarations**

- `TwoDimAlgebra.StructMatrix`: `mscA2Neg`, `mscA6Neg`, `mscA11Neg`, `mscA2NegSignFlipAlgEquiv`, `mscA6NegSignFlipAlgEquiv`, `CanonicalFormReal`, `CanonicalFormReal.toStructMatrix`, `CanonicalFormReal.IsNormalized`, `CanonicalFormReal.SameClass`, `sameClass_of_algEquiv`, `nonempty_algEquiv_iff_sameClass`, `eq_of_algEquiv_of_isNormalized`, `nonempty_algEquiv_iff_eq_of_isNormalized`, `exists_changeBasis_canonicalFormReal`, `exists_algEquiv_canonicalFormReal`, `existsUnique_canonicalFormReal`
- `TwoDimAlgebra`: `IsRealQuadCubicClosedField`, `isRealQuadCubicClosedField_real`, `exists_isRealQuadCubicClosedField`, `not_isRealQuadCubicClosedField_rat`, `exists_algEquiv_canonicalFormReal`, `existsUnique_canonicalFormReal`, `existsUnique_canonicalFormReal_real`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Lam 2004](https://doi.org/10.1090/gsm/067), *Introduction to Quadratic Forms over Fields*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*


### Ideal Systems, Simplicity, and Left Quasiunits of Two-Dimensional Algebras

`PaperLib.Algebra.TwoDimAlgebra.Ideals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/Ideals.lean) · 92 public theorems · 18 definitions · 1,277 lines

Coordinate polynomial systems for one-sided and two-sided ideals, ideal-cardinality spectra, four-case coordinate simplicity, and left-quasiunit coordinate residuals for two-dimensional non-associative algebras (`TwoDimAlgebra.StructMatrix`, `StructMatrix.Alg`), together with abstract two-dimensional cardinality bounds via `TwoDimAlgebra.exists_algEquiv_structMatrix`.

**Main declarations**

- Left ideals: `evalLeftQuad1`, `evalLeftQuad2`, `leftIdealSlopeSet`, `leftIdealSlopeSet_eq_quadPairRootSet`, `IsLeftIdealEigenEq`, `mkVec_mul_mkVec_eq_smul_iff_isLeftIdealEigenEq`, `isLeftIdealSubmodule_spanE2_iff`, `isLeftIdealSubmodule_spanVec_iff`, `nontrivialLeftIdeals_alg_eq_of_spanE2`, `nontrivialLeftIdeals_alg_eq_of_not_spanE2`, `encard_nontrivialLeftIdeals_alg_eq_of_spanE2`, `encard_nontrivialLeftIdeals_alg_eq_of_not_spanE2`, `encard_leftIdealSlopeSet_eq_*`, `encard_nontrivialLeftIdeals_alg_mem`, `TwoDimAlgebra.encard_nontrivialLeftIdeals_mem_of_finrank_eq_two`
- Right ideals: `evalRightQuad1`, `evalRightQuad2`, `rightIdealSlopeSet`, `rightIdealSlopeSet_eq_quadPairRootSet`, `IsRightIdealEigenEq`, `mkVec_mul_mkVec_eq_smul_iff_isRightIdealEigenEq`, `isRightIdealSubmodule_spanE2_iff`, `isRightIdealSubmodule_spanVec_iff`, `nontrivialRightIdeals_alg_eq_of_spanE2`, `nontrivialRightIdeals_alg_eq_of_not_spanE2`, `encard_nontrivialRightIdeals_alg_eq_of_spanE2`, `encard_nontrivialRightIdeals_alg_eq_of_not_spanE2`, `encard_rightIdealSlopeSet_eq_*`, `encard_nontrivialRightIdeals_alg_mem`, `TwoDimAlgebra.encard_nontrivialRightIdeals_mem_of_finrank_eq_two`
- Two-sided ideals and simplicity: `twoSidedIdealSlopeSet`, `isTwoSidedIdealSubmodule_spanE2_iff`, `isTwoSidedIdealSubmodule_spanVec_iff`, `evalLeftQuad1_sub_evalRightQuad1`, `nontrivialTwoSidedIdeals_alg_eq_of_spanE2`, `nontrivialTwoSidedIdeals_alg_eq_of_not_spanE2`, `encard_nontrivialTwoSidedIdeals_alg_eq_of_spanE2`, `encard_nontrivialTwoSidedIdeals_alg_eq_of_not_spanE2`, `nontrivialTwoSidedIdeals_alg_eq_left_of_comm`, `mem_twoSidedIdealSlopeSet_iff_of_alpha2_ne_alpha3`, `isSimple_alg_iff`, `encard_nontrivialTwoSidedIdeals_alg_mem_of_isNonZeroMul`, `TwoDimAlgebra.encard_nontrivialTwoSidedIdeals_mem_of_finrank_eq_two`
- Left quasiunits: `seqRes1` through `seqRes8`, `IsLeftQuasiunitCoords`, `leftQuasiunitDefect_fst`, `leftQuasiunitDefect_snd`, `isLeftQuasiunit_mkVec_iff`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*


### One-Dimensional Subalgebras and Nonzero Idempotents of Two-Dimensional Algebras

`PaperLib.Algebra.TwoDimAlgebra.Subalgebras` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/TwoDimAlgebra/Subalgebras.lean) · 64 public theorems · 9 definitions · 907 lines

Characterizes the proper nonzero (one-dimensional) non-unital subalgebras and nonzero idempotents of arbitrary two-dimensional non-associative algebras over a field via the characteristic subalgebra cubic `evalCharCubic`, the quadratic idempotent scale polynomial `evalIdemScale`, and the bilinear eigenvalue coordinate system `IsSubalgebraEigenCoords`.

**Main declarations**

- `TwoDimAlgebra.StructMatrix.evalCharCubic`, `TwoDimAlgebra.StructMatrix.evalIdemScale`, `TwoDimAlgebra.StructMatrix.evalCharCubic_eq_evalCubic`, `TwoDimAlgebra.StructMatrix.setOf_evalCharCubic_eq_zero`, `TwoDimAlgebra.StructMatrix.evalIdemScale_eq_evalQuad`
- `TwoDimAlgebra.StructMatrix.IsSubalgebraEigenCoords`, `TwoDimAlgebra.StructMatrix.mul_self_eq_smul_iff_toMatrix2x4_mulVec`, `TwoDimAlgebra.StructMatrix.mkVec_mul_self_eq_smul_iff_isSubalgebraEigenCoords`, `TwoDimAlgebra.StructMatrix.toMatrix2x4_mulVec_sub_smul_eq_zero_iff_isSubalgebraEigenCoords`, `TwoDimAlgebra.StructMatrix.isSubalgebraEigenCoords_zero_one_iff`, `TwoDimAlgebra.StructMatrix.exists_isSubalgebraEigenCoords_zero_one_iff`, `TwoDimAlgebra.StructMatrix.isSubalgebraEigenCoords_one_iff`, `TwoDimAlgebra.StructMatrix.exists_isSubalgebraEigenCoords_one_iff`
- `TwoDimAlgebra.StructMatrix.subalgebraE2`, `TwoDimAlgebra.StructMatrix.subalgebraVec`, `TwoDimAlgebra.mem_nontrivialSubalgebras_iff_exists_span_singleton`, `TwoDimAlgebra.StructMatrix.nontrivialSubalgebras_alg_eq_of_alpha4_ne_zero`, `TwoDimAlgebra.StructMatrix.nontrivialSubalgebras_alg_eq_of_alpha4_eq_zero`, `TwoDimAlgebra.StructMatrix.nontrivialSubalgebrasEquivOfAlpha4NeZero`, `TwoDimAlgebra.StructMatrix.nontrivialSubalgebrasEquivOfAlpha4EqZero`, `TwoDimAlgebra.StructMatrix.encard_nontrivialSubalgebras_alg_eq_of_alpha4_ne_zero`, `TwoDimAlgebra.StructMatrix.encard_nontrivialSubalgebras_alg_eq_of_alpha4_eq_zero`
- `TwoDimAlgebra.StructMatrix.encard_nontrivialSubalgebras_alg_mem`, `TwoDimAlgebra.encard_nontrivialSubalgebras_mem_of_finrank_eq_two`, `TwoDimAlgebra.StructMatrix.nontrivialSubalgebras_alg_infinite_iff_forall_finrank_eq_one`, `TwoDimAlgebra.nontrivialSubalgebras_infinite_iff_forall_finrank_eq_one`
- `TwoDimAlgebra.StructMatrix.nonzeroIdempotents_alg_eq_of_alpha4_ne_zero_or_beta4_eq_zero`, `TwoDimAlgebra.StructMatrix.nonzeroIdempotents_alg_eq_of_alpha4_eq_zero_and_beta4_ne_zero`, `TwoDimAlgebra.StructMatrix.nonzeroIdempotentsEquivOfAlpha4NeZeroOrBeta4EqZero`, `TwoDimAlgebra.StructMatrix.nonzeroIdempotentsEquivOfAlpha4EqZeroAndBeta4NeZero`, `TwoDimAlgebra.StructMatrix.encard_nonzeroIdempotents_alg_mem`, `TwoDimAlgebra.encard_nonzeroIdempotents_mem_of_finrank_eq_two`

**Sources**: [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Knus, Merkurjev, Rost & Tignol 1998](https://doi.org/10.1090/coll/044), *The Book of Involutions*; [Petersson 2000](https://doi.org/10.1007/bf03322518), *The classification of two-dimensional nonassociative algebras*; [Kaygorodov & Volkov 2018](https://doi.org/10.4153/s0008414x18000056), *The Variety of Two-dimensional Algebras Over an Algebraically Closed Field*


