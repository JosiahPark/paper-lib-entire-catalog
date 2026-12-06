# Exponential Sum — TwoStepNilpotent – WeylInequality

Area `PaperLib.NumberTheory.ExponentialSum` of DeepMind's PaperLib: 98 modules, 1,696 public theorems, 258 definitions. This file is part 2 of 2 (17 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `TwoStepNilpotent/Basic` | 52 | Two-Step Nilpotent Groups and Central Commutator Calculus |
| `TwoStepNilpotent/CommutatorPairing` | 54 | Alternating Commutator Pairings and Radical Structure |
| `TwoStepNilpotent/ConjugacyClass` | 21 | Centralizer Quotients, Conjugacy Cosets, and Heisenberg Symplectic Pairing |
| `TwoStepNilpotent/ModularHeisenberg` | 46 | Arithmetic Heisenberg Quotients, Chinese Remainder Decomposition, and Nilmanifold Phases |
| `TwoStepNilpotent/WeylSum` | 33 | Central Bicharacter Sums, Discrete Stone–von Neumann Theory, and Moyal–Plancherel Formulas |
| `VanDerCorput` | 7 | Weyl--van der Corput Differencing and Bilinear Linear-Phase Exponential Sums |
| `WeightedKummerCover` | 4 | Weighted Kummer Function-Field Covers and Local Fibre Trace Decomposition |
| `WeightedLSeries` | 17 | Weighted Mixed Character $L$-Series and Lagrange-Interpolation Polynomiality |
| `WeightedOscillatory` | 14 | Monotone-Weighted Oscillatory Integrals and the Landau–Gamma Phase |
| `WeightedPerelmuterSum` | 9 | The Weighted Weil--Perelmuter Bound for Prime-Power Polynomial Products |
| `WeilCharacterSum/Basic` | 2 | Weil's Character Sum Bound for General Polynomials over `ZMod p` |
| `WeilCharacterSum/Composite` | 6 | Composite-Modulus Real Primitive Character Sums for Polynomials |
| `WeilCharacterSum/Defs` | 19 | Distinct Root Counts and Generalized Polynomial Character $L$-Series over Finite Fields |
| `WeilRationalBound` | 12 | Weil Polynomial Bound and Moreno–Moreno Rational Exponential Sum Bound |
| `WeylCorputKloosterman` | 19 | Weyl Differencing, van der Corput Processes, and Kloosterman Sum Bounds |
| `WeylDifferencing` | 41 | Weyl Differencing for Polynomial Exponential Sums |
| `WeylInequality` | 21 | Divisor Multiplicity and the Montgomery--Weyl Inequality |

### Two-Step Nilpotent Groups and Central Commutator Calculus

`PaperLib.NumberTheory.ExponentialSum.TwoStepNilpotent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/TwoStepNilpotent/Basic.lean) · 52 public theorems · 2 definitions · 684 lines

A group $G$ is **two-step nilpotent** (nilpotent of class at most two), written `PaperLib.Group.IsTwoStepNilpotent G`, if its commutator subgroup $[G, G]$ is contained in its center $Z(G)$. Equivalently, every commutator $[x, y]$ is central, every threefold commutator $[[x, y], z]$ is trivial, the second term $\gamma_2(G)$ of the lower central series vanishes, the second term $Z_2(G)$ of the upper central series equals $G$, the central quotient $G / Z(G)$ is abelian, $G$ is a central extension of an abelian group, or $G$ is nilpotent of nilpotency class at most $2$.

**Main declarations**

- `PaperLib.Group.IsTwoStepNilpotent`: typeclass asserting `commutator G ≤ Subgroup.center G`.
- `PaperLib.Group.isTwoStepNilpotent_iff_commutator_le_center`, `PaperLib.Group.isTwoStepNilpotent_iff_forall_commutatorElement_mem_center`, `PaperLib.Group.isTwoStepNilpotent_iff_forall_commutatorElement_commutatorElement_eq_one`, `PaperLib.Group.isTwoStepNilpotent_iff_lowerCentralSeries_two_eq_bot`, `PaperLib.Group.isTwoStepNilpotent_iff_upperCentralSeries_two_eq_top`, `PaperLib.Group.isTwoStepNilpotent_iff_isMulCommutative_quotient_center`, `PaperLib.Group.isTwoStepNilpotent_of_le_center_of_isMulCommutative_quotient`, `PaperLib.Group.isTwoStepNilpotent_iff_exists_normal_le_center_quotient_comm`, `PaperLib.Group.isTwoStepNilpotent_iff_isNilpotent_and_nilpotencyClass_le_two`, `PaperLib.Group.nilpotencyClass_eq_two_iff`, `PaperLib.Group.nilpotencyClass_eq_two_iff_commutator_ne_bot`: equivalent characterizations of two-step nilpotency and exact nilpotency class $2$.
- `PaperLib.Group.IsTwoStepNilpotent.of_surjective`, `PaperLib.Group.IsTwoStepNilpotent.of_injective`, `PaperLib.MulEquiv.isTwoStepNilpotent_iff`: permanence under homomorphisms, subgroups, quotients, isomorphisms, opposite groups, and binary/arbitrary direct products.
- `PaperLib.Group.IsTwoStepNilpotent.commutatorElement_mul_left`, `PaperLib.Group.IsTwoStepNilpotent.commutatorElement_mul_right`, `PaperLib.Group.IsTwoStepNilpotent.commutatorElement_zpow_left`, `PaperLib.Group.IsTwoStepNilpotent.commutatorElement_zpow_right`, `PaperLib.Group.IsTwoStepNilpotent.mul_pow`, `PaperLib.Group.IsTwoStepNilpotent.mul_zpow`, `PaperLib.Group.IsTwoStepNilpotent.oddPowEndomorphism`: central commutator bimultiplicativity, integral Gauss–Malcev power calculus, and odd-power endomorphisms.
- `PaperLib.HeisenbergGroup.center_eq_zAxis`, `PaperLib.HeisenbergGroup.commutator_eq_center`, `PaperLib.HeisenbergGroup.isMulCommutative_iff_subsingleton`, `PaperLib.HeisenbergGroup.nilpotencyClass_eq_two`, `PaperLib.Group.exists_nontrivial_isTwoStepNilpotent_not_comm`, `PaperLib.Group.not_isNilpotent_perm_fin_three`, `PaperLib.Group.not_isTwoStepNilpotent_perm_fin_three`, `PaperLib.Group.nilpotencyClass_perm_fin_three_eq_zero`: Heisenberg group structure and nontrivial positive and negative witnesses.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Warfield 1976](https://doi.org/10.1007/bfb0080152), *Nilpotent Groups*; [Hall 1934](https://doi.org/10.1112/plms/s2-36.1.29), *A Contribution to the Theory of Groups of Prime-Power Order*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501972-1), *Groups with Abelian Central Quotient Group*


### Alternating Commutator Pairings and Radical Structure

`PaperLib.NumberTheory.ExponentialSum.TwoStepNilpotent.CommutatorPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/TwoStepNilpotent/CommutatorPairing.lean) · 54 public theorems · 13 definitions · 834 lines

In a two-step nilpotent group $G$, the commutator subgroup $[G, G]$ lies inside the center $Z(G)$, making $[G, G]$, $Z(G)$, the central quotient $G / Z(G)$, and the abelianization $G^{\mathrm{ab}} = G / [G, G]$ commutative groups. Writing these commutative pieces additively turns the group commutator bracket $(x, y) \mapsto [x, y]$ into canonical alternating $\mathbb{Z}$-bilinear (bi-additive) pairings $B_{\mathrm{cent}} : (G / Z(G)) \times (G / Z(G)) \to [G, G]$ and $B_{\mathrm{ab}} : G^{\mathrm{ab}} \times G^{\mathrm{ab}} \to [G, G]$ (together with their compositions into $Z(G)$), related by the canonical surjection $G^{\mathrm{ab}} \twoheadrightarrow G / Z(G)$.

**Main declarations**

- `PaperLib.Group.IsTwoStepNilpotent.instIsMulCommutativeCommutator`, `PaperLib.Group.IsTwoStepNilpotent.instCommGroupCommutator`, `PaperLib.Group.IsTwoStepNilpotent.instCommGroupQuotientCenter`, `PaperLib.Group.IsTwoStepNilpotent.instCommGroupCenter`: commutative group structures on $[G, G]$, $G / Z(G)$, and $Z(G)$ for two-step nilpotent $G$.
- `PaperLib.Group.IsTwoStepNilpotent.commutatorSubgroupElement`, `PaperLib.Group.IsTwoStepNilpotent.commutatorToCenterHom`, `PaperLib.Group.IsTwoStepNilpotent.commutatorToCenterAddHom`, `PaperLib.Group.IsTwoStepNilpotent.abelianizationToQuotientCenter`, `PaperLib.Group.IsTwoStepNilpotent.commutatorSubgroupMap`: bundled commutator elements in $[G, G]$, canonical inclusion $[G, G] \hookrightarrow Z(G)$, canonical quotient map $G^{\mathrm{ab}} \twoheadrightarrow G / Z(G)$, and functorial map $[G, G] \to [H, H]$.
- `PaperLib.Group.IsTwoStepNilpotent.centerCommutatorPairing`, `PaperLib.Group.IsTwoStepNilpotent.centerToCenterCommutatorPairing`, `PaperLib.Group.IsTwoStepNilpotent.abelianizationCommutatorPairing`, `PaperLib.Group.IsTwoStepNilpotent.abelianizationToCenterCommutatorPairing`: alternating bi-additive commutator pairings on $G / Z(G)$ and $G^{\mathrm{ab}}$ valued in $[G, G]$ and $Z(G)$, with evaluation, alternating/skew-symmetric laws, factorization, and functoriality.
- `PaperLib.Group.IsTwoStepNilpotent.forall_centerCommutatorPairing_eq_zero_iff`, `PaperLib.Group.IsTwoStepNilpotent.forall_centerCommutatorPairing_left_eq_zero_iff`, `PaperLib.Group.IsTwoStepNilpotent.centerCommutatorPairing_injective`, `PaperLib.Group.IsTwoStepNilpotent.centerCommutatorPairing_flip_injective`, `PaperLib.Group.IsTwoStepNilpotent.forall_abelianizationCommutatorPairing_of_eq_zero_iff`, `PaperLib.Group.IsTwoStepNilpotent.ker_abelianizationCommutatorPairing`, `PaperLib.Group.IsTwoStepNilpotent.quotientKerAbelianizationCommutatorPairingAddEquiv`: non-degeneracy on $G / Z(G)$, exact radical on $G^{\mathrm{ab}}$, and induced isomorphism with $G / Z(G)$.
- `PaperLib.Group.IsTwoStepNilpotent.abelianizationCommutatorPairing_eq_zero_of_isMulCommutative`, `PaperLib.Group.IsTwoStepNilpotent.abelianizationCommutatorPairing_mul_int_eq_zero`, `PaperLib.Group.IsTwoStepNilpotent.abelianizationCommutatorPairing_heisenberg_int_ne_zero`: nontrivial vanishing and non-vanishing witnesses for the commutator pairing.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Warfield 1976](https://doi.org/10.1007/bfb0080152), *Nilpotent Groups*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501972-1), *Groups with Abelian Central Quotient Group*; [Baer 1938](https://doi.org/10.1090/s0002-9947-1938-1501973-3), *Groups with preassigned central and central quotient group*


### Centralizer Quotients, Conjugacy Cosets, and Heisenberg Symplectic Pairing

`PaperLib.NumberTheory.ExponentialSum.TwoStepNilpotent.ConjugacyClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/TwoStepNilpotent/ConjugacyClass.lean) · 21 public theorems · 4 definitions · 369 lines

In a two-step nilpotent group $G$, for each $x \in G$, the left commutator map $\gamma_x : y \mapsto [x, y]$ is a group homomorphism $G \to [G, G]$ whose kernel equals the centralizer $C_G(x) = \mathrm{centralizer}\,\{x\}$. Consequently every singleton centralizer is a normal subgroup of $G$, the quotient $G / C_G(x)$ embeds injectively into $[G, G]$, and the conjugacy class $\mathrm{Cl}_G(x) = \{y x y^{-1} \mid y \in G\}$ equals the right coset $\{c x \mid c \in \mathrm{im}(\gamma_x)\}$ of the subgroup $\mathrm{im}(\gamma_x) \le [G, G]$. Right translation gives a constructive bijection $\mathrm{Cl}_G(x) \simeq \mathrm{im}(\gamma_x)$, yielding $|\mathrm{Cl}_G(x)|_{\mathrm{card}} = [G : C_G(x)]$ and divisibility of $|\mathrm{Cl}_G(x)|_{\mathrm{card}}$ into $|[G, G]|_{\mathrm{card}}$ (with strict positivity whenever $[G, G]$ is finite).

**Main declarations**

- `PaperLib.Group.IsTwoStepNilpotent.commutatorHomLeft`, `PaperLib.Group.IsTwoStepNilpotent.ker_commutatorHomLeft`, `PaperLib.Group.IsTwoStepNilpotent.normal_centralizer_singleton`, `PaperLib.Group.IsTwoStepNilpotent.quotientCentralizerHom`, `PaperLib.Group.IsTwoStepNilpotent.quotientCentralizerHom_injective`: left commutator homomorphism $\gamma_x : G \to [G, G]$, normal singleton centralizer, and injective embedding $G / C_G(x) \hookrightarrow [G, G]$.
- `PaperLib.Group.IsTwoStepNilpotent.conjugatesOf_eq_range_commutatorHomLeft_mul`, `PaperLib.Group.IsTwoStepNilpotent.conjugatesOfEquivRange`, `PaperLib.Group.IsTwoStepNilpotent.card_conjugatesOf_eq_index_centralizer`, `PaperLib.Group.IsTwoStepNilpotent.finite_conjugatesOf_of_finite_commutator`, `PaperLib.Group.IsTwoStepNilpotent.card_conjugatesOf_dvd_card_commutator`, `PaperLib.Group.IsTwoStepNilpotent.card_conjugatesOf_pos_and_dvd_card_commutator`: affine coset characterization, constructive bijection, and cardinality/divisibility laws for conjugacy classes.
- `PaperLib.HeisenbergGroup.zAxisAddEquiv`, `PaperLib.HeisenbergGroup.zAxisAddEquiv_abelianizationCommutatorPairing`, `PaperLib.HeisenbergGroup.zAxisAddEquiv_centerCommutatorPairing`, `PaperLib.HeisenbergGroup.abelianizationCommutatorPairing_ne_zero`, `PaperLib.HeisenbergGroup.centralizer_mk_one_zero_zero_ne_top`, `PaperLib.Group.IsTwoStepNilpotent.commutatorHomLeft_mul_int_eq_one_and_centralizer_eq_top`: explicit symplectic evaluation of the commutator pairing on `TauCeti.HeisenbergGroup R` and nontrivial witnesses.

**Sources**: [Robinson 1996](https://doi.org/10.1007/978-1-4419-8594-1), *A Course in the Theory of Groups*; [Rotman 1995](https://doi.org/10.1007/978-1-4612-4176-8), *An Introduction to the Theory of Groups*; [Hall 1934](https://doi.org/10.1112/plms/s2-36.1.29), *A Contribution to the Theory of Groups of Prime-Power Order*; [Eberlein 1994](https://doi.org/10.1090/s0002-9947-1994-1250818-2), *Geometry of 2-Step Nilpotent Groups with a Left Invariant Metric. II*; [Howe 1980](https://doi.org/10.1090/s0273-0979-1980-14825-9), *On the role of the Heisenberg group in harmonic analysis*


### Arithmetic Heisenberg Quotients, Chinese Remainder Decomposition, and Nilmanifold Phases

`PaperLib.NumberTheory.ExponentialSum.TwoStepNilpotent.ModularHeisenberg` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/TwoStepNilpotent/ModularHeisenberg.lean) · 46 public theorems · 8 definitions · 646 lines

For an associative unital ring $R$, the coordinatewise map `TauCeti.HeisenbergGroup.map` makes the Heisenberg group $H(R)$ functorial in ring homomorphisms. Extending this functoriality to ring isomorphisms and direct products yields the Chinese Remainder Theorem isomorphism $ H(\mathbb{Z}/mn\mathbb{Z}) \;\simeq^*\; H(\mathbb{Z}/m\mathbb{Z}) \times H(\mathbb{Z}/n\mathbb{Z}) $ for coprime natural numbers $m, n$, together with the exact cardinality formula $|H(\mathbb{Z}/N\mathbb{Z})| = N^3$ and the odd-versus-dyadic exponent dichotomy: $H(\mathbb{Z}/n\mathbb{Z})$ satisfies $g^n = 1$ for every odd $n \in \mathbb{N}$ (hence has exponent $p$ for every odd prime $p$), whereas $H(\mathbb{Z}/2\mathbb{Z})$ has an element $(1, 1, 0)$ of order $4$ and group exponent $4$.

**Main declarations**

- `PaperLib.HeisenbergGroup.mapEquiv`, `PaperLib.HeisenbergGroup.prodMulEquiv`, `PaperLib.HeisenbergGroup.chineseRemainder`: ring-isomorphism functoriality, product decomposition, and Chinese Remainder Theorem isomorphism for modular Heisenberg groups.
- `PaperLib.HeisenbergGroup.card_zmod`, `PaperLib.HeisenbergGroup.fintypeCard_zmod`: cardinalities of $H(\mathbb{Z}/N\mathbb{Z})$.
- `PaperLib.HeisenbergGroup.pow_char_eq_one_of_odd`, `PaperLib.HeisenbergGroup.pow_eq_one_of_odd_zmod`, `PaperLib.HeisenbergGroup.exponent_zmod_of_odd_prime`, `PaperLib.HeisenbergGroup.orderOf_mk_one_one_zero_zmod_two`, `PaperLib.HeisenbergGroup.pow_four_zmod_two_eq_one`, `PaperLib.HeisenbergGroup.exponent_zmod_two`: odd-characteristic $n$-th power triviality and the odd-prime versus dyadic ($p = 2$) group exponent dichotomy.
- `PaperLib.HeisenbergGroup.congruenceSubgroup`, `PaperLib.HeisenbergGroup.mem_congruenceSubgroup_iff`, `PaperLib.HeisenbergGroup.quotientCongruenceSubgroupMulEquiv`, `PaperLib.HeisenbergGroup.index_congruenceSubgroup`: principal congruence subgroups $\Gamma(N) \trianglelefteq H(\mathbb{Z})$, divisibility characterization, modular quotient isomorphism, and index $N^3$.
- `PaperLib.HeisenbergGroup.zpow_mk`: explicit integer-power formula for $g^n$ ($n \in \mathbb{Z}$) in $H(R)$ over any ring $R$.
- `PaperLib.HeisenbergGroup.heisenbergFloor`, `PaperLib.HeisenbergGroup.heisenbergFract`, `PaperLib.HeisenbergGroup.IsInFundamentalDomain`, `PaperLib.HeisenbergGroup.existsUnique_mul_isInFundamentalDomain`, `PaperLib.HeisenbergGroup.heisenbergFract_eq_iff`, `PaperLib.HeisenbergGroup.heisenbergFract_quadraticOrbit_z`: Malcev fundamental domain factorization, left $H(\mathbb{Z})$-orbit invariance, and quadratic Weyl polynomial phase realization.

**Sources**: [Tao 2012](https://doi.org/10.1090/gsm/142), *Higher Order Fourier Analysis*; [Auslander & Tolimieri 1975](https://doi.org/10.1007/bfb0069850), *Abelian Harmonic Analysis, Theta Functions and Function Algebras on a Nilmanifold*; [Green & Tao 2012](https://doi.org/10.4007/annals.2012.175.2.2), *The quantitative behaviour of polynomial orbits on nilmanifolds*; [Howe 1980](https://doi.org/10.1090/s0273-0979-1980-14825-9), *On the role of the Heisenberg group in harmonic analysis*


### Central Bicharacter Sums, Discrete Stone–von Neumann Theory, and Moyal–Plancherel Formulas

`PaperLib.NumberTheory.ExponentialSum.TwoStepNilpotent.WeylSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/TwoStepNilpotent/WeylSum.lean) · 33 public theorems · 6 definitions · 872 lines

This module develops central character sums on two-step nilpotent groups together with discrete Weyl–Heisenberg harmonic analysis—Schrödinger representations, character trace formulas, Stone–von Neumann irreducibility, Moyal–Plancherel trace identities, and the Weyl quantization isomorphism—on the Heisenberg group $H(R)$ over associative unital rings and finite commutative rings.

**Main declarations**

- `PaperLib.Group.IsTwoStepNilpotent.IsCentralEigenfunction`, `PaperLib.Group.IsTwoStepNilpotent.IsCentralEigenfunction.apply_conj`: $\xi$-central functions on a group and their commutator conjugation-twist formula in two-step nilpotent groups.
- `PaperLib.Group.IsTwoStepNilpotent.commutatorCharHom`, `PaperLib.Group.IsTwoStepNilpotent.commutatorCharKernel`, `PaperLib.Group.IsTwoStepNilpotent.center_le_commutatorCharKernel`, `PaperLib.Group.IsTwoStepNilpotent.normal_commutatorCharKernel`: left commutator character $a \mapsto \xi([a, g])$ and normal $\xi$-radical subgroup $K_\xi \ge Z(G)$.
- `PaperLib.Group.IsTwoStepNilpotent.sum_commutatorChar_eq_card_of_mem`, `PaperLib.Group.IsTwoStepNilpotent.sum_commutatorChar_eq_zero_of_not_mem`, `PaperLib.Group.IsTwoStepNilpotent.sum_commutatorChar_ite`, `PaperLib.Group.IsTwoStepNilpotent.sum_mul_char_eq_zero_of_nontrivial_on_commutator`: commutator character sum dichotomy and linear-character orthogonality for $\xi$-central functions.
- `PaperLib.HeisenbergGroup.schrodingerRep`, `PaperLib.HeisenbergGroup.weylOperator`: discrete Schrödinger representation $\pi_\psi$ and Weyl quantization map $W_\psi$.
- `PaperLib.HeisenbergGroup.trace_schrodingerRep_of_ne_zero_x`, `PaperLib.HeisenbergGroup.trace_schrodingerRep_of_mem_center`, `PaperLib.HeisenbergGroup.trace_schrodingerRep_of_not_mem_center`, `PaperLib.HeisenbergGroup.trace_schrodingerRep_ite`, `PaperLib.HeisenbergGroup.sum_trace_schrodingerRep_mul_inv`, `PaperLib.HeisenbergGroup.card_cast_ne_zero_of_isPrimitive`: character trace formula, inner-product norm identity, and non-vanishing of $|R|$ in $k$ for primitive $\psi$.
- `PaperLib.HeisenbergGroup.eq_smul_id_of_intertwining_schrodingerRep`, `PaperLib.HeisenbergGroup.exists_smul_id_of_intertwining_schrodingerRep`, `PaperLib.HeisenbergGroup.eq_bot_or_eq_top_of_schrodingerRep_invariant`, `PaperLib.HeisenbergGroup.isSimpleModule_asModule_schrodingerRep`: Schur scalar commutant theorem and discrete Stone–von Neumann irreducibility.
- `PaperLib.HeisenbergGroup.trace_weylOperator_comp`, `PaperLib.HeisenbergGroup.weylOperator_injective`, `PaperLib.HeisenbergGroup.weylOperator_bijective`, `PaperLib.HeisenbergGroup.weylLinearEquiv`: Moyal–Plancherel trace formula and Weyl quantization linear equivalence.

**Sources**: [Folland 1989](https://doi.org/10.1515/9781400882427), *Harmonic Analysis in Phase Space*; [Terras 1999](https://doi.org/10.1017/cbo9780511626265), *Fourier Analysis on Finite Groups and Applications*; [Schwinger 1960](https://doi.org/10.1073/pnas.46.4.570), *Unitary operator bases*; [Gérardin 1977](https://doi.org/10.1016/0021-8693(77)90394-5), *Weil representations associated to finite fields*; [Gurevich & Hadani 2007](https://doi.org/10.1007/s00029-007-0047-3), *The geometric Weil representation*


### Weyl--van der Corput Differencing and Bilinear Linear-Phase Exponential Sums

`PaperLib.NumberTheory.ExponentialSum.VanDerCorput` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/VanDerCorput.lean) · 7 public theorems · 0 definitions · 713 lines

This module develops two foundational analytic-number-theoretic tools in `CircleMethod`, built on `CircleMethod.stdExp` and the rational-approximation sum bounds from `PaperLib.NumberTheory.Analytic.FareyArcs`:

- **Weyl--van der Corput inequality** (Graham--Kolesnik Lemma 2.5) in symmetric, folded real-part, and support-free $\mathbb{N}$-indexed forms (`CircleMethod.norm_sum_sq_le_weylVanDerCorput`, `CircleMethod.norm_sum_sq_le_weylVanDerCorput_re`, `CircleMethod.norm_sum_Ioc_nat_sq_le_weylVanDerCorput`).
- **Bilinear linear-phase exponential sum bounds** on dyadic hyperbolic and rectangular regions (`CircleMethod.norm_bilinear_hyp_stdExp_sq_le`, `CircleMethod.norm_bilinear_hyp_stdExp_le_half_pow`, `CircleMethod.norm_bilinear_hyp_stdExp_le_quarter_pow`, `CircleMethod.norm_bilinear_stdExp_le_quarter_pow`).

**Main declarations**

- `CircleMethod.norm_sum_sq_le_weylVanDerCorput`, `CircleMethod.norm_sum_sq_le_weylVanDerCorput_re`, `CircleMethod.norm_sum_Ioc_nat_sq_le_weylVanDerCorput`: Weyl--van der Corput inequalities.
- `CircleMethod.norm_bilinear_hyp_stdExp_sq_le`, `CircleMethod.norm_bilinear_hyp_stdExp_le_half_pow`, `CircleMethod.norm_bilinear_hyp_stdExp_le_quarter_pow`, `CircleMethod.norm_bilinear_stdExp_le_quarter_pow`: bilinear linear-phase exponential sum bounds.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.VanDerCorput (Weyl--van der Corput Differencing and Bilinear Linear-Phase Exponential Sums). (7 declarations; Bourgain 2016; Huxley 2003; Phillips 1933; Carbery, Christ & Wright 1999)

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Huxley 1996](https://doi.org/10.1093/oso/9780198534662.001.0001), *Area, Lattice Points, and Exponential Sums*; [Bourgain 2016](https://doi.org/10.1090/jams/860), *Decoupling, exponential sums and the Riemann zeta function*; [Huxley 2003](https://doi.org/10.1112/s0024611503014485), *Exponential Sums and Lattice Points III*; [Phillips 1933](https://doi.org/10.1093/qmath/os-4.1.209), *The zeta-function of Riemann; further developments of van der Corput's method*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


### Weighted Kummer Function-Field Covers and Local Fibre Trace Decomposition

`PaperLib.NumberTheory.ExponentialSum.WeightedKummerCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeightedKummerCover.lean) · 4 public theorems · 2 definitions · 1,189 lines

This module analyzes the Kummer function-field cover $y^d = \prod_{a \in A} (X - a)^{e(a)}$ over $\mathbb{F}_p(X)$ ($d = \mathrm{ord}(\chi)$), establishing the local fibre trace-sum decomposition across unramified and ramified finite places via intermediate unramified/totally-ramified tower splitting, together with exact constant-field closure when $\gcd(d, \gcd_{a \in A} e(a)) = 1$.

**Main declarations**

- `ZMod.IsWeightedKummerCover`: Kummer extension predicate over `RatFunc (ZMod p)` for $y^{\mathrm{ord}(\chi)} = \prod_{a \in A} (X - a)^{e(a)}$.
- `ZMod.weightedKummerRamRoot`, `ZMod.weightedKummerRamRoot_def`, `ZMod.norm_weightedKummerRamRoot_eq_one`: unit-circle ramification eigenvalues at $P_{a_0}$ for $a_0 \in A$.
- `ZMod.kummer_weighted_finite_place_trace_sum`: finite-place trace-sum identity decomposing the additive trace sum on $K$ into `trivWeight`, `weightedMixedWeight` over nontrivial powers of $\chi$, and the unit-circle ramification powers.
- `ZMod.isIntegrallyClosedIn_of_weighted_kummer`: exact constant-field closure `IsIntegrallyClosedIn (ZMod p) K` under $\gcd(d, \gcd_{a \in A} e(a)) = 1$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeightedKummerCover (Weighted Kummer Function-Field Covers and Local Fibre Trace Decomposition). (4 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Bombieri 1966](https://doi.org/10.2307/2373048), *On Exponential Sums in Finite Fields*; [Moreno & Moreno 1991](https://doi.org/10.1090/s0002-9939-1991-1028291-1), *Exponential sums and Goppa codes. I*; [Carlitz & Uchiyama 1957](https://doi.org/10.1215/s0012-7094-57-02406-7), *Bounds for exponential sums*


### Weighted Mixed Character $L$-Series and Lagrange-Interpolation Polynomiality

`PaperLib.NumberTheory.ExponentialSum.WeightedLSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeightedLSeries.lean) · 17 public theorems · 5 definitions · 356 lines

This module defines the completely multiplicative polynomial weight attached to a multiplicative character $\chi$, a finite root locus $A \subseteq \mathbb{Z}/p\mathbb{Z}$ with prime-power exponents $e : \mathbb{Z}/p\mathbb{Z} \to \mathbb{N}$, and an additive frequency $b \in \mathbb{Z}/p\mathbb{Z}$, and establishes Lagrange-interpolation vanishing of its formal $L$-series coefficients above degree $|A|$ (and at degree $|A|$ when $b = 0$).

**Main declarations**

- `ZMod.weightedMixedWeight`, `ZMod.weightedMixedWeight_def`, `ZMod.weightedMixedWeight_one`, `ZMod.weightedMixedWeight_mul`: completely multiplicative weight on monic polynomials over $\mathbb{Z}/p\mathbb{Z}$ attached to $(\chi, A, e, b)$.
- `ZMod.weightedMixedLSeries`, `ZMod.weightedMixedLSeries_def`, `ZMod.coeff_zero_weightedMixedLSeries`, `ZMod.coeff_one_weightedMixedLSeries`, `ZMod.weightedMixedLSeries_eq_seqZeta`, `ZMod.coeff_weightedMixedLSeries_eq_zero_of_exists_not_dvd`, `ZMod.coeff_weightedMixedLSeries_eq_zero`: formal generating $L$-series, Euler-product (`PowerSeries.seqZeta`) representation, and Lagrange-interpolation vanishing.
- `ZMod.weightedMixedLPoly`, `ZMod.weightedMixedLPoly_def`, `ZMod.coeff_weightedMixedLPoly`, `ZMod.natDegree_weightedMixedLPoly_le`, `ZMod.coe_weightedMixedLPoly_eq_of_exists_not_dvd`, `ZMod.coe_weightedMixedLPoly_zero_eq_of_exists_not_dvd`, `ZMod.coe_weightedMixedLPoly_eq`, `ZMod.coe_weightedMixedLPoly_zero_eq`: polynomial truncation and exact coercion to `ZMod.weightedMixedLSeries`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeightedLSeries (Weighted Mixed Character L-Series and Lagrange-Interpolation Polynomiality). (15 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeightedLSeries (Weighted Mixed Character L-Series and Lagrange-Interpolation Polynomiality). (2 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Bombieri 1966](https://doi.org/10.2307/2373048), *On Exponential Sums in Finite Fields*; [Moreno & Moreno 1991](https://doi.org/10.1090/s0002-9939-1991-1028291-1), *Exponential sums and Goppa codes. I*; [Carlitz & Uchiyama 1957](https://doi.org/10.1215/s0012-7094-57-02406-7), *Bounds for exponential sums*


### Monotone-Weighted Oscillatory Integrals and the Landau–Gamma Phase

`PaperLib.NumberTheory.ExponentialSum.WeightedOscillatory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeightedOscillatory.lean) · 14 public theorems · 2 definitions · 664 lines

This module establishes monotone-$C^1$-weighted first- and second-derivative oscillatory integral bounds on compact intervals and improper half-lines $[a, \infty)$, and applies them to the Landau–Gamma stationary-phase integral $\int e(\pm \phi_{d, A, y}(t))\, t^p\,\mathrm{d}t$, proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.ExponentialSum.landauGammaPhase`: the Landau–Gamma phase function $\phi_{d, A, y}(t) = (t \log(y / A) - d t \log(t / (2\pi e))) / (2\pi)$.
- `PaperLib.ExponentialSum.landauSaddlePoint`: the stationary point $t_0(d, A, y) = 2\pi (y / A)^{1/d}$.

**Main results**

- `PaperLib.ExponentialSum.norm_intervalIntegral_ofReal_mul_le_of_monotone`: integration-by-parts bound for nonnegative monotone $C^1$ weights against continuous integrands with bounded antiderivative.
- `PaperLib.ExponentialSum.norm_intervalIntegral_mul_stdExp_le_of_first_deriv`, `PaperLib.ExponentialSum.norm_intervalIntegral_mul_stdExp_le_of_second_deriv`, `PaperLib.ExponentialSum.norm_integral_Ioi_mul_stdExp_le_of_first_deriv`: weighted first- and second-derivative oscillatory integral bounds on $[a, b]$ and $[a, \infty)$.
- `PaperLib.ExponentialSum.norm_integral_rpow_mul_stdExp_landauGammaPhase_left`, `PaperLib.ExponentialSum.norm_integral_rpow_mul_stdExp_landauGammaPhase_saddle`, `PaperLib.ExponentialSum.norm_integral_rpow_mul_stdExp_landauGammaPhase_right`: power-weighted oscillatory bounds in the left, saddle, and right regimes of the Landau–Gamma phase.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Monotone-Weighted Oscillatory Integrals and the Landau–Gamma Phase. (14 declarations; Graham & Kolesnik 1991; Landau 1918; Landau 1949)

**Sources**: [Graham & Kolesnik 1991](https://doi.org/10.1017/cbo9780511661976), *Van der Corput's Method of Exponential Sums*; [Landau 1949](https://openalex.org/W1967895290), *Einführung in die elementare und analytische Theorie der algebraischen Zahlen und der Ideale*; [Landau 1918](https://doi.org/10.1007/bf01212899), *Über Ideale und Primideale in Idealklassen*


### The Weighted Weil--Perelmuter Bound for Prime-Power Polynomial Products

`PaperLib.NumberTheory.ExponentialSum.WeightedPerelmuterSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeightedPerelmuterSum.lean) · 9 public theorems · 5 definitions · 871 lines

This module proves the sharp Weil and Weil--Perelmuter character sum bounds over $\mathbb{Z}/p\mathbb{Z}$ for prime-power polynomial products $\prod_{a \in A} (x - a)^{e(a)}$ twisted by a nontrivial multiplicative character $\chi$ and an additive character $e_p(b x)$, unconditionally under standard Lean axioms via the Riemann hypothesis for curves over finite fields, weighted Kummer covers, and Artin--Schreier $L$-series factorizations.

**Main declarations**

- `ZMod.norm_sum_mulChar_prod_sub_pow_le`, `ZMod.norm_sum_mulChar_prod_add_pow_le`: sharp Weil bound $\|\sum_x \chi(\prod_{a \in A} (x \mp a)^{e(a)})\| \le (|A| - 1)\sqrt{p}$ whenever $\exists a \in A,\; \mathrm{ord}(\chi) \nmid e(a)$ (which entails $\chi \ne 1$ and $A$ nonempty).
- `ZMod.norm_sum_mulChar_prod_sub_pow_mul_stdAddChar_le`, `ZMod.norm_sum_mulChar_prod_add_pow_mul_stdAddChar_le`: sharp Weil--Perelmuter mixed bound $\|\sum_x \chi(\prod_{a \in A} (x \mp a)^{e(a)}) e_p(b x)\| \le |A|\sqrt{p}$.
- `ZMod.nonvacuity_sextic_mod_seven_gcd_one`, `ZMod.nonvacuity_sextic_mod_seven_gcd_two`, `ZMod.counterexample_weighted_trivial_mulChar_mod_five`, `ZMod.counterexample_weighted_empty_set`, `ZMod.counterexample_weighted_orderOf_dvd_mod_five`: concrete sextic-character witnesses modulo $7$ (both coprime and non-coprime exponent families) and sharpness counterexamples for each hypothesis.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeightedPerelmuterSum (The Weighted Weil--Perelmuter Bound for Prime-Power Polynomial Products). (9 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Bombieri 1966](https://doi.org/10.2307/2373048), *On Exponential Sums in Finite Fields*; [Carlitz & Uchiyama 1957](https://doi.org/10.1215/s0012-7094-57-02406-7), *Bounds for exponential sums*; [Moreno & Moreno 1991](https://doi.org/10.1090/s0002-9939-1991-1028291-1), *Exponential sums and Goppa codes. I*


### Weil's Character Sum Bound for General Polynomials over `ZMod p`

`PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeilCharacterSum/Basic.lean) · 2 public theorems · 2 definitions · 1,007 lines

Building on `PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Defs`, this module proves Weil's sharp character sum bound for arbitrary polynomials over $\mathbb{F}_p$ unconditionally under standard Lean axioms:

1. **Kummer cover and local fibre splitting**: construction of the degree-$d$ Kummer function-field cover $K = \mathbb{F}_p(X)[y]/(y^d - \prod_{q \in S} q^{e(q)})$, exact constant-field verification $\mathbb{F}_p = \widetilde{\mathbb{F}_p} \subset K$, and unramified/ramified local fibre trace sums matching `PaperLib.ExponentialSum.polyWeight`.
2. **General Weil bound over $\mathbb{F}_p$**: zeta-polynomial factorization against the polynomial $L$-functions `PaperLib.ExponentialSum.polyLPoly`, Curve Riemann Hypothesis application, reduction from arbitrary $f \in \mathbb{F}_p[X]$ by removing $d$-th powers and common exponent divisors (measured by `PaperLib.ExponentialSum.distinctRootCount`), giving `PaperLib.ZMod.norm_sum_mulChar_eval_le` and its integer-polynomial specialization `PaperLib.ZMod.norm_sum_mulChar_eval_intPoly_le`.

**Main results**

- `PaperLib.ZMod.norm_sum_mulChar_eval_le`: Weil's character sum bound for general polynomials $f \in (\mathbb{Z}/p\mathbb{Z})[X]$ not of the form $c g^{\mathrm{ord}(\chi)}$.
- `PaperLib.ZMod.norm_sum_mulChar_eval_intPoly_le`: integer-polynomial specialization modulo $p$.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeilCharacterSum.Basic (Weil's Character Sum Bound for General Polynomials over ZMod p). (2 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Bombieri 1966](https://doi.org/10.2307/2373048), *On Exponential Sums in Finite Fields*; [Carlitz & Uchiyama 1957](https://doi.org/10.1215/s0012-7094-57-02406-7), *Bounds for exponential sums*; [Moreno & Moreno 1991](https://doi.org/10.1090/s0002-9939-1991-1028291-1), *Exponential sums and Goppa codes. I*


### Composite-Modulus Real Primitive Character Sums for Polynomials

`PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Composite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeilCharacterSum/Composite.lean) · 6 public theorems · 0 definitions · 464 lines

Building on `PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Defs` and `PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Basic`, this module establishes Chinese Remainder splitting, conductor factorization, a prime-factor divisor bound, and composite-modulus Weil character sum bounds for real primitive Dirichlet characters:

1. **Prime-factor divisor bound**: `PaperLib.Nat.pow_card_primeFactors_le_rpow`, showing $D^{\omega(q)} \le C q^\varepsilon$ for any $D \ge 1$ and $\varepsilon > 0$.
2. **Chinese Remainder and exact-divisor splitting**: `PaperLib.DirichletCharacter.sum_eval_eq_mul_of_coprime` and `PaperLib.DirichletCharacter.sum_eval_eq_mul_exactDivisor`.
3. **Composite-modulus real primitive bounds**: `PaperLib.DirichletCharacter.exists_two_pow_mul_odd_squarefree_of_isQuadratic_of_isPrimitive`, `PaperLib.DirichletCharacter.norm_sum_eval_le_of_isQuadratic_of_isPrimitive`, and `PaperLib.DirichletCharacter.exists_norm_sum_eval_le_rpow_of_isQuadratic_of_isPrimitive`.

**Main results**

- `PaperLib.Nat.pow_card_primeFactors_le_rpow`: divisor-type bound $D^{\omega(q)} \le C q^\varepsilon$.
- `PaperLib.DirichletCharacter.sum_eval_eq_mul_of_coprime`: Chinese Remainder factorization of polynomial Dirichlet character sums across coprime moduli.
- `PaperLib.DirichletCharacter.sum_eval_eq_mul_exactDivisor`: exact-divisor factorization of polynomial Dirichlet character sums along $Q \parallel q$.
- `PaperLib.DirichletCharacter.exists_two_pow_mul_odd_squarefree_of_isQuadratic_of_isPrimitive`: conductor factorization $q = 2^j m$ ($j \le 3$, $m$ odd squarefree) for real primitive characters.
- `PaperLib.DirichletCharacter.norm_sum_eval_le_of_isQuadratic_of_isPrimitive`: explicit composite-modulus Weil bound for real primitive Dirichlet characters.
- `PaperLib.DirichletCharacter.exists_norm_sum_eval_le_rpow_of_isQuadratic_of_isPrimitive`: $\varepsilon$-form composite-modulus Weil bound $K q^{1/2 + \varepsilon}$.

**Literature-linked results**

- *theorem, close match* — Proved composite-modulus CRT splitting, conductor factorization, divisor bound, and Weil character sum bounds in PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Composite. (6 declarations; Iwaniec & Kowalski 2004; Montgomery & Vaughan 2006; Schmidt 1976)

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*


### Distinct Root Counts and Generalized Polynomial Character $L$-Series over Finite Fields

`PaperLib.NumberTheory.ExponentialSum.WeilCharacterSum.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeilCharacterSum/Defs.lean) · 19 public theorems · 3 definitions · 583 lines

This module develops the foundational definitions and algebraic $L$-series API for Weil's character sum bound for general polynomials over an arbitrary finite field $F$, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Distinct root count over $\overline{F}$**: `PaperLib.ExponentialSum.distinctRootCount`, its definitional unfolding `PaperLib.ExponentialSum.distinctRootCount_def`, splitting-field invariance `PaperLib.ExponentialSum.distinctRootCount_eq_roots_toFinset_card_of_splits`, irreducible evaluation `PaperLib.ExponentialSum.distinctRootCount_of_irreducible`, normalized-factor degree sum `PaperLib.ExponentialSum.distinctRootCount_eq_sum_natDegree_normalizedFactors`, scalar invariance `PaperLib.ExponentialSum.distinctRootCount_C_mul`, and degree bound `PaperLib.ExponentialSum.distinctRootCount_le_natDegree`.
2. **Generalized polynomial character weights and $L$-polynomials**: `PaperLib.ExponentialSum.polyWeight`, its multiplicativity (`PaperLib.ExponentialSum.polyWeight_mul`), resultant reciprocity (`PaperLib.ExponentialSum.polyWeight_eq_norm_of_monic`), Chinese Remainder vanishing above degree $\sum_{q \in S} \deg q - 1$ (`PaperLib.ExponentialSum.coeff_monicLSeries_polyWeight_eq_zero`), truncation `PaperLib.ExponentialSum.polyLPoly`, polynomiality identity `PaperLib.ExponentialSum.coe_polyLPoly_eq`, and ramified-fibre weight identities (`PaperLib.ExponentialSum.polyWeight_filter_eq_norm_of_not_mem`, `PaperLib.ExponentialSum.sum_Ico_ramified_polyWeight`).

**Main definitions**

- `PaperLib.ExponentialSum.distinctRootCount`: number of distinct roots of $f \in F[X]$ in $\overline{F}$.
- `PaperLib.ExponentialSum.polyWeight`: completely multiplicative character weight on monic polynomials over $F$ associated to $\psi$, $S$, and $e$.
- `PaperLib.ExponentialSum.polyLPoly`: degree-truncated polynomial of `ExponentialSum.monicLSeries (polyWeight ψ S e)`.

**Main results**

- `PaperLib.ExponentialSum.distinctRootCount_def`, `PaperLib.ExponentialSum.distinctRootCount_zero`, `PaperLib.ExponentialSum.distinctRootCount_C_mul`, `PaperLib.ExponentialSum.distinctRootCount_le_natDegree`, `PaperLib.ExponentialSum.distinctRootCount_eq_roots_toFinset_card_of_splits`, `PaperLib.ExponentialSum.distinctRootCount_of_irreducible`, `PaperLib.ExponentialSum.distinctRootCount_eq_sum_natDegree_normalizedFactors`.
- `PaperLib.ExponentialSum.polyWeight_def`, `PaperLib.ExponentialSum.polyWeight_one`, `PaperLib.ExponentialSum.polyWeight_mul`, `PaperLib.ExponentialSum.polyWeight_eq_norm_of_monic`, `PaperLib.ExponentialSum.polyWeight_eq_zero_of_mem`, `PaperLib.ExponentialSum.polyWeight_filter_eq_norm_of_not_mem`.
- `PaperLib.ExponentialSum.coeff_one_monicLSeries_polyWeight`, `PaperLib.ExponentialSum.coeff_monicLSeries_polyWeight_eq_zero`, `PaperLib.ExponentialSum.polyLPoly_def`, `PaperLib.ExponentialSum.natDegree_polyLPoly_le`, `PaperLib.ExponentialSum.coe_polyLPoly_eq`, `PaperLib.ExponentialSum.sum_Ico_ramified_polyWeight`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeilCharacterSum.Defs (Distinct Root Counts and Generalized Polynomial Character L-Series over Finite Fields). (15 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeilCharacterSum.Defs (Distinct Root Counts and Generalized Polynomial Character L-Series over Finite Fields). (4 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Bombieri 1966](https://doi.org/10.2307/2373048), *On Exponential Sums in Finite Fields*; [Moreno & Moreno 1991](https://doi.org/10.1090/s0002-9939-1991-1028291-1), *Exponential sums and Goppa codes. I*; [Carlitz & Uchiyama 1957](https://doi.org/10.1215/s0012-7094-57-02406-7), *Bounds for exponential sums*


### Weil Polynomial Bound and Moreno–Moreno Rational Exponential Sum Bound

`PaperLib.NumberTheory.ExponentialSum.WeilRationalBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeilRationalBound.lean) · 12 public theorems · 1 definitions · 1,462 lines

This module establishes unconditional Weil-type bounds for additive character sums of polynomials and rational functions over an arbitrary finite field `Fq` of prime characteristic `p`, deduced from the Artin–Schreier Bombieri–Weil curve bound (`PaperLib.NumberTheory.ExponentialSum.ArtinSchreierBound`):

1. **Field-extension map on `RatFunc`**: `RatFunc.liftFieldHom φ : RatFunc k →+* RatFunc L` induced by any field homomorphism `φ : k →+* L`, together with its Artin–Schreier cleared-denominator characterization `RatFunc.liftFieldHom_div_eq_pow_sub_iff`.
2. **Weil polynomial exponential sum bound**: for a polynomial `f : Fq[X]` of degree `d ≥ 1` not of the form `g ^ p - g + C c` over `Fq`, $$ \left\| \sum_{\xi \in \mathbb{F}_q} \psi_0(f(\xi)) \right\| \le (d - 1) \sqrt{q} $$ (`Polynomial.norm_expSum_le_sub_one_mul_sqrt`), together with its coprime-degree specialization (`Polynomial.norm_expSum_le_sub_one_mul_sqrt_of_not_dvd`) and arbitrary nontrivial additive character variant (`Polynomial.norm_sum_addChar_eval_le_sub_one_mul_sqrt`).
3. **Moreno–Moreno rational function exponential sum bound**: for `f, g : Fq[X]` with `g ≠ 0`, `deg f ≤ deg g`, and `f / g` not of the form `H ^ p - H` over `AlgebraicClosure Fq`, $$ \left\| \sum_{\substack{\xi \in \mathbb{F}_q \\ g(\xi) \neq 0}} \psi_0\!\left(\frac{f(\xi)}{g(\xi)}\right) \right\| \le (\deg g + s - 2)\sqrt{q} + 1, $$ where `s` is the number of distinct roots of `g` in `AlgebraicClosure Fq` (`ExponentialSum.norm_sum_traceAddChar_ratFunc_le`), together with the twisted variant for any nontrivial additive character `ψ` (`ExponentialSum.norm_sum_addChar_ratFunc_le`).

**Main declarations**

- `RatFunc.liftFieldHom`, `RatFunc.liftFieldHom_def`, `RatFunc.liftFieldHom_div`, `RatFunc.liftFieldHom_algebraMap`, `RatFunc.liftFieldHom_C`, `RatFunc.liftFieldHom_X`, `RatFunc.liftFieldHom_div_eq_pow_sub_iff`
- `Polynomial.dvd_natDegree_of_eq_pow_sub_add_C`, `Polynomial.norm_expSum_le_sub_one_mul_sqrt`, `Polynomial.norm_expSum_le_sub_one_mul_sqrt_of_not_dvd`, `Polynomial.norm_sum_addChar_eval_le_sub_one_mul_sqrt`
- `ExponentialSum.norm_sum_traceAddChar_ratFunc_le`, `ExponentialSum.norm_sum_addChar_ratFunc_le`
- Non-vacuity, sharpness, and character-twist necessity examples over `GaloisField 2 2` and `GaloisField 2 3`.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeilRationalBound (Weil Polynomial Bound and Moreno–Moreno Rational Exponential Sum Bound). (12 declarations; Weil 1948; Bombieri 1966; Carlitz & Uchiyama 1957; Moreno & Moreno 1991)

**Sources**: [Lidl & Niederreiter 1997](https://doi.org/10.1017/cbo9780511525926), *Finite Fields*; [Schmidt 1976](https://doi.org/10.1007/bfb0080437), *Equations over Finite Fields: An Elementary Approach*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Bombieri 1966](https://doi.org/10.2307/2373048), *On Exponential Sums in Finite Fields*; [Moreno & Moreno 1991](https://doi.org/10.1090/s0002-9939-1991-1028291-1), *Exponential sums and Goppa codes. I*; [Carlitz & Uchiyama 1957](https://doi.org/10.1215/s0012-7094-57-02406-7), *Bounds for exponential sums*


### Weyl Differencing, van der Corput Processes, and Kloosterman Sum Bounds

`PaperLib.NumberTheory.ExponentialSum.WeylCorputKloosterman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeylCorputKloosterman.lean) · 19 public theorems · 0 definitions · 1,234 lines

This module develops Graham--Kolesnik Process B closure for smooth exponent pairs via Legendre duality (`PaperLib.NumberTheory.ExponentialSum.MonomialLegendre`), stationary-phase conversion (`PaperLib.NumberTheory.ExponentialSum.TruncatedPoisson`), and Abel summation by parts, and provides a unified `PaperLib.NumberTheory.ExponentialSum` API for Weyl differencing, Weyl's polynomial inequality, Kusmin--Landau and higher-derivative van der Corput bounds, and Weil's and Estermann's Kloosterman sum estimates.

**Main results**

- `PaperLib.NumberTheory.ExponentialSum.IsSmoothExponentPair.processB`: Graham--Kolesnik Process B exponent-pair closure $(\kappa, \ell) \mapsto (\ell - 1/2, \kappa + 1/2)$.
- `PaperLib.NumberTheory.ExponentialSum.isSmoothExponentPair_one_sixth_two_third`, `PaperLib.NumberTheory.ExponentialSum.isExponentPair_one_sixth_two_third`, `PaperLib.NumberTheory.ExponentialSum.isSmoothExponentPair_one_fourteenth_eleven_fourteenth`, `PaperLib.NumberTheory.ExponentialSum.isExponentPair_one_fourteenth_eleven_fourteenth`, `PaperLib.NumberTheory.ExponentialSum.isSmoothExponentPair_two_sevenths_four_sevenths`, `PaperLib.NumberTheory.ExponentialSum.isExponentPair_two_sevenths_four_sevenths`: explicit classical exponent pairs $(1/6, 2/3)$, $(1/14, 11/14)$, and $(2/7, 4/7)$.
- `PaperLib.NumberTheory.ExponentialSum.weyl_differencing_step`, `PaperLib.NumberTheory.ExponentialSum.linear_geom_sum_le`, `PaperLib.NumberTheory.ExponentialSum.weyl_polynomial_inequality`: Weyl--van der Corput differencing, linear geometric sum bound, and Weyl's polynomial inequality.
- `PaperLib.NumberTheory.ExponentialSum.kusminLandau_firstDeriv`, `PaperLib.NumberTheory.ExponentialSum.vanDerCorput_secondDeriv`, `PaperLib.NumberTheory.ExponentialSum.vanDerCorput_kthDeriv`, `PaperLib.NumberTheory.ExponentialSum.vanDerCorput_quadratic`: Kusmin--Landau first-derivative and van der Corput $k$-th and quadratic derivative bounds.
- `PaperLib.NumberTheory.ExponentialSum.kloostermanSum_crt_twist`, `PaperLib.NumberTheory.ExponentialSum.weil_kloosterman_prime_bound`, `PaperLib.NumberTheory.ExponentialSum.estermann_kloosterman_composite_bound`, `PaperLib.NumberTheory.ExponentialSum.kloostermanSum_one_one_two`, `PaperLib.NumberTheory.ExponentialSum.kloostermanSum_zero_right_prime_of_not_dvd`: CRT twisted multiplicativity, Weil's prime bound, Estermann's composite bound, and exact evaluations for integer-modulus Kloosterman sums.

**Sources**: [Iwaniec & Kowalski 2004](https://doi.org/10.1090/coll/053), *Analytic Number Theory*


### Weyl Differencing for Polynomial Exponential Sums

`PaperLib.NumberTheory.ExponentialSum.WeylDifferencing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeylDifferencing.lean) · 41 public theorems · 3 definitions · 946 lines

Flags: 1 formalization caveat

This module develops shift-tuple specializations and polynomial degree reduction for multi-increment forward difference operators `TauCeti.fwdDiffList`, shrunk integer Weyl intervals `CircleMethod.weylInterval`, the sharp linear exponential sum bound `Real.linearExpBound` bridged to `Real.distInt` and `Real.expSumCap`, and Weyl's differencing inequality for `CircleMethod.stdExp` in both unfolded and sign-folded forms together with its sharp specialization to real polynomials.

**Main declarations**

- `TauCeti.fwdDiffList_ofFn_zero`, `TauCeti.fwdDiffList_ofFn_succ`, `TauCeti.fwdDiffList_ofFn_const`, `TauCeti.fwdDiffList_intCast_comp`, `TauCeti.fwdDiffList_ofFn_intCast_comp`: shift-tuple recursion, constant-tuple iteration, and integer-cast intertwining for `TauCeti.fwdDiffList`.
- `TauCeti.exists_fwdDiffList_eq_descFactorial_mul_prod_add_sum`, `Polynomial.exists_fwdDiffList_eval_eq`, `Polynomial.fwdDiffList_eval_eq_of_length_eq`, `Polynomial.exists_fwdDiffList_eval_intCast_eq`, `Polynomial.exists_fwdDiffList_ofFn_eval_eq`, `Polynomial.fwdDiffList_ofFn_eval_eq`, `Polynomial.exists_fwdDiffList_ofFn_eval_intCast_eq`: polynomial degree reduction under `TauCeti.fwdDiffList` along lists and shift tuples.
- `CircleMethod.stdExp_eq_coe_fourierChar`, `Real.distInt_eq_norm_unitAddCircle`: bridges from `CircleMethod.stdExp` and `Real.distInt` to `Real.fourierChar` and the norm on `UnitAddCircle`.
- `CircleMethod.weylIntervalBounds`, `CircleMethod.weylInterval`, `CircleMethod.card_weylInterval_le`: shrunk Weyl interval endpoints and finite integer intervals.
- `Real.linearExpBound`, `Real.linearExpBound_le_expSumCap`, `Real.linearExpBound_natCast_mul_of_irrational`: sharp piecewise linear exponential sum bound, comparison with `Real.expSumCap`, and irrational-multiple evaluation.
- `CircleMethod.norm_sum_stdExp_sq_le`, `CircleMethod.norm_sum_stdExp_sq_le_add_two_mul`, `CircleMethod.norm_sum_stdExp_pow_two_pow_le_Ico`, `CircleMethod.norm_sum_stdExp_pow_two_pow_le`, `CircleMethod.norm_sum_stdExp_pow_two_pow_le_folded`, `CircleMethod.norm_sum_Ico_stdExp_linear_le_linearExpBound`, `Polynomial.norm_sum_stdExp_pow_le_sharp`, `Polynomial.norm_sum_stdExp_pow_le_sharp_of_irrational`: single-step, iterated, linear, and sharp polynomial Weyl differencing inequalities.

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeylDifferencing (Weyl Differencing for Polynomial Exponential Sums). (15 declarations; Bourgain, Demeter & Guth 2016; Weil 1948; Carbery, Christ & Wright 1999; Korobov 1992)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeylDifferencing (Weyl Differencing for Polynomial Exponential Sums). (15 declarations; Bourgain, Demeter & Guth 2016; Weil 1948; Carbery, Christ & Wright 1999; Korobov 1992)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeylDifferencing (Weyl Differencing for Polynomial Exponential Sums). (11 declarations; Bourgain, Demeter & Guth 2016; Weil 1948; Carbery, Christ & Wright 1999; Korobov 1992)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Bourgain, Demeter & Guth 2016](https://doi.org/10.4007/annals.2016.184.2.7), *Proof of the main conjecture in Vinogradov's Mean Value Theorem for degrees higher than three*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Korobov 1992](https://doi.org/10.1007/978-94-015-8032-8), *Exponential Sums and their Applications*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


### Divisor Multiplicity and the Montgomery--Weyl Inequality

`PaperLib.NumberTheory.ExponentialSum.WeylInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ExponentialSum/WeylInequality.lean) · 21 public theorems · 5 definitions · 976 lines

Flags: 1 formalization caveat

This module establishes factor-multiplicity bounds for coordinate-product fibers over integer shift boxes, centered-residue estimates for sums of the sharp linear exponential bound `Real.linearExpBound` under coprime rational approximation, and the Montgomery--Weyl inequality for polynomial exponential sums `∑ j ∈ Ico 0 N, CircleMethod.stdExp (P.eval j)` together with its uniform-exponent and textbook minor-arc bounds.

**Main declarations**

- `PaperLib.Nat.prodTupleFiber`, `PaperLib.Nat.prodTupleFiber_def`, `PaperLib.Nat.mem_prodTupleFiber`, `PaperLib.Nat.card_prodTupleFiber_le_card_divisors_pow_pred`, `PaperLib.Nat.card_prodTupleFiber_le_card_divisors_pow`, `PaperLib.Nat.sum_piFinset_Ico_le_sum_Icc_card_divisors_pow_pred`, `PaperLib.Nat.sum_piFinset_Ico_le_sum_Icc_card_divisors_pow`: coordinate-product fibers over $[1, H)^r$, divisor-power cardinality bounds, and fiberwise sum inequalities.
- `PaperLib.Real.sum_Ico_linearExpBound_le`, `PaperLib.Real.sum_Icc_linearExpBound_le`: block and interval sums of `Real.linearExpBound` under coprime rational approximation.
- `PaperLib.Polynomial.weylExplicitConst`, `PaperLib.Polynomial.weylConst`, `PaperLib.Polynomial.norm_sum_stdExp_pow_le_of_rat_approx`, `PaperLib.Polynomial.norm_sum_stdExp_le_weylConst`, `PaperLib.Polynomial.exists_pos_norm_sum_stdExp_le_of_rat_approx`, `PaperLib.Polynomial.norm_sum_stdExp_le_of_natDegree_le`, `PaperLib.Polynomial.norm_sum_stdExp_le_of_mem_Icc`, `PaperLib.Polynomial.norm_sum_stdExp_le_of_le_pow_sub_one`: explicit constants and un-rooted, rooted, uniform-exponent, and minor-arc Montgomery--Weyl polynomial exponential sum bounds.
- All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Literature-linked results**

- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeylInequality (Divisor Multiplicity and the Montgomery--Weyl Inequality). (15 declarations; Bourgain, Demeter & Guth 2016; Weil 1948; Carbery, Christ & Wright 1999; Korobov 1992)
- *theorem, close match* — Proved number-theoretic bounds, identities, and arithmetic consequences in ExponentialSum.WeylInequality (Divisor Multiplicity and the Montgomery--Weyl Inequality). (6 declarations; Bourgain, Demeter & Guth 2016; Weil 1948; Carbery, Christ & Wright 1999; Korobov 1992)

**Sources**: [Vaughan 1997](https://doi.org/10.1017/cbo9780511470929), *The Hardy-Littlewood Method*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Bourgain, Demeter & Guth 2016](https://doi.org/10.4007/annals.2016.184.2.7), *Proof of the main conjecture in Vinogradov's Mean Value Theorem for degrees higher than three*; [Weil 1948](https://doi.org/10.1073/pnas.34.5.204), *On Some Exponential Sums*; [Korobov 1992](https://doi.org/10.1007/978-94-015-8032-8), *Exponential Sums and their Applications*; [Carbery, Christ & Wright 1999](https://doi.org/10.1090/s0894-0347-99-00309-4), *Multidimensional van der Corput and sublevel set estimates*


