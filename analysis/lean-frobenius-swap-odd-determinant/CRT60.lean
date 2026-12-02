import Swap
import ProductCount

namespace FrobSwap

open JointCRT

abbrev R60 := Fin 60
abbrev M15 := Matrix R15
abbrev M60 := Matrix R60

def reduce4 (x : R60) : R4 := Fin.ofNat 4 x.val
def reduce15 (x : R60) : R15 := Fin.ofNat 15 x.val
def join60 (x : R4) (y : R15) : R60 := Fin.ofNat 60 (45*x.val+16*y.val)

theorem join60_split : ∀ x : R60, join60 (reduce4 x) (reduce15 x)=x := by
  decide +kernel

theorem split60_join : ∀ x : R4, ∀ y : R15,
    (reduce4 (join60 x y),reduce15 (join60 x y))=(x,y) := by
  decide +kernel

theorem scalar60_eq (x y : R60) : x=y ↔ reduce4 x=reduce4 y ∧ reduce15 x=reduce15 y := by
  constructor
  · rintro rfl
    exact ⟨rfl,rfl⟩
  · rintro ⟨p,q⟩
    calc
      x = join60 (reduce4 x) (reduce15 x) := (join60_split x).symm
      _ = join60 (reduce4 y) (reduce15 y) := by rw [p,q]
      _ = y := join60_split y

def splitM60 (m : M60) : M4 × M15 := (m.map reduce4,m.map reduce15)

def joinM60 (x : M4) (y : M15) : M60 :=
  ⟨join60 x.a y.a,join60 x.b y.b,join60 x.c y.c,join60 x.d y.d⟩

theorem joinM60_split (m : M60) : joinM60 (splitM60 m).1 (splitM60 m).2=m :=
  Matrix.ext (join60_split m.a) (join60_split m.b) (join60_split m.c) (join60_split m.d)

theorem splitM60_join (x : M4) (y : M15) : splitM60 (joinM60 x y)=(x,y) :=
  Prod.ext
    (Matrix.ext (congrArg Prod.fst (split60_join x.a y.a))
      (congrArg Prod.fst (split60_join x.b y.b)) (congrArg Prod.fst (split60_join x.c y.c))
      (congrArg Prod.fst (split60_join x.d y.d)))
    (Matrix.ext (congrArg Prod.snd (split60_join x.a y.a))
      (congrArg Prod.snd (split60_join x.b y.b)) (congrArg Prod.snd (split60_join x.c y.c))
      (congrArg Prod.snd (split60_join x.d y.d)))

set_option maxRecDepth 26000 in
set_option maxHeartbeats 0 in
private theorem scalar60_ops : ∀ x y : R60,
    (reduce4 (x-y)=reduce4 x-reduce4 y ∧ reduce4 (x*y)=reduce4 x*reduce4 y) ∧
    (reduce15 (x-y)=reduce15 x-reduce15 y ∧ reduce15 (x*y)=reduce15 x*reduce15 y) := by
  decide +kernel

theorem det_to4 (m : M60) : reduce4 m.det=(splitM60 m).1.det := by
  simp only [Matrix.det,splitM60,Matrix.map,(scalar60_ops _ _).1.1,(scalar60_ops _ _).1.2]

theorem det_to15 (m : M60) : reduce15 m.det=(splitM60 m).2.det := by
  simp only [Matrix.det,splitM60,Matrix.map,(scalar60_ops _ _).2.1,(scalar60_ops _ _).2.2]

def flip60 (t : Pattern) (m : M60) : M60 :=
  joinM60 (flip t (splitM60 m).1) (splitM60 m).2

theorem flip60_split (t : Pattern) (m : M60) :
    splitM60 (flip60 t m)=(flip t (splitM60 m).1,(splitM60 m).2) :=
  splitM60_join _ _

theorem flip60_involutive (t : Pattern) (m : M60) : flip60 t (flip60 t m)=m := by
  unfold flip60
  rw [splitM60_join,flip_involutive,joinM60_split]

theorem flip60_det (t : Pattern) (m : M60) (h : Good t (splitM60 m).1) :
    (flip60 t m).det=m.det := by
  rw [scalar60_eq,det_to4,det_to4,det_to15,det_to15,flip60_split]
  exact ⟨flip_det t _ h,rfl⟩

def Local4 (t : Pattern) (d : R4) (f : Nat) (m : M4) : Prop :=
  Good t m ∧ m.det=d ∧ frob8 m=f

def Pinned (t : Pattern) (d : R60) (f : Nat) (q : M15 → Prop) (m : M60) : Prop :=
  Good t (splitM60 m).1 ∧ m.det=d ∧ frob8 (splitM60 m).1=f ∧ q (splitM60 m).2

theorem pinned_iff_product (t : Pattern) (d : R60) (f : Nat) (q : M15 → Prop) (m : M60) :
    Pinned t d f q m ↔ Local4 t (reduce4 d) f (splitM60 m).1 ∧
      ((splitM60 m).2.det=reduce15 d ∧ q (splitM60 m).2) := by
  simp only [Pinned,Local4,scalar60_eq,det_to4,det_to15]
  constructor
  · rintro ⟨h,⟨d4,d15⟩,frob,oddPin⟩
    exact ⟨⟨h,d4,frob⟩,d15,oddPin⟩
  · rintro ⟨⟨h,d4,frob⟩,d15,oddPin⟩
    exact ⟨h,⟨d4,d15⟩,frob,oddPin⟩

abbrev Fiber60 (t : Pattern) (d : R60) (f : Nat) (q : M15 → Prop) :=
  {m : M60 // Pinned t d f q m}

def swap60 {t : Pattern} {d : R60} {f : Nat} {q : M15 → Prop}
    (m : Fiber60 t d f q) : Fiber60 t d ((f+4)%8) q := by
  have h := m.property.1
  have det := m.property.2.1
  have frob := m.property.2.2.1
  have oddPin := m.property.2.2.2
  refine ⟨flip60 t m.val,?_,(flip60_det t m.val h).trans det,?_,?_⟩
  · rw [flip60_split,flip_good]
    exact h
  · rw [flip60_split,flip_frob8 t _ h,frob]
  · rw [flip60_split]
    exact oddPin

theorem swap60_inverse_2 {t : Pattern} {d : R60} {q : M15 → Prop} (m : Fiber60 t d 2 q) :
    swap60 (swap60 m)=m := Subtype.ext (flip60_involutive t m.val)

theorem swap60_inverse_6 {t : Pattern} {d : R60} {q : M15 → Prop} (m : Fiber60 t d 6 q) :
    swap60 (swap60 m)=m := Subtype.ext (flip60_involutive t m.val)

def enumerate60 (xs : List M4) (ys : List M15) : List M60 :=
  (cartesian xs ys).map (fun p => joinM60 p.1 p.2)

theorem product_count60 (xs : List M4) (ys : List M15)
    (p : M4 → Bool) (q : M15 → Bool) :
    ((enumerate60 xs ys).filter (fun m => p (splitM60 m).1 && q (splitM60 m).2)).length =
      (xs.filter p).length*(ys.filter q).length := by
  simp only [enumerate60,List.filter_map,List.length_map,← cartesian_length]
  rw [← filter_cartesian xs ys p q]
  congr 1
  apply List.filter_congr
  intro pair _
  simp [splitM60_join]

end FrobSwap
