import PellPeriodLocks
import A303656Sparse

namespace DoubleClock3634

open SplitReflection3557 FreshnessLock3557 NestedSplit3557 PellBinary3557
open UniformOddDepth CongruenceJoin OddInertNorm PellPeriodLocks A303656Menu
open InertPrime3557

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

def M : Nat := 3804710912
def K : Nat := 10467840
def J : Nat := 19957768089026388943065600
def L : Nat := 21948515196167894366799360

theorem native_parameters : M=2^11*29^2*47^2 ∧ K=2^9*3*5*29*47 := by decide

def indexClockRows (k : Nat) : List ResidueClass :=
  [⟨k,0⟩,⟨106,56⟩,⟨211,0⟩,⟨48921,48645⟩,⟨97843,0⟩]

def canonical (c : ResidueClass) : Int × Nat :=
  (c.seed%(c.modulus:Int),c.modulus)

/-- The exact signed CRT solver, normalized at its returned lcm, gives the
    archived native index and step. -/
theorem index_crt :
    (solve (indexClockRows K ++ [⟨297,21⟩,⟨1187,0⟩])).map canonical =
      some ((J:Int),L) := by decide

def lock2 : Lock :=
  ⟨2,211,1,92*211,(A303656Sparse.primeTrial_correct 211).mp (by decide),
    by decide,by decide,by decide,by decide,by decide⟩
def lock6 : Lock :=
  ⟨6,97843,1,47538*97843,(A303656Sparse.primeTrial_correct 97843).mp (by decide),
    by decide,by decide,by decide,by decide,by decide⟩
def lock10 : Lock :=
  ⟨10,1187,1,236*1187,(A303656Sparse.primeTrial_correct 1187).mp (by decide),
    by decide,by decide,by decide,by decide,by decide⟩

def nativeLocks : List Lock := [lock2,lock6,lock10]
def nativeClass : ResidueClass :=
  ⟨600517778157038991001,6449882445364894839043075587828762712427180086⟩

theorem native_join : solveLocks nativeLocks=some nativeClass := by decide

theorem return_K : MatrixReturn (M:Int) K :=
  matrix_return_of_coeff (fuel:=24) (by decide) (by decide)

theorem return_J : MatrixReturn (M:Int) J :=
  matrix_return_of_coeff (fuel:=85) (by decide) (by decide)

/-- Check both columns at once modulo the lcm of the original modulus and
    the three prime-square moduli. -/
theorem return_L_joined : MatrixReturn (Nat.lcm M nativeClass.modulus:Int) L :=
  matrix_return_of_coeff (fuel:=85) (by decide) (by decide)

private theorem native_height_seed : nativeClass.Holds (height (orbit J)) := by
  have h := height_read (m:=600517778157038991001) (n:=J) (s:=0) (fuel:=85)
    (a:=99553577793564040142) (b:=190248314817662442630) (by decide) (by decide)
  exact (Int.sub_zero (height (orbit J))) ▸ h

theorem height_ge74 (j : Nat) : 74≤height (orbit j) :=
  Int.le_trans (by decide : (74:Int)≤height (orbit 0)) (height_mono (Nat.zero_le _))

private theorem native_shift_le10 {w : Lock} (h : w∈nativeLocks) : w.shift≤10 := by
  simp only [nativeLocks,List.mem_cons,List.not_mem_nil,or_false] at h
  rcases h with rfl | rfl | rfl <;> decide

def LabelLock (cd : Label) (p : Nat) (digit : Int) (j : Nat) : Prop :=
  let z := height (orbit j)-(shift cd:Int)
  0<z ∧ z%(p:Int)^2=digit*p ∧ Depth (p:Int) 1 z ∧ ¬ TwoSquares z

/-- Every point of the fixed published progression is a full return and
    carries the exact depth-one residues of all three original labels. -/
theorem native_progression (r : Nat) :
    MatrixReturn (M:Int) (J+L*r) ∧
      LabelLock (0,0) 211 92 (J+L*r) ∧
      LabelLock (0,1) 97843 47538 (J+L*r) ∧
      LabelLock (2,0) 1187 236 (J+L*r) := by
  have hrM : MatrixReturn (M:Int) L :=
    return_divisor (Int.natCast_dvd_natCast.mpr (Nat.dvd_lcm_left _ _)) return_L_joined
  have hrD : MatrixReturn (nativeClass.modulus:Int) L :=
    return_divisor (Int.natCast_dvd_natCast.mpr (Nat.dvd_lcm_right _ _)) return_L_joined
  have hp (w : Lock) (hw : w∈nativeLocks) : w.shift<height (orbit J) := by
    have hh := height_ge74 J
    have h := native_shift_le10 hw
    omega
  have locks := lift_solved_locks native_join hrD native_height_seed hp r
  exact ⟨matrix_return_progression return_J hrM r,locks lock2 (by simp [nativeLocks]),
    locks lock6 (by simp [nativeLocks]),locks lock10 (by simp [nativeLocks])⟩

/-- The exact residue at the source's local 1187 anchor. -/
theorem shift10_anchor :
    (height (orbit 327612)-10)%(1187:Int)^2=236*1187 := by
  exact height_read (m:=1408969) (n:=327612) (s:=10) (fuel:=19)
    (a:=1140525) (b:=490828) (by decide) (by decide)

end DoubleClock3634

#print axioms DoubleClock3634.index_crt
#print axioms DoubleClock3634.native_join
#print axioms DoubleClock3634.return_K
#print axioms DoubleClock3634.return_L_joined
#print axioms DoubleClock3634.native_progression
#print axioms DoubleClock3634.shift10_anchor
