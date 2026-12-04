import UniformLockJoin

namespace UniformOddDepthControls

open UniformOddDepth CongruenceJoin InertPrime3557 FreshnessLock3557 OddInertNorm

private theorem prime_from_finite (p : Nat) (hp : 2≤p)
    (hs : ∀ d : Fin (p+1), d.val∣p → d.val=1 ∨ d.val=p) :
    IsPrime p :=
  ⟨hp,fun d hd => hs ⟨d,Nat.lt_succ_of_le (Nat.le_of_dvd (by omega) hd)⟩ hd⟩

private theorem prime3 : IsPrime 3 := prime_from_finite 3 (by decide) (by decide)
private theorem prime7 : IsPrime 7 := prime_from_finite 7 (by decide) (by decide)

def lock28 : Lock := lockAt 31 28 3 1 prime3 (by decide) (by decide) (by decide)
def lock10 : Lock := lockAt 31 10 7 1 prime7 (by decide) (by decide) (by decide)
def other28 : Lock := lockAt 34 28 3 1 prime3 (by decide) (by decide) (by decide)

def rows : List Lock := [lock28,lock10]

theorem concrete_join : solveLocks rows=some ⟨441,31⟩ := by decide
theorem incompatible_locks : solveLocks [lock28,other28]=none := by decide

/-- Two original numerical shifts, 28 and 10, on one integer progression.
    The exact residues are 3 modulo 9 and 21 modulo 49. -/
theorem two_shift_progression :
    stride rows=441 ∧ first 32 31 rows=472 ∧
      ∀ t : Int, 0≤t →
        let x := 472+441*t
        (0<x-28 ∧ (x-28)%9=3 ∧ Depth 3 1 (x-28) ∧ ¬ TwoSquares (x-28)) ∧
        (0<x-10 ∧ (x-10)%49=21 ∧ Depth 7 1 (x-10) ∧ ¬ TwoSquares (x-10)) := by
  have hstep : stride rows=441 := by decide
  have hfirst : first 32 31 rows=472 := by decide
  have hx := uniform_exclusion rows 32 31 (solveLocks_seed concrete_join)
  refine ⟨hstep,hfirst,?_⟩
  intro t ht
  have h28 := hx.2.2.2 t ht lock28 (by simp [rows])
  have h10 := hx.2.2.2 t ht lock10 (by simp [rows])
  dsimp only at h28 h10
  rw [hstep,hfirst] at h28 h10
  exact ⟨h28,h10⟩

/-- 22 retains the residue 3 modulo 9 at shift 28 but its residual is −6.
    At 25 the depth is still one, while the exact residue is now 6 modulo 9.
    At 28 the residual is zero, represented by (0,0), and has no exact depth. -/
theorem signed_and_zero_boundaries :
    lock28.Fits 22 ∧ Depth 3 1 (-6) ∧ ¬ 0<(-6:Int) ∧
    Depth 3 1 (-3) ∧ ¬ lock28.Fits 25 ∧
    TwoSquares 0 ∧ ¬ lock28.Fits 28 ∧ ¬ Depth 3 1 0 := by
  exact ⟨by unfold Lock.Fits; decide,by decide,by decide,by decide,
    by unfold Lock.Fits; decide,(zero_boundary 3 1).1,
    by unfold Lock.Fits; decide,(zero_boundary 3 1).2.2⟩

/-- Moduli 9 and 15 share a factor. Their exact join has modulus 45.
    Replacing 45 by the product 135 loses the genuine solution 31. -/
theorem noncoprime_join_control :
    solve [⟨9,4⟩,⟨15,1⟩]=some ⟨45,-14⟩ ∧
      Congruent 9 31 4 ∧ Congruent 15 31 1 ∧
      Congruent 45 31 (-14) ∧ ¬ Congruent 135 31 (-14) := by
  unfold Congruent
  decide

end UniformOddDepthControls

#print axioms UniformOddDepthControls.concrete_join
#print axioms UniformOddDepthControls.incompatible_locks
#print axioms UniformOddDepthControls.two_shift_progression
#print axioms UniformOddDepthControls.signed_and_zero_boundaries
#print axioms UniformOddDepthControls.noncoprime_join_control
