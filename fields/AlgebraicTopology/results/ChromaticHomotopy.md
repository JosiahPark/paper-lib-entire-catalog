# Chromatic Homotopy

Area `PaperLib.AlgebraicTopology.ChromaticHomotopy` of DeepMind's PaperLib: 32 modules, 1,212 public theorems, 391 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdamsDenominator` | 56 | Adams Denominators, Kummer Integrality, and the Image of $J$ |
| `BalmerSupport` | 100 | Balmer Support Systems, Zero Loci, Unit Generation, and Principal Thick Subcategories |
| `BousfieldClass` | 69 | Bousfield Classes and the Bousfield Lattice |
| `BrauerCohomology/Bockstein` | 6 | Prime-Power Bockstein Lifting, Direct-Limit Vanishing, and Tate-Twist Helpers |
| `BrauerCohomology/CohomologicalDimension` | 21 | Galois $\ell$-Cohomological Dimension and Real / Separably Closed Norm Residue Specializations |
| `BrauerCohomology/MerkurjevSuslin` | 22 | Merkurjev's Theorem (1981) and the Merkurjev--Suslin Brauer $m$-Torsion Isomorphism (1982) |
| `BrownPeterson/HeightIdeal` | 16 | Height Ideals, Polynomial Quotients, Primality, and Regularity of $BP_*$ |
| `BrownPeterson/Landweber` | 6 | Landweber Exactness of $BP_*$ and $E(n)_*$ vs.\ Chromatic Height and Torsion of $K(n)_*$ |
| `CentralLocalization` | 68 | Graded Endomorphism Rings, Cone Nilpotence, and Balmer Prime Detection |
| `ChromaticNilpotence` | 78 | Chromatic Nilpotence and the Hopkins–Smith Thick Subcategory Theorem |
| `ChromaticPeriodicity/SelfMap` | 28 | Shifted Self-Map Calculus and Unconditional Cofiber Chromatic-Type Shift |
| `ChromaticTower/Fracture` | 38 | Nested Bousfield Localizations, Monochromatic Fibers, and Chromatic Fracture |
| `ChromaticTower/Localization` | 70 | Triangulated Bousfield Localizations and Smashing Localizations |
| `ChromaticTower/Witness` | 13 | Coordinate-Split Product Localizations and Chromatic Fracture Witnesses |
| `ComparisonMap` | 51 | Balmer Comparison Maps, Prime Ideal Separation, and Local Open Immersions |
| `DiscAutomorphism` | 49 | Disc Automorphism and Smooth Pseudoisotopy Groups |
| `DiscAutomorphismConnectivity` | 6 | Disc Automorphism Base Connectivity, Nontriviality, and Anti-Collapse Witnesses |
| `GradedHomotopyRing` | 19 | $\mathbb{Z}$-Graded Commutative Homotopy Rings and Homogeneous Powers |
| `HopfAlgebroid/Basic` | 49 | Commutative Hopf Algebroids, Corepresented Groupoids, and Quotient Hopf Algebroids |
| `HopfAlgebroid/InvariantIdeal` | 73 | Invariant Ideals of the Coordinate-Change Hopf Algebroid |
| `HopfAlgebroid/Landweber` | 18 | Landweber Filtrations, Higher `Tor` Vanishing, and Landweber's Exact Functor Theorem |
| `HopfAlgebroid/Lazard` | 24 | The Lazard Hopf Algebroid, Invariant Height Ideals, and Additive Translation |
| `LubinTateElliptic/LoopMonomial` | 29 | Unordered Configuration Orbits and Exterior-Truncated-Polynomial Loop Monomials |
| `LubinTateElliptic/RavenelMultiplicity` | 32 | Tamaki Triple-Loop Monomials, Serre Weight Pairs, and Ravenel Loop Multiplicity |
| `MilnorKMod/TateUntwisting` | 12 | Tate Untwisting and Cyclotomic Extension Degree Coprimality (under standard Lean axioms) |
| `NormResidue` | 50 | Norm Residue Isomorphism Theorem (Bloch–Kato Conjecture) and the Galois Symbol |
| `QuillenSuslin/Sharpness` | 22 | Quillen–Suslin Sharpness Obstructions |
| `RetractiveWhitehead` | 20 | Retractive Spaces, Algebraic Whitehead Groups, and Borel Rational $K(\mathbb{Z})$ Ranks |
| `SubalgebraComparison` | 35 | Homogeneous Subalgebra Comparison Maps, Graded Nakayama, and Cohomological Stratification |
| `SubalgebraWitnesses` | 7 | Concrete Witnesses and Sharpness Counterexamples for Subalgebra Comparison Maps |
| `ThickIdeal` | 96 | Tensor-Triangulated Categories, Balmer's Prime Spectrum, and Chromatic Type |
| `WittenStringSeries` | 29 | Rational String Pontryagin Ring, Formal Witten Series, and Analytic Eisenstein Bridge |

### Adams Denominators, Kummer Integrality, and the Image of $J$

`PaperLib.AlgebraicTopology.ChromaticHomotopy.AdamsDenominator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/AdamsDenominator.lean) · 56 public theorems · 10 definitions · 1,124 lines

Flags: 2 formalization caveats

This module develops Adams eigen-subgroups and difference endomorphisms on pre-$\lambda$-rings and Adams $\lambda$-rings, constructs the sphere-tangent Adams $\lambda$-ring on `DualNumber ℤ` ($K^0(S^2)$), proves prime-local and global greatest-common-divisor valuation formulas for $m^{2k} - 1$, and establishes Adams--Kummer $p$-integrality of $(m^{2k} - 1) B_{2k} / (2k)$ and Adams's unconditional denominator identity $\mathrm{den}(B_{2k} / (4k)) = M_k$:

1. **Adams eigen-subgroups, difference operators, and the sphere-tangent $K^0(S^2)$ model**: `PreLambdaRing.adamsEigenAddSubgroup` ($E_w^\psi(R)$) and `PreLambdaRing.adamsDiffAddHom` ($\Delta_{m, w}^\psi = \psi^m - m^w \mathrm{id}$) satisfy $1 \in E_0^\psi(R)$, $E_u^\psi(R) \cdot E_v^\psi(R) \subseteq E_{u + v}^\psi(R)$, $E_w^\psi(R) = \bigcap_{m \ge 1} \ker(\Delta_{m, w}^\psi)$, and $\Delta_{m, w}^\psi \circ \Delta_{\ell, w}^\psi = \Delta_{\ell, w}^\psi \circ \Delta_{m, w}^\psi$ in any `IsAdamsLambdaRing`. `SphereTangentK0` (ring-isomorphic to `DualNumber ℤ`) carries $\lambda_t(a + b\varepsilon) = (1 + t)^a \bigl(1 + \frac{t}{1 + t} b\varepsilon\bigr)$, forming a nontrivial `IsAdamsLambdaRing` with $\psi^m(a + b\varepsilon) = a + m b\varepsilon$ ($m \ge 1$), $E_0^\psi = \mathbb{Z} \cdot 1$, $E_1^\psi = \mathbb{Z} \cdot \varepsilon \ne \{0\}$, and $E_w^\psi = \{0\}$ for $w \ge 2$.
2. **Prime-local Adams $J$-exponents and Hensel--Euler divisibility**: `AlgebraicTopology.adamsLocalExp` ($e_p(k)$) and `AlgebraicTopology.adamsDenom` ($M_k$) satisfy $e_p(k) \le v_p(m^{2k} - 1)$ for $k \ge 1$ and $m \ge 2$ coprime to $p$, attain equality at $m = 5$ ($p = 2$) and lifted cyclic generators ($p > 2$), and divide $m^{2k} - 1$ globally when $\gcd(m, M_k) = 1$.
3. **Adams--Kummer $p$-integrality and Bernoulli denominators**: modular permutation of $\{0, \dots, p^r - 1\}$, Faulhaber's formula, and von Staudt--Clausen yield $p$-integrality of $(m^{2k} - 1) B_{2k} / (2k)$ for $\gcd(m, p) = 1$, $p$-integrality of $B_{2k} / (2k)$ and $B_{2k} / (4k)$ for primes with $(p - 1) \nmid 2k$, $v_p(\mathrm{den}(B_{2k} / (4k))) = e_p(k)$, $\mathrm{den}(B_{2k} / (4k)) = M_k$ for all $k \ge 1$, and $M_1 = 24$, $M_2 = 240$, $M_3 = 504$, $M_4 = 480$, $M_5 = 264$, $M_6 = 65520$.

**Main declarations**

- `PreLambdaRing.adamsEigenAddSubgroup`, `PreLambdaRing.adamsDiffAddHom`, `PreLambdaRing.one_mem_adamsEigenAddSubgroup_zero`, `PreLambdaRing.mul_mem_adamsEigenAddSubgroup`, `PreLambdaRing.adamsEigenAddSubgroup_eq_iInf_ker`, `PreLambdaRing.adamsDiffAddHom_comp_comm`
- `AlgebraicTopology.SphereTangentK0`, `AlgebraicTopology.SphereTangentK0.toDualNumber`, `AlgebraicTopology.SphereTangentK0.eps`, `AlgebraicTopology.SphereTangentK0.instPreLambdaRing`, `AlgebraicTopology.SphereTangentK0.instIsAdamsLambdaRing`, `AlgebraicTopology.SphereTangentK0.adamsOp_apply`, `AlgebraicTopology.SphereTangentK0.adamsEigenAddSubgroup_zero`, `AlgebraicTopology.SphereTangentK0.adamsEigenAddSubgroup_one`, `AlgebraicTopology.SphereTangentK0.adamsEigenAddSubgroup_eq_bot_of_two_le`
- `AlgebraicTopology.adamsLocalExp`, `AlgebraicTopology.adamsDenom`, `AlgebraicTopology.padicValNat_adamsDenom`, `AlgebraicTopology.adamsLocalExp_le_padicValNat_pow_sub_one`, `AlgebraicTopology.pow_adamsLocalExp_dvd_pow_sub_one`, `AlgebraicTopology.int_pow_adamsLocalExp_dvd_pow_sub_one`, `AlgebraicTopology.exists_coprime_padicValNat_pow_sub_one_eq_adamsLocalExp`, `AlgebraicTopology.adamsDenom_dvd_pow_sub_one`, `AlgebraicTopology.int_adamsDenom_dvd_pow_sub_one`
- `AlgebraicTopology.not_dvd_den_pow_sub_one_mul_bernoulli_div_two_mul`, `AlgebraicTopology.not_dvd_den_bernoulli_div_two_mul_of_not_dvd`, `AlgebraicTopology.not_dvd_den_bernoulli_div_four_mul_of_odd_of_not_dvd`, `AlgebraicTopology.padicValNat_den_bernoulli_div_four_mul`, `AlgebraicTopology.den_bernoulli_div_four_mul_eq_adamsDenom`, `AlgebraicTopology.adamsDenom_one`, `AlgebraicTopology.adamsDenom_two`, `AlgebraicTopology.adamsDenom_three`, `AlgebraicTopology.adamsDenom_four`, `AlgebraicTopology.adamsDenom_five`, `AlgebraicTopology.adamsDenom_six`

**Literature-linked results**

- *theorem, close match* — Definitions of Adams psi^m eigen-subgroups, commuting Adams difference endomorphisms, the dual-number sphere-tangent lambda-ring K^0(S^2), prime-local J-exponents, and global Adams denominators M_k. (5 declarations; Adams 1965; Adams 1966; Atiyah & Tall 1969)
- *theorem, close match* — Multiplicative grading and kernel characterization of Adams eigen-subgroups, commutativity of Adams difference operators, and eigen-decomposition of K^0(S^2). (5 declarations; Adams 1965; Atiyah & Tall 1969)
- *theorem, exact match* — Hensel-Euler 2-adic/p-adic divisibility of m^{2k} - 1, Kummer integrality of (m^{2k} - 1) B_{2k} / (2k), and Adams's identity den(B_{2k} / (4k)) = M_k for the order of the image of J. (9 declarations; Adams 1966; Ravenel 2003)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Adams 1965](https://doi.org/10.1016/0040-9383(65)90040-6), *On the groups J(X)—II*; [Adams 1966](https://doi.org/10.1016/0040-9383(66)90004-8), *On the groups J(X)—IV*; [Atiyah & Tall 1969](https://doi.org/10.1016/0040-9383(69)90015-9), *Group representations, λ-rings and the J-homomorphism*


### Balmer Support Systems, Zero Loci, Unit Generation, and Principal Thick Subcategories

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BalmerSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BalmerSupport.lean) · 100 public theorems · 12 definitions · 1,007 lines

Reusable Layer 3 extensions to `PaperLib.AlgebraicTopology.ChromaticHomotopy.ThickIdeal` and `PaperLib.AlgebraicTopology.HigherKTheoryChromatic.ThickSubcategory.Basic`:

1. **Closed subsets and support ideals (`BalmerSpectrum.zeroLocus`, `idealOfSubset`, `openKernel`)**: zero loci $Z(\mathcal{F})$ of object families, exact characterization of closed subsets of `BalmerSpectrum C` as zero loci, radical thick tensor-ideals `idealOfSubset Z = {X | balmerSupport X ⊆ Z}`, and open-set kernels `openKernel U`.
2. **Prop-valued support systems and terminal universality (`IsBalmerSupport`)**: axiomatic support assignments $\sigma : C \to \mathcal{P}(X)$ on a pretriangulated monoidal category, invariance under isomorphisms, arbitrary `ℤ`-shifts, retracts, and triangle rotations, and Balmer's terminal universality theorem constructing a unique continuous map `hσ.toBalmerSpectrum : C(X, BalmerSpectrum C)` pulling back `balmerSupport` to `σ`.
3. **Unit-generation tensor-thick theorem**: preimages of a thick subcategory `Q` along `tensorRight Y` and `tensorLeft Y` are thick; whenever `𝟙_ C` thick-generates `C`, every thick subcategory is a thick tensor-ideal.
4. **Principal thick subcategories (`ObjectProperty.principalThick`, `Triangulated.PrincipalThickSubcategory`)**: singly generated thick subcategories with `SetLike`, `PartialOrder`, `OrderBot`, biproduct `SemilatticeSup`, and order embedding into `Triangulated.ThickSubcategory C`.
5. **Concrete `[Nontrivial]` witnesses**: unit thick-generation and thick-equals-tensor-ideal classification on `PeriodicVectorCat K` (specialized to `ℚ`), positive and negative `IsBalmerSupport` witnesses, and a strict chain `⊥ < ofObj (𝟙_, 0) < ⊤` with incomparability in `PrincipalThickSubcategory (PeriodicVectorCat ℚ × PeriodicVectorCat ℚ)`.

**Main declarations**

- `CategoryTheory.BalmerSpectrum.zeroLocus`, `CategoryTheory.BalmerSpectrum.isClosed_iff_eq_zeroLocus`, `CategoryTheory.BalmerSpectrum.idealOfSubset`, `CategoryTheory.BalmerSpectrum.openKernel`.
- `CategoryTheory.IsBalmerSupport`, `CategoryTheory.IsBalmerSupport.idealAt`, `CategoryTheory.IsBalmerSupport.toBalmerSpectrum`, `CategoryTheory.IsBalmerSupport.existsUnique_continuousMap_preimage_balmerSupport`.
- `CategoryTheory.ObjectProperty.isThickTensorIdeal_of_isThick_of_thickClosure_unit_eq_top`, `CategoryTheory.ObjectProperty.isThickTensorIdeal_iff_isThick_of_thickClosure_unit_eq_top`.
- `CategoryTheory.ObjectProperty.principalThick`, `CategoryTheory.Triangulated.PrincipalThickSubcategory`, `CategoryTheory.Triangulated.PrincipalThickSubcategory.toThickSubcategory`.
- `CategoryTheory.PeriodicVectorCat.principalThick_unit_eq_top`, `CategoryTheory.PeriodicVectorCat.isThickTensorIdeal_iff_isThick`, `CategoryTheory.PeriodicVectorCat.not_isBalmerSupport_const_univ_ratProd`, `CategoryTheory.PeriodicVectorCat.bot_lt_ofObj_unit_zero_ratProd`, `CategoryTheory.PeriodicVectorCat.ofObj_unit_zero_lt_top_ratProd`.

**Literature-linked results**

- *theorem, exact match* — Definitions of Balmer zero loci, subset-supported radical thick tensor-ideals, axiomatic Balmer support systems, universal classifying maps into BalmerSpectrum, and principal thick subcategories. (7 declarations; Balmer 2005; Stevenson 2013; Hovey, Palmieri & Strickland 1997)
- *theorem, exact match* — Characterization of closed subsets of Balmer's prime spectrum as zero loci, Balmer's terminal universality theorem for support data, and equivalence of thick subcategories and thick tensor-ideals under unit generation. (5 declarations; Balmer 2005; Balmer 2010; Hovey, Palmieri & Strickland 1997)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*; [Stevenson 2013](https://doi.org/10.1515/crelle-2012-0025), *Support theory via actions of tensor triangulated categories*; [Balmer 2010](https://doi.org/10.2140/agt.2010.10.1521), *Spectra, spectra, spectra – Tensor triangular spectra versus Zariski spectra of endomorphism rings*


### Bousfield Classes and the Bousfield Lattice

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BousfieldClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BousfieldClass.lean) · 69 public theorems · 13 definitions · 920 lines

Given a monoidal category `C`, each object `E : C` cuts out its homological tensor-acyclicity class `CategoryTheory.tensorAcyclic E : ObjectProperty C` (`fun X ↦ IsZero (E ⊗ X)`). Comparing acyclicity classes by reverse inclusion defines `BousfieldLE E F` and `BousfieldEquiv E F`, whose quotient `CategoryTheory.BousfieldClass C` embeds order-reversingly via `acyclic` into `ObjectProperty C`.

**Main declarations**

- `CategoryTheory.tensorAcyclic`, `CategoryTheory.BousfieldLE`, `CategoryTheory.BousfieldEquiv`, `CategoryTheory.bousfieldSetoid`, `CategoryTheory.BousfieldClass`.
- `CategoryTheory.BousfieldClass.mk`, `CategoryTheory.BousfieldClass.acyclic`, `CategoryTheory.BousfieldClass.tensor`, `CategoryTheory.BousfieldClass.distribLatticeOfRadical`.
- `CategoryTheory.tensorAcyclic_self_tensor_le_of_hasRightDual`, `CategoryTheory.BousfieldClass.orthogonal_idempotents_of_unit_distTriang`, `CategoryTheory.BousfieldClass.sup_eq_top_of_unit_distTriang`, `CategoryTheory.BousfieldClass.four_element_boolean_prod`.

**Literature-linked results**

- *theorem, exact match* — Definitions of tensor-acyclicity classes, Bousfield dominance and equivalence, the poset of Bousfield classes, tensor product of Bousfield classes, and distributive lattice structure. (7 declarations; Bousfield 1979; Bousfield 1979; Hovey, Palmieri & Strickland 1997)
- *theorem, close match* — Coproduct joins, tensor idempotence of dualizable objects, Boolean complements induced by unit triangles, and non-idempotent Bousfield classes in ModuleCat Z. (6 declarations; Bousfield 1979; Hovey, Palmieri & Strickland 1997)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Bousfield 1979](https://doi.org/10.1007/bf02566281), *The Boolean algebra of spectra*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*


### Prime-Power Bockstein Lifting, Direct-Limit Vanishing, and Tate-Twist Helpers

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BrauerCohomology.Bockstein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BrauerCohomology/Bockstein.lean) · 6 public theorems · 4 definitions · 483 lines

Under standard Lean axioms, algebraic and cohomological infrastructure supporting the norm residue cohomological dimension theorems in `BrauerCohomology.CohomologicalDimension`:

1. **Milnor $K$-theory Bockstein and direct-limit vanishing**: prime-power vanishing $K_n^{\mathrm{M}}(R)/\ell = 0 \implies K_n^{\mathrm{M}}(R)/\ell^r = 0$ (`subsingleton_milnorKGroupMod_pow_of_subsingleton`) and direct-limit vanishing across intermediate fields of $F^{\mathrm{s}}/F$ (`subsingleton_milnorKGroupMod_of_forall_finiteDimensional`).
2. **Tate-twist cardinality and $\ell$-primary structure**: abstract $\mathbb{Z}/m\mathbb{Z}$-linear identification $\mu_m^{\otimes j} \simeq \mathbb{Z}/m\mathbb{Z}$ (`tateTwistLinearEquivZMod`), cardinality $|\mu_m^{\otimes j}| = m$ (`natCard_tateTwist`), and $\ell$-primary additive group structure (`isAddPGroup_tateTwist_pow`).
3. **Prime-power Tate-twist cohomology Bockstein lifting**: downward $\ell$-adic filtration induction via long exact sequences proving $H_{\mathrm{cont}}^q(G_F, \mu_\ell^{\otimes j}) = 0 \implies H_{\mathrm{cont}}^q(G_F, \mu_{\ell^r}^{\otimes j}) = 0$ for every $r \in \mathbb{N}$ (`subsingleton_continuousCohomology_tateTwist_pow_of_subsingleton_prime`).

**Main definitions**

- All public declarations live in `namespace PaperLib.MilnorKTheory`:
- `tateTwistLinearEquivZMod`: underlying $\mathbb{Z}/m\mathbb{Z}$-linear isomorphism $\mu_m^{\otimes j} \simeq \mathbb{Z}/m\mathbb{Z}$ when $m$ is invertible in $F$.

**Main results**

- `subsingleton_milnorKGroupMod_pow_of_subsingleton`: prime-power Bockstein vanishing $K_n^{\mathrm{M}}(R)/\ell = 0 \implies K_n^{\mathrm{M}}(R)/\ell^r = 0$.
- `subsingleton_milnorKGroupMod_of_forall_finiteDimensional`: direct-limit vanishing across finite separable subextensions.
- `natCard_tateTwist`, `natCard_tateTwist_of_ne_zero`, `isAddPGroup_tateTwist_pow`: cardinality and $\ell$-primary torsion structure of Tate twists.
- `subsingleton_continuousCohomology_tateTwist_pow_of_subsingleton_prime`: prime-power Bockstein lifting for continuous Galois cohomology of Tate twists.

**Literature-linked results**

- *theorem, close match* — Prime-power Bockstein induction for mod-l^r Milnor K-theory and continuous Galois cohomology of Tate twists, together with direct-limit vanishing over finite separable subextensions. (5 declarations; Gille & Szamuely 2006; Serre 1997; Milnor 1970)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*


### Galois $\ell$-Cohomological Dimension and Real / Separably Closed Norm Residue Specializations

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BrauerCohomology.CohomologicalDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BrauerCohomology/CohomologicalDimension.lean) · 21 public theorems · 2 definitions · 575 lines

Flags: 23 results depend on megatheorems

Building on `BrauerCohomology.MerkurjevSuslin`, `BrauerCohomology.Bockstein`, and `MilnorKMod`, this module establishes the cohomological-dimension and real/separably closed corollaries of the Voevodsky--Rost norm residue isomorphism theorem (`MilnorKTheory.norm_residue_bijective`):

1. **Milnor $K$-theory vanishing, cyclotomic descent, and Galois $\ell$-cohomological dimension**: equivalence of $K_n^{\mathrm{M}}(F)/m = 0$, $m$-divisibility of $K_n^{\mathrm{M}}(F)$, and $H_{\mathrm{cont}}^n(G_F, \mu_m^{\otimes n}) = 0$; degree-raising and prime-power Bockstein vanishing; arbitrary-weight Tate untwisting and cyclotomic descent without assuming $\zeta_\ell \in F$; and the exact characterization of $\mathrm{cd}_\ell(G_F) \le d$ via vanishing of $K_{d+1}^{\mathrm{M}}(L)/\ell$ across finite separable extensions $L/F$ (or on the fixed field of a Sylow pro-$\ell$ subgroup).
2. **Real and separably closed norm residue specializations**: vanishing of $H_{\mathrm{cont}}^n(G_{\mathbb{R}}, \mu_m^{\otimes n})$ for odd $m$, explicit isomorphism $H_{\mathrm{cont}}^n(G_{\mathbb{R}}, \mu_m^{\otimes n}) \simeq_+ \mathbb{Z}/2\mathbb{Z}$ for even $m \ge 1$ and $n \ge 1$, vanishing over separably closed fields, and the real Brauer $2$-torsion isomorphism $\mathrm{Br}(\mathbb{R})[2] \simeq_+ \mathbb{Z}/2\mathbb{Z}$.

**Main definitions**

- All declarations live in `namespace PaperLib.MilnorKTheory` and carry `@[megatheorem_corollary]`:
- `continuousCohomologyRealTateTwistAddEquivZMod2`, `brauerTwoTorsionRealAddEquivZMod2`.

**Main results**

- Vanishing and $\mathrm{cd}_\ell$: `subsingleton_milnorKGroupMod_iff_subsingleton_continuousCohomology`, `divisible_milnorKGroup_iff_subsingleton_continuousCohomology`, `subsingleton_continuousCohomology_tateTwist_of_subsingleton_milnorKGroupMod_le`, `subsingleton_continuousCohomology_tateTwist_pow_of_subsingleton_milnorKGroupMod`, `subsingleton_tateTwist_cohom_any_weight_of_milnorKGroupMod`, `subsingleton_cohomFp_of_subsingleton_milnorKGroupMod_of_primitiveRoot`, `subsingleton_cohomFp_of_subsingleton_milnorKGroupMod_adjoin_primitiveRoot`, `subsingleton_tateTwist_cohom_of_milnorKGroupMod_adjoin_primitiveRoot`, `subsingleton_tateTwist_pow_cohom_of_milnorKGroupMod_adjoin_primitiveRoot`, `subsingleton_milnorKGroupMod_of_cohomologicalDimensionAt_le`, `cohomologicalDimensionAt_le_of_subsingleton_milnorKGroupMod_fixedField`, `cohomologicalDimensionAt_le_of_forall_finite_milnorKGroupMod`, `cohomologicalDimensionAt_le_iff_forall_finite_milnorKGroupMod`.
- Real & separably closed specializations: `subsingleton_continuousCohomology_real_tateTwist_of_odd`, `continuousCohomologyRealTateTwistAddEquivZMod2_galoisSymbolUnmod`, `continuousCohomologyRealTateTwistAddEquivZMod2_galoisSymbolUnmod_neg_one`, `nontrivial_continuousCohomology_real_tateTwist_of_even`, `subsingleton_continuousCohomology_tateTwist_of_isSepClosed`, `brauerGroup_twoTorsion_real_eq_quaternionSubgroup`, `brauerTwoTorsionRealAddEquivZMod2_quaternionClass`, `brauerTwoTorsionRealAddEquivZMod2_quaternionClass_neg_one`.

**Literature-linked results**

- *theorem, close match* — Equivalence of mod-m Milnor K-group vanishing, m-divisibility, and Galois cohomology vanishing, Milnor K-theoretic criterion for cd_l(G_F) &lt;= d, and real/separably closed Brauer and Galois cohomology specializations. (6 declarations; Voevodsky 2011; Voevodsky 2003; Serre 1997; Gille & Szamuely 2006)

**Sources**: [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Voevodsky 2011](https://doi.org/10.4007/annals.2011.174.1.11), *On motivic cohomology with Z/l-coefficients*; [Voevodsky 2003](https://doi.org/10.1007/s10240-003-0010-6), *Motivic cohomology with Z/2-coefficients*


### Merkurjev's Theorem (1981) and the Merkurjev--Suslin Brauer $m$-Torsion Isomorphism (1982)

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BrauerCohomology.MerkurjevSuslin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BrauerCohomology/MerkurjevSuslin.lean) · 22 public theorems · 4 definitions · 468 lines

Flags: 26 results depend on megatheorems

This module derives the degree-$2$ Brauer-group corollaries of the Voevodsky--Rost norm residue isomorphism theorem (`MilnorKTheory.norm_residue_bijective`) on canonical `Mathlib`, `TauCeti`, and `PaperLib` carriers:

1. **Merkurjev's theorem (1981)**: for any field $F$ with `Invertible (2 : F)`, canonical additive and multiplicative isomorphisms $K_2^{\mathrm{M}}(F)/2 \simeq \mathrm{Br}(F)[2]$ sending $\{a, b\} \bmod 2$ to the quaternion Brauer class `TauCeti.BrauerGroup.quaternionClass a b` (and `Algebra.cyclicSymbolBrauer`), proving that the $2$-torsion subgroup of $\mathrm{Br}(F)$ is generated by quaternion algebra classes (`quaternionSubgroup_eq_twoTorsion`) and translating mod-$2$ Milnor symbol vanishing to norm-equation solvability, ternary quadratic form isotropy, and quaternion algebra splitting/isomorphism.
2. **Merkurjev--Suslin Brauer $m$-torsion isomorphism (1982)**: for any field $F$, $m \ne 0$ invertible in $F$, and a primitive $m$-th root of unity $\zeta \in F$, canonical isomorphisms $K_2^{\mathrm{M}}(F)/m \simeq \mathrm{Br}(F)[m]$ sending $\{a, b\} \bmod m$ to `TauCeti.ClassFieldTheory.kummerBrauerClass ζ hζ a b`, showing that every $m$-torsion Brauer class in `TauCeti.ClassFieldTheory.Br F` is a sum of Kummer symbol classes.

**Main definitions**

- All declarations live in `namespace PaperLib.MilnorKTheory`:
- Merkurjev (1981): `merkurjevBrauerTwoTorsionAddEquiv`, `merkurjevBrauerTwoTorsionMulEquiv`.
- Merkurjev--Suslin Brauer $m$-torsion (1982): `merkurjevSuslinBrauerAddEquiv`, `merkurjevSuslinBrauerMulEquiv`.

**Main results**

- Merkurjev (1981): `merkurjevBrauerTwoTorsionAddEquiv_apply`, `merkurjevBrauerTwoTorsionMulEquiv_apply`, `merkurjevBrauerTwoTorsionMulEquiv_symm_apply`, `merkurjevBrauerTwoTorsionAddEquiv_symbol₂_eq_ofMul`, `merkurjevBrauerTwoTorsionAddEquiv_symbol₂`, `coe_merkurjevBrauerTwoTorsionMulEquiv_symbol₂`, `merkurjevBrauerTwoTorsionAddEquiv_symbol₂_eq_cyclicSymbolBrauer`, `quaternionSubgroup_eq_twoTorsion`, `mem_quaternionSubgroup_iff_mem_twoTorsion`, `toMilnorKGroupMod_two_symbol₂_eq_zero_iff_quaternionClass_eq_one`, `toMilnorKGroupMod_two_symbol₂_eq_zero_iff_exists_eq_sq_sub_mul_sq`, `toMilnorKGroupMod_two_symbol₂_eq_zero_iff_not_anisotropic`, `toMilnorKGroupMod_two_symbol₂_eq_zero_iff_algEquiv_matrix`, `toMilnorKGroupMod_two_symbol₂_eq_iff_algEquiv`.
- Merkurjev--Suslin Brauer $m$-torsion (1982): `merkurjevSuslinBrauerAddEquiv_apply`, `merkurjevSuslinBrauerMulEquiv_apply`, `merkurjevSuslinBrauerMulEquiv_symm_apply`, `brauerGroupEquivBr_merkurjevSuslinBrauerAddEquiv_symbol₂`, `toMilnorKGroupMod_symbol₂_eq_zero_iff_kummerBrauerClass_eq_zero`, `kummerBrauerClass_closure_eq_torsion`, `mem_kummerBrauerClass_closure_iff`, `kummerBrauerClass_closure_eq_h2MuToBr_range`.

**Literature-linked results**

- *theorem, exact match* — Generation of Br(F)[2] by quaternion algebras, norm-form and ternary quadratic isotropy characterizations of mod-2 Milnor symbol vanishing, and generation of Br(F)[m] by cyclic Kummer symbol algebras. (6 declarations; Merkurjev & Suslin 1983; Voevodsky 2003; Gille & Szamuely 2006)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Merkurjev & Suslin 1983](https://doi.org/10.1070/im1983v021n02abeh001793), *K-cohomology of Severi-Brauer varieties and the norm residue homomorphism*; [Voevodsky 2003](https://doi.org/10.1007/s10240-003-0010-6), *Motivic cohomology with Z/2-coefficients*


### Height Ideals, Polynomial Quotients, Primality, and Regularity of $BP_*$

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BrownPeterson.HeightIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BrownPeterson/HeightIdeal.lean) · 16 public theorems · 3 definitions · 517 lines

Building on `PaperLib.AlgebraicTopology.HigherKTheoryChromatic.BrownPeterson.Basic`, this module establishes the modulo-$I_{p, k}^{\mathrm{gen}}$ congruence $[X^{p^k}]([p]_{F_{BP}}(X)) \equiv (1 - p^{p^k - 1}) v_k \pmod{I_{p, k}^{\mathrm{gen}}}$, identifies the Landweber height ideals $I_n(F_{BP}, p) = I_{p, n}^{\mathrm{gen}}$ for all $n \in \mathbb{N}$, constructs the polynomial quotient isomorphisms $BP_* / I_n(F_{BP}, p) \cong \mathbb{F}_p[v_j : j \ge n]$, and deduces primality, strict monotonicity, and regularity of both the chromatic generator sequence and the Landweber sequence on $BP_*$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.BrownPeterson.mvPolyIntLocalQuotSpanEquiv`: polynomial quotient isomorphism $\mathbb{Z}_{(p)}[X_j : j \in \sigma] / (p, \{X_j : \neg P(j)\}) \cong \mathbb{F}_p[X_j : P(j)]$.
- `PaperLib.BrownPeterson.brownPetersonQuotientHeightIdealEquiv`: quotient isomorphism $BP_* / I_n(F_{BP}, p) \cong \mathbb{F}_p[v_j : j \ge n]$ for $n \ge 1$.
- `PaperLib.BrownPeterson.brownPetersonGenSequence`: chromatic generator sequence $[p, v_1, \dots, v_{n-1}]$ in $BP_*$.

**Main results**

- `PaperLib.BrownPeterson.coeff_pow_nsmulSeries_brownPetersonFormalGroup_sub_mem_genIdeal`, `PaperLib.BrownPeterson.isUnit_one_sub_prime_pow_brownPeterson`, `PaperLib.BrownPeterson.heightIdeal_brownPetersonFormalGroup_eq_genIdeal`: Landweber height-ideal congruence and identification $I_n(F_{BP}, p) = I_{p, n}^{\mathrm{gen}}$.
- `PaperLib.BrownPeterson.isPrime_heightIdeal_brownPetersonFormalGroup`, `PaperLib.BrownPeterson.heightIdeal_brownPetersonFormalGroup_ne_top`, `PaperLib.BrownPeterson.X_notMem_heightIdeal_brownPetersonFormalGroup`, `PaperLib.BrownPeterson.coeff_pow_nsmulSeries_notMem_heightIdeal_brownPetersonFormalGroup`, `PaperLib.BrownPeterson.heightIdeal_brownPetersonFormalGroup_strictMono`: primality, non-membership, and strict monotonicity of $BP_*$ height ideals.
- `PaperLib.BrownPeterson.isRegular_brownPetersonGenSequence`, `PaperLib.BrownPeterson.isRegular_landweberSequence_brownPetersonFormalGroup`: regularity of the chromatic generator sequence and Landweber sequence on $BP_*$.

**Literature-linked results**

- *theorem, exact match* — p-series congruence modulo I_{p,k}^{gen}, equality of Landweber height ideals with generator ideals, primality and strict monotonicity of I_n, and regularity of (p, v_1, ..., v_{n-1}) on BP_*. (6 declarations; Landweber 1975; Landweber 1976; Quillen 1969; Ravenel 2003)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Brown & Peterson 1966](https://doi.org/10.1016/0040-9383(66)90015-2), *A spectrum whose Zp cohomology is the algebra of reduced pth powers*; [Landweber 1975](https://doi.org/10.1215/s0012-7094-75-04247-7), *Invariant regular ideals in Brown-Peterson homology*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*


### Landweber Exactness of $BP_*$ and $E(n)_*$ vs.\ Chromatic Height and Torsion of $K(n)_*$

`PaperLib.AlgebraicTopology.ChromaticHomotopy.BrownPeterson.Landweber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/BrownPeterson/Landweber.lean) · 6 public theorems · 1 definitions · 370 lines

Building on `PaperLib.AlgebraicTopology.ChromaticHomotopy.BrownPeterson.HeightIdeal`, this module proves Landweber exactness of both $BP_*$ and the Johnson–Wilson algebras $E(n)_*$ across all primes $\ell$, computes the $[p]$-series coefficients and exact chromatic height $n$ of $F_{K(n)}$ over $\mathbb{F}_p(v_n)$, and proves that $K(n)_*$ fails Landweber exactness at $\ell = p$, $k = 0$. All results are proved unconditionally under standard Lean axioms.

**Main results**

- `PaperLib.BrownPeterson.isLandweberExact_brownPetersonFormalGroup`: Landweber exactness of $BP_*$ across all primes.
- `PaperLib.BrownPeterson.isLandweberExact_johnsonWilsonFormalGroup`: Landweber exactness of Johnson–Wilson $E(n)_*$ across all primes.
- `PaperLib.BrownPeterson.coeff_nsmulSeries_moravaKFormalGroup_of_lt`, `PaperLib.BrownPeterson.coeff_pow_nsmulSeries_moravaKFormalGroup`, `PaperLib.BrownPeterson.height_moravaKRatFuncFormalGroup`, `PaperLib.BrownPeterson.not_isLandweberExact_moravaKFormalGroup`: $[p]$-series coefficients, exact chromatic height $n$ over $\mathbb{F}_p(v_n)$, and non-Landweber-exactness of $K(n)_*$.

**Literature-linked results**

- *theorem, exact match* — Landweber exactness of the universal `BP_*` and Johnson–Wilson `E(n)_*` formal group laws (`p, v_1, …, v_n` regular), exact height `n` of Morava `K(n)` over `𝔽_p(v_n)`, and failure of Landweber exactness for `K(n)_*`. (6 declarations; Landweber 1976; Ravenel 2003; Johnson & Wilson 1975)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Hazewinkel 2012](https://doi.org/10.1090/chel/375), *Formal Groups and Applications*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*; [Johnson & Wilson 1975](https://doi.org/10.1007/bf01214408), *BP operations and Morava's extraordinaryK-theories*


### Graded Endomorphism Rings, Cone Nilpotence, and Balmer Prime Detection

`PaperLib.AlgebraicTopology.ChromaticHomotopy.CentralLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/CentralLocalization.lean) · 68 public theorems · 21 definitions · 1,474 lines

Categorical and graded-ring foundations for central localization and comparison maps on Balmer's prime spectrum of a symmetric tensor-triangulated category:

1. **Shifted graded endomorphism rings** (`EndGradedPiece`, `EndGradedRing`, `NatEndGradedPiece`, `NatEndGradedRing`, `natEndGradedRingInclusion`): `ℤ`- and `ℕ`-graded endomorphism rings of `𝟙_ C` under shift composition, with injective `ℕ ↪ ℤ` inclusion.
2. **Braided twisted section rings** (`TwistedSectionPiece`, `TwistedSectionRing`, `TwistedSectionRing.map`): graded commutative section rings attached to lax monoidal/braided functors `τ : Discrete (Multiplicative M) ⥤ C`, with covariant functoriality.
3. **Graded polynomial models on `PeriodicVectorCat K`**: graded commutativity and graded ring isomorphisms `natEndGradedRingEquivPolynomial` (`≃+* K[X]`) and `endGradedRingEquivLaurentPolynomial` (`≃+* LaurentPolynomial K`).
4. **Mapping-cone calculus and Balmer prime detection** (`coneObj`, `balmerSupportCone`, `balmerOpenCone`, `IsBifunctorialTensorShift`, `sq_tensor_cone_eq_zero`, `balmerOpenCone_tensor`, `balmerOpenCone_add_subset`, `balmerPrimeSectionSubgroup`).
5. **Concrete `[Nontrivial]` witnesses**: explicit evaluation on `PeriodicVectorCat ℚ`, prime separation on `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`, and sharpness of `IsBifunctorialTensorShift`.

**Public declarations** (extracted from source; the module docstring lists none)

`EndGradedPiece`, `NatEndGradedPiece`, `EndGradedRing`, `NatEndGradedRing`, `natEndGradedRingInclusion`, `natEndGradedRingInclusion_injective`, `TwistedSectionPiece`, `TwistedSectionRing`, `map`, `map_id`, `map_comp`, `unitEndEquiv`, `natEndGradedRingEquivPolynomial`, `endGradedRingEquivLaurentPolynomial`, `coneObj`, `coneIn`, `coneOut`, `coneTriangle`, `coneObj_iso_of_arrow_iso`, `coneObj_iso_of_distTriang`, `coneObj_neg_iso`, `isZero_coneObj_of_isIso`, `coneObj_zero_iso`, `balmerSupportCone`, `balmerOpenCone`, `isOpen_balmerOpenCone`, `isClosed_balmerSupportCone`, `balmerOpenCone_eq_balmerOpen_of_distTriang`, `balmerOpenCone_of_arrow_iso`, `balmerOpenCone_neg`, `balmerOpenCone_of_isIso`, `balmerOpenCone_zero`, `balmerOpenCone_comp_superset`, `balmerOpenCone_map`, `IsBifunctorialTensorShift`, `sectionTensor`, `end_eq_scalar_of_invertible`, `braiding_self_eq_scalar_of_invertible`, `balmerOpenCone_subset_balmerOpen_of_whiskerRight_eq_zero`, `sq_tensor_cone_eq_zero` …

**Literature-linked results**

- *theorem, exact match* — Definitions of shifted graded unit endomorphism rings, braided twisted section rings, mapping cones of central sections, cone Balmer supports, and prime section subgroups. (9 declarations; Balmer 2010; Balmer 2005)
- *theorem, exact match* — Graded commutativity, square-zero nilpotence of central-section mapping cones, and multiplicative/additive identities for basic open cone loci in Balmer's spectrum. (6 declarations; Balmer 2010; Balmer 2005)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Balmer 2010](https://doi.org/10.2140/agt.2010.10.1521), *Spectra, spectra, spectra – Tensor triangular spectra versus Zariski spectra of endomorphism rings*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*


### Chromatic Nilpotence and the Hopkins–Smith Thick Subcategory Theorem

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ChromaticNilpotence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ChromaticNilpotence.lean) · 78 public theorems · 29 definitions · 1,267 lines

Flags: **1 megatheorem** (stated, not proved) · 16 results depend on megatheorems

Chromatic homotopy foundations on `TauCeti.SymmetricSpectrum` under standard Lean axioms (zero object and morphisms, stable homotopy localization, stable nullhomotopy, contractibility, derived homology acyclicity, smash powers, smash nilpotence, sphere suspensions, mapping cones, stable thick subcategories, finite spectra, and prime thick smash ideals), base-case and hypothesis-sharpness witnesses under standard Lean axioms, and the atomic megatheorem `hopkins_smith_thick_subcategory` with its `@[megatheorem_corollary]` consequences.

**Megatheorems (literature results taken as axioms)**

- `hopkins_smith_thick_subcategory` — Hopkins–Smith Thick Subcategory Theorem [Hopkins & Smith 1998; Devinatz, Hopkins & Smith 1988]

**Main definitions**

- `PaperLib.SymmetricSpectrum.{stableHoCategory, stableHoFunctor, IsStablyNullhomotopic, IsStablyContractible, IsHomologyAcyclic, smashPowObj, smashPowMap, smashPowUnitIso, IsSmashNilpotent, sphereSuspension, sphereSuspensionZeroIso, StablyEquivalent, coneObj, coneInl, mappingCone, IsStableThick, IsFiniteSpectrum, IsPrimeThickSmashIdeal, IsHopkinsSmithTower}`: chromatic homotopy foundations on `TauCeti.SymmetricSpectrum`.
- `PaperLib.SymmetricSpectrum.chromaticTower`: the unique Hopkins–Smith chromatic tower at a prime `p`.

**Main results**

- `PaperLib.SymmetricSpectrum.{isZero_initial, isZero_tensor_right, isStablyNullhomotopic_iff_of_cofibrant, isStablyNullhomotopic_of_cylinderHomotopy, isHomologyAcyclic_zero, isStableThick_sInf, eq_of_isHopkinsSmithTower}`: categorical, homotopical, and uniqueness foundations under standard Lean axioms.
- `PaperLib.SymmetricSpectrum.{isSmashNilpotent_of_isStablyNullhomotopic, isSmashNilpotent_zero, isSmashNilpotent_of_smashSquare_null, not_isStablyContractible_unit, not_isSmashNilpotent_id_unit, not_isStablyContractible_eilenbergMacLane, not_isHomologyAcyclic_eilenbergMacLane_unit, thick_eq_top_of_mem_unit, ratAcyclic_lt_finiteSpectrum, not_isStableThick_bot, not_isPrimeThickSmashIdeal_isFiniteSpectrum, not_isHopkinsSmithTower_const_isFiniteSpectrum}`, `PaperLib.HomotopyCategory.{not_le_prodFst_prodSnd_rat, not_le_prodSnd_prodFst_rat}`: base-case, non-vacuity, and sharpness witnesses under standard Lean axioms.
- `PaperLib.SymmetricSpectrum.{hopkins_smith_thick_subcategory, existsUnique_chromaticTower_of_prime, isHopkinsSmithTower_chromaticTower, chromaticTower_zero, chromaticTower_one, iInf_chromaticTower, isStableThick_chromaticTower, chromaticTower_le_isFiniteSpectrum, chromaticTower_succ_lt, isPrimeThickSmashIdeal_chromaticTower, isPrimeThickSmashIdeal_modP_acyclic, chromaticTower_exhaust, chromatic_thick_total_order, existsUnique_chromaticType_of_not_modP_acyclic, chromaticType_sphere_eq_zero, isPrimeThickSmashIdeal_of_proper_above_modP_acyclic}`: the Hopkins–Smith Thick Subcategory Theorem and its corollaries.

**Literature-linked results**

- *theorem, exact match* — Hopkins–Smith Thick Subcategory Theorem (1998, Theorem 7; building on Devinatz–Hopkins–Smith 1988), asserting existence of the strictly descending chromatic tower of prime thick smash ideals exhausting the `p`-local thick subcategories of finite symmetric spectra at each prime `p`. (1 declaration; Hopkins & Smith 1998; Devinatz, Hopkins & Smith 1988)
- *theorem, close match* — Basic smash-nilpotence and stable-equivalence properties in `SymmetricSpectrum`, total ordering of non-zero proper `p`-local thick subcategories, primality of every chromatic layer `𝒞_{p, n}`, and uniqueness of chromatic type. (85 declarations; Hovey, Shipley & Smith 1999; Hopkins & Smith 1998; Devinatz, Hopkins & Smith 1988; Ravenel 1992)

**Sources**: [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical algebra*; [Hirschhorn 2009](https://doi.org/10.1090/surv/099), *Model Categories and Their Localizations*; [Hopkins & Smith 1998](https://doi.org/10.2307/120991), *Nilpotence and Stable Homotopy Theory II*; [Devinatz, Hopkins & Smith 1988](https://doi.org/10.2307/1971440), *Nilpotence and Stable Homotopy Theory I*; [Hovey, Shipley & Smith 1999](https://doi.org/10.1090/s0894-0347-99-00320-3), *Symmetric spectra*


### Shifted Self-Map Calculus and Unconditional Cofiber Chromatic-Type Shift

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ChromaticPeriodicity.SelfMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ChromaticPeriodicity/SelfMap.lean) · 28 public theorems · 6 definitions · 620 lines

This module develops shifted self-map iteration, asymptotic equality, Bousfield equivalences, chromatic acyclicity filtrations, and the unconditional cofiber chromatic-type shift theorem in `CategoryTheory`, all proved unconditionally under standard Lean axioms, together with positive and negative `[Nontrivial]` witnesses on `PeriodicVectorCat ℚ` and its binary product:

- `PaperLib.CategoryTheory.shiftedSelfMapIter` (additive and multiplicative laws), `PaperLib.CategoryTheory.IsNilpotentSelfMap`, and the equivalence relation `PaperLib.CategoryTheory.AreAsymptoticallyEqualSelfMaps` (refl, symm, trans, nilpotence invariance).
- `PaperLib.CategoryTheory.bousfieldEquivalence`, `PaperLib.CategoryTheory.chromaticAcyclicFiltration`, and the unconditional cofiber chromatic-type shift theorem `PaperLib.CategoryTheory.isChromaticType_cofiber_of_selfMap`.
- Positive and negative `[Nontrivial]` witnesses on `PeriodicVectorCat ℚ` and `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`.

**Main definitions**

- `PaperLib.CategoryTheory.shiftedSelfMapIter`: `r`-fold shifted iterate `X⟦r * d⟧ ⟶ X` of a degree-`d` self-map `f : X⟦d⟧ ⟶ X`.
- `PaperLib.CategoryTheory.IsNilpotentSelfMap`: predicate asserting that some positive shifted iterate `shiftedSelfMapIter f r` vanishes.
- `PaperLib.CategoryTheory.AreAsymptoticallyEqualSelfMaps`: equivalence relation identifying shifted self-maps whose positive iterates agree along `i * d₁ = j * d₂`.
- `PaperLib.CategoryTheory.bousfieldEquivalence`: morphism property of `E`-equivalences (`IsIso (E ◁ f)`).
- `PaperLib.CategoryTheory.chromaticAcyclicFiltration`: descending filtration `ℱ_K(n) = {X | ∀ m < n, tensorAcyclic (K m) X}`.

**Main results**

- `PaperLib.CategoryTheory.shiftedSelfMapIter_one`, `PaperLib.CategoryTheory.shiftedSelfMapIter_add`, `PaperLib.CategoryTheory.shiftedSelfMapIter_eqToHom`, `PaperLib.CategoryTheory.shiftedSelfMapIter_mul`: unit, additive, reindexing, and multiplicative composition laws for shifted iterates.
- `PaperLib.CategoryTheory.isNilpotentSelfMap_zero`, `PaperLib.CategoryTheory.AreAsymptoticallyEqualSelfMaps.refl`, `PaperLib.CategoryTheory.AreAsymptoticallyEqualSelfMaps.symm`, `PaperLib.CategoryTheory.AreAsymptoticallyEqualSelfMaps.trans`, `PaperLib.CategoryTheory.IsNilpotentSelfMap.iff_of_areAsymptoticallyEqual`: equivalence relation laws and nilpotence invariance under asymptotic equality.
- `PaperLib.CategoryTheory.isIso_whiskerLeft_shiftedSelfMapIter`, `PaperLib.CategoryTheory.not_bousfieldEquivalence_of_whiskerLeft_iter_eq_zero`, `PaperLib.CategoryTheory.bousfieldEquivalence_iff_tensorAcyclic_cone`, `PaperLib.CategoryTheory.instIsTriangulatedChromaticAcyclicFiltration`, `PaperLib.CategoryTheory.chromaticAcyclicFiltration_cofiber_succ`, `PaperLib.CategoryTheory.isChromaticType_cofiber_of_selfMap`: Bousfield-equivalence permanence, triangulated filtration stages, and unconditional cofiber chromatic-type shift.
- `PaperLib.CategoryTheory.areAsymptoticallyEqualSelfMaps_neg_id_id_periodicVectorCat`, `PaperLib.CategoryTheory.not_areAsymptoticallyEqualSelfMaps_proj_periodicVectorCat`, `PaperLib.CategoryTheory.isChromaticType_cofiber_prod_periodicVectorCat`, `PaperLib.CategoryTheory.not_isNilpotentSelfMap_id_periodicVectorCat`: concrete positive and negative witnesses on `PeriodicVectorCat ℚ` and `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`.

**Sources**: [Devinatz, Hopkins & Smith 1988](https://doi.org/10.2307/1971440), *Nilpotence and Stable Homotopy Theory I*; [Hopkins & Smith 1998](https://doi.org/10.2307/120991), *Nilpotence and Stable Homotopy Theory II*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Nested Bousfield Localizations, Monochromatic Fibers, and Chromatic Fracture

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ChromaticTower.Fracture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ChromaticTower/Fracture.lean) · 38 public theorems · 16 definitions · 615 lines

Nested triangulated Bousfield localization towers, monochromatic fibers, the octahedral Mayer–Vietoris chromatic fracture distinguished triangle, and finite chromatic towers on pretriangulated and triangulated categories:

1. Transition transformations `transitionNatTrans` (`transitionMap`), `MonochromaticFiber`, and the canonical monochromatic functor `monochromaticFunctor L₁ L₀ = L₁.loc ⋙ L₀.coloc`.
2. Nested localization coherence (`locCompLocIsoOfLE`, `locCompLocIsoOfLE'`), monochromaticity and idempotence of monochromatic fibers (`canonicalMonochromaticFiber`, `isoMonochromaticFunctor`, `monochromaticFunctorIdemIso`), and the octahedral Mayer–Vietoris chromatic fracture triangle (`fractureMap`, `monochromaticIsoColocAux`, `chromatic_fracture_distinguished`).
3. Cocycle transition laws and asymmetric Hom-orthogonality of monochromatic layers for `ℕ`-indexed and finite `Fin (m + 1)`-indexed chromatic towers.

**Main declarations**

- `CategoryTheory.BousfieldLocalization.transitionMap`, `CategoryTheory.BousfieldLocalization.transitionNatTrans`, `CategoryTheory.BousfieldLocalization.monochromaticFunctor`, `CategoryTheory.MonochromaticFiber`.
- `CategoryTheory.BousfieldLocalization.locCompLocIsoOfLE`, `CategoryTheory.BousfieldLocalization.locCompLocIsoOfLE'`, `CategoryTheory.BousfieldLocalization.canonicalMonochromaticFiber`, `CategoryTheory.MonochromaticFiber.isoMonochromaticFunctor`, `CategoryTheory.BousfieldLocalization.monochromaticFunctorIdemIso`, `CategoryTheory.BousfieldLocalization.fractureMap`, `CategoryTheory.BousfieldLocalization.monochromaticIsoColocAux`, `CategoryTheory.BousfieldLocalization.chromatic_fracture_distinguished`.
- `CategoryTheory.BousfieldLocalization.towerTransition`, `CategoryTheory.BousfieldLocalization.towerMonochromatic_orthogonal`, `CategoryTheory.BousfieldLocalization.finTowerTransition`, `CategoryTheory.BousfieldLocalization.finTowerMonochromatic_orthogonal`.

**Literature-linked results**

- *theorem, close match* — Definitions of nested localization transition maps, monochromatic fiber functors M_n = C_{n-1} L_n, fracture morphisms, and chromatic tower transitions. (7 declarations; Hovey, Palmieri & Strickland 1997; Ravenel 1992)
- *theorem, close match* — Idempotence and lower-localization vanishing of monochromatic fibers, the octahedral Mayer-Vietoris chromatic fracture distinguished triangle, and asymmetric Hom-orthogonality of monochromatic layers. (6 declarations; Hovey, Palmieri & Strickland 1997; Ravenel 1992; Bousfield 1979)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*


### Triangulated Bousfield Localizations and Smashing Localizations

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ChromaticTower.Localization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ChromaticTower/Localization.lean) · 70 public theorems · 26 definitions · 767 lines

Objectwise and functorial triangulated Bousfield localizations, universal Hom-bijections, idempotence, Verdier quotient equivalences, and smashing tensor decompositions on pretriangulated and triangulated categories:

1. `BousfieldLocalizationSeq`, `BousfieldLocalization`, and `BousfieldLocalization.IsSmashing`.
2. Universal Hom-bijections into `P.rightOrthogonal` and out of `P`, unique functoriality and canonical triangle isomorphism of localization sequences, acyclicity and locality criteria, idempotence of `(coloc, loc)`, adjoint lifts `locLift ⊣ P.rightOrthogonal.ι` and `P.ι ⊣ colocLift` inducing `Additive`, `CommShift ℤ`, and `Functor.IsTriangulated`, Verdier quotient equivalence `P.rightOrthogonal.FullSubcategory ≌ D`, and smashing tensor decompositions with Boolean `BousfieldClass` complements.

**Main declarations**

- `CategoryTheory.BousfieldLocalizationSeq`, `CategoryTheory.BousfieldLocalization`, `CategoryTheory.BousfieldLocalization.IsSmashing`.
- `CategoryTheory.BousfieldLocalizationSeq.homEquivOfRightOrthogonal`, `CategoryTheory.BousfieldLocalizationSeq.homEquivOfMem`, `CategoryTheory.BousfieldLocalizationSeq.uniqueTriangleIso`.
- `CategoryTheory.BousfieldLocalization.locAdj`, `CategoryTheory.BousfieldLocalization.colocAdj`, `CategoryTheory.BousfieldLocalization.verdierEquivalence`, `CategoryTheory.BousfieldLocalization.smashingLocIso`, `CategoryTheory.BousfieldLocalization.smashingColocIso`.

**Literature-linked results**

- *theorem, exact match* — Definitions of colocalization-localization distinguished triangles, functorial Bousfield localizations, smashing localizations, localization/colocalization adjunctions, and Verdier quotient equivalences. (7 declarations; Bousfield 1979; Neeman 2001; Hovey, Palmieri & Strickland 1997)
- *theorem, exact match* — Uniqueness and functoriality of Bousfield localization triangles, equivalence of the local subcategory with the Verdier quotient, and tensor-unit characterization and Boolean Bousfield idempotence of smashing localizations. (6 declarations; Bousfield 1979; Neeman 2001; Hovey, Palmieri & Strickland 1997)

**Sources**: [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bousfield 1979](https://doi.org/10.1016/0040-9383(79)90018-1), *The localization of spectra with respect to homology*


### Coordinate-Split Product Localizations and Chromatic Fracture Witnesses

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ChromaticTower.Witness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ChromaticTower/Witness.lean) · 13 public theorems · 8 definitions · 311 lines

Coordinate-split triangulated Bousfield localizations on binary and triple products of pretriangulated categories together with concrete `[Nontrivial]` positive and negative witnesses on products of `PeriodicVectorCat ℚ`:

1. Binary coordinate-projection localization `prodFstLocalization` killing `prodFstZeroIdeal`, positive smashing instance `instIsSmashingProdFstLocalization` under componentwise monoidal structures, and negative smashing witness `not_isSmashing_prodFstLocalization_coprod` under `monoidalOfHasFiniteCoproducts`.
2. Triple coordinate-projection ideals (`tripleZeroIdealZero`, `tripleZeroIdealAux`, `tripleZeroIdealOne`) and localizations (`tripleLocalizationZero`, `tripleLocalizationOne`, `tripleLocalizationAux`) satisfying the chromatic fracture intersection and orthogonality hypotheses, with vanishing compositions and explicit monochromatic layer computation.
3. Concrete `[Nontrivial]` non-vanishing (`periodicTripleMonochromatic_not_isZero`) and vanishing (`periodicTripleMonochromatic_isZero`) witnesses on `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`.

**Main declarations**

- `CategoryTheory.prod_triangle_distinguished`, `CategoryTheory.prodFstZeroIdeal`, `CategoryTheory.prodFstLocalization`, `CategoryTheory.instIsSmashingProdFstLocalization`, `CategoryTheory.not_isSmashing_prodFstLocalization_coprod`.
- `CategoryTheory.tripleZeroIdealZero`, `CategoryTheory.tripleZeroIdealAux`, `CategoryTheory.tripleZeroIdealOne`, `CategoryTheory.tripleZeroIdealOne_eq_inf`, `CategoryTheory.tripleZeroIdealOne_le_zero`, `CategoryTheory.tripleZeroIdealZero_rightOrthogonal_le_aux`.
- `CategoryTheory.tripleLocalizationZero`, `CategoryTheory.tripleLocalizationOne`, `CategoryTheory.tripleLocalizationAux`, `CategoryTheory.isZero_tripleAux_tripleZero`, `CategoryTheory.isZero_tripleZero_tripleAux`, `CategoryTheory.tripleMonochromatic_obj`, `CategoryTheory.not_isZero_tripleMonochromatic_of_not_isZero`, `CategoryTheory.periodicTripleMonochromatic_not_isZero`, `CategoryTheory.periodicTripleMonochromatic_isZero`.

**Literature-linked results**

- *theorem, narrower than source* — Coordinate-split thick ideals and Bousfield localization functors on binary and triple products of pretriangulated categories. (5 declarations; Hovey, Palmieri & Strickland 1997; Neeman 2001)
- *theorem, narrower than source* — Componentwise distinguished triangles, non-smashing localization witness under coproduct monoidal structure, and concrete monochromatic layer computations on products of PeriodicVectorCat Q. (6 declarations; Hovey, Palmieri & Strickland 1997; Neeman 2001)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*


### Balmer Comparison Maps, Prime Ideal Separation, and Local Open Immersions

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ComparisonMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ComparisonMap.lean) · 51 public theorems · 12 definitions · 1,248 lines

Multigraded Balmer comparison maps from `BalmerSpectrum C` to `HomogeneousSpectrum` of braided twisted section rings, functoriality and twist-zero localization lifts, Balmer's prime ideal separation theorem, concrete `[Nontrivial]` witnesses and sharpness counterexamples, and topological homeomorphism promotion / local-to-global open immersion criteria.

**Main declarations**

- `CategoryTheory.twistedSectionGrading`, `CategoryTheory.instGradedRingTwistedSectionGrading`, `CategoryTheory.TwistedSectionRing.mapNatTrans`, `CategoryTheory.TwistedSectionRing.mapIso`, `CategoryTheory.TwistedSectionRing.reindex`, `CategoryTheory.constUnitFunctor`.
- `CategoryTheory.BalmerSpectrum.comparisonIdeal`, `CategoryTheory.BalmerSpectrum.comparisonMap`, `CategoryTheory.BalmerSpectrum.comparisonMapOfHom`, `CategoryTheory.BalmerSpectrum.comap_twistedSectionRingMap_comp_comparisonMap`, `CategoryTheory.BalmerSpectrum.comap_twistedSectionRingMapIso_comp_comparisonMap`, `CategoryTheory.BalmerSpectrum.comap_twistedSectionRingReindex_comp_comparisonMap`, `CategoryTheory.BalmerSpectrum.comparisonMapProd`, `CategoryTheory.BalmerSpectrum.twistZeroComparisonMap`.
- `CategoryTheory.BalmerSpectrum.exists_le_disjoint_of_tensorClosed`, `CategoryTheory.BalmerSpectrum.exists_le_of_ne_top`, `CategoryTheory.ObjectProperty.isRadicalTensorIdeal_eq_iInf_primes`.
- `CategoryTheory.PeriodicVectorCat.comparisonMap_fstZeroPrime_ne_sndZeroPrime_ratProd`, `CategoryTheory.PeriodicVectorCat.comparisonMap_bijective_int_rat`, `CategoryTheory.PeriodicVectorCat.not_surjective_comparisonMap_nat_rat`, `CategoryTheory.PeriodicVectorCat.not_isPrime_comparisonIdeal_zmod2_rat`.
- `Topology.homeomorphOfComp`, `Topology.homeomorphOfCompRight`, `Topology.isOpenEmbedding_of_openCover`.

**Literature-linked results**

- *theorem, exact match* — Definitions of internal grading on braided twisted section rings and Balmer's homogeneous prime comparison ideal and continuous comparison maps. (6 declarations; Balmer 2010; Balmer 2005)
- *theorem, exact match* — Primality and continuity of Balmer's comparison map, naturality under tensor-triangulated functors, Krull-Balmer prime separation of radical tensor-ideals, and local-to-global open embedding criterion. (6 declarations; Balmer 2010; Balmer 2005)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Balmer 2010](https://doi.org/10.2140/agt.2010.10.1521), *Spectra, spectra, spectra – Tensor triangular spectra versus Zariski spectra of endomorphism rings*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*


### Disc Automorphism and Smooth Pseudoisotopy Groups

`PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscAutomorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/DiscAutomorphism.lean) · 49 public theorems · 31 definitions · 1,477 lines

Develops the boundary-fixing topological homeomorphism group $\mathrm{Homeo}_\partial(D^d)$ (`DiscBoundaryHomeomorph d`), the boundary-fixing smooth diffeomorphism group $\mathrm{Diff}_\partial(D^d)$ (`DiscBoundaryDiffeomorph d`), and the collared smooth pseudoisotopy (concordance) group $\mathcal{C}(D^d)$ (`DiscPseudoisotopy d`) over $\mathbb{R}^d$ and $\mathbb{R}^{d+1}$, together with their Fr\'echet $C^\infty$ compact-open jet topologies, joint jet-evaluation continuity, locally uniform and compact-uniform jet convergence characterizations, the weak Whitney $C^\infty$ embedding of $\mathrm{Diff}_\partial(D^d)$, the continuous forgetful homomorphism $\mathrm{Diff}_\partial(D^d) \to \mathrm{Homeo}_\partial(D^d)$, the continuous top-face restriction homomorphism $\partial_1 \colon \mathcal{C}(D^d) \to \mathrm{Diff}_\partial(D^d)$, Alexander's trick (`DiscBoundaryHomeomorph.instContractibleSpace`), and explicit nontrivial smooth elements and loops for $d \ge 2$.

**Main definitions**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscBoundaryHomeomorph`: Boundary-fixing homeomorphisms of $\mathbb{R}^d$ with the bidirectional compact-open topology and `toFixingSubgroupEquiv` identifying it with Mathlib's `fixingSubgroup`.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscBoundaryDiffeomorph`: Boundary-fixing $C^\infty$ diffeomorphisms of $\mathbb{R}^d$ with the compact-open $C^\infty$-jet topology and forgetful homomorphism `toHomeomorphHom`.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscPseudoisotopy`: Collared smooth pseudoisotopies of $\mathbb{R}^{d+1}$ with the compact-open $C^\infty$-jet topology and top-face restriction homomorphism `pseudoisotopyTopFaceHom`.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.radialRotation`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.radialConcordance`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.radialConcordanceLoop`: Explicit smooth radial rotations and concordances in dimension $d \ge 2$ proving nontriviality and providing a nonconstant loop in $\mathcal{C}(D^d)$.

**Main results**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscBoundaryHomeomorph.instContractibleSpace`: Constructive compact-open proof of Alexander's trick for `DiscBoundaryHomeomorph d`.
- `DiscBoundaryDiffeomorph.continuous_eval_jet`, `DiscBoundaryDiffeomorph.tendsto_iff_tendstoLocallyUniformly`, `DiscBoundaryDiffeomorph.tendsto_iff_tendstoUniformlyOn_compact`, `DiscBoundaryDiffeomorph.isEmbedding_toContMDiffMapPair`, `DiscBoundaryDiffeomorph.continuous_toHomeomorphHom`: Compact-open jet continuity, Whitney $C^\infty$ embedding, and continuity of the forgetful homomorphism (all in `PaperLib.AlgebraicTopology.ChromaticHomotopy`).
- `DiscPseudoisotopy.continuous_eval_jet`, `DiscPseudoisotopy.tendsto_iff_tendstoLocallyUniformly`, `DiscPseudoisotopy.tendsto_iff_tendstoUniformlyOn_compact`, `continuous_pseudoisotopyTopFaceHom`: Compact-open jet continuity and continuity of top-face restriction (all in `PaperLib.AlgebraicTopology.ChromaticHomotopy`).
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.nontrivial_discBoundaryDiffeomorph`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.nontrivial_discPseudoisotopy`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.radialConcordanceLoop_half_ne_one`: Nontriviality of smooth diffeomorphism and concordance groups for $d \ge 2$.

**Literature-linked results**

- *theorem, close match* — Boundary-fixing topological homeomorphism group Homeo_∂(D^d) with bidirectional compact-open topology and fixing-subgroup equivalence. (9 declarations; Alexander 1923; Waldhausen, Jahren & Rognes 2013)
- *theorem, exact match* — Hausdorffness, uniform displacement bound, and Alexander's trick proving contractibility of Homeo_∂(D^d) in the bidirectional compact-open topology. (9 declarations; Alexander 1923; Waldhausen, Jahren & Rognes 2013)
- *theorem, close match* — Smooth boundary-fixing diffeomorphisms Diff_∂(D^d), collared smooth pseudoisotopies C(D^d), Fréchet C^∞ jet coordinates, top-face restriction ∂₁, and explicit smooth radial rotations, concordances, and loops. (23 declarations; Cerf 1970; Igusa 1988; Waldhausen, Jahren & Rognes 2013)
- *theorem, close match* — Joint jet-evaluation continuity, locally uniform and compact-uniform jet convergence, weak Whitney C^∞ embedding, forgetful and top-face restriction continuity, and nontriviality of Diff_∂(D^d), C(D^d), and Ω C(D^d) for d ≥ 2. (45 declarations; Cerf 1970; Igusa 1988; Waldhausen, Jahren & Rognes 2013)

**Sources**: [Alexander 1923](https://doi.org/10.1073/pnas.9.12.406), *On the Deformation of an n-Cell*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*; [Igusa 1988](https://doi.org/10.1007/bf00533643), *The stability theorem for smooth pseudoisotopies*; [Waldhausen, Jahren & Rognes 2013](https://openalex.org/W121168088), *Spaces of PL Manifolds and Categories of Simple Maps*


### Disc Automorphism Base Connectivity, Nontriviality, and Anti-Collapse Witnesses

`PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscAutomorphismConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/DiscAutomorphismConnectivity.lean) · 6 public theorems · 2 definitions · 368 lines

Establishes under standard Lean axioms nontriviality, low-dimensional path-connectedness, and compact-open $C^\infty$-jet anti-collapse obstructions for boundary-fixing smooth disc diffeomorphisms `DiscBoundaryDiffeomorph d` and collared smooth concordances `DiscPseudoisotopy d`.

**Main results**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscBoundaryDiffeomorph.nontrivial`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscPseudoisotopy.nontrivial`: nontriviality of $\mathrm{Diff}_\partial(D^d)$ ($d \ge 1$) and $\mathcal{C}(D^d)$ (all $d \in \mathbb{N}$).
- `DiscBoundaryDiffeomorph.not_tendsto_alexanderRescale`: Alexander rescaling anti-collapse witness converging to `1` in `DiscBoundaryHomeomorph d` (compact-open $C^0$ topology) while failing to converge to `1` in `DiscBoundaryDiffeomorph d` (compact-open $C^\infty$-jet topology).
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscPseudoisotopy.not_tendsto_shrinkingSliding`: shrinking-and-sliding vertical shear converging to `1` in the pointwise $C^\infty$-jet topology (`∀ x m`) on both forward and inverse maps while failing to converge to `1` in `DiscPseudoisotopy d`.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscBoundaryDiffeomorph.pathConnectedSpace_one`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.DiscPseudoisotopy.pathConnectedSpace_zero`: base-case path-connectedness of $\mathrm{Diff}_\partial(D^1)$ and $\mathcal{C}(D^0)$.

**Literature-linked results**

- *theorem, close match* — Low-dimensional path-connectedness of Diff_∂(D^1) and C(D^0), nontriviality of Diff_∂(D^d) and C(D^d), and compact-open Fréchet C^∞ anti-collapse separations from C^0 and pointwise C^∞ topologies. (6 declarations; Cerf 1961; Cerf 1970; Alexander 1923)

**Sources**: [Cerf 1961](https://doi.org/10.24033/bsmf.1567), *Topologie de certains espaces de plongements*; [Cerf 1970](https://doi.org/10.1007/bf02684687), *La stratification naturelle des espaces de fonctions différentiables réelles et le théorème de la pseudo-isotopie*; [Alexander 1923](https://doi.org/10.1073/pnas.9.12.406), *On the Deformation of an n-Cell*


### $\mathbb{Z}$-Graded Commutative Homotopy Rings and Homogeneous Powers

`PaperLib.AlgebraicTopology.ChromaticHomotopy.GradedHomotopyRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/GradedHomotopyRing.lean) · 19 public theorems · 8 definitions · 422 lines

This module develops $\mathbb{Z}$-graded commutative homotopy rings on families of abelian groups `A : ℤ → Type u`, graded homotopy ring homomorphisms, the induced commutative ring structure on degree-$0$, homogeneous powers (functoriality and preservation of one-sided graded inverses $xy = 1$), and the $2$-periodic integral exterior algebra $\Lambda^*_{\mathbb{Z}}(\mathbb{Z}^2)[t, t^{-1}]$.

**Main definitions**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.piCast`: degree-transport map along an equality of integer gradings.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.GradedHomotopyRing`: $\mathbb{Z}$-graded commutative ring structure on `A : ℤ → Type u`.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsGradedHomotopyRingHom`: graded ring homomorphism predicate for degreewise additive maps.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.piZeroCommRing`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.piZeroRingEquiv`: commutative ring structure on degree-$0$ and ring isomorphisms out of it.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.piPow`: homogeneous powers $x^n \in A_{dn}$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.periodicExteriorGradedRing`: the $2$-periodic integral exterior algebra $\Lambda^*_{\mathbb{Z}}(\mathbb{Z}^2)[t, t^{-1}]$.

**Main results**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsGradedHomotopyRingHom.id`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsGradedHomotopyRingHom.comp`: identity and composition laws for graded homotopy ring homomorphisms.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.piPow_one`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.piPow_add`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.piPow_map`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.piPow_mul_inv`: exponent laws, functoriality, and preservation of one-sided right graded inverses ($xy = 1 \implies x^n y^n = 1$) for homogeneous powers.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.periodicExteriorGradedRing_unit_mul`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.periodicExteriorGradedRing_odd_anticomm`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.periodicExteriorGradedRing_odd_mul_ne`: degree-$2$ periodicity and odd-degree Koszul anticommutativity in $\Lambda^*_{\mathbb{Z}}(\mathbb{Z}^2)[t, t^{-1}]$.

**Literature-linked results**

- *theorem, close match* — Definitions of Z-graded commutative homotopy rings, graded homotopy ring homomorphisms, degree-0 commutative rings, homogeneous powers, and the 2-periodic integral exterior algebra. (5 declarations; Adams 1974; Ravenel 2003)
- *theorem, exact match* — Homomorphism closure, homogeneous power laws including preservation of right graded inverses (xy = 1 implies x^n y^n = 1), and periodicity and odd-degree anticommutativity in the 2-periodic integral exterior algebra. (9 declarations; Adams 1974; Switzer 1975)

**Sources**: [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Switzer 1975](https://doi.org/10.1007/978-3-642-61923-6), *Algebraic Topology — Homotopy and Homology*


### Commutative Hopf Algebroids, Corepresented Groupoids, and Quotient Hopf Algebroids

`PaperLib.AlgebraicTopology.ChromaticHomotopy.HopfAlgebroid.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/HopfAlgebroid/Basic.lean) · 49 public theorems · 26 definitions · 953 lines

Commutative Hopf algebroids `(A, Γ, T)` corepresenting groupoids of commutative rings, invariant ideals, and quotient commutative Hopf algebroids:

1. `CommHopfAlgebroid` and pushout universal lift API (`desc`, `descEquiv`, `ringHom_ext`, `coassoc_desc`).
2. Corepresented groupoids (`CorepObj`, `CorepHom`, `instGroupoidCorepObj`) and covariant functoriality (`mapCorepFunctor`).
3. Invariant ideals (`IsInvariantIdeal`, kernel invariance characterization, lattice and product closure, conjugation and counit laws) and quotient Hopf algebroids (`quotientPushoutIdeal`, `map_coproduct_le_quotientPushoutIdeal`, `quotient`).

**Main declarations**

- `CommHopfAlgebroid`, `CommHopfAlgebroid.desc`, `CommHopfAlgebroid.descEquiv`, `CommHopfAlgebroid.ringHom_ext`, `CommHopfAlgebroid.coassoc_desc`, `CommHopfAlgebroid.CorepObj`, `CommHopfAlgebroid.CorepHom`, `CommHopfAlgebroid.instGroupoidCorepObj`, `CommHopfAlgebroid.mapCorepFunctor`.
- `CommHopfAlgebroid.IsInvariantIdeal`, `CommHopfAlgebroid.isInvariantIdeal_iff`, `CommHopfAlgebroid.isInvariantIdeal_iff_ker`, `CommHopfAlgebroid.IsInvariantIdeal.bot`, `CommHopfAlgebroid.IsInvariantIdeal.top`, `CommHopfAlgebroid.IsInvariantIdeal.sup`, `CommHopfAlgebroid.IsInvariantIdeal.iSup`, `CommHopfAlgebroid.IsInvariantIdeal.mul`, `CommHopfAlgebroid.IsInvariantIdeal.map_conjugation`, `CommHopfAlgebroid.IsInvariantIdeal.map_counit`, `CommHopfAlgebroid.quotientPushoutIdeal`, `CommHopfAlgebroid.map_coproduct_le_quotientPushoutIdeal`, `CommHopfAlgebroid.quotient`, `CommHopfAlgebroid.pairGroupoid`, `CommHopfAlgebroid.not_isInvariantIdeal_pairGroupoid_ker_fst`.

**Literature-linked results**

- *theorem, exact match* — Definitions of commutative Hopf algebroids, corepresented groupoids, invariant ideals of the base ring, and quotient Hopf algebroids. (7 declarations; Ravenel 2003; Adams 1974; Landweber 1976)
- *theorem, close match* — Pushout universal property, conjugation stability and kernel characterization of invariant ideals, well-definedness of quotient Hopf algebroid structure maps, and pair-groupoid non-invariance witness. (6 declarations; Ravenel 2003; Landweber 1975; Landweber 1976)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*; [Landweber 1975](https://doi.org/10.1215/s0012-7094-75-04247-7), *Invariant regular ideals in Brown-Peterson homology*


### Invariant Ideals of the Coordinate-Change Hopf Algebroid

`PaperLib.AlgebraicTopology.ChromaticHomotopy.HopfAlgebroid.InvariantIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/HopfAlgebroid/InvariantIdeal.lean) · 73 public theorems · 11 definitions · 1,001 lines

Let `(L, Γ) = (LazardRing, MvPolynomial ℕ+ LazardRing)` be the strict coordinate-change Hopf algebroid corepresenting one-dimensional commutative formal group laws and strict coordinate changes, with left unit `η_L = MvPolynomial.C`, right unit `η_R = rightUnit`, counit `ε = counit`, coproduct `Δ = coproduct`, and conjugation `c = conjugation`.

**Main declarations**

- `PaperLib.LazardRing.IsHopfInvariantIdeal`, `PaperLib.LazardRing.extendedIdeal`, `PaperLib.LazardRing.mem_extendedIdeal_iff`, `PaperLib.LazardRing.isHopfInvariantIdeal_tfae`.
- `PaperLib.LazardRing.map_lift_eq_of_strictIso`, `PaperLib.LazardRing.le_ker_lift_iff_of_strictIso`.
- `PaperLib.LazardRing.instIsHopfInvariantIdealBot`, `PaperLib.LazardRing.instIsHopfInvariantIdealTop`, `PaperLib.LazardRing.instIsHopfInvariantIdealSup`, `PaperLib.LazardRing.isHopfInvariantIdeal_iSup`, `PaperLib.LazardRing.instIsHopfInvariantIdealMul`, `PaperLib.LazardRing.instIsHopfInvariantIdealPow`, `PaperLib.LazardRing.instIsHopfInvariantIdealInf`, `PaperLib.LazardRing.instIsHopfInvariantIdealRadical`.
- `PaperLib.LazardRing.instIsHopfInvariantIdealHeightIdeal`, `PaperLib.LazardRing.isPrime_ne_bot_ne_top_heightIdeal`, `PaperLib.LazardRing.isPrime_ne_bot_ne_top_span_natCast`, `PaperLib.LazardRing.not_isHopfInvariantIdeal_augmentationIdeal`.
- `PaperLib.LazardRing.quotientLeftUnit`, `PaperLib.LazardRing.quotientRightUnit`, `PaperLib.LazardRing.quotientCounit`, `PaperLib.LazardRing.quotientConjugation`, `PaperLib.LazardRing.quotientExtendedIdealRingEquiv`, `PaperLib.LazardRing.quotientRightFactor`, `PaperLib.LazardRing.quotientTensorLift`, `PaperLib.LazardRing.quotientCoproduct`, `PaperLib.LazardRing.quotientCoproduct_coassoc`, `PaperLib.LazardRing.quotientCoordinateChangeLift`.

**Literature-linked results**

- *theorem, close match* — Four-way characterization of Hopf-invariant ideals, strict-isomorphism kernel invariance, Landweber prime invariance of the height ideals I_{p,n}, and non-invariance of the augmentation ideal. (4 declarations; Landweber 1975; Landweber 1976; Ravenel 2003)

**Sources**: [Landweber 1975](https://doi.org/10.1215/s0012-7094-75-04247-7), *Invariant regular ideals in Brown-Peterson homology*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; Hazewinkel 1978, *Formal Groups and Applications*


### Landweber Filtrations, Higher `Tor` Vanishing, and Landweber's Exact Functor Theorem

`PaperLib.AlgebraicTopology.ChromaticHomotopy.HopfAlgebroid.Landweber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/HopfAlgebroid/Landweber.lean) · 18 public theorems · 4 definitions · 472 lines

Finite Landweber filtrations, higher `Tor` vanishing on height quotients and directed-union quotients, Landweber's exact functor theorem on pretriangulated categories (both over an arbitrary commutative formal group law and universally over `TauCeti.LazardRing`), and sharpness witnesses:

1. Short exactness preservation under `- ⊗_R M` from `Tor₁` vanishing and the abstract `Tor₁`-acyclic form of Landweber's exact functor theorem.
2. `FormalGroup.HasLandweberFiltration`, higher `Tor` vanishing for height quotients, filtered modules, and directed-union quotients, and the Landweber-filtered exact functor theorem.
3. Universal `TauCeti.LazardRing` specializations and sharpness witnesses (`ℕ →₀ ℤ`, `ZMod 2`, and `HomotopyCategory.homologyFunctor` tensored with `ℤ × ℤ`).

**Main declarations**

- `CategoryTheory.ShortComplex.ShortExact.map_tensoringRight_of_isZero_Tor_one`, `CategoryTheory.Functor.isHomological_comp_tensoringRight`.
- `FormalGroup.HasLandweberFiltration`, `FormalGroup.hasLandweberFiltration_congr`, `FormalGroup.hasLandweberFiltration_self`, `FormalGroup.HasLandweberFiltration.biprod`, `FormalGroup.isZero_Tor_succ_quotient_heightIdeal`, `FormalGroup.HasLandweberFiltration.isZero_Tor_succ`, `FormalGroup.isZero_Tor_succ_quotient_iSup_of_hasLandweberFiltration`, `FormalGroup.HasLandweberFiltration.shortExact_map_tensoringRight`, `FormalGroup.isHomological_comp_tensoringRight_of_hasLandweberFiltration`.
- `LazardRing.isZero_Tor_succ_of_hasLandweberFiltration`, `LazardRing.isHomological_comp_tensoringRight_of_hasLandweberFiltration`.
- `FormalGroup.not_hasLandweberFiltration_𝔾ₘ_finsupp_int`, `FormalGroup.hasLandweberFiltration_𝔾ₘ_quotient_two`, `FormalGroup.intMulTwoShortComplex`, `FormalGroup.intMulTwoShortComplex_shortExact`, `FormalGroup.not_shortExact_intMulTwoShortComplex_tensor_zmod_two`, `FormalGroup.not_isZero_Tor_one_𝔾ₘ_zmod_two`, `FormalGroup.isHomological_homologyFunctor_tensor_prod_int`.

**Literature-linked results**

- *theorem, exact match* — Inductive predicate for finite Landweber filtrations by prime height quotients and sharpness short-complex witness. (2 declarations; Landweber 1976; Ravenel 2003)
- *theorem, exact match* — Higher Tor vanishing against Landweber height quotients and filtered modules, and Landweber's exact functor theorem producing homological functors via tensoring over formal group base rings and the Lazard ring. (7 declarations; Landweber 1976; Ravenel 2003; Weibel 1994)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*


### The Lazard Hopf Algebroid, Invariant Height Ideals, and Additive Translation

`PaperLib.AlgebraicTopology.ChromaticHomotopy.HopfAlgebroid.Lazard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/HopfAlgebroid/Lazard.lean) · 24 public theorems · 12 definitions · 511 lines

The canonical Lazard commutative Hopf algebroid `(L, L[b₁, b₂, …], L[b₁, b₂, …][b₁', b₂', …])`, invariance and primality of the Landweber height ideals `TauCeti.LazardRing.formalGroup.heightIdeal p n`, chromatic quotient Hopf algebroids, and a non-invariant ideal example on the additive translation Hopf algebroid `(ℤ[t], ℤ[t, s], ℤ[t, s, s'])`, all proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.LazardRing.commHopfAlgebroid`: the canonical Lazard commutative Hopf algebroid classifying one-dimensional commutative formal group laws and their strict coordinate changes.
- `PaperLib.LazardRing.quotientCommHopfAlgebroid`: the chromatic quotient Hopf algebroid along the invariant Landweber height ideal `TauCeti.LazardRing.formalGroup.heightIdeal p n`.
- `PaperLib.CommHopfAlgebroid.translation`: the additive translation Hopf algebroid `(ℤ[t], ℤ[t, s], ℤ[t, s, s'])` corepresenting the action groupoid of `(𝔾ₐ, +)`.

**Main results**

- `PaperLib.LazardRing.commHopfAlgebroid_leftUnit`, `PaperLib.LazardRing.commHopfAlgebroid_rightUnit`, `PaperLib.LazardRing.commHopfAlgebroid_counit`, `PaperLib.LazardRing.commHopfAlgebroid_conjugation`, `PaperLib.LazardRing.commHopfAlgebroid_inl`, `PaperLib.LazardRing.commHopfAlgebroid_inr`, `PaperLib.LazardRing.commHopfAlgebroid_coproduct`: structure-map projections of the Lazard Hopf algebroid.
- `PaperLib.LazardRing.isInvariantIdeal_heightIdeal`, `PaperLib.LazardRing.isPrime_and_isInvariantIdeal_heightIdeal`: invariance, primality, and properness of the universal Landweber height ideals `I_n(p)` in the Lazard Hopf algebroid.
- `PaperLib.LazardRing.quotientCommHopfAlgebroid_def`, `PaperLib.LazardRing.quotientCommHopfAlgebroid_leftUnit_mk`: characterization and left-unit evaluation of the chromatic quotient Hopf algebroids.
- `PaperLib.CommHopfAlgebroid.translation_leftUnit_X`, `PaperLib.CommHopfAlgebroid.translation_rightUnit_X`, `PaperLib.CommHopfAlgebroid.translation_counit_X_zero`, `PaperLib.CommHopfAlgebroid.translation_counit_X_one`, `PaperLib.CommHopfAlgebroid.translation_conjugation_X_zero`, `PaperLib.CommHopfAlgebroid.translation_conjugation_X_one`, `PaperLib.CommHopfAlgebroid.translation_inl_X_zero`, `PaperLib.CommHopfAlgebroid.translation_inl_X_one`, `PaperLib.CommHopfAlgebroid.translation_inr_X_zero`, `PaperLib.CommHopfAlgebroid.translation_inr_X_one`, `PaperLib.CommHopfAlgebroid.translation_coproduct_X_zero`, `PaperLib.CommHopfAlgebroid.translation_coproduct_X_one`, `PaperLib.CommHopfAlgebroid.not_isInvariantIdeal_translation_span_X`: generator formulas and non-invariance of `(t)` on the additive translation Hopf algebroid.

**Literature-linked results**

- *theorem, exact match* — Definitions of the universal Lazard commutative Hopf algebroid, its Landweber height-ideal quotient Hopf algebroids, and the additive translation Hopf algebroid. (3 declarations; Lazard 1955; Quillen 1969; Ravenel 2003)
- *theorem, exact match* — Invariance and primality of the universal Landweber height ideals I(p, n) in the Lazard Hopf algebroid and non-invariance of (t) in the additive translation Hopf algebroid. (3 declarations; Landweber 1975; Landweber 1976; Ravenel 2003)

**Sources**: [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Adams 1974](https://openalex.org/W2145777586), *Stable Homotopy and Generalised Homology*; [Lazard 1955](https://doi.org/10.24033/bsmf.1462), *Sur les groupes de Lie formels à un paramètre*; [Quillen 1969](https://doi.org/10.1090/s0002-9904-1969-12401-8), *On the formal group laws of unoriented and complex cobordism theory*; [Landweber 1975](https://doi.org/10.1215/s0012-7094-75-04247-7), *Invariant regular ideals in Brown-Peterson homology*; [Landweber 1976](https://doi.org/10.2307/2373808), *Homological Properties of Comodules Over MU*(MU) and BP*(BP)*


### Unordered Configuration Orbits and Exterior-Truncated-Polynomial Loop Monomials

`PaperLib.AlgebraicTopology.ChromaticHomotopy.LubinTateElliptic.LoopMonomial` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/LubinTateElliptic/LoopMonomial.lean) · 29 public theorems · 9 definitions · 568 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module develops topological and combinatorial foundations for unordered configuration spaces and single/double-loop Morava $K$-theory basis monomials:

1. **Unordered configuration spaces**: right `(Equiv.Perm I)ᵐᵒᵖ`-orbit identification, canonical quotient homeomorphism `PaperLib.Topology.UnorderedConfigurationSpace.quotientPermOpHomeomorph`, and nontriviality of `UnorderedConfigurationSpace ℝ (Fin 2)`.
2. **Exterior-tensor-truncated-polynomial monomials**: `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial`, the top-slice embedding `toTamakiTruncSlice` into `TamakiTripleLoopMonomial 2`, truncation admissibility `IsAdmissible` unified via `TamakiTripleLoopMonomial.IsAdmissible`, Snaith weight, degree parity, distinguished weight-$p$ generators $u_1$ (`exteriorGenUOne`) and $x_1$ (`truncPolyGenXOne`), exact weight-$p$ classification, and exact cardinality $2$.

**Main definitions**

- `PaperLib.Topology.UnorderedConfigurationSpace.quotientPermOpHomeomorph`: canonical homeomorphism identifying the right `(Equiv.Perm I)ᵐᵒᵖ`-orbit quotient of `OrderedConfigurationSpace X I` with `UnorderedConfigurationSpace X I`.
- `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial`: basis monomials in the exterior-tensor-truncated-polynomial algebra.
- `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial.toTamakiTruncSlice`: top $j = 0$ slice embedding into `TamakiTripleLoopMonomial 2`.
- `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial.IsAdmissible`: truncation admissibility at base $p$ and height $T$.
- `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial.weight`, `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial.isOddDegree`: Snaith weight and $\mathbb{Z}/2$-degree parity.
- `PaperLib.ChromaticHomotopy.exteriorGenUOne`, `PaperLib.ChromaticHomotopy.truncPolyGenXOne`: distinguished weight-$p$ generators $u_1$ and $x_1$.

**Main results**

- `PaperLib.Topology.UnorderedConfigurationSpace.orbitRel_permOp_eq_orbitRel_perm`, `PaperLib.Topology.UnorderedConfigurationSpace.mk_op_smul`, `PaperLib.Topology.UnorderedConfigurationSpace.mk_eq_mk_iff_exists_op_smul`, `PaperLib.Topology.UnorderedConfigurationSpace.quotientPermOpHomeomorph_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.quotientPermOpHomeomorph_symm_mk`, `PaperLib.Topology.UnorderedConfigurationSpace.instNontrivialRealFinTwo`: right-orbit identifications and nontriviality of `UnorderedConfigurationSpace ℝ (Fin 2)`.
- `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial.isAdmissible_iff_toTamakiTruncSlice`, `PaperLib.ChromaticHomotopy.ExteriorTruncPolyMonomial.isAdmissible_iff`: characterizations of truncation admissibility.
- `PaperLib.ChromaticHomotopy.isAdmissible_exteriorGenUOne`, `PaperLib.ChromaticHomotopy.isAdmissible_truncPolyGenXOne`, `PaperLib.ChromaticHomotopy.weight_exteriorGenUOne`, `PaperLib.ChromaticHomotopy.weight_truncPolyGenXOne`, `PaperLib.ChromaticHomotopy.isOddDegree_exteriorGenUOne`, `PaperLib.ChromaticHomotopy.isOddDegree_truncPolyGenXOne`, `PaperLib.ChromaticHomotopy.exteriorGenUOne_ne_truncPolyGenXOne`: properties and distinctness of the generators $u_1$ and $x_1$.
- `PaperLib.ChromaticHomotopy.weight_eq_prime_iff_exteriorGenUOne_or_truncPolyGenXOne`, `PaperLib.ChromaticHomotopy.natCard_weight_eq_prime_exteriorTruncPolyMonomial`: exact classification and cardinality $2$ of the weight-$p$ admissible basis slice.
- `PaperLib.ChromaticHomotopy.exists_nontrivial_isAdmissible_exteriorTruncPolyMonomial`, `PaperLib.ChromaticHomotopy.exists_nontrivial_not_isAdmissible_exteriorTruncPolyMonomial`: nontrivial admissibility existence and non-admissibility theorems.

**Sources**: Munkres 2000, *Topology*; Hatcher 2002, *Algebraic topology*


### Tamaki Triple-Loop Monomials, Serre Weight Pairs, and Ravenel Loop Multiplicity

`PaperLib.AlgebraicTopology.ChromaticHomotopy.LubinTateElliptic.RavenelMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/LubinTateElliptic/RavenelMultiplicity.lean) · 32 public theorems · 8 definitions · 580 lines

Flags: 1 formalization caveat

Under standard Lean axioms, combinatorial foundations for triple- and higher-loop Morava $K$-theory:

- **Tamaki triple-loop monomials** (`ChromaticHomotopy.TamakiTripleLoopMonomial`): admissibility, Snaith weight, distinguished weight-$p$ generators $u_0^p$, $u_1$, and $x_{1, 0}$, exact weight-$p$ classification, exact cardinality $3$, and `[Nontrivial]` positive/negative witnesses.
- **Serre weight pairs** (`ChromaticHomotopy.serreWeightPairs`): finite decompositions $i + 2j = w$ and exact cardinality $\lfloor w / 2 \rfloor + 1$.
- **Ravenel's weight-$p$ loop multiplicity** (`ChromaticHomotopy.ravenelLoopWeightPMultiplicity`): closed geometric-sum formula, height-invariance for $2 \le n \le 3$, and strict height jump from $1$ to $2$ at $n = 4$ loops for heights $h \ge 2$.

**Main declarations**

- `ChromaticHomotopy.TamakiTripleLoopMonomial`, `ChromaticHomotopy.TamakiTripleLoopMonomial.IsAdmissible`, `ChromaticHomotopy.TamakiTripleLoopMonomial.weight`, `ChromaticHomotopy.tamakiGenUZeroPowP`, `ChromaticHomotopy.tamakiGenUOne`, `ChromaticHomotopy.tamakiGenXOneZero`, `ChromaticHomotopy.weight_eq_prime_iff_tamakiGenerators`, `ChromaticHomotopy.natCard_weight_eq_prime_tamakiTripleLoopMonomial`.
- `ChromaticHomotopy.serreWeightPairs`, `ChromaticHomotopy.card_serreWeightPairs`.
- `ChromaticHomotopy.ravenelLoopWeightPMultiplicity`, `ChromaticHomotopy.ravenelLoopWeightPMultiplicity_eq_div`, `ChromaticHomotopy.ravenelLoopWeightPMultiplicity_eq_one_of_le_three`, `ChromaticHomotopy.ravenelLoopWeightPMultiplicity_at_four_height_one`, `ChromaticHomotopy.ravenelLoopWeightPMultiplicity_at_four_of_two_le`.

**Literature-linked results**

- *theorem, close match* — Definitions of Tamaki triple-loop monomials and admissibility, Serre weight decompositions i + 2j = w, and Ravenel's weight-p loop multiplicity formula. (5 declarations; Ravenel & Wilson 1980; Ravenel 1992; Serre 1951)
- *theorem, close match* — Classification of the three weight-p admissible triple-loop generators, cardinality of Serre weight pairs, and height jump of Ravenel's weight-p loop multiplicity at n = 4 loops for heights h >= 2. (6 declarations; Ravenel & Wilson 1980; Ravenel 1992; Serre 1951)

**Sources**: [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Ravenel 2003](https://doi.org/10.1090/chel/347), *Complex Cobordism and Stable Homotopy Groups of Spheres*; [Ravenel & Wilson 1980](https://doi.org/10.2307/2374093), *The Morava K-Theories of Eilenberg-MacLane Spaces and the Conner-Floyd Conjecture*; [Serre 1951](https://doi.org/10.2307/1969485), *Homologie Singuliere Des Espaces Fibres*


### Tate Untwisting and Cyclotomic Extension Degree Coprimality (under standard Lean axioms)

`PaperLib.AlgebraicTopology.ChromaticHomotopy.MilnorKMod.TateUntwisting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/MilnorKMod/TateUntwisting.lean) · 12 public theorems · 9 definitions · 658 lines

Standard-Lean-axioms Galois-module untwisting for `MilnorKTheory.tateTwistRep` in the presence of primitive roots of unity, together with prime-cyclotomic degree bounds:

1. **Tate untwisting via a primitive $m$-th root of unity**: trivial $G_F$-action on $\mu_m^{\otimes k}$ (`tateTwist_smul_eq_self_of_isPrimitiveRoot`), one-step and arbitrary-weight $G_F$-equivariant isomorphisms (`tateTwistSuccIsoOfPrimitiveRoot`, `tateTwistIsoOfPrimitiveRoot`), and degree-$2$ cohomology identifications `tateTwistTwoCohomologyEquivMuNRep` (intertwining the Galois symbol with `TauCeti.ClassFieldTheory.kummerCupPairing`) and `tateTwistTwoCohomologyEquivTrivialF2` at $m = 2$ (intertwining with `TauCeti.trivialF2TopPairing`).
2. **Cyclotomic extension degree coprimality**: for a prime $\ell$ invertible in $F$ and a primitive $\ell$-th root of unity $\zeta$, $F(\zeta)/F$ is a finite separable cyclotomic extension of degree dividing $\ell - 1$ and hence coprime to $\ell$.

**Main definitions**

- `PaperLib.MilnorKTheory.tateTwistSuccIsoOfPrimitiveRoot`: one-step $G_F$-equivariant Tate untwisting isomorphism $\mu_m^{\otimes (n+1)} \cong \mu_m^{\otimes n}$.
- `PaperLib.MilnorKTheory.tateTwistIsoOfPrimitiveRoot`: arbitrary-weight $G_F$-equivariant Tate untwisting isomorphism $\mu_m^{\otimes n} \cong \mu_m^{\otimes j}$.
- `PaperLib.MilnorKTheory.tateTwistTwoCohomologyEquivMuNRep`: degree-$2$ cohomology identification $H_{\mathrm{cont}}^2(G_F, \mu_m^{\otimes 2}) \simeq_+ H_{\mathrm{cont}}^2(G_F, \mu_m)$.
- `PaperLib.MilnorKTheory.tateTwistTwoCohomologyEquivTrivialF2`: mod-$2$ degree-$2$ cohomology identification $H_{\mathrm{cont}}^2(G_F, \mu_2^{\otimes 2}) \simeq_+ H_{\mathrm{cont}}^2(G_F, \mathbb{F}_2)$.

**Main results**

- `PaperLib.MilnorKTheory.tateTwist_smul_eq_self_of_isPrimitiveRoot`, `PaperLib.MilnorKTheory.tateTwistIsoOfPrimitiveRoot_self`, `PaperLib.MilnorKTheory.tateTwistIsoOfPrimitiveRoot_symm`, `PaperLib.MilnorKTheory.tateTwistTwoCohomologyEquivMuNRep_galoisSymbolUnmod_symbol₂`, `PaperLib.MilnorKTheory.tateTwistTwoCohomologyEquivTrivialF2_galoisSymbolUnmod_symbol₂`.
- `PaperLib.MilnorKTheory.isCyclotomicExtension_adjoin_primitiveRoot`, `PaperLib.MilnorKTheory.finiteDimensional_adjoin_primitiveRoot`, `PaperLib.MilnorKTheory.isSeparable_adjoin_primitiveRoot`, `PaperLib.MilnorKTheory.finrank_adjoin_primitiveRoot_dvd_sub_one`, `PaperLib.MilnorKTheory.coprime_finrank_adjoin_primitiveRoot`.
- `PaperLib.MilnorKTheory.exists_primitiveRoot_rat_two_tateTwist_smul_eq_self`, `PaperLib.MilnorKTheory.coprime_finrank_adjoin_neg_one_rat`.

**Literature-linked results**

- *theorem, close match* — Triviality of G_F-action on Tate twists over fields with mu_m, compatibility of the degree-2 Galois symbol with Kummer cup pairings, and coprimality of [F(zeta_l) : F] to l. (5 declarations; Gille & Szamuely 2006; Serre 1997; Milnor 1970)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Serre 1997](https://doi.org/10.1007/978-3-642-59141-9), *Galois Cohomology*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*


### Norm Residue Isomorphism Theorem (Bloch–Kato Conjecture) and the Galois Symbol

`PaperLib.AlgebraicTopology.ChromaticHomotopy.NormResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/NormResidue.lean) · 50 public theorems · 25 definitions · 985 lines

Flags: **1 megatheorem** (stated, not proved) · 14 results depend on megatheorems

For a field $F$ and $m \in \mathbb{N}$ invertible in $F$, the **Tate-twisted roots-of-unity Galois module** $\mu_m^{\otimes n}$ (`PaperLib.MilnorKTheory.TateTwist F m n`) is the $n$-th tensor power over $\mathbb{Z}/m\mathbb{Z}$ of the smooth discrete $G_F$-module $\mu_m(F^{\mathrm{s}})$ (`TauCeti.KummerCoeff F m`). Tensor multiplication pairings endow the graded Galois cohomology ring $H_{\mathrm{cont}}^*(G_F, \mu_m^{\otimes *}) = \bigoplus_n H_{\mathrm{cont}}^n(G_F, \mu_m^{\otimes n})$ (`PaperLib.MilnorKTheory.GaloisCohomologyRing F m`) with a graded ring structure via the Alexander–Whitney cup product. By Tate's Steinberg relation, the degree-$1$ Kummer map extends to a graded $\mathbb{Z}$-algebra homomorphism `PaperLib.MilnorKTheory.galoisSymbolAlgebra`, whose degree-$n$ component descends modulo $m$ to the canonical **Galois symbol** (norm residue homomorphism) $$h_{F, m, n} : K_n^{\mathrm{M}}(F) / m K_n^{\mathrm{M}}(F) \longrightarrow H_{\mathrm{cont}}^n(G_F, \mu_m^{\otimes n})$$ (`PaperLib.MilnorKTheory.galoisSymbol`).

**Megatheorems (literature results taken as axioms)**

- `norm_residue_bijective` — Norm residue isomorphism theorem (Bloch–Kato conjecture; Voevodsky 2011, Rost) [Voevodsky 2011; Haesemeyer & Weibel 2019]

**Main declarations**

- Mod-$m$ Milnor $K$-theory: `nsmulSubgroup`, `MilnorKGroupMod`, `toMilnorKGroupMod`, `milnorKGroupModZeroAddEquiv`, `milnorKGroupModOneAddEquiv`.
- Tate twists & Galois symbol: `TateTwist`, `tateTwistRep`, `tateTwistZeroAddEquiv`, `tateTwistOneAddEquiv`, `tateTwistOneIso`, `tateTwistMulPairing`, `GaloisCohomologyRing`, `galoisSymbolDegOne`, `galoisSymbolAlgebra`, `galoisSymbolUnmod`, `galoisSymbol`.
- Megatheorem & corollaries: `norm_residue_bijective` (`megatheorem`), `normResidueAddEquiv`, `normResidueAddEquiv_apply`, `galoisSymbol_injective`, `galoisSymbol_surjective`, `galoisSymbolUnmod_surjective`, `ker_galoisSymbolUnmod`, `galoisSymbolUnmod_eq_zero_iff`, `merkurjev_suslin_bijective`, `merkurjevSuslinAddEquiv`, `merkurjevSuslinAddEquiv_apply`, `milnor_conjecture_bijective`, `milnorConjectureAddEquiv`, `milnorConjectureAddEquiv_apply`, `subsingleton_continuousCohomology_tateTwist_of_finite` (`@[megatheorem_corollary]`).
- Base cases (under standard Lean axioms) & sharpness: `galoisSymbol_zero_bijective`, `galoisSymbol_one_bijective`, `not_isUnit_prime_ratFunc`, `subsingleton_continuousCohomology_one_tateTwist_charP`, `nontrivial_milnorKGroupMod_one_ratFunc_charP`, `not_exists_bijective_milnorKGroupMod_ratFunc_charP`, `subsingleton_continuousCohomology_one_tateTwist_zero`, `nontrivial_milnorKGroupMod_one_rat_zero`, `not_exists_bijective_milnorKGroupMod_rat_zero`.

**Literature-linked results**

- *theorem, exact match* — Axiomatized as a PaperLib megatheorem: Voevodsky–Rost Norm Residue Isomorphism Theorem (Bloch–Kato Conjecture), asserting bijectivity of the Galois symbol `h_{F, m}^n : K_n^M(F)/m → H^n(Gal(F^s/F), μ_m^{⊗ n})` whenever `m > 0` is invertible in `F` and `F^s` contains a primitive `m`-th root of unity. (1 declaration; Voevodsky 2011; Haesemeyer & Weibel 2019)
- *theorem, close match* — Well-definedness of the graded Galois symbol via Tate's Steinberg-vanishing theorem, unconditional Kummer bijectivity in degrees `0` and `1`, Merkurjev–Suslin and Milnor-conjecture specializations, and positive-characteristic counterexample when `p ∣ m`. (56 declarations; Voevodsky 2011; Voevodsky 2003; Merkurjev & Suslin 1983; Gille & Szamuely 2006)

**Sources**: [Gille & Szamuely 2006](https://doi.org/10.1017/cbo9780511607219), *Central Simple Algebras and Galois Cohomology*; [Haesemeyer & Weibel 2019](https://doi.org/10.23943/princeton/9780691191041.001.0001), *The Norm Residue Theorem in Motivic Cohomology*; [Weibel 2013](https://doi.org/10.1090/gsm/145), *The K-book: an introduction to algebraic K-theory*; [Voevodsky 2011](https://doi.org/10.4007/annals.2011.174.1.11), *On motivic cohomology with Z/l-coefficients*; [Milnor 1970](https://doi.org/10.1007/bf01425486), *Algebraic K-theory and quadratic forms*; [Voevodsky 2003](https://doi.org/10.1007/s10240-003-0010-6), *Motivic cohomology with Z/2-coefficients*; [Merkurjev & Suslin 1983](https://doi.org/10.1070/im1983v021n02abeh001793), *K-cohomology of Severi-Brauer varieties and the norm residue homomorphism*


### Quillen–Suslin Sharpness Obstructions

`PaperLib.AlgebraicTopology.ChromaticHomotopy.QuillenSuslin.Sharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/QuillenSuslin/Sharpness.lean) · 22 public theorems · 9 definitions · 468 lines

Sharpness counterexamples showing that neither the integral-domain hypothesis on `R` nor polynomiality of the coefficient algebra can be dropped from the Quillen–Suslin theorem:

1. **Non-domain PIR obstruction (`ZMod 6`)**: `ZMod 6` is a principal ideal ring that is not an integral domain, and `Ideal.span {(3 : ZMod 6)}` (as well as `Ideal.span {MvPolynomial.C (3 : ZMod 6)}` over `MvPolynomial σ (ZMod 6)`) is a nontrivial, finitely generated, projective module that is not free.
2. **Real 2-sphere algebraic tangent bundle (`AlgebraicTopology.RealSphereTangentModule`)**: over the smooth affine `ℝ`-algebra `RealSphereCoordRing = ℝ[x, y, z] / (x² + y² + z² - 1)`, the algebraic tangent module `RealSphereTangentModule = ker (sphereRadialForm)` is nontrivial, finitely generated, projective, and stably free (`P × A ≃ₗ[A] A³`), yet not free by the Brouwer–Poincaré hairy ball theorem.

**Main declarations**

- `MvPolynomial.isPrincipalIdealRing_zmod_six`, `MvPolynomial.not_isDomain_zmod_six`, `MvPolynomial.moduleFinite_span_three_zmod_six`, `MvPolynomial.moduleProjective_span_three_zmod_six`, `MvPolynomial.nontrivial_span_three_zmod_six`, `MvPolynomial.not_free_span_three_zmod_six`, `MvPolynomial.moduleFinite_span_C_three_mvPolynomial_zmod_six`, `MvPolynomial.moduleProjective_span_C_three_mvPolynomial_zmod_six`, `MvPolynomial.nontrivial_span_C_three_mvPolynomial_zmod_six`, `MvPolynomial.not_free_span_C_three_mvPolynomial_zmod_six`, `MvPolynomial.not_free_span_C_three_mvPolynomial_fin_zero_zmod_six`: the `ZMod 6` non-domain PIR counterexample.
- `AlgebraicTopology.sphereIdeal`, `AlgebraicTopology.RealSphereCoordRing`, `AlgebraicTopology.sphereCoord`, `AlgebraicTopology.sphereRadialForm`, `AlgebraicTopology.sphereRadialSection`, `AlgebraicTopology.RealSphereTangentModule`, `AlgebraicTopology.instModuleFiniteRealSphereTangentModule`, `AlgebraicTopology.instModuleProjectiveRealSphereTangentModule`, `AlgebraicTopology.realSphereTangentModule_stably_free`, `AlgebraicTopology.instNontrivialRealSphereTangentModule`, `AlgebraicTopology.not_free_realSphereTangentModule`: the real 2-sphere algebraic tangent bundle counterexample.

**Literature-linked results**

- *theorem, exact match* — Coordinate ring R[x, y, z] / (x^2 + y^2 + z^2 - 1) of the real 2-sphere, radial unimodular linear form and section, and Swan's algebraic tangent module. (5 declarations; Swan 1962; Lam 2006)
- *theorem, exact match* — Non-freeness of idempotent-generated projective modules over non-domain PIR polynomial rings Z/6Z[X] and stable freeness vs. hairy-ball non-freeness of the algebraic tangent module of S^2. (5 declarations; Swan 1962; Quillen 1976; Suslin 1976; Lam 2006)

**Sources**: [Lam 2006](https://doi.org/10.1007/978-3-540-34575-6), *Serre's Problem on Projective Modules*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Swan 1962](https://doi.org/10.1090/s0002-9947-1962-0143225-6), *Vector Bundles and Projective Modules*; [Quillen 1976](https://doi.org/10.1007/bf01390008), *Projective modules over polynomial rings*; [Suslin 1976](https://doi.org/10.1070/im1976v010n05abeh001822), *Serre's problem on projective modules over polynomial rings, and algebraic K-theory*


### Retractive Spaces, Algebraic Whitehead Groups, and Borel Rational $K(\mathbb{Z})$ Ranks

`PaperLib.AlgebraicTopology.ChromaticHomotopy.RetractiveWhitehead` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/RetractiveWhitehead.lean) · 20 public theorems · 14 definitions · 457 lines

Under standard Lean axioms, this module develops the foundational categorical and algebraic invariants underlying Waldhausen's $A$-theory and manifold pseudoisotopy:

1. **Pointed category of retractive spaces $\mathcal{R}(X)$** (`RetractiveSpace`, `RetractiveSpaceHom`): topological spaces $Y$ equipped with a section $i \colon X \to Y$ and retraction $r \colon Y \to X$ satisfying $r \circ i = \mathrm{id}_X$, proving that $i$ is a topological embedding, $(X, \mathrm{id}_X, \mathrm{id}_X)$ is a categorical zero object, and closed embeddings and weak homotopy equivalences are closed under identities, composition, and isomorphisms.
2. **Algebraic Whitehead group $\mathrm{Wh}(G)$ and Taylor–Milnor invariance** (`conjRingHom`, `AlgebraicWhiteheadGroup`, `AlgebraicWhiteheadGroup.map`): the quotient $\mathrm{Wh}(G) = K_1(\mathbb{Z}[G]) / \langle \pm G \rangle$ over `TauCeti.AlgebraicK1 (MonoidAlgebra ℤ G)`, covariant functoriality along group homomorphisms, and constructive proofs that inner conjugation acts trivially on $K_1(R)$ and on $\mathrm{Wh}(G)$.
3. **Borel rational $K(\mathbb{Z})$ rank formula** (`borelRationalKRank`): an arithmetic indicator function `ℕ → ℕ` recording the numerical values of Borel's theorem for $\dim_{\mathbb{Q}}(K_m(\mathbb{Z}) \otimes \mathbb{Q})$ at $m = 0$, $1 \le m \le 4$, and $m = 4k + 5$ (standalone arithmetic formula, not yet linked to a formal definition of $K_m(\mathbb{Z})$).

**Main definitions**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.RetractiveSpace`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.RetractiveSpace.zero`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.RetractiveSpaceHom`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsClosedRetractiveCofibration`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsRetractiveWeakEquivalence`: pointed category of retractive spaces $\mathcal{R}(X)$ with closed embeddings (a necessary condition for topological cofibrations, without the homotopy extension property) and weak homotopy equivalences.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.conjRingHom`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.groupRingUnit`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.groupRingUnitHom`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.whiteheadTrivialSubgroup`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.AlgebraicWhiteheadGroup`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.AlgebraicWhiteheadGroup.mk`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.AlgebraicWhiteheadGroup.map`: algebraic Whitehead group $\mathrm{Wh}(G) = K_1(\mathbb{Z}[G]) / \langle \pm G \rangle$ and its functoriality.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.borelRationalKRank`: arithmetic indicator function recording the numerical values of Borel's rational $K(\mathbb{Z})$ ranks.

**Main results**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.RetractiveSpace.isEmbedding_incl`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.RetractiveSpace.isZero_zero`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.isClosedRetractiveCofibration_id`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsClosedRetractiveCofibration.comp`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.isRetractiveWeakEquivalence_id`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.IsRetractiveWeakEquivalence.comp`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.isRetractiveWeakEquivalence_of_isIso`: structural properties of $\mathcal{R}(X)$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.algebraicK1_map_conjRingHom`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.AlgebraicWhiteheadGroup.map_conj_eq_id`: Taylor–Milnor inner-automorphism invariance on $K_1(R)$ and $\mathrm{Wh}(G)$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.borelRationalKRank_zero`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.borelRationalKRank_four_mul_add_five`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.borelRationalKRank_of_one_le_le_four`: arithmetic evaluations of `borelRationalKRank` at $m = 0$, $1 \le m \le 4$, and $m = 4k + 5$.

**Literature-linked results**

- *theorem, close match* — Definitions of retractive spaces `ℛ(X)`, closed retractive cofibrations, retractive weak equivalences, inner ring conjugation, the algebraic Whitehead group `Wh(G) = K₁(ℤ[G])/⟨±G⟩` with functorial pushforward, and Borel's rational `K(ℤ)` rank function. (16 declarations; Waldhausen 1985; Milnor 1966; Borel 1974)
- *theorem, close match* — Categorical zero-object and embedding properties of `ℛ(X)`, functoriality and Taylor–Milnor inner-automorphism invariance on `K₁(R)` and `Wh(G)`, and 4-periodic vanishing and non-vanishing values of `borelRationalKRank`. (21 declarations; Waldhausen 1985; Milnor 1966; Borel 1974)

**Sources**: [Waldhausen 1985](https://doi.org/10.1007/bfb0074449), *Algebraic K-theory of spaces*; [Milnor 1971](https://doi.org/10.1515/9781400881796), *Introduction to Algebraic K-Theory. (AM-72)*; [Borel 1974](https://doi.org/10.24033/asens.1269), *Stable real cohomology of arithmetic groups*; [Milnor 1966](https://doi.org/10.1090/s0002-9904-1966-11484-2), *Whitehead torsion*


### Homogeneous Subalgebra Comparison Maps, Graded Nakayama, and Cohomological Stratification

`PaperLib.AlgebraicTopology.ChromaticHomotopy.SubalgebraComparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/SubalgebraComparison.lean) · 35 public theorems · 19 definitions · 1,383 lines

Layer 3 foundations for Balmer's comparison map on homogeneous subalgebras of graded cohomology rings of tensor-triangulated categories: induced internal gradings and Noetherianity of homogeneous spectra, prime localization reduction, the graded-local maximal ideal hit criterion via iterated mapping-cone tensor products, graded Nakayama and coherent mapping-cone nonvanishing, local-coherence surjectivity, bijection lifting, and cohomologically stratified homeomorphisms.

**Main declarations**

- `GradedRing.subalgebraGrading`, `GradedRing.gradedRingSubalgebraGrading`, `GradedRing.isHomogeneous_adjoin`, `GradedRing.isHomogeneous_adjoin_union`, `Algebra.FiniteType.adjoin_union_of_finite`, `HomogeneousSpectrum.instNoetherianSpace`.
- `HomogeneousSpectrum.maximalPointAtPrime`, `HomogeneousSpectrum.mem_range_of_maximalPointAtPrime_mem_range`, `CategoryTheory.BalmerSpectrum.mem_range_comparisonMapOfHom_of_local`.
- `CategoryTheory.tensorFin`, `CategoryTheory.tensorFinAppendIso`, `CategoryTheory.BalmerSpectrum.exists_comparisonMapOfHom_eq_maximal_iff`.
- `GradedRing.smul_top_ne_top_of_le_maximalHomogeneousIdeal`, `GradedRing.coherent_and_nontrivial_of_exact_cone`, `CategoryTheory.ShiftHomPiece`, `CategoryTheory.ShiftHomModule`, `CategoryTheory.shiftHomGrading`, `CategoryTheory.shiftHomEndAction`, `CategoryTheory.shiftHomModuleOfHom`, `CategoryTheory.shiftHomModule_tensor_cone_coherent_and_nontrivial`, `CategoryTheory.BalmerSpectrum.exists_comparisonMapOfHom_eq_maximal_of_coherent`, `CategoryTheory.BalmerSpectrum.surjective_comparisonMapOfHom_of_local_coherent`.
- `HomogeneousSpectrum.bijective_of_fg_subalgebra_injective`, `CategoryTheory.BalmerSpectrum.IsCohomologicallyStratified`, `CategoryTheory.BalmerSpectrum.isClosedMap_of_cohomologicallyStratified`, `CategoryTheory.BalmerSpectrum.homeomorphOfCohomologicallyStratified`, `CategoryTheory.BalmerSpectrum.homeomorphOfFgSubalgebraStratified`.

**Literature-linked results**

- *theorem, exact match* — Subalgebra internal gradings, maximal homogeneous prime specializations, shifted Hom graded modules, cohomological stratification, and Balmer comparison homeomorphisms. (6 declarations; Balmer 2010; Balmer 2005)
- *theorem, exact match* — Balmer's graded Nakayama surjectivity theorem for coherent graded endomorphism subalgebras and closed-map/homeomorphism promotion under cohomological stratification. (5 declarations; Balmer 2010; Balmer 2005)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Balmer 2010](https://doi.org/10.2140/agt.2010.10.1521), *Spectra, spectra, spectra – Tensor triangular spectra versus Zariski spectra of endomorphism rings*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*


### Concrete Witnesses and Sharpness Counterexamples for Subalgebra Comparison Maps

`PaperLib.AlgebraicTopology.ChromaticHomotopy.SubalgebraWitnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/SubalgebraWitnesses.lean) · 7 public theorems · 5 definitions · 708 lines

Concrete `[Nontrivial]` witnesses and sharpness counterexamples for `PaperLib.AlgebraicTopology.ChromaticHomotopy.SubalgebraComparison` built on `CategoryTheory.PeriodicVectorCat ℚ` and `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`, proved unconditionally under standard Lean axioms:

1. Canonical `ℚ`-algebra structure on `TwistedSectionRing (constUnitFunctor M (PeriodicVectorCat ℚ))` embedding scalars in degree `0` (`PeriodicVectorCat.instAlgebraRatTwistedSection`, `PeriodicVectorCat.algebraMap_rat_twistedSection_apply`).
2. Positive `[Nontrivial]` homeomorphism witnesses via `IsCohomologicallyStratified`:
- `PeriodicVectorCat.comparisonHomeomorphIntRat`: `ℤ`-graded comparison homeomorphism on `PeriodicVectorCat ℚ`.
- `PeriodicVectorCat.comparisonHomeomorphIntRatProd`: `ℤ`-graded comparison homeomorphism on the two-point `[Nontrivial]` product space `PeriodicVectorCat ℚ × PeriodicVectorCat ℚ`.
3. Negative stratification witness:
- `PeriodicVectorCat.not_isCohomologicallyStratified_nat_rat`: the `ℕ`-graded comparison map on `PeriodicVectorCat ℚ` is not cohomologically stratified.
4. Sharpness counterexamples:
- `PeriodicVectorCat.sharpness_nat_bot_subalgebra_rat`: `ℚ ⊂ ℚ[X]` (`ℕ`-graded) is a finitely generated Noetherian coherent homogeneous subalgebra with bijective restricted comparison map while the ambient comparison map fails to be surjective.
- `PeriodicVectorCat.sharpness_int_poly_subalgebra_rat`: `ℚ[T] ⊂ ℚ[T, T⁻¹]` (`ℤ`-graded) is a finitely generated Noetherian coherent homogeneous subalgebra with injective restricted comparison map that fails to be surjective, witnessing that local coherence of the ambient unit cohomology module over the localized subalgebra cannot be dropped.

**Main declarations**

- `CategoryTheory.PeriodicVectorCat.instAlgebraRatTwistedSection`, `CategoryTheory.PeriodicVectorCat.algebraMap_rat_twistedSection_apply`.
- `CategoryTheory.PeriodicVectorCat.isCohomologicallyStratified_comparisonMap_int_rat`, `CategoryTheory.PeriodicVectorCat.comparisonHomeomorphIntRat`.
- `CategoryTheory.PeriodicVectorCat.comparisonMap_injective_ratProd`, `CategoryTheory.PeriodicVectorCat.isCohomologicallyStratified_comparisonMap_ratProd`, `CategoryTheory.PeriodicVectorCat.comparisonHomeomorphIntRatProd`.
- `CategoryTheory.PeriodicVectorCat.not_isCohomologicallyStratified_nat_rat`.
- `CategoryTheory.PeriodicVectorCat.natBotSubalgebraRat`, `CategoryTheory.PeriodicVectorCat.sharpness_nat_bot_subalgebra_rat`.
- `CategoryTheory.PeriodicVectorCat.intPolyGenRat`, `CategoryTheory.PeriodicVectorCat.intPolySubalgebraRat`, `CategoryTheory.PeriodicVectorCat.sharpness_int_poly_subalgebra_rat`.

**Literature-linked results**

- *theorem, narrower than source* — Z-graded Balmer comparison homeomorphisms on PeriodicVectorCat Q and its binary product, together with degenerate N-graded and polynomial subalgebra test models. (4 declarations; Balmer 2010)
- *theorem, narrower than source* — Cohomological stratification of Laurent-graded unit endomorphisms on PeriodicVectorCat Q and non-surjectivity/non-stratification sharpness counterexamples on non-localized polynomial subalgebras. (5 declarations; Balmer 2010)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Balmer 2010](https://doi.org/10.2140/agt.2010.10.1521), *Spectra, spectra, spectra – Tensor triangular spectra versus Zariski spectra of endomorphism rings*


### Tensor-Triangulated Categories, Balmer's Prime Spectrum, and Chromatic Type

`PaperLib.AlgebraicTopology.ChromaticHomotopy.ThickIdeal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/ThickIdeal.lean) · 96 public theorems · 25 definitions · 1,362 lines

Balmer's prime spectrum, closed support theory, and descending chromatic type-$n$ filtrations on tensor-pretriangulated and tensor-triangulated categories:

1. `IsTensorPretriangulated`, `IsTensorTriangulated` (`CategoryTheory`), and product structures on $C_1 \times C_2$.
2. `IsLeftTensorIdeal`, `IsRightTensorIdeal`, `IsTensorIdeal`, `IsThickTensorIdeal`, `IsRadicalTensorIdeal`, and `IsPrimeThickIdeal` (`CategoryTheory.ObjectProperty`).
3. `BalmerSpectrum C`, `balmerSupport`, `balmerOpen`, `BalmerSpectrum.comap`, specialization order, $T_0$ separation, `IsChromaticType`, and `[Nontrivial]` witnesses on `PeriodicVectorCat K`.

**Main declarations**

- `CategoryTheory.IsTensorPretriangulated`, `CategoryTheory.IsTensorTriangulated`.
- `CategoryTheory.ObjectProperty.IsLeftTensorIdeal`, `IsRightTensorIdeal`, `IsTensorIdeal`, `IsThickTensorIdeal`, `IsRadicalTensorIdeal`, `IsPrimeThickIdeal`.
- `CategoryTheory.BalmerSpectrum`, `balmerSupport`, `balmerOpen`, `BalmerSpectrum.comap`, `IsChromaticType`, `PeriodicVectorCat`.

**Literature-linked results**

- *theorem, exact match* — Definitions of tensor-triangulated categories, thick/radical/prime tensor-ideals, Balmer's prime spectrum Spc(C) with closed supports and contravariant functoriality, chromatic type-n objects, and 2-periodic vector spaces. (11 declarations; Balmer 2005; Hopkins & Smith 1998; Hovey, Palmieri & Strickland 1997)
- *theorem, exact match* — Square-root characterization of radical tensor-ideals, Zariski topology, T_0 specialization order, and tensor-product intersection property of Balmer supports, and chromatic type exclusion under tensor products. (8 declarations; Balmer 2005; Devinatz, Hopkins & Smith 1988; Hopkins & Smith 1998)

**Sources**: [Hovey, Palmieri & Strickland 1997](https://doi.org/10.1090/memo/0610), *Axiomatic stable homotopy theory*; [Neeman 2001](https://doi.org/10.1515/9781400837212), *Triangulated Categories*; [Ravenel 1992](https://doi.org/10.1515/9781400882489), *Nilpotence and Periodicity in Stable Homotopy Theory*; [Balmer 2005](https://doi.org/10.1515/crll.2005.2005.588.149), *The spectrum of prime ideals in tensor triangulated categories*; [Hopkins & Smith 1998](https://doi.org/10.2307/120991), *Nilpotence and Stable Homotopy Theory II*; [Devinatz, Hopkins & Smith 1988](https://doi.org/10.2307/1971440), *Nilpotence and Stable Homotopy Theory I*


### Rational String Pontryagin Ring, Formal Witten Series, and Analytic Eisenstein Bridge

`PaperLib.AlgebraicTopology.ChromaticHomotopy.WittenStringSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicTopology/ChromaticHomotopy/WittenStringSeries.lean) · 29 public theorems · 7 definitions · 999 lines

This module defines the rational String Pontryagin cohomology ring $\mathbb{Q}[p_2, p_3, p_4, \dots]$ (with $p_1 = 0$ corresponding to $\mathrm{BO}\langle 8 \rangle$), the rational Hurwitz Eisenstein polynomials $\tilde{G}_{2n} \in \mathbb{Q}[c_4, c_6]$, the formal logarithmic and exponential Witten multiplicative series in $(\mathbb{Q}[c_4, c_6])\llbracket U \rrbracket$, the degree-$4k$ Witten characteristic class `wittenStringClass`, its evaluation on rational Pontryagin functionals `stringWittenGenusEval`, and the analytic bridge identifying $\tilde{G}_{2n}(E_4(\tau), E_6(\tau)) (2\pi i)^{2n} = G_{2n}(\tau)$ and expressing `ModularForm.wittenGenusProd` on `ModularForm.IsStringChernRoots` as the anomaly-free Eisenstein exponential.

**Main definitions**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.StringPontryaginRing`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.stringPontryaginWeight`: rational String Pontryagin algebra $\mathbb{Q}[p_2, p_3, \dots]$ with cohomological weights $|p_i| = 4i$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.eisensteinModularScaled`: rational weight-$2n$ Eisenstein polynomials $\tilde{G}_{2n} \in \mathbb{Q}[c_4, c_6]$ defined by Hurwitz's recurrence.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.wittenStringLogSeries`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.wittenStringSeries`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.wittenStringClass`, `PaperLib.AlgebraicTopology.ChromaticHomotopy.stringWittenGenusEval`: formal Witten characteristic series, multiplicative sequence with $p_1 = 0$, and Pontryagin functional evaluation.

**Main results**

- `PaperLib.AlgebraicTopology.ChromaticHomotopy.stringPontryagin_four_eq_zero`: vanishing of degree $4$ in `StringPontryaginRing`.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.stringPontryagin_dim16_linearIndep`: linear independence of $p_4$ and $p_2^2$ in weight $16$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.eisensteinModularScaled_zero`, `eisensteinModularScaled_one`, `eisensteinModularScaled_two`, `eisensteinModularScaled_three`, `eisensteinModularScaled_add_four`: base values and Hurwitz recurrence for $\tilde{G}_{2n}$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.wittenStringLogSeries_coeff`: general coefficient formula for the logarithmic Witten series.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.wittenStringClass_zero`, `wittenStringClass_one`, `wittenStringClass_two`, `wittenStringClass_three`, `wittenStringClass_two_ne_zero`, `wittenStringClass_three_ne_zero`: explicit degree-$0, 4, 8, 12$ Witten classes ($1$, $0$, $-\frac{1}{1440} c_4 p_2$, and $-\frac{1}{60480} c_6 p_3$) and nonvanishing in degrees $8$ and $12$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.stringWittenGenusEval_zero`, `stringWittenGenusEval_one`, `stringWittenGenusEval_two`, `stringWittenGenusEval_three`: evaluation formulas for degrees $0, 4, 8, 12$.
- `PaperLib.AlgebraicTopology.ChromaticHomotopy.eisensteinModularScaled_eval_eq_eisensteinG`, `wittenBosonicFactor_eq_mul_deriv_div_jacobiOddTheta`, `wittenGenusProd_eq_exp_eisenstein_of_isStringChernRoots`: analytic evaluation of $\tilde{G}_{2n}$ to $G_{2n}(\tau)$ and anomaly-free Eisenstein exponential representation of the Witten genus.

**Literature-linked results**

- *theorem, close match* — Definitions of the rational String Pontryagin cohomology ring (p_1 = 0), normalized Hurwitz Eisenstein polynomials, formal logarithmic/exponential Witten series, degree-4k Witten characteristic classes, and rational Witten genus evaluation. (6 declarations; Witten 1987; Ando, Hopkins & Strickland 2001)
- *theorem, exact match* — Proved low-degree String Pontryagin structure, Hurwitz Eisenstein recurrence, explicit degree-8 and degree-12 Witten classes, and the analytic Eisenstein exponential identity for the Witten genus on String Chern roots. (7 declarations; Ando, Hopkins & Strickland 2001; Witten 1987)

**Sources**: [Witten 1987](https://doi.org/10.1007/bf01208956), *Elliptic genera and quantum field theory*; [Ando, Hopkins & Strickland 2001](https://doi.org/10.1007/s002220100175), *Elliptic spectra, the Witten genus and the theorem of the cube*


