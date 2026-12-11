import Std
import StageData

/-! Exact n=28 index bookkeeping. The geometric completeness/soundness of
the external graph search is an explicit assumption, not asserted here. -/
namespace Erdos580.N28

set_option maxRecDepth 40000
set_option maxHeartbeats 0

structure Branch where
  tree : Nat
  m : Nat
  c : Nat
  deriving DecidableEq, Repr

def obligations (t : Table) : List Branch :=
  t.zipIdx.flatMap fun (row, i) => row.map fun (m,c) => ⟨i,m,c⟩

def degrees (r : List (List Nat)) : List (Nat × Nat) :=
  r.zipIdx.flatMap fun (row,i) => row.map fun m => (i,m)

def pairCount (t : Table) : Nat :=
  (t.map fun row => (row.map Prod.fst).eraseDups.length).sum

def cCount (t : Table) (c : Nat) : Nat :=
  (obligations t).countP fun x => x.c == c

def admitted (killed : List (List Nat)) (x : Branch) : Bool :=
  (hybridM.getD x.tree []).contains x.m &&
    !(killed.getD x.tree []).contains x.m &&
    !(corePath10.getD x.tree false)

def replay (killed : List (List Nat)) : List Branch :=
  (obligations cycleMask).filter (admitted killed)

def isSub (a b : Table) : Bool :=
  a.zipIdx.all fun (row,i) => row.all fun mc => (b.getD i []).contains mc

def pairsIn (a : Table) (b : List (List Nat)) : Bool :=
  a.zipIdx.all fun (row,i) => row.all fun mc => (b.getD i []).contains mc.1

def mSub (a b : List (List Nat)) : Bool :=
  a.zipIdx.all fun (row,i) => row.all fun m => (b.getD i []).contains m

theorem baseline_cardinalities :
    baselineM.length = 117 ∧ (degrees baselineM).length = 1016 := by decide

theorem first_stage_cardinalities :
    pairCount cycle2 = 359 ∧ pairCount cycleMask = 289 ∧
    (degrees hybridM).length = 884 ∧ (degrees spineKilledM).length = 29 ∧
    (degrees drotKilledM).length = 246 := by decide

theorem early_membership_checks :
    pairsIn cycle2 baselineM = true ∧ isSub cycleMask cycle2 = true ∧
    mSub hybridM baselineM = true ∧ mSub spineKilledM baselineM = true ∧
    mSub drotKilledM baselineM = true := by decide

theorem replay_spine_exact : replay spineKilledM = obligations frontier171 := by decide

theorem replay_drot_exact : replay drotKilledM = obligations frontier171 := by decide

theorem frontier_cardinalities :
    pairCount frontier171 = 171 ∧ (obligations frontier171).length = 234 ∧
    cCount frontier171 8 = 149 ∧ cCount frontier171 9 = 68 ∧
    cCount frontier171 10 = 16 ∧ cCount frontier171 11 = 1 ∧
    pairCount frontier34 = 34 ∧ (obligations frontier34).length = 42 ∧
    cCount frontier34 9 = 25 := by decide

theorem envelope_membership : isSub frontier34 frontier171 = true := by decide

theorem remove_spanning_c9_exact :
    (obligations frontier34).filter (fun x => x.c != 9) = obligations terminal := by decide

theorem terminal_cardinalities :
    pairCount terminal = 16 ∧ (obligations terminal).length = 17 ∧
    cCount terminal 10 = 16 ∧ cCount terminal 11 = 1 := by decide

theorem terminal_list_exact : obligations terminal =
    [⟨17,46,10⟩,⟨17,46,11⟩,⟨17,47,10⟩,⟨17,48,10⟩,
     ⟨17,49,10⟩,⟨17,50,10⟩,⟨17,51,10⟩,
     ⟨67,45,10⟩,⟨67,46,10⟩,⟨67,47,10⟩,⟨67,48,10⟩,
     ⟨67,49,10⟩,⟨67,50,10⟩,⟨67,51,10⟩,
     ⟨92,46,10⟩,⟨92,47,10⟩,⟨92,48,10⟩] := by decide

theorem terminal_grouping :
    (obligations terminal).all (fun x =>
      (x.tree == 17 && (x.c == 10 || x.c == 11)) ||
      (x.tree == 67 && x.c == 10) ||
      (x.tree == 92 && x.c == 10)) = true := by decide

/-- Shape of the proof dependency, with *all* geometric screening and
terminal refutations as hypotheses. This theorem proves no such hypotheses. -/
theorem audited_stages_rule_out
    (Bad : Branch → Prop)
    (maskSound : ∀ x, Bad x → x ∈ obligations cycleMask)
    (midSound : ∀ x, Bad x → admitted spineKilledM x = true)
    (envelopeSound : ∀ x, Bad x → x ∈ obligations frontier171 → x ∈ obligations frontier34)
    (spanningC9Sound : ∀ x, Bad x → x ∈ obligations frontier34 → x.c ≠ 9)
    (terminalSound : ∀ x, x ∈ obligations terminal → ¬ Bad x) :
    ∀ x, ¬ Bad x := by
  intro x hx
  have hMid : x ∈ replay spineKilledM :=
    List.mem_filter.mpr ⟨maskSound x hx, midSound x hx⟩
  rw [replay_spine_exact] at hMid
  have hEnvelope := envelopeSound x hx hMid
  have hTerminal : x ∈ (obligations frontier34).filter (fun x => x.c != 9) := by
    exact List.mem_filter.mpr ⟨hEnvelope, by simpa using spanningC9Sound x hx hEnvelope⟩
  rw [remove_spanning_c9_exact] at hTerminal
  exact terminalSound x hTerminal hx

end Erdos580.N28

#print axioms Erdos580.N28.baseline_cardinalities
#print axioms Erdos580.N28.early_membership_checks
#print axioms Erdos580.N28.replay_spine_exact
#print axioms Erdos580.N28.replay_drot_exact
#print axioms Erdos580.N28.frontier_cardinalities
#print axioms Erdos580.N28.remove_spanning_c9_exact
#print axioms Erdos580.N28.terminal_list_exact
#print axioms Erdos580.N28.audited_stages_rule_out
