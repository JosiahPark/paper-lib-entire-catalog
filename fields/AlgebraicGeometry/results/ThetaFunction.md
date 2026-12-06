# Theta Function

Area `PaperLib.AlgebraicGeometry.ThetaFunction` of DeepMind's PaperLib: 7 modules, 330 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Analytic` | 51 | Analytic Riemann Theta Functions with Characteristics and Analytic Weil Sets |
| `Aronhold` | 29 | Genus-3 Aronhold Systems, Weber Bitangents, and Coble's Kummer Quartic |
| `Characteristic` | 57 | Theta Characteristics, Quadratic Refinements, Arf Invariant, and Walsh–Hadamard Inversion |
| `IsotropicDescent` | 19 | Isotropic Level Subgroups, Averaged Descent Sections, and Quotient Weil Functions |
| `Koizumi` | 24 | Genus-$g$ Riemann Theta Series and Koizumi–Riemann Duplication Identities |
| `RiemannQuartic` | 75 | Weber's Bitangent Matrix and Riemann's Plane Quartic Reconstruction |
| `ThetaGroup` | 75 | Mumford Theta Groups, Weil Sets, and Normalization Theory |

### Analytic Riemann Theta Functions with Characteristics and Analytic Weil Sets

`PaperLib.AlgebraicGeometry.ThetaFunction.Analytic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/Analytic.lean) · 51 public theorems · 12 definitions · 971 lines

Flags: 1 formalization caveat

This module develops the complex-analytic theory of Riemann theta functions on the Siegel upper half-space `Matrix.SiegelUpperHalfSpace (Fin g)` (from `PaperLib.AlgebraicGeometry.HodgeStructure.SiegelSpace.Basic`):

1. **Analytic Symplectic and Asymmetric Pairings**: For period matrix $\Omega \in \mathfrak{H}_g$ and $N \in \mathbb{N}$, we define the analytic asymmetric pairing $d_N(\Omega x_1 + y_1, \Omega x_2 + y_2) = \exp(-2\pi i N ({}^t x_1 y_2))$ and analytic Weil pairing $\langle \Omega x_1 + y_1, \Omega x_2 + y_2 \rangle = \exp(-2\pi i N ({}^t x_1 y_2 - {}^t x_2 y_1))$, proving skew-symmetry, alternation, bi-multiplicativity, splitting $d_N(u, v)/d_N(v, u) = \langle u, v \rangle$, and $N$-th root of unity values on $\frac{1}{N}\Lambda_\Omega$.
2. **Quasi-Periodic Fundamental Theta Functions and Characteristics**: We define `IsFundamentalTheta` capturing the lattice quasi-periodicity law $\theta(z + \Omega m + n) = \exp(-\pi i\, {}^t m \Omega m - 2\pi i\, {}^t m z)\, \theta(z)$ for all $m, n \in \mathbb{Z}^g$, construct `thetaChar` $\theta\begin{bsmallmatrix}a\\b\end{bsmallmatrix}(z, \Omega) = \exp(\pi i\, {}^t a \Omega a + 2\pi i\, {}^t a(z + b))\, \theta(z + \Omega a + b)$, and prove its lattice quasi-periodicity, integer characteristic shift law $\theta\begin{bsmallmatrix}a+m\\b+n\end{bsmallmatrix} = \exp(2\pi i\, {}^t a n)\, \theta\begin{bsmallmatrix}a\\b\end{bsmallmatrix}$, and half-integer reflection laws.
3. **Analytic Level-$N$ Weil Functions**: We define $f_{(a, b)}(z) = (\theta\begin{bsmallmatrix}a\\b\end{bsmallmatrix}(z, \Omega) / \theta\begin{bsmallmatrix}0\\0\end{bsmallmatrix}(z, \Omega))^N$, proving $\Lambda_\Omega$- periodicity, invariance under integer characteristic shifts $(a, b) \mapsto (a + m, b + n)$, and the exact normal Weil set cocycle relation $f_{(a_1, b_1)}(z) f_{(a_2, b_2)}(z + \Omega a_1 + b_1) = d_N(\Omega a_1 + b_1, \Omega a_2 + b_2) f_{(a_1 + a_2, b_1 + b_2)}(z)$.
4. **Convergent Classical Riemann Theta Series & Siegel Model Witness**: We construct the explicit convergent Gaussian-lattice series `oneDimTheta` and genus-$g$ diagonal Siegel theta function `siegelModelTheta`, proving `IsFundamentalTheta` and non-vanishing at $z = 0$ as domain-authentic `[Nontrivial]` witnesses.

**Main declarations**

- `AlgebraicGeometry.complexDot`, `AlgebraicGeometry.quadOmega`, `AlgebraicGeometry.bilinOmega`, `AlgebraicGeometry.latticePoint`.
- `AlgebraicGeometry.analyticAsymmetricPairing`, `AlgebraicGeometry.analyticWeilPairing`, `AlgebraicGeometry.analyticAsymmetricPairing_div_swap`, `AlgebraicGeometry.analyticWeilPairing_pow_N_eq_one`.
- `AlgebraicGeometry.IsFundamentalTheta`, `AlgebraicGeometry.thetaChar`, `AlgebraicGeometry.thetaChar_add_latticePoint`, `AlgebraicGeometry.thetaChar_add_int_char`.
- `AlgebraicGeometry.analyticWeilFunc`, `AlgebraicGeometry.analyticWeilFunc_add_latticePoint`, `AlgebraicGeometry.analyticWeilFunc_add_int_char`, `AlgebraicGeometry.analyticWeilFunc_cocycle`.
- `AlgebraicGeometry.siegelModelTheta`, `AlgebraicGeometry.isFundamentalTheta_siegelModelTheta`.

**Sources**: [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*; [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*; [Mumford 1966](https://doi.org/10.1007/bf01389737), *On the equations defining abelian varieties. I*


### Genus-3 Aronhold Systems, Weber Bitangents, and Coble's Kummer Quartic

`PaperLib.AlgebraicGeometry.ThetaFunction.Aronhold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/Aronhold.lean) · 29 public theorems · 12 definitions · 766 lines

This module develops the genus-$3$ symplectic combinatorics of Aronhold systems and Coble's quartic hypersurface in $\mathbb{P}^7$:

1. **Binary Indexing of Genus-$3$ Characteristics (`AlgebraicGeometry.thetaCharOfFin64`)**: Equivalence `thetaCharFin64Equiv : Fin 64 ≃ (Fin 3 → ZMod 2) × (Fin 3 → ZMod 2)` encoding $i = \sum_{j=0}^5 c_j 2^j$ with top characteristic $(c_3, c_4, c_5)$ and bottom characteristic $(c_0, c_1, c_2)$ (matching Weber–Riemann numbering).
2. **Aronhold Systems and Weber's $6 \times 7$ System (`AlgebraicGeometry.IsAronholdSystem`)**: A $7$-tuple of odd genus-$3$ theta characteristics whose pairwise sums are odd (equivalently pairwise symplectic pairing equals $1$) and whose total sum vanishes. We define Weber's canonical $7$-tuple `weberReducedCol`, prove `isAronholdSystem_weberReducedCol`, and establish the invertible $6 \times 6$ additive equivalence `aronholdBasisEquiv` recovering $(\delta_{\mathcal{D}}, E_1, \dots, E_6)$ from any $7$-tuple $(L_1, \dots, L_7)$ over a $2$-torsion abelian group.
3. **Coble's Genus-$3$ Kummer Quartic (`AlgebraicGeometry.cobleQuartic`)**: The $15$-term homogeneous degree-$4$ polynomial $F_\Omega(X_0, \dots, X_7)$ defining the genus-$3$ Kummer variety in $\mathbb{P}^7$, together with its $(\mathbb{Z}/2\mathbb{Z})^3$ index-shift and sign-flip symmetries (`cobleQuartic_shift_inv`, `cobleQuartic_sign_inv`), explicit partial derivatives `cobleQuarticDeriv`, Euler's identity $\sum_a X_a \partial_a F_\Omega(X) = 4 F_\Omega(X)$, and equivariance of the gradient and singular locus under the $2$-torsion action (`cobleQuarticDeriv_twoTorsion_equiv`, `cobleQuarticDeriv_eq_zero_twoTorsion_iff`).

**Main declarations**

- `AlgebraicGeometry.thetaCharOfFin64`, `AlgebraicGeometry.fin64OfThetaChar`, `AlgebraicGeometry.thetaCharFin64Equiv`.
- `AlgebraicGeometry.IsAronholdSystem`, `AlgebraicGeometry.weberReducedCol`, `AlgebraicGeometry.isAronholdSystem_weberReducedCol`, `AlgebraicGeometry.aronholdBasisEquiv`.
- `AlgebraicGeometry.cobleQuartic`, `AlgebraicGeometry.cobleQuartic_smul`, `AlgebraicGeometry.cobleQuartic_shift_inv`, `AlgebraicGeometry.cobleQuartic_sign_inv`, `AlgebraicGeometry.cobleQuarticDeriv`, `AlgebraicGeometry.cobleQuartic_euler`, `AlgebraicGeometry.cobleQuarticDeriv_twoTorsion_equiv`, `AlgebraicGeometry.cobleQuarticDeriv_eq_zero_twoTorsion_iff`.

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Coble 1929](https://doi.org/10.1090/coll/010), *Algebraic Geometry and Theta Functions*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Mumford 1971](https://doi.org/10.24033/asens.1209), *Theta characteristics of an algebraic curve*


### Theta Characteristics, Quadratic Refinements, Arf Invariant, and Walsh–Hadamard Inversion

`PaperLib.AlgebraicGeometry.ThetaFunction.Characteristic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/Characteristic.lean) · 57 public theorems · 11 definitions · 708 lines

This module develops the $\mathbb{F}_2$-symplectic geometry of theta characteristics, quadratic refinements, the Arf invariant, hyperelliptic Weierstrass subsets, Schrödinger eigenspaces, and Walsh–Hadamard duality over $(\mathbb{Z}/2\mathbb{Z})^g \times (\mathbb{Z}/2\mathbb{Z})^g$:

1. **Mod-$2$ Symplectic Form, Quadratic Refinements, and Arf Invariant**: For arbitrary genus $g$, we define the standard symplectic pairing `symplecticPairing2` on $V_g = (\mathrm{Fin}\,g \to \mathrm{ZMod}\,2)^2$, the quadratic refinement predicate `IsQuadraticRefinement2`, the Mumford quadratic form `mumfordQuadForm`, the Arf invariant `arfInvariant`, even/odd characteristic predicates `IsEvenThetaChar` / `IsOddThetaChar`, their shift laws, the genus-$3$ counts $64 = 36 + 28$, and the unique determination of the distinguished even characteristic $\delta$ from base-vector parities and hyperelliptic Weierstrass subset cardinalities.
2. **Schrödinger Basis & $2$-Torsion Action**: Using `zmod2Sign` ($\chi(x) = (-1)^x \in R$), we define the asymmetric $2$-torsion pairing `twoTorsionSignPairing`, the Schrödinger basis vectors $\theta_P = \sum_{Q \in W_2} d(P, Q) \tilde{f}_{P+Q}$, prove the theta-group action formula $(Q, \tilde{f}_Q) \cdot \theta_P = d(Q' + P, Q'') \theta_{P + Q'}$, Fourier inversion back to $\tilde{f}_{(P, Q)}$, and the Kummer coordinate permutation-up-to-sign law.
3. **Walsh–Hadamard Inversion & Abstract Koizumi Equivalence**: We define the Walsh character `walshSign` on $(\mathrm{Fin}\,g \to \mathrm{ZMod}\,2)^2$, prove character orthogonality and Walsh–Hadamard inversion over any commutative ring in which $2$ is invertible, and prove the exact equivalence (`koizumi_schroedinger_to_iff_to_schroedinger`) between the forward and inverse Koizumi addition identities.

**Main declarations**

- `AlgebraicGeometry.symplecticPairing2`, `AlgebraicGeometry.IsQuadraticRefinement2`, `AlgebraicGeometry.mumfordQuadForm`, `AlgebraicGeometry.arfInvariant`, `AlgebraicGeometry.IsEvenThetaChar`, `AlgebraicGeometry.IsOddThetaChar`.
- `AlgebraicGeometry.card_thetaChar_three`, `AlgebraicGeometry.card_evenThetaChar_three`, `AlgebraicGeometry.card_oddThetaChar_three`, `AlgebraicGeometry.unique_delta_char_of_base_parity`, `AlgebraicGeometry.unique_delta_char_of_weierstrass_congruence`.
- `AlgebraicGeometry.zmod2Sign`, `AlgebraicGeometry.twoTorsionSignPairing`, `AlgebraicGeometry.schroedingerTheta`, `AlgebraicGeometry.thetaGroupAct_schroedingerTheta`, `AlgebraicGeometry.recover_weilSection_from_schroedinger`.
- `AlgebraicGeometry.walshSign`, `AlgebraicGeometry.walshHadamard_inversion`, `AlgebraicGeometry.koizumi_schroedinger_to_iff_to_schroedinger`.

**Sources**: [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*; [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*; [Mumford 1971](https://doi.org/10.24033/asens.1209), *Theta characteristics of an algebraic curve*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*


### Isotropic Level Subgroups, Averaged Descent Sections, and Quotient Weil Functions

`PaperLib.AlgebraicGeometry.ThetaFunction.IsotropicDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/IsotropicDescent.lean) · 19 public theorems · 5 definitions · 299 lines

This module develops Mumford's isotropic descent theory for level subgroups of theta groups and quotient Weil functions along odd-degree isogenies:

1. **Isotropic Level Subgroups (`AlgebraicGeometry.IsIsotropicSubgroup`)**: An additive subgroup $V \le A$ is isotropic for an alternating pairing $e$ if $e(P, Q) = 1$ for all $P, Q \in V$. On any isotropic subgroup, the odd-level pairing $d_\ell(P, Q) = e_\ell(P, Q)^{(\ell+1)/2}$ vanishes identically, so a normal Weil set splits $V$ into a level subgroup `levelSubgroupHom : Multiplicative V →* ThetaGroup tr`.
2. **Averaged Descent Sections (`AlgebraicGeometry.averagedThetaSection`)**: The averaged section $\tilde{\theta} = \sum_{P \in V} \tilde{f}_P$ is invariant under the theta-group action of every $Q \in V$.
3. **Quotient Level-$2$ Weil Functions & Mumford Sign Characters**: Pulling back level-$2$ Weil functions along an odd-degree isogeny $\psi$ yields `quotientWeilPullback` $\eta_S^\ell T_S^*(\tilde{\theta}^2) / \tilde{\theta}^2$ with divisor identity `quotientWeilDivisor_identity`, cocycle transfer `quotientWeilPullback_cocycle_ratio`, normalization cocycle `quotientNormalizationCocycle_eq`, and Mumford's $4$-step $2$-torsion sign character chain `mumfordDivSign_chain_eq`.

**Main declarations**

- `AlgebraicGeometry.IsIsotropicSubgroup`, `AlgebraicGeometry.levelSubgroupHom`: isotropic subgroups and level-subgroup splittings.
- `AlgebraicGeometry.averagedThetaSection`, `AlgebraicGeometry.averagedThetaSection_translate_mul`: averaged theta section and theta-group invariance.
- `AlgebraicGeometry.quotientWeilDivisor_identity`, `AlgebraicGeometry.quotientWeilPullback`, `AlgebraicGeometry.quotientWeilPullback_cocycle_ratio`, `AlgebraicGeometry.quotientNormalizationCocycle_eq`.
- `AlgebraicGeometry.mumfordDivSign`, `AlgebraicGeometry.mumfordDivSign_chain_eq`.

**Sources**: [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Mumford, Nori & Norman 1991](https://doi.org/10.1007/978-0-8176-4579-3), *Tata Lectures on Theta III*; [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*; [Mumford 1966](https://doi.org/10.1007/bf01389737), *On the equations defining abelian varieties. I*; [Mumford 1967](https://doi.org/10.1007/bf01389741), *On the equations defining abelian varieties. II*


### Genus-$g$ Riemann Theta Series and Koizumi–Riemann Duplication Identities

`PaperLib.AlgebraicGeometry.ThetaFunction.Koizumi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/Koizumi.lean) · 24 public theorems · 7 definitions · 956 lines

This module develops the general genus-$g$ classical Riemann theta series on the full Siegel upper half-space `Matrix.IsSiegelUpperHalf` and proves the unconditional Koizumi–Riemann duplication identities for half-integer theta characteristics:

1. **Half-Integer Characteristic Representatives**: We define `halfIntBit : ZMod 2 → ℂ` and `halfIntRep g` sending mod-$2$ binary vectors into $\{0, 1/2\}^g \subset \mathbb{C}^g$, prove injectivity and the carry law `halfIntRep_add_eq`, and identify $\exp(\pm 4\pi i\, {}^t\beta b)$ with the Walsh character `walshSign ℂ g`.
2. **Genus-$g$ Riemann Theta Series on the Siegel Upper Half-Space**: For any $\Omega \in \mathfrak{H}_g$ (`Matrix.IsSiegelUpperHalf Ω`), we establish a uniform positive quadratic lower bound on $\mathrm{Im}(\Omega)$ via compactness of the unit sphere, deduce absolute convergence of the genus-$g$ Riemann theta series $\theta(z, \Omega) = \sum_{n \in \mathbb{Z}^g} \exp(\pi i\, {}^t n \Omega n + 2\pi i\, {}^t n z)$ for every $z \in \mathbb{C}^g$, prove the fundamental lattice quasi-periodicity law `isFundamentalTheta_riemannTheta`, and expand `thetaChar` as a shifted lattice sum `thetaChar_riemannTheta_eq_tsum`.
3. **Unconditional Koizumi–Riemann Duplication Identities**: Using absolute convergence and an explicit lattice bijection $(\mathbb{Z}/2\mathbb{Z})^g \times \mathbb{Z}^g \times \mathbb{Z}^g \simeq \mathbb{Z}^g \times \mathbb{Z}^g$, we prove the forward Koizumi–Riemann duplication formula `riemannTheta_schroedinger_to` and, via Walsh–Hadamard inversion, the inverse duplication formula `riemannTheta_to_schroedinger` for every $\Omega \in \mathfrak{H}_g$ and $z \in \mathbb{C}^g$.
4. **Diagonal Basepoint Factorization & Non-Vacuity**: At the basepoint $\Omega = i I_g$, we factor `riemannTheta g (i • 1)` into a product of $g$ one-dimensional Gaussian theta series (`riemannTheta_I_smul_one_eq_prod`) and deduce non-vanishing at $z = 0$.

**Main declarations**

- `AlgebraicGeometry.halfIntBit`, `AlgebraicGeometry.halfIntRep`, `AlgebraicGeometry.halfIntRep_injective`, `AlgebraicGeometry.halfIntRep_add_eq`, `AlgebraicGeometry.exp_four_pi_I_complexDot_halfIntRep`, `AlgebraicGeometry.exp_neg_four_pi_I_complexDot_halfIntRep`.
- `AlgebraicGeometry.riemannThetaTerm`, `AlgebraicGeometry.riemannTheta`, `AlgebraicGeometry.exists_pos_im_quadOmega_lower_bound`, `AlgebraicGeometry.summable_norm_riemannThetaTerm`, `AlgebraicGeometry.summable_riemannThetaTerm`, `AlgebraicGeometry.isSiegelUpperHalf_two_smul`, `AlgebraicGeometry.isFundamentalTheta_riemannTheta`, `AlgebraicGeometry.thetaChar_riemannTheta_eq_tsum`.
- `AlgebraicGeometry.riemannTheta_schroedinger_to`, `AlgebraicGeometry.riemannTheta_to_schroedinger`.
- `AlgebraicGeometry.riemannTheta_I_smul_one_eq_prod`, `AlgebraicGeometry.riemannTheta_I_smul_one_zero_ne_zero`.

**Sources**: [Igusa 1972](https://doi.org/10.1007/978-3-642-65315-5), *Theta Functions*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*; [Koizumi 1976](https://doi.org/10.2307/2374034), *Theta Relations and Projective Normality of Abelian Varieties*; [Mumford 1966](https://doi.org/10.1007/bf01389737), *On the equations defining abelian varieties. I*


### Weber's Bitangent Matrix and Riemann's Plane Quartic Reconstruction

`PaperLib.AlgebraicGeometry.ThetaFunction.RiemannQuartic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/RiemannQuartic.lean) · 75 public theorems · 13 definitions · 869 lines

Flags: 2 formalization caveats

This module develops the genus-$3$ algebraic reconstruction of a non-hyperelliptic plane quartic from Weber's bitangent matrix and Riemann's linear system:

1. **Weber's $3 \times 3$ Bitangent Matrix and Normalized Theta Squares**: Given theta constants $\vartheta : \mathrm{Fin}\,64 \to K$ over a field $K$, we define Weber's bitangent matrix `weberBitangentMatrix ϑ : Matrix (Fin 3) (Fin 3) K` and the normalized theta squares `normalizedThetaSq ϑ m = (ϑ m) ^ 2 / (ϑ 0) ^ 2`, proving the first-column square formulas in terms of `normalizedThetaSq` and the three column-product square identities.
2. **Riemann's Quartic Theta Relations and Sign-Free Bitangent Recovery**: We define the three quartic theta relations `RiemannQuarticThetaRel ϑ` over any commutative ring, derive all six squared octic identities, deduce all six normalized-theta-square formulas for `2 * α_{i, 0} * α_{i, 1}` and `2 * α_{i, 0} * α_{i, 2}` over a field with explicit nonzero denominator guards, and establish sign-choice invariance (`ε ∈ {±1}`) of the recovered bitangent lines.
3. **Riemann's Linear System and Plane Quartic Bitangency**: We define the linear system predicates `IsRiemannUVector`, `IsRiemannKVector`, `SatisfiesRiemannXiRows`, and `SatisfiesRiemannSystem`, prove consistency of the overdetermined $4 \times 3$ system (`sum_xi_eq_neg_add_of_satisfiesRiemannXiRows`, `satisfiesRiemannSystem_iff_rows`), define Riemann's quartic polynomial `riemannQuarticPoly`, prove its three symmetric forms, and prove bitangency along all seven Aronhold lines with explicit square roots.
4. **Non-Vacuity and Non-Tautology Witnesses**: We exhibit explicit rational theta values `exampleWeberTheta` satisfying `RiemannQuarticThetaRel` with all entries nonzero, together with rational vectors satisfying `IsRiemannUVector`, `IsRiemannKVector`, and `SatisfiesRiemannSystem` for `exampleRiemannAlpha = weberBitangentMatrix exampleWeberTheta`, as well as negative witnesses refuting each predicate.

**Main declarations**

- `AlgebraicGeometry.weberBitangentMatrix`, `AlgebraicGeometry.normalizedThetaSq`, `AlgebraicGeometry.weberBitangentMatrix_sq_zero_zero`, `AlgebraicGeometry.weberBitangentMatrix_sq_one_zero`, `AlgebraicGeometry.weberBitangentMatrix_sq_two_zero`, `AlgebraicGeometry.weberBitangentMatrix_col_prod_zero`, `AlgebraicGeometry.weberBitangentMatrix_col_prod_one`, `AlgebraicGeometry.weberBitangentMatrix_col_prod_two`.
- `AlgebraicGeometry.RiemannQuarticThetaRel`, `AlgebraicGeometry.two_mul_weberBitangentMatrix_zero_zero_mul_zero_one`, `AlgebraicGeometry.two_mul_weberBitangentMatrix_zero_zero_mul_zero_two`, `AlgebraicGeometry.two_mul_weberBitangentMatrix_one_zero_mul_one_one`, `AlgebraicGeometry.two_mul_weberBitangentMatrix_one_zero_mul_one_two`, `AlgebraicGeometry.two_mul_weberBitangentMatrix_two_zero_mul_two_one`, `AlgebraicGeometry.two_mul_weberBitangentMatrix_two_zero_mul_two_two`, `AlgebraicGeometry.div_eps_mul_weberBitangentMatrix`, `AlgebraicGeometry.weberBitangentLine_smul_iff`.
- `AlgebraicGeometry.IsRiemannUVector`, `AlgebraicGeometry.IsRiemannKVector`, `AlgebraicGeometry.SatisfiesRiemannXiRows`, `AlgebraicGeometry.SatisfiesRiemannSystem`, `AlgebraicGeometry.sum_xi_eq_neg_add_of_satisfiesRiemannXiRows`, `AlgebraicGeometry.satisfiesRiemannSystem_iff_rows`, `AlgebraicGeometry.riemannQuarticPoly`, `AlgebraicGeometry.riemannQuarticPoly_bitangent_x`, `AlgebraicGeometry.riemannQuarticPoly_bitangent_y`, `AlgebraicGeometry.riemannQuarticPoly_bitangent_z`, `AlgebraicGeometry.riemannQuarticPoly_bitangent_sum`, `AlgebraicGeometry.riemannQuarticPoly_bitangent_row`.
- `AlgebraicGeometry.exampleWeberTheta`, `AlgebraicGeometry.exampleRiemannAlpha`, `AlgebraicGeometry.exampleRiemannU`, `AlgebraicGeometry.exampleRiemannK`, `AlgebraicGeometry.exampleRiemannXi`.

**Sources**: [Dolgachev 2012](https://doi.org/10.1017/9781009759700), *Classical Algebraic Geometry: A Modern View*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4578-6), *Tata Lectures on Theta II*; [Arbarello, Cornalba, Griffiths & Harris 1985](https://doi.org/10.1007/978-1-4757-5323-3), *Geometry of Algebraic Curves*; [Caporaso & Sernesi 2002](https://doi.org/10.1090/s1056-3911-02-00307-7), *Recovering plane curves from their bitangents*; [Coble 1929](https://doi.org/10.1090/coll/010), *Algebraic Geometry and Theta Functions*


### Mumford Theta Groups, Weil Sets, and Normalization Theory

`PaperLib.AlgebraicGeometry.ThetaFunction.ThetaGroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/AlgebraicGeometry/ThetaFunction/ThetaGroup.lean) · 75 public theorems · 14 definitions · 925 lines

This module develops the algebraic core of Mumford's theory of theta groups and Shepherd-Barron's normal Weil sets over arbitrary commutative groups, using canonical Mathlib carriers directly:

1. **Theta groups as semidirect-product central extensions (`AlgebraicGeometry.ThetaGroup`)**: Given an additive commutative group `A` acting on a multiplicative commutative group `F` by group automorphisms via `tr : Multiplicative A →* MulAut F` (representing translation pullbacks `T_P^*` on rational functions), we define the theta group law `(P, f_P) * (Q, f_Q) = (P + Q, f_P * T_P^* f_Q)` directly as a genuine `Group` structure on `ThetaGroup tr`, construct its central subgroup embedding `K →* ThetaGroup tr`, characterize the subgroup `thetaDivisorSubgroup` of pairs `(P, f_P)` with `divMap f_P = N • (divTr P W - W)`, and identify the commutator `[(P, f_P), (Q, f_Q)]` with the Weil pairing `e_N(P, Q)`.
2. **2-Cocycles, Weil Pairings, and Normal Weil Sets**: We define `IsGroupTwoCocycle`, the induced cocycle `weilCocycleRatio`, the alternating bimultiplicative commutator pairing `weilPairingFromCocycle`, normal Weil sets `IsNormalWeilSet` and rescaling normalizations `IsWeilNormalization`, and the Shepherd-Barron cocycle `normalizationCocycle`.
3. **Shepherd-Barron Normalization Algorithm & Symmetric Character Rigidity**: We prove the telescoping $N$-th power formula `normalization_pow_torsion_eq_prod_Ico`, cyclic and multi-generator recursion laws, associativity consistency from the $2$-cocycle condition, symmetric normalization uniqueness for odd $N$ and $\pm 1$ ambiguity for even $N$, and the character torsor classification on normal Weil sets.
4. **Canonical Bilinear Pairings**: We define `symplecticBasisPairing`, `symplecticBasisPairingZMod`, and `oddHalfExponentPairing` (`e_N(P, Q)^((N + 1) / 2)`), proving bimultiplicativity and exact Weil-pairing splitting.

**Main declarations**

- `AlgebraicGeometry.ThetaGroup`: bundled element `(P, f_P)` of Mumford's theta group with genuine `Group` instance for `tr : Multiplicative A →* MulAut F`.
- `AlgebraicGeometry.IsThetaDivisorElem`, `AlgebraicGeometry.thetaDivisorSubgroup`: membership predicate and `Subgroup (ThetaGroup tr)` for $\mathscr{G}(\mathcal{L})$.
- `AlgebraicGeometry.IsGroupTwoCocycle`, `AlgebraicGeometry.weilCocycleRatio`, `AlgebraicGeometry.weilPairingFromCocycle`, `AlgebraicGeometry.IsNormalWeilSet`, `AlgebraicGeometry.IsWeilNormalization`, `AlgebraicGeometry.normalizationCocycle`.
- `AlgebraicGeometry.normalization_pow_torsion_eq_prod_Ico`, `AlgebraicGeometry.odd_exponent_normalization_unique`, `AlgebraicGeometry.isNormalWeilSet_mul_iff_map_add`.
- `AlgebraicGeometry.symplecticBasisPairing`, `AlgebraicGeometry.symplecticBasisPairingZMod`, `AlgebraicGeometry.oddHalfExponentPairing`.

**Sources**: [Mumford, Nori & Norman 1991](https://doi.org/10.1007/978-0-8176-4579-3), *Tata Lectures on Theta III*; [Birkenhake & Lange 2004](https://doi.org/10.1007/978-3-662-06307-1), *Complex Abelian Varieties*; [Mumford 2007](https://doi.org/10.1007/978-0-8176-4577-9), *Tata Lectures on Theta I*; [Mumford 1966](https://doi.org/10.1007/bf01389737), *On the equations defining abelian varieties. I*; [Mumford 1967](https://doi.org/10.1007/bf01389741), *On the equations defining abelian varieties. II*; [Mumford 1967](https://doi.org/10.1007/bf01425401), *On the equations defining abelian varieties. III*


