import PellReduction3558

namespace DyadicQuadratic

open PellReduction3558 (Pair walk walk_succ walk_add)

/-- The arithmetic of integer coordinates in the quadratic relation θ² = −2d. -/
def mul (d : Int) (p q : Pair) : Pair :=
  (p.1*q.1-2*d*(p.2*q.2),p.1*q.2+p.2*q.1)

private theorem mul_assoc (d : Int) (p q r : Pair) :
    mul d (mul d p q) r=mul d p (mul d q r) := by
  apply Prod.ext <;> simp only [mul] <;> grind

private theorem mul_left_one (d : Int) (p : Pair) : mul d (1,0) p = p := by
  apply Prod.ext <;> simp [mul]

def gamma (d g : Int) (p : Pair) : Pair := mul d (g,2) p
def gammaPow (d g : Int) (n : Nat) : Pair := walk (gamma d g) n (1,0)

theorem gamma_action (d g : Int) (n : Nat) (p : Pair) :
    walk (gamma d g) n p=mul d (gammaPow d g n) p := by
  induction n with
  | zero => exact (mul_left_one d p).symm
  | succ n ih =>
    have hg : gammaPow d g (n+1)=gamma d g (gammaPow d g n) :=
      walk_succ (gamma d g) n (1,0)
    rw [walk_succ,ih,hg]
    exact (mul_assoc d (g,2) (gammaPow d g n) p).symm

private theorem gamma_pow_add (d g : Int) (m n : Nat) :
    gammaPow d g (m+n)=mul d (gammaPow d g n) (gammaPow d g m) := by
  unfold gammaPow
  rw [walk_add]
  exact gamma_action d g n _

/-- The constant coefficient differs from one by a multiple of 16s,
    and the θ coefficient is 4s times an integer with prescribed parity. -/
abbrev Shape (s parity : Int) (p : Pair) : Prop :=
  ∃ a b : Int, p.1=1+16*s*a ∧ p.2=4*s*b ∧ b%2=parity%2

private theorem shape_mul {d s e f : Int} {p q : Pair} (hp : Shape s e p) (hq : Shape s f q) :
    Shape s (e+f) (mul d p q) := by
  obtain ⟨a,b,ha,hb,he⟩ := hp
  obtain ⟨c,v,hc,hv,hf⟩ := hq
  refine ⟨a+c+16*s*a*c-2*d*s*b*v,b+v+16*s*(a*v+b*c),?_,?_,?_⟩
  · simp only [mul]
    rw [ha,hb,hc,hv]
    grind
  · simp only [mul]
    rw [ha,hb,hc,hv]
    grind
  · have hp : (16*s*(a*v+b*c))%2=0 := by
      have h : 16*s*(a*v+b*c)=2*(8*s*(a*v+b*c)) := by grind
      rw [h]
      simp
    have hmod : (b+v+16*s*(a*v+b*c))%2=(b+v)%2 := by
      rw [Int.add_emod _ _ 2,hp,Int.add_zero,Int.emod_emod]
    rw [hmod,Int.add_emod b v,he,hf,← Int.add_emod]

/-- The odd scaled coefficient persists when squaring at the next dyadic precision. -/
theorem shape_square {d s : Int} {p : Pair} (h : Shape s 1 p) :
    Shape (2*s) 1 (mul d p p) := by
  obtain ⟨a,b,ha,hb,ho⟩ := h
  refine ⟨a+8*s*a*a-d*s*b*b,(1+16*s*a)*b,?_,?_,?_⟩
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

theorem shape_pow_two {d g : Int} (base : Shape 1 1 (gammaPow d g 2)) (n : Nat) :
    Shape ((2:Int)^n) 1 (gammaPow d g (2*2^n)) := by
  induction n with
  | zero => exact base
  | succ n ih =>
    have e : 2*2^(n+1)=2*2^n+2*2^n := by
      rw [Nat.pow_succ]
      omega
    rw [e,gamma_pow_add,Int.pow_succ,Int.mul_comm ((2:Int)^n) 2]
    exact shape_square ih

private theorem shape_multiple {d g s : Int} {n : Nat}
    (h : Shape s 1 (gammaPow d g n)) (w : Nat) :
    Shape s (w : Int) (gammaPow d g (n*w)) := by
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

/-- An exact square-shape certificate rules out any nonzero even return
    of the θ coefficient at the reference point (2,1). -/
theorem no_even_return {d g : Int} (base : Shape 1 1 (gammaPow d g 2))
    {q : Nat} (h : (walk (gamma d g) (2*q) (2,1)).2=1) : q=0 := by
  by_cases hz : q=0
  · exact hz
  · obtain ⟨e,w,ho,hq⟩ := decompose_dyadic q (by omega)
    have htime : 2*q=(2*2^e)*w := by rw [hq,Nat.mul_assoc]
    have hshape := shape_multiple (shape_pow_two base e) w
    rw [← htime] at hshape
    let s : Int := (2:Int)^e
    let p := gammaPow d g (2*q)
    obtain ⟨a,b,ha,hb,hpar⟩ : Shape s (w:Int) p := hshape
    have hbOdd : b%2=1 := by exact (by exact_mod_cast ho : (w:Int)%2=1) ▸ hpar
    have hs : 0 < 8*s := Int.mul_pos (by decide) (Int.pow_pos (by decide))
    rw [gamma_action] at h
    change p.1*1+p.2*2=1 at h
    rw [ha,hb] at h
    have hzero : (8*s)*(2*a+b)=0 := by grind
    have hp := (Int.mul_eq_zero.mp hzero).resolve_left (Int.ne_of_gt hs)
    omega

#print axioms gamma_action
#print axioms shape_square
#print axioms shape_pow_two
#print axioms no_even_return

end DyadicQuadratic
