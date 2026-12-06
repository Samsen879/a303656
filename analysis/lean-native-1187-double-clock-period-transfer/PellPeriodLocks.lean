import PellBinary3557
import UniformLockJoin

namespace PellPeriodLocks

open SplitReflection3557 FreshnessLock3557 NestedSplit3557
open UniformOddDepth CongruenceJoin OddInertNorm

private theorem reduce_red {m d : Int} (hd : d∣m) (p : Pair) :
    red d (red m p)=red d p :=
  Prod.ext (Int.emod_emod_of_dvd _ hd) (Int.emod_emod_of_dvd _ hd)

/-- A full matrix return projects to every divisor modulus. -/
theorem return_divisor {m d : Int} {j : Nat} (hd : d∣m)
    (h : MatrixReturn m j) : MatrixReturn d j := by
  obtain ⟨h1,h2⟩ := h
  rw [walk_red] at h1 h2
  constructor
  · rw [walk_red]
    simpa only [reduce_red hd] using congrArg (red d) h1
  · rw [walk_red]
    simpa only [reduce_red hd] using congrArg (red d) h2

/-- Reduction by a verified full return works on both basis columns. -/
theorem return_index_mod {m : Int} {k : Nat} (hk : MatrixReturn m k) (j : Nat) :
    MatrixReturn m j ↔ MatrixReturn m (j%k) := by
  unfold MatrixReturn
  rw [return_walk _ _ hk.1 j,return_walk _ _ hk.2 j]

private def addVec (v w : Pair) : Pair := (v.1+w.1,v.2+w.2)

private theorem walk_addVec (k : Nat) (v w : Pair) :
    walk step k (addVec v w)=addVec (walk step k v) (walk step k w) := by
  induction k with
  | zero => rfl
  | succ k ih =>
    rw [walk,ih,walk,walk]
    apply Prod.ext <;> simp only [step,addVec] <;> grind

private theorem red_addVec {m : Int} {a b c d : Pair}
    (h1 : red m a=red m b) (h2 : red m c=red m d) :
    red m (addVec a c)=red m (addVec b d) := by
  have h₁ : a.1%m=b.1%m := congrArg Prod.fst h1
  have h₂ : c.1%m=d.1%m := congrArg Prod.fst h2
  have h₃ : a.2%m=b.2%m := congrArg Prod.snd h1
  have h₄ : c.2%m=d.2%m := congrArg Prod.snd h2
  apply Prod.ext
  · change (a.1+c.1)%m=(b.1+d.1)%m
    rw [Int.add_emod a.1 c.1 m,h₁,h₂,← Int.add_emod]
  · change (a.2+c.2)%m=(b.2+d.2)%m
    rw [Int.add_emod a.2 c.2 m,h₃,h₄,← Int.add_emod]

/-- Both returning basis columns imply return of the original ordered state. -/
theorem return_original {m : Int} {k : Nat} (hk : MatrixReturn m k) :
    walk (modStep m) k (red m (1,1))=red m (1,1) := by
  obtain ⟨h1,h2⟩ := hk
  rw [walk_red] at h1 h2
  rw [walk_red]
  change red m (walk step k (addVec (1,0) (0,1)))=red m (addVec (1,0) (0,1))
  rw [walk_addVec]
  exact red_addVec h1 h2

theorem height_residue_of_index_congr {m s : Int} {k i j : Nat}
    (hk : MatrixReturn m k) (hj : j%k=i%k) :
    (height (orbit j)-s)%m=(height (orbit i)-s)%m := by
  have h := return_original hk
  have hs : red m (orbit j)=red m (orbit i) := by
    rw [orbit_period m h j,orbit_period m h i,hj]
  exact residue_height (congrArg Prod.fst hs)

/-- Uniform transfer from one positive witness point and a verified
    full matrix return at the common lock modulus. -/
theorem lift_locks_of_return {ws : List Lock} {e k : Nat}
    (hk : MatrixReturn (stride ws:Int) k)
    (hfit : ∀ w∈ws, w.Fits (height (orbit e)))
    (hpos : ∀ w∈ws, w.shift<height (orbit e)) :
    ∀ r : Nat, ∀ w∈ws,
      let x := height (orbit (e+k*r))
      0<x-w.shift ∧ w.Fits x ∧ Depth (w.prime:Int) w.depth (x-w.shift) ∧
        ¬ TwoSquares (x-w.shift) := by
  intro r w hw
  have hd := (stride_dvd ws (stride ws:Int)).mp (Int.dvd_refl _) w hw
  have hp := return_divisor hd hk
  have hr := height_residue_of_index_congr (s:=w.shift) hp (Nat.add_mul_mod_self_left e k r)
  have hval : w.Fits (height (orbit (e+k*r))) := hr.trans (hfit w hw)
  have hpval := Int.sub_pos_of_lt (Int.lt_of_lt_of_le (hpos w hw)
    (height_mono (Nat.le_add_right e (k*r))))
  have hdepth := w.depth_of_fits hval
  exact ⟨hpval,hval,hdepth,odd_integer_depth (Int.le_of_lt hpval) w.isPrime w.inert w.odd hdepth⟩

/-- The CRT solver's exact joined class can certify the whole starting vector
    of lock residues at once. -/
theorem lift_solved_locks {ws : List Lock} {c : ResidueClass} {e k : Nat}
    (hs : solveLocks ws=some c) (hk : MatrixReturn (c.modulus:Int) k)
    (hseed : c.Holds (height (orbit e)))
    (hpos : ∀ w∈ws, w.shift<height (orbit e)) :
    ∀ r : Nat, ∀ w∈ws,
      let x := height (orbit (e+k*r))
      0<x-w.shift ∧ w.Fits x ∧ Depth (w.prime:Int) w.depth (x-w.shift) ∧
        ¬ TwoSquares (x-w.shift) := by
  have hfit := (solveLocks_correct ws (height (orbit e))).mp (hs.symm ▸ hseed)
  have hm := solveLocks_modulus hs
  exact lift_locks_of_return (hm ▸ hk) hfit hpos

end PellPeriodLocks

#print axioms PellPeriodLocks.return_divisor
#print axioms PellPeriodLocks.return_index_mod
#print axioms PellPeriodLocks.return_original
#print axioms PellPeriodLocks.height_residue_of_index_congr
#print axioms PellPeriodLocks.lift_locks_of_return
#print axioms PellPeriodLocks.lift_solved_locks
