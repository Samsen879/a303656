import Native3676

namespace NativePhase3676

open NativePellOrder Native3676 PellPrimePower
open SplitReflection3557 FreshnessLock3557 InertPrime3557

set_option maxRecDepth 8192
set_option maxHeartbeats 8000000

private theorem mod_mul {m a b c d : Int} (h1 : a%m=c%m) (h2 : b%m=d%m) :
    (a*b)%m=(c*d)%m := by
  rw [Int.mul_emod a b,Int.mul_emod c d,h1,h2]

private theorem mod_add {m a b c d : Int} (h1 : a%m=c%m) (h2 : b%m=d%m) :
    (a+b)%m=(c+d)%m := by
  rw [Int.add_emod a b,Int.add_emod c d,h1,h2]

private theorem mod_of_dvd_sub {m a b : Int} (h : m∣a-b) : a%m=b%m :=
  Int.emod_eq_emod_iff_emod_sub_eq_zero.mpr (Int.emod_eq_zero_of_dvd h)

private theorem pow_congr {m a b : Int} (h : a%m=b%m) (n : Nat) :
    (a^n)%m=(b^n)%m := by
  induction n with
  | zero => simp only [Int.pow_zero]
  | succ n ih =>
    rw [Int.pow_succ,Int.pow_succ]
    exact mod_mul ih h

/-- The binary modular exponent evaluator is exact for the stated
    bit-length bound, with no field or prime assumptions. -/
def modPow (m a : Int) : Nat → Nat → Int
  | 0,_ => 1%m
  | fuel+1,n =>
    let u := modPow m a fuel (n/2)
    let sq := (u*u)%m
    if n%2=0 then sq else (sq*a)%m

theorem modPow_correct (m a : Int) (fuel n : Nat) (hn : n<2^fuel) :
    modPow m a fuel n=(a^n)%m := by
  induction fuel generalizing n with
  | zero =>
    have hz : n=0 := by simp only [Nat.pow_zero] at hn; omega
    subst n
    simp only [modPow,Int.pow_zero]
  | succ fuel ih =>
    have hcut : n/2<2^fuel := by rw [Nat.pow_succ] at hn; omega
    have hu := ih (n/2) hcut
    have hu' : (modPow m a fuel (n/2))%m=(a^(n/2))%m := by
      rw [hu,Int.emod_emod]
    have hs : (modPow m a fuel (n/2)*modPow m a fuel (n/2))%m =
        (a^(n/2+n/2))%m := by
      rw [Int.pow_add]
      exact mod_mul hu' hu'
    rw [modPow]
    by_cases hz : n%2=0
    · rw [if_pos hz,hs,show n/2+n/2=n by omega]
    · rw [if_neg hz,hs]
      have hpoly := mod_mul (m:=m)
        (Int.emod_emod (a^(n/2+n/2)) m) (show a%m=a%m from rfl)
      rw [← Int.pow_succ,show (n/2+n/2).succ=n by omega] at hpoly
      exact hpoly

private theorem pow_reduce {m a : Int} {d : Nat} (hd : (a^d)%m=1%m) (n : Nat) :
    (a^n)%m=(a^(n%d))%m := by
  have h := pow_congr hd (n/d)
  rw [← Int.pow_mul,Int.one_pow] at h
  have q := mod_mul (show (a^(n%d))%m=(a^(n%d))%m from rfl) h
  rw [← Int.pow_add,Nat.mod_add_div,Int.mul_one] at q
  exact q

private theorem prime_dvd_mul {q : Nat} (hq : IsPrime q) {a b : Int}
    (h : (q:Int)∣a*b) : ((q:Int)∣a) ∨ ((q:Int)∣b) := by
  have hg : q∣a.natAbs*b.natAbs := by
    simpa only [Int.natAbs_mul] using Int.ofNat_dvd_left.mp h
  obtain ⟨d,e,hd,he,hq'⟩ := Nat.dvd_mul.mp hg
  have hdq : d∣q := hq' ▸ Nat.dvd_mul_right d e
  rcases hq.2 d hdq with rfl | rfl
  · simp only [Nat.one_mul] at hq'
    exact Or.inr (Int.ofNat_dvd_left.mpr (hq' ▸ he))
  · exact Or.inl (Int.ofNat_dvd_left.mpr hd)

def P : Int := (p:Int)
def S : Int := 1424420903
def lam : Int := 4+S
def beta : Int := 180423872
def betaInv : Int := 2995952517
def E : Nat := 83904282

private def leftVal (j : Nat) : Int := x j+S*y j
private def rightVal (j : Nat) : Int := x j-S*y j
def scalar (j : Nat) : Int := lam*(leftVal j*leftVal j)
private def otherScalar (j : Nat) : Int := (4-S)*(rightVal j*rightVal j)

private theorem delta : P∣15-S*S := by decide

private theorem leftVal_pow (j : Nat) : (leftVal j)%P=(lam^j)%P := by
  induction j with
  | zero => rfl
  | succ j ih =>
    have h : leftVal (j+1)=lam*leftVal j+(15-S*S)*y j := by
      simp only [leftVal,lam,x_succ,y_succ]
      grind
    rw [h,Int.pow_succ']
    have hzero : (((15-S*S)*y j):Int)%P=0%P := by
      rw [Int.emod_eq_zero_of_dvd (Int.dvd_mul_of_dvd_left delta),Int.zero_emod]
    have q := mod_add (mod_mul (show lam%P=lam%P from rfl) ih) hzero
    simpa only [Int.add_zero] using q

theorem scalar_pow (j : Nat) : (scalar j)%P=(lam^(2*j+1))%P := by
  rw [show 2*j+1=j+j+1 by omega,Int.pow_succ',Int.pow_add]
  exact mod_mul rfl (mod_mul (leftVal_pow j) (leftVal_pow j))

private theorem original_u (j : Nat) : (orbit j).1=x j+3*y j := by
  have hh := PellPrimePower.power_apply j (1,1)
  change (MatrixPowerLift.Mat2.power T j).applyVec (1,1)=orbit j at hh
  rw [matrix_power] at hh
  simpa [MatrixPowerLift.Mat2.applyVec,chart] using (congrArg Prod.fst hh).symm

private theorem scalar_pair (j : Nat) : (scalar j*otherScalar j)%P=(1:Int)%P := by
  have hf : leftVal j*rightVal j-1=(15-S*S)*(y j*y j) := by
    have hh := norm_one j
    simp only [leftVal,rightVal]
    grind
  have h1 : (leftVal j*rightVal j)%P=(1:Int)%P := by
    apply mod_of_dvd_sub
    rw [hf]
    exact Int.dvd_mul_of_dvd_left delta
  have h2 : (16-S*S)%P=(1:Int)%P := by decide
  have he : scalar j*otherScalar j =
      (16-S*S)*((leftVal j*rightVal j)*(leftVal j*rightVal j)) := by
    simp only [scalar,otherScalar,lam]
    grind
  rw [he]
  simpa only [Int.mul_one] using mod_mul h2 (mod_mul h1 h1)

private theorem trace_delta (j : Nat) :
    P∣(12+7*(scalar j+otherScalar j))-(height (orbit j)-6) := by
  have hn := norm_one j
  have he : (12+7*(scalar j+otherScalar j))-(height (orbit j)-6)=
      (15-S*S)*(-28*(x j*y j)-56*(y j*y j)) := by
    simp only [scalar,otherScalar,lam,leftVal,rightVal,height,original_u]
    grind
  rw [he]
  exact Int.dvd_mul_of_dvd_left delta

/-- Clear the trace formula at an arbitrary original Pell index. -/
theorem quadratic_of_shift6 {j : Nat} (hr : P∣height (orbit j)-6) :
    P∣7*scalar j*scalar j+12*scalar j+7 := by
  have hc := Int.dvd_add (trace_delta j) hr
  rw [Int.sub_add_cancel] at hc
  have hOne : P∣scalar j*otherScalar j-1 :=
    Int.dvd_of_emod_eq_zero (Int.emod_eq_emod_iff_emod_sub_eq_zero.mp (scalar_pair j))
  have h := Int.dvd_sub (Int.dvd_mul_of_dvd_left hc (c:=scalar j))
    (Int.dvd_mul_of_dvd_right hOne (b:=7))
  have he : (12+7*(scalar j+otherScalar j))*scalar j-7*(scalar j*otherScalar j-1) =
      7*scalar j*scalar j+12*scalar j+7 := by grind
  exact he ▸ h

private theorem roots_of_quadratic {z : Int} (h : P∣7*z*z+12*z+7) :
    z%P=beta%P ∨ z%P=betaInv%P := by
  have hc : P∣12+7*(beta+betaInv) := by decide
  have hd : P∣7-7*beta*betaInv := by decide
  have he : (7*z*z+12*z+7)-(7*((z-beta)*(z-betaInv))) =
      (12+7*(beta+betaInv))*z+(7-7*beta*betaInv) := by grind
  have hr : P∣7*((z-beta)*(z-betaInv)) := by
    have hdiff := Int.dvd_add (Int.dvd_mul_of_dvd_left hc (c:=z)) hd
    rw [← he] at hdiff
    have hh := Int.dvd_sub h hdiff
    rwa [show 7*z*z+12*z+7-(7*z*z+12*z+7-7*((z-beta)*(z-betaInv))) =
      7*((z-beta)*(z-betaInv)) by omega] at hh
  have hfactor := (prime_dvd_mul native_prime hr).resolve_left (by decide : ¬ P∣7)
  exact (prime_dvd_mul native_prime hfactor).elim
    (fun h => Or.inl (mod_of_dvd_sub h)) (fun h => Or.inr (mod_of_dvd_sub h))

/-- Literal characteristic evaluations in the correctly oriented place. -/
theorem character_reads :
    (lam^E)%P=727665499 ∧ (beta^E)%P=3062194118 ∧ (betaInv^E)%P=1422630214 := by
  exact ⟨(modPow_correct P lam 27 E (by decide)).symm.trans (by decide),
    (modPow_correct P beta 27 E (by decide)).symm.trans (by decide),
    (modPow_correct P betaInv 27 E (by decide)).symm.trans (by decide)⟩

private theorem forced_character {j : Nat} (hj : j%53=3) :
    ((scalar j)^E)%P=3154329335 := by
  have h := pow_congr (scalar_pow j) E
  rw [← Int.pow_mul,Nat.mul_comm (2*j+1) E,Int.pow_mul] at h
  have hc : (lam^E)%P=(727665499:Int)%P :=
    character_reads.1.trans (by decide)
  refine h.trans ((pow_congr hc (2*j+1)).trans ?_)
  rw [pow_reduce (d:=53) (by decide : ((727665499:Int)^53)%P=1%P),
    show (2*j+1)%53=7 by omega]
  decide

/-- The complete quadratic-root obstruction, at every index in the
    forced 53 class. No assumption about Kummer or scalar order is used. -/
theorem excludes_forced_53 {j : Nat} (hj : j%53=3) :
    ¬ P∣height (orbit j)-6 := by
  intro hr
  have h := roots_of_quadratic (quadratic_of_shift6 hr)
  have hc := forced_character hj
  rcases h with h | h
  · exact (by decide : (3154329335:Int)≠3062194118)
      (hc.symm.trans ((pow_congr h E).trans character_reads.2.1))
  · exact (by decide : (3154329335:Int)≠1422630214)
      (hc.symm.trans ((pow_congr h E).trans character_reads.2.2))

theorem excludes_forced_211 {j : Nat} (hj : j%106=56) :
    ¬ P∣height (orbit j)-6 := by
  apply excludes_forced_53
  have hr := congrArg (fun x : Nat => x%53) hj
  change j%106%53=56%53 at hr
  rwa [Nat.mod_mod_of_dvd _ (by decide : 53∣106)] at hr

/-- On the native modulus, either admitted shift-2 phase table forces
    the literal even 211 address. This uses the known table as input. -/
theorem full_return_forces_211 {j : Nat} (hr : NestedSplit3557.MatrixReturn (M:Int) j)
    (hphase : j%106=56 ∨ j%106=49 ∨ j%89=32 ∨ j%89=56) : j%106=56 := by
  have hk := (return_exact j).mp hr
  have h2 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (by decide : 2∣k) hk)
  have h89 := Nat.mod_eq_zero_of_dvd (Nat.dvd_trans (by decide : 89∣k) hk)
  rcases hphase with hh | hh | hh | hh
  · exact hh
  · have hx := congrArg (fun x : Nat => x%2) hh
    change j%106%2=49%2 at hx
    rw [Nat.mod_mod_of_dvd _ (by decide : 2∣106),h2] at hx
    exact False.elim ((by decide : (0:Nat)≠49%2) hx)
  · exact False.elim ((by decide : (0:Nat)≠32) (h89.symm.trans hh))
  · exact False.elim ((by decide : (0:Nat)≠56) (h89.symm.trans hh))

theorem native_shift2_obstruction {j : Nat}
    (hr : NestedSplit3557.MatrixReturn (M:Int) j)
    (hphase : j%106=56 ∨ j%106=49 ∨ j%89=32 ∨ j%89=56) :
    ¬ P∣height (orbit j)-6 :=
  excludes_forced_211 (full_return_forces_211 hr hphase)

theorem character_exponent : E*53=p-1 := by decide

end NativePhase3676

#print axioms NativePhase3676.modPow_correct
#print axioms NativePhase3676.scalar_pow
#print axioms NativePhase3676.quadratic_of_shift6
#print axioms NativePhase3676.character_reads
#print axioms NativePhase3676.excludes_forced_53
#print axioms NativePhase3676.excludes_forced_211
#print axioms NativePhase3676.native_shift2_obstruction
