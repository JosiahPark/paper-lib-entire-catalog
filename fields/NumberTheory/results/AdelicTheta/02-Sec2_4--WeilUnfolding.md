# Adelic Theta — Sec2_4 – WeilUnfolding

Area `PaperLib.NumberTheory.AdelicTheta` of DeepMind's PaperLib: 87 modules, 2,865 public theorems, 799 definitions. This file is part 2 of 2 (24 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Sec2_4/LatticeCounting` | 18 | Lattice Point Counting and `S`-Unit Shell Bounds |
| `Sec2_4/ModulatedDecay` | 38 | Modulated Locally Compact Abelian Groups, Character Averaging, and Asymptotic Decay |
| `Sec2_4/SAdelicGroup` | 76 | The S-Adele Ring, S-Idele Group, and S-Idele Class Group |
| `Sec2_4/SThetaSum` | 46 | The `S`-Unit Summation Operators `Φ_{F,S}(f)` and `Φ_{F,S,ω}(f)` |
| `Sec2_4/SchwartzBruhat` | 22 | Schwartz–Bruhat Space on the S-Adele Ring |
| `Sec2_4_1` | 23 | Adelic Theta Functions over $\mathbb{Q}$ and Logarithmic Bounds Near Zero |
| `Sec2_4_1/LatticeDecay` | 4 | Multiplicative Lattice Decay Estimate |
| `Sec2_4_1/RatSAdele` | 40 | S-Local Rational Adeles, S-Ideles, and Schwartz--Bruhat Functions |
| `Sec2_4_2` | 18 | Asymptotic Behavior of $S$-Local $\theta$-Functions as $∣g∣_{K,S} \to 0^+$ |
| `Sec2_4_2/LatticeCount` | 13 | S-unit lattice-point counting and dyadic Schwartz-tail summation |
| `Sec2_4_2/SAdelicRing` | 46 | The `S`-Adele Ring, `S`-Ideles, Norm Splitting, and Compact Fundamental Sets |
| `Sec2_4_2/SchwartzBounded` | 21 | Bounded Subsets in Finest Locally Convex, Inductive Tensor, and $S$-Local Schwartz Spaces |
| `Sec2_4_3` | 17 | Growth of the `S`-Local Adelic Theta Function as `∣g∣_{K, S} → 0⁺` |
| `Sec2_4_3/ClassGroup` | 49 | The `S`-local idele class group, Haar measures, and unitary characters |
| `Sec2_4_3/LatticeBound` | 35 | Lattice-Point Shell Counting and `S`-Integer Schwartz-Sum Bounds |
| `Sec2_4_3/LocalRing` | 20 | S-local adele ring, idele group, norm splitting, and S-unit cocompactness |
| `Sec2_4_3/MellinBounds` | 31 | Real-Analytic Mellin Bounds, Dominated Convergence, and Montel Uniformity |
| `Sec2_4_3/SchwartzBruhat` | 41 | The `S`-Local Schwartz–Bruhat Space as a Strict Montel LF-Space |
| `Sec2_4_3/ThetaFunction` | 30 | The `S`-Local Adelic Theta Function and Its Analytic Properties |
| `Sec2_4_3/UnitTheta` | 34 | The `S`-Local Unit Theta Series and Its Logarithmic Growth Bounds |
| `Sec2_4_3/UnitThetaAnalysis` | 22 | Analytic Properties, Mellin FTC, `L¹` Tail Operators, and Sharpness for `S`-Unit Theta Series |
| `ThetaEstimates` | 38 | Global Adelic Theta Functions and Estimates over the Idele Classes |
| `UnramifiedCharacter` | 26 | Unramified Idele-Class Characters and `S`-Local Character Correspondences |
| `WeilUnfolding` | 32 | Weil unfolding on the norm-one idele group |

### Lattice Point Counting and `S`-Unit Shell Bounds

`PaperLib.NumberTheory.AdelicTheta.Sec2_4.LatticeCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4/LatticeCounting.lean) · 18 public theorems · 3 definitions · 986 lines

This file develops uniform lattice point-counting bounds in shifted balls for full `ℤ`-lattices, simplex cone counting bounds in the `S`-unit logarithmic lattice `TauCeti.NumberField.SUnit.unitLattice S`, shell-summation power bounds over `S`-units with exponential archimedean excess decay, and two-regime global `t^{ε/2}` estimates.

**Main declarations**

- `NumberField.AdelicTheta.SUnitDecay.finite_int_Icc_real`, `NumberField.AdelicTheta.SUnitDecay.ncard_int_Icc_real_le`: finiteness and explicit cardinality bound for integers inside a real closed interval.
- `NumberField.AdelicTheta.SUnitDecay.exists_ncard_lattice_inter_closedBall_le`: uniform polynomial bound in the radius `R` (independent of the shift `ξ`) on the number of points of a full `ℤ`-lattice in a shifted closed ball.
- `NumberField.AdelicTheta.SUnitDecay.finite_sUnit_torsion`, `NumberField.AdelicTheta.SUnitDecay.sUnitTorsionCard`, `NumberField.AdelicTheta.SUnitDecay.sUnitTorsionCard_pos`, `NumberField.AdelicTheta.SUnitDecay.finite_sUnit_logEmbedding_fiber`, `NumberField.AdelicTheta.SUnitDecay.ncard_sUnit_logEmbedding_fiber_le`: finiteness and uniform fiber bound for the `S`-unit logarithmic embedding.
- `NumberField.AdelicTheta.SUnitDecay.sUnitLogCone`, `NumberField.AdelicTheta.SUnitDecay.mem_sUnitLogCone_iff`, `NumberField.AdelicTheta.SUnitDecay.sUnitLogCone_eq_empty_of_sum_neg`, `NumberField.AdelicTheta.SUnitDecay.exists_ncard_sUnitLogCone_le`: `S`-unit logarithmic cone and its polynomial point count in the excess `(∑ w, U_inf w) + (∑ v, U_fin v)`.
- `NumberField.AdelicTheta.SUnitDecay.maxArchLogExcess`, `NumberField.AdelicTheta.SUnitDecay.maxArchLogExcess_nonneg`, `NumberField.AdelicTheta.SUnitDecay.le_add_maxArchLogExcess`, `NumberField.AdelicTheta.SUnitDecay.summable_pow_mul_exp_neg`, `NumberField.AdelicTheta.SUnitDecay.exists_tsum_sUnit_exp_decay_bounds`: maximal archimedean logarithmic excess and the master shell-summation bounds for `S`-unit sums with exponential decay.
- `NumberField.AdelicTheta.SUnitDecay.exists_poly_log_mul_rpow_le`, `NumberField.AdelicTheta.SUnitDecay.exists_exp_decay_mul_rpow_le`, `NumberField.AdelicTheta.SUnitDecay.exists_uniform_rpow_half_bound_of_log_and_exp`: small- and large-norm power-absorption inequalities yielding uniform `t^{ε/2}` bounds over `t > 0`.

**Literature-linked results**

- *theorem, close match* — Proves cocompactness, polynomial norm-shell counting bounds, rapid tail-decay estimates, and absolute convergence of lattice sums in `PaperLib.NumberTheory.AdelicTheta.Sec2_4.LatticeCounting`. (18 declarations; Davenport 1951; De Loera, Hemmecke, Tauzer & Yoshida 2004; Meyer 2005; Connes 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*; [De Loera, Hemmecke, Tauzer & Yoshida 2004](https://doi.org/10.1016/j.jsc.2003.04.003), *Effective lattice point counting in rational convex polytopes*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*


### Modulated Locally Compact Abelian Groups, Character Averaging, and Asymptotic Decay

`PaperLib.NumberTheory.AdelicTheta.Sec2_4.ModulatedDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4/ModulatedDecay.lean) · 38 public theorems · 8 definitions · 733 lines

This module develops the abstract modulated topological group framework used in adelic harmonic analysis: a commutative topological group `G` equipped with a continuous norm homomorphism `ν : G →ₜ* ℝ≥0ˣ`, its closed norm-one subgroup `G¹ = ker ν`, and a continuous homomorphic section `τ : ℝ≥0ˣ →ₜ* G` splitting `G ≃ₜ* G¹ × ℝ≥0ˣ`.

**Main declarations**

- `NumberField.AdelicTheta.SUnitDecay.normOneSubgroup`, `NumberField.AdelicTheta.SUnitDecay.mem_normOneSubgroup_iff`, `NumberField.AdelicTheta.SUnitDecay.isClosed_normOneSubgroup`, `NumberField.AdelicTheta.SUnitDecay.modulatedProdEquiv`, `NumberField.AdelicTheta.SUnitDecay.modulated_decomp`: norm-one subgroup and topological group splitting along a continuous homomorphic section.
- `NumberField.AdelicTheta.SUnitDecay.normZeroPlusFilter`, `NumberField.AdelicTheta.SUnitDecay.posRealZeroPlusFilter`, `NumberField.AdelicTheta.SUnitDecay.tendsto_normZeroPlusFilter_nhds_zero_iff`: filters for `|g| → 0+` and `t → 0+`.
- `NumberField.AdelicTheta.SUnitDecay.norm_mul_rpow_le_mul_rpow_half`, `NumberField.AdelicTheta.SUnitDecay.norm_section_mul_rpow_le_of_global_bound`, `NumberField.AdelicTheta.SUnitDecay.tendsto_rpow_mul_zero_of_section_half_bound`, `NumberField.AdelicTheta.SUnitDecay.isLittleO_rpow_mul_one_of_section_half_bound`, `NumberField.AdelicTheta.SUnitDecay.tendsto_sSup_section_mul_rpow_zero`, `NumberField.AdelicTheta.SUnitDecay.tendsto_rpow_mul_zero_of_half_bound`, `NumberField.AdelicTheta.SUnitDecay.isLittleO_rpow_mul_one_of_half_bound`: asymptotic little-o decay from uniform half-exponent bounds.
- `NumberField.AdelicTheta.SUnitDecay.norm_continuousMonoidHom_eq_one_of_compactSpace`, `NumberField.AdelicTheta.SUnitDecay.norm_inv_continuousMonoidHom_eq_one_of_compactSpace`, `NumberField.AdelicTheta.SUnitDecay.compactProbHaar`, `NumberField.AdelicTheta.SUnitDecay.compactProbHaar_univ`, `NumberField.AdelicTheta.SUnitDecay.charTwistAvg`, `NumberField.AdelicTheta.SUnitDecay.charTwistAvg_mul_normOne`, `NumberField.AdelicTheta.SUnitDecay.norm_charTwistAvg_le`, `NumberField.AdelicTheta.SUnitDecay.norm_charTwistAvg_section_mul_rpow_le`, `NumberField.AdelicTheta.SUnitDecay.tendsto_rpow_mul_charTwistAvg_zero`, `NumberField.AdelicTheta.SUnitDecay.isLittleO_rpow_mul_charTwistAvg_one`, `NumberField.AdelicTheta.SUnitDecay.tendsto_sSup_section_charTwistAvg_mul_rpow_zero`: compact-group characters, normalized Haar probability measure, and character averaging.
- `NumberField.AdelicTheta.SUnitDecay.hardySobolevWeight`, `NumberField.AdelicTheta.SUnitDecay.hardySobolevSmoothWeight`, `NumberField.AdelicTheta.SUnitDecay.hardySobolevWeight_pos`, `NumberField.AdelicTheta.SUnitDecay.hardySobolevSmoothWeight_pos`, `NumberField.AdelicTheta.SUnitDecay.continuous_hardySobolevWeight`, `NumberField.AdelicTheta.SUnitDecay.continuous_hardySobolevSmoothWeight`, `NumberField.AdelicTheta.SUnitDecay.hardySobolevWeight_le_smooth`, `NumberField.AdelicTheta.SUnitDecay.hardySobolevSmoothWeight_le_two_mul`: Hardy-Sobolev weights and their two-sided equivalence.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4.ModulatedDecay`. (40 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### The S-Adele Ring, S-Idele Group, and S-Idele Class Group

`PaperLib.NumberTheory.AdelicTheta.Sec2_4.SAdelicGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4/SAdelicGroup.lean) · 76 public theorems · 30 definitions · 1,259 lines

For a number field `F` and a finite set `S` of finite places of `F` (height-one primes of `𝓞 F`), this file develops the `S`-adele ring `𝔸_{F,S}`, the `S`-idele group `GL₁(𝔸_{F,S})`, the `S`-idelic norm `|·|_{F,S}`, and the `S`-idele class group `J_{F,S} = GL₁(𝔸_{F,S}) / O_{F,S}ˣ` together with its compact Hausdorff norm-one subgroup `J_{F,S}¹`.

**Main definitions**

- `NumberField.AdelicTheta.SUnitDecay.finitePlaces`: the finite places extracted from a finite set of places `S : Finset (TauCeti.GlobalNumberFields.Place F)`.
- `NumberField.AdelicTheta.SUnitDecay.SFiniteAdeleRing`, `NumberField.AdelicTheta.SUnitDecay.SAdeleRing`: the finite `S`-adele ring `∏_{v ∈ S} F_v` (with diagonal embedding `sFiniteAdeleAlgebraMap`) and the `S`-adele ring `𝔸_{F,S} = F_∞ × ∏_{v ∈ S} F_v`, with diagonal embedding `sAdeleRingAlgebraMap` and continuous projection `sAdeleRingProj : 𝔸[F] →+* 𝔸_{F,S}`.
- `NumberField.AdelicTheta.SUnitDecay.SIdeleGroup`: the `S`-idele group `GL₁(𝔸_{F,S}) = (𝔸_{F,S})ˣ`, with archimedean/finite projections `sIdeleInfinitePart` and `sIdeleFinitePart`, placewise coordinate homomorphisms `sIdeleInfiniteCoord` and `sIdeleFiniteCoord`, local-units product decomposition `sIdeleLocalUnitsEquiv` (with `sIdeleOfLocalUnits` and `sIdeleOfInfiniteCoord`), continuous projection `sIdeleProj` and section `ofSIdele` relating it to the full idele group, and the diagonal embedding `sUnitEmbedding` of the `S`-units `O_{F,S}ˣ` with image `sUnitSubgroup`.
- `NumberField.AdelicTheta.SUnitDecay.sIdeleNorm`: the continuous `S`-idelic norm `|·|_{F,S} : GL₁(𝔸_{F,S}) →ₜ* ℝ≥0ˣ`, its norm-one subgroup `sIdeleNormOne`, its continuous section `sIdeleNormSection` at an infinite place `w`, and the splitting `sIdeleNormProdEquivOfSection` for any continuous homomorphic section.
- `NumberField.AdelicTheta.SUnitDecay.SIdeleClassGroup`: the `S`-idele class group `J_{F,S} = GL₁(𝔸_{F,S}) / O_{F,S}ˣ`, its descended norm `sIdeleClassNorm`, its norm-one subgroup `sIdeleClassNormOne`, its continuous section `sIdeleClassNormSection`, and its splitting `sIdeleClassNormProdEquivOfSection`.

**Main results**

- `NumberField.AdelicTheta.SUnitDecay.sAdeleRingAlgebraMap_injective`: the diagonal embedding `F →+* 𝔸_{F,S}` is injective.
- `NumberField.AdelicTheta.SUnitDecay.locallyCompactSpace_sFiniteAdeleRing`, `NumberField.AdelicTheta.SUnitDecay.secondCountableTopology_sFiniteAdeleRing`, `NumberField.AdelicTheta.SUnitDecay.secondCountableTopology_infiniteAdeleRing`, `NumberField.AdelicTheta.SUnitDecay.locallyCompactSpace_sAdeleRing`, `NumberField.AdelicTheta.SUnitDecay.secondCountableTopology_sAdeleRing`, `NumberField.AdelicTheta.SUnitDecay.locallyCompactSpace_sIdeleGroup`, `NumberField.AdelicTheta.SUnitDecay.secondCountableTopology_sIdeleGroup`: local compactness and second countability of `𝔸_{F,S}`, its archimedean/finite factors, and `GL₁(𝔸_{F,S})`.
- `NumberField.AdelicTheta.SUnitDecay.sUnitEmbedding_injective`, `NumberField.AdelicTheta.SUnitDecay.isClosed_sUnitSubgroup`: the `S`-units embed as a closed discrete subgroup of `GL₁(𝔸_{F,S})`.
- `NumberField.AdelicTheta.SUnitDecay.sIdeleNorm_sUnitEmbedding`, `NumberField.AdelicTheta.SUnitDecay.log_sIdeleNorm`: the `S`-unit product formula and logarithmic expansion for the `S`-idelic norm.
- `NumberField.AdelicTheta.SUnitDecay.isCompact_sIdeleClassNormOne`, `NumberField.AdelicTheta.SUnitDecay.compactSpace_sIdeleClassNormOne`: the norm-one `S`-idele class group `J_{F,S}¹` is compact, proved via the cocompactness of the `S`-unit lattice.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4.SAdelicGroup`. (82 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### The `S`-Unit Summation Operators `Φ_{F,S}(f)` and `Φ_{F,S,ω}(f)`

`PaperLib.NumberTheory.AdelicTheta.Sec2_4.SThetaSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4/SThetaSum.lean) · 46 public theorems · 5 definitions · 1,091 lines

For a number field `F` and a finite set `S` of finite places of `F`, this file defines the normalized Haar probability measure on `J_{F,S}¹`, the `S`-unit summation operator `Φ_{F,S}(f)(g) = ∑_{u ∈ O_{F,S}ˣ} f(u g)` on `GL₁(𝔸_{F,S})` and `J_{F,S}`, and the character-averaged operator `Φ_{F,S,ω}(f)` against any continuous character `ω : J_{F,S}¹ →ₜ* ℂˣ`, together with absolute summability, continuity, polylogarithmic bounds, rapid decay at `+∞`, and uniform global norm-power bounds.

**Main declarations**

- `NumberField.AdelicTheta.SUnitDecay.sIdeleClassNormOneHaar`, `NumberField.AdelicTheta.SUnitDecay.sThetaSum`, `NumberField.AdelicTheta.SUnitDecay.sThetaSumClass`, `NumberField.AdelicTheta.SUnitDecay.sThetaSumCharClass`, `NumberField.AdelicTheta.SUnitDecay.sThetaSumChar`: normalized Haar measure on `J_{F,S}¹`, unaveraged `S`-unit theta sums, and character-averaged operators.
- `NumberField.AdelicTheta.SUnitDecay.summable_norm_sThetaSum`, `NumberField.AdelicTheta.SUnitDecay.continuous_sThetaSum`, `NumberField.AdelicTheta.SUnitDecay.continuous_sThetaSumClass`, `NumberField.AdelicTheta.SUnitDecay.integrable_sThetaSumClass_mul_inv_char`: convergence, continuity, and integrability.
- `NumberField.AdelicTheta.SUnitDecay.exists_norm_sThetaSum_le_polylog`, `NumberField.AdelicTheta.SUnitDecay.exists_norm_sThetaSum_rapid_decay`, `NumberField.AdelicTheta.SUnitDecay.exists_norm_sThetaSum_mul_rpow_half_le`, `NumberField.AdelicTheta.SUnitDecay.exists_norm_sThetaSumChar_mul_rpow_half_le`, `NumberField.AdelicTheta.SUnitDecay.exists_rpow_mul_log_weight_mul_norm_sThetaSum_le`: polylogarithmic, rapid-decay, global half-exponent, and weighted Sobolev bounds.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4.SThetaSum`. (47 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Schwartz–Bruhat Space on the S-Adele Ring

`PaperLib.NumberTheory.AdelicTheta.Sec2_4.SchwartzBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4/SchwartzBruhat.lean) · 22 public theorems · 6 definitions · 495 lines

For a number field `F` and a finite set `S` of finite places of `F`, this file develops the Schwartz–Bruhat space `𝒮(𝔸_{F,S})` of locally constant compactly supported functions on `∏_{v ∈ S} F_v` valued in the archimedean Schwartz space `𝓢(mixedSpace F, ℂ)`.

**Main definitions**

- `NumberField.AdelicTheta.SUnitDecay.SSchwartzSpace`: the `S`-adelic Schwartz–Bruhat space `𝒮(𝔸_{F,S})`, modeled as `TauCeti.localSchwartzSubmodule ((v : S) → v.1.adicCompletion F) (SchwartzMap (mixedEmbedding.mixedSpace F) ℂ)`.
- `NumberField.AdelicTheta.SUnitDecay.sSchwartzEval`: pointwise evaluation of `f ∈ 𝒮(𝔸_{F,S})` on `x ∈ 𝔸_{F,S}`.
- `NumberField.AdelicTheta.SUnitDecay.sSchwartzPureTensor`: the pure tensor `φ ⊗ ψ ∈ 𝒮(𝔸_{F,S})` attached to an archimedean Schwartz function `φ` and a finite-place Schwartz–Bruhat function `ψ`.
- `NumberField.AdelicTheta.SUnitDecay.stdArchSchwartz`, `NumberField.AdelicTheta.SUnitDecay.stdFiniteIndicator`, `NumberField.AdelicTheta.SUnitDecay.stdTestFunction`: the standard Gaussian-times-integers indicator test function in `𝒮(𝔸_{F,S})`.

**Main results**

- `NumberField.AdelicTheta.SUnitDecay.continuous_sSchwartzEval`: every `f ∈ 𝒮(𝔸_{F,S})` defines a continuous complex-valued function on `𝔸_{F,S}`.
- `NumberField.AdelicTheta.SUnitDecay.finite_range_sSchwartz` and `NumberField.AdelicTheta.SUnitDecay.exists_finset_sum_pureTensor`: every `f ∈ 𝒮(𝔸_{F,S})` takes finitely many Schwartz-function values and decomposes as a finite sum of pure tensors.
- `NumberField.AdelicTheta.SUnitDecay.exists_finite_support_bound`: every `f ∈ 𝒮(𝔸_{F,S})` vanishes outside a bounded box at the finite places in `S`.
- `NumberField.AdelicTheta.SUnitDecay.exists_arch_rapid_decay_bound`, `NumberField.AdelicTheta.SUnitDecay.completionNormalizedAbsValue_le_one_add_norm_sq`, and `NumberField.AdelicTheta.SUnitDecay.exists_exp_arch_decay_bound`: uniform archimedean rapid-decay bounds and the exponential-excess decay bound in terms of the maximum normalized infinite-place logarithm.
- `NumberField.AdelicTheta.SUnitDecay.sSchwartzEval_stdTestFunction`, `NumberField.AdelicTheta.SUnitDecay.sSchwartzEval_stdTestFunction_zero`, `NumberField.AdelicTheta.SUnitDecay.sSchwartzEval_stdTestFunction_re_nonneg`, and `NumberField.AdelicTheta.SUnitDecay.sSchwartzEval_stdTestFunction_im`: explicit evaluation, normalization at `0`, and nonnegativity of `stdTestFunction F S`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4.SchwartzBruhat`. (22 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Adelic Theta Functions over $\mathbb{Q}$ and Logarithmic Bounds Near Zero

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_1.lean) · 23 public theorems · 9 definitions · 1,110 lines

This module formalizes the rational $S$-local adelic theta function $\Phi_{\mathbb{Q}, S}(f)$, its $\omega$-isotypic components $\Phi_{\mathbb{Q}, S, \omega}(f)$ for continuous characters $\omega$ of the compact norm-one $S$-local idele class group $J_{\mathbb{Q}, S}^1$, and their logarithmic upper bounds as the $S$-local idelic norm tends to $0^+$.

**Main declarations**

- `NumberField.AdelicTheta.ratAdelicTheta`: the $S$-local adelic theta function $\Phi_{\mathbb{Q}, S}(f)(g)$.
- `NumberField.AdelicTheta.summable_norm_ratAdelicTheta_term`: absolute convergence of the theta series for every $f \in \mathcal{S}(\mathbb{A}_{\mathbb{Q}, S})$ and $g \in \mathrm{GL}_1(\mathbb{A}_{\mathbb{Q}, S})$.
- `NumberField.AdelicTheta.ratAdelicThetaClass`, `NumberField.AdelicTheta.continuous_ratAdelicTheta`, `NumberField.AdelicTheta.continuous_ratAdelicThetaClass`: $\mathcal{O}_{\mathbb{Q}, S}^\times$- invariance, descent to $J_{\mathbb{Q}, S}$, and continuity.
- `NumberField.AdelicTheta.exists_norm_ratAdelicTheta_le_log_pow`, `NumberField.AdelicTheta.exists_norm_ratAdelicTheta_le_log_pow_of_places`: the main logarithmic upper bound $\|\Phi_{\mathbb{Q}, S}(f)(g)\| \le C_f \lvert\log \lvert g \rvert_{\mathbb{Q}, S}\rvert^{|S|-1}$ as $\lvert g \rvert_{\mathbb{Q}, S} \to 0^+$.
- `NumberField.AdelicTheta.ratAdelicThetaChar`, `NumberField.AdelicTheta.exists_norm_ratAdelicThetaChar_le_log_pow`: the $\omega$-isotypic component $\Phi_{\mathbb{Q}, S, \omega}(f)$, its equivariance under $J_{\mathbb{Q}, S}^1$, and its logarithmic upper bound.
- `NumberField.AdelicTheta.ratStandardGaussian`, `NumberField.AdelicTheta.ratAdelicTheta_standardGaussian_one_ne_zero`: concrete non-vacuity witnesses showing that $\mathcal{S}(\mathbb{A}_{\mathbb{Q}, S})$ and $\Phi_{\mathbb{Q}, S}$ are nontrivially inhabited for every finite set $S_f$ of finite places of $\mathbb{Q}$.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_1`. (23 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Multiplicative Lattice Decay Estimate

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_1.LatticeDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_1/LatticeDecay.lean) · 4 public theorems · 0 definitions · 469 lines

This module establishes the elementary analytic estimate behind the logarithmic upper bound for $S$-local adelic theta functions over $\mathbb{Q}$ as the idelic norm tends to $0^+$.

**Main declarations**

- `NumberField.AdelicTheta.summable_norm_comp_pow_mul`: summability of $k \mapsto \|\phi((\prod_j a_j^{k_j}) t)\|$ on $\mathrm{Fin}\, M \to \mathbb{N}$ for $t > 0$.
- `NumberField.AdelicTheta.tsum_norm_comp_pow_mul_le_explicit`: explicit upper bound valid for $t \in (0, T]$ separating the box and geometric tail terms.
- `NumberField.AdelicTheta.exists_tsum_norm_comp_pow_mul_le_log_pow`: existence of $T_0, C_\phi > 0$ such that the lattice sum is bounded by $C_\phi \lvert\log t\rvert^M$ for $0 < t < T_0$.
- `NumberField.AdelicTheta.exists_tsum_norm_comp_pow_mul_le_log_pow_of_gt_one`: specialization for integer exponents $N > 1$ and $M \ge 1$.

**Literature-linked results**

- *theorem, close match* — Proves cocompactness, polynomial norm-shell counting bounds, rapid tail-decay estimates, and absolute convergence of lattice sums in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_1.LatticeDecay`. (4 declarations; Davenport 1951; De Loera, Hemmecke, Tauzer & Yoshida 2004; Meyer 2005; Connes 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*; [De Loera, Hemmecke, Tauzer & Yoshida 2004](https://doi.org/10.1016/j.jsc.2003.04.003), *Effective lattice point counting in rational convex polytopes*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*


### S-Local Rational Adeles, S-Ideles, and Schwartz--Bruhat Functions

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_1.RatSAdele` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_1/RatSAdele.lean) · 40 public theorems · 22 definitions · 951 lines

For a finite set $S_f$ of finite places of $\mathbb{Q}$ (representing the finite places in $S = \{\infty\} \cup S_f$, so $|S| = |S_f| + 1$), this module defines the canonical $S$-local adelic objects over $\mathbb{Q}$ directly on Mathlib's and TauCeti's genuine global completions:

- `NumberField.AdelicTheta.RatSAdele S_f`: the $S$-local rational adele ring $\mathbb{A}_{\mathbb{Q}, S} = \mathbb{Q}_\infty \times \prod_{v \in S_f} \mathbb{Q}_v$, built from `Rat.infinitePlace.Completion` and `v.adicCompletion ℚ`.
- `NumberField.AdelicTheta.RatSIdele S_f`: the $S$-local idele group $\mathrm{GL}_1(\mathbb{A}_{\mathbb{Q}, S}) = (\mathbb{A}_{\mathbb{Q}, S})^\times$.
- `NumberField.AdelicTheta.ratSIdeleNorm S_f`: the $S$-local idelic norm $\lvert \cdot \rvert_{\mathbb{Q}, S} : \mathrm{GL}_1(\mathbb{A}_{\mathbb{Q}, S}) \to \mathbb{R}_{>0}^\times$, given by $\lvert g_\infty \rvert_\infty \cdot \prod_{v \in S_f} \|g_v\|_v$, agreeing with `TauCeti.GlobalNumberFields.ideleNorm` under the canonical inclusion of $S$-local ideles into `NumberField.IdeleGroup (𝓞 ℚ) ℚ`.
- `NumberField.AdelicTheta.ratSIdeleClassNormOne S_f`: the norm-one $S$-local idele class group $J_{\mathbb{Q}, S}^1 = \ker(\lvert \cdot \rvert_{\mathbb{Q}, S}) \le \mathrm{GL}_1(\mathbb{A}_{\mathbb{Q}, S}) / \mathcal{O}_{\mathbb{Q}, S}^\times$, shown to be a compact second-countable Hausdorff topological group with canonical normalized Haar probability measure `NumberField.AdelicTheta.ratSIdeleClassNormOneHaar S_f`, so that every continuous character $\omega : J_{\mathbb{Q}, S}^1 \to \mathbb{C}^\times$ is unitary.
- `NumberField.AdelicTheta.RatSSchwartz S_f`: the Schwartz--Bruhat space $\mathcal{S}(\mathbb{A}_{\mathbb{Q}, S})$ of finite linear combinations of elementary tensors $f_\infty \otimes f_f$, where $f_\infty \in \mathcal{S}(\mathbb{R}, \mathbb{C})$ (via `NumberField.InfinitePlace.Completion.ringEquivRealOfIsReal Rat.isReal_infinitePlace`) and $f_f \in C_c^\infty(\prod_{v \in S_f} \mathbb{Q}_v, \mathbb{C})$ (`TauCeti.localSchwartz`).

**Main declarations**

- `NumberField.AdelicTheta.RatSAdele`, `NumberField.AdelicTheta.RatSIdele`: the $S$-local adele ring and idele group of $\mathbb{Q}$.
- `NumberField.AdelicTheta.ratSIdeleNorm`, `NumberField.AdelicTheta.ideleNorm_ratSIdeleToIdele`: the $S$-local idelic norm and compatibility with `TauCeti.GlobalNumberFields.ideleNorm`.
- `NumberField.AdelicTheta.ratSUnitEmbed`, `NumberField.AdelicTheta.exists_sUnit_mul_canonical`: the diagonal embedding of the rational $S$-units into $\mathrm{GL}_1(\mathbb{A}_{\mathbb{Q}, S})$, the product formula, and the fundamental domain representative of any $S$-local idele.
- `NumberField.AdelicTheta.isClosed_range_ratSUnitEmbed`, `NumberField.AdelicTheta.isCompact_ratSIdeleClassNormOne`, `NumberField.AdelicTheta.norm_apply_eq_one_of_ratSIdeleClassNormOneChar`, `NumberField.AdelicTheta.ratSIdeleClassNormOneHaar`: discreteness of $\mathcal{O}_{\mathbb{Q}, S}^\times$, compactness and Haar probability measure of $J_{\mathbb{Q}, S}^1$, and unitarity of its continuous characters.
- `NumberField.AdelicTheta.RatSSchwartz`, `NumberField.AdelicTheta.RatSSchwartz.exists_domination`: the complex vector space $\mathcal{S}(\mathbb{A}_{\mathbb{Q}, S})$ with its rapid archimedean decay and nonarchimedean compact-support domination properties.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_1.RatSAdele`. (49 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Asymptotic Behavior of $S$-Local $\theta$-Functions as $|g|_{K,S} \to 0^+$

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_2.lean) · 18 public theorems · 2 definitions · 663 lines

For a number field $K$ and a finite set $S$ of finite places of $K$ (so that the full set of considered places is $S_\infty \cup S$, of cardinality $|S_\infty| + |S|$), this module defines the $S$-local adelic theta function $$\Phi_{K,S}(f)(g) := \sum_{\xi \in \mathcal{O}_{K,S}^\times} f(\xi \cdot g)$$ on the $S$-local Schwartz--Bruhat space $\mathcal{S}(\mathbb{A}_{K,S})$ (`SSchwartz K S`) and the $S$-idele group $\mathbb{I}_{K,S} = \mathrm{GL}_1(\mathbb{A}_{K,S})$ (`SIdeles K S`), establishes its absolute convergence, $\mathcal{O}_{K,S}^\times$-invariance, and $\mathbb{C}$-linearity, and proves the uniform logarithmic asymptotic bound on von Neumann bounded subsets of $\mathcal{S}(\mathbb{A}_{K,S})$ as $|g|_{K,S} \to 0^+$:

**Main declarations**

- `NumberField.AdelicTheta.sAdeleEval`: evaluation of an $S$-local Schwartz--Bruhat function on `SAdeles K S` via the canonical homeomorphism `sAdeleToMixed`.
- `NumberField.AdelicTheta.sLocalThetaSeries`: the $S$-local theta function $\Phi_{K,S}(f)(g) = \sum_{\xi \in \mathcal{O}_{K,S}^\times} f(\xi g)$.
- `NumberField.AdelicTheta.summable_sLocalTheta_norm` and `NumberField.AdelicTheta.summable_sLocalTheta`: absolute and unconditional summability of the $S$-local theta series for every $f \in \mathcal{S}(\mathbb{A}_{K,S})$ and $g \in \mathbb{I}_{K,S}$.
- `NumberField.AdelicTheta.sLocalThetaSeries_sUnit_mul`: left invariance under the $S$-unit group $\mathcal{O}_{K,S}^\times$.
- `NumberField.AdelicTheta.sLocalTheta_zero`, `NumberField.AdelicTheta.sLocalTheta_add`, `NumberField.AdelicTheta.sLocalTheta_smul`: $\mathbb{C}$-linearity of $f \mapsto \Phi_{K,S}(f)(g)$.
- `NumberField.AdelicTheta.exists_sUnit_indicator_count_le`: uniform logarithmic upper bound for the $S$-unit lattice count in a scaled archimedean box times the finite integral subring $\widehat{\mathcal{O}}_{K,S}$.
- `NumberField.AdelicTheta.exists_norm_sLocalTheta_le_of_isVonNBounded`: uniform asymptotic bound $\|\Phi_{K,S}(f)(g)\| \le C_{B,1} |\log |g|_{K,S}|^{|S_\infty| + |S| - 1} + C_{B,2}$ for all $f \in B$ and all $g \in \mathbb{I}_{K,S}$ with $|g|_{K,S} < 1$.
- `NumberField.AdelicTheta.exists_norm_sLocalTheta_le_of_norm_ge`: uniform constant bound for $f \in B$ and $|g|_{K,S} \ge t_0 > 0$ (covering compact norm intervals $[t_0, t_1]$ and the $|g|_{K,S} \ge 1$ regime).
- `NumberField.AdelicTheta.exists_nontrivial_sLocalTheta_rat`: concrete non-vacuity check on $K = \mathbb{Q}$, $S = \emptyset$.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_2`. (18 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### S-unit lattice-point counting and dyadic Schwartz-tail summation

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_2.LatticeCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_2/LatticeCount.lean) · 13 public theorems · 2 definitions · 1,167 lines

This module develops the lattice-point counting estimates for the group of `S`-units of a number field `K` and the resulting dyadic shell summation bounds for rapidly decaying archimedean weights over `S`-units.

**Main definitions and results**

- `NumberField.AdelicTheta.sUnitRank_eq`: the rank identity `NumberField.Units.rank K + #S = Fintype.card (InfinitePlace K) + #S - 1`.
- `NumberField.AdelicTheta.instFiniteTorsionSUnit`: the torsion subgroup of the `S`-units of `K` is finite.
- `NumberField.AdelicTheta.finite_preimage_logEmbedding_singleton` and `NumberField.AdelicTheta.ncard_preimage_logEmbedding_le`: fibers of the `S`-logarithmic embedding are finite with cardinality bounded by the order of the torsion subgroup.
- `NumberField.AdelicTheta.ncard_int_box_le`: box-counting bound for `ℤ^ι`.
- `NumberField.AdelicTheta.exists_ncard_unitLattice_ball_le`: ball-counting bound for `TauCeti.NumberField.SUnit.unitLattice S` uniform in the center and radius.
- `NumberField.AdelicTheta.sUnitBox`, `NumberField.AdelicTheta.sUnitBox_eq_empty_of_prod_lt_one`, `NumberField.AdelicTheta.finite_sUnitBox`, `NumberField.AdelicTheta.exists_ncard_sUnitBox_le`, and `NumberField.AdelicTheta.exists_ncard_sUnitBox_le_of_one_le`: box counting for `S`-units with uniform polynomial-in-logarithm bounds.
- `NumberField.AdelicTheta.exists_summable_and_tsum_sUnit_decay_le` and `NumberField.AdelicTheta.exists_summable_and_tsum_sUnit_decay_scaled_le`: dyadic shell summation bounds for rapidly decaying archimedean weights over `S`-units.
- `NumberField.AdelicTheta.ncard_sUnitBox_rat_empty`: concrete verification on `K = ℚ`, `S = ∅`.

**Literature-linked results**

- *theorem, close match* — Proves cocompactness, polynomial norm-shell counting bounds, rapid tail-decay estimates, and absolute convergence of lattice sums in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_2.LatticeCount`. (14 declarations; Davenport 1951; De Loera, Hemmecke, Tauzer & Yoshida 2004; Meyer 2005; Connes 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*; [De Loera, Hemmecke, Tauzer & Yoshida 2004](https://doi.org/10.1016/j.jsc.2003.04.003), *Effective lattice point counting in rational convex polytopes*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*


### The `S`-Adele Ring, `S`-Ideles, Norm Splitting, and Compact Fundamental Sets

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_2.SAdelicRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_2/SAdelicRing.lean) · 46 public theorems · 15 definitions · 1,010 lines

For a number field `K` and a finite set `S` of finite places (`HeightOneSpectrum (𝓞 K)`), this module develops the topological ring of `S`-adeles `𝔸_{K,S} = K_∞ × ∏_{v ∈ S} K_v` and its unit group of `S`-ideles `𝕀_{K,S} = 𝔸_{K,S}ˣ` directly on top of Mathlib's `InfiniteAdeleRing K` and `v.adicCompletion K` together with TauCeti's archimedean completions, `S`-unit lattice, and nonarchimedean local-field compactness infrastructure.

**Main definitions**

- `NumberField.AdelicTheta.FiniteSAdeles`: the finite `S`-adele product `∏_{v ∈ S} K_v`.
- `NumberField.AdelicTheta.SAdeles`: the `S`-adele ring `K_∞ × ∏_{v ∈ S} K_v`.
- `NumberField.AdelicTheta.sFiniteIntegers`: the compact open integral subring `∏_{v ∈ S} 𝒪_v`.
- `NumberField.AdelicTheta.sAdeleEmbedding`: the diagonal ring embedding `K →+* SAdeles K S`.
- `NumberField.AdelicTheta.SIdeles`: the `S`-idele group `(SAdeles K S)ˣ`.
- `NumberField.AdelicTheta.sIdeleUnitEmbedding`, `NumberField.AdelicTheta.sUnitToSIdele`: the diagonal embeddings of `Kˣ` and of the `S`-unit group `S.unit K` into `SIdeles K S`.
- `NumberField.AdelicTheta.sAdeleToMixed`: the homeomorphism `SAdeles K S ≃ₜ mixedEmbedding.mixedSpace K × FiniteSAdeles K S`.
- `NumberField.AdelicTheta.sIdeleNormAux`, `NumberField.AdelicTheta.sIdeleNorm`, `NumberField.AdelicTheta.sIdelesNormOne`: the continuous `S`-idelic norm homomorphism `SIdeles K S →* ℝ≥0ˣ` and its norm-one kernel subgroup.
- `NumberField.AdelicTheta.sIdeleNormSection`: the continuous homomorphic section `ℝ≥0ˣ →ₜ* SIdeles K S` placing `t ^ [K : ℚ]⁻¹` at every infinite place and `1` at every `v ∈ S`.
- `NumberField.AdelicTheta.natScaleFiniteSAdeles`, `NumberField.AdelicTheta.sIdeleOfPosNat`: scaling of `FiniteSAdeles K S` by a positive natural number `N` and the corresponding `S`-idele.

**Main results**

- `NumberField.AdelicTheta.isCompact_sFiniteIntegers`, `NumberField.AdelicTheta.isOpen_sFiniteIntegers`, `NumberField.AdelicTheta.isClosed_sFiniteIntegers`: `∏_{v ∈ S} 𝒪_v` is compact and open.
- `NumberField.AdelicTheta.sIdeleNorm_sUnitToSIdele`: the `S`-unit product formula on `SIdeles K S`.
- `NumberField.AdelicTheta.sIdeleNorm_sIdeleNormSection`, `NumberField.AdelicTheta.sIdeleNorm_surjective`, `NumberField.AdelicTheta.sIdele_eq_section_mul_normOne`: the `S`-idelic norm splitting.
- `NumberField.AdelicTheta.exists_pos_bounds_of_isCompact_sIdeles`: uniform positive two-sided norm bounds on any compact subset of `SIdeles K S`.
- `NumberField.AdelicTheta.exists_compact_fundamentalSet_sIdelesNormOne`: existence of a compact fundamental set for the `S`-unit action on `sIdelesNormOne K S` with explicit two-sided place-norm bounds.
- `NumberField.AdelicTheta.exists_pos_nat_mul_mem_sFiniteIntegers_of_isCompact`: denominator clearing by a single positive natural number `N` on any compact subset of `FiniteSAdeles K S`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_2.SAdelicRing`. (46 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Bounded Subsets in Finest Locally Convex, Inductive Tensor, and $S$-Local Schwartz Spaces

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_2.SchwartzBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_2/SchwartzBounded.lean) · 21 public theorems · 4 definitions · 878 lines

This module establishes the locally convex boundedness and uniform rapid-decay infrastructure underlying the adelic theta and $S$-local Schwartz--Bruhat analysis:

1. **Finest locally convex topology**: every von Neumann bounded subset of a real or complex vector space endowed with `TauCeti.finestLocallyConvexTopology` is contained in a finite-dimensional subspace (`exists_fg_subset_of_isVonNBounded_finestLocallyConvex_real`, `exists_fg_subset_of_isVonNBounded_finestLocallyConvex`).
2. **Uniform Schwartz decay**: every von Neumann bounded subset of $\mathcal{S}(E, \mathbb{C})$ admits uniform polynomial decay bounds, specializing on the mixed space of a number field $K$ to uniform product decay over all infinite places (`exists_uniform_pow_mul_norm_le_of_isVonNBounded_schwartz`, `exists_uniform_place_decay_of_isVonNBounded_schwartz`).
3. **Inductive tensor product topology and bounded-set factorization**: on $E \otimes_{\mathbb{C}} V$ with its canonical final locally convex topology `inductiveTensorTopology E V` (for a Hausdorff locally convex space $E$ and a complex vector space $V$), every von Neumann bounded subset factors into finite sums over a fixed finite family in $V$ with coefficients in a single von Neumann bounded subset of $E$, and hence lies in the absolutely convex hull of a bounded pure-tensor set (`exists_finset_isVonNBounded_of_isVonNBounded_inductiveTensor`, `exists_subset_absConvexHull_of_isVonNBounded_inductiveTensor`), while tensor products of continuous and linear maps remain continuous (`continuous_tensorProduct_map`).
4. **$S$-local Schwartz--Bruhat space**: for a number field $K$ and a finite set $S$ of finite places, every von Neumann bounded subset of `SSchwartz K S` is uniformly supported in a single compact subset of $\prod_{v \in S} K_v$ and satisfies uniform rapid decay across all infinite places (`exists_isCompact_and_uniform_decay_of_isVonNBounded_sSchwartz`), and `SSchwartz K S` contains a nonzero element (`exists_nonzero_sSchwartz`).

**Main declarations**

- `NumberField.AdelicTheta.exists_fg_subset_of_isVonNBounded_finestLocallyConvex_real`
- `NumberField.AdelicTheta.exists_fg_subset_of_isVonNBounded_finestLocallyConvex`
- `NumberField.AdelicTheta.exists_uniform_pow_mul_norm_le_of_isVonNBounded_schwartz`
- `NumberField.AdelicTheta.exists_uniform_pow_mul_norm_le_of_isVonNBounded_schwartz_real`
- `NumberField.AdelicTheta.exists_uniform_place_decay_of_isVonNBounded_schwartz`
- `NumberField.AdelicTheta.inductiveTensorTopology`
- `NumberField.AdelicTheta.continuous_tensorProduct_map`
- `NumberField.AdelicTheta.exists_finset_isVonNBounded_of_isVonNBounded_inductiveTensor`
- `NumberField.AdelicTheta.exists_subset_absConvexHull_of_isVonNBounded_inductiveTensor`
- `NumberField.AdelicTheta.SSchwartz`, `NumberField.AdelicTheta.sSchwartzTopology`, `NumberField.AdelicTheta.evalSSchwartz`
- `NumberField.AdelicTheta.exists_isCompact_and_uniform_decay_of_isVonNBounded_sSchwartz`
- `NumberField.AdelicTheta.exists_nonzero_sSchwartz`

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_2.SchwartzBounded`. (21 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Growth of the `S`-Local Adelic Theta Function as `|g|_{K, S} → 0⁺`

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3.lean) · 17 public theorems · 3 definitions · 890 lines

Building on `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.ThetaFunction` (and its publicly exported `LocalRing`, `ClassGroup`, `SchwartzBruhat`, `LatticeBound`, and `MellinBounds` submodules), this module establishes the main growth estimates for the `S`-local adelic theta function $\Phi_{K, S}(f)$ and its character-twisted averages $\Phi_{K, S, \omega}(f)$ on the `S`-local idele group $\mathbb{A}_{K, S}^\times$, together with the continuous weighted-tail operator into $L^1(J_{K, S}, \mu_{K, S})$ and the radial multiplicative fundamental-theorem-of-calculus inequality (under standard Lean axioms). The companion pure `S`-unit theta series and sharpness witnesses reside separately in `UnitTheta` and `UnitThetaAnalysis`.

**Main declarations**

- **Weighted tail operator in `L¹(J_{K, S}, μ_{K, S})` and Montel uniformity**: `thetaWeightedTail`, `exists_level_integral_Ioi_bound`, `integrableOn_sLocalAdelicTheta_Ioi_of_level`, `exists_level_integral_Ioi_ge_bound`, `memLp_one_thetaWeightedTail`, `thetaTailL1CLM`, `norm_thetaTailL1CLM_eq`, `bddAbove_thetaTailL1CLM_of_isVonNBounded`.
- **Ray decay, Mellin FTC inequality, and compact-orbit bound**: `tendsto_rpow_smul_sLocalAdelicTheta_section_zero`, `norm_sLocalAdelicTheta_mul_rpow_le_integral_Ioi`, `exists_sLocalAdelicTheta_mul_rpow_le_of_compact_orbit`.
- **Main growth bounds as `|g|_{K, S} → 0⁺` and uniformity on bounded families**: `sLocalAdelicTheta_mul_rpow_le`, `sLocalAdelicTheta_mul_rpow_isBigO`, `sLocalAdelicThetaChar_mul_rpow_le`, `sLocalAdelicThetaChar_mul_rpow_isBigO`, `exists_uniform_bound_sLocalAdelicTheta_of_isVonNBounded`, `exists_threshold_bound_sLocalAdelicTheta_of_isVonNBounded`, `exists_uniform_bound_sLocalAdelicTheta_lt_one_of_isVonNBounded`.
- **Concrete non-vacuity on `ℚ` with `S = ∅`**: `rat_empty_sec2_4_3_nonvacuity`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3`. (17 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### The `S`-local idele class group, Haar measures, and unitary characters

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.ClassGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/ClassGroup.lean) · 49 public theorems · 16 definitions · 993 lines

Flags: 1 formalization caveat

For a number field `K` and a finite set `S` of finite places of `K`, the `S`-units `𝒪_{K, S}ˣ` embed diagonally as a discrete closed subgroup of `𝔸_{K, S}ˣ` (`sUnitSubgroup`) and of `(𝔸_{K, S}ˣ)¹` (`sUnitNormOneSubgroup`). The quotients are the `S`-local idele class group `J_{K, S} = 𝔸_{K, S}ˣ / 𝒪_{K, S}ˣ` (`SLocalIdeleClassGroup`) and its compact, Hausdorff, second-countable norm-one subgroup `J_{K, S}¹ = (𝔸_{K, S}ˣ)¹ / 𝒪_{K, S}ˣ` (`SLocalNormOneClassGroup`), equipped with normalized Haar probability measure `μ_{K, S, 1}` (`sLocalNormOneHaar`).

**Main definitions**

- `NumberField.AdelicTheta.Sec243.sUnitSubgroup`, `NumberField.AdelicTheta.Sec243.sUnitNormOneSubgroup`
- `NumberField.AdelicTheta.Sec243.SLocalIdeleClassGroup`, `NumberField.AdelicTheta.Sec243.SLocalNormOneClassGroup`
- `NumberField.AdelicTheta.Sec243.sLocalIdeleClassNorm`, `NumberField.AdelicTheta.Sec243.sLocalClassNormSection`, `NumberField.AdelicTheta.Sec243.sLocalNormOneInclusion`, `NumberField.AdelicTheta.Sec243.sLocalClassNormOneProdEquiv`
- `NumberField.AdelicTheta.Sec243.posRealExpHomeomorph`, `NumberField.AdelicTheta.Sec243.posRealOfPos`, `NumberField.AdelicTheta.Sec243.posRealHaar`
- `NumberField.AdelicTheta.Sec243.sLocalNormOneHaar`, `NumberField.AdelicTheta.Sec243.sLocalClassMeasure`

**Main results**

- `NumberField.AdelicTheta.Sec243.discreteTopology_sUnitSubgroup`, `NumberField.AdelicTheta.Sec243.isClosed_sUnitSubgroup`, `NumberField.AdelicTheta.Sec243.isClosed_sUnitNormOneSubgroup`
- `NumberField.AdelicTheta.Sec243.instT2SpaceSLocalNormOneClassGroup`, `NumberField.AdelicTheta.Sec243.instCompactSpaceSLocalNormOneClassGroup`, `NumberField.AdelicTheta.Sec243.instSecondCountableTopologySLocalNormOneClassGroup`
- `NumberField.AdelicTheta.Sec243.integral_posRealHaar`, `NumberField.AdelicTheta.Sec243.setIntegral_posRealHaar_ge`, `NumberField.AdelicTheta.Sec243.setIntegral_posRealHaar_lt`, `NumberField.AdelicTheta.Sec243.integral_sLocalClassMeasure`, `NumberField.AdelicTheta.Sec243.setIntegral_sLocalClassMeasure_norm_ge`, `NumberField.AdelicTheta.Sec243.setIntegral_sLocalClassMeasure_norm_lt`
- `NumberField.AdelicTheta.Sec243.norm_continuousMonoidHom_eq_one_of_compact`, `NumberField.AdelicTheta.Sec243.norm_sLocalNormOneChar_eq_one`
- `NumberField.AdelicTheta.Sec243.rat_empty_classGroup_nonvacuity`

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.ClassGroup`. (70 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Lattice-Point Shell Counting and `S`-Integer Schwartz-Sum Bounds

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.LatticeBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/LatticeBound.lean) · 35 public theorems · 11 definitions · 992 lines

This module provides elementary `ℤ^d` shell-counting and telescoping tail bounds and applies them to bounded `S`-integer subsets in `NumberField.mixedEmbedding.mixedSpace K` of a number field `K`.

**Main declarations**

- **Integer sup-norm, cubes, shells, and telescoping tail bounds on `ℤ^d`**: `intSupNorm`, `intSupNorm_eq_zero_iff`, `intCube`, `mem_intCube_iff`, `card_intCube`, `card_intSupNorm_le`, `intShell`, `mem_intShell_iff`, `intShell_eq_sdiff`, `card_intShell_eq`, `card_intShell_le`, `card_intShell_le_real`, `summable_intLattice_iff_shells`, `tsum_intLattice_eq_tsum_shells`, `tsum_inv_sq_tail_le`, `summable_intSupNorm_inv_pow`, `tsum_intSupNorm_inv_pow_le`, `tsum_intLattice_scaled_le`.
- **Bounded `S`-integer sets as bi-Lipschitz sublattices of `ℤ^[K : ℚ]`**: `SIntegers`, `sIntegerBoundedSet`, `mem_sIntegerBoundedSet_iff`, `mem_sIntegerBoundedSet_iff_mem_sLocalCompactBall`, `exists_den_mul_mem_ringOfIntegers`, `sIntegerToIntVec`, `sIntegerToIntVec_injective`, `sIntegerToIntVec_eq_zero_iff`, `exists_sIntegerToIntVec_norm_bounds`, `exists_sIntegerBoundedSet_intVec_embedding`, `exists_sIntegerBoundedSet_of_isCompact_sLocalIdeleNormOne`.
- **Master Schwartz-sum bounds over `S`-integers**: `exists_sInteger_schwartz_small_t_bound`, `exists_sInteger_schwartz_large_t_bound`, `exists_sInteger_schwartz_weierstrass_majorant`.
- **Non-vacuity check**: `rat_empty_latticeBound_nonvacuity`.

**Literature-linked results**

- *theorem, close match* — Proves cocompactness, polynomial norm-shell counting bounds, rapid tail-decay estimates, and absolute convergence of lattice sums in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.LatticeBound`. (35 declarations; Davenport 1951; De Loera, Hemmecke, Tauzer & Yoshida 2004; Meyer 2005; Connes 1999)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Cohen 1993](https://doi.org/10.1007/978-3-662-02945-9), *A Course in Computational Algebraic Number Theory*; [Lang 1994](https://doi.org/10.1007/978-1-4612-0853-2), *Algebraic Number Theory*; [Davenport 1951](https://doi.org/10.1112/jlms/s1-26.3.179), *On a Principle of Lipschitz*; [De Loera, Hemmecke, Tauzer & Yoshida 2004](https://doi.org/10.1016/j.jsc.2003.04.003), *Effective lattice point counting in rational convex polytopes*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*


### S-local adele ring, idele group, norm splitting, and S-unit cocompactness

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.LocalRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/LocalRing.lean) · 20 public theorems · 11 definitions · 960 lines

For a number field `K` and a finite set `S` of finite places of `K`, the `S`-local adele ring is `𝔸_{K, S} = K_∞ × ∏_{v ∈ S} K_v` (`NumberField.AdelicTheta.Sec243.SLocalAdeleRing`), and the `S`-local idele group is its unit group `𝔸_{K, S}ˣ` (`NumberField.AdelicTheta.Sec243.SLocalIdeleGroup`). Both are locally compact, Hausdorff, and second countable.

**Main definitions**

- `NumberField.AdelicTheta.Sec243.SLocalFiniteRing`: the finite-place product `∏_{v ∈ S} K_v`.
- `NumberField.AdelicTheta.Sec243.SLocalAdeleRing`: the `S`-local adele ring `K_∞ × ∏_{v ∈ S} K_v`.
- `NumberField.AdelicTheta.Sec243.SLocalIdeleGroup`: the `S`-local idele group `(𝔸_{K, S})ˣ`.
- `NumberField.AdelicTheta.Sec243.sLocalIdeleNorm`: the `S`-local idele norm `𝔸_{K, S}ˣ →* ℝ>0`.
- `NumberField.AdelicTheta.Sec243.sLocalIdeleNormOne`: the closed norm-one subgroup `(𝔸_{K, S}ˣ)¹`.
- `NumberField.AdelicTheta.Sec243.sLocalNormSection`: the canonical diagonal real section `ℝ>0 →ₜ* 𝔸_{K, S}ˣ`.
- `NumberField.AdelicTheta.Sec243.sLocalNormOneProdEquiv`: the topological group splitting `𝔸_{K, S}ˣ ≃ₜ* (𝔸_{K, S}ˣ)¹ × ℝ>0`.
- `NumberField.AdelicTheta.Sec243.sUnitEmbedding` and `NumberField.AdelicTheta.Sec243.sUnitNormOneEmbedding`: the diagonal embeddings of the `S`-units into `𝔸_{K, S}ˣ` and `(𝔸_{K, S}ˣ)¹`.

**Main results**

- `NumberField.AdelicTheta.Sec243.continuous_sLocalIdeleNorm`: the `S`-local idele norm is continuous.
- `NumberField.AdelicTheta.Sec243.isClosed_sLocalIdeleNormOne`: the norm-one subgroup is closed.
- `NumberField.AdelicTheta.Sec243.ringEquiv_mixedSpace_sLocalNormSection_mul`: multiplication by the canonical section acts on the mixed space by scalar multiplication by `t ^ ([K : ℚ]⁻¹)`.
- `NumberField.AdelicTheta.Sec243.sLocalIdeleNorm_sLocalNormSection` and `NumberField.AdelicTheta.Sec243.sLocalIdeleNorm_surjective`: the section is right inverse to the norm.
- `NumberField.AdelicTheta.Sec243.sLocalIdeleNorm_sUnitEmbedding`: every `S`-unit has `S`-local idele norm `1`.
- `NumberField.AdelicTheta.Sec243.exists_isCompact_sLocalIdeleNormOne_sUnit_cover`: existence of a compact subset of `(𝔸_{K, S}ˣ)¹` with nonempty interior whose `S`-unit translates cover `(𝔸_{K, S}ˣ)¹`.
- `NumberField.AdelicTheta.Sec243.exists_bounds_of_isCompact_sLocalIdeleNormOne`: uniform positive lower and upper bounds on local norms and on the mixed-space action over any compact subset of `(𝔸_{K, S}ˣ)¹`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.LocalRing`. (24 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Real-Analytic Mellin Bounds, Dominated Convergence, and Montel Uniformity

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.MellinBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/MellinBounds.lean) · 31 public theorems · 0 definitions · 745 lines

General real-analytic, measure-theoretic, and locally convex functional-analytic tools supporting uniform polynomial-rate estimates for functions on $(0, \infty)$ under multiplicative differentiation $x \partial_x$, compact-orbit averaging, and locally convex inductive-limit uniformity.

**Main declarations**

- **Fundamental theorem of calculus and Mellin-derivative pointwise bounds**: `hasDerivAt_rpow_smul`, `norm_mul_rpow_le_integral_Ioi_of_hasDerivAt`, `tendsto_rpow_smul_zero_of_eventually_le_neg_rpow`, `tendsto_rpow_smul_zero_of_isBigO_neg_pow`, `tendsto_rpow_smul_zero_of_rapid_decay`, `integrableOn_Ioi_iff_Ioc_and_Ioi`, `integrableOn_Ioi_of_Ioc_and_Ioi`, `setIntegral_Ioi_eq_add`, `integral_Ioc_rpow_sub_one`, `integral_Ioc_rpow_sub_one_le`, `integral_Ioc_rpow_sub_one_le_of_rpow`, `integral_Ioi_rpow_le`, `integrableOn_Ioi_rpow_sub_one_of_rpow_bounds`, `integrableOn_Ioi_rpow_sub_one_of_bounds`, `setIntegral_Ioi_norm_mul_rpow_sub_one_le_of_rpow_bounds`, `setIntegral_Ioi_norm_mul_rpow_sub_one_le_of_bounds`.
- **Dominated convergence, compact-orbit uniform bounds, and character averaging**: `continuousOn_setIntegral_Ioi_of_dominated`, `tendsto_setIntegral_Ioi_of_dominated`, `exists_uniform_rpow_bound_of_bddAbove_orbit`, `exists_uniform_rpow_bound_of_compact_orbit`, `norm_integral_mul_char_le`.
- **Locally convex final topologies, Montel boundedness, and threshold extension**: `continuous_of_seqContinuous_finalLocallyConvexTopology`, `continuous_of_seqContinuous_of_eq_finalLocallyConvexTopology`, `bddAbove_image_of_isCompact_closure`, `bddAbove_norm_image_of_isVonNBounded_clm`, `isVonNBounded_closure_of_polynormable`, `bddAbove_continuous_of_isSchwartzSpace_isVonNBounded`, `uniform_rpow_bound_extend_to_one`, `uniform_rpow_bound_extend_to_one_of_norm_le`.
- **Concrete non-vacuity instantiation**: `exp_neg_mul_rpow_one_le_integral_Ioi`, `exp_neg_mul_le_two`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.MellinBounds`. (31 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### The `S`-Local Schwartz–Bruhat Space as a Strict Montel LF-Space

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.SchwartzBruhat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/SchwartzBruhat.lean) · 41 public theorems · 21 definitions · 992 lines

This module constructs the canonical `S`-local Schwartz–Bruhat space $\mathcal{S}(\mathbb{A}_{K, S})$ (`NumberField.AdelicTheta.Sec243.SLocalSchwartz K S`) for a number field `K` and a finite set `S` of finite places of `K`, equips it with its strict LF locally convex topology as the countable inductive limit of the Fréchet–Montel level spaces `SLocalSchwartzLevel K S n`, establishes strict LF regularity and the Montel (Heine–Borel) property, and constructs the continuous Euler / radial derivative operator `sLocalEulerDeriv`.

**Main declarations**

- **Finite `S`-adic balls, open compact subgroups, and finite quotients**: `sLocalCompactBall`, `sLocalCompactSubgroup`, `isCompact_sLocalCompactBall`, `isOpen_sLocalCompactSubgroup`, `sLocalCompactSubgroup_le_ball`, `sLocalCompactBall_mono`, `sLocalCompactSubgroup_antitone`, `SLocalFinQuot`, `instFiniteSLocalFinQuot`.
- **The `S`-local Schwartz–Bruhat space and level subspaces**: `SLocalSchwartz`, `SLocalSchwartz.evalAt`, `SLocalSchwartzLevel`, `sLocalSchwartzLevelEquiv`, `sLocalLevelEmbed`, `instUniformSpaceSLocalSchwartz`, `sLocalSchwartzLevelCLE`, `sLocalProj`, `topologicalSpace_eq_finalLocallyConvexTopology_level`.
- **Strict LF regularity, Montel compactness, and sequential continuity**: `isCompact_closure_of_isVonNBounded_level`, `isVonNBounded_iff_exists_level`, `isCompact_closure_of_isVonNBounded`, `continuous_of_seqContinuous`.
- **Euler / radial derivative operator**: `radialDerivCLM`, `radialDerivCLM_apply`, `eulerDerivArchCLM`, `eulerDerivArchCLM_apply`, `hasDerivAt_rpow_eval_arch`, `sLocalEulerDeriv`, `sLocalEulerDeriv_apply`, `sLocalEulerDeriv_mem_level`.
- **Non-vacuity**: `gaussianSLocalSchwartz`, `gaussianSLocalSchwartz_mem_level_zero`, `gaussianSLocalSchwartz_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.SchwartzBruhat`. (52 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### The `S`-Local Adelic Theta Function and Its Analytic Properties

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.ThetaFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/ThetaFunction.lean) · 30 public theorems · 8 definitions · 990 lines

For a number field `K`, a finite set `S` of finite places of `K`, and an `S`-local Schwartz–Bruhat function `f : SLocalSchwartz K S`, this module defines the `S`-local adelic theta function $$\Phi_{K, S}(f)(g) = |g|_{K, S} \sum_{\alpha \in \mathcal{O}_{K, S} \setminus \{0\}} f(g_\infty \alpha, g_S \alpha)$$ (`sLocalAdelicTheta`), its descent to the `S`-local idele class group `J_{K, S}` (`sLocalAdelicThetaClass`), and its character-twisted / `ω`-isotypic average $$\Phi_{K, S, \omega}(f)(g) = \int_{J_{K, S}^1} \Phi_{K, S}(f)(h g) \omega(h)\, d\mu_{K, S, 1}(h)$$ (`sLocalAdelicThetaChar`).

**Main declarations**

- **Level seminorms**: `levelSchwartzSeminorm`, `levelSchwartzSeminorm_nonneg`, `seminorm_toFun_le_levelSchwartzSeminorm`, `continuous_levelSchwartzSeminorm`, `bddAbove_levelSchwartzSeminorm_of_isVonNBounded`.
- **Theta definitions, convergence, invariance, descent, and character twist**: `sLocalThetaSummand`, `sLocalThetaRaw`, `sLocalAdelicTheta`, `summable_norm_sLocalThetaSummand`, `summable_sLocalThetaSummand`, `sLocalAdelicTheta_zero`, `sLocalAdelicTheta_add`, `sLocalAdelicTheta_smul`, `sLocalAdelicTheta_sub`, `sLocalAdelicTheta_sUnitEmbedding_mul`, `sLocalAdelicThetaClass`, `sLocalAdelicThetaClass_mk`, `sLocalAdelicThetaClass_zero`, `sLocalAdelicThetaClass_add`, `sLocalAdelicThetaClass_smul`, `sLocalAdelicThetaClass_sub`, `sLocalAdelicThetaChar`, `sLocalAdelicThetaChar_sUnitEmbedding_mul`, `norm_sLocalAdelicThetaChar_eq_section`, `norm_sLocalAdelicThetaChar_le_of_forall_le`.
- **Uniform bounds, continuity, and Euler differentiation**: `exists_sLocalAdelicTheta_small_t_bound`, `exists_sLocalAdelicTheta_large_t_bound`, `exists_sLocalAdelicTheta_level_small_t_bound`, `exists_sLocalAdelicTheta_level_large_t_bound`, `continuous_sLocalAdelicTheta`, `continuous_sLocalAdelicThetaClass`, `hasDerivAt_sLocalAdelicTheta_section`.
- **Non-vacuity on `ℚ` with `S = ∅`**: `sLocalAdelicTheta_rat_gaussian_pos`, `sLocalAdelicThetaChar_rat_gaussian_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.ThetaFunction`. (30 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### The `S`-Local Unit Theta Series and Its Logarithmic Growth Bounds

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.UnitTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/UnitTheta.lean) · 34 public theorems · 10 definitions · 1,022 lines

For a number field `K`, a finite set `S` of finite places of `K`, and `f : SLocalSchwartz K S`, this module defines the pure `S`-unit theta series `sLocalUnitTheta`, its class-group descent `sLocalUnitThetaClass`, and its character-twisted average `sLocalUnitThetaChar`, proving logarithmic growth bounds as `|g|_{K, S} → 0⁺`, rapid decay for `|g|_{K, S} ≥ 1`, Mellin `L¹`-integrability on `(0, ∞)`, and uniformity over von Neumann bounded families.

**Main declarations**

- **Definitions, invariance, character twist, and decay**: `sUnitToNonzeroSInteger`, `sLocalUnitSummand`, `sLocalUnitTheta`, `summable_norm_sLocalUnitSummand`, `sLocalUnitTheta_sUnitEmbedding_mul`, `sLocalUnitThetaClass`, `sLocalUnitThetaChar`, `norm_sLocalUnitThetaChar_le_of_forall_le`, `exists_sLocalUnitTheta_level_large_t_bound`.
- **Logarithmic counting and small-`t` bounds**: `finite_torsion_sUnit`, `exists_card_sUnit_log_le`, `exists_one_add_log_inv_pow_le`, `exists_sLocalUnitTheta_small_t_bound`, `exists_sLocalUnitTheta_level_small_t_bound`, `exists_sLocalUnitTheta_level_integral_Ioi_bound`.
- **Global `|g|_{K, S}^ε`-weighted bounds and uniformity**: `sLocalUnitTheta_mul_rpow_le`, `sLocalUnitTheta_mul_rpow_isBigO`, `sLocalUnitThetaChar_mul_rpow_le`, `sLocalUnitThetaChar_mul_rpow_isBigO`, `exists_uniform_bound_sLocalUnitTheta_of_isVonNBounded`, `exists_threshold_bound_sLocalUnitTheta_of_isVonNBounded`, `exists_uniform_bound_sLocalUnitTheta_lt_one_of_isVonNBounded`, `rat_empty_unitTheta_nonvacuity`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.UnitTheta`. (34 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Analytic Properties, Mellin FTC, `L¹` Tail Operators, and Sharpness for `S`-Unit Theta Series

`PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.UnitThetaAnalysis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/Sec2_4_3/UnitThetaAnalysis.lean) · 22 public theorems · 13 definitions · 1,341 lines

This module complements `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.UnitTheta` with the full analytic, differential, and `L¹(J_{K, S}, μ_{K, S})` operator theory of the `S`-unit theta series $$\Theta_{K, S}^\times(f)(g) = \sum_{u \in \mathcal{O}_{K, S}^\times} f(g_\infty u, g_S u)$$ and its character-twisted averages $\Theta_{K, S, \omega}^\times(f)(g)$, together with a concrete positive-rank instantiation on `K = ℚ`, `S = {v₂}` proving both non-vacuity and strict sharpness of the growth exponent `ε > 0`.

**Main declarations**

- **Pure Lie derivative along the canonical `1`-parameter section**: `lieDerivArchCLM`, `lieDerivArchCLM_apply`, `eulerDerivArchCLM_eq_id_add_lieDerivArchCLM`, `hasDerivAt_rpow_eval_arch_pure`, `sLocalLieDerivLM`, `sLocalLieDeriv`, `sLocalLieDeriv_apply`, `sLocalLieDeriv_mem_level`, `sLocalEulerDeriv_eq_id_add_sLocalLieDeriv`.
- **Continuity, radial Lie differentiation, and Mellin FTC inequalities**: `continuous_sLocalUnitTheta`, `continuous_sLocalUnitThetaClass`, `hasDerivAt_sLocalUnitTheta_section`, `tendsto_rpow_smul_sLocalUnitTheta_section_zero`, `norm_sLocalUnitTheta_mul_rpow_le_integral_Ioi`, `hasDerivAt_sLocalUnitThetaChar_section`, `norm_sLocalUnitThetaChar_mul_rpow_le_integral_Ioi`.
- **Weighted `L¹(J_{K, S}, μ_{K, S})` full and tail operators and Montel uniformity**: `unitThetaWeightedFull`, `unitThetaWeightedTail`, `memLp_one_unitThetaWeightedFull`, `memLp_one_unitThetaWeightedTail`, `unitThetaFullL1CLM`, `norm_unitThetaFullL1CLM_eq`, `bddAbove_unitThetaFullL1CLM_of_isVonNBounded`, `unitThetaTailL1CLM`, `norm_unitThetaTailL1CLM_eq`, `bddAbove_unitThetaTailL1CLM_of_isVonNBounded`.
- **Positive-rank non-vacuity and sharpness of `ε > 0` on `(ℚ, {v₂})`**: `ratTwoPlace`, `rat_two_unitTheta_lower_bound`, `not_isBigO_one_sLocalUnitTheta_rat_two`, `rat_two_unitTheta_positive_rank_nonvacuity`.

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.Sec2_4_3.UnitThetaAnalysis`. (22 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Global Adelic Theta Functions and Estimates over the Idele Classes

`PaperLib.NumberTheory.AdelicTheta.ThetaEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/ThetaEstimates.lean) · 38 public theorems · 3 definitions · 937 lines

For a number field `K` and a global adelic Schwartz–Bruhat function `f : AdelicSchwartz K`, this module defines the global adelic theta series on the idele group `IdeleGroup (𝓞 K) K` and on the idele class group `IdeleClassGroup (𝓞 K) K`:

**Public declarations** (extracted from source; the module docstring lists none)

`adelicThetaIdele`, `adelicThetaIdele_def`, `summable_norm_adelicThetaIdele`, `summable_adelicThetaIdele`, `adelicThetaIdele_mulAction`, `adelicThetaIdele_mul_unitEmbedding`, `adelicThetaIdele_eq_tsum_sub_zero`, `adelicThetaIdele_functional_eq`, `adelicTheta`, `adelicTheta_mk`, `adelicTheta_zero`, `adelicTheta_add`, `adelicTheta_neg`, `adelicTheta_sub`, `adelicTheta_smul`, `adelicTheta_mulAction`, `adelicThetaLM`, `adelicTheta_functional_eq`, `exists_uniform_summable_majorant_radialIdele`, `exists_uniform_summable_majorant_of_isCompact`, `exists_isCompact_lift_normOne`, `continuous_adelicThetaIdele`, `continuous_adelicTheta`, `exists_uniform_norm_adelicTheta_le_of_one_le`, `exists_uniform_norm_adelicTheta_sub_asymptotic_le_of_le_one`, `exists_norm_adelicTheta_le_of_one_le`, `exists_norm_adelicTheta_sub_asymptotic_le_of_le_one`, `exists_uniform_norm_adelicTheta_le_exp_neg`, `exists_norm_adelicTheta_le_exp_neg`, `hasDerivAt_adelicThetaIdele_oneParamSubgroup`, `hasDerivAt_adelicTheta_oneParamSubgroup`, `deriv_adelicTheta_oneParamSubgroup_zero`, `iteratedDeriv_adelicTheta_oneParamSubgroup`, `contDiff_adelicTheta_oneParamSubgroup`, `isBounded_oneParamDerivLM_pow_image`, `exists_uniform_norm_adelicTheta_oneParamDeriv_pow_le_of_one_le`, `exists_uniform_norm_adelicTheta_oneParamDeriv_pow_sub_asymptotic_le_of_le_one`, `oneParamDerivLM_pow_apply_zero`, `adelicFourier_oneParamDerivLM_pow_zero`, `exists_uniform_norm_adelicTheta_oneParamDeriv_pow_le_exp_neg` …

**Literature-linked results**

- *theorem, close match* — Proves compactness of norm-one S-idele class quotients, continuity and homogeneity of S-local theta operators, modulated rapid decay at infinity, and logarithmic small-norm asymptotic bounds in `PaperLib.NumberTheory.AdelicTheta.ThetaEstimates`. (38 declarations; Meyer 2005; Connes 1999; Bruhat 1961; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Godement & Jacquet 1972](https://doi.org/10.1007/bfb0070263), *Zeta Functions of Simple Algebras*; [Igusa 2007](https://doi.org/10.1090/amsip/014), *An Introduction to the Theory of Local Zeta Functions*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Bruhat 1961](https://doi.org/10.24033/bsmf.1559), *Distributions sur un groupe localement compact et applications à l'étude des représentations des groupes p-adiques*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Hecke 1918](https://doi.org/10.1007/bf01465095), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*; [Weil 1952](https://doi.org/10.2307/1990804), *Jacobi Sums as "Grossencharaktere"*; …


### Unramified Idele-Class Characters and `S`-Local Character Correspondences

`PaperLib.NumberTheory.AdelicTheta.UnramifiedCharacter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/UnramifiedCharacter.lean) · 26 public theorems · 18 definitions · 821 lines

Let `K` be a number field and `S` a finite set of finite places of `K`. Under standard Lean axioms, this module establishes the theory of unramified continuous characters of `C_K¹ = IdeleClassGroup.normOne K` and `C_K = IdeleClassGroup (𝓞 K) K` and their multiplicative correspondence with continuous characters of the `S`-local quotients `J_{K,S}¹ = sLocalIdeleClassNormOne K S` and `J_{K,S} = sLocalIdeleClassGroup K S`:

1. **Character groups and density in `Γ_S`**: `NormOneChar K`, `SLocalNormOneChar K S`, `UnitaryIdeleClassChar K`, `SLocalUnitaryChar K S`, `SLocalHeckeChar K S`, and the density principle `awayIntegralUnitsIdele_eq_one_of_forall_ofAdicCompletion`.
2. **Unramified norm-one characters**: `NormOneChar.IsUnramifiedAwayFrom`, finite ramification support `NormOneChar.exists_finset_isUnramifiedAwayFrom` (via the no-small-subgroups property of `ℂˣ`), descent `NormOneChar.toSLocalNormOneChar`, lift `SLocalNormOneChar.toNormOneChar`, and the group isomorphism `unramifiedNormOneCharEquiv` when `S` generates `ClassGroup (𝓞 K)`.
3. **Unramified unitary and Hecke characters of `C_K`**: `IsUnramifiedIdeleClassHom`, finite ramification support for unitary and Hecke characters, and the group isomorphisms `unramifiedIdeleClassHomEquiv`, `unramifiedUnitaryCharEquiv`, and `unramifiedHeckeCharEquiv`.

**Main declarations**

- `NumberField.AdelicTheta.Global.NormOneChar`, `NumberField.AdelicTheta.Global.SLocalNormOneChar`, `NumberField.AdelicTheta.Global.UnitaryIdeleClassChar`, `NumberField.AdelicTheta.Global.SLocalUnitaryChar`, `NumberField.AdelicTheta.Global.SLocalHeckeChar`: character group abbreviations.
- `NumberField.AdelicTheta.Global.awayIntegralUnitsIdele_eq_one_of_forall_ofAdicCompletion`: vanishing on local units outside `S` implies vanishing on `Γ_S`.
- `NumberField.AdelicTheta.Global.NormOneChar.IsUnramifiedAwayFrom`, `NumberField.AdelicTheta.Global.NormOneChar.exists_finset_isUnramifiedAwayFrom`, `NumberField.AdelicTheta.Global.unramifiedNormOneChars`, `NumberField.AdelicTheta.Global.unramifiedNormOneCharEquiv`: unramified character theory on `C_K¹`.
- `NumberField.AdelicTheta.Global.IsUnramifiedIdeleClassHom`, `NumberField.AdelicTheta.Global.UnitaryIdeleClassChar.exists_finset_isUnramifiedAwayFrom`, `NumberField.AdelicTheta.Global.exists_finset_isUnramifiedAwayFrom_heckeChar`, `NumberField.AdelicTheta.Global.unramifiedIdeleClassHomEquiv`, `NumberField.AdelicTheta.Global.unramifiedUnitaryCharEquiv`, `NumberField.AdelicTheta.Global.unramifiedHeckeCharEquiv`: unramified character correspondences on `C_K`.

**Literature-linked results**

- *theorem, close match* — Establishes topological group splittings, Haar quotient disintegration, Fourier-derivative intertwining, polar-hyperplane regularity, Weil unfolding identities, and Hardy-Sobolev bounds for idele-class theta operators in `PaperLib.NumberTheory.AdelicTheta.UnramifiedCharacter`. (26 declarations; Connes 1999; Meyer 2005; Weil 1979; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_75), *On a certain type of characters of the idèle-class group of an algebraic number-field*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


### Weil unfolding on the norm-one idele group

`PaperLib.NumberTheory.AdelicTheta.WeilUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/AdelicTheta/WeilUnfolding.lean) · 32 public theorems · 13 definitions · 1,343 lines

Let `K` be a number field. The norm-one idele group `IdeleNormOne K = ker(‖·‖) ≤ GL₁(𝔸_K)` is a closed, locally compact, Hausdorff subgroup of the idele group, containing the principal ideles `Kˣ` as a discrete subgroup, and the quotient `IdeleNormOne K ⧸ Kˣ` is topologically isomorphic to the compact norm-one idele class group `C_K¹ = IdeleClassGroup.normOne K`.

**Main definitions**

- `NumberField.AdelicTheta.Global.IdeleNormOne`: the norm-one idele group `(ideleNorm (K := K)).ker`.
- `NumberField.AdelicTheta.Global.principalToNormOne`: the diagonal embedding `Kˣ →* IdeleNormOne K`.
- `NumberField.AdelicTheta.Global.normOneProj`: the continuous quotient homomorphism `IdeleNormOne K →ₜ* IdeleClassGroup.normOne K`.
- `NumberField.AdelicTheta.Global.ideleNormOneQuotientEquiv`: the topological group isomorphism `IdeleNormOne K ⧸ (principalToNormOne K).range ≃ₜ* IdeleClassGroup.normOne K`.
- `NumberField.AdelicTheta.Global.torsionFundSet`: a measurable relatively compact set meeting every `Kˣ`-orbit in `IdeleNormOne K` with constant multiplicity `w_K`.
- `NumberField.AdelicTheta.Global.orbitSum`: the sum over the `Kˣ`-orbit of a representative in `IdeleNormOne K`.
- `NumberField.AdelicTheta.Global.foldedMeasure`: the folded quotient pushforward measure on `IdeleClassGroup.normOne K` associated to a measure on `IdeleNormOne K`.
- `NumberField.AdelicTheta.Global.weilHaarMeasure`: the Haar measure on `IdeleNormOne K` compatible with a given Haar measure on `IdeleClassGroup.normOne K`.

**Main results**

- `NumberField.AdelicTheta.Global.tsum_indicator_torsionFundSet`: every `Kˣ`-orbit meets `torsionFundSet K` in exactly `torsionOrder K` points.
- `NumberField.AdelicTheta.Global.foldedMeasure_weilHaarMeasure`: the folded measure of `weilHaarMeasure K μ₁` coincides with `μ₁`.
- `NumberField.AdelicTheta.Global.eq_weilHaarMeasure_of_foldedMeasure_eq`: uniqueness of `weilHaarMeasure K μ₁` among Haar measures with folded measure `μ₁`.
- `NumberField.AdelicTheta.Global.existsUnique_haar_foldedMeasure_eq`: existence and uniqueness of a Haar measure on `IdeleNormOne K` with folded measure `μ₁`.
- `NumberField.AdelicTheta.Global.lintegral_weilUnfolding`: the `ℝ≥0∞`-valued Weil unfolding formula.
- `NumberField.AdelicTheta.Global.weilHaarMeasure_torsionFundSet`: the volume of `torsionFundSet K` is `w_K · μ₁(C_K¹)`.
- `NumberField.AdelicTheta.Global.integral_weilUnfolding`: the Bochner `ℂ`-valued Weil unfolding formula.

**Literature-linked results**

- *theorem, close match* — Establishes topological group splittings, Haar quotient disintegration, Fourier-derivative intertwining, polar-hyperplane regularity, Weil unfolding identities, and Hardy-Sobolev bounds for idele-class theta operators in `PaperLib.NumberTheory.AdelicTheta.WeilUnfolding`. (35 declarations; Connes 1999; Meyer 2005; Weil 1979; Weil 1979)

**Sources**: [Ramakrishnan & Valenza 1999](https://doi.org/10.1007/978-1-4757-3085-2), *Fourier Analysis on Number Fields*; [Weil 1967](https://doi.org/10.1007/978-1-4612-9834-2), *Basic Number Theory*; [Neukirch, Schmidt & Wingberg 2008](https://doi.org/10.1007/978-3-540-37889-1), *Cohomology of Number Fields*; [Connes 1999](https://doi.org/10.1007/s000290050042), *Trace formula in noncommutative geometry and the zeros of the Riemann zeta function*; [Meyer 2005](https://doi.org/10.1215/s0012-7094-04-12734-4), *On a representation of the idele class group related to primes and zeros of L-functions*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_60), *Sur les "formules explicites" de la théorie des nombres premiers*; [Weil 1979](https://doi.org/10.1007/978-1-4757-1705-1_75), *On a certain type of characters of the idèle-class group of an algebraic number-field*; [Hecke 1920](https://doi.org/10.1007/bf01202991), *Eine neue Art von Zetafunktionen und ihre Beziehungen zur Verteilung der Primzahlen*


