import PellMatrixResidual

set_option maxRecDepth 4096

namespace NativePellDigit59
open MatrixPowerLift Mat2 TerminalParity PellMatrixDigit PellMatrixResidual

def T : Mat2 := ⟨4,3,5,4⟩

def stepDigit : Mat2 :=
  ⟨80204603041882536671988250451494784562323493422970,
   62126218374077558791766293845482017587119930367144,
   103543697290129264652943823075803362645199883945240,
   80204603041882536671988250451494784562323493422970⟩

def seed (a : Nat) : Int × Int := applyVec (power T a) (1,1)

def weights (a : Nat) : Mat2 := ⟨(seed a).1,(seed a).2,0,0⟩

def originalResidual (j : Nat) : Int := 70*((seed j).1)^2-2

/-- The entire return matrix, with exact signed integer entries. -/
theorem actual_cycle : power T 58=near 59 stepDigit := by
  have h7 : power T 7=(⟨937444,726141,1210235,937444⟩ : Mat2) := by decide
  have h14 : power T 14=(⟨1757602506271,1361433047208,2269055078680,1757602506271⟩ : Mat2) := by
    rw [show 14=7+7 by decide,power_add,h7]
    decide
  have h28 : power T 28=(⟨6178333140100201188650881,4785716271785890918082736,7976193786309818196804560,6178333140100201188650881⟩ : Mat2) := by
    rw [show 28=14+14 by decide,power_add,h14]
    decide
  have h29 : power T 29=(⟨48641913919330259345017204,37677864507444167238283587,62796440845740278730472645,48641913919330259345017204⟩ : Mat2) := by
    rw [show 29=28+1 by decide,power_add,h28]
    decide
  rw [show 58=29+29 by decide,power_add,h29]
  decide

theorem seeded_value (a t : Nat) :
    value 59 1 stepDigit (weights a) t=(seed (a+58*t)).1 := by
  unfold value
  rw [Int.pow_one]
  change read (weights a) (power (near 59 stepDigit) t) = _
  rw [← actual_cycle]
  unfold seed
  rw [power_add T a (58*t),power_mul T 58 t,apply_mul]
  simp [weights,seed,PellMatrixDigit.read,applyVec,Int.mul_comm]

theorem phase_isometry (a : Nat)
    (hdigit : Int.gcd 59 (read (weights a) stepDigit)=1)
    (hroot : (59:Int)∣70*(read (weights a) ident)^2-2)
    (hderiv : Int.gcd 59 (2*70*read (weights a) ident)=1) :
    Isometry 59 (fun t => originalResidual (a+58*t)/59) := by
  have h := square_residual_isometry (p:=59) (w:=1) (B:=stepDigit) (W:=weights a)
    (C:=70) (D:= -2) (by decide) (by decide) (by decide) hdigit hroot hderiv
  simpa only [squareResidual,Int.pow_one,seeded_value,originalResidual,Int.sub_eq_add_neg]
    using h

theorem phase8 : Isometry 59 (fun t => originalResidual (8+58*t)/59) :=
  phase_isometry 8 (by decide) (by decide) (by decide)

theorem phase20 : Isometry 59 (fun t => originalResidual (20+58*t)/59) :=
  phase_isometry 20 (by decide) (by decide) (by decide)

/-- The two pinned mod-29 phases have these exact nonnegative even addresses. -/
theorem even_phase_addresses (j : Nat) :
    (j%2=0 ∧ (j%29=8 ∨ j%29=20)) ↔ (∃ t, j=8+58*t ∨ j=20+58*t) := by
  constructor
  · rintro ⟨heven,h8 | h20⟩
    · exact ⟨j/58,Or.inl (by omega)⟩
    · exact ⟨j/58,Or.inr (by omega)⟩
  · rintro ⟨t,rfl | rfl⟩ <;> omega

theorem matrix_digit_residues :
    stepDigit.a%59=0 ∧ stepDigit.b%59=11 ∧
      stepDigit.c%59=38 ∧ stepDigit.d%59=0 := by decide

theorem phase_digits :
    read (weights 8) stepDigit%59=29 ∧ read (weights 20) stepDigit%59=29 ∧
      (140*read (weights 8) ident)%59=41 ∧ (140*read (weights 20) ident)%59=18 ∧
      (originalResidual 8/59)%59=8 ∧ (originalResidual 20/59)%59=33 := by decide

/-- The same unit check certifies the absolute scaling as well as differences. -/
theorem phase_differences (a : Nat)
    (hdigit : Int.gcd 59 (read (weights a) stepDigit)=1)
    (hderiv : Int.gcd 59 (2*70*read (weights a) ident)=1)
    (e t v : Nat) :
    (59:Int)^(1+e)∣originalResidual (a+58*t)-originalResidual (a+58*v) ↔
      (59:Int)^e∣(t:Int)-v := by
  simpa only [squareResidual,seeded_value,originalResidual,Int.sub_eq_add_neg] using
    (square_residual_differences (p:=59) (w:=1) (B:=stepDigit) (W:=weights a)
      (C:=70) (D:= -2) (by decide) (by decide) (by decide) hdigit hderiv e t v)

theorem terminal_odd_on_phase (a : Nat)
    (hdigit : Int.gcd 59 (read (weights a) stepDigit)=1)
    (hroot : (59:Int)∣70*(read (weights a) ident)^2-2)
    (hderiv : Int.gcd 59 (2*70*read (weights a) ident)=1)
    (hdepth : Depth 59 1 (originalResidual a)) :
    ∃ t e : Nat, 0<t ∧ 0<a+58*t ∧ e%2=1 ∧
      Depth 59 e (originalResidual (a+58*t)) := by
  have htr (t : Nat) : (59:Int)^1∣originalResidual (a+58*t)-originalResidual a := by
    have h := (phase_differences a hdigit hderiv 0 t 0).mpr (by simp)
    simpa only [Nat.mul_zero,Nat.add_zero] using h
  have h := terminal_odd_iff (p:=59) (s:=1) (τ:=1) (start:=a) (stride:=58)
    (R:=originalResidual) (by decide) (by decide) hdepth htr
    (fun _ => by simpa only [Int.pow_one] using phase_isometry a hdigit hroot hderiv)
  exact h.mpr (Or.inl rfl)

theorem terminal_odd_native :
    (∃ t e : Nat, 0<t ∧ 0<8+58*t ∧ e%2=1 ∧ Depth 59 e (originalResidual (8+58*t))) ∧
    (∃ t e : Nat, 0<t ∧ 0<20+58*t ∧ e%2=1 ∧ Depth 59 e (originalResidual (20+58*t))) :=
  ⟨terminal_odd_on_phase 8 (by decide) (by decide) (by decide) (by decide),
   terminal_odd_on_phase 20 (by decide) (by decide) (by decide) (by decide)⟩

def traceWeights : Mat2 := ⟨1,0,0,1⟩

theorem trace_digit_zero : read traceWeights stepDigit%59=0 := by decide

/-- The ordinary trace of the same matrix return fails the isometry contract. -/
theorem trace_not_isometry :
    ¬ Isometry 59 (fun t => (read traceWeights (power (power T 58) t)-2)/59) := by
  intro h
  rw [actual_cycle] at h
  exact (by decide : ¬ (59:Int)^1∣(1:Int)-0) ((h 1 1 0).mp (by decide))

end NativePellDigit59

#print axioms NativePellDigit59.actual_cycle
#print axioms NativePellDigit59.seeded_value
#print axioms NativePellDigit59.phase8
#print axioms NativePellDigit59.phase20
#print axioms NativePellDigit59.even_phase_addresses
#print axioms NativePellDigit59.matrix_digit_residues
#print axioms NativePellDigit59.phase_digits
#print axioms NativePellDigit59.phase_differences
#print axioms NativePellDigit59.terminal_odd_native
#print axioms NativePellDigit59.trace_digit_zero
#print axioms NativePellDigit59.trace_not_isometry

