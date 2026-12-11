import Std

namespace Erdos580.N28

def cycleLabels : List Nat := List.range 10

/-- A subset of the labels of a 10-cycle, represented by the ten low bits. -/
def maskSize (mask : Nat) : Nat := cycleLabels.countP mask.testBit

/-- Forward differences 4, 5, 6 correspond to cyclic distances 4 and 5. -/
def allowedMask (mask : Nat) : Bool :=
  cycleLabels.all fun i => cycleLabels.all fun j =>
    !(mask.testBit i && mask.testBit j &&
      (j-i == 4 || j-i == 5 || j-i == 6))

def permittedMasks : List Nat := (List.range 1024).filter allowedMask

set_option maxRecDepth 40000
set_option maxHeartbeats 0

theorem count_permitted_masks : permittedMasks.length = 81 := by decide

theorem permitted_mask_size_check :
    permittedMasks.all (fun m => decide (maskSize m ≤ 4)) = true := by decide

/-- Exact finite fact used in the third-leg insertion argument. This does
not formalize the graph step which constructs the leg from disallowed pairs. -/
theorem mask_size_at_most_four (m : Nat) (h : m < 1024) (a : allowedMask m = true) :
    maskSize m ≤ 4 := by
  have hm : m ∈ permittedMasks := List.mem_filter.mpr ⟨List.mem_range.mpr h, a⟩
  exact of_decide_eq_true (List.all_eq_true.mp permitted_mask_size_check m hm)

end Erdos580.N28

#print axioms Erdos580.N28.count_permitted_masks
#print axioms Erdos580.N28.mask_size_at_most_four
