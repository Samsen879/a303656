import Basis

namespace RankTwoPivot

open RankOneLine

def absMod (b : Int) : Int := b.natAbs
def fullMod (b : Int) : Int := 2*absMod b

theorem abs_divides (b n : Int) : absMod b ∣ n ↔ b ∣ n := by
  unfold absMod
  by_cases h : 0≤b
  · rw [Int.natAbs_of_nonneg h]
  · rw [Int.ofNat_natAbs_of_nonpos (by omega),Int.neg_dvd]

theorem full_signed (b n : Int) : n%fullMod b=0 ↔ (2*b) ∣ n := by
  rw [← Int.dvd_iff_emod_eq_zero]
  unfold fullMod absMod
  by_cases h : 0≤b
  · rw [Int.natAbs_of_nonneg h]
  · rw [Int.ofNat_natAbs_of_nonpos (by omega),Int.mul_neg,Int.neg_dvd]

theorem signed_divisor_nonzero {b : Int} (h : b≠0) : 2*b≠0 :=
  Int.mul_ne_zero (by decide) h

/-- The first exact gap supplies g-divisibility and an integral half-quotient. -/
structure Pivot where
  B : Basis
  g : Int
  h₁ : Int
  h₂ : Int
  u₀ : Int
  g_pos : 0<g
  first : h₁=g*(2*u₀+g*B.A)

def Pivot.ofFirstCheck (B : Basis) (g h₁ h₂ : Int) (pos : 0<g)
    (divisible : g ∣ h₁) (even : (h₁/g-g*B.A)%2=0) : Pivot := by
  refine ⟨B,g,h₁,h₂,(h₁/g-g*B.A)/2,pos,?_⟩
  have hd : h₁=g*(h₁/g) := by
    obtain ⟨k,hk⟩ := divisible
    rw [hk,Int.mul_ediv_cancel_left _ (by omega : g≠0)]
  have half : 2*((h₁/g-g*B.A)/2)=h₁/g-g*B.A := by omega
  calc
    h₁=g*(h₁/g) := hd
    _=g*(2*((h₁/g-g*B.A)/2)+g*B.A) := by rw [half]; congr 1; omega

def Pivot.L₁ (p : Pivot) : Int := 2*p.u₀

theorem Pivot.first_divides (p : Pivot) : p.g ∣ p.h₁ := ⟨_,p.first⟩

theorem Pivot.first_quotient (p : Pivot) : p.h₁/p.g-p.g*p.B.A=p.L₁ := by
  rw [p.first,Int.mul_ediv_cancel_left _ (by have := p.g_pos; omega)]
  unfold Pivot.L₁
  omega

def Pivot.D₁ (p : Pivot) : Vec := p.B.w.scale p.g

/-- This is the right side of 2*b*(V dot q). -/
def Pivot.numerator (p : Pivot) (a b : Int) : Int :=
  p.h₂-p.B.A*a^2-(p.L₁+2*b*p.B.C)*a-b^2*p.B.D

def Pivot.activePolynomial (p : Pivot) (a : Int) : Int := p.B.A*a^2+p.L₁*a-p.h₂
def Pivot.Full (p : Pivot) (a b : Int) : Prop := p.numerator a b%fullMod b=0
def Pivot.Active (p : Pivot) (a b : Int) : Prop := p.activePolynomial a%absMod b=0

instance (p : Pivot) (a b : Int) : Decidable (p.Full a b) := by unfold Pivot.Full; infer_instance
instance (p : Pivot) (a b : Int) : Decidable (p.Active a b) := by unfold Pivot.Active; infer_instance

theorem Pivot.active_iff_numerator (p : Pivot) (a b : Int) :
    p.Active a b ↔ p.numerator a b%absMod b=0 := by
  unfold Pivot.Active
  rw [← Int.dvd_iff_emod_eq_zero,← Int.dvd_iff_emod_eq_zero,abs_divides,abs_divides]
  let r : Int := -2*p.B.C*a-b*p.B.D
  have hr : p.activePolynomial a+p.numerator a b=b*r := by
    dsimp only [r,Pivot.activePolynomial,Pivot.numerator]
    simp only [Int.pow_succ,Int.pow_zero,Int.one_mul]
    grind
  constructor
  · rintro ⟨k,h⟩
    refine ⟨r-k,?_⟩
    rw [h] at hr
    grind
  · rintro ⟨k,h⟩
    refine ⟨r-k,?_⟩
    rw [h] at hr
    grind

theorem Pivot.full_implies_active (p : Pivot) (a b : Int) (h : p.Full a b) : p.Active a b := by
  apply (p.active_iff_numerator a b).mpr
  apply Int.dvd_iff_emod_eq_zero.mp
  apply (abs_divides b _).mpr
  obtain ⟨k,hk⟩ := (full_signed b _).mp h
  exact ⟨2*k,by rw [hk]; grind⟩

def Pivot.v₀ (p : Pivot) (a b : Int) : Int := p.numerator a b/(2*b)

theorem Pivot.v₀_exact (p : Pivot) (a b : Int) (nz : b≠0) (h : p.Full a b) :
    2*b*p.v₀ a b=p.numerator a b := by
  obtain ⟨k,hk⟩ := (full_signed b _).mp h
  unfold Pivot.v₀
  rw [hk,Int.mul_ediv_cancel_left k (signed_divisor_nonzero nz)]

def Pivot.recover (p : Pivot) (a b : Int) : Vec := p.B.recover p.u₀ (p.v₀ a b)
def Pivot.Realizes (p : Pivot) (a b : Int) (V : Vec) : Prop :=
  (V.add p.D₁).norm-V.norm=p.h₁ ∧ (V.add (p.B.vector a b)).norm-V.norm=p.h₂

theorem Pivot.first_iff_dot (p : Pivot) (V : Vec) :
    (V.add p.D₁).norm-V.norm=p.h₁ ↔ V.dot p.B.w=p.u₀ := by
  rw [Pivot.D₁,multiple_gap]
  have first : p.h₁=p.g*(2*p.u₀+p.g*p.B.w.norm) := p.first
  rw [first]
  constructor
  · intro h
    have small := Int.eq_of_mul_eq_mul_left (show p.g≠0 by have := p.g_pos; omega) h
    omega
  · intro h
    rw [h]

theorem Pivot.second_iff_dot (p : Pivot) (a b : Int) (V : Vec) (dot : V.dot p.B.w=p.u₀) :
    (V.add (p.B.vector a b)).norm-V.norm=p.h₂ ↔
      2*b*(V.dot p.B.q)=p.numerator a b := by
  rw [norm_gap,p.B.dot_vector,p.B.vector_norm,dot]
  unfold Pivot.numerator Pivot.L₁
  simp only [Int.pow_succ,Int.pow_zero,Int.one_mul]
  grind

theorem Pivot.full_of_realizes (p : Pivot) (a b : Int) (V : Vec)
    (h : p.Realizes a b V) : p.Full a b := by
  have first := (p.first_iff_dot V).mp h.1
  have second := (p.second_iff_dot a b V first).mp h.2
  exact (full_signed b _).mpr ⟨_,second.symm⟩

theorem Pivot.recover_realizes (p : Pivot) (a b : Int) (nz : b≠0) (full : p.Full a b) :
    p.Realizes a b (p.recover a b) := by
  have first := p.B.recover_dot_w p.u₀ (p.v₀ a b)
  refine ⟨(p.first_iff_dot _).mpr first,(p.second_iff_dot a b _ first).mpr ?_⟩
  rw [p.B.recover_dot_q]
  exact p.v₀_exact a b nz full

theorem Pivot.recover_unique (p : Pivot) (a b : Int) (V : Vec) (nz : b≠0)
    (h : p.Realizes a b V) : p.recover a b=V := by
  have dot := (p.first_iff_dot V).mp h.1
  have eq := (p.second_iff_dot a b V dot).mp h.2
  have div : p.v₀ a b=V.dot p.B.q := by
    rw [Pivot.v₀,← eq,Int.mul_ediv_cancel_left _ (signed_divisor_nonzero nz)]
  rw [Pivot.recover,div,← dot,p.B.recover_dot_coordinates]

theorem Pivot.full_iff_integral_base (p : Pivot) (a b : Int) (nz : b≠0) :
    p.Full a b ↔ ∃ V : Vec, p.Realizes a b V ∧ ∀ W : Vec, p.Realizes a b W → W=V := by
  constructor
  · intro h
    exact ⟨p.recover a b,p.recover_realizes a b nz h,
      fun W hw => (p.recover_unique a b W nz hw).symm⟩
  · rintro ⟨V,h,_⟩
    exact p.full_of_realizes a b V h

def Pivot.dV (p : Pivot) (a b : Int) : Int := p.B.w.det (p.recover a b)

theorem Pivot.recovered_norm (p : Pivot) (a b : Int) :
    p.B.A*(p.recover a b).norm=p.u₀^2+(p.dV a b)^2 := by
  rw [Basis.A,norm_dot_det]
  exact congrArg (fun x : Int => x^2+(p.dV a b)^2) (p.B.recover_dot_w p.u₀ (p.v₀ a b))

theorem Pivot.dV_equation (p : Pivot) (a b : Int) (nz : b≠0) (h : p.Full a b) :
    2*b*(p.dV a b)=p.B.A*p.h₂+p.u₀^2-b^2-(p.B.eta a b+p.u₀)^2 := by
  have qeq := p.v₀_exact a b nz h
  have G := p.B.gram
  calc
    2*b*(p.dV a b)=p.B.A*p.numerator a b-2*b*p.B.C*p.u₀ := by
      unfold Pivot.dV Pivot.recover
      rw [p.B.det_from_dots,p.B.recover_dot_q,p.B.recover_dot_w,← qeq]
      grind
    _ = p.B.A*p.h₂+p.u₀^2-b^2-(p.B.eta a b+p.u₀)^2 := by
      unfold Pivot.numerator Pivot.L₁ Basis.eta
      simp only [Int.pow_succ,Int.pow_zero,Int.one_mul] at G ⊢
      grind

end RankTwoPivot
