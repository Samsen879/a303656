import NativeTripleData

namespace NativeTripleChecks

open NativeTripleData
open TripleMask

def floor (r : Nat) : Nat := floors[r]!

theorem reciprocal_barriers : ∀ r s t : Fin 17, r.val ≠ 0 → s.val ≠ 0 → t.val ≠ 0 →
    (((r.val*s.val*t.val)%17 : Nat) : Int) ∈ reciprocalMask →
    capReciprocal < floor r.val * floor s.val * floor t.val := by decide

theorem marked_barriers : ∀ r s t : Fin 17, r.val ≠ 0 → s.val ≠ 0 → t.val ≠ 0 →
    (((r.val*s.val*t.val)%17 : Nat) : Int) ∈ markedMask →
    capMarked < floor r.val * floor s.val * floor t.val := by decide

theorem reject_reciprocal {p q z : Nat}
    (hp0 : p%17 ≠ 0) (hq0 : q%17 ≠ 0) (hz0 : z%17 ≠ 0)
    (hp : floor (p%17) ≤ p) (hq : floor (q%17) ≤ q) (hz : floor (z%17) ≤ z)
    (hm : (((p*q*z)%17 : Nat) : Int) ∈ reciprocalMask)
    (hcap : p*q*z ≤ capReciprocal) : False := by
  apply triple_barrier floor (fun a => ((a : Nat) : Int) ∈ reciprocalMask)
    (by decide) hp0 hq0 hz0 hp hq hz hm hcap
  intro r s t hr hs ht hr0 hs0 ht0 h
  exact reciprocal_barriers ⟨r,hr⟩ ⟨s,hs⟩ ⟨t,ht⟩ hr0 hs0 ht0 h

theorem reject_marked {p q z : Nat}
    (hp0 : p%17 ≠ 0) (hq0 : q%17 ≠ 0) (hz0 : z%17 ≠ 0)
    (hp : floor (p%17) ≤ p) (hq : floor (q%17) ≤ q) (hz : floor (z%17) ≤ z)
    (hm : (((p*q*z)%17 : Nat) : Int) ∈ markedMask)
    (hcap : p*q*z ≤ capMarked) : False := by
  apply triple_barrier floor (fun a => ((a : Nat) : Int) ∈ markedMask)
    (by decide) hp0 hq0 hz0 hp hq hz hm hcap
  intro r s t hr hs ht hr0 hs0 ht0 h
  exact marked_barriers ⟨r,hr⟩ ⟨s,hs⟩ ⟨t,ht⟩ hr0 hs0 ht0 h

end NativeTripleChecks

#print axioms NativeTripleChecks.reciprocal_barriers
#print axioms NativeTripleChecks.marked_barriers
#print axioms NativeTripleChecks.reject_reciprocal
#print axioms NativeTripleChecks.reject_marked
