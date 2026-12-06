# Ramification Inertia

Area `PaperLib.NumberTheory.RamificationInertia` of DeepMind's PaperLib: 1 modules, 27 public theorems, 1 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PrimeSplitting` | 27 | Prime Ideal Factorization, Galois Uniformity, and Tower Splitting |

### Prime Ideal Factorization, Galois Uniformity, and Tower Splitting

`PaperLib.NumberTheory.RamificationInertia.PrimeSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RamificationInertia/PrimeSplitting.lean) · 27 public theorems · 1 definitions · 522 lines

This module develops prime ideal factorization, the fundamental ramification–inertia identity, Galois uniformity of ramification and inertia in integral closures, and canonical two-step tower fiber decompositions and degree-sum identities directly on `Ideal` carriers:

1. **Quotient rank and prime ideal factorization**: for any prime ideal `P` of a `D`-algebra `R` lying over an ideal `p` of `D`, the inertia degree `P.inertiaDeg D` equals the quotient rank `Module.finrank (D ⧸ p) (R ⧸ P)` (including `p = ⊥`). In an integral torsion-free extension `D ⊆ R` from a domain `D` of Krull dimension at most `1` into a Dedekind domain `R`, every prime ideal `p` of `D` factors as `p.map (algebraMap D R) = ∏ᶠ P ∈ p.primesOver R, P ^ P.ramificationIdx D`.
2. **Fundamental ramification–inertia identity in fraction-field extensions**: for a finite module extension `R` over a Dedekind domain `D` with fraction fields `K = Frac(D)` and `F = Frac(R)`, `∑ᶠ P ∈ p.primesOver R, P.ramificationIdx D * P.inertiaDeg D = Module.finrank K F` for every prime ideal `p` of `D` (including `p = ⊥`), with specializations to the integral closure `R` of `D` in a finite separable extension `F / K`, unramified primes, and a non-tautology witness at `p = ⊥` in `ℤ` showing that `normalizedFactors` multiplicity counts give `0 ≠ [ℚ : ℚ]`.
3. **Galois uniformity**: when `F / K` is finite Galois and `R` is the integral closure of an integrally closed domain `D` in `F`, all primes of `R` above `p` share the common ramification index `p.ramificationIdxIn R` and inertia degree `p.inertiaDegIn R`; when `D` is a Dedekind domain, `p.ramificationIdxIn R * p.inertiaDegIn R * (p.primesOver R).ncard = Module.finrank K F`.
4. **Two-step tower fiber equivalence and ramification–inertia identities**: for any scalar tower `A → B → C`, `Ideal.primesOverTowerEquiv` identifies `(Σ q : p.primesOver B, q.1.primesOver C)` with `p.primesOver C` via contraction to `B`, yielding fiberwise and global `finsum` tower identities culminating in `∑ᶠ r ∈ p.primesOver C, r.ramificationIdx A * r.inertiaDeg A = Module.finrank A B * Module.finrank B C`.

**Main declarations**

- `Ideal.inertiaDeg_eq_finrank_quotient`: `P.inertiaDeg D = Module.finrank (D ⧸ p) (R ⧸ P)` for any prime ideal `P` lying over `p`.
- `Ideal.map_algebraMap_eq_finprod_pow_of_isPrime`, `Ideal.map_algebraMap_eq_finsetProd_pow_of_isPrime`: prime ideal factorization `p.map (algebraMap D R) = ∏ᶠ P ∈ p.primesOver R, P ^ P.ramificationIdx D` (and its `Finset` form) for all prime ideals `p` (including `⊥`).
- `Ideal.sum_ramification_inertia_eq_finrank_fractionRing`, `Ideal.finsum_ramification_inertia_eq_finrank_fractionRing`: fundamental identity `∑ P, e(P/p) f(P/p) = [F : K]` in fraction-field extensions over a Dedekind domain.
- `Ideal.primesOver_finite_of_isIntegralClosure`, `Ideal.map_algebraMap_eq_finprod_pow_of_isIntegralClosure`, `Ideal.map_algebraMap_eq_finsetProd_pow_of_isIntegralClosure`, `Ideal.sum_ramification_inertia_of_isIntegralClosure`, `Ideal.finsum_ramification_inertia_of_isIntegralClosure`: finiteness of `primesOver`, prime ideal factorization, and the fundamental ramification–inertia identity in the integral closure `R` of a Dedekind domain `D` inside a finite separable extension `F / K`.
- `Ideal.finsum_ramification_inertia_of_forall_ramificationIdx_eq_one`: unramified specialization reducing `∑ᶠ P ∈ p.primesOver R, e(P/p) f(P/p)` to `∑ᶠ P ∈ p.primesOver R, f(P/p)`.
- `Int.finsum_normalizedFactors_count_mul_inertiaDeg_bot`, `Int.finsum_ramification_inertia_bot_ne_finrank`: boundary witness at `⊥ : Ideal ℤ` showing that `normalizedFactors` multiplicity counts give `0 ≠ Module.finrank ℚ ℚ`.
- `Ideal.ramificationIdx_eq_of_isGalois`, `Ideal.inertiaDeg_eq_of_isGalois`, `Ideal.ramificationIdxIn_eq_ramificationIdx_of_isGalois`, `Ideal.inertiaDegIn_eq_inertiaDeg_of_isGalois`, `Ideal.ramificationIdxIn_mul_inertiaDegIn_mul_ncard_primesOver`: Galois uniformity of ramification indices and inertia degrees in integral closures and the identity `e f g = [F : K]`.
- `Ideal.primesOverTowerEquiv`, `Ideal.primesOverTowerEquiv_def`, `Ideal.primesOverTowerEquiv_apply_coe`, `Ideal.primesOverTowerEquiv_symm_apply_fst_coe`, `Ideal.primesOverTowerEquiv_symm_apply_snd_coe`: explicit equivalence `(Σ q : p.primesOver B, q.1.primesOver C) ≃ p.primesOver C` in a scalar tower `A → B → C`.
- `Ideal.ramificationIdx_mul_inertiaDeg_tower`, `Ideal.finsum_ramification_inertia_tower_fiber`, `Ideal.finsum_ramification_inertia_tower_fiber_eq_mul_finrank`, `Ideal.finsum_ramification_inertia_tower`, `Ideal.finsum_primesOver_tower_eq_mul_finrank`: local and global two-step tower multiplicativity identities for `e * f` sums.

**Literature-linked results**

- *theorem, exact match* — Fundamental identity ∑ e_i f_i = [L : K], Galois uniformity [L : K] = e f g, and multiplicative transitivity in two-step field towers. (27 declarations; Neukirch 1999; Serre 1979)

**Sources**: [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


