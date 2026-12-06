# Sign Cube

Area `PaperLib.Combinatorics.SignCube` of DeepMind's PaperLib: 1 modules, 62 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SignCube` | 62 | Hyperplane Covers, Essential Covers, and Skew Covers of the Sign Hypercube |

### Hyperplane Covers, Essential Covers, and Skew Covers of the Sign Hypercube

`PaperLib.Combinatorics.SignCube` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignCube.lean) · 62 public theorems · 5 definitions · 881 lines

This module develops the theory of hyperplane covers, essential covers, and skew covers of the sign hypercube $\{\pm 1\}^\iota \subseteq \mathbb{R}^\iota$, together with Bang's $\ell_\infty$ plank corollary for matrices:

1. **Sign-cube vertices (`SignCube`)**: `SignCube.vertex` embeds `ι → Bool` into `ι → ℝ` via `true ↦ 1`, `false ↦ -1`, matching `Matrix.bangSignVec` and the affine transformation `2 * PaperLib.BooleanCube.vertex x - 1`, alongside the predicate `SignCube.IsSignVec`.
2. **Hyperplane covers and essential covers (`SignCube`)**: `SignCube.IsHyperplaneCover` and `SignCube.IsEssentialCover`, complete equivalence APIs under row scaling, row/column relabeling, hyperplane parametrization invariance (`SignCube.isEssentialCover_of_hyperplane_eq`), and exact affine equivalence with `PaperLib.BooleanCube` covers (`SignCube.isHyperplaneCover_iff_booleanCube`, `SignCube.isEssentialCover_iff_booleanCube`).
3. **Linial–Radhakrishnan bounds on $\{\pm 1\}^\iota$**: row-support bound `SignCube.card_rowSupport_le_two_mul_sub_two` and quadratic cover lower bound `SignCube.card_le_two_mul_sq_of_isEssentialCover`, transferred directly from `PaperLib.Combinatorics.Polytope.CubeCover.Basic`.
4. **Skew covers of $\{\pm 1\}^\iota$ (`SignCube`)**: `SignCube.IsSkewCover` (hyperplane covers in which every variable appears with nonzero coefficient in every hyperplane), extraction of a minimal essential subcover (`SignCube.exists_minimal_isEssentialCover_of_isSkewCover`), the linear lower bound $|\iota| \le 2|\kappa|$ (`SignCube.card_le_two_mul_card_of_isSkewCover`, `SignCube.half_card_le_of_isSkewCover`), and the tight $(n + 1)$-hyperplane sum construction `SignCube.isSkewCover_sum_const`.
5. **Bang's $\ell_\infty$ plank corollary (`Matrix`)**: `Matrix.exists_linf_le_and_abs_dotProduct_sub_ge`, producing a bounded vector `y` with `‖y‖_∞ ≤ B` separated by at least `θ` from every hyperplane `⟨V i, x⟩ = μ i`, together with non-vacuity and sharpness witnesses for essential covers, skew covers, and Bang's $\ell_\infty$ bound.

**Main declarations**

- `SignCube.vertex`, `SignCube.IsSignVec`: $\{\pm 1\}^\iota$ vertex embedding and predicate.
- `SignCube.IsHyperplaneCover`, `SignCube.IsEssentialCover`: hyperplane covers and essential covers of $\{\pm 1\}^\iota$, scaling and relabeling invariance, `SignCube.isEssentialCover_of_hyperplane_eq`, and `SignCube.isEssentialCover_iff_booleanCube`.
- `SignCube.card_rowSupport_le_two_mul_sub_two`, `SignCube.card_rowSupport_le_two_mul`, `SignCube.card_le_two_mul_mul_sub_one_of_isEssentialCover`, `SignCube.card_le_two_mul_sq_of_isEssentialCover`: Linial–Radhakrishnan bounds on $\{\pm 1\}^\iota$.
- `SignCube.IsSkewCover`, `SignCube.exists_minimal_isEssentialCover_of_isSkewCover`, `SignCube.card_le_two_mul_card_of_isSkewCover`, `SignCube.half_card_le_of_isSkewCover`, `SignCube.isSkewCover_sum_const`: skew covers, minimal essential subcover extraction, $n / 2$ lower bound, and $(n + 1)$-hyperplane upper-bound witness.
- `Matrix.exists_linf_le_and_abs_dotProduct_sub_ge`: Bang's $\ell_\infty$ plank corollary.
- `SignCube.exists_isEssentialCover_fin_two`, `SignCube.exists_not_isEssentialCover_fin_two`, `SignCube.exists_isSkewCover_fin_two`, `SignCube.exists_not_isSkewCover_fin_two`, `SignCube.not_isSkewCover_fin_one_fin_three`, `Matrix.exists_bang_linf_witness_fin2_fin9`, `Matrix.exists_not_bang_linf_sharpness_fin2`: non-vacuity and sharpness witnesses.

**Sources**: [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Alon & Füredi 1993](https://doi.org/10.1006/eujc.1993.1011), *Covering the Cube by Affine Hyperplanes*; [Bang 1951](https://doi.org/10.1090/s0002-9939-1951-0046672-4), *A Solution of the "Plank Problem"*


