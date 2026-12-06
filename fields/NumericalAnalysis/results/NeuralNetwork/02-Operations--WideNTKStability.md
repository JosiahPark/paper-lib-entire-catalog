# Neural Network — Operations – WideNTKStability

Area `PaperLib.NumericalAnalysis.NeuralNetwork` of DeepMind's PaperLib: 127 modules, 6,344 public theorems, 1,827 definitions. This file is part 2 of 2 (63 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Operations` | 136 | Linear Operations, ReLU Identity Networks, and Equal-Depth Sums of ANNs |
| `Parallelization` | 62 | Synchronous Parallelization of Artificial Neural Networks |
| `ParameterBackprop` | 45 | Parameter Jacobians and Reverse-Mode Backpropagation for `ANNChain` |
| `ParameterSpace` | 41 | Affine Layer Parameter Spaces, Hadamard Filtering, and Borel Regularity |
| `ParametricArchitecture` | 30 | Parametric Linear Deep Neural Network Architectures and Empirical Risk |
| `ParametricSigmoid` | 45 | Parameter-Space Calculus and Levenberg–Marquardt Training for Sigmoid Networks |
| `PhysicsInformed` | 75 | Physics-Informed Neural Networks: Smoothness, Collocation Losses, and Discrete Error Metrics |
| `PinkusUniversal` | 16 | Pinkus Universal Approximation Theorem for Single-Hidden-Layer Neural Networks |
| `PseudoDimension` | 29 | Pseudo-Dimension and Threshold-Pattern Bounds for ReLU Neural Networks |
| `RatioNet` | 50 | Ratio Neural Networks and Hard-Constraint Boundary Trial Functions |
| `RationalActivation` | 266 | Rational Activation Functions and Rational Neural Network Architectures |
| `RationalComposition` | 96 | Serial Composition, Depth Extension, and Arithmetic Gadgets for Rational Networks |
| `RationalDegree` | 27 | Univariate Polynomial Representation and Degree Bounds for Rational Networks |
| `RationalMLP` | 79 | Rational-Weight ReLU Multilayer Perceptrons |
| `RationalParallelization` | 73 | Parallelization of Rational Neural Networks |
| `RectifiedCubic` | 38 | Rectified Cubic Activation and Budgeted Feedforward Neural Networks |
| `RectifiedPowerApprox` | 42 | Rectified-Power Neural Networks: Smoothness, Complexity, and Covering Bounds |
| `RectifiedPowerSobolev` | 15 | Sobolev-Ball Approximation on Boxes by Sparse Rectified-Power Neural Networks |
| `RectifiedPowerSpline` | 38 | Multivariate Cardinal B-Splines and Sparse Rectified-Power Spline-Taylor Circuits |
| `Recurrent` | 94 | LSTM Cells, Bidirectional Sequence Unrolling, and Inverted Dropout |
| `ReluArithmetic` | 66 | Width Invariants, ReLU Clipping, Sawtooth, Squaring, and Multiplication Networks |
| `ReluConeDecomposition` | 17 | Polyhedral Cone Decomposition and Region Bounds for Bias-Free ReLU Networks |
| `Representation` | 49 | Neural Network Representation Results: Concatenation, Weighted Block Sums, and Residual Sums |
| `ResNet` | 71 | Residual Neural Networks, Smooth Activations, and Hadamard Sobolev Embeddings |
| `RobustnessConjectures` | 14 | Open Robustness Conjectures and Empirical Rademacher Correlation Bounds for Two-Layer Networks |
| `ShallowDensity` | 15 | Shallow Density Helpers: Mollification, Riemann Sums, and Multivariate Polynomial Synthesis |
| `ShiftedGridWeights` | 89 | Shifted-Grid Partition of Unity and Table-Lookup Subnetworks |
| `SigmoidUniversal` | 76 | Sigmoid Calculus, Cybenko Universal Approximation, and Separable Neural Networks |
| `SigmoidalOperator/Defs` | 58 | Sigmoidal Activation Kernels and Discrete Moments |
| `SigmoidalOperator/Operators` | 16 | Costarelli–Spigler Discrete Neural Network Operators |
| `SigmoidalOperator/RatioDecay` | 13 | Tail-to-Core Ratio Decay for Sigmoidal Activation Kernels |
| `SignPattern` | 11 | Effective Real Bézout Bound and Polynomial Sign-Pattern Theorems |
| `SimplicialHatNetwork` | 10 | Explicit Sparse Feedforward ReLU Simplicial Hat Networks |
| `SmoothActivations` | 45 | Smooth Activation Functions and Classification Losses |
| `SmoothApproximation` | 30 | Smooth First- and Higher-Order Universal Approximation by Feedforward Networks |
| `SmoothLipschitz` | 85 | Spatial Lipschitz Bounds and Joint Parameter-Space Smoothness of Neural Networks |
| `SobolevApproximation` | 8 | Sobolev Regularity on Cubes and Parameter-Budget ReLU Approximation |
| `SobolevUniversal` | 7 | Hornik's $C^k(K)$ and $W^{k,2}(\Omega)$ Universal Approximation Theorems |
| `SoftmaxClassifier` | 48 | ReLU--Softmax Neural Network Classifiers, Argmax, and Cross-Entropy Loss |
| `SparseReluClass` | 31 | Sparse Feedforward ReLU Classes and Simplicial Partitions of Unity |
| `SpectralOperatorLearning` | 10 | Semi-Implicit Spectral Schemes and Constrained Empirical Risk Minimization |
| `SpectralPerturbation` | 37 | Spectral Perturbation Bounds and Positive-Homogeneity Layer Balancing for Neural Networks |
| `SquaredReluCNN` | 64 | Squared-ReLU Patch-Based Signed CNNs, Exact Riesz Gradients, and Cyclic SGD |
| `SquashingUniversal` | 13 | Hornik–Stinchcombe–White Universal Approximation for General Squashing Activations |
| `SteerableMessagePassing` | 37 | Steerable Message-Passing Neural Networks |
| `SymplecticNetwork` | 119 | Gradient Symplectic Neural Networks (G-SympNets) |
| `TableLookup` | 41 | Grid Discretization off a Trifling Set and Constant-Depth ReLU Table Lookup |
| `TanhApproximation` | 64 | Tanh Neural Network Polynomial Approximation and Sparse Parameter Algebra |
| `TanhFunctionApprox` | 12 | Tanh Neural Network Exponential, Trigonometric, and Parallel Product-Sum Approximation |
| `TensorProgram` | 152 | Tensor Programs with Nonlinear Outer Products |
| `TensorProgramBackprop` | 27 | Reverse-Mode Backpropagation for Tensor Programs |
| `ThresholdPruning` | 78 | Hard-Threshold Activation Pruning, Sparsity, and Complexity Reduction |
| `TwoLayerNTK` | 115 | Two-Layer Neural Tangent Kernel: Parameter Spaces, Empirical Gram Matrices, and Population Blocks |
| `TwoLayerNet` | 41 | Two-Layer Neural Networks, Canonical ReLU Representations, Clipping, and Subset Lipschitz |
| `UniformApproximation` | 16 | Global Uniform ReLU Cube Approximation |
| `UniformApproximationExt` | 56 | Everywhere-Uniform Deep ReLU Approximation via Hat Partitions of Unity |
| `UniversalApprox` | 7 | Compact Universal Approximation for Feedforward ReLU Neural Networks |
| `UniversalApproximation` | 9 | Universal Approximation Theorem for Feedforward Artificial Neural Networks |
| `UniversalApproximationExt` | 54 | Universal Approximation for Single-Hidden-Layer Smooth Feedforward Networks |
| `WideNTKBounds` | 6 | Perturbation and Adjoint Bounds for Wide Neural Tangent Kernels |
| `WideNTKCore` | 101 | Core Definitions, Smoothness, and Ball Bounds for Wide Neural Tangent Kernels |
| `WideNTKHessian` | 13 | Directional Derivatives and Gradient/Hessian Bounds for Wide Neural Tangent Kernels |
| `WideNTKStability` | 6 | Tangent-Kernel Perturbation and Local Polyak–Łojasiewicz Stability for Wide Networks |

### Linear Operations, ReLU Identity Networks, and Equal-Depth Sums of ANNs

`PaperLib.NumericalAnalysis.NeuralNetwork.Operations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/Operations.lean) · 136 public theorems · 20 definitions · 966 lines

This module develops the elementary algebraic and analytic operations on feedforward artificial neural networks (`NeuralNetwork.ANN`):

1. **Single-layer affine, vector-shift, and matrix networks**: `ANN.affineANN`, `ANN.vectorANN`, `ANN.matrixANN`, and `ANN.scalarMul`, together with their dimension tuples, parameter counts, left/right composition laws, and realizations.
2. **Rectifier (ReLU) activation and identity representations**: `NeuralNetwork.relu`, its basic algebraic, Lipschitz, measurability, and continuity properties, the 1D and `d`-dimensional depth-2 ReLU identity networks `ANN.idRelu₁` and `ANN.idRelu`, and iterated ReLU identity networks `ANN.idReluIter` / depth-extension `ANN.extendDepth`.
3. **Block summation, block replication, and equal-depth sums**: `ANN.sumMatrix`, `ANN.sumANN`, `ANN.extensionMatrix`, `ANN.extensionANN`, `ANN.sumSameLength`, `ANN.linearCombSameLength`, and `ANN.linearCombRelu`, with exact dimension formulas, positivity preservation, parameter bounds, and realization theorems.

**Main declarations**

- Single-layer networks and scalar multiplication: `NeuralNetwork.ANN.affineANN`, `NeuralNetwork.ANN.vectorANN`, `NeuralNetwork.ANN.matrixANN`, `NeuralNetwork.ANN.scalarMul`, `NeuralNetwork.ANN.comp₃`, `NeuralNetwork.ANN.dims_vectorANN_comp`, `NeuralNetwork.ANN.realize_vectorANN_comp`, `NeuralNetwork.ANN.dims_comp_vectorANN`, `NeuralNetwork.ANN.realize_comp_vectorANN`, `NeuralNetwork.ANN.dims_matrixANN_comp`, `NeuralNetwork.ANN.realize_matrixANN_comp`, `NeuralNetwork.ANN.dims_comp_matrixANN`, `NeuralNetwork.ANN.realize_comp_matrixANN`, `NeuralNetwork.ANN.dims_scalarMul`, `NeuralNetwork.ANN.realize_scalarMul`, `NeuralNetwork.ANN.realizeAt_scalarMul`.
- ReLU activation and identity networks: `NeuralNetwork.relu`, `NeuralNetwork.relu_sub_relu_neg`, `NeuralNetwork.lipschitzWith_relu`, `NeuralNetwork.continuous_relu`, `NeuralNetwork.measurable_relu`, `NeuralNetwork.ANN.idRelu₁`, `NeuralNetwork.ANN.idRelu`, `NeuralNetwork.ANN.dims_idRelu`, `NeuralNetwork.ANN.paramCount_idRelu`, `NeuralNetwork.ANN.paramCount_idRelu_le`, `NeuralNetwork.ANN.realize_idRelu`, `NeuralNetwork.ANN.realizeEuclidVec_idRelu`, `NeuralNetwork.ANN.idReluIter`, `NeuralNetwork.ANN.extendDepth`.
- Block summation, replication, and equal-depth sums: `NeuralNetwork.ANN.sumMatrix`, `NeuralNetwork.ANN.sumANN`, `NeuralNetwork.ANN.realize_sumANN`, `NeuralNetwork.ANN.extensionMatrix`, `NeuralNetwork.ANN.extensionANN`, `NeuralNetwork.ANN.realize_extensionANN`, `NeuralNetwork.ANN.sumSameLength`, `NeuralNetwork.ANN.dims_sumSameLength`, `NeuralNetwork.ANN.realize_sumSameLength`, `NeuralNetwork.ANN.paramCount_sumSameLength_le`, `NeuralNetwork.ANN.linearCombSameLength`, `NeuralNetwork.ANN.realize_linearCombSameLength`, `NeuralNetwork.ANN.linearCombRelu`, `NeuralNetwork.ANN.realize_linearCombRelu`.

**Sources**: [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Grohs, Hornung, Jentzen & von Wurstemberger 2023](https://doi.org/10.1090/memo/1410), *A Proof that Artificial Neural Networks Overcome the Curse of Dimensionality in the Numerical Approximation of Black–Scholes Partial Differential Equations*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*; [Yarotsky 2016](https://doi.org/10.48550/arxiv.1610.01145), *Error bounds for approximations with deep ReLU networks*; [Berner, Grohs, Kutyniok & Petersen 2022](https://doi.org/10.1017/9781009025096.002), *The Modern Mathematics of Deep Learning*


### Synchronous Parallelization of Artificial Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.Parallelization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/Parallelization.lean) · 62 public theorems · 14 definitions · 812 lines

This module formalizes block vector concatenation and splitting, block-diagonal matrices, and synchronous parallelization of equal-length artificial neural networks (both heterogeneous `n`-fold parallelization `ANN.parallelize`, binary parallelization `ANN.parallel₂`, and homogeneous-endpoint parallelization `ANN.parallelizeConstInOut`), together with their dimension invariants, positivity preservation, and realization theorems.

**Main declarations**

- Heterogeneous block vectors and block-diagonal matrices: `NeuralNetwork.sigmaConcatVec`, `NeuralNetwork.sigmaBlockVec`, `NeuralNetwork.sigmaBlockDiagMatrix`, `NeuralNetwork.mulVec_sigmaBlockDiagMatrix`.
- Homogeneous block vectors: `NeuralNetwork.concatVec`, `NeuralNetwork.blockVec`, `NeuralNetwork.blockVec_concatVec`, `NeuralNetwork.concatVec_blockVec`.
- Binary block-diagonal matrices: `NeuralNetwork.blockDiag₂Matrix`, `NeuralNetwork.mulVec_blockDiag₂Matrix`.
- Layer parallelization: `NeuralNetwork.AffineLayer.parallelize`, `NeuralNetwork.AffineLayer.eval_parallelize`, `NeuralNetwork.AffineLayer.parallel₂`, `NeuralNetwork.AffineLayer.eval_parallel₂`.
- Chain parallelization: `NeuralNetwork.ANNChain.parallelizeAux`, `NeuralNetwork.ANNChain.parallel₂`.
- Bundled ANN parallelization: `NeuralNetwork.ANN.parallelize`, `NeuralNetwork.ANN.inDim_parallelize`, `NeuralNetwork.ANN.outDim_parallelize`, `NeuralNetwork.ANN.length_parallelize`, `NeuralNetwork.ANN.dimAt_parallelize`, `NeuralNetwork.ANN.hasPosDims_parallelize`, `NeuralNetwork.ANN.realize_parallelize`, `NeuralNetwork.ANN.parallel₂`, `NeuralNetwork.ANN.realize_parallel₂`, `NeuralNetwork.ANN.parallelizeConstInOut`, `NeuralNetwork.ANN.inDim_parallelizeConstInOut`, `NeuralNetwork.ANN.outDim_parallelizeConstInOut`, `NeuralNetwork.ANN.length_parallelizeConstInOut`, `NeuralNetwork.ANN.dimAt_parallelizeConstInOut`, `NeuralNetwork.ANN.dimAt_parallelizeConstInOut_of_eq`, `NeuralNetwork.ANN.realize_parallelizeConstInOut`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Grohs, Hornung, Jentzen & von Wurstemberger 2023](https://doi.org/10.1090/memo/1410), *A Proof that Artificial Neural Networks Overcome the Curse of Dimensionality in the Numerical Approximation of Black–Scholes Partial Differential Equations*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*; [Berner, Grohs, Kutyniok & Petersen 2022](https://doi.org/10.1017/9781009025096.002), *The Modern Mathematics of Deep Learning*


### Parameter Jacobians and Reverse-Mode Backpropagation for `ANNChain`

`PaperLib.NumericalAnalysis.NeuralNetwork.ParameterBackprop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ParameterBackprop.lean) · 45 public theorems · 20 definitions · 1,167 lines

This module extends the canonical feedforward network carrier `NeuralNetwork.ANNChain` (`PaperLib.NumericalAnalysis.NeuralNetwork.Defs`) with flattened Euclidean parameter packing, vector-valued hidden activation schedules, explicit input and parameter Jacobian matrices via `CalculusMatrix.euclideanJacobianMat`, and reverse-mode parameter backpropagation.

**Main declarations**

- `NeuralNetwork.affineLayerOfParams`, `NeuralNetwork.affineLayerOfParams_packWeightBias`, `NeuralNetwork.affinePreAct`, `NeuralNetwork.affinePreAct_ofLp`: bijective identification between flattened Euclidean parameter vectors and `NeuralNetwork.AffineLayer`.
- `NeuralNetwork.oneLayerParamJacobian`, `NeuralNetwork.oneLayerParamFDerivCLM`, `NeuralNetwork.affineInputFDerivCLM`, `NeuralNetwork.hasFDerivAt_affinePreAct`, `NeuralNetwork.differentiableAt_affinePreAct`, `NeuralNetwork.euclideanJacobianMat_affinePreAct`, `NeuralNetwork.gradient_oneLayer_loss`, `NeuralNetwork.hasFDerivAt_affineInput`, `NeuralNetwork.euclideanJacobianMat_affineInput`: single-layer parameter and input Jacobians and loss gradients.
- `NeuralNetwork.ANNChain.VectorActSchedule`, `NeuralNetwork.ANNChain.elemActSchedule`, `NeuralNetwork.ANNChain.paramBlockDim`, `NeuralNetwork.ANNChain.paramBlockDim_eq_paramCount`, `NeuralNetwork.ANNChain.packParams`, `NeuralNetwork.ANNChain.headParams`, `NeuralNetwork.ANNChain.tailParams`, `NeuralNetwork.ANNChain.evalPreAct`, `NeuralNetwork.ANNChain.evalPreAct_elemActSchedule_eq_realize`: multi-layer parameter packing, forward pre-activation evaluation, and bridge to `ANNChain.realize`.
- `NeuralNetwork.ANNChain.DifferentiableAtInput`, `NeuralNetwork.ANNChain.inputJacobian`, `NeuralNetwork.ANNChain.paramJacobian`, `NeuralNetwork.ANNChain.adjointAtOutput`, `NeuralNetwork.ANNChain.backpropParamGrad`, `NeuralNetwork.ANNChain.inputJacobian_eq_euclideanJacobianMat`, `NeuralNetwork.ANNChain.paramJacobian_eq_euclideanJacobianMat`, `NeuralNetwork.ANNChain.adjointAtOutput_eq_inputJacobian_transpose_mulVec`, `NeuralNetwork.ANNChain.adjointAtOutput_eq_euclideanJacobianMat_transpose`, `NeuralNetwork.ANNChain.backpropParamGrad_eq_paramJacobian_transpose_mulVec`, `NeuralNetwork.ANNChain.backpropParamGrad_eq_gradient`: recursive input/parameter Jacobian factorizations and reverse-mode parameter gradient theorem.

**Sources**: [Griewank & Walther 2008](https://doi.org/10.1137/1.9780898717761), *Evaluating Derivatives*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Roberts, Yaida & Hanin 2022](https://doi.org/10.1017/9781009023405), *The Principles of Deep Learning Theory*; [Schmidhuber 2014](https://doi.org/10.1016/j.neunet.2014.09.003), *Deep learning in neural networks: An overview*


### Affine Layer Parameter Spaces, Hadamard Filtering, and Borel Regularity

`PaperLib.NumericalAnalysis.NeuralNetwork.ParameterSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ParameterSpace.lean) · 41 public theorems · 6 definitions · 444 lines

This module equips the canonical neural-network affine layer type `NeuralNetwork.AffineLayer m n` with its real vector space structure, coordinatewise Hadamard product, product Euclidean topology, continuous linear equivalence with `Matrix (Fin n) (Fin m) ℝ × (Fin n → ℝ)`, joint evaluation continuity, and second-countable Borel measurable space structure.

**Main declarations**

- `NeuralNetwork.AffineLayer.instZero`, `NeuralNetwork.AffineLayer.instAdd`, `NeuralNetwork.AffineLayer.instSub`, `NeuralNetwork.AffineLayer.instNeg`, `NeuralNetwork.AffineLayer.instSMulReal`, `NeuralNetwork.AffineLayer.instAddCommGroup`, `NeuralNetwork.AffineLayer.instModuleReal`: coordinatewise real vector space structure on `AffineLayer m n`.
- `NeuralNetwork.AffineLayer.hadamard`, `NeuralNetwork.AffineLayer.hadamard_eq_self_iff`: coordinatewise Hadamard multiplication `L₁ ⊙ L₂` and characterization of `{0, 1}`-valued idempotent filter layers.
- `NeuralNetwork.AffineLayer.equivProd`, `NeuralNetwork.AffineLayer.linearEquivProd`, `NeuralNetwork.AffineLayer.homeomorphProd`, `NeuralNetwork.AffineLayer.continuousLinearEquivProd`: canonical bijection, linear equivalence, homeomorphism, and continuous linear equivalence between `AffineLayer m n` and `Matrix (Fin n) (Fin m) ℝ × (Fin n → ℝ)`.
- `NeuralNetwork.AffineLayer.instTopologicalSpace`, `NeuralNetwork.AffineLayer.instT2Space`, `NeuralNetwork.AffineLayer.instSecondCountableTopology`, `NeuralNetwork.AffineLayer.instIsTopologicalAddGroup`, `NeuralNetwork.AffineLayer.instContinuousSMul`, `NeuralNetwork.AffineLayer.instMeasurableSpace`, `NeuralNetwork.AffineLayer.instBorelSpace`: Hausdorff second-countable topological vector space and Borel measurable space instances on `AffineLayer m n`, together with `continuous_hadamard` and `continuous_eval_uncurry`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Petersen, Raslan & Voigtlaender 2020](https://doi.org/10.1007/s10208-020-09461-0), *Topological Properties of the Set of Functions Generated by Neural Networks of Fixed Size*; [Berner, Grohs, Kutyniok & Petersen 2022](https://doi.org/10.1017/9781009025096.002), *The Modern Mathematics of Deep Learning*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*


### Parametric Linear Deep Neural Network Architectures and Empirical Risk

`PaperLib.NumericalAnalysis.NeuralNetwork.ParametricArchitecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ParametricArchitecture.lean) · 30 public theorems · 8 definitions · 500 lines

This module defines parametric feedforward linear-weight deep neural networks (`PaperLib.NeuralNetwork.ParametricLinearDNN`), where the parameter vector `θ : P` acts linearly on each layer's weight matrix while layerwise scalar activations `act` remain fixed. It develops the recursive forward state evaluation (`layerState`), full network realization (`realize`), suffix decomposition (`tail`), separate and joint continuity theorems (both for general topological parameter spaces with continuous weight maps and for finite-dimensional topological vector spaces), exact compilation into static `ANNChain` and `ANN` architectures, and empirical risk (`PaperLib.Optimization.dnnEmpiricalRisk`).

**Main definitions**

- `PaperLib.NeuralNetwork.ParametricLinearDNN`: parametric feedforward architecture with linear layer weight maps and coordinatewise scalar activations.
- `PaperLib.NeuralNetwork.ParametricLinearDNN.layerState`, `PaperLib.NeuralNetwork.ParametricLinearDNN.realize`, `PaperLib.NeuralNetwork.ParametricLinearDNN.tail`: forward layer states, end-to-end realization, and trailing sub-network.
- `PaperLib.NeuralNetwork.ParametricLinearDNN.toANNChain`, `PaperLib.NeuralNetwork.ParametricLinearDNN.toANN`: compilation of positive-depth parametric networks into static `ANNChain` and `ANN` objects.
- `PaperLib.Optimization.dnnEmpiricalRisk`: finite-sample empirical risk for parametric linear deep neural networks.

**Main results**

- `PaperLib.NeuralNetwork.ParametricLinearDNN.layerState_succ_eq_tail`, `PaperLib.NeuralNetwork.ParametricLinearDNN.realize_eq_tail`: suffix shift identities.
- `PaperLib.NeuralNetwork.ParametricLinearDNN.continuous_layerState`, `PaperLib.NeuralNetwork.ParametricLinearDNN.continuous_realize`, `PaperLib.NeuralNetwork.ParametricLinearDNN.continuous_layerState_joint_of_continuous`, `PaperLib.NeuralNetwork.ParametricLinearDNN.continuous_eval_joint_of_continuous`, `PaperLib.NeuralNetwork.ParametricLinearDNN.continuous_eval_joint`: separate and joint continuity of forward evaluation.
- `PaperLib.NeuralNetwork.ParametricLinearDNN.length_toANNChain`, `PaperLib.NeuralNetwork.ParametricLinearDNN.dims_toANNChain`, `PaperLib.NeuralNetwork.ParametricLinearDNN.realize_toANNChain`, `PaperLib.NeuralNetwork.ParametricLinearDNN.length_toANN`, `PaperLib.NeuralNetwork.ParametricLinearDNN.dims_toANN`, `PaperLib.NeuralNetwork.ParametricLinearDNN.realizeAt_toANN`: exact realization bridge to static neural network chains.
- `PaperLib.Optimization.dnnEmpiricalRisk_nonneg`, `PaperLib.Optimization.continuous_dnnEmpiricalRisk_of_continuous`, `PaperLib.Optimization.continuous_dnnEmpiricalRisk`: nonnegativity and continuity of empirical risk.

**Sources**: [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Ripley 1996](https://doi.org/10.1017/cbo9780511812651), *Pattern Recognition and Neural Networks*; [Roberts, Yaida & Hanin 2022](https://doi.org/10.1017/9781009023405), *The Principles of Deep Learning Theory*; [Petersen, Raslan & Voigtlaender 2020](https://doi.org/10.1007/s10208-020-09461-0), *Topological Properties of the Set of Functions Generated by Neural Networks of Fixed Size*; [Berner, Grohs, Kutyniok & Petersen 2022](https://doi.org/10.1017/9781009025096.002), *The Modern Mathematics of Deep Learning*; [Grohs, Hornung, Jentzen & von Wurstemberger 2023](https://doi.org/10.1090/memo/1410), *A Proof that Artificial Neural Networks Overcome the Curse of Dimensionality in the Numerical Approximation of Black–Scholes Partial Differential Equations*


### Parameter-Space Calculus and Levenberg–Marquardt Training for Sigmoid Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.ParametricSigmoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ParametricSigmoid.lean) · 45 public theorems · 14 definitions · 780 lines

Flags: 1 formalization caveat

This module parameterizes univariate single-hidden-layer feedforward neural networks (`NeuralNetwork.ANN.singleHiddenLayer1D`) of arbitrary hidden width `N : ℕ` by flat Euclidean parameter vectors `θ : EuclideanSpace ℝ (Fin (3 * N + 1))`, develops parameter-space smoothness (`ContDiff`) and Fréchet calculus for `Real.sigmoid`-activated realizations and empirical residuals, proves local strict Mean Squared Error (MSE) descent along Levenberg–Marquardt backpropagation steps, establishes empirical universal approximation with arbitrarily small MSE, and defines the zero-variance-guarded sample Pearson correlation coefficient `samplePearsonR`. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.NeuralNetwork.paramHiddenWeight`, `PaperLib.NeuralNetwork.paramHiddenBias`, `PaperLib.NeuralNetwork.paramReadoutWeight`, `PaperLib.NeuralNetwork.paramReadoutBias`, `PaperLib.NeuralNetwork.paramsOfSingleHiddenLayer1D`: flat coordinate extraction and packing between `(w₁, b₁, w₂, b₂)` and `EuclideanSpace ℝ (Fin (3 * N + 1))`.
- `PaperLib.NeuralNetwork.ANN.singleHiddenLayer1DOfParams`: parameterized `1D → 1D` single-hidden-layer `NeuralNetwork.ANN` network associated with `θ`.
- `PaperLib.NeuralNetwork.singleHiddenLayer1DGrad`, `PaperLib.NeuralNetwork.singleHiddenLayer1DJacobian`, `PaperLib.NeuralNetwork.singleHiddenLayer1DResidual`: parameter-space gradient vector, empirical residual Jacobian matrix, and empirical residual vector for `Real.sigmoid` networks.
- `PaperLib.NeuralNetwork.samplePearsonR`: zero-variance-guarded sample Pearson correlation coefficient.

**Main results**

- `PaperLib.NeuralNetwork.paramsOfSingleHiddenLayer1D_self`, `PaperLib.NeuralNetwork.ANN.singleHiddenLayer1DOfParams_paramsOfSingleHiddenLayer1D`, `PaperLib.NeuralNetwork.ANN.realize_singleHiddenLayer1DOfParams`: round-trip coordinate identities and network evaluation formula.
- `PaperLib.NeuralNetwork.contDiff_realize_singleHiddenLayer1DOfParams`, `PaperLib.NeuralNetwork.hasFDerivAt_realize_singleHiddenLayer1DOfParams`, `PaperLib.NeuralNetwork.hasGradientAt_realize_singleHiddenLayer1DOfParams`, `PaperLib.NeuralNetwork.hasFDerivAt_singleHiddenLayer1DResidual`, `PaperLib.NeuralNetwork.contDiff_singleHiddenLayer1DResidual`: `C^m` parameter regularity and exact Fréchet derivatives / gradients of network realizations and residuals.
- `PaperLib.NeuralNetwork.transpose_singleHiddenLayer1DJacobian_mulVec_eq`, `PaperLib.NeuralNetwork.hasGradientAt_half_norm_sq_singleHiddenLayer1DResidual`, `PaperLib.NeuralNetwork.mse_lmStep_lt_singleHiddenLayer1D`: backpropagation normal-gradient identity and local strict empirical MSE decrease along Levenberg–Marquardt steps.
- `PaperLib.NeuralNetwork.exists_singleHiddenLayer1DOfParams_mse_lt`: empirical universal approximation in flat parameter space with uniform error `< ε` and empirical MSE `< ε ^ 2`.
- `PaperLib.NeuralNetwork.samplePearsonR_eq_empiricalCorrelation`, `PaperLib.NeuralNetwork.samplePearsonR_comm`, `PaperLib.NeuralNetwork.abs_samplePearsonR_le_one`, `PaperLib.NeuralNetwork.samplePearsonR_self_eq_one`, `PaperLib.NeuralNetwork.samplePearsonR_self_eq_one_of_pos`: identification with `ProbabilityTheory.empiricalCorrelation`, symmetry, Cauchy–Schwarz bound, and unit self-correlation.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Marquardt 1963](https://doi.org/10.1137/0111030), *An Algorithm for Least-Squares Estimation of Nonlinear Parameters*; [Levenberg 1944](https://doi.org/10.1090/qam/10666), *A method for the solution of certain non-linear problems in least squares*; [Cybenko 1989](https://doi.org/10.1007/bf02551274), *Approximation by superpositions of a sigmoidal function*


### Physics-Informed Neural Networks: Smoothness, Collocation Losses, and Discrete Error Metrics

`PaperLib.NumericalAnalysis.NeuralNetwork.PhysicsInformed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/PhysicsInformed.lean) · 75 public theorems · 13 definitions · 823 lines

Flags: 5 formalization caveats

This module develops foundational mathematical infrastructure for physics-informed neural networks (PINNs) and multi-output discrete error evaluation:

1. **Smoothness (`ContDiff`) of feedforward realizations**: if a scalar activation `a : ℝ → ℝ` satisfies `ContDiff ℝ n a` for any `n : WithTop ℕ∞`, then `multidimAct a`, every `AffineLayer.eval`, `ANNChain.realize`, `ANN.realize`, `ANN.realizeAt`, `ANN.realizeEuclidVec`, and `ANN.realizeEuclidScalar` are `ContDiff ℝ n`. Specialized smoothness (`ContDiff ℝ ⊤`) is also established for `Real.tanh`-activated networks.
2. **Physics residuals and weighted PINN collocation losses**: for a differential or operator equation `D u = f` with boundary/initial trace operator `B_op u = φ` and optional observational data `(obs_x, obs_u)`, we define `physicsResidual`, `physicsLoss`, `boundaryLoss`, `dirichletBoundaryLoss`, `dataLoss`, `pinnLoss`, and `pinnDataLoss`, together with their nonnegativity, exact-zero characterizations on nonempty finite collocation grids (and explicit empty-grid degeneration lemmas), global optimality (`IsMinOn`) of exact solutions, Euclidean coordinate norm-squared expansion for multi-component ODE/PDE systems, and network-realization evaluation lemmas.
3. **Discrete MAE, MaxAE, and multi-output overall RMSE**: complementing `NumericalAnalysis.rootMeanSquareError`, we define `meanAbsError` (MAE), `maxAbsError` (MaxAE), and `overallRootMeanSquareError` (multi-coordinate RMSE), proving their metric axioms, the sharp inequality chain `meanAbsError ≤ rootMeanSquareError ≤ maxAbsError` on nonempty finite grids, the coordinate-squared-mean decomposition and double-sum formula for `overallRootMeanSquareError`, and nontrivial positive and negative witnesses.

**Main declarations**

- **Smoothness of feedforward networks**: `NeuralNetwork.contDiff_castVec`, `NeuralNetwork.contDiff_multidimAct`, `NeuralNetwork.AffineLayer.contDiff_eval`, `NeuralNetwork.ANNChain.contDiff_realize`, `NeuralNetwork.ANN.contDiff_realize`, `NeuralNetwork.ANN.contDiff_realizeAt`, `NeuralNetwork.ANN.contDiff_realizeEuclidVec`, `NeuralNetwork.ANN.contDiff_realizeEuclidScalar`, `NeuralNetwork.contDiff_tanh`, `NeuralNetwork.ANN.contDiff_realize_tanh`, `NeuralNetwork.ANN.contDiff_realizeEuclidVec_tanh`, `NeuralNetwork.ANN.contDiff_realizeEuclidScalar_tanh`.
- **Physics residuals and PINN loss functionals**: `NeuralNetwork.physicsResidual`, `NeuralNetwork.physicsResidual_eq_zero_iff`, `NeuralNetwork.physicsResidual_eq_zero_on_iff`, `NeuralNetwork.physicsLoss`, `NeuralNetwork.boundaryLoss`, `NeuralNetwork.dirichletBoundaryLoss`, `NeuralNetwork.dataLoss`, `NeuralNetwork.pinnLoss`, `NeuralNetwork.pinnDataLoss`, `NeuralNetwork.physicsLoss_nonneg`, `NeuralNetwork.boundaryLoss_nonneg`, `NeuralNetwork.dirichletBoundaryLoss_nonneg`, `NeuralNetwork.dataLoss_nonneg`, `NeuralNetwork.pinnLoss_nonneg`, `NeuralNetwork.pinnDataLoss_nonneg`, `NeuralNetwork.physicsLoss_eq_zero_of_isEmpty`, `NeuralNetwork.physicsLoss_eq_zero_iff`, `NeuralNetwork.boundaryLoss_eq_zero_iff`, `NeuralNetwork.dirichletBoundaryLoss_eq_zero_iff`, `NeuralNetwork.dataLoss_eq_zero_iff`, `NeuralNetwork.pinnLoss_eq_zero_iff`, `NeuralNetwork.pinnDataLoss_eq_zero_iff`, `NeuralNetwork.isMinOn_pinnLoss_of_exact`, `NeuralNetwork.isMinOn_pinnDataLoss_of_exact`, `NeuralNetwork.physicsLoss_euclideanSpace_eq`, `NeuralNetwork.boundaryLoss_euclideanSpace_eq`.
- **Discrete MAE, MaxAE, and multi-output overall RMSE**: `NeuralNetwork.meanAbsError`, `NeuralNetwork.maxAbsError`, `NeuralNetwork.overallRootMeanSquareError`, `NeuralNetwork.meanAbsError_le_rootMeanSquareError`, `NeuralNetwork.rootMeanSquareError_le_maxAbsError`, `NeuralNetwork.overallRootMeanSquareError_sq_eq_mean_sq`, `NeuralNetwork.overallRootMeanSquareError_eq_sqrt_double_sum`, `NeuralNetwork.overallRootMeanSquareError_triangle`.
- **Non-vacuity and sharpness witnesses**: `NeuralNetwork.exists_exact_and_nonexact_pinnLoss`, `NeuralNetwork.exists_strict_error_chain_finTwo`, `NeuralNetwork.exists_tight_error_chain_finTwo`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Raissi, Perdikaris & Karniadakis 2018](https://doi.org/10.1016/j.jcp.2018.10.045), *Physics-informed neural networks: A deep learning framework for solving forward and inverse problems involving nonlinear partial differential equations*; [Cuomo, Di Cola, Giampaolo et al. 2022](https://doi.org/10.1007/s10915-022-01939-z), *Scientific Machine Learning Through Physics–Informed Neural Networks: Where we are and What’s Next*


### Pinkus Universal Approximation Theorem for Single-Hidden-Layer Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.PinkusUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/PinkusUniversal.lean) · 16 public theorems · 9 definitions · 1,371 lines

This module formalizes Pinkus's universal approximation theorem (Pinkus, *Acta Numerica* 8 (1999), 143–195, Theorem 3.1) showing that single-hidden-layer feedforward neural networks with an arbitrary continuous non-polynomial activation function `σ : ℝ → ℝ` are uniformly dense in continuous functions on compact sets in one dimension, in arbitrary finite-dimensional Euclidean spaces, and for vector-valued mappings.

**Main declarations**

- **Canonical vector single-hidden-layer networks and Hadamard products (`namespace NeuralNetwork`)**: `NeuralNetwork.ANN.singleHiddenLayerVec`, `NeuralNetwork.ANN.singleHiddenLayerVec_def`, `NeuralNetwork.ANN.inDim_singleHiddenLayerVec`, `NeuralNetwork.ANN.outDim_singleHiddenLayerVec`, `NeuralNetwork.ANN.length_singleHiddenLayerVec`, `NeuralNetwork.ANN.dims_singleHiddenLayerVec`, `NeuralNetwork.ANN.realize_singleHiddenLayerVec`, `NeuralNetwork.ANN.realize_singleHiddenLayerVec_apply`, `NeuralNetwork.hadamardVec`, `NeuralNetwork.hadamardVec_def`, `NeuralNetwork.hadamardVec_apply`.
- **Pinkus universal approximation theorems (`namespace NeuralNetwork`)**: `NeuralNetwork.exists_singleHiddenLayer1D_approx_Icc`, `NeuralNetwork.exists_singleHiddenLayer_approx_compact`, `NeuralNetwork.exists_singleHiddenLayerVec_approx_compact`, `NeuralNetwork.exists_hadamardSumVec_approx_compact`.
- **Polynomial activation sharpness witness (`namespace NeuralNetwork`)**: `NeuralNetwork.not_exists_singleHiddenLayer1D_poly_approx_Icc`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*; [Leshno, Lin, Pinkus & Schocken 1993](https://doi.org/10.1016/s0893-6080(05)80131-5), *Multilayer feedforward networks with a nonpolynomial activation function can approximate any function*


### Pseudo-Dimension and Threshold-Pattern Bounds for ReLU Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.PseudoDimension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/PseudoDimension.lean) · 29 public theorems · 6 definitions · 892 lines

This module establishes the piecewise-polynomial parameter-space partition for feedforward ReLU artificial neural networks (`NeuralNetwork.ANN` with activation `NeuralNetwork.relu`) and proves **Bartlett, Harvey, Liaw, and Mehrabian (2019), Theorem 6**: any scalar-output ReLU neural network architecture with `S ≥ 2` total parameters and depth `L ≥ 1` has Pollard pseudo-dimension (`ProbabilityTheory.HasPseudoDimLe`) at most `O(S * L * log S)` (with explicit universal constant `24`).

**Main declarations**

- `NeuralNetwork.AffineLayer.ofParams`, `NeuralNetwork.AffineLayer.ofParams_surjective`, `NeuralNetwork.ANNChain.ofParams`, `NeuralNetwork.ANNChain.exists_ofParams_eq_of_dims_eq`: explicit coordinate parameterization `Fin Φ₀.paramCount → ℝ` surjective onto all networks sharing a given architecture tuple `dims`.
- `NeuralNetwork.reluArchClass`, `NeuralNetwork.mem_reluArchClass_iff`, `NeuralNetwork.reluEuclidArchClass`, `NeuralNetwork.mem_reluEuclidArchClass_iff`: scalar function classes on `Fin z → ℝ` and `EuclideanSpace ℝ (Fin z)` realized by ReLU networks of fixed architecture `dims`.
- `NeuralNetwork.thresholdPatterns`, `NeuralNetwork.mem_thresholdPatterns_iff`, `NeuralNetwork.pseudoShatters_iff_card_thresholdPatterns_eq`: realized strict threshold sign patterns `fun r ↦ decide (y r < f (x r))` and their exact equivalence with `ProbabilityTheory.PseudoShatters`.
- `NeuralNetwork.ANN.card_thresholdPatterns_reluArchClass_le_prod`, `NeuralNetwork.ANN.card_thresholdPatterns_reluArchClass_le_pow`: layer-by-layer piecewise-polynomial threshold-pattern bounds via `MvPolynomial.signPatterns`.
- `NeuralNetwork.ANN.pseudoShatters_reluArchClass_le`, `NeuralNetwork.ANN.pseudoShatters_reluEuclidArchClass_le`, `NeuralNetwork.ANN.hasPseudoDimLe_reluArchClass`, `NeuralNetwork.ANN.hasPseudoDimLe_reluEuclidArchClass`: **Bartlett–Harvey–Liaw–Mehrabian (2019), Theorem 6** (`(m : ℝ) ≤ 24 * S * L * Real.log S`) on both coordinate and Euclidean input spaces, valid unconditionally across all architectures with `2 ≤ Φ₀.paramCount` (including degenerate zero-width hidden or input layers).
- `NeuralNetwork.exists_pseudoShatters_reluArchClass_two`, `NeuralNetwork.not_pseudoShatters_reluArchClass_one_one_three`: nontrivial positive and negative pseudo-shattering witnesses for `reluArchClass 1 [1, 1]`.

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bartlett, Harvey, Liaw & Mehrabian 2017](https://doi.org/10.48550/arxiv.1703.02930), *Nearly-tight VC-dimension and pseudodimension bounds for piecewise linear neural networks*; [Montúfar, Pascanu, Cho & Bengio 2014](https://doi.org/10.48550/arxiv.1402.1869), *On the Number of Linear Regions of Deep Neural Networks*


### Ratio Neural Networks and Hard-Constraint Boundary Trial Functions

`PaperLib.NumericalAnalysis.NeuralNetwork.RatioNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RatioNet.lean) · 50 public theorems · 16 definitions · 772 lines

Flags: 2 formalization caveats

This module develops foundational theory for rational neural networks (`PaperLib.NeuralNetwork.RatioNet`) and Leibniz-annihilating boundary trial functions (`PaperLib.NeuralNetwork.boundaryTrial`) used in physics-informed differential equation solvers, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ratio Neural Networks (`PaperLib.NeuralNetwork.RatioNet`)**: multi-input, multi-output fractional networks whose `i`-th output coordinate is the ratio `y_i(x) = (∏_{r=1}^p L^{(1)}_r(x)_i) / (∏_{s=1}^q L^{(2)}_s(x)_i)` of products of affine layer outputs, together with parameter counts, dimension-transported and Euclidean realizations, 1D scalar specializations, `C^k` smoothness (`ContDiffAt` / `ContDiffOn`) on the open non-vanishing denominator locus, exact 1D split rational representability, and a sharp degree-2 irreducible quadratic representation obstruction (`x^2 + 1`).
2. **Hard-Constraint Boundary Trial Functions (`PaperLib.NeuralNetwork.boundaryMultiplier`, `PaperLib.NeuralNetwork.boundaryTrial`)**: boundary-vanishing polynomial multipliers `(x - a)^{M_a} (b - x)^{M_b}` and trial ansatzes `y^{trial}(x) = u(x) (x - a)^{M_a} (b - x)^{M_b} + g(x)`, with `C^k` smoothness transfer, general Leibniz-rule boundary derivative preservation for all derivative orders `k < M_a` at `a` and `k < M_b` at `b`, exact boundary-exponent failure formulas at `k = M_a` and `k = M_b`, and collocation zero-loss equivalence with `NeuralNetwork.physicsLoss`.

**Main definitions**

- **Ratio Neural Networks**: `PaperLib.NeuralNetwork.RatioNet`, `PaperLib.NeuralNetwork.RatioNet.paramCount`, `PaperLib.NeuralNetwork.RatioNet.HasPosDims`, `PaperLib.NeuralNetwork.RatioNet.numEval`, `PaperLib.NeuralNetwork.RatioNet.denEval`, `PaperLib.NeuralNetwork.RatioNet.eval`, `PaperLib.NeuralNetwork.RatioNet.evalAt`, `PaperLib.NeuralNetwork.RatioNet.evalEuclidVec`, `PaperLib.NeuralNetwork.RatioNet.evalEuclidScalar`, `PaperLib.NeuralNetwork.RatioNet.scalar1D`, `PaperLib.NeuralNetwork.RatioNet.evalScalar`, `PaperLib.NeuralNetwork.RatioNet.constant`, `PaperLib.NeuralNetwork.RatioNet.numPoly1D`, `PaperLib.NeuralNetwork.RatioNet.denPoly1D`.
- **Hard-Constraint Boundary Trial Functions**: `PaperLib.NeuralNetwork.boundaryMultiplier`, `PaperLib.NeuralNetwork.boundaryTrial`.

**Main results**

- **Smoothness and 1D rational expressivity**: `PaperLib.NeuralNetwork.RatioNet.denEval_ne_zero_iff`, `PaperLib.NeuralNetwork.RatioNet.contDiff_numEval`, `PaperLib.NeuralNetwork.RatioNet.contDiff_denEval`, `PaperLib.NeuralNetwork.RatioNet.contDiffAt_eval`, `PaperLib.NeuralNetwork.RatioNet.contDiffOn_eval`, `PaperLib.NeuralNetwork.RatioNet.contDiffAt_evalEuclidVec`, `PaperLib.NeuralNetwork.RatioNet.contDiffAt_evalEuclidScalar`, `PaperLib.NeuralNetwork.RatioNet.contDiffAt_evalScalar`, `PaperLib.NeuralNetwork.RatioNet.contDiffOn_evalScalar`, `PaperLib.NeuralNetwork.RatioNet.evalScalar_eq_scalar1D`, `PaperLib.NeuralNetwork.RatioNet.evalScalar_scalar1D_eq_poly`, `PaperLib.NeuralNetwork.RatioNet.exists_scalar1D_eq_rational_split`, `PaperLib.NeuralNetwork.RatioNet.not_exists_scalar1D_eq_one_add_sq`, `PaperLib.NeuralNetwork.RatioNet.not_exists_evalScalar_eq_one_add_sq`.
- **Boundary trial regularity and Leibniz derivative preservation**: `PaperLib.NeuralNetwork.contDiff_boundaryMultiplier`, `PaperLib.NeuralNetwork.contDiffAt_boundaryTrial`, `PaperLib.NeuralNetwork.contDiffOn_boundaryTrial`, `PaperLib.NeuralNetwork.contDiff_boundaryTrial`, `PaperLib.NeuralNetwork.iteratedDeriv_pow_sub_self`, `PaperLib.NeuralNetwork.iteratedDeriv_sub_pow_self`, `PaperLib.NeuralNetwork.iteratedDeriv_mul_pow_sub_eq_zero`, `PaperLib.NeuralNetwork.iteratedDeriv_mul_sub_pow_eq_zero`, `PaperLib.NeuralNetwork.iteratedDeriv_boundaryTrial_left`, `PaperLib.NeuralNetwork.iteratedDeriv_boundaryTrial_right`, `PaperLib.NeuralNetwork.iteratedDeriv_boundaryTrial_left_eq_at_exponent`, `PaperLib.NeuralNetwork.iteratedDeriv_boundaryTrial_left_ne_at_exponent`, `PaperLib.NeuralNetwork.iteratedDeriv_boundaryTrial_right_eq_at_exponent`, `PaperLib.NeuralNetwork.physicsLoss_boundaryTrial_eq_zero_iff`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Boullé, Nakatsukasa & Townsend 2020](https://doi.org/10.17863/cam.92936), *Rational neural networks*; [Telgarsky 2017](https://doi.org/10.48550/arxiv.1706.03301), *Neural networks and rational functions*


### Rational Activation Functions and Rational Neural Network Architectures

`PaperLib.NumericalAnalysis.NeuralNetwork.RationalActivation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RationalActivation.lean) · 266 public theorems · 78 definitions · 1,263 lines

Flags: 4 formalization caveats

This module formalizes univariate rational activation functions (`NeuralNetwork.RationalActivation`) and feedforward rational neural network layers, chains, and bundled architectures (`NeuralNetwork.RationalLayer`, `NeuralNetwork.RationalANNChain`, `NeuralNetwork.RationalANN`) under standard Lean axioms:

1. **Univariate rational activations (`NeuralNetwork.RationalActivation`)**: pairs of real polynomials `numPoly` (degree `≤ numDeg`) and `denPoly` (degree `≤ denDeg`) with evaluation `eval x = numPoly.eval x / denPoly.eval x`, non-vanishing predicate `PoleFreeOn`, parameter count `numDeg + denDeg + 2`, degree bound `max numDeg denDeg`, canonical instances (`ofPoly`, `recipSq`, `scaledRecipSq`, `universalCubeRecip`, `doubleAngle`, `idAct`, `sqAct`, `recipAct`, `powInvAct`), `C^∞` regularity (`contDiffOn_eval`), quotient derivatives (`hasDerivAt_eval`), and quantitative Lipschitz bounds on compact intervals (`exists_lipschitzOn_eval_Icc`).
2. **Sparse affine parameter counts and rational layers**: nonzero weight-and-bias counting (`NeuralNetwork.AffineLayer.nonzeroParamCount`, imported from `TanhApproximation`) bounded by dense parameter counts, together with `NeuralNetwork.RationalLayer`, shared-activation layers, affine precomposition `prependAffine`, dimension transport `cast`, and `ContDiffAt` regularity.
3. **Rational chains and bundled networks (`NeuralNetwork.RationalANNChain`, `NeuralNetwork.RationalANN`)**: nonempty chains terminating in an output `AffineLayer`, structural invariants (`length`, `hiddenLength`, `dims`, `hiddenDim`, `dimAt`, `maxHiddenWidth`, `maxNumDeg`, `maxDenDeg`, `maxActDeg`, `affineParamCount`, `actParamCount`, `paramCount`, `nonzeroAffineParamCount`, `nonzeroParamCount`, `HasPosDims`), forward non-vanishing (`WellDefinedAt`, `WellDefinedOn`), `C^∞` smoothness (`contDiffOn_realize`), affine constructors (`single`, `affine`, `scalarAffine`), and conversion `ofANN` from `ANN`s.

**Main declarations**

- **Univariate rational activations**: `NeuralNetwork.RationalActivation`, `NeuralNetwork.RationalActivation.numPoly`, `NeuralNetwork.RationalActivation.denPoly`, `NeuralNetwork.RationalActivation.eval`, `NeuralNetwork.RationalActivation.PoleFreeOn`, `NeuralNetwork.RationalActivation.paramCount`, `NeuralNetwork.RationalActivation.degreeBound`, `NeuralNetwork.RationalActivation.ofPoly`, `NeuralNetwork.RationalActivation.recipSq`, `NeuralNetwork.RationalActivation.scaledRecipSq`, `NeuralNetwork.RationalActivation.universalCubeRecip`, `NeuralNetwork.RationalActivation.doubleAngle`, `NeuralNetwork.RationalActivation.idAct`, `NeuralNetwork.RationalActivation.sqAct`, `NeuralNetwork.RationalActivation.recipAct`, `NeuralNetwork.RationalActivation.powInvAct`, `NeuralNetwork.RationalActivation.contDiffAt_eval`, `NeuralNetwork.RationalActivation.contDiffOn_eval`, `NeuralNetwork.RationalActivation.derivEval`, `NeuralNetwork.RationalActivation.hasDerivAt_eval`, `NeuralNetwork.RationalActivation.lipschitzOnWith_eval_Icc_of_le`, `NeuralNetwork.RationalActivation.exists_lipschitzOn_eval_Icc`.
- **Rational layers, chains, and bundled networks**: `NeuralNetwork.AffineLayer.nonzeroParamCount_one_zero`, `NeuralNetwork.RationalLayer`, `NeuralNetwork.RationalLayer.shared`, `NeuralNetwork.RationalLayer.eval`, `NeuralNetwork.RationalLayer.WellDefinedAt`, `NeuralNetwork.RationalLayer.paramCount`, `NeuralNetwork.RationalLayer.nonzeroParamCount`, `NeuralNetwork.RationalLayer.prependAffine`, `NeuralNetwork.RationalANNChain`, `NeuralNetwork.RationalANN`, `NeuralNetwork.RationalANN.single`, `NeuralNetwork.RationalANN.affine`, `NeuralNetwork.RationalANN.scalarAffine`, `NeuralNetwork.RationalANN.nonzeroParamCount`, `NeuralNetwork.RationalANN.nonzeroParamCount_le_paramCount`, `NeuralNetwork.RationalANN.WellDefinedOn`, `NeuralNetwork.RationalANN.realize`, `NeuralNetwork.RationalANN.realizeAt`, `NeuralNetwork.RationalANN.realizeScalar`, `NeuralNetwork.RationalANN.contDiffOn_realize`, `NeuralNetwork.RationalANN.ofANN`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Boullé, Nakatsukasa & Townsend 2020](https://doi.org/10.17863/cam.92936), *Rational neural networks*; [Telgarsky 2017](https://doi.org/10.48550/arxiv.1706.03301), *Neural networks and rational functions*


### Serial Composition, Depth Extension, and Arithmetic Gadgets for Rational Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.RationalComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RationalComposition.lean) · 96 public theorems · 11 definitions · 769 lines

Flags: 1 formalization caveat

Serial composition (`comp`), output identity depth padding (`extendDepth`), and exact scalar arithmetic gadgets (`mulNet`, `divNet`) for `NeuralNetwork.RationalANNChain` and `NeuralNetwork.RationalANN` under standard Lean axioms:

1. **Serial composition**: `RationalANNChain.prependComp`, `RationalANNChain.comp`, `RationalANN.comp` with realization, forward well-definedness, width/degree invariants, exact affine splice identity (`affineParamCount_comp`), additive splice bounds (`paramCount_comp_le_add`, `nonzeroParamCount_comp_le_dimAt`), and positive-dimension multiplicative bounds (`paramCount_comp_le`).
2. **Depth extension**: `RationalANNChain.extendOne`, `RationalANNChain.extendDepth`, `RationalANN.extendDepth` with realization/well-definedness invariance and exact sparse and dense parameter increments.
3. **Arithmetic gadgets**: `RationalANN.mulNet` and `RationalANN.divNet` realizing exact multiplication and division with sharp degree and well-definedness invariants.

**Public declarations** (extracted from source; the module docstring lists none)

`prependComp`, `realize_prependComp`, `wellDefinedAt_prependComp`, `comp`, `length_comp`, `dimAt_comp`, `maxNumDeg_comp`, `maxDenDeg_comp`, `actParamCount_comp`, `realize_comp`, `wellDefinedAt_comp`, `extendOne`, `realize_extendOne`, `wellDefinedAt_extendOne`, `extendDepth`, `realize_extendDepth`, `wellDefinedAt_extendDepth`, `comp`, `length_comp`, `hiddenLength_comp`, `dimAt_comp`, `maxHiddenWidth_comp`, `maxNumDeg_comp`, `maxDenDeg_comp`, `maxActDeg_comp`, `hasPosDims_comp`, `actParamCount_comp`, `affineParamCount_comp`, `affineParamCount_comp_le_add`, `paramCount_comp_le_add`, `nonzeroAffineParamCount_comp_le_dimAt`, `nonzeroParamCount_comp_le_dimAt`, `affineParamCount_comp_le`, `paramCount_comp_le`, `realize_comp`, `wellDefinedAt_comp`, `wellDefinedOn_comp`, `extendDepth`, `realize_extendDepth`, `wellDefinedAt_extendDepth` …

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Boullé, Nakatsukasa & Townsend 2020](https://doi.org/10.17863/cam.92936), *Rational neural networks*; [Telgarsky 2017](https://doi.org/10.48550/arxiv.1706.03301), *Neural networks and rational functions*


### Univariate Polynomial Representation and Degree Bounds for Rational Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.RationalDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RationalDegree.lean) · 27 public theorems · 11 definitions · 651 lines

Common-denominator polynomial representations, exponential sparse and dense degree bounds, and separating depth and pole-locus witnesses for `NeuralNetwork.RationalANNChain` and `NeuralNetwork.RationalANN` under standard Lean axioms:

1. **Degree bounds**: `RationalANNChain.degreeBound` and `RationalANN.degreeBound`, bounded exponentially in activation, sparse nonzero, affine, and total dense parameter counts (`degreeBound_le_two_mul_pow_actParamCount`, `degreeBound_le_two_mul_pow_nonzeroParamCount`, `degreeBound_le_two_mul_pow_affineParamCount`, `degreeBound_le_two_mul_pow_paramCount`).
2. **Common-denominator polynomial representation**: `homogPoly`, `polyRepLayer`, `polyRepChain`, `numPoly1D`, `denPoly1D`, exact scalar quotient representation `realizeScalar_eq_div`, denominator non-vanishing `denPoly1D_ne_zero_of_wellDefinedOn`, and sharp degree bounds `natDegree_numPoly1D_le` and `natDegree_denPoly1D_le`.
3. **Separating witnesses**: `witnessRationalANN`, `exists_nontrivial_rationalANN_wellDefinedOn_univ`, `not_exists_hiddenLength_zero_eq_recipSq_Icc`, `exists_hiddenLength_one_eq_recipSq`, and `exists_not_realizeScalar_eq_div_at_pole`.

**Public declarations** (extracted from source; the module docstring lists none)

`degreeBound`, `homogPoly`, `polyRepLayer`, `polyRepChain`, `numPoly1D`, `denPoly1D`, `realizeScalar_eq_div`, `denPoly1D_ne_zero_of_wellDefinedOn`, `natDegree_numPoly1D_le`, `natDegree_denPoly1D_le`, `degreeBound_le_two_mul_pow_actParamCount`, `degreeBound_le_two_mul_pow_nonzeroParamCount`, `degreeBound_le_two_mul_pow_paramCount`, `degreeBound`, `numPoly1D`, `denPoly1D`, `realizeScalar_eq_div`, `denPoly1D_ne_zero_of_wellDefinedOn`, `natDegree_numPoly1D_le`, `natDegree_denPoly1D_le`, `degreeBound_le_two_mul_pow_actParamCount`, `degreeBound_le_two_mul_pow_nonzeroParamCount`, `degreeBound_le_two_mul_pow_affineParamCount`, `degreeBound_le_two_mul_pow_paramCount`, `witnessRationalANN`, `exists_nontrivial_rationalANN_wellDefinedOn_univ`, `not_exists_hiddenLength_zero_eq_recipSq_Icc`, `exists_hiddenLength_one_eq_recipSq`, `exists_not_realizeScalar_eq_div_at_pole`

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Telgarsky 2017](https://doi.org/10.48550/arxiv.1706.03301), *Neural networks and rational functions*; [Boullé, Nakatsukasa & Townsend 2020](https://doi.org/10.17863/cam.92936), *Rational neural networks*; [Newman 1964](https://doi.org/10.1307/mmj/1028999029), *Rational approximation to |x|*


### Rational-Weight ReLU Multilayer Perceptrons

`PaperLib.NumericalAnalysis.NeuralNetwork.RationalMLP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RationalMLP.lean) · 79 public theorems · 25 definitions · 652 lines

This module develops exact rational-arithmetic feedforward ReLU multilayer perceptrons extending the canonical real neural network hierarchy (`NeuralNetwork.AffineLayer`, `NeuralNetwork.ANNChain`, `NeuralNetwork.ANN`, and `NeuralNetwork.relu`). It provides rational ReLU activation, threshold step functions, rational affine layers, layer chains, bundled rational ReLU MLPs, faithful embeddings into real `ANN` objects preserving evaluation and structural invariants, and a concrete 2-layer XOR witness. All results are proved under standard Lean axioms.

**Main declarations**

- `NeuralNetwork.ratRelu`, `NeuralNetwork.ratRelu_nonneg`, `NeuralNetwork.ratRelu_of_nonneg`, `NeuralNetwork.ratRelu_of_nonpos`, `NeuralNetwork.ratCast_ratRelu`: exact rational ReLU activation `max 0 x` and its compatibility with `NeuralNetwork.relu` under the rational-to-real cast.
- `NeuralNetwork.thresholdStep`, `NeuralNetwork.thresholdStepBool`: rational nonnegative threshold functions outputting `Fin 2` and `Bool` respectively, with equivalence characterizations.
- `NeuralNetwork.RatAffineLayer`, `NeuralNetwork.RatAffineLayer.eval`, `NeuralNetwork.RatAffineLayer.paramCount`, `NeuralNetwork.RatAffineLayer.toAffineLayer`, `NeuralNetwork.RatAffineLayer.eval_toAffineLayer`: rational affine layers and their exact cast to `NeuralNetwork.AffineLayer`.
- `NeuralNetwork.RatANNChain`, `NeuralNetwork.RatANNChain.length`, `NeuralNetwork.RatANNChain.hiddenLength`, `NeuralNetwork.RatANNChain.dims`, `NeuralNetwork.RatANNChain.paramCount`, `NeuralNetwork.RatANNChain.realize`, `NeuralNetwork.RatANNChain.toANNChain`, `NeuralNetwork.RatANNChain.realize_toANNChain`: nonempty chains of rational affine layers with hidden ReLU activations and faithful embedding into `NeuralNetwork.ANNChain`.
- `NeuralNetwork.RatReLUMLP`, `NeuralNetwork.RatReLUMLP.eval`, `NeuralNetwork.RatReLUMLP.length`, `NeuralNetwork.RatReLUMLP.hiddenLength`, `NeuralNetwork.RatReLUMLP.dims`, `NeuralNetwork.RatReLUMLP.paramCount`, `NeuralNetwork.RatReLUMLP.evalBinary`, `NeuralNetwork.RatReLUMLP.evalBinary_eq_true_iff`, `NeuralNetwork.RatReLUMLP.evalBinary_eq_false_iff`, `NeuralNetwork.RatReLUMLP.toANN`, `NeuralNetwork.RatReLUMLP.eval_toANN`: bundled rational ReLU multilayer perceptrons with binary threshold classification and exact embedding into `NeuralNetwork.ANN`.
- `NeuralNetwork.xorRatMLP`, `NeuralNetwork.xorRatMLP_length`, `NeuralNetwork.xorRatMLP_dims`, `NeuralNetwork.xorRatMLP_evalBinary`: concrete 2-layer `RatReLUMLP 2 1` computing Boolean XOR on all inputs in `Fin 2 → Bool`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Arora, Basu, Mianjy & Mukherjee 2016](https://doi.org/10.48550/arxiv.1611.01491), *Understanding Deep Neural Networks with Rectified Linear Units*; [Montúfar, Pascanu, Cho & Bengio 2014](https://doi.org/10.48550/arxiv.1402.1869), *On the Number of Linear Regions of Deep Neural Networks*


### Parallelization of Rational Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.RationalParallelization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RationalParallelization.lean) · 73 public theorems · 10 definitions · 721 lines

Block-diagonal synchronous parallelization for `NeuralNetwork.RationalLayer`, `NeuralNetwork.RationalANNChain`, and `NeuralNetwork.RationalANN`, together with exact sparse nonzero parameter additivity and quadratic dense parameter bounds under standard Lean axioms:

1. **Layer parallelization**: `RationalLayer.parallel₂` and `RationalLayer.parallelize` with evaluation, well-definedness, degree maxima, and sparse parameter additivity (building on the imported `AffineLayer.nonzeroParamCount_parallel₂` and `AffineLayer.nonzeroParamCount_parallelize`).
2. **Binary network parallelization**: `RationalANNChain.parallel₂` and `RationalANN.parallel₂` with realization, forward well-definedness, width/degree preservation, exact sparse parameter additivity (`nonzeroParamCount_parallel₂`), and quadratic dense parameter upper bound (`paramCount_parallel₂_le`).
3. **Finite-family synchronous parallelization**: `RationalANNChain.parallelize` and `RationalANN.parallelize` with blockwise realization (`realize_parallelize`), forward well-definedness (`wellDefinedOn_parallelize`), degree maxima, and exact sparse parameter sum (`nonzeroParamCount_parallelize`, `nonzeroParamCount_parallelize_le`).

**Public declarations** (extracted from source; the module docstring lists none)

`parallel₂`, `eval_parallel₂`, `wellDefinedAt_parallel₂`, `nonzeroParamCount_parallel₂`, `parallelize`, `eval_parallelize`, `wellDefinedAt_parallelize`, `nonzeroParamCount_parallelize`, `parallel₂`, `realize_parallel₂`, `wellDefinedAt_parallel₂`, `parallelize`, `realize_parallelize`, `wellDefinedAt_parallelize`, `parallel₂`, `maxHiddenWidth_parallel₂_le`, `maxNumDeg_parallel₂`, `maxDenDeg_parallel₂`, `maxActDeg_parallel₂`, `actParamCount_parallel₂`, `nonzeroAffineParamCount_parallel₂`, `nonzeroParamCount_parallel₂`, `hasPosDims_parallel₂`, `paramCount_parallel₂_le`, `realize_parallel₂`, `wellDefinedAt_parallel₂`, `wellDefinedOn_parallel₂`, `parallelize`, `maxHiddenWidth_parallelize_le`, `hasPosDims_parallelize`, `nonzeroAffineParamCount_parallelize`, `nonzeroParamCount_parallelize`, `nonzeroParamCount_parallelize_le`, `realize_parallelize`, `wellDefinedAt_parallelize`, `wellDefinedOn_parallelize`

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Boullé, Nakatsukasa & Townsend 2020](https://doi.org/10.17863/cam.92936), *Rational neural networks*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*


### Rectified Cubic Activation and Budgeted Feedforward Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.RectifiedCubic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RectifiedCubic.lean) · 38 public theorems · 12 definitions · 509 lines

This module defines the rectified cubic activation $\sigma(u) = \max(u, 0)^3$, proves its $C^2$ regularity and exact polynomial reconstruction identities, and defines budgeted feedforward neural networks built on canonical `NeuralNetwork.AffineLayer` layers with depth, width, entry magnitude, sparsity, and activation bounds together with smoothness inheritance, under standard Lean axioms.

**Main Definitions**

- `NeuralNetwork.rectifiedCubic`: the rectified cubic activation $u \mapsto \max(u, 0)^3$.
- `NeuralNetwork.AffineLayer.entryBound`, `NeuralNetwork.AffineLayer.contDiff`: uniform entry bound and analyticity (`ContDiff ℝ ⊤`) for canonical `NeuralNetwork.AffineLayer` layers.
- `NeuralNetwork.BudgetedNet`: feedforward network with explicit hidden-layer widths, hidden `AffineLayer` layers, linear scalar readout, recursive hidden-layer evaluation, and budget predicates.
- `NeuralNetwork.budgetedNNClass`: set of scalar functions realized by networks meeting a given architecture, entry-magnitude, sparsity, and activation budget.

**Main Results**

- `NeuralNetwork.contDiff_rectifiedCubic`: `rectifiedCubic` is twice continuously differentiable (`ContDiff ℝ 2`).
- `NeuralNetwork.cube_eq_rectifiedCubic_sub`, `NeuralNetwork.six_mul_eq_rectifiedCubic_comb`, `NeuralNetwork.six_mul_sq_eq_rectifiedCubic_comb`: exact representations of $u^3$, $6u$, and $6u^2$ as linear combinations of shifted rectified cubics.
- `NeuralNetwork.BudgetedNet.contDiff_eval`: every `BudgetedNet` inherits $C^n$ regularity from its hidden and last-hidden activations.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Li, Tang & Yu 2019](https://doi.org/10.4208/cicp.oa-2019-0168), *Better Approximations of High Dimensional Smooth Functions by Deep Neural Networks with Rectified Power Units*; [Siegel & Xu 2020](https://doi.org/10.1016/j.neunet.2020.05.019), *Approximation rates for neural networks with general activation functions*


### Rectified-Power Neural Networks: Smoothness, Complexity, and Covering Bounds

`PaperLib.NumericalAnalysis.NeuralNetwork.RectifiedPowerApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RectifiedPowerApprox.lean) · 42 public theorems · 9 definitions · 1,450 lines

Feedforward neural networks (`NeuralNetwork.ANN`) with rectified power ($B$-spline / RePU) activations $\sigma_p(x) = \max(x, 0)^p$ ($p \in \mathbb{N}$), building on `NeuralNetwork.reluPow`:

1. **Activation regularity (`reluPow`)**: $\sigma_p$ is globally $C^m$ for $m + 1 \le p$.
2. **Pseudo-dimension bounds (Bartlett–Harvey–Liaw–Mehrabian 2019, Theorem 7)**: $O(S L \log S + S L^2 \log(p + 1))$ for fixed architectures and architecture unions.
3. **Population $L^2(\mu)$ covering numbers from pseudo-dimension**: $\log \mathcal{N}(\varepsilon, \mathcal{F}, L^2(\mu)) \le C \, d \log(B\sqrt{\mu(\Omega)}/\varepsilon + 2)$ on every finite measure space.
4. **ReLU smoothness obstruction**: non-affine depth-2 `relu` networks fail $C^1$ and $C^{1,1}$.

**Main declarations**

- `NeuralNetwork.deriv_reluPow`, `NeuralNetwork.contDiff_reluPow`, `NeuralNetwork.ANN.contDiff_realizeEuclidScalar_reluPow`.
- `NeuralNetwork.reluPowArchClass`, `NeuralNetwork.reluPowEuclidArchClass`, `NeuralNetwork.boundedReluPowArchClass`, `NeuralNetwork.boundedReluPowEuclidClass`, `NeuralNetwork.maskedReluPowArchClass`, `NeuralNetwork.maskedReluPowEuclidClass`, `NeuralNetwork.ANN.hasPseudoDimLe_reluPowEuclidArchClass`, `NeuralNetwork.hasPseudoDimLe_boundedReluPowEuclidClass`, `NeuralNetwork.ANN.hasPseudoDimLe_maskedReluPowEuclidClass`.
- `NeuralNetwork.toLpSet`, `NeuralNetwork.dist_toLp_eq_l2Norm`, `NeuralNetwork.exists_finset_l2Norm_cover_of_hasPseudoDimLe`, `NeuralNetwork.coveringNumber_toLpSet_le_of_hasPseudoDimLe`.
- `NeuralNetwork.not_differentiableAt_relu_sub`, `NeuralNetwork.not_contDiffOn_one_relu_sub`, `NeuralNetwork.not_lipschitzOnWith_deriv_relu_sub`, `NeuralNetwork.exists_ann_relu_not_contDiffOn_one`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Li, Tang & Yu 2019](https://doi.org/10.4208/cicp.oa-2019-0168), *Better Approximations of High Dimensional Smooth Functions by Deep Neural Networks with Rectified Power Units*; [Siegel & Xu 2020](https://doi.org/10.1016/j.neunet.2020.05.019), *Approximation rates for neural networks with general activation functions*


### Sobolev-Ball Approximation on Boxes by Sparse Rectified-Power Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.RectifiedPowerSobolev` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RectifiedPowerSobolev.lean) · 15 public theorems · 14 definitions · 1,396 lines

Proves multivariate $W^{m,\infty}$ approximation on Euclidean boxes $\prod_{i=1}^d [a_i, b_i]$ by `NeuralNetwork.maskedReluPowEuclidClass` ($p \ge m + 1$) with uniform $W^{m,\infty}$ Sobolev regularity under standard Lean axioms, via affine shrink + mollification, local degree-$(m-1)$ Taylor--$B$-spline quasi-interpolation, and sparse $\sigma_p$-MLP realization.

**Main declarations**

- `NeuralNetwork.exists_contDiff_approx_memSobolevBall`, `NeuralNetwork.taylorMultiPoly`, `NeuralNetwork.taylorMultiPoly_def`, `NeuralNetwork.taylorMultiPoly_apply`, `NeuralNetwork.taylorMultiPoly_eq_sum_iteratedFDeriv`, `NeuralNetwork.euclidMultiIndexDeriv_taylorMultiPoly`, `NeuralNetwork.abs_euclidMultiIndexDeriv_sub_taylorMultiPoly_le`
- `NeuralNetwork.bsplineTaylorSieveBound`, `NeuralNetwork.bsplineTaylorSieveBound_def`, `NeuralNetwork.bsplineTaylorSieveBound_apply`, `NeuralNetwork.bsplineTaylorSieveBound_nonneg`, `NeuralNetwork.bsplineTaylorApproxErrorBound`, `NeuralNetwork.bsplineTaylorApproxErrorBound_def`, `NeuralNetwork.bsplineTaylorApproxErrorBound_apply`, `NeuralNetwork.bsplineTaylorApproxErrorBound_pos`
- `NeuralNetwork.exists_maskedReluPowEuclid_memSobolevBall_approx`, `NeuralNetwork.exists_maskedReluPowEuclid_memSobolevBall_approx_of_continuousOn`, `NeuralNetwork.exists_maskedReluPowEuclid_memSobolevBall_approx_unit`

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Li, Tang & Yu 2019](https://doi.org/10.4208/cicp.oa-2019-0168), *Better Approximations of High Dimensional Smooth Functions by Deep Neural Networks with Rectified Power Units*; [Gühring, Kutyniok & Petersen 2019](https://doi.org/10.1142/s0219530519410021), *Error bounds for approximations with deep ReLU neural networks in Ws,p norms*


### Multivariate Cardinal B-Splines and Sparse Rectified-Power Spline-Taylor Circuits

`PaperLib.NumericalAnalysis.NeuralNetwork.RectifiedPowerSpline` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RectifiedPowerSpline.lean) · 38 public theorems · 69 definitions · 1,464 lines

Constructs univariate cardinal $B$-splines of order $p$, exact forward-difference arithmetic for $\sigma_p(x) = \max(x, 0)^p$ ($p \ge 2$), universal sparse-masked architectures (`SparseChainMask`), and the multivariate cardinal $B$-spline + Taylor polynomial realization circuit on `NeuralNetwork.maskedReluPowEuclidClass`, strictly under standard Lean axioms.

**Main declarations**

- Cardinal $B$-splines: `NeuralNetwork.cardinalBSpline`, support/partition/smoothness/bound lemmas (`cardinalBSpline_eq_zero_of_nonpos`, `cardinalBSpline_eq_zero_of_ge`, `sum_cardinalBSpline_eq_one`, `contDiff_cardinalBSpline`, `abs_iteratedDeriv_cardinalBSpline_le`, `card_active_bspline_indices_le`).
- Forward-difference $\sigma_p$ arithmetic: `fdLinearCoeff`, `fdLinearConst`, `reluPow_fdLinear_eq`, `fdQuadCoeff`, `fdQuadConst`, `reluPow_fdQuad_eq`, `fdMulCoeff`, `mul_eq_fd_reluPow`.
- Sparse masks & $B$-spline–Taylor circuit: `SparseLayerMask`, `SparseChainMask`, `bsplineTaylorTemplate`, `bsplineTaylorActiveCount`, `bsplineTaylorSlot`, `exists_maskedReluPowEuclid_eq_bsplineTaylorSum`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Li, Tang & Yu 2019](https://doi.org/10.4208/cicp.oa-2019-0168), *Better Approximations of High Dimensional Smooth Functions by Deep Neural Networks with Rectified Power Units*; [Siegel & Xu 2020](https://doi.org/10.1016/j.neunet.2020.05.019), *Approximation rates for neural networks with general activation functions*


### LSTM Cells, Bidirectional Sequence Unrolling, and Inverted Dropout

`PaperLib.NumericalAnalysis.NeuralNetwork.Recurrent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/Recurrent.lean) · 94 public theorems · 24 definitions · 1,101 lines

Flags: 2 formalization caveats

This module develops foundational recurrent neural network and regularization infrastructure in the `NeuralNetwork` namespace:

1. **LSTM gates and cells**: `NeuralNetwork.LstmGate` (parameterized by input weight, recurrent weight, and bias with `LstmGate.paramCount`, `LstmGate.preact`, and `LstmGate.eval`) and `NeuralNetwork.LstmCell` (bundling input, forget, candidate-cell, and output gates with `LstmCell.paramCount`, `LstmCell.stepCell`, `LstmCell.stepHidden`, and `LstmCell.step`), together with strict hidden-state boundedness (`|h_j| < 1`), continuity, and `ContDiff` smoothness.
2. **Sequence unrolling and bidirectional LSTM layers**: `NeuralNetwork.LstmCell.evalForwardPairs`, `NeuralNetwork.LstmCell.evalForwardSeq`, `NeuralNetwork.LstmCell.evalForwardFinal`, time-axis reversal `NeuralNetwork.reverseSeq`, backward unrolling `NeuralNetwork.LstmCell.evalBackwardSeq` and `NeuralNetwork.LstmCell.evalBackwardFinal`, and `NeuralNetwork.BidirectionalLstmLayer` with `BidirectionalLstmLayer.paramCount`, `BidirectionalLstmLayer.evalSeq`, `BidirectionalLstmLayer.evalFinal`, strict `(-1, 1)` bounds, `ContDiff` regularity, and nontrivial positive/asymmetry witnesses.
3. **Inverted dropout**: `NeuralNetwork.dropoutMaskEval` and `NeuralNetwork.seqDropoutEval` with zero-rate/all-true/all-false algebraic identities, single-coordinate and full-product Bernoulli expectation unbiasedness (`NeuralNetwork.dropout_unbiased_single`, `NeuralNetwork.dropoutMaskEval_expectation`, `NeuralNetwork.seqDropoutEval_expectation`) for `p ≠ 1`, explicit failure of unbiasedness at `p = 1`, and continuity/`ContDiff` smoothness.

**Main declarations**

- LSTM gates and cells: `NeuralNetwork.LstmGate`, `NeuralNetwork.LstmGate.paramCount`, `NeuralNetwork.LstmGate.preact`, `NeuralNetwork.LstmGate.eval`, `NeuralNetwork.LstmGate.continuous_preact_uncurry`, `NeuralNetwork.LstmGate.contDiff_preact_uncurry`, `NeuralNetwork.LstmGate.continuous_eval_uncurry`, `NeuralNetwork.LstmGate.contDiff_eval_uncurry`, `NeuralNetwork.LstmCell`, `NeuralNetwork.LstmCell.paramCount`, `NeuralNetwork.LstmCell.paramCount_eq_sum_gates`, `NeuralNetwork.LstmCell.stepCell`, `NeuralNetwork.LstmCell.stepHidden`, `NeuralNetwork.LstmCell.step`, `NeuralNetwork.LstmCell.abs_stepHidden_lt_one`, `NeuralNetwork.LstmCell.abs_step_fst_lt_one`, `NeuralNetwork.LstmCell.step_fst_mem_Ioo`, `NeuralNetwork.LstmCell.continuous_step_uncurry`, `NeuralNetwork.LstmCell.contDiff_step_uncurry`, `NeuralNetwork.LstmCell.continuous_step`, `NeuralNetwork.LstmCell.contDiff_step`.
- Sequence unrolling and BiLSTM: `NeuralNetwork.LstmCell.evalForwardPairs`, `NeuralNetwork.LstmCell.evalForwardSeq`, `NeuralNetwork.LstmCell.evalForwardFinal`, `NeuralNetwork.reverseSeq`, `NeuralNetwork.LstmCell.evalBackwardSeq`, `NeuralNetwork.LstmCell.evalBackwardFinal`, `NeuralNetwork.LstmCell.abs_evalForwardSeq_lt_one`, `NeuralNetwork.LstmCell.abs_evalForwardFinal_lt_one`, `NeuralNetwork.LstmCell.abs_evalBackwardSeq_lt_one`, `NeuralNetwork.LstmCell.abs_evalBackwardFinal_lt_one`, `NeuralNetwork.LstmCell.continuous_evalForwardSeq`, `NeuralNetwork.LstmCell.contDiff_evalForwardSeq`, `NeuralNetwork.LstmCell.continuous_evalForwardFinal`, `NeuralNetwork.LstmCell.contDiff_evalForwardFinal`, `NeuralNetwork.LstmCell.continuous_evalBackwardSeq`, `NeuralNetwork.LstmCell.contDiff_evalBackwardSeq`, `NeuralNetwork.LstmCell.continuous_evalBackwardFinal`, `NeuralNetwork.LstmCell.contDiff_evalBackwardFinal`, `NeuralNetwork.BidirectionalLstmLayer`, `NeuralNetwork.BidirectionalLstmLayer.paramCount`, `NeuralNetwork.BidirectionalLstmLayer.evalSeq`, `NeuralNetwork.BidirectionalLstmLayer.evalFinal`, `NeuralNetwork.BidirectionalLstmLayer.abs_evalSeq_lt_one`, `NeuralNetwork.BidirectionalLstmLayer.abs_evalFinal_lt_one`, `NeuralNetwork.BidirectionalLstmLayer.continuous_evalSeq`, `NeuralNetwork.BidirectionalLstmLayer.contDiff_evalSeq`, `NeuralNetwork.BidirectionalLstmLayer.continuous_evalFinal`, `NeuralNetwork.BidirectionalLstmLayer.contDiff_evalFinal`, `NeuralNetwork.exists_lstm_and_bilstm_witnesses`.
- Inverted dropout: `NeuralNetwork.dropoutMaskEval`, `NeuralNetwork.seqDropoutEval`, `NeuralNetwork.dropoutMaskEval_zero_rate`, `NeuralNetwork.dropoutMaskEval_all_true`, `NeuralNetwork.dropoutMaskEval_all_false`, `NeuralNetwork.dropout_unbiased_single`, `NeuralNetwork.dropoutMaskEval_expectation`, `NeuralNetwork.seqDropoutEval_expectation`, `NeuralNetwork.exists_dropout_biased_at_one`, `NeuralNetwork.continuous_dropoutMaskEval`, `NeuralNetwork.contDiff_dropoutMaskEval`, `NeuralNetwork.continuous_seqDropoutEval`, `NeuralNetwork.contDiff_seqDropoutEval`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Sherstinsky 2020](https://doi.org/10.1016/j.physd.2019.132306), *Fundamentals of Recurrent Neural Network (RNN) and Long Short-Term Memory (LSTM) network*; [Pascanu, Mikolov & Bengio 2012](https://doi.org/10.48550/arxiv.1211.5063), *On the difficulty of training Recurrent Neural Networks*; [Zaremba, Sutskever & Vinyals 2014](https://doi.org/10.48550/arxiv.1409.2329), *Recurrent Neural Network Regularization*


### Width Invariants, ReLU Clipping, Sawtooth, Squaring, and Multiplication Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.ReluArithmetic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ReluArithmetic.lean) · 66 public theorems · 20 definitions · 864 lines

This module develops foundational arithmetic building blocks for deep ReLU artificial neural networks (`NeuralNetwork.ANN`):

1. **Maximum hidden width and parameter bound**: `ANN.maxHiddenWidth`, `ANN.dimAt_le_maxHiddenWidth`, `ANN.maxHiddenWidth_comp`, `ANN.paramCount_le_of_maxHiddenWidth`, and width-preservation lemmas under composition, parallelization, depth extension, and equal-depth summation.
2. **ReLU clipping**: `ANN.clipRelu` (depth-2, hidden width 2) realizing `x ↦ max (-B) (min B x)` for `0 ≤ B`, together with its range bound, `1`-contractivity, and the two-hidden-layer clipping identity `relu_two_layer_clip_eq`.
3. **Telgarsky sawtooth, Yarotsky squaring, and multiplication networks**: `tentMap`, `ANN.tentRelu`, `sawtooth`, `ANN.sawtoothRelu`, `ANN.yarotskySquareRelu`, `ANN.mulRelu`, `ANN.prodUnitRelu`, and `ANN.prodRelu`.

**Main declarations**

- Width invariant: `NeuralNetwork.ANN.maxHiddenWidth`, `NeuralNetwork.ANN.dimAt_le_maxHiddenWidth`, `NeuralNetwork.ANN.maxHiddenWidth_comp`, `NeuralNetwork.ANN.paramCount_le_of_maxHiddenWidth_gen`, `NeuralNetwork.ANN.paramCount_le_of_maxHiddenWidth`.
- Clipping: `NeuralNetwork.ANN.clipRelu`, `NeuralNetwork.ANN.realizeAt_clipRelu`, `NeuralNetwork.ANN.abs_realizeAt_clipRelu_le`, `NeuralNetwork.ANN.abs_realizeAt_clipRelu_sub_le`, `NeuralNetwork.relu_two_layer_clip_eq`.
- Sawtooth, squaring, and products: `NeuralNetwork.tentMap`, `NeuralNetwork.ANN.tentRelu`, `NeuralNetwork.sawtooth`, `NeuralNetwork.ANN.sawtoothRelu`, `NeuralNetwork.ANN.yarotskySquareRelu`, `NeuralNetwork.ANN.realizeAt_yarotskySquareRelu`, `NeuralNetwork.ANN.abs_realizeAt_yarotskySquareRelu_sub_le`, `NeuralNetwork.ANN.mulRelu`, `NeuralNetwork.ANN.abs_realizeAt_mulRelu_sub_le`, `NeuralNetwork.ANN.prodUnitRelu`, `NeuralNetwork.ANN.realizeAt_prodUnitRelu_spec`, `NeuralNetwork.ANN.prodRelu`, `NeuralNetwork.ANN.abs_realizeAt_prodRelu_sub_le`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Yarotsky 2018](https://doi.org/10.48550/arxiv.1802.03620), *Optimal approximation of continuous functions by very deep ReLU networks*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*


### Polyhedral Cone Decomposition and Region Bounds for Bias-Free ReLU Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.ReluConeDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ReluConeDecomposition.lean) · 17 public theorems · 4 definitions · 917 lines

This module establishes the hyperplane-arrangement polyhedral cone decomposition for bias-free feedforward ReLU neural networks (`NeuralNetwork.ANNChain` with activation `NeuralNetwork.relu`):

1. **Bias-free networks (`NeuralNetwork.ANNChain.IsBiasFree`)**: predicate asserting that every affine layer has zero bias vector, together with `isBiasFree_def`, `isBiasFree_single`, `isBiasFree_cons`, `isBiasFree_cast`, and positive homogeneity `realize_smul_of_isBiasFree`.
2. **Polyhedral piecewise linearity (`NeuralNetwork.IsPiecewiseLinearOn`, `NeuralNetwork.IsEuclidPiecewiseLinearOn`)**: coverings by finitely many `LinearProgramming.polyhedralCone` pieces on which a map agrees with linear maps, with monotone set restriction and an exact equivalence `isEuclidPiecewiseLinearOn_iff` between coordinate space `Fin k → ℝ` and `EuclideanSpace ℝ (Fin k)`.
3. **Combinatorial binomial bound (`NeuralNetwork.sum_choose_le_exp_div_pow`)**: elementary inequality `∑ j ≤ k, choose m j ≤ (e * m / k)^k` for `1 ≤ k ≤ m`.
4. **Single-layer hyperplane arrangement decomposition (`NeuralNetwork.exists_polyhedralCone_decomp_relu_linear`)**: using Buck's region bound (`HyperplaneArrangement.card_faceOfDim_top_le`), any linear map `B : ℝ^k → ℝ^m` followed by coordinatewise `relu` partitions `ℝ^k` into `1 ≤ N ≤ ∑ j ≤ k, choose m j` polyhedral cones on each of which `x ↦ multidimAct relu (B x)` is linear.
5. **Inductive multi-layer decomposition and logarithmic region bounds**:
- `NeuralNetwork.exists_polyhedralCone_decomp_of_isBiasFree`: front-peeled induction on `ANNChain` showing that every bias-free ReLU chain `c : ANNChain k n` partitions `ℝ^k` into `1 ≤ N ≤ ∏_{ℓ=1}^{L-1} ∑_{j=0}^k binom(d_ℓ, j)` polyhedral cones on each of which `c.realize relu` is linear.
- `NeuralNetwork.relu_annChain_piecewiseLinear_log_bound` and `NeuralNetwork.relu_annChain_euclidPiecewiseLinear_log_bound`: whenever `2 ≤ c.length` and `k ≤ c.dimAt ℓ` for all hidden layers `1 ≤ ℓ ≤ c.length - 1`, `c.realize relu` is `(N, k)`-piecewise linear with `log N ≤ k (L - 1) log (2 e kbar / k)`, where `kbar` is the geometric mean hidden width.
6. **Concrete witnesses**: `NeuralNetwork.exists_nontrivial_biasFree_reluChain` and `NeuralNetwork.exists_not_isBiasFree_chain`.

**Main declarations**

- `NeuralNetwork.ANNChain.IsBiasFree`, `NeuralNetwork.ANNChain.isBiasFree_def`, `NeuralNetwork.ANNChain.isBiasFree_single`, `NeuralNetwork.ANNChain.isBiasFree_cons`, `NeuralNetwork.ANNChain.isBiasFree_cast`, `NeuralNetwork.ANNChain.realize_smul_of_isBiasFree`.
- `NeuralNetwork.IsPiecewiseLinearOn`, `NeuralNetwork.isPiecewiseLinearOn_def`, `NeuralNetwork.isPiecewiseLinearOn_mono_set`, `NeuralNetwork.IsEuclidPiecewiseLinearOn`, `NeuralNetwork.isEuclidPiecewiseLinearOn_def`, `NeuralNetwork.isEuclidPiecewiseLinearOn_mono_set`, `NeuralNetwork.isEuclidPiecewiseLinearOn_iff`.
- `NeuralNetwork.sum_choose_le_exp_div_pow`, `NeuralNetwork.exists_polyhedralCone_decomp_relu_linear`, `NeuralNetwork.exists_polyhedralCone_decomp_of_isBiasFree`, `NeuralNetwork.relu_annChain_piecewiseLinear_log_bound`, `NeuralNetwork.relu_annChain_euclidPiecewiseLinear_log_bound`.
- `NeuralNetwork.exists_nontrivial_biasFree_reluChain`, `NeuralNetwork.exists_not_isBiasFree_chain`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Arora, Basu, Mianjy & Mukherjee 2016](https://doi.org/10.48550/arxiv.1611.01491), *Understanding Deep Neural Networks with Rectified Linear Units*; [He, Li, Xu & Zheng 2020](https://doi.org/10.4208/jcm.1901-m2018-0160), *ReLU Deep Neural Networks and Linear Finite Elements*


### Neural Network Representation Results: Concatenation, Weighted Block Sums, and Residual Sums

`PaperLib.NumericalAnalysis.NeuralNetwork.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/Representation.lean) · 49 public theorems · 14 definitions · 938 lines

This module develops three reusable representation theorems for feedforward artificial neural networks (`NeuralNetwork.ANN`):

1. **Identity-mediated concatenation** (`ANN.concPsi`, `ANN.concRelu`): splicing a depth-`2` identity network `Ψ` of width `≤ 2 * d` realizes `R_a(Φ₁) ∘ R_a(Φ₂)` with parameter count `≤ 2 * (P(Φ₁) + P(Φ₂))`.
2. **Weighted block-sum representation** (`ANN.blockProjMatrix`, `ANN.weightedBlockTerm`, `ANN.weightedBlockSum`, `ANN.weightedBlockSumCanonical`): realizes `(x₀, ..., x_{n-1}) ↦ ∑ k, h k • R_a(Φ k)(x k)` with dims `[n*d, n*l₁, ..., n*l_{L-1}, m]` and parameter bound `P(Ψ) ≤ n^2 * P(Φ₀)`.
3. **Residual composition-sum representation** (`ANN.addIdChain`, `ANN.compSumChain`, `ANN.compSum`, `ANN.compSumRelu`): realizes `x ↦ R_a(Φ₂)(x) + R_a(Φ₁)(R_a(Φ₂)(x))` using a depth-`2` identity `I` of dims `[d, i, d]` (`2 ≤ i ≤ 2 * d`), with penultimate width `≤ D_{L₁-1}(Φ₁) + i` and `P(Ψ) ≤ P(Φ₂) + ((1 / 2) * P(I) + P(Φ₁))^2`.

**Public declarations** (extracted from source; the module docstring lists none)

`concPsi`, `realize_concPsi`, `paramCount_concPsi_le`, `concRelu`, `realize_concRelu`, `realizeAt_concRelu`, `paramCount_concRelu_le`, `blockProjMatrix`, `mulVec_blockProjMatrix`, `weightedBlockTerm`, `weightedBlockSum`, `dimAt_weightedBlockSum_of_lt`, `dims_weightedBlockSum`, `paramCount_weightedBlockSum_le`, `realize_weightedBlockSum`, `weightedBlockSumCanonical`, `paramCount_weightedBlockSumCanonical_le`, `realize_weightedBlockSumCanonical`, `firstLayer`, `secondLayer`, `vstackLayer`, `hsumLayer`, `addIdChain`, `compSumChain`, `compSum`, `length_compSum`, `dims_compSum`, `hasPosDims_compSum`, `realize_compSum`, `realizeAt_compSum`, `dimAt_length_sub_one_compSum_le`, `paramCount_compSum_le`, `exists_compSum`, `compSumRelu`, `realize_compSumRelu`, `dimAt_length_sub_one_compSumRelu_le`, `paramCount_compSumRelu_le`, `exists_nontrivial_compSumRelu`

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*


### Residual Neural Networks, Smooth Activations, and Hadamard Sobolev Embeddings

`PaperLib.NumericalAnalysis.NeuralNetwork.ResNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ResNet.lean) · 71 public theorems · 18 definitions · 990 lines

Reusable mathematical theory for Residual Neural Networks (`ResNet`), parallel block ResNets (`BlockResNet`), smooth scalar activations (`Real.tanh`, `reluPow α` for `α ≥ 2` vs non-smooth `relu`), Hadamard-product boundary-constrained ansatzes (`hadamardProd`), and smooth-to-Sobolev (`C¹ → W^{1,2}` / `H¹` / mixed-Dirichlet `H¹_{Γ_D}`) embeddings on bounded domains in `ℝ^d`:

1. **Residual Neural Networks**: skip-connection layers `h ↦ h + multidimAct σ (W *ᵥ h + b)`, input/output matrices `V ∈ ℝ^{N × d}` and `a ∈ ℝ^{N × m}`, hidden recursion `evalHidden`, realizations `eval` / `evalEuclid`, parameter count `N * d + L * (N * N + N) + N * m`, continuity, and `ContDiff ℝ k` smoothness.
2. **Parallel Block ResNets**: shared input block composed with `P` parallel ResNet blocks summed across `Fin P`, with parameter count, continuity, and `ContDiff ℝ k` smoothness.
3. **Power-ReLU activations and sharpness**: `reluPow α x = (relu x) ^ α`, derivative `(α : ℝ) * reluPow (α - 1) x` and `ContDiff ℝ 1` smoothness for `2 ≤ α`, contrasted with `relu` failing differentiability at `0`.
4. **Hadamard product and `C¹ → H¹_{Γ_D}` embeddings**: `hadamardProd b ψ`, `w1pOfContDiffOne`, `sobolevH1VecOfContDiffOne`, a.e. value/gradient/partial-derivative/symmetric-strain formulas, and mixed-Dirichlet admissibility on bounded Lipschitz domains.
5. **Non-vacuity and sharpness witnesses**: nontrivial `Real.tanh` and `reluPow 2` Sobolev witnesses on `B(0, 1)` with nonzero symmetric strain, and `relu` vs `reluPow 2` / `Real.tanh` sharpness.

**Main declarations**

- **ResNets & BlockResNets**: `NeuralNetwork.ResNetLayer`, `NeuralNetwork.ResNetLayer.eval`, `NeuralNetwork.ResNetLayer.paramCount`, `NeuralNetwork.ResNet`, `NeuralNetwork.ResNet.evalHidden`, `NeuralNetwork.ResNet.eval`, `NeuralNetwork.ResNet.evalEuclid`, `NeuralNetwork.ResNet.paramCount`, `NeuralNetwork.ResNet.continuous_eval`, `NeuralNetwork.ResNet.continuous_evalEuclid`, `NeuralNetwork.ResNet.contDiff_eval`, `NeuralNetwork.ResNet.contDiff_evalEuclid`, `NeuralNetwork.BlockResNet`, `NeuralNetwork.BlockResNet.eval`, `NeuralNetwork.BlockResNet.evalEuclid`, `NeuralNetwork.BlockResNet.paramCount`, `NeuralNetwork.BlockResNet.continuous_eval`, `NeuralNetwork.BlockResNet.continuous_evalEuclid`, `NeuralNetwork.BlockResNet.contDiff_eval`, `NeuralNetwork.BlockResNet.contDiff_evalEuclid`.
- **Activations**: `NeuralNetwork.reluPow`, `NeuralNetwork.continuous_reluPow`, `NeuralNetwork.hasDerivAt_reluPow`, `NeuralNetwork.contDiff_one_reluPow`, `NeuralNetwork.contDiff_one_reluPow_two`, `NeuralNetwork.deriv_relu_of_neg`, `NeuralNetwork.deriv_relu_of_pos`, `NeuralNetwork.not_differentiableAt_relu_zero`.
- **Hadamard product & Sobolev embeddings**: `NeuralNetwork.hadamardProd`, `NeuralNetwork.continuous_hadamardProd`, `NeuralNetwork.contDiff_hadamardProd`, `NeuralNetwork.w1pOfContDiffOne`, `NeuralNetwork.value_w1pOfContDiffOne_ae`, `NeuralNetwork.gradient_w1pOfContDiffOne_ae`, `NeuralNetwork.sobolevH1VecOfContDiffOne`, `NeuralNetwork.sobolevH1VecValueL_sobolevH1VecOfContDiffOne_ae`, `NeuralNetwork.w1pPartialDerivL_sobolevH1VecOfContDiffOne_ae`, `NeuralNetwork.sobolevSymmStrainL_sobolevH1VecOfContDiffOne_ae`, `NeuralNetwork.sobolevH1VecOfContDiffOne_mem_mixedDirichletSubmodule`, `NeuralNetwork.hadamardProd_resNet_mem_mixedDirichletSubmodule`, `NeuralNetwork.hadamardProd_blockResNet_mem_mixedDirichletSubmodule`.
- **Witnesses**: `NeuralNetwork.exists_nontrivial_hadamard_resNet_tanh_mixedDirichlet`, `NeuralNetwork.exists_nontrivial_hadamard_blockResNet_reluPow_two_mixedDirichlet`, `NeuralNetwork.relu_vs_smooth_activation_sharpness`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [He, Zhang, Ren & Sun 2015](https://doi.org/10.48550/arxiv.1512.03385), *Deep Residual Learning for Image Recognition*; [Haber & Ruthotto 2017](https://doi.org/10.1088/1361-6420/aa9a90), *Stable architectures for deep neural networks*; [E & Yu 2018](https://doi.org/10.1007/s40304-018-0127-z), *The Deep Ritz Method: A Deep Learning-Based Numerical Algorithm for Solving Variational Problems*


### Open Robustness Conjectures and Empirical Rademacher Correlation Bounds for Two-Layer Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.RobustnessConjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/RobustnessConjectures.lean) · 14 public theorems · 5 definitions · 387 lines

Flags: states conjecture(s)

Canonical `Prop` formulations for the robustness theory of two-layer neural networks, with all supporting definitions, probability instances, and correlation-set bounds established unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Sample product laws**:
- `PaperLib.NeuralNetwork.sphericalRademacherDataMeasure` (`d ≥ 1`): i.i.d. pairs `(xᵢ, yᵢ)` with uniform unit-sphere covariates on `EuclideanSpace ℝ (Fin d)` and independent Rademacher labels (`TauCeti.Probability.rademacherMeasure`).
- `PaperLib.NeuralNetwork.gaussianRademacherDataMeasure`: i.i.d. pairs `(xᵢ, yᵢ)` with scaled standard Gaussian `N(0, I_d / d)` covariates and independent Rademacher labels.
2. **Bubeck–Li–Nagaraj Conjecture (`PaperLib.NeuralNetwork.BubeckLiNagarajConjecture`)**: Introduced by Bubeck, Li, and Nagaraj (2020/2021, Conjecture 1) and generalized via spherical and Gaussian isoperimetry by Bubeck and Sellke (2022): there exist universal constants `c > 0` and `C > 0` such that for any Lipschitz activation `ψ : ℝ → ℝ`, width `m ≥ 1`, confidence `δ ∈ (0, 1)`, and sample size `n ≥ C log(2 / δ)`, with probability at least `1 - δ`, every width-`m` two-layer network interpolating the `n` sample points has Lipschitz constant at least `c √(n / m)` on the unit sphere (`d ≥ 3`) and on the closed ball of radius `2` (`d ≥ 2`).
3. **Empirical Rademacher correlation sets and bounds for clipped canonical ReLU networks**: Parameterized empirical correlation set `PaperLib.NeuralNetwork.clippedCanonicalReLUCorrelationSet` over clipped threshold-truncated sphere-canonical ReLU networks of width `m₀ ≤ m` subject to sphere Lipschitz bound `L`, uniform sphere bound `M`, hinge-coefficient bound `B`, and threshold cutoff `tStar`, together with `0`-membership, upper-boundedness by `∑ i, |y i|`, supremum bounds, and the general high-probability Rademacher expectation bound predicate `PaperLib.NeuralNetwork.SphericalCanonicalReLURademacherBound`.

**Main definitions**

- `PaperLib.NeuralNetwork.sphericalRademacherDataMeasure`: i.i.d. uniform unit-sphere covariate and Rademacher label product measure on `Fin n → sphere (0 : EuclideanSpace ℝ (Fin d)) 1 × ℝ`.
- `PaperLib.NeuralNetwork.gaussianRademacherDataMeasure`: i.i.d. `N(0, I_d / d)` Gaussian covariate and Rademacher label product measure on `Fin n → EuclideanSpace ℝ (Fin d) × ℝ`.
- `PaperLib.NeuralNetwork.BubeckLiNagarajConjecture`: canonical open-conjecture predicate for Bubeck–Li–Nagaraj (2020/2021), Conjecture 1.
- `PaperLib.NeuralNetwork.clippedCanonicalReLUCorrelationSet`: parameterized empirical Rademacher correlation set over clipped, threshold-truncated sphere-canonical ReLU networks.
- `PaperLib.NeuralNetwork.SphericalCanonicalReLURademacherBound`: parameterized high-probability Rademacher expectation bound over `clippedCanonicalReLUCorrelationSet`.

**Main results**

- `PaperLib.NeuralNetwork.sphericalRademacherDataMeasure_def`, `PaperLib.NeuralNetwork.sphericalRademacherDataMeasure_pi`, `PaperLib.NeuralNetwork.isProbabilityMeasure_sphericalRademacherDataMeasure`, `PaperLib.NeuralNetwork.gaussianRademacherDataMeasure_def`, `PaperLib.NeuralNetwork.gaussianRademacherDataMeasure_pi`, `PaperLib.NeuralNetwork.isProbabilityMeasure_gaussianRademacherDataMeasure`: definitional unfoldings, product-cylinder evaluations, and probability-measure instances for the sample laws.
- `PaperLib.NeuralNetwork.bubeckLiNagarajConjecture_def`, `PaperLib.NeuralNetwork.bubeckLiNagarajConjecture_iff`: unfolding and equivalence characterizations of `PaperLib.NeuralNetwork.BubeckLiNagarajConjecture`.
- `PaperLib.NeuralNetwork.clippedCanonicalReLUCorrelationSet_def`, `PaperLib.NeuralNetwork.zero_mem_clippedCanonicalReLUCorrelationSet`, `PaperLib.NeuralNetwork.abs_le_sum_abs_of_mem_clippedCanonicalReLUCorrelationSet`, `PaperLib.NeuralNetwork.bddAbove_clippedCanonicalReLUCorrelationSet`, `PaperLib.NeuralNetwork.sSup_clippedCanonicalReLUCorrelationSet_nonneg`, `PaperLib.NeuralNetwork.sSup_clippedCanonicalReLUCorrelationSet_le`: unfolding, nonemptiness, pointwise absolute bound, upper-boundedness, and supremum bounds for `PaperLib.NeuralNetwork.clippedCanonicalReLUCorrelationSet`.
- `PaperLib.NeuralNetwork.sphericalCanonicalReLURademacherBound_def`, `PaperLib.NeuralNetwork.sphericalCanonicalReLURademacherBound_iff`: unfolding and equivalence characterizations of `PaperLib.NeuralNetwork.SphericalCanonicalReLURademacherBound`.

**Literature-linked results**

- *conjecture, exact match* — Formalizes the Bubeck–Li–Nagaraj conjecture on two-layer neural network Lipschitz constants and overparameterization under spherical and Gaussian Rademacher data. (1 declaration; Bubeck, Li & Nagaraj 2020; Bubeck & Sellke 2022)

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bubeck, Li & Nagaraj 2020](https://doi.org/10.48550/arxiv.2009.14444), *A law of robustness for two-layers neural networks*; [Bubeck & Sellke 2022](https://doi.org/10.1145/3578580), *A Universal Law of Robustness via Isoperimetry*


### Shallow Density Helpers: Mollification, Riemann Sums, and Multivariate Polynomial Synthesis

`PaperLib.NumericalAnalysis.NeuralNetwork.ShallowDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ShallowDensity.lean) · 15 public theorems · 2 definitions · 735 lines

This helper module provides the single-hidden-layer (`length = 2`) bridge and non-polynomial mollification / Stone–Weierstrass synthesis supporting `PaperLib.NumericalAnalysis.NeuralNetwork.UniversalApproximation`:

1. **Shallow parameter-to-ANN and coordinate-combination bridges**: `NeuralNetwork.ANN.shallowOfParams` converts `ShallowNetwork.Params k N` into a depth-`2` `ANN` with hidden width `max N 1 ≥ 1`, and `NeuralNetwork.ANN.combineSameLengthScalar` combines `D` equal-depth scalar-output networks sharing input dimension `k` into a single `Fin k → ℝ` to `Fin D → ℝ` network preserving depth and positive dimensions.
2. **Non-polynomial mollification and hypothesis-space density**: `NeuralNetwork.exists_mem_hypothesisSpace_approx_mvPoly_of_not_polynomial` proves that for every continuous non-polynomial activation `σ : ℝ → ℝ`, compact set `K ⊆ EuclideanSpace ℝ (Fin k)`, and `p : MvPolynomial (Fin k) ℝ`, `ShallowNetwork.hypothesisSpace k σ` uniformly approximates `p` on `K`, via compact-support smooth bump mollification, Lagrange interpolation non-degeneracy, compact Riemann sums, and polarization of homogeneous polynomials.
3. **Multivariate polynomial density on compact sets**: `NeuralNetwork.exists_mvPoly_approx_continuousOn` derives uniform polynomial approximation of continuous scalar functions on any compact set `W ⊆ Fin k → ℝ` via Stone–Weierstrass.

**Main declarations**

- `NeuralNetwork.ANN.shallowOfParams`
- `NeuralNetwork.ANN.combineSameLengthScalar`
- `NeuralNetwork.continuous_mvPoly_eval`
- `NeuralNetwork.exists_mvPoly_approx_continuousOn`
- `NeuralNetwork.exists_mem_hypothesisSpace_approx_mvPoly_of_not_polynomial`

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*; [Leshno, Lin, Pinkus & Schocken 1993](https://doi.org/10.1016/s0893-6080(05)80131-5), *Multilayer feedforward networks with a nonpolynomial activation function can approximate any function*


### Shifted-Grid Partition of Unity and Table-Lookup Subnetworks

`PaperLib.NumericalAnalysis.NeuralNetwork.ShiftedGridWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ShiftedGridWeights.lean) · 89 public theorems · 20 definitions · 1,099 lines

Flags: 1 formalization caveat

This module constructs the geometric domains, univariate depth-2 piecewise-linear ReLU interpolation network, binary tensor-product trapezoidal partition of unity, trifling-set avoidance, and ReLU subnetworks (approximate product-weight and clipped shifted table-lookup networks) needed for everywhere-uniform deep ReLU approximation of multivariate Lipschitz functions, under standard Lean axioms.

**Main declarations**

- `NeuralNetwork.unitCoordCube`, `NeuralNetwork.closedCoordBox`, `NeuralNetwork.closedEuclidBox`: coordinate unit cube `[0, 1]^d` and symmetric closed boxes `[-M, M]^d` in `Fin d → ℝ` and `EuclideanSpace ℝ (Fin d)`.
- `NeuralNetwork.ANN.interp1DRelu`, `NeuralNetwork.ANN.hasPosDims_interp1DRelu`, `NeuralNetwork.ANN.realizeAt_interp1DRelu_eq_reluInterp1D`: depth-2 univariate ReLU interpolation network of width `K` and parameter count `3 * K + 1`.
- `NeuralNetwork.trapBump`, `NeuralNetwork.gridWeight`, `NeuralNetwork.prodGridWeight`, `NeuralNetwork.shiftCoord`, `NeuralNetwork.shiftVec`, `NeuralNetwork.clampedGridCenter`, `NeuralNetwork.shiftCoord_not_mem_triflingSet1D`: shifted-grid partition-of-unity weights, trifling-set avoidance, and clamped decoded grid centers.
- `NeuralNetwork.ANN.gridWeight1DRelu`, `NeuralNetwork.ANN.gridWeightVecRelu`, `NeuralNetwork.ANN.prodGridWeightRelu`, `NeuralNetwork.ANN.shiftedDiscretizeRelu`, `NeuralNetwork.ANN.clippedTableStage`, `NeuralNetwork.ANN.shiftedLookupRelu`: ReLU subnetworks realizing coordinate weights, approximate tensor-product weights, and clipped shifted table lookup, with positive-dimension, range, and exact-lookup guarantees.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Shen, Yang & Zhang 2019](https://doi.org/10.1016/j.neunet.2019.07.011), *Nonlinear approximation via compositions*; [Shen, Yang & Zhang 2021](https://doi.org/10.1016/j.matpur.2021.07.009), *Optimal approximation rate of ReLU networks in terms of width and depth*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*


### Sigmoid Calculus, Cybenko Universal Approximation, and Separable Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.SigmoidUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SigmoidUniversal.lean) · 76 public theorems · 15 definitions · 1,422 lines

This module develops higher-order differential calculus for the logistic sigmoid `Real.sigmoid` and its localized difference-of-sigmoids bump window, canonical single-hidden-layer feedforward networks with univariate and multivariate Cybenko universal approximation theorems on compact sets, a sharp depth-one affine non-universality lower bound, and tensor-product separable neural networks (SPINNs) with smoothness, coordinate partial-derivative factorization, matrix-product Cartesian grid evaluation, and compact-set universal approximation.

**Main declarations**

- **Logistic sigmoid higher-order calculus (`namespace Real`)**: `Real.deriv_sigmoid_apply`, `Real.deriv_sigmoid_even`, `Real.deriv_sigmoid_zero`, `Real.deriv_sigmoid_pos`, `Real.deriv_sigmoid_le_quarter`, `Real.deriv_sigmoid_eq_quarter_iff`, `Real.deriv_sigmoid_lt_quarter_of_ne_zero`, `Real.deriv_sigmoid_strictAntiOn_Ici`, `Real.deriv_sigmoid_le_exp_neg_abs`, `Real.iteratedDeriv_two_sigmoid_eq`, `Real.iteratedDeriv_two_sigmoid_odd`, `Real.iteratedDeriv_two_sigmoid_zero`, `Real.iteratedDeriv_two_sigmoid_eq_zero_iff`, `Real.iteratedDeriv_three_sigmoid_eq`, `Real.iteratedDeriv_three_sigmoid_even`, `Real.iteratedDeriv_three_sigmoid_zero`, `Real.iteratedDeriv_three_sigmoid_eq_zero_iff`, `Real.iteratedDeriv_three_sigmoid_eq_zero_iff_abs`, `Real.iteratedDeriv_three_sigmoid_pos_root_iff`.
- **Difference-of-sigmoids bump window (`namespace Real`)**: `Real.sigmoidWindow`, `Real.sigmoidWindow_def`, `Real.sigmoidWindow_zero_left`, `Real.sigmoidWindow_pos`, `Real.sigmoidWindow_lt_one`, `Real.sigmoidWindow_symm`, `Real.hasDerivAt_sigmoidWindow`, `Real.deriv_sigmoidWindow`, `Real.sigmoidWindow_strictMonoOn_Iic`, `Real.sigmoidWindow_strictAntiOn_Ici`, `Real.sigmoidWindow_apply_self`, `Real.sigmoidWindow_apply_self_eq_tanh`, `Real.sigmoidWindow_lt_of_ne`, `Real.isMaxOn_sigmoidWindow_univ_iff`, `Real.sigmoidWindow_two_mul_lt`.
- **Single-hidden-layer networks and Cybenko universal approximation (`namespace NeuralNetwork`)**: `NeuralNetwork.contDiff_sigmoid'`, `NeuralNetwork.ANN.contDiff_realize_sigmoid`, `NeuralNetwork.ANN.contDiff_realizeEuclidVec_sigmoid`, `NeuralNetwork.ANN.contDiff_realizeEuclidScalar_sigmoid`, `NeuralNetwork.ANN.singleHiddenLayer`, `NeuralNetwork.ANN.realize_singleHiddenLayer`, `NeuralNetwork.ANN.realizeEuclidScalar_singleHiddenLayer`, `NeuralNetwork.ANN.singleHiddenLayer1D`, `NeuralNetwork.ANN.realize_singleHiddenLayer1D`, `NeuralNetwork.exists_singleHiddenLayer1D_sigmoid_approx_Icc`, `NeuralNetwork.exists_singleHiddenLayer_sigmoid_approx_compact`, `NeuralNetwork.not_exists_affineLayer_approx_sq_Icc`.
- **Separable neural networks (`namespace NeuralNetwork`)**: `NeuralNetwork.SeparableANN`, `NeuralNetwork.SeparableANN.coordEval`, `NeuralNetwork.SeparableANN.eval`, `NeuralNetwork.SeparableANN.evalEuclid`, `NeuralNetwork.SeparableANN.contDiff_coordEval`, `NeuralNetwork.SeparableANN.contDiff_eval`, `NeuralNetwork.SeparableANN.contDiff_evalEuclid`, `NeuralNetwork.SeparableANN.eval2D`, `NeuralNetwork.SeparableANN.eval2D_eq_sum_mul`, `NeuralNetwork.SeparableANN.hasDerivAt_eval2D_fst`, `NeuralNetwork.SeparableANN.hasDerivAt_eval2D_snd`, `NeuralNetwork.SeparableANN.iteratedDeriv_two_eval2D_snd`, `NeuralNetwork.SeparableANN.coordFeatureMatrix`, `NeuralNetwork.SeparableANN.gridMatrix2D`, `NeuralNetwork.SeparableANN.gridMatrix2D_eq_mulTranspose`, `NeuralNetwork.exists_separableANN_sigmoid_approx_compact`, `NeuralNetwork.not_exists_separableANN_zero_approx_neg_one`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Cybenko 1989](https://doi.org/10.1007/bf02551274), *Approximation by superpositions of a sigmoidal function*; [Barron 1993](https://doi.org/10.1109/18.256500), *Universal approximation bounds for superpositions of a sigmoidal function*


### Sigmoidal Activation Kernels and Discrete Moments

`PaperLib.NumericalAnalysis.NeuralNetwork.SigmoidalOperator.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SigmoidalOperator/Defs.lean) · 58 public theorems · 6 definitions · 1,214 lines

Flags: 1 formalization caveat

Foundational definitions and analytic properties of sigmoidal activation functions, Costarelli–Spigler regular sigmoidal functions, centered sigmoidal activation kernels and their tensor-product multivariate extensions, telescoping partition-of-unity and tail bounds, discrete absolute moments, and concrete realizations for the logistic sigmoid and normalized hyperbolic tangent.

**Main definitions**

- `PaperLib.NumericalAnalysis.IsSigmoidal`, `PaperLib.NumericalAnalysis.isSigmoidal_def`, `PaperLib.NumericalAnalysis.isSigmoidal_iff`: measurable sigmoidal activation predicate with limits `0` at `-∞` and `1` at `+∞`.
- `PaperLib.NumericalAnalysis.IsRegularSigmoidal`: Costarelli–Spigler regularity class for monotone `C^2` sigmoidal activations concave on `[0, ∞)` with symmetric half-shift oddness and polynomial tail decay `O(|x|^(-β))` (`β > 1`).
- `PaperLib.NumericalAnalysis.sigmoidalKernel`, `PaperLib.NumericalAnalysis.sigmoidalKernel_def`, `PaperLib.NumericalAnalysis.sigmoidalKernel_apply`: centered activation kernel `x ↦ (σ (x + 1) - σ (x - 1)) / 2`.
- `PaperLib.NumericalAnalysis.multiSigmoidalKernel`, `PaperLib.NumericalAnalysis.multiSigmoidalKernel_def`, `PaperLib.NumericalAnalysis.multiSigmoidalKernel_apply`: multivariate tensor-product kernel.
- `PaperLib.NumericalAnalysis.HasFiniteDiscreteMoment`, `PaperLib.NumericalAnalysis.hasFiniteDiscreteMoment_def`, `PaperLib.NumericalAnalysis.hasFiniteDiscreteMoment_iff`, `PaperLib.NumericalAnalysis.sigmoidalDiscreteMoment`, `PaperLib.NumericalAnalysis.sigmoidalDiscreteMoment_def`: discrete absolute moment and finiteness predicate.

**Main results**

- Derived helpers on regular sigmoidal activations: `PaperLib.NumericalAnalysis.IsRegularSigmoidal.continuous`, `PaperLib.NumericalAnalysis.IsRegularSigmoidal.measurable`, `PaperLib.NumericalAnalysis.IsRegularSigmoidal.isSigmoidal`, `PaperLib.NumericalAnalysis.IsRegularSigmoidal.apply_zero`, `PaperLib.NumericalAnalysis.IsRegularSigmoidal.apply_neg`, `PaperLib.NumericalAnalysis.IsRegularSigmoidal.nonneg`, `PaperLib.NumericalAnalysis.IsRegularSigmoidal.le_one`, and `PaperLib.NumericalAnalysis.IsRegularSigmoidal.one_sub_isBigO_atTop`.
- Costarelli–Spigler kernel properties: `PaperLib.NumericalAnalysis.continuous_sigmoidalKernel`, `PaperLib.NumericalAnalysis.sigmoidalKernel_nonneg`, `PaperLib.NumericalAnalysis.sigmoidalKernel_even`, `PaperLib.NumericalAnalysis.sigmoidalKernel_antitoneOn_nonneg`, `PaperLib.NumericalAnalysis.sigmoidalKernel_monotoneOn_nonpos`, `PaperLib.NumericalAnalysis.sigmoidalKernel_le_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_isBigO_atBot`, `PaperLib.NumericalAnalysis.sigmoidalKernel_isBigO_atTop`, `PaperLib.NumericalAnalysis.hasSum_sigmoidalKernel_sub_int`, `PaperLib.NumericalAnalysis.tsum_sigmoidalKernel_sub_int_eq_one`, `PaperLib.NumericalAnalysis.sigmoidalKernel_one_pos`, `PaperLib.NumericalAnalysis.sum_range_sigmoidalKernel_ge`, `PaperLib.NumericalAnalysis.sum_range_sigmoidalKernel_le_one`, and `PaperLib.NumericalAnalysis.sum_range_filter_dist_sigmoidalKernel_le`.
- Multivariate kernel bounds: `PaperLib.NumericalAnalysis.multiSigmoidalKernel_nonneg`, `PaperLib.NumericalAnalysis.continuous_multiSigmoidalKernel`, `PaperLib.NumericalAnalysis.sum_univ_multiSigmoidalKernel_ge`, and `PaperLib.NumericalAnalysis.sum_univ_multiSigmoidalKernel_le_one`.
- Discrete moment bounds and finiteness: `PaperLib.NumericalAnalysis.sigmoidalDiscreteMoment_nonneg`, `PaperLib.NumericalAnalysis.tsum_le_sigmoidalDiscreteMoment`, `PaperLib.NumericalAnalysis.sum_range_mul_le_sigmoidalDiscreteMoment`, and `PaperLib.NumericalAnalysis.hasFiniteDiscreteMoment_sigmoidalKernel_of_lt`.
- Concrete instances and witnesses: `PaperLib.NumericalAnalysis.isRegularSigmoidal_sigmoid`, `PaperLib.NumericalAnalysis.hasFiniteDiscreteMoment_sigmoidalKernel_sigmoid`, `PaperLib.NumericalAnalysis.halfTanhAddOne_eq_sigmoid`, `PaperLib.NumericalAnalysis.isRegularSigmoidal_half_tanh_add_one`, `PaperLib.NumericalAnalysis.hasFiniteDiscreteMoment_sigmoidalKernel_half_tanh_add_one`, and `PaperLib.NumericalAnalysis.not_isSigmoidal_tanh`.

**Literature-linked results**

- *theorem, exact match* — Costarelli–Spigler sigmoidal activation functions, regularity class IsRegularSigmoidal, univariate and tensor-product multivariate centered activation kernels, partition of unity, tail bounds, discrete absolute moments, and logistic/tanh witnesses. (58 declarations; Costarelli & Spigler 2013; Costarelli & Spigler 2013; Costarelli & Spigler 2014)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; Rudin 1991, *Functional Analysis*; [Costarelli & Spigler 2013](https://doi.org/10.1016/j.neunet.2013.03.015), *Approximation results for neural network operators activated by sigmoidal functions*; [Costarelli & Spigler 2013](https://doi.org/10.1016/j.neunet.2013.07.009), *Multivariate neural network operators with sigmoidal activation functions*; [Costarelli & Spigler 2014](https://doi.org/10.1016/j.jat.2014.06.004), *Convergence of a family of neural network operators of the Kantorovich type*


### Costarelli–Spigler Discrete Neural Network Operators

`PaperLib.NumericalAnalysis.NeuralNetwork.SigmoidalOperator.Operators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SigmoidalOperator/Operators.lean) · 16 public theorems · 2 definitions · 821 lines

Formalization of the univariate and multivariate Costarelli–Spigler discrete neural network operators `F_n` on `[0, 1]` and `[0, 1]^d`, their continuity, constant-reproduction, monotonicity, and uniform `L^∞` boundedness properties, together with pointwise convergence at continuity points and uniform convergence for continuous functions.

**Main definitions**

- `PaperLib.NumericalAnalysis.discreteNNUnitInterval`, `PaperLib.NumericalAnalysis.discreteNNUnitInterval_def`, `PaperLib.NumericalAnalysis.discreteNNUnitInterval_apply`: univariate Costarelli–Spigler discrete neural network operator `F_n` on `[0, 1]`.
- `PaperLib.NumericalAnalysis.discreteNNCube`, `PaperLib.NumericalAnalysis.discreteNNCube_def`, `PaperLib.NumericalAnalysis.discreteNNCube_apply`: multivariate Costarelli–Spigler discrete neural network operator `F_{n, d}` on `[0, 1]^d`.

**Main results**

- Univariate operator properties and convergence: `PaperLib.NumericalAnalysis.continuousOn_discreteNNUnitInterval`, `PaperLib.NumericalAnalysis.discreteNNUnitInterval_const`, `PaperLib.NumericalAnalysis.discreteNNUnitInterval_mono`, `PaperLib.NumericalAnalysis.abs_discreteNNUnitInterval_le`, `PaperLib.NumericalAnalysis.tendsto_discreteNNUnitInterval_at_continuousWithinAt`, and `PaperLib.NumericalAnalysis.tendsto_uniform_discreteNNUnitInterval`.
- Multivariate operator properties and convergence: `PaperLib.NumericalAnalysis.continuousOn_discreteNNCube`, `PaperLib.NumericalAnalysis.discreteNNCube_const`, `PaperLib.NumericalAnalysis.discreteNNCube_mono`, `PaperLib.NumericalAnalysis.abs_discreteNNCube_le`, `PaperLib.NumericalAnalysis.tendsto_discreteNNCube_at_continuousWithinAt`, and `PaperLib.NumericalAnalysis.tendsto_uniform_discreteNNCube`.

**Literature-linked results**

- *theorem, exact match* — Univariate and multivariate Costarelli–Spigler discrete neural network operators F_n on [0, 1] and [0, 1]^d, constant reproduction, monotonicity, uniform L^∞ boundedness, pointwise convergence at continuity points, and uniform convergence. (16 declarations; Costarelli & Spigler 2013; Costarelli & Spigler 2013)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; Rudin 1991, *Functional Analysis*; [Costarelli & Spigler 2013](https://doi.org/10.1016/j.neunet.2013.03.015), *Approximation results for neural network operators activated by sigmoidal functions*; [Costarelli & Spigler 2013](https://doi.org/10.1016/j.neunet.2013.07.009), *Multivariate neural network operators with sigmoidal activation functions*


### Tail-to-Core Ratio Decay for Sigmoidal Activation Kernels

`PaperLib.NumericalAnalysis.NeuralNetwork.SigmoidalOperator.RatioDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SigmoidalOperator/RatioDecay.lean) · 13 public theorems · 0 definitions · 657 lines

Asymptotic ratio and tail-to-core supremum/infimum bounds for Costarelli–Spigler sigmoidal activation kernels `φ_σ`, together with concrete exponential-decay verifications for the logistic sigmoid `Real.sigmoid`, the normalized hyperbolic tangent `x ↦ (Real.tanh x + 1) / 2`, and the unshifted hyperbolic tangent `Real.tanh`.

**Main results**

- Asymptotic scalar and power kernel ratios: `PaperLib.NumericalAnalysis.sigmoidalKernel_sigmoid_ratio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_halfTanhAddOne_ratio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_tanh_ratio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_sigmoid_pow_ratio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_halfTanhAddOne_pow_ratio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_tanh_pow_ratio_tendsto_zero`.
- Univariate tail-to-core supremum/infimum bounds and exact evaluation: `PaperLib.NumericalAnalysis.sSup_sigmoidalKernel_ratio_le`, `PaperLib.NumericalAnalysis.sSup_sigmoidalKernel_ratio_left_le`, `PaperLib.NumericalAnalysis.sigmoidalKernel_ratio_nonneg`, `PaperLib.NumericalAnalysis.sigmoidalKernel_tailRatio_eq_of_le_half`, `PaperLib.NumericalAnalysis.sigmoidalKernel_sigmoid_tailRatio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_halfTanhAddOne_tailRatio_tendsto_zero`, `PaperLib.NumericalAnalysis.sigmoidalKernel_tanh_tailRatio_tendsto_zero`.

**Literature-linked results**

- *theorem, exact match* — Tail-to-core asymptotic ratio and power-moment decay estimates for Costarelli–Spigler sigmoidal kernels, verified for logistic sigmoid, normalized tanh, and unshifted tanh. (13 declarations; Costarelli & Spigler 2013; Costarelli & Spigler 2013; Costarelli & Spigler 2014)

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Costarelli & Spigler 2013](https://doi.org/10.1016/j.neunet.2013.03.015), *Approximation results for neural network operators activated by sigmoidal functions*; [Costarelli & Spigler 2013](https://doi.org/10.1016/j.neunet.2013.07.009), *Multivariate neural network operators with sigmoidal activation functions*; [Costarelli & Spigler 2014](https://doi.org/10.1016/j.jat.2014.06.004), *Convergence of a family of neural network operators of the Kantorovich type*


### Effective Real Bézout Bound and Polynomial Sign-Pattern Theorems

`PaperLib.NumericalAnalysis.NeuralNetwork.SignPattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SignPattern.lean) · 11 public theorems · 4 definitions · 941 lines

This module establishes (under standard Lean axioms) effective algebraic-geometric bounds for real multivariate polynomials:

1. **Effective Real Bézout Theorem for nonsingular zeros** (`MvPolynomial.card_nonsingular_zeros_le`): a square system `g : Fin N → MvPolynomial (Fin N) ℝ` of total degree at most `D` has at most `(D + 1) ^ N` nonsingular real zeros.
2. **Milnor–Thom / Warren sign-pattern theorem** (`MvPolynomial.card_signPatterns_le_mul_pow`, `MvPolynomial.card_signPatterns_le_five_mul_pow`): for `P : Fin m → MvPolynomial (Fin k) ℝ` of total degree at most `d`, the number of strict threshold sign patterns `fun i ↦ decide (0 < eval θ (P i))` is at most `(2 * m * d + 3) ^ k` for all `m, k, d : ℕ`, and at most `(5 * m * d) ^ k` whenever `1 ≤ m` and `1 ≤ d` (recovering the exponential-in-`k` polynomial growth rate of Warren (1968) and Milnor (1964) / Thom (1965) used in Bartlett–Harvey–Liaw–Mehrabian (2019)).

**Main declarations**

- `MvPolynomial.jacobianMatrix`, `MvPolynomial.jacobianMatrix_def`, `MvPolynomial.jacobianMatrix_apply`: formal Jacobian matrix `(∂P_i / ∂x_j)(x)`.
- `MvPolynomial.signPatterns`, `MvPolynomial.signPatterns_def`, `MvPolynomial.mem_signPatterns_iff`, `MvPolynomial.card_signPatterns_le_two_pow`, `MvPolynomial.signPatterns_nonempty`: realized strict sign patterns of a tuple of real multivariate polynomials.
- `MvPolynomial.card_nonsingular_zeros_le`: Effective Real Bézout upper bound `(D + 1) ^ N` for nonsingular zeros of a square real polynomial system.
- `MvPolynomial.card_signPatterns_le_mul_pow`, `MvPolynomial.card_signPatterns_le_five_mul_pow`: polynomial-in-`m * d` upper bounds `(2 * m * d + 3) ^ k` and `(5 * m * d) ^ k` on the number of realized strict sign patterns of `m` polynomials of degree `≤ d` in `k` real variables.

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Bartlett, Harvey, Liaw & Mehrabian 2017](https://doi.org/10.48550/arxiv.1703.02930), *Nearly-tight VC-dimension and pseudodimension bounds for piecewise linear neural networks*; [Montúfar, Pascanu, Cho & Bengio 2014](https://doi.org/10.48550/arxiv.1402.1869), *On the Number of Linear Regions of Deep Neural Networks*


### Explicit Sparse Feedforward ReLU Simplicial Hat Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.SimplicialHatNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SimplicialHatNetwork.lean) · 10 public theorems · 11 definitions · 675 lines

This module constructs explicit sparse feedforward ReLU networks (`simplicialHatGridANN`) realizing clamped Freudenthal–Kuhn simplicial hat basis functions centered at Cartesian grid multi-indices on `[-γ, γ]^d`, establishing exact depth, hidden-width (`≤ 2 * d`), sparse parameter-count (`≤ 16 * d^2 + L`), and entry-magnitude bounds under standard Lean axioms.

**Main declarations**

- **Clamped grid coordinates (`namespace NeuralNetwork`)**: `clampedGridCoord`, `clampedGridCoord_def`, `clampedGridCoord_mem_Icc`, `abs_sub_uniformGridCoord_le_of_abs_lt_one`.
- **Explicit sparse ReLU simplicial hat networks (`namespace NeuralNetwork`)**: `simplicialHatGridANN`, `inDim_simplicialHatGridANN`, `outDim_simplicialHatGridANN`, `length_simplicialHatGridANN`, `maxHiddenWidth_simplicialHatGridANN_le`, `nonzeroParamCount_simplicialHatGridANN_le`, `maxAbsParam_simplicialHatGridANN_le`, `realizeEuclidScalar_simplicialHatGridANN`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [He, Li, Xu & Zheng 2020](https://doi.org/10.4208/jcm.1901-m2018-0160), *ReLU Deep Neural Networks and Linear Finite Elements*; [Yarotsky 2018](https://doi.org/10.48550/arxiv.1802.03620), *Optimal approximation of continuous functions by very deep ReLU networks*


### Smooth Activation Functions and Classification Losses

`PaperLib.NumericalAnalysis.NeuralNetwork.SmoothActivations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SmoothActivations.lean) · 45 public theorems · 5 definitions · 469 lines

This module develops compatibility bridges, smooth scalar neural-network activations (`softsign`, parametric `Swish`, `Mish`), closed-form error-function representations of the standard normal CDF and `GELU`, and scalar classification losses (`scalarLogisticLoss`, `binaryCrossEntropy`), together with regularity, derivative, Lipschitz, convexity, and non-vacuity theorems.

**Main declarations**

- **ReLU and ELU bridges (`Real`)**: `Real.relu_eq_neuralNetwork_relu`, `Real.elu_one_eq_piecewise`.
- **Softsign (`Real`)**: `Real.softsign`, `Real.softsign_def`, `Real.softsign_zero`, `Real.softsign_neg`, `Real.abs_softsign_lt_one`, `Real.softsign_nonneg_iff`, `Real.continuous_softsign`, `Real.hasDerivAt_softsign`, `Real.deriv_softsign`, `Real.differentiable_softsign`, `Real.lipschitzWith_one_softsign`, `Real.softsign_one_eq_half`.
- **Parametric Swish (`Real`)**: `Real.parametricSwish`, `Real.parametricSwish_def`, `Real.parametricSwish_zero_right`, `Real.parametricSwish_zero_left`, `Real.parametricSwish_eq_mul_sigmoid`, `Real.parametricSwish_one_eq_swish`, `Real.abs_parametricSwish_le`, `Real.hasDerivAt_parametricSwish`, `Real.contDiff_parametricSwish`, `Real.parametricSwish_neg_one_lt_zero`.
- **Mish (`Real`)**: `Real.mish`, `Real.mish_def`, `Real.mish_zero`, `Real.abs_mish_le`, `Real.contDiff_softplus`, `Real.hasDerivAt_mish`, `Real.contDiff_mish`, `Real.mish_neg_one_lt_zero`.
- **Error-function bridges (`Real`)**: `Real.standardNormalCDF_eq_half_mul_one_add_erf`, `Real.gelu_eq_half_mul_one_add_erf`.
- **Classification losses (`Optimization`)**: `Optimization.scalarLogisticLoss`, `Optimization.scalarLogisticLoss_def`, `Optimization.scalarLogisticLoss_zero_right`, `Optimization.scalarLogisticLoss_zero_left`, `Optimization.scalarLogisticLoss_pos`, `Optimization.scalarLogisticLoss_nonneg`, `Optimization.hasDerivAt_scalarLogisticLoss_right`, `Optimization.convexOn_scalarLogisticLoss_right`, `Optimization.binaryCrossEntropy`, `Optimization.binaryCrossEntropy_def`, `Optimization.binaryCrossEntropy_eq_neg_add`, `Optimization.binaryCrossEntropy_zero_left`, `Optimization.binaryCrossEntropy_one_left`, `Optimization.binaryCrossEntropy_nonneg_of_mem`, `Optimization.binaryCrossEntropy_self_le`, `Optimization.binaryCrossEntropy_half_half`.

**Sources**: [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*; [De Ryck, Lanthaler & Mishra 2021](https://doi.org/10.1016/j.neunet.2021.08.015), *On the approximation of functions by tanh neural networks*


### Smooth First- and Higher-Order Universal Approximation by Feedforward Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.SmoothApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SmoothApproximation.lean) · 30 public theorems · 1 definitions · 541 lines

Bridges Hornik's compact $C^k$ shallow ridge-network density theory (`PaperLib.Analysis.Approximation.ShallowNetwork.PolynomialSynthesis`) to bundled feedforward artificial neural networks (`NeuralNetwork.ANN`) on `EuclideanSpace ℝ (Fin d)`:

1. **Non-polynomiality of smooth scalar activations**: equivalence for $a \in C^\infty(\mathbb{R})$ between non-polynomiality (`¬ ∃ p : Polynomial ℝ, ∀ t, a t = p.eval t`) and nonvanishing of every iterated derivative (`∀ m : ℕ, ∃ b : ℝ, iteratedDeriv m a b ≠ 0`), non-polynomiality of arbitrary bounded non-constant functions, and $C^\infty$ non-polynomiality of `Real.tanh`, `Real.sigmoid`, and `Real.softplus`.
2. **Exact depth-$2$ `ANN` realization of shallow parameters** (`ANN.ofShallowParams`): embeds any width-$N$ parameter tuple `ShallowNetwork.Params d N` as a depth-$2$ scalar-output network with dimension tuple `[d, N, 1]` whose Euclidean scalar realization equals `ShallowNetwork.eval a P`.
3. **Compact $C^k$ and Euclidean value-and-gradient $C^1$ universal approximation**: for smooth non-polynomial activations and bounded non-constant $C^k$ activations, with parameter-free specializations to `Real.tanh`, `Real.sigmoid`, and `Real.softplus`.
4. **Polynomial-activation sharpness**: arbitrary-depth networks under `id` realize only affine functions on `EuclideanSpace ℝ (Fin d)` and fail to approximate `y ↦ ‖y‖ ^ 2 / 2` in gradient within `1 / 2` on the unit ball of `ℝ¹`, while shallow depth-$2$ realizations under `t ↦ t ^ 2` fail to approximate `y ↦ (y.ofLp 0) ^ 3` in $C^3$.

**Main declarations**

- **Non-polynomiality of scalar activations**: `NeuralNetwork.not_exists_polynomial_eval_iff_forall_exists_iteratedDeriv_ne_zero`, `NeuralNetwork.not_exists_polynomial_eval_of_bounded_nonconstant`, `NeuralNetwork.contDiff_softplus`, `NeuralNetwork.not_exists_polynomial_eval_tanh`, `NeuralNetwork.not_exists_polynomial_eval_sigmoid`, `NeuralNetwork.not_exists_polynomial_eval_softplus`.
- **Depth-$2$ shallow-network bridge**: `NeuralNetwork.ANN.ofShallowParams`, `NeuralNetwork.ANN.ofShallowParams_def`, `NeuralNetwork.ANN.ofShallowParams_inDim`, `NeuralNetwork.ANN.ofShallowParams_outDim`, `NeuralNetwork.ANN.ofShallowParams_length`, `NeuralNetwork.ANN.ofShallowParams_dims`, `NeuralNetwork.ANN.realize_ofShallowParams`, `NeuralNetwork.ANN.realizeAt_ofShallowParams`, `NeuralNetwork.ANN.realizeEuclidScalar_ofShallowParams`, `NeuralNetwork.ANN.realizeEuclidScalar_ofShallowParams_eq`.
- **Compact $C^k$ and $C^1$ universal approximation**: `NeuralNetwork.ANN.exists_realizeEuclidScalar_iteratedFDeriv_sub_lt_of_contDiffOn_not_poly`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_iteratedFDeriv_sub_lt_of_not_polynomial`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_iteratedFDeriv_sub_lt_of_contDiffOn`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_iteratedFDeriv_sub_lt`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_c1_approx_of_not_polynomial`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_c1_approx_of_bounded_nonconstant`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_tanh_iteratedFDeriv_sub_lt`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_sigmoid_iteratedFDeriv_sub_lt`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_softplus_iteratedFDeriv_sub_lt`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_tanh_c1_approx`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_sigmoid_c1_approx`, `NeuralNetwork.ANN.exists_realizeEuclidScalar_softplus_c1_approx`.
- **Sharpness counterexamples**: `NeuralNetwork.ANN.exists_affine_realizeEuclidScalar_id`, `NeuralNetwork.ANN.not_exists_realizeEuclidScalar_id_gradient_approx_half_norm_sq`, `NeuralNetwork.ANN.not_exists_ofShallowParams_sq_c3_approx_cube`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*; [Shen, Yang & Zhang 2020](https://doi.org/10.4208/cicp.oa-2020-0149), *Deep Network Approximation Characterized by Number of Neurons*


### Spatial Lipschitz Bounds and Joint Parameter-Space Smoothness of Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.SmoothLipschitz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SmoothLipschitz.lean) · 85 public theorems · 17 definitions · 1,055 lines

This module develops Euclidean operator-norm bounds, spatial Fréchet derivative and global Lipschitz estimates, and joint state-parameter `ContDiff` regularity for feedforward artificial neural networks (`NeuralNetwork.AffineLayer`, `NeuralNetwork.ANNChain`, and `NeuralNetwork.ANN`):

1. **Euclidean affine-layer realizations and operator-norm bounds**: we define the Euclidean-space affine layer map `AffineLayer.evalEuclid`, its linear part `AffineLayer.weightCLM`, the `AffineLayer.weightOpNorm`, and `AffineLayer.frobeniusNorm`, proving `fderiv ℝ L.evalEuclid x = L.weightCLM`, `‖fderiv ℝ L.evalEuclid x‖ ≤ L.weightOpNorm`, and `L.weightOpNorm ≤ L.frobeniusNorm`. We lift realizations to `ANNChain.realizeEuclid` and define both the cumulative operator-norm product `ANNChain.weightNormProd` / `ANN.weightNormProd` and the cumulative Frobenius-norm product `ANNChain.frobeniusNormProd` / `ANN.frobeniusNormProd`, proving `weightNormProd_le_frobeniusNormProd`.
2. **Spatial Fréchet derivative and global Lipschitz bounds**: for any differentiable activation `a : ℝ → ℝ` with `|deriv a t| ≤ M` (`0 ≤ M`), we establish `‖fderiv ℝ (c.realizeEuclid a) x‖ ≤ M ^ c.hiddenLength * c.weightNormProd` and global Lipschitz bounds in terms of both `weightNormProd` and `frobeniusNormProd`. Specializing to `Real.tanh` (`|deriv Real.tanh t| ≤ 1`), we deduce spatial Fréchet derivative bounds and global Euclidean Lipschitz continuity for `ANNChain.realizeEuclid`, `ANN.realizeEuclidVec`, and `ANN.realizeEuclidScalar`.
3. **Joint `(x, θ)` `ContDiff` regularity**: for any template chain `c₀ : ANNChain m n` and `ContDiff ℝ k a`, the joint state-parameter evaluation `(x, θ) ↦ (c₀.ofParams θ.ofLp).realizeEuclid a x` is `ContDiff ℝ k`, specializing to `C^k` regularity for scalar `Real.tanh` networks.
4. **Non-vacuity and sharpness witnesses**: we construct a positive-dimension depth-2 network with strictly positive `weightNormProd`, the `2 × 2` identity layer `I_2` showing strict inequality `1 = weightOpNorm < frobeniusNorm = √2`, and prove that a 2-layer `Real.tanh` network with `W₁ = (2)`, `W₂ = (3)` attains `weightNormProd = 6` both in Fréchet derivative norm at the origin and as its sharp global Lipschitz constant.

**Main declarations**

- **Euclidean layer and chain norms**: `NeuralNetwork.euclidCast`, `NeuralNetwork.multidimActEuclid`, `NeuralNetwork.AffineLayer.evalEuclid`, `NeuralNetwork.AffineLayer.weightCLM`, `NeuralNetwork.AffineLayer.weightOpNorm`, `NeuralNetwork.AffineLayer.weightOpNorm_nonneg`, `NeuralNetwork.AffineLayer.fderiv_evalEuclid`, `NeuralNetwork.AffineLayer.norm_fderiv_evalEuclid`, `NeuralNetwork.AffineLayer.norm_fderiv_evalEuclid_le`, `NeuralNetwork.AffineLayer.frobeniusNorm`, `NeuralNetwork.AffineLayer.weightOpNorm_le_frobeniusNorm`, `NeuralNetwork.ANNChain.realizeEuclid`, `NeuralNetwork.ANNChain.realizeEuclid_single`, `NeuralNetwork.ANNChain.realizeEuclid_cons`, `NeuralNetwork.ANN.realizeEuclidVec_eq_recast`, `NeuralNetwork.ANN.realizeEuclidScalar_eq_recast`, `NeuralNetwork.ANNChain.weightNormProd`, `NeuralNetwork.ANNChain.weightNormProd_nonneg`, `NeuralNetwork.ANNChain.frobeniusNormProd`, `NeuralNetwork.ANNChain.frobeniusNormProd_nonneg`, `NeuralNetwork.ANNChain.weightNormProd_le_frobeniusNormProd`, `NeuralNetwork.ANN.weightNormProd`, `NeuralNetwork.ANN.weightNormProd_nonneg`, `NeuralNetwork.ANN.frobeniusNormProd`, `NeuralNetwork.ANN.frobeniusNormProd_nonneg`, `NeuralNetwork.ANN.weightNormProd_le_frobeniusNormProd`.
- **Spatial Fréchet derivative and Lipschitz bounds**: `NeuralNetwork.ANNChain.differentiable_realizeEuclid`, `NeuralNetwork.ANNChain.norm_fderiv_realizeEuclid_le`, `NeuralNetwork.ANNChain.norm_fderiv_realizeEuclid_frobenius_le`, `NeuralNetwork.ANNChain.lipschitz_realizeEuclid`, `NeuralNetwork.ANNChain.lipschitz_realizeEuclid_frobenius`, `NeuralNetwork.abs_deriv_tanh_le_one`, `NeuralNetwork.ANNChain.norm_fderiv_realizeEuclid_tanh_le`, `NeuralNetwork.ANNChain.norm_fderiv_realizeEuclid_tanh_frobenius_le`, `NeuralNetwork.ANNChain.lipschitz_realizeEuclid_tanh`, `NeuralNetwork.ANNChain.lipschitz_realizeEuclid_tanh_frobenius`, `NeuralNetwork.ANN.norm_fderiv_realizeEuclidVec_tanh_le`, `NeuralNetwork.ANN.norm_fderiv_realizeEuclidScalar_tanh_le`, `NeuralNetwork.ANN.lipschitz_realizeEuclidVec_tanh`, `NeuralNetwork.ANN.lipschitz_realizeEuclidScalar_tanh`, `NeuralNetwork.ANN.lipschitz_realizeEuclidVec_tanh_frobenius`, `NeuralNetwork.ANN.lipschitz_realizeEuclidScalar_tanh_frobenius`.
- **Joint `(x, θ)` `ContDiff` regularity**: `NeuralNetwork.ANNChain.contDiff_realize_ofParams`, `NeuralNetwork.ANNChain.contDiff_realizeEuclid_ofParams`, `NeuralNetwork.ANNChain.contDiff_realizeEuclidScalar_ofParams`, `NeuralNetwork.ANNChain.contDiff_realizeEuclidScalar_ofParams_tanh`, `NeuralNetwork.ANN.contDiff_realizeEuclidScalar_ofParams_tanh`.
- **Non-vacuity and sharpness witnesses**: `NeuralNetwork.exists_ann_weightNormProd_pos`, `NeuralNetwork.exists_weightOpNorm_lt_frobeniusNorm`, `NeuralNetwork.exists_ann_tanh_lipschitz_sharp`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Shen, Yang & Zhang 2021](https://doi.org/10.1016/j.matpur.2021.07.009), *Optimal approximation rate of ReLU networks in terms of width and depth*; [Yarotsky 2018](https://doi.org/10.48550/arxiv.1802.03620), *Optimal approximation of continuous functions by very deep ReLU networks*


### Sobolev Regularity on Cubes and Parameter-Budget ReLU Approximation

`PaperLib.NumericalAnalysis.NeuralNetwork.SobolevApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SobolevApproximation.lean) · 8 public theorems · 3 definitions · 672 lines

Flags: 1 formalization caveat

This module establishes (under standard Lean axioms) sharp Lipschitz and interior `C^{β - 1, 1}` regularity bridges for functions in the higher-order Sobolev space `TauCeti.Wkp volume (openCubeOpens z R) ∞ β` (`β ≥ 1`) agreeing almost everywhere with a continuous function `g` on `closedCube z R`, and derives the parameter- and depth-budgeted Yarotsky-type uniform ReLU approximation rate `O((W / log W) ^ (-β / z))` on `closedCube z R`.

**Main declarations**

- `NeuralNetwork.lipschitzOn_closedCube_of_wkp`, `NeuralNetwork.lipschitzOnWith_of_wkp_cube`: sharp global Lipschitz bound `|g x - g y| ≤ ‖u‖ * ‖x - y‖` on `closedCube z R` for `u ∈ W^{β, ∞}` (`β ≥ 1`) agreeing a.e. with continuous `g`.
- `NeuralNetwork.unitToCube`, `NeuralNetwork.unitToCube_def`, `NeuralNetwork.unitToCube_apply`, `NeuralNetwork.cubeToUnit`, `NeuralNetwork.cubeToUnit_def`, `NeuralNetwork.cubeToUnit_apply`: explicit affine bijection `[0, 1]^z ↔ [-R, R]^z` and its inverse.
- `NeuralNetwork.inInteriorCkHolderClass_of_wkp_closedCube`: rescaling bridge placing `g ∘ unitToCube z R` in `InInteriorCkHolderClass z (β - 1) 1 (B + max (2 * R) 1 ^ β * S_β)`.
- `NeuralNetwork.exists_ann_wkp_cube_yarotsky_approx`: parameter- and depth-budgeted uniform rectifier approximation on `closedCube z R` achieving global bound `≤ B` and uniform error `≤ C_app * (W / log W) ^ (-β / z)` for `W ≥ W₀` and `D ≥ C_D * (Nat.log 2 W + 1)`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Gühring, Kutyniok & Petersen 2019](https://doi.org/10.1142/s0219530519410021), *Error bounds for approximations with deep ReLU neural networks in Ws,p norms*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*


### Hornik's $C^k(K)$ and $W^{k,2}(\Omega)$ Universal Approximation Theorems

`PaperLib.NumericalAnalysis.NeuralNetwork.SobolevUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SobolevUniversal.lean) · 7 public theorems · 4 definitions · 1,188 lines

This module establishes Hornik's (1991) universal approximation theorems in $C^k(K)$ and Hilbert--Sobolev spaces $H^k(\Omega) = W^{k,2}(\Omega)$ for single-hidden-layer feedforward artificial neural networks (`NeuralNetwork.ANN.singleHiddenLayer`) with arbitrary $C^k(\mathbb{R})$ non-polynomial activation functions (`¬ NeuralNetwork.IsPolynomialFun σ`):

1. **Hornik's $C^k(K)$ approximation (`exists_singleHiddenLayer_contDiff_approx_compact`, `exists_singleHiddenLayer_contDiff_approx_closedBall`)**: combines smooth bump mollification (`ContDiffBump.normed volume ⋆ σ`), Lagrange interpolation showing nonvanishing $m$-th derivatives of mollifications, $C^k$ Riemann-sum approximation of mollifications by translates of $\sigma$, and the multivariate $C^k$ Weierstrass and ridge-power synthesis theorems from `PaperLib.Analysis.Approximation.ShallowNetwork.PolynomialSynthesis`.
2. **Hornik's $H^k(\Omega)$ Sobolev approximation (`exists_singleHiddenLayer_sobolev_approx`)**: transports `u : Wkp volume Ω 2 k` on any bounded Lipschitz domain `Ω` via `TauCeti.PDE.euclideanSplitEquiv` and `TauCeti.PDE.wkpCompLIE` to approximate `u` by a smooth test function, transfers $C^k$ network approximation into $W^{k,2}(\Omega)$, specializes to `Real.tanh` and `Real.sigmoid`, and gives a nonzero witness on `TauCeti.PDE.unitSquareDomain`.

**Main declarations**

- `NeuralNetwork.exists_singleHiddenLayer_contDiff_approx_compact`, `NeuralNetwork.exists_singleHiddenLayer_contDiff_approx_closedBall`.
- `NeuralNetwork.exists_singleHiddenLayer_sobolev_approx`, `NeuralNetwork.exists_singleHiddenLayer_tanh_sobolev_approx`, `NeuralNetwork.exists_singleHiddenLayer_sigmoid_sobolev_approx`, `NeuralNetwork.isBoundedLipschitzDomain_unitSquareDomain`, `NeuralNetwork.exists_unitSquareDomain_h1_witness`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*; [Gühring, Kutyniok & Petersen 2019](https://doi.org/10.1142/s0219530519410021), *Error bounds for approximations with deep ReLU neural networks in Ws,p norms*


### ReLU--Softmax Neural Network Classifiers, Argmax, and Cross-Entropy Loss

`PaperLib.NumericalAnalysis.NeuralNetwork.SoftmaxClassifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SoftmaxClassifier.lean) · 48 public theorems · 9 definitions · 702 lines

Flags: 1 formalization caveat

Finite-width, finite-depth feedforward ReLU neural network classifiers with Softmax output layers built on `NeuralNetwork.ANN`, `NeuralNetwork.relu`, and `PaperLib.InformationTheory.softmax`: maximum layer width bounds, deterministic argmax classification (with invariance under Softmax and the half-gap indicator inequality), cross-entropy loss, width--depth bounded hypothesis classes with countable pointwise-dense separability, and a `[Nontrivial]` non-vacuity witness under standard Lean axioms.

**Main declarations**

- `NeuralNetwork.ANN.maxWidth`, `NeuralNetwork.ANN.paramCount_le_of_maxWidth_le`: maximum layer dimension across `Φ.dims` and the quadratic-in-width parameter count bound.
- `NeuralNetwork.ANN.realizeSoftmax`: ReLU neural network realization composed with `PaperLib.InformationTheory.softmax`, together with positivity, simplex normalization, continuity, and parameter continuity.
- `NeuralNetwork.argmaxClass`, `NeuralNetwork.argmaxClass_softmax`, `NeuralNetwork.le_half_of_argmaxClass_ne`, `NeuralNetwork.half_mul_indicator_argmaxClass_ne_le_one_sub`, `NeuralNetwork.measurable_argmaxClass`: deterministic argmax classifier on `Fin m → ℝ` (`0 < m`), invariance under Softmax, the universal $1/2$ upper bound on misclassified probability coordinates, and Borel measurability.
- `NeuralNetwork.crossEntropyLoss`, `NeuralNetwork.one_sub_le_crossEntropyLoss`, `NeuralNetwork.crossEntropyLoss_softmax_eq`: negative log-likelihood loss $-\ln(p_y)$ and its elementary inequality $1 - p_y \le -\ln(p_y)$.
- `NeuralNetwork.reluLogitClass`, `NeuralNetwork.reluSoftmaxClass`, `NeuralNetwork.reluSoftmaxComponentClass`, `NeuralNetwork.hasCountablePointwiseDense_reluSoftmaxComponentClass`: width--depth bounded ReLU logit, ReLU--Softmax, and component hypothesis classes with countable pointwise-dense separability.
- `NeuralNetwork.exists_reluSoftmaxClassifier_witness`: explicit 2-layer ReLU--Softmax classifier witness in `reluSoftmaxClass 2 2 2 2`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Bartlett, Foster & Telgarsky 2017](https://doi.org/10.48550/arxiv.1706.08498), *Spectrally-normalized margin bounds for neural networks*; [Arora, Basu, Mianjy & Mukherjee 2016](https://doi.org/10.48550/arxiv.1611.01491), *Understanding Deep Neural Networks with Rectified Linear Units*


### Sparse Feedforward ReLU Classes and Simplicial Partitions of Unity

`PaperLib.NumericalAnalysis.NeuralNetwork.SparseReluClass` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SparseReluClass.lean) · 31 public theorems · 11 definitions · 505 lines

Flags: 1 formalization caveat

This module develops quantitative sparsity and parameter-magnitude invariants for feedforward artificial neural networks (`NeuralNetwork.ANN`), introduces the quantitative feedforward ReLU network class `NeuralNetwork.InReluClass` (`\mathcal{F}_{\mathrm{NN}}`), and proves the exact Freudenthal–Kuhn simplicial ReLU hat partition-of-unity identity on unit cubes and Cartesian grids under standard Lean axioms.

**Main declarations**

- **Layer and network sparsity / entry bounds (`namespace NeuralNetwork`)**: `AffineLayer.nonzeroCount`, `AffineLayer.nonzeroCount_eq_nonzeroParamCount`, `AffineLayer.maxAbsEntry`, `AffineLayer.nonzeroCount_le_paramCount`, `AffineLayer.nonzeroCount_le_three_mul`, `AffineLayer.maxAbsEntry_le_iff`, `ANNChain.maxAbsParam`, `ANN.maxAbsParam`, `ANN.zero_le_maxAbsParam`, `ANN.maxAbsParam_le_iff`, `InScalarReluClass`, `InReluClass`.
- **Hypercubes, uniform cell-center grids, and simplicial hat partition of unity**: `hypercube`, `uniformGridCoord`, `gridIndexEquiv`, `uniformGridPoint`, `simplicialHat`, `simplicialHat_nonneg`, `simplicialHat_le_one`, `simplicialHat_eq_zero_of_one_le_abs`, `sum_simplicialHat_unitCube`, `sum_simplicialHat_grid`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*; [Gühring, Kutyniok & Petersen 2019](https://doi.org/10.1142/s0219530519410021), *Error bounds for approximations with deep ReLU neural networks in Ws,p norms*


### Semi-Implicit Spectral Schemes and Constrained Empirical Risk Minimization

`PaperLib.NumericalAnalysis.NeuralNetwork.SpectralOperatorLearning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SpectralOperatorLearning.lean) · 10 public theorems · 8 definitions · 397 lines

This module formalizes semi-implicit Fourier spectral time-stepping schemes with multivariate polynomial nonlinearity (`PaperLib.NeuralNetwork.SemiImplicitSpectralStep`, `PaperLib.NeuralNetwork.SemiImplicitSpectralScheme`) on `UnitAddTorus.TorusEuclideanL2 d_x d_out`, the spectral PDE operator class $\mathsf{S}^{\mathrm{poly}}$ (`PaperLib.NeuralNetwork.InClassSPoly`, following Condition 3.3 of Chandramoorthy, Sanz-Alonso, and Waniorek (2026)) with verification for the negation flow $u \mapsto -u$ (`PaperLib.NeuralNetwork.neg_id_inClassSPoly`), and constrained empirical risk minimization (ERM) over `PaperLib.ProbabilityTheory.empiricalRisk` (`PaperLib.NeuralNetwork.IsConstrainedERM`). All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.NeuralNetwork.SemiImplicitSpectralStep`, `PaperLib.NeuralNetwork.SemiImplicitSpectralStep.apply`, `PaperLib.NeuralNetwork.SemiImplicitSpectralScheme`, `PaperLib.NeuralNetwork.SemiImplicitSpectralScheme.eval`: single-step and multi-step semi-implicit Fourier spectral time integrators on `UnitAddTorus.TorusEuclideanL2 d_x d_out`.
- `PaperLib.NeuralNetwork.InClassSPoly`: operator class $\mathsf{S}^{\mathrm{poly}}$ of operators approximated in $L^2$ to order $O((K + 1)^{-a})$ on bounded Sobolev balls $\mathbb{B}_a(c_a)$ by stable semi-implicit Fourier spectral schemes.
- `PaperLib.NeuralNetwork.IsConstrainedERM`: constrained empirical risk minimizer over a hypothesis class on exact input-output operator pairs.

**Main results**

- `PaperLib.NeuralNetwork.SemiImplicitSpectralStep.torusCosCoeff_apply_of_notMem`, `PaperLib.NeuralNetwork.SemiImplicitSpectralStep.torusSinCoeff_apply_of_notMem`, `PaperLib.NeuralNetwork.SemiImplicitSpectralStep.torusCosCoeff_apply_of_dt_zero`, `PaperLib.NeuralNetwork.SemiImplicitSpectralStep.torusSinCoeff_apply_of_dt_zero`: mode-truncation vanishing and explicit linear-step (`dt = 0`) Fourier coefficient formulas.
- `PaperLib.NeuralNetwork.SemiImplicitSpectralScheme.eval_apply`: realization unfolding for multi-step semi-implicit spectral schemes.
- `PaperLib.NeuralNetwork.inClassSPoly_iff`, `PaperLib.NeuralNetwork.neg_id_inClassSPoly`: unfolding characterization of $\mathsf{S}^{\mathrm{poly}}$ and verification for the negation operator $u \mapsto -u$.
- `PaperLib.NeuralNetwork.isConstrainedERM_def`, `PaperLib.NeuralNetwork.isConstrainedERM_iff`, `PaperLib.NeuralNetwork.isConstrainedERM_empiricalRisk_eq_zero`: definitional equivalences and zero empirical risk whenever the ground-truth operator lies in the hypothesis class.

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Li, Kovachki, Azizzadenesheli et al. 2020](https://doi.org/10.48550/arxiv.2010.08895), *Fourier Neural Operator for Parametric Partial Differential Equations*; [Chandramoorthy, Sanz-Alonso & Waniorek 2026](https://doi.org/10.48550/arxiv.2607.00320), *From Spectral Methods to Sample Complexity Bounds for Fourier Neural Operators*


### Spectral Perturbation Bounds and Positive-Homogeneity Layer Balancing for Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.SpectralPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SpectralPerturbation.lean) · 37 public theorems · 4 definitions · 689 lines

Flags: 1 formalization caveat

This module develops spectral-norm forward bounds, exact inductive and linearized perturbation estimates, positive `1`-homogeneity layer balancing, and a four-layer sharpness counterexample for zero-bias feedforward neural networks (`NeuralNetwork.ANNChain`), following Neyshabur, Bhojanapalli, and Srebro (2018, ICLR).

**Main declarations**

- Zero-bias layer chain constructors: `NeuralNetwork.ANNChain.ofLinearWeights`, `NeuralNetwork.ANNChain.ofUniformWeights`, together with recursion, depth, and realization API.
- Euclidean norm helpers: `NeuralNetwork.norm_toLp_multidimAct_sub_le`, `NeuralNetwork.norm_toLp_multidimAct_le`, `NeuralNetwork.norm_toLp_mulVec_le_spectralNorm`, and `NeuralNetwork.abs_apply_le_norm_toLp`.
- Forward and inductive perturbation bounds: `NeuralNetwork.norm_realize_ofLinearWeights_sub_le`, `NeuralNetwork.norm_realize_ofLinearWeights_le`, and `NeuralNetwork.norm_realize_ofLinearWeights_add_sub_le`.
- Spectral perturbation theorem: `NeuralNetwork.prod_one_add_sub_one_le_exp_one_mul_sum`, `NeuralNetwork.spectral_perturbation_le`, and `NeuralNetwork.spectral_perturbation_le_of_layerwise`.
- Positive `1`-homogeneity and layer balancing: `NeuralNetwork.IsPosHomogeneous`, `NeuralNetwork.isPosHomogeneous_relu`, `NeuralNetwork.lipschitzWith_one_relu`, `NeuralNetwork.realize_ofLinearWeights_smul_input`, `NeuralNetwork.realize_ofLinearWeights_smul_eq`, `NeuralNetwork.realize_ofLinearWeights_smul_eq_of_prod_eq_one`, `NeuralNetwork.balancedWeights`, and `NeuralNetwork.exists_balanced_ofLinearWeights`.
- Sharpness counterexample: `NeuralNetwork.not_spectral_perturbation_of_le_one_four_layers`.

**Sources**: [Ledoux & Talagrand 1991](https://doi.org/10.1007/978-3-642-20212-4), *Probability in Banach Spaces*; [Neyshabur, Bhojanapalli & Srebro 2017](https://doi.org/10.48550/arxiv.1707.09564), *A PAC-Bayesian Approach to Spectrally-Normalized Margin Bounds for Neural Networks*; [Bartlett, Foster & Telgarsky 2017](https://doi.org/10.48550/arxiv.1706.08498), *Spectrally-normalized margin bounds for neural networks*


### Squared-ReLU Patch-Based Signed CNNs, Exact Riesz Gradients, and Cyclic SGD

`PaperLib.NumericalAnalysis.NeuralNetwork.SquaredReluCNN` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SquaredReluCNN.lean) · 64 public theorems · 10 definitions · 766 lines

Flags: 2 formalization caveats

This module develops paper-independent foundations for two-layer patch-based convolutional neural networks with squared rectified linear unit (`reluSq`) activation over a real inner product space, together with their exact Fréchet/Riesz gradients under squared loss, cyclic stochastic gradient descent updates, and proportional-scaling trajectory invariance:

1. **Squared ReLU activation and derivative**: `NeuralNetwork.reluSq` (`z ↦ max(z, 0)^2`) and `NeuralNetwork.reluSqDeriv` (`z ↦ 2 max(z, 0)`), with positivity, monotonicity, positive homogeneity of degree `2` (resp. `1`), global differentiability (`hasDerivAt_reluSq`), continuity, Borel measurability, convexity (`reluSq_ge_add_deriv_mul`), and `2`-smoothness (`reluSq_add_le`).
2. **Binary sign indicator**: `NeuralNetwork.signReal` mapping `Bool` to `{1, -1} ⊂ ℝ`, together with algebraic identities for sums indexed by `Bool`.
3. **Two-layer patch-based signed CNN, squared loss, exact gradient, and cyclic SGD**: `NeuralNetwork.twoLayerCNNBranch`, `NeuralNetwork.twoLayerCNN`, `NeuralNetwork.squaredLoss`, `NeuralNetwork.empiricalSquaredLoss`, `NeuralNetwork.twoLayerCNNSampleGrad`, the exact Riesz gradient theorem `NeuralNetwork.hasGradientAt_squaredLoss_twoLayerCNN`, and cyclic SGD iterates `NeuralNetwork.cyclicSGDStep` and `NeuralNetwork.cyclicSGD` with exact inner-product update identities.
4. **Proportional-scaling trajectory invariance**: `NeuralNetwork.proportional_traj_eq`, `NeuralNetwork.proportional_argmax_preserved`, `NeuralNetwork.proportional_sum_reluSq_eq`, and `NeuralNetwork.proportional_max_reluSq_ratio_eq` for discrete neuron trajectories scaling by a common positive factor across active neurons.
5. **Non-vacuity witness**: `NeuralNetwork.exists_twoLayerCNN_gradient_witness` instantiating the model and gradient on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- Squared ReLU: `NeuralNetwork.reluSq`, `NeuralNetwork.reluSqDeriv`, `NeuralNetwork.reluSq_def`, `NeuralNetwork.reluSqDeriv_def`, `NeuralNetwork.reluSq_zero`, `NeuralNetwork.reluSqDeriv_zero`, `NeuralNetwork.reluSq_nonneg`, `NeuralNetwork.reluSqDeriv_nonneg`, `NeuralNetwork.reluSq_of_nonneg`, `NeuralNetwork.reluSq_of_nonpos`, `NeuralNetwork.reluSqDeriv_of_nonneg`, `NeuralNetwork.reluSqDeriv_of_nonpos`, `NeuralNetwork.reluSq_eq_zero_iff`, `NeuralNetwork.reluSq_pos_iff`, `NeuralNetwork.reluSqDeriv_eq_zero_iff`, `NeuralNetwork.reluSqDeriv_pos_iff`, `NeuralNetwork.reluSq_mono`, `NeuralNetwork.reluSqDeriv_mono`, `NeuralNetwork.reluSq_mul_of_nonneg`, `NeuralNetwork.reluSqDeriv_mul_of_nonneg`, `NeuralNetwork.reluSq_le_sq`, `NeuralNetwork.reluSqDeriv_le_two_mul_abs`, `NeuralNetwork.reluSq_eq_half_mul_deriv`, `NeuralNetwork.hasDerivAt_reluSq`, `NeuralNetwork.deriv_reluSq`, `NeuralNetwork.differentiable_reluSq`, `NeuralNetwork.continuous_reluSq`, `NeuralNetwork.continuous_reluSqDeriv`, `NeuralNetwork.measurable_reluSq`, `NeuralNetwork.measurable_reluSqDeriv`, `NeuralNetwork.reluSq_ge_add_deriv_mul`, `NeuralNetwork.reluSq_add_le`.
- Binary signs: `NeuralNetwork.signReal`, `NeuralNetwork.signReal_def`, `NeuralNetwork.signReal_true`, `NeuralNetwork.signReal_false`, `NeuralNetwork.signReal_not`, `NeuralNetwork.signReal_mul_self`, `NeuralNetwork.signReal_sq`, `NeuralNetwork.abs_signReal`, `NeuralNetwork.signReal_ne_zero`, `NeuralNetwork.signReal_mul_signReal`, `NeuralNetwork.sum_bool_signReal_mul`, `NeuralNetwork.signReal_mul_sum_bool_signReal_mul`.
- Signed CNN, squared loss, gradient, and cyclic SGD: `NeuralNetwork.twoLayerCNNBranch`, `NeuralNetwork.twoLayerCNN`, `NeuralNetwork.squaredLoss`, `NeuralNetwork.empiricalSquaredLoss`, `NeuralNetwork.twoLayerCNNSampleGrad`, `NeuralNetwork.hasGradientAt_squaredLoss_twoLayerCNN`, `NeuralNetwork.cyclicSGDStep`, `NeuralNetwork.cyclicSGD`, `NeuralNetwork.inner_cyclicSGDStep`, `NeuralNetwork.inner_cyclicSGDStep_of_orth`, `NeuralNetwork.inner_cyclicSGDStep_eq_of_nonpos`.
- Proportional-scaling invariance & witness: `NeuralNetwork.proportional_traj_eq`, `NeuralNetwork.proportional_argmax_preserved`, `NeuralNetwork.proportional_sum_reluSq_eq`, `NeuralNetwork.proportional_max_reluSq_ratio_eq`, `NeuralNetwork.exists_twoLayerCNN_gradient_witness`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Klusowski & Barron 2018](https://doi.org/10.1109/tit.2018.2874447), *Approximation by Combinations of ReLU and Squared ReLU Ridge Functions With ℓ¹ and ℓ⁰ Controls*; [Zhou 2019](https://doi.org/10.1016/j.acha.2019.06.004), *Universality of deep convolutional neural networks*


### Hornik–Stinchcombe–White Universal Approximation for General Squashing Activations

`PaperLib.NumericalAnalysis.NeuralNetwork.SquashingUniversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SquashingUniversal.lean) · 13 public theorems · 2 definitions · 850 lines

This module establishes (under standard Lean axioms) the Hornik–Stinchcombe–White (1989) universal approximation theorem for single-hidden-layer zero-outer-bias feedforward neural networks (`NeuralNetwork.ANN.singleHiddenLayerZeroBias` and `NeuralNetwork.ANN.singleHiddenLayerMulti`) with an arbitrary (possibly discontinuous) monotone squashing activation function `σ : ℝ → ℝ` having finite asymptotic limits `a < b` at `-∞` and `+∞`.

**Main declarations**

- **Squashing activations**: `NeuralNetwork.IsSquashingOn`, `NeuralNetwork.isSquashingOn_def`, `NeuralNetwork.IsSquashing`, `NeuralNetwork.isSquashing_def`, `NeuralNetwork.IsSquashingOn.mem_Icc`, `NeuralNetwork.IsSquashingOn.measurable`, `NeuralNetwork.IsSquashingOn.not_isPolynomialFun`, `NeuralNetwork.isSquashing_sigmoid`, `NeuralNetwork.isSquashing_heaviside`.
- **Global uniform staircase approximation of `Real.sigmoid`**: `NeuralNetwork.exists_singleHiddenLayerZeroBias_approx_sigmoid`.
- **Compact uniform universal approximation (Hornik–Stinchcombe–White 1989)**: `NeuralNetwork.exists_singleHiddenLayerZeroBias_squashing_approx_compact`, `NeuralNetwork.exists_singleHiddenLayerMulti_squashing_approx_compact`.
- **Ky Fan / convergence-in-measure universal approximation (Hornik–Stinchcombe–White 1989)**: `NeuralNetwork.exists_singleHiddenLayerZeroBias_squashing_kyFanEDist_lt`, `NeuralNetwork.exists_singleHiddenLayerMulti_squashing_sum_kyFanEDist_lt`.
- **Sharpness witness**: `NeuralNetwork.not_exists_const_squashing_approx_compact`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Cybenko 1989](https://doi.org/10.1007/bf02551274), *Approximation by superpositions of a sigmoidal function*; [Leshno, Lin, Pinkus & Schocken 1993](https://doi.org/10.1016/s0893-6080(05)80131-5), *Multilayer feedforward networks with a nonpolynomial activation function can approximate any function*


### Steerable Message-Passing Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.SteerableMessagePassing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SteerableMessagePassing.lean) · 37 public theorems · 19 definitions · 612 lines

Flags: 1 formalization caveat

Formalizes $\mathrm{O}(d)$-steerable representations, equivariant maps, bilinear Clebsch--Gordan tensor-product contractions, position-dependent $\mathrm{E}(d)$-equivariant message-passing layers (`NeuralNetwork.SteerableMPNNLayer`), and cluster pooling/copy-back extension on Euclidean spaces.

**Main declarations**

- `NeuralNetwork.orthOfLinearIsometryEquiv`, `NeuralNetwork.affineOrthPart`: group maps extracting orthogonal parts of Euclidean linear and affine isometries.
- `NeuralNetwork.vecOrthogonalRep`, `NeuralNetwork.harmonicOrthogonalRep`: $\ell = 1$ vector and degree-$\ell$ spherical harmonic $\mathrm{O}(d)$ representations.
- `NeuralNetwork.IsRepEquivariant`, `NeuralNetwork.bilinearIntertwiningMap`, `NeuralNetwork.scalarVecClebschGordan`, `NeuralNetwork.vecScalarClebschGordan`, `NeuralNetwork.vecInnerClebschGordan`, `NeuralNetwork.directSumClebschGordan`: representation equivariance API and bilinear Clebsch--Gordan contractions.
- `NeuralNetwork.ballNeighbors`, `NeuralNetwork.SteerableMPNNLayer`, `NeuralNetwork.steerableMeanPool`, `NeuralNetwork.steerableCopyBack`: Euclidean message-passing layers and cluster pooling/copy-back operators with full $\mathrm{E}(d)$-equivariance.

**Sources**: Rudin 1991, *Functional Analysis*; [Thomas, Smidt, Kearnes et al. 2018](https://doi.org/10.48550/arxiv.1802.08219), *Tensor field networks: Rotation- and translation-equivariant neural networks for 3D point clouds*; [Brandstetter, Hesselink, Pol et al. 2021](https://doi.org/10.48550/arxiv.2110.02905), *Geometric and Physical Quantities Improve E(3) Equivariant Message Passing*


### Gradient Symplectic Neural Networks (G-SympNets)

`PaperLib.NumericalAnalysis.NeuralNetwork.SymplecticNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/SymplecticNetwork.lean) · 119 public theorems · 23 definitions · 1,098 lines

Reusable formalization (under standard Lean axioms) of Gradient Symplectic Neural Networks (G-SympNets, Jin–Zhang–Zhu–Tang–Karniadakis 2020) over finite-dimensional Euclidean phase spaces `EuclideanSpace ℝ (Fin n) × EuclideanSpace ℝ (Fin n)` and general real inner product phase spaces `E × E`, built on the coordinatewise multidimensional activation `NeuralNetwork.multidimAct` from `PaperLib.NumericalAnalysis.NeuralNetwork.Defs` and its regularity from `PaperLib.NumericalAnalysis.NeuralNetwork.PhysicsInformed`.

**Main declarations**

- **Gradient activation modules**: `NeuralNetwork.gradModule`, `NeuralNetwork.gradModule_def`, `NeuralNetwork.gradModule_apply`, `NeuralNetwork.gradModule_apply_eq_sum`, `NeuralNetwork.continuous_gradModule`, `NeuralNetwork.contDiff_gradModule`, `NeuralNetwork.hasGradientAt_gradModule_potential`, `NeuralNetwork.hasFDerivAt_gradModule`, `NeuralNetwork.isSelfAdjoint_fderiv_gradModule`, `NeuralNetwork.inner_fderiv_gradModule_symm`, `NeuralNetwork.differentiableAt_gradModule`, `NeuralNetwork.differentiable_gradModule`.
- **Gradient shear maps on phase space**: `NeuralNetwork.sympUp`, `NeuralNetwork.sympLow`, `NeuralNetwork.sympUpInv`, `NeuralNetwork.sympLowInv`, `NeuralNetwork.sympUpInv_sympUp`, `NeuralNetwork.sympUp_sympUpInv`, `NeuralNetwork.sympLowInv_sympLow`, `NeuralNetwork.sympLow_sympLowInv`, `NeuralNetwork.sympUpEquiv`, `NeuralNetwork.sympLowEquiv`, `NeuralNetwork.sympUpHomeomorph`, `NeuralNetwork.sympLowHomeomorph`, `NeuralNetwork.contDiff_sympUp`, `NeuralNetwork.contDiff_sympLow`, `NeuralNetwork.contDiff_sympUpInv`, `NeuralNetwork.contDiff_sympLowInv`, `NeuralNetwork.isCanonicalMap_sympUp_iff`, `NeuralNetwork.isCanonicalMap_sympUp`, `NeuralNetwork.isCanonicalMap_sympLow_iff`, `NeuralNetwork.isCanonicalMap_sympLow`, `NeuralNetwork.isCanonicalMap_sympUpInv`, `NeuralNetwork.isCanonicalMap_sympLowInv`.
- **G-SympNet shear layers and compositions**: `NeuralNetwork.SympLayerKind`, `NeuralNetwork.GSympLayer`, `NeuralNetwork.GSympLayer.up`, `NeuralNetwork.GSympLayer.low`, `NeuralNetwork.GSympLayer.eval`, `NeuralNetwork.GSympLayer.evalInv`, `NeuralNetwork.GSympLayer.evalInv_eval`, `NeuralNetwork.GSympLayer.eval_evalInv`, `NeuralNetwork.GSympLayer.equiv`, `NeuralNetwork.GSympLayer.homeomorph`, `NeuralNetwork.GSympLayer.contDiff_eval`, `NeuralNetwork.GSympLayer.contDiff_evalInv`, `NeuralNetwork.GSympLayer.isCanonicalMap_eval`, `NeuralNetwork.GSympLayer.isCanonicalMap_evalInv`, `NeuralNetwork.GSympNet`, `NeuralNetwork.GSympNet.IsAlternating`, `NeuralNetwork.GSympNet.eval`, `NeuralNetwork.GSympNet.evalInv`, `NeuralNetwork.GSympNet.evalInv_eval`, `NeuralNetwork.GSympNet.eval_evalInv`, `NeuralNetwork.GSympNet.equiv`, `NeuralNetwork.GSympNet.homeomorph`, `NeuralNetwork.GSympNet.contDiff_eval`, `NeuralNetwork.GSympNet.contDiff_evalInv`, `NeuralNetwork.GSympNet.isCanonicalMap_eval`, `NeuralNetwork.GSympNet.isCanonicalMap_evalInv`, `NeuralNetwork.GSympNet.contDiff_eval_tanh`, `NeuralNetwork.GSympNet.contDiff_evalInv_tanh`, `NeuralNetwork.GSympNet.isCanonicalMap_tanh`, `NeuralNetwork.GSympNet.isCanonicalMap_evalInv_tanh`, `NeuralNetwork.GSympNet.isHamiltonianODECurveOn_comp_iff`.
- **Non-vacuity and sharpness witnesses**: `NeuralNetwork.exists_nontrivial_alternating_tanh_gSympNet`, `NeuralNetwork.not_isCanonicalMap_nonsymmetric_linear_shear`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Jin, Zhang, Zhu et al. 2020](https://doi.org/10.1016/j.neunet.2020.08.017), *SympNets: Intrinsic structure-preserving symplectic networks for identifying Hamiltonian systems*


### Grid Discretization off a Trifling Set and Constant-Depth ReLU Table Lookup

`PaperLib.NumericalAnalysis.NeuralNetwork.TableLookup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TableLookup.lean) · 41 public theorems · 16 definitions · 1,084 lines

Flags: 1 formalization caveat

This module constructs two core ingredients for minimax-optimal deep ReLU approximation:

1. **Grid discretization off a trifling set**: the 1D and `z`-dimensional trifling sets `triflingSet1D`, `triflingSet` with Lebesgue measure bounds `volume_triflingSet1D_le` and `volume_triflingSet_le`, the depth-2 stair network `ANN.stepCoordRelu`, and the depth-2 multivariate grid-index and local-offset network `ANN.gridDiscretizeRelu` (with parameter count linear in `K`).
2. **Constant-depth exact `W × W` table lookup**: the depth-5 multi-output lookup network `ANN.multiTableLookupRelu` (`ℝ¹ → ℝ^M`, parameter count `O((M + 1) * W^2)`) and its scalar specialization `ANN.tableLookupRelu` (`ℝ¹ → ℝ¹`, hidden width `≤ 4 * W + 2`).

**Main declarations**

- Unit cube and trifling sets: `NeuralNetwork.unitCube`, `NeuralNetwork.triflingSet1D`, `NeuralNetwork.volume_triflingSet1D_le`, `NeuralNetwork.triflingSet`, `NeuralNetwork.volume_triflingSet_le`, `NeuralNetwork.gridIdx`, `NeuralNetwork.flatGridIndex`, `NeuralNetwork.decodeGridIndex`.
- Discretization networks: `NeuralNetwork.ANN.stepCoordRelu`, `NeuralNetwork.ANN.realizeAt_stepCoordRelu`, `NeuralNetwork.ANN.gridDiscretizeRelu`, `NeuralNetwork.ANN.realizeAt_gridDiscretizeRelu`.
- Table-lookup networks: `NeuralNetwork.ANN.multiTableLookupRelu`, `NeuralNetwork.ANN.realizeAt_multiTableLookupRelu`, `NeuralNetwork.ANN.tableLookupRelu`, `NeuralNetwork.ANN.realizeAt_tableLookupRelu`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Shen, Yang & Zhang 2019](https://doi.org/10.1016/j.neunet.2019.07.011), *Nonlinear approximation via compositions*; [Shen, Yang & Zhang 2020](https://doi.org/10.4208/cicp.oa-2020-0149), *Deep Network Approximation Characterized by Number of Neurons*; [Shen, Yang & Zhang 2021](https://doi.org/10.1016/j.matpur.2021.07.009), *Optimal approximation rate of ReLU networks in terms of width and depth*


### Tanh Neural Network Polynomial Approximation and Sparse Parameter Algebra

`PaperLib.NumericalAnalysis.NeuralNetwork.TanhApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TanhApproximation.lean) · 64 public theorems · 10 definitions · 1,240 lines

This module develops nonzero parameter counting for feedforward artificial neural networks (`NeuralNetwork.ANN`) under parallelization, sparse matrix composition, equal-depth summation, output scaling, and activation-separated concatenation, together with higher-order sigmoid derivative polynomials, forward-difference error bounds, and uniform approximation of univariate polynomials on compact intervals by single-hidden-layer `Real.tanh` networks.

**Main declarations**

- **Nonzero parameter count and chain combinators (`namespace NeuralNetwork`)**: `NeuralNetwork.AffineLayer.nonzeroParamCount`, `NeuralNetwork.ANNChain.nonzeroParamCount`, `NeuralNetwork.ANN.nonzeroParamCount`, `NeuralNetwork.ANN.nonzeroParamCount_le_paramCount`, `NeuralNetwork.ANN.nonzeroParamCount_parallelize`, `NeuralNetwork.ANN.nonzeroParamCount_parallel₂`, `NeuralNetwork.AffineLayer.nonzeroParamCount_comp_le_of_row_card_le_one`, `NeuralNetwork.AffineLayer.nonzeroParamCount_comp_le_add_one`, `NeuralNetwork.AffineLayer.nonzeroParamCount_comp_le_add_outDim`, `NeuralNetwork.ANN.nonzeroParamCount_sumANN_comp_le`, `NeuralNetwork.ANN.nonzeroParamCount_sumSameLength_le`, `NeuralNetwork.ANN.nonzeroParamCount_scalarMul_le`, `NeuralNetwork.ANNChain.concatAct`, `NeuralNetwork.ANN.chainAct`.
- **Higher-order sigmoid derivatives (`namespace Real`)**: `Real.sigmoidDerivPoly`, `Real.iteratedDeriv_sigmoid_eq_eval`, `Real.natDegree_sigmoidDerivPoly`, `Real.leadingCoeff_sigmoidDerivPoly`, `Real.exists_forall_iteratedDeriv_sigmoid_ne_zero`, `Real.sigmoid_eq_one_add_tanh_div_two`.
- **Forward differences and polynomial approximation (`namespace NeuralNetwork`)**: `NeuralNetwork.fwdDiff`, `NeuralNetwork.fwdDiff_eq_sum`, `NeuralNetwork.abs_fwdDiff_sub_pow_mul_iteratedDeriv_le`, `NeuralNetwork.exists_tanh_ann_approx_polynomial_Icc`, `NeuralNetwork.exists_tanh_ann_approx_polynomial`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [De Ryck, Lanthaler & Mishra 2021](https://doi.org/10.1016/j.neunet.2021.08.015), *On the approximation of functions by tanh neural networks*; [Anastassiou 2010](https://doi.org/10.1016/j.mcm.2010.11.072), *Univariate hyperbolic tangent neural network approximation*


### Tanh Neural Network Exponential, Trigonometric, and Parallel Product-Sum Approximation

`PaperLib.NumericalAnalysis.NeuralNetwork.TanhFunctionApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TanhFunctionApprox.lean) · 12 public theorems · 0 definitions · 1,170 lines

This module builds on `PaperLib.NumericalAnalysis.NeuralNetwork.TanhApproximation` to establish exponential Bernstein-ellipse convergence rates for `Real.tanh` networks approximating `t ↦ Real.exp (-a * t)` and `x ↦ Real.sin (ω * x)` on `[0, 1]`, constant-size width-3 depth-2 `Real.tanh` multiplication networks (`13` parameters, at most `11` nonzero parameters), parallel product and product-sum assembly with additive nonzero parameter bounds, and concrete positive and negative sharpness witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- **Bernstein-ellipse exponential and sine approximation**: `NeuralNetwork.exists_tanh_ann_approx_exp_neg`, `NeuralNetwork.exists_tanh_ann_approx_sin`.
- **Scalar multiplication and parallel assembly**: `NeuralNetwork.exists_tanh_ann_approx_mul`, `NeuralNetwork.exists_tanh_ann_approx_parallel_mul`, `NeuralNetwork.exists_tanh_ann_approx_parallel_mul_sum`.
- **Positive benchmarks and sharpness witnesses**: `NeuralNetwork.tanh_strictMono_and_abs_lt_one`, `NeuralNetwork.exists_tanh_ann_approx_sin_concrete`, `NeuralNetwork.exists_tanh_ann_approx_exp_neg_concrete`, `NeuralNetwork.exists_tanh_ann_approx_mul_unit`, `NeuralNetwork.no_singleLayer_ann_approx_quadratic`, `NeuralNetwork.no_singleLayer_ann_approx_sin`, `NeuralNetwork.no_zeroBias_tanh_ann_approx_one`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [De Ryck, Lanthaler & Mishra 2021](https://doi.org/10.1016/j.neunet.2021.08.015), *On the approximation of functions by tanh neural networks*; [Anastassiou 2011](https://doi.org/10.1016/j.camwa.2010.12.029), *Multivariate hyperbolic tangent neural network approximation*


### Tensor Programs with Nonlinear Outer Products

`PaperLib.NumericalAnalysis.NeuralNetwork.TensorProgram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TensorProgram.lean) · 152 public theorems · 70 definitions · 1,493 lines

Flags: 1 formalization caveat

Syntax, finite-width evaluation semantics, uniformization, stochastic setups, ket limit realizations, outer product operators, and Master Theorem / `abcd`-parameterization interfaces. Reverse-mode backpropagation extensions live in `PaperLib.NumericalAnalysis.NeuralNetwork.TensorProgramBackprop`.

**Public declarations** (extracted from source; the module docstring lists none)

`NexorTHeader`, `NexorTBody`, `NexorTInit`, `NexorTExecState`, `NexorTInit.toExecState`, `NexorTInit.toExecState_vecs`, `NexorTInit.toExecState_scalars`, `append`, `nil_append`, `avg_append`, `matMul_append`, `outerNonlin_append`, `append_nil`, `nv_le`, `ns_le`, `numMatMuls`, `eval`, `numMatMuls_nil`, `numMatMuls_avg`, `numMatMuls_matMul`, `numMatMuls_outerNonlin`, `eval_nil`, `eval_avg`, `eval_matMul`, `eval_outerNonlin`, `append_assoc`, `numMatMuls_append`, `eval_append`, `eval_prefix`, `NexorTProgram`, `extend`, `extend_header`, `extend_outVecs`, `extend_outScalars`, `extend_body`, `eval`, `eval_apply`, `evalVecs`, `evalVecs_apply`, `evalScalars` …

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Yang 2019](https://doi.org/10.48550/arxiv.1910.12478), *Tensor Programs I: Wide Feedforward or Recurrent Neural Networks of Any Architecture are Gaussian Processes*; [Yang 2020](https://doi.org/10.48550/arxiv.2006.14548), *Tensor Programs II: Neural Tangent Kernel for Any Architecture*; [Yang 2020](https://doi.org/10.48550/arxiv.2009.10685), *Tensor Programs III: Neural Matrix Laws*; [Yang, Hu, Babuschkin et al. 2022](https://doi.org/10.48550/arxiv.2203.03466), *Tensor Programs V: Tuning Large Neural Networks via Zero-Shot Hyperparameter Transfer*


### Reverse-Mode Backpropagation for Tensor Programs

`PaperLib.NumericalAnalysis.NeuralNetwork.TensorProgramBackprop` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TensorProgramBackprop.lean) · 27 public theorems · 18 definitions · 955 lines

Reverse-mode automatic differentiation extensions (`backpropTail`, `backpropProgram`) of tensor programs (`NeuralNetwork.NexorTProgram`), preserving the `NetsorT` fragment, pseudo-Lipschitz nonlinearity regularity (from `HasPseudoLipschitzDerivNonlins`), and polynomial smoothness (from `HasPolySmoothNonlins`), together with a concrete width-2 differentiation witness on `twoStepNetsorT`.

**Public declarations** (extracted from source; the module docstring lists none)

`BackpropProgram`, `BackpropTail`, `BackpropInitVecsResult`, `backpropInitVecs`, `backpropInitVecs_zero`, `backpropInitVecs_succ`, `BackpropInitScalarsResult`, `backpropInitScalars`, `backpropInitScalars_zero`, `backpropInitScalars_succ`, `BackpropOuterVecsResult`, `backpropOuterVecs`, `backpropOuterVecs_zero`, `backpropOuterVecs_succ`, `BackpropOuterScalarsResult`, `backpropOuterScalars`, `backpropOuterScalars_zero`, `backpropOuterScalars_succ`, `BackpropBodyResult`, `backpropBody`, `backpropBody_nil`, `backpropBody_avg`, `backpropBody_matMul`, `backpropBody_outerNonlin`, `backpropTail`, `backpropTail_def`, `backpropProgram`, `backpropProgram_prog_header`, `backpropProgram_prog_outVecs`, `backpropProgram_prog_outScalars`, `backpropProgram_prog_body`, `backpropProgram_dVec`, `backpropProgram_dScalar`, `eval_backpropTail_prefix`, `isNetsorTBody_backpropTail`, `isNetsorT_backpropProgram`, `hasPseudoLipschitzNonlins_backpropTail`, `hasPseudoLipschitzNonlins_backpropProgram`, `hasPolySmoothNonlins_backpropTail`, `hasPolySmoothNonlins_backpropProgram` …

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Yang 2020](https://doi.org/10.48550/arxiv.2006.14548), *Tensor Programs II: Neural Tangent Kernel for Any Architecture*; [Yang 2020](https://doi.org/10.48550/arxiv.2009.10685), *Tensor Programs III: Neural Matrix Laws*


### Hard-Threshold Activation Pruning, Sparsity, and Complexity Reduction

`PaperLib.NumericalAnalysis.NeuralNetwork.ThresholdPruning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/ThresholdPruning.lean) · 78 public theorems · 20 definitions · 989 lines

This module develops hard-thresholded scalar activations `ThresholdPruning.hardThresholdActivation σ ε`, the thresholded rectified linear unit `ThresholdPruning.thresholdReLU ε`, finite-vector sparsity counts and sparsity ratios, active-support matrix-vector evaluation, and multilayer threshold-pruned feedforward networks `FeedforwardNet.evalThresholdLayer`. It proves exact sparsity monotonicity and strict sparsity gains, reduction of active scalar multiplications relative to the dense weight count `FeedforwardNet.weightCount`, vanishing of parameter derivatives on pruned neurons, and uniform multilayer approximation-error bounds for threshold-pruned ReLU networks. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.NeuralNetwork.ThresholdPruning.relu`: rectified linear unit `x ↦ max 0 x`.
- `PaperLib.NeuralNetwork.ThresholdPruning.hardThresholdActivation`: pruned activation setting inputs `x ≤ ε` to `0` and retaining `σ x` for `x > ε`.
- `PaperLib.NeuralNetwork.ThresholdPruning.thresholdReLU`: thresholded ReLU `hardThresholdActivation id ε`.
- `PaperLib.NeuralNetwork.ThresholdPruning.zeroSupport`, `PaperLib.NeuralNetwork.ThresholdPruning.activeSupport`, `PaperLib.NeuralNetwork.ThresholdPruning.zeroCount`, `PaperLib.NeuralNetwork.ThresholdPruning.activeCount`, `PaperLib.NeuralNetwork.ThresholdPruning.sparsityRatio`: zero and nonzero index sets, counts, and sparsity fraction of a finite real vector.
- `PaperLib.NeuralNetwork.ThresholdPruning.activeEdgeSupport`, `PaperLib.NeuralNetwork.ThresholdPruning.activeEdgeCount`: set and count of nonzero scalar products `W j u * a u` in a dense matrix-vector multiplication.
- `PaperLib.NeuralNetwork.ThresholdPruning.thresholdLayer`: single affine layer followed by neuronwise hard-thresholded activation.
- `PaperLib.NeuralNetwork.FeedforwardNet.evalThresholdLayer`, `PaperLib.NeuralNetwork.FeedforwardNet.preActivationThreshold`, `PaperLib.NeuralNetwork.FeedforwardNet.evalThreshold`, `PaperLib.NeuralNetwork.FeedforwardNet.evalThresholdFrom`, `PaperLib.NeuralNetwork.FeedforwardNet.activeMulCount`: multilayer threshold-pruned forward pass and total active scalar weight-activation multiplication count.

**Main results**

- `PaperLib.NeuralNetwork.ThresholdPruning.abs_relu_sub_thresholdReLU_le`, `PaperLib.NeuralNetwork.ThresholdPruning.relu_sub_thresholdReLU_self`: sharp uniform error bound `|relu x - thresholdReLU ε x| ≤ ε`, attained at `x = ε`.
- `PaperLib.NeuralNetwork.ThresholdPruning.abs_sub_hardThresholdActivation_le`: uniform bound `|σ x - hardThresholdActivation σ ε x| ≤ σ ε` for monotone activations nonnegative on `(-∞, ε]`.
- `PaperLib.NeuralNetwork.ThresholdPruning.hasDerivAt_hardThresholdActivation_of_lt`, `PaperLib.NeuralNetwork.ThresholdPruning.hasDerivAt_hardThresholdActivation_of_gt`, `PaperLib.NeuralNetwork.ThresholdPruning.not_continuousAt_hardThresholdActivation`: local derivatives off the threshold `ε` and jump discontinuity at `ε` when `σ ε ≠ 0`.
- `PaperLib.NeuralNetwork.ThresholdPruning.zeroCount_thresholdLayer_mono`, `PaperLib.NeuralNetwork.ThresholdPruning.zeroCount_thresholdLayer_lt`, `PaperLib.NeuralNetwork.ThresholdPruning.zeroCount_thresholdLayer_sigmoid_pos`: threshold monotonicity and strict sparsity increase for pruned layers (and over unpruned ReLU and sigmoid layers).
- `PaperLib.NeuralNetwork.FeedforwardNet.activeMulCount_add_pruned_le_weightCount`, `PaperLib.NeuralNetwork.FeedforwardNet.activeMulCount_lt_weightCount_of_pruned_activation`: multilayer active-multiplication upper bound and strict computational complexity reduction.
- `PaperLib.NeuralNetwork.FeedforwardNet.abs_evalThresholdLayer_uniform_relu_sub_le`, `PaperLib.NeuralNetwork.FeedforwardNet.exists_pos_threshold_uniform_relu_approx`: explicit Lipschitz error propagation and arbitrary uniform accuracy preservation for threshold-pruned multilayer ReLU networks.

**Sources**: [Anthony & Bartlett 1999](https://doi.org/10.1017/cbo9780511624216), *Neural Network Learning: Theoretical Foundations*


### Two-Layer Neural Tangent Kernel: Parameter Spaces, Empirical Gram Matrices, and Population Blocks

`PaperLib.NumericalAnalysis.NeuralNetwork.TwoLayerNTK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TwoLayerNTK.lean) · 115 public theorems · 28 definitions · 981 lines

Flags: 1 formalization caveat

This module formalizes the Euclidean parameter geometry, forward evaluation, empirical tangent Gram matrix, gradient descent iteration, and population Neural Tangent Kernel (NTK) block decomposition for two-layer neural networks using standard Lean axioms.

**Main declarations**

- **Parameter spaces**: `HiddenParam`, `NeuronParam`, `NetworkParam`, `HiddenParam.weight`, `HiddenParam.bias`, `NeuronParam.hidden`, `NeuronParam.outWeight`, `hiddenProj`, `outWeightProj`, `hiddenMarginal`, inner-product/norm splittings, `finrank_*`, `paramTube`, `isCompact_paramTube`.
- **Two-layer network**: `ridgeFunc`, `evalNeuron`, `evalNetwork`, `evalNeuron_eq_sum_ridgeFunc`, `evalNetwork_eq_sum_ridgeFunc`, `contDiff_ridgeFunc`, `contDiff_evalNeuron`, `contDiff_evalNetwork`.
- **Loss, tangent Gram matrix, and GD**: `residual`, `squaredLoss`, `tangentGramMatrix`, `gdStep`, `gdIter`, `tangentGramMatrix_isHermitian`, `tangentGramMatrix_posSemidef`, `gradient_squaredLoss`.
- **Per-neuron and population NTK blocks**: `perNeuronPred`, `gradient_perNeuronPred`, `tangentGramMatrix_perNeuronPred`, `neuronObs`, `outWeightProj_gradient_neuronObs`, `inner_gradient_neuronObs`, `populationNTK`, `populationHiddenNTK`, `populationOutputNTK`, `populationNTK_posSemidef`, `populationHiddenNTK_posSemidef`, `populationOutputNTK_posSemidef`, `populationNTK_eq_add`, `populationNTK_sub_output_posSemidef`, `populationNTK_sub_hidden_posSemidef`, `le_minEigenvalue_populationNTK`, `populationNTK_posDef_of_output_posDef`, `populationNTK_posDef_of_hidden_posDef`.
- **Witnesses**: `evalNetwork_width_one`, `evalNetwork_width_one_id_witness`, `populationOutputNTK_dirac_posDef_witness`, `populationNTK_dirac_posDef_witness`.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Jacot, Gabriel & Hongler 2018](https://doi.org/10.48550/arxiv.1806.07572), *Neural Tangent Kernel: Convergence and Generalization in Neural Networks*; [Du, Zhai, Poczos & Singh 2018](https://doi.org/10.48550/arxiv.1810.02054), *Gradient Descent Provably Optimizes Over-parameterized Neural Networks*


### Two-Layer Neural Networks, Canonical ReLU Representations, Clipping, and Subset Lipschitz

`PaperLib.NumericalAnalysis.NeuralNetwork.TwoLayerNet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/TwoLayerNet.lean) · 41 public theorems · 11 definitions · 695 lines

Flags: 1 formalization caveat

Seminorms

**Main declarations**

- `NeuralNetwork.clipReal`, `NeuralNetwork.clipReal_def`, `NeuralNetwork.clipReal_mem_Icc`, `NeuralNetwork.abs_clipReal_le_one`, `NeuralNetwork.lipschitzWith_clipReal`, `NeuralNetwork.sq_clipReal_sub_le_of_abs_le_one`, `NeuralNetwork.clipReal_eq_self_of_abs_le_one`, `NeuralNetwork.clipReal_zero`.
- `NeuralNetwork.relu_one`, `NeuralNetwork.relu_neg_eq`.
- `Metric.eLipOn`, `Metric.lipOn`, `Metric.eLipOn_def`, `Metric.lipOn_def`, `Metric.lipOn_nonneg`, `Metric.eLipOn_le_iff`, `Metric.lipschitzOnWith_iff_eLipOn_le`, `Metric.edist_le_eLipOn_mul`, `Metric.dist_le_lipOn_mul_of_ne_top`, `Metric.dist_le_of_eLipOn_le_ofReal`, `Metric.eLipOn_mono`, `Metric.eLipOn_congr`, `Metric.eLipOn_comp_le`, `Metric.eLipOn_const`, `Metric.eLipOn_add_le`, `Metric.eLipOn_smul_le`, `Metric.eLipOn_ne_top_iff_exists_lipschitzOnWith`.
- `NeuralNetwork.TwoLayerNet`, `NeuralNetwork.TwoLayerNet.evalFn`, `NeuralNetwork.TwoLayerNet.evalFn_def`, `NeuralNetwork.TwoLayerNet.evalFn_apply`, `NeuralNetwork.TwoLayerNet.evalFn_zero_width`, `NeuralNetwork.TwoLayerNet.continuous_evalFn`, `NeuralNetwork.TwoLayerNet.lipschitzWith_evalFn`.
- `NeuralNetwork.CanonicalReLUNet`, `NeuralNetwork.CanonicalReLUNet.evalFn`, `NeuralNetwork.CanonicalReLUNet.evalFn_def`, `NeuralNetwork.CanonicalReLUNet.evalFn_apply`, `NeuralNetwork.CanonicalReLUNet.IsBallCanonical`, `NeuralNetwork.CanonicalReLUNet.IsSphereCanonical`, `NeuralNetwork.CanonicalReLUNet.toTwoLayerNet`, `NeuralNetwork.CanonicalReLUNet.toTwoLayerNet_evalFn_relu`, `NeuralNetwork.exists_nontrivial_canonicalReLUNet_ball`, `NeuralNetwork.exists_nontrivial_canonicalReLUNet_sphere`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Barron 1993](https://doi.org/10.1109/18.256500), *Universal approximation bounds for superpositions of a sigmoidal function*; [Siegel & Xu 2020](https://doi.org/10.1016/j.neunet.2020.05.019), *Approximation rates for neural networks with general activation functions*


### Global Uniform ReLU Cube Approximation

`PaperLib.NumericalAnalysis.NeuralNetwork.UniformApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/UniformApproximation.lean) · 16 public theorems · 4 definitions · 1,104 lines

This module establishes global uniform approximation of interior `C^{s, α}` functions on the unit cube `[0, 1]^z` by deep ReLU neural networks, eliminating the Lebesgue-small trifling set via shifted-grid median aggregation (`NeuralNetwork.ANN.medianRelu`).

**Main declarations**

- `NeuralNetwork.closedCube`, `NeuralNetwork.openCube`, `NeuralNetwork.openCubeOpens`: symmetric closed and open cubes `[-R, R]^z` and `(-R, R)^z` in `EuclideanSpace ℝ (Fin z)`, together with convexity, openness, and inclusion lemmas.
- `NeuralNetwork.InInteriorCkHolderClass`, `NeuralNetwork.exists_inInteriorCkHolderClass`, `NeuralNetwork.exists_not_inInteriorCkHolderClass`: interior `C^{s, α}` smoothness class on `[0, 1]^z` with operator-norm derivative bounds and non-vacuity/negation witnesses.
- `NeuralNetwork.taylor_remainder_interiorCkHolder`: boundary-inclusive multivariate Taylor remainder estimate for `InInteriorCkHolderClass` up to all boundary points of `[0, 1]^z`.
- `NeuralNetwork.exists_ann_interiorCkHolder_uniform_approx`: global uniform ReLU cube approximation theorem on all of `[0, 1]^z` with depth `O_{z, s}(m + 1)`, parameter count `O_{z, s}(K ^ z + m + 1)`, global output bound `B₀`, and uniform error `O_{z, s}(B₀ * (K ^ (-(s + α)) + 4⁻¹ ^ m))`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Yarotsky 2018](https://doi.org/10.48550/arxiv.1802.03620), *Optimal approximation of continuous functions by very deep ReLU networks*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*


### Everywhere-Uniform Deep ReLU Approximation via Hat Partitions of Unity

`PaperLib.NumericalAnalysis.NeuralNetwork.UniformApproximationExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/UniformApproximationExt.lean) · 56 public theorems · 15 definitions · 1,452 lines

Flags: 1 formalization caveat

This module establishes everywhere-uniform deep ReLU neural network approximation of multivariate `λ`-Hölder functions on `[0, 1]^z` and bounded boxes `[-R, R]^z`, eliminating the trifling-set exceptional region via tensor-product ReLU hat partitions of unity and zero-preserving Yarotsky multiplication.

**Main definitions and theorems**

- `NeuralNetwork.ANN.multiHatRelu`, `NeuralNetwork.ANN.localScaledTaylorRelu`, `NeuralNetwork.ANN.localPairBranchRelu`, `NeuralNetwork.ANN.localTaylorHatRelu`: local multi-dimensional hat-partition Taylor networks on `unitCube z` with exact inactive-cell vanishing `ANN.realizeAt_localTaylorHatRelu_eq_zero_of_multiHatFun_eq_zero` and local accuracy `ANN.abs_realizeAt_localTaylorHatRelu_sub_le`.
- `NeuralNetwork.ANN.holderHatApproxRelu`, `NeuralNetwork.ANN.abs_realizeEuclidScalar_holderHatApproxRelu_sub_le`: global ReLU hat-partition Taylor network and its explicit pointwise error bound everywhere on `unitCube z`.
- `NeuralNetwork.exists_ann_holder_uniform_approx`: everywhere-uniform deep ReLU approximation of `InHolderClass z lam B₀` on `unitCube z` to accuracy `ε ∈ (0, 1]` with depth `O_{z, lam, B₀}(log (1 / ε) + 1)` and hidden width `O_{z, lam, B₀}(ε ^ (-z / lam) * (log (1 / ε) + 1))`.
- `NeuralNetwork.closedBox`, `NeuralNetwork.cubeToBox`, `NeuralNetwork.boxToCube`, `NeuralNetwork.ANN.stackBoxScalarNets`, `NeuralNetwork.exists_uniform_relu_arch_approx`: uniform-architecture `(D, W)` vector-valued approximation of `m`-tuples of `λ`-Hölder functions on `[-R, R]^z`.
- Concrete positive witnesses (`hat1DRelu_partition_witness`, `sqNormFun_inHolderClass`, `exists_ann_approx_sqNorm`) and negative failure witnesses (`yarotskySquareRelu_failure_outside_unitInterval`, `hatApprox_failure_outside_unitCube`, `exists_single_layer_not_uniform_pad_narrow`).

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Lu, Shen, Yang & Zhang 2021](https://doi.org/10.1137/20m134695x), *Deep Network Approximation for Smooth Functions*; [Petersen & Voigtlaender 2018](https://doi.org/10.1016/j.neunet.2018.08.019), *Optimal approximation of piecewise smooth functions using deep ReLU neural networks*


### Compact Universal Approximation for Feedforward ReLU Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.UniversalApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/UniversalApprox.lean) · 7 public theorems · 4 definitions · 620 lines

This module establishes, unconditionally under standard Lean axioms, uniform universal approximation on compact sets by depth-2 feedforward ReLU artificial neural networks (`NeuralNetwork.ANN` with activation `NeuralNetwork.relu`):

1. **One-dimensional uniform approximation on `[a, b]`**: `NeuralNetwork.exists_ann_relu_approx_Icc` constructs, for every continuous function `g` on a compact interval `Set.Icc a b` (`a ≤ b`) and every `ε > 0`, a depth-2 ReLU `ANN` with `inDim = 1`, `outDim = 1`, and strictly positive layer dimensions (`HasPosDims`) approximating `g` uniformly within `ε` on `Set.Icc a b`, via uniform-mesh polygonal interpolation and `FreeKnotSpline`.
2. **Multivariate compact universal approximation**: combining Stone–Weierstrass polynomial density on compact subsets of `EuclideanSpace ℝ (Fin d)`, smooth `Real.tanh` shallow synthesis from `ShallowNetwork.exists_eval_tanh_iteratedFDeriv_sub_lt`, 1D depth-2 ReLU approximation of `Real.tanh` on a bounding interval `[-R, R]`, and equal-depth linear combination (`ANN.linearCombSameLength`) gives:
- `NeuralNetwork.exists_ann_relu_approx_compact_euclid_scalar`: scalar `EuclideanSpace` UAP.
- `NeuralNetwork.exists_ann_relu_approx_compact`: scalar coordinate-space (`Fin d → ℝ`) UAP.
- `NeuralNetwork.exists_ann_relu_approx_compact_vec`: vector-valued (`(Fin d → ℝ) → Fin m → ℝ`) depth-2 ReLU UAP via `ANN.parallelizeConstInOut` and `ANN.extensionANN`.
- `NeuralNetwork.exists_ann_relu_approx_compact_euclid`: vector-valued Euclidean-space UAP.
3. **Witnesses**:
- `NeuralNetwork.witness_ann_relu_approx_sq`: positive approximation witness for `x ↦ (x 0) ^ 2` on `[0, 1]^2` within `1 / 10`.
- `NeuralNetwork.witness_ann_relu_not_approx_step`: sharpness obstruction showing no ReLU `ANN` approximates the discontinuous step `x ↦ if 0 ≤ x 0 then 1 else 0` within `1 / 4` on `[-1, 1]`.

**Main results**

- `NeuralNetwork.exists_ann_relu_approx_Icc`: 1D depth-2 ReLU uniform approximation on `[a, b]`.
- `NeuralNetwork.exists_ann_relu_approx_compact_euclid_scalar`: scalar compact UAP on `EuclideanSpace ℝ (Fin d)`.
- `NeuralNetwork.exists_ann_relu_approx_compact`: scalar compact UAP on `Fin d → ℝ`.
- `NeuralNetwork.exists_ann_relu_approx_compact_vec`: vector-valued compact UAP on `Fin d → ℝ`.
- `NeuralNetwork.exists_ann_relu_approx_compact_euclid`: vector-valued compact UAP on `EuclideanSpace ℝ (Fin d)`.
- `NeuralNetwork.witness_ann_relu_approx_sq`, `NeuralNetwork.witness_ann_relu_not_approx_step`: positive approximation witness and discontinuity sharpness obstruction.

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; Rudin 1991, *Functional Analysis*


### Universal Approximation Theorem for Feedforward Artificial Neural Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.UniversalApproximation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/UniversalApproximation.lean) · 9 public theorems · 3 definitions · 1,038 lines

This module establishes the universal approximation theorem on compact sets `W ⊆ Fin k → ℝ` for feedforward neural networks (`NeuralNetwork.ANN`) equipped with any non-affine continuous scalar activation `σ : ℝ → ℝ`, under standard Lean axioms, covering:

1. **Identity approximation and depth padding**: `NeuralNetwork.ANN.exists_idApprox_sub_lt` constructs a depth-`2` network approximating `id` on any closed ball via difference quotients around `x₀` (`deriv σ x₀ ≠ 0`), and `NeuralNetwork.ANN.exists_padToLength_sub_lt` extends any network to arbitrary target depth `L ≥ Φ.length` uniformly on compact sets.
2. **Non-polynomial continuous activations (shallow, depth `2`)**: `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_not_polynomial` proves that for any continuous `σ : ℝ → ℝ` not globally equal to a polynomial (bounded or unbounded, including `relu` and SELU), single-hidden-layer (`length = 2`) networks approximate any continuous function `H : (Fin k → ℝ) → (Fin D → ℝ)` uniformly on compact `W ⊆ Fin k → ℝ` in `ℓ^∞` norm.
3. **Non-affine polynomial activations**: `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_polynomial` constructs depth-`2` squaring and multiplication networks via centered second differences around `a₀` with `iteratedDeriv 2 σ a₀ ≠ 0`, approximates multivariate polynomials inductively, and applies Stone–Weierstrass.
4. **General universal approximation and concrete activations**: `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_not_affine` combines the polynomial and non-polynomial cases for any continuous non-affine activation (with compatibility wrappers `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_isCompact` and `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_contDiffAt`), alongside the activation lemmas `NeuralNetwork.not_polynomial_relu` and `NeuralNetwork.not_affine_sq`, concrete approximation examples for `relu` and `t ↦ t ^ 2` on `[0, 1]`, and a sharpness counterexample showing affine activations fail to approximate `t ↦ t ^ 2` within `1 / 8` on `[0, 1]`.

**Main results**

- `NeuralNetwork.ANN.exists_idApprox_sub_lt`
- `NeuralNetwork.ANN.exists_padToLength_sub_lt`
- `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_not_polynomial`
- `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_polynomial`
- `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_not_affine`
- `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_isCompact`
- `NeuralNetwork.exists_ann_realizeAt_sub_lt_of_contDiffAt`
- `NeuralNetwork.not_polynomial_relu`
- `NeuralNetwork.not_affine_sq`
- `NeuralNetwork.exists_relu_ann_realizeAt_sq_sub_lt`
- `NeuralNetwork.exists_sq_ann_realizeAt_cube_sub_lt`
- `NeuralNetwork.not_exists_affine_ann_realizeAt_sq_sub_lt`

**Sources**: [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; Rudin 1991, *Functional Analysis*


### Universal Approximation for Single-Hidden-Layer Smooth Feedforward Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.UniversalApproximationExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/UniversalApproximationExt.lean) · 54 public theorems · 5 definitions · 1,328 lines

This module establishes the universal approximation theorem under standard Lean axioms on arbitrary compact subsets `K : Set (EuclideanSpace ℝ (Fin d))` for single-hidden-layer (`length = 2`) feedforward artificial neural networks (`NeuralNetwork.ANN`) equipped with the smooth activation `Real.tanh`:

1. **General `(d, n)` Euclidean realizations and single-hidden-layer constructors**: `ANN.realizeEuclid` extends `ANN.realizeEuclidVec` to distinct input and output dimensions `EuclideanSpace ℝ (Fin d) → EuclideanSpace ℝ (Fin n)` with continuity and `ContDiff ℝ k` regularity; `singleHiddenScalarANN` and `singleHiddenVecANN` construct depth-2 scalar and multi-output networks with full structural and evaluation `@[simp, grind =]` APIs.
2. **Non-polynomiality of `Real.tanh` and univariate monomial synthesis**: using `|Real.tanh x| < 1`, `Real.tanh 0 ≠ Real.tanh 1`, Lagrange Taylor remainder, and polynomial growth at infinity, `exists_iteratedDeriv_tanh_ne_zero` shows that every iterated derivative `iteratedDeriv k Real.tanh` is nonvanishing; combining `fwdDiff` (`k`-th forward differences) with Taylor expansion of order `k` around a point where `tanh^{(k)}(c) ≠ 0` uniformly approximates `t ↦ t ^ k` on `[-R, R]`.
3. **Subset-sum polarization and multivariate Stone–Weierstrass synthesis**: the exact polarization identity `polarization_prod_eq_sum_pow` expresses every monomial product `k! * ∏ r, y r` as a signed sum of `k`-th powers `(∑ r ∈ S, y r) ^ k`, decomposing every multivariate polynomial into a constant plus ridge powers `(w ⬝ᵥ x) ^ k` (`k ≥ 1`); applying Stone–Weierstrass on the compact subtype `K` yields uniform scalar and multi-output universal approximation (`exists_singleHiddenScalarANN_tanh_approx`, `exists_singleHiddenVecANN_tanh_approx_pi`, `exists_singleHiddenVecANN_tanh_approx`, `exists_singleHiddenEuclidVec_tanh_approx_pi`, `exists_singleHiddenEuclidVec_tanh_approx`).
4. **Non-vacuity and compactness-sharpness witnesses**: an active approximation witness for `x ↦ |x 0 - 1 / 2|` on the unit interval of `EuclideanSpace ℝ (Fin 1)`, together with global boundedness of `Real.tanh` realizations of depth `≥ 2` and sharpness counterexamples on non-compact `Set.univ` for `1 ≤ d`.

**Main declarations**

- **Euclidean realizations and depth-2 architectures**: `NeuralNetwork.ANN.realizeEuclid`, `NeuralNetwork.ANN.continuous_realizeEuclid`, `NeuralNetwork.ANN.contDiff_realizeEuclid`, `NeuralNetwork.ANN.contDiff_realizeEuclid_tanh`, `NeuralNetwork.singleHiddenScalarANN`, `NeuralNetwork.singleHiddenScalarANN_realize`, `NeuralNetwork.singleHiddenScalarANN_realizeEuclidScalar`, `NeuralNetwork.singleHiddenScalarANN_realizeEuclidScalar_coord`, `NeuralNetwork.singleHiddenVecANN`, `NeuralNetwork.singleHiddenVecANN_realizeEuclid_apply`, `NeuralNetwork.singleHiddenVecANN_realizeEuclid_apply_coord`, `NeuralNetwork.singleHiddenVecANN_realizeEuclidVec_apply`.
- **Analytic `Real.tanh` derivatives, forward-difference monomials, and polarization**: `NeuralNetwork.abs_tanh_lt_one`, `NeuralNetwork.abs_tanh_le_one`, `NeuralNetwork.exists_iteratedDeriv_tanh_ne_zero`, `NeuralNetwork.exists_tanh_linComb_approx_pow`, `NeuralNetwork.polarization_prod_eq_sum_pow`.
- **Universal approximation theorems**: `NeuralNetwork.exists_mvPolynomial_approx_on_compact`, `NeuralNetwork.exists_singleHiddenScalarANN_params_tanh_approx`, `NeuralNetwork.exists_singleHiddenScalarANN_tanh_approx`, `NeuralNetwork.exists_singleHiddenVecANN_params_tanh_approx_pi`, `NeuralNetwork.exists_singleHiddenVecANN_tanh_approx_pi`, `NeuralNetwork.exists_singleHiddenVecANN_tanh_approx`, `NeuralNetwork.exists_singleHiddenEuclidVec_tanh_approx_pi`, `NeuralNetwork.exists_singleHiddenEuclidVec_tanh_approx`.
- **Non-vacuity and sharpness witnesses**: `NeuralNetwork.exists_singleHiddenScalarANN_tanh_approx_unitInterval`, `NeuralNetwork.exists_bound_realize_tanh_of_two_le_length`, `NeuralNetwork.exists_bound_realizeEuclidScalar_tanh_of_two_le_length`, `NeuralNetwork.not_exists_ann_two_le_length_tanh_approx_coord_univ`, `NeuralNetwork.not_exists_singleHiddenScalarANN_tanh_approx_coord_univ`, `NeuralNetwork.not_exists_ann_tanh_approx_sq_coord_univ`.

**Sources**: [DeVore & Lorentz 1993](https://doi.org/10.1007/978-3-662-02888-9), *Constructive Approximation*; [Pinkus 1999](https://doi.org/10.1017/s0962492900002919), *Approximation theory of the MLP model in neural networks*; [Leshno, Lin, Pinkus & Schocken 1993](https://doi.org/10.1016/s0893-6080(05)80131-5), *Multilayer feedforward networks with a nonpolynomial activation function can approximate any function*


### Perturbation and Adjoint Bounds for Wide Neural Tangent Kernels

`PaperLib.NumericalAnalysis.NeuralNetwork.WideNTKBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/WideNTKBounds.lean) · 6 public theorems · 0 definitions · 758 lines

This internal support module proves perturbation and backward adjoint bounds on parameter balls `Metric.closedBall θ₀ R` for wide neural tangent kernels:

**Main results**

- `NeuralNetwork.norm_ntkPreAct_sub_le_of_ball`: pre-activation perturbation bound on a parameter ball.
- `NeuralNetwork.norm_ntkAdjPre_le_of_ball`: backward adjoint norm bound on a parameter ball.
- `NeuralNetwork.norm_ntkAdjPre_sub_le_of_ball`: backward adjoint perturbation bound on a parameter ball.
- `NeuralNetwork.norm_ntkBackVec_le_of_ball`: backward vector norm bound on a parameter ball.

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Lee, Xiao, Schoenholz et al. 2020](https://doi.org/10.1088/1742-5468/abc62b), *Wide neural networks of any depth evolve as linear models under gradient descent **; [Liu, Zhu & Belkin 2022](https://doi.org/10.1016/j.acha.2021.12.009), *Loss landscapes and optimization in over-parameterized non-linear systems and neural networks*


### Core Definitions, Smoothness, and Ball Bounds for Wide Neural Tangent Kernels

`PaperLib.NumericalAnalysis.NeuralNetwork.WideNTKCore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/WideNTKCore.lean) · 101 public theorems · 28 definitions · 1,280 lines

Flags: 2 formalization caveats

Under standard Lean axioms, this module defines NTK-parameterized deep feedforward neural networks, smoothness of forward evaluations, empirical Neural Tangent Kernels, backward adjoint sensitivity vectors, initial layer-regularity predicates, explicit closed-form polynomial bounds, and the standard Gaussian initialization measure:

1. **NTK-parameterized feedforward networks (`namespace NeuralNetwork`)**:
- `NTKLayer`, `NTKParamSpace`, `ntkPreAct`, `ntkLayerEval`, `ntkHidden`, `ntkEval`.
- `contDiff_ntkHidden`, `contDiff_ntkEval`, `contDiff_ntkEval_param`.
- `ntkGrad`, `ntkTangentKernel`, `isSymm_ntkTangentKernel`, `posSemidef_ntkTangentKernel`.
2. **Minimum width, backward adjoints, and closed-form bounds**:
- `minHiddenWidth`, `ntkBackHidden`, `ntkAdjPre`, `ntkBackVec`, `IsNTKWellConditioned`.
- `ntkHessianBoundBalanced`, `ntkHessianBound`, `ntkGradBoundBalanced`, `ntkGradBound`.
3. **Standard Gaussian initialization measure**:
- `stdGaussianNTK`, `isProbabilityMeasure_stdGaussianNTK`.

**Public declarations** (extracted from source; the module docstring lists none)

`NTKLayer`, `weight`, `bias`, `mk`, `weight_mk`, `bias_mk`, `weight_toLp`, `bias_toLp`, `weight_zero`, `bias_zero`, `weight_add`, `bias_add`, `weight_sub`, `bias_sub`, `weight_neg`, `bias_neg`, `weight_smul`, `bias_smul`, `ext`, `NTKParamSpace`, `ntkPreAct`, `ntkPreAct_def`, `ntkPreAct_apply`, `ntkLayerEval`, `ntkLayerEval_def`, `ntkLayerEval_apply`, `ntkHidden`, `ntkHidden_zero`, `ntkHidden_succ`, `ntkHidden_succ_of_lt`, `ntkHidden_succ_of_eq`, `ntkEval`, `ntkEval_def`, `ntkEval_eq_of_pos`, `contDiff_ntkPreAct`, `contDiff_ntkLayerEval`, `contDiff_ntkHidden`, `contDiff_ntkEval`, `contDiff_ntkEval_param`, `ntkGrad` …

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Jacot, Gabriel & Hongler 2018](https://doi.org/10.48550/arxiv.1806.07572), *Neural Tangent Kernel: Convergence and Generalization in Neural Networks*; [Lee, Xiao, Schoenholz et al. 2020](https://doi.org/10.1088/1742-5468/abc62b), *Wide neural networks of any depth evolve as linear models under gradient descent **


### Directional Derivatives and Gradient/Hessian Bounds for Wide Neural Tangent Kernels

`PaperLib.NumericalAnalysis.NeuralNetwork.WideNTKHessian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/WideNTKHessian.lean) · 13 public theorems · 5 definitions · 1,088 lines

Under standard Lean axioms, this internal support module proves:

1. Exact 1D directional first and second derivatives along `t ↦ θ + t • w` (`hasDerivAt_ntkHidden_line`, `secondDeriv_ntkEval_line_eq`).
2. Telescoping first- and second-derivative formulas (`ntkEvalD1_eq_sum`, `ntkEvalD2_eq_sum`), gradient norm bounds (`norm_ntkGrad_le_of_ball`), and unit-direction Hessian bounds (`abs_ntkEvalD2_le_balanced`).

**Public declarations** (extracted from source; the module docstring lists none)

`ntkPreActD1`, `ntkPreActD2`, `ntkHiddenDerivPair`, `ntkHiddenD1`, `ntkHiddenD2`, `norm_secondDeriv_ntkEval_le`

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Liu, Zhu & Belkin 2022](https://doi.org/10.1016/j.acha.2021.12.009), *Loss landscapes and optimization in over-parameterized non-linear systems and neural networks*; [Lee, Xiao, Schoenholz et al. 2020](https://doi.org/10.1088/1742-5468/abc62b), *Wide neural networks of any depth evolve as linear models under gradient descent **


### Tangent-Kernel Perturbation and Local Polyak–Łojasiewicz Stability for Wide Networks

`PaperLib.NumericalAnalysis.NeuralNetwork.WideNTKStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/NeuralNetwork/WideNTKStability.lean) · 6 public theorems · 0 definitions · 431 lines

Under standard Lean axioms, this module combines the $O(m^{-1/2})$ second Fréchet derivative operator-norm bound (`NeuralNetwork.norm_secondDeriv_ntkEval_le`) with local Polyak–Łojasiewicz theory (`Optimization.IsPolyakLojasiewiczOn`) to establish:

1. **Gradient perturbation on parameter balls** (`NeuralNetwork.norm_ntkGrad_sub_le_of_ball`): uniform $O(R / \sqrt{m})$ stability of `ntkGrad` on `Metric.closedBall θ₀ R`.
2. **Empirical NTK entrywise and Rayleigh-quotient stability**: `NeuralNetwork.abs_ntkTangentKernel_entry_sub_le`, `NeuralNetwork.abs_quadraticForm_ntkTangentKernel_sub_le`, and `NeuralNetwork.eigenvalue_lower_bound_ntkTangentKernel`.
3. **Local Polyak–Łojasiewicz stability for wide networks**: `NeuralNetwork.isPolyakLojasiewiczOn_half_norm_sq_ntkEval` and explicit polynomial minimum-width sufficient condition `NeuralNetwork.minHiddenWidth_ntkKernelPerturbBalanced_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_ntkGrad_sub_le_of_ball`, `abs_ntkTangentKernel_entry_sub_le`, `abs_quadraticForm_ntkTangentKernel_sub_le`, `eigenvalue_lower_bound_ntkTangentKernel`, `isPolyakLojasiewiczOn_half_norm_sq_ntkEval`, `minHiddenWidth_ntkKernelPerturbBalanced_le`

**Sources**: [Nocedal & Wright 1999](https://doi.org/10.1007/b98874), *Numerical Optimization*; [Liu, Zhu & Belkin 2022](https://doi.org/10.1016/j.acha.2021.12.009), *Loss landscapes and optimization in over-parameterized non-linear systems and neural networks*; [Du, Zhai, Poczos & Singh 2018](https://doi.org/10.48550/arxiv.1810.02054), *Gradient Descent Provably Optimizes Over-parameterized Neural Networks*; [Lee, Xiao, Schoenholz et al. 2020](https://doi.org/10.1088/1742-5468/abc62b), *Wide neural networks of any depth evolve as linear models under gradient descent **


