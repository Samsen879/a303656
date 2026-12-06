import NativeCapacityData

namespace NativeCapacityChecks

open NativeCapacityData

def floor (r : Nat) : Nat := floor33[r]!
def weight (r : Nat) : Nat := pairFloor[r]!

theorem pair_minima :
    ∀ r s t : Fin 17, r.val ≠ 0 → s.val ≠ 0 → t.val ≠ 0 →
      (((r.val*s.val*t.val)%17 : Nat) : Int) ∈ TripleMask.markedMask →
      weight r.val ≤ floor s.val*floor t.val := by decide

theorem owner30_cap {p b c : Nat}
    (hp : p%17 ≠ 0) (hb : b%17 ≠ 0) (hc : c%17 ≠ 0)
    (hB : floor (b%17) ≤ b) (hC : floor (c%17) ≤ c)
    (hm : (((p*b*c)%17 : Nat) : Int) ∈ TripleMask.markedMask)
    (hcut : p*b*c ≤ cap) : p ≤ cap/weight (p%17) := by
  have positive : ∀ r : Fin 17, r.val ≠ 0 → 0 < weight r.val := by decide
  apply StockCapacity.capacity floor floor weight (· ≠ 0) (· ≠ 0) (· ≠ 0)
    (fun r => (r : Int) ∈ TripleMask.markedMask) (by decide) hp hb hc hB hC hm hcut
    (positive ⟨p%17,Nat.mod_lt _ (by decide)⟩ hp)
  intro r s t hr hs ht h0 h1 h2 hmask
  exact pair_minima ⟨r,hr⟩ ⟨s,hs⟩ ⟨t,ht⟩ h0 h1 h2 hmask

theorem projected_phase {p b c : Nat}
    (hb : b%8208 = 1) (hc : c%8208 = 1)
    (h : (p*(b*c))%37192366944 = 42853334421193638544889083851621121%37192366944) :
    p%432 = 1 := by
  have b432 := congrArg (· % 432) hb
  have c432 := congrArg (· % 432) hc
  change b%8208%432 = 1%432 at b432
  change c%8208%432 = 1%432 at c432
  rw [Nat.mod_mod_of_dvd _ (by decide : 432 ∣ 8208)] at b432 c432
  have pair432 : (b*c)%432 = 1 := by
    rw [Nat.mul_mod, b432,c432]
  have hp := StockCapacity.project_phase (by decide : 432 ∣ 37192366944) pair432 h
  exact hp

theorem repeated_prefix_empty :
    ¬ (∃ p : Int, 311948513019 ≤ p ∧ p ≤ 318657389270 ∧
      p%706654971936 = 633829754593%706654971936) := by
  intro h
  have hb := (JointLift.first_iff_nonempty (by decide : (0 : Int) < 706654971936)).mp h
  exact (by decide : ¬ JointLift.first 311948513019 633829754593 706654971936 ≤
    318657389270) hb

theorem projected_prefix_unique {p : Int}
    (hx : 311525830522 ≤ p ∧ p ≤ 318225616413)
    (hr : p%706654971936 = 313621409089%706654971936) :
    p = 313621409089 :=
  JointLift.unique_in_short_window (L := 311525830522) (H := 318225616413)
    (by decide) (by decide) hx (by decide) hr

example : (311948520193 : Int)%8208 = 1 ∧
    311948513019 ≤ (311948520193 : Int) ∧ (311948520193 : Int) ≤ 318657389270 := by decide
example : cap/weight 3 = 295749150976 ∧ cap/weight 1 = 318657389270 := by decide

end NativeCapacityChecks

#print axioms NativeCapacityChecks.pair_minima
#print axioms NativeCapacityChecks.owner30_cap
#print axioms NativeCapacityChecks.projected_phase
#print axioms NativeCapacityChecks.repeated_prefix_empty
#print axioms NativeCapacityChecks.projected_prefix_unique
