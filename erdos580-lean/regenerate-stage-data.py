#!/usr/bin/env python3
"""Deterministically transcribe audited n=28 JSON checkpoints into Lean.

This program does not run or verify any of the earlier graph algorithms.
"""
import json
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent

def read(name):
    return json.loads((HERE / "source-data" / name).read_text(encoding="utf-8"))

baseline = read("n28_rows.json")
keys = {json.dumps(adj): i for i, (adj, _) in enumerate(baseline)}

def by_adj_ms(data):
    rows = [[] for _ in baseline]
    for adj, values in data:
        rows[keys[json.dumps(adj)]] = values
    return rows

def by_adj_cs(data):
    rows = [[] for _ in baseline]
    for adj, values in data:
        rows[keys[json.dumps(adj)]] = [(m, c) for m, cs in values for c in cs]
    return rows

def by_id_ms(data):
    rows = [[] for _ in baseline]
    for i, m, *_ in data:
        rows[i].append(m)
    return rows

def by_id_cs(data):
    rows = [[] for _ in baseline]
    for i, m, cs in data:
        rows[i].extend((m, c) for c in cs)
    return rows

def strip_is_p10(adj):
    deg = [sum(len(adj[v]) > 1 for v in ngh) for ngh in adj if len(ngh) > 1]
    return len(deg) == 10 and max(deg) == 2

def nat_list(xs):
    return "[" + ", ".join(str(x) for x in xs) + "]"

def pair_list(xs):
    return "[" + ", ".join(f"({m}, {c})" for m, c in xs) + "]"

def bool_list(xs):
    return "[" + ", ".join("true" if x else "false" for x in xs) + "]"

frontier34 = by_id_cs(read("n28_after_envelope34.json"))
data = [
    ("baselineM", "List (List Nat)", [ms for _, ms in baseline], nat_list),
    ("cycle2", "Table", by_adj_cs(read("n28_after_cycle2.json")), pair_list),
    ("cycleMask", "Table", by_adj_cs(read("n28_after_mask.json")), pair_list),
    ("hybridM", "List (List Nat)", by_adj_ms(read("n28_after_hybrid_v2_20261211.json")), nat_list),
    ("spineKilledM", "List (List Nat)", by_id_ms(read("core_spine_hall_k14_ids_20261211.json")), nat_list),
    ("drotKilledM", "List (List Nat)", by_id_ms(read("core_single_external_oracle_k14_ids_20261211.json")), nat_list),
    ("frontier171", "Table", by_id_cs(read("root_n28_remaining171_20261211.json")), pair_list),
    ("frontier34", "Table", frontier34, pair_list),
    ("terminal", "Table", [[(m, c) for m, c in row if c != 9] for row in frontier34], pair_list),
    ("corePath10", "List Bool", [strip_is_p10(adj) for adj, _ in baseline], bool_list),
]
print("""/-! Private research ledger for the n=28 proof, using zero-based tree IDs.
    Generated from the listed JSON checkpoints. The ledger gives exact index data,
    not a Lean verification of the graph-theoretic reason an index is retained or killed. -/

namespace Erdos580.N28

abbrev Table := List (List (Nat × Nat))
""")
for name, typ, rows, formatter in data:
    body = formatter(rows) if typ == "List Bool" else "[\n" + ",\n".join("  " + formatter(row) for row in rows) + "\n]"
    print(f"def {name} : {typ} := {body}\n")
print("end Erdos580.N28")
