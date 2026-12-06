# Etale Order

Area `PaperLib.RingTheory.EtaleOrder` of DeepMind's PaperLib: 11 modules, 315 public theorems, 67 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 63 | Étale Orders, Overorders, Regular Fractional Ideals, and Left Orders |
| `Conductor` | 47 | Conductor Ideals, Ideal Gluing, Prime Localizations, and Unit Group Quotients |
| `CosetDirichlet` | 8 | Principal Unit Congruence Orbits and Coset Dirichlet Series |
| `FiniteTateKernel` | 23 | Truncated Valuations and Finite Tate Kernels on DVR Quotients |
| `HomothetyZeta` | 6 | Homothety Fiber Zeta Functions and Local Fourier Functional Equations |
| `LatticeHomothety` | 34 | Relative Lattice Indices and Homothety Classes of Order Lattices |
| `MonogenicDuality` | 13 | Monogenic Self-Duality and Conductor Scaling in Local Étale Products |
| `MonogenicZeta` | 21 | Rationality and Functional Equation of Monogenic Order Zeta Functions |
| `ProductOrderDuality` | 33 | Submodule Zeta Functions, Product Integer Orders, and Lattice Quotient Duality |
| `TateFourier` | 7 | Primitive Quotient Additive Characters and Discrete Tate Fourier Duality |
| `WeakEquivalence` | 60 | Weak Equivalence, Invertibility, and Local Unit-Multiplier Equivalence |

### Étale Orders, Overorders, Regular Fractional Ideals, and Left Orders

`PaperLib.RingTheory.EtaleOrder.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/Basic.lean) · 63 public theorems · 4 definitions · 683 lines

This module develops orders in commutative étale algebras, bounded lattices of overorders, submodule quotients, regular fractional ideals, and left-order bridges to `TauCeti`:

- Orders `S.IsEtaleOrder Z K` in a commutative étale `K`-algebra `A`, equivalence with `TauCeti.IntegralOrder.IsOrder K S ∧ Algebra.Etale K A` (`Subalgebra.isEtaleOrder_iff_isOrder`), integral-closure containment, finite-join and Noetherian intermediate-subalgebra closure, and invariance under `K`-algebra isomorphisms.
- Overorders `S.IsOverorder O_E R` (`S ≤ R ∧ R ≤ O_E`) over general algebras, closure under binary and nonempty indexed meets and joins, transport along algebra isomorphisms, and étale-order inheritance over Noetherian base rings (`Subalgebra.IsOverorder.isEtaleOrder`).
- Concrete split-quadratic orders `Subalgebra.splitQuadraticOrder m` inside `ℚ × ℚ`, forming the strict chain `⊥ < S₄ < S₂ < S₁ < ⊤` with nontrivial positive and negative separation witnesses.
- Pointwise submodule quotient identities (`I / J`), regular fractional ideals `Submodule.IsRegularFractionalIdeal`, and bridges to `Submodule.leftOrder` identifying the underlying submodule of `I.leftOrder` with `I / I`, equipping `M` with its canonical `M.leftOrder`-module structure, and establishing that the left order of a `Z`-lattice in a commutative étale `K`-algebra is an étale order (`Submodule.leftOrder_isEtaleOrder`).

**Main declarations**

- `Subalgebra.IsEtaleOrder`, `Subalgebra.isEtaleOrder_iff_isOrder`, `Subalgebra.IsEtaleOrder.isOrder`, `TauCeti.IntegralOrder.IsOrder.isEtaleOrder`: orders in commutative étale algebras and direct bridges to `TauCeti.IntegralOrder.IsOrder`.
- `Subalgebra.IsOverorder`, `Subalgebra.IsOverorder.isEtaleOrder`: bounded overorders `S ≤ R ≤ O_E` and Noetherian étale-order closure.
- `Subalgebra.splitQuadraticOrder`, `Subalgebra.isEtaleOrder_splitQuadraticOrder`, `Subalgebra.not_isEtaleOrder_splitQuadraticOrder_zero`: split-quadratic orders in `ℚ × ℚ` and nontrivial separation witnesses.
- `Submodule.IsRegularFractionalIdeal`, `Submodule.IsRegularFractionalIdeal.mul`, `Submodule.IsRegularFractionalIdeal.div`: regular fractional ideals closed under products and submodule quotients.
- `Submodule.toSubmodule_leftOrder`, `Submodule.instModuleLeftOrder`, `Submodule.leftOrder_isEtaleOrder`: left-order submodule quotient identity, canonical left-module action, and étale-order theorem for lattices.

**Literature-linked results**

- *theorem, close match* — Proves containment of étale orders in the integral closure, closure under subalgebra joins, multiplicative closure of regular fractional ideals, and that the multiplicator ring of a regular fractional ideal is an order. (4 declarations; Reiner 2003; Neukirch 1999; Marseglia 2019)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Marseglia 2019](https://doi.org/10.1112/jlms.12294), *Computing the ideal class monoid of an order*


### Conductor Ideals, Ideal Gluing, Prime Localizations, and Unit Group Quotients

`PaperLib.RingTheory.EtaleOrder.Conductor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/Conductor.lean) · 47 public theorems · 9 definitions · 613 lines

For a commutative $Z$-algebra $\mathcal{O}$ and a $Z$-subalgebra $S \subseteq \mathcal{O}$, this module develops the ideal-theoretic, local, and unit-group structure of the conductor ideal $\mathfrak{f}(S, \mathcal{O}) = \{a \in \mathcal{O} \mid \forall b \in \mathcal{O},\; a b \in S\}$:

1. **Conductor submodules, conductor ideals, and ideal gluing**: over commutative semirings, the relative conductor submodule `Subalgebra.conductorSubmodule`, the conductor ideal `Subalgebra.conductorIdeal` as the largest ideal of $\mathcal{O}$ contained in $S$, lattice monotonicity and finite-meet preservation, and the ideal-gluing subalgebra `Subalgebra.addIdeal`.
2. **Monogenic, base-conductor, modular contraction, and coprime bridges**: over commutative rings, bridges to `_root_.conductor` (`Subalgebra.conductorIdeal_adjoin_singleton`) and `TauCeti.Algebra.conductor` (`Subalgebra.comap_conductorIdeal`), modular contraction of ideal joins (`Subalgebra.comap_sup_eq_of_le_conductorIdeal`), coprime ideal and quotient-ring bridges (`Subalgebra.quotientComapEquivOfCoprimeConductorIdeal`), and nontrivial witnesses on $\mathbb{Z} \subseteq \mathbb{Z} \times \mathbb{Z}$.
3. **Prime localization away from the conductor**: for a prime ideal $\mathfrak{P} \subset \mathcal{O}$ with $\mathfrak{f}(S, \mathcal{O}) \not\le \mathfrak{P}$ lying over $\mathfrak{p} \subset S$, the canonical local ring homomorphism $S_{\mathfrak{p}} \to \mathcal{O}_{\mathfrak{P}}$ is bijective (`Subalgebra.localizationAtPrimeEquivOfNotConductorIdealLe`).
4. **Unit group quotients modulo conductor ideals**: for $I \le \mathfrak{f}(S, \mathcal{O})$, a unit $u \in \mathcal{O}^\times$ comes from $S^\times$ iff its reduction in $(\mathcal{O} \mathbin{/} I)^\times$ comes from $(S \mathbin{/} (I \cap S))^\times$, yielding an injective homomorphism `Subalgebra.unitQuotientInjectiveHom` and, under surjective unit reduction, a multiplicative equivalence `Subalgebra.unitQuotientMulEquiv`.

**Main declarations**

- `Subalgebra.conductorSubmodule`, `Subalgebra.conductorIdeal`, `Subalgebra.addIdeal`: relative conductor submodules, ambient conductor ideals, and ideal-gluing subalgebras.
- `Subalgebra.conductorIdeal_adjoin_singleton`, `Subalgebra.comap_conductorIdeal`: bridges to `_root_.conductor` and `TauCeti.Algebra.conductor`.
- `Subalgebra.comap_sup_eq_of_le_conductorIdeal`, `Subalgebra.comap_map_of_coprime_comap_conductorIdeal`, `Subalgebra.map_comap_of_coprime_conductorIdeal`, `Subalgebra.quotientComapEquivOfCoprimeConductorIdeal`: modular contraction and coprime bridges.
- `Subalgebra.localRingHom_bijective_of_not_conductorIdeal_le`, `Subalgebra.localizationAtPrimeEquivOfNotConductorIdealLe`: prime localization away from the conductor.
- `Subalgebra.quotientComapToQuotientRingHom`, `Subalgebra.mem_range_unitsMap_iff_of_le_conductorIdeal`, `Subalgebra.unitQuotientHom`, `Subalgebra.ker_unitQuotientHom_of_le_conductorIdeal`, `Subalgebra.unitQuotientInjectiveHom`, `Subalgebra.unitQuotientMulEquiv`: unit group quotient exactness and isomorphism.

**Literature-linked results**

- *theorem, exact match* — Characterizes the conductor as the largest shared ideal of S and O and proves injectivity of the unit-group quotient O^× / S^× into ((O/I)^× / im(S^×)) for ideals inside the conductor. (4 declarations; Neukirch 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Marseglia 2019](https://doi.org/10.1112/jlms.12294), *Computing the ideal class monoid of an order*


### Principal Unit Congruence Orbits and Coset Dirichlet Series

`PaperLib.RingTheory.EtaleOrder.CosetDirichlet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/CosetDirichlet.lean) · 8 public theorems · 3 definitions · 529 lines

For an extension $F / K$ of nonarchimedean local fields with compatible valuations at congruence depth $D \ge 1$, this module studies the multiplicative action of `Ideal.principalUnitGroup` $U_F^{(D)} = (\mathfrak{m}_F^D).\mathrm{principalUnitGroup} \le \mathcal{O}_F^\times$ on punctured residue cosets $\mathcal{C}_{F, D}(z) = \{w \in \mathcal{O}_F \mid w \ne 0,\; w + \mathfrak{m}_F^D = z\}$, proves the congruence characterization of $U_F^{(D)}$-orbits, and evaluates the orbit Dirichlet series $\sum_{[w]} Q^{-v_F(w) s}$ in closed form via `EtaleOrder.finiteTateKernel`.

**Main declarations**

- `IsNonarchimedeanLocalField.cosetNonzero`, `IsNonarchimedeanLocalField.cosetOrbitVal`: punctured residue cosets and orbit valuation.
- `IsNonarchimedeanLocalField.mem_orbit_principalUnitGroup_iff`: congruence characterization $w_2 \in U_F^{(D)} w_1 \iff w_2 \equiv w_1 \pmod{\mathfrak{m}_F^{D + v_F(w_1)}}$.
- `IsNonarchimedeanLocalField.summable_cosetOrbit_cpow`, `EtaleOrder.mul_tsum_cosetOrbit_eq_aeval_finiteTateKernel`: absolute convergence and closed-form evaluation $(1 - q^{-f s}) \sum_{[w]} Q^{-v_F(w) s} = K_{F/K, D}(z)(q^{-s})$ for $\mathrm{Re}(s) > 0$.

**Literature-linked results**

- *theorem, close match* — Characterizes U_F^{(D)}-orbits on punctured congruence cosets and evaluates the local coset Dirichlet series in closed rational form via the finite Tate kernel polynomial. (3 declarations; Bushnell & Reiner 1980; Tate 1967)

**Sources**: [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Truncated Valuations and Finite Tate Kernels on DVR Quotients

`PaperLib.RingTheory.EtaleOrder.FiniteTateKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/FiniteTateKernel.lean) · 23 public theorems · 2 definitions · 580 lines

For an extension $F / K$ of nonarchimedean local fields with compatible valuations, residue degree $f = [\kappa_F : \kappa_K]$, residue cardinalities $q = |\kappa_K|$ and $Q = |\kappa_F| = q^f$, and congruence depth $D \in \mathbb{N}$, this module develops the Artinian valuation-shell and polynomial Tate-kernel structure on $\mathcal{O}_F / \mathfrak{m}_F^D$:

- Finite ideal-image and unit-group cardinalities for $\mathcal{O}_F / \mathfrak{m}_F^D$ (`IsNonarchimedeanLocalField.natCard_map_maximalIdeal_pow_quotient`, `IsNonarchimedeanLocalField.natCard_quotient_maximalIdeal_pow_units`) together with scoped `Fintype` instances, complementing `TauCeti.IsDiscreteValuationRing` and `Ideal.principalUnitGroup`.
- The representative-independent truncated valuation `IsNonarchimedeanLocalField.quotientTruncVal` ($\bar{v}_{F, D} : \mathcal{O}_F / \mathfrak{m}_F^D \to \{0, \dots, D\}$), filtration membership criteria, and valuation-shell cardinalities.
- The polynomial-valued finite Tate kernel `EtaleOrder.finiteTateKernel` ($K_{F/K, D} : \mathcal{O}_F / \mathfrak{m}_F^D \to \mathbb{Z}[X]$), degree bound, telescoping sum over $\mathfrak{m}_F^t / \mathfrak{m}_F^D$ (`EtaleOrder.sum_finiteTateKernel_map_maximalIdeal_pow`), and concrete triadic benchmarks on $\mathbb{Q}_3$.

**Main declarations**

- `IsNonarchimedeanLocalField.natCard_map_maximalIdeal_pow_quotient`, `IsNonarchimedeanLocalField.natCard_quotient_maximalIdeal_pow_units`: cardinalities of $\mathfrak{m}_F^m / \mathfrak{m}_F^D$ and $(\mathcal{O}_F / \mathfrak{m}_F^D)^\times$.
- `IsNonarchimedeanLocalField.quotientTruncVal`, `IsNonarchimedeanLocalField.mem_map_maximalIdeal_pow_iff_le_quotientTruncVal`, `IsNonarchimedeanLocalField.natCard_quotientTruncVal_eq`: truncated valuation, filtration characterization, and shell cardinality.
- `EtaleOrder.finiteTateKernel`, `EtaleOrder.natDegree_finiteTateKernel_le`, `EtaleOrder.sum_finiteTateKernel_map_maximalIdeal_pow`: polynomial finite Tate kernel, degree bound, and telescoping sum.

**Literature-linked results**

- *theorem, close match* — Computes valuation-shell cardinalities in O_F / m_F^D and proves degree bounds and ideal-coset summation formulas for the finite Tate kernel. (4 declarations; Bushnell & Reiner 1980; Tate 1967; Serre 1979)

**Sources**: [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*


### Homothety Fiber Zeta Functions and Local Fourier Functional Equations

`PaperLib.RingTheory.EtaleOrder.HomothetyZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/HomothetyZeta.lean) · 6 public theorems · 8 definitions · 1,458 lines

For a nonarchimedean local field $K$ with valuation ring $\mathcal{O}_K$ and residue cardinality $q = |\kappa_K|$, a finite family $(L_i)_{i \in \iota}$ of local field extensions of $K$ with compatible valuations, an $\mathcal{O}_K$-order $\Lambda \le \mathcal{O}_L$, and a nondegenerate $K$-linear functional $\ell \colon \prod_i L_i \to K$ under which $\mathcal{O}_L$ and each $\mathcal{O}_{L_i}$ are self-dual with $e(\Lambda^{\vee_\ell}, \mathcal{O}_L) = n \in \mathbb{N}$, this module evaluates each homothety fiber zeta function $Z_{\mathcal{C}}(s)$ as a rational Laurent polynomial in $\mathbb{Q}[T; T^{-1}]$ evaluated at $q^{-s}$ divided by $\prod_i (1 - q^{-f_i s})$, proves the local finite Tate Fourier functional equation pairing $\mathcal{C}$ with $\mathcal{C}^\vee$, and sums over the finite set $\mathcal{H}(\Lambda)$ to obtain the global Laurent functional equation for $\zeta_{\Lambda, \Lambda^{\vee_\ell}}(s)$ under standard Lean axioms.

**Main declarations**

- `LaurentPolynomial.shiftScale`, `LaurentPolynomial.shiftScale_def`, `LaurentPolynomial.eval₂_shiftScale`, `LaurentPolynomial.eq_of_eval₂_pow_inv`: polynomial shifting/scaling, complex evaluation, and uniqueness of rational Laurent polynomials in $\mathbb{Q}[T; T^{-1}]$.
- `EtaleOrder.homothetyFiberZeta`: partial Dirichlet series over finite-index $\Lambda$-submodules of $\Lambda^{\vee_\ell}$ in a fixed homothety class $\mathcal{C}$.
- `EtaleOrder.exists_homothetyFiber_laurent_and_dual_eq`: absolute convergence, Laurent polynomial evaluation, and local Fourier functional equation linking $\mathcal{C}$ and $\mathcal{C}^\vee$.
- `EtaleOrder.exists_submoduleZeta_laurent_and_functional_eq`: global absolute convergence, Laurent polynomial rationality, and functional equation for $\zeta_{\Lambda, \Lambda^{\vee_\ell}}(s)$.

**Literature-linked results**

- *theorem, exact match* — Proves Bushnell-Reiner Laurent polynomiality and local Fourier functional equations relating homothety-fiber and full submodule zeta functions to their duals under s ↦ 1 - s. (2 declarations; Bushnell & Reiner 1980; Solomon 1977)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Solomon 1977](https://doi.org/10.1016/0001-8708(77)90044-5), *Zeta functions and integral representation theory*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*


### Relative Lattice Indices and Homothety Classes of Order Lattices

`PaperLib.RingTheory.EtaleOrder.LatticeHomothety` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/LatticeHomothety.lean) · 34 public theorems · 11 definitions · 1,245 lines

For a nonarchimedean local field $K$ with valuation ring $\mathcal{O}_K$ and residue cardinality $q = |\kappa_K|$, and a finite family $(L_i)_{i \in \iota}$ of local field extensions of $K$ with compatible valuations, this module develops the signed relative index exponent $e(M, N) \in \mathbb{Z}$ for full $\mathcal{O}_K$-lattices (including Chasles additivity, $K$-automorphism invariance, bilinear-form duality, and the unit-scaling valuation law in $\prod_i L_i$), proves in arbitrary characteristic that finite-index $\Lambda$-submodules of $\Lambda$-lattices are full $\Lambda$-lattices and that $\mathcal{H}(\Lambda)$ has finitely many $(\prod_i L_i)^\times$- homothety classes, and establishes involutive duality and $(M^{\vee_\ell} \cap L^\times) / \Gamma_M$ orbit parametrization on each homothety fiber.

**Main declarations**

- `EtaleOrder.sublatticeExp`, `EtaleOrder.relLatticeExp`, `EtaleOrder.relLatticeExp_add`, `EtaleOrder.relLatticeExp_dualSubmodule`, `EtaleOrder.relLatticeExp_self_unit_smul`: signed relative lattice index exponent and its Chasles, duality, and unit-valuation laws.
- `EtaleOrder.OrderLattice`, `EtaleOrder.HomothetyClass`, `EtaleOrder.finite_homothetyClass`: $\Lambda$-lattices in $\prod_i L_i$, unit homothety classes, and finiteness of $\mathcal{H}(\Lambda)$.
- `EtaleOrder.dualOrderLattice`, `EtaleOrder.dualHomothetyEquiv`, `EtaleOrder.exists_rep_dualOrderLattice_le_prodIntegerOrder`: involutive $\ell$-duality on $\Lambda$-lattices and homothety classes and integral-dual representative selection.
- `EtaleOrder.submoduleToOrderLattice`, `EtaleOrder.homothetyFiberEquiv`, `EtaleOrder.natCard_quotient_homothetyFiberEquiv`: bijection between $(M^{\vee_\ell} \cap L^\times) / \Gamma_M$ and finite-index $\Lambda$-submodules of $\Lambda^{\vee_\ell}$ in $[M]$, with explicit $q$-power index formula.

**Literature-linked results**

- *theorem, exact match* — Proves duality antisymmetry of relative lattice index exponents, finiteness of unit-homothety classes of Λ-lattices over a local field, and index formulas on homothety fibers. (3 declarations; Bushnell & Reiner 1980; Reiner 2003)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*; [Solomon 1977](https://doi.org/10.1016/0001-8708(77)90044-5), *Zeta functions and integral representation theory*


### Monogenic Self-Duality and Conductor Scaling in Local Étale Products

`PaperLib.RingTheory.EtaleOrder.MonogenicDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/MonogenicDuality.lean) · 13 public theorems · 3 definitions · 698 lines

For a nonarchimedean local field $K$ with valuation ring $\mathcal{O}_K$ and residue cardinality $q = |\kappa_K|$, and a nonempty finite family $(L_i)_{i \in \iota}$ of local field extensions of $K$ with compatible valuations, this module constructs the power bases and top-coordinate linear functional $\lambda$ of any monogenic order $\Lambda = \mathcal{O}_K[\Delta] \subseteq \mathcal{O}_L$ spanning $\prod_i L_i$, proves self-duality $\Lambda^{\vee_\lambda} = \Lambda$ and conductor duality $\mathcal{O}_L^{\vee_\lambda} = \mathfrak{f}(\Lambda, \mathcal{O}_L)$, derives the index equalities $[\Lambda : \mathfrak{f}] = [\mathcal{O}_L : \Lambda] = q^n$ and $[\mathcal{O}_L : \mathfrak{f}] = q^{2 n}$, and establishes rescaled conductor self-duality identifying $\zeta_{\Lambda, \check{\Lambda}}(s) = \zeta_\Lambda(s)$.

**Main declarations**

- `EtaleOrder.monogenicPowerBasisK`, `EtaleOrder.monogenicPowerBasisOrder`, `EtaleOrder.topPowerCoord`: $K$- and $\mathcal{O}_K$-power bases of $\mathcal{O}_K[\Delta]$ and the top power-basis coordinate functional $\lambda$.
- `EtaleOrder.nondegenerate_mulBilinForm_topPowerCoord`, `EtaleOrder.dualSubmodule_topPowerCoord_adjoin`, `EtaleOrder.dualSubmodule_topPowerCoord_prodIntegerOrder`: nondegeneracy of $(x, y) \mapsto \lambda(x y)$, self-duality of $\mathcal{O}_K[\Delta]$, and conductor duality of $\mathcal{O}_L$.
- `EtaleOrder.existsUnique_monogenic_index_pow`, `EtaleOrder.natCard_quotient_conductorSubmodule_eq_index`, `EtaleOrder.natCard_prodIntegerOrder_quotient_conductorSubmodule`: $q$-power and conductor index identities.
- `EtaleOrder.exists_unit_conductor_and_rescaled_self_dual`: principal conductor generator $c \in (\prod_i L_i)^\times \cap \mathcal{O}_L$, rescaled self-duality of $\mathcal{O}_L$ and each $\mathcal{O}_{L_i}$, and $\zeta_{\Lambda, \check{\Lambda}}(s) = \zeta_\Lambda(s)$.

**Literature-linked results**

- *theorem, exact match* — Proves Euler's self-duality of O_K[α] under the top-coordinate multiplication pairing, principal conductor generation of O_L / O_K[α], and Gorenstein self-duality of monogenic local orders. (3 declarations; Serre 1979; Neukirch 1999; Bushnell & Reiner 1980)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Serre 1979](https://doi.org/10.1007/978-1-4757-5673-9), *Local Fields*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*


### Rationality and Functional Equation of Monogenic Order Zeta Functions

`PaperLib.RingTheory.EtaleOrder.MonogenicZeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/MonogenicZeta.lean) · 21 public theorems · 5 definitions · 1,463 lines

For a nonarchimedean local field $K$ with valuation ring $\mathcal{O}_K$ and residue cardinality $q = |\kappa_K| \ge 2$, a nonempty finite family $(L_i)_{i \in \iota}$ of local field extensions of $K$ with compatible valuations and residue degrees $f_i = [\kappa_{L_i} : \kappa_K] \ge 1$, and a monogenic $\mathcal{O}_K$-order $\Lambda = \mathcal{O}_K[\Delta] \subseteq \mathcal{O}_L = \prod_{i \in \iota} \mathcal{O}_{L_i}$ spanning $\prod_{i \in \iota} L_i$ of index $[\mathcal{O}_L : \Lambda] = q^n$ ($n \in \mathbb{N}$), this module establishes Yun's rationality and functional equation theorem for the ideal-counting zeta function $\zeta_\Lambda(s)$ under standard Lean axioms:

1. **Product Euler denominator and completed zeta function** (`EtaleOrder.prodEulerDenom`, `EtaleOrder.completedIdealZeta`): $\Delta_{L/K}(s) = \prod_{i \in \iota} (1 - q^{-f_i s})$ and $\widehat{\zeta}_{\Lambda, n}(s) = q^{n s} \Delta_{L/K}(s) \zeta_\Lambda(s)$, with nonvanishing of $\Delta_{L/K}(s)$ on $\mathrm{Re}(s) > 0$.
2. **Integrality, uniqueness, degree, and reciprocal coefficient symmetry** (`EtaleOrder.existsUnique_monogenicZetaPoly`, `EtaleOrder.monogenicZetaPoly`, `EtaleOrder.monogenicZetaPoly_eval_zero`, `EtaleOrder.monogenicZetaPoly_natDegree`, `EtaleOrder.monogenicZetaPoly_coeff_symm`): absolute convergence of $\zeta_\Lambda(s)$ for $\mathrm{Re}(s) > 0$, existence and uniqueness of $P_\Lambda(X) \in \mathbb{Z}[X]$ satisfying $\Delta_{L/K}(s) \zeta_\Lambda(s) = P_\Lambda(q^{-s})$, constant term $P_\Lambda(0) = 1$, exact degree $\deg P_\Lambda = 2 n$, and $P_\Lambda^{(2 n - k)} q^k = P_\Lambda^{(k)} q^n$ for all $0 \le k \le 2 n$.
3. **Functional equations and triadic benchmarks** (`EtaleOrder.monogenicZetaPoly_functional_eq`, `EtaleOrder.monogenicZetaPoly_functional_eq_complex`, `EtaleOrder.completedIdealZeta_functional_eq`, `EtaleOrder.monogenicZetaPoly_maximal_padic_three`, `EtaleOrder.monogenicZetaPoly_splitTriadicOrder`): algebraic functional equation over any field $E$ with $q \ne 0$, complex meromorphic symmetry $q^{n s} P_\Lambda(q^{-s}) = q^{n (1 - s)} P_\Lambda(q^{-(1 - s)})$, critical-strip symmetry $\widehat{\zeta}_{\Lambda, n}(s) = \widehat{\zeta}_{\Lambda, n}(1 - s)$, and concrete evaluations on $\mathbb{Q}_3$ ($n = 0$) and $\mathbb{Z}_3[(3, 0)] \subseteq \mathbb{Q}_3 \times \mathbb{Q}_3$ ($n = 1$).

**Main declarations**

- `EtaleOrder.prodEulerDenom`, `EtaleOrder.prodEulerDenom_ne_zero`, `EtaleOrder.completedIdealZeta`: product Euler denominator and completed order zeta function.
- `EtaleOrder.summable_idealZeta_of_re_pos`, `EtaleOrder.existsUnique_monogenicZetaPoly`, `EtaleOrder.monogenicZetaPoly`, `EtaleOrder.monogenicZetaPoly_spec`: absolute convergence and unique integer zeta polynomial $P_\Lambda \in \mathbb{Z}[X]$.
- `EtaleOrder.monogenicZetaPoly_eval_zero`, `EtaleOrder.monogenicZetaPoly_natDegree`, `EtaleOrder.monogenicZetaPoly_coeff_symm`: $P_\Lambda(0) = 1$, $\deg P_\Lambda = 2 n$, and palindromic $q$-power coefficient symmetry.
- `EtaleOrder.monogenicZetaPoly_functional_eq`, `EtaleOrder.monogenicZetaPoly_functional_eq_complex`, `EtaleOrder.completedIdealZeta_functional_eq`: field, complex, and completed functional equations.
- `EtaleOrder.monogenicZetaPoly_maximal_padic_three`, `EtaleOrder.idealZeta_maximal_padic_three`, `EtaleOrder.splitTriadicOrder`, `EtaleOrder.natCard_quotient_splitTriadicOrder`, `EtaleOrder.monogenicZetaPoly_splitTriadicOrder`: triadic maximal and split order benchmarks.

**Literature-linked results**

- *theorem, exact match* — Proves Solomon rationality, degree bound 2 c_α, and the Gorenstein functional equation under s ↦ 1 - s for ideal zeta functions of monogenic local orders. (4 declarations; Bushnell & Reiner 1980; Solomon 1977)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*; [Solomon 1977](https://doi.org/10.1016/0001-8708(77)90044-5), *Zeta functions and integral representation theory*


### Submodule Zeta Functions, Product Integer Orders, and Lattice Quotient Duality

`PaperLib.RingTheory.EtaleOrder.ProductOrderDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/ProductOrderDuality.lean) · 33 public theorems · 12 definitions · 787 lines

For a nonarchimedean local field $K$ with valuation ring $\mathcal{O}_K$ and residue cardinality $q = |\kappa_K|$, and a finite family $(L_i)_{i \in \iota}$ of local field extensions of $K$ with compatible valuations, this module defines submodule- and ideal-counting zeta functions, constructs the maximal product integer order $\mathcal{O}_L = \prod_{i \in \iota} \mathcal{O}_{L_i}$ as the integral closure of $\mathcal{O}_K$ in $\prod_i L_i$, proves that every $\mathcal{O}_L$-stable full $\mathcal{O}_K$-lattice in $\prod_i L_i$ is generated by a unit $u \in (\prod_i L_i)^\times$, and establishes Smith-normal-form index duality $M_2^{\vee_B} / M_1^{\vee_B} \simeq_{\mathcal{O}_K} M_1 / M_2$ and unique $q$-power / module-length formulas for full $\mathcal{O}_K$-lattices.

**Main declarations**

- `Submodule.finiteIndexSubmodules`, `Submodule.submoduleZeta`, `Ideal.finiteIndexIdeals`, `Ideal.idealZeta`: finite-index submodule and ideal zeta functions and isomorphism invariance.
- `EtaleOrder.prodIntegerOrder`, `EtaleOrder.prodIntegerOrderEquiv`, `EtaleOrder.prodIntegerOrder_eq_integralClosure`, `EtaleOrder.exists_unit_smul_prodIntegerOrder_of_isLattice`: maximal order in $\prod_i L_i$, integral closure identity, and unit-generator theorem for $\mathcal{O}_L$-stable lattices.
- `LinearMap.rescaledLinearForm`, `Subalgebra.dualOrderSubmodule`: rescaled linear functionals and order-module duals extending `LinearMap.mulBilinForm` and `LinearMap.BilinForm.ringDualSubmodule`.
- `EtaleOrder.dualSubmoduleQuotientEquiv`, `EtaleOrder.natCard_quotient_dualSubmodule_eq`, `EtaleOrder.existsUnique_natCard_quotient_eq_pow_length`: invariant-factor quotient duality and unique $q$-power / $\mathcal{O}_K$-length characterization.

**Literature-linked results**

- *theorem, exact match* — Identifies the maximal order with ∏ O_{L_i}, equates self-submodule and ideal zeta functions, and proves index equality |N^* : M^*| = |M : N| under nondegenerate symmetric pairings. (3 declarations; Solomon 1977; Bushnell & Reiner 1980; Reiner 2003)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Solomon 1977](https://doi.org/10.1016/0001-8708(77)90044-5), *Zeta functions and integral representation theory*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*


### Primitive Quotient Additive Characters and Discrete Tate Fourier Duality

`PaperLib.RingTheory.EtaleOrder.TateFourier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/TateFourier.lean) · 7 public theorems · 1 definitions · 461 lines

For a nonarchimedean local field $F$ (and an extension $F / K$ with compatible valuations and residue degree $f = [\kappa_F : \kappa_K]$) at congruence depth $D \ge 1$, this module establishes Pontryagin existence and ideal-detection properties of primitive additive characters on $\mathcal{O}_F / \mathfrak{m}_F^D$ together with the discrete Fourier duality identity for the polynomial finite Tate kernel `EtaleOrder.finiteTateKernel`.

**Main declarations**

- `IsNonarchimedeanLocalField.IsPrimitiveQuotientAddChar`, `IsNonarchimedeanLocalField.exists_isPrimitiveQuotientAddChar`, `IsNonarchimedeanLocalField.IsPrimitiveQuotientAddChar.ideal_le_pow_iff`: primitive additive characters on $\mathcal{O}_F / \mathfrak{m}_F^D$, existence via Pontryagin duality, and ideal-containment characterization.
- `EtaleOrder.sum_aeval_finiteTateKernel_mul_addChar`: finite Tate Fourier identity on $\mathcal{O}_F / \mathfrak{m}_F^D$.
- `IsNonarchimedeanLocalField.exists_isPrimitiveQuotientAddChar_padic_three_one`, `IsNonarchimedeanLocalField.not_isPrimitiveQuotientAddChar_zero`: concrete triadic and non-primitivity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves existence of primitive additive characters on O_F / m_F^D, conductor/annihilator detection of ideal powers, and the discrete Tate Fourier transform identity for the finite Tate kernel. (3 declarations; Tate 1967; Bushnell & Reiner 1980)

**Sources**: [Tate 1967](https://openalex.org/W1574613873), *Fourier analysis in number fields and Hecke's zeta-functions*; [Bushnell & Reiner 1980](https://doi.org/10.1007/bf01159955), *Zeta functions of arithmetic orders and Solomon's conjectures*; [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*


### Weak Equivalence, Invertibility, and Local Unit-Multiplier Equivalence

`PaperLib.RingTheory.EtaleOrder.WeakEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/RingTheory/EtaleOrder/WeakEquivalence.lean) · 60 public theorems · 9 definitions · 728 lines

For $S$-submodules $I, J \subseteq A$ over commutative semirings $S$ and $A$ with $A$ an $S$-algebra, this module develops Dade–Taussky–Zassenhaus and Marseglia weak equivalence, invertibility over the ambient base and over the intrinsic multiplicator order, unit-multiplier equivalence, and local coincidence over a local multiplicator order:

1. **Weak equivalence, invertibility, and unit-multiplier equivalence**: the residual quotient predicates `Submodule.IsWeaklyEquivalent` ($1_A \in (I / J)(J / I)$), `Submodule.IsInvertibleInMultiplicator` ($1_A \in I \cdot ((I / I) / I)$), `Submodule.IsInvertibleFractionalIdeal` ($1_A \in I \cdot (1 / I)$), and global homothety `Submodule.IsUnitMulEquivalent` ($I = (S \cdot u) \cdot J$ for $u \in A^\times$).
2. **Algebraic properties and the weak equivalence class monoid**: equality of self-quotients $I / I = J / J$, left multiplicator orders `I.leftOrder = J.leftOrder`, additive multiplier rings over commutative rings, exact evaluation $(I / J) \cdot J = I$, congruence under submodule multiplication, the quotient commutative monoid `Submodule.WeakEquivClass`, characterizations of invertible elements and units in `Submodule.WeakEquivClass`, and nontrivial separation witnesses.
3. **Unit-multiplier equivalence, multiplicator unit criterion, and local coincidence**: canonical $S$-linear homothety equivalences `Submodule.mulUnitLinearEquiv` and `Submodule.mulUnitLinearEquivOfEq`, the multiplicator unit criterion in `I.leftOrder` (`Submodule.isUnitMulEquivalent_iff_exists_mul_isUnit_leftOrder`), and equivalence of weak equivalence with unit-multiplier equivalence whenever `I.leftOrder` is a local semiring (`Submodule.isWeaklyEquivalent_iff_isUnitMulEquivalent_of_isLocalRing`).

**Main declarations**

- `Submodule.IsWeaklyEquivalent`, `Submodule.IsInvertibleInMultiplicator`, `Submodule.IsInvertibleFractionalIdeal`, `Submodule.IsUnitMulEquivalent`: weak equivalence, multiplicator-order invertibility, fractional-ideal invertibility, and unit-multiplier equivalence of $S$-submodules.
- `Submodule.IsWeaklyEquivalent.leftOrder_eq`, `Submodule.IsWeaklyEquivalent.multiplierRing_eq`, `Submodule.IsWeaklyEquivalent.div_mul_eq`: invariance of left orders and multiplier rings and exact quotient evaluation under weak equivalence.
- `Submodule.WeakEquivClass`, `Submodule.instCommMonoidWeakEquivClass`, `Submodule.isUnit_weakEquivClass_mk_iff`: the commutative monoid $\mathcal{W}(S, A)$ of weak equivalence classes and characterization of its unit group.
- `Submodule.mulUnitLinearEquiv`, `Submodule.mulUnitLinearEquivOfEq`, `Submodule.isUnitMulEquivalent_iff_exists_mul_isUnit_leftOrder`: $S$-linear homothety isomorphisms and the multiplicator unit criterion in `I.leftOrder`.
- `Submodule.isWeaklyEquivalent_iff_isUnitMulEquivalent_of_isLocalRing`, `Submodule.IsWeaklyEquivalent.nonempty_linearEquiv_of_isLocalRing`: local coincidence of weak equivalence and unit-multiplier equivalence when `I.leftOrder` is local.

**Literature-linked results**

- *theorem, exact match* — Proves equality of multiplicator orders under weak equivalence and establishes that over a local ring weak equivalence coincides with unit-multiplier scaling and module isomorphism. (4 declarations; Dade, Taussky & Zassenhaus 1962; Marseglia 2019)

**Sources**: [Reiner 2003](https://doi.org/10.1093/oso/9780198526735.001.0001), *Maximal Orders*; [Dade, Taussky & Zassenhaus 1962](https://doi.org/10.1007/bf01438389), *On the theory of orders, in particular on the semigroup of ideal classes and genera of an order in an algebraic number field*; [Marseglia 2019](https://doi.org/10.1112/jlms.12294), *Computing the ideal class monoid of an order*


