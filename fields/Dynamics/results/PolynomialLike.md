# Polynomial Like

Area `PaperLib.Dynamics.PolynomialLike` of DeepMind's PaperLib: 2 modules, 133 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 58 | Polynomial-Like Maps and Mandelbrot-Like Families of Degree 2 |
| `ParabolicRenormalization` | 75 | Degree-$d$ Polynomial-Like Maps, Yoccoz Puzzles, and Parabolic Renormalization |

### Polynomial-Like Maps and Mandelbrot-Like Families of Degree 2

`PaperLib.Dynamics.PolynomialLike.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PolynomialLike/Defs.lean) · 58 public theorems · 5 definitions · 570 lines

This module introduces the under standard Lean axioms definitions and basic properties of Douady–Hubbard polynomial-like maps (Douady–Hubbard 1985, Ch. I), their non-escaping sets (filled Julia sets) $K(f) = \{z \in U' \mid \forall k \in \mathbb{N},\; f^{[k]}(z) \in U'\}$, degree-$2$ polynomial-like maps, and analytic Mandelbrot-like families of degree $2$ (Douady–Hubbard 1985, Ch. IV).

**Main declarations**

- `Dynamics.filledJuliaSetOn`: the non-escaping (filled Julia) set of $f$ on a domain $U'$.
- `Dynamics.IsPolynomialLike`: proper holomorphic map $f \colon U' \to U$ between bounded simply connected open sets $U', U \subset \mathbb{C}$ with $\overline{U'} \subseteq U$.
- `Dynamics.isCompact_inter_preimage_of_mapsTo_frontier`, `Dynamics.IsPolynomialLike.isProperMap`: boundary-escape properness criterion and bridge to Mathlib's `IsProperMap`.
- `Dynamics.IsPolynomialLikeDegTwo`: degree-$2$ polynomial-like map with a unique critical point and $2$-to-$1$ non-critical fibers.
- `Dynamics.nonEscapingParamSet`: the connectedness locus (non-escaping parameter set) $M(F) = \{\lambda \in W \mid \forall k \in \mathbb{N},\; F_\lambda^{[k]}(c(\lambda)) \in U'_\lambda\}$.
- `Dynamics.IsMandelbrotLikeFamily`: analytic Mandelbrot-like family of degree $2$ over a parameter domain $\Lambda$ with compact Jordan parameter disc $W \subset \Lambda$, continuous tubular trivialization of $(U', U)$, boundary critical-value escape, and winding number $1$.
- `Dynamics.IsMandelbrotLikeFamily.nonEscapingParamSet_subset_interior`: boundary escape forces $M(F) \subseteq \mathrm{int}(W)$.

**Literature-linked results**

- *theorem, exact match* — Non-escaping (filled Julia) sets of polynomial-like maps, forward invariance, monotonicity, and equivariance properties. (7 declarations; Douady & Hubbard 1985; Milnor 2006; McMullen 1994)
- *theorem, exact match* — Mandelbrot-like analytic families of degree-2 polynomial-like maps and their non-escaping parameter loci. (26 declarations; Douady & Hubbard 1985; McMullen 1994)
- *theorem, exact match* — Polynomial-like mapping structures, properness, open/bounded/simply-connected domain-codomain axioms, and degree-2 criteria. (25 declarations; Douady & Hubbard 1985; Milnor 2006)

**Sources**: Milnor 2006, *Dynamics in One Complex Variable*; [McMullen 1994](https://openalex.org/W1601948230), *Complex Dynamics and Renormalization*; [Douady & Hubbard 1985](https://doi.org/10.24033/asens.1491), *On the dynamics of polynomial-like mappings*


### Degree-$d$ Polynomial-Like Maps, Yoccoz Puzzles, and Parabolic Renormalization

`PaperLib.Dynamics.PolynomialLike.ParabolicRenormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Dynamics/PolynomialLike/ParabolicRenormalization.lean) · 75 public theorems · 12 definitions · 1,142 lines

This module develops foundations extending `Dynamics.IsPolynomialLike` and `Dynamics.IsAbelFatouCoordOn` in three directions:

1. **Degree-$d$ polynomial-like maps and renormalization operators**: finite critical set and constant $d$-to-$1$ non-critical fibers (`Dynamics.IsPolynomialLikeDeg`), compatibility with `Dynamics.IsPolynomialLikeDegTwo`, connected little filled Julia sets for $p$-renormalizable maps (`Dynamics.IsRenormalizableAt`), primitive renormalization (`Dynamics.IsPrimitiveRenormalizableAt`), renormalization tower composition, and biholomorphic conjugacy invariance.
2. **Yoccoz puzzle graphs, puzzle pieces, nesting, and Markov property**: forward-invariant puzzle graphs containing $\partial U_0$ (`Dynamics.IsYoccozPuzzleGraph`), depth-$n$ puzzle domains, pieces, and impressions (`Dynamics.yoccozPuzzleGraph`, `Dynamics.yoccozPuzzleDomain`, `Dynamics.yoccozPuzzlePiece`, `Dynamics.yoccozPuzzleImpression`), monotonicity, openness, nesting, partitioning, the Markov mapping property, and compactness and connectedness of puzzle impressions via Cantor's intersection theorem.
3. **Fatou horn maps and parabolic renormalization**: the exponential cylinder projection $E(w) = e^{2\pi i w}$ (`Dynamics.fatouCylProj`), translation-equivariant lifts (`Dynamics.IsTranslationEquivariantOn`), Fatou horn maps (`Dynamics.IsHornMapOf`), parabolic renormalization descent (`Dynamics.IsParabolicRenormalizationOf`), holomorphicity on the punctured image, and the exact multiplier derivative formula $\mathcal{R}'(0) = e^{2\pi i \tau}$ at the parabolic fixed point $0$.

**Main declarations**

- `Dynamics.IsPolynomialLikeDeg`, `Dynamics.IsPolynomialLikeDegTwo.isPolynomialLikeDeg`, `Dynamics.isPolynomialLikeDeg_pow_ball`, `Dynamics.filledJuliaSetOn_pow_ball`, `Dynamics.isPolynomialLikeDeg_one_dilation`, `Dynamics.not_isPolynomialLikeDeg_two_dilation`.
- `Dynamics.IsRenormalizableAt`, `Dynamics.IsPrimitiveRenormalizableAt`, `Dynamics.IsRenormalizableAt.comp`, `Dynamics.IsPolynomialLike.conj_biholomorph`, `Dynamics.filledJuliaSetOn_conj`, `Dynamics.IsRenormalizableAt.conj_biholomorph`, `Dynamics.IsPrimitiveRenormalizableAt.period_one`.
- `Dynamics.IsYoccozPuzzleGraph`, `Dynamics.yoccozPuzzleGraph`, `Dynamics.yoccozPuzzleDomain`, `Dynamics.yoccozPuzzlePiece`, `Dynamics.yoccozPuzzleImpression`, `Dynamics.yoccozPuzzleGraph_mono`, `Dynamics.isOpen_yoccozPuzzleDomain`, `Dynamics.isOpen_yoccozPuzzlePiece`, `Dynamics.yoccozPuzzlePiece_anti`, `Dynamics.yoccozPuzzlePiece_eq_or_disjoint`, `Dynamics.mapsTo_yoccozPuzzlePiece_succ`, `Dynamics.isCompact_yoccozPuzzleImpression`, `Dynamics.isConnected_yoccozPuzzleImpression`.
- `Dynamics.fatouCylProj`, `Dynamics.IsTranslationEquivariantOn`, `Dynamics.IsHornMapOf`, `Dynamics.IsHornMapOf.shift_iterate`, `Dynamics.hornMap_translation_witness`, `Dynamics.IsParabolicRenormalizationOf`, `Dynamics.fatouCylProj_add_int`, `Dynamics.fatouCylProj_eq_iff`, `Dynamics.exists_parabolicRenormalizationOf`, `Dynamics.differentiableAt_parabolicRenormalizationOf`, `Dynamics.differentiableOn_parabolicRenormalizationOf`, `Dynamics.hasDerivAt_zero_parabolicRenormalizationOf`.

**Literature-linked results**

- *theorem, exact match* — Yoccoz puzzle graphs, depth-n puzzle domains, puzzle pieces, Markov forward-mapping, nesting, and compact connected impressions. (20 declarations; Lyubich 1997; Milnor 2006; McMullen 1994)
- *theorem, exact match* — Exponential cylinder projection, translation equivariance, Fatou horn maps, shift commutation, and parabolic renormalization framework. (29 declarations; Shishikura 2000; Shishikura 1998; Lavaurs 1989; Milnor 2006)
- *theorem, exact match* — Degree-d polynomial-like maps, critical-point finiteness, fiber cardinality, renormalization structures, and power/dilation witnesses. (28 declarations; Douady & Hubbard 1985; McMullen 1994; Lyubich 1997)

**Sources**: Milnor 2006, *Dynamics in One Complex Variable*; [McMullen 1994](https://openalex.org/W1601948230), *Complex Dynamics and Renormalization*; [Lyubich 1997](https://doi.org/10.1007/bf02392694), *Dynamics of quadratic polynomials, I–II*; [Shishikura 2000](https://doi.org/10.1017/cbo9780511569159.018), *Bifurcation of parabolic fixed points*; [Shishikura 1998](https://doi.org/10.2307/121009), *The Hausdorff Dimension of the Boundary of the Mandelbrot Set and Julia Sets*; [Lavaurs 1989](https://openalex.org/W1536080605), *Systèmes dynamiques holomorphes : explosion de points périodiques paraboliques*; [Douady & Hubbard 1985](https://doi.org/10.24033/asens.1491), *On the dynamics of polynomial-like mappings*


