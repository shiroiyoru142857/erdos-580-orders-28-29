import Std

/-!
  Reusable, kernel-checked arithmetic and vertex-graph statements for Erdős #580.
  No Mathlib is required. The even-order embedding theorem is a hypothesis
  in the exact odd-order implication, not a theorem claimed by this file.
-/

namespace Erdos580

structure Graph (n : Nat) where
  adj : Fin n → Fin n → Bool
  symm : ∀ u v, adj u v = adj v u
  loopless : ∀ v, adj v v = false

def Graph.degree (G : Graph n) (v : Fin n) : Nat :=
  (List.finRange n).countP fun w => G.adj v w

def Graph.numHigh (G : Graph n) (d : Nat) : Nat :=
  (List.finRange n).countP fun v => decide (d ≤ G.degree v)

def Graph.edgeCount (G : Graph n) : Nat :=
  ((List.finRange n).map fun v =>
    (List.finRange n).countP fun w => decide (v < w) && G.adj v w).sum

inductive Graph.Walk (G : Graph n) : Fin n → Fin n → Prop where
  | nil (v : Fin n) : G.Walk v v
  | cons {u v w : Fin n} : G.adj u v = true → G.Walk v w → G.Walk u w

/-- The standard finite connected, n−1-edge definition of a tree. -/
def Graph.IsTree (G : Graph n) : Prop :=
  0 < n ∧ G.edgeCount + 1 = n ∧ ∀ u v, G.Walk u v

structure Embedding (T : Graph t) (G : Graph n) where
  toFun : Fin t → Fin n
  inj : ∀ {u v}, toFun u = toFun v → u = v
  adj_preserved : ∀ {u v}, T.adj u v = true → G.adj (toFun u) (toFun v) = true

/-- The original vertex formulation, with ceilings for the host degree
    and number of high vertices, and a floor for the tree's order. -/
def VertexTarget (n : Nat) : Prop :=
  ∀ (G : Graph n), (n + 1) / 2 ≤ G.numHigh ((n + 1) / 2) →
    ∀ (t : Nat) (T : Graph t), T.IsTree → t ≤ n / 2 →
      Nonempty (Embedding T G)

def Graph.deleteZero (G : Graph (n+1)) : Graph n where
  adj u v := G.adj u.succ v.succ
  symm u v := G.symm u.succ v.succ
  loopless u := G.loopless u.succ

private theorem countP_le_countP_of_impl {α : Type} (l : List α)
    (p q : α → Bool) (h : ∀ a, p a = true → q a = true) :
    l.countP p ≤ l.countP q := by
  induction l with
  | nil => simp
  | cons a l ih =>
    by_cases hp : p a = true
    · have hq : q a = true := h a hp
      simpa [List.countP_cons, hp, hq] using Nat.succ_le_succ ih
    · have hpf : p a = false := (by cases hb : p a <;> simp_all)
      cases hq : q a <;> simp [List.countP_cons, hpf, hq] at *
      · exact ih
      · omega

theorem Graph.degree_deleteZero_loss_le_one (G : Graph (n+1)) (v : Fin n) :
    G.degree v.succ ≤ G.deleteZero.degree v + 1 := by
  simp only [Graph.degree, Graph.deleteZero, List.finRange_succ, List.countP_cons,
    List.countP_map, Function.comp_apply]
  cases h : G.adj v.succ 0 <;> simp [h, Function.comp_def] <;> omega

theorem Graph.numHigh_deleteZero (G : Graph (n+1)) (d : Nat) :
    G.numHigh (d+1) ≤ G.deleteZero.numHigh d + 1 := by
  have haux :
      (List.finRange n).countP (fun v => decide (d+1 ≤ G.degree v.succ))
      ≤ G.deleteZero.numHigh d := by
    apply countP_le_countP_of_impl
    intro v hv
    have h := G.degree_deleteZero_loss_le_one v
    simp at hv ⊢
    omega
  simp only [Graph.numHigh, List.finRange_succ, List.countP_cons,
    List.countP_map, Function.comp_apply] at *
  split <;> simp_all [Function.comp_def] <;> omega

def Embedding.liftDeleteZero (φ : Embedding T G.deleteZero) : Embedding T G where
  toFun v := (φ.toFun v).succ
  inj := by
    intro u v h
    apply φ.inj
    exact Fin.succ_inj.mp h
  adj_preserved := by
    intro u v h
    exact φ.adj_preserved h

/-- A kernel-checked reduction for all odd orders: the tree order is unchanged,
    and deleting one host vertex loses at most one high vertex and one degree. -/
theorem vertexTarget_odd_of_even (k : Nat) :
    VertexTarget (2*k) → VertexTarget (2*k+1) := by
  intro hEven G hHigh t T hT hSize
  have hHigh' : k+1 ≤ G.numHigh (k+1) := by
    have hh : (2*k+1+1)/2 = k+1 := by omega
    simpa [hh] using hHigh
  have hloss := G.numHigh_deleteZero k
  have hLow : k ≤ G.deleteZero.numHigh k := by omega
  have he : (2*k+1)/2 = k := by omega
  have he' : (2*k)/2 = k := by omega
  have hSize' : t ≤ (2*k)/2 := by omega
  have hCount' : (2*k+1)/2 ≤ G.deleteZero.numHigh ((2*k+1)/2) := by
    rw [he]
    exact hLow
  obtain ⟨φ⟩ := hEven G.deleteZero hCount' t T hT hSize'
  exact ⟨φ.liftDeleteZero⟩

theorem vertexTarget29_of_vertexTarget28 :
    VertexTarget 28 → VertexTarget 29 := by
  exact vertexTarget_odd_of_even 14

end Erdos580

#print axioms Erdos580.Graph.degree_deleteZero_loss_le_one
#print axioms Erdos580.Graph.numHigh_deleteZero
#print axioms Erdos580.vertexTarget_odd_of_even
#print axioms Erdos580.vertexTarget29_of_vertexTarget28
