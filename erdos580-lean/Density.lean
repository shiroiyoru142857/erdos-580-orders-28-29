import Std

namespace Erdos580

/-- Arithmetic of a normalized split into k high vertices of degree k and an
independent low side: m internal high edges, b crossing edges, e total edges.
The two handshaking identities are hypotheses, not a formal graph normalization. -/
theorem normalized_edge_balance (k m b e : Nat)
    (highSum : 2 * m + b = k*k) (split : e = m+b) :
    e+m = k*k := by
  omega

theorem normalized_density_remainder (k m b e : Nat)
    (hk : 2 ≤ k)
    (highSum : 2*m+b = k*k) (split : e=m+b)
    (edgeStrict : e < k*(k-2)) : 2*k+1 ≤ m := by
  have h := normalized_edge_balance k m b e highSum split
  have hdecomp : k*(k-2) + k*2 = k*k := by
    rw [← Nat.mul_add]
    congr 1
    omega
  rw [Nat.mul_comm k 2] at hdecomp
  omega

/-- External-cut identity, stated without truncated subtraction.
Here Y has y high vertices, X has x, cross is the X--Y edge count,
and bx/by count edges from X/Y into the independent part. -/
theorem external_cut_identity (k x y ex ey cross bx sy E : Nat)
    (hX : 2*ex+cross+bx = k*x)
    (hY : 2*ey+cross+sy = k*y)
    (hE : bx+sy = E) :
    2*ey+k*x+E = 2*ex+k*y+2*bx := by
  omega

/-- The degree-sum lower bound on the number of common independent-side
neighbors of a pair, once the two cardinality identities and inclusion-exclusion
are expressed in natural numbers. -/
theorem common_neighbor_budget (k dx dy nx ny shared : Nat)
    (hx : nx+dx = k) (hy : ny+dy = k)
    (unionCap : nx+ny ≤ k+shared) :
    k ≤ dx+dy+shared := by
  omega

/-- Capacity calculation from the final n=28 spider case.
The input 56 is fourteen low labels times
four allowed cycle neighbors. There are ten normalized high vertices on C. -/
theorem n28_spider_degree_budget (m crossCS sumC sumO : Nat)
    (hM : m ≤ 51) (hCS : crossCS ≤ 14*4)
    (hC : sumC+crossCS = 10*14) (hO : sumC+sumO=2*m) :
    84 ≤ sumC ∧ sumO ≤ 18 := by
  omega

theorem n28_spider_other_outside (d a b c : Nat)
    (hD : d ≤ 8) (hSum : d+a+b+c ≤ 18) :
    d+a ≤ 11 ∨ d+b ≤ 11 ∨ d+c ≤ 11 := by
  omega

end Erdos580

#print axioms Erdos580.normalized_edge_balance
#print axioms Erdos580.normalized_density_remainder
#print axioms Erdos580.external_cut_identity
#print axioms Erdos580.common_neighbor_budget
#print axioms Erdos580.n28_spider_degree_budget
#print axioms Erdos580.n28_spider_other_outside
