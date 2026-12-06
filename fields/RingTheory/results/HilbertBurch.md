# Hilbert Burch

Area `PaperLib.RingTheory.HilbertBurch` of DeepMind's PaperLib: 1 modules, 61 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 61 | The Hilbert–Burch Theorem, Determinantal Augmentation, and Graded Multiplicity |

### The Hilbert–Burch Theorem, Determinantal Augmentation, and Graded Multiplicity

`PaperLib.RingTheory.HilbertBurch.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HilbertBurch/Basic.lean) · 61 public theorems · 8 definitions · 999 lines

Flags: 1 formalization caveat

Commutative-algebraic infrastructure of the Hilbert–Burch theorem for `(n + 1) × n` matrices over commutative rings and UFDs, bridging determinantal augmentation, `Submodule.minorsIdeal`, `TauCeti.fittingIdeal`, and McCoy's rank criterion (`PaperLib.RingTheory.FittingIdeal.McCoy`).

**Main declarations**

- `Matrix.eraseRow`, `Matrix.signedMaximalMinor`, `Matrix.appendCol`, `RingHom.map_signedMaximalMinor`, `Matrix.det_appendCol`, `Matrix.det_appendCol_single_one`, `Matrix.sum_signedMaximalMinor_mul`, `Matrix.signedMaximalMinor_vecMul`, `Matrix.transpose_mulVec_signedMaximalMinor`: signed minors, augmentation, and syzygies.
- `Matrix.hilbertBurchMinorLin`, `Matrix.range_hilbertBurchMinorLin`, `Matrix.hilbertBurchMinorLin_comp_mulVecLin`, `Matrix.minorsIdeal_range_mulVecLin`, `Matrix.mulVecLin_injective_iff_annihilator_span_signedMaximalMinor_eq_bot`, `Matrix.mccoy_col_signedMaximalMinor_tfae`, `Matrix.fittingIdeal_zero_eq_bot_of_exact`, `Matrix.fittingIdeal_one_eq_span_signedMaximalMinor`, `Matrix.annihilator_fittingIdeal_one_eq_bot_iff_injective`: complex, minors, McCoy, Fitting.
- `Matrix.eraseRowAdjugateMul`, `Matrix.mulVec_eraseRowAdjugateMul`, `Matrix.signedMaximalMinor_smul_eq_mulVec`, `Matrix.signedMaximalMinor_smul_mem_range_mulVecLin`, `Matrix.exists_signedMaximalMinor_ne_zero_of_isRelPrime`, `Matrix.mulVecLin_injective_of_exists_signedMaximalMinor_ne_zero`, `Matrix.mulVecLin_injective_of_isRelPrime_signedMaximalMinor`, `Matrix.exact_mulVecLin_hilbertBurchMinorLin_of_isRelPrime`, `Matrix.isRelPrime_signedMaximalMinor_of_injective_of_exact`, `Matrix.injective_and_exact_hilbertBurch_iff_isRelPrime`: adjugate and Burch–Eisenbud exactness.
- `Matrix.mulVec_ker_transpose_relation`, `Matrix.exists_eq_smul_signedMaximalMinor_of_isRelPrime`, `Matrix.existsUnique_eq_smul_signedMaximalMinor_of_isRelPrime`, `Matrix.exists_eq_smul_hilbertBurchMinorLin_of_comp_eq_zero`, `Matrix.range_eq_span_mul_span_signedMaximalMinor`: proportionality and UFD factor extraction.
- `Matrix.hilbertBurchMinorDegree`, `Matrix.hilbertBurchMinorDegree_eq_iff`, `Matrix.hilbertBurchDegree`, `Matrix.two_mul_hilbertBurchDegree`, `Matrix.hilbertBurchIntDegree`, `Matrix.even_sum_sq_sub_sum_sq_of_sum_eq`, `Matrix.two_mul_hilbertBurchIntDegree_of_sum_eq`, `Matrix.cast_hilbertBurchIntDegree_of_sum_eq`, `Matrix.isHomogeneous_signedMaximalMinor`: graded shift balance, multiplicity, and homogeneity.
- `Matrix.hilbertBurch_mvPolynomial_exact_witness`, `Matrix.hilbertBurch_mvPolynomial_nonexact_witness`, `Matrix.hilbertBurch_zmod_six_two_three_witness`, `Matrix.hilbertBurch_zmod_six_two_four_witness`, `Matrix.hilbertBurch_degree_eighteen_witness`, `Matrix.hilbertBurch_degree_nineteen_witness`: `[Nontrivial]` separation, sharpness, and degree witnesses.

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative Algebra*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Northcott 1976](https://doi.org/10.1017/cbo9780511565892), *Finite Free Resolutions*; [Burch 1968](https://doi.org/10.1017/s0305004100043620), *On ideals of finite homological dimension in local rings*; [Hilbert 1890](https://doi.org/10.1007/bf01208503), *Ueber die Theorie der algebraischen Formen*; [Buchsbaum & Eisenbud 1973](https://doi.org/10.1016/0021-8693(73)90044-6), *What makes a complex exact?*; [McCoy 1942](https://doi.org/10.1080/00029890.1942.11991226), *Remarks on Divisors of Zero*


