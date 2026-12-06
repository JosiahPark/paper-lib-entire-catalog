# Integer Tiling

Area `PaperLib.Combinatorics.IntegerTiling` of DeepMind's PaperLib: 27 modules, 1,228 public theorems, 182 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrayCoord` | 70 | Periodic Integer Tilings: Primary CRT Array Coordinates, Digit Valuations, and Fiber Polynomials |
| `Basic` | 42 | Periodic Integer Tilings: Grids, Planes, Fibers, Prime-Power Equidistribution, and Divisor Sets |
| `BoxProduct` | 70 | Periodic Integer Tilings: Box Products, Ramanujan Orthogonality, and Sands's Theorem |
| `CofiberShift` | 23 | Periodic Integer Tilings: Cofibered Structures and Cofiber Shifting |
| `Cuboid` | 75 | Periodic Integer Tilings: Generalized Cuboids and the Cyclotomic Cuboid Test |
| `Decidability` | 26 | Wang Compactness and Decidability for Planar Integer Convolution Equations |
| `Defs` | 91 | Periodic Integer Tilings: Mask Polynomials, Cyclic Tilings, and Coven–Meyerowitz Conditions |
| `FiberAssignment` | 24 | Periodic Integer Tilings: Missing Joints, Fiber Assignments, and Two-Direction Rigidity |
| `Folding` | 59 | Periodic Integer Tilings: Folding Templates, Cross-Scale Equivalences, and Multiscale Cuboids |
| `IntegerBridge` | 44 | Integer Tilings: Shift-Normalized Mask Polynomials and the Coven–Meyerowitz Theorem on `ℤ` |
| `JointTiling/AmenableSaturation` | 27 | Amenable Subgroup Averaging, Lattice Saturations, and Hyperplane Transversality |
| `JointTiling/Defs` | 76 | Joint Co-tiles, Periodicity Hierarchies, Scaled Sublattices, and Orbit Closures |
| `JointTiling/Dilation` | 18 | Dilation Lemma and Bounded-Rank Periodic Decomposition for Joint Co-tilings |
| `JointTiling/FullPeriodicity` | 6 | Full Periodicity of One-Dimensional and Piecewise Codimension-One Periodic Joint Co-tiles |
| `LineSaturation` | 22 | Periodic Integer Tilings: 1D Line Saturation and Cofiber Structure |
| `NewmanTijdeman` | 7 | Newman Periodicity and Integer Dilation for Translational Tilings |
| `PeriodicTiling` | 55 | Translational Tilings and the Periodic Tiling Conjecture |
| `Periodicity` | 53 | Periodic Integer Tilings: Newman's Periodicity Theorem, Fundamental Periods, and Mask Polynomials |
| `RealMask` | 94 | Real Mask Polynomials, Exact-GCD Step Functions, and the Real Cyclotomic Cuboid Test |
| `SaturatingSet` | 56 | Periodic Integer Tilings: Saturating Sets, Geometric Spans, and Enhanced Divisor Exclusion |
| `ScaleFiber` | 57 | Periodic Integer Tilings: Scale-$N$ Fibers, Fiber Distance, and Fiber Chains |
| `SlabBasis` | 30 | Periodic Integer Tilings: Slab Restrictions, Projections, and Sliding-Window Reduction |
| `SlabReduction` | 19 | Periodic Integer Tilings: General Subgroup Reduction and Slab Reduction |
| `StandardSet` | 64 | Periodic Integer Tilings: Standard Tiling Sets, `(T2)` Sufficiency, and Replacement Theory |
| `SubgroupReduction` | 69 | Periodic Integer Tilings: Cyclotomic Scaling, Subgroup Reduction, and Tijdeman's Dilation Theorem |
| `Tijdeman` | 35 | Periodic Integer Tilings: Periodic Lifts, Sands's Theorem, and Two-Prime Coven–Meyerowitz |
| `TwoPrimeCyclotomic` | 16 | Periodic Integer Tilings: Two-Prime Cyclotomic Decomposition and Three-Prime Fibering |

### Periodic Integer Tilings: Primary CRT Array Coordinates, Digit Valuations, and Fiber Polynomials

`PaperLib.Combinatorics.IntegerTiling.ArrayCoord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/ArrayCoord.lean) · 70 public theorems · 6 definitions · 1,066 lines

This module develops the primary Chinese Remainder Theorem coordinate system on $\mathbb{Z}/M\mathbb{Z}$ and the cyclotomic divisibility characterization of fiber polynomials used in the construction of standard tiling sets and the replacement characterization of condition `(T2)`.

**Main declarations**

- `ZMod.primeCofactor`: the primary cofactor $M_p = M / p^{v_p(M)}$, together with its factorization, divisibility, coprimality, and product-over-other-primes identities (`ZMod.pow_factorization_mul_primeCofactor`, `ZMod.coprime_primeCofactor_prime`, `ZMod.coprime_primeCofactor_pow_factorization`, `ZMod.pow_factorization_dvd_primeCofactor_of_ne`, `ZMod.primeCofactor_eq_prod_erase`).
- `ZMod.arrayCoordMod`, `ZMod.arrayCoord`, `ZMod.arrayCoordEquiv`: the primary CRT coordinate homomorphism $\mathbb{Z}/M\mathbb{Z} \to \mathbb{Z}/p^{v_p(M)}\mathbb{Z}$, its canonical representative $\pi_p(x) \in \{0, \dots, p^{v_p(M)} - 1\}$, unique reconstruction (`ZMod.sum_arrayCoord_mul_primeCofactor`, `ZMod.eq_arrayCoord_of_sum_mul_primeCofactor`), the additive group isomorphism $\mathbb{Z}/M\mathbb{Z} \simeq+ \prod_{p \mid M} \mathbb{Z}/p^{v_p(M)}\mathbb{Z}$, and grid, plane, and line characterizations (`ZMod.mem_grid_iff_forall_arrayCoord_modEq`, `ZMod.mem_plane_iff_arrayCoord_modEq`, `ZMod.mem_line_iff_forall_arrayCoord_eq`).
- `ZMod.arrayDigit`, `ZMod.mkOfDigits`, `ZMod.existsUnique_of_arrayDigit`: base-$p$ digit expansion $\pi_{p, j}(x)$ of $\pi_p(x)$, reconstruction from arbitrary digits, and exact prime-power valuation and product formulas for $\gcd(\mathrm{val}(x - x'), M)$ (`ZMod.le_factorization_gcd_val_sub_iff`, `ZMod.factorization_gcd_val_sub_of_arrayCoord_eq`, `ZMod.factorization_gcd_val_sub_of_arrayCoord_ne`, `ZMod.factorization_gcd_val_sub_eq_factorization_arrayCoord_sub`, `ZMod.gcd_val_sub_eq_prod_pow_factorization`).
- `ZMod.cyclotomic_dvd_cyclotomic_prime_comp_X_pow_iff`, `ZMod.cyclotomic_dvd_sum_X_pow_mul_iff`, `ZMod.cyclotomic_dvd_primeCofactor_fiber_iff`: exact characterization of the cyclotomic divisors $\Phi_s(X)$ of the fiber polynomial $\Phi_p(X^{N p^{\alpha - 1}}) = \sum_{c = 0}^{p - 1} X^{c N p^{\alpha - 1}}$ in $\mathbb{Z}[X]$.
- `ZMod.arrayCoord_fifteen_zmod_eighteen`, `ZMod.arrayDigit_fifteen_zmod_eighteen`, `ZMod.factorization_gcd_fifteen_zmod_eighteen`, `ZMod.cyclotomic_dvd_fiber_poly_witness_eighteen`: concrete nontrivial witnesses on $\mathbb{Z}/18\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Equivalence laws for CRT array coordinates and cyclotomic divisibility identities for fiber polynomials. (70 declarations; Coven & Meyerowitz 1999; Łaba 2002; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Periodic Integer Tilings: Grids, Planes, Fibers, Prime-Power Equidistribution, and Divisor Sets

`PaperLib.Combinatorics.IntegerTiling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Basic.lean) · 42 public theorems · 8 definitions · 738 lines

This module develops the geometric and combinatorial structure of periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$: $D$-grids $\Lambda(x, D)$, lines $\ell_p(x)$, planes $\Pi(x, p^\alpha)$, standard top-scale fibers $F_p$, the prime-power cyclotomic uniform distribution criterion on adjacent planes, the Coven–Meyerowitz plane bound, and scale-$N$ and full-period divisor sets $\mathrm{Div}_N(A)$ and $\mathrm{Div}(A)$.

**Main declarations**

- `ZMod.grid`, `ZMod.mem_grid_iff_dvd_val_sub`, `ZMod.mem_grid_iff_mod_eq`, `ZMod.card_grid`: $D$-grids $\Lambda(x, D) \subseteq \mathbb{Z}/M\mathbb{Z}$, congruence characterizations, and cardinality $M / D$ when $D \mid M$.
- `ZMod.topGridStep`, `ZMod.line`, `ZMod.plane`, `ZMod.stdFiber`, `ZMod.IsTopFibered`: top-level grid step $D(N) = N / \prod_{p \mid N} p$, $p$-lines, $p^\alpha$-planes, standard $p$-fibers, and top-scale fibered sets (`ZMod.vadd_stdFiber_eq_grid`, `ZMod.isTopFibered_iff_exists_biUnion_vadd_stdFiber`).
- `ZMod.cyclotomic_prime_pow_dvd_maskPoly_iff`, `ZMod.cyclotomic_prime_pow_dvd_setMaskPoly_iff`: prime-power cyclotomic divisibility $\Phi_{p^\alpha}(X) \mid W(X)$ as equidistribution between $\Pi(x, p^\alpha)$ and $\Pi(x, p^{\alpha - 1})$.
- `ZMod.IsTiling.card_inter_plane_le`: plane bound $|A \cap \Pi(x, p^{v_p(M) - \alpha})| \le p^\alpha (|A| / p^{v_p(|A|)})$ for cyclic tilings.
- `ZMod.divSetAt`, `ZMod.divSet`, `ZMod.gcd_val_sub_comm`, `ZMod.divSetAt_vadd`, `ZMod.divSet_subset_divisors`: scale-$N$ and full-period divisor sets and their symmetry, divisibility, and translation-invariance properties.

**Literature-linked results**

- *theorem, close match* — Partition laws for grids/lines/planes and prime-power cyclotomic uniform-distribution criteria. (42 declarations; Coven & Meyerowitz 1999; Łaba 2002; Lam & Leung 2000; Newman 1977)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*


### Periodic Integer Tilings: Box Products, Ramanujan Orthogonality, and Sands's Theorem

`PaperLib.Combinatorics.IntegerTiling.BoxProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/BoxProduct.lean) · 70 public theorems · 11 definitions · 1,383 lines

Flags: 1 formalization caveat

This module develops the Fourier–cyclotomic box-product calculus for periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$: $N$-boxes, the weighted box inner product $\langle u, v \rangle_N$, multiset and set boxes $\mathbb{W}^N[x]$, $\mathbb{A}^N[x]$, $\mathbb{W}_1^N[w_2]$, $\mathbb{A}^N[C]$, the DFT of exact-gcd strata via the Ramanujan sum `PaperLib.Nat.ramanujanSum`, weighted Ramanujan orthogonality, the four-multiset Fourier–cyclotomic box-product identity, the box-product characterization of cyclic tilings, the bilinear box-span identity, and Sands's divisor exclusion theorem.

**Main declarations**

- `ZMod.boxInner`, `ZMod.boxEntrySum`, `ZMod.multisetBox`, `ZMod.setBox`, `ZMod.pairMultisetBox`, `ZMod.pairSetBox`: $N$-box inner product, entry sum, and multiset / subset boxes with bilinearity, positive-definiteness, and divisor-set bridges.
- `ZMod.gcdStratum`, `ZMod.sum_gcdStratum_stdAddChar`: exact-gcd strata and their DFT realization via `PaperLib.Nat.ramanujanSum`.
- `ZMod.sum_divisors_ramanujanSum_mul_div_totient`: weighted Ramanujan orthogonality over divisors of $N$.
- `ZMod.cyclotomicPairSum`, `ZMod.cyclotomicEnergy`, `ZMod.cyclotomicEnergy_eq_zero_iff`, `ZMod.boxInner_pairMultisetBox_eq_sum_cyclotomicPairSum`, `ZMod.boxInner_pairMultisetBox_self_eq_sum_cyclotomicEnergy`, `ZMod.boxInner_pairSetBox_eq_sum_cyclotomicPairSum`, `ZMod.boxInner_pairSetBox_self_eq_sum_cyclotomicEnergy`: primitive-root cyclotomic correlations, energies, and the four-multiset / symmetric Fourier–cyclotomic box-product identities.
- `ZMod.IsTiling.boxInner_setBox`, `ZMod.IsTiling.boxInner_setBox_self`, `ZMod.isTiling_of_card_mul_and_boxInner_eq_one`, `ZMod.isTiling_iff_card_mul_and_boxInner_eq_one`: box-product characterization of cyclic tilings.
- `ZMod.setBoxSpan`, `ZMod.IsTiling.boxInner_eq_boxEntrySum_mul_div`: bilinear box-span identity on $\mathcal{L}^N(A) \times \mathcal{L}^N(B)$.
- `ZMod.IsTiling.divSet_inter_eq_singleton`, `ZMod.isTiling_iff_card_mul_and_divSet_inter`, `ZMod.sands_divSet_inter_zmod_six_witness`, `ZMod.not_isTiling_divSet_inter_zmod_six_witness`: Sands's divisor exclusion theorem and concrete `[Nontrivial]` witnesses on $\mathbb{Z}/6\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Ramanujan orthogonality identities and cyclotomic box-product criteria for cyclic tilings. (70 declarations; Sands 1957; Sands 2000; Coven & Meyerowitz 1999; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Sands 1957](https://doi.org/10.1007/bf02025232), *On the factorisation of finite abelian groups*; [Sands 2000](https://doi.org/10.1112/s0024609300007189), *Replacement of Factors By Subgroups in the Factorization of Abelian Groups*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Periodic Integer Tilings: Cofibered Structures and Cofiber Shifting

`PaperLib.Combinatorics.IntegerTiling.CofiberShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/CofiberShift.lean) · 23 public theorems · 4 definitions · 678 lines

This module develops cyclotomic divisibility and divisor-set membership of $N$-fibered sets, $(1, 2)$-cofibers and general depth-$\gamma$ $(P_A, P_B)$-cofibered structures, and general depth-$\gamma$ and $(1, 2)$ cofiber shifting for periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$.

**Main declarations**

- `ZMod.IsNFiberWithMult.cyclotomic_dvd_of_factorization_eq`, `ZMod.IsNFiberedWithMult.cyclotomic_dvd_of_div_pow_factorization_eq`, `ZMod.IsNFiberedWithMult.div_prime_pow_succ_mem_divSet`.
- `ZMod.isNFiber_self_one_iff_exists_vadd_stdFiber`, `ZMod.IsOneTwoCofibers`, `ZMod.HasOneTwoCofiberedStructure`, `ZMod.IsCofiber`, `ZMod.IsCofiber.subset_line`, `ZMod.IsCofiberedStructure`, `ZMod.HasOneTwoCofiberedStructure.isCofiberedStructure`.
- `ZMod.IsTiling.cofiber_shift`, `ZMod.IsTiling.primePowCyclotomicDivisors_cofiber_shift`, `ZMod.IsTiling.cofiber_shift_of_gcd_eq`, `ZMod.IsTiling.fiber_shift_one_two`.

**Literature-linked results**

- *theorem, close match* — Cyclotomic divisibility of fibered sets and general depth-γ and (1, 2) cofiber-shifting invariance theorems. (25 declarations; Łaba 2002; Coven & Meyerowitz 1999; Szabó 1985)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Szabó 1985](https://doi.org/10.1016/0012-365x(85)90071-8), *A type of factorization of finite Abelian groups*


### Periodic Integer Tilings: Generalized Cuboids and the Cyclotomic Cuboid Test

`PaperLib.Combinatorics.IntegerTiling.Cuboid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Cuboid.lean) · 75 public theorems · 14 definitions · 1,474 lines

This module develops the cuboid calculus for periodic integer tilings on $\mathbb{Z}/M\mathbb{Z}$: generalized step-exponent cuboid types $\mathcal{T} = (N, \delta, T)$, alternating cuboid weights and their mask-polynomial congruences, the $(\Delta, T)$ cuboid evaluation and its bridge to `ZMod.pairMultisetBox`, the sufficient cyclotomic divisibility criterion for $\mathcal{T}$-nullity, classic $N$-cuboids and the equivalence between $\Phi_N(X) \mid W(X)$, $N$-nullity, and $N$-fiber decomposition, and $D(N)$-grid localization of $\Phi_N(X)$.

**Main declarations**

- `ZMod.activePrimes`, `ZMod.IsCuboidExponents`, `ZMod.cuboidWeight`, `ZMod.IsCuboidOfType`: active prime directions $\mathfrak{J}_\delta$, step-exponent bounds $\delta(p) \le v_p(N)$, alternating cuboid weights, and mask-polynomial congruence modulo $X^N - 1$.
- `ZMod.cuboidEval`, `ZMod.cast_cuboidEval_eq_pairMultisetBox`, `ZMod.IsCuboidTypeNull`, `ZMod.isCuboidTypeNull_iff_forall_canonicalStep`: $(\Delta, T)$-evaluation, bridge to `ZMod.pairMultisetBox`, $\mathcal{T}$-nullity, and reduction to canonical step cuboids.
- `ZMod.isCuboidTypeNull_of_forall_divisor_cyclotomic_dvd`: sufficient divisor-wise cyclotomic divisibility criterion for $\mathcal{T}$-nullity.
- `ZMod.classicCuboidExponents`, `ZMod.IsClassicCuboid`, `ZMod.IsCuboidNull`, `ZMod.cyclotomic_dvd_maskPoly_tfae`, `ZMod.cyclotomic_dvd_maskPoly_iff_isCuboidNull`, `ZMod.cyclotomic_dvd_setMaskPoly_iff_isCuboidNull`, `ZMod.cyclotomic_dvd_maskPoly_iff_mem_span_stdFiber`: classic $N$-cuboids, $N$-nullity, and $N$-fiber decomposition.
- `ZMod.cyclotomic_dvd_maskPoly_iff_forall_grid_topGridStep`, `ZMod.cyclotomic_dvd_setMaskPoly_iff_forall_grid_topGridStep`: $D(N)$-grid localization of cyclotomic divisibility $\Phi_N(X) \mid W(X)$.
- `ZMod.isClassicCuboid_and_not_isClassicCuboid_zmod_six`, `ZMod.exists_isCuboidNull_and_ne_zero_zmod_six`, `ZMod.exists_not_isCuboidNull_zmod_six`: nontrivial positive and negative witnesses on $\mathbb{Z}/6\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Mask-polynomial cuboid congruences and the cyclotomic cuboid equivalence criteria. (75 declarations; Łaba 2002; Coven & Meyerowitz 1999; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Wang Compactness and Decidability for Planar Integer Convolution Equations

`PaperLib.Combinatorics.IntegerTiling.Decidability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Decidability.lean) · 26 public theorems · 16 definitions · 1,162 lines

Flags: 1 formalization caveat · states conjecture(s)

This module establishes the computability-theoretic foundations of planar integer convolution equations $f * a = g$ on $\mathbb{Z}^2$: a finite `Primcodable` input encoding `PlanarConvolutionInput`, zero-loss representation of every finitely supported kernel $f$ and lattice-periodic target $g$ (`exists_planarConvolutionInput_eq`), Wang's compactness theorem reducing global $\{0, 1\}$-indicator solutions to finite square balls (`exists_indicator_conv_eq_iff_forall_ball`), recursive enumerability of unsolvable instances and periodic-solution instances, the resulting Post decidability theorem whenever every solvable planar indicator equation admits a periodic solution, the canonical open decidability question `PlanarBoundedIntConvDecidableConjecture` for bounded integer convolutions, and concrete positive and negative benchmarks on $\mathbb{Z}^2$. All declarations hold under standard Lean axioms.

**Main declarations**

- `AddCommGroup.PlanarConvolutionInput`, `AddCommGroup.PlanarConvolutionInput.equivEncodingTriple`, `AddCommGroup.PlanarConvolutionInput.equivProd`, `AddCommGroup.PlanarConvolutionInput.instPrimcodable`, `AddCommGroup.PlanarConvolutionInput.evalFinsupp`, `AddCommGroup.PlanarConvolutionInput.evalPeriodic`, `AddCommGroup.exists_planarConvolutionInput_eq`: finite syntactic encoding of finitely supported kernels $f : \mathbb{Z}^2 \to_0 \mathbb{Z}$ and lattice-periodic targets $g : \mathbb{Z}^2 \to \mathbb{Z}$, with realization of all pairs $(f, g)$.
- `AddCommGroup.HasPlanarIndicatorConvEq`, `AddCommGroup.HasPeriodicPlanarIndicatorConvEq`, `AddCommGroup.HasBoundedIntConvEq`: solvability predicates for $\{0, 1\}$-indicator, lattice-periodic $\{0, 1\}$-indicator, and uniformly bounded integer planar convolution equations.
- `AddCommGroup.exists_indicator_conv_eq_iff_forall_ball`: Wang's compactness theorem on $\mathbb{Z}^2 \to \mathrm{Bool}$.
- `AddCommGroup.rePred_not_exists_indicator_conv_eq`, `AddCommGroup.rePred_exists_periodic_indicator_conv_eq`, `AddCommGroup.computablePred_exists_indicator_conv_eq_of_forall_periodic`: Wang's semi-decidability and decidability-from-periodicity theorem.
- `AddCommGroup.PlanarBoundedIntConvDecidableConjecture`, `AddCommGroup.hasPeriodicPlanarIndicatorConvEq_pair_const_one`, `AddCommGroup.not_hasPlanarIndicatorConvEq_zero_const_one`: canonical decidability question for bounded integer convolutions and concrete positive and negative planar benchmarks.

**Literature-linked results**

- *conjecture, exact match* — Open decidability question for bounded integer solutions to planar convolution equations f * a = g with periodic target g. (1 declaration; Bhattacharya 2020; Greenfeld & Tao 2024; Robinson 1971)
- *theorem, close match* — Zero-loss Primcodable representation equivalence and Wang-compactness decidability reductions on ℤ². (26 declarations; Bhattacharya 2020; Robinson 1971; Greenfeld & Tao 2024)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Bhattacharya 2020](https://doi.org/10.1353/ajm.2020.0006), *Periodicity and decidability of tilings of ℤ2*; [Greenfeld & Tao 2024](https://doi.org/10.4007/annals.2024.200.1.5), *A counterexample to the periodic tiling conjecture*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*


### Periodic Integer Tilings: Mask Polynomials, Cyclic Tilings, and Coven–Meyerowitz Conditions

`PaperLib.Combinatorics.IntegerTiling.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Defs.lean) · 91 public theorems · 11 definitions · 1,310 lines

Flags: states conjecture(s)

This module develops the algebraic and cyclotomic foundations of periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$. Finite subsets and integer-weighted multisets on $\mathbb{Z}/M\mathbb{Z}$ are encoded via their mask polynomials in $\mathbb{Z}[X]$, cyclic tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ are modeled canonically via `AddSubgroup.IsComplement` and characterized by cyclotomic divisibility, and the Coven–Meyerowitz conditions `(T1)` and `(T2)` together with `CovenMeyerowitzConjecture`, the necessity of `(T1)`, and the prime-power base case of `(T2)` are established.

**Main declarations**

- `ZMod.maskPoly`, `ZMod.setWeight`, `ZMod.setMaskPoly`: mask polynomials in $\mathbb{Z}[X]$ of weighted multisets $w : \mathbb{Z}/M\mathbb{Z} \to \mathbb{Z}$ and finite subsets $A \subseteq \mathbb{Z}/M\mathbb{Z}$.
- `ZMod.inducedWeight`, `ZMod.natCast_val_eq_castHom`, `ZMod.weightConv`, `ZMod.translateWeight`: pushforward weights modulo $N$, canonical cast congruence, cyclic convolution, and translation, together with congruence identities modulo $X^N - 1$ and $X^M - 1$ (`ZMod.cyclotomic_dvd_maskPoly_inducedWeight_iff`, `ZMod.X_pow_sub_one_dvd_maskPoly_mul_sub_weightConv`).
- `ZMod.IsTiling`, `ZMod.isTiling_iff_card_and_cyclotomic_dvd`, `ZMod.IsTiling.cyclotomic_dvd_or`: cyclic tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ and their cyclotomic characterization.
- `ZMod.primePowCyclotomicDivisors`, `ZMod.SatisfiesT1`, `ZMod.SatisfiesT2`, `ZMod.prod_dvd_of_pairwise_coprime`: prime-power cyclotomic divisor sets, the Coven–Meyerowitz conditions `(T1)` and `(T2)`, and pairwise-coprime product divisibility.
- `ZMod.IsTiling.satisfiesT1_left`, `ZMod.IsTiling.disjoint_primePowCyclotomicDivisors`: necessity of `(T1)` and exclusive prime-power cyclotomic partition for cyclic tilings.
- `ZMod.CovenMeyerowitzConjecture`, `ZMod.satisfiesT2_of_card_primeFactors_le_one`, `ZMod.isTiling_pair_zmod_six`, `ZMod.exists_not_satisfiesT1_and_not_isTiling_zmod_six`, `ZMod.exists_satisfiesT1_and_not_satisfiesT2_zmod_twelve`: the Coven–Meyerowitz `(T2)` conjecture, the unconditional prime-power base case, and explicit positive and negative witnesses.

**Literature-linked results**

- *conjecture, exact match* — Coven–Meyerowitz conjecture asserting every finite cyclic tiling A ⊕ B = ZMod M satisfies conditions (T1) and (T2). (1 declaration; Coven & Meyerowitz 1999; Łaba 2002; Lam & Leung 2000)
- *theorem, close match* — Mask-polynomial convolution characterization of cyclic tilings and equivalence with cyclotomic product identities. (91 declarations; Coven & Meyerowitz 1999; Łaba 2002; Newman 1977; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*


### Periodic Integer Tilings: Missing Joints, Fiber Assignments, and Two-Direction Rigidity

`PaperLib.Combinatorics.IntegerTiling.FiberAssignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/FiberAssignment.lean) · 24 public theorems · 3 definitions · 1,404 lines

This module establishes the No Missing Joints lemma, the `IsFiberAssignment` interface and fiber-partition equivalence, three-direction divisor coverage, and the three-prime two-direction rigidity theorem for periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$:

1. **No Missing Joints (`ZMod.IsTiling.mem_of_forall_prime_exists_gcd_eq_div`)**: if $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ ($M \ne 0$), $B$ has no non-maximal divisor divisible by $D(M)$, and $x$ has a neighbor $a_p \in A$ at $\gcd(\mathrm{val}(x - a_p), M) = M / p$ for every prime $p \mid M$, then $x \in A$.
2. **Fiber Assignment Interface (`ZMod.IsFiberAssignment`, `ZMod.exists_isFiberAssignment_iff_partition`)**: predicate assigning a prime direction $\kappa(a) \mid M$ to each $a \in S$ so that the $M$-fibers $a + F_{\kappa(a)}$ lie in $S$ with $\kappa$ constant on each fiber, equivalent to partitioning $S$ into pairwise disjoint $M$-fibers, and implying $\Phi_M(X) \mid S(X)$.
3. **Three-Direction Divisor Coverage & Two-Direction Rigidity (`ZMod.divSet_subset_divSet_of_three_disjoint_fibers`, `ZMod.IsTiling.card_image_le_two_of_isFiberAssignment`, `ZMod.IsTiling.exists_two_primes_fiber_union_of_grid`)**: when $\omega(M) \le 3$, any three pairwise disjoint $M$-fibers in distinct prime directions inside $S \cap \Lambda(x_0, D(M))$ cover every divisor of $M$ divisible by $D(M)$ inside $\mathrm{Div}(S \cap \Lambda(x_0, D(M)))$. Consequently, in a tiling $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ with $\omega(M) \le 3$, any fiber assignment on $A \cap \Lambda(x_0, D(M))$ takes at most two prime directions.
4. **Concrete Witnesses on `ZMod 12`, `ZMod 30`, and `ZMod 60`**: positive and sharpness witnesses for No Missing Joints, three-direction non-tiling obstruction, non-1-fibered two-direction fiber assignments, and a nontrivial two-direction tiling witness.

**Main declarations**

- `ZMod.mem_grid_topGridStep_iff_forall_plane`, `ZMod.topGridStep_dvd_gcd_of_forall_plane`, `ZMod.IsTiling.mem_of_forall_prime_exists_gcd_eq_div`: top-grid plane characterization and No Missing Joints.
- `ZMod.IsFiberAssignment`, `ZMod.isFiberAssignment_def`, `ZMod.isFiberAssignment_iff`, `ZMod.isFiberAssignment_empty`, `ZMod.IsFiberAssignment.mem_primeFactors`, `ZMod.IsFiberAssignment.vadd_stdFiber_subset`, `ZMod.IsFiberAssignment.eq_of_mem_vadd_stdFiber`, `ZMod.IsFiberAssignment.vadd_stdFiber_eq_or_disjoint`, `ZMod.IsFiberAssignment.disjoint_vadd_stdFiber_of_ne`, `ZMod.IsFiberAssignment.subset_filter_eq`, `ZMod.IsFiberAssignment.isTopFibered_filter`, `ZMod.IsFiberAssignment.cyclotomic_dvd_setMaskPoly`, `ZMod.exists_isFiberAssignment_iff_partition`: fiber assignment API and partition equivalence.
- `ZMod.mem_divSet_of_three_disjoint_fibers`, `ZMod.divSet_subset_divSet_of_three_disjoint_fibers`, `ZMod.IsTiling.card_image_le_two_of_isFiberAssignment`, `ZMod.IsTiling.exists_two_primes_fiber_union_of_grid`, `ZMod.IsTiling.div_prime_notMem_divSet_right_of_isFiberAssignment`: three-direction divisor coverage and two-direction rigidity.
- `ZMod.noMissingJoints_witness_and_sharpness_zmod_twelve`, `ZMod.three_disjoint_fibers_not_isTiling_zmod_thirty`, `ZMod.two_direction_non_one_fibered_zmod_thirty`, `ZMod.two_direction_fiber_union_witness_zmod_sixty`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — No Missing Joints theorem, fiber-partition equivalences, and two-direction rigidity for three-prime tilings. (24 declarations; Łaba 2002; Coven & Meyerowitz 1999; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Periodic Integer Tilings: Folding Templates, Cross-Scale Equivalences, and Multiscale Cuboids

`PaperLib.Combinatorics.IntegerTiling.Folding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Folding.lean) · 59 public theorems · 6 definitions · 1,263 lines

This module develops the multiscale cuboid calculus for periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$: elementary fiber polynomials $\Psi_{M/p^\nu}(X) = \Phi_p(X^{M/p^\nu})$ and fiber subsets, folding templates $T_N^M = N\mathbb{Z}/M\mathbb{Z}$ with their geometric-sum and fiber-product factorizations modulo $X^M - 1$, the cross-scale folding equivalence between $\Phi_N(X) \mid W(X)$, $\mathcal{T}_N^M$-nullity in $\mathbb{Z}/M\mathbb{Z}$, and $N$-nullity of the induced multiset in $\mathbb{Z}/N\mathbb{Z}$, and multiscale cuboid criteria for consecutive and gapped products of cyclotomic divisors.

**Main declarations**

- `ZMod.scaleFiberPoly`, `ZMod.scaleFiberSet`, `ZMod.setMaskPoly_scaleFiberSet`, `ZMod.cyclotomic_dvd_scaleFiberPoly_iff`: elementary fiber polynomials $\Psi_{M/p^\nu}(X)$ and subsets $\{c(M/p^\nu) \bmod M : 0 \le c < p\}$, their cardinalities, mask polynomials, and exact cyclotomic divisor characterization.
- `ZMod.foldingTemplate`, `ZMod.setMaskPoly_foldingTemplate`, `ZMod.X_pow_sub_one_mul_setMaskPoly_foldingTemplate`, `ZMod.cyclotomic_dvd_setMaskPoly_foldingTemplate_iff`, `ZMod.X_pow_sub_one_dvd_setMaskPoly_foldingTemplate_sub_prod`, `ZMod.X_pow_sub_one_dvd_setMaskPoly_foldingTemplate_div_prime_pow_sub`: folding templates $T_N^M = N\mathbb{Z}/M\mathbb{Z}$, quotient identities, and factorizations into elementary fiber polynomials modulo $X^M - 1$.
- `ZMod.foldingExponents`, `ZMod.isCuboidExponents_foldingExponents`, `ZMod.inducedWeight_castHom_eq_sum_vadd_foldingTemplate`, `ZMod.cuboidEval_foldingTemplate_eq`, `ZMod.isClassicCuboid_inducedWeight_of_isCuboidOfType_foldingExponents`, `ZMod.exists_isCuboidOfType_foldingExponents_inducedWeight_eq`, `ZMod.folding_cyclotomic_dvd_maskPoly_tfae`: cross-scale folding step exponents, surjectivity of mod-$N$ cuboid projection, and the three-way equivalence between $\Phi_N \mid W$, $\mathcal{T}_N^M$-nullity, and $N$-nullity of `inducedWeight N w`.
- `ZMod.multiscaleExponents`, `ZMod.multiscale_prod_cyclotomic_dvd_iff_isCuboidTypeNull`, `ZMod.cyclotomic_div_prime_dvd_maskPoly_iff_isCuboidTypeNull`, `ZMod.cyclotomic_mul_cyclotomic_div_prime_dvd_maskPoly_iff`, `ZMod.skipExponents`, `ZMod.isCuboidTypeNull_of_cyclotomic_mul_cyclotomic_div_prime_sq_dvd`: multiscale cuboid equivalences for $\prod_{\nu=0}^\alpha \Phi_{M/p^\nu} \mid W$, the $\alpha = 1$ specializations, and the gapped criterion $\Phi_M \Phi_{M/p^2} \mid W$.
- `ZMod.isCuboidTypeNull_foldingTemplate_and_not_zmod_twelve`, `ZMod.isCuboidTypeNull_multiscale_and_not_zmod_twelve`, `ZMod.isCuboidTypeNull_skipExponents_and_not_zmod_twelve`: concrete `[Nontrivial]` positive and negative witnesses on $\mathbb{Z}/12\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Cross-scale cyclotomic divisibility identities and multiscale cuboid reduction formulas for cyclic tilings. (59 declarations; Coven & Meyerowitz 1999; Łaba 2002; Lam & Leung 2000; Newman 1977)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*


### Integer Tilings: Shift-Normalized Mask Polynomials and the Coven–Meyerowitz Theorem on `ℤ`

`PaperLib.Combinatorics.IntegerTiling.IntegerBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/IntegerBridge.lean) · 44 public theorems · 5 definitions · 1,094 lines

Flags: 1 formalization caveat · states conjecture(s)

This module extends the periodic tiling theory of $\mathbb{Z}/M\mathbb{Z}$ to arbitrary finite subsets $A \subset \mathbb{Z}$ (including sets with negative elements and the empty set). By normalizing $A$ via its minimum element to obtain `Finset.intShiftMaskPoly A`, we define the prime-power cyclotomic divisor set `Finset.intPrimePowDivisors A` and the Coven–Meyerowitz conditions `Finset.IntSatisfiesT1 A` and `Finset.IntSatisfiesT2 A`, establish the exact bridge to cyclic tilings of $\mathbb{Z}/M\mathbb{Z}$, and prove the Coven–Meyerowitz theorem on $\mathbb{Z}$: sufficiency of `(T1) ∧ (T2)` for translational tiling $A \oplus T = \mathbb{Z}$, necessity of `(T1)` for all finite tiles, necessity of `(T2)` whenever $|A|$ has at most two distinct prime factors, equivalence of `Finset.IntCovenMeyerowitzConjecture` with `ZMod.CovenMeyerowitzConjecture`, and concrete `[Nontrivial]` witnesses on `Finset ℤ`.

**Main declarations**

- `Finset.intShiftMaskPoly`, `Finset.intShiftMaskPoly_vadd`, `Finset.maskPoly_eq_X_pow_mul_intShiftMaskPoly`, `Finset.cyclotomic_dvd_maskPoly_iff_intShiftMaskPoly`: shift-normalized integer mask polynomial for arbitrary $A \subset \mathbb{Z}$, translation invariance, and cyclotomic equivalence with `Int.maskPoly`.
- `Finset.intPrimePowDivisors`, `Finset.mem_intPrimePowDivisors_iff`, `Finset.IntSatisfiesT1`, `Finset.IntSatisfiesT2`, `Finset.intSatisfiesT2_of_card_primeFactors_le_one`: prime-power cyclotomic divisor spectrum $S_A \subset \mathbb{N}$ and the Coven–Meyerowitz conditions `(T1)` and `(T2)` on `Finset ℤ`.
- `Finset.intPrimePowDivisors_eq_zmod`, `Finset.intSatisfiesT1_iff_zmod`, `Finset.intSatisfiesT2_iff_zmod`: exact correspondence between the integer and cyclic Coven–Meyerowitz spectra and conditions for periodic tilings.
- `Finset.coven_meyerowitz_int_sufficient`, `Finset.coven_meyerowitz_int_t1_of_isComplement`, `Finset.coven_meyerowitz_int_t2_of_card_primeFactors_le_two`, `Finset.isComplement_int_iff_intSatisfiesT1_of_card_primeFactors_le_one`: the Coven–Meyerowitz theorem on `Finset ℤ`.
- `Finset.IntCovenMeyerowitzConjecture`, `Finset.intCovenMeyerowitzConjecture_iff_zmod`: the Coven–Meyerowitz `(T2)` conjecture on $\mathbb{Z}$ and its equivalence with the cyclic formulation.
- `Finset.empty_intSatisfiesT2_and_not_intSatisfiesT1_and_not_isComplement`, `Finset.exists_isComplement_int_neg_pair`, `Finset.exists_isComplement_int_diam_gt_lcm`, `Finset.exists_not_intSatisfiesT1_and_not_isComplement_int`, `Finset.exists_intSatisfiesT1_and_not_intSatisfiesT2`: concrete `[Nontrivial]` positive, negative, large-diameter, and `(T1) ∧ ¬(T2)` witnesses on `Finset ℤ`.

**Literature-linked results**

- *conjecture, exact match* — Open Coven–Meyerowitz conjecture for arbitrary finite translational integer tiles A ⊂ ℤ. (1 declaration; Coven & Meyerowitz 1999; Tijdeman 1995; Łaba 2002)
- *theorem, close match* — Translation invariance of shift-normalized mask polynomials and bridge between ℤ tilings and ZMod M tilings. (44 declarations; Coven & Meyerowitz 1999; Tijdeman 1995; Newman 1977)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Tijdeman 1995](https://doi.org/10.1017/cbo9780511661990.016), *Decomposition of the integers as a direct sum of two subsets*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*


### Amenable Subgroup Averaging, Lattice Saturations, and Hyperplane Transversality

`PaperLib.Combinatorics.IntegerTiling.JointTiling.AmenableSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/JointTiling/AmenableSaturation.lean) · 27 public theorems · 8 definitions · 796 lines

This module constructs translation-invariant amenable averaging operators `JointTiling.piMean` along arbitrary subgroups of abelian groups, establishes rational-saturation hyperplane representations and transversality properties for codimension-one sublattices of $\mathbb{Z}^d$, and provides concrete positive and negative checkerboard and periodicity witnesses on $\mathbb{Z}^2$.

**Main declarations**

- **Amenable subgroup averaging**: `JointTiling.piMean`, `JointTiling.piMean_add`, `JointTiling.piMean_sub`, `JointTiling.piMean_smul`, `JointTiling.piMean_const`, `JointTiling.piMean_mono`, `JointTiling.piMean_mem_Icc`, `JointTiling.piMean_translate`, `JointTiling.hasPeriodSubgroup_piMean`, `JointTiling.piMean_eq_self_of_hasPeriodSubgroup`, `JointTiling.HasPeriodSubgroup.piMean`.
- **Lattice saturations and hyperplane transversality**: `JointTiling.finrank_saturation`, `JointTiling.finiteIndex_comap_saturation`, `JointTiling.exists_nsmul_mem_of_mem_saturation`, `JointTiling.linearForm_ne_zero_of_surjective`, `JointTiling.exists_surjective_linearForm_ker_eq_saturation`, `JointTiling.exists_mem_ker_apply_ne_zero`, `JointTiling.finiteIndex_ker_sup_ker`, `JointTiling.exists_nsmul_mem_ker_sup_ker`.
- **Concrete witnesses**: `JointTiling.checkerboardPair`, `JointTiling.checkerboardSet`, `JointTiling.isNormalizedIndependent_checkerboardPair`, `JointTiling.isJointCotile_checkerboard`, `JointTiling.isFullyPeriodic_checkerboardSet`, `JointTiling.not_isNormalizedIndependent_collinear`, `JointTiling.not_isJointCotile_empty`, `JointTiling.isCodimOnePeriodic_axisLine_and_not_isFullyPeriodic`, `JointTiling.isPiecewiseCodimOnePeriodic_and_not_isCodimOnePeriodic`.

**Literature-linked results**

- *theorem, close match* — Translation invariance and period-subgroup properties of amenable means and hyperplane saturation criteria. (27 declarations; Bhattacharya 2020; Greenfeld & Tao 2024)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Bhattacharya 2020](https://doi.org/10.1353/ajm.2020.0006), *Periodicity and decidability of tilings of ℤ2*; [Greenfeld & Tao 2024](https://doi.org/10.4007/annals.2024.200.1.5), *A counterexample to the periodic tiling conjecture*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*


### Joint Co-tiles, Periodicity Hierarchies, Scaled Sublattices, and Orbit Closures

`PaperLib.Combinatorics.IntegerTiling.JointTiling.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/JointTiling/Defs.lean) · 76 public theorems · 12 definitions · 683 lines

This module provides the foundational definitions and basic algebraic and topological properties for translational joint co-tilings of abelian groups and integer lattices $\mathbb{Z}^d$, including finite convolutions, Boolean configurations, normalized rational independence, periodicity and piecewise periodicity hierarchies, scaled sublattices, and shift orbit closures.

**Main declarations**

- **Tilings, convolution, and Boolean configurations**: `JointTiling.IsJointCotile`, `JointTiling.finConv`, `JointTiling.IsBooleanConfig`, `JointTiling.isComplement_iff_finConv_indicator`, `JointTiling.isJointCotile_iff_finConv_indicator`, `JointTiling.IsBooleanConfig.indicator_eq_self`, `JointTiling.IsBooleanConfig.sq_eq_self`, `JointTiling.IsBooleanConfig.mem_Icc`, `JointTiling.finConv_add`, `JointTiling.finConv_sub`, `JointTiling.finConv_translate`, `JointTiling.IsNormalizedIndependent`, `JointTiling.linearIndependent_rat_iff_int`.
- **Periodicity, piecewise periodicity, and scaled sublattices**: `JointTiling.HasPeriodSubgroup`, `JointTiling.IsJPeriodic`, `JointTiling.IsCodimOnePeriodic`, `JointTiling.IsFullyPeriodic`, `JointTiling.IsPiecewiseJPeriodic`, `JointTiling.IsPiecewiseCodimOnePeriodic`, `JointTiling.isFullyPeriodic_iff_exists_scalar_period`, `JointTiling.IsJPeriodic.mono_rank`, `JointTiling.IsFullyPeriodic.isCodimOnePeriodic`, `JointTiling.IsFullyPeriodic.isPiecewiseCodimOnePeriodic`, `JointTiling.scaleLattice`, `JointTiling.finrank_scaleLattice`, `JointTiling.hasPeriodSubgroup_scaleLattice_iff`, `JointTiling.scaleLattice_le_of_dvd`.
- **Translation orbit closures**: `JointTiling.shiftOrbitClosure`, `JointTiling.shiftOrbitClosure_mono`, `JointTiling.IsBooleanConfig.shiftOrbitClosure`, `JointTiling.finConv_eq_one_of_mem_shiftOrbitClosure`, `JointTiling.translate_mem_shiftOrbitClosure`.

**Literature-linked results**

- *theorem, close match* — Basic convolution algebra and orbit-closure invariance properties for translational joint co-tilings. (76 declarations; Newman 1977; Bhattacharya 2020; Kenyon 1992; Robinson 1971)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*; [Bhattacharya 2020](https://doi.org/10.1353/ajm.2020.0006), *Periodicity and decidability of tilings of ℤ2*; [Kenyon 1992](https://doi.org/10.1090/conm/135/1185093), *Self-replicating tilings*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*


### Dilation Lemma and Bounded-Rank Periodic Decomposition for Joint Co-tilings

`PaperLib.Combinatorics.IntegerTiling.JointTiling.Dilation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/JointTiling/Dilation.lean) · 18 public theorems · 6 definitions · 1,058 lines

This module proves the dilation invariance lemma for finite translational tilings over abelian groups and derives the bounded-rank periodic decomposition for joint co-tiles of normalized independent tile families in $\mathbb{Z}^d$.

**Main declarations**

- **Modulo-prime dilation congruence**: `JointTiling.sum_dilation_modEq_prime`, `JointTiling.finConv_dilation_mod_prime`, `JointTiling.finConv_dilation_zmod_eq_one`.
- **Exact dilation invariance**: `JointTiling.dilation_invariance_of_sum`, `JointTiling.dilation_invariance_of_finConv_sum`, `JointTiling.dilation_invariance_of_finConv`, `JointTiling.dilation_invariance_of_finConv_mod_factorial`, `JointTiling.dilation_invariance_of_isJointCotile`, `JointTiling.dilation_invariance_of_isJointCotile_mod_factorial`, `JointTiling.exists_dilated_mem_of_finConv`, `JointTiling.exists_dilated_in_range`.
- **Bounded-rank decomposition**: `JointTiling.IsNormalizedIndependent.le_dim`, `JointTiling.exists_bounded_rank_decomp_of_finConv`, `JointTiling.exists_bounded_rank_decomp_of_isJointCotile`.
- **Witnesses**: `JointTiling.isJointCotile_dilation_checkerboard_three`, `JointTiling.not_dilation_invariance_even`, `JointTiling.bounded_rank_decomp_checkerboard`.

**Literature-linked results**

- *theorem, close match* — Coprime prime-dilation invariance of convolutions and bounded-rank periodic structure decompositions of joint co-tiles. (18 declarations; Tijdeman 1995; Greenfeld & Tao 2024; Bhattacharya 2020)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tijdeman 1995](https://doi.org/10.1017/cbo9780511661990.016), *Decomposition of the integers as a direct sum of two subsets*; [Greenfeld & Tao 2024](https://doi.org/10.4007/annals.2024.200.1.5), *A counterexample to the periodic tiling conjecture*; [Bhattacharya 2020](https://doi.org/10.1353/ajm.2020.0006), *Periodicity and decidability of tilings of ℤ2*


### Full Periodicity of One-Dimensional and Piecewise Codimension-One Periodic Joint Co-tiles

`PaperLib.Combinatorics.IntegerTiling.JointTiling.FullPeriodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/JointTiling/FullPeriodicity.lean) · 6 public theorems · 4 definitions · 1,194 lines

This module establishes two periodicity replacement theorems for joint co-tilings on $\mathbb{Z}^d$:

1. **Newman's one-dimensional periodicity theorem**: every joint co-tile of a nonempty family of finite tiles in $\mathbb{Z}^1$ is already fully periodic.
2. **Periodic replacement from piecewise codimension-one periodicity**: if a family of finite tiles $F_1, \dots, F_k \subset \mathbb{Z}^d$ admits a piecewise codimension-one periodic joint co-tile, then it admits a fully periodic joint co-tile.

**Main declarations**

- `JointTiling.isFullyPeriodic_of_isJointCotile_dim_one`: Newman's pigeonhole periodicity theorem for nonempty finite tile families in dimension one.
- `JointTiling.exists_fullyPeriodic_isJointCotile_of_isPiecewiseCodimOnePeriodic`: full periodic replacement for piecewise codimension-one periodic joint co-tiles in every dimension $d \in \mathbb{N}$ and every number of tiles $k \in \mathbb{N}$.
- **Witnesses**: `JointTiling.isFullyPeriodic_dim_one_zero_two`, `JointTiling.exists_fullyPeriodic_of_piecewise_axisLine_variant`, `JointTiling.not_exists_jointCotile_dim_one_empty`, `JointTiling.not_isJointCotile_singleton_zero_vs_two`.

**Literature-linked results**

- *theorem, close match* — Newman's 1D full periodicity theorem for joint co-tilings and periodic replacement from piecewise codimension-one periodic configurations. (6 declarations; Greenfeld & Tao 2024; Bhattacharya 2020; Newman 1977)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Greenfeld & Tao 2024](https://doi.org/10.4007/annals.2024.200.1.5), *A counterexample to the periodic tiling conjecture*; [Bhattacharya 2020](https://doi.org/10.1353/ajm.2020.0006), *Periodicity and decidability of tilings of ℤ2*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*


### Periodic Integer Tilings: 1D Line Saturation and Cofiber Structure

`PaperLib.Combinatorics.IntegerTiling.LineSaturation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/LineSaturation.lean) · 22 public theorems · 3 definitions · 1,478 lines

This module establishes the 1D line saturation and cofiber structure theory for periodic integer tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ ($M \ne 0$):

1. **Ultrametricity and base-$p$ tree bounds along $\ell_p(x)$** (`ZMod.gcd_val_sub_eq_of_mem_line_of_lt`, `ZMod.setBoxNat_div_pow_le_of_notMem_divSet`, `ZMod.cyclotomic_dvd_setMaskPoly_of_setBoxNat_div_pow_eq`, `ZMod.setBoxNat_div_pow_le_of_mem`, `ZMod.cyclotomic_dvd_inter_grid_of_forall_setBoxNat_div_pow_eq`): along $\ell_p(x)$ ($p \mid M$, $n = v_p(M)$), $\gcd(\mathrm{val}(x - z), M)$ takes values $M / p^s$ ($1 \le s \le n$) satisfying the ultrametric identity and base-$p$ tree cardinality bounds with cyclotomic divisibility at equality.
2. **General depth-$\gamma$ 1D line saturation** (`ZMod.IsTiling.exists_unique_depth_of_pairSaturatingSet_subset_line`, `ZMod.IsTiling.cofiber_structure_of_saturatingSet_subset_line`): when $x \notin A$ and $\mathcal{S}(A, B; x, b) \subseteq \ell_p(x)$ (or $\mathcal{S}(A, B; x) \subseteq \ell_p(x)$), there is a unique $\gamma \in \{1, \dots, n\}$ and partition $P_A \sqcup P_B = \{1, \dots, \gamma\}$ with $\gamma \in P_B$, $\mathbb{A}_{M/p^\gamma}^M[x] = p^{|P_A|}$, $\mathbb{B}_{M/p^\gamma}^M[b] = (p - 1) p^{|P_B| - 1}$, and cyclotomic divisibility on $T$ and $B$.
3. **Depth-$2$ $(1, 2)$-cofiber saturation** (`ZMod.IsTiling.line_saturation_pair_sq`, `ZMod.IsTiling.line_saturation_sq`): when $v_p(M) = 2$ and $M / p \notin \mathrm{Div}(B)$ (e.g., $M / p \in \mathrm{Div}(A)$), $\gamma = 2$, $A$ contains $a + F_p$ at distance $M / p^2$ on $\ell_p(x)$, and $B$ is $(M / p)$-fibered of multiplicity $1$.
4. **Concrete witnesses on `ZMod 12`** (`ZMod.line_saturation_sq_zmod_twelve_witness`, `ZMod.line_saturation_depth_one_sharpness_zmod_twelve_witness`): non-vacuity and sharpness showing that $M / p \in \mathrm{Div}(B)$ collapses the depth to $\gamma = 1$.

**Public declarations** (extracted from source; the module docstring lists none)

`setBoxNat`, `setBoxNat_def`, `cast_setBoxNat`, `mem_grid_div_pow_subset_line`, `gcd_val_sub_eq_div_pow_of_mem_line_ne`, `gcd_val_sub_eq_div_pow_iff_of_mem_line`, `gcd_val_sub_eq_of_mem_line_of_lt`, `filter_gcd_val_sub_eq_div_pow_subset_grid`, `setBoxNat_div_pow_le_of_notMem_divSet`, `setBox_div_pow_le_of_notMem_divSet`, `cyclotomic_dvd_setMaskPoly_of_setBoxNat_div_pow_eq`, `setBoxNat_div_pow_le_of_mem`, `setBox_div_pow_le_of_mem`, `cyclotomic_dvd_inter_grid_of_forall_setBoxNat_div_pow_eq`, `isNFiberWithMult_inter_grid_div_prime_sq_of_setBoxNat_eq`, `IsTiling.exists_unique_depth_of_pairSaturatingSet_subset_line`, `IsTiling.cofiber_structure_of_saturatingSet_subset_line`, `IsTiling.line_saturation_pair_sq`, `IsTiling.line_saturation_pair_sq_of_div_prime_mem_divSet`, `IsTiling.line_saturation_sq`, `IsTiling.line_saturation_sq_of_div_prime_mem_divSet`, `line_saturation_sq_zmod_twelve_witness`, `line_saturation_depth_one_sharpness_zmod_twelve_witness`

**Literature-linked results**

- *theorem, close match* — Ultrametric gcd tree bounds, divisor-set exclusion estimates, and 1D line saturation theorems. (22 declarations; Łaba 2002; Coven & Meyerowitz 1999; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Newman Periodicity and Integer Dilation for Translational Tilings

`PaperLib.Combinatorics.IntegerTiling.NewmanTijdeman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/NewmanTijdeman.lean) · 7 public theorems · 1 definitions · 491 lines

This module establishes Newman's periodicity theorem for translational tilings of $\mathbb{Z}$ by finite nonempty tiles, lifts arbitrary modular tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ (for sets $A \subset \mathbb{Z}$ injective modulo $M$) back to periodic integer tilings, and proves Tijdeman's coprime dilation theorem directly on $\mathbb{Z}$.

**Main declarations**

- `Int.exists_pos_periodic_of_isComplement_finset`: **Newman's Periodicity Theorem** — for any nonempty finite subset $D \subset \mathbb{Z}$ and $L \subseteq \mathbb{Z}$ with $D \oplus L = \mathbb{Z}$, there exists $M > 0$ such that $L + M = L$.
- `Int.isComplement_of_injOn_zmod_isTiling`, `Int.isComplement_periodicComplement_iff`: lifting an injective modular reduction $A \bmod M$ tiling $B \subseteq \mathbb{Z}/M\mathbb{Z}$ to an $M$-periodic translational tiling $A \oplus \mathrm{periodicComplement}(M, B) = \mathbb{Z}$.
- `Int.injOn_mul_of_isComplement_finset`, `Int.isComplement_image_mul_of_isComplement_finset`, `Int.isComplement_image_mul_of_zero_mem`: **Tijdeman's Dilation Theorem on $\mathbb{Z}$** — if $D \subset \mathbb{Z}$ is nonempty, $D \oplus L = \mathbb{Z}$, and $\gcd(\ell, |D|) = 1$, then $d \mapsto \ell d$ is injective on $D$ and $(\ell \cdot D) \oplus L = \mathbb{Z}$ (including the normalized specialization $0 \in D \cap L$).
- `Int.exists_not_isComplement_image_mul_of_not_coprime`: sharpness counterexample showing that the coprimality hypothesis in Tijdeman's dilation theorem cannot be dropped.

**Literature-linked results**

- *theorem, exact match* — Newman's 1977 periodicity theorem for translational complements in ℤ, ZMod M lifting, and Tijdeman's coprime dilation theorem. (9 declarations; Newman 1977; Tijdeman 1995; Coven & Meyerowitz 1999)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*; [Tijdeman 1995](https://doi.org/10.1017/cbo9780511661990.016), *Decomposition of the integers as a direct sum of two subsets*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*


### Translational Tilings and the Periodic Tiling Conjecture

`PaperLib.Combinatorics.IntegerTiling.PeriodicTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/PeriodicTiling.lean) · 55 public theorems · 7 definitions · 721 lines

Flags: states conjecture(s)

This module develops lattice-periodic subsets and functions on commutative groups, finite translational multi-tilings and monotilings, canonical `Prop` formulations of the Periodic Tiling Conjecture and its bounded integer convolution variant, finite-group base cases, isomorphism invariance, and concrete positive and negative tiling witnesses on $\mathbb{Z}$ and $\mathbb{Z}/3\mathbb{Z}$. All declarations in this module hold under standard Lean axioms.

**Main declarations**

- `AddCommGroup.IsLatticePeriodicFun`, `AddCommGroup.IsLatticePeriodicSet`: invariance of functions and subsets on an additive commutative group $G$ under a finite-index subgroup $\Gamma \le G$, together with finite-range and uniform integer-bound lemmas and algebraic, Boolean, coset, and isomorphism closure properties.
- `AddCommGroup.IsTranslationalMultiTiling`, `AddCommGroup.IsTranslationalTiling`: level-$k$ translational multi-tilings and level-$1$ monotilings of $G$ by a finite tile $F \subseteq G$ and translation set $A \subseteq G$, with `Finset.filter`, indicator-convolution, unique-factorization, and `AddSubgroup.IsComplement` characterizations, plus Lagrange cardinality divisibility on finite groups.
- `AddCommGroup.PeriodicTilingConjectureFor`, `AddCommGroup.PeriodicTilingConjecture`, `AddCommGroup.IntegerPeriodicTilingConjectureFor`: canonical `Prop` definitions of the Periodic Tiling Conjecture for a group $G$, for all finitely generated abelian groups, and for bounded integer convolution equations $f * a = g$.
- `AddCommGroup.periodicTilingConjectureFor_of_finite`, `AddCommGroup.integerPeriodicTilingConjectureFor_of_finite`, `AddEquiv.periodicTilingConjectureFor_iff`, `AddEquiv.integerPeriodicTilingConjectureFor_iff`: unconditional truth on finite abelian groups and invariance under additive group isomorphisms.
- `AddCommGroup.isLatticePeriodicSet_and_isTranslationalTiling_pair_int`, `AddCommGroup.not_exists_isTranslationalTiling_pair_zmod_three`: periodic tiling of $\mathbb{Z}$ by $\{0, 1\}$ along $2\mathbb{Z}$ and non-tilability of $\mathbb{Z}/3\mathbb{Z}$ by $\{0, 2\}$.

**Literature-linked results**

- *conjecture, exact match* — Fixed-dimension and fixed-group Periodic Tiling Conjecture predicate. (1 declaration; Greenfeld & Tao 2024; Bhattacharya 2020)
- *conjecture, exact match* — Lagarias–Wang Periodic Tiling Conjecture across finitely generated free abelian groups (disproved by Greenfeld–Tao 2024 in high dimension). (1 declaration; Greenfeld & Tao 2024; Bhattacharya 2020)
- *conjecture, exact match* — Bounded integer convolution variant of the Periodic Tiling Conjecture. (1 declaration; Greenfeld & Tao 2024; Bhattacharya 2020)
- *theorem, close match* — Base cases, isomorphism invariance, and constructive tiling/non-tiling witnesses. (55 declarations; Greenfeld & Tao 2024; Bhattacharya 2020; Newman 1977)

**Sources**: [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Greenfeld & Tao 2024](https://doi.org/10.4007/annals.2024.200.1.5), *A counterexample to the periodic tiling conjecture*; [Bhattacharya 2020](https://doi.org/10.1353/ajm.2020.0006), *Periodicity and decidability of tilings of ℤ2*; [Robinson 1971](https://doi.org/10.1007/bf01418780), *Undecidability and nonperiodicity for tilings of the plane*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*


### Periodic Integer Tilings: Newman's Periodicity Theorem, Fundamental Periods, and Mask Polynomials

`PaperLib.Combinatorics.IntegerTiling.Periodicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Periodicity.lean) · 53 public theorems · 3 definitions · 900 lines

Flags: 2 formalization caveats

This module establishes the integer-tiling foundations bridging translational tilings $A \oplus T = \mathbb{Z}$ with cyclic tilings of $\mathbb{Z}/M\mathbb{Z}$: integer periodicity and the fundamental period of subsets $T \subseteq \mathbb{Z}$, the fundamental-period formula for periodic lifts `ZMod.periodicComplement M B`, Newman's pigeonhole periodicity theorem (Lemma 1.2 of Coven–Meyerowitz), integer mask polynomials $A(X) = \sum_{a \in A} X^a \in \mathbb{Z}[X]$, and Coven–Meyerowitz Lemma 2.1 showing that every prime-power cyclotomic divisor of $A(X)$ divides every period of $T$.

**Main declarations**

- `Int.IsPeriod`, `Int.isPeriod_gcd`, `Int.fundamentalPeriod`, `Int.isPeriod_fundamentalPeriod`, `Int.fundamentalPeriod_dvd_of_isPeriod`, `Int.fundamentalPeriod_eq_iff`: integer periods of subsets $T \subseteq \mathbb{Z}$, closure under $\gcd$, and the minimal positive period.
- `ZMod.isPeriod_periodicComplement`, `ZMod.isPeriod_periodicComplement_iff_vadd`, `ZMod.fundamentalPeriod_periodicComplement_eq`, `ZMod.fundamentalPeriod_periodicComplement_eq_self_iff`, `ZMod.periodicComplement_eq_iff`, `ZMod.IsTiling.isComplement_of_injOn_periodicComplement`: periods and exact fundamental-period formulas for `ZMod.periodicComplement M B` in terms of the translation stabilizer of $B \subseteq \mathbb{Z}/M\mathbb{Z}$, plus lifting general injective tiles to $\mathbb{Z}$.
- `AddSubgroup.IsComplement.vadd_left`, `AddSubgroup.IsComplement.vadd_right`, `AddSubgroup.IsComplement.exists_isPeriod_of_finset`, `AddSubgroup.IsComplement.fundamentalPeriod_pos_of_finset`, `AddSubgroup.IsComplement.isPeriod_fundamentalPeriod_of_finset`, `AddSubgroup.IsComplement.card_eq_of_eq_right`: translation invariance, Newman's periodicity theorem for finite-tile tilings $A \oplus T = \mathbb{Z}$, and uniqueness of tile cardinality.
- `Int.maskPoly`, `Int.X_pow_sub_one_dvd_maskPoly_sub_setMaskPoly`, `Int.cyclotomic_dvd_maskPoly_iff_setMaskPoly`, `Int.cyclotomic_dvd_isPeriod_of_isPrimePow`, `Int.cyclotomic_dvd_fundamentalPeriod_of_isPrimePow`, `Int.primePowCyclotomicDivisors_image_eq`: integer mask polynomials, congruence reduction modulo $X^M - 1$, and Coven–Meyerowitz Lemma 2.1.
- `Int.exists_fundamentalPeriod_periodicComplement_eq_twelve`, `Int.exists_fundamentalPeriod_periodicComplement_zmod_twelve_eq_four`, `Int.exists_cyclotomic_dvd_not_dvd_period_of_not_isPrimePow`: concrete `[Nontrivial]` positive, proper-subperiod, and prime-power sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Gcd closedness of period sets, minimal period division properties, and periodic lift bridge to ZMod M. (53 declarations; Newman 1977; Tijdeman 1995; Coven & Meyerowitz 1999)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Newman 1977](https://doi.org/10.1016/0022-314x(77)90054-3), *Tesselation of integers*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Tijdeman 1995](https://doi.org/10.1017/cbo9780511661990.016), *Decomposition of the integers as a direct sum of two subsets*


### Real Mask Polynomials, Exact-GCD Step Functions, and the Real Cyclotomic Cuboid Test

`PaperLib.Combinatorics.IntegerTiling.RealMask` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/RealMask.lean) · 94 public theorems · 15 definitions · 1,453 lines

This module develops real-valued mask polynomials, real cyclic convolution, exact-$\gcd$ step functions, Ramanujan-sum Fourier transforms, and the classic cuboid test for cyclotomic divisibility on $\mathbb{Z}/M\mathbb{Z}$:

1. **Real mask polynomials, indicator weights, and real cyclic convolution**: `ZMod.realMaskPoly`, `ZMod.setRealWeight`, `ZMod.realConv`, and `ZMod.inducedRealWeight`, together with coefficient extraction, injectivity, linearity, associativity/commutativity of real convolution, and congruence modulo $X^N - 1$ under pushforward along $N \mid M$.
2. **Discrete Fourier transform and cyclotomic divisibility bridges**: evaluation of `realMaskPoly M f` at `stdAddChar (-ξ)` as `𝓕 (Complex.ofReal ∘ f) ξ`, the convolution product identity `ZMod.dft_realConv_apply`, characterization of `realConv f g = 1`, bijection between `gcdStratum M (M / m)` and `primitiveRoots m ℂ`, equivalence of `Polynomial.cyclotomic m ℝ ∣ realMaskPoly M f` with DFT vanishing on `gcdStratum M (M / m)`, and integral-to-real cyclotomic divisibility transfer for `setRealWeight A`.
3. **Exact-$\gcd$ step functions, step-closed sets, and Ramanujan DFT**: `ZMod.IsStepClosed`, `ZMod.IsStepFun`, `ZMod.stepSubmodule`, the Ramanujan-sum evaluation `ZMod.dft_gcdStratum_eq_ramanujanSum` and its Möbius divisor expansion, reality and step invariance of `ZMod.dft` on step functions (`ZMod.isStepFun_dft`, `ZMod.dftReal`), and the unit-group averaging operator `ZMod.unitAverage`.
4. **Classic cuboids and the real cyclotomic cuboid test**: `ZMod.ClassicCuboid`, `ZMod.realCuboidEval`, the Fourier-convolution proof of the real cuboid criterion `ZMod.cyclotomic_real_dvd_realMaskPoly_iff_forall_cuboid`, and concrete positive and negative witnesses on the nontrivial ring `ZMod 6`.

**Main declarations**

- `ZMod.realMaskPoly`, `ZMod.setRealWeight`, `ZMod.realConv`, `ZMod.inducedRealWeight`: real mask polynomials, subset indicator weights, real cyclic convolution, and modular pushforward weights.
- `ZMod.aeval_stdAddChar_neg_realMaskPoly`, `ZMod.dft_realConv_apply`, `ZMod.realConv_eq_one_iff`, `ZMod.isPrimitiveRoot_stdAddChar_neg_of_mem_gcdStratum`, `ZMod.exists_mem_gcdStratum_stdAddChar_neg_eq`, `ZMod.cyclotomic_real_dvd_realMaskPoly_iff_dft_eq_zero`, `ZMod.cyclotomic_real_dvd_realMaskPoly_setRealWeight_iff`, `ZMod.dft_setRealWeight_eq_zero_iff_cyclotomic_dvd`: DFT and cyclotomic divisibility bridges.
- `ZMod.IsStepClosed`, `ZMod.IsStepFun`, `ZMod.stepSubmodule`, `ZMod.dft_gcdStratum_eq_ramanujanSum`, `ZMod.dft_gcdStratum_eq_sum_moebius`, `ZMod.isStepFun_dft`, `ZMod.im_dft_eq_zero_of_isStepFun`, `ZMod.dftReal`, `ZMod.dft_of_isStepFun_eq_ofReal_dftReal`, `ZMod.unitAverage`: step-closed sets, step functions, Ramanujan DFT, and unit averaging.
- `ZMod.ClassicCuboid`, `ZMod.realCuboidEval`, `ZMod.cyclotomic_real_dvd_realMaskPoly_iff_forall_cuboid`, `ZMod.exists_realMaskPoly_cyclotomic_dvd_and_ne_zero_zmod_six`, `ZMod.exists_realCuboidEval_ne_zero_and_not_cyclotomic_dvd_zmod_six`, `ZMod.exists_isStepFun_and_not_isStepFun_zmod_six`: classic cuboids, the real cyclotomic cuboid test, and concrete nontrivial witnesses on `ZMod 6`.

**Literature-linked results**

- *theorem, close match* — Ramanujan orthogonality on step functions and real cyclotomic cuboid divisibility equivalence. (94 declarations; Coven & Meyerowitz 1999; Łaba 2002; Lam & Leung 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*


### Periodic Integer Tilings: Saturating Sets, Geometric Spans, and Enhanced Divisor Exclusion

`PaperLib.Combinatorics.IntegerTiling.SaturatingSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/SaturatingSet.lean) · 56 public theorems · 7 definitions · 924 lines

This module develops localized box counts, pair divisor sets, saturating sets, geometric spans and bispans, and enhanced divisor exclusion for periodic integer tilings in $\mathbb{Z}/M\mathbb{Z}$:

1. **Localized boxes and pair divisor sets (`ZMod.restrictedSetBox`, `ZMod.pairDivSetAt`, `ZMod.pairDivSet`)**: restriction of $N$-boxes $\mathbb{A}^N[x]$ to masks $A \cap X$, complement/union splitting, $\mathrm{Div}_N(A_1, A_2)$, and tiling exclusion $\mathrm{Div}(A_1, A_2) \cap \mathrm{Div}(B) \subseteq \{M\}$ for $A_1, A_2 \subseteq A$.
2. **Saturating sets (`ZMod.pairSaturatingSet`, `ZMod.saturatingSet`)**: the $(x, y)$-pair and $x$-saturating sets $\mathcal{S}(A, B; x, y)$ and $\mathcal{S}(A, B; x)$, singleton collapse on $A$, localized box-inner invariance $\langle \mathbb{A}^M|_X[x], \mathbb{B}^M[y] \rangle_M = 1$ for $\mathcal{S}(A, B; x, y) \subseteq X$, nonemptiness of $\mathcal{S}(A, B; x, y)$, and the totient identity $\mathbb{A}_m^M[x] \mathbb{B}_m^M[y] = \varphi(M / m)$ for $\mathcal{S}(A, B; x, y) \subseteq \{a\}$.
3. **Geometric spans and bispans (`ZMod.geomSpan`, `ZMod.geomBispan`)**: $\mathrm{Span}(x, x')$ and $\mathrm{Bispan}(x, x') = \mathrm{Span}(x, x') \cup \mathrm{Span}(x', x)$, prime-quotient plane collapse, $\gcd$-invariance outside $\mathrm{Bispan}(x, x')$, shift containment $\mathcal{S}(A, B; x', y) \subseteq \mathcal{S}(A, B; x, y) \cup \mathrm{Bispan}(x, x')$, and off-tile localization $\mathcal{S}(A, B; x) \subseteq \mathrm{Bispan}(x, a)$ for $x \notin A$.
4. **Enhanced divisor exclusion (`ZMod.IsTiling.enhanced_divisor_exclusion`)**: simultaneous vanishing $\mathbb{A}_m^M[x] \mathbb{A}_{m'}^M[x] \mathbb{B}_m^M[y] \mathbb{B}_{m'}^M[y] = 0$ for divisors $m, m' \mid M$ with $(m, m') \ne (M, M)$ sharing no non-maximal $p$-adic valuation.
5. **Concrete witnesses on `ZMod 6` and `ZMod 12`**: off-tile localization, non-member sharpness, nontrivial totient product saturation, and enhanced divisor exclusion witnesses.

**Main declarations**

- `ZMod.restrictedSetBox`, `ZMod.restrictedSetBox_add_sdiff`, `ZMod.restrictedSetBox_union_of_disjoint`, `ZMod.pairDivSetAt`, `ZMod.pairDivSet`, `ZMod.IsTiling.pairDivSet_inter_divSet_subset`: localized boxes and pair divisor exclusion.
- `ZMod.pairSaturatingSet`, `ZMod.saturatingSet`, `ZMod.IsTiling.saturatingSet_mem_eq_singleton`, `ZMod.IsTiling.pairSaturatingSet_mem_eq_singleton`, `ZMod.IsTiling.boxInner_restrictedSetBox_of_pairSaturatingSet_subset`, `ZMod.IsTiling.pairSaturatingSet_nonempty`, `ZMod.IsTiling.setBox_mul_eq_totient_of_pairSaturatingSet_subset_singleton`: saturating sets, localized box inner products, nonemptiness, and singleton totient products.
- `ZMod.geomSpan`, `ZMod.geomBispan`, `ZMod.geomBispan_eq_union_plane_of_gcd_eq_div_prime`, `ZMod.gcd_val_sub_eq_of_notMem_geomBispan`, `ZMod.pairSaturatingSet_subset_union_geomBispan`, `ZMod.IsTiling.saturatingSet_subset_geomBispan_of_notMem`, `ZMod.IsTiling.pairSaturatingSet_subset_geomBispan_of_notMem`: geometric spans and containment.
- `ZMod.IsTiling.enhanced_divisor_exclusion_not_exists`, `ZMod.IsTiling.enhanced_divisor_exclusion`: enhanced divisor exclusion in $\mathbb{Z}/M\mathbb{Z}$.
- `ZMod.saturatingSet_and_not_subset_geomBispan_self_zmod_six_witness`, `ZMod.pairSaturatingSet_notMem_right_witness_zmod_twelve`, `ZMod.setBox_mul_eq_totient_zmod_twelve_witness`, `ZMod.enhanced_divisor_exclusion_zmod_twelve_witness`: concrete witnesses.

**Literature-linked results**

- *theorem, close match* — Divisor exclusion identities and enhanced saturation bounds for cyclic tilings. (56 declarations; Łaba 2002; Sands 2000; Szabó 1985)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Sands 2000](https://doi.org/10.1112/s0024609300007189), *Replacement of Factors By Subgroups in the Factorization of Abelian Groups*; [Szabó 1985](https://doi.org/10.1016/0012-365x(85)90071-8), *A type of factorization of finite Abelian groups*


### Periodic Integer Tilings: Scale-$N$ Fibers, Fiber Distance, and Fiber Chains

`PaperLib.Combinatorics.IntegerTiling.ScaleFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/ScaleFiber.lean) · 57 public theorems · 7 definitions · 959 lines

Scale-$N$ fibers and $N$-fibered sets in a prime direction $p \mid N$, localization to $D(N)$-grids, maximal $\gcd$-proximity `ZMod.topFiberDist`, and $p$-fiber chains of length $p^k$ decomposing into $p^{k - 1}$ disjoint $N$-fibers.

**Main declarations**

- `ZMod.IsNFiberWithMult`, `ZMod.IsNFiber`, `ZMod.IsNFiberedWithMult`, `ZMod.IsNFibered`.
- `ZMod.topFiberDist`, `ZMod.gcd_val_sub_dvd_topFiberDist`, `ZMod.topFiberDist_eq_self_iff`, `ZMod.gcd_val_sub_eq_of_factorization_topFiberDist_lt`, `ZMod.gcd_val_sub_eq_of_topFiberDist_eq`.
- `ZMod.IsFiberChain`, `ZMod.IsChainFibered`.
- `ZMod.isNFiberWithMult_and_not_isNFibered_zmod_twelve`, `ZMod.topFiberDist_witnesses_zmod_thirty_six`, `ZMod.isFiberChain_and_not_zmod_thirty_six`.

**Literature-linked results**

- *theorem, close match* — Grid localization, cyclotomic factorizations of scale-N fibers, and fiber-chain decompositions. (57 declarations; Łaba 2002; Coven & Meyerowitz 1999)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*


### Periodic Integer Tilings: Slab Restrictions, Projections, and Sliding-Window Reduction

`PaperLib.Combinatorics.IntegerTiling.SlabBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/SlabBasis.lean) · 30 public theorems · 5 definitions · 1,107 lines

Flags: 1 formalization caveat

This module develops the top-digit slab calculus for subsets $A \subseteq \mathbb{Z}/M\mathbb{Z}$ and primes $p \mid M$: the slab restriction $R_p(A)$ (elements with vanishing top base-$p$ array digit), slab projection $\Pi_p(A) \subseteq \mathbb{Z}/(M/p)\mathbb{Z}$, slab slices $S_{p, k}(A)$, cardinality preservation under $\Phi_{p^{v_p(M)}}(X) \mid A(X)$, cyclotomic divisor lifting at level $M / p$, and the forward/converse sliding-window criteria relating $\Phi_{p^{v_p(M)} r}(X) \mid A(X)$ to $\Phi_{p^\beta r}(X) \mid \Pi_p(t + A)(X)$.

**Main declarations**

- `ZMod.slabRestrict`, `ZMod.slabRestrict_eq_filter_arrayDigit`, `ZMod.injOn_castHom_slabRestrict`: top-digit-$0$ $p$-slab restriction $R_p(A)$.
- `ZMod.slabProj`, `ZMod.slabProj_eq_image_castHom`, `ZMod.card_slabProj`, `ZMod.card_slabRestrict_of_cyclotomic_dvd`, `ZMod.card_slabProj_of_cyclotomic_dvd`: slab projection $\Pi_p(A)$ and $|R_p(A)| = |\Pi_p(A)| = |A| / p$.
- `ZMod.slabSlice`, `ZMod.slabSlice_zero`, `ZMod.slabSlice_eq_vadd_slabRestrict`, `ZMod.setMaskPoly_eq_sum_slabSlice`: top-digit-$k$ slab slices and slice partition of $A(X)$.
- `ZMod.X_pow_sub_one_dvd_setMaskPoly_slabRestrict_sub_slabProj`, `ZMod.cyclotomic_dvd_setMaskPoly_slabProj_iff`, `ZMod.cyclotomic_dvd_setMaskPoly_of_forall_slabProj`: $X^{M/p}-1$ congruence and divisor lifting for $d \mid M / p$.
- `ZMod.aeval_setMaskPoly_slabProj_of_cyclotomic_dvd`, `ZMod.cyclotomic_dvd_setMaskPoly_slabProj_of_cyclotomic_dvd`, `ZMod.cyclotomic_mul_pow_factorization_dvd_of_forall_slabProj`: sliding-window evaluation identity and converse theorem for $\Phi_{p^{v_p(M)} r}(X) \mid A(X)$.
- `ZMod.exists_slabProj_cyclotomic_witness_zmod_twelve`, `ZMod.exists_slabProj_not_cyclotomic_witness_zmod_twelve`: `[Nontrivial]` witnesses on $\mathbb{Z}/12\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Injectivity of canonical casts on slabs and sliding-window cyclotomic projection identities. (30 declarations; Coven & Meyerowitz 1999; Łaba 2002; Sands 1974)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Sands 1974](https://doi.org/10.1007/bf01886085), *On the factorisation of finite abelian groups. III*


### Periodic Integer Tilings: General Subgroup Reduction and Slab Reduction

`PaperLib.Combinatorics.IntegerTiling.SlabReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/SlabReduction.lean) · 19 public theorems · 0 definitions · 1,110 lines

This module develops two structural reduction principles for cyclic tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ and establishes the Coven–Meyerowitz `(T2)` property under each reduction:

1. **General subgroup reduction**: if $A \subseteq p\mathbb{Z}/M\mathbb{Z}$ for a prime $p \mid M$ and $\gcd(|A|, |B| / p)$ has at most two distinct prime factors (in particular, if $M$ has at most three prime factors and $p^2 \nmid |B|$), then both $A$ and $B$ satisfy `(T2)`.
2. **Subtile equivalence**: for a prime $p \mid M$ and $A \oplus B = \mathbb{Z}/M\mathbb{Z}$, injectivity of reduction modulo $M / p$ on $B$ together with $\Pi_p(t + A) \oplus \pi(B) = \mathbb{Z}/(M/p)\mathbb{Z}$ for all $t \in \mathbb{Z}/M\mathbb{Z}$ is equivalent to requiring that for every $d$ with $p^{v_p(M)} \mid d \mid M$, either $\Phi_d(X) \mid A(X)$ or $\Phi_{d / p^\alpha}(X) \mid B(X)$ for all $1 \le \alpha \le v_p(M)$ (and either condition automatically forces $\Phi_{p^{v_p(M)}}(X) \mid A(X)$).
3. **Slab reduction**: whenever the subtile equivalence condition holds and $\gcd(|A| / p, |B|)$ has at most two prime factors (in particular, when $M$ has at most three prime factors and $p^2 \nmid |A|$, or when $A$ is $M$-fibered in $p$), both $A$ and $B$ satisfy `(T2)`.

**Main declarations**

- `ZMod.IsTiling.satisfiesT2_of_subset_grid_of_card_primeFactors_gcd_div_le_two`, `ZMod.IsTiling.satisfiesT2_of_subset_grid_right_of_card_primeFactors_gcd_div_le_two`, `ZMod.IsTiling.satisfiesT2_of_subset_grid_of_not_sq_dvd_card`, `ZMod.IsTiling.satisfiesT2_of_subset_grid_right_of_not_sq_dvd_card`: general subgroup reduction for `(T2)` and its specialization to $p \parallel |B|$ ($p \parallel |A|$) for periods with at most three prime factors.
- `ZMod.IsTiling.slabProj_vadd_isTiling_of_forall_cyclotomic_dvd`, `ZMod.IsTiling.cyclotomic_pow_factorization_dvd_of_forall_cyclotomic_dvd`, `ZMod.IsTiling.cyclotomic_pow_factorization_dvd_of_forall_slabProj_vadd_isTiling`, `ZMod.IsTiling.forall_cyclotomic_dvd_of_forall_slabProj_vadd_isTiling`, `ZMod.IsTiling.forall_slabProj_vadd_isTiling_iff`: forward, converse, and equivalence theorems for slab-projected subtilings $\Pi_p(t + A) \oplus \pi(B) = \mathbb{Z}/(M/p)\mathbb{Z}$.
- `ZMod.IsTiling.satisfiesT2_of_slab_reduction_of_card_primeFactors_gcd_le_two`, `ZMod.IsTiling.satisfiesT2_of_slab_reduction_of_not_sq_dvd_card`, `ZMod.IsTopFibered.cyclotomic_dvd_setMaskPoly`, `ZMod.IsTiling.satisfiesT2_of_isTopFibered_of_card_primeFactors_gcd_div_le_two`, `ZMod.IsTiling.satisfiesT2_of_isTopFibered_right_of_card_primeFactors_gcd_div_le_two`, `ZMod.IsTiling.satisfiesT2_of_isTopFibered_of_not_sq_dvd_card`, `ZMod.IsTiling.satisfiesT2_of_isTopFibered_right_of_not_sq_dvd_card`: slab reduction for `(T2)` and its specializations to $p \parallel |A|$ and top-fibered tiles.
- `ZMod.exists_slabProj_vadd_isTiling_witness_zmod_twelve`, `ZMod.exists_not_slabProj_vadd_isTiling_of_not_cyclotomic_zmod_twelve`, `ZMod.exists_subgroup_and_slab_reduction_witness_zmod_sixty`: concrete `[Nontrivial]` non-vacuity and sharpness witnesses on $\mathbb{Z}/12\mathbb{Z}$ and $\mathbb{Z}/60\mathbb{Z}$.

**Literature-linked results**

- *theorem, close match* — Preservation of (T2) under subgroup contraction and cyclic slab projection reductions. (19 declarations; Coven & Meyerowitz 1999; Łaba 2002; Sands 2000; Sands 1962)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Sands 2000](https://doi.org/10.1112/s0024609300007189), *Replacement of Factors By Subgroups in the Factorization of Abelian Groups*; [Sands 1962](https://doi.org/10.1007/bf02033634), *On the factorisation of finite abelian groups. II*


### Periodic Integer Tilings: Standard Tiling Sets, `(T2)` Sufficiency, and Replacement Theory

`PaperLib.Combinatorics.IntegerTiling.StandardSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/StandardSet.lean) · 64 public theorems · 11 definitions · 1,193 lines

This module develops standard tiling sets $A^\flat \subseteq \mathbb{Z}/M\mathbb{Z}$ and spectrum standard sets $\mathcal{S}^\flat \subseteq \mathbb{Z}/M\mathbb{Z}$ in primary CRT array coordinates, computes their divisor sets, mask polynomials, cardinalities, and cyclotomic spectra, proves Coven–Meyerowitz `(T1) ∧ (T2)` sufficiency via $B^\flat = (\mathcal{P}_M \setminus S_A)^\flat$, establishes the replacement `TFAE` characterization of `(T2)` and `(T2)`-equivalence, and proves $\mathrm{Div}_M(A^\flat) \not\subseteq \mathrm{Div}_M(A)$ on $\mathbb{Z}/18\mathbb{Z}$ and $\mathbb{Z}/(p^2 q)\mathbb{Z}$ ($q < p$).

**Main declarations**

- `ZMod.primeExponents`, `ZMod.spectrumStandardSet`, `ZMod.standardSet`, `ZMod.complementStandardSet`, `ZMod.IsTiling.complementStandardSet_eq`, `ZMod.arrayCoord_eq_sum_primeExponents_of_mem_standardSet`.
- `ZMod.mem_divSet_spectrumStandardSet_iff`, `ZMod.mem_divSet_standardSet_iff`, `ZMod.mem_divSet_standardSet_iff_exists_prod`, `ZMod.divSet_standardSet`, `ZMod.div_prime_mem_divSet_standardSet_iff`, `ZMod.div_prime_mem_divSet_standardSet_iff_cyclotomic_dvd`.
- `ZMod.X_pow_sub_one_dvd_setMaskPoly_spectrumStandardSet_sub_prod`, `ZMod.X_pow_sub_one_dvd_setMaskPoly_standardSet_sub_prod`, `ZMod.card_standardSet`, `ZMod.cyclotomic_dvd_setMaskPoly_standardSet_iff`, `ZMod.primePowCyclotomicDivisors_standardSet`, `ZMod.satisfiesT1_standardSet`, `ZMod.satisfiesT2_standardSet`, `ZMod.isTiling_complementStandardSet_of_satisfiesT1_of_satisfiesT2`.
- `ZMod.IsTiling.satisfiesT2_right_tfae`, `ZMod.IsTiling.satisfiesT2_left_tfae`, `ZMod.IsT2Equivalent`, `ZMod.IsT2Equivalent.satisfiesT2_of_standardSet`.
- `ZMod.isTiling_and_not_divSet_standardSet_subset_zmod_eighteen`, `ZMod.exists_isTiling_and_not_divSet_standardSet_subset`.

**Literature-linked results**

- *theorem, exact match* — Mask polynomials of standard sets, sufficiency of (T1)/(T2) for cyclic tiling, and standard replacement theorems. (64 declarations; Coven & Meyerowitz 1999; Łaba 2002; Sands 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Sands 2000](https://doi.org/10.1112/s0024609300007189), *Replacement of Factors By Subgroups in the Factorization of Abelian Groups*


### Periodic Integer Tilings: Cyclotomic Scaling, Subgroup Reduction, and Tijdeman's Dilation Theorem

`PaperLib.Combinatorics.IntegerTiling.SubgroupReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/SubgroupReduction.lean) · 69 public theorems · 5 definitions · 1,447 lines

This module develops the prime-power cyclotomic scaling calculus, the Coven–Meyerowitz subgroup reduction theorem, and Tijdeman's dilation theorem for cyclic tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$, together with invariance of the Coven–Meyerowitz condition `(T2)` under coprime prime dilation.

**Main declarations**

- `Nat.cyclotomicScale`: the prime-scaling map $\tau_p(s) = p s$ if $p \mid s$ and $s$ otherwise, preserving primality of powers, coprimality, and pairwise coprime products.
- `Polynomial.cyclotomic_comp_X_pow_of_dvd`, `Polynomial.cyclotomic_comp_X_pow_of_not_dvd`, `Polynomial.cyclotomic_cyclotomicScale_dvd_comp_X_pow_iff`, `Polynomial.cyclotomic_mul_dvd_comp_X_pow_iff`, `Polynomial.cyclotomic_mul_dvd_comp_X_pow_of_dvd`, `Polynomial.cyclotomic_dvd_comp_X_pow_iff_of_not_dvd`, `Polynomial.cyclotomic_mul_dvd_comp_X_pow_iff_of_not_dvd`: prime power-substitution identities and divisibility equivalences for cyclotomic polynomials.
- `ZMod.subgroupContract`, `ZMod.cosetSlice`, `ZMod.setMaskPoly_eq_comp_X_pow_subgroupContract`, `ZMod.setMaskPoly_eq_sum_cosetSlice`: contraction of subsets of $p\mathbb{Z}/M\mathbb{Z}$ to $\mathbb{Z}/(M/p)\mathbb{Z}$, mod-$p$ coset slices, and their mask-polynomial decompositions.
- `ZMod.IsTiling.cosetSlice_of_subset_grid`, `ZMod.IsTiling.card_cosetSlice_of_subset_grid`, `ZMod.IsTiling.cyclotomic_prime_dvd_right_of_subset_grid`, `ZMod.IsTiling.prime_mem_primePowCyclotomicDivisors_right_of_subset_grid`, `ZMod.IsTiling.prime_notMem_primePowCyclotomicDivisors_left_of_subset_grid`, `ZMod.IsTiling.satisfiesT2_iff_subgroupContract`, `ZMod.IsTiling.satisfiesT2_of_subgroupContract_and_cosetSlice`: Coven–Meyerowitz subgroup reduction for cyclic tilings contained in a prime subgroup $p\mathbb{Z}/M\mathbb{Z}$.
- `ZMod.dilateSet`, `ZMod.dilateSetNat`, `ZMod.IsTiling.injOn_dilateSet_left`, `ZMod.IsTiling.card_dilateSet`, `ZMod.IsTiling.dilateSet_left`, `ZMod.IsTiling.dilateSet_right`, `ZMod.IsTiling.dilateSetNat_left`, `ZMod.IsTiling.card_dilateSetNat`: Tijdeman's dilation theorem on $\mathbb{Z}/M\mathbb{Z}$ for integers and natural numbers coprime to $|A|$.
- `ZMod.IsTiling.primePowCyclotomicDivisors_dilateSetNat_prime`, `ZMod.IsTiling.primePowCyclotomicDivisors_dilateSet_prime`, `ZMod.IsTiling.satisfiesT2_dilateSetNat_prime_iff`, `ZMod.IsTiling.satisfiesT2_dilateSet_prime_iff`: preservation of prime-power cyclotomic divisors and `(T2)` under dilation by a prime not dividing $|A|$.
- `ZMod.exists_dilateSet_isTiling_and_ne_zmod_twelve`, `ZMod.exists_dilateSet_not_isTiling_of_not_coprime_zmod_twelve`: concrete `[Nontrivial]` witnesses on `ZMod 12` for nontrivial Tijdeman dilation, subgroup reduction, and sharpness of the coprimality hypothesis.

**Literature-linked results**

- *theorem, close match* — Subgroup reduction and modular coprime dilation theorems preserving cyclic tilings and condition (T2). (69 declarations; Coven & Meyerowitz 1999; Tijdeman 1995; Sands 2000)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Tijdeman 1995](https://doi.org/10.1017/cbo9780511661990.016), *Decomposition of the integers as a direct sum of two subsets*; [Sands 2000](https://doi.org/10.1112/s0024609300007189), *Replacement of Factors By Subgroups in the Factorization of Abelian Groups*


### Periodic Integer Tilings: Periodic Lifts, Sands's Theorem, and Two-Prime Coven–Meyerowitz

`PaperLib.Combinatorics.IntegerTiling.Tijdeman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/Tijdeman.lean) · 35 public theorems · 2 definitions · 826 lines

This module bridges cyclic tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ with $M$-periodic translational tilings of $\mathbb{Z}$, proves Sands's two-prime subgroup theorem for periods with at most two distinct prime divisors, and establishes the full Coven–Meyerowitz condition `(T2)` for periods with at most two prime factors, tiles whose cardinality has at most two prime factors, and cyclic tilings $A \oplus B = \mathbb{Z}/M\mathbb{Z}$ where $\gcd(|A|, |B|)$ has at most two prime factors (including almost-squarefree and squarefree periods).

**Main declarations**

- `ZMod.liftToInt`, `ZMod.periodicComplement`, `ZMod.isComplement_liftToInt_periodicComplement_iff`, `ZMod.IsTiling.isComplement_liftToInt_periodicComplement`, `ZMod.exists_isTiling_of_isComplement_periodic`: canonical lift of $A \subseteq \mathbb{Z}/M\mathbb{Z}$ to $\{0, \dots, M - 1\} \subset \mathbb{Z}$, $M$-periodic integer complement $T = \{\mathrm{val}(b) + M k : b \in B,\, k \in \mathbb{Z}\}$, and equivalence between `AddSubgroup.IsComplement` on $\mathbb{Z}$ and `ZMod.IsTiling`.
- `ZMod.IsTiling.exists_prime_subset_grid_of_card_primeFactors_le_two`, `ZMod.sands_subgroup_of_prime_pow`, `ZMod.sands_subgroup_of_two_primes`: Sands's two-prime subgroup theorem in `primeFactors`, prime-power, and two-prime-power forms.
- `ZMod.satisfiesT2_univ`, `ZMod.IsTiling.satisfiesT2_of_card_primeFactors_period_le_two`, `ZMod.IsTiling.satisfiesT2_of_card_primeFactors_le_two`, `ZMod.IsTiling.satisfiesT2_right_of_card_primeFactors_le_two`: the Coven–Meyerowitz `(T2)` theorem for periods with at most two prime factors and for tiles of arbitrary period whose cardinality has at most two prime factors.
- `ZMod.IsTiling.satisfiesT2_of_card_primeFactors_gcd_le_two`, `ZMod.IsTiling.satisfiesT2_of_almost_squarefree`, `ZMod.IsTiling.satisfiesT2_of_squarefree`: the two-common-prime tiling theorem ($\omega(\gcd(|A|, |B|)) \le 2$) and its specializations to periods squarefree outside at most two primes and squarefree periods.
- `ZMod.isTiling_grid_zero_image_range`, `ZMod.exists_isComplement_liftToInt_periodicComplement_int`, `ZMod.exists_not_isComplement_liftToInt_periodicComplement_int`, `ZMod.exists_sands_subgroup_unique_branch_zmod_twelve`, `ZMod.exists_not_subset_grid_of_zero_notMem_zmod_six`, `ZMod.exists_isTiling_three_prime_factors_satisfiesT2`: canonical grid–interval cyclic tilings and concrete `[Nontrivial]` positive, negative, and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Sands's subgroup factorization theorem for two-prime moduli and proof of (T2) when |primeFactors M| ≤ 2. (35 declarations; Sands 1957; Sands 1962; Coven & Meyerowitz 1999; Tijdeman 1995)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Nathanson 1996](https://doi.org/10.1007/978-1-4757-3845-2), *Additive Number Theory*; [Sands 1957](https://doi.org/10.1007/bf02025232), *On the factorisation of finite abelian groups*; [Sands 1962](https://doi.org/10.1007/bf02033634), *On the factorisation of finite abelian groups. II*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*; [Tijdeman 1995](https://doi.org/10.1017/cbo9780511661990.016), *Decomposition of the integers as a direct sum of two subsets*; [de Bruijn 1953](https://doi.org/10.1016/s1385-7258(53)50034-4), *On the Factorization of Finite Abelian Groups*


### Periodic Integer Tilings: Two-Prime Cyclotomic Decomposition and Three-Prime Fibering

`PaperLib.Combinatorics.IntegerTiling.TwoPrimeCyclotomic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/IntegerTiling/TwoPrimeCyclotomic.lean) · 16 public theorems · 2 definitions · 1,446 lines

Cyclotomic fiber decomposition for one- and two-prime moduli (de Bruijn–Lam–Leung), two-valued grid fibering and scale-$N$ lifts, flat-cuboid parallel-plane transfer for three-prime moduli, odd-prime missing-top-difference fibering, and concrete witnesses on `ZMod 6` and `ZMod 30` under standard Lean axioms.

**Main declarations**

- `ZMod.cyclotomic_dvd_maskPoly_iff_nonneg_fiber_decomp_prime_pow`, `ZMod.cyclotomic_dvd_maskPoly_iff_nonneg_fiber_decomp`: nonnegative fiber decompositions for one- and two-prime moduli.
- `ZMod.isTopFibered_or_of_cyclotomic_dvd_two_primes`, `ZMod.isNFiberedWithMult_or_of_cyclotomic_dvd_two_primes`, `ZMod.isTopFibered_or_of_cyclotomic_dvd_two_primes_set`: two-prime $\{0, c_0\}$-grid fibering and scale-$N$ lifts.
- `ZMod.isTopFibered_or_of_partition_two_directions_plane_inter_grid`, `ZMod.exists_isTopFibered_plane_inter_grid_of_parallel`, `ZMod.exists_isTopFibered_plane_inter_grid_of_parallel_of_partition`: three-prime parallel-plane flat-cuboid transfer.
- `ZMod.isTopFibered_or_of_missing_top_diff_weight`, `ZMod.isNFiberedWithMult_or_of_missing_top_diff`, `ZMod.isTopFibered_or_of_missing_top_diff`, `ZMod.isNFiberedWithMult_of_two_missing_top_diffs`, `ZMod.isTopFibered_of_two_missing_top_diffs`: missing-top-difference fibering.
- `ZMod.nonneg_fiber_decomp_witness_zmod_six`, `ZMod.parallel_plane_direction_switch_zmod_thirty`, `ZMod.missing_even_top_diff_not_fibered_zmod_thirty`: concrete non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, exact match* — Nonnegative fiber decomposition of cyclotomic zeros (de Bruijn–Lam–Leung), two-prime fibering, and ZMod 6/ZMod 30 witnesses. (16 declarations; de Bruijn 1953; Lam & Leung 2000; Łaba 2002; Coven & Meyerowitz 1999)

**Sources**: [Szabó 2004](https://doi.org/10.1007/978-93-86279-22-4), *Topics in Factorization of Abelian Groups*; [Tao & Vu 2006](https://doi.org/10.1017/cbo9780511755149), *Additive Combinatorics*; [de Bruijn 1953](https://doi.org/10.1016/s1385-7258(53)50034-4), *On the Factorization of Finite Abelian Groups*; [Lam & Leung 2000](https://doi.org/10.1006/jabr.1999.8089), *On Vanishing Sums of Roots of Unity*; [Łaba 2002](https://doi.org/10.1112/s0024610702003149), *The Spectral Set Conjecture and Multiplicative Properties of Roots of Polynomials*; [Coven & Meyerowitz 1999](https://doi.org/10.1006/jabr.1998.7628), *Tiling the Integers with Translates of One Finite Set*


