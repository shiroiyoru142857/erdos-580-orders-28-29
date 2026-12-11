# File-by-file proof map for orders 28 and 29

The companion paper supplies the mathematical reductions, and the single entrypoint `../replay.py` validates the finite residuals and all stored intermediate lists. Relative to the certificate directory:

1. `n28_screen_clean.py` generates all 3,159 trees by leaf addition up to isomorphism and applies Rivera’s initial arithmetic screen. Output `data/n28_rows.json` contains 117 types and 1,016 tree-edge pairs.
2. `n28_cycle_audit.py` constructs forbidden cycle/core clauses by longest-cycle length, Kopylov block bounds and exact selection search. It leaves 359 pairs. `n28_cycle_mask.py` adds the one-low-vertex mask constraints, leaving 289.
3. `n28_cheap_hybrid_paper_replay_20261211.js` and the general `n28_hybrid_root_filter_v2_20261211.js` agree on 132 excluded baseline pairs. The compact hybrid proof is `lemmas/n28_cheap_hybrid_paper_20261211.tex`. `core_spine_hall_screen_20261211.js` independently regenerates the tree catalogue and removes 29 baseline pairs by pendant reversal. Their overlap with the previous stages is computed, not estimated.
4. `pathcore_disconnected.cjs` and the connected cone-stability proof in `lemmas/pathcore14_20261211.md` address the P10 cores. The consolidated frontier is 171 pairs, with 149, 68, 16 and 1 circumference obligations at lengths 8, 9, 10 and 11.
5. `n28_block_envelope.py` at budget 12,000 checks the independent virtual-edge and block forest witness trees. Combined with the spanning circumference-8 argument (a 4-cover suffices), it leaves 34 pairs.
6. `lemmas/n28_spanning_c9_root_20261211.md` proves the spanning circumference-9 reduction, including the 5-cover lemma. `n28_spanning_c9_root_20261211.js` checks every terminal complement in the two prescribed-path instances (412 and 4), leaving 16 pairs overall.
7. `n28_finish_c10.py` and `lemmas/n28_finish_c10.md` exclude every final triple. At 29 delete a vertex and apply the 28-vertex result. Smaller trees extend to a tree of the target order. Orders ≤27 use the public prior result, not any new finite search.

This is an exact finite-order, computer-assisted argument conditional on the mathematical lemmas and cited theorems. The replay neither formalizes all graph-theoretic steps in Lean nor establishes the all-orders conjecture.
