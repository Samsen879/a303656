import D13ResiduePrune

namespace D13NativePrune

open D13ResiduePrune

set_option exponentiation.threshold 200000
set_option maxRecDepth 25000

def B : Int := 3^92378
def C : Int := 3^22610
def K : Int := (B-C)/208
def t : Int := (B+C)/6
def M : Int := leftNorm 104 t * rightNorm 39 K
def I : Int := 2*(K*t-13*104*39)

def exponent (i : Fin 7) : Nat :=
  #[20748,45220,13260,184756,15708,20020,12540][i.val]!

def h7 (i : Fin 7) : Int := #[1,4,1,4,1,4,1][i.val]!
def h11 (i : Fin 7) : Int := #[5,1,1,3,5,1,1][i.val]!

def Panel (p U : Int) : Prop := ∀ i : Fin 7, ¬ p∣U^2-(3 : Int)^exponent i

theorem native_inputs :
    208*K=B-C ∧ 6*t=B+C ∧
    K%26026=21028 ∧ t%26026=9285 ∧ M%26026=8189 ∧ I%338=250 := by
  unfold K t B C M I leftNorm rightNorm
  decide +kernel

theorem original_row_residues :
    ∀ i : Fin 7, (3 : Int)^exponent i % 7=h7 i ∧ (3 : Int)^exponent i % 11=h11 i := by
  decide +kernel

private theorem tablePhase :
    ∀ r : Fin 338, (phaseRead 77 250 r.val % 338 = 0) ↔ r.val % 26 = 1 := by
  decide +kernel

private theorem table7 : ∀ r : Fin 7, r.val≠0 →
    ((∀ i : Fin 7, normRead 6 (h7 i) r.val % 7 ≠ 0) ↔ r.val=1 ∨ r.val=6) := by
  decide +kernel

def allow11 (r : Nat) : Prop :=
  r=2 ∨ r=3 ∨ r=4 ∨ r=7 ∨ r=8 ∨ r=9

private theorem table11 : ∀ r : Fin 11, r.val≠0 →
    ((∀ i : Fin 7, normRead 5 (h11 i) r.val % 11 ≠ 0) ↔ allow11 r.val) := by
  unfold allow11
  decide +kernel

private theorem phase_unit : ∀ r : Fin 338,
    r.val % 26 = 1 → (338 : Int).gcd r.val=1 := by decide +kernel

private theorem units7 : ∀ r : Fin 7,
    r.val≠0 → (7 : Int).gcd r.val=1 := by decide +kernel

private theorem units11 : ∀ r : Fin 11,
    r.val≠0 → (11 : Int).gcd r.val=1 := by decide +kernel

private theorem lift {a r m : Int} (h : a % m = r) : m∣a-r :=
  ⟨a/m, by have e := Int.mul_ediv_add_emod a m; omega⟩

private theorem m7 : (7 : Int)∣M-6 := by
  have h := lift native_inputs.2.2.2.2.1
  have c := Int.dvd_add (Int.dvd_trans (by decide : (7 : Int)∣26026) h)
    (by decide : (7 : Int)∣8189-6)
  rwa [show M-8189+(8189-6)=M-6 by omega] at c

private theorem m11 : (11 : Int)∣M-5 := by
  have h := lift native_inputs.2.2.2.2.1
  have c := Int.dvd_add (Int.dvd_trans (by decide : (11 : Int)∣26026) h)
    (by decide : (11 : Int)∣8189-5)
  rwa [show M-8189+(8189-5)=M-5 by omega] at c

private theorem m338 : (338 : Int)∣M-77 := by
  have h := lift native_inputs.2.2.2.2.1
  have c := Int.dvd_add (Int.dvd_trans (by decide : (338 : Int)∣26026) h)
    (by decide : (338 : Int)∣8189-77)
  rwa [show M-8189+(8189-77)=M-77 by omega] at c

private theorem from_class {p r X Y U M m : Int} (off : Fin 7 → Int)
    (xy : X*Y=M) (tr : X+Y=26*U)
    (rClass : p∣X-r) (rUnit : p.gcd r=1) (unit26 : p.gcd 26=1)
    (mClass : p∣M-m) (oClass : ∀ i, (3 : Int)^exponent i % p=off i) :
    Panel p U ↔ ∀ i : Fin 7, normRead m (off i) r % p ≠ 0 := by
  unfold Panel
  apply forall_congr'
  intro j
  rw [ne_eq,← Int.dvd_iff_emod_eq_zero,
    ← norm_parameters (r := r) mClass (lift (oClass j)),
    norm_exact xy tr rClass rUnit unit26]

/-- At this literal old-stock allocation, the phase and both original
seven-row inert panels are exact predicates on the left residue alone. -/
theorem native_masks {X Y U : Int} (xy : X*Y=M) (tr : X+Y=26*U) :
    (OriginalPhase X Y I 4056 ∧ Panel 7 U ∧ Panel 11 U) ↔
    (X%26=1 ∧ (X%7=1 ∨ X%7=6) ∧ allow11 (X%11).toNat) := by
  let r0 : Fin 338 := ⟨(X%338).toNat, by omega⟩
  let r7 : Fin 7 := ⟨(X%7).toNat, by omega⟩
  let r11 : Fin 11 := ⟨(X%11).toNat, by omega⟩
  have hr0 : (r0.val : Int)=X%338 := by exact Int.toNat_of_nonneg (by omega)
  have hr7 : (r7.val : Int)=X%7 := by exact Int.toNat_of_nonneg (by omega)
  have hr11 : (r11.val : Int)=X%11 := by exact Int.toNat_of_nonneg (by omega)
  have ev : (2 : Int)∣I := by unfold I; exact Int.dvd_mul_right ..
  have nz7 : r7.val≠0 := by
    intro h
    have hM := m7
    have n : ¬ (7 : Int)∣M := by omega
    exact left_zero_impossible xy n (by omega)
  have nz11 : r11.val≠0 := by
    intro h
    have hM := m11
    have n : ¬ (11 : Int)∣M := by omega
    exact left_zero_impossible xy n (by omega)
  have leg7 := from_class h7 xy tr (lift hr7.symm) (units7 r7 nz7) (by decide) m7
    (fun j => (original_row_residues j).1)
  have leg11 := from_class h11 xy tr (lift hr11.symm) (units11 r11 nz11) (by decide) m11
    (fun j => (original_row_residues j).2)
  have smallPhase :
      (338 : Int)∣phaseRead M I r0.val ↔ r0.val % 26 = 1 := by
    rw [phase_parameters m338 (lift native_inputs.2.2.2.2.2),Int.dvd_iff_emod_eq_zero]
    exact tablePhase r0
  have phase : OriginalPhase X Y I 4056 ↔ X%26=1 := by
    constructor
    · intro h
      have d := (phase_necessary xy (lift hr0.symm) ev h).2
      have f := smallPhase.mp d
      omega
    · intro h
      have eq : r0.val%26=1 := by omega
      exact (phase_exact xy (lift hr0.symm) ev (phase_unit r0 eq)).mpr
        ⟨by decide,smallPhase.mpr eq⟩
  rw [phase,leg7,leg11,table7 r7 nz7,table11 r11 nz11]
  change (_ ∧ (_ ∨ _) ∧ allow11 (X%11).toNat) ↔ _
  constructor
  · rintro ⟨ph,h,k⟩
    exact ⟨ph,by omega,k⟩
  · rintro ⟨ph,h,k⟩
    exact ⟨ph,by omega,k⟩

end D13NativePrune

#print axioms D13NativePrune.native_inputs
#print axioms D13NativePrune.original_row_residues
#print axioms D13NativePrune.native_masks
