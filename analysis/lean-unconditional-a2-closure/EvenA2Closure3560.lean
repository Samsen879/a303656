import OrientedNorm46
import DyadicQuadratic
import LowSquareClasses

namespace EvenA2Closure3560

open PellReduction3558 (Pair walk walk_succ SquareTest)
open OrientedNorm46 (gamma term coefficient_at)

private theorem gamma_eq (p : Pair) : gamma p = DyadicQuadratic.gamma 23 (-21) p := by
  apply Prod.ext
  · change -21*p.1-92*p.2=(-21)*p.1-2*23*(2*p.2)
    omega
  · change 2*p.1-21*p.2=(-21)*p.2+2*p.1
    omega

private theorem same_walk (t : Nat) (p : Pair) :
    walk gamma t p = walk (DyadicQuadratic.gamma 23 (-21)) t p := by
  induction t with
  | zero => rfl
  | succ t ih => rw [walk_succ,walk_succ,ih,gamma_eq]

theorem d46_square_shape :
    DyadicQuadratic.Shape 1 1 (DyadicQuadratic.gammaPow 23 (-21) 2) :=
  ⟨16,-21,by decide,by decide,by decide⟩

private theorem parity (t : Nat) :
    (walk gamma t (2,1)).1%2=0 ∧
    ((walk gamma t (2,1)).2%4=if t%2=0 then 1 else 3) := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [walk_succ]
    let p : Pair := walk gamma t (2,1)
    change p.1%2=0 ∧ (p.2%4=if t%2=0 then 1 else 3) at ih
    change (-21*p.1-92*p.2)%2=0 ∧
      ((2*p.1-21*p.2)%4=if (t+1)%2=0 then 1 else 3)
    refine ⟨by omega,?_⟩
    by_cases he : t%2=0
    · have hnext : (t+1)%2≠0 := by omega
      simp only [if_pos he] at ih
      rw [if_neg hnext]
      omega
    · have hnext : (t+1)%2=0 := by omega
      simp only [if_neg he] at ih
      rw [if_pos hnext]
      omega

theorem plus_only_zero {t : Nat} (h : term t=1) : t=0 := by
  have ht := (parity t).2
  rw [coefficient_at,h] at ht
  have he : t%2=0 := by
    by_cases h0 : t%2=0
    · exact h0
    · rw [if_neg h0] at ht
      contradiction
  have hh : (walk gamma (2*(t/2)) (2,1)).2=1 := by
    rw [coefficient_at,show 2*(t/2)=t by omega]
    exact h
  rw [same_walk] at hh
  have z := DyadicQuadratic.no_even_return d46_square_shape hh
  omega

def red13 (p : Pair) : Pair := (p.1%13,p.2%13)
def modGamma13 (p : Pair) : Pair := red13 (gamma p)

private theorem mod_gamma_reduce (p : Pair) :
    modGamma13 (red13 p)=red13 (gamma p) := by
  apply Prod.ext
  · change (-21*(p.1%13)-92*(p.2%13))%13=(-21*p.1-92*p.2)%13
    omega
  · change (2*(p.1%13)-21*(p.2%13))%13=(2*p.1-21*p.2)%13
    omega

theorem mod_gamma_walk (p : Pair) (t : Nat) :
    walk modGamma13 t (red13 p)=red13 (walk gamma t p) := by
  induction t with
  | zero => rfl
  | succ t ih =>
    rw [walk_succ,walk_succ,ih]
    exact mod_gamma_reduce _

theorem full_mod13_period :
    walk modGamma13 7 (2,1)=(2,1) ∧
    ∀ i : Fin 7, (walk modGamma13 i.val (2,1)).2≠12 := by decide

/-- The entire ordered state has period seven, and the coefficient
    never takes the residue of −1 in that period. -/
theorem minus_never (t : Nat) : term t≠ -1 := by
  intro h
  have hr := PellPhases3558.period_walk modGamma13 (2,1) full_mod13_period.1 t
  change walk modGamma13 t (red13 (2,1))=walk modGamma13 (t%7) (2,1) at hr
  rw [mod_gamma_walk] at hr
  have hy := congrArg Prod.snd hr
  change ((walk gamma t (2,1)).2%13)=(walk modGamma13 (t%7) (2,1)).2 at hy
  rw [coefficient_at,h] at hy
  exact full_mod13_period.2 ⟨t%7,Nat.mod_lt _ (by decide)⟩ hy.symm

theorem unit_indices (t : Nat) : (term t=1 ∨ term t= -1) ↔ t=0 := by
  constructor
  · intro h
    exact h.elim plus_only_zero (fun hu => (minus_never t hu).elim)
  · intro h
    subst t
    left
    decide

private theorem mod_mul {m a b c d : Int} (ha : a%m=c%m) (hb : b%m=d%m) :
    (a*b)%m=(c*d)%m := by
  rw [Int.mul_emod a b m,ha,hb,← Int.mul_emod]

private theorem gate16 : ∀ (i : Fin 4) (x : Fin 16),
    ((5:Int)^i.val-23)%16 = (2*((x.val:Int)*(x.val:Int)))%16 → i.val=2 := by decide

/-- The original signed residual itself forces b≡2 mod 4. -/
theorem residual_phase {b : Nat} {v : Int} (h : (5:Int)^b-23=2*(v*v)) : b%4=2 := by
  let i : Fin 4 := ⟨b%4,Nat.mod_lt _ (by decide)⟩
  have hv0 : 0 ≤ v%16 := Int.emod_nonneg _ (by decide)
  have hv1 : v%16 < 16 := Int.emod_lt_of_pos _ (by decide)
  let x : Fin 16 := ⟨(v%16).toNat,by omega⟩
  have hx : (x.val:Int)=v%16 := Int.toNat_of_nonneg hv0
  have hp : (5:Int)^b%16=(5:Int)^i.val%16 := by
    simpa only [Nat.zero_add] using
      (PellPhases3558.power_tail_period 16 5 0 4 (by decide) b)
  have hleft : ((5:Int)^i.val-23)%16=((5:Int)^b-23)%16 := by
    rw [Int.sub_emod ((5:Int)^i.val) 23 16,← hp,← Int.sub_emod]
  have hright : (2*((x.val:Int)*(x.val:Int)))%16=(2*(v*v))%16 := by
    rw [hx]
    exact mod_mul rfl (mod_mul (Int.emod_emod _ _) (Int.emod_emod _ _))
  exact gate16 i x (by rw [hleft,hright,h])

/-- The exact residual from #3560 has only its b=2 solution, with no cutoff. -/
theorem residual_iff (b : Nat) : (∃ v : Int, (5:Int)^b-23=2*(v*v)) ↔ b=2 := by
  constructor
  · rintro ⟨v,h⟩
    obtain ⟨t,hb,ht⟩ := OrientedNorm46.residual_unit (residual_phase h) h
    have z := (unit_indices t).mp ht
    omega
  · intro h
    subst b
    exact ⟨1,by decide⟩

/-- The complete a=2 slice above the strict original shift bound. -/
theorem a2_iff (b : Nat) (hs : 32 < (3:Int)^2+(5:Int)^b) :
    (∃ r : Int, SquareTest ((3:Int)^2+(5:Int)^b) r) ↔ b=2 := by
  constructor
  · rintro ⟨r,h⟩
    obtain ⟨_,_,v,_,hv⟩ := LowSquareClasses.a2_necessary hs h
    exact (residual_iff b).mp ⟨v,hv⟩
  · intro h
    subst b
    exact ⟨30,by unfold SquareTest; decide⟩

theorem a2_after_two (b : Nat) (r : Int) (hb : 2 < b) :
    ¬ SquareTest ((3:Int)^2+(5:Int)^b) r := by
  intro h
  have he : (5:Int)^b=125*(5:Int)^(b-3) := by
    calc
      _ = (5:Int)^(3+(b-3)) := congrArg (fun n : Nat => (5:Int)^n) (by omega)
      _ = _ := by rw [Int.pow_add]; rfl
  have hp : 0 < (5:Int)^(b-3) := Int.pow_pos (by decide)
  have hs : 32 < (3:Int)^2+(5:Int)^b := by
    change 32 < 9+(5:Int)^b
    omega
  have hh := (a2_iff b hs).mp ⟨r,h⟩
  omega

/-- Index 6 repeats the readout at zero but changes its companion coordinate. -/
theorem false_scalar_period :
    walk modGamma13 6 (2,1)=(11,1) ∧ walk modGamma13 6 (2,1)≠(2,1) := by decide

/-- The first negative term passes the old mod-4 sign test but fails mod 13.
    The signed original root at the retained boundary is also exact. -/
theorem recurrence_and_square_controls :
    DyadicQuadratic.gammaPow 23 (-21) 2=(257,-84) ∧
    term 1= -17 ∧ term 1%4=(-1:Int)%4 ∧ term 1%13≠(-1:Int)%13 ∧
    SquareTest ((3:Int)^2+(5:Int)^2) (-30) := by
  unfold SquareTest
  decide

#print axioms d46_square_shape
#print axioms plus_only_zero
#print axioms full_mod13_period
#print axioms minus_never
#print axioms unit_indices
#print axioms residual_phase
#print axioms residual_iff
#print axioms a2_iff
#print axioms a2_after_two
#print axioms false_scalar_period
#print axioms recurrence_and_square_controls

end EvenA2Closure3560
