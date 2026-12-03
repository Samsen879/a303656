import ScopeData

namespace ScopeEntry.Checks

open Native

set_option maxRecDepth 5000
set_option maxHeartbeats 3000000

theorem concrete_floor_bounds :
    high/(base*floor) = 471315330545295571 ∧ high/(base*(floor*floor)) = cap := by
  decide +kernel

theorem low_cap_from_two {s u : Nat} (hu : floor*floor ≤ u) (he : base*s*u ≤ high) :
    s ≤ cap := by
  have h := cap_from_residual_floor (by decide : 0 < base)
    (by decide : 0 < floor*floor) hu he
  rwa [concrete_floor_bounds.2] at h

theorem stock_packets_value : stockProduct packets = known := by decide +kernel

theorem bounded_inventory :
    lowMenu.length = 37 ∧ (signedKeys lowMenu).length = 74 ∧
    (boundedMenu cap packets).all (fun d => decide (d ∈ lowMenu)) = true ∧
    lowMenu.all (fun d => decide (d ∈ boundedMenu cap packets)) = true := by
  decide +kernel

theorem menu37_from_local_certificates (hc : ∀ p ∈ packets, localComplete cap p)
    {s : Nat} (hp : 0 < s) (hLow : s ≤ cap) (hStock : s ∣ known) : s ∈ lowMenu := by
  have hs := menu_complete hc hp hLow (stock_packets_value.symm ▸ hStock)
  exact of_decide_eq_true (List.all_eq_true.mp bounded_inventory.2.2.1 s hs)

/-- Entry of an exact original divisor, within the scope given by the source hypotheses. -/
theorem native_admission {e k N R C : Nat}
    (he : 0 < e) (hQuot : e*k = N) (hStock : N = base*(known*R)*C)
    (hMark : base ∣ e) (hExcluded : e.Coprime C) (hPR : known.Coprime R)
    (hFactors : ∀ p ∈ packets, localComplete cap p)
    (hLow : e.gcd known ≤ cap) (hHeight : low ≤ e ∧ e ≤ high) (hPhase : signedPhase9 e) :
    ∃ s tag u, (s,tag) ∈ signedKeys lowMenu ∧ s = e.gcd known ∧ u ∣ R ∧
      e = (base*s)*u ∧ (low+base*s-1)/(base*s) ≤ u ∧ u ≤ high/(base*s) ∧
      e % 96 = tag := by
  exact routed_key (by decide) he hQuot hStock hMark hExcluded (by decide +kernel) hPR
    (fun _ => menu37_from_local_certificates hFactors) hLow hHeight hPhase

theorem archived_exact_factor_shape :
    low ≤ archivedAddress ∧ archivedAddress ≤ high ∧
    archivedAddress = base*archivedS ∧ archivedAddress.gcd known = archivedS ∧
    cap < archivedS ∧ ¬ signedPhase9 archivedAddress := by decide +kernel

theorem j9_failed_range_transfer :
    signedPhase9 outsideAddress ∧ low ≤ outsideAddress ∧ outsideAddress ≤ high ∧
    outsideAddress = base*outsideS*outsideU ∧ outsideS ∣ known ∧
    outsideAddress.gcd known = outsideS ∧
    floor ≤ outsideU ∧ outsideU < floor*floor ∧
    cap < outsideS ∧ (outsideS,1) ∉ signedKeys lowMenu := by decide +kernel

theorem synthetic_exact_split :
    ∃ u, u ∣ 77 ∧ 315 = 5*((315 : Nat).gcd 9)*u :=
  canonical_split (k := 143) (N := 45045) (C := 13)
    (by decide) (by decide) (by decide) (by decide) (by decide) (by decide) (by decide)

end ScopeEntry.Checks

#print axioms ScopeEntry.canonical_split
#print axioms ScopeEntry.exact_height
#print axioms ScopeEntry.cap_from_residual_floor
#print axioms ScopeEntry.menu_complete
#print axioms ScopeEntry.routed_key
#print axioms ScopeEntry.Checks.concrete_floor_bounds
#print axioms ScopeEntry.Checks.low_cap_from_two
#print axioms ScopeEntry.Checks.stock_packets_value
#print axioms ScopeEntry.Checks.bounded_inventory
#print axioms ScopeEntry.Checks.menu37_from_local_certificates
#print axioms ScopeEntry.Checks.native_admission
#print axioms ScopeEntry.Checks.archived_exact_factor_shape
#print axioms ScopeEntry.Checks.j9_failed_range_transfer
#print axioms ScopeEntry.Checks.synthetic_exact_split
