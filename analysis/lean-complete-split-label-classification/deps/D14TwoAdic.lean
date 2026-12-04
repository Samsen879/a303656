import OrientedNorm14

namespace D14TwoAdic

open PellReduction3558 (Pair walk walk_succ walk_add)
open OrientedNorm14 (gamma term coefficient_at)

def mul (p q : Pair) : Pair :=
  (p.1*q.1-14*(p.2*q.2),p.1*q.2+p.2*q.1)

private theorem mul_assoc (p q r : Pair) : mul (mul p q) r=mul p (mul q r) := by
  apply Prod.ext <;> simp only [mul] <;> grind

theorem mul_left_one (p : Pair) : mul (1,0) p = p := by
  apply Prod.ext <;> simp [mul]

def gammaPow (n : Nat) : Pair := walk gamma n (1,0)

private theorem gamma_mul (p : Pair) : gamma p = mul (-5,2) p := by
  apply Prod.ext <;> simp only [gamma,mul] <;> omega

theorem gamma_action (n : Nat) (p : Pair) : walk gamma n p=mul (gammaPow n) p := by
  induction n with
  | zero => exact (mul_left_one p).symm
  | succ n ih =>
    have hg : gammaPow (n+1)=gamma (gammaPow n) := walk_succ gamma n (1,0)
    rw [walk_succ,ih,hg]
    simpa only [gamma_mul] using (mul_assoc (-5,2) (gammaPow n) p).symm

theorem gamma_pow_add (m n : Nat) : gammaPow (m+n)=mul (gammaPow n) (gammaPow m) := by
  unfold gammaPow
  rw [walk_add]
  exact gamma_action n (walk gamma m (1,0))

/-- The real coefficient differs from one by 16s times an integer.
    The coefficient of √−14 is 4s times an integer of the stated parity. -/
abbrev Shape (s parity : Int) (p : Pair) : Prop :=
  ∃ a b : Int, p.1=1+16*s*a ∧ p.2=4*s*b ∧ b%2=parity%2

theorem shape_mul {s e f : Int} {p q : Pair} (hp : Shape s e p) (hq : Shape s f q) :
    Shape s (e+f) (mul p q) := by
  obtain ⟨a,b,ha,hb,he⟩ := hp
  obtain ⟨c,d,hc,hd,hf⟩ := hq
  refine ⟨a+c+16*s*a*c-14*s*b*d,b+d+16*s*(a*d+b*c),?_,?_,?_⟩
  · simp only [mul]
    rw [ha,hb,hc,hd]
    grind
  · simp only [mul]
    rw [ha,hb,hc,hd]
    grind
  · have hp : (16*s*(a*d+b*c))%2=0 := by
      have h : 16*s*(a*d+b*c)=2*(8*s*(a*d+b*c)) := by grind
      rw [h]
      simp
    have hmod : (b+d+16*s*(a*d+b*c))%2=(b+d)%2 := by
      rw [Int.add_emod _ _ 2,hp,Int.add_zero,Int.emod_emod]
    rw [hmod,Int.add_emod b d,he,hf,← Int.add_emod]

/-- Squaring raises the dyadic precision by one and keeps the odd slope. -/
theorem shape_square {s : Int} {p : Pair} (h : Shape s 1 p) :
    Shape (2*s) 1 (mul p p) := by
  obtain ⟨a,b,ha,hb,ho⟩ := h
  refine ⟨a+8*s*a*a-7*s*b*b,(1+16*s*a)*b,?_,?_,?_⟩
  · simp only [mul]
    rw [ha,hb]
    grind
  · simp only [mul]
    rw [ha,hb]
    grind
  · have h16 : (16*s*a)%2=0 := by
      have h' : 16*s*a=2*(8*s*a) := by grind
      rw [h']
      simp
    have h1 : (1+16*s*a)%2=1 := by
      rw [Int.add_emod _ _ 2,h16,Int.add_zero]
      decide
    rw [Int.mul_emod,h1,ho]
    decide

theorem shape_pow_two (n : Nat) :
    Shape ((2:Int)^n) 1 (gammaPow (2*2^n)) := by
  induction n with
  | zero => exact ⟨-2,-5,by decide,by decide,by decide⟩
  | succ n ih =>
    have e : 2*2^(n+1)=2*2^n+2*2^n := by
      rw [Nat.pow_succ]
      omega
    rw [e,gamma_pow_add,Int.pow_succ,Int.mul_comm ((2:Int)^n) 2]
    exact shape_square ih

theorem shape_multiple {s : Int} {n : Nat} (h : Shape s 1 (gammaPow n)) (w : Nat) :
    Shape s (w : Int) (gammaPow (n*w)) := by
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

private theorem orbit_mod4 (t : Nat) :
    (walk gamma t (2,1)).1%2=0 ∧
    ((walk gamma t (2,1)).2%4=if t%2=0 then 1 else 3) := by
  induction t with
  | zero => decide
  | succ t ih =>
    rw [walk_succ]
    let p : Pair := walk gamma t (2,1)
    change p.1%2=0 ∧ (p.2%4=if t%2=0 then 1 else 3) at ih
    change (-5*p.1-28*p.2)%2=0 ∧
      ((2*p.1-5*p.2)%4=if (t+1)%2=0 then 1 else 3)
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

theorem sign_phase (t : Nat) :
    (term t=1 → t%2=0) ∧ (term t= -1 → t%2=1) := by
  have hh := (orbit_mod4 t).2
  rw [coefficient_at] at hh
  constructor
  · intro hy
    rw [hy] at hh
    by_cases h : t%2=0
    · exact h
    · rw [if_neg h] at hh
      contradiction
  · intro hy
    rw [hy] at hh
    by_cases h : t%2=0
    · rw [if_pos h] at hh
      contradiction
    · omega

/-- After fixing one of the two actual mod-4 phases, any nonzero return
    index would have an odd leading dyadic factor, contradicting exact equality. -/
theorem no_nonzero_return {r q : Nat} (hr : r=0 ∨ r=1) (hrq : term (r+2*q)=term r) :
    q=0 := by
  by_cases hz : q=0
  · exact hz
  · obtain ⟨e,w,ho,hq⟩ := decompose_dyadic q (by omega)
    have htime : 2*q=(2*2^e)*w := by rw [hq,Nat.mul_assoc]
    have hshape := shape_multiple (shape_pow_two e) w
    rw [← htime] at hshape
    let s : Int := (2:Int)^e
    let p := gammaPow (2*q)
    obtain ⟨a,b,ha,hb,hpar⟩ : Shape s (w:Int) p := hshape
    have hbOdd : b%2=1 := by exact (by exact_mod_cast ho : (w:Int)%2=1) ▸ hpar
    have hs : 0 < 8*s := Int.mul_pos (by decide) (Int.pow_pos (by decide))
    have hh : (walk gamma (r+2*q) (2,1)).2 = (walk gamma r (2,1)).2 := by
      rw [coefficient_at,coefficient_at]
      exact hrq
    rw [walk_add,gamma_action (2*q)] at hh
    rcases hr with hr|hr
    · subst r
      change p.1*1+p.2*2=1 at hh
      rw [ha,hb] at hh
      have hzero : (8*s)*(2*a+b)=0 := by grind
      have hp := (Int.mul_eq_zero.mp hzero).resolve_left (Int.ne_of_gt hs)
      omega
    · subst r
      change p.1*(-1)+p.2*(-38)= -1 at hh
      rw [ha,hb] at hh
      have hzero : (8*s)*(2*a+19*b)=0 := by grind
      have hp := (Int.mul_eq_zero.mp hzero).resolve_left (Int.ne_of_gt hs)
      omega

theorem unit_indices (t : Nat) : (term t=1 ∨ term t= -1) ↔ t=0 ∨ t=1 := by
  constructor
  · intro h
    rcases h with h|h
    · have hp := (sign_phase t).1 h
      have he : 0+2*(t/2)=t := by omega
      have ht : term (0+2*(t/2))=term 0 := by rw [he]; exact h
      have hq := no_nonzero_return (Or.inl (rfl : (0:Nat)=0)) ht
      exact Or.inl (by omega)
    · have hp := (sign_phase t).2 h
      have he : 1+2*(t/2)=t := by omega
      have ht : term (1+2*(t/2))=term 1 := by rw [he]; exact h
      have hq := no_nonzero_return (Or.inr (rfl : (1:Nat)=1)) ht
      exact Or.inr (by omega)
  · rintro (h|h) <;> subst t <;> decide

theorem dyadic_controls :
    gammaPow 2=(-31,-20) ∧ gammaPow 4=(-4639,1240) ∧
    term 2= -71 ∧ term 3=791 := by decide

#print axioms gamma_action
#print axioms shape_mul
#print axioms shape_square
#print axioms shape_pow_two
#print axioms sign_phase
#print axioms no_nonzero_return
#print axioms unit_indices
#print axioms dyadic_controls

end D14TwoAdic
