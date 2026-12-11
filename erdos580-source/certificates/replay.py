#!/usr/bin/env python3
"""Rebuild the finite computations for Erdos #580 (vertex version), orders 28/29.
See README.md for the analytic inputs; this is not a Lean proof.
Run without -O (we also refuse -O explicitly).
"""
from pathlib import Path
import sys,os,json,subprocess,contextlib,io,platform,time
from collections import Counter
if not __debug__: raise SystemExit("Run without -O; assertions are required.")
ROOT=Path(__file__).resolve().parent
os.chdir(ROOT)
DATA=ROOT/"data"
import n28_screen_clean as A, n28_cycle_audit as C, n28_cycle_mask as M
import n28_block_envelope as E, n28_finish_c10 as F
# Original mask CLI imports these helpers into its global dictionary.
M.core=C.core;M.sub=C.sub;M.paths=C.paths;M.lru_cache=C.lru_cache
def read(name): return json.loads((DATA/name).read_text())
def js(*args):
    p=subprocess.run(["node",*map(str,args)],cwd=ROOT,check=True,text=True,capture_output=True)
    return p.stdout
def assert_eq(a,b,tag):
    if a!=b:raise AssertionError(tag)
def jsn(x):return json.loads(json.dumps(x))
def checks():
    print("Python",platform.python_version(),"Node",subprocess.check_output(["node","--version"],text=True).strip(),flush=True)
    assert_eq(len(A.enum(14)),3159,"free trees")
    for k,n,p in [(11,2,2),(12,5,27),(13,65,221),(14,117,1016)]:
        r=A.inventory(k);assert_eq((len(r),sum(map(lambda v:len(v[1]),r))),(n,p),"baseline")
    baseline=[[list(map(list,G.values())),ms] for G,ms in r]
    assert_eq(baseline,read("n28_rows.json"),"all baseline records")
    print("Baseline: 3159 nonisomorphic 14-vertex trees; 117 residual types / 1016 pairs",flush=True)
    with contextlib.redirect_stdout(io.StringIO()):cycle=C.audit()
    assert_eq(cycle,read("n28_after_cycle2.json"),"cycle residual")
    print("Cycle clauses: 53 types / 359 pairs",flush=True)
    mask=[]
    for adj,mc in cycle:
        G=dict(enumerate(adj));tabs={c:M.mask_classes(G,c) for c in {c for m,cc in mc for c in cc}}
        row=[[m,[c for c in cc if M.mask_possible(G,m,c,tabs[c])]] for m,cc in mc]
        row=[x for x in row if x[1]]
        if row:mask.append([adj,row])
    assert_eq(mask,read("n28_after_mask.json"),"mask list")
    print("One-low cycle masks: 53 types / 289 pairs",flush=True)
    hyr=json.loads(js("n28_cheap_hybrid_paper_replay_20261211.js",DATA/"n28_rows.json"))
    assert_eq((hyr["total"],hyr["remaining"],len(hyr["killers"])),(1016,884,132),"hybrid count")
    hs=[[baseline[i][0],ms] for i,ms in hyr["left"]]
    assert_eq(hs,read("n28_after_hybrid_v2_20261211.json"),"hybrid records")
    alt=json.loads(js("n28_hybrid_root_filter_v2_20261211.js",DATA/"n28_rows.json"))
    assert_eq({(v[0],v[1]) for v in alt["killed"]},{(v[0],v[1]) for v in hyr["killers"]},"second hybrid implementation")
    print("Independent rooted screens: both remove exactly 132 baseline pairs (884 remain)",flush=True)
    s0=json.loads(js("-e","console.log=x=>process.stdout.write(JSON.stringify(x));require('./core_spine_hall_screen_20261211.js')"))
    s=next(z for z in s0 if z["k"]==14)
    codes={C.canon(G):i for i,(G,ms) in enumerate(r)}
    gone=sorted([codes[code],m,t,f] for code,m,t,f in s["gone"])
    assert_eq(gone,read("core_spine_hall_k14_ids_20261211.json"),"spine alignment")
    print("Pendant reversal: 29 baseline pairs removed, before intersections",flush=True)
    hyp={ (i,m) for i,ms in hyr["left"] for m in ms}
    cuts={ (i,m) for i,m,_,_ in gone}
    keys={tuple(map(tuple,adj)):i for i,(adj,ms) in enumerate(baseline)}
    left=[]
    for adj,mc in mask:
        i=keys[tuple(map(tuple,adj))];ff=C.core(dict(enumerate(adj)))
        for m,cc in mc:
            if (i,m) not in hyp or (i,m) in cuts:continue
            if len(ff)==10 and max(map(len,ff.values()))<=2:
                assert m>=43  # analytic P10-spine branch; only the easier form needed
                continue
            left.append([i,m,cc])
    ps=json.loads(js("pathcore_disconnected.cjs"))
    assert_eq(max(p[0] for p in ps),42,"disconnected P10 table")
    left.sort();assert_eq(left,read("root_n28_remaining171_20261211.json"),"frontier")
    assert_eq(Counter(c for _,_,cc in left for c in cc),Counter({8:149,9:68,10:16,11:1}),"cycle multiplicities")
    print("Intersection + P10-spine theorem: 41 types / 171 pairs",flush=True)
    ll,st=E.auditenv(left,r,12000);ll=jsn(ll)
    assert_eq(st,Counter({(8,True):149,(9,True):68}),"block forest coverage")
    assert_eq(ll,read("n28_after_envelope34.json"),"block residual")
    print("Block envelopes: 149/149 c8 and 68/68 separable c9; 15 types / 34 pairs remain",flush=True)
    checks9=[tuple(map(int,z.split())) for z in js("n28_spanning_c9_root_20261211.js").strip().splitlines()]
    assert_eq([(p,m,g,n) for p,m,s,g,n in checks9],[(8,10,412,0),(9,8,4,0)],"spanning c9 complement")
    for i,m,cc in ll:
        if 9 in cc:assert 45<=m<=47  # remaining c9 case is spanning, as in proof note
    final=[(i,m,[c for c in cc if c!=9]) for i,m,cc in ll if any(c!=9 for c in cc)]
    assert_eq(len(final),16,"last pairs")
    assert_eq(Counter(c for i,m,cc in final for c in cc),Counter({10:16,11:1}),"last cycles")
    print("Spanning c9: 412 + 4 stable complement realizations, zero failing prescribed paths; 16 pairs remain",flush=True)
    F.final()
    for i,m,cc in final:
        for c in cc:
            assert (i,c) in {(17,10),(17,11),(92,10),(67,10)}
            if i==67:assert 45<=m<=51
            else:assert m>=45
    print("Residual tree-edge-circumference triples: 0. The paper's analytic inputs give n=28; vertex deletion gives n=29.",flush=True)
if __name__=="__main__":checks()
