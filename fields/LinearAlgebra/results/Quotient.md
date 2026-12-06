# Quotient

Area `PaperLib.LinearAlgebra.Quotient` of DeepMind's PaperLib: 5 modules, 167 public theorems, 29 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptedBasis` | 5 | Adapted Bases for Submodules and Quotient Modules |
| `Basic` | 28 | Submodule Quotient Sections and Kernel-Intersection Equivalences |
| `Codisjoint` | 25 | Codisjoint Kernels and Chinese Remainder Equivalences for Submodules |
| `Coorientation` | 39 | Coorientations and Ambient Duality on Transverse Intersections |
| `Splitting` | 70 | Linear Retraction Splittings and Affine Parametrization of Filtration Splittings |

### Adapted Bases for Submodules and Quotient Modules

`PaperLib.LinearAlgebra.Quotient.AdaptedBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quotient/AdaptedBasis.lean) · 5 public theorems · 5 definitions · 271 lines

Given a commutative ring $R$, an $R$-module $M$, a submodule $W \le M$, and a basis of $M$ splitting into a basis of $W$ and a complementary index family, the images of the complementary basis vectors in $M / W$ form a basis of the quotient module $M / W$.

**Main declarations**

- `Submodule.adaptedQuotientBasisOfEquiv`: for any splitting $\iota \simeq \iota_W \oplus \iota_Q$ of a basis $b : \mathrm{Basis}\ \iota\ R\ M$ such that the $\iota_W$-indexed subfamily forms a basis of $W \le M$, the induced basis of $M / W$ indexed by $\iota_Q$.
- `Submodule.adaptedQuotientBasis`: for a finite basis $(b_0, \dots, b_{k-1})$ of $M$ and $i \le k$ such that $(b_0, \dots, b_{i-1})$ forms a basis of $W$, the induced basis $(\overline{b_i}, \dots, \overline{b_{k-1}})$ of $M / W$ indexed by `Fin (k - i)`.
- `Submodule.adaptedQuotientBasisOfEquiv_repr_mk`, `Submodule.adaptedQuotientBasisOfEquiv_apply`, `Submodule.adaptedQuotientBasis_repr_mk`, `Submodule.adaptedQuotientBasis_apply`: coordinate representation and pointwise evaluation APIs.
- `Submodule.finrank_quotient_of_adaptedBasis`: when $R$ satisfies strong rank condition and $W \le M$ admits an adapted basis of length $i \le k$, $\mathrm{finrank}_R(M / W) = k - i$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Roman 2007](https://doi.org/10.1007/978-0-387-72831-5), *Advanced Linear Algebra*


### Submodule Quotient Sections and Kernel-Intersection Equivalences

`PaperLib.LinearAlgebra.Quotient.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quotient/Basic.lean) · 28 public theorems · 5 definitions · 374 lines

This module develops quotient-lift injectivity criteria, linear right inverses of quotient projections onto projective quotient modules, preimage-to-intersection and kernel-to-intersection linear equivalences together with their cardinal and finite rank identities, quotient-map range identities, and a concrete non-degenerate witness over $\mathbb{Z}$.

**Main declarations**

- `Submodule.comapEquivInfRange`: $k$-linear equivalence $\varphi^{-1}(W) \simeq_k W \cap \mathrm{im}(\varphi)$ for an injective $k$-linear map $\varphi : V \hookrightarrow U$ over a semiring $k$, with `Submodule.comapEquivInfRange_def`, `Submodule.coe_comapEquivInfRange_apply`, `Submodule.comapEquivInfRange_symm_apply`, `Submodule.apply_comapEquivInfRange_symm_apply`, `Submodule.lift_rank_comap_eq_lift_rank_inf_range`, `Submodule.rank_comap_eq_rank_inf_range`, and `Submodule.finrank_comap_eq_finrank_inf_range`.
- `Submodule.injective_liftQ_iff`, `Submodule.injective_liftQ_ker`: injectivity criteria for quotient lifts constructed via `Submodule.liftQ`.
- `Submodule.mkQSection`: $K_0$-linear right inverse $(U \mathbin{/\mkern-5mu/} K) \to U$ to `Submodule.mkQ` when $U / K$ is projective over a ring $K_0$, with `Submodule.mkQSection_def`, `Submodule.mkQ_comp_mkQSection`, `Submodule.mkQ_mkQSection_apply`, `Submodule.quotient_mk_mkQSection_apply`, and `Submodule.injective_mkQSection`.
- `Submodule.ker_mkQ_comp`, `Submodule.kerMkQCompEquivInfRange`: kernel characterization $\ker(\pi_W \circ \varphi) = \varphi^{-1}(W)$ over a ring $k$ (requiring additive group structure only on the codomain $U$) and $k$-linear equivalence $\ker(\pi_W \circ \varphi) \simeq_k W \cap \mathrm{im}(\varphi)$ for injective $\varphi$, with `Submodule.kerMkQCompEquivInfRange_def`, `Submodule.coe_kerMkQCompEquivInfRange_apply`, `Submodule.kerMkQCompEquivInfRange_symm_apply`, `Submodule.apply_kerMkQCompEquivInfRange_symm_apply`, `Submodule.lift_rank_ker_mkQ_comp_eq_lift_rank_inf_range`, `Submodule.rank_ker_mkQ_comp_eq_rank_inf_range`, and `Submodule.finrank_ker_mkQ_comp_eq_finrank_inf_range`.
- `Submodule.range_mapQ_eq_range_mkQ_comp`: equality of the range of `Submodule.mapQ` with the range of $\pi_W \circ \varphi$.
- `Submodule.intMulTwoKerMkQCompEquiv`, `Submodule.intThreeMemKerMkQCompMulTwo`, `Submodule.coe_intMulTwoKerMkQCompEquiv_three`, `Submodule.intMulTwoKerMkQCompEquiv_three_ne_zero`: non-degenerate witness over $\mathbb{Z}$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Codisjoint Kernels and Chinese Remainder Equivalences for Submodules

`PaperLib.LinearAlgebra.Quotient.Codisjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quotient/Codisjoint.lean) · 25 public theorems · 4 definitions · 366 lines

This module develops joint surjectivity and quotient-by-intersection linear equivalences for pairs of linear maps and codisjoint submodules:

- joint surjectivity `LinearMap.surjective_prod_of_codisjoint_ker` of the product map $(f, g) : U \to V \times W$ over any semiring $k$ when $U$ is an additive commutative group and $f, g$ are surjective with codisjoint kernels;
- the canonical $k$-linear equivalence `LinearMap.quotientKerProdEquivRangeProd` identifying $U / (\ker(f) \cap \ker(g))$ with $\mathrm{im}(f, g)$ over any ring $k$;
- the Chinese remainder $k$-linear equivalence `LinearMap.quotientInfKerEquivProd` identifying $U / (\ker(f) \cap \ker(g))$ with $V \times W$ for surjective $f, g$ with codisjoint kernels;
- the Chinese remainder $k$-linear equivalence `Submodule.quotientInfEquivProdQuotient` identifying $U / (K \cap L)$ with $(U / K) \times (U / L)$ for codisjoint submodules $K, L \le U$, together with `Submodule.factor` coordinate and inverse characterizations;
- a concrete $\mathbb{Z}$-module example `Submodule.intTwoThreeQuotientInfEquiv` for $2\mathbb{Z}$ and $3\mathbb{Z}$.

**Main declarations**

- `LinearMap.surjective_prod_of_codisjoint_ker`: surjectivity of `f.prod g` from surjectivity of `f`, `g` and `Codisjoint (LinearMap.ker f) (LinearMap.ker g)` over any semiring.
- `LinearMap.quotientKerProdEquivRangeProd`: canonical linear equivalence `(U ⧸ (LinearMap.ker f ⊓ LinearMap.ker g)) ≃ₗ[k] LinearMap.range (f.prod g)`.
- `LinearMap.quotientInfKerEquivProd`: Chinese remainder linear equivalence `(U ⧸ (LinearMap.ker f ⊓ LinearMap.ker g)) ≃ₗ[k] V × W` for surjective maps with codisjoint kernels.
- `Submodule.quotientInfEquivProdQuotient`: Chinese remainder linear equivalence `(U ⧸ (K ⊓ L)) ≃ₗ[k] (U ⧸ K) × (U ⧸ L)` for codisjoint submodules `K` and `L`.
- `Submodule.codisjoint_intMulTwo_intMulThree`, `Submodule.inf_intMulTwo_intMulThree`, `Submodule.intTwoThreeQuotientInfEquiv`, `Submodule.intTwoThreeQuotientInfEquiv_mk_one_ne_zero`, `Submodule.intTwoThreeQuotientInfEquiv_symm_one_zero`, `Submodule.intTwoThreeQuotientInfEquiv_symm_one_zero_ne_zero`: concrete example over `ℤ`.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Coorientations and Ambient Duality on Transverse Intersections

`PaperLib.LinearAlgebra.Quotient.Coorientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quotient/Coorientation.lean) · 39 public theorems · 4 definitions · 743 lines

Under standard Lean axioms, this module (in namespace `PaperLib.LinearAlgebra.Quotient`) develops normal-quotient coorientations on transverse (`Codisjoint`) submodule intersections over strictly linearly ordered commutative rings:

- **Freeness, finiteness, and rank formulas** (`PaperLib.LinearAlgebra.Quotient.free_of_codisjoint_of_free_inf`, `PaperLib.LinearAlgebra.Quotient.finrank_quotient_inf_of_codisjoint`, `PaperLib.LinearAlgebra.Quotient.finrank_of_codisjoint_of_free_inf`): automatic finite freeness of $M, P, Q$ and rank additivity $\mathrm{rank}_R(M / (P \cap Q)) = c_1 + c_2$ and $\mathrm{rank}_R(M) = k + c_1 + c_2$ for codisjoint submodules.
- **Intersection coorientations** (`PaperLib.LinearAlgebra.Quotient.coorientInf`): normal-quotient coorientations on $M / (P \cap Q)$ for `Codisjoint P Q`, their negation, unit-scaling, injectivity, and $(-1)^{c_1 c_2}$ Koszul swap laws.
- **Ambient kernel-orientation duality** (`PaperLib.LinearAlgebra.Quotient.infOfCoorient`): the unique induced orientation on $P \cap Q$ from an ambient orientation of $M$ and coorientations of $P$ and $Q$, its characterization via `Orientation.ofExact`, its $(-1)^{c_1 c_2}$ swap law, and a concrete $\mathbb{Z} \times \mathbb{Z}$ witness where swapping coordinate axes reverses the intersection orientation.

**Main definitions**

- `PaperLib.LinearAlgebra.Quotient.coorientInf`: induced intersection coorientation on $M / (P \cap Q)$ for `Codisjoint P Q`.
- `PaperLib.LinearAlgebra.Quotient.infOfCoorient`: ambient kernel orientation on $P \cap Q$.
- `PaperLib.LinearAlgebra.Quotient.intQuotFstEquiv`, `PaperLib.LinearAlgebra.Quotient.intQuotSndEquiv`: canonical projection equivalences $(\mathbb{Z} \times \mathbb{Z}) / (\mathbb{Z} \times \{0\}) \simeq_{\mathbb{Z}} \mathbb{Z}$ and $(\mathbb{Z} \times \mathbb{Z}) / (\{0\} \times \mathbb{Z}) \simeq_{\mathbb{Z}} \mathbb{Z}$.

**Main results**

- `PaperLib.LinearAlgebra.Quotient.free_of_codisjoint_of_free_inf`, `PaperLib.LinearAlgebra.Quotient.finite_of_codisjoint_of_finite_inf`, `PaperLib.LinearAlgebra.Quotient.free_left_of_codisjoint_of_free_inf`, `PaperLib.LinearAlgebra.Quotient.finite_left_of_codisjoint_of_finite_inf`, `PaperLib.LinearAlgebra.Quotient.free_right_of_codisjoint_of_free_inf`, `PaperLib.LinearAlgebra.Quotient.finite_right_of_codisjoint_of_finite_inf`: freeness and finite generation inheritance for $M$, $P$, and $Q$ from $P \cap Q$, $M / P$, and $M / Q$.
- `PaperLib.LinearAlgebra.Quotient.finrank_quotient_inf_of_codisjoint`, `PaperLib.LinearAlgebra.Quotient.finrank_of_codisjoint_of_free_inf`, `PaperLib.LinearAlgebra.Quotient.finrank_left_of_codisjoint_of_free_inf`, `PaperLib.LinearAlgebra.Quotient.finrank_right_of_codisjoint_of_free_inf`: rank formulas $\mathrm{rank}_R(M / (P \cap Q)) = c_1 + c_2$, $\mathrm{rank}_R(M) = k + c_1 + c_2$, $\mathrm{rank}_R(P) = k + c_2$, and $\mathrm{rank}_R(Q) = k + c_1$ for codisjoint submodules.
- `PaperLib.LinearAlgebra.Quotient.coorientInf_comm`: the $(-1)^{c_1 c_2}$ Koszul swap law for intersection coorientations.
- `PaperLib.LinearAlgebra.Quotient.infOfCoorient_eq_iff`, `PaperLib.LinearAlgebra.Quotient.infOfCoorient_comm`, `PaperLib.LinearAlgebra.Quotient.map_infOfCoorient_fst_snd_int`: characterization and $(-1)^{c_1 c_2}$ swap law for ambient kernel orientations, plus a strict sign-reversal witness on $\mathbb{Z} \times \mathbb{Z}$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*


### Linear Retraction Splittings and Affine Parametrization of Filtration Splittings

`PaperLib.LinearAlgebra.Quotient.Splitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/Quotient/Splitting.lean) · 70 public theorems · 11 definitions · 773 lines

This module develops linear retraction splittings of a submodule inclusion $\iota_U : U \hookrightarrow V$ over semirings and rings:

- over any semiring $k$, the retraction predicate `Submodule.IsRetractionSplitting` ($r \circ \iota_U = \mathrm{id}_U$), concrete positive and negative `[Nontrivial k]` witnesses on $k \times k$ (`Submodule.fstKerSnd`), and the bundled carrier `Submodule.RetractionSplitting` equipped with `FunLike` and `LinearMapClass` instances;
- over any ring $k$, section-induced retractions `Submodule.retractionOfMkQRightInverse` and `Submodule.retractionSplittingOfMkQRightInverse` sending $v \mapsto v - s(\pi_U(v))$ for right inverses $s$ of `Submodule.mkQ`, complementary-submodule characterizations (`IsCompl`) and the equivalence `Submodule.retractionSplittingEquivIsCompl` with direct-sum complements of $U$, and canonical projective-quotient splittings `Submodule.mkQRetractionSplitting` induced by `Submodule.mkQSection`;
- over any ring $k$, the basepointed affine bijections `Submodule.splittingEquivHom` and `Submodule.piSplittingEquivPiHom` identifying retraction splittings with quotient homomorphisms $(V / U) \to_k U$ for a single submodule and across arbitrary indexed families of submodules.

**Main declarations**

- `Submodule.IsRetractionSplitting`: predicate on $r : V \to_k U$ over a semiring $k$ asserting $r \circ \iota_U = \mathrm{id}_U$.
- `Submodule.fstKerSnd`, `Submodule.fstKerSndSplitting`: concrete first-coordinate retraction from $k \times k$ onto $\ker(\mathrm{pr}_2)$, together with `[Nontrivial k]` proper-submodule positive and negative witnesses `Submodule.exists_isRetractionSplitting` and `Submodule.exists_not_isRetractionSplitting`.
- `Submodule.RetractionSplitting`: bundled subtype of $k$-linear retraction splittings $r : V \to_k U$, equipped with `FunLike` and `LinearMapClass` instances.
- `Submodule.retractionOfMkQRightInverse`, `Submodule.retractionSplittingOfMkQRightInverse`: retraction splitting $v \mapsto v - s(\pi_U(v))$ induced by any right inverse $s$ of `Submodule.mkQ` over a ring $k$, with kernel $\mathrm{im}(s)$ complementary to $U$.
- `Submodule.retractionSplittingEquivIsCompl`: canonical bijection between `Submodule.RetractionSplitting U` and `{ W : Submodule k V // IsCompl U W }` sending $r$ to $\ker(r)$ and $W$ to `Submodule.projectionOnto`.
- `Submodule.mkQRetractionSplitting`: canonical retraction splitting of $U \hookrightarrow V$ when $V / U$ satisfies `Module.Projective`, induced by `Submodule.mkQSection`.
- `Submodule.splittingEquivHom`, `Submodule.piSplittingEquivPiHom`: basepointed equivalences $((V / U) \to_k U) \simeq \mathrm{Split}_k(U, V)$ and $(\prod_j ((V_j / U_j) \to_k U_j)) \simeq \prod_j \mathrm{Split}_k(U_j, V_j)$.

**Sources**: Bourbaki 1998, *Algebra. I. Chapters 1–3*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


