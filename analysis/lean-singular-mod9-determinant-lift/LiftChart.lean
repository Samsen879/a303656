import MatrixLift

namespace SingularLift

structure Bijection (α β : Type) where
  toFun : α → β
  invFun : β → α
  left_inv : ∀ x, invFun (toFun x) = x
  right_inv : ∀ y, toFun (invFun y) = y

def Bijection.trans (e : Bijection α β) (f : Bijection β γ) : Bijection α γ :=
  ⟨f.toFun ∘ e.toFun,e.invFun ∘ f.invFun,
    fun x => by change e.invFun (f.invFun (f.toFun (e.toFun x))) = x; rw [f.left_inv,e.left_inv],
    fun y => by change f.toFun (e.toFun (e.invFun (f.invFun y))) = y; rw [e.right_inv,f.right_inv]⟩

abbrev Digit := {z : Int // inRange 3 z}

structure Free where
  x : Digit
  y : Digit
  z : Digit

private theorem Free.ext {f g : Free} (hx : f.x.val=g.x.val) (hy : f.y.val=g.y.val)
    (hz : f.z.val=g.z.val) : f=g := by
  cases f
  cases g
  cases Subtype.ext hx
  cases Subtype.ext hy
  cases Subtype.ext hz
  rfl

private def readFree (i : Fin 27) : Free :=
  let n : Int := (i.val : Int)
  ⟨⟨n/9,⟨by omega,by omega⟩⟩,⟨(n/3)%3,⟨by omega,by omega⟩⟩,⟨n%3,⟨by omega,by omega⟩⟩⟩

private def codeFree (f : Free) : Fin 27 := by
  obtain ⟨x,y,z⟩ := f
  have hx := x.property
  have hy := y.property
  have hz := z.property
  unfold inRange at hx hy hz
  exact ⟨(9*x.val+3*y.val+z.val).toNat,by omega⟩

def freeBijection : Bijection (Fin 27) Free := by
  refine ⟨readFree,codeFree,?_,?_⟩
  · intro i
    apply Fin.ext
    change (9*((i.val : Int)/9)+3*(((i.val : Int)/3)%3)+((i.val : Int)%3)).toNat=i.val
    omega
  · intro f
    obtain ⟨x,y,z⟩ := f
    have hx := x.property
    have hy := y.property
    have hz := z.property
    unfold inRange at hx hy hz
    apply Free.ext <;> simp only [readFree,codeFree] <;> omega

inductive Pivot where
  | a | b | c | d

def coefficient (b : Matrix) : Pivot → Int
  | .a => b.d
  | .b => -b.c
  | .c => -b.b
  | .d => b.a

def fill (p : Pivot) (f : Free) (k : Int) : Matrix :=
  match p with
  | .a => ⟨k,f.x.val,f.y.val,f.z.val⟩
  | .b => ⟨f.x.val,k,f.y.val,f.z.val⟩
  | .c => ⟨f.x.val,f.y.val,k,f.z.val⟩
  | .d => ⟨f.x.val,f.y.val,f.z.val,k⟩

def entry (p : Pivot) (e : Matrix) : Int :=
  match p with
  | .a => e.a
  | .b => e.b
  | .c => e.c
  | .d => e.d

def freeAt (p : Pivot) (e : Matrix) (h : e.canonical 3) : Free :=
  match p with
  | .a => ⟨⟨e.b,h.2.1⟩,⟨e.c,h.2.2.1⟩,⟨e.d,h.2.2.2⟩⟩
  | .b => ⟨⟨e.a,h.1⟩,⟨e.c,h.2.2.1⟩,⟨e.d,h.2.2.2⟩⟩
  | .c => ⟨⟨e.a,h.1⟩,⟨e.b,h.2.1⟩,⟨e.d,h.2.2.2⟩⟩
  | .d => ⟨⟨e.a,h.1⟩,⟨e.b,h.2.1⟩,⟨e.c,h.2.2.1⟩⟩

private theorem fill_bounded (p : Pivot) (f : Free) {k : Int} (h : inRange 3 k) :
    (fill p f k).canonical 3 := by
  have hx := f.x.property
  have hy := f.y.property
  have hz := f.z.property
  cases p
  · exact ⟨h,hx,hy,hz⟩
  · exact ⟨hx,h,hy,hz⟩
  · exact ⟨hx,hy,h,hz⟩
  · exact ⟨hx,hy,hz,h⟩

private theorem entry_bounded (p : Pivot) (e : Matrix) (h : e.canonical 3) :
    inRange 3 (entry p e) := by
  cases p
  · exact h.1
  · exact h.2.1
  · exact h.2.2.1
  · exact h.2.2.2

private theorem fill_freeAt (p : Pivot) (e : Matrix) (h : e.canonical 3) :
    fill p (freeAt p e h) (entry p e)=e := by
  cases p <;> cases e <;> rfl

private theorem freeAt_fill (p : Pivot) (f : Free) (k : Int) (h : (fill p f k).canonical 3) :
    freeAt p (fill p f k) h=f := by
  cases p <;> cases f <;> rfl

private theorem freeAt_eq (p : Pivot) {e v : Matrix} (h : e.canonical 3) (hv : v.canonical 3)
    (eq : e=v) : freeAt p e h=freeAt p v hv := by
  subst v
  rfl

theorem derivative_fill (b : Matrix) (p : Pivot) (f : Free) (k : Int) :
    derivative b (fill p f k)=derivative b (fill p f 0)+coefficient b p*k := by
  cases p <;> simp only [derivative,fill,coefficient,Int.mul_zero,Int.neg_mul] <;> omega

def solvedDigit (b : Matrix) (H : Int) (p : Pivot) (f : Free) : Int :=
  affineSolution 3 (derivative b (fill p f 0)) (coefficient b p) (liftTarget b H)

private theorem solved_bounded (b : Matrix) (H : Int) (p : Pivot) (f : Free) :
    inRange 3 (solvedDigit b H p f) :=
  affineSolution_bounds _ _ _ _ (by decide)

theorem solved_iff (b : Matrix) (H : Int) (p : Pivot) (f : Free) (k : Int)
    (unit : (coefficient b p)%3≠0) (bounds : inRange 3 k) :
    (derivative b (fill p f k))%3=(liftTarget b H)%3 ↔ k=solvedDigit b H p f := by
  rw [derivative_fill]
  exact affine_unique _ _ _ _ _ _ (mod3_self_inverse _ unit) bounds

private def liftOfFree (b : Matrix) (H : Int) (p : Pivot) (hb : b.canonical 3)
    (singular : b.det%3=0) (hH : H%3=0) (unit : (coefficient b p)%3≠0)
    (f : Free) : Fiber b H := by
  let k := solvedDigit b H p f
  let e := fill p f k
  have bounds := solved_bounded b H p f
  exact ⟨lift b e,lift_bounded hb (fill_bounded p f bounds),lift_reduce hb,
    (lift_congruence b e H singular hH).mpr ((solved_iff b H p f k unit bounds).mpr rfl)⟩

/-- A unit cofactor allows the other three high digits to be chosen independently. -/
def unitBijection (b : Matrix) (H : Int) (p : Pivot) (hb : b.canonical 3)
    (singular : b.det%3=0) (hH : H%3=0) (unit : (coefficient b p)%3≠0) :
    Bijection Free (Fiber b H) := by
  refine ⟨liftOfFree b H p hb singular hH unit,
    fun w => freeAt p w.val.highDigits (high_bounded w.property.1),?_,?_⟩
  · intro f
    let e := fill p f (solvedDigit b H p f)
    let w := liftOfFree b H p hb singular hH unit f
    have eq : w.val.highDigits=e := lift_high hb
    have he : e.canonical 3 := fill_bounded p f (solved_bounded b H p f)
    exact (freeAt_eq p _ he eq).trans (freeAt_fill p f _ he)
  · intro w
    let e := w.val.highDigits
    have he : e.canonical 3 := high_bounded w.property.1
    let f := freeAt p e he
    have baseEq := w.property.2.1
    have split : lift b e = w.val :=
      (congrArg (fun low => lift low e) baseEq.symm).trans (lift_split _)
    have detOK : (lift b e).det%9=H%9 := by rw [split]; exact w.property.2.2
    have eq := (lift_congruence b e H singular hH).mp detOK
    have filled : fill p f (entry p e)=e := fill_freeAt p e he
    have coeffEq : entry p e=solvedDigit b H p f :=
      (solved_iff b H p f (entry p e) unit (entry_bounded p e he)).mp
        (by rwa [filled])
    apply Subtype.ext
    change lift b (fill p f (solvedDigit b H p f)) = w.val
    rw [← coeffEq,filled,split]

/-- For canonical 2×2 matrices over F3, nonzero determinant-zero is rank one. -/
def rankOne (b : Matrix) : Prop := b.canonical 3 ∧ b.det%3=0 ∧ b≠zero

private def pick (b : Matrix) : Pivot :=
  if b.a≠0 then .d else if b.b≠0 then .c else if b.c≠0 then .b else .a

theorem rankOne_unit {b : Matrix} (h : rankOne b) : coefficient b (pick b)%3≠0 := by
  obtain ⟨⟨⟨a0,a3⟩,⟨b0,b3⟩,⟨c0,c3⟩,⟨d0,d3⟩⟩,_,nz⟩ := h
  unfold pick
  by_cases ha : b.a≠0
  · rw [if_pos ha]
    change b.a%3≠0
    omega
  · rw [if_neg ha]
    by_cases hb : b.b≠0
    · rw [if_pos hb]
      change (-b.b)%3≠0
      omega
    · rw [if_neg hb]
      by_cases hc : b.c≠0
      · rw [if_pos hc]
        change (-b.c)%3≠0
        omega
      · rw [if_neg hc]
        change b.d%3≠0
        intro hd
        have z : b.d=0 := by omega
        exact nz (Matrix.ext (by change b.a=0; omega) (by change b.b=0; omega)
          (by change b.c=0; omega) z)

/-- A constructive indexing of all canonical lifts. This fixes the cardinality at 27. -/
def rankOne_27 (b : Matrix) (H : Int) (h : rankOne b) (hH : H%3=0) :
    Bijection (Fin 27) (Fiber b H) :=
  freeBijection.trans (unitBijection b H (pick b) h.1 h.2.1 hH (rankOne_unit h))

def rankOne_27_both (b : Matrix) (h : rankOne b) :
    Bijection (Fin 27) (Fiber b 3) × Bijection (Fin 27) (Fiber b 6) :=
  ⟨rankOne_27 b 3 h (by decide),rankOne_27 b 6 h (by decide)⟩

/-- For determinant residue 3 or 6, the canonical liftable classes are exactly the rank-one classes. -/
theorem liftable_iff (b : Matrix) (H : Int) (hb : b.canonical 3)
    (target : H%9=3 ∨ H%9=6) : Nonempty (Fiber b H) ↔ rankOne b := by
  constructor
  · rintro ⟨w⟩
    have expansion := determinant_expansion w.val.reduce3 w.val.highDigits
    rw [lift_split,w.property.2.1] at expansion
    have nine := w.property.2.2
    refine ⟨hb,by omega,?_⟩
    intro z
    have no := zero_det_exclusion (w.property.2.1.trans z)
    omega
  · intro h
    exact ⟨(rankOne_27 b H h (by omega)).toFun 0⟩

end SingularLift
