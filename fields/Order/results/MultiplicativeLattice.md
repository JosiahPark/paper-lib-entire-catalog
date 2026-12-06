# Multiplicative Lattice

Area `PaperLib.Order.MultiplicativeLattice` of DeepMind's PaperLib: 8 modules, 500 public theorems, 82 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 127 | Multiplicative Lattices, Compactly Generated Structure, Annihilators, and Spectra |
| `Constructions` | 57 | `V`-Lattices, Quotient Multiplicative Lattices, and Direct Products |
| `Noether` | 91 | Principal Elements, Noether Lattices, Restricted Cancellation, and the Ideal Lattice Bridge |
| `NonAssoc` | 38 | Multiplicative Lattices, Derived Powers, and Frame / Quantale Bridges |
| `Primary` | 67 | Primary Elements, Anderson `r`-Lattices, and the Ideal Lattice Bridge |
| `PrimeSpectrum` | 72 | Prime Spectrum and Spectrality of Multiplicative Lattices |
| `QuanticNucleus` | 42 | Quantale Homomorphisms and Quantic Nuclei |
| `Regular` | 6 | Von Neumann Regular Multiplicative Lattices |

### Multiplicative Lattices, Compactly Generated Structure, Annihilators, and Spectra

`PaperLib.Order.MultiplicativeLattice.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/Basic.lean) · 127 public theorems · 29 definitions · 1,262 lines

This module develops the foundational theory of commutative unital multiplicative lattices (commutative integral quantales) in the sense of Dilworth, Ward--Dilworth, Anderson, and Alarc\'on--Anderson--Jayaram, building directly on Mathlib's `CompleteLattice`, `CommMonoid`, `IsQuantale`, and `IsCompactlyGenerated` typeclasses.

**Main declarations**

- `MultiplicativeLattice.IsIntegral`: typeclass mixin encoding `(1 : L) = ⊤` in a multiplicative lattice (`CommMonoid L`, `CompleteLattice L`, `IsQuantale L`).
- `MultiplicativeLattice.IsNilpotent`, `MultiplicativeLattice.IsReduced`: nilpotent elements and reduced multiplicative lattices (`a ^ n = ⊥` for `n > 0` implies `a = ⊥`).
- `MultiplicativeLattice.IsCompactlyGeneratedMul`: typeclass mixin packaging compact generation, compactness of `⊤`, and closure of compact elements under binary multiplication.
- `MultiplicativeLattice.residual`, `MultiplicativeLattice.ann`: the residual `(a : b)` and annihilator `a⊥ = (⊥ : a)`, with full Galois-connection and calculus API (`le_residual_iff`, `ann_anti`, `le_ann_ann`, `ann_ann_ann`, `ann_ann_mul_eq_inf`, `ann_mul_le_ann_mul`).
- `MultiplicativeLattice.Annihilator`: the set of annihilator elements and its canonical `CompleteBooleanAlgebra` instance.
- `MultiplicativeLattice.IsProper`, `MultiplicativeLattice.IsMaximal`, `MultiplicativeLattice.IsPrime`, `MultiplicativeLattice.IsMinimalPrime`, `MultiplicativeLattice.IsMinimalPrimeOver`, `MultiplicativeLattice.IsSemiprime`, `MultiplicativeLattice.IsMeetIrreducible`, `MultiplicativeLattice.IsZeroDivisor`, `MultiplicativeLattice.IsDomain`, `MultiplicativeLattice.radical`, `MultiplicativeLattice.IsRadical`, `MultiplicativeLattice.jacobsonRadical`, `MultiplicativeLattice.IsSemisimple`: spectral notions, existence of maximal elements above every proper element, existence of minimal primes below a prime above an element, and the prime/minimal-prime intersection formula for `radical`.
- `MultiplicativeLattice.MulLatticeHom`: bundled multiplicative lattice homomorphisms preserving order, binary joins, binary meets, and multiplication.
- `MultiplicativeLattice.OfFrame`: canonical multiplicative lattice view of any `Order.Frame` with multiplication equal to binary meet `⊓`, plus concrete nontrivial witnesses on `Bool`, `Fin 3`, and `Bool × Bool`.

**Sources**: [Ward & Dilworth 1938](https://doi.org/10.1007/978-1-4899-3558-8_32), *Residuated Lattices*; [Dilworth 1962](https://doi.org/10.2140/pjm.1962.12.481), *Abstract commutative ideal theory*; [Anderson 1976](https://doi.org/10.1007/bf02485825), *Abstract commutative ideal theory without chain condition*; [Alarcón, Anderson & Jayaram 1995](https://doi.org/10.1007/bf01876923), *Some results on abstract commutative ideal theory*


### `V`-Lattices, Quotient Multiplicative Lattices, and Direct Products

`PaperLib.Order.MultiplicativeLattice.Constructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/Constructions.lean) · 57 public theorems · 10 definitions · 840 lines

Develops `V`-lattices (`MultiplicativeLattice.IsVLattice`), quotient multiplicative lattices (`MultiplicativeLattice.Quotient a`), and binary/indexed direct products (`Prod` and `Pi`) in the sense of Dilworth, Anderson, and Alarc\'on--Anderson--Jayaram.

**Main declarations**

- `MultiplicativeLattice.IsVLattice`, `MultiplicativeLattice.isVLattice_iff`, `MultiplicativeLattice.isVLattice_iff_axioms`, `MultiplicativeLattice.instIsVLatticeOfIsQuantale`, `MultiplicativeLattice.vMul_le_left`, `MultiplicativeLattice.vMul_le_right`, `MultiplicativeLattice.vMul_le_inf`, `MultiplicativeLattice.vMul_bot`, `MultiplicativeLattice.vBot_mul`, `MultiplicativeLattice.vPow_le_self`, `MultiplicativeLattice.vPow_anti`, `MultiplicativeLattice.vBot_pow`, `MultiplicativeLattice.finset_prod_le_of_mem`: `V`-lattices and elementary multiplication, power, and finite-product calculus.
- `MultiplicativeLattice.OfInf`, `MultiplicativeLattice.Diamond`, `MultiplicativeLattice.not_isQuantale_ofInf_diamond`: meet-multiplication `V`-lattice wrapper on any complete lattice and the five-element diamond counterexample (`¬ IsQuantale`).
- `MultiplicativeLattice.Quotient`, `MultiplicativeLattice.Quotient.equivIci`, `MultiplicativeLattice.Quotient.orderIsoIci`, `MultiplicativeLattice.isProper_quotient_iff`, `MultiplicativeLattice.Quotient.isCompactElement_iff`, `MultiplicativeLattice.Quotient.isZeroDivisor_iff`, `MultiplicativeLattice.Quotient.ne_bot_and_isZeroDivisor_iff`, `MultiplicativeLattice.Quotient.isCompactlyGeneratedMul`, `MultiplicativeLattice.Quotient.val_radical`: quotient multiplicative lattices `L / a`.
- `MultiplicativeLattice.instProdIsQuantale`, `MultiplicativeLattice.instProdIsIntegral`, `MultiplicativeLattice.instProdIsVLattice`, `MultiplicativeLattice.instProdIsCompactlyGeneratedMul`, `MultiplicativeLattice.isCompactElement_prod_iff`, `MultiplicativeLattice.residual_prod`, `MultiplicativeLattice.radical_prod`, `MultiplicativeLattice.instPiIsQuantale`, `MultiplicativeLattice.instPiIsIntegral`, `MultiplicativeLattice.instPiIsVLattice`, `MultiplicativeLattice.instPiIsCompactlyGeneratedMul`, `MultiplicativeLattice.isCompactElement_pi_iff`, `MultiplicativeLattice.residual_pi`, `MultiplicativeLattice.radical_pi`: direct products.

**Sources**: [Alarcón, Anderson & Jayaram 1995](https://doi.org/10.1007/bf01876923), *Some results on abstract commutative ideal theory*; [Dilworth 1962](https://doi.org/10.2140/pjm.1962.12.481), *Abstract commutative ideal theory*; [Anderson 1976](https://doi.org/10.1007/bf02485825), *Abstract commutative ideal theory without chain condition*


### Principal Elements, Noether Lattices, Restricted Cancellation, and the Ideal Lattice Bridge

`PaperLib.Order.MultiplicativeLattice.Noether` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/Noether.lean) · 91 public theorems · 11 definitions · 1,124 lines

This module develops Dilworth's theory of principal elements, primary decomposition, Nakayama's lemma, and Krull's intersection theorem in Noether lattices, together with Wells's restricted cancellation law and the canonical bridge equipping the lattice `Ideal R` of ideals of any commutative ring with its multiplicative-lattice and Noether-lattice instances.

**Main declarations**

- `MultiplicativeLattice.IsMeetPrincipal`, `MultiplicativeLattice.IsJoinPrincipal`, `MultiplicativeLattice.IsPrincipalElement`: Dilworth's meet-principal, join-principal, and principal elements, with closure under `⊥`, `⊤`, binary multiplication, and powers (`MultiplicativeLattice.isPrincipalElement_bot`, `MultiplicativeLattice.isPrincipalElement_top`, `MultiplicativeLattice.IsMeetPrincipal.mul`, `MultiplicativeLattice.IsJoinPrincipal.mul`, `MultiplicativeLattice.IsPrincipalElement.mul`, `MultiplicativeLattice.IsPrincipalElement.pow`).
- `MultiplicativeLattice.IsPrincipallyGenerated`, `MultiplicativeLattice.IsNoetherLattice`: principally generated multiplicative lattices and Dilworth Noether lattices (modular, principally generated, ascending chain condition), with the canonical compactly generated multiplicative instance `MultiplicativeLattice.instIsCompactlyGeneratedMulOfIsNoetherLattice` and finite principal generation `MultiplicativeLattice.exists_finset_isPrincipalElement_sup_eq`.
- `MultiplicativeLattice.IsQuasiLocal`, `MultiplicativeLattice.IsQuasiLocalWith`, `MultiplicativeLattice.IsLocalNoetherLattice`, `MultiplicativeLattice.IsMaximalPrime`: quasi-local and local Noether lattices, unique-maximal-element characterizations, and equivalence of maximal primes with maximal elements (`MultiplicativeLattice.isMaximalPrime_iff_isMaximal`).
- `MultiplicativeLattice.IsRestrictedCancellative`, `MultiplicativeLattice.le_of_mul_le_of_isRestrictedCancellative`, `MultiplicativeLattice.le_self_of_mul_le_sq_of_isRestrictedCancellative`: Wells's restricted cancellation law and order-cancellation lemmas.
- `MultiplicativeLattice.IsPrimaryElement`, `MultiplicativeLattice.IsPrimaryElement.of_infIrred`, `MultiplicativeLattice.exists_finset_isPrimaryElement_inf_eq`, `MultiplicativeLattice.residual_sup_eq_top_of_le_sup_mul`, `MultiplicativeLattice.ann_sup_eq_top_of_le_mul`, `MultiplicativeLattice.le_of_le_jacobsonRadical_of_le_sup_mul`, `MultiplicativeLattice.eq_bot_of_le_jacobsonRadical_of_le_mul`, `MultiplicativeLattice.sup_mul_iInf_sup_pow_eq`, `MultiplicativeLattice.mul_iInf_pow_eq_iInf_pow`, `MultiplicativeLattice.iInf_pow_eq_bot_of_le_jacobsonRadical`, `MultiplicativeLattice.iInf_pow_eq_bot_of_isLocalNoetherLattice`, `MultiplicativeLattice.iInf_pow_eq_bot_of_isDomain`: primary decomposition, Nakayama's lemma, and Dilworth's Krull intersection theorem in Noether lattices.
- `Ideal.instIsQuantale`, `Ideal.instIsIntegral`, `Ideal.instIsCompactlyGeneratedMul`, `Ideal.residual_eq_colon`, `Ideal.ann_eq_annihilator`, `Ideal.multiplicativeLatticeRadical_eq_radical`, `Ideal.isPrincipalElement_span_singleton`, `Ideal.instIsPrincipallyGenerated`, `Ideal.instIsNoetherLattice`: canonical multiplicative-lattice and Noether-lattice structures on `Ideal R` for any commutative ring `R`, with concrete witnesses on `ZMod n` and `Localization.AtPrime (Ideal.span {(2 : ℤ)})`.

**Sources**: [Dilworth 1962](https://doi.org/10.2140/pjm.1962.12.481), *Abstract commutative ideal theory*; [Wells 1972](https://doi.org/10.4064/fm-75-3-235-247), *The restricted cancellation law in a Noether lattice*; [Janowitz 1970](https://doi.org/10.2140/pjm.1970.33.653), *Principal multiplicative lattices*; [Anderson 1976](https://doi.org/10.1007/bf02485825), *Abstract commutative ideal theory without chain condition*


### Multiplicative Lattices, Derived Powers, and Frame / Quantale Bridges

`PaperLib.Order.MultiplicativeLattice.NonAssoc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/NonAssoc.lean) · 38 public theorems · 4 definitions · 384 lines

This module develops the theory of (non-associative, non-commutative) multiplicative lattices: complete lattices `(L, ≤, *)` whose multiplication distributes over arbitrary suprema on both sides and satisfies `a * b ≤ a ⊓ b`. It also establishes the derived square-power sequence `derivedPow c n` (`c^{(0)} = c`, `c^{(n+1)} = c^{(n)} * c^{(n)}`) and canonical bridges from frames (`Order.InfMulLattice`) and integral quantales (`Order.IsMulLattice.ofIsQuantale`).

**Main declarations**

- `Order.IsMulLattice`: typeclass mixin for complete lattices with two-sided sup-distributive multiplication satisfying `a * b ≤ a ⊓ b`, with `Order.isMulLattice_iff` and `Order.isMulLattice_def`.
- `Order.MulLattice.mul_sSup`, `Order.MulLattice.sSup_mul`, `Order.MulLattice.mul_le_inf`, `Order.MulLattice.mul_le_left`, `Order.MulLattice.mul_le_right`, `Order.MulLattice.mul_bot`, `Order.MulLattice.bot_mul`, `Order.MulLattice.mul_sup`, `Order.MulLattice.sup_mul`, `Order.MulLattice.mul_iSup`, `Order.MulLattice.iSup_mul`, `Order.MulLattice.mul_mono_left`, `Order.MulLattice.mul_mono_right`, `Order.MulLattice.mul_mono`, `Order.MulLattice.finset_sup_mul`, `Order.MulLattice.mul_finset_sup`: algebraic API for multiplicative lattices without associativity or commutativity.
- `Order.MulLattice.derivedPow`, `Order.MulLattice.derivedPow_zero`, `Order.MulLattice.derivedPow_succ`, `Order.MulLattice.derivedPow_antitone`, `Order.MulLattice.derivedPow_le_self`, `Order.MulLattice.isCompactElement_derivedPow`: the derived square-power sequence and its monotonicity and compactness properties.
- `Order.IsMulLattice.ofIsQuantale`: integral quantale bridge.
- `Order.InfMulLattice`, `Order.InfMulLattice.equiv`, `Order.InfMulLattice.instIsMulLattice`, `Order.InfMulLattice.instIsCompactlyGenerated`: multiplicative lattice structure `(L, ≤, ⊓)` on any `Order.Frame L`.

**Sources**: [Facchini, Finocchiaro & Janelidze 2022](https://doi.org/10.1007/s00012-021-00764-z), *Abstractly constructed prime spectra*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Ward & Dilworth 1938](https://doi.org/10.1007/978-1-4899-3558-8_32), *Residuated Lattices*


### Primary Elements, Anderson `r`-Lattices, and the Ideal Lattice Bridge

`PaperLib.Order.MultiplicativeLattice.Primary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/Primary.lean) · 67 public theorems · 8 definitions · 812 lines

This module develops radical calculus, primary and weakly primary spectral elements, Dilworth principal elements, Anderson `r`-lattices, and the canonical multiplicative-lattice realization of commutative ideal theory, building on `PaperLib.Order.MultiplicativeLattice.Basic` and `PaperLib.RingTheory.Ideal.Colon`.

**Main declarations**

- `MultiplicativeLattice.sup_pow_add_le`, `MultiplicativeLattice.compact_le_radical_iff`, `MultiplicativeLattice.radical_top`, `MultiplicativeLattice.radical_bot`, `MultiplicativeLattice.radical_bot_eq_bot_iff_isReduced`, `MultiplicativeLattice.radical_idem`, `MultiplicativeLattice.radical_mul`, `MultiplicativeLattice.radical_inf`, `MultiplicativeLattice.radical_pow`, `MultiplicativeLattice.radical_mul_radical_le`, `MultiplicativeLattice.mul_radical_le_radical_mul`, `MultiplicativeLattice.radical_sup_radical`, `MultiplicativeLattice.radical_finset_inf`: compact radical membership and radical calculus.
- `MultiplicativeLattice.IsPrimary`, `MultiplicativeLattice.IsWeaklyPrime`, `MultiplicativeLattice.IsWeaklyPrimary`, `MultiplicativeLattice.IsPrime.isPrimary`, `MultiplicativeLattice.IsPrime.isWeaklyPrime`, `MultiplicativeLattice.IsPrimary.isWeaklyPrimary`, `MultiplicativeLattice.IsWeaklyPrime.isWeaklyPrimary`, `MultiplicativeLattice.isWeaklyPrime_bot`, `MultiplicativeLattice.isWeaklyPrimary_bot`, `MultiplicativeLattice.IsPrimary.isPrime_radical`, `MultiplicativeLattice.isPrimary_of_isMaximal_radical`, `MultiplicativeLattice.IsPrimary.inf`: primary, weakly prime, and weakly primary elements and primary calculus.
- `MultiplicativeLattice.IsMeetPrincipalElem`, `MultiplicativeLattice.IsJoinPrincipalElem`, `MultiplicativeLattice.IsPrincipalElem`, `MultiplicativeLattice.IsPrincipalElemGenerated`, `MultiplicativeLattice.IsRLattice`, `MultiplicativeLattice.IsPrincipalElem.isCompactElement`, `MultiplicativeLattice.isCompactElement_iff_exists_finset_sup_isPrincipalElem`, `MultiplicativeLattice.IsRLattice.toIsCompactlyGeneratedMul`: Dilworth principal elements, principally generated lattices, Anderson `r`-lattices, and Anderson's compactness theorem.
- `MultiplicativeLattice.instIdealIsIntegral`, `MultiplicativeLattice.instIdealIsCompactlyGeneratedMul`, `MultiplicativeLattice.residual_ideal_eq`, `MultiplicativeLattice.radical_ideal_eq`, `MultiplicativeLattice.isProper_ideal_iff`, `MultiplicativeLattice.isPrime_ideal_iff`, `MultiplicativeLattice.isPrimary_ideal_iff`, `MultiplicativeLattice.isReduced_ideal_iff`, `MultiplicativeLattice.isPrincipalElem_ideal_span_singleton`, `MultiplicativeLattice.instIdealIsPrincipalElemGenerated`, `MultiplicativeLattice.instIdealIsRLattice`: canonical instances and bridge for `Ideal R`, plus concrete witnesses on `Ideal ℤ` and `Ideal (ZMod 6)`.

**Sources**: [Anderson 1976](https://doi.org/10.1007/bf02485825), *Abstract commutative ideal theory without chain condition*; [Anderson & Smith 2003](https://openalex.org/W3215950710), *Weakly prime ideals*; [Atani & Farzalipour 2005](https://doi.org/10.1515/gmj.2005.423), *On Weakly Primary Ideals*; [Dilworth 1962](https://doi.org/10.2140/pjm.1962.12.481), *Abstract commutative ideal theory*


### Prime Spectrum and Spectrality of Multiplicative Lattices

`PaperLib.Order.MultiplicativeLattice.PrimeSpectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/PrimeSpectrum.lean) · 72 public theorems · 8 definitions · 871 lines

This module develops the prime spectrum `Order.MulLattice.PrimeSpectrum L` of a multiplicative lattice `L`, its Zariski-type spectral topology generated by zero loci `zeroLocus a` and basic opens `basicOpen a`, the radical Galois connection and anti-isomorphism with closed subsets, unconditional $T_0$ separation and sobriety (`QuasiSober`), Noetherianity under ACC (`WellFoundedGT`), the Facchini--Finocchiaro--Janelidze spectrality theorem, and domain-authentic positive and negative witnesses on `InfMulLattice (Set (Fin 2))` and `InfMulLattice (Set ℕ)`.

**Main declarations**

- `Order.MulLattice.IsPrime`, `Order.MulLattice.isPrime_def`, `Order.MulLattice.isPrime_iff`, `Order.MulLattice.IsPrime.inf_le_iff`, `Order.MulLattice.IsPrime.mul_le_iff`, `Order.MulLattice.IsPrime.derivedPow_le_iff`, `IsCoatom.isPrime_iff`: prime elements and coatom characterization.
- `Order.MulLattice.PrimeSpectrum`, `Order.MulLattice.zeroLocus`, `Order.MulLattice.basicOpen`, `Order.MulLattice.PrimeSpectrum.instTopologicalSpace`, `Order.MulLattice.isOpen_basicOpen`, `Order.MulLattice.isClosed_zeroLocus`: the prime spectrum and its spectral topology.
- `Order.MulLattice.radical`, `Order.MulLattice.vanishingElement`, `Order.MulLattice.closure_eq_zeroLocus_vanishingElement`, `Order.MulLattice.radicalOrderIsoCloseds`: radical Galois connection and order anti-isomorphism between radical elements and closed subsets.
- `Order.MulLattice.PrimeSpectrum.instT0Space`, `Order.MulLattice.PrimeSpectrum.instQuasiSober`, `Order.MulLattice.closed_isIrreducible_eq_range_zeroLocus`, `Order.MulLattice.zeroLocus_mem_irreducibleComponents_iff`: $T_0$ separation, sobriety, irreducible closed sets, and minimal primes.
- `Order.MulLattice.noetherianSpace_of_wellFoundedGT`, `Order.MulLattice.spectralSpace_of_wellFoundedGT`: Noetherianity and spectrality under ACC.
- `Order.MulLattice.exists_isPrime_le_not_derivedPow_le`, `Order.MulLattice.isCompact_basicOpen_of_derivedPow`, `Order.MulLattice.spectralSpace_of_isCompactElement_top`: Facchini--Finocchiaro--Janelidze spectrality theorem for compactly generated multiplicative lattices with compact top and multiplicatively closed compact elements.
- `Order.MulLattice.nontrivial_primeSpectrum_infMulLattice_set_fin_two`, `Order.MulLattice.spectralSpace_infMulLattice_set_fin_two`, `Order.MulLattice.not_isCompactElement_top_infMulLattice_set_nat`, `Order.MulLattice.primeSpectrumInfMulLatticeSetNatHomeomorph`, `Order.MulLattice.discreteTopology_primeSpectrum_infMulLattice_set_nat`, `Order.MulLattice.not_compactSpace_primeSpectrum_infMulLattice_set_nat`, `Order.MulLattice.not_spectralSpace_primeSpectrum_infMulLattice_set_nat`: positive witness on `Set (Fin 2)` and sharpness counterexample on `Set ℕ`.

**Sources**: [Facchini, Finocchiaro & Janelidze 2022](https://doi.org/10.1007/s00012-021-00764-z), *Abstractly constructed prime spectra*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*; [Banaschewski & Harting 1985](https://doi.org/10.1112/plms/s3-50.3.385), *Lattice Aspects of Radical Ideals and Choice Principles*


### Quantale Homomorphisms and Quantic Nuclei

`PaperLib.Order.MultiplicativeLattice.QuanticNucleus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/QuanticNucleus.lean) · 42 public theorems · 11 definitions · 534 lines

This module develops multiplicative lattice (quantale) homomorphisms and quantic nuclei in the sense of Niefield--Rosenthal and Banaschewski--Harting, including the quotient multiplicative lattice on the fixed-point set of a quantic nucleus, the canonical factorization of any surjective quantale homomorphism, and the frame structure and compactness criterion on fixed points of localic nuclei.

**Main declarations**

- `MultiplicativeLattice.QuantaleHom`, `MultiplicativeLattice.QuantaleIso`: bundled multiplicative lattice homomorphisms (preserving arbitrary joins, multiplication, and `⊤`) and isomorphisms.
- `MultiplicativeLattice.QuanticNucleus`: a closure operator $j : L \to L$ satisfying $j(a) j(b) \le j(a b)$ (Niefield--Rosenthal).
- `MultiplicativeLattice.QuanticNucleus.Fixed`: the fixed-point subtype $\{x : L \mid j(x) = x\}$ equipped with its complete lattice, commutative monoid ($a \odot b = j(a b)$), quantale, and `MultiplicativeLattice.IsIntegral` instances.
- `MultiplicativeLattice.QuanticNucleus.toFixedHom`: the canonical surjective multiplicative lattice homomorphism $j : L \to L_j$.
- `MultiplicativeLattice.QuanticNucleus.ofSurjectiveHom`, `MultiplicativeLattice.QuanticNucleus.fixedIsoOfSurjective`: every surjective multiplicative lattice homomorphism $\phi : L \to L'$ factors up to multiplicative lattice isomorphism through the quantic nucleus $j_\phi = \phi_* \circ \phi$.
- `MultiplicativeLattice.QuanticNucleus.Fixed.frameOfLocalic`, `MultiplicativeLattice.QuanticNucleus.Fixed.isCompactElement_top_of_reflects_top`: frame structure and Banaschewski--Harting compactness on fixed points of localic / multiplicative nuclei.

**Sources**: [Niefield & Rosenthal 1988](https://doi.org/10.1017/s0305004100065403), *Constructing locales from quantales*; [Banaschewski & Harting 1985](https://doi.org/10.1112/plms/s3-50.3.385), *Lattice Aspects of Radical Ideals and Choice Principles*; [Kruml & Paseka 2008](https://doi.org/10.1016/s1570-7954(07)05006-1), *Algebraic and Categorical Aspects of Quantales*; [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Von Neumann Regular Multiplicative Lattices

`PaperLib.Order.MultiplicativeLattice.Regular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/MultiplicativeLattice/Regular.lean) · 6 public theorems · 1 definitions · 135 lines

This module develops the theory of von Neumann regular multiplicative lattices in the sense of Alarcón, Anderson, and Jayaram (1995): multiplicative lattices in which every compact element is complemented. In a compact-product-generated regular multiplicative lattice, multiplication coincides with binary meet, every prime element is maximal, every element equals its radical, and every element is a meet of maximal elements.

**Main declarations**

- `MultiplicativeLattice.IsRegular`: predicate asserting that every compact element of a complete lattice is complemented (`IsComplemented`).
- `MultiplicativeLattice.isRegular_iff`: unfolding characterization of `IsRegular`.
- `MultiplicativeLattice.mul_eq_inf_of_isComplemented`: in a multiplicative lattice, any complemented element `c` satisfies `c * a = c ⊓ a`.
- `MultiplicativeLattice.mul_eq_inf_of_isRegular`: in a compact-product-generated regular multiplicative lattice, `a * b = a ⊓ b` for all `a, b`.
- `MultiplicativeLattice.isMaximal_of_isPrime_of_isRegular`: in a compact-product-generated regular multiplicative lattice, every prime element is maximal.
- `MultiplicativeLattice.radical_eq_self_of_isRegular`: in a compact-product-generated regular multiplicative lattice, `radical a = a` for all `a`.
- `MultiplicativeLattice.eq_sInf_isMaximal_of_isRegular`: Alarcón–Anderson–Jayaram representation theorem: every element of a compact-product-generated regular multiplicative lattice is the meet of all maximal elements above it.

**Sources**: [Alarcón, Anderson & Jayaram 1995](https://doi.org/10.1007/bf01876923), *Some results on abstract commutative ideal theory*; [Anderson 1976](https://doi.org/10.1007/bf02485825), *Abstract commutative ideal theory without chain condition*


