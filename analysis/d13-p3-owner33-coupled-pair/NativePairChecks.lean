import NativePairData

namespace NativePairChecks

open NativePairData
open SingletonMask

def floor (r : Nat) : Nat := floors[r]!

theorem cap1_barriers : ∀ r s : Fin 17, r.val ≠ 0 → s.val ≠ 0 →
    (((r.val*s.val)%17 : Nat) : Int) ∈ mask1 →
    cap1 < floor r.val * floor s.val := by decide

theorem cap3_barriers : ∀ r s : Fin 17, r.val ≠ 0 → s.val ≠ 0 →
    (((r.val*s.val)%17 : Nat) : Int) ∈ mask3 →
    cap3 < floor r.val * floor s.val := by decide

theorem reject_cap1 {p q : Nat}
    (hp0 : p%17 ≠ 0) (hq0 : q%17 ≠ 0)
    (hp : floor (p%17) ≤ p) (hq : floor (q%17) ≤ q)
    (hm : (((p*q)%17 : Nat) : Int) ∈ mask1) (hcap : p*q ≤ cap1) : False := by
  apply PairThreshold.reject_by_thresholds floor
    (fun a => ((a : Nat) : Int) ∈ mask1) (by decide) hp0 hq0 hp hq hm hcap
  intro r s hr hs hr0 hs0 h
  exact cap1_barriers ⟨r,hr⟩ ⟨s,hs⟩ hr0 hs0 h

theorem reject_cap3 {p q : Nat}
    (hp0 : p%17 ≠ 0) (hq0 : q%17 ≠ 0)
    (hp : floor (p%17) ≤ p) (hq : floor (q%17) ≤ q)
    (hm : (((p*q)%17 : Nat) : Int) ∈ mask3) (hcap : p*q ≤ cap3) : False := by
  apply PairThreshold.reject_by_thresholds floor
    (fun a => ((a : Nat) : Int) ∈ mask3) (by decide) hp0 hq0 hp hq hm hcap
  intro r s hr hs hr0 hs0 h
  exact cap3_barriers ⟨r,hr⟩ ⟨s,hs⟩ hr0 hs0 h

end NativePairChecks

#print axioms NativePairChecks.cap1_barriers
#print axioms NativePairChecks.cap3_barriers

#print axioms NativePairChecks.reject_cap1
#print axioms NativePairChecks.reject_cap3
