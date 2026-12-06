# Hurwitz Series

Area `PaperLib.RingTheory.HurwitzSeries` of DeepMind's PaperLib: 1 modules, 98 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 98 | Keigher Hurwitz Series Rings, Shift Derivation, and Divided-Power Isomorphism |

### Keigher Hurwitz Series Rings, Shift Derivation, and Divided-Power Isomorphism

`PaperLib.RingTheory.HurwitzSeries.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/HurwitzSeries/Basic.lean) · 98 public theorems · 17 definitions · 921 lines

This module develops the formal theory of **Hurwitz series** `HurwitzSeries R` over a commutative semiring or ring `R`, following Keigher: elements are coefficient sequences `(a_n)_{n ∈ ℕ}` with pointwise addition, scalar multiplication, and the binomial Cauchy (Hurwitz) product `(a * b)_n = ∑ k ≤ n, (n choose k) * a_k * b_{n - k}`.

**Main declarations**

- `HurwitzSeries`, `HurwitzSeries.mk`, `HurwitzSeries.coeff_mk`, `HurwitzSeries.mk_coeff`, `HurwitzSeries.ext_coeff`, `HurwitzSeries.toPiEquiv`, `HurwitzSeries.toPiEquiv_apply`, `HurwitzSeries.toPiEquiv_symm_apply`: core carrier and coefficient equivalence with `ℕ → R`.
- `HurwitzSeries.instCommSemiring`, `HurwitzSeries.instCommRing`, `HurwitzSeries.instAlgebra`, `HurwitzSeries.C`, `HurwitzSeries.X`, `HurwitzSeries.constantCoeff`, `HurwitzSeries.coeff_X_pow`, `HurwitzSeries.map`: semiring, ring, and `R`-algebra structures, distinguished elements, and coefficient-ring functoriality.
- `HurwitzSeries.hadamardMul`, `HurwitzSeries.hadamardOne`, `HurwitzSeries.hadamardPow`, `HurwitzSeries.toPiAddEquiv`, `HurwitzSeries.isHadUnit_iff`: Hadamard (termwise) multiplication and unit characterization.
- `HurwitzSeries.invOfUnitFun`, `HurwitzSeries.invOfUnit`, `HurwitzSeries.mul_invOfUnit`, `HurwitzSeries.invOfUnit_mul`, `HurwitzSeries.isUnit_iff`: recursive Hurwitz inverse and unit characterization by invertible constant term.
- `HurwitzSeries.expSeq`, `HurwitzSeries.expSeq_zero`, `HurwitzSeries.expSeq_add`, `HurwitzSeries.hadamardMul_expSeq`, `HurwitzSeries.expSeq_mul_expSeq_neg`, `HurwitzSeries.isUnit_expSeq`: exponential sequences `(a ^ n)_{n ∈ ℕ}`.
- `HurwitzSeries.delta`, `HurwitzSeries.coeff_delta`, `HurwitzSeries.coeff_iterate_delta`, `HurwitzSeries.delta_C`, `HurwitzSeries.delta_X`, `HurwitzSeries.delta_expSeq`, `HurwitzSeries.map_delta`, `HurwitzSeries.delta_eq_zero_iff`, `HurwitzSeries.ker_delta`: unilateral shift derivation and constant-ring kernel characterization.
- `HurwitzSeries.toPowerSeriesEquiv`, `HurwitzSeries.toPowerSeriesAlgEquiv`, `HurwitzSeries.toPowerSeriesEquiv_delta`, `HurwitzSeries.toPowerSeriesEquiv_expSeq`, `HurwitzSeries.toFracPowerSeriesHom`, `HurwitzSeries.toFracPowerSeriesHom_injective`, `HurwitzSeries.instIsDomainOfCharZero`: divided-power isomorphism with `PowerSeries R` over `ℚ`-algebras, `FractionRing` embedding, and characteristic-zero domain theorem.
- `HurwitzSeries.X_sq_eq_zero_zmod_two`, `HurwitzSeries.not_isDomain_zmod_two`, `HurwitzSeries.nontrivial_hurwitzSeries_rat`, `HurwitzSeries.expSeq_witness_rat`, `HurwitzSeries.isDomain_hurwitzSeries_int`: modular non-domain and characteristic-zero witnesses.

**Literature-linked results**

- *theorem, close match* — Proves the theorems and lemmas in `PaperLib.RingTheory.HurwitzSeries.Basic` covering keigher's ring of Hurwitz series, divided-power shift derivation `δ`, Hadamard product, exponential sequences, and comparison with formal power series. (98 declarations; Keigher 1997; Keigher 1975; Keigher & Pritchard 2000; Benhissi & Koja 2012)

**Sources**: [Keigher 1997](https://doi.org/10.1080/00927879708825957), *On the ring of Hurwitz series*; [Keigher 1975](https://doi.org/10.2140/pjm.1975.59.99), *Adjunctions and comonads in differential algebra*; [Keigher & Pritchard 2000](https://doi.org/10.1016/s0022-4049(98)00099-1), *Hurwitz series as formal functions*; [Benhissi & Koja 2012](https://doi.org/10.1007/s11587-012-0128-2), *Basic properties of Hurwitz series rings*


