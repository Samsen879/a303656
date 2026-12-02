import WindowData

namespace D13SourceBridge

open D13Conditional

def physicalExponent (x : Nat) : Nat :=
  D13FullData.physicalScale * nativeU x

def InPhysicalWindow (x : Nat) : Prop :=
  exponentLow ≤ physicalExponent x ∧ physicalExponent x ≤ exponentHigh

/-- Exact original closed physical cut with the next index strictly outside. -/
theorem original_physical_endpoints :
    D13FullData.physicalScale * (NativeD13.firstU - NativeD13.stepU) < exponentLow ∧
    exponentLow ≤ physicalExponent 0 ∧
    physicalExponent (NativeD13.nativeSize-1) ≤ exponentHigh ∧
    exponentHigh < physicalExponent NativeD13.nativeSize := by
  decide +kernel

theorem physicalExponent_mono {x y : Nat} (h : x ≤ y) :
    physicalExponent x ≤ physicalExponent y :=
  Nat.mul_le_mul_left _ (Nat.add_le_add_left (Nat.mul_le_mul_left _ h) _)

theorem index_bound_of_physical {x : Nat} (h : physicalExponent x ≤ exponentHigh) :
    x < NativeD13.nativeSize := by
  by_cases hx : x < NativeD13.nativeSize
  · exact hx
  · have hnext := physicalExponent_mono (Nat.le_of_not_gt hx)
    have hcut := original_physical_endpoints.2.2.2
    omega

/-- The original closed physical window and half-open native index window are equivalent. -/
theorem physical_window_iff_index_bound (x : Nat) :
    InPhysicalWindow x ↔ x < NativeD13.nativeSize := by
  constructor
  · intro hx
    exact index_bound_of_physical hx.2
  · intro hx
    have hLast : x ≤ NativeD13.nativeSize-1 := by omega
    exact ⟨Nat.le_trans original_physical_endpoints.2.1 (physicalExponent_mono (Nat.zero_le x)),
      Nat.le_trans (physicalExponent_mono hLast) original_physical_endpoints.2.2.1⟩

theorem original_last_and_next :
    InPhysicalWindow D13FullData.finalIndexHi ∧
      ¬ InPhysicalWindow (D13FullData.finalIndexHi + 1) := by
  rw [physical_window_iff_index_bound, physical_window_iff_index_bound]
  decide +kernel

end D13SourceBridge
