# Fast Fourier

Area `PaperLib.NumericalAnalysis.FastFourier` of DeepMind's PaperLib: 9 modules, 567 public theorems, 126 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArithmeticCircuit` | 100 | Straight-Line Arithmetic Circuits and Complex-to-Real Compilation |
| `Basic` | 29 | Discrete Fourier Transform and Radix-2 Cooley–Tukey FFT |
| `CircuitCombinators` | 93 | Combinational Depth, Circuit Combinators, and Size Complexity for Arithmetic Circuits |
| `DiscreteFractional` | 27 | Fractional Discrete Fourier Transform and Bailey–Swarztrauber Reduction |
| `Factorization` | 56 | Fast Fourier Transform Factorizations: Cooley–Tukey, Good–Thomas, Rader, and Bluestein |
| `LinearNetwork` | 48 | Weighted Directed Acyclic Linear Networks and Transposition |
| `Nonequispaced` | 56 | Multidimensional Cardinal B-Spline Nonequispaced Fast Fourier Transform (NFFT) |
| `Radix2FFT` | 56 | Cooley–Tukey Radix-2 FFT and O(n log n) Polynomial Multiplication |
| `WalshHadamard` | 102 | Sylvester Walsh–Hadamard Matrices, Fast Walsh–Hadamard Transforms, and Quadratic Sign Circuits |

### Straight-Line Arithmetic Circuits and Complex-to-Real Compilation

`PaperLib.NumericalAnalysis.FastFourier.ArithmeticCircuit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/ArithmeticCircuit.lean) · 100 public theorems · 31 definitions · 1,435 lines

This module defines straight-line arithmetic circuits over an arbitrary field `K` and establishes combinator semantics together with unconditional compilation from complex circuits (`K = ℂ`) to real circuits (`K = ℝ`):

1. **Elementary operations, wires, and gates**: `NumericalAnalysis.ArithmeticOp` (`add`, `sub`, `mul`, `div`), level-indexed wires `NumericalAnalysis.ArithmeticWire K α k` (`const`, `input`, `gate`), structural wire maps (`castLE`, `shiftGates`, `mapInput`, `substWire`), level-indexed gates `NumericalAnalysis.ArithmeticGate K α k`, and `evalVal` semantics.
2. **Straight-line arithmetic circuits and combinators**: `NumericalAnalysis.ArithmeticCircuit K α β`, recursive gate evaluation `gateVal`, wire evaluation `wireVal`, circuit evaluation `eval`, prefix congruence `gateVal_congr_prefix`, and exact size and evaluation theorems for `id`, `wireMap`, `mapInput`, `reindexOutput`, `comp`, `prod`, and `finPi`.
3. **Unconditional complex-to-real compilation**: `NumericalAnalysis.ArithmeticCircuit.toReal`, compiling each complex arithmetic gate into an 11-gate real arithmetic block (`toReal_size : (C.toReal).size = 11 * C.size`) so that `(C.toReal).eval env b = (C.eval (fun a ↦ (env a : ℂ)) b).re` holds unconditionally for all real input assignments `env : α → ℝ` (including division by zero under Lean's totalized field division), together with `eval_toReal_of_eq_ofReal` and concrete polynomial and complex division witnesses.

**Main declarations**

- **Operations, wires, and gates**: `NumericalAnalysis.ArithmeticOp`, `NumericalAnalysis.ArithmeticOp.eval`, `NumericalAnalysis.ArithmeticWire`, `NumericalAnalysis.ArithmeticWire.castLE`, `NumericalAnalysis.ArithmeticWire.shiftGates`, `NumericalAnalysis.ArithmeticWire.mapInput`, `NumericalAnalysis.ArithmeticWire.substWire`, `NumericalAnalysis.ArithmeticWire.evalVal`, `NumericalAnalysis.ArithmeticGate`, `NumericalAnalysis.ArithmeticGate.castLE`, `NumericalAnalysis.ArithmeticGate.shiftGates`, `NumericalAnalysis.ArithmeticGate.mapInput`, `NumericalAnalysis.ArithmeticGate.substGate`, `NumericalAnalysis.ArithmeticGate.evalVal`.
- **Circuits and evaluation**: `NumericalAnalysis.ArithmeticCircuit`, `NumericalAnalysis.ArithmeticCircuit.gateVal`, `NumericalAnalysis.ArithmeticCircuit.gateVal_eq`, `NumericalAnalysis.ArithmeticCircuit.gateVal_congr`, `NumericalAnalysis.ArithmeticCircuit.gateVal_congr_prefix`, `NumericalAnalysis.ArithmeticCircuit.wireVal`, `NumericalAnalysis.ArithmeticCircuit.wireVal_def`, `NumericalAnalysis.ArithmeticCircuit.wireVal_const`, `NumericalAnalysis.ArithmeticCircuit.wireVal_input`, `NumericalAnalysis.ArithmeticCircuit.wireVal_gate`, `NumericalAnalysis.ArithmeticCircuit.wireVal_castLE`, `NumericalAnalysis.ArithmeticCircuit.eval`, `NumericalAnalysis.ArithmeticCircuit.eval_def`, `NumericalAnalysis.ArithmeticCircuit.eval_congr`.
- **Combinators**: `NumericalAnalysis.ArithmeticCircuit.id`, `NumericalAnalysis.ArithmeticCircuit.eval_id`, `NumericalAnalysis.ArithmeticCircuit.wireMap`, `NumericalAnalysis.ArithmeticCircuit.eval_wireMap`, `NumericalAnalysis.ArithmeticCircuit.mapInput`, `NumericalAnalysis.ArithmeticCircuit.eval_mapInput`, `NumericalAnalysis.ArithmeticCircuit.reindexOutput`, `NumericalAnalysis.ArithmeticCircuit.eval_reindexOutput`, `NumericalAnalysis.ArithmeticCircuit.comp`, `NumericalAnalysis.ArithmeticCircuit.eval_comp`, `NumericalAnalysis.ArithmeticCircuit.prod`, `NumericalAnalysis.ArithmeticCircuit.eval_prod_inl`, `NumericalAnalysis.ArithmeticCircuit.eval_prod_inr`, `NumericalAnalysis.ArithmeticCircuit.finPi`, `NumericalAnalysis.ArithmeticCircuit.finPi_size`, `NumericalAnalysis.ArithmeticCircuit.finPi_size_const`, `NumericalAnalysis.ArithmeticCircuit.eval_finPi`.
- **Complex-to-real compilation and witnesses**: `NumericalAnalysis.ArithmeticWire.toRealRe`, `NumericalAnalysis.ArithmeticWire.toRealIm`, `NumericalAnalysis.toRealBlockGate`, `NumericalAnalysis.ArithmeticCircuit.toReal`, `NumericalAnalysis.ArithmeticCircuit.toReal_size`, `NumericalAnalysis.ArithmeticCircuit.eval_toReal`, `NumericalAnalysis.ArithmeticCircuit.eval_toReal_of_eq_ofReal`, `NumericalAnalysis.quadraticPolyCircuit`, `NumericalAnalysis.quadraticPolyCircuit_size`, `NumericalAnalysis.quadraticPolyCircuit_eval`, `NumericalAnalysis.complexReciprocalCircuit`, `NumericalAnalysis.complexNormSqViaDivWitness`.

**Literature-linked results**

- *theorem, exact match* — Exact simulation and gate-count bound for compiling complex straight-line arithmetic circuits to real arithmetic circuits. (3 declarations; von zur Gathen & Gerhard 2013)

**Sources**: [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*


### Discrete Fourier Transform and Radix-2 Cooley–Tukey FFT

`PaperLib.NumericalAnalysis.FastFourier.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/Basic.lean) · 29 public theorems · 6 definitions · 542 lines

This module develops the unnormalized 1D and $d$-dimensional discrete Fourier transforms (DFT) and the radix-2 decimation-in-time Cooley–Tukey fast Fourier transform (FFT) on power-of-two grids of size $2^L$, together with exact arithmetic operation counts and concrete finite witnesses:

1. **1D DFT and radix-2 Cooley–Tukey FFT** (`dft1D`, `cooleyTukeyFFT1D`, `cooleyTukeyFFT1D_eq_dft1D`, `cooleyTukeyFFT1DOps`): definition of the length-$M$ complex DFT, recursive decimation-in-time butterfly decomposition on length $2^L$, proof that `cooleyTukeyFFT1D L x = dft1D (2 ^ L) x` for all `L` and `x`, and exact complex operation count `2 * cooleyTukeyFFT1DOps L = 3 * L * 2 ^ L` (hence `cooleyTukeyFFT1DOps L ≤ 3 * 2 ^ L * L`).
2. **Multidimensional $d$-D DFT and radix-2 FFT** (`dftND`, `cooleyTukeyFFTND`, `cooleyTukeyFFTND_eq_dftND`, `cooleyTukeyFFTNDOps`): definition of the $d$-dimensional DFT on `(Fin d → Fin M) → ℂ`, recursive dimension reduction `dftND_zero` / `dftND_succ`, tensor-product radix-2 FFT slicing along axis `0`, proof that `cooleyTukeyFFTND d L x = dftND d (2 ^ L) x`, and exact operation count `cooleyTukeyFFTNDOps (d + 1) L = (d + 1) * (2 ^ L) ^ d * cooleyTukeyFFT1DOps L` (hence `cooleyTukeyFFTNDOps d L ≤ 3 * d * (2 ^ L) ^ d * L`).
3. **Concrete finite witnesses**: explicit verification on length-$4$ 1D input `![1, 2, 3, 4]` and on a $2 \times 2$ 2D grid (`d = 2, L = 1`).

**Main declarations**

- **1D DFT and Cooley–Tukey FFT**: `Fourier.dft1D`, `Fourier.dft1D_def`, `Fourier.dft1D_apply`, `Fourier.dft1D_add`, `Fourier.dft1D_smul`, `Fourier.cooleyTukeyFFT1D`, `Fourier.cooleyTukeyFFT1D_zero`, `Fourier.cooleyTukeyFFT1D_succ`, `Fourier.cooleyTukeyFFT1D_eq_dft1D`, `Fourier.cooleyTukeyFFT1DOps`, `Fourier.cooleyTukeyFFT1DOps_def`, `Fourier.cooleyTukeyFFT1DOps_zero`, `Fourier.cooleyTukeyFFT1DOps_succ`, `Fourier.cooleyTukeyFFT1DOps_eq`, `Fourier.cooleyTukeyFFT1DOps_succ_eq`, `Fourier.cooleyTukeyFFT1DOps_le`.
- **Multidimensional $d$-D DFT and FFT**: `Fourier.dftND`, `Fourier.dftND_def`, `Fourier.dftND_apply`, `Fourier.dftND_zero`, `Fourier.dftND_succ`, `Fourier.dftND_add`, `Fourier.dftND_smul`, `Fourier.cooleyTukeyFFTND`, `Fourier.cooleyTukeyFFTND_zero`, `Fourier.cooleyTukeyFFTND_succ`, `Fourier.cooleyTukeyFFTND_eq_dftND`, `Fourier.cooleyTukeyFFTNDOps`, `Fourier.cooleyTukeyFFTNDOps_def`, `Fourier.cooleyTukeyFFTNDOps_zero`, `Fourier.cooleyTukeyFFTNDOps_succ`, `Fourier.cooleyTukeyFFTNDOps_succ_eq`, `Fourier.cooleyTukeyFFTNDOps_le`.
- **Concrete witnesses**: `Fourier.exists_cooleyTukeyFFT1D_fin4_witness`, `Fourier.exists_cooleyTukeyFFTND_fin2x2_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact equivalence between multidimensional Cooley–Tukey FFT and DFT, and O(d N^d log N) operation count bound. (3 declarations; Cooley & Tukey 1965; Golub & Van Loan 2013)

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Cooley & Tukey 1965](https://doi.org/10.1090/s0025-5718-1965-0178586-1), *An Algorithm for the Machine Calculation of Complex Fourier Series*


### Combinational Depth, Circuit Combinators, and Size Complexity for Arithmetic Circuits

`PaperLib.NumericalAnalysis.FastFourier.CircuitCombinators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/CircuitCombinators.lean) · 93 public theorems · 18 definitions · 1,197 lines

This module extends `PaperLib.NumericalAnalysis.FastFourier.ArithmeticCircuit` with:

1. **Combinational depth semantics**: `NumericalAnalysis.ArithmeticWire.depthVal`, `NumericalAnalysis.ArithmeticGate.depthVal`, `NumericalAnalysis.ArithmeticCircuit.gateDepth`, `NumericalAnalysis.ArithmeticCircuit.wireDepth`, and `NumericalAnalysis.ArithmeticCircuit.depth`, together with positivity (`one_le_depthVal`, `one_le_gateDepth`), prefix congruence (`gateDepth_congr_prefix`, `wireDepth_congr_prefix`), universal bounds (`depth_le_size`, `depth_eq_zero_of_size_eq_zero`), and exact/bounded depth laws for `id`, `wireMap`, `mapInput`, `reindexOutput`, `prod`, `comp`, and `finPi`.
2. **Zero-gate, single-gate, dependent product, and size-padding combinators**: `NumericalAnalysis.ArithmeticCircuit.const`, `NumericalAnalysis.ArithmeticCircuit.proj`, `NumericalAnalysis.ArithmeticCircuit.singleGate`, `NumericalAnalysis.ArithmeticCircuit.addPair`, `NumericalAnalysis.ArithmeticCircuit.subPair` (using native `ArithmeticOp.sub` in size `1` and depth `1`), `NumericalAnalysis.ArithmeticCircuit.mulPair`, `NumericalAnalysis.ArithmeticCircuit.divPair`, `NumericalAnalysis.ArithmeticCircuit.smulWire`, `NumericalAnalysis.ArithmeticCircuit.piFin`, and `NumericalAnalysis.ArithmeticCircuit.padToSize`.
3. **Circuit size complexity and separation witnesses**: `NumericalAnalysis.ArithmeticCircuit.Computes`, `NumericalAnalysis.HasCircuitSize`, `NumericalAnalysis.HasCircuitSize.mono`, `NumericalAnalysis.hasCircuitSize_iff_exists_size_eq`, and the concrete two-variable multiplication witness (`NumericalAnalysis.mulPairCircuit`, `NumericalAnalysis.not_hasCircuitSize_mul_zero`, `NumericalAnalysis.exists_hasCircuitSize_and_not_hasCircuitSize`).

**Main declarations**

- **Wire and gate depth**: `NumericalAnalysis.ArithmeticWire.depthVal`, `NumericalAnalysis.ArithmeticWire.depthVal_def`, `NumericalAnalysis.ArithmeticWire.depthVal_substWire_le`, `NumericalAnalysis.ArithmeticGate.depthVal`, `NumericalAnalysis.ArithmeticGate.depthVal_def`, `NumericalAnalysis.ArithmeticGate.one_le_depthVal`, `NumericalAnalysis.ArithmeticGate.depthVal_substGate_le`.
- **Circuit depth**: `NumericalAnalysis.ArithmeticCircuit.gateDepth`, `NumericalAnalysis.ArithmeticCircuit.gateDepth_eq`, `NumericalAnalysis.ArithmeticCircuit.gateDepth_congr_prefix`, `NumericalAnalysis.ArithmeticCircuit.wireDepth`, `NumericalAnalysis.ArithmeticCircuit.wireDepth_def`, `NumericalAnalysis.ArithmeticCircuit.depth`, `NumericalAnalysis.ArithmeticCircuit.depth_def`, `NumericalAnalysis.ArithmeticCircuit.depth_le_iff`, `NumericalAnalysis.ArithmeticCircuit.wireDepth_output_le_depth`, `NumericalAnalysis.ArithmeticCircuit.depth_le_size`, `NumericalAnalysis.ArithmeticCircuit.depth_eq_zero_of_size_eq_zero`, `NumericalAnalysis.ArithmeticCircuit.depth_id`, `NumericalAnalysis.ArithmeticCircuit.depth_wireMap`, `NumericalAnalysis.ArithmeticCircuit.depth_mapInput`, `NumericalAnalysis.ArithmeticCircuit.depth_reindexOutput_le`, `NumericalAnalysis.ArithmeticCircuit.depth_prod_le`, `NumericalAnalysis.ArithmeticCircuit.depth_comp_le`, `NumericalAnalysis.ArithmeticCircuit.depth_finPi_le`.
- **Primitive combinators and padding**: `NumericalAnalysis.ArithmeticCircuit.const`, `NumericalAnalysis.ArithmeticCircuit.proj`, `NumericalAnalysis.ArithmeticCircuit.singleGate`, `NumericalAnalysis.ArithmeticCircuit.addPair`, `NumericalAnalysis.ArithmeticCircuit.subPair`, `NumericalAnalysis.ArithmeticCircuit.mulPair`, `NumericalAnalysis.ArithmeticCircuit.divPair`, `NumericalAnalysis.ArithmeticCircuit.smulWire`, `NumericalAnalysis.ArithmeticCircuit.piFin`, `NumericalAnalysis.ArithmeticCircuit.size_piFin`, `NumericalAnalysis.ArithmeticCircuit.eval_piFin`, `NumericalAnalysis.ArithmeticCircuit.depth_piFin_le`, `NumericalAnalysis.ArithmeticCircuit.padToSize`, `NumericalAnalysis.ArithmeticCircuit.size_padToSize`, `NumericalAnalysis.ArithmeticCircuit.eval_padToSize`, `NumericalAnalysis.ArithmeticCircuit.depth_padToSize`.
- **Computability, size complexity, and witnesses**: `NumericalAnalysis.ArithmeticCircuit.Computes`, `NumericalAnalysis.HasCircuitSize`, `NumericalAnalysis.HasCircuitSize.mono`, `NumericalAnalysis.hasCircuitSize_iff_exists_size_eq`, `NumericalAnalysis.mulPairCircuit`, `NumericalAnalysis.not_hasCircuitSize_mul_zero`, `NumericalAnalysis.exists_hasCircuitSize_and_not_hasCircuitSize`.

**Literature-linked results**

- *theorem, close match* — Semantic invariance of padding, monotonicity of circuit size, and impossibility of computing multiplication with zero gates. (4 declarations; von zur Gathen & Gerhard 2013)

**Sources**: [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*


### Fractional Discrete Fourier Transform and Bailey–Swarztrauber Reduction

`PaperLib.NumericalAnalysis.FastFourier.DiscreteFractional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/DiscreteFractional.lean) · 27 public theorems · 3 definitions · 449 lines

This module develops the fractional discrete Fourier transform (FRFT) on arbitrary complex vector spaces together with the Bailey–Swarztrauber chirp-convolution algorithm reducing shifted-grid FRFT evaluations of length $M$ to cyclic convolutions of length $2M$ via `ZMod.cyclicConv` and `ZMod.dft`:

1. **Fractional discrete Fourier transform (`FastFourier.frft`)**: $\mathrm{FRFT}(x, u, \delta) = \sum_{j = 0}^{M - 1} \exp(-2\pi i j u \delta) \cdot x_j$ for signals `x : Fin M → E` valued in any complex module `E`, with full algebraic API, linearity, scaling symmetries, and unit-circle norm bounds for real parameters.
2. **Specialization to `ZMod.dft` (`FastFourier.frft_one_div_eq_dft`)**: at $\delta = 1 / M$ and integer frequencies $u = k$, `FastFourier.frft` coincides with Mathlib's `ZMod.dft`, and at $\delta = -1 / M$ (after scaling by $M^{-1}$) with `ZMod.dft.symm`.
3. **Bailey–Swarztrauber $2M$-extension (`FastFourier.frftInput`, `FastFourier.frftKernel`)**: chirp-modulated length-$2M$ zero-padded input and wrap-around chirp kernel on `ZMod (2 * M)`, satisfying `FastFourier.frft_eq_chirp_sum`, `FastFourier.frft_eq_chirp_mul_cyclicConv`, and `FastFourier.frft_eq_chirp_mul_invDFT_dft` for all complex shifts $s, \delta \in \mathbb{C}$ and indices $k < M$.
4. **Concrete finite witnesses (`FastFourier.frft_fin2_witness`, `FastFourier.frft_fin2_eval`)**: explicit verification on length-$2$ signals comparing direct FRFT evaluation with the Bailey–Swarztrauber `ZMod.dft.symm` / `ZMod.dft` formula.

**Main declarations**

- `FastFourier.frft`, `FastFourier.frft_def`, `FastFourier.frft_apply`, `FastFourier.frft_apply_complex`, `FastFourier.frft_zero_len`, `FastFourier.frft_zero`, `FastFourier.frft_add`, `FastFourier.frft_smul`, `FastFourier.frft_neg`, `FastFourier.frft_sub`, `FastFourier.frft_congr`, `FastFourier.frft_const_mul`, `FastFourier.frft_zero_freq`, `FastFourier.frft_zero_param`, `FastFourier.frft_mul_param_left`, `FastFourier.frft_neg_freq_neg_param`, `FastFourier.norm_frft_le_sum_norm`.
- `FastFourier.frft_one_div_eq_dft`, `FastFourier.frft_neg_one_div_eq_invDFT`.
- `FastFourier.frftInput`, `FastFourier.frftInput_def`, `FastFourier.frftInput_apply`, `FastFourier.frftKernel`, `FastFourier.frftKernel_def`, `FastFourier.frftKernel_apply`.
- `FastFourier.frft_eq_chirp_sum`, `FastFourier.frft_eq_chirp_mul_cyclicConv`, `FastFourier.frft_eq_chirp_mul_invDFT_dft`.
- `FastFourier.frft_fin2_witness`, `FastFourier.frft_fin2_eval`.

**Literature-linked results**

- *theorem, exact match* — Recovery of DFT/IDFT at α = ±1/N and Bailey–Swarztrauber reduction to cyclic convolution and FFTs. (4 declarations; Bailey & Swarztrauber 1991; Plonka, Potts, Steidl & Tasche 2018)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Bailey & Swarztrauber 1991](https://doi.org/10.1137/1033097), *The Fractional Fourier Transform and Applications*


### Fast Fourier Transform Factorizations: Cooley–Tukey, Good–Thomas, Rader, and Bluestein

`PaperLib.NumericalAnalysis.FastFourier.Factorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/Factorization.lean) · 56 public theorems · 10 definitions · 799 lines

Algebraic and index-theoretic factorization theorems for the one-dimensional discrete Fourier transform `ZMod.dft` on $\mathbb{Z}/N\mathbb{Z}$, built directly on Mathlib's `ZMod.dft`, `ZMod.stdAddChar`, and `ZMod.chineseRemainder` together with `ZMod.cyclicConv` and `ZMod.dft2D`:

1. **Primitive Fourier twiddle factor `FastFourier.omega`**: $\omega_N = e^{-2\pi i / N}$ with complete unit-modulus, conjugation, periodicity, scaling, half-period, and `ZMod.stdAddChar` bridge API.
2. **Cooley–Tukey radix factorization (`FastFourier.dft_cooleyTukey`)**: for $N = n_1 n_2$ ($n_1, n_2 \neq 0$) and any complex vector space $E$, expressing `ZMod.dft X` at frequency $k_1 + k_2 n_1$ as nested length-$n_1$ and length-$n_2$ transforms coupled by twiddle factors $\omega_{n_1 n_2}^{\ell_2 k_1}$, alongside complex-scalar and `Finset.range` forms.
3. **Good–Thomas prime-factor algorithm (`FastFourier.dft_primeFactor`)**: when $\gcd(n_1, n_2) = 1$, reindexing $\mathbb{Z}/(n_1 n_2)\mathbb{Z}$ via the bijective Ruritanian map `FastFourier.pfaIndex` $(p_1, p_2) \mapsto p_1 n_2 + p_2 n_1$ converts the 1D DFT directly into `ZMod.dft2D` at $(k \bmod n_1, k \bmod n_2)$ with zero twiddle factors.
4. **Rader's prime-size DFT algorithm (`FastFourier.dft_rader`)**: for prime $p$ and any primitive root $g \in (\mathbb{Z}/p\mathbb{Z})^\times$ (whose existence is guaranteed by `FastFourier.exists_rader_generator`), expressing the nonzero-frequency DFT entries as $X(0)$ plus a length-$(p - 1)$ cyclic convolution `ZMod.cyclicConv`.
5. **Bluestein's chirp-$z$ algorithm (`FastFourier.dft_bluestein`)**: factoring $\omega_N^{\ell k} = c_N(\ell)\, c_N(k)\, \overline{c_N(k - \ell)}$ via the quadratic chirp $c_N(m) = e^{-\pi i m^2 / N}$ to express an arbitrary-length-$N$ DFT as a length-$M$ cyclic convolution for every $M \ge 2N - 1$.
6. **Concrete nontrivial witnesses**: explicit verification of Cooley–Tukey and Good–Thomas at $N = 6 = 2 \cdot 3$, Rader at prime $p = 5$ with primitive root $g = 2$, and Bluestein at $N = 3, M = 8$.

**Main declarations**

- `FastFourier.omega`, `FastFourier.omega_def`, `FastFourier.norm_omega`, `FastFourier.omega_pow`, `FastFourier.omega_pow_eq_stdAddChar`, `FastFourier.omega_pow_mul_left`, `FastFourier.omega_pow_mul_right`, `FastFourier.omega_pow_self`, `FastFourier.omega_one`, `FastFourier.omega_two`, `FastFourier.star_omega`, `FastFourier.omega_pow_add`, `FastFourier.omega_pow_sub_eq_star`.
- `FastFourier.dft_cooleyTukey`, `FastFourier.dft_cooleyTukey_complex`, `FastFourier.dft_cooleyTukey_range`.
- `FastFourier.pfaIndex`, `FastFourier.pfaIndex_def`, `FastFourier.pfaIndex_apply`, `FastFourier.pfaIndex_bijective`, `FastFourier.dft_primeFactor`, `FastFourier.dft_primeFactor_chineseRemainder`.
- `FastFourier.raderInput`, `FastFourier.raderKernel`, `FastFourier.dft_rader_zero`, `FastFourier.dft_rader`, `FastFourier.exists_rader_generator`.
- `FastFourier.chirp`, `FastFourier.chirp_def`, `FastFourier.chirp_neg`, `FastFourier.norm_chirp`, `FastFourier.star_chirp`, `FastFourier.omega_pow_eq_chirp_mul`, `FastFourier.bluesteinInput`, `FastFourier.bluesteinKernel`, `FastFourier.dft_bluestein`.
- `FastFourier.dft_cooleyTukey_six`, `FastFourier.pfaIndex_two_three_bijective`, `FastFourier.dft_primeFactor_two_three`, `FastFourier.raderGenFive`, `FastFourier.raderGenFive_generates`, `FastFourier.dft_rader_five`, `FastFourier.dft_bluestein_three_eight`.

**Literature-linked results**

- *theorem, exact match* — Verification of Bluestein's chirp-z identity and explicit Cooley–Tukey, Good–Thomas, and Rader FFT factorizations. (4 declarations; Cooley & Tukey 1965; Good 1958; Rader 1968; Bluestein 1970)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Cooley & Tukey 1965](https://doi.org/10.1090/s0025-5718-1965-0178586-1), *An Algorithm for the Machine Calculation of Complex Fourier Series*; [Good 1958](https://doi.org/10.1111/j.2517-6161.1958.tb00300.x), *The Interaction Algorithm and Practical Fourier Analysis*; [Rader 1968](https://doi.org/10.1109/proc.1968.6477), *Discrete Fourier transforms when the number of data samples is prime*; [Bluestein 1970](https://doi.org/10.1109/tau.1970.1162132), *A linear filtering approach to the computation of discrete Fourier transform*


### Weighted Directed Acyclic Linear Networks and Transposition

`PaperLib.NumericalAnalysis.FastFourier.LinearNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/LinearNetwork.lean) · 48 public theorems · 13 definitions · 693 lines

Foundational algebraic theory of weighted directed acyclic linear networks (signal-flow graphs in the sense of Crochiere and Oppenheim, 1975): topologically ordered inductive evaluation, nilpotency of strictly upper-triangular adjacency matrices, Neumann-series path and transfer matrices, the Crochiere--Oppenheim Network Transposition Theorem, diagonal sign-propagation invariance, unsigned-weight decomposition over strictly ordered commutative rings, and concrete witnesses.

**Main declarations**

- `FastFourier.LinearNetwork`: weighted DAG linear network on `Fin N` with strictly upper-triangular adjacency matrix `weight`, `m` input terminals, and `k` output terminals.
- `FastFourier.LinearNetwork.inputVec`, `FastFourier.LinearNetwork.evalVertex`, `FastFourier.LinearNetwork.eval`, `FastFourier.LinearNetwork.evalLinearMap`: topological vertex evaluation and bundled `R`-linear input-output map.
- `FastFourier.LinearNetwork.weight_pow_eq_zero_of_lt`, `FastFourier.LinearNetwork.weight_pow_self_eq_zero`, `FastFourier.LinearNetwork.pathMatrix`, `FastFourier.LinearNetwork.one_sub_mul_pathMatrix`, `FastFourier.LinearNetwork.pathMatrix_mul_one_sub`, `FastFourier.LinearNetwork.evalVertex_eq_pathMatrix_transpose_mulVec`, `FastFourier.LinearNetwork.transferMatrix`, `FastFourier.LinearNetwork.eval_eq_transferMatrix_mulVec`: nilpotency, Neumann series, and exact representation of network evaluation by the transfer matrix.
- `FastFourier.LinearNetwork.transpose`, `FastFourier.LinearNetwork.pathMatrix_transpose`, `FastFourier.LinearNetwork.transferMatrix_transpose`, `FastFourier.LinearNetwork.dotProduct_eval_eq_dotProduct_eval_transpose`: reversed-graph network transposition and the Crochiere--Oppenheim Network Transposition Theorem.
- `FastFourier.LinearNetwork.resign`, `FastFourier.LinearNetwork.pathMatrix_resign`, `FastFourier.LinearNetwork.transferMatrix_resign`, `FastFourier.LinearNetwork.eval_resign`: involution sign-propagation gauge transformations preserving the transfer matrix and evaluation.
- `FastFourier.LinearNetwork.edgeSign`, `FastFourier.LinearNetwork.absWeight`, `FastFourier.LinearNetwork.evalVertex_eq_signed_abs`: sign-magnitude factorization of edge weights over strictly ordered commutative rings.
- `FastFourier.LinearNetwork.butterfly2Network`, `FastFourier.LinearNetwork.asymmetricWitnessNetwork`: concrete nontrivial witnesses over `ℂ` and `ℝ`.

**Literature-linked results**

- *theorem, close match* — Transposition duality for transfer matrices of signal-flow graphs and 2-point butterfly evaluation. (3 declarations; Plonka, Potts, Steidl & Tasche 2018)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*


### Multidimensional Cardinal B-Spline Nonequispaced Fast Fourier Transform (NFFT)

`PaperLib.NumericalAnalysis.FastFourier.Nonequispaced` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/Nonequispaced.lean) · 56 public theorems · 13 definitions · 907 lines

This module develops the paper-independent textbook theory of the multidimensional cardinal B-spline nonequispaced fast Fourier transform (NFFT) on top of `Fourier.cooleyTukeyFFTND` and `BSpline.basis` / `BSpline.piTensorBasis`:

1. **Centered cardinal B-spline windows (`Fourier.centeredBSpline`, `Fourier.centeredBSplineND`)**: univariate centered cardinal B-splines of degree `p : ℕ` on uniform integer knots shifted by `-(p + 1) / 2`, nonnegativity, upper bound by `1`, compact half-open support inside `[-(p + 1) / 2, (p + 1) / 2)`, concrete low-degree evaluations, and $d$-dimensional tensor-product cardinal B-spline windows via `BSpline.piTensorBasis`.
2. **Direct multidimensional NDFT (`Fourier.centeredFreq`, `Fourier.ndftND`)**: centered frequency indexing `k ↦ k - ⌊N / 2⌋`, exact multidimensional nonequispaced discrete Fourier transform at arbitrary nodes `X : Fin n → (Fin d → ℝ)`, linearity, and zero-dimensional reduction.
3. **Three-step cardinal B-spline NFFT (`Fourier.nfftND`) and complexity (`Fourier.nfftNDOps`)**: local B-spline support window `Fourier.nfftLocalWindow` (proving zero contribution outside the `p + 1` active grid indices), periodic frequency/spatial index wrapping, frequency-domain deconvolution and zero-padding `Fourier.nfftZeroPad`, canonical B-spline deconvolution weights `Fourier.nfftDeconvCoeff`, three-step NFFT via `Fourier.cooleyTukeyFFTND`, exactness on oversampled grid nodes for degree `p = 0`, explicit $\mathcal{O}_d(N^d \log N + p^d n)$ operation count bound `Fourier.nfftNDOps_le`, and a concrete finite non-equidistant witness.

**Main declarations**

- **Centered cardinal B-spline windows**: `Fourier.centeredBSpline`, `Fourier.centeredBSpline_def`, `Fourier.centeredBSpline_apply`, `Fourier.centeredBSpline_nonneg`, `Fourier.centeredBSpline_le_one`, `Fourier.mem_Ico_of_centeredBSpline_ne_zero`, `Fourier.centeredBSpline_eq_zero_of_notMem`, `Fourier.centeredBSpline_zero_apply`, `Fourier.centeredBSpline_zero_at_zero`, `Fourier.centeredBSpline_one_at_zero`, `Fourier.centeredBSplineND`, `Fourier.centeredBSplineND_def`, `Fourier.centeredBSplineND_apply`, `Fourier.centeredBSplineND_eq_piTensorBasis`, `Fourier.centeredBSplineND_zero`, `Fourier.centeredBSplineND_nonneg`, `Fourier.centeredBSplineND_le_one`, `Fourier.mem_Ico_of_centeredBSplineND_ne_zero`, `Fourier.centeredBSplineND_eq_zero_of_notMem`.
- **Direct multidimensional NDFT**: `Fourier.centeredFreq`, `Fourier.centeredFreq_def`, `Fourier.centeredFreq_apply`, `Fourier.centeredFreq_bounds`, `Fourier.centeredFreq_even_bounds`, `Fourier.ndftND`, `Fourier.ndftND_def`, `Fourier.ndftND_apply`, `Fourier.ndftND_zero_input`, `Fourier.ndftND_add`, `Fourier.ndftND_smul`, `Fourier.ndftND_dim_zero`.
- **Three-step cardinal B-spline NFFT and complexity**: `Fourier.nfftLocalWindow`, `Fourier.nfftLocalWindow_def`, `Fourier.nfftLocalWindow_apply`, `Fourier.nfftLocalWindow_strictMono`, `Fourier.centeredBSpline_eq_zero_of_not_mem_nfftLocalWindow`, `Fourier.centeredGridIndex`, `Fourier.centeredGridIndex_def`, `Fourier.centeredGridIndex_apply`, `Fourier.centeredGridIndex_injective`, `Fourier.nfftWindowGridIndex`, `Fourier.nfftWindowGridIndex_def`, `Fourier.nfftWindowGridIndex_apply`, `Fourier.nfftZeroPad`, `Fourier.nfftZeroPad_def`, `Fourier.nfftZeroPad_apply`, `Fourier.nfftZeroPad_zero`, `Fourier.nfftZeroPad_add`, `Fourier.nfftZeroPad_smul`, `Fourier.nfftZeroPad_centeredGridIndex`, `Fourier.nfftDeconvCoeff`, `Fourier.nfftDeconvCoeff_def`, `Fourier.nfftDeconvCoeff_apply`, `Fourier.nfftND`, `Fourier.nfftND_def`, `Fourier.nfftND_apply`, `Fourier.nfftND_eq_dftND`, `Fourier.nfftND_zero`, `Fourier.nfftND_add`, `Fourier.nfftND_smul`, `Fourier.nfftND_eq_ndftND_of_degree_zero_grid`, `Fourier.nfftNDOps`, `Fourier.nfftNDOps_def`, `Fourier.nfftNDOps_zero_dim`, `Fourier.nfftNDOps_log_le`, `Fourier.nfftNDOps_le`, `Fourier.exists_nfftND_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact agreement of NFFT with DFT on equispaced grids, linearity, and asymptotic operation-count bound. (3 declarations; Dutt & Rokhlin 1993; Plonka, Potts, Steidl & Tasche 2018)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [Dutt & Rokhlin 1993](https://doi.org/10.1137/0914081), *Fast Fourier Transforms for Nonequispaced Data*; [Fessler & Sutton 2003](https://doi.org/10.1109/tsp.2002.807005), *Nonuniform fast Fourier transforms using min-max interpolation*


### Cooley–Tukey Radix-2 FFT and O(n log n) Polynomial Multiplication

`PaperLib.NumericalAnalysis.FastFourier.Radix2FFT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/Radix2FFT.lean) · 56 public theorems · 18 definitions · 1,475 lines

This module formalizes the Cooley–Tukey decimation-in-time radix-2 Fast Fourier Transform (FFT), inverse FFT, cyclic convolution circuits, and zero-padded degree-`n` polynomial multiplication circuits over `ℂ` and `ℝ` with `O(n log n)` real arithmetic circuit complexity:

1. **Primitive `2 ^ k`-th roots of unity and discrete orthogonality**: `NumericalAnalysis.stdRootOfUnity`, `NumericalAnalysis.invRootOfUnity`, power and squaring identities, and discrete orthogonality sums over `Fin (2 ^ k)` (`sum_pow_two_pow_eq`, `sum_stdRootOfUnity_mul_invRootOfUnity`, `sum_stdRootOfUnity_conv_orthog`).
2. **Cooley–Tukey radix-2 butterfly FFT and inverse FFT circuits**: `NumericalAnalysis.butterflyPairCircuit`, `NumericalAnalysis.butterflyLayer`, `NumericalAnalysis.fftRadix2` of size `3 * k * 2 ^ (k - 1) ≤ 3 * k * 2 ^ k`, `NumericalAnalysis.fftRadix2_eval` over arbitrary fields `K` (specialized to `fftRadix2_eval_std` and `fftRadix2_eval_inv`), and `NumericalAnalysis.ifftRadix2` of size `≤ (3 * k + 1) * 2 ^ k` with two-sided inversion (`ifftRadix2_fftRadix2`, `fftRadix2_ifftRadix2`).
3. **Cyclic convolution circuits**: `NumericalAnalysis.cyclicConvWithHatCircuit` of size `≤ (6 * k + 2) * 2 ^ k` and `NumericalAnalysis.cyclicConvCircuit` of size `≤ (9 * k + 2) * 2 ^ k`, together with exact cyclic convolution evaluation identities.
4. **Zero-padded polynomial multiplication and `O(n log n)` complexity**: `NumericalAnalysis.fftPolyMulOrder`, `NumericalAnalysis.polyMulComplexCircuit`, `NumericalAnalysis.polyMulRealCircuit`, zero-aliasing coefficient recovery (`polyMulRealCircuit_eval`, `polyMulRealCircuit_eval_eq_sum`), explicit logarithmic bounds (`polyMulRealCircuit_size_bound_all`, `polyMulRealCircuit_size_bound`), and asymptotic `Asymptotics.IsBigO` complexity `polyMulRealCircuit_isBigO`.
5. **Non-vacuity and aliasing boundary witnesses**: `NumericalAnalysis.polyMulRealCircuit_witness_deg1` and `NumericalAnalysis.cyclicConv_aliasing_witness`.

**Main declarations**

- **Roots of unity & orthogonality**: `NumericalAnalysis.stdRootOfUnity`, `NumericalAnalysis.stdRootOfUnity_def`, `NumericalAnalysis.invRootOfUnity`, `NumericalAnalysis.invRootOfUnity_def`, `NumericalAnalysis.stdRootOfUnity_two_pow_sq`, `NumericalAnalysis.stdRootOfUnity_two_pow_half`, `NumericalAnalysis.stdRootOfUnity_two_pow_self`, `NumericalAnalysis.invRootOfUnity_two_pow_sq`, `NumericalAnalysis.invRootOfUnity_two_pow_half`, `NumericalAnalysis.invRootOfUnity_two_pow_self`, `NumericalAnalysis.stdRootOfUnity_mul_invRootOfUnity`, `NumericalAnalysis.invRootOfUnity_mul_stdRootOfUnity`, `NumericalAnalysis.invRootOfUnity_eq_inv`, `NumericalAnalysis.sum_pow_two_pow_eq`, `NumericalAnalysis.sum_stdRootOfUnity_mul_invRootOfUnity`, `NumericalAnalysis.sum_stdRootOfUnity_conv_orthog`.
- **Radix-2 FFT & Inverse FFT**: `NumericalAnalysis.butterflyPairCircuit`, `NumericalAnalysis.butterflyLayer`, `NumericalAnalysis.fftRadix2`, `NumericalAnalysis.fftRadix2_size`, `NumericalAnalysis.fftRadix2_size_le`, `NumericalAnalysis.fftRadix2_eval`, `NumericalAnalysis.fftRadix2_eval_std`, `NumericalAnalysis.fftRadix2_eval_inv`, `NumericalAnalysis.scaleVecCircuit`, `NumericalAnalysis.ifftRadix2`, `NumericalAnalysis.ifftRadix2_size_eq`, `NumericalAnalysis.ifftRadix2_size`, `NumericalAnalysis.ifftRadix2_eval`, `NumericalAnalysis.ifftRadix2_fftRadix2`, `NumericalAnalysis.fftRadix2_ifftRadix2`.
- **Cyclic Convolution**: `NumericalAnalysis.pointwiseMulCircuit`, `NumericalAnalysis.cyclicConvWithHatCircuit`, `NumericalAnalysis.cyclicConvWithHatCircuit_size`, `NumericalAnalysis.cyclicConvWithHatCircuit_eval`, `NumericalAnalysis.cyclicConvCircuit`, `NumericalAnalysis.cyclicConvCircuit_size`, `NumericalAnalysis.cyclicConvCircuit_eval`.
- **Polynomial Multiplication & Complexity**: `NumericalAnalysis.fftPolyMulOrder`, `NumericalAnalysis.lt_two_pow_fftPolyMulOrder`, `NumericalAnalysis.two_pow_fftPolyMulOrder_lt`, `NumericalAnalysis.zeroPadCircuit`, `NumericalAnalysis.truncCircuit`, `NumericalAnalysis.polyMulComplexCircuit`, `NumericalAnalysis.polyMulComplexCircuit_size_le`, `NumericalAnalysis.polyMulComplexCircuit_eval_eq_sum`, `NumericalAnalysis.polyMulComplexCircuit_eval`, `NumericalAnalysis.polyMulRealCircuit`, `NumericalAnalysis.polyMulRealCircuit_def`, `NumericalAnalysis.polyMulRealCircuit_size_le`, `NumericalAnalysis.polyMulRealCircuit_eval_eq_sum`, `NumericalAnalysis.polyMulRealCircuit_eval`, `NumericalAnalysis.polyMulRealCircuit_size_bound_all`, `NumericalAnalysis.polyMulRealCircuit_size_bound`, `NumericalAnalysis.polyMulRealCircuit_isBigO`.
- **Witnesses**: `NumericalAnalysis.polyMulRealCircuit_witness_deg1`, `NumericalAnalysis.cyclicConv_aliasing_witness`, `NumericalAnalysis.cyclicConv_aliasing_general`.

**Literature-linked results**

- *theorem, exact match* — Exact correctness and O(n log n) real arithmetic circuit complexity of FFT-based degree-n polynomial multiplication. (4 declarations; Cooley & Tukey 1965; von zur Gathen & Gerhard 2013)

**Sources**: [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Cooley & Tukey 1965](https://doi.org/10.1090/s0025-5718-1965-0178586-1), *An Algorithm for the Machine Calculation of Complex Fourier Series*


### Sylvester Walsh–Hadamard Matrices, Fast Walsh–Hadamard Transforms, and Quadratic Sign Circuits

`PaperLib.NumericalAnalysis.FastFourier.WalshHadamard` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/FastFourier/WalshHadamard.lean) · 102 public theorems · 14 definitions · 1,226 lines

This module formalizes Sylvester and normalized Walsh–Hadamard matrices on Boolean hypercubes $\mathbb{F}_2^k = (\mathrm{Fin}\, k \to \mathrm{ZMod}\, 2)$, straight-line Fast Walsh–Hadamard Transform (FWHT) arithmetic circuits built on `NumericalAnalysis.ArithmeticCircuit` using native addition and subtraction gates (`addPair`, `subPair`), and linear-size recursive sign-table circuits for binary linear and quadratic forms:

1. **Binary sign character helpers and orthogonality** (`AlgebraicGeometry.zmod2Sign`): unitary membership over $\ast$-rings (`NumericalAnalysis.zmod2Sign_mem_unitary`), ring-hom naturality (`NumericalAnalysis.map_zmod2Sign`), and hypercube character orthogonality (`NumericalAnalysis.sum_zmod2Sign_dotProduct`) derived from `AlgebraicGeometry.sum_walshSign`.
2. **Sylvester and normalized Walsh–Hadamard matrices** (`Matrix.zmod2SylvesterHadamard`, `Matrix.walshHadamardMatrix`): symmetry, square identity $S_{R, k}^2 = 2^k I$, the `Matrix.IsHadamard` property over any commutative $\ast$-ring, Kronecker product recurrences, and real orthogonality and involutivity $H_k^2 = I$.
3. **Fast Walsh–Hadamard Transform arithmetic circuits** (`NumericalAnalysis.ArithmeticCircuit.fwhtUnnormCircuit`, `NumericalAnalysis.ArithmeticCircuit.fwhtCircuit`): recursive butterfly circuits computing $v \mapsto S_{K, k} v$ in exact gate size $k \cdot 2^k$ and depth $\le k$ (using native size-$1$, depth-$1$ `subPair`), together with the normalized real FWHT circuit computing $v \mapsto H_k v$ in exact gate size $(k + 1) 2^k$ and depth $\le k + 1$.
4. **Fast diagonal linear and quadratic sign circuits** (`NumericalAnalysis.ArithmeticCircuit.linearSignCircuit`, `NumericalAnalysis.strictUpperQuad`, `NumericalAnalysis.ArithmeticCircuit.upperQuadSignCircuit`): zero-input recursive fan-out circuits computing $x \mapsto \chi_K(r \cdot x)$ in gate size $2^k - 1 \le 2^k$ and depth $\le k$, and computing $x \mapsto \chi_K(Q_M(x))$ in gate size $2 \cdot 2^k - k - 2 \le 2 \cdot 2^k$ and depth $\le k$, together with explicit $k = 2$ separation witnesses.

**Main declarations**

- **Sign character helpers**: `NumericalAnalysis.zmod2Sign_eq_neg_one_pow`, `NumericalAnalysis.zmod2Sign_eq_one_or_neg_one`, `NumericalAnalysis.zmod2Sign_neg`, `NumericalAnalysis.zmod2Sign_sq`, `NumericalAnalysis.map_zmod2Sign`, `NumericalAnalysis.star_zmod2Sign`, `NumericalAnalysis.zmod2Sign_mem_unitary`, `NumericalAnalysis.sum_zmod2Sign_dotProduct`.
- **Walsh–Hadamard matrices**: `Matrix.finOneProdEquiv`, `Matrix.zmod2SylvesterHadamard`, `Matrix.zmod2SylvesterHadamard_symm`, `Matrix.zmod2SylvesterHadamard_mul_self`, `Matrix.isHadamard_zmod2SylvesterHadamard`, `Matrix.zmod2SylvesterHadamard_succ_eq_kronecker`, `Matrix.walshHadamardMatrix`, `Matrix.walshHadamardMatrix_symm`, `Matrix.walshHadamardMatrix_mul_self`, `Matrix.walshHadamardMatrix_mem_unitary`, `Matrix.mulVec_walshHadamardMatrix_mulVec`, `Matrix.walshHadamardMatrix_succ_eq_kronecker`.
- **Hypercube combinators and FWHT circuits**: `NumericalAnalysis.ArithmeticCircuit.cubeMap`, `NumericalAnalysis.ArithmeticCircuit.scaleCube`, `NumericalAnalysis.ArithmeticCircuit.mulCube`, `NumericalAnalysis.ArithmeticCircuit.butterflyPair`, `NumericalAnalysis.ArithmeticCircuit.butterflyLayer`, `NumericalAnalysis.ArithmeticCircuit.fwhtHalves`, `NumericalAnalysis.ArithmeticCircuit.fwhtUnnormCircuit`, `NumericalAnalysis.ArithmeticCircuit.eval_fwhtUnnormCircuit`, `NumericalAnalysis.ArithmeticCircuit.size_fwhtUnnormCircuit`, `NumericalAnalysis.ArithmeticCircuit.size_fwhtUnnormCircuit_le`, `NumericalAnalysis.ArithmeticCircuit.depth_fwhtUnnormCircuit_le`, `NumericalAnalysis.hasCircuitSize_zmod2SylvesterHadamard_mulVec`, `NumericalAnalysis.ArithmeticCircuit.fwhtCircuit`, `NumericalAnalysis.ArithmeticCircuit.eval_fwhtCircuit`, `NumericalAnalysis.ArithmeticCircuit.size_fwhtCircuit`, `NumericalAnalysis.ArithmeticCircuit.size_fwhtCircuit_le`, `NumericalAnalysis.ArithmeticCircuit.depth_fwhtCircuit_le`, `NumericalAnalysis.hasCircuitSize_walshHadamardMatrix_mulVec`.
- **Linear and quadratic sign circuits & witnesses**: `NumericalAnalysis.ArithmeticCircuit.linearSignCircuit`, `NumericalAnalysis.ArithmeticCircuit.eval_linearSignCircuit`, `NumericalAnalysis.ArithmeticCircuit.size_linearSignCircuit_add_one`, `NumericalAnalysis.ArithmeticCircuit.size_linearSignCircuit_le`, `NumericalAnalysis.ArithmeticCircuit.depth_linearSignCircuit_le`, `NumericalAnalysis.strictUpperQuad`, `NumericalAnalysis.strictUpperQuad_cons`, `NumericalAnalysis.ArithmeticCircuit.upperQuadSignCircuit`, `NumericalAnalysis.ArithmeticCircuit.eval_upperQuadSignCircuit`, `NumericalAnalysis.ArithmeticCircuit.eval_upperQuadSignCircuit_of_strictUpper`, `NumericalAnalysis.ArithmeticCircuit.size_upperQuadSignCircuit_add`, `NumericalAnalysis.ArithmeticCircuit.size_upperQuadSignCircuit_le`, `NumericalAnalysis.ArithmeticCircuit.depth_upperQuadSignCircuit_le`, `NumericalAnalysis.not_hasCircuitSize_zmod2SylvesterHadamard_two_zero`, `NumericalAnalysis.fwht_two_real_witness`.

**Literature-linked results**

- *theorem, exact match* — O(k 2^k) circuit size of matrix-vector multiplication by Walsh–Hadamard matrices and Hadamard orthogonality witness. (4 declarations; Fino & Algazi 1976; Walsh 1923)

**Sources**: [Plonka, Potts, Steidl & Tasche 2018](https://doi.org/10.1007/978-3-030-04306-3), *Numerical Fourier Analysis*; [von zur Gathen & Gerhard 2013](https://doi.org/10.1017/cbo9781139856065), *Modern Computer Algebra*; [Walsh 1923](https://doi.org/10.2307/2387224), *A Closed Set of Normal Orthogonal Functions*; [Fino & Algazi 1976](https://doi.org/10.1109/tc.1976.1674569), *Unified Matrix Treatment of the Fast Walsh-Hadamard Transform*


