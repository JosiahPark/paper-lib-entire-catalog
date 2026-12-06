# Continuum

Area `PaperLib.Topology.Continuum` of DeepMind's PaperLib: 1 modules, 54 public theorems, 3 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryBumping/IrreducibleComposantNadler` | 54 | Continua, Boundary Bumping, Irreducible Subcontinua, and Composants |

### Continua, Boundary Bumping, Irreducible Subcontinua, and Composants

`PaperLib.Topology.Continuum.BoundaryBumping.IrreducibleComposantNadler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Topology/Continuum/BoundaryBumping/IrreducibleComposantNadler.lean) · 54 public theorems · 3 definitions · 772 lines

This module develops foundational continuum theory for compact connected Hausdorff subspaces (`IsCompact K ∧ IsConnected K ∧ T2Space K`) under standard Lean axioms, reusing `TauCeti.isConnected_iInter_of_directed` (`TauCeti.Topology.Continuum`) as well as clopen separation and closed-set component tools from `TauCeti.Topology.ConnectedComponents`.

**Main definitions**

- `PaperLib.Topology.Continuum.IsContinuum`: a subset `K` of a topological space `X` is a continuum if it is compact, connected, and Hausdorff in the subspace topology.
- `PaperLib.Topology.Continuum.IsIrreducibleBetween`: a continuum `K` containing `a` and `b` is irreducible between `a` and `b` if no proper subcontinuum of `K` contains both `a` and `b`.
- `PaperLib.Topology.Continuum.composant`: the composant of a point `p` in `X`, defined as the union of all proper subcontinua of `X` containing `p`.

**Main results**

- `PaperLib.Topology.Continuum.connectedComponent_eq_sInter_isClopen` and `PaperLib.Topology.Continuum.exists_isClopen_sep_of_disjoint_connectedComponent`: the Šura-Bura clopen separation theorem in compact Hausdorff spaces.
- `PaperLib.Topology.Continuum.descendingChain_continua_isContinuum`: the intersection of any downward-directed family of continua in a Hausdorff space is a continuum (proved via `TauCeti.isConnected_iInter_of_directed`), with corollaries for chains (`isContinuum_sInter_of_isChain`) and antitone sequences (`isContinuum_iInter_antitone`).
- `PaperLib.Topology.Continuum.boundaryBumping_closed_componentMeetsFrontier` and `PaperLib.Topology.Continuum.boundaryBumping_componentMeetsFrontier`: the Kuratowski–Janiszewski–Nadler boundary-bumping theorem for proper closed and open subsets of a continuum.
- `PaperLib.Topology.Continuum.infinite_nondegenerate_proper_subcontinua`: every nondegenerate continuum contains infinitely many nondegenerate proper subcontinua.
- `PaperLib.Topology.Continuum.exists_irreducibleSubcontinuum`: every continuum containing two points contains a subcontinuum irreducible between them (via Zorn's lemma).
- `PaperLib.Topology.Continuum.composant_dense_in_continuum`: every composant in a nondegenerate continuum is dense.
- Concrete witnesses on the unit interval `unitInterval` and `ℝ`.

**Sources**: Engelking 1989, *General Topology*


