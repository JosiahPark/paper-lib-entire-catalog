# K Theory

Area `PaperLib.NumberTheory.KTheory` of DeepMind's PaperLib: 22 modules, 1,152 public theorems, 432 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HilbertNormSymbol/DyadicArchimedean` | 79 | Wild Dyadic and Archimedean Local Hilbert Norm Residue Symbols |
| `HilbertNormSymbol/HilbertSymbolSynthesis` | 45 | Local Hilbert Norm Residue Symbols, Kummer Duality, and Milnor $K_2$ Synthesis |
| `HilbertNormSymbol/PadicPowerResidue` | 91 | Tame $p$-adic Power Residue Symbols, Hensel Lifting, and Local Nondegeneracy |
| `HilbertNormSymbol/TamePowerSymbol` | 69 | Local Tame Power Residue Symbols, Euler's Criterion, and DVR Radical Exactness |
| `MooreReciprocityKernel/QuadraticProductLaw` | 25 | Hilbert's Quadratic Product Law and Equivalence with Gauss's Quadratic Reciprocity |
| `MooreReciprocityKernel/RationalLocalSymbol` | 64 | Rational Local Quadratic Hilbert Symbols and Induced $K_2(\mathbb{Q})$ Characters |
| `MooreReciprocityKernel/TatePrimeFilter` | 86 | Tate's Euclidean Prime Filtration and the Calculation of $K_2^{\mathrm{M}}(\mathbb{Q})$ |
| `QuillenFiniteGeneration/ArithmeticGroupHomology` | 40 | Arithmetic Group Homology, Dirichlet Units, Euclidean `K₁`, and `ℚˣ` Counterexamples |
| `QuillenFiniteGeneration/HermitianReduction` | 101 | Canonical Trace-Hermitian Reduction and Arithmetic Congruence Subgroups over Number Rings |
| `QuillenFiniteGeneration/QuillenFinitenessSynthesis` | 31 | Quillen's Finite-Generation Architecture for Algebraic `K`-Theory of Number Rings |
| `QuillenFiniteGeneration/SpectralFiniteness` | 24 | Spectral Sequence Finiteness for Bounded and First-Quadrant Filtered Chain Complexes |
| `QuillenFiniteGeneration/SteinitzProjectiveClass` | 43 | Steinitz Classification of Projective Modules and Finite Generation of `K_0(𝓞 F)` |
| `QuillenFiniteGeneration/SteinitzSummandOrbits` | 41 | Arithmetic `GL_n(R)` Action on Summand Filtrations and Steinitz Orbit Classification |
| `QuillenFiniteGeneration/SummandFiltration` | 63 | Direct-Summand Subposet, Saturation Equivalence, and Quillen's Rank Filtration |
| `SolomonTitsBuilding/ApartmentChamber` | 68 | Linear Actions, Coordinate Apartments, and Flag Transitivity |
| `SolomonTitsBuilding/ConicalPoset` | 35 | Conical Posets, Order-Complex Homotopies, and Poset Cone Subpolyhedra |
| `SolomonTitsBuilding/Defs` | 29 | Foundational Poset, Apartment, and Opposition Carriers of the Spherical Tits Building |
| `SolomonTitsBuilding/OppositeBruhat` | 35 | Opposite Chambers and Unitriangular Bruhat Parametrization |
| `SolomonTitsBuilding/PosetHomology` | 54 | Ordered Poset Homology, Conical Contraction, and Apartment Cycles |
| `SolomonTitsBuilding/QuillenConical` | 58 | Quillen's Star Subposet, Opposite Hyperplanes, and Inductive Building Structure |
| `SolomonTitsBuilding/SolomonTitsSynthesis` | 27 | Spherical Tits Buildings, Solomon–Tits Homotopy Theory, and Steinberg Modules |
| `SolomonTitsBuilding/SteinbergPresentation` | 44 | Homological Solomon–Tits Theorem and Opposite-Chamber Steinberg Basis |

### Wild Dyadic and Archimedean Local Hilbert Norm Residue Symbols

`PaperLib.NumberTheory.KTheory.HilbertNormSymbol.DyadicArchimedean` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/HilbertNormSymbol/DyadicArchimedean.lean) · 79 public theorems · 12 definitions · 873 lines

Following J. Milnor (*Introduction to Algebraic K-Theory*, §11) and C. C. Moore (*Publ. Math. IHÉS* 35, 1968, §§2–3), this module constructs and classifies the local Hilbert norm residue symbols valued in the group of $m$-th roots of unity $\mu_m(F_v)$ (`rootsOfUnity`) at the Archimedean completions $F_v = \mathbb{R}$ ($m = 2$) and $F_v = \mathbb{C}$ ($m \ge 1$) and at the wild dyadic completion $F_v = \mathbb{Q}_2$ ($m = 2$):

1. **Canonical sign-to-$\mu_2(F)$ isomorphism**: over any field $F$ with $2 \neq 0$, the integer unit inclusion $\mathbb{Z}^\times \to \mu_2(F)$ sending $\pm 1 \mapsto \pm 1$ is a multiplicative group isomorphism (`intUnitsEquivRootsOfUnityTwo`), and $|\mu_2(F)| = 2$.
2. **Real Archimedean local Hilbert norm residue symbol ($\mathbb{R}$, $m = 2$)**: closed sign formula, Steinberg symbol law, surjective descent $K_2^{\mathrm{M}}(\mathbb{R}) \to \mu_2(\mathbb{R})$ (`realHilbertK2Hom`), concrete values $(-1, -1)_{\mathbb{R}} = -1$ and $(-1, 2)_{\mathbb{R}} = 1$, full local nondegeneracy modulo $(\mathbb{R}^\times)^2$, and sharpness both for $m = 4$ ($|\mu_4(\mathbb{R})| = 2 \neq 4$) and over the non-local formal Laurent series field $\mathbb{R}((X))$.
3. **Complex Archimedean local Hilbert norm residue symbol ($\mathbb{C}$, $m \ge 1$)**: existence of $m$-th roots in $\mathbb{C}^\times$, cardinality $|\mu_m(\mathbb{C})| = m$, uniqueness of the trivial Steinberg symbol into $\mu_m(\mathbb{C})$, triviality on $K_2^{\mathrm{M}}(\mathbb{C})$, and the exact local nondegeneracy equivalence on $\mathbb{C}^\times$.
4. **Wild dyadic local Hilbert norm residue symbol ($\mathbb{Q}_2$, $m = 2$)**: Serre's explicit formula in $\mu_2(\mathbb{Q}_2)$, the Steinberg symbol law $(a, 1 - a)_2 = 1$ and bimultiplicativity, surjective descent $K_2^{\mathrm{M}}(\mathbb{Q}_2) \to \mu_2(\mathbb{Q}_2)$ (`dyadicHilbertK2Hom`), concrete evaluations $(-1, -1)_2 = -1$, $(-1, 2)_2 = 1$, $(-1, 5)_2 = 1$, $(2, 5)_2 = -1$, and $(2, 7)_2 = 1$, and full local nondegeneracy modulo $(\mathbb{Q}_2^\times)^2$ on $\mathbb{Q}_2^\times$, on the generator triple $\{-1, 2, 5\}$, and across the eight square-class representatives $\{\pm 1, \pm 5, \pm 2, \pm 10\}$.

**Main declarations**

- `NumberTheory.KTheory.DyadicArchimedean.intUnitsToRootsOfUnityTwo`, `NumberTheory.KTheory.DyadicArchimedean.intUnitsEquivRootsOfUnityTwo`, `NumberTheory.KTheory.DyadicArchimedean.natCard_rootsOfUnity_two`, `NumberTheory.KTheory.DyadicArchimedean.isSteinbergSymbol_comp_monoidHom`.
- `NumberTheory.KTheory.DyadicArchimedean.realHilbertNormSymbol`, `NumberTheory.KTheory.DyadicArchimedean.realHilbertNormSymbol_eq_ite`, `NumberTheory.KTheory.DyadicArchimedean.isSteinbergSymbol_realHilbertNormSymbol`, `NumberTheory.KTheory.DyadicArchimedean.realHilbertK2Hom`, `NumberTheory.KTheory.DyadicArchimedean.realHilbertK2Hom_surjective`, `NumberTheory.KTheory.DyadicArchimedean.forall_realHilbertNormSymbol_eq_one_iff_exists_sq`, `NumberTheory.KTheory.DyadicArchimedean.forall_realHilbertNormSymbol_eq_one_iff_pos`, `NumberTheory.KTheory.DyadicArchimedean.rootsOfUnity_four_real_eq_two`, `NumberTheory.KTheory.DyadicArchimedean.natCard_rootsOfUnity_four_real`, `NumberTheory.KTheory.DyadicArchimedean.not_isSteinbergSymbol_laurentSeries_real`.
- `NumberTheory.KTheory.DyadicArchimedean.complexHilbertNormSymbol`, `NumberTheory.KTheory.DyadicArchimedean.exists_pow_eq_complex_units`, `NumberTheory.KTheory.DyadicArchimedean.natCard_rootsOfUnity_complex`, `NumberTheory.KTheory.DyadicArchimedean.isSteinbergSymbol_complexHilbertNormSymbol`, `NumberTheory.KTheory.DyadicArchimedean.eq_complexHilbertNormSymbol_of_isSteinbergSymbol`, `NumberTheory.KTheory.DyadicArchimedean.complexHilbertK2Hom`, `NumberTheory.KTheory.DyadicArchimedean.forall_complexHilbertNormSymbol_eq_one_iff_exists_pow`.
- `NumberTheory.KTheory.DyadicArchimedean.dyadicHilbertNormSymbol`, `NumberTheory.KTheory.DyadicArchimedean.dyadicHilbertNormSymbol_eq_serre`, `NumberTheory.KTheory.DyadicArchimedean.isSteinbergSymbol_dyadicHilbertNormSymbol`, `NumberTheory.KTheory.DyadicArchimedean.dyadicHilbertK2Hom`, `NumberTheory.KTheory.DyadicArchimedean.dyadicHilbertK2Hom_surjective`, `NumberTheory.KTheory.DyadicArchimedean.forall_dyadicHilbertNormSymbol_eq_one_iff_exists_sq`, `NumberTheory.KTheory.DyadicArchimedean.dyadicHilbertNormSymbol_generators_eq_one_iff_exists_sq`.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Local Hilbert Norm Residue Symbols, Kummer Duality, and Milnor $K_2$ Synthesis

`PaperLib.NumberTheory.KTheory.HilbertNormSymbol.HilbertSymbolSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/HilbertNormSymbol/HilbertSymbolSynthesis.lean) · 45 public theorems · 9 definitions · 505 lines

Following J. Milnor (1971), *Introduction to Algebraic K-Theory*, §11, and C. C. Moore (1968), *Group extensions of p-adic and adelic linear groups*, *Publ. Math. IHÉS* **35**, 5–70 (§§2–4), we synthesize the theory of $m$-th local Hilbert norm residue symbols across tamely ramified non-archimedean local fields, the wild dyadic field $\mathbb{Q}_2$, and the archimedean local fields $\mathbb{R}$ and $\mathbb{C}$:

1. **Axiomatic Local Norm Residue Symbols (`NormResidueSymbol`)**: characterizes a Steinberg symbol $s : K^\times \times K^\times \to \mu_m(K)$ whose right radical equals $(K^\times)^m$, derives its universal Milnor $K_2^{\mathrm{M}}(K)$ homomorphism `k2Hom`, left–right radical duality `radical_left`, and $m$-torsion annihilation on $K_2^{\mathrm{M}}(K)$.
2. **Nondegenerate Kummer Power-Class Pairing (`NormResidueSymbol.powerClassPairing`)**: descends $s$ to $K^\times / (K^\times)^m \times K^\times / (K^\times)^m \to \mu_m(K)$ and proves both left and right Pontryagin-style injectivity into the character group of $K^\times / (K^\times)^m$.
3. **Four-Regime Local Field Instantiation**: constructs canonical norm residue symbols for tamely ramified $p$-adic $m$-th power symbols ($m \mid p - 1$, bridged to the DVR tame power symbol), the wild dyadic symbol on $\mathbb{Q}_2$ ($m = 2$), the real sign symbol on $\mathbb{R}$ ($m = 2$), and the unique Steinberg symbol on $\mathbb{C}$ ($m \ge 1$).
4. **Concrete Higher-Power Witnesses & Hypothesis Sharpness**: establishes non-$2$-torsion $2 \cdot \{5, 2\} \neq 0$ in $K_2^{\mathrm{M}}(\mathbb{Q}_5)$, impossibility of a cubic norm residue symbol on $\mathbb{Q}_5$ ($3 \nmid 5 - 1$), and failure of the Steinberg symbol axioms over the non-local discretely valued field $\mathbb{R}((X))$.

**Public declarations** (extracted from source; the module docstring lists none)

`NormResidueSymbol`, `symbol_mul_left`, `symbol_mul_right`, `symbol_one_left`, `symbol_one_right`, `symbol_steinberg`, `symbol_symm`, `symbol_neg_self`, `symbol_self`, `symbol_pow_m_left`, `symbol_pow_m_right`, `radical_left`, `k2Hom`, `k2Hom_def`, `k2Hom_ofAdd_symbol₂`, `eq_k2Hom_of_symbol₂`, `k2Hom_nsmul_m`, `nsmul_symbol₂_ne_zero_of_not_dvd`, `bilinHom`, `bilinHom_def`, `bilinHom_apply`, `powerSubgroup_le_ker_bilinHom`, `leftPowerClassHom`, `leftPowerClassHom_def`, `leftPowerClassHom_mk`, `powerSubgroup_le_ker_leftPowerClassHom_flip`, `powerClassPairing`, `powerClassPairing_def`, `powerClassPairing_mk`, `powerClassPairing_eq_one_forall_iff`, `powerClassPairing_eq_one_forall_left_iff`, `powerClassPairing_injective`, `powerClassPairing_flip_injective`, `padicNormResidueSymbol`, `padicNormResidueSymbol_def`, `padicNormResidueSymbol_k2Hom_eq`, `padicNormResidueSymbol_k2Hom_surjective`, `padicRootsOfUnityEquiv_padicNormResidueSymbol_eq_tamePowerSymbol`, `padicNormResidueSymbol_two_eq_hilbertSymbol`, `dyadicNormResidueSymbol` …

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Tame $p$-adic Power Residue Symbols, Hensel Lifting, and Local Nondegeneracy

`PaperLib.NumberTheory.KTheory.HilbertNormSymbol.PadicPowerResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/HilbertNormSymbol/PadicPowerResidue.lean) · 91 public theorems · 13 definitions · 1,360 lines

For a rational prime $p$ and a nonzero exponent $m \mid p - 1$, $\mathbb{Q}_p$ contains the full group $\mu_m(\mathbb{Q}_p)$ of $m$-th roots of unity via Hensel's lemma over $\mathbb{Z}_p$. Following J. Milnor (*Introduction to Algebraic K-Theory*, Princeton University Press, 1971, §11) and C. C. Moore (*Publications Mathématiques de l'IHÉS* 35, 1968, 5–70, §2), we establish:

1. **Hensel Power Lifting and $\mu_m(\mathbb{Q}_p) \simeq \mu_m(\mathbb{Z}/p\mathbb{Z})$**: `exists_pow_eq_padicIntUnits_iff`, `padicRootsOfUnityEquiv`, `card_rootsOfUnity_padic`, and `card_rootsOfUnity_padic_eq_iff`.
2. **The $m$-th $p$-adic Hilbert Norm Residue Symbol and $K_2^{\mathrm{M}}(\mathbb{Q}_p)$**: `padicTameZMod`, `padicHilbertNormSymbol`, `isSteinbergSymbol_padicHilbertNormSymbol`, `padicHilbertK2Hom`, and `padicHilbertK2Hom_surjective`.
3. **Full Local Nondegeneracy and Kummer Power-Class Pairing**: `padicHilbertNormSymbol_eq_one_forall_iff_exists_pow`, `padicHilbertNormSymbol_eq_one_forall_left_iff_exists_pow`, `padicHilbertPowerPairing`, and `padicHilbertPowerPairing_injective`.
4. **Quadratic Compatibility ($m = 2$), Concrete Witnesses, and Sharpness**: `padicHilbertNormSymbol_two_eq_hilbertSymbol`, concrete witnesses at $(p, m) = (5, 4)$, $(7, 3)$, $(3, 2)$, and sharpness `subsingleton_rootsOfUnity_three_padic_five` at $(5, 3)$.

**Public declarations** (extracted from source; the module docstring lists none)

`coprime_of_dvd_pred`, `not_dvd_of_dvd_pred`, `zmod_natCast_ne_zero_of_dvd_pred`, `norm_natCast_padicInt_eq_one`, `isUnit_natCast_padicInt`, `residueField_residue_eq_toZMod`, `unitsMap_residueField_residue`, `exists_pow_eq_zmodUnits_iff_pow_div_eq_one`, `exists_pow_eq_padicIntUnits_iff_of_not_dvd`, `exists_pow_eq_padicIntUnits_iff`, `rootsOfUnityZModEquivResidueField`, `rootsOfUnityZModEquivResidueField_def`, `coe_rootsOfUnityZModEquivResidueField`, `padicRootsOfUnityEquivOfNotDvd`, `padicRootsOfUnityEquivOfNotDvd_def`, `padicRootsOfUnityEquiv`, `padicRootsOfUnityEquiv_def`, `eq_of_toZMod_eq_of_pow_eq_one`, `norm_coe_rootsOfUnity_padic`, `coe_padicRootsOfUnityEquiv_of_coe_eq`, `card_rootsOfUnity_zmod`, `card_rootsOfUnity_padic`, `card_rootsOfUnity_padic_eq_iff`, `padicIntUnitToPadic`, `padicIntUnitToPadic_def`, `val_padicIntUnitToPadic`, `padicPrimeUnit`, `padicPrimeUnit_def`, `val_padicPrimeUnit`, `padicTameZMod`, `padicTameZMod_def`, `isSteinbergSymbol_padicTameZMod`, `padicTameZMod_units`, `padicTameZMod_unit_prime`, `padicTameZMod_prime_unit`, `padicTameZMod_prime_self`, `pow_div_mem_rootsOfUnity_zmod`, `zmodUnitsToRootsOfUnity`, `zmodUnitsToRootsOfUnity_def`, `coe_zmodUnitsToRootsOfUnity` …

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*


### Local Tame Power Residue Symbols, Euler's Criterion, and DVR Radical Exactness

`PaperLib.NumberTheory.KTheory.HilbertNormSymbol.TamePowerSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/HilbertNormSymbol/TamePowerSymbol.lean) · 69 public theorems · 7 definitions · 1,024 lines

Let $R$ be a discrete valuation ring with fraction field $K$, normalized discrete valuation $v_R : K^\times \to \mathbb{Z}$, and finite residue field $\kappa = R / \mathfrak{m}$ of cardinality $q$. Whenever a positive integer $m$ divides $q - 1$, raising units of $\kappa^\times$ to the exponent $(q - 1) / m$ defines a surjective group homomorphism $\chi_{\kappa, m} : \kappa^\times \to \mu_m(\kappa)$ onto the cyclic group of $m$-th roots of unity in $\kappa$, whose kernel is precisely $(\kappa^\times)^m$ (Euler's $m$-th power criterion).

**Main declarations**

- `NumberTheory.KTheory.TamePowerSymbol.finiteFieldPowerResidueHom`, `NumberTheory.KTheory.TamePowerSymbol.natCard_rootsOfUnity_eq`, `NumberTheory.KTheory.TamePowerSymbol.card_rootsOfUnity_eq`, `NumberTheory.KTheory.TamePowerSymbol.natCard_rootsOfUnity_eq_iff`, `NumberTheory.KTheory.TamePowerSymbol.finiteFieldPowerResidueHom_surjective`, `NumberTheory.KTheory.TamePowerSymbol.finiteFieldPowerResidueHom_eq_one_iff`, `NumberTheory.KTheory.TamePowerSymbol.ker_finiteFieldPowerResidueHom`.
- `NumberTheory.KTheory.TamePowerSymbol.tamePowerSymbol`, `NumberTheory.KTheory.TamePowerSymbol.isSteinbergSymbol_tamePowerSymbol`, `NumberTheory.KTheory.TamePowerSymbol.tamePowerK2Hom`, `NumberTheory.KTheory.TamePowerSymbol.tamePowerK2Hom_surjective`.
- `NumberTheory.KTheory.TamePowerSymbol.tamePowerSymbol_units_map`, `NumberTheory.KTheory.TamePowerSymbol.tamePowerSymbol_unit_irreducible`, `NumberTheory.KTheory.TamePowerSymbol.tamePowerSymbol_irreducible_unit`, `NumberTheory.KTheory.TamePowerSymbol.unramifiedUnitPart`, `NumberTheory.KTheory.TamePowerSymbol.forall_tamePowerSymbol_eq_one_iff_of_irreducible`, `NumberTheory.KTheory.TamePowerSymbol.forall_tamePowerSymbol_eq_one_iff`.
- `NumberTheory.KTheory.TamePowerSymbol.padicTamePowerSymbol`, `NumberTheory.KTheory.TamePowerSymbol.padicTamePowerK2Hom`, `NumberTheory.KTheory.TamePowerSymbol.orderOf_padicTamePowerSymbol_two_five`, `NumberTheory.KTheory.TamePowerSymbol.two_nsmul_symbol₂_two_five_ne_zero`, `NumberTheory.KTheory.TamePowerSymbol.orderOf_padicTamePowerSymbol_three_seven`, `NumberTheory.KTheory.TamePowerSymbol.orderOf_padicTamePowerSymbol_neg_one_three`, `NumberTheory.KTheory.TamePowerSymbol.bijective_powMonoidHom_three_zmod_five`, `NumberTheory.KTheory.TamePowerSymbol.subsingleton_rootsOfUnity_three_zmod_five`.

**Sources**: [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Hilbert's Quadratic Product Law and Equivalence with Gauss's Quadratic Reciprocity

`PaperLib.NumberTheory.KTheory.MooreReciprocityKernel.QuadraticProductLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/MooreReciprocityKernel/QuadraticProductLaw.lean) · 25 public theorems · 3 definitions · 889 lines

Building on `PaperLib.NumberTheory.KTheory.MooreReciprocityKernel.RationalLocalSymbol` and following J. Milnor (*Introduction to Algebraic K-Theory*, Princeton University Press, 1971, §11, Corollary 11.10) and C. C. Moore (*Publications Mathématiques de l'IHÉS* 35, 1968, 5–70, §7), this module proves that $\mathbb{Q}^\times$ is generated by $-1$, $2$, and the odd primes $p \neq 2$, establishes the exact logical equivalence between the global product law over all places of $\mathbb{Q}$ and Gauss's law of quadratic reciprocity together with its two supplementary laws for any candidate family of odd-prime residue characters, deduces Hilbert's global quadratic product law on both $\mathbb{Q}^\times$ and $K_2^{\mathrm{M}}(\mathbb{Q})$, and establishes place-omission sharpness witnesses at $\infty$, $2$, and every odd prime $p_0 \neq 2$.

**Main declarations**

- `NumberTheory.KTheory.QuadraticProductLaw.twoModUnit`, `NumberTheory.KTheory.QuadraticProductLaw.primeModUnit`, `NumberTheory.KTheory.QuadraticProductLaw.candidateOddSymbol`, `NumberTheory.KTheory.QuadraticProductLaw.isSteinbergSymbol_candidateOddSymbol`, `NumberTheory.KTheory.QuadraticProductLaw.finite_mulSupport_candidateOddSymbol`.
- `NumberTheory.KTheory.QuadraticProductLaw.ratUnits_closure_generators`, `NumberTheory.KTheory.QuadraticProductLaw.productLaw_forall_iff_generators`, `NumberTheory.KTheory.QuadraticProductLaw.quadraticReciprocity_iff_generatorProductLaw`, `NumberTheory.KTheory.QuadraticProductLaw.quadraticReciprocity_iff_productLaw`.
- `NumberTheory.KTheory.QuadraticProductLaw.hilbertQuadraticProductLaw`, `NumberTheory.KTheory.QuadraticProductLaw.hilbertQuadraticProductLaw_milnorK2`, `NumberTheory.KTheory.QuadraticProductLaw.legendreSym_reciprocity_from_hilbertProductLaw`.
- `NumberTheory.KTheory.QuadraticProductLaw.product_without_real_neg_one_eq_neg_one`, `NumberTheory.KTheory.QuadraticProductLaw.exists_product_without_real_ne_one`, `NumberTheory.KTheory.QuadraticProductLaw.product_without_dyadic_neg_one_eq_neg_one`, `NumberTheory.KTheory.QuadraticProductLaw.product_without_dyadic_two_three_eq_neg_one`, `NumberTheory.KTheory.QuadraticProductLaw.exists_product_without_dyadic_ne_one`, `NumberTheory.KTheory.QuadraticProductLaw.product_without_three_two_three_eq_neg_one`, `NumberTheory.KTheory.QuadraticProductLaw.exists_product_without_oddPrime_ne_one`, `NumberTheory.KTheory.QuadraticProductLaw.reciprocity_exchange_three_five`, `NumberTheory.KTheory.QuadraticProductLaw.reciprocity_exchange_three_seven`.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Ireland & Rosen 1990](https://doi.org/10.1007/978-1-4757-2103-4), *A Classical Introduction to Modern Number Theory*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*


### Rational Local Quadratic Hilbert Symbols and Induced $K_2(\mathbb{Q})$ Characters

`PaperLib.NumberTheory.KTheory.MooreReciprocityKernel.RationalLocalSymbol` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/MooreReciprocityKernel/RationalLocalSymbol.lean) · 64 public theorems · 10 definitions · 1,061 lines

Following J. Milnor (*Introduction to Algebraic K-Theory*, Princeton University Press, 1971, §11, Theorems 11.6 and 11.9) and C. C. Moore (*Publications Mathématiques de l'IHÉS* 35, 1968, 5–70, §7), this module constructs the local quadratic Hilbert symbols on $\mathbb{Q}^\times$ at the real place $\infty$, the dyadic prime $2$, and every odd prime $p$, establishes their closed local formulas and exact agreement with the norm-equation Hilbert symbols on $\mathbb{R}$, $\mathbb{Q}_2$, and $\mathbb{Q}_p$, proves their Steinberg symbol laws and descent to surjective group homomorphisms out of $K_2^{\mathrm{M}}(\mathbb{Q})$, computes their closed evaluations on the prime-and-sign generators $-1$, $2$, and odd primes $p \neq q$, and proves finite multiplicative support across all odd primes on both $\mathbb{Q}^\times$ and $K_2^{\mathrm{M}}(\mathbb{Q})$.

**Main declarations**

- `NumberTheory.KTheory.RationalLocalSymbol.twoRatUnit`, `NumberTheory.KTheory.RationalLocalSymbol.primeRatUnit`, `NumberTheory.KTheory.RationalLocalSymbol.ratRealHilbert`, `NumberTheory.KTheory.RationalLocalSymbol.ratDyadicHilbert`, `NumberTheory.KTheory.RationalLocalSymbol.ratTameSymbol`, `NumberTheory.KTheory.RationalLocalSymbol.oddEulerSignHom`, `NumberTheory.KTheory.RationalLocalSymbol.ratOddHilbert`.
- `NumberTheory.KTheory.RationalLocalSymbol.ratRealHilbert_eq_hilbertSymbol_real`, `NumberTheory.KTheory.RationalLocalSymbol.ratDyadicHilbert_eq_serreFormula`, `NumberTheory.KTheory.RationalLocalSymbol.exists_two_zpow_mul_odd_mul_sq`, `NumberTheory.KTheory.RationalLocalSymbol.ratDyadicHilbert_two_zpow_mul_odd`, `NumberTheory.KTheory.RationalLocalSymbol.ratOddHilbert_eq_quadraticChar_tameSymbol`, `NumberTheory.KTheory.RationalLocalSymbol.cast_ratOddHilbert_eq_tameSymbol_pow`, `NumberTheory.KTheory.RationalLocalSymbol.ratOddHilbert_eq_hilbertSymbol_padic`.
- `NumberTheory.KTheory.RationalLocalSymbol.isSteinbergSymbol_ratRealHilbert`, `NumberTheory.KTheory.RationalLocalSymbol.isSteinbergSymbol_ratDyadicHilbert`, `NumberTheory.KTheory.RationalLocalSymbol.isSteinbergSymbol_ratOddHilbert`, `NumberTheory.KTheory.RationalLocalSymbol.ratRealHilbertK2Hom`, `NumberTheory.KTheory.RationalLocalSymbol.ratDyadicHilbertK2Hom`, `NumberTheory.KTheory.RationalLocalSymbol.ratOddHilbertK2Hom`, `NumberTheory.KTheory.RationalLocalSymbol.ratRealHilbertK2Hom_surjective`, `NumberTheory.KTheory.RationalLocalSymbol.ratDyadicHilbertK2Hom_surjective`, `NumberTheory.KTheory.RationalLocalSymbol.ratOddHilbertK2Hom_surjective`.
- `NumberTheory.KTheory.RationalLocalSymbol.finite_mulSupport_ratTameSymbol`, `NumberTheory.KTheory.RationalLocalSymbol.finite_mulSupport_ratOddHilbert`, `NumberTheory.KTheory.RationalLocalSymbol.finite_mulSupport_ratOddHilbertK2Hom`.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Tate's Euclidean Prime Filtration and the Calculation of $K_2^{\mathrm{M}}(\mathbb{Q})$

`PaperLib.NumberTheory.KTheory.MooreReciprocityKernel.TatePrimeFilter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/MooreReciprocityKernel/TatePrimeFilter.lean) · 86 public theorems · 21 definitions · 1,395 lines

This module formalizes John Tate's elementary Euclidean prime-filtration proof of the structure theorem for $K_2^{\mathrm{M}}(\mathbb{Q})$ (J. Milnor, *Introduction to Algebraic K-Theory*, Princeton University Press, 1971, §11, Theorem 11.6 and Lemmas 11.7–11.8, complementing C. C. Moore, *Publ. Math. IHÉS* **35** (1968), 5–70):

1. **Bounded-prime rational units and Tate's filtration**: `ratBoundedUnits N ≤ ℚˣ` generated by `-1` and primes `p ≤ N`, and `tateSubgroup N ≤ MilnorKGroup ℚ 2` generated by symbols `{u, v}` with `u, v ∈ ratBoundedUnits N`, together with monotonicity, prime-factor membership, prime-step unit decompositions, and exhaustion `(⨆ N : ℕ, ratBoundedUnits N) = ⊤` and `(⨆ N : ℕ, tateSubgroup N) = ⊤`.
2. **Archimedean sign homomorphism and base filtration `L₀ = L₁ = L₂ ≃ ℤ/2ℤ` (Milnor Lemma 11.7)**: dyadic symbol vanishing `{-1, 2} = {2, -1} = {2, 2} = 0`, equality `tateSubgroup 2 = tateSubgroup 1 = tateSubgroup 0 = zmultiples {-1, -1}`, and `tateSubgroupTwoEquiv : tateSubgroup 2 ≃+ Additive ℤˣ` via the real Hilbert symbol.
3. **Tate's Euclidean prime step (Milnor Lemma 11.8)**: predecessor identity `{-1, n} = {n - 1, n}`, Euclidean remainder relation `{-r, p} - ({q, p} + {a, p}) ∈ tateSubgroup (p - 1)` for `p = q * a + r` (`1 < a < p`), product-remainder congruence `{a, p} + {b, p} - {(a * b) % p, p} ∈ tateSubgroup (p - 1)` for `1 ≤ a, b < p`, and coset generation of `tateSubgroup p` over `tateSubgroup (p - 1)`.
4. **Rational `p`-adic tame homomorphism, graded pieces, and Theorem 11.6**: `ratTameAddHom p` descended from the Bass–Tate tame map on `ℤ_[p]`/`ℚ_[p]`, vanishing on `tateSubgroup (p - 1)`, graded-piece isomorphism `tateGradedEquiv p`, and global isomorphism `milnorK2RatEquiv` onto `Additive ℤˣ × ⨁_{p ≠ 2} Additive (ZMod p)ˣ`.

**Main declarations**

- `natRatUnit`, `intRatUnit`, `ratBoundedGenerators`, `ratBoundedUnits`, `tateSubgroup`, `ratBoundedUnits_mono`, `intRatUnit_mem_ratBoundedUnits`, `iSup_ratBoundedUnits_eq_top`, `tateSubgroup_mono`, `iSup_tateSubgroup_eq_top`
- `ratRealHilbertSymbol`, `ratArchimedeanAddHom`, `symbol₂_neg_one_two_eq_zero`, `symbol₂_two_two_eq_zero`, `tateSubgroup_two_eq_zero`, `tateSubgroupTwoEquiv`
- `euclidean_div_symbol₂_sub_mem_tateSubgroup_pred`, `mul_mod_symbol₂_sub_mem_tateSubgroup_pred`, `exists_zmodUnit_symbol₂_sub_mem_tateSubgroup_pred`
- `padicResidueEquiv`, `ratTameAddHom`, `tateGradedEquiv`, `oddTameDirectSumHom`, `milnorK2RatHom`, `milnorK2RatEquiv`

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Moore 1968](https://doi.org/10.1007/bf02698923), *Group extensions of p-adic and adelic linear groups*; [Tate 1976](https://doi.org/10.1007/bf01390012), *Relations between K_2 and Galois cohomology*


### Arithmetic Group Homology, Dirichlet Units, Euclidean `K₁`, and `ℚˣ` Counterexamples

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.ArithmeticGroupHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/ArithmeticGroupHomology.lean) · 40 public theorems · 15 definitions · 931 lines

Developed under standard Lean axioms following D. Quillen (1973, §4–5), A. Borel and J.-P. Serre (1973, §11), and C. A. Weibel (*The K-Book*, Ch. IV.9 & V.8), this module establishes the base-rank group-homology and algebraic `K₁` finiteness theorems for rings of algebraic integers, together with proved sharpness counterexamples over the rational number field `ℚ`:

1. **Finite-group homology and low-degree homology of finitely generated groups**:
- All-degree finiteness `Module.Finite R (groupHomology A q)` for finite groups `G`, `H₀(G, A)` finiteness for arbitrary groups, and `H₁(G, A)` finiteness for finitely generated groups with trivial `ℤ`-action (`finite_groupHomology_of_finiteGroup`, `finite_groupHomology_zero`, `finite_groupHomology_one_of_fg`).
2. **Noetherian commutative group rings and all-degree syzygy homology finiteness**:
- Hilbert's Basis Theorem `IsNoetherianRing (MonoidAlgebra R G)` for finitely generated commutative groups `G`, free `R[G]`-syzygy projective resolutions in `Rep R G`, and all-degree finiteness `Module.Finite R (groupHomology A q)` (`isNoetherianRing_monoidAlgebra_of_fg`, `nonempty_free_projectiveResolution_of_commGroup_fg`, `finite_groupHomology_of_commGroup_fg`, `finite_groupHomology_trivial_int_of_commGroup_fg`, `finite_groupHomology_of_mulEquiv_commGroup_fg`).
3. **Dirichlet unit finiteness and homology of arithmetic `GL₀(𝓞 F)` and `GL₁(𝓞 F)`**:
- Finite generation `Group.FG (𝓞 F)ˣ` and `Group.FG (GL (Fin 1) (𝓞 F))` for every number field `F`, and all-degree integral homology finiteness for `(𝓞 F)ˣ`, `GL₀(𝓞 F)`, and `GL₁(𝓞 F)` (`fg_units_ringOfIntegers`, `glOneUnitsMulEquiv`, `fg_gl_fin_one_ringOfIntegers`, `finite_groupHomology_gl_zero_ringOfIntegers`, `finite_groupHomology_gl_one_ringOfIntegers`).
4. **Unconditional `K₁(ℤ)` and norm-Euclidean `K₁(𝓞 F)` finiteness**:
- Cardinality `2` and finite generation of `TauCeti.AlgebraicK1 ℤ` (`algebraicK1IntMulEquivZModTwo`, `natCard_algebraicK1_int`, `fg_algebraicK1_int`) and finite generation of `TauCeti.AlgebraicK1 (𝓞 F)` for norm-Euclidean number fields (`fg_algebraicK1_ringOfIntegers_of_isEuclideanCommRing`).
5. **Concrete witnesses and `ℚˣ` sharpness counterexamples**:
- Non-vacuity witnesses on `Multiplicative ℤ` and `𝓞 ℚ` (`witness_arithmetic_homology_and_k1_rat`) and proved failure of finite generation over `ℚ` (`not_groupFG_ratUnits`, `not_groupFG_gl_fin_one_rat`, `not_groupFG_algebraicK1_rat`, `not_addGroupFG_additive_algebraicK1_rat`, `not_finite_groupHomology_gl_fin_one_rat`).

**Public declarations** (extracted from source; the module docstring lists none)

`finite_groupHomology_of_finiteGroup`, `addGroupFG_groupHomology_of_finiteGroup`, `finite_groupHomology_zero`, `addGroupFG_groupHomology_zero_trivial`, `finite_groupHomology_one_of_fg`, `addGroupFG_groupHomology_one_trivial_of_fg`, `isNoetherianRing_monoidAlgebra_of_fg`, `nonempty_free_projectiveResolution_of_commGroup_fg`, `finite_groupHomology_of_commGroup_fg`, `finite_groupHomology_trivial_int_of_commGroup_fg`, `addGroupFG_groupHomology_trivial_int_of_commGroup_fg`, `finite_groupHomology_of_mulEquiv_commGroup_fg`, `fg_units_ringOfIntegers`, `glOneUnitsMulEquiv`, `glOneUnitsMulEquiv_apply`, `glOneUnitsMulEquiv_symm_apply`, `fg_gl_fin_one_ringOfIntegers`, `subsingleton_gl_fin_zero`, `finite_groupHomology_units_ringOfIntegers`, `finite_groupHomology_gl_zero_of_finite`, `finite_groupHomology_gl_zero_ringOfIntegers`, `finite_groupHomology_gl_one_of_finite`, `finite_groupHomology_gl_one_ringOfIntegers`, `algebraicK1IntMulEquivZModTwo`, `finite_algebraicK1_int`, `natCard_algebraicK1_int`, `fg_algebraicK1_int`, `addGroupFG_additive_algebraicK1_int`, `IsEuclideanCommRing`, `isEuclideanCommRing_of_euclideanDomain`, `isEuclideanCommRing_of_ringEquiv`, `subsingleton_specialK1_of_isEuclideanCommRing`, `fg_algebraicK1_ringOfIntegers_of_subsingleton_specialK1`, `fg_algebraicK1_ringOfIntegers_of_isEuclideanCommRing`, `addGroupFG_additive_algebraicK1_ringOfIntegers_of_isEuclideanCommRing`, `fg_algebraicK1_of_ringEquiv_ringOfIntegers`, `isEuclideanCommRing_ringOfIntegers_rat`, `witness_arithmetic_homology_and_k1_rat`, `ratPrimeFreeSubgroup`, `not_groupFG_ratUnits` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*


### Canonical Trace-Hermitian Reduction and Arithmetic Congruence Subgroups over Number Rings

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.HermitianReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/HermitianReduction.lean) · 101 public theorems · 21 definitions · 1,263 lines

Following A. Borel & J.-P. Serre (1973), *Corners and arithmetic groups*, Comment. Math. Helv. 48, §7–9, D. Quillen (1973), *Finite generation of the groups $K_i$ of rings of algebraic integers*, LNM 341, §3–4, and C. A. Weibel (2013), *The K-Book*, GSM 145, Ch. V.8, this module develops the archimedean trace-Hermitian inner-product geometry on `Fin n → F` and `Fin n → 𝓞 F` together with Weil-restriction congruence subgroup torsion-freeness for `GL_n(𝓞 F)` over any number field `F`.

**Public declarations** (extracted from source; the module docstring lists none)

`canonicalHermitianNormSq`, `canonicalHermitianRealInner`, `canonicalHermitianNorm`, `canonicalHermitianNormSq_def`, `canonicalHermitianRealInner_def`, `canonicalHermitianNorm_def`, `canonicalHermitianNormSq_zero`, `canonicalHermitianNorm_zero`, `canonicalHermitianRealInner_self`, `canonicalHermitianNormSq_nonneg`, `canonicalHermitianNorm_nonneg`, `sq_canonicalHermitianNorm`, `canonicalHermitianRealInner_comm`, `canonicalHermitianRealInner_add_left`, `canonicalHermitianRealInner_add_right`, `canonicalHermitianRealInner_neg_right`, `canonicalHermitianNormSq_neg`, `canonicalHermitianRealInner_rat_smul_left`, `canonicalHermitianRealInner_rat_smul_right`, `canonicalHermitianRealInner_zsmul_left`, `canonicalHermitianNormSq_rat_smul`, `canonicalHermitianNorm_rat_smul`, `canonicalHermitianNormSq_add`, `canonicalHermitianNormSq_sub`, `canonicalHermitianNormSq_parallelogram`, `sq_canonicalHermitianRealInner_le`, `abs_canonicalHermitianRealInner_le`, `canonicalHermitianNorm_add_le`, `canonicalHermitianNormSq_eq_zero_iff`, `canonicalHermitianNormSq_pos_iff`, `canonicalHermitianNorm_eq_zero_iff`, `prod_normSq_complexEmbeddings_eq_sq_norm`, `one_le_prod_normSq_of_ringOfIntegers_ne_zero`, `finrank_le_sum_normSq_of_ringOfIntegers_ne_zero`, `finrank_le_canonicalHermitianNormSq_of_ne_zero`, `one_le_canonicalHermitianNormSq_of_ne_zero`, `one_le_canonicalHermitianNorm_of_ne_zero`, `canonicalHermitianNormSq_single_one`, `glRingOfIntegersMulVec`, `glRingOfIntegersMulVec_one` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*


### Quillen's Finite-Generation Architecture for Algebraic `K`-Theory of Number Rings

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.QuillenFinitenessSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/QuillenFinitenessSynthesis.lean) · 31 public theorems · 6 definitions · 712 lines

Developed under standard Lean axioms following D. Quillen (1973, §3–5), A. Borel and J.-P. Serre (1973, §9–11), and C. A. Weibel (*The K-Book*, Ch. IV.9 & V.8), this headline synthesis module unites all six `QuillenFiniteGeneration.*` submodules with `SolomonTitsBuilding.OppositeBruhat`:

1. **Unitriangular Bruhat Direct-Summand Chains (`§1`)**:
- `unitriangularSummandChain`, `finFunSummandOrderIsoPoset_unitriangularSummandChain`, `strictMono_unitriangularSummandChain`, `summandRank_unitriangularSummandChain`, and `unitriangularSummandChain_injective`: injective pullback of opposite Bruhat chambers in `T_n(F)` to strictly increasing chains of proper `R`-module direct summands of `Fin n → R`.
2. **Number-Field `GL_n(𝓞 F)` Summand-Orbit Finiteness & Transitivity Criterion (`§2`)**:
- `finite_fixedRankSummand_orbit_ringOfIntegers`, `natCard_fixedRankSummand_orbit_ringOfIntegers`, `finite_properDirectSummand_orbit_ringOfIntegers`, `natCard_properDirectSummand_orbit_ringOfIntegers`, `finite_rankBoundedSummand_orbit_ringOfIntegers`, `natCard_rankBoundedSummand_orbit_ringOfIntegers`, `isPretransitive_gl_ringOfIntegers_fixedRankSummand_iff`, and `quillen_steinitz_summand_orbit_finiteness`: finiteness, exact `NumberField.classNumber F` formulas, and the exact criterion `classNumber F = 1` for transitivity (`1 ≤ k < n`).
3. **Hermitian Cell Stabilizer Homology, Virtual Torsion-Freeness, & Spectral Synthesis (`§3`)**:
- `finite_groupHomology_hermitianStabilizer_of_finite`, `finite_groupHomology_hermitianStabilizerSubgroup`, `addGroupFG_groupHomology_hermitianStabilizerSubgroup`, `finite_groupHomology_and_card_dvd_of_finite_subgroup`, and `exists_finiteIndex_normal_torsionFree_gl_ringOfIntegers`.
- `finite_directSum_groupHomology_of_finiteGroup`, `finite_homology_of_stabilizer_indexed_bounded_filtration`, `addGroupFG_homology_of_stabilizer_indexed_bounded_filtration`, `addGroupFG_homology_of_hermitianStabilizer_spectralPageOne`, and `addGroupFG_homology_of_stabilizer_indexed_firstQuadrant`.
4. **Master Quillen Finite-Generation Synthesis & Sharpness Suite (`§4–§5`)**:
- `quillen_k0_finite_generation`, `quillen_low_rank_gl_homology_finite_generation`, and `quillen_euclidean_k1_finite_generation`.
- `intCoordBruhatSummandChain`, `intSubdiagBruhatSummandChain`, `isPretransitive_gl2_int_fixedRankOne`, `orbit_dichotomy_gl2_sqrtNegFive_fixedRankOne`, `hermitianStabilizer_spectral_zeroDiff_fg`, and `quillen_sharpness_suite`.

**Public declarations** (extracted from source; the module docstring lists none)

`unitriangularSummandChain`, `finFunSummandOrderIsoPoset_unitriangularSummandChain`, `strictMono_unitriangularSummandChain`, `summandRank_unitriangularSummandChain`, `unitriangularSummandChain_injective`, `finite_fixedRankSummand_orbit_ringOfIntegers`, `natCard_fixedRankSummand_orbit_ringOfIntegers`, `finite_properDirectSummand_orbit_ringOfIntegers`, `natCard_properDirectSummand_orbit_ringOfIntegers`, `finite_rankBoundedSummand_orbit_ringOfIntegers`, `natCard_rankBoundedSummand_orbit_ringOfIntegers`, `isPretransitive_gl_ringOfIntegers_fixedRankSummand_iff`, `quillen_steinitz_summand_orbit_finiteness`, `finite_groupHomology_hermitianStabilizer_of_finite`, `finite_groupHomology_hermitianStabilizerSubgroup`, `addGroupFG_groupHomology_hermitianStabilizerSubgroup`, `finite_groupHomology_and_card_dvd_of_finite_subgroup`, `exists_finiteIndex_normal_torsionFree_gl_ringOfIntegers`, `finite_directSum_groupHomology_of_finiteGroup`, `finite_homology_of_stabilizer_indexed_bounded_filtration`, `addGroupFG_homology_of_stabilizer_indexed_bounded_filtration`, `addGroupFG_homology_of_hermitianStabilizer_spectralPageOne`, `addGroupFG_homology_of_stabilizer_indexed_firstQuadrant`, `quillen_k0_finite_generation`, `quillen_low_rank_gl_homology_finite_generation`, `quillen_euclidean_k1_finite_generation`, `intCoordBruhatSummandChain`, `intSubdiagBruhatSummandChain`, `intSubdiagBruhatSummandChain_ne_coord`, `strictMono_and_ranks_intSubdiagBruhatSummandChain`, `isPretransitive_gl2_int_fixedRankOne`, `orbit_dichotomy_gl2_sqrtNegFive_fixedRankOne`, `hermitianStabilizer_spectral_zeroDiff_fg`, `quillen_sharpness_suite`

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Spectral Sequence Finiteness for Bounded and First-Quadrant Filtered Chain Complexes

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.SpectralFiniteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/SpectralFiniteness.lean) · 24 public theorems · 5 definitions · 869 lines

Developed under standard Lean axioms following D. Quillen (1973, §4–5), A. Borel and J.-P. Serre (1973, §11), and C. A. Weibel (*The K-Book*, Ch. IV.9 & V.8), this module formalizes Quillen's Noetherian spectral-sequence finiteness engine for increasingly filtered chain complexes of modules:

1. **Noetherian subquotients, complex homology, and bounded submodule filtrations**:
- Subquotient, injective-embedding, and homological-complex finite generation over Noetherian commutative rings (`finite_subquotient_of_isNoetherianRing`, `finite_of_injective_of_isNoetherianRing`, `finite_homology_of_finite_X`).
- Ring-general submodule extension and bounded ascending filtration finiteness (`finite_of_submodule_extension`, `finite_of_bounded_submodule_filtration`), plus instance-free `ℤ`-module ↔ `AddGroup.FG` equivalence (`finite_int_iff_addGroupFG`).
2. **Quillen's spectral sequence finite-generation convergence theorems**:
- Page-to-page propagation `Module.Finite R E^r_{p,q} → Module.Finite R E^s_{p,q}` (`r ≤ s`) and subsingleton propagation (`subsingleton_spectralPage_succ`, `subsingleton_spectralPage_of_le`, `finite_spectralPage_succ`, `finite_spectralPage_of_le`, `finite_spectralPage_one_of_finite_gradedHomology`, `finite_spectralPage_one_of_finite_graded`).
- First-quadrant convergence finiteness (`finite_homology_of_finite_spectralPageOne`, `addGroupFG_homology_of_finite_spectralPageOne`, `finite_homology_of_canonical_firstQuadrant`).
- Two-sided bounded-filtration abutment isomorphism and finiteness (`boundedSpectralPageEquivHomologyGraded`, `finite_homology_of_bounded_filtration`, `addGroupFG_homology_of_bounded_filtration`).
3. **Concrete filtered-complex witnesses over `ℤ`**:
- Explicit witnesses on `(unitStepChainComplex ℤ, unitStepChainFiltration ℤ)` and `(zeroDiffIntComplex, zeroDiffIntFiltration)` (`witness_spectral_finiteness_int`).

**Public declarations** (extracted from source; the module docstring lists none)

`finite_subquotient_of_isNoetherianRing`, `finite_of_injective_of_isNoetherianRing`, `finite_homology_of_finite_X`, `finite_of_submodule_extension`, `finite_of_bounded_submodule_filtration`, `finite_int_iff_addGroupFG`, `subsingleton_spectralPage_succ`, `subsingleton_spectralPage_of_le`, `finite_spectralPage_succ`, `finite_spectralPage_of_le`, `finite_spectralPage_one_of_finite_gradedHomology`, `finite_spectralPage_one_of_finite_graded`, `finite_homology_of_finite_spectralPageOne`, `addGroupFG_homology_of_finite_spectralPageOne`, `finite_homology_of_canonical_firstQuadrant`, `d_eq_zero_of_mem_bounded_approxCycle`, `boundedApproxCycleToHomologyGraded`, `boundedApproxCycleToHomologyGraded_surjective`, `ker_boundedApproxCycleToHomologyGraded`, `boundedSpectralPageEquivHomologyGraded`, `boundedSpectralPageEquivHomologyGraded_mk`, `finite_homology_of_bounded_filtration`, `addGroupFG_homology_of_bounded_filtration`, `zeroDiffIntComplex`, `zeroDiffIntFiltration`, `zeroDiffIntFiltration_neg_one`, `zeroDiffIntFiltration_zero`, `witness_spectral_finiteness_int`

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Grayson 1976](https://doi.org/10.1007/bfb0080003), *Higher algebraic K-theory: II*


### Steinitz Classification of Projective Modules and Finite Generation of `K_0(𝓞 F)`

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.SteinitzProjectiveClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/SteinitzProjectiveClass.lean) · 43 public theorems · 21 definitions · 1,101 lines

Flags: 1 formalization caveat

Following Quillen (1973, §3–4), Borel–Serre (1973, §9), and Weibel (*The K-Book*, Ch. II.2), this module establishes Steinitz's classification of finitely generated projective modules over any Dedekind domain, the canonical split exact structure of `K_0(R)` and `ReducedProjectiveK0 R`, and the unconditional `i = 0` case of Quillen's Finite Generation Theorem for every algebraic number field `F`:

1. **Steinitz classification of projective modules and split structure of `K_0(R)`**:
- `projectiveRank`, `moduleSteinitzClass`, `steinitzModelObj`, `nonempty_linearEquiv_iff_rank_and_steinitzClass`, and `exists_projective_of_rank_and_steinitzClass`.
- `dedekindRankHom`, `steinitzK0Hom`, `reducedProjectiveK0DedekindEquiv`, `dedekindK0RankSplittingEquiv`, and `exactK0DedekindEquiv`: `ReducedProjectiveK0 R ≃+ Additive (ClassGroup R)` and `K_0(R) ≃+ ℤ × Additive (ClassGroup R)`, together with the split short exact sequence `0 → ℤ →[freeClassHom] K_0(R) →[steinitzK0Hom] Additive (ClassGroup R) → 0`.
2. **Unconditional finite generation of `K_0(𝓞 F)` for every number field `F`**:
- `RankProjectiveIsoClass`, `rankZeroProjectiveIsoClassEquivUnit`, `rankPosProjectiveIsoClassEquivClassGroup`, `finite_rankProjectiveIsoClass_ringOfIntegers`, and `natCard_rankPosProjectiveIsoClass_ringOfIntegers`.
- `finite_reducedProjectiveK0_ringOfIntegers`, `natCard_reducedProjectiveK0_ringOfIntegers`, and `fg_exactK0_ringOfIntegers`: for every `[Field F] [NumberField F]`, `AddGroup.FG (TauCeti.ExactK0 (TauCeti.finiteProjectiveModulesExactStructure (𝓞 F)))`.
3. **Concrete class-group witnesses and sharpness of the Steinitz invariant**:
- `natCard_reducedProjectiveK0_rat` (`= 1`) vs `natCard_reducedProjectiveK0_sqrtNegFive` (`= 2`).
- `sqrtNegFiveTrivialRankOneClass`, `sqrtNegFiveRamifiedRankOneClass`, and `sqrtNegFiveRamifiedRankOneClass_ne_trivial`: two explicit rank-`1` finitely generated projective `𝓞(ℚ(√-5))`-modules that are NOT `𝓞(ℚ(√-5))`-linearly isomorphic, demonstrating that projective rank alone fails to classify projective `𝓞 F`-modules when `h_F > 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`projectiveRank`, `projectiveRank_def`, `projectiveRank_congr`, `projectiveRank_self`, `projectiveRank_prod`, `projectiveRank_fin_fun`, `moduleSteinitzClass`, `moduleSteinitzClass_of_finite`, `moduleSteinitzClass_congr`, `moduleSteinitzClass_of_free`, `moduleSteinitzClass_self`, `moduleSteinitzClass_fin_fun`, `projectiveRank_ideal`, `moduleSteinitzClass_ideal`, `moduleSteinitzClass_prod`, `nonempty_linearEquiv_iff_rank_and_steinitzClass`, `steinitzModelObj`, `projectiveRank_steinitzModelObj`, `moduleSteinitzClass_steinitzModelObj`, `exists_projective_of_rank_and_steinitzClass`, `dedekindRankSplitInvariant`, `dedekindRankHom`, `dedekindRankHom_of`, `dedekindRankHom_freeUnitObj`, `dedekindRankHom_comp_freeClassHom`, `dedekindRankHom_freeClassHom`, `steinitzSplitInvariant`, `steinitzK0Hom`, `steinitzK0Hom_of`, `steinitzK0Hom_freeUnitObj`, `reducedK0ToClassGroupHom`, `reducedK0ToClassGroupHom_mk`, `reducedClass_steinitzModelObj_zero_congr`, `exactK0_steinitzModelObj_eq`, `classGroupToReducedK0Hom`, `reducedProjectiveK0DedekindEquiv`, `reducedProjectiveK0DedekindEquiv_mk`, `dedekindK0RankSplittingEquiv`, `exactK0DedekindEquiv`, `exactK0DedekindEquiv_of` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Milnor 1972](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory*; [Steinitz 1911](https://doi.org/10.1007/bf01456849), *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. I*; [Steinitz 1912](https://doi.org/10.1007/bf01456721), *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. II*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*


### Arithmetic `GL_n(R)` Action on Summand Filtrations and Steinitz Orbit Classification

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.SteinitzSummandOrbits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/SteinitzSummandOrbits.lean) · 41 public theorems · 24 definitions · 1,116 lines

Developed under standard Lean axioms following D. Quillen (1973, §3–4), A. Borel and J.-P. Serre (1973, §9), and C. A. Weibel (*The K-Book*, Ch. IV.9 & V.8), this module establishes the equivariant `GL_n(R)` action on rank-filtered projective direct summands of `Fin n → R` and proves the exact Steinitz–Quillen classification of `GL_n(R)`-orbits via `ClassGroup R`:

1. **Fixed-Rank Direct Summands, `GL_n(R)` Action, and Building Equivariance**:
- `FixedRankSummand`, `glModuleLinearEquiv`, `glSummandOrderIso`, and left `MulAction` instances of `Matrix.GeneralLinearGroup (Fin n) R` on `ProperDirectSummand`, `RankBoundedSummand`, and `FixedRankSummand`.
- `stdScalarLinearMap`, `stdCoordinateLattice`, `tensorFinFunLinearEquiv`, `finFunSummandOrderIsoPoset`, `finFunSummandOrderIsoPoset_smul`, and `subspaceRank_finFunSummandOrderIsoPoset`: canonical `GL_n(R) → GL_n(F)` equivariant order isomorphism `ProperDirectSummand R (Fin n → R) ≃o SolomonTitsBuilding.ProperSubspacePoset F n` via `latticeProperDirectSummandOrderIso`.
2. **Steinitz–Quillen `GL_n(R)`-Orbit Classification over Dedekind Domains**:
- `orbitRel_properDirectSummand_iff` and `orbitRel_fixedRankSummand_iff`: two direct summands `M₁, M₂` of `Fin n → R` lie in the same `GL_n(R)`-orbit iff `M₁ ≃ₗ[R] M₂` and `(R^n ⧸ M₁) ≃ₗ[R] (R^n ⧸ M₂)`.
- `fixedRankOrbitToIsoPair` and `fixedRankOrbitToIsoPair_injective`: injective invariant map into `RankProjectiveIsoClass R k × RankProjectiveIsoClass R (n - k)`.
- `steinitzPairToFinFunLinearEquiv`, `realizeFixedRankSummand`, `fixedRankOrbitEquivClassGroup`, `properDirectSummandOrbitEquiv`, `rankBoundedSummandOrbitEquiv`, and `isPretransitive_gl_fixedRankSummand_of_pid`: exact bijection with `ClassGroup R` for `1 ≤ k < n`, and transitivity over principal ideal domains.
3. **Concrete Integral & Quadratic Summand-Orbit Witnesses**:
- `intPairEquivFinTwo`, `intCoordZeroFixedSummand`, `intCoordOneFixedSummand`, `intDiagFixedSummand`, `sqrtNegFiveStdFixedSummand`, `sqrtNegFiveRamifiedFixedSummand`, `not_orbitRel_sqrtNegFive_std_ramified`, and `not_isPretransitive_gl2_sqrtNegFive_fixedRankOne`.

**Public declarations** (extracted from source; the module docstring lists none)

`FixedRankSummand`, `toSummand`, `toSummand_mk`, `summandRank_eq`, `ext`, `toRankBounded`, `toSummand_toRankBounded`, `mapLinearEquiv`, `toSummand_mapLinearEquiv`, `glModuleLinearEquiv`, `glModuleLinearEquiv_apply`, `glModuleLinearEquiv_one`, `glModuleLinearEquiv_mul`, `glSummandOrderIso`, `toSubmodule_glSummandOrderIso`, `glSummandOrderIso_one`, `glSummandOrderIso_mul`, `gl_smul_properDirectSummand_def`, `summandRank_gl_smul`, `toSummand_gl_smul_rankBounded`, `toSummand_gl_smul_fixedRank`, `stdScalarLinearMap`, `stdScalarLinearMap_apply`, `injective_stdScalarLinearMap`, `stdCoordinateLattice`, `tensorFinFunLinearEquiv`, `tensorFinFunLinearEquiv_tmul`, `finFunSummandOrderIsoPoset`, `toSubmodule_finFunSummandOrderIsoPoset`, `toSubmodule_finFunSummandOrderIsoPoset_symm`, `finFunSummandOrderIsoPoset_eq_map_tensor`, `finFunSummandOrderIsoPoset_smul`, `subspaceRank_finFunSummandOrderIsoPoset`, `orbitRel_properDirectSummand_iff`, `orbitRel_fixedRankSummand_iff`, `projectiveRank_eq_summandRank`, `summandProdQuotientLinearEquiv`, `projectiveRank_quotient_fin_fun`, `moduleSteinitzClass_mul_quotient_eq_one`, `moduleSteinitzClass_quotient_eq_inv` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Steinitz 1911](https://doi.org/10.1007/bf01456849), *Rechteckige Systeme und Moduln in algebraischen Zahlkörpern. I*


### Direct-Summand Subposet, Saturation Equivalence, and Quillen's Rank Filtration

`PaperLib.NumberTheory.KTheory.QuillenFiniteGeneration.SummandFiltration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/QuillenFiniteGeneration/SummandFiltration.lean) · 63 public theorems · 27 definitions · 1,249 lines

Following Quillen (1973, §3–4), Borel–Serre (1973, §9), and Weibel (*The K-Book*, Ch. IV.9 & V.8), this module formalizes the geometric-algebraic poset heart of Quillen's finite generation theorem for projective modules over Dedekind domains:

1. **Direct-summand subposet and torsion-free quotient characterization**:
- `IsDirectSummandSubmodule`, `ProperDirectSummand`, `summandOrderComplex`, and `ProperDirectSummand.mapLinearEquiv`.
- `isDirectSummandSubmodule_iff_isTorsionFree_quotient` and `isDirectSummandSubmodule_iff_noZeroSMulDivisors_quotient`: over a Dedekind domain `R`, a submodule `M ≤ P` of a finitely generated projective `R`-module `P` is a direct summand if and only if `P ⧸ M` is torsion-free.
2. **Saturation / intersection equivalence with the spherical Tits building**:
- `latticeProperDirectSummandOrderIso`: for any full `R`-lattice `Λ ≤ V`, extension of scalars `M ↦ span_F (Λ.subtype '' M)` and contraction `W ↦ W.comap Λ.subtype` establish `ProperDirectSummand R Λ ≃o SolomonTitsBuilding.ProperSubspace F V`.
- `properDirectSummandOrderIsoProperSubspace`: canonical `LinearEquiv`-equivariant order isomorphism `ProperDirectSummand R P ≃o SolomonTitsBuilding.ProperSubspace F (F ⊗[R] P)` (`properDirectSummandOrderIsoProperSubspace_mapLinearEquiv`).
- `summandToTitsSimplicialMap`, `titsToSummandSimplicialMap`, and `summandFaceOrderIsoTits`: mutually inverse simplicial maps and `DecidableEq`-free face-poset order isomorphism with `SolomonTitsBuilding.titsBuilding F (F ⊗[R] P)`.
3. **Quillen's rank filtration, concrete integral witnesses, and sharpness counterexample**:
- `summandRank`, `RankBoundedSummand`, and `rankFiltrationComplex`, together with rank bounds, strict monotonicity, emptiness at `0`, exhaustion at `finrank - 1`, and `LinearEquiv` action.
- Concrete `0`-axiom witnesses `intFstSummand`, `intSndSummand`, `intDiagSummand`, `intFstRankOneSummand`, `intSndRankOneSummand`, and sharpness counterexample `not_isDirectSummandSubmodule_span_two_zero` (`ℤ(2, 0) ≤ ℤ × ℤ` has rank `1` and is proper yet is NOT a direct summand because `(ℤ × ℤ) ⧸ ℤ(2, 0)` has `2`-torsion `(1, 0)`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsDirectSummandSubmodule`, `isDirectSummandSubmodule_iff`, `isDirectSummandSubmodule_bot`, `isDirectSummandSubmodule_top`, `IsDirectSummandSubmodule.map_linearEquiv`, `isDirectSummandSubmodule_map_linearEquiv_iff`, `ProperDirectSummand`, `toSubmodule`, `toSubmodule_mk`, `isDirectSummand`, `ne_bot`, `ne_top`, `ext`, `le_iff`, `lt_iff`, `mapLinearEquiv`, `toSubmodule_mapLinearEquiv`, `mapLinearEquiv_refl`, `mapLinearEquiv_symm`, `mapLinearEquiv_trans`, `summandOrderComplex`, `summandOrderComplex_def`, `isTorsionFree_of_projective`, `isDirectSummandSubmodule_iff_isTorsionFree_quotient_of_isTorsionFree`, `isDirectSummandSubmodule_iff_isTorsionFree_quotient`, `isDirectSummandSubmodule_iff_noZeroSMulDivisors_quotient`, `properSubspaceMapLinearEquiv`, `toSubmodule_properSubspaceMapLinearEquiv`, `isDirectSummandSubmodule_comap_subtype_of_isLattice`, `span_image_comap_subtype_eq`, `comap_subtype_span_image_eq`, `latticeDirectSummandOrderIsoSubspace`, `latticeProperDirectSummandOrderIso`, `toSubmodule_latticeProperDirectSummandOrderIso`, `toSubmodule_latticeProperDirectSummandOrderIso_symm`, `injective_tensorProduct_mk_of_isTorsionFree`, `isLattice_range_tensorProduct_mk_of_finite`, `finiteDimensional_tensorProduct_of_finite`, `toTensorLatticeLinearEquiv`, `coe_toTensorLatticeLinearEquiv_apply` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Rosenberg 1994](https://doi.org/10.1007/978-1-4612-4314-4), *Algebraic K-Theory and Its Applications*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Linear Actions, Coordinate Apartments, and Flag Transitivity

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.ApartmentChamber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/ApartmentChamber.lean) · 68 public theorems · 35 definitions · 1,307 lines

Following Quillen (1973, §2), Borel–Serre (1973, §8), and Weibel (*The K-Book*, Ch. IV.8–9 & V.8), this module develops the functorial `GL(V)` and `GL_n(F)` actions on the spherical Tits building, the coordinate apartment order embeddings `ProperFinset n ↪o ProperSubspace F V`, complete flags attached to ordered bases, and adapted-basis existence with `GL` transitivity on complete flags:

- **Linear & `GL_n(F)` Actions**:
- `ProperSubspace.mapLinearEquiv`: order isomorphism `ProperSubspace F V ≃o ProperSubspace F W` induced by `e : V ≃ₗ[F] W`, preserving `subspaceRank`, with `refl`, `trans`, and `symm` laws.
- `titsBuildingMap` and `CompleteFlag.mapLinearEquiv`: induced simplicial maps on `titsBuilding` and bijections on `CompleteFlag`.
- `glLinearEquiv`, `glPosetOrderIso`, `titsBuildingStdGLMap`, `glCompleteFlagEquiv`, and `instMulActionGLCompleteFlag`: specialization to `Matrix.GeneralLinearGroup (Fin n) F`.
- **Coordinate Apartments & Flag Transitivity**:
- `apartmentEmbedding`: strict order embedding `ProperFinset n ↪o ProperSubspace F V` sending `I ↦ basisSpanSubspace b I.1` of `finrank = I.1.card`, and `apartmentSimplicialMap`.
- `prefixProperFinset`, `basisCompleteFlag`, `finrank_standardSubspace`, and `standardCompleteFlag`: complete flags attached to ordered bases and permutations.
- `restrictCompleteFlagToLast`, `exists_adapted_basis_of_completeFlag`, `exists_linearEquiv_map_completeFlag`, and `exists_gl_smul_completeFlag`: every complete flag admits an adapted basis, so `V ≃ₗ[F] V` and `GL_n(F)` act transitively on complete flags.
- **Concrete Witnesses & Rank-Two Non-Adjacency**:
- Unconditional witnesses over `ℚ` and `ZMod 2` for every definition, plus the non-adjacency counterexample `pair_ratStd_ratOpp_not_mem_titsBuildingStd2`.

**Public declarations** (extracted from source; the module docstring lists none)

`toSubmodule_eq`, `basisSpanSubspace_eq`, `standardSubspace_eq`, `map_ne_bot_and_ne_top`, `mapLinearEquiv`, `toSubmodule_mapLinearEquiv`, `mem_mapLinearEquiv_iff`, `subspaceRank_mapLinearEquiv`, `mapLinearEquiv_refl`, `mapLinearEquiv_trans`, `mapLinearEquiv_symm`, `titsBuildingMap`, `titsBuildingMap_apply`, `titsBuildingMap_refl`, `titsBuildingMap_trans`, `mapLinearEquiv`, `mapLinearEquiv_flag`, `mapLinearEquiv_refl`, `mapLinearEquiv_trans`, `mapLinearEquiv_symm`, `glLinearEquiv`, `glLinearEquiv_apply`, `glLinearEquiv_one`, `glLinearEquiv_mul`, `glLinearEquiv_inv`, `glPosetOrderIso`, `toSubmodule_glPosetOrderIso`, `subspaceRank_glPosetOrderIso`, `glPosetOrderIso_one`, `glPosetOrderIso_mul`, `glPosetOrderIso_inv`, `titsBuildingStdGLMap`, `titsBuildingStdGLMap_apply`, `titsBuildingStdGLMap_one`, `titsBuildingStdGLMap_mul`, `glCompleteFlagEquiv`, `glCompleteFlagEquiv_flag`, `gl_smul_completeFlag_flag`, `mem_basisSpanSubspace_iff`, `self_mem_basisSpanSubspace_iff` …

**Sources**: [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Curtis, Lehrer & Tits 1980](https://doi.org/10.1007/bf01390251), *Spherical buildings and the character of the Steinberg representation*


### Conical Posets, Order-Complex Homotopies, and Poset Cone Subpolyhedra

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.ConicalPoset` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/ConicalPoset.lean) · 35 public theorems · 27 definitions · 1,131 lines

Following D. Quillen (1973), *Finite generation of the groups K_i of rings of algebraic integers*, LNM 341, §1 (1.3 and Proposition 1.5), and C. A. Weibel (2013), *The K-Book*, GSM 145, Ch. IV.3, this module formalizes under standard Lean axioms the general poset-topological contractibility and subpolyhedron-cone machinery underlying Quillen's study of spherical Tits buildings:

- `ConicalContraction` and `IsConicalPoset`: upper and lower monotone fence contractions on arbitrary preordered types, canonical constructors for `OrderTop` and `OrderBot`, duality on `Qᵒᵈ`, and transport across `OrderIso`.
- `orderComplexHomeomorphOfOrderIso`, `orderComplexHomotopyOfLe`, and `orderComplexHomotopyOfGe`: homeomorphism invariance under order isomorphisms and Quillen's explicit piecewise-linear prism homotopy between the weak-topology geometric realizations of comparable monotone maps `f ≤ g`.
- `ConicalContraction.nullhomotopy`, `ConicalContraction.contractibleSpace`, and `IsConicalPoset.contractibleSpace`: Quillen's conical contractibility criterion (Proposition 1.5) establishing `ContractibleSpace (TauCeti.AbstractSimplicialComplex.orderComplex Q).Realization`.
- `orderSubposetRealizationSet`, `orderSubposetRealizationHomeomorph`, `hasHomotopyExtensionProperty_orderSubposetRealizationSet`, `posetConeMap`, and `exists_posetConeMap_of_max_support`: cofibrant full-subposet realizations and continuous affine cone joins over lower subposets in weak-topology order complexes.
- Discrete antichain order complexes (`orderComplex_eq_bot_of_discrete`, `discreteTopology_realization_orderComplex_of_discrete`, `orderComplexHomeomorphSphereZeroWedge`, `not_nonempty_conicalContraction_of_discrete`), concrete witnesses on `Bool` and `Fin 2`, and the two-point antichain sharpness counterexample `not_nonempty_conicalContraction_discretePair`.

**Public declarations** (extracted from source; the module docstring lists none)

`ConicalContraction`, `IsConicalPoset`, `isConicalPoset_iff`, `ofUpper`, `ofUpper_apex`, `ofUpper_hom`, `ofLower`, `ofLower_apex`, `ofLower_hom`, `ofOrderTop`, `ofOrderTop_apex`, `ofOrderBot`, `ofOrderBot_apex`, `dual`, `ofOrderIso`, `isConicalPoset_of_orderTop`, `isConicalPoset_of_orderBot`, `isConicalPoset_of_orderIso`, `orderComplexHomeomorphOfOrderIso`, `chainStrictLt`, `prismLowerMass`, `prismAlpha`, `prismBeta`, `prismCoord`, `prismCoord_support_subset`, `prismCoord_mem_realization`, `orderComplexHomotopyOfLe`, `orderComplexHomotopyOfGe`, `realizationMap_orderComplex_const`, `ConicalContraction.nullhomotopy`, `ConicalContraction.contractibleSpace`, `IsConicalPoset.contractibleSpace`, `contractibleSpace_orderComplex_of_orderTop`, `contractibleSpace_orderComplex_of_orderBot`, `orderSubposetRealizationSet`, `restrict_orderComplex_eq`, `orderSubposetRealizationHomeomorph`, `hasHomotopyExtensionProperty_orderSubposetRealizationSet`, `posetConeMap`, `posetConeMap_val` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Quillen 1978](https://doi.org/10.1016/0001-8708(78)90058-0), *Homotopy properties of the poset of nontrivial p-subgroups of a group*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Quillen 1973](https://doi.org/10.1007/bfb0067053), *Higher algebraic K-theory: I*


### Foundational Poset, Apartment, and Opposition Carriers of the Spherical Tits Building

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/Defs.lean) · 29 public theorems · 25 definitions · 455 lines

Given a division ring `F` and a left `F`-module `V`, this module defines the canonical shared carriers for the spherical Tits building `T(V)` and `T_n(F)` following Quillen (1973, §2), Borel–Serre (1973, §8), and Weibel (*The K-Book*, Ch. IV.8–9 & V.8):

- `ProperSubspace F V` and `ProperSubspacePoset F n`: the poset of proper nonzero `F`-subspaces.
- `titsBuilding F V` and `titsBuildingStd F n`: the spherical Tits building realized as the order complex `TauCeti.AbstractSimplicialComplex.orderComplex (ProperSubspace F V)`.
- `ProperFinset n` and `basisSpanSubspace b I`: the proper nonempty subset poset of `Fin n` and its coordinate subspace realization for any `F`-basis `b`.
- `standardSubspace F n k`, `CompleteFlag F V n`, `IsOppositeToStandard F n`, and `OppositeChamber F n`: complete flags and chambers opposite to the standard coordinate flag.

**Public declarations** (extracted from source; the module docstring lists none)

`ProperSubspace`, `toSubmodule`, `toSubmodule_mk`, `ne_bot`, `ne_top`, `ext`, `mk_le_mk`, `le_iff`, `lt_iff`, `subspaceRank`, `subspaceRank_def`, `one_le_subspaceRank`, `subspaceRank_lt_finrank`, `subspaceRank_le_finrank_sub_one`, `subspaceRank_strictMono`, `isEmpty_properSubspace_of_finrank_le_one`, `ProperSubspacePoset`, `titsBuilding`, `titsBuilding_def`, `titsBuildingStd`, `ProperFinset`, `ext`, `le_iff`, `lt_iff`, `basisSpanSubspace`, `basisSpanSubspace_empty`, `basisSpanSubspace_mono`, `standardSubspace`, `standardSubspace_zero`, `standardSubspace_mono`, `CompleteFlag`, `IsOppositeToStandard`, `isOppositeToStandard_iff`, `OppositeChamber`, `properFinsetTwoZero`, `properFinsetTwoOne`, `properFinsetTwoZero_ne_one`, `ratVecE0`, `ratVecE1`, `ratVecDiag` …

**Sources**: [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Curtis, Lehrer & Tits 1980](https://doi.org/10.1007/bf01390251), *Spherical buildings and the character of the Steinberg representation*


### Opposite Chambers and Unitriangular Bruhat Parametrization

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.OppositeBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/OppositeBruhat.lean) · 35 public theorems · 32 definitions · 742 lines

Following Quillen (1973, §2), Borel–Serre (1973, §8), and Weibel (*The K-Book*, Ch. IV.8–9 & V.8), this module establishes the canonical unitriangular Bruhat parametrization of `OppositeChamber F n` over any division ring `F` and computes its exact finite-field cardinality:

- `StrictlyLowerTriangularMatrix`, `unitriangularVec`, and `unitriangularBasis`: strictly lower-triangular `n × n` matrices `{M // ∀ i j, i ≤ j → M i j = 0}` and their associated lower-unitriangular `F`-bases of `Fin n → F`.
- `strictlyLowerToOppositeChamber`, `oppositeChamberToStrictlyLower`, and `oppositeChamberEquivStrictlyLower`: mutually inverse bijections establishing `OppositeChamber F n ≃ {M : Matrix (Fin n) (Fin n) F // ∀ i j, i ≤ j → M i j = 0}`.
- `card_strictlyLowerTriangularMatrix` and `card_oppositeChamber`: exact cardinality formula `Fintype.card (OppositeChamber F n) = (Fintype.card F) ^ (n * (n - 1) / 2)`.
- `card_oppositeChamber_zmod2_two` (`= 2`), `card_oppositeChamber_zmod2_three` (`= 8`), concrete witnesses over `ℚ` and `ZMod 2`, and the parabolic sharpness counterexample `not_isOppositeToStandard_ratParabolicFlag3` in `ℚ^3`.

**Public declarations** (extracted from source; the module docstring lists none)

`StrictlyLowerTriangularMatrix`, `ext`, `zero`, `zero_apply`, `unitriangularVec`, `unitriangularVec_self`, `unitriangularVec_of_lt`, `unitriangularVec_of_gt`, `coeff_eq_zero_of_sum_unitriangularVec_eq_zero`, `linearIndependent_unitriangularVec`, `unitriangularBasis`, `unitriangularBasis_apply`, `mem_prefixProperFinset_revPerm_iff`, `isOppositeToStandard_unitriangular`, `strictlyLowerToOppositeChamber`, `strictlyLowerToOppositeChamber_flag_toSubmodule`, `tailCoordProj`, `tailCoordProj_apply`, `tailIndicator`, `tailIndicator_apply`, `tailSubtypeEquivFin`, `card_tailSubtype`, `oppositeTailLinearEquiv`, `oppositeTailLinearEquiv_apply`, `oppositePivotVec`, `oppositePivotVec_mem`, `oppositePivotVec_apply_of_le`, `oppositePivotVec_self`, `oppositePivotVec_of_gt`, `eq_oppositePivotVec_of_mem`, `oppositeChamberToStrictlyLower`, `unitriangularVec_oppositeChamberToStrictlyLower`, `oppositeChamberToStrictlyLower_strictlyLowerToOppositeChamber`, `strictlyLowerToOppositeChamber_oppositeChamberToStrictlyLower`, `oppositeChamberEquivStrictlyLower`, `oppositeChamberEquivStrictlyLower_apply`, `oppositeChamberEquivStrictlyLower_symm_apply`, `StrictlyLowerIndex`, `card_strictlyLowerIndex`, `strictlyLowerEquivFun` …

**Sources**: [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Curtis 1966](https://doi.org/10.1016/0021-8693(66)90033-0), *The steinberg character of a finite group with a (B, N)-pair*


### Ordered Poset Homology, Conical Contraction, and Apartment Cycles

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.PosetHomology` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/PosetHomology.lean) · 54 public theorems · 37 definitions · 1,280 lines

Following Quillen (1973, §2, Theorem 2), Borel–Serre (1973, §8), and Weibel (*The K-Book*, Ch. IV.8–9 & V.8), this module constructs the canonical ordered poset chain complex, its bijection with cells of the order complex and Tits building, the Steinberg module `St_n(F)` with its functorial `GL`-representations, the prism contracting chain homotopy for conical posets, and signed apartment fundamental cycles and classes with their `GL`-, Weyl-, and unit-scaling symmetries under standard Lean axioms (`\label{def:stb-poset-chain-complex}` through `\label{thm:stb-apartment-symmetries}`).

**Public declarations** (extracted from source; the module docstring lists none)

`ChainSimplex`, `face`, `face_apply`, `face_face`, `mapStrictMono`, `mapStrictMono_apply`, `face_mapStrictMono`, `face_injective`, `chainSimplexRealizationCellEquiv`, `titsBuildingCellEquiv`, `PosetChain`, `posetBoundary`, `posetBoundary_single`, `posetAugmentation`, `posetAugmentation_single`, `posetBoundary_comp_posetBoundary`, `posetBoundary_posetBoundary`, `posetAugmentation_comp_posetBoundary`, `posetAugmentation_posetBoundary`, `posetCycles`, `mem_posetCycles_zero`, `mem_posetCycles_succ`, `posetBoundaries`, `mem_posetBoundaries_iff`, `ReducedPosetHomology`, `ReducedPosetHomology.mk`, `ReducedPosetHomology.mk_eq_quotient_mk`, `ReducedPosetHomology.mk_congr`, `ReducedPosetHomology.smul_mk`, `ReducedPosetHomology.mk_eq_zero_iff`, `posetChainMapStrictMono`, `posetChainMapStrictMono_single`, `posetBoundary_comp_posetChainMapStrictMono`, `posetAugmentation_comp_posetChainMapStrictMono`, `posetChainMapStrictMono_mem_cycles`, `reducedHomologyMapStrictMono`, `reducedHomologyMapStrictMono_mk`, `reducedHomologyMapStrictMono_id`, `reducedHomologyMapStrictMono_comp`, `reducedHomologyOrderIso` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Brown 1976](https://doi.org/10.1007/978-1-4684-9327-6), *Cohomology of Groups*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Quillen 1978](https://doi.org/10.1016/0001-8708(78)90058-0), *Homotopy properties of the poset of nontrivial p-subgroups of a group*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*


### Quillen's Star Subposet, Opposite Hyperplanes, and Inductive Building Structure

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.QuillenConical` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/QuillenConical.lean) · 58 public theorems · 42 definitions · 1,373 lines

Following D. Quillen (1973), *Finite generation of the groups K_i of rings of algebraic integers*, LNM 341, §2 (Proof of Theorem 2), and C. A. Weibel (2013), *The K-Book*, GSM 145, Ch. IV.8–9, this module formalizes under standard Lean axioms Quillen's conical decomposition of the spherical Tits building `T(V)` relative to a line `L₀`:

- `NonComplementarySubposet` and `OppositeHyperplane`: the partition of `ProperSubspace F V` into subspaces failing complementarity with `L₀` (`L₀ ≤ W` or `L₀ ⊔ W ≠ ⊤`) and subspaces complementary to `L₀`.
- `sup_ne_top_of_not_isCompl`, `supLineOrderHom`, `nonComplementaryConicalContraction`, and `contractibleSpace_nonComplementarySubposet`: Quillen's one-step algebraic closure contraction `W ↦ W ⊔ L₀` making `NonComplementarySubposet F V L₀` conically contractible for all `dim V ≥ 2` (with `eq_baseLine_of_finrank_eq_two` handling the degenerate singleton case `dim V = 2`).
- `not_lt_of_oppositeHyperplane`, `not_le_of_ne_oppositeHyperplane`, `lowerLinkSubspaceEquiv`, `lowerLinkEquiv`, `face_subset_nonComplementary_or_existsUnique_oppositeHyperplane`, and `link_titsBuilding_oppositeHyperplane`: maximality and pairwise incomparability of opposite hyperplanes together with the canonical lower-link order isomorphism `{W // W < H.1} ≃o P(H)`.
- Rank-two discrete topology and explicit homeomorphism/homotopy equivalence `titsBuildingStdTwoHomeomorphSphereWedge` / `titsBuildingStdTwoHomotopyEquivSphereWedge` of `(titsBuildingStd F 2).Realization` with the `OppositeChamber F 2`-indexed `0`-sphere wedge, inductive opposite-chamber product decomposition `oppositeChamberSuccEquiv` across all `n ≥ 2`, and Quillen's cofibrant contractible star subpolyhedron and link-cone decomposition of `|T(V)|`.
- Unconditional rational witnesses on `ℚ^2` and `ℚ^3` and the rank-two sharpness counterexample `not_nonempty_conicalContraction_properSubspacePoset_rat_two`.

**Public declarations** (extracted from source; the module docstring lists none)

`NonComplementarySubposet`, `ext`, `le_iff`, `lt_iff`, `OppositeHyperplane`, `ext`, `isCompl`, `le_or_disjoint_of_subspaceRank_eq_one`, `not_isCompl_iff_le_or_sup_ne_top`, `sup_ne_top_of_not_isCompl`, `baseLineNonComplementary`, `baseLineNonComplementary_val`, `supLineOrderHom`, `supLineOrderHom_toSubmodule`, `le_supLineOrderHom`, `baseLine_le_supLineOrderHom`, `nonComplementaryConicalContraction`, `nonComplementaryConicalContraction_apex`, `isConicalPoset_nonComplementarySubposet`, `contractibleSpace_nonComplementarySubposet`, `subspaceRank_oppositeHyperplane_add_one`, `not_lt_of_oppositeHyperplane`, `not_le_of_ne_oppositeHyperplane`, `not_isCompl_of_lt_oppositeHyperplane`, `comapProperSubspace`, `mapProperSubspace`, `lowerLinkSubspaceEquiv`, `lowerLinkEquiv`, `lowerLinkEquiv_apply_toSubmodule`, `lowerLinkEquiv_symm_toSubmodule`, `face_subset_nonComplementary_or_existsUnique_oppositeHyperplane`, `link_titsBuilding_oppositeHyperplane`, `subspaceRank_eq_one_of_finrank_eq_two`, `eq_of_le_of_finrank_eq_two`, `eq_baseLine_of_finrank_eq_two`, `titsBuilding_eq_bot_of_finrank_eq_two`, `titsBuildingStd_two_eq_bot`, `discreteTopology_realization_titsBuilding_of_finrank_eq_two`, `discreteTopology_realization_titsBuildingStd_two`, `standardSubspace_one_eq_span_single` …

**Sources**: [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Quillen 1978](https://doi.org/10.1016/0001-8708(78)90058-0), *Homotopy properties of the poset of nontrivial p-subgroups of a group*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*


### Spherical Tits Buildings, Solomon–Tits Homotopy Theory, and Steinberg Modules

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.SolomonTitsSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/SolomonTitsSynthesis.lean) · 27 public theorems · 19 definitions · 596 lines

Developed under standard Lean axioms following D. Quillen (1973, §1–2, Theorem 2), A. Borel and J.-P. Serre (1973, §8), and C. A. Weibel (*The K-Book*, Ch. IV.8–9), this headline synthesis module unites all seven `SolomonTitsBuilding.*` submodules into a unified topological, combinatorial, and representation-theoretic framework:

1. **Unitriangular Bruhat Basis & Functoriality of Steinberg Modules (`§1`)**:
- `strictlyLowerSteinbergBasis`, `strictlyLowerSteinbergBasis_apply`, and `strictlyLowerSteinbergEquivFinsupp`: explicit `ℤ`-basis of `SteinbergModuleStd F n` (`n ≥ 2`) indexed by strictly lower-triangular matrices `StrictlyLowerTriangularMatrix F n`.
- `steinbergLinearEquiv`, `steinbergLinearEquiv_refl`, `steinbergLinearEquiv_trans`, and `steinbergLinearEquiv_apartmentClass`: functorial `ℤ`-linear isomorphisms `St_n(V) ≃ₗ[ℤ] St_n(W)` associated with `F`-linear equivalences `e : V ≃ₗ[F] W`.
2. **Steinberg's Prime-Power Rank Formula over Finite Division Rings (`§2`)**:
- `moduleFinite_steinbergModuleStd`, `finrank_int_steinbergModuleStd`, `finrank_int_steinbergModuleStd_one`, and `finrank_int_steinbergModuleStd_zero`: for any finite division ring `F` of cardinality `q = Fintype.card F` and `n ≥ 2`, `St_n(F)` is a finitely generated free `ℤ`-module of exact rank `q ^ (n * (n - 1) / 2)`.
- Classical evaluations `finrank_int_steinbergModuleStd_zmod2_two` (`= 2`), `finrank_int_steinbergModuleStd_zmod2_three` (`= 8`), `finrank_int_steinbergModuleStd_zmod3_two` (`= 3`), and `finrank_int_steinbergModuleStd_zmod3_three` (`= 27`).
3. **Quillen's Inductive Opposite-Hyperplane Decomposition & Coordinate-Free Freeness (`§3–§4`)**:
- `solomon_tits_topological_package`: rank-2 sphere-wedge homotopy equivalence together with contractibility and the homotopy extension property of the non-complementary subpolyhedron.
- `inductiveHyperplaneSteinbergBasis` and `inductiveHyperplaneSteinbergEquiv`: canonical direct sum decomposition `St_{m+1}(F) ≃ₗ[ℤ] (OppositeHyperplane ... →₀ St_m(F))` (`m ≥ 2`).
- `subsingleton_reducedPosetHomology_of_finrank`, `moduleFree_steinbergModule_of_finrank`, and `nontrivial_steinbergModule_of_finrank`: coordinate-free reduced homology concentration and `ℤ`-freeness on arbitrary `n`-dimensional `F`-vector spaces `V`.
4. **Master `GL_n(F)`-Equivariant Apartment Presentation & Sharpness Suite (`§5–§6`)**:
- `gl_smul_apartmentClass`, `span_range_apartmentClass_eq_top`, `span_range_apartmentClass_of_linearEquiv`, and `solomon_tits_steinberg_master_theorem`.
- Concrete unitriangular generators over `ℚ` and `ZMod 2` and `solomon_tits_sharpness_suite`.

**Public declarations** (extracted from source; the module docstring lists none)

`strictlyLowerSteinbergBasis`, `strictlyLowerSteinbergBasis_apply`, `strictlyLowerSteinbergEquivFinsupp`, `steinbergLinearEquiv`, `steinbergLinearEquiv_refl`, `steinbergLinearEquiv_trans`, `steinbergLinearEquiv_apartmentClass`, `moduleFinite_steinbergModuleStd`, `finrank_int_steinbergModuleStd`, `finrank_int_steinbergModuleStd_one`, `isEmpty_properSubspacePoset_zero`, `finrank_int_steinbergModuleStd_zero`, `finrank_int_steinbergModuleStd_zmod2_two`, `finrank_int_steinbergModuleStd_zmod2_three`, `finrank_int_steinbergModuleStd_zmod3_two`, `finrank_int_steinbergModuleStd_zmod3_three`, `solomon_tits_topological_package`, `inductiveHyperplaneSteinbergBasis`, `inductiveHyperplaneSteinbergBasis_apply`, `inductiveHyperplaneSteinbergEquiv`, `subsingleton_reducedPosetHomology_of_finrank`, `moduleFree_steinbergModule_of_finrank`, `nontrivial_steinbergModuleStd`, `nontrivial_steinbergModule_of_finrank`, `gl_smul_apartmentClass`, `span_range_apartmentClass_eq_top`, `span_range_apartmentClass_of_linearEquiv`, `solomon_tits_steinberg_master_theorem`, `ratBruhatSteinbergBasis3`, `zmod2BruhatSteinbergBasis3`, `ratBruhatSteinbergFinsuppEquiv3`, `zmod2BruhatSteinbergFinsuppEquiv3`, `ratSwapSteinbergLinearEquiv2`, `zmod2ShearSteinbergLinearEquiv2`, `ratInductiveHyperplaneBasis3`, `zmod2InductiveHyperplaneBasis3`, `ratInductiveHyperplaneEquiv3`, `zmod2InductiveHyperplaneEquiv3`, `ratCoordSteinbergGen3`, `ratSubdiagSteinbergGen3` …

**Sources**: [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Curtis, Lehrer & Tits 1980](https://doi.org/10.1007/bf01390251), *Spherical buildings and the character of the Steinberg representation*; [Curtis 1966](https://doi.org/10.1016/0021-8693(66)90033-0), *The steinberg character of a finite group with a (B, N)-pair*


### Homological Solomon–Tits Theorem and Opposite-Chamber Steinberg Basis

`PaperLib.NumberTheory.KTheory.SolomonTitsBuilding.SteinbergPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/KTheory/SolomonTitsBuilding/SteinbergPresentation.lean) · 44 public theorems · 21 definitions · 1,387 lines

Following Quillen (1973, §2, Theorem 2), Borel–Serre (1973, §8), and Weibel (*The K-Book*, Ch. IV.8–9 & V.8), this module establishes the unconditional homological Solomon–Tits vanishing theorem (`q ≠ n - 2`), the free `ℤ`-basis of `SteinbergModuleStd F n` indexed by `OppositeChamber F n`, and concrete `ℚ^2`, `ℚ^3` witnesses and single-chamber sharpness counterexamples under standard Lean axioms (`\label{thm:stb-solomon-tits-steinberg-basis}` and `\label{prop:stb-steinberg-witnesses-sharpness}`).

**Public declarations** (extracted from source; the module docstring lists none)

`finsupp_sum_apply`, `mem_standardSubspace_iff_high_zero`, `finrank_standardSubspace_eq`, `strictMono_nat_add_le`, `isEmpty_chainSimplex_properSubspacePoset`, `completeFlagEquivChainSimplex`, `completeFlagEquivChainSimplex_apply`, `completeFlagEquivChainSimplex_symm_flag`, `steinbergStdCycleEquiv`, `steinbergStdCycleEquiv_apartmentClass`, `opposite_sup_eq_top`, `opposite_single_mem_sup`, `oppositeAdaptedVec`, `oppositeAdaptedVec_diag_and_above`, `oppositeAdaptedBasis`, `oppositeAdaptedBasis_apply`, `basisFlagSimplex_oppositeAdaptedBasis_one`, `eq_one_of_isOpposite_oppositeAdaptedBasis`, `oppositeChamberChainCoord`, `oppositeChamberChainCoord_apply`, `oppositeChamberCoord`, `oppositeChamberCoord_apartmentClass`, `NonOppSubposet`, `OppHyperplane`, `tailProj`, `stdLineProper`, `stdLineProper_toSubmodule`, `eq_of_le_stdLine_of_ne_bot`, `not_isCompl_stdLine_iff`, `subsingleton_reducedPosetHomology_nonOppSubposet`, `not_lt_of_oppHyperplane`, `lowerLinkSubspaceOrderIso`, `ker_tailProj`, `hyperplaneEquiv`, `lowerLinkOrderIso`, `mem_lowerLinkOrderIso_iff`, `coneLinkSimplex`, `coneLinkSimplex_castSucc`, `coneLinkSimplex_last`, `liftLinkChain` …

**Sources**: [Brown 1989](https://doi.org/10.1007/978-1-4612-1019-1), *Buildings*; [Abramenko & Brown 2008](https://doi.org/10.1007/978-0-387-78835-7), *Buildings*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-Book*; [Quillen 1973](https://doi.org/10.1007/bfb0067056), *Finite generation of the groups Ki of rings of algebraic integers*; [Borel & Serre 1973](https://doi.org/10.1007/bf02566134), *Corners and arithmetic groups*; [Curtis, Lehrer & Tits 1980](https://doi.org/10.1007/bf01390251), *Spherical buildings and the character of the Steinberg representation*


