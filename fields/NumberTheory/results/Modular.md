# Modular

Area `PaperLib.NumberTheory.Modular` of DeepMind's PaperLib: 12 modules, 785 public theorems, 141 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Abelianization` | 77 | Abelianization, Modular Characters Modulo `12`, and the Commutator Subgroup |
| `FordCircle` | 53 | Ford Circles, Horoball Packings, Farey Tangency, and $\mathrm{SL}_2(\mathbb{Z})$ Covariance |
| `FreeProduct` | 72 | Free Product Structure, Ping-Pong Geometry, and Torsion of the Modular Group |
| `Gamma0TwoGenerators` | 33 | Generators of the Congruence Subgroup $\Gamma_0(2)$ |
| `HorocycleDistance` | 69 | Real Horocycles, Busemann Signed Distance, and Geodesic Excursion |
| `IndexTwoSubgroup` | 76 | Non-Real Möbius Actions and the Index-Two Subgroup $\Gamma^2$ of $\mathrm{PSL}_2(\mathbb{Z})$ |
| `LevelTwoDomain` | 77 | Level-Two Congruence Subgroups and Fundamental Domains |
| `Metaplectic` | 78 | The Integral Metaplectic Cover $\mathrm{Mp}_2(\mathbb{Z})$ and the Odd Theta Subgroup |
| `ModularTorus` | 85 | The Modular Torus, Commutator Generators, Hyperelliptic Involution, and Cusp Structure |
| `ModularTorusDomain` | 55 | Fundamental Ideal Quadrilateral and Geodesics on the Modular Torus |
| `PGLPresentation` | 63 | Presentation, Semidirect Structure, and Cusp Stabilizer of $\mathrm{PGL}_2(\mathbb{Z})$ |
| `TruncatedDomain` | 47 | Truncated Fundamental Domains, Hyperbolic Cusp Area, and Orbit Height Bounds |

### Abelianization, Modular Characters Modulo `12`, and the Commutator Subgroup

`PaperLib.NumberTheory.Modular.Abelianization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/Abelianization.lean) · 77 public theorems · 15 definitions · 943 lines

Unlike $\mathrm{SL}_2(F)$ over fields with at least four elements, $\mathrm{SL}_2(\mathbb{Z})$ is not perfect: its commutator subgroup has index $12$. This module develops the right-generator shift extension principle, constructs the explicit polynomial modular characters modulo $3$, $4$, $12$, and $6$, establishes the abelianizations of $\mathrm{SL}_2(\mathbb{Z})$ and $\mathrm{PSL}_2(\mathbb{Z})$, and proves that the commutator subgroups $[\mathrm{SL}_2(\mathbb{Z}), \mathrm{SL}_2(\mathbb{Z})]$ and $[\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$ are canonically isomorphic, act freely on $\mathbb{H}$, and have sharp principal congruence level $12$.

**Main declarations**

- `Subgroup.apply_eq_and_mul_inv_of_mul_eq_add`, `Subgroup.map_mul_of_closure_eq_top`, `MonoidHom.ofRightGeneratorShifts`: homomorphism extension from right-generator shifts.
- `ModularGroup.charMod3Fun`, `ModularGroup.charMod4Fun`, `ModularGroup.charMod12Fun`, `ModularGroup.pslCharMod6Fun`, `ModularGroup.embedZMod3To12`, `ModularGroup.embedZMod4To12`, `ModularGroup.charMod3`, `ModularGroup.charMod4`, `ModularGroup.charMod12`, `ModularGroup.pslCharMod6`: explicit modular characters modulo `3`, `4`, `12`, and `6`.
- `ModularGroup.sl2zAbelianizationEquiv`, `ModularGroup.psl2zAbelianizationEquiv`: abelianization isomorphisms onto `Multiplicative (ZMod 12)` and `Multiplicative (ZMod 6)`.
- `ModularGroup.commutator_sl2z_inf_center`, `ModularGroup.commutatorSL2ZEquivPSL2Z`, `ModularGroup.eq_one_of_mem_commutator_sl2z_of_smul_eq`, `ModularGroup.eq_one_of_mem_commutator_psl2z_of_smul_eq`, `ModularGroup.instIsCancelSMulCommutatorSL2Z`, `ModularGroup.instIsCancelSMulCommutatorPSL2Z`, `ModularGroup.gamma_le_commutator_sl2z_iff`, `ModularGroup.isCongruenceSubgroup_commutator_sl2z`: isomorphism, free upper-half-plane action, and sharp level `12` of the commutator subgroups.

**Sources**: [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*


### Ford Circles, Horoball Packings, Farey Tangency, and $\mathrm{SL}_2(\mathbb{Z})$ Covariance

`PaperLib.NumberTheory.Modular.FordCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/FordCircle.lean) · 53 public theorems · 9 definitions · 857 lines

Flags: 2 formalization caveats

This module develops the Euclidean geometry and upper-half-plane horoball model of Ford circles, their pairwise disjointness, Farey neighbor tangency, mediant triple tangency, and unconditional $\mathrm{SL}_2(\mathbb{Z})$ covariance unifying finite cusps with the cusp at infinity, following:

- `ModularGroup.inftyHoroball`, `ModularGroup.closedInftyHoroball`, `ModularGroup.inftyHorocycle`: open and closed horoballs and horocycles at infinity of height `h` in the upper half-plane `ℍ`;
- `ModularGroup.fordHoroball`, `ModularGroup.closedFordHoroball`, `ModularGroup.fordHorocycle`: intrinsic division-free open and closed Ford horoballs and Ford horocycles in `ℍ` attached to integer pairs `(p, q) ∈ ℤ²`, recovering `inftyHoroball 1` at `(±1, 0)` and identifying with Euclidean disks and circles of center `fordCenter p q` and radius `fordRadius q` whenever `q ≠ 0`;
- `ModularGroup.dist_fordCenter_sq_sub_add_fordRadius_sq`: the exact center-distance identity `dist (fordCenter p₁ q₁) (fordCenter p₂ q₂) ^ 2 - (fordRadius q₁ + fordRadius q₂) ^ 2 = ((p₁ * q₂ - p₂ * q₁) ^ 2 - 1) / (q₁ ^ 2 * q₂ ^ 2)` for `q₁ ≠ 0` and `q₂ ≠ 0`;
- Disjointness of open Ford disks and horoballs for `p₁ * q₂ ≠ p₂ * q₁`, disjointness of closed Ford disks and horoballs for `1 < |p₁ * q₂ - p₂ * q₁|`, Farey neighbor tangency characterization with explicit tangency point `fordTangencyPoint`, and Farey mediant triple tangency;
- Unconditional $\mathrm{SL}_2(\mathbb{Z})$ covariance of `fordHoroball`, `closedFordHoroball`, and `fordHorocycle` under the linear action `(p, q) ↦ (a p + b q, c p + d q)`, identifying finite Ford horoballs with $\mathrm{SL}_2(\mathbb{Z})$-translates of `inftyHoroball 1`.

**Main declarations**

- `ModularGroup.inftyHoroball`, `ModularGroup.closedInftyHoroball`, `ModularGroup.inftyHorocycle`: horoballs and horocycles at infinity in `ℍ`
- `ModularGroup.fordHoroball`, `ModularGroup.closedFordHoroball`, `ModularGroup.fordHorocycle`, `ModularGroup.fordCenter`, `ModularGroup.fordRadius`: intrinsic Ford horoballs/horocycles and Euclidean Ford centers and radii
- `ModularGroup.normSq_sub_fordCenter_sub_fordRadius_sq`, `ModularGroup.mem_fordHoroball_iff_mem_ball`, `ModularGroup.mem_closedFordHoroball_iff_mem_closedBall`, `ModularGroup.mem_fordHorocycle_iff_mem_sphere`, `ModularGroup.ofReal_mem_sphere_fordCenter_iff`, `ModularGroup.exists_re_eq_and_mem_fordHoroball_iff`: Euclidean disk equivalence, real-axis tangency, and vertical geodesic criterion
- `ModularGroup.dist_fordCenter_sq_sub_add_fordRadius_sq`: fundamental Ford center-distance identity
- `ModularGroup.disjoint_ball_fordCenter`, `ModularGroup.disjoint_fordHoroball`, `ModularGroup.disjoint_closedBall_fordCenter_of_one_lt_abs`, `ModularGroup.disjoint_closedFordHoroball_of_one_lt_abs`, `ModularGroup.fordTangencyPoint`, `ModularGroup.nonempty_sphere_fordCenter_inter_iff`, `ModularGroup.sphere_fordCenter_inter_eq_singleton`, `ModularGroup.fordHorocycle_inter_eq_singleton`: disjointness and Farey tangency theorem
- `ModularGroup.fordRadius_mediant_pos`, `ModularGroup.isCoprime_mediant_of_abs_sub_eq_one`, `ModularGroup.sphere_fordCenter_inter_mediant_left`, `ModularGroup.sphere_fordCenter_inter_mediant_right`, `ModularGroup.fordHorocycle_inter_mediant_left`, `ModularGroup.fordHorocycle_inter_mediant_right`: Farey mediant triple tangency
- `ModularGroup.fordLinearForm_smul`, `ModularGroup.normSq_fordLinearForm_smul_sub_im`, `ModularGroup.smul_fordHoroball`, `ModularGroup.smul_closedFordHoroball`, `ModularGroup.smul_fordHorocycle`, `ModularGroup.smul_inftyHoroball_one`, `ModularGroup.smul_inftyHoroball_one_of_c_eq_zero`, `ModularGroup.disjoint_fordHoroball_inftyHoroball_one`: $\mathrm{SL}_2(\mathbb{Z})$ covariance of the Ford horoball system

**Sources**: [Ford 1938](https://doi.org/10.1080/00029890.1938.11990863), *Fractions*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Hardy & Wright 2008](https://doi.org/10.1093/oso/9780199219858.001.0001), *An Introduction to the Theory of Numbers*


### Free Product Structure, Ping-Pong Geometry, and Torsion of the Modular Group

`PaperLib.NumberTheory.Modular.FreeProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/FreeProduct.lean) · 72 public theorems · 13 definitions · 979 lines

This module establishes `(ℤ/2ℤ) * (ℤ/3ℤ) ≃* PSL(2, ℤ)`, the universal mapping properties and trivial center of `PSL(2, ℤ)`, the modular triangle isomorphism `TriangleGroup 3 2 0 ≃* PSL(2, ℤ)`, and the conjugacy and order classifications of finite-order elements in general free products, `PSL(2, ℤ)`, and `SL(2, ℤ)`.

**Main declarations**

- `Monoid.coprodIBoolEquiv`, `Monoid.coprodBoolEquiv`, `Monoid.Coprod.lift_injective_of_ping_pong`.
- `Monoid.CoprodI.eq_one_or_exists_isConj_of_isOfFinOrder`, `Monoid.Coprod.exists_isConj_inl_or_inr_of_isOfFinOrder`, `Monoid.CoprodI.center_eq_bot_of_nontrivial`, `Monoid.Coprod.center_eq_bot`.
- `ModularGroup.cyclicZModHom`, `ModularGroup.psl2zLeftEmbedding`, `ModularGroup.psl2zRightEmbedding`, `ModularGroup.psl2zCoprodHom`, `ModularGroup.leftHalfPlane`, `ModularGroup.rightHalfPlane`.
- `ModularGroup.psl2zCoprodHom_bijective`, `ModularGroup.psl2zCoprodEquiv`, `ModularGroup.psl2zLift`, `ModularGroup.existsUnique_monoidHom_psl2z_of_S_TS`, `ModularGroup.psl2zLiftUS`, `ModularGroup.existsUnique_monoidHom_psl2z_of_U_S`, `ModularGroup.center_psl2z_eq_bot`.
- `TauCeti.ModularGroup.modularHom_bijective_free_product`, `TauCeti.ModularGroup.modularTriangleEquiv`.
- `ModularGroup.isConj_psl2z_of_isOfFinOrder`, `ModularGroup.exists_isOfFinOrder_psl2z_orderOf_iff`, `ModularGroup.orderOf_mem_of_isOfFinOrder_sl2z`, `ModularGroup.exists_isOfFinOrder_sl2z_orderOf_iff`, `ModularGroup.not_isOfFinOrder_coe_T`, `ModularGroup.not_isOfFinOrder_T`.

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*


### Generators of the Congruence Subgroup $\Gamma_0(2)$

`PaperLib.NumberTheory.Modular.Gamma0TwoGenerators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/Gamma0TwoGenerators.lean) · 33 public theorems · 2 definitions · 457 lines

This module establishes explicit finite generating sets and a structural induction principle for the Hecke congruence subgroup $\Gamma_0(2) \le \mathrm{SL}_2(\mathbb{Z})$ consisting of unimodular integer matrices with even lower-left entry, using only standard Lean axioms.

**Main declarations**

- **Generators and matrix API**: `ModularGroup.ST2S`, `ModularGroup.ST2S_def`, `ModularGroup.ST2S_coe`, `ModularGroup.ST2S_apply`, `ModularGroup.ST2S_zero_zero`, `ModularGroup.ST2S_zero_one`, `ModularGroup.ST2S_one_zero`, `ModularGroup.ST2S_one_one`, `ModularGroup.L2`, `ModularGroup.L2_coe`, `ModularGroup.L2_apply`, `ModularGroup.L2_zero_zero`, `ModularGroup.L2_zero_one`, `ModularGroup.L2_one_zero`, `ModularGroup.L2_one_one`, `ModularGroup.ST2S_inv_coe`, `ModularGroup.L2_inv_coe`, `ModularGroup.L2_eq_neg_ST2S_inv`, `ModularGroup.ST2S_inv_eq`, `ModularGroup.L2_zpow`, `ModularGroup.L2_zpow_mul_zero_zero`, `ModularGroup.L2_zpow_mul_one_zero`.
- **Membership, properness, and relations**: `ModularGroup.mem_gamma0Two_iff`, `ModularGroup.T_mem_gamma0Two`, `ModularGroup.ST2S_mem_gamma0Two`, `ModularGroup.L2_mem_gamma0Two`, `ModularGroup.neg_one_mem_gamma0Two`, `ModularGroup.S_notMem_gamma0Two`, `ModularGroup.gamma0Two_lt_top`, `ModularGroup.mul_ST2S_sq`, `ModularGroup.mul_L2_inv_sq`.
- **Generation and induction**: `ModularGroup.gamma0Two_eq_closure_three`, `ModularGroup.gamma0Two_eq_closure_two`, `ModularGroup.gamma0Two_eq_closure_T_L2`, `ModularGroup.gamma0Two_induction`.

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*


### Real Horocycles, Busemann Signed Distance, and Geodesic Excursion

`PaperLib.NumberTheory.Modular.HorocycleDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/HorocycleDistance.lean) · 69 public theorems · 8 definitions · 955 lines

This module develops real horoballs and horocycles in the upper half-plane `ℍ` attached to lax real vectors `(p, q) ∈ ℝ²`, the geometric signed distance from points and sets to horocycles, the Busemann–metric identity, exact geodesic–horocycle signed-distance formulas for vertical lines and hyperbolic companions, and strict separation monotonicity for geodesics separating another geodesic from the ideal center of a horocycle.

**Main declarations**

- `ModularGroup.realHoroball`, `ModularGroup.closedRealHoroball`, `ModularGroup.realHorocycle`: open horoballs, closed horoballs, and horocycles attached to real pairs `(p, q) ∈ ℝ²`, generalizing `ModularGroup.fordHoroball` and `ModularGroup.inftyHoroball`
- `ModularGroup.smul_realHoroball`, `ModularGroup.smul_closedRealHoroball`, `ModularGroup.smul_realHorocycle`: unconditional $\mathrm{SL}_2(\mathbb{R})$ covariance
- `ModularGroup.signedDistHorocycle`: geometric point-to-horocycle signed distance defined from `Metric.infDist` in the Poincaré metric on `ℍ`
- `ModularGroup.signedDistHorocycle_eq_log`: the fundamental Busemann–metric identity `signedDistHorocycle p q τ = Real.log (Complex.normSq ((q : ℂ) * τ - p) / τ.im)` for `(p, q) ≠ (0, 0)`
- `ModularGroup.signedDistSetHorocycle`, `ModularGroup.verticalGeodesic`: infimal signed distance from a subset of `ℍ` to a horocycle, and vertical geodesics `{τ : ℍ | τ.re = x}`
- `ModularGroup.signedDistSetHorocycle_verticalGeodesic`: Springborn's vertical geodesic signed distance `Real.log (2 * q ^ 2 * |x - p / q|)`
- `ModularGroup.signedDistSetHorocycle_companions`, `ModularGroup.exp_signedDistSetHorocycle_companions`: hyperbolic companion signed-distance formula `Real.log (2 / Real.sinh t₀ * (Real.cosh t₀ - Real.cosh t))`
- `ModularGroup.horocycleCenter`, `ModularGroup.SeparatesGeodesicPoint`, `ModularGroup.signedDistSetHorocycle_lt_of_separatesGeodesicPoint`: ideal centers, $\mathrm{PSL}_2(\mathbb{R})$-equivariant separation of a geodesic from an ideal point, and strict separation monotonicity of signed distance

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Ford 1938](https://doi.org/10.1080/00029890.1938.11990863), *Fractions*; [Series 1985](https://doi.org/10.1112/jlms/s2-31.1.69), *The Modular Surface and Continued Fractions*


### Non-Real Möbius Actions and the Index-Two Subgroup $\Gamma^2$ of $\mathrm{PSL}_2(\mathbb{Z})$

`PaperLib.NumberTheory.Modular.IndexTwoSubgroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/IndexTwoSubgroup.lean) · 76 public theorems · 10 definitions · 1,152 lines

This module develops, unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), the holomorphic Möbius actions of `SL(2, R)` and `PSL(2, R)` on `{z : ℂ // z.im ≠ 0}`, the conjugate order-three generators `pslGenY = [T S]` and `pslGenV = [S T]` of `PSL(2, ℤ)` with their explicit fractional linear formulas, and the unique index-two normal subgroup `indexTwoSubgroup = ⟨pslGenY, pslGenV⟩ ≤ PSL(2, ℤ)` together with its parity character, free-product isomorphism `(ℤ/3ℤ) * (ℤ/3ℤ) ≃* indexTwoSubgroup`, and abstract ping-pong and orbit-separation criteria.

**Main definitions**

- `ModularGroup.slMoebiusNonReal`, `ModularGroup.instMulActionSLNonReal`, `ModularGroup.instMulActionPSLNonReal`: holomorphic Möbius actions of `SL(2, R)` and `PSL(2, R)` on `{z : ℂ // z.im ≠ 0}` for any commutative ring `R` equipped with `[Algebra R ℝ]`.
- `ModularGroup.pslGenY`, `ModularGroup.pslGenV`: conjugate order-`3` generators `[T S]` and `[S T]` of `PSL(2, ℤ)`.
- `ModularGroup.indexTwoSubgroup`: the unique index-two normal subgroup `⟨pslGenY, pslGenV⟩ ≤ PSL(2, ℤ)`.
- `ModularGroup.pslParityHom`: the surjective parity homomorphism `PSL(2, ℤ) →* Multiplicative (ZMod 2)` sending `(S : PSL(2, ℤ))` to `Multiplicative.ofAdd 1` and `pslGenY` to `1`.
- `ModularGroup.indexTwoLeftEmbedding`, `ModularGroup.indexTwoRightEmbedding`, `ModularGroup.indexTwoCoprodHom`, `ModularGroup.indexTwoSubgroupCoprodEquiv`: cyclic factor embeddings and the free-product isomorphism `Monoid.Coprod (Multiplicative (ZMod 3)) (Multiplicative (ZMod 3)) ≃* indexTwoSubgroup`.

**Main results**

- `ModularGroup.coe_sl_smul_nonReal`, `ModularGroup.im_sl_smul_nonReal`, `ModularGroup.im_pos_psl_smul_nonReal_iff`, `ModularGroup.im_neg_psl_smul_nonReal_iff`, `ModularGroup.coe_psl_smul_nonReal_of_upperHalfPlane`, `ModularGroup.instFaithfulSMulPSL2RNonReal`, `ModularGroup.instFaithfulSMulPSL2ZNonReal`: coordinate and imaginary-part formulas, half-plane invariance, compatibility with `ℍ`, and faithfulness of the non-real Möbius actions of `PSL(2, ℝ)` and `PSL(2, ℤ)`.
- `ModularGroup.orderOf_pslGenY`, `ModularGroup.orderOf_pslGenV`, `ModularGroup.coe_S_smul_nonReal`, `ModularGroup.coe_S_smul_nonReal_eq_self_iff`, `ModularGroup.coe_T_smul_nonReal`, `ModularGroup.pslGenY_smul_nonReal`, `ModularGroup.pslGenY_sq_smul_nonReal`, `ModularGroup.pslGenV_smul_nonReal`, `ModularGroup.pslGenV_sq_smul_nonReal`: order-`3` relations and explicit non-real Möbius formulas for `[S]`, `[T]`, `pslGenY`, and `pslGenV`.
- `ModularGroup.ker_pslParityHom`, `ModularGroup.index_indexTwoSubgroup`, `ModularGroup.eq_indexTwoSubgroup_of_index_eq_two`, `ModularGroup.closure_range_sq_eq_indexTwoSubgroup`: characterization of `indexTwoSubgroup` as `ker pslParityHom`, its index `2`, uniqueness among index-`2` subgroups of `PSL(2, ℤ)`, and identification with the subgroup generated by all squares.
- `ModularGroup.indexTwoCoprodHom_injective`, `ModularGroup.range_indexTwoCoprodHom`, `ModularGroup.indexTwoCoprodHom_codRestrict_bijective`: ping-pong injectivity and surjectivity establishing `(ℤ/3ℤ) * (ℤ/3ℤ) ≃* indexTwoSubgroup`.
- `ModularGroup.indexTwoSubgroup_smul_mem_union_of_ne_one`, `ModularGroup.indexTwoSubgroup_smul_mem_or_exists_pslGenV_pow`, `ModularGroup.notMem_orbit_indexTwoSubgroup_of_cycle_mem`, `ModularGroup.re_smul_I_ne_zero_of_mem_indexTwoSubgroup`, `ModularGroup.ρ_notMem_orbit_indexTwoSubgroup_T_smul_ρ`: abstract ping-pong and orbit-separation theorems for `indexTwoSubgroup` actions and their geometric applications to `i`, `ρ`, and `T • ρ` in `ℍ`.

**Sources**: [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*


### Level-Two Congruence Subgroups and Fundamental Domains

`PaperLib.NumberTheory.Modular.LevelTwoDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/LevelTwoDomain.lean) · 77 public theorems · 21 definitions · 1,386 lines

This module develops the holomorphic Möbius action of $\mathrm{GL}_2(\mathbb{Z})$ on $\mathbb{C} \setminus \mathbb{R}$, the level-two congruence subgroups $\Gamma_\theta$ and $\Gamma(2)$ with their explicit coset decompositions and indices, and the three explicit fundamental domains $\mathcal{F}_1 = \mathcal{D}$, $\mathcal{F}_3$, and $\mathcal{F}_6$ together with their boundary-gluing quotients identifying them with the upper-half-plane orbit spaces of $\mathrm{SL}_2(\mathbb{Z})$, $\Gamma_\theta$, and $\Gamma(2)$.

**Main declarations**

- **Non-real Möbius action & orbit reduction**: `ModularGroup.glMoebiusNonReal`, `ModularGroup.instMulActionGLNonReal`, `ModularGroup.coe_toGL_smul_nonReal`, `ModularGroup.diagOneNegOneGL`, `ModularGroup.upperHalfPlaneOrbitEquivNonRealOrbit`, `ModularGroup.upperHalfPlaneOrbitEquivNonRealOrbitTop`.
- **Theta subgroup & principal level-two subgroup**: `ModularGroup.GammaTheta`, `ModularGroup.lowerShearTwo`, `ModularGroup.Gamma_two_le_GammaTheta`, `ModularGroup.isCongruenceSubgroup_GammaTheta`, `ModularGroup.map_modTwo_surjective`, `ModularGroup.GammaTheta_left_coset_decomp`, `ModularGroup.gammaThetaQuotientEquivFinThree`, `ModularGroup.Gamma_two_in_GammaTheta_coset_decomp`, `ModularGroup.gammaTwoSubgroupOfGammaThetaEquivFinTwo`, `ModularGroup.gammaTwoQuotientEquivFinSix`, `ModularGroup.index_GammaTheta`, `ModularGroup.relIndex_Gamma_two_GammaTheta`, `ModularGroup.index_Gamma_two`, `ModularGroup.natCard_SL2_ZMod_two`.
- **Fundamental domain $\mathcal{F}_1 = \mathcal{D}$**: `ModularGroup.fdOneRel`, `ModularGroup.fdOneSetoid`, `ModularGroup.fdOneRel_iff_orbit`, `ModularGroup.fdOneQuotientEquiv`.
- **Fundamental domain $\mathcal{F}_3$ for $\Gamma_\theta$**: `ModularGroup.fdThree`, `ModularGroup.exists_smul_mem_fdThree`, `ModularGroup.one_le_normSq_denom_of_mem_fdThree`, `ModularGroup.cases_of_mem_fdThree_smul_mem_fdThree`, `ModularGroup.fdThreeRel`, `ModularGroup.fdThree_orbit_iff`, `ModularGroup.fdThreeSetoid`, `ModularGroup.fdThreeQuotientEquiv`.
- **Fundamental domain $\mathcal{F}_6$ for $\Gamma(2)$**: `ModularGroup.fdSix`, `ModularGroup.S_smul_mem_fdSix_of_mem_fdThree`, `ModularGroup.mem_fdSix_iff_mem_fdThree_or_S_smul`, `ModularGroup.exists_smul_mem_fdSix`, `ModularGroup.cases_of_mem_fdSix_smul_mem_fdSix`, `ModularGroup.fdSixRel`, `ModularGroup.fdSix_orbit_iff`, `ModularGroup.fdSixSetoid`, `ModularGroup.fdSixQuotientEquiv`.

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Rankin 1977](https://doi.org/10.1017/cbo9780511566035), *Modular Forms and Functions*; [Serre 1973](https://doi.org/10.1007/978-1-4684-9884-4), *A Course in Arithmetic*


### The Integral Metaplectic Cover $\mathrm{Mp}_2(\mathbb{Z})$ and the Odd Theta Subgroup

`PaperLib.NumberTheory.Modular.Metaplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/Metaplectic.lean) · 78 public theorems · 21 definitions · 1,038 lines

Formalization of the integral metaplectic double cover $\mathrm{Mp}_2(\mathbb{Z})$ of $\mathrm{SL}_2(\mathbb{Z})$ inside `PaperLib.HalfIntegralModular.MetaplecticElem`, its presentation as a quotient of `TauCeti.BraidGroup 3` and universal lifting property, the index-$3$ odd theta subgroup $\Gamma_{\mathrm{odd}} = \langle T^2, S \rangle \le \mathrm{Mp}_2(\mathbb{Z})$ with its semidirect product splitting over a rank-$2$ free Sanov subgroup, and congruence reduction surjectivity.

**Main declarations**

- `ModularGroup.Mp2ZSubmonoid`, `ModularGroup.Mp2Z`, `ModularGroup.toSL2Z`, `ModularGroup.toSL2Z_surjective`, `ModularGroup.instInvMp2Z`, `ModularGroup.instGroupMp2Z`, `ModularGroup.mpS`, `ModularGroup.mpT`, `ModularGroup.mpZ`, `ModularGroup.mpJ`, `ModularGroup.mpNeg`, `ModularGroup.ker_toSL2Z_eq_zpowers_mpJ`, `ModularGroup.mpJ_ne_one`, `ModularGroup.mpJ_sq`, `ModularGroup.mpS_pow_eight`, `ModularGroup.mpZ_mem_center`, `ModularGroup.mpJ_mem_center`, `ModularGroup.mpS_sq`, `ModularGroup.closure_mpS_mpT`.
- `ModularGroup.braid3ToMp2Z`, `ModularGroup.braid3QuotientEquivMp2Z`, `ModularGroup.Mp2Z.lift`, `ModularGroup.Mp2Z.hom_ext`.
- `ModularGroup.gammaOdd`, `ModularGroup.gammaOdd_eq_comap_GammaTheta`, `ModularGroup.gammaOdd_left_coset_decomp`, `ModularGroup.gammaOddQuotientEquivFinThree`, `ModularGroup.index_gammaOdd`, `ModularGroup.sanovGensMp2Z`, `ModularGroup.sanovLiftMp2Z`, `ModularGroup.sanovSubgroupMp2Z`, `ModularGroup.sanovLiftMp2Z_injective`, `ModularGroup.sanovSubgroupMp2ZEquiv`, `ModularGroup.sanovSubgroupMp2Z_le_gammaOdd`, `ModularGroup.gammaOdd_le_normalizer_sanovSubgroupMp2Z`, `ModularGroup.sanovInGammaOdd`, `ModularGroup.zpowersInGammaOdd`, `ModularGroup.sanovSubgroupMp2Z_inf_zpowers_mpS`, `ModularGroup.sanovSubgroupMp2Z_sup_zpowers_mpS`, `ModularGroup.gammaOddEquivSemidirectProduct`.
- `ModularGroup.toSL2Z_comp_map_intCast_surjective`, `ModularGroup.gammaTwo_eq_closure_generators`, `ModularGroup.mpS_mem_gammaOdd`, `ModularGroup.mpT_sq_mem_gammaOdd`, `ModularGroup.mpT_notMem_gammaOdd`, `ModularGroup.mpS_mul_mpT_notMem_gammaOdd`, `ModularGroup.mpS_notMem_sanovSubgroupMp2Z`, `ModularGroup.mpJ_notMem_sanovSubgroupMp2Z`.

**Sources**: [Kubota 1969](https://openalex.org/W1497098672), *On automorphic functions and the reciprocity law in a number field*; [Shimura 1973](https://doi.org/10.2307/1970831), *On Modular Forms of Half Integral Weight*; [Gelbart 1976](https://doi.org/10.1007/bfb0077830), *Weil’s Representation and the Spectrum of the Metaplectic Group*; [Chang, Jennings & Ree 1958](https://doi.org/10.4153/cjm-1958-029-2), *On Certain Pairs of Matrices which Generate free Groups*


### The Modular Torus, Commutator Generators, Hyperelliptic Involution, and Cusp Structure

`PaperLib.NumberTheory.Modular.ModularTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/ModularTorus.lean) · 85 public theorems · 11 definitions · 827 lines

This module develops the group-theoretic and cusp-geometric foundations of the once-punctured modular torus $M = \mathbb{H} / [\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$:

- Generators $A = \begin{psmallmatrix} 1 & -1 \\ -1 & 2 \end{psmallmatrix} = [S, T]$ and $B = \begin{psmallmatrix} 1 & 1 \\ 1 & 2 \end{psmallmatrix} = [S, T^{-1}]$, commutator identity $[A^{-1}, B^{-1}] = -(T^6)$, and subgroup identifications $\langle [A], [B] \rangle = [\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$ and $\langle A, B \rangle = [\mathrm{SL}_2(\mathbb{Z}), \mathrm{SL}_2(\mathbb{Z})]$;
- The index-$2$ normal extension $\widehat{G} = \langle G, [T]^3 \rangle \le \mathrm{PSL}_2(\mathbb{Z})$ of index $3$, characterized by $\bar{\phi}_6(g) \in \{0, 3\}$;
- `ModularTorus`, $6$-periodicity, the hyperelliptic involution $z \mapsto z + 3$ matching every $\sigma \in \widehat{G} \setminus G$, single-cusp transitivity on $\mathbb{Q} \cup \{\infty\}$, and the Ford-horoball cusp neighborhood and boundary horocycle.

**Main declarations**

- `ModularGroup.torusGenA`, `ModularGroup.torusGenB`, `ModularGroup.closure_coe_torusGenA_coe_torusGenB`, `ModularGroup.closure_torusGenA_torusGenB`: explicit commutator generators of $[\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$ and $[\mathrm{SL}_2(\mathbb{Z}), \mathrm{SL}_2(\mathbb{Z})]$.
- `ModularGroup.modularTorusExtGroup`, `ModularGroup.mem_modularTorusExtGroup_iff`, `ModularGroup.relIndex_commutator_psl2z_modularTorusExtGroup`, `ModularGroup.index_modularTorusExtGroup`: the extended group $\widehat{G}$ of index $3$.
- `ModularGroup.ModularTorus`, `ModularGroup.modularTorusProj`, `ModularGroup.modularTorusInvolution`, `ModularGroup.modularTorusInvolution_eq_proj_smul`: the quotient modular torus and its hyperelliptic involution.
- `ModularGroup.isCusp`, `ModularGroup.isCusp_iff_exists_commutator_psl2z_smul_infty`, `ModularGroup.exists_commutator_psl2z_smul_eq_of_isCusp`, `ModularGroup.modularTorusCusp`, `ModularGroup.modularTorusCuspBoundary`, `ModularGroup.mem_modularTorusCusp_iff`, `ModularGroup.mem_modularTorusCuspBoundary_iff`: rational cusps, single-cusp transitivity, and the Ford-horoball cusp neighborhood.

**Sources**: [Series 1985](https://doi.org/10.1112/jlms/s2-31.1.69), *The Modular Surface and Continued Fractions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*


### Fundamental Ideal Quadrilateral and Geodesics on the Modular Torus

`PaperLib.NumberTheory.Modular.ModularTorusDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/ModularTorusDomain.lean) · 55 public theorems · 9 definitions · 1,209 lines

This module develops the ideal-polygon fundamental domain geometry and geodesic classification on the once-punctured modular torus $M = \mathbb{H} / [\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$:

- Closed and open ideal triangles `idealTriangleInfty x₁ x₂`, `openIdealTriangleInfty x₁ x₂` and ideal quadrilaterals `idealQuadInfty x₁ x₂ x₃`, `openIdealQuadInfty x₁ x₂ x₃` with a vertex at $\infty$, their interiors, closures, and hyperbolic areas $\pi$ and $2\pi$;
- The covolume fundamental-domain criterion for $[\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$ (`isFundamentalDomain_commutator_psl2z_iff_ae_covers` and `isFundamentalDomain_commutator_psl2z_tfae_of_locallyFinite`);
- The fundamental ideal quadrilateral $(-1, 0, 1, \infty)$ for $[\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$ together with its $[A]$- and $[B]$-side-gluing equations;
- Geodesics in `ModularTorus`: cusp-to-cusp geodesics, triviality of their $G$-stabilizers, equivalence of simplicity and injectivity for cusp-to-cusp geodesics, closed geodesics, and irrationality of closed-geodesic endpoints.

**Main declarations**

- `ModularGroup.idealTriangleInfty`, `ModularGroup.openIdealTriangleInfty`, `ModularGroup.idealQuadInfty`, `ModularGroup.openIdealQuadInfty`, `ModularGroup.volume_idealTriangleInfty`, `ModularGroup.volume_idealQuadInfty`: ideal triangles and quadrilaterals with vertex at $\infty$ and their hyperbolic areas.
- `ModularGroup.commutatorPSL2ZRefDomain`, `ModularGroup.isFundamentalDomain_commutator_psl2z_iff_ae_covers`, `ModularGroup.isFundamentalDomain_commutator_psl2z_tfae`, `ModularGroup.isFundamentalDomain_commutator_psl2z_tfae_of_locallyFinite`: covolume fundamental-domain criteria for $[\mathrm{PSL}_2(\mathbb{Z}), \mathrm{PSL}_2(\mathbb{Z})]$.
- `ModularGroup.isFundamentalDomain_idealQuadInfty_neg_one_zero_one`, `ModularGroup.disjoint_smul_openIdealQuadInfty_neg_one_zero_one`, `ModularGroup.torusGenA_smul_re_eq_one`, `ModularGroup.torusGenB_smul_re_eq_neg_one`: fundamental ideal quadrilateral $(-1, 0, 1, \infty)$ and side gluings.
- `ModularGroup.torusGeodesic`, `ModularGroup.HasBothEndsInCusp`, `ModularGroup.IsSimpleTorusGeodesic`, `ModularGroup.IsClosedTorusGeodesic`, `ModularGroup.hasBothEndsInCusp_iff_exists_rat_mem_commutator`, `ModularGroup.isSimpleTorusGeodesic_iff_disjoint_of_hasBothEndsInCusp`, `ModularGroup.isSimpleTorusGeodesic_iff_injective_of_hasBothEndsInCusp`, `ModularGroup.isClosedTorusGeodesic_iff_exists_period`, `ModularGroup.not_hasBothEndsInCusp_of_isClosedTorusGeodesic`: cusp-to-cusp, simple, and closed geodesics on the modular torus.

**Sources**: [Series 1985](https://doi.org/10.1112/jlms/s2-31.1.69), *The Modular Surface and Continued Fractions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Bowditch 1998](https://doi.org/10.1112/s0024611598000604), *Markoff triples and quasifuchsian groups*


### Presentation, Semidirect Structure, and Cusp Stabilizer of $\mathrm{PGL}_2(\mathbb{Z})$

`PaperLib.NumberTheory.Modular.PGLPresentation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/PGLPresentation.lean) · 63 public theorems · 19 definitions · 1,048 lines

This module develops the canonical generators, finite presentation, universal mapping property, rational projective-line action, and cusp stabilizer at $\infty$ for $\mathrm{PGL}_2(\mathbb{Z})$:

1. **Canonical generators and determinant character**: `ModularGroup.pglS`, `ModularGroup.pglT`, `ModularGroup.pglN`, `ModularGroup.pglJ`, and `ModularGroup.pglDet : PGL(2, ℤ) →* ℤˣ`, together with the exact index-`2` decomposition `g = toPGL γ * (if b then pglN else 1)` and conjugation automorphism `ModularGroup.conjDiagPSL : PSL(2, ℤ) →* PSL(2, ℤ)`.
2. **Presentation and universal property**: `ModularGroup.pgl2zLift`, `ModularGroup.existsUnique_monoidHom_pgl2z`, `ModularGroup.PGLGen`, `ModularGroup.pglRelators`, and `ModularGroup.pgl2zPresentedGroupEquiv` establishing $\langle R, S, N \mid S^2 = (R S)^3 = N^2 = (N R)^2 = (N S)^2 = 1 \rangle \simeq \mathrm{PGL}_2(\mathbb{Z})$, together with generation by `pglT` and `pglJ`.
3. **Rational projective-line action and cusp stabilizers**: base-change homomorphisms `ModularGroup.psl2zToPSL2` and `ModularGroup.pgl2zToPGL2`, transitivity of $\mathrm{PSL}_2(\mathbb{Z})$ on $\mathbb{P}^1(\mathbb{Q})$, and exact characterizations of the stabilizers of $\infty \in \mathbb{P}^1(\mathbb{Q})$ in $\mathrm{PSL}_2(\mathbb{Z})$ and $\mathrm{PGL}_2(\mathbb{Z})$.

**Main declarations**

- `ModularGroup.pglS`, `ModularGroup.pglT`, `ModularGroup.pglN`, `ModularGroup.pglJ`, `ModularGroup.reflNegGL`, `ModularGroup.pglDet`, `ModularGroup.conjDiagSL`, `ModularGroup.conjDiagPSL`.
- `ModularGroup.pgl2zLift`, `ModularGroup.pgl2zLift_pglT`, `ModularGroup.pgl2zLift_pglS`, `ModularGroup.pgl2zLift_pglN`, `ModularGroup.existsUnique_monoidHom_pgl2z`.
- `ModularGroup.PGLGen`, `ModularGroup.pglRelators`, `ModularGroup.pgl2zPresentedGroupEquiv`, `ModularGroup.closure_pglT_pglS_pglN`, `ModularGroup.closure_pglT_pglJ`.
- `ModularGroup.psl2zToPSL2`, `ModularGroup.pgl2zToPGL2`, `ModularGroup.exists_psl2z_smul_infty_eq`, `ModularGroup.mem_stabilizer_psl2z_infty_iff`, `ModularGroup.mem_stabilizer_pgl2z_infty_iff`.

**Sources**: [Coxeter & Moser 1972](https://doi.org/10.1007/978-3-662-21946-1), *Generators and Relations for Discrete Groups*; [Lyndon & Schupp 2001](https://doi.org/10.1007/978-3-642-61896-3), *Combinatorial Group Theory*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*


### Truncated Fundamental Domains, Hyperbolic Cusp Area, and Orbit Height Bounds

`PaperLib.NumberTheory.Modular.TruncatedDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/Modular/TruncatedDomain.lean) · 47 public theorems · 3 definitions · 907 lines

This module develops the threshold geometry, exact hyperbolic volume formulas, orbit height reciprocity and maximization, and Siegel-set transporter finiteness for the truncated standard fundamental domain `ModularGroup.truncatedFundamentalDomain` of $\mathrm{SL}_2(\mathbb{Z})$ acting on the upper half-plane $\mathbb{H}$, following (`\label{subsec:truncated-domain}`):

- `ModularGroup.fdCusp` and `ModularGroup.maxOrbitHeight`: the cusp tail $\mathcal{D}^{> y} = \{\tau \in \mathcal{D} : \mathrm{Im}\,\tau > y\}$ above height $y \in \mathbb{R}$ and maximal orbit height $h_{\max}(q) = \sup\{\mathrm{Im}\,\tau : [\tau] = q\}$ on $\mathrm{SL}_2(\mathbb{Z}) \backslash \mathbb{H}$;
- Threshold geometry at $\frac{\sqrt{3}}{2}$: lower boundedness and infimum $\inf_{\tau \in \mathcal{D}} \mathrm{Im}\,\tau = \frac{\sqrt{3}}{2}$, disjoint partition $\mathcal{D} = \mathcal{D}_y \sqcup \mathcal{D}^{> y}$, nonemptiness/emptiness criteria, threshold slice $\mathcal{D}_{\sqrt{3}/2} = \{\rho, \rho + 1\}$, and redundancy vs. non-redundancy of the unit-circle condition on $\mathcal{D}^{> y}$;
- Exact hyperbolic area formulas with respect to `volume : Measure ℍ` ($y^{-2}\,dx\,dy$): vertical strip area `(b - a) / y`, high-truncation regime $y \ge 1$ giving $\mu(\mathcal{D}^{> y}) = 1 / y$ and $\mu(\mathcal{D}_y) = \pi / 3 - 1 / y$, arc-cutting regime $\frac{\sqrt{3}}{2} \le y \le 1$ giving $\mu(\mathcal{D}_y) = \pi / 3 - 2 \arcsin(\sqrt{1 - y^2}) - (1 - 2\sqrt{1 - y^2}) / y$, vanishing below $\frac{\sqrt{3}}{2}$, strict positivity iff $y > \frac{\sqrt{3}}{2}$, and convergence $\lim_{y \to +\infty} \mu(\mathcal{D}_y) = \pi / 3 = \mu(\mathcal{D})$;
- Height reciprocity $\mathrm{Im}(\gamma \cdot \tau)\,\mathrm{Im}\,\tau \le 1 / c^2 \le 1$ for $c = \gamma_{1,0} \ne 0$ with equality iff $\mathrm{Re}\,\tau = -d / c$, collar isolation above height $1$, global orbit height maximization on $\mathcal{D}$ (strict on $\mathcal{D}^\circ$ for $c \ne 0$), evaluation $h_{\max}([\tau]) = \mathrm{Im}\,\tau$ for $\tau \in \mathcal{D}$, and quotient image $\{[\tau] : \tau \in \mathcal{D}_y\} = \{q : h_{\max}(q) \le y\}$;
- `ModularGroup.siegelTransporter`: finiteness of bounded-norm-square integer pairs $\{(c, d) \in \mathbb{Z}^2 : |c\tau + d|^2 \le B\}$, high bottom rows, and $\Sigma(\tau; R, h)$ ($h > 0$).

**Main declarations**

- `ModularGroup.fdCusp`, `ModularGroup.maxOrbitHeight`: cusp tail $\mathcal{D}^{> y}$ and maximal orbit height
- `ModularGroup.sInf_image_im_fd`, `ModularGroup.truncatedFundamentalDomain_union_fdCusp`, `ModularGroup.truncatedFundamentalDomain_sqrt_three_div_two`, `ModularGroup.fdCusp_eq_of_one_le`, `ModularGroup.fdCusp_ssubset_of_lt_one`: threshold geometry and cusp decomposition
- `ModularGroup.volume_verticalStrip`, `ModularGroup.volume_fdCusp_of_one_le`, `ModularGroup.volume_truncatedFundamentalDomain_of_one_le`, `ModularGroup.volume_fdCusp_of_mem_Icc`, `ModularGroup.volume_truncatedFundamentalDomain_of_mem_Icc`, `ModularGroup.volume_truncatedFundamentalDomain_of_le`, `ModularGroup.volume_truncatedFundamentalDomain_pos_iff`, `ModularGroup.tendsto_volume_truncatedFundamentalDomain_atTop`: exact hyperbolic volume formulas
- `ModularGroup.im_smul_mul_im_le_one_div_sq`, `ModularGroup.im_smul_mul_im_eq_one_div_sq_iff`, `ModularGroup.c_eq_zero_of_one_lt_im_of_one_le_im_smul`, `ModularGroup.im_smul_le_im_of_mem_fd`, `ModularGroup.im_smul_lt_im_of_mem_fdo`, `ModularGroup.maxOrbitHeight_mk_of_mem_fd`, `ModularGroup.image_mk_truncatedFundamentalDomain`: height reciprocity, collar isolation, and orbit height maximization
- `ModularGroup.siegelTransporter`, `ModularGroup.finite_setOf_normSq_le`, `ModularGroup.finite_bottomRow_of_le_im_smul`, `ModularGroup.finite_siegelTransporter`: finiteness of high bottom rows and Siegel-set transporters

**Sources**: [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*


