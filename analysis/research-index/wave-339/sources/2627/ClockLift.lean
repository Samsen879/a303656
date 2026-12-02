import Std

namespace MovingOffset.ClockLift

def Congruent (m x y : Int) : Prop := m ∣ x-y

instance (m x y : Int) : Decidable (Congruent m x y) := by
  unfold Congruent
  infer_instance

theorem Congruent.refl (m x : Int) : Congruent m x x := by simp [Congruent]

theorem Congruent.trans {m x y z : Int} (h₁ : Congruent m x y) (h₂ : Congruent m y z) :
    Congruent m x z := by
  have hs := Int.dvd_add h₁ h₂
  rwa [show (x-y)+(y-z)=x-z by omega] at hs

theorem Congruent.add {m x y z w : Int} (h₁ : Congruent m x y) (h₂ : Congruent m z w) :
    Congruent m (x+z) (y+w) := by
  have hs := Int.dvd_add h₁ h₂
  rwa [show (x-y)+(z-w)=(x+z)-(y+w) by omega] at hs

theorem Congruent.mul {m x y z w : Int} (h₁ : Congruent m x y) (h₂ : Congruent m z w) :
    Congruent m (x*z) (y*w) := by
  have h₁' : m ∣ (x-y)*z := Int.dvd_mul_of_dvd_left h₁
  have h₂' : m ∣ y*(z-w) := Int.dvd_mul_of_dvd_right h₂
  have hs := Int.dvd_add h₁' h₂'
  rwa [show (x-y)*z+y*(z-w)=x*z-y*w by grind only] at hs

theorem Congruent.dvd_iff {m x y : Int} (h : Congruent m x y) :
    (m ∣ x) ↔ (m ∣ y) := by
  constructor
  · intro hx
    have hs := Int.dvd_sub hx h
    rwa [show x-(x-y)=y by omega] at hs
  · intro hy
    have hs := Int.dvd_add h hy
    rwa [Int.sub_add_cancel] at hs

def pairMul (D : Int) (x y : Int × Int) : Int × Int :=
  (x.1*y.1+D*x.2*y.2, x.1*y.2+x.2*y.1)

def state (D : Int) (base step : Int × Int) : Nat → Int × Int
  | 0 => base
  | t+1 => pairMul D (state D base step t) step

/-- Linearization in a quadratic algebra when the step is 1+p(r+c√D)
modulo p². The formula works at every t and uses no field assumption. -/
theorem firstOrderState (p D : Int) (base step : Int × Int) (r c : Int)
    (hs₁ : Congruent (p^2) step.1 (1+p*r))
    (hs₂ : Congruent (p^2) step.2 (p*c)) (t : Nat) :
    let dx := r*base.1+D*c*base.2
    let dy := r*base.2+c*base.1
    Congruent (p^2) (state D base step t).1 (base.1+p*(t : Int)*dx) ∧
    Congruent (p^2) (state D base step t).2 (base.2+p*(t : Int)*dy) := by
  dsimp
  let dx := r*base.1+D*c*base.2
  let dy := r*base.2+c*base.1
  change Congruent (p^2) (state D base step t).1 (base.1+p*(t : Int)*dx) ∧
    Congruent (p^2) (state D base step t).2 (base.2+p*(t : Int)*dy)
  induction t with
  | zero =>
      simp only [state, Int.natCast_zero, Int.mul_zero, Int.zero_mul, Int.add_zero]
      exact ⟨Congruent.refl _ _, Congruent.refl _ _⟩
  | succ t ih =>
      simp only [state, pairMul]
      have hx := (ih.1.mul hs₁).add (((Congruent.refl (p^2) D).mul ih.2).mul hs₂)
      have hy := (ih.1.mul hs₂).add (ih.2.mul hs₁)
      refine ⟨hx.trans ?_,hy.trans ?_⟩
      · unfold Congruent
        refine ⟨(t : Int)*(r*dx+D*c*dy), ?_⟩
        rw [Int.natCast_succ]
        dsimp [dx, dy]
        grind only
      · unfold Congruent
        refine ⟨(t : Int)*(c*dx+r*dy), ?_⟩
        rw [Int.natCast_succ]
        dsimp [dx, dy]
        grind only

def evenQuartic (a b c x : Int) : Int := a*(x*x)*(x*x)+b*(x*x)+c

theorem evenQuartic_congr {m x y : Int} (h : Congruent m x y) (a b c : Int) :
    Congruent m (evenQuartic a b c x) (evenQuartic a b c y) := by
  unfold evenQuartic
  have hx := h.mul h
  exact ((((Congruent.refl m a).mul hx).mul hx).add ((Congruent.refl m b).mul hx)).add
    (Congruent.refl m c)

theorem firstOrderQuartic (p a b c x h : Int) :
    Congruent (p^2) (evenQuartic a b c (x+p*h))
      (evenQuartic a b c x + p*h*(4*a*x^3+2*b*x)) := by
  unfold Congruent evenQuartic
  refine ⟨h^2*(6*a*x^2+b+4*a*x*p*h+a*p^2*h^2), ?_⟩
  grind only

/-- At an already-lifted address, an affine next digit with a unit slope
gives one and only one residue class for the next lift. -/
theorem nextDigit (p k : Nat) (hp : 1 < p) (a c inv t F : Int)
    (unitSlope : (p : Int) ∣ c*inv-1)
    (affine : Congruent ((p : Int)^(k+1)) F ((p : Int)^k*(a+c*t))) :
    ((p : Int)^(k+1) ∣ F) ↔ (p : Int) ∣ t+inv*a := by
  have hp0 : (p : Int) ≠ 0 := by omega
  have hpk : (p : Int)^k ≠ 0 := Int.pow_ne_zero hp0
  refine affine.dvd_iff.trans ?_
  rw [Int.pow_succ, Int.mul_dvd_mul_iff_left hpk]
  constructor
  · intro h
    have h₁ : (p : Int) ∣ inv*(a+c*t) := Int.dvd_mul_of_dvd_right h
    have h₂ : (p : Int) ∣ (c*inv-1)*t := Int.dvd_mul_of_dvd_left unitSlope
    have hh := Int.dvd_sub h₁ h₂
    rwa [show inv*(a+c*t)-(c*inv-1)*t=t+inv*a by grind only] at hh
  · intro h
    have h₁ : (p : Int) ∣ c*(t+inv*a) := Int.dvd_mul_of_dvd_right h
    have h₂ : (p : Int) ∣ (c*inv-1)*a := Int.dvd_mul_of_dvd_left unitSlope
    have hh := Int.dvd_sub h₁ h₂
    rwa [show c*(t+inv*a)-(c*inv-1)*a=a+c*t by grind only] at hh

end MovingOffset.ClockLift
