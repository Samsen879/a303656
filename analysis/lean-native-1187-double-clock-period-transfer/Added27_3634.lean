import DoubleClock3634

namespace Added27_3634

open SplitReflection3557 FreshnessLock3557 NestedSplit3557 PellBinary3557
open UniformOddDepth CongruenceJoin PellPeriodLocks A303656Menu DoubleClock3634

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

def M27 : Nat := 102727194624
def K27 : Nat := 31403520
def J27 : Nat := 463401537074153372160
def L27 : Nat := 560325628556020892160

theorem adverse_parameters : M27=27*M ∧ K27=3*K := by decide

theorem adverse_index_crt :
    (solve (indexClockRows K27)).map canonical=some ((J27:Int),L27) := by decide

def retainedLocks : List Lock := [lock2,lock6]
def retainedClass : ResidueClass := ⟨426210781186129,-945630654067013733530898⟩

theorem retained_join : solveLocks retainedLocks=some retainedClass := by decide

theorem return_K27 : MatrixReturn (M27:Int) K27 :=
  matrix_return_of_coeff (fuel:=25) (by decide) (by decide)

theorem return_J27 : MatrixReturn (M27:Int) J27 :=
  matrix_return_of_coeff (fuel:=69) (by decide) (by decide)

theorem return_L27_joined : MatrixReturn (Nat.lcm M27 retainedClass.modulus:Int) L27 :=
  matrix_return_of_coeff (fuel:=69) (by decide) (by decide)

private theorem retained_height_seed : retainedClass.Holds (height (orbit J27)) := by
  have h := height_read (m:=426210781186129) (n:=J27) (s:=0) (fuel:=69)
    (a:=115945670400580) (b:=182208828854771) (by decide) (by decide)
  exact (Int.sub_zero (height (orbit J27))) ▸ h

theorem adverse_anchor :
    (height (orbit J27)-10)%1187=214 :=
  height_read (m:=1187) (n:=J27) (s:=10) (fuel:=69)
    (a:=578) (b:=1062) (by decide) (by decide)

theorem return_27_nine : MatrixReturn 27 9 :=
  matrix_return_of_coeff (fuel:=4) (by decide) (by decide)

private theorem small_return_27 :
    ∀ j : Fin 9,
      (walk (modStep 27) j.val (red 27 (1,0))=red 27 (1,0) ∧
       walk (modStep 27) j.val (red 27 (0,1))=red 27 (0,1)) → j.val=0 := by decide

/-- The added 27 forces the index onto the 9-clock at every full return. -/
theorem return_forces_nine {j : Nat} (h : MatrixReturn (M27:Int) j) : j%9=0 := by
  have h27 : MatrixReturn 27 j := return_divisor (by decide : (27:Int)∣(M27:Int)) h
  have hm := (return_index_mod return_27_nine j).mp h27
  exact small_return_27 ⟨j%9,Nat.mod_lt _ (by decide)⟩ hm

theorem return_1187 : MatrixReturn 1187 297 :=
  matrix_return_of_coeff (fuel:=9) (by decide) (by decide)

theorem two_blocked_roots :
    (height (orbit 21)-10)%1187=0 ∧ (height (orbit 275)-10)%1187=0 ∧
      21%9≠0 ∧ 275%9≠0 :=
  ⟨height_read (m:=1187) (n:=21) (s:=10) (fuel:=5)
      (a:=1005) (b:=597) (by decide) (by decide),
    height_read (m:=1187) (n:=275) (s:=10) (fuel:=9)
      (a:=1105) (b:=168) (by decide) (by decide),by decide,by decide⟩

/-- Exactly the 33 addresses relevant after projecting the added 27 to the
    297-clock. No factorization or wider candidate enumeration is needed. -/
private theorem relevant_classes :
    ∀ t : Fin 33,
      let a := coeff 1187 9 (9*t.val)
      (70*((a.1+3*a.2)*(a.1+3*a.2))+4-10)%1187≠0 := by decide

/-- 1187 misses the original shift-10 residual at every full return of the
    enlarged, fixed modulus. This makes no assertion about other primes. -/
theorem adverse_no_1187 {j : Nat} (h : MatrixReturn (M27:Int) j) :
    ¬ (1187:Int)∣height (orbit j)-(shift (2,0):Int) := by
  change ¬ (1187:Int)∣height (orbit j)-10
  have h9 := return_forces_nine h
  have hd : (j%297)%9=0 := by rw [Nat.mod_mod_of_dvd _ (by decide : 9∣297),h9]
  have hjlt : j%297<297 := Nat.mod_lt _ (by decide)
  let t := (j%297)/9
  have ht : j%297=9*t := by
    have hx := Nat.mod_add_div (j%297) 9
    omega
  have htl : t<33 := by omega
  have haddr : j%297=(9*t)%297 := by rw [Nat.mod_eq_of_lt (by omega : 9*t<297),← ht]
  have hr := height_residue_of_index_congr (s:=10) return_1187 haddr
  have htab := relevant_classes ⟨t,htl⟩
  change (70*(((coeff 1187 9 (9*t)).1+3*(coeff 1187 9 (9*t)).2)*
    ((coeff 1187 9 (9*t)).1+3*(coeff 1187 9 (9*t)).2))+4-10)%1187≠0 at htab
  have hco : coeff 1187 9 (9*t)=((coeff 1187 9 (9*t)).1,(coeff 1187 9 (9*t)).2) := rfl
  have hread := height_read (m:=1187) (s:=10) (n:=9*t) (fuel:=9) (by omega) hco
  intro hdiv
  apply htab
  rw [← hread,← hr]
  exact Int.emod_eq_zero_of_dvd hdiv

theorem adverse_progression (r : Nat) :
    MatrixReturn (M27:Int) (J27+L27*r) ∧
      LabelLock (0,0) 211 92 (J27+L27*r) ∧
      LabelLock (0,1) 97843 47538 (J27+L27*r) ∧
      ¬ (1187:Int)∣height (orbit (J27+L27*r))-(shift (2,0):Int) := by
  have hrM : MatrixReturn (M27:Int) L27 :=
    return_divisor (Int.natCast_dvd_natCast.mpr (Nat.dvd_lcm_left _ _)) return_L27_joined
  have hrD : MatrixReturn (retainedClass.modulus:Int) L27 :=
    return_divisor (Int.natCast_dvd_natCast.mpr (Nat.dvd_lcm_right _ _)) return_L27_joined
  have hp (w : Lock) (hw : w∈retainedLocks) : w.shift<height (orbit J27) := by
    have hh := height_ge74 J27
    simp only [retainedLocks,List.mem_cons,List.not_mem_nil,or_false] at hw
    rcases hw with rfl | rfl
    · change 2<height (orbit J27); omega
    · change 6<height (orbit J27); omega
  have locks := lift_solved_locks retained_join hrD retained_height_seed hp r
  have hm := matrix_return_progression return_J27 hrM r
  exact ⟨hm,locks lock2 (by simp [retainedLocks]),locks lock6 (by simp [retainedLocks]),
    adverse_no_1187 hm⟩

end Added27_3634

#print axioms Added27_3634.adverse_index_crt
#print axioms Added27_3634.retained_join
#print axioms Added27_3634.return_K27
#print axioms Added27_3634.return_L27_joined
#print axioms Added27_3634.adverse_anchor
#print axioms Added27_3634.return_forces_nine
#print axioms Added27_3634.two_blocked_roots
#print axioms Added27_3634.adverse_no_1187
#print axioms Added27_3634.adverse_progression
