import NativeMixedData

namespace NativeMixedChecks

open NativeMixedData

def floorC (r : Nat) : Nat := floors33[r]!

theorem labeled_minimum :
    ∀ r : Fin 17, (r.val : Int) ∈ TripleMask.markedMask →
      minimum ≤ floorA*floorB*floorC r.val := by decide

/-- The two fixed-order positions are one modulo 17. The third keeps
    its owner-33 residue bound. -/
theorem reject_signed_cap {p q z : Nat}
    (hp1 : p%17 = 1) (hq1 : q%17 = 1) (hz0 : z%17 ≠ 0)
    (hp : floorA ≤ p) (hq : floorB ≤ q) (hz : floorC (z%17) ≤ z)
    (hu : (((p*q*z)%17 : Nat) : Int) ∈ TripleMask.markedMask)
    (hcut : p*q*z ≤ cap) : False := by
  apply MixedThreshold.reject_of_table (fun _ => floorA) (fun _ => floorB) floorC
    (· = 1) (· = 1) (· ≠ 0) (fun r => (r : Int) ∈ TripleMask.markedMask)
    (by decide) hp hq hz hp1 hq1 hz0 hu hcut (by decide : cap < minimum)
  intro r s t _ _ ht hr hs _ hmask
  have htmask : (t : Int) ∈ TripleMask.markedMask := by
    simpa [hr,hs,Nat.mod_eq_of_lt ht] using hmask
  exact labeled_minimum ⟨t,ht⟩ htmask

/-- Attach the exact marked quotient and original upper square to the bound. -/
theorem reject_from_exact {p q z : Nat} {E0 N0 N e k g h i j c x : Int}
    (hp1 : p%17 = 1) (hq1 : q%17 = 1) (hz0 : z%17 ≠ 0)
    (hp : floorA ≤ p) (hq : floorB ≤ q) (hz : floorC (z%17) ≤ z)
    (hcut : p*q*z ≤ cap)
    (he : e = 17*(E0*(↑(p*q*z : Nat) : Int))) (hN : N = 17*N0) (hqN : N = e*k)
    (hi : 289 ∣ i*E0-1) (ha : 289 ∣ 153-i*(g*N0)) (hb : 289 ∣ 221-h*(17*E0))
    (hj : 17 ∣ j*(↑(p*q*z : Nat) : Int)-1) (hc : 4913 ∣ c-289)
    (hu : (↑(p*q*z : Nat) : Int)%17 ≠ 0)
    (hx : x*x = c-(g*k-h*e)*(g*k-h*e)) : False := by
  have hmask := TripleMask.marked_from_exact he hN hqN hi ha hb hj hc hu hx
  apply reject_signed_cap hp1 hq1 hz0 hp hq hz _ hcut
  exact_mod_cast hmask

end NativeMixedChecks

#print axioms NativeMixedChecks.labeled_minimum
#print axioms NativeMixedChecks.reject_signed_cap
#print axioms NativeMixedChecks.reject_from_exact
