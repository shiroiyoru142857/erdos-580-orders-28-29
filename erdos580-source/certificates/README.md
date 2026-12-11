# Replaying the finite argument for Erdős problem 580 (vertex formulation), n = 28 and 29

**What this is.** This package independently regenerates and checks the finite tables and search steps in the companion paper. Together with its stated graph-theoretic lemmas they prove the conjectured vertex formulation for 28 and 29 vertices. This is not a proof for arbitrary order, not the stronger edge-count formulation, and not an end-to-end Lean formalization.

## One command, offline

From this directory run:

```sh
python3 replay.py
```

Requirements: Python 3.10+ (including int.bit_count), and Node.js 18+ on PATH as `node`. Tested with Python 3.12.16 and Node.js 24.24.0. Uses only their standard libraries; no network, package installation, SAT oracle, or real-valued optimization. Do not pass -O to Python, as assertions are part of verification. The replay is read-only except for Python's optional bytecode cache (set PYTHONDONTWRITEBYTECODE=1 to suppress it).

The expected line-by-line transcript is `verified-output.txt`. `SHA256SUMS` authenticates the exact supplied files relative to this bundle (integrity, not independent provenance). Saved JSON data are regression fixtures: the entrypoint regenerates them and compares every record, not only their sizes. Each baseline row consists of [adjacency lists, possible m]; vertex labels and tree IDs start at zero. The high-side graph is H on 14 vertices, m=e(H), c is its longest cycle length.

## Proof stages

| Step | Remaining tree types | Remaining (T,m) pairs |
|---|---:|---:|
| Canonical generation / initial mathematical screen | 117 of 3,159 | 1,016 |
| Longest-cycle and core clauses | 53 | 359 |
| One-low-vertex cycle masks | 53 | 289 |
| Intersection with two further screens and the P10-core theorem | 41 | 171 |
| Block envelopes | 15 | 34 |
| Spanning circumference-9 case | 3 | 16 |
| Third-order clauses + 4,4,5 spider | 0 | 0 |

The rooted and pendant-reversal screens are independently applied to the 1,016 baseline pairs (132 and 29 removals); counts are **not** subtracted as though disjoint. The 171-stage has 149, 68, 16, 1 circumference obligations at c=8,9,10,11 respectively. Cutoffs in graph search never count as proofs: an inconclusive case is retained. Some combined exclusions are analytic; the script checks applicability against the remaining finite IDs and invokes the indicated computations, not a theorem prover for the paper.

### Analytic inputs not proved by this Python/Node replay

* The balanced normalization may be used in the minimal-counterexample proof after lower orders; the even-to-odd deletion step and extension from a smaller target tree to size 14 are analytic.
* The published initial filters use the degree-sum tree embedding theorem and equality analysis, established small-diameter and path-plus-star tree cases, and balanced bipartite peeling/capacity bounds. The published through-27 result is an input, not rederived here. See [public proof project](https://github.com/bmr3/Erdos580Public) and [its revision-eight manuscript](https://github.com/bmr3/Erdos580Public/blob/main/manuscript/erdos580_revision8_review.tex).
* The core extension, one-external rooted inequalities, and pendant reversals show why the computed exclusions imply a tree embedding. The supporting mathematical texts are in `lemmas/`.
* The block weight cap and spanning/disconnected stability reductions use Kopylov and [Füredi, Kostochka, Luo and Verstraëte, Theorems 1.3, 2.2, 2.3](https://users.renyi.hu/~furedi/PUBS3/furedi_238_kostochka_ruthluo_verstraete_Erdos-Gallai-stability_II.pdf). Other analytic inputs include the small-cover lemma for normalized high-side vertex cover ≤5, and the path-endpoint-preserving closure argument for the spanning c=9 case. The envelope checker records the c8 stability/cover argument analytically; the c9 script exhausts the two prescribed-path terminal families, not all graph hosts.
* The final five- and four-edge legs of the spider are completed by the geometric rotation and degree-sum arguments in `lemmas/n28_finish_c10.md`. The explicit result at order 29 follows by deleting any one vertex of a 29-vertex host.

The Python/Node files are short enough to inspect directly. `lemmas/n28_complete_proof_manifest_20261211.md` gives a stage index; paths in that note refer to file basenames. Nothing in this bundle establishes historical priority.
