import Std

namespace JointCRT

structure Matrix (α : Type) where
  a : α
  b : α
  c : α
  d : α
  deriving DecidableEq, Repr

abbrev Vec (α : Type) := α × α

def Matrix.map (f : α → β) (m : Matrix α) : Matrix β := ⟨f m.a, f m.b, f m.c, f m.d⟩
def Matrix.det [Mul α] [Sub α] (m : Matrix α) : α := m.a*m.d-m.b*m.c
def norm [Mul α] [Add α] (v : Vec α) : α := v.1*v.1+v.2*v.2
def zeroMatrix [OfNat α 0] : Matrix α := ⟨0,0,0,0⟩

theorem Matrix.ext {x y : Matrix α} (a : x.a=y.a) (b : x.b=y.b)
    (c : x.c=y.c) (d : x.d=y.d) : x=y := by
  cases x
  cases y
  cases a
  cases b
  cases c
  cases d
  rfl

abbrev R15 := Fin 15
abbrev R3 := Fin 3
abbrev R5 := Fin 5

def reduce3 (x : R15) : R3 := Fin.ofNat 3 x.val
def reduce5 (x : R15) : R5 := Fin.ofNat 5 x.val
def join (x : R3) (y : R5) : R15 := Fin.ofNat 15 (10*x.val+6*y.val)

theorem join_split : ∀ x : R15, join (reduce3 x) (reduce5 x)=x := by decide +kernel

theorem split_join : ∀ x : R3, ∀ y : R5,
    (reduce3 (join x y),reduce5 (join x y))=(x,y) := by decide +kernel

theorem scalar_eq_iff (x y : R15) :
    x=y ↔ reduce3 x=reduce3 y ∧ reduce5 x=reduce5 y := by
  constructor
  · intro h
    subst y
    exact ⟨rfl,rfl⟩
  · rintro ⟨h3,h5⟩
    calc
      x = join (reduce3 x) (reduce5 x) := (join_split x).symm
      _ = join (reduce3 y) (reduce5 y) := by rw [h3,h5]
      _ = y := join_split y

def splitMatrix (m : Matrix R15) : Matrix R3 × Matrix R5 :=
  (m.map reduce3,m.map reduce5)

def joinMatrix (x : Matrix R3) (y : Matrix R5) : Matrix R15 :=
  ⟨join x.a y.a, join x.b y.b, join x.c y.c, join x.d y.d⟩

theorem matrix_join_split (m : Matrix R15) : joinMatrix (splitMatrix m).1 (splitMatrix m).2=m :=
  Matrix.ext (join_split m.a) (join_split m.b) (join_split m.c) (join_split m.d)

theorem matrix_split_join (x : Matrix R3) (y : Matrix R5) :
    splitMatrix (joinMatrix x y)=(x,y) :=
  Prod.ext
    (Matrix.ext (congrArg Prod.fst (split_join x.a y.a)) (congrArg Prod.fst (split_join x.b y.b))
      (congrArg Prod.fst (split_join x.c y.c)) (congrArg Prod.fst (split_join x.d y.d)))
    (Matrix.ext (congrArg Prod.snd (split_join x.a y.a)) (congrArg Prod.snd (split_join x.b y.b))
      (congrArg Prod.snd (split_join x.c y.c)) (congrArg Prod.snd (split_join x.d y.d)))

theorem reduce3_ops : ∀ x y : R15, reduce3 (x+y)=reduce3 x+reduce3 y ∧
    reduce3 (x-y)=reduce3 x-reduce3 y ∧ reduce3 (x*y)=reduce3 x*reduce3 y := by
  decide +kernel

theorem reduce5_ops : ∀ x y : R15, reduce5 (x+y)=reduce5 x+reduce5 y ∧
    reduce5 (x-y)=reduce5 x-reduce5 y ∧ reduce5 (x*y)=reduce5 x*reduce5 y := by
  decide +kernel

theorem det_reduce3 (m : Matrix R15) : reduce3 m.det=(splitMatrix m).1.det := by
  simp only [Matrix.det,splitMatrix,Matrix.map,(reduce3_ops _ _).2.1,(reduce3_ops _ _).2.2]

theorem det_reduce5 (m : Matrix R15) : reduce5 m.det=(splitMatrix m).2.det := by
  simp only [Matrix.det,splitMatrix,Matrix.map,(reduce5_ops _ _).2.1,(reduce5_ops _ _).2.2]

inductive Chart where
  | even | odd
  deriving Repr, DecidableEq

/-- Recover the signed vectors from the inverse charts. The odd chart uses the
chosen inverse of 2 in the residue ring. -/
def decode [Add α] [Sub α] [Mul α] [OfNat α 0] (half : α)
    (k : Chart) (m : Matrix α) : Vec α × Vec α :=
  match k with
  | .even => ((m.d+m.a,m.b-m.c),(m.d-m.a,0-m.c-m.b))
  | .odd =>
      let dx := m.a+m.b
      let dy := m.a-m.b
      let sx := m.d-m.c
      let sy := m.d+m.c
      ((half*(sx+dx),half*(sy+dy)),(half*(sx-dx),half*(sy-dy)))

def mapVectors (f : α → β) (p : Vec α × Vec α) : Vec β × Vec β :=
  ((f p.1.1,f p.1.2),(f p.2.1,f p.2.2))

theorem decode_reduce3 (k : Chart) (m : Matrix R15) :
    mapVectors reduce3 (decode 8 k m)=decode 2 k (splitMatrix m).1 := by
  cases k <;>
    simp only [decode,mapVectors,splitMatrix,Matrix.map,
      (reduce3_ops _ _).1,(reduce3_ops _ _).2.1,(reduce3_ops _ _).2.2] <;> rfl

theorem decode_reduce5 (k : Chart) (m : Matrix R15) :
    mapVectors reduce5 (decode 8 k m)=decode 3 k (splitMatrix m).2 := by
  cases k <;>
    simp only [decode,mapVectors,splitMatrix,Matrix.map,
      (reduce5_ops _ _).1,(reduce5_ops _ _).2.1,(reduce5_ops _ _).2.2] <;> rfl

theorem norm_reduce3 (v : Vec R15) : reduce3 (norm v)=norm (reduce3 v.1,reduce3 v.2) := by
  simp only [norm,(reduce3_ops _ _).1,(reduce3_ops _ _).2.2]

theorem norm_reduce5 (v : Vec R15) : reduce5 (norm v)=norm (reduce5 v.1,reduce5 v.2) := by
  simp only [norm,(reduce5_ops _ _).1,(reduce5_ops _ _).2.2]

def constraints [Add α] [Sub α] [Mul α] [OfNat α 0]
    (half : α) (k : Chart) (m : Matrix α) (determinant u v : α) : Prop :=
  m.det=determinant ∧ norm (decode half k m).1=u ∧ norm (decode half k m).2=v

theorem constraints_iff (k : Chart) (m : Matrix R15) (determinant u v : R15) :
    constraints 8 k m determinant u v ↔
      constraints 2 k (splitMatrix m).1 (reduce3 determinant) (reduce3 u) (reduce3 v) ∧
      constraints 3 k (splitMatrix m).2 (reduce5 determinant) (reduce5 u) (reduce5 v) := by
  have l3 := congrArg Prod.fst (decode_reduce3 k m)
  have l5 := congrArg Prod.fst (decode_reduce5 k m)
  have r3 := congrArg Prod.snd (decode_reduce3 k m)
  have r5 := congrArg Prod.snd (decode_reduce5 k m)
  simp only [constraints,scalar_eq_iff,det_reduce3,det_reduce5,norm_reduce3,norm_reduce5]
  change
    (((splitMatrix m).1.det=reduce3 determinant ∧ (splitMatrix m).2.det=reduce5 determinant) ∧
      (norm (mapVectors reduce3 (decode 8 k m)).1=reduce3 u ∧
        norm (mapVectors reduce5 (decode 8 k m)).1=reduce5 u) ∧
      (norm (mapVectors reduce3 (decode 8 k m)).2=reduce3 v ∧
        norm (mapVectors reduce5 (decode 8 k m)).2=reduce5 v)) ↔ _
  rw [l3,l5,r3,r5]
  constructor
  · rintro ⟨⟨d3,d5⟩,⟨u3,u5⟩,⟨v3,v5⟩⟩
    exact ⟨⟨d3,u3,v3⟩,⟨d5,u5,v5⟩⟩
  · rintro ⟨⟨d3,u3,v3⟩,⟨d5,u5,v5⟩⟩
    exact ⟨⟨d3,d5⟩,⟨u3,u5⟩,⟨v3,v5⟩⟩

end JointCRT
