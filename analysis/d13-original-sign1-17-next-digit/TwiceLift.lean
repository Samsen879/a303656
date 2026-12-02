import FirstSquare

namespace D13DigitLift

open D13Eligibility D13Gaussian.Native

set_option maxRecDepth 7000
set_option maxHeartbeats 5000000

private abbrev Cong289 (x y : Nat) : Prop := x%289=y%289

private theorem mulC {a b c d : Nat} (h : Cong289 a b) (h' : Cong289 c d) :
    Cong289 (a*c) (b*d) := by
  change (a*c)%289=(b*d)%289
  rw [Nat.mul_mod a c 289,Nat.mul_mod b d 289,h,h']

private theorem addC {a b c d : Nat} (h : Cong289 a b) (h' : Cong289 c d) :
    Cong289 (a+c) (b+d) := by
  change (a+c)%289=(b+d)%289
  rw [Nat.add_mod a c 289,Nat.add_mod b d 289,h,h']

private theorem cancelC {a inv x y : Nat} (unit : Cong289 (a*inv) 1)
    (h : Cong289 (a*x) (a*y)) : Cong289 x y := by
  have hx : Cong289 (inv*(a*x)) x := by
    rw [←Nat.mul_assoc,Nat.mul_comm inv a]
    simpa only [Nat.one_mul] using mulC unit (rfl : Cong289 x x)
  have hy : Cong289 (inv*(a*y)) y := by
    rw [←Nat.mul_assoc,Nat.mul_comm inv a]
    simpa only [Nat.one_mul] using mulC unit (rfl : Cong289 y y)
  exact hx.symm.trans ((mulC (rfl : Cong289 inv inv) h).trans hy)

private theorem scale_sum (a x t : Nat) :
    a*a*(x*x+t*t)=(a*x)*(a*x)+(a*t)*(a*t) := by
  rw [Nat.mul_add]
  congr 1 <;> ac_rfl

private theorem compensated_numerator (x a : Nat) :
    Cong289 (x+132) (a*a*60) ↔ Cong289 x (lowerNumerator a) := by
  unfold Cong289 lowerNumerator
  have h : a*a*60=60*a*a := by ac_rfl
  rw [h]
  constructor
  · intro hx
    have k := addC hx (rfl : Cong289 157 157)
    change (x+132+157)%289=(60*a*a+157)%289 at k
    rwa [Nat.add_assoc,show 132+157=289 by decide,Nat.add_mod_right] at k
  · intro hx
    have k := addC hx (rfl : Cong289 132 132)
    change (x+132)%289=(60*a*a+157+132)%289 at k
    rwa [Nat.add_assoc,show 157+132=289 by decide,Nat.add_mod_right] at k

theorem native_twice_constants :
    N0%289=52 ∧ C%289=179 ∧ sigma%289=60 ∧ upperSigma%289=0 := by
  decide +kernel

/-- Actual simultaneous local equations at the next square digit, with
the normalized quotient and height congruences supplied separately. -/
def TwiceLocalSquares (T : Nat) : Prop :=
  ∃ L M, (L*L+T*T)%289=60 ∧ (M*M+T*T)%289=0

/-- The two local square equations are equivalent to the lower-numerator
digit test, for any compatible quotient and height residues. -/
theorem twice_local_square_iff {a k T : Nat} (unit : a%17≠0)
    (quotient : (a*k)%289=52) (height : T%289=(179*k)%289) :
    TwiceLocalSquares T ↔ TwiceDigits a := by
  have hTrace : Cong289 (a*T) 60 := by
    calc
      (a*T)%289 = (a*(179*k))%289 := mulC (rfl : Cong289 a a) height
      _ = (179*(a*k))%289 := by ac_rfl
      _ = (179*52)%289 := mulC (rfl : Cong289 179 179) quotient
      _ = 60%289 := by decide
  have hTraceSq : Cong289 ((a*T)*(a*T)) 132 := by
    have h := mulC hTrace hTrace
    exact h.trans (by decide : Cong289 (60*60) 132)
  rw [← twice_lower_lift_criterion unit]
  constructor
  · rintro ⟨L,_,hL,_⟩
    have hScaled := mulC (rfl : Cong289 (a*a) (a*a)) (show Cong289 (L*L+T*T) 60 from hL)
    rw [scale_sum] at hScaled
    have hEq := addC (rfl : Cong289 ((a*L)*(a*L)) ((a*L)*(a*L))) hTraceSq
    exact ⟨a*L,(compensated_numerator ((a*L)*(a*L)) a).mp (hEq.symm.trans hScaled)⟩
  · rintro ⟨x,hx⟩
    let inv := k*239
    have hInv : Cong289 (a*inv) 1 := by
      change (a*(k*239))%289=1%289
      rw [← Nat.mul_assoc]
      exact (mulC (show Cong289 (a*k) 52 from quotient) (rfl : Cong289 239 239)).trans
        (by decide : Cong289 (52*239) 1)
    have ab : ∀ z, Cong289 (a*(inv*z)) z := by
      intro z
      rw [← Nat.mul_assoc]
      simpa only [Nat.one_mul] using mulC hInv (rfl : Cong289 z z)
    let L := inv*x
    let M := inv*32
    have leftScaled : Cong289 ((a*L)*(a*L)+(a*T)*(a*T)) (a*a*60) := by
      have hl : Cong289 ((a*L)*(a*L)) (x*x) := mulC (ab x) (ab x)
      exact (addC hl hTraceSq).trans ((compensated_numerator (x*x) a).mpr hx)
    have rightScaled : Cong289 ((a*M)*(a*M)+(a*T)*(a*T)) (a*a*0) := by
      have hm : Cong289 ((a*M)*(a*M)) (32*32) := mulC (ab 32) (ab 32)
      have hr : Cong289 (32*32+132) (a*a*0) := by
        rw [Nat.mul_zero]
      exact (addC hm hTraceSq).trans hr
    rw [← scale_sum] at leftScaled rightScaled
    simp only [Nat.mul_assoc] at leftScaled rightScaled
    exact ⟨L,M,cancelC hInv (cancelC hInv leftScaled),cancelC hInv (cancelC hInv rightScaled)⟩

theorem normalized_twice_quotient_iff (a k : Nat) :
    (289*a*k)%83521=originalN%83521 ↔ (a*k)%289=52 := by
  have h : (289*a*k)%83521=((a*k)%289)*289 := by
    calc
      (289*a*k)%83521=((a*k)*289)%(289*289) := by congr 1; ac_rfl
      _ = _ := Nat.mul_mod_mul_right 289 (a*k) 289
  have hN : originalN%83521=52*289 := by decide +kernel
  rw [h,hN]
  exact ⟨Nat.eq_of_mul_eq_mul_right (by decide : 0<289), fun e => congrArg (·*289) e⟩

theorem normalized_twice_height_iff (a k T : Nat) :
    (T+13*H*(289*a))%289=(C*k)%289 ↔ T%289=(179*k)%289 := by
  have h0 : (13*H*(289*a))%289=0 := by
    apply Nat.mod_eq_zero_of_dvd
    exact Nat.dvd_mul_left_of_dvd (Nat.dvd_mul_right 289 a) _
  have hl : (T+13*H*(289*a))%289=T%289 := by
    rw [Nat.add_mod,h0,Nat.add_zero,Nat.mod_mod]
  have hr : (C*k)%289=(179*k)%289 := by
    rw [Nat.mul_mod C k 289,native_twice_constants.2.1,Nat.mul_mod_mod]
  rw [hl,hr]

/-- The exact raw congruences use modulus 17⁴ for the quotient and
17² for the two squares and signed height. -/
theorem twice_raw_congruences_iff {a k T : Nat} (unit : a%17≠0)
    (quotient : (289*a*k)%83521=originalN%83521)
    (height : (T+13*H*(289*a))%289=(C*k)%289) :
    (∃ L M, (L*L+T*T)%289=sigma%289 ∧ (M*M+T*T)%289=upperSigma%289)
       ↔ TwiceDigits a := by
  rw [native_twice_constants.2.2.1,native_twice_constants.2.2.2]
  exact twice_local_square_iff unit ((normalized_twice_quotient_iff a k).mp quotient)
    ((normalized_twice_height_iff a k T).mp height)

/-- One Newton step from the 17-unit inverse. The table check runs only
over the 289 local residues. -/
private def inverse289 (a : Nat) : Nat :=
  let r := a%289
  let seed := ([0,1,9,6,13,7,3,5,15,2,12,14,10,4,11,8,16] : List Nat).getD (r%17) 0
  (seed*(291-(r*seed)%289))%289

private theorem inverse_table289 :
    (List.range 289).all (fun a => decide (a%17≠0 → (a*inverse289 a)%289=1))=true := by
  decide +kernel

private theorem inverse_works {a : Nat} (unit : a%17≠0) : (a*inverse289 a)%289=1 := by
  have hr : (a%289)%17≠0 := by
    rwa [Nat.mod_mod_of_dvd _ (by decide : 17∣289)]
  have h := of_decide_eq_true (List.all_eq_true.mp inverse_table289 _
    (List.mem_range.mpr (Nat.mod_lt a (by decide)))) hr
  have he : inverse289 (a%289)=inverse289 a := by simp only [inverse289,Nat.mod_mod]
  rwa [he,Nat.mod_mul_mod] at h

/-- Full existence of a local quotient, signed height and the two next
square residues. The coefficient a is the normalized mark-two exponent. -/
theorem twice_complete_local_iff {a : Nat} (unit : a%17≠0) :
    (∃ k T L M, (289*a*k)%83521=originalN%83521 ∧
      (T+13*H*(289*a))%289=(C*k)%289 ∧
      (L*L+T*T)%289=sigma%289 ∧ (M*M+T*T)%289=upperSigma%289)
      ↔ TwiceDigits a := by
  constructor
  · rintro ⟨k,T,L,M,hq,ht,hl,hm⟩
    exact (twice_raw_congruences_iff unit hq ht).mp ⟨L,M,hl,hm⟩
  · intro digits
    let k := 52*inverse289 a
    let T := 179*k
    have hQuot : (a*k)%289=52 := by
      change (a*(52*inverse289 a))%289=52
      have he : a*(52*inverse289 a)=52*(a*inverse289 a) := by ac_rfl
      rw [he,Nat.mul_mod 52 (a*inverse289 a) 289,inverse_works unit]
    have hRaw := (normalized_twice_quotient_iff a k).mpr hQuot
    have hT : (T+13*H*(289*a))%289=(C*k)%289 := (normalized_twice_height_iff a k T).mpr rfl
    obtain ⟨L,M,hl,hm⟩ := (twice_raw_congruences_iff unit hRaw hT).mpr digits
    exact ⟨k,T,L,M,hRaw,hT,hl,hm⟩

/-- True original equalities force the new digit condition whenever
the exponent is marked twice. No stock-membership hypothesis is used. -/
theorem exact_mark_two_digits {e k T L M : Nat} (raw : RawEquations e k T L M)
    (marked : 289∣e) : TwiceDigits (e/289) := by
  let a := e/289
  have he : e=289*a := (Nat.mul_div_cancel' marked).symm
  have hExact : a*k=N0 := by
    apply Nat.eq_of_mul_eq_mul_left (by decide : 0<289)
    calc
      289*(a*k)=e*k := by rw [he,Nat.mul_assoc]
      _ = 289*N0 := raw.quotient.trans native_mark_constants.1
  have hu : a%17≠0 := by
    intro hz
    have h : N0%17=0 := by
      rw [←hExact,Nat.mul_mod a k 17,hz,Nat.zero_mul,Nat.zero_mod]
    exact (by decide : (1:Nat)≠0) (native_mark_constants.2.1.symm.trans h)
  have hQ : (a*k)%289=52 := by rw [hExact,native_twice_constants.1]
  have ht : T%289=(179*k)%289 := by
    have h := congrArg (·%289) raw.height
    have hzero : (13*H*e)%289=0 :=
      Nat.mod_eq_zero_of_dvd (Nat.dvd_mul_left_of_dvd marked _)
    simpa only [Nat.add_mod,Nat.mul_mod C k 289,native_twice_constants.2.1,
      hzero,Nat.add_zero,Nat.mod_mod,Nat.mul_mod_mod] using h
  apply (twice_local_square_iff hu hQ ht).mp
  exact ⟨L,M,(congrArg (·%289) raw.left).trans native_twice_constants.2.2.1,
    (congrArg (·%289) raw.right).trans native_twice_constants.2.2.2⟩

end D13DigitLift
