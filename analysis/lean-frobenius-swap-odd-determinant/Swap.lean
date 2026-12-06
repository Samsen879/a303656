import MatrixCRT

namespace FrobSwap

open JointCRT

abbrev R4 := Fin 4
abbrev M4 := Matrix R4

inductive Pattern where
  | diagonal | antidiagonal
  deriving Repr, DecidableEq

def parity (x : R4) : Nat := x.val%2

def Good (t : Pattern) (m : M4) : Prop :=
  match t with
  | .diagonal => parity m.a=1 ∧ parity m.b=0 ∧ parity m.c=0 ∧ parity m.d=1
  | .antidiagonal => parity m.a=0 ∧ parity m.b=1 ∧ parity m.c=1 ∧ parity m.d=0

instance (t : Pattern) (m : M4) : Decidable (Good t m) := by
  cases t <;> unfold Good <;> infer_instance

def square8 (x : R4) : Nat := x.val*x.val%8
def frob8 (m : M4) : Nat := (square8 m.a+square8 m.b+square8 m.c+square8 m.d)%8

/-- Toggle B/2 in the diagonal type and A/2 in the antidiagonal type. -/
def flip (t : Pattern) (m : M4) : M4 :=
  match t with
  | .diagonal => ⟨m.a,m.b+2,m.c,m.d⟩
  | .antidiagonal => ⟨m.a+2,m.b,m.c,m.d⟩

private theorem toggle_twice : ∀ x : R4, x+2+2=x := by decide +kernel
private theorem toggle_parity : ∀ x : R4, parity (x+2)=parity x := by decide +kernel
private theorem toggle_product : ∀ x y : R4, parity y=0 → (x+2)*y=x*y := by decide +kernel
private theorem toggle_square : ∀ x : R4, parity x=0 → square8 (x+2)=(square8 x+4)%8 := by
  decide +kernel

theorem flip_involutive (t : Pattern) (m : M4) : flip t (flip t m)=m := by
  cases t
  · exact Matrix.ext rfl (toggle_twice m.b) rfl rfl
  · exact Matrix.ext (toggle_twice m.a) rfl rfl rfl

theorem flip_good (t : Pattern) (m : M4) : Good t (flip t m) ↔ Good t m := by
  cases t <;> simp only [Good,flip,toggle_parity]

theorem flip_det (t : Pattern) (m : M4) (hm : Good t m) : (flip t m).det=m.det := by
  cases t
  · change m.a*m.d-(m.b+2)*m.c=m.a*m.d-m.b*m.c
    rw [toggle_product _ _ hm.2.2.1]
  · change (m.a+2)*m.d-m.b*m.c=m.a*m.d-m.b*m.c
    rw [toggle_product _ _ hm.2.2.2]

theorem flip_frob8 (t : Pattern) (m : M4) (hm : Good t m) :
    frob8 (flip t m)=(frob8 m+4)%8 := by
  cases t
  · simp only [flip,frob8]
    rw [toggle_square _ hm.2.1]
    omega
  · simp only [flip,frob8]
    rw [toggle_square _ hm.1]
    omega

private theorem odd_square : ∀ x : R4, parity x=1 → square8 x=1 := by decide +kernel
private theorem even_square : ∀ x : R4, parity x=0 → square8 x=0 ∨ square8 x=4 := by
  decide +kernel

theorem frob_supported (t : Pattern) (m : M4) (hm : Good t m) : frob8 m=2 ∨ frob8 m=6 := by
  cases t
  · unfold frob8
    rw [odd_square _ hm.1,odd_square _ hm.2.2.2]
    rcases even_square _ hm.2.1 with b | b <;>
      rcases even_square _ hm.2.2.1 with c | c <;> rw [b,c] <;> decide
  · unfold frob8
    rw [odd_square _ hm.2.1,odd_square _ hm.2.2.1]
    rcases even_square _ hm.1 with a | a <;>
      rcases even_square _ hm.2.2.2 with d | d <;> rw [a,d] <;> decide

def forceDiag (delta a b c : R4) : M4 := ⟨a,b,c,a*(delta+b*c)⟩
def forceAnti (delta a b d : R4) : M4 := ⟨a,b,b*(a*d-delta),d⟩

private theorem solve_d : ∀ a d x : R4, parity a=1 → a*((a*d-x)+x)=d := by
  decide +kernel

private theorem solve_c : ∀ b c x : R4, parity b=1 → b*(x-(x-b*c))=c := by
  decide +kernel

theorem diag_forced (delta : R4) (m : M4) (h : Good .diagonal m) (det : m.det=delta) :
    forceDiag delta m.a m.b m.c=m := by
  refine Matrix.ext rfl rfl rfl ?_
  rw [← det]
  exact solve_d m.a m.d (m.b*m.c) h.1

theorem anti_forced (delta : R4) (m : M4) (h : Good .antidiagonal m) (det : m.det=delta) :
    forceAnti delta m.a m.b m.d=m := by
  refine Matrix.ext rfl rfl ?_ rfl
  rw [← det]
  exact solve_c m.b m.c (m.a*m.d) h.2.1

theorem diag_flip_via_forced (delta : R4) (m : M4) (h : Good .diagonal m) (det : m.det=delta) :
    forceDiag delta m.a (m.b+2) m.c=flip .diagonal m := by
  have good := (flip_good .diagonal m).mpr h
  exact diag_forced delta _ good ((flip_det .diagonal m h).trans det)

theorem anti_flip_via_forced (delta : R4) (m : M4) (h : Good .antidiagonal m) (det : m.det=delta) :
    forceAnti delta (m.a+2) m.b m.d=flip .antidiagonal m := by
  have good := (flip_good .antidiagonal m).mpr h
  exact anti_forced delta _ good ((flip_det .antidiagonal m h).trans det)

abbrev Fiber (t : Pattern) (delta : R4) (r : Nat) :=
  {m : M4 // Good t m ∧ m.det=delta ∧ frob8 m=r}

def swap {t : Pattern} {delta : R4} {r : Nat} (m : Fiber t delta r) :
    Fiber t delta ((r+4)%8) :=
  ⟨flip t m.val,(flip_good t m.val).mpr m.property.1,
    (flip_det t m.val m.property.1).trans m.property.2.1,
    (flip_frob8 t m.val m.property.1).trans (congrArg (fun k => (k+4)%8) m.property.2.2)⟩

theorem swap_inverse_2 {t : Pattern} {delta : R4} (m : Fiber t delta 2) :
    swap (swap m)=m := Subtype.ext (flip_involutive t m.val)

theorem swap_inverse_6 {t : Pattern} {delta : R4} (m : Fiber t delta 6) :
    swap (swap m)=m := Subtype.ext (flip_involutive t m.val)

end FrobSwap
