import PellPrimePower
import DoubleClock3634

namespace PrimePowerFamily3634

open SplitReflection3557 FreshnessLock3557 NestedSplit3557 PellBinary3557
open UniformOddDepth CongruenceJoin PellPeriodLocks PellPrimePower DoubleClock3634

set_option maxRecDepth 8192
set_option maxHeartbeats 3000000

def modulus (a b c : Nat) : Nat := 2^a*29^b*47^c
def twoPeriod (a : Nat) : Nat := 16*2^(a-6)
def oddPeriod (b c : Nat) : Nat := 5*29^(b-1)*47^(c-1)
def upperPeriod (a b c : Nat) : Nat := (twoPeriod a*oddPeriod b c)*3

/-- Full return period for the three mark moduli. It may be larger than
    their least common return period. -/
def clockPeriod : Nat := 75483246501861338844

theorem clock_return : MatrixReturn (stride nativeLocks:Int) clockPeriod :=
  matrix_return_of_coeff (fuel:=67) (by decide) (by decide)

private theorem base2 : MatrixReturn ((2:Int)^6) 16 :=
  matrix_return_of_coeff (fuel:=5) (by decide) (by decide)
private theorem base29 : MatrixReturn ((29:Int)^2) 870 :=
  matrix_return_of_coeff (fuel:=10) (by decide) (by decide)
private theorem base47 : MatrixReturn ((47:Int)^2) 2256 :=
  matrix_return_of_coeff (fuel:=12) (by decide) (by decide)

private theorem period29_dvd (a b c : Nat) (hb : 2≤b) :
    870*29^(b-2)∣upperPeriod a b c := by
  refine ⟨8*2^(a-6)*47^(c-1),?_⟩
  unfold upperPeriod twoPeriod oddPeriod
  have hp : 29^(b-1)=29^(b-2)*29 := by rw [← Nat.pow_succ]; congr 1; omega
  rw [hp]
  change ((2*8)*2^(a-6)*(5*(29^(b-2)*29)*47^(c-1)))*3 =
    (2*3*5*29)*29^(b-2)*(8*2^(a-6)*47^(c-1))
  ac_rfl

private theorem period47_dvd (a b c : Nat) (hc : 2≤c) :
    2256*47^(c-2)∣upperPeriod a b c := by
  refine ⟨2^(a-6)*5*29^(b-1),?_⟩
  unfold upperPeriod twoPeriod oddPeriod
  have hp : 47^(c-1)=47^(c-2)*47 := by rw [← Nat.pow_succ]; congr 1; omega
  rw [hp]
  change (16*2^(a-6)*(5*29^(b-1)*(47^(c-2)*47)))*3 =
    (16*3*47)*47^(c-2)*(2^(a-6)*5*29^(b-1))
  ac_rfl

theorem upper_period_formula (a b c : Nat) :
    upperPeriod a b c=2^(max 4 (a-2))*3*5*29^(b-1)*47^(c-1) := by
  have h : max 4 (a-2)=4+(a-6) := by omega
  rw [h,upperPeriod,twoPeriod,oddPeriod,Nat.pow_add]
  change (16*2^(a-6)*(5*29^(b-1)*47^(c-1)))*3 =
    16*2^(a-6)*3*5*29^(b-1)*47^(c-1)
  ac_rfl

/-- All three independently lifted returns hold together at the actual
    product modulus. In particular a=0 is allowed. -/
theorem upper_return (a b c : Nat) (hb : 2≤b) (hc : 2≤c) :
    MatrixReturn (modulus a b c:Int) (upperPeriod a b c) := by
  have h2 := return_lift_iter (p:=2) (r:=6) (by decide) base2 (a-6)
  have h2d : (2^a:Nat)∣2^(6+(a-6)) := Nat.pow_dvd_pow 2 (by omega)
  have h2' : MatrixReturn ((2^a:Nat):Int) (twoPeriod a) :=
    return_divisor (by exact_mod_cast h2d) h2
  have h2K := return_at_multiple h2' (show twoPeriod a∣upperPeriod a b c from
    ⟨oddPeriod b c*3,by simp only [upperPeriod,Nat.mul_assoc]⟩)
  have h29 : MatrixReturn ((29^b:Nat):Int) (870*29^(b-2)) := by
    have hh := return_lift_iter (p:=29) (r:=2) (by decide) base29 (b-2)
    simpa only [show 2+(b-2)=b by omega,Int.natCast_pow] using hh
  have h47 : MatrixReturn ((47^c:Nat):Int) (2256*47^(c-2)) := by
    have hh := return_lift_iter (p:=47) (r:=2) (by decide) base47 (c-2)
    simpa only [show 2+(c-2)=c by omega,Int.natCast_pow] using hh
  have h29K := return_at_multiple h29 (period29_dvd a b c hb)
  have h47K := return_at_multiple h47 (period47_dvd a b c hc)
  have g2_29 : Nat.gcd (2^a) (29^b)=1 := Nat.pow_gcd_pow_of_gcd_eq_one (by decide)
  have g2_47 : Nat.gcd (2^a) (47^c)=1 := Nat.pow_gcd_pow_of_gcd_eq_one (by decide)
  have g29_47 : Nat.gcd (29^b) (47^c)=1 := Nat.pow_gcd_pow_of_gcd_eq_one (by decide)
  have gprod : Nat.gcd (2^a*29^b) (47^c)=1 :=
    (Nat.gcd_mul_right_left_of_gcd_eq_one g2_47).trans g29_47
  have lc1 : Nat.lcm (2^a) (29^b)=2^a*29^b :=
    Nat.lcm_eq_mul_iff.mpr (Or.inr (Or.inr g2_29))
  have lc2 : Nat.lcm (2^a*29^b) (47^c)=modulus a b c :=
    Nat.lcm_eq_mul_iff.mpr (Or.inr (Or.inr gprod))
  have h := return_lcm h2K h29K
  rw [lc1] at h
  have h' := return_lcm h h47K
  rwa [lc2] at h'

/-- The shared divisor obstruction is bounded uniformly by 12, including
    when the previously fixed exponents are arbitrarily large. -/
theorem shared_dvd_twelve (a b c : Nat) :
    Nat.gcd (upperPeriod a b c) clockPeriod∣12 := by
  have gr : Nat.gcd clockPeriod (oddPeriod b c)=1 := by
    have g29 : Nat.gcd clockPeriod (29^(b-1))=1 :=
      Nat.gcd_pow_right_of_gcd_eq_one (by decide)
    have g47 : Nat.gcd clockPeriod (47^(c-1))=1 :=
      Nat.gcd_pow_right_of_gcd_eq_one (by decide)
    rw [oddPeriod,Nat.mul_assoc,Nat.gcd_mul_right_right_of_gcd_eq_one
      (by decide : Nat.gcd clockPeriod 5=1),Nat.gcd_mul_right_right_of_gcd_eq_one g29,g47]
  have gt : Nat.gcd clockPeriod (twoPeriod a)∣4 := by
    let d : Nat := 18870811625465334711
    have htp : twoPeriod a=2^(4+(a-6)) := by rw [twoPeriod,Nat.pow_add]
    have hd : Nat.gcd (2^(4+(a-6))) d=1 :=
      Nat.gcd_pow_left_of_gcd_eq_one (by decide)
    rw [htp,Nat.gcd_comm clockPeriod,show clockPeriod=d*4 by decide,
      Nat.gcd_mul_right_right_of_gcd_eq_one hd]
    exact Nat.gcd_dvd_right _ _
  rw [Nat.gcd_comm,upperPeriod]
  apply Nat.dvd_trans (Nat.gcd_mul_right_dvd_mul_gcd _ _ _)
  rw [Nat.gcd_mul_left_right_of_gcd_eq_one gr]
  exact Nat.mul_dvd_mul gt (Nat.gcd_dvd_right clockPeriod 3)

def familyStep (a b c : Nat) : Nat := Nat.lcm (upperPeriod a b c) clockPeriod
def familyStart (a b c : Nat) : Nat :=
  (joinSeed (upperPeriod a b c) clockPeriod 0 (J:Int) %
      (familyStep a b c:Int)).toNat + familyStep a b c

theorem family_step_pos (a b c : Nat) : 0<familyStep a b c := by
  apply Nat.lcm_pos
  · unfold upperPeriod twoPeriod oddPeriod
    exact Nat.mul_pos (Nat.mul_pos
      (Nat.mul_pos (by decide) (Nat.pow_pos (by decide)))
      (Nat.mul_pos (Nat.mul_pos (by decide) (Nat.pow_pos (by decide)))
        (Nat.pow_pos (by decide)))) (by decide)
  · decide

theorem family_start_pos (a b c : Nat) : 0<familyStart a b c :=
  Nat.lt_of_lt_of_le (family_step_pos a b c) (Nat.le_add_left _ _)

private theorem add_reduced_mod {x : Int} {s d : Nat} (hs : 0<s) (h : d∣s) :
    (((x%(s:Int)).toNat+s:Nat):Int)%(d:Int)=x%(d:Int) := by
  have hsd : (d:Int)∣(s:Int) := Int.natCast_dvd_natCast.mpr h
  have hs0 : (s:Int)≠0 := by exact_mod_cast (Nat.ne_of_gt hs)
  rw [Int.natCast_add,Int.toNat_of_nonneg (Int.emod_nonneg _ hs0),
    Int.add_emod,Int.emod_eq_zero_of_dvd hsd,Int.add_zero,Int.emod_emod,
    Int.emod_emod_of_dvd _ hsd]

theorem start_spec (a b c : Nat) :
    upperPeriod a b c∣familyStart a b c ∧
    familyStart a b c%clockPeriod=J%clockPeriod := by
  have hcompat : Compatible (upperPeriod a b c) clockPeriod 0 (J:Int) := by
    change (Nat.gcd (upperPeriod a b c) clockPeriod:Int)∣(J:Int)-0
    rw [Int.sub_zero]
    exact Int.natCast_dvd_natCast.mpr
      (Nat.dvd_trans (shared_dvd_twelve a b c) (by decide : 12∣J))
  obtain ⟨h1,h2⟩ := joinSeed_spec hcompat
  have hstart1 := (add_reduced_mod (x:=joinSeed (upperPeriod a b c) clockPeriod 0 J)
    (family_step_pos a b c) (Nat.dvd_lcm_left (upperPeriod a b c) clockPeriod)).trans h1
  have hstart2 := (add_reduced_mod (x:=joinSeed (upperPeriod a b c) clockPeriod 0 J)
    (family_step_pos a b c) (Nat.dvd_lcm_right (upperPeriod a b c) clockPeriod)).trans h2
  constructor
  · apply Int.natCast_dvd_natCast.mp
    exact Int.dvd_of_emod_eq_zero (hstart1.trans (Int.zero_emod _))
  · exact Int.ofNat_inj.mp hstart2

private theorem native_seed_fits (w : Lock) (hw : w∈nativeLocks) :
    w.Fits (height (orbit J)) := by
  obtain ⟨_,h2,h6,h10⟩ := native_progression 0
  simp only [Nat.mul_zero,Nat.add_zero] at h2 h6 h10
  simp only [nativeLocks,List.mem_cons,List.not_mem_nil,or_false] at hw
  rcases hw with rfl | rfl | rfl
  · exact h2.2.1
  · exact h6.2.1
  · exact h10.2.1

private theorem native_pos (j : Nat) (w : Lock) (hw : w∈nativeLocks) :
    w.shift<height (orbit j) := by
  have hs : w.shift≤10 := by
    simp only [nativeLocks,List.mem_cons,List.not_mem_nil,or_false] at hw
    rcases hw with rfl | rfl | rfl <;> decide
  have h := height_ge74 j
  omega

/-- All indices on the positive progression are full returns at the actual
    variable modulus, with the original positive residuals, exact marked
    prime-square digits and no two-square representations. -/
theorem all_exponents (a b c : Nat) (hb : 2≤b) (hc : 2≤c) (r : Nat) :
    let j := familyStart a b c + familyStep a b c*r
    MatrixReturn (modulus a b c:Int) j ∧
      LabelLock (0,0) 211 92 j ∧ LabelLock (0,1) 97843 47538 j ∧
      LabelLock (2,0) 1187 236 j := by
  have hK := upper_return a b c hb hc
  have hs := start_spec a b c
  have hstart := return_at_multiple hK hs.1
  have hstep := return_at_multiple hK (Nat.dvd_lcm_left (upperPeriod a b c) clockPeriod)
  have hstepClock := return_at_multiple clock_return
    (Nat.dvd_lcm_right (upperPeriod a b c) clockPeriod)
  have hseed := height_residue_of_index_congr (s:=0) clock_return hs.2
  have hfits := (all_fits_iff nativeLocks native_seed_fits _).mpr
    (by simpa only [Int.sub_zero] using hseed)
  have locks := lift_locks_of_return hstepClock hfits (native_pos (familyStart a b c)) r
  exact ⟨matrix_return_progression hstart hstep r,
    locks lock2 (by simp [nativeLocks]),locks lock6 (by simp [nativeLocks]),
    locks lock10 (by simp [nativeLocks])⟩

/-- All three original label identities, in their original shift formula. -/
theorem original_labels :
    A303656Menu.shift (0,0)=2 ∧ A303656Menu.shift (0,1)=6 ∧
    A303656Menu.shift (2,0)=10 := by decide

/-- Literal original state and both exact expressions for its height. -/
theorem original_equations (j : Nat) :
    (MatrixPowerLift.Mat2.power pellMatrix j).applyVec (1,1)=orbit j ∧
    5*((orbit j).1*(orbit j).1)-3*((orbit j).2*(orbit j).2)=2 ∧
    height (orbit j)=42*((orbit j).2*(orbit j).2)+32 := by
  have h : pell (orbit j) := by
    induction j with
    | zero => change (5:Int)*(1*1)-3*(1*1)=2; decide
    | succ j ih => exact step_pell ih
  refine ⟨power_apply j (1,1),h,?_⟩
  unfold height
  unfold pell at h
  omega

private theorem archive_phase (a b c r d : Nat) (hd : d∣clockPeriod) :
    (familyStart a b c+familyStep a b c*r)%d=J%d := by
  have hm := Nat.dvd_trans hd (Nat.dvd_lcm_right (upperPeriod a b c) clockPeriod)
  obtain ⟨k,hk⟩ := hm
  change familyStep a b c=d*k at hk
  have hseed := congrArg (fun x : Nat => x%d) (start_spec a b c).2
  simp only [Nat.mod_mod_of_dvd _ hd] at hseed
  rw [hk,Nat.mul_assoc,Nat.add_mul_mod_self_left]
  exact hseed

/-- All six literal #3634 clock-address constraints are preserved too. -/
theorem original_phase (a b c r : Nat) :
    let j := familyStart a b c + familyStep a b c*r
    j%106=56 ∧ j%211=0 ∧ j%48921=48645 ∧ j%97843=0 ∧ j%297=21 ∧ j%1187=0 :=
  ⟨archive_phase a b c r 106 (by decide), archive_phase a b c r 211 (by decide),
    archive_phase a b c r 48921 (by decide), archive_phase a b c r 97843 (by decide),
    archive_phase a b c r 297 (by decide), archive_phase a b c r 1187 (by decide)⟩

/-- A genuine higher-exponent specialization, obtained without enumerating
    a period at the target modulus. -/
theorem higher_return (r : Nat) :
    let j := familyStart 37 3 4 + familyStep 37 3 4*r
    MatrixReturn (modulus 37 3 4:Int) j ∧
      LabelLock (0,0) 211 92 j ∧ LabelLock (0,1) 97843 47538 j ∧
      LabelLock (2,0) 1187 236 j :=
  all_exponents 37 3 4 (by decide) (by decide) r

theorem original_fixture_parameters :
    modulus 11 2 2=M ∧ upperPeriod 11 2 2=K := by decide

end PrimePowerFamily3634

#print axioms PrimePowerFamily3634.clock_return
#print axioms PrimePowerFamily3634.upper_return
#print axioms PrimePowerFamily3634.shared_dvd_twelve
#print axioms PrimePowerFamily3634.family_step_pos
#print axioms PrimePowerFamily3634.family_start_pos
#print axioms PrimePowerFamily3634.start_spec
#print axioms PrimePowerFamily3634.all_exponents
#print axioms PrimePowerFamily3634.original_labels
#print axioms PrimePowerFamily3634.higher_return

#print axioms PrimePowerFamily3634.original_equations
#print axioms PrimePowerFamily3634.original_phase
#print axioms PrimePowerFamily3634.original_fixture_parameters
#print axioms PrimePowerFamily3634.upper_period_formula
