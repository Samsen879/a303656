import SharedWheel
import H91SharedData

namespace SharedWheel.Checks

open SparseWheel H91SharedData

set_option maxRecDepth 8192
set_option maxHeartbeats 1500000

private def rootOffsets : List Nat :=
  join period25799 period51599 25797 332781301
    (translate period25799 (residue period25799 lo) roots25799)
    (translate period51599 (residue period51599 lo) roots51599)

private theorem offsetValues :
    rootOffsets = [113715844,312050868,37265719,171711996,170207966,
      304654243,179108621,313554898] := by
  have hOrder : sortedScaling period51599 25797
      (translate period51599 (residue period51599 lo) roots51599) = [1873,12296] :=
    scaling_eq_of_sorted_perm (by decide +kernel) (by decide +kernel)
  simp only [rootOffsets, join, hOrder]
  decide +kernel

private theorem rootWheelExpansion :
    sharedJoin period25799 period51599 25797 lo hi roots25799 roots51599 =
      (periodLifts 332781301 665920626 rootOffsets).map (fun i : Nat => lo+(i : Int)) := by
  rw [sharedJoin_gcd_one (by decide) (by decide +kernel),
    quotientJoin, if_neg (by decide : period51599 ≠ 1)]
  simp only [periodicJoin]
  rw [periodicPrefix, if_neg (by decide : ¬(hi+1-lo).toNat ≤ period25799*period51599)]
  rfl

theorem h91_signed_window :
    period25799 = 12899 ∧ period51599 = 25799 ∧
    roots25799 = [3794,6042,11195,11540] ∧ roots51599 = [17502,25190] ∧
    let results := sharedJoin period25799 period51599 25797 lo hi roots25799 roots51599
    period25799*25797%period51599 = 1 ∧
    results.length = 16 ∧ results.Nodup ∧ results.Perm signedPoints := by
  rw [rootWheelExpansion, offsetValues]
  decide +kernel

theorem h91_period_count :
    let p := period25799*period51599
    let width := (hi+1-lo).toNat
    p = 332781301 ∧ width/p = 2 ∧ width%p = 358024 ∧ rootOffsets.length = 8 ∧
      (rootOffsets.filter (fun r => decide (r < width%p))).length = 0 := by
  rw [offsetValues]
  decide +kernel

theorem h91_lifted_25799_keys :
    period25799*25799 = 332781301 ∧ (period25799*25799).gcd period51599 = 25799 ∧
    lifted25799 = [199254647,284261305,248046066,235469886] ∧
    lifted25799.map (· % 25799) = [8970,7923,14480,2413] ∧
    matchingKeys ((period25799*25799).gcd period51599) lifted25799 roots51599 = [] := by
  decide +kernel

theorem h91_lifted_839_keys :
    period839*839 = 351541 ∧ period45307 = 839 ∧ (period839*839).gcd period45307 = 839 ∧
    lifted839 = [23081,47402] ∧ lifted839.map (· % 839) = [428,418] ∧
    roots45307 = [408,438] ∧
    matchingKeys ((period839*839).gcd period45307) lifted839 roots45307 = [] := by
  decide +kernel

theorem h91_lifted_windows_empty (L H : Int) :
    sharedJoin (period25799*25799) period51599 0 L H lifted25799 roots51599 = [] ∧
    sharedJoin (period839*839) period45307 0 L H lifted839 roots45307 = [] :=
  ⟨sharedJoin_empty_of_keys h91_lifted_25799_keys.2.2.2.2,
    sharedJoin_empty_of_keys h91_lifted_839_keys.2.2.2.2.2.2⟩

private def demo (L H : Int) : List Int := sharedJoin 6 9 2 L H [1,2,4] [1,2,4,7]

private theorem demo_mem {L H x : Int} :
    x ∈ demo L H ↔ L ≤ x ∧ x ≤ H ∧ residue 6 x ∈ [1,2,4] ∧ residue 9 x ∈ [1,2,4,7] :=
  mem_sharedJoin (by decide) (by decide) (by decide)
    (by simp [Canonical]) (by simp [Canonical])

theorem shared_signed_endpoints :
    lower 3 1 (-7) = -2 ∧ upper 3 1 15 = 4 ∧
    (demo (-7) 15).Nodup ∧ (-5 : Int) ∈ demo (-7) 15 ∧ (2 : Int) ∈ demo (-7) 15 ∧
    (-8 : Int) ∉ demo (-7) 15 ∧ (16 : Int) ∉ demo (-7) 15 ∧
    (-8 : Int) ∈ demo (-8) 16 ∧ (16 : Int) ∈ demo (-8) 16 := by
  refine ⟨by decide,by decide,?_,?_⟩
  · exact sharedJoin_nodup (by decide) (by decide) (by decide)
      (by simp [Canonical]) (by simp [Canonical]) (by decide) (by decide)
  · repeat rw [demo_mem]
    decide +kernel

theorem quotient_one_cases :
    (-8 : Int) ∈ sharedJoin 6 3 0 (-8) 15 [1,4] [1] ∧
    sharedJoin 4 4 0 (-8) 7 [1,3] [1] = [-7,-3,1,5] ∧
    sharedJoin 4 4 0 2 1 [1,3] [1] = [] := by
  refine ⟨?_,by decide +kernel,by decide +kernel⟩
  apply (mem_sharedJoin (by decide) (by decide) (by decide)
    (by simp [Canonical]) (by simp [Canonical])).mpr
  decide +kernel

end SharedWheel.Checks

#print axioms SharedWheel.endpoint_iff
#print axioms SharedWheel.lift_address
#print axioms SharedWheel.lift_reconstruct
#print axioms SharedWheel.lift_quotient
#print axioms SharedWheel.residue_lift
#print axioms SharedWheel.mem_bucket_iff
#print axioms SharedWheel.bucket_canonical
#print axioms SharedWheel.bucket_nodup
#print axioms SharedWheel.mem_matchingKeys
#print axioms SharedWheel.matchingKeys_nodup
#print axioms SharedWheel.mem_quotientJoin
#print axioms SharedWheel.quotientJoin_nodup
#print axioms SharedWheel.shared_residue
#print axioms SharedWheel.lift_injective
#print axioms SharedWheel.sharedJoin_empty_of_keys
#print axioms SharedWheel.sharedJoin_gcd_one
#print axioms SharedWheel.gcd_quotients
#print axioms SharedWheel.mem_sharedJoin
#print axioms SharedWheel.sharedJoin_nodup
#print axioms SharedWheel.periodLifts_length
#print axioms SharedWheel.periodicPrefix_length
#print axioms SharedWheel.periodicJoin_length
#print axioms SharedWheel.sharedJoin_length_sum
#print axioms SharedWheel.Checks.h91_signed_window
#print axioms SharedWheel.Checks.h91_period_count
#print axioms SharedWheel.Checks.h91_lifted_25799_keys
#print axioms SharedWheel.Checks.h91_lifted_839_keys
#print axioms SharedWheel.Checks.h91_lifted_windows_empty
#print axioms SharedWheel.Checks.shared_signed_endpoints
#print axioms SharedWheel.Checks.quotient_one_cases
