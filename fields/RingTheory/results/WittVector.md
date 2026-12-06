# Witt Vector

Area `PaperLib.RingTheory.WittVector` of DeepMind's PaperLib: 20 modules, 1,046 public theorems, 300 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArtinSchreierWitt` | 84 | Artin–Schreier–Witt Operators, Prime Fixed Subrings, Exact Sequences, and Cyclic `p^n`-Cokernels |
| `BoundedPrismNygaardFilt/BoundedPrismNygaard` | 87 | `δ`-Rings, Oriented Bounded Prisms, and the Nygaard Filtration |
| `CohenRing` | 39 | Cohen Rings for Arbitrary Fields and Complete DVR Cardinalities |
| `CuntzDeninger` | 85 | The Cuntz–Deninger Construction of `p`-Typical Witt Vectors |
| `Dwork` | 37 | Ghost Map Injectivity, Frobenius Lifts, and Dwork's Integrality Lemma |
| `FrobeniusRigidity` | 17 | Invariant Witt Derivation and Frobenius Subalgebra Rigidity |
| `GaloisRing/Basic` | 41 | Galois Rings: Local Ideal Structure, Teichmüller Expansions, and Principal Unit Filtration |
| `GaloisRing/Categoricity` | 14 | Galois Rings: Generalized Frobenius Trace and Categoricity |
| `GaloisRing/Characters` | 50 | Additive and Multiplicative Characters and Gauss Sums over Galois Rings |
| `GaloisRing/IdealChain` | 40 | Galois Rings: Truncated `p`-adic Valuation, Principal Ideal Chain, and Quasi-Frobenius Structure |
| `GaloisRing/PolynomialQuotient` | 42 | Polynomial-Quotient Realization of Galois Rings |
| `HopfAlgebra` | 59 | Coordinate Hopf Algebra of Witt Vectors and Grading Operators |
| `LambdaRing/Basic` | 59 | $\Lambda$-Rings, Wilkerson $\delta$-Ring Bridge, Toric & Chebyshev $\Lambda$-Rings, and Perfection |
| `LambdaRing/BigWittRing` | 34 | Big Witt Rings, Ghost Homomorphisms, and Frobenius |
| `LambdaRing/BigWittVector` | 70 | Big Witt Vectors, Ghost Coordinates, Newton Recurrence, and Verschiebung |
| `LambdaRing/SpecialLambdaRing` | 35 | Special $\Lambda$-Rings, Knutson's $\Lambda$-Structure, and Wilkerson's Criterion |
| `ReducedDefiningTower` | 52 | Reduced Artin–Schreier–Witt Defining Equations, Upper Breaks, and Genus Stability |
| `StrictRing` | 51 | Universal Adjunction of Perfect Witt Rings and Structure of Strict `p`-Rings |
| `Truncated` | 84 | Truncated Witt Towers, Operators, Ghost Morphisms, and Characteristic-Free Units |
| `UniformTiltWittInterop/FontaineWittBridge` | 66 | Interoperability of Uniform Perfectoid Tilts, Fontaine's `θ`, and Cuntz–Deninger Witt Vectors |

### Artin–Schreier–Witt Operators, Prime Fixed Subrings, Exact Sequences, and Cyclic `p^n`-Cokernels

`PaperLib.RingTheory.WittVector.ArtinSchreierWitt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/ArtinSchreierWitt.lean) · 84 public theorems · 16 definitions · 992 lines

Artin–Schreier–Witt theory on `WittVector p R` and `TruncatedWittVector p n R` in characteristic `p`: characteristic `p ^ n` and `(ZMod (p ^ n))`-modules; operators `F - id` and `F_n - id`, prime Witt embeddings, Frobenius-fixed subrings, and cokernels; intertwining, domain kernel rigidity, and `ZMod p × ZMod p` counterexamples; four-way surjectivity `TFAE`, exact sequences, and cokernels.

**Main declarations**

- `TruncatedWittVector.charP_pow`, `TruncatedWittVector.natCast_pow_char_eq_zero`, `TruncatedWittVector.instModuleZModPow`.
- `WittVector.artinSchreierWitt`, `TruncatedWittVector.artinSchreierWitt`, `WittVector.primeWittHom`, `TruncatedWittVector.primeWittHom`, `WittVector.frobeniusFixedSubring`, `TruncatedWittVector.frobeniusFixedSubring`, `WittVector.ArtinSchreierWittCoker`, `TruncatedWittVector.ArtinSchreierWittCoker`, `WittVector.artinSchreierWittCokerMk`, `TruncatedWittVector.artinSchreierWittCokerMk`.
- `WittVector.padicIntEquivFrobeniusFixedSubring`, `TruncatedWittVector.zmodPowEquivFrobeniusFixedSubring`, `WittVector.teichmuller_prod_zmod_mem_ker_and_notMem_range_primeWittHom`, `TruncatedWittVector.teichmuller_prod_zmod_mem_ker_and_notMem_range_primeWittHom`.
- `WittVector.artinSchreierWitt_surjective_tfae`, `WittVector.artinSchreierWitt_surjective_iff`, `TruncatedWittVector.artinSchreierWitt_surjective_iff`, `WittVector.exact_primeWittHom_artinSchreierWitt`, `TruncatedWittVector.exact_primeWittHom_artinSchreierWitt`, `WittVector.artinSchreierWittCokerZModAddEquiv`, `TruncatedWittVector.artinSchreierWittCokerOneLinearEquiv`, `TruncatedWittVector.artinSchreierWittCokerZModLinearEquiv`.

**Literature-linked results**

- *theorem, exact match* — Artin-Schreier-Witt maps F - id, prime embeddings, Frobenius-fixed subrings, cokernels, and identifications with ℤ_p and ℤ/p^nℤ. (9 declarations; Witt 1937; Serre 1979; Thomas 2008)
- *theorem, exact match* — Characteristic p^n of W_n(R), exactness of 0 → ℤ/p^nℤ → W_n(R) → W_n(R) → 0 over domains and Artin-Schreier closed fields, and finite-field cokernel cardinality. (6 declarations; Witt 1937; Serre 1979; Thomas 2008)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; Serre 1968, *Corps locaux*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad p^n. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p*; [Thomas 2008](https://doi.org/10.5802/jtnb.514), *Ramification groups in Artin-Schreier-Witt extensions*


### `δ`-Rings, Oriented Bounded Prisms, and the Nygaard Filtration

`PaperLib.RingTheory.WittVector.BoundedPrismNygaardFilt.BoundedPrismNygaard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/BoundedPrismNygaardFilt/BoundedPrismNygaard.lean) · 87 public theorems · 48 definitions · 1,395 lines

This module develops the foundational commutative algebra of Joyal–Bhatt–Scholze `p`-typical `δ`-rings, oriented bounded prisms, and the multiplicative decreasing Nygaard filtration together with its Frobenius-twist exactness and explicit crystalline and Breuil–Kisin witnesses.

**Main declarations**

- `RingTheory.PrismNygaardReesSen.DeltaRingStruct`: bundled `p`-typical `δ`-ring structure with Frobenius lift, equivalence with `DeltaRing p A`, `p`-torsion-free Frobenius-lift equivalence `equivFrobeniusLift`, rank-two Witt-vector section equivalence `equivWittTwoSection`, and functoriality (`IsHom`).
- `RingTheory.PrismNygaardReesSen.OrientedBoundedPrism`: bundled oriented bounded prism `(A, (d))` bridging to `IsBoundedPrism` and `IsOrientablePrism`, generator uniqueness up to units, and crystalline prism construction.
- `RingTheory.PrismNygaardReesSen.nygaardIdeal`, `RingTheory.PrismNygaardReesSen.nygaardFiltration`, `RingTheory.PrismNygaardReesSen.FrobeniusTwistMod`, `RingTheory.PrismNygaardReesSen.nygaardTwistSubmodule`, `RingTheory.PrismNygaardReesSen.nygaardFiltration_multiplicative_idealDiv`, and `RingTheory.PrismNygaardReesSen.nygaardGradedPiece_frobeniusTwist_iso`.
- Explicit evaluations on the crystalline prism `(ℤ_[p], (p))` and Breuil–Kisin Eisenstein prisms `(ℤ_[p]⟦X⟧, (E))`, including sharp witnesses separating the untwisted and Frobenius-twisted `d`-divisibility properties of the Nygaard filtration.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, exact match* — Bundled δ-ring structure, W₂-section equivalence, distinguished elements, oriented bounded prisms, Nygaard filtration, divided Frobenius map, and crystalline/Breuil-Kisin prisms. (10 declarations; Bhatt & Scholze 2022; Bhatt, Morrow & Scholze 2019; Borger 2011)
- *theorem, exact match* — Frobenius lift congruence, distinguished-element characterization, multiplicativity of the Nygaard filtration, Frobenius-twist graded isomorphism, and derived completeness of ℤ_p. (6 declarations; Bhatt & Scholze 2022; Bhatt, Morrow & Scholze 2019; Yekutieli 2021)

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Bhatt & Scholze 2022](https://doi.org/10.4007/annals.2022.196.3.5), *Prisms and prismatic cohomology*; [Bhatt, Morrow & Scholze 2019](https://doi.org/10.1007/s10240-019-00106-9), *Topological Hochschild homology and integral p-adic Hodge theory*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*; [Yekutieli 2021](https://doi.org/10.1016/j.jalgebra.2021.04.033), *Weak proregularity, derived completion, adic flatness, and prisms*


### Cohen Rings for Arbitrary Fields and Complete DVR Cardinalities

`PaperLib.RingTheory.WittVector.CohenRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/CohenRing.lean) · 39 public theorems · 11 definitions · 1,233 lines

This module constructs Cohen rings under standard Lean axioms for arbitrary fields of prime characteristic `p` (Stacks Tag `0328`), combines them with `PowerSeries k` in characteristic zero to realize any field `k` as the residue field of a complete characteristic-zero discrete valuation ring, and proves the digit-expansion cardinality formula for arbitrary complete discrete valuation rings.

**Main declarations**

- `Field.powSubfield`, `Field.powSubfieldEquiv`, `Field.isPIndependentSet_iff_linearIndependent`, `Field.isPBasis_iff_span`, `Field.exists_isPBasis`, `Field.IsPBasis.linearIndependent_pow`, `Field.IsPBasis.span_pow_eq_top`, `Field.IsPBasis.powBasis`, `Field.isPBasis_empty_zmod_two`, `Field.not_isPBasis_empty_ratFunc_zmod_two`.
- `WittVector.cohenTruncSubring`, `WittVector.exists_mem_cohenTruncSubring_coeff_eq`, `WittVector.mem_cohenTruncSubring_and_coeff_zero_eq_zero_iff`, `WittVector.cohenTruncSubring_truncate_surjective`, `WittVector.cohenSubring`, `WittVector.charZero_wittVector`, `WittVector.charZero_cohenSubring`, `WittVector.coeff_zero_eq_zero_iff_p_dvd`, `WittVector.isUnit_iff_coeff_zero_ne_zero`, `WittVector.irreducible_p_cohenSubring`, `WittVector.isDiscreteValuationRing_cohenSubring`, `WittVector.cohenResidueEquiv`, `WittVector.isAdicComplete_cohenSubring`.
- `Field.exists_complete_dvr_charZero`, `IsDiscreteValuationRing.digitEquiv`, `IsDiscreteValuationRing.card_eq_card_residueField_pow_aleph0`, `IsDiscreteValuationRing.card_coset_pow_eq`.

**Literature-linked results**

- *theorem, exact match* — p^n-power subfields, p-basis power basis, truncated and full Cohen subrings inside Witt vectors, residue field isomorphism, and complete DVR digit-expansion bijection. (6 declarations; Cohen 1946; Matsumura 1987)
- *theorem, exact match* — Existence of p-bases, complete DVR structure of Cohen rings with uniformizer p, existence of characteristic-zero complete DVR lifts for arbitrary fields, and cardinality |R| = |κ|^{ℵ₀}. (6 declarations; Cohen 1946; Matsumura 1987; Serre 1979)

**Sources**: [Matsumura 1987](https://doi.org/10.1017/cbo9781139171762), *Commutative Ring Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Bruns & Herzog 1998](https://doi.org/10.1017/cbo9780511608681), *Cohen-Macaulay Rings*; [Cohen 1946](https://doi.org/10.1090/s0002-9947-1946-0016094-3), *On the Structure and Ideal Theory of Complete Local Rings*


### The Cuntz–Deninger Construction of `p`-Typical Witt Vectors

`PaperLib.RingTheory.WittVector.CuntzDeninger` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/CuntzDeninger.lean) · 85 public theorems · 27 definitions · 1,214 lines

This module formalizes the Cuntz–Deninger ghost-space construction of `p`-typical Witt vectors: the ambient operators `cuntzDeningerV`, `cuntzDeningerTeich`, and `piMap` on `ℕ → R`, the ghost subgroups `cuntzDeningerX0 p R` ($\tilde{X}(R)$) and `cuntzDeningerX p R` ($X(R)$), the unconditional equality `cuntzDeningerX p R = ghostMap.range`, $V$-filtration Hausdorffness and precompleteness, the sharp quotient isomorphism `cuntzDeningerX0QuotEquivXQuot`, and the natural equivalence `CuntzDeningerE p R ≃+ WittVector p R` via `MvPolynomial R ℤ`.

**Main declarations**

- `WittVector.cuntzDeningerV`, `WittVector.cuntzDeningerTeich`, `WittVector.piMap`, `WittVector.ghostMap_verschiebung`, `WittVector.ghostMap_teichmuller`: ambient ghost ops.
- `WittVector.cuntzDeningerX0`, `WittVector.cuntzDeningerX`, `WittVector.mem_cuntzDeningerX_iff_mem_topologicalClosure`, `WittVector.cuntzDeningerX.V`, `WittVector.cuntzDeningerX.teich`, `WittVector.cuntzDeningerX.map`: ghost subgroups & ops.
- `WittVector.cuntzDeningerX_eq_range_ghostMap`, `WittVector.mem_range_iterate_cuntzDeningerV_iff`, `WittVector.isHausdorff_cuntzDeningerX`, `WittVector.isPrecomplete_cuntzDeningerX`, `WittVector.cuntzDeningerX0QuotEquivXQuot`, `WittVector.ghostToCuntzDeningerXEquiv`: unconditional ghost image, completeness, sharp quotient, and `p`-regular isomorphism.
- `WittVector.freePresentation`, `WittVector.freePresentationKer`, `WittVector.cuntzDeningerXI`, `WittVector.cuntzDeningerXI_eq_ghostMap_ker`, `WittVector.cuntzDeningerXI_eq_closure_ker`, `WittVector.CuntzDeningerE`, `WittVector.cuntzDeningerE.V`, `WittVector.cuntzDeningerE.teich`, `WittVector.cuntzDeningerE.map`, `WittVector.cuntzDeningerE.toX`, `WittVector.cuntzDeningerEEquiv`, `WittVector.cuntzDeningerEToXEquiv`, `WittVector.isSMulRegular_cuntzDeningerE`, `WittVector.isHausdorff_cuntzDeningerE`, `WittVector.isPrecomplete_cuntzDeningerE`, `WittVector.cuntzDeningerE_topologically_generated`, plus `[Nontrivial]` witnesses over `ℤ` and `ZMod p`.

**Literature-linked results**

- *theorem, exact match* — Cuntz-Deninger ghost operators V and Teichmüller lifts, subgroups X̃(R) and X(R), isomorphism with W(R) for p-torsion-free rings, and general quotient model E(R). (9 declarations; Cuntz & Deninger 2015; Hazewinkel 2009)
- *theorem, exact match* — Equality X(R) = im(ghostMap), surjectivity of ghostToCuntzDeningerX, Hausdorffness and precompleteness of the V-adic filtration on X(R) and E(R), and p-regularity. (7 declarations; Cuntz & Deninger 2015)

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Cuntz & Deninger 2015](https://doi.org/10.1016/j.jalgebra.2015.05.029), *Witt vector rings and the relative de Rham Witt complex*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*


### Ghost Map Injectivity, Frobenius Lifts, and Dwork's Integrality Lemma

`PaperLib.RingTheory.WittVector.Dwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/Dwork.lean) · 37 public theorems · 7 definitions · 630 lines

This module establishes the exact $p$-regularity criterion for injectivity of the Witt ghost homomorphism $w : W(R) \to R^{\mathbb{N}}$, the universal prime-power binomial congruence in any commutative ring, the theory of Frobenius lifts modulo $p$, and Dwork's unconditional integrality lemma identifying the exact image of $w : W(R) \to R^{\mathbb{N}}$ with the Dwork ghost subring $\mathcal{D}_{p, \sigma}(R) \subseteq R^{\mathbb{N}}$ without any $p$-torsion-freeness hypothesis on $R$. When multiplication by $p$ is injective on $R$, $w$ restricts to a canonical ring isomorphism $W(R) \xrightarrow{\sim} \mathcal{D}_{p, \sigma}(R)$, specializing over $\mathbb{Z}$ (with $\sigma = \mathrm{id}_{\mathbb{Z}}$) to the congruence characterization $g_{n + 1} \equiv g_n \pmod{p^{n + 1} \mathbb{Z}}$.

**Main declarations**

- `WittVector.ghostMap_injective_iff`, `WittVector.ghostMap_injective_of_isSMulRegular`, `WittVector.ker_ghostMap_eq_bot_iff`, `WittVector.ext_of_isSMulRegular`, `WittVector.ghostMap_injective_int`, `WittVector.exists_ne_zero_mem_ker_ghostMap_zmod`: injectivity of `WittVector.ghostMap` iff `IsSMulRegular R (p : R)`, ghost extensionality over $p$-regular rings, and nontrivial witnesses over `ℤ` and `ZMod p`.
- `WittVector.pow_add_dvd_pow_prime_pow_sub`, `WittVector.pow_succ_dvd_pow_prime_pow_sub`: universal prime-power binomial congruences in arbitrary commutative rings.
- `WittVector.IsModPFrobeniusLift`, `WittVector.IsModPFrobeniusLift.pow_succ_dvd_apply_pow_sub`, `WittVector.IsModPFrobeniusLift.comp`, `WittVector.IsModPFrobeniusLift.congr_ringEquiv`, `WittVector.instIsModPFrobeniusLiftIdInt`, `WittVector.instIsModPFrobeniusLiftFrobeniusCharP`, `WittVector.instIsModPFrobeniusLiftWittFrobenius`, `WittVector.not_isModPFrobeniusLift_id_polynomial_zmod`: Frobenius lifts modulo $p$, prime-power congruences, composition with mod-$p$ identity lifts and ring-equivalence transfer, canonical instances, and negative witness on `Polynomial (ZMod p)`.
- `WittVector.dworkSubring`, `WittVector.pow_succ_dvd_ghostComponent_succ_sub_apply`, `WittVector.ghostMap_mem_dworkSubring`, `WittVector.mem_range_ghostMap_iff`, `WittVector.ghostMap_range_eq_dworkSubring`, `WittVector.dworkSubring_eq_of_isModPFrobeniusLift`, `WittVector.toDworkSubring`, `WittVector.dworkRingEquiv`: the Dwork ghost subring, unconditional image characterization, independence from the choice of Frobenius lift, and canonical isomorphism under $p$-regularity.
- `WittVector.mem_range_ghostMap_int_iff`, `WittVector.dworkIntRingEquiv`, `WittVector.dworkIntShiftedPow`, `WittVector.dworkIntShiftedPow_ne_intCast_and_ne_teichmuller`, `WittVector.natCastSeq_notMem_dworkSubring_int`: specialization over `ℤ` and separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Mod-p Frobenius lift predicate, Dwork congruence subring of R^ℕ, and ring isomorphism W(R) ≃ dworkSubring for p-torsion-free rings with Frobenius lift. (5 declarations; Dwork 1960; Hazewinkel 2009; Hazewinkel 2012; Dress & Siebeneicher 1988)
- *theorem, exact match* — Injectivity iff p-regularity, binomial congruence, and Dwork's lemma identifying the image of the ghost map with the Dwork congruence subring. (6 declarations; Dwork 1960; Hazewinkel 2009; Hazewinkel 2012)

**Sources**: [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Dwork 1960](https://doi.org/10.2307/2372974), *On the Rationality of the Zeta Function of an Algebraic Variety*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*; [Dress & Siebeneicher 1988](https://doi.org/10.1016/0001-8708(88)90052-7), *The Burnside ring of profinite groups and the Witt vector construction*


### Invariant Witt Derivation and Frobenius Subalgebra Rigidity

`PaperLib.RingTheory.WittVector.FrobeniusRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/FrobeniusRigidity.lean) · 17 public theorems · 6 definitions · 837 lines

Constructs the left-invariant Witt derivation $D = \mathrm{leftInvOp}(y_0)$ on the coordinate Hopf algebra $\mathcal{O}_{W_R} = R[X_0, X_1, \dots]$, proves the convolution identity $y_0^{* p} = y_0 \circ V^*$ and the exact characteristic-$p$ kernel equality $\ker(D) = \mathcal{O}_{F_* W_k}$, and establishes graded Hopf subalgebra rigidity for $\mathcal{O}_{F_*^n W_k} = \mathrm{im}((F^*)^n)$ over fields of characteristic $p$.

**Main declarations**

- `WittVector.y0`, `WittVector.leftInvOp`, `WittVector.wittDeriv`, `WittVector.convFuncMul`, `WittVector.convFuncPow`, `WittVector.convPow_p_y0_eq_comp_coVerschiebung`, `WittVector.ker_wittDeriv_eq_frobeniusImageSubalgebra`.
- `WittVector.wittDeriv_mem_of_comul_mem`, `WittVector.le_frobeniusImageSubalgebra_one_of_wittDeriv_mem`, `WittVector.le_frobeniusImageSubalgebra_of_isGradedSubcoalgebra`, `WittVector.eq_frobeniusImageSubalgebra_of_finrank_eq`, `WittVector.frobeniusImageSubalgebra_inf_wittGradedSubmodule_eq_bot`.
- `WittVector.instNontrivialFrobeniusImageSubalgebra`, `WittVector.X_one_notMem_frobeniusImageSubalgebra_zmod2`, `WittVector.wittDeriv_X_one_zmod2`, `WittVector.X_zero_sq_mem_frobeniusImageSubalgebra_zmod2`.

**Literature-linked results**

- *theorem, exact match* — Primitive tangent functional y₀, left-invariant differential operator construction, invariant Witt derivation, and convolution product/powers of linear functionals. (5 declarations; Waterhouse 1979; Milne 2017; Hazewinkel 2009)
- *theorem, exact match* — Convolution p-th power identity, D^p = leftInvOp(y₀ ∘ V*), exact kernel ker(D) = O_{F_* W_k} in characteristic p, and graded subcoalgebra rigidity. (5 declarations; Waterhouse 1979; Milne 2017; Hazewinkel 2009)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*


### Galois Rings: Local Ideal Structure, Teichmüller Expansions, and Principal Unit Filtration

`PaperLib.RingTheory.WittVector.GaloisRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/GaloisRing/Basic.lean) · 41 public theorems · 9 definitions · 951 lines

This module develops the foundational ring and unit-group theory of finite Galois rings `GR(p ^ n, p ^ (n * s))`, modeled canonically on truncated Witt vectors `TruncatedWittVector p n k` over a finite field `k` of prime characteristic `p` (with specialization `PaperLib.GaloisRing p n s := TruncatedWittVector p n (GaloisField p s)`).

**Main declarations**

- `PaperLib.GaloisRing`: canonical specialization `TruncatedWittVector p n (GaloisField p s)` of characteristic `p ^ n` and cardinality `p ^ (n * s)`.
- `PaperLib.TruncatedWittVector.isLocalRing`, `PaperLib.TruncatedWittVector.maximalIdeal_eq_span_p`: local ring structure on `TruncatedWittVector p n k` (`n ≠ 0`) with maximal ideal `(p)`.
- `PaperLib.TruncatedWittVector.card_eq`, `PaperLib.TruncatedWittVector.card_units`, `PaperLib.TruncatedWittVector.card_ideal_pow_p`: cardinalities of `W_n(k)`, its unit group `W_n(k)ˣ`, and the principal ideal powers `((p : W_n(k)) ^ j)` for `j ≤ n`.
- `PaperLib.TruncatedWittVector.teichmullerDigit`, `PaperLib.TruncatedWittVector.teichmullerExpand`, `PaperLib.TruncatedWittVector.teichmullerEquiv`, `PaperLib.TruncatedWittVector.teichmullerExpand_teichmullerDigit`, `PaperLib.TruncatedWittVector.teichmullerExpand_bijective`, `PaperLib.TruncatedWittVector.isUnit_iff_teichmullerDigit_zero_ne_zero`: `p`-adic Teichmüller digit expansion `x = ∑ i : Fin n, [c_i] * p ^ i` and its bijectivity.
- `PaperLib.TruncatedWittVector.teichmullerPartSet`, `PaperLib.TruncatedWittVector.teichmullerPartUnits`, `PaperLib.TruncatedWittVector.natCard_teichmullerPartSet`, `PaperLib.TruncatedWittVector.natCard_teichmullerPartUnits`, `PaperLib.TruncatedWittVector.existsUnique_teichmuller_split`: truncated Teichmüller part subsets `R_j` and `R_j^*`, their cardinalities, and the unique unit decomposition `c = a + p ^ j * b`.
- `PaperLib.TruncatedWittVector.principalUnitSubgroup`, `PaperLib.TruncatedWittVector.natCard_principalUnitSubgroup`, `PaperLib.TruncatedWittVector.unitsMulEquivTeichmullerProdPrincipal`, `PaperLib.TruncatedWittVector.principalUnitLastMulEquiv`: the principal unit filtration `U_j`, the direct product splitting `W_n(k)ˣ ≃* kˣ × U_1`, and the top quotient isomorphism `U_{n - 1} ≃* Multiplicative k` (`2 ≤ n`).

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [McDonald 1974](https://openalex.org/W2168674495), *Finite Rings With Identity*; Serre 1968, *Corps locaux*; [Raghavendran 1969](https://openalex.org/W2601345000), *Finite associative rings*


### Galois Rings: Generalized Frobenius Trace and Categoricity

`PaperLib.RingTheory.WittVector.GaloisRing.Categoricity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/GaloisRing/Categoricity.lean) · 14 public theorems · 5 definitions · 680 lines

This module develops the generalized Frobenius trace `Tr : W_n(k) →+ ZMod (p ^ n)` over a finite field `k` of characteristic `p`, proves its `(ZMod (p ^ n))`-linearity, Frobenius invariance, truncation compatibility, and surjectivity, and establishes the axiomatic characterization `PaperLib.IsGaloisRing R p n s` and categoricity theorem `R ≃+* PaperLib.GaloisRing p n s`.

**Main declarations**

- `PaperLib.TruncatedWittVector.galoisTrace`, `PaperLib.TruncatedWittVector.galoisTrace_apply`, `PaperLib.TruncatedWittVector.primeWittHom_galoisTrace`, `PaperLib.TruncatedWittVector.galoisTrace_primeWittHom_mul`, `PaperLib.TruncatedWittVector.galoisTrace_frobeniusEquiv`, `PaperLib.TruncatedWittVector.galoisTrace_truncate`, `PaperLib.TruncatedWittVector.galoisTrace_surjective`: generalized Frobenius trace `W_n(k) →+ ZMod (p ^ n)` and its algebraic and functorial properties.
- `PaperLib.IsGaloisRing`, `PaperLib.isGaloisRing_def`, `PaperLib.isGaloisRing_iff`, `PaperLib.RingEquiv.isGaloisRing_iff`: axiomatic characterization of finite Galois rings `GR(p ^ n, p ^ (n * s))`.
- `PaperLib.GaloisRing.natCard_eq`, `PaperLib.GaloisRing.ringEquivZMod`, `PaperLib.GaloisRing.ringEquivGaloisField`, `PaperLib.GaloisRing.instIsGaloisRing`, `PaperLib.IsGaloisRing.natCard_residueField`, `PaperLib.IsGaloisRing.nonempty_residueField_ringEquiv`, `PaperLib.IsGaloisRing.nonempty_ringEquiv_galoisRing`: boundary identifications and categoricity of Galois rings up to ring isomorphism.

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [McDonald 1974](https://openalex.org/W2168674495), *Finite Rings With Identity*; Serre 1968, *Corps locaux*; [Raghavendran 1969](https://openalex.org/W2601345000), *Finite associative rings*


### Additive and Multiplicative Characters and Gauss Sums over Galois Rings

`PaperLib.RingTheory.WittVector.GaloisRing.Characters` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/GaloisRing/Characters.lean) · 50 public theorems · 12 definitions · 1,484 lines

This module develops the character theory and Gauss sum modulus evaluations for truncated Witt rings `TruncatedWittVector p n k` over a finite field `k` of characteristic `p`, and in particular for canonical Galois rings `PaperLib.GaloisRing p n s = W_n(GF(p ^ s))`.

**Main declarations**

- `PaperLib.TruncatedWittVector.canonicalAddChar`, `PaperLib.TruncatedWittVector.canonicalAddChar_apply_exp`, `PaperLib.TruncatedWittVector.canonicalAddChar_isPrimitive`, `PaperLib.TruncatedWittVector.addEquivAddChar`, `PaperLib.TruncatedWittVector.sum_mulShift_canonicalAddChar`, `PaperLib.TruncatedWittVector.canonicalAddChar_mulShift_pow_p`: canonical additive character `ψ₁(x) = exp(2πi Tr(x) / p ^ n)`, primitivity, Pontryagin self-duality `W_n(k) ≃+ Additive (AddChar (W_n(k)) ℂ)`, orthogonality, and compatibility with Witt truncation.
- `PaperLib.TruncatedWittVector.IsTrivialOnPrincipalUnit`, `PaperLib.TruncatedWittVector.IsExactTrivialLevel`, `PaperLib.TruncatedWittVector.IsPrimitiveMulChar`, `PaperLib.TruncatedWittVector.existsUnique_isExactTrivialLevel`: principal-unit triviality filtration, exact `t`-triviality level `t ∈ {0, ..., n}`, and primitive multiplicative characters.
- `PaperLib.TruncatedWittVector.inflateMulChar`, `PaperLib.TruncatedWittVector.deflateMulChar`, `PaperLib.TruncatedWittVector.topPrincipalUnitHom`, `PaperLib.TruncatedWittVector.topPrincipalExtension`, `PaperLib.TruncatedWittVector.mulCharEquivProdTop`: inflation, deflation, and top-layer decomposition `MulChar (W_n(k)) ℂ ≃ MulChar (W_{n-1}(k)) ℂ × k` (`2 ≤ n`).
- `PaperLib.TruncatedWittVector.gaussSum_one_mulShift`, `PaperLib.TruncatedWittVector.norm_gaussSum_of_primitive`, `PaperLib.TruncatedWittVector.gaussSum_mulShift_pow_p_of_not_trivial`, `PaperLib.TruncatedWittVector.gaussSum_mulShift_pow_p_of_trivial`, `PaperLib.TruncatedWittVector.norm_gaussSum_mulShift_pow_p_mul_unit`: complete evaluation of Galois-ring Gauss sum moduli `‖G(χ, ψ_a)‖` for all multiplicative characters `χ` and `a ∈ W_n(k)`.

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [McDonald 1974](https://openalex.org/W2168674495), *Finite Rings With Identity*; [Kumar, Helleseth & Calderbank 1995](https://doi.org/10.1109/18.370147), *An upper bound for Weil exponential sums over Galois rings and applications*


### Galois Rings: Truncated `p`-adic Valuation, Principal Ideal Chain, and Quasi-Frobenius Structure

`PaperLib.RingTheory.WittVector.GaloisRing.IdealChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/GaloisRing/IdealChain.lean) · 40 public theorems · 3 definitions · 616 lines

Over a field `K` of prime characteristic `p`, `TruncatedWittVector p n K` (`n ≥ 1`) is a finite local ring when `K` is finite. When `K` is perfect, `(p : W_n(K)) ^ r ∣ x` is governed by vanishing of the first `r` Witt coordinates, giving the residue-field identifications `W_n(K) ⧸ (p) ≃+* K` and `IsLocalRing.ResidueField W_n(K) ≃+* K`, the truncated `p`-adic valuation `pValuation x ∈ {0, …, n}`, unit factorizations `x = p ^ v * u`, the strict principal ideal chain `(0) = (p ^ n) < ⋯ < (p) < (1)` (`ideal_le_or_le`, `existsUnique_ideal_eq_span_pow_p`), annihilator duality `ann((p ^ r)) = (p ^ (n - r))`, quasi-Frobenius (`isQuasiFrobeniusRing`, `isQuasiFrobenius`) and finite chain ring (`isFiniteChainRing`) structure, valuation-shell and unit/nonunit cardinalities over finite fields, and zero-divisor and `Fintype.card` formulas for `PaperLib.GaloisRing p n s`.

**Main declarations**

- `PaperLib.TruncatedWittVector.finite`, `PaperLib.TruncatedWittVector.isUnit_iff_coeff_zero_ne_zero`, `PaperLib.TruncatedWittVector.pow_p_dvd_iff`, `PaperLib.TruncatedWittVector.p_dvd_iff_coeff_zero_eq_zero`, `PaperLib.TruncatedWittVector.isUnit_iff_not_p_dvd`.
- `PaperLib.TruncatedWittVector.quotientSpanPEquiv`, `PaperLib.TruncatedWittVector.residueFieldEquiv`.
- `PaperLib.TruncatedWittVector.pValuation`, `PaperLib.TruncatedWittVector.exists_eq_pow_p_mul_unit`, `PaperLib.TruncatedWittVector.existsUnique_ideal_eq_span_pow_p`, `PaperLib.TruncatedWittVector.ideal_le_or_le`, `PaperLib.TruncatedWittVector.annihilator_span_pow_p`.
- `PaperLib.TruncatedWittVector.isQuasiFrobeniusRing`, `PaperLib.TruncatedWittVector.isQuasiFrobenius`, `PaperLib.TruncatedWittVector.isFiniteChainRing`.
- `PaperLib.TruncatedWittVector.natCard_pValuation_eq`, `PaperLib.TruncatedWittVector.natCard_units`, `PaperLib.TruncatedWittVector.fintypeCard_units`, `PaperLib.TruncatedWittVector.natCard_nonunits_ne_zero`, `PaperLib.TruncatedWittVector.zeroDivisors_union_zero_eq_span_p`.
- `PaperLib.GaloisRing.card_eq`, `PaperLib.GaloisRing.card_eq_pow`, `PaperLib.GaloisRing.zeroDivisors_union_zero_eq_span_p`.

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [McDonald 1974](https://openalex.org/W2168674495), *Finite Rings With Identity*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Raghavendran 1969](https://openalex.org/W2601345000), *Finite associative rings*


### Polynomial-Quotient Realization of Galois Rings

`PaperLib.RingTheory.WittVector.GaloisRing.PolynomialQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/GaloisRing/PolynomialQuotient.lean) · 42 public theorems · 5 definitions · 1,367 lines

This module develops basic irreducible and basic primitive polynomials over `ZMod (p ^ n)`, Hensel lifting of simple roots in truncated Witt rings `TruncatedWittVector p n k`, existence of monic basic primitive lifts dividing `X ^ (p ^ s - 1) - 1`, polynomial-quotient ring isomorphisms `AdjoinRoot h ≃+* TruncatedWittVector p n (GaloisField p s)` (and `(ZMod (p ^ n))[X] ⧸ Ideal.span {h} ≃+* TruncatedWittVector p n (GaloisField p s)`), the `(ZMod (p ^ n))`-power basis expansion, and the Teichmüller, multiplicative-order (`p ^ s - 1`), and Frobenius (`σ ξ = ξ ^ p`) properties of the adjoined root.

**Main declarations**

- `PaperLib.Polynomial.IsBasicIrreducible`, `PaperLib.Polynomial.isBasicIrreducible_def`, `PaperLib.Polynomial.isBasicIrreducible_iff`, `PaperLib.Polynomial.IsBasicIrreducible.map_castHom`: monic polynomials over `ZMod (p ^ n)` (`1 ≤ n`) whose modulo-`p` reduction is irreducible.
- `PaperLib.Polynomial.IsBasicPrimitive`, `PaperLib.Polynomial.isBasicPrimitive_def`, `PaperLib.Polynomial.isBasicPrimitive_iff`, `PaperLib.Polynomial.isBasicPrimitive_iff_orderOf_aeval`, `PaperLib.Polynomial.isBasicPrimitive_iff_orderOf_root`, `PaperLib.Polynomial.IsBasicPrimitive.map_castHom`: basic irreducible polynomials of degree `s ≥ 1` whose modulo-`p` reduction is primitive.
- `PaperLib.TruncatedWittVector.eq_of_eval_eq_zero_of_coeff_zero_eq`, `PaperLib.TruncatedWittVector.exists_root_of_simple_residue_root`, `PaperLib.TruncatedWittVector.existsUnique_root_of_simple_residue_root`: Hensel existence and uniqueness for simple-root lifts in `TruncatedWittVector p n k`.
- `PaperLib.TruncatedWittVector.exists_root_of_isBasicIrreducible`, `PaperLib.TruncatedWittVector.lift_bijective_of_root`, `PaperLib.TruncatedWittVector.adjoinRootRingEquivOfRoot`, `PaperLib.TruncatedWittVector.adjoinRootRingEquivTruncatedWittVector`, `PaperLib.TruncatedWittVector.quotientSpanRingEquivTruncatedWittVector`, `PaperLib.TruncatedWittVector.existsUnique_sum_primeWittHom_mul_pow`: root existence in `TruncatedWittVector p n (GaloisField p s)`, polynomial-quotient ring isomorphisms, and unique `(ZMod (p ^ n))`-power basis representations.
- `PaperLib.TruncatedWittVector.isUnit_adjoinRoot_root_image`, `PaperLib.TruncatedWittVector.orderOf_unit_adjoinRoot_root_image`, `PaperLib.TruncatedWittVector.adjoinRoot_root_image_eq_teichmuller`, `PaperLib.TruncatedWittVector.frobeniusEquiv_adjoinRoot_root_image`, `PaperLib.TruncatedWittVector.frobeniusEquiv_sum_primeWittHom_mul_pow`: unit, exact order `p ^ s - 1`, Teichmüller, and Frobenius properties of the adjoined root when `h ∣ X ^ (p ^ s - 1) - 1`.
- `PaperLib.Polynomial.exists_isBasicPrimitive_dvd_X_pow_sub_one`, `PaperLib.Polynomial.exists_isBasicIrreducible`: existence of monic basic primitive polynomials of degree `s ≥ 1` dividing `X ^ (p ^ s - 1) - 1`.

**Sources**: [Wan 2003](https://doi.org/10.1142/5350), *Lectures on Finite Fields and Galois Rings*; [McDonald 1974](https://openalex.org/W2168674495), *Finite Rings With Identity*; [Raghavendran 1969](https://openalex.org/W2601345000), *Finite associative rings*


### Coordinate Hopf Algebra of Witt Vectors and Grading Operators

`PaperLib.RingTheory.WittVector.HopfAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/HopfAlgebra.lean) · 59 public theorems · 13 definitions · 640 lines

Develops the graded commutative affine Hopf algebra $\mathcal{O}_{W_R} = R[X_0, X_1, \dots]$ representing the $p$-typical Witt vector additive group scheme $W$ over a commutative ring $R$, its Witt weight grading ($|X_i| = p^i$), co-Verschiebung, iterated co-Frobenius, and the Frobenius-image subalgebra $\mathrm{im}((F^*)^m)$ in characteristic $p$.

**Main declarations**

- `WittVector.wittComul`, `WittVector.wittCounit`, `WittVector.wittAntipode`, `WittVector.wittPointsEquiv`, `WittVector.wittBialgebra`, `WittVector.wittHopfAlgebra`, `WittVector.wittIsCocomm`.
- `WittVector.wittWeight`, `WittVector.wittGradedSubmodule`, `WittVector.wittGradedTensorSubmodule`, `WittVector.instModuleFiniteWittGradedSubmodule`, `WittVector.coVerschiebung`, `WittVector.coFrobenius`, `WittVector.coFrobeniusIter`, `WittVector.frobeniusImageSubalgebra`.

**Literature-linked results**

- *theorem, exact match* — Hopf algebra structure on R[X₀, X₁, …] representing W, functor-of-points equivalence, Witt weight grading, co-Verschiebung, iterated co-Frobenius, and Frobenius-image subalgebra. (12 declarations; Waterhouse 1979; Milne 2017; Hazewinkel 2009; Borger 2011)
- *theorem, exact match* — Convolution-addition compatibility, coassociativity and cocommutativity, weighted homogeneity of Witt polynomials and addition, and injectivity of iterated co-Frobenius. (7 declarations; Waterhouse 1979; Milne 2017; Hazewinkel 2009)

**Sources**: [Waterhouse 1979](https://doi.org/10.1007/978-1-4612-6217-6), *Introduction to Affine Group Schemes*; [Milne 2017](https://doi.org/10.1017/9781316711736), *Algebraic Groups*; [Montgomery 1993](https://doi.org/10.1090/cbms/082), *Hopf Algebras and Their Actions on Rings*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*; [Borger 2011](https://doi.org/10.2140/ant.2011.5.231), *The basic geometry of Witt vectors, I: The affine case*


### $\Lambda$-Rings, Wilkerson $\delta$-Ring Bridge, Toric & Chebyshev $\Lambda$-Rings, and Perfection

`PaperLib.RingTheory.WittVector.LambdaRing.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/LambdaRing/Basic.lean) · 59 public theorems · 21 definitions · 1,449 lines

This module develops foundational ring-theoretic infrastructure on top of `PaperLib.RepresentationTheory.RepresentationRing.PreLambdaRing` and `PaperLib.AlgebraicGeometry.Prismatization.DeltaRing`:

1. **Pre-$\lambda$-ring Frobenius congruence, Wilkerson $\delta$-ring bridge, and torsion-free uniqueness**:
- In any `PreLambdaRing R` and for every prime $p$, `PaperLib.LambdaRing.dvd_adamsOp_sub_pow` proves the unconditional Frobenius congruence $p \mid \psi^p(x) - x^p$ for all $x \in R$ via Newton's identities and Freshman's dream on the symmetric polynomial ring over $\mathbb{Z}$.
- On any $p$-torsion-free Adams $\lambda$-ring $R$ (`IsSMulRegular R (p : R)`), `PaperLib.DeltaRing.ofAdamsLambdaRing` constructs the unique `DeltaRing p R` whose Frobenius lift is `PreLambdaRing.adamsRingHom` at $p$, with uniqueness `PaperLib.DeltaRing.eq_ofAdamsLambdaRing`.
- Over any commutative ring $R$ in which every positive integer $n \ge 1$ is regular (`∀ n : ℕ, 1 ≤ n → IsSMulRegular R (n : R)`), `PaperLib.LambdaRing.eq_of_adamsOp_eq` shows that a `PreLambdaRing` structure is uniquely determined by its Adams operations $\psi^n$ ($n \ge 1$) via Newton's recurrence, with specializations `PaperLib.LambdaRing.eq_of_adamsOp_eq_of_isAddTorsionFree`, `PaperLib.LambdaRing.eq_of_adamsOp_eq_of_noZeroSMulDivisors`, and `PaperLib.LambdaRing.eq_of_adamsOp_eq_of_algebra_rat`.
2. **Functorial transport, fixed subrings, and toric $\Lambda$-rings**:
- `PaperLib.LambdaRing.transport` and `PaperLib.LambdaRing.transportIsAdamsLambdaRing` transport `PreLambdaRing` and `IsAdamsLambdaRing` structures along ring equivalences; `PaperLib.LambdaRing.subringPreLambdaRing` and `PaperLib.LambdaRing.subringIsAdamsLambdaRing` restrict them to $\lambda$-stable subrings.
- For any commutative additive monoid $M$, `PaperLib.LambdaRing.toricPreLambdaRing` equips `AddMonoidAlgebra ℤ M` with the canonical toric $\Lambda$-structure sending $\mathrm{single}\ a\ 1 \mapsto 1 + (\mathrm{single}\ a\ 1)\,t$ in $R[[t]]^\times$, upgrading to `PaperLib.LambdaRing.toricIsAdamsLambdaRing` with $\psi^m(\mathrm{single}\ a\ c) = \mathrm{single}\ (m \cdot a)\ c$.
- Specializations to `ℤ` (`PaperLib.LambdaRing.intPreLambdaRing`, `PaperLib.LambdaRing.intIsAdamsLambdaRing`), `Polynomial ℤ` (`PaperLib.LambdaRing.toricPolynomialPreLambdaRing`, `PaperLib.LambdaRing.toricPolynomialIsAdamsLambdaRing`), and `LaurentPolynomial ℤ` (`PaperLib.LambdaRing.toricLaurentPreLambdaRing`, `PaperLib.LambdaRing.toricLaurentIsAdamsLambdaRing`).
3. **Chebyshev $\Lambda$-ring**:
- The $C_2$-involution `PaperLib.LambdaRing.laurentInv` ($T_n \mapsto T_{-n}$) on `LaurentPolynomial ℤ` preserves all toric $\lambda^n$ and commutes with every $\psi^m$, equipping its fixed subring `PaperLib.LambdaRing.laurentInvFixed` with `PreLambdaRing` and `IsAdamsLambdaRing`.
- The explicit ring isomorphism `PaperLib.LambdaRing.chebyshevFixedEquiv : Polynomial ℤ ≃+* laurentInvFixed` sending $X \mapsto T_1 + T_{-1}$ transports the fixed-subring $\Lambda$-ring structure to `PaperLib.LambdaRing.chebyshevPreLambdaRing` and `PaperLib.LambdaRing.chebyshevIsAdamsLambdaRing` on `Polynomial ℤ`, satisfying `PaperLib.LambdaRing.chebyshev_adamsOp_X` ($\psi^m(X) = D_m(X, 1)$ via `PaperLib.LambdaRing.dickson_one_eval_add`).
- Over any commutative ring $R$ with `Invertible (2 : R)`, `PaperLib.LambdaRing.dickson_one_one_eval_two_mul` relates $D_m(2 z, 1) = 2 T_m(z)$ to Mathlib's `Polynomial.Chebyshev.T`.
4. **Perfect and perfectly covered $\Lambda$-rings**:
- `PaperLib.LambdaRing.IsPerfectLambdaRing` (every $\psi^m$, $m \ge 1$, is bijective) and `PaperLib.LambdaRing.IsPerfectlyCoveredLambdaRing` (every $\psi^m$, $m \ge 1$, is `RingHom.FaithfullyFlat`), with `PaperLib.LambdaRing.IsPerfectLambdaRing.isPerfectlyCovered`.
- Nontrivial witnesses: $\mathbb{Z}$ and the toric $\Lambda$-ring `AddMonoidAlgebra ℤ ℚ` are perfect (`PaperLib.LambdaRing.isPerfectLambdaRing_int`, `PaperLib.LambdaRing.isPerfectLambdaRing_toric_rat`), whereas the toric $\Lambda$-ring on `Polynomial ℤ` is not perfect (`PaperLib.LambdaRing.not_isPerfectLambdaRing_toricPolynomial`).

**Main declarations**

- `PaperLib.LambdaRing.dvd_adamsOp_sub_pow`, `PaperLib.DeltaRing.ofAdamsLambdaRing`, `PaperLib.DeltaRing.frobeniusLift_ofAdamsLambdaRing`, `PaperLib.DeltaRing.eq_ofAdamsLambdaRing`
- `PaperLib.LambdaRing.eq_of_adamsOp_eq`, `PaperLib.LambdaRing.eq_of_adamsOp_eq_of_isAddTorsionFree`, `PaperLib.LambdaRing.eq_of_adamsOp_eq_of_noZeroSMulDivisors`, `PaperLib.LambdaRing.eq_of_adamsOp_eq_of_algebra_rat`, `PaperLib.LambdaRing.transport`, `PaperLib.LambdaRing.transportIsAdamsLambdaRing`, `PaperLib.LambdaRing.subringPreLambdaRing`, `PaperLib.LambdaRing.subringIsAdamsLambdaRing`
- `PaperLib.LambdaRing.toricPreLambdaRing`, `PaperLib.LambdaRing.toricIsAdamsLambdaRing`, `PaperLib.LambdaRing.toric_adamsOp_single`, `PaperLib.LambdaRing.toric_adamsRingHom_single`, `PaperLib.LambdaRing.intPreLambdaRing`, `PaperLib.LambdaRing.intIsAdamsLambdaRing`, `PaperLib.LambdaRing.toricPolynomialPreLambdaRing`, `PaperLib.LambdaRing.toricPolynomialIsAdamsLambdaRing`, `PaperLib.LambdaRing.toricLaurentPreLambdaRing`, `PaperLib.LambdaRing.toricLaurentIsAdamsLambdaRing`
- `PaperLib.LambdaRing.dickson_one_eval_add`, `PaperLib.LambdaRing.laurentInv`, `PaperLib.LambdaRing.laurentInvFixed`, `PaperLib.LambdaRing.chebyshevFixedEquiv`, `PaperLib.LambdaRing.chebyshevPreLambdaRing`, `PaperLib.LambdaRing.chebyshevIsAdamsLambdaRing`, `PaperLib.LambdaRing.chebyshev_adamsOp_X`, `PaperLib.LambdaRing.dickson_one_one_eval_two_mul`
- `PaperLib.LambdaRing.IsPerfectLambdaRing`, `PaperLib.LambdaRing.IsPerfectlyCoveredLambdaRing`, `PaperLib.LambdaRing.IsPerfectLambdaRing.isPerfectlyCovered`, `PaperLib.LambdaRing.isPerfectLambdaRing_transport`, `PaperLib.LambdaRing.isPerfectLambdaRing_int`, `PaperLib.LambdaRing.isPerfectLambdaRing_toric_rat`, `PaperLib.LambdaRing.not_isPerfectLambdaRing_toricPolynomial`

**Sources**: [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Wilkerson 1982](https://doi.org/10.1080/00927878208822717), *Lambda-rings, binomial domains, and vector bundles over CP(∞)*


### Big Witt Rings, Ghost Homomorphisms, and Frobenius

`PaperLib.RingTheory.WittVector.LambdaRing.BigWittRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/LambdaRing/BigWittRing.lean) · 34 public theorems · 29 definitions · 1,059 lines

This module equips `PaperLib.BigWittVector A` ($W(A) = 1 + t A[[t]]$) with its universal commutative ring structure, functorial ring homomorphisms, ghost ring homomorphisms, and Frobenius endomorphisms over an arbitrary commutative ring $A$ in standard Lean axioms:

1. **Universal symmetric-polynomial multiplication and `CommRing` structure**: using the elementary symmetric polynomial isomorphism `MvPolynomial.esymmAlgEquiv` over iterated symmetric subrings $\Lambda_N(\Lambda_N(\mathbb{Z}))$, `PaperLib.BigWittVector.mul` defines Witt multiplication $P * Q$ satisfying $b_n(P * Q) = b_n(P) b_n(Q)$ for all $n \in \mathbb{N}$ without dividing by integers. Universal specialization from `MvPolynomial` rings yields `PaperLib.BigWittVector.instCommRing` with multiplicative unit `1 = [1]` (`teichmuller 1`), together with the functorial ring homomorphism `PaperLib.BigWittVector.map` ($W(f) : W(A) \to+* W(B)$) and Teichmüller multiplicativity `PaperLib.BigWittVector.teichmullerMonoidHom` ($[a] * [b] = [a b]$).
2. **Ghost ring homomorphisms and rational isomorphism**: for each $n \ge 1$, `PaperLib.BigWittVector.ghostRingHom n hn : W(A) →+* A` bundles the $n$-th ghost component (alongside `PaperLib.BigWittVector.coeffOneRingHom : W(A) →+* A`), assembling into `PaperLib.BigWittVector.ghostMap A : W(A) →+* (ℕ+ → A)` with injectivity `PaperLib.BigWittVector.ghostMap_injective` over $\mathbb{N}$-torsion-free rings and explicit inverse isomorphism `PaperLib.BigWittVector.ghostRatEquiv` over commutative $\mathbb{Q}$-algebras.
3. **Frobenius endomorphisms and Frobenius–Verschiebung identities**: for each $d \ge 1$, universal root-power descent defines the Frobenius ring endomorphism `PaperLib.BigWittVector.frobenius d hd : W(A) →+* W(A)` satisfying $b_m(F_d(P)) = b_{m d}(P)$, naturality $W(f) \circ F_d = F_d \circ W(f)$, $F_d([a]) = [a^d]$, $F_1 = \mathrm{id}$, $F_d \circ F_e = F_{d e}$, and the projection laws $F_d(V_d(P)) = d \cdot P$ and $V_d(F_d(P) * Q) = P * V_d(Q)$ (`PaperLib.BigWittVector.frobenius_verschiebung`, `PaperLib.BigWittVector.verschiebung_frobenius_mul`).

**Main declarations**

- `PaperLib.BigWittVector.instOne`, `PaperLib.BigWittVector.one_def`, `PaperLib.BigWittVector.teichmuller_one`, `PaperLib.BigWittVector.coeff_one`, `PaperLib.BigWittVector.ghostComponent_one_right`
- `PaperLib.BigWittVector.mul`, `PaperLib.BigWittVector.instMul`, `PaperLib.BigWittVector.ghostComponent_mul`, `PaperLib.BigWittVector.instCommRing`, `PaperLib.BigWittVector.coeff_one_mul`, `PaperLib.BigWittVector.coeffOneRingHom`
- `PaperLib.BigWittVector.map`, `PaperLib.BigWittVector.series_map`, `PaperLib.BigWittVector.coeff_map`, `PaperLib.BigWittVector.map_id`, `PaperLib.BigWittVector.map_comp`, `PaperLib.BigWittVector.map_map`, `PaperLib.BigWittVector.map_injective`, `PaperLib.BigWittVector.map_teichmuller`, `PaperLib.BigWittVector.ghostComponent_map`, `PaperLib.BigWittVector.map_verschiebung`
- `PaperLib.BigWittVector.teichmuller_mul`, `PaperLib.BigWittVector.teichmullerMonoidHom`, `PaperLib.BigWittVector.teichmuller_pow`
- `PaperLib.BigWittVector.ghostRingHom`, `PaperLib.BigWittVector.ghostMap`, `PaperLib.BigWittVector.ghostMap_apply`, `PaperLib.BigWittVector.ghostMap_injective`, `PaperLib.BigWittVector.ghostRatEquiv`, `PaperLib.BigWittVector.ghostRatEquiv_symm_apply`
- `PaperLib.BigWittVector.frobenius`, `PaperLib.BigWittVector.map_frobenius`, `PaperLib.BigWittVector.ghostComponent_frobenius`, `PaperLib.BigWittVector.ghostComponent_frobenius_mul_comm`, `PaperLib.BigWittVector.frobenius_teichmuller`, `PaperLib.BigWittVector.frobenius_one`, `PaperLib.BigWittVector.frobenius_comp`, `PaperLib.BigWittVector.frobenius_frobenius`, `PaperLib.BigWittVector.frobenius_verschiebung`, `PaperLib.BigWittVector.verschiebung_frobenius_mul`

**Sources**: [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Dress & Siebeneicher 1989](https://doi.org/10.1016/0001-8708(89)90027-3), *The Burnside ring of the infinite cyclic group and its relations to the necklace algebra, λ-rings, and the universal ring of Witt vectors*; [Metropolis & Rota 1983](https://doi.org/10.1016/0001-8708(83)90035-x), *Witt vectors and the algebra of necklaces*


### Big Witt Vectors, Ghost Coordinates, Newton Recurrence, and Verschiebung

`PaperLib.RingTheory.WittVector.LambdaRing.BigWittVector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/LambdaRing/BigWittVector.lean) · 70 public theorems · 11 definitions · 822 lines

This module develops the additive, ghost-coordinate, Newton-recurrence, and Verschiebung calculus of Big Witt vectors $W(A) = 1 + t A[[t]]$ over an arbitrary commutative ring $A$ in standard Lean axioms:

1. **Big Witt vectors, additive group, and Teichmüller lifts**: `PaperLib.BigWittVector A` models $W(A)$ as formal power series $P(t) = 1 + \sum_{n = 1}^\infty P_n t^n \in A[[t]]$, lifted to units `PaperLib.BigWittVector.toUnits`, with additive group `PaperLib.BigWittVector.instAddCommGroup`, Teichmüller lifts `PaperLib.BigWittVector.teichmuller` ($[a](t) = (1 - a t)^{-1}$), and pushforward `PaperLib.BigWittVector.mapAddHom`.
2. **Ghost coordinates, truncation, and Newton's recurrence**: `PaperLib.BigWittVector.ghostSeries` ($G_P(t) = t P'(t) P(t)^{-1}$) and `PaperLib.BigWittVector.ghostComponent` ($b_n : W(A) \to+ A$) obey $b_n([a]) = a^n$ ($n \ge 1$), functoriality under `mapAddHom`, truncation invariance, and Newton's identity $n P_n = \sum_{k = 0}^{n - 1} P_k b_{n - k}(P)$, yielding ghost injectivity (`PaperLib.BigWittVector.ext_of_ghostComponent`) over $\mathbb{N}$-torsion-free rings and rational reconstruction `PaperLib.BigWittVector.newtonCoeff` over commutative $\mathbb{Q}$-algebras.
3. **Verschiebung endomorphisms**: for $d \ge 1$, `PaperLib.BigWittVector.verschiebung` defines $V_d : W(A) \to+ W(A)$ sending $P(t) \mapsto P(t^d)$, satisfying $b_m(V_d(P)) = d \cdot b_{m / d}(P)$ if $d \mid m$ and $0$ otherwise, $V_1 = \mathrm{id}$, $V_d \circ V_e = V_{d e}$, and naturality with `mapAddHom`.

**Main declarations**

- `PaperLib.BigWittVector`, `PaperLib.BigWittVector.coeff`, `PaperLib.BigWittVector.toUnits`, `PaperLib.BigWittVector.instAddCommGroup`, `PaperLib.BigWittVector.teichmuller`, `PaperLib.BigWittVector.mapAddHom`
- `PaperLib.BigWittVector.ghostSeries`, `PaperLib.BigWittVector.ghostComponent`, `PaperLib.BigWittVector.ghostAddHom`, `PaperLib.BigWittVector.natCast_mul_coeff_eq_sum_range`, `PaperLib.BigWittVector.natCast_mul_coeff_eq_ghostComponent_add_sum`, `PaperLib.BigWittVector.coeff_eq_of_ghostComponent_eq_le`, `PaperLib.BigWittVector.ext_of_ghostComponent`, `PaperLib.BigWittVector.instNoZeroSMulDivisorsNat`, `PaperLib.BigWittVector.newtonCoeff`, `PaperLib.BigWittVector.coeff_eq_newtonCoeff`, `PaperLib.BigWittVector.map_coeff_eq_newtonCoeff`, `PaperLib.BigWittVector.intCast_coeff_eq_newtonCoeff`
- `PaperLib.BigWittVector.verschiebung`, `PaperLib.BigWittVector.coeff_verschiebung`, `PaperLib.BigWittVector.ghostComponent_verschiebung`, `PaperLib.BigWittVector.verschiebung_one`, `PaperLib.BigWittVector.verschiebung_comp`, `PaperLib.BigWittVector.verschiebung_verschiebung`, `PaperLib.BigWittVector.mapAddHom_verschiebung`

**Sources**: [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; Bourbaki 1990, *Algebra. II. Chapters 4--7*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Dress & Siebeneicher 1989](https://doi.org/10.1016/0001-8708(89)90027-3), *The Burnside ring of the infinite cyclic group and its relations to the necklace algebra, λ-rings, and the universal ring of Witt vectors*; [Metropolis & Rota 1983](https://doi.org/10.1016/0001-8708(83)90035-x), *Witt vectors and the algebra of necklaces*


### Special $\Lambda$-Rings, Knutson's $\Lambda$-Structure, and Wilkerson's Criterion

`PaperLib.RingTheory.WittVector.LambdaRing.SpecialLambdaRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/LambdaRing/SpecialLambdaRing.lean) · 35 public theorems · 17 definitions · 1,099 lines

This module develops the opposite $\lambda$-series $\sigma_t : R \to W(R)$, Knutson's canonical $\Lambda$-ring structure on the big Witt ring $W(A)$, and Grothendieck–Knutson special $\lambda$-rings in standard Lean axioms:

1. **Opposite $\lambda$-series and operations**: for any `PreLambdaRing R`, `PaperLib.PreLambdaRing.oppositeSeries x : PaperLib.BigWittVector R` inverts the signed $\lambda$-series $\tilde{\lambda}_t(x) = \sum_{n \ge 0} (-1)^n \lambda^n(x) t^n$, defining `PaperLib.PreLambdaRing.oppositeOp n x` ($\sigma^n(x)$), the additive homomorphism `PaperLib.PreLambdaRing.oppositeSeriesAddHom : R →+ PaperLib.BigWittVector R`, ghost identity $b_n(\sigma_t(x)) = \psi^n(x)$ (`PaperLib.PreLambdaRing.ghostComponent_oppositeSeries`), naturality, and the line-element Teichmüller formula $\sigma_t(x) = [x]$ (`PaperLib.PreLambdaRing.oppositeSeries_eq_teichmuller_of_lambda_eq_zero`).
2. **Knutson's canonical $\Lambda$-ring structure on $W(A)$**: universal elementary symmetric $\lambda$-polynomials $\prod_{i=1}^N ([1] + [X_i] u)$ equip `PaperLib.BigWittVector A` with `PaperLib.BigWittVector.instPreLambdaRing` satisfying $b_r(\boldsymbol{\lambda}^n(P)) = (-1)^n [t^n](-_W F_r(P))(t)$ (`PaperLib.BigWittVector.ghostComponent_lambda`), identifying the Adams operations with big Witt Frobenius (`PaperLib.BigWittVector.adamsOp_eq_frobenius` and `PaperLib.BigWittVector.instIsAdamsLambdaRing`), and yielding the double Teichmüller identity $\boldsymbol{\sigma}_u([a]) = [[a]]$ (`PaperLib.BigWittVector.oppositeSeries_teichmuller`).
3. **Special $\Lambda$-rings and Wilkerson's torsion-free criterion**: `PaperLib.IsSpecialLambdaRing R` axiomatizes that $\sigma_t : R \to+* W(R)$ (`PaperLib.PreLambdaRing.oppositeRingHom`) is a $\lambda$-ring homomorphism, implying `IsAdamsLambdaRing R` (`PaperLib.IsSpecialLambdaRing.toIsAdamsLambdaRing`). Wilkerson's criterion (`PaperLib.IsAdamsLambdaRing.toIsSpecialLambdaRing_of_noZeroSMulDivisors`) proves that every $\mathbb{N}$-torsion-free Adams $\lambda$-ring is special, providing canonical instances on $\mathbb{Z}$, toric $\mathbb{Z}[X]$, and $W(A)$ for every commutative ring $A$ (`PaperLib.BigWittVector.instIsSpecialLambdaRing`).

**Main declarations**

- `PaperLib.PreLambdaRing.oppositeSeries`, `PaperLib.PreLambdaRing.oppositeOp`, `PaperLib.PreLambdaRing.oppositeSeriesAddHom`, `PaperLib.PreLambdaRing.ghostComponent_oppositeSeries`, `PaperLib.PreLambdaRing.map_oppositeSeries`, `PaperLib.PreLambdaRing.oppositeSeries_eq_teichmuller_of_lambda_eq_zero`
- `PaperLib.BigWittVector.instPreLambdaRing`, `PaperLib.BigWittVector.ghostComponent_lambda`, `PaperLib.BigWittVector.map_lambda`, `PaperLib.BigWittVector.adamsOp_eq_frobenius`, `PaperLib.BigWittVector.instIsAdamsLambdaRing`, `PaperLib.BigWittVector.oppositeSeries_teichmuller`
- `PaperLib.IsSpecialLambdaRing`, `PaperLib.PreLambdaRing.oppositeRingHom`, `PaperLib.IsSpecialLambdaRing.oppositeSeries_adamsOp`, `PaperLib.IsSpecialLambdaRing.oppositeSeries_oppositeOp`, `PaperLib.IsSpecialLambdaRing.toIsAdamsLambdaRing`, `PaperLib.IsAdamsLambdaRing.toIsSpecialLambdaRing_of_noZeroSMulDivisors`, `PaperLib.LambdaRing.instIsSpecialLambdaRingInt`, `PaperLib.LambdaRing.instIsSpecialLambdaRingToricPolynomial`, `PaperLib.BigWittVector.instIsSpecialLambdaRing`

**Sources**: [Knutson 1973](https://doi.org/10.1007/bfb0069217), *λ-Rings and the Representation Theory of the Symmetric Group*; Weibel 2013, *The K-book: an introduction to algebraic K-theory*; [Wilkerson 1982](https://doi.org/10.1080/00927878208822717), *Lambda-rings, binomial domains, and vector bundles over CP(∞)*; [Dress & Siebeneicher 1989](https://doi.org/10.1016/0001-8708(89)90027-3), *The Burnside ring of the infinite cyclic group and its relations to the necklace algebra, λ-rings, and the universal ring of Witt vectors*


### Reduced Artin–Schreier–Witt Defining Equations, Upper Breaks, and Genus Stability

`PaperLib.RingTheory.WittVector.ReducedDefiningTower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/ReducedDefiningTower.lean) · 52 public theorems · 19 definitions · 1,110 lines

Flags: 4 formalization caveats

For a prime $p$ and a commutative ring or field $k$ of characteristic $p$, a geometric $\mathbb{Z}_p$-tower of the projective line $\mathbb{P}^1_k$ totally ramified at $\infty$ and unramified over $\mathbb{A}^1_k$ admits a reduced Artin–Schreier–Witt defining equation $$ F(\mathbf{y}) - \mathbf{y} = f(X), \qquad f(X) = \sum_{i = 0}^{\infty} p^i \sum_{\substack{\ell \ge 1 \\ p \nmid \ell}} [a_{i, \ell}] [X]^\ell, \qquad f_i(X) = \sum_{\substack{\ell \ge 1 \\ p \nmid \ell}} a_{i, \ell} X^\ell \in k[X], \quad f_0 \neq 0, $$ where every positive exponent in each polynomial $f_i$ is coprime to $p$ and the constant term vanishes. By the Kosters–Wan ramification and Riemann–Hurwitz formulas, the Swan conductor (largest upper ramification break at $\infty$) of a character of exact order $p^n$ ($n \ge 1$) and the genus $g_n$ of the $n$-th layer curve satisfy $$ s_n = \max_{0 \le i &lt; n} p^{n - 1 - i} \deg f_i \qquad (\deg 0 = -\infty), \qquad 2 g_n = \sum_{r = 1}^n (p - 1) p^{r - 1} (s_r - 1). $$

**Main definitions**

- `WittVector.IsPReducedPoly`: polynomials with zero constant term supported on exponents not divisible by `p`.
- `WittVector.ReducedEquation`: reduced Artin–Schreier–Witt defining equations `(f_i)_{i ≥ 0}` with `f_0 ≠ 0` and each `f_i` `p`-reduced.
- `WittVector.ReducedEquation.truncateHead`, `WittVector.ReducedEquation.evalHeadWitt`, `WittVector.ReducedEquation.evalWitt`, `WittVector.wittFrobeniusTrace`: finite head truncation, convergent evaluation in `WittVector p L`, and canonical Witt Frobenius trace into `ℤ_[p]`.
- `WittVector.ReducedEquation.upperBreak`, `WittVector.ReducedEquation.twoMulGenus`, `WittVector.ReducedEquation.curveGenus`: Swan conductor sequence `s_n` and genus sequence `g_n`.
- `WittVector.ReducedEquation.IsGenusStable`, `WittVector.ReducedEquation.IsRamificationStable`, `WittVector.ReducedEquation.HasMinimalBreakRatios`, `WittVector.ReducedEquation.HasEventualMinimalBreakRatios`: geometric stability predicates.
- `WittVector.ReducedEquation.normalizedDegree`, `WittVector.ReducedEquation.maxNormalizedLevel`, `WittVector.ReducedEquation.maxLevelDegree`, `WittVector.ReducedEquation.maxNormalizedSlope`, `WittVector.ReducedEquation.stableBreak`: ramification parameters `m, d, δ, D_n`.
- `WittVector.kostersWanCorrigendumEquation`: explicit reduced tower `f_i(X) = X^{2 p^i - 1}`.

**Main results**

- `WittVector.ReducedEquation.two_mul_curveGenus` and `WittVector.ReducedEquation.riemannHurwitz_conductor_formula`: integrality of `g_n` for all primes `p` (including `p = 2`) and the Riemann–Hurwitz conductor identity.
- `WittVector.ReducedEquation.isGenusStable_iff_isRamificationStable`: Kosters–Wan criterion equating genus stability with ramification stability `s_n = λ p^{n - 1} + μ` (`λ > 0`, `μ ≤ 0`).
- `WittVector.ReducedEquation.hasEventualMinimalBreakRatios_iff_existsUnique`: eventual minimal break ratios hold iff `deg f_i / p^i` attains a global maximum, attained at a unique level `m`.
- `WittVector.ReducedEquation.hasMinimalBreakRatios_iff_maxNormalizedLevel_eq_zero` and `WittVector.ReducedEquation.HasEventualMinimalBreakRatios.isGenusStable`: minimal break ratios from level `1` correspond to `m = 0`, and eventual minimal break ratios imply genus stability.
- `WittVector.isGenusStable_kostersWanCorrigendumEquation` and `WittVector.not_hasEventualMinimalBreakRatios_kostersWanCorrigendumEquation`: genus stability does not imply eventual minimal break ratios.

**Literature-linked results**

- *theorem, exact match* — p-reduced polynomials, reduced Artin-Schreier-Witt defining equations, Swan upper breaks, genus, stability predicates, normalized degree, and Kosters-Wan corrigendum tower. (13 declarations; Kosters & Wan 2016; Davis, Wan & Xiao 2016; Schmid 1936)
- *theorem, exact match* — Riemann-Hurwitz conductor-genus formula, equivalence of genus stability and ramification stability, eventual minimal break ratios criterion, and Kosters-Wan corrigendum counterexample. (8 declarations; Kosters & Wan 2016; Davis, Wan & Xiao 2016; Thomas 2008; Schmid 1936)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Kosters & Wan 2016](https://doi.org/10.48550/arxiv.1607.00523), *On the arithmetic of Z_p-extensions*; [Davis, Wan & Xiao 2016](https://doi.org/10.1007/s00208-015-1262-4), *Newton slopes for Artin-Schreier-Witt towers*; [Schmid 1936](https://doi.org/10.1515/crll.1936.175.108), *Zyklische algebraische Funktionenkörper vom Grade p^n über endlichem Konstantenkörper der Charakteristik p*; [Thomas 2008](https://doi.org/10.5802/jtnb.514), *Ramification groups in Artin-Schreier-Witt extensions*


### Universal Adjunction of Perfect Witt Rings and Structure of Strict `p`-Rings

`PaperLib.RingTheory.WittVector.StrictRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/StrictRing.lean) · 51 public theorems · 18 definitions · 941 lines

Over a perfect commutative ring `R` of prime characteristic `p`, every `p`-typical Witt vector `x : WittVector p R` is uniquely determined by its Teichmüller coordinate sequence `x.teichmullerCoeff : ℕ → R` (`TauCeti.RingTheory.WittVector.TeichmullerCoeff`). This module constructs the inverse assembly `WittVector.ofTeichmullerCoeff` and bijection `WittVector.teichmullerCoeffEquiv`, proves the Lazard–Illusie universal lifting adjunction `WittVector.liftPerfectEquiv : (WittVector p R →+* A) ≃ (R →+* A ⧸ Ideal.span {(p : A)})` and multiplicative Teichmüller lift `WittVector.teichmullerLift` into `p`-adically complete rings `A`, defines `IsStrictPRing p A`, and establishes Serre's structure isomorphism `IsStrictPRing.wittRingEquiv`, morphism bijection `IsStrictPRing.homEquiv`, unique Frobenius automorphism `IsStrictPRing.frobeniusLiftEquiv`, and independence of the three axioms over nontrivial commutative rings.

**Main declarations**

- `WittVector.ofTeichmullerCoeff`, `WittVector.teichmullerCoeffEquiv`: inverse Teichmüller coordinate assembly and bijection `WittVector p R ≃ (ℕ → R)`.
- `IsAdicComplete.span_singleton_of_isNilpotent`, `WittVector.liftPerfect`, `WittVector.modPRingHom`, `WittVector.liftPerfectEquiv`, `WittVector.teichmullerLift`: nilpotent adic completeness, universal Witt lifting adjunction `(WittVector p R →+* A) ≃ (R →+* A ⧸ Ideal.span {(p : A)})`, and unique multiplicative Teichmüller section.
- `IsStrictPRing`, `WittVector.ringEquivOfStrictQuotient`, `IsStrictPRing.wittRingEquiv`, `IsStrictPRing.homEquiv`, `IsStrictPRing.frobeniusLift`, `IsStrictPRing.frobeniusLiftEquiv`, `IsStrictPRing.not_isStrictPRing_int`, `IsStrictPRing.not_isStrictPRing_zmod`, `IsStrictPRing.not_isStrictPRing_powerSeries_padicInt`: strict `p`-rings, Serre's structure theorem, morphism bijection, unique Frobenius automorphism, and axiom-separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Teichmüller coordinate bijection, universal lift from W(R) of a perfect ring R, strict p-ring class, isomorphism A ≃+* W(A/(p)), and canonical Frobenius lift. (9 declarations; Serre 1979; Serre 1968; Witt 1937; Bhatt & Scholze 2016)
- *theorem, exact match* — Existence and uniqueness of lifts from W(R) and multiplicative Teichmüller lifts, Frobenius functoriality, and uniqueness of the Frobenius lift on strict p-rings. (6 declarations; Serre 1979; Serre 1968; Witt 1937)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; Serre 1968, *Corps locaux*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad p^n. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p*; [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*


### Truncated Witt Towers, Operators, Ghost Morphisms, and Characteristic-Free Units

`PaperLib.RingTheory.WittVector.Truncated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/Truncated.lean) · 84 public theorems · 15 definitions · 947 lines

Operator calculus, exact tower sequences (`0 → W_k(R) →[V^n] W_{n + k}(R) → W_n(R) → 0`), characteristic-free level-lowering Frobenius (`W_{n + 1}(R) →+* W_n(R)`), characteristic-`p` Frobenius endomorphisms/automorphisms, truncated ghost morphisms and `[Invertible (p : R)]` isomorphisms, and unconditional ghost unit characterizations (with Jacobson specialization and sharpness witnesses over `ℚ`) for `WittVector p R` and `TruncatedWittVector p n R`.

**Main declarations**

- `WittVector.map_comp`, `WittVector.mapEquiv`, `TruncatedWittVector.mapEquiv`, `TruncatedWittVector.instSubsingletonZero`, `TruncatedWittVector.instUniqueZero`, `TruncatedWittVector.lengthOneRingEquiv`.
- `TruncatedWittVector.teichmuller`, `TruncatedWittVector.ghostComponent`, `TruncatedWittVector.ghostMap`, `TruncatedWittVector.ghostEquiv`.
- `TruncatedWittVector.verschiebung`, `TruncatedWittVector.verschiebungIterate`, `TruncatedWittVector.mem_ker_truncate_iff_exists_verschiebungIterate`, `TruncatedWittVector.exact_verschiebungIterate_truncate`, `TruncatedWittVector.ker_truncate_sq_eq_bot_of_le`, `TruncatedWittVector.ker_truncate_one_two_int_sq_ne_bot`.
- `TruncatedWittVector.frobenius`, `TruncatedWittVector.frobenius_verschiebung`, `TruncatedWittVector.verschiebung_mul_frobenius`, `TruncatedWittVector.frobeniusEnd`, `TruncatedWittVector.map_frobeniusEnd`, `TruncatedWittVector.frobeniusEquiv`.
- `WittVector.add_iterate_verschiebung_coeff_of_lt`, `WittVector.add_iterate_verschiebung_coeff_self`, `WittVector.mul_iterate_verschiebung_coeff_self`, `WittVector.isUnit_iff_forall_isUnit_ghostComponent`, `TruncatedWittVector.isUnit_iff_forall_isUnit_ghostComponent`, `TruncatedWittVector.isUnit_iff_isUnit_coeff_zero_of_mem_jacobson`, `TruncatedWittVector.isUnit_iff_isUnit_coeff_zero`, `TruncatedWittVector.exists_isUnit_coeff_zero_and_not_isUnit_rat`, `WittVector.exists_isUnit_coeff_zero_and_not_isUnit_rat`.

**Literature-linked results**

- *theorem, exact match* — Truncated Teichmüller lifts, ghost components/map/isomorphism, Verschiebung and its iterates, level-lowering Frobenius, and characteristic-p Frobenius endomorphism/automorphism. (10 declarations; Witt 1937; Serre 1979; Hazewinkel 2009; Illusie & Raynaud 1983)
- *theorem, exact match* — Exactness of 0 → W_k(R) → W_{n+k}(R) → W_n(R) → 0, F∘V and projection identities, ghost-component unit criteria, and constant-term unit criterion on W_n(R). (7 declarations; Witt 1937; Serre 1979; Hazewinkel 2009; Illusie & Raynaud 1983)

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Witt 1937](https://doi.org/10.1515/crll.1937.176.126), *Zyklische Körper und Algebren der Charakteristik p vom Grad p^n. Struktur diskret bewerteter perfekter Körper mit vollkommenem Restklassenkörper der Charakteristik p*; [Hazewinkel 2009](https://doi.org/10.1016/s1570-7954(08)00207-6), *Witt vectors. Part 1*; [Illusie & Raynaud 1983](https://doi.org/10.1007/bf02698774), *Les suites spectrales associées au complexe de de Rham-Witt*


### Interoperability of Uniform Perfectoid Tilts, Fontaine's `θ`, and Cuntz–Deninger Witt Vectors

`PaperLib.RingTheory.WittVector.UniformTiltWittInterop.FontaineWittBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/WittVector/UniformTiltWittInterop/FontaineWittBridge.lean) · 66 public theorems · 8 definitions · 1,000 lines

This module establishes the structural bridge connecting the uniform perfectoid tilt `TauCeti.Perfectoid.uniformTilt p B` and its bounded integral subring `plusSubring p h` with Mathlib's `WittVector.fontaineTheta` construction and the Cuntz–Deninger ghost-space realization `WittVector.cuntzDeningerX p R` of `p`-typical Witt vectors (all proved under standard Lean axioms).

**Main declarations**

- **Perfection and explicit Frobenius on `uniformTilt` and `plusSubring`**:
- `uniformTilt_pow_p_bijective`, `uniformTilt_frobeniusBijective`: bijectivity of `x ↦ x ^ p` and `_root_.frobenius (uniformTilt p B) p`.
- `uniformTilt_coeff_frobenius`, `uniformTilt_coeff_succ_frobenius`, `uniformTilt_coeff_frobeniusEquiv_symm`, `uniformTilt_coeff_iterate_frobeniusEquiv_symm`: coordinate shift identities for Frobenius and its inverse.
- `plusSubring_charP`, `plusSubring_pow_p_bijective`, `plusSubring_frobeniusBijective`, `plusSubringFrobeniusEquiv`, `uniformTilt_map_comm_frobenius`: characteristic-`p` perfection automorphism on `plusSubring p h` and functoriality along continuous ring homomorphisms.
- **Bounded plus-subring sharp map modulo `p` and modulo ideals**:
- `plusSharpModPRingHom`, `plusSharp_multiplicative_modP_ringHom`, `sharpQuot_eq_factor_comp`, `plusSharp_modP_eq_coeff_zero_plusEquiv`, `plusSharp_mono`, `sharpQuot_mono`: modulo-`p` specialization of `TauCeti.Perfectoid.uniformTilt.sharpQuot`, uniqueness modulo `p`, factorization via `Ideal.Quotient.factor`, identification with `Perfection.coeff _ p 0 ∘ plusEquiv h (Ideal.span {(p : Bplus)})`, and monotonicity under `Bplus ≤ Cplus`.
- **Teichmüller-lift Fontaine `θ` map on `WittVector p (plusSubring p h)`**:
- `fontaineThetaTilt`, `fontaineThetaTiltModPPow`, `teichmullerTilt_fontaineTheta_lift`, `mk_pow_fontaineThetaTilt`, `mk_fontaineThetaTilt_eq_plusSharp_modP`, `fontaineThetaTilt_verschiebung_mem_span_p`, `fontaineThetaTilt_unique_of_teichmuller`, `surjective_fontaineThetaTilt_of_frobenius_surjective`.
- **Characteristic-`p` tilt identification and Witt Frobenius equivalence**:
- `charPTiltEquivWittFrobeniusIso`, `charP_tiltEquiv_wittFrobeniusIso`, `charPPlusEquivWittIso`: canonical Witt ring isomorphisms induced by `equivOfCharP p B` and `plusEquivOfCharP p h`, commuting with Witt Frobenius, Verschiebung, and Teichmüller lifts.
- **Cuntz–Deninger ghost-space operators and `piMap` interoperability**:
- `wittGhost_cuntzDeninger_piMap_simp`, `wittGhost_cuntzDeninger_piMap_comp`, `piMap_iterate_cuntzDeningerV`, `cuntzDeningerV_X_commutation_identity`, `ghostToCuntzDeningerX_iterate_verschiebung`, `cuntzDeningerX_map_charP_tiltEquiv`, `cuntzDeningerX_map_uniformTiltMap_comm_V`, `cuntzDeningerX_map_plusSharpModP_ghostToX`, `cuntzDeningerX_V_eq_zero_of_charP`.
- **Concrete non-vacuity and sharpness witnesses**:
- `exists_nontrivial_perfectoid_uniformTilt_fontaineTheta` (instantiated via `ℂ_[p]`), `exists_nontrivial_charP_perfect_uniformTilt_witt` (instantiated via `uniformTilt p ℂ_[p]`), `cuntzDeningerV_X_witness_int`, and `cuntzDeningerV_X_vanish_zmod`.

**Literature-linked results**

- *theorem, exact match* — Frobenius automorphism on B^{♭+}, mod-p sharp map, Fontaine's θ on the uniform tilt (and modulo p^{n+1}), and characteristic-p tilt-Witt isomorphisms. (6 declarations; Scholze 2012; Scholze & Weinstein 2020; Bhatt & Scholze 2016; Cuntz & Deninger 2015)
- *theorem, exact match* — Perfection of uniform tilts, compatibility and Teichmüller uniqueness of Fontaine's θ, surjectivity under surjective Frobenius, and Cuntz-Deninger ghost-space bridge. (7 declarations; Scholze 2012; Scholze & Weinstein 2020; Cuntz & Deninger 2015)

**Sources**: [Scholze & Weinstein 2020](https://doi.org/10.23943/princeton/9780691202082.001.0001), *Berkeley Lectures on p-adic Geometry*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Scholze 2012](https://doi.org/10.1007/s10240-012-0042-x), *Perfectoid Spaces*; [Bhatt & Scholze 2016](https://doi.org/10.1007/s00222-016-0710-4), *Projectivity of the Witt vector affine Grassmannian*; [Cuntz & Deninger 2015](https://doi.org/10.1016/j.jalgebra.2015.05.029), *Witt vector rings and the relative de Rham Witt complex*


