import OrientedGaussian5
import PellPhases3558

namespace GaussianUnit5

open PellReduction3558 (Pair walk walk_succ walk_add)
open OrientedGaussian5 (gamma coeff)

def mul (p q : Pair) : Pair := (p.1*q.1-p.2*q.2,p.1*q.2+p.2*q.1)

private theorem mul_assoc (p q r : Pair) : mul (mul p q) r=mul p (mul q r) := by
  apply Prod.ext <;> simp only [mul] <;> grind

private theorem one_mul (p : Pair) : mul (1,0) p=p := by
  apply Prod.ext <;> simp [mul]

def gammaPow (n : Nat) : Pair := walk gamma n (1,0)

private theorem gamma_mul (p : Pair) : gamma p=mul (3,4) p := by
  apply Prod.ext <;> simp only [gamma,mul] <;> omega

theorem gamma_action (n : Nat) (p : Pair) : walk gamma n p=mul (gammaPow n) p := by
  induction n with
  | zero => exact (one_mul p).symm
  | succ n ih =>
    have hg : gammaPow (n+1)=gamma (gammaPow n) := walk_succ gamma n (1,0)
    rw [walk_succ,ih,hg]
    simpa only [gamma_mul] using (mul_assoc (3,4) (gammaPow n) p).symm

private theorem gamma_pow_add (m n : Nat) : gammaPow (m+n)=mul (gammaPow n) (gammaPow m) := by
  unfold gammaPow
  rw [walk_add]
  exact gamma_action n _

/-- The square multiplier has both coefficients scaled by 8s around (1,0),
    and the parity of the scaled real change is tracked. -/
abbrev Shape (s parity : Int) (p : Pair) : Prop :=
  ∃ a b : Int, p.1=1+8*s*a ∧ p.2=8*s*b ∧ a%2=parity%2

private theorem shape_mul {s e f : Int} {p q : Pair} (hp : Shape s e p) (hq : Shape s f q) :
    Shape s (e+f) (mul p q) := by
  obtain ⟨a,b,ha,hb,he⟩ := hp
  obtain ⟨c,d,hc,hd,hf⟩ := hq
  refine ⟨a+c+8*s*(a*c-b*d),b+d+8*s*(a*d+b*c),?_,?_,?_⟩
  · simp only [mul]
    rw [ha,hb,hc,hd]
    grind
  · simp only [mul]
    rw [ha,hb,hc,hd]
    grind
  · have hh : (8*s*(a*c-b*d))%2=0 := by
      have ee : 8*s*(a*c-b*d)=2*(4*s*(a*c-b*d)) := by grind
      rw [ee]
      simp
    have hh' : (a+c+8*s*(a*c-b*d))%2=(a+c)%2 := by
      rw [Int.add_emod _ _ 2,hh,Int.add_zero,Int.emod_emod]
    rw [hh',Int.add_emod a c,he,hf,← Int.add_emod]

theorem shape_square {s : Int} {p : Pair} (hp : Shape s 1 p) :
    Shape (2*s) 1 (mul p p) := by
  obtain ⟨a,b,ha,hb,hou⟩ := hp
  refine ⟨a+4*s*(a*a-b*b),b+8*s*a*b,?_,?_,?_⟩
  · simp only [mul]
    rw [ha,hb]
    grind
  · simp only [mul]
    rw [ha,hb]
    grind
  · have h : (4*s*(a*a-b*b))%2=0 := by
      have e : 4*s*(a*a-b*b)=2*(2*s*(a*a-b*b)) := by grind
      rw [e]
      simp
    rw [Int.add_emod _ _ 2,h,Int.add_zero,Int.emod_emod,hou]

theorem shape_pow_two (n : Nat) : Shape ((2:Int)^n) 1 (gammaPow (2*2^n)) := by
  induction n with
  | zero => exact ⟨-1,3,by decide,by decide,by decide⟩
  | succ n ih =>
    have e : 2*2^(n+1)=2*2^n+2*2^n := by
      rw [Nat.pow_succ]
      omega
    rw [e,gamma_pow_add,Int.pow_succ,Int.mul_comm ((2:Int)^n) 2]
    exact shape_square ih

private theorem shape_multiple {s : Int} {n : Nat} (h : Shape s 1 (gammaPow n)) (w : Nat) :
    Shape s (w:Int) (gammaPow (n*w)) := by
  induction w with
  | zero => exact ⟨0,0,by simp [gammaPow,walk],by simp [gammaPow,walk],by decide⟩
  | succ w ih =>
    rw [Nat.mul_succ,gamma_pow_add]
    simpa only [Int.natCast_succ,Int.add_comm] using shape_mul h ih

private theorem decompose_dyadic (n : Nat) (h : 0 < n) :
    ∃ e w : Nat, w%2=1 ∧ n=2^e*w := by
  induction n using Nat.strongRecOn with
  | ind n ih =>
    by_cases ho : n%2=1
    · exact ⟨0,n,ho,by simp⟩
    · have hn : n=2*(n/2) := by omega
      have hhalf : 0 < n/2 := by omega
      have hlt : n/2 < n := by omega
      obtain ⟨e,w,hw,he⟩ := ih (n/2) hlt hhalf
      refine ⟨e+1,w,hw,?_⟩
      calc
        n = 2*(n/2) := hn
        _ = 2*(2^e*w) := by rw [he]
        _ = 2^(e+1)*w := by rw [Nat.pow_succ]; ac_rfl

theorem no_even_return {q : Nat} (h : coeff (2*q)=1) : q=0 := by
  by_cases hz : q=0
  · exact hz
  · obtain ⟨e,w,ho,hq⟩ := decompose_dyadic q (by omega)
    have htime : 2*q=(2*2^e)*w := by rw [hq,Nat.mul_assoc]
    have hshape := shape_multiple (shape_pow_two e) w
    rw [← htime] at hshape
    let s : Int := (2:Int)^e
    let p := gammaPow (2*q)
    obtain ⟨a,b,ha,hb,hpar⟩ : Shape s (w:Int) p := hshape
    have haOdd : a%2=1 := by exact (by exact_mod_cast ho : (w:Int)%2=1) ▸ hpar
    have hs : 0 < 8*s := Int.mul_pos (by decide) (Int.pow_pos (by decide))
    unfold coeff at h
    rw [gamma_action] at h
    change p.1*1+p.2*2=1 at h
    rw [ha,hb] at h
    have hzero : (8*s)*(a+2*b)=0 := by grind
    have hp := (Int.mul_eq_zero.mp hzero).resolve_left (Int.ne_of_gt hs)
    omega

private theorem coeff_mod4 (t : Nat) : coeff t%4=if t%2=0 then 1 else 3 := by
  induction t with
  | zero => decide
  | succ t ih =>
    unfold coeff
    rw [walk_succ]
    let p : Pair := walk gamma t (2,1)
    change p.2%4=if t%2=0 then 1 else 3 at ih
    change (4*p.1+3*p.2)%4=if (t+1)%2=0 then 1 else 3
    by_cases he : t%2=0
    · have hnext : (t+1)%2≠0 := by omega
      simp only [if_pos he] at ih
      rw [if_neg hnext]
      omega
    · have hnext : (t+1)%2=0 := by omega
      simp only [if_neg he] at ih
      rw [if_pos hnext]
      omega

theorem plus_only_zero {t : Nat} (h : coeff t=1) : t=0 := by
  have ht := coeff_mod4 t
  rw [h] at ht
  have he : t%2=0 := by
    by_cases h0 : t%2=0
    · exact h0
    · rw [if_neg h0] at ht
      contradiction
  have hh : coeff (2*(t/2))=1 := by rw [show 2*(t/2)=t by omega]; exact h
  have z := no_even_return hh
  omega

def red13 (p : Pair) : Pair := (p.1%13,p.2%13)
def modGamma13 (p : Pair) : Pair := red13 (gamma p)

private theorem mod_gamma_reduce (p : Pair) : modGamma13 (red13 p)=red13 (gamma p) := by
  apply Prod.ext
  · change (3*(p.1%13)-4*(p.2%13))%13=(3*p.1-4*p.2)%13
    omega
  · change (4*(p.1%13)+3*(p.2%13))%13=(4*p.1+3*p.2)%13
    omega

private theorem mod_gamma_walk (p : Pair) (n : Nat) :
    walk modGamma13 n (red13 p)=red13 (walk gamma n p) := by
  induction n with
  | zero => rfl
  | succ n ih =>
    rw [walk_succ,walk_succ,ih]
    exact mod_gamma_reduce _

theorem full_mod13_period :
    walk modGamma13 6 (2,1)=(2,1) ∧
    ∀ i : Fin 6, (walk modGamma13 i.val (2,1)).2≠12 := by decide

theorem minus_never (t : Nat) : coeff t≠ -1 := by
  intro h
  have hr := PellPhases3558.period_walk modGamma13 (2,1) full_mod13_period.1 t
  change walk modGamma13 t (red13 (2,1))=walk modGamma13 (t%6) (2,1) at hr
  rw [mod_gamma_walk] at hr
  have hy := congrArg Prod.snd hr
  change coeff t%13=(walk modGamma13 (t%6) (2,1)).2 at hy
  rw [h] at hy
  exact full_mod13_period.2 ⟨t%6,Nat.mod_lt _ (by decide)⟩ hy.symm

theorem unit_indices (t : Nat) : (coeff t=1 ∨ coeff t= -1) ↔ t=0 := by
  constructor
  · intro h
    exact h.elim plus_only_zero (fun hu => (minus_never t hu).elim)
  · intro hz
    subst t
    left
    decide

theorem residual_odd_iff (t : Nat) : (∃ v : Int, v*v+1=(5:Int)^(2*t+1)) ↔ t=0 := by
  constructor
  · rintro ⟨v,h⟩
    exact (unit_indices t).mp (OrientedGaussian5.residual_unit h)
  · intro h
    subst t
    exact ⟨2,by decide⟩

theorem false_scalar_return :
    modGamma13 (8,10)=(10,10) ∧ modGamma13 (8,10)≠(8,10) ∧
    coeff 1=11 ∧ coeff 1%4=(-1:Int)%4 ∧ coeff 1%13≠(-1:Int)%13 := by decide

#print axioms gamma_action
#print axioms shape_square
#print axioms shape_pow_two
#print axioms no_even_return
#print axioms full_mod13_period
#print axioms minus_never
#print axioms unit_indices
#print axioms residual_odd_iff
#print axioms false_scalar_return

end GaussianUnit5
