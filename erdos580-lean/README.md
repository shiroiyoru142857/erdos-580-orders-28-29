# Erdős #580: Lean 4 verification supplement

This package accompanies the computer-assisted proof for the **original vertex
formulation** through 29 host vertices. It is a partial formalization, not an
end-to-end Lean proof for orders 28 or 29.

## Fully checked in Lean 4.19.0

- **Vertex.lean:** a self-contained model of a finite simple graph, its degree
  and high-vertex count, trees, and injective edge-preserving embeddings.
  Deleting one arbitrary label from an odd-order host loses at most one high
  vertex and decreases the remaining degrees by at most one. This proves
  `vertexTarget_odd_of_even` and in particular
  `VertexTarget 28 → VertexTarget 29`. There is no assertion of
  `VertexTarget 28` itself in the package. Smaller trees are included directly
  in the target. “Tree” uses the standard finite equivalent definition,
  connected and with one fewer edge than vertices.
- **StageData.lean and Ledger.lean:** exact, kernel-reduced index ledger for
  the 117 baseline trees and 1,016 tree–edge-count pairs. The pair counts for
  the cycle and mask stages are 359 and 289. Independently using either the
  29 spine exclusions or the stronger 246 one-external-vertex oracle
  exclusions, with the same hybrid and path-core rules, produces exactly
  the 171-pair/234-obligation frontier. The 34-pair checkpoint is checked as
  a subtable; removing the circumference-9 labels gives exactly 16 pairs
  and 17 obligations, with the full list stated in Lean. A separate
  dependency theorem exhibits the required graph-soundness premises.
- **CycleMask.lean:** kernel enumeration of all 1,024 subsets of a labelled
  10-cycle. Exactly 81 avoid both cyclic distances 4 and 5, and every such
  subset has size at most four. The theorem applies to every ten-bit mask.
- **Density.lean:** normalized handshaking and strict edge-budget remainder,
  the external-cut identity, the common-neighbor arithmetic, and two
  degree-budget inequalities used in the final spider case.

A **pair** is (baseline tree index, high-side edge count). An **obligation**
also records the high-side circumference. Tree indices are zero-based.

## What remains outside Lean

The supplied JSON snapshots come from the separate mathematical proof and
its exact checkers. Lean checks their arithmetic, membership, intersections
and finite terminal coverage; it does not formally prove that they exhaust
the graphs, nor that the graph-theoretic filters or terminal certificates
are sound. Those parts, the normalization, and the proof of order 28
remain in the companion paper and certificate sources. In particular, the
Lean implication for order 29 is not an unconditional Lean embedding
theorem.

## Build

Install Lean 4.19.0 (for example using elan); no Mathlib or other packages
are needed. Run:

```sh
bash build.sh
```

For an absolute Lean executable path use `LEAN=/path/to/lean bash build.sh`.
The script builds from scratch in a temporary directory. `build-log.txt`
records the tested build and theorem axiom reports. There is no
`sorry`, `native_decide`, or custom axiom. The audited statements
report either no axioms or standard Lean foundations (`propext`,
`Quot.sound`, and for one arithmetic theorem `Classical.choice`).

The data file can optionally be reproduced byte for byte, using
Python 3's standard library:

```sh
python3 regenerate-stage-data.py | diff -u StageData.lean -
```
