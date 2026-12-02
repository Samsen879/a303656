import Std

namespace SplitFive

structure Vec (α : Type) where
  x : α
  y : α
  deriving Repr, DecidableEq

structure Matrix (α : Type) where
  a : α
  b : α
  c : α
  d : α
  deriving Repr, DecidableEq

theorem Matrix.ext {α : Type} {m n : Matrix α} (ha : m.a=n.a) (hb : m.b=n.b)
    (hc : m.c=n.c) (hd : m.d=n.d) : m=n := by
  cases m
  cases n
  cases ha
  cases hb
  cases hc
  cases hd
  rfl

def Matrix.map (f : α → β) (m : Matrix α) : Matrix β := ⟨f m.a,f m.b,f m.c,f m.d⟩

def Vec.map (f : α → β) (v : Vec α) : Vec β := ⟨f v.x,f v.y⟩

def zeroVec [OfNat α 0] : Vec α := ⟨0,0⟩

def zeroMatrix [OfNat α 0] : Matrix α := ⟨0,0,0,0⟩

def Vec.norm [Mul α] [Add α] (v : Vec α) : α := v.x*v.x+v.y*v.y

def Matrix.det [Mul α] [Sub α] (m : Matrix α) : α := m.a*m.d-m.b*m.c

def Matrix.frob [Mul α] [Add α] (m : Matrix α) : α := m.a*m.a+m.b*m.b+m.c*m.c+m.d*m.d

abbrev F5 := Fin 5

def residue (x : Int) : F5 := ⟨(x%5).toNat,by omega⟩

def residueMatrix (m : Matrix Int) : Matrix F5 := m.map residue

def split (v : Vec F5) : Vec F5 := ⟨v.x+2*v.y,v.x-2*v.y⟩

def unsplit (v : Vec F5) : Vec F5 := ⟨3*(v.x+v.y),4*(v.x-v.y)⟩

theorem split_inverse : ∀ x y : F5, unsplit (split ⟨x,y⟩)=⟨x,y⟩ ∧
    split (unsplit ⟨x,y⟩)=⟨x,y⟩ := by
  decide +kernel

theorem norm_factors : ∀ x y : F5, (Vec.mk x y).norm=(x+2*y)*(x-2*y) := by
  decide +kernel

theorem isotropic_lines : ∀ x y : F5, (Vec.mk x y).norm=0 ↔ x+2*y=0 ∨ x-2*y=0 := by
  decide +kernel

inductive Chart where
  | even | odd
  deriving Repr, DecidableEq

/-- Conversion modulo 5. The inverse of 2 is 3. -/
def decode (chart : Chart) (m : Matrix F5) : Vec F5 × Vec F5 :=
  match chart with
  | .even => (⟨m.d+m.a,m.b-m.c⟩,⟨m.d-m.a,0-m.c-m.b⟩)
  | .odd =>
      let dx := m.a+m.b
      let dy := m.a-m.b
      let sx := m.d-m.c
      let sy := m.d+m.c
      (⟨3*(sx+dx),3*(sy+dy)⟩,⟨3*(sx-dx),3*(sy-dy)⟩)

def encode (chart : Chart) (p : Vec F5 × Vec F5) : Matrix F5 :=
  let u := p.1
  let v := p.2
  let dx := u.x-v.x
  let dy := u.y-v.y
  let sx := u.x+v.x
  let sy := u.y+v.y
  match chart with
  | .even => ⟨3*dx,3*dy,0-3*sy,3*sx⟩
  | .odd => ⟨3*(dx+dy),3*(dx-dy),3*(sy-sx),3*(sy+sx)⟩

def Chart.gap (chart : Chart) (det : F5) : F5 :=
  match chart with
  | .even => 4*det
  | .odd => 2*det

def Chart.norms (chart : Chart) (r : F5) : F5 :=
  match chart with
  | .even => 2*r
  | .odd => r

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem decode_specs : ∀ a b c d : F5,
    let m : Matrix F5 := ⟨a,b,c,d⟩
    (encode .even (decode .even m)=m ∧
      (decode .even m).1.norm-(decode .even m).2.norm=Chart.even.gap m.det ∧
      (decode .even m).1.norm+(decode .even m).2.norm=Chart.even.norms m.frob) ∧
    (encode .odd (decode .odd m)=m ∧
      (decode .odd m).1.norm-(decode .odd m).2.norm=Chart.odd.gap m.det ∧
      (decode .odd m).1.norm+(decode .odd m).2.norm=Chart.odd.norms m.frob) := by
  decide +kernel

set_option maxRecDepth 16000 in
set_option maxHeartbeats 0 in
theorem encode_specs : ∀ a b c d : F5,
    let p : Vec F5 × Vec F5 := (⟨a,b⟩,⟨c,d⟩)
    decode .even (encode .even p)=p ∧ decode .odd (encode .odd p)=p := by
  decide +kernel

end SplitFive
