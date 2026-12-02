import RankCount
import SharedWheelChecks

namespace RankCount.Checks

open SparseWheel SharedWheel BinaryRank H91SharedData

set_option maxRecDepth 8192
set_option maxHeartbeats 1500000

private def sample : Array Nat := #[0,1,2,2,4,9,9]

theorem strict_rank_and_equal_boundaries :
    [0,2,3,9,10].map (rank sample) = [0,2,4,5,7] ∧
    sliceCount sample 2 9 = 3 ∧ sliceCount sample 9 10 = 2 ∧
    sliceCount sample 2 2 = 0 ∧ sliceCount sample 9 2 = 0 ∧
    rank (#[] : Array Nat) 6 = 0 := by
  decide +kernel

theorem wrap_and_seam :
    cyclicCount sample 10 8 4 = 4 ∧ cyclicCount sample 10 8 2 = 2 ∧
    cyclicCount sample 10 8 0 = 0 ∧ cyclicCount sample 10 8 10 = 7 := by
  decide +kernel

theorem native_root_periodic_count :
    periodicCount period25799 period51599 25797 lo hi roots25799 roots51599 = 16 := by
  have hOrder : sortedScaling period51599 25797
      (translate period51599 (residue period51599 lo) roots51599) = [1873,12296] :=
    scaling_eq_of_sorted_perm (by decide +kernel) (by decide +kernel)
  simp only [periodicCount, tailCount,
    if_neg (show (hi+1-lo).toNat%(period25799*period51599) ≠ 0 by decide +kernel),
    clipCount, hOrder]
  decide +kernel

theorem native_shared_counts :
    sharedCount period25799 period51599 25797 lo hi roots25799 roots51599 = 16 ∧
    sharedCount (period25799*25799) period51599 0 lo hi lifted25799 roots51599 = 0 ∧
    sharedCount (period839*839) period45307 0 lo hi lifted839 roots45307 = 0 := by
  refine ⟨?_, by decide +kernel, by decide +kernel⟩
  rw [sharedCount_correct (by decide) (by decide) (by decide)
    (by simp [Canonical, period25799, roots25799])
    (by simp [Canonical, period51599, roots51599]) (by decide) (by decide)]
  exact SharedWheel.Checks.h91_signed_window.2.2.2.2.2.1

theorem count_modulus_one_and_endpoints :
    sharedCount 6 3 0 (-8) 15 [1,4] [1] = 8 ∧
    sharedCount 4 4 0 (-8) 7 [1,3] [1] = 4 ∧
    sharedCount 4 4 0 (-7) (-7) [1,3] [1] = 1 ∧
    sharedCount 4 4 0 2 1 [1,3] [1] = 0 := by
  decide +kernel

theorem two_nonempty_shared_buckets :
    sharedCount 6 9 2 (-7) 11 [1,2] [4,2] = 2 ∧
    sharedCount 6 9 2 (-7) 13 [1,2] [4,2] = 3 := by
  decide +kernel

end RankCount.Checks

#print axioms BinaryRank.bisect_width
#print axioms BinaryRank.rank_spec
#print axioms BinaryRank.rank_eq_count
#print axioms BinaryRank.slice_eq_take_drop
#print axioms BinaryRank.sliceCount_correct
#print axioms BinaryRank.cyclicCount_correct
#print axioms RankCount.rowCount_correct
#print axioms RankCount.clipCount_correct
#print axioms RankCount.full_cycle
#print axioms RankCount.fullJoin_length
#print axioms RankCount.tailCount_correct
#print axioms RankCount.periodicCount_correct
#print axioms RankCount.quotientCount_correct
#print axioms RankCount.sharedCount_correct
#print axioms RankCount.Checks.strict_rank_and_equal_boundaries
#print axioms RankCount.Checks.wrap_and_seam
#print axioms RankCount.Checks.native_root_periodic_count
#print axioms RankCount.Checks.native_shared_counts
#print axioms RankCount.Checks.count_modulus_one_and_endpoints
#print axioms RankCount.Checks.two_nonempty_shared_buckets
