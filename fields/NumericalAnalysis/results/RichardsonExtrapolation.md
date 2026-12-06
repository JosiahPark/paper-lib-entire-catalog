# Richardson Extrapolation

Area `PaperLib.NumericalAnalysis.RichardsonExtrapolation` of DeepMind's PaperLib: 1 modules, 56 public theorems, 5 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `RichardsonExtrapolation` | 56 | Richardson Extrapolation for Geometric and Dyadic Step-Size Ratios |

### Richardson Extrapolation for Geometric and Dyadic Step-Size Ratios

`PaperLib.NumericalAnalysis.RichardsonExtrapolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/RichardsonExtrapolation.lean) · 56 public theorems · 5 definitions · 1,160 lines

Flags: 1 formalization caveat

General geometric-ratio ($r > 0, r \neq 1$; algebraically, injective $k \mapsto r^k$ on `Fin m`) and dyadic ($r = 1/2$) Richardson extrapolation for an asymptotic error expansion in integer powers of a step size $h$.

**Main declarations**

- Core matrices and weights: `richardsonVandermonde`, `richardsonVandermonde_transpose`, `det_richardsonVandermonde_ne_zero`, `det_richardsonVandermonde_ne_zero_of_pos`, `richardsonWeight`, `dyadicRichardsonWeight`.
- Fundamental Vandermonde system and leading moment: `richardsonVandermonde_mulVec_richardsonWeight`, `eq_richardsonWeight_of_mulVec_eq`, `sum_richardsonWeight_eq_one`, `sum_richardsonWeight_mul_pow_eq_zero`, `sum_richardsonWeight_mul_pow_self`.
- Extrapolation operators and Neville--Richardson recursion: `richardsonCombine`, `dyadicRichardson`, `richardsonCombine_succ`, `dyadicRichardson_succ`.
- Exact error cancellation, quantitative bounds, and asymptotics: `richardsonCombine_sub_eq`, `abs_richardsonCombine_sub_le`, `richardsonCombine_isBigO`, `richardsonCombine_isBigO_nhdsGT`, `richardsonCombine_sub_succ_eq`, `richardsonCombine_sub_succ_isBigO`, `tendsto_richardsonCombine_sub_succ_div`.
- Explicit dyadic weight tables ($m = 2, 3, 4, 5, 6$): `dyadicRichardsonWeight_two`, `dyadicRichardsonWeight_three`, `dyadicRichardsonWeight_four`, `dyadicRichardsonWeight_five`, `dyadicRichardsonWeight_six`, together with explicit `dyadicRichardson` formulas and leading error coefficients.
- Exactness and sharpness witnesses: `det_richardsonVandermonde_one_two`, `richardsonCombine_poly_eq`, `richardsonCombine_pow_self`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Richardson & Gaunt 1927](https://doi.org/10.1098/rsta.1927.0008), *VIII. The deferred approach to the limit*; [Roache & Knupp 1993](https://doi.org/10.1002/cnm.1640090502), *Completed Richardson extrapolation*; [Xing & Stern 2010](https://doi.org/10.1115/1.4001771), *Factors of Safety for Richardson Extrapolation*


