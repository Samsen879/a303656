import Std

namespace EvenHalfGap

structure Vec where
  x : Int
  y : Int
  deriving Repr, DecidableEq

def Vec.norm (v : Vec) : Int := v.x*v.x + v.y*v.y

def zeroVec : Vec := ⟨0,0⟩

theorem Vec.ext {v w : Vec} (hx : v.x = w.x) (hy : v.y = w.y) : v = w := by
  cases v
  cases w
  cases hx
  cases hy
  rfl

private theorem square_nonnegative (n : Int) : 0 ≤ n*n := by
  by_cases h : 0 ≤ n
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem Vec.norm_nonnegative (v : Vec) : 0 ≤ v.norm :=
  Int.add_nonneg (square_nonnegative _) (square_nonnegative _)

theorem Vec.norm_zero (v : Vec) : v.norm = 0 ↔ v = zeroVec := by
  constructor
  · intro h
    have hx := square_nonnegative v.x
    have hy := square_nonnegative v.y
    have h : v.x*v.x + v.y*v.y = 0 := h
    have zx : v.x*v.x = 0 := by omega
    have zy : v.y*v.y = 0 := by omega
    exact Vec.ext ((Int.mul_eq_zero.mp zx).elim id id) ((Int.mul_eq_zero.mp zy).elim id id)
  · rintro rfl
    rfl

structure SignedPair where
  u : Vec
  v : Vec
  deriving Repr, DecidableEq

def SignedPair.gap (p : SignedPair) : Int := p.u.norm - p.v.norm

structure Matrix where
  a : Int
  b : Int
  c : Int
  d : Int
  deriving Repr, DecidableEq

def Matrix.det (m : Matrix) : Int := m.a*m.d - m.b*m.c

def Matrix.frob (m : Matrix) : Int := m.a*m.a + m.b*m.b + m.c*m.c + m.d*m.d

theorem Matrix.ext {m n : Matrix} (ha : m.a = n.a) (hb : m.b = n.b)
    (hc : m.c = n.c) (hd : m.d = n.d) : m = n := by
  cases m
  cases n
  cases ha
  cases hb
  cases hc
  cases hd
  rfl

structure SumDiff where
  dx : Int
  dy : Int
  sx : Int
  sy : Int

theorem SumDiff.ext {z w : SumDiff} (hx : z.dx = w.dx) (hy : z.dy = w.dy)
    (hsx : z.sx = w.sx) (hsy : z.sy = w.sy) : z = w := by
  cases z
  cases w
  cases hx
  cases hy
  cases hsx
  cases hsy
  rfl

def SumDiff.dot (z : SumDiff) : Int := z.dx*z.sx + z.dy*z.sy

def SumDiff.squares (z : SumDiff) : Int := z.dx*z.dx + z.dy*z.dy + z.sx*z.sx + z.sy*z.sy

def SumDiff.odd (z : SumDiff) : Prop := z.dx%2=1 ∧ z.dy%2=1 ∧ z.sx%2=1 ∧ z.sy%2=1

def SignedPair.sumDiff (p : SignedPair) : SumDiff :=
  ⟨p.u.x-p.v.x,p.u.y-p.v.y,p.u.x+p.v.x,p.u.y+p.v.y⟩

def SumDiff.toPair (z : SumDiff) : SignedPair :=
  ⟨⟨(z.sx+z.dx)/2,(z.sy+z.dy)/2⟩,⟨(z.sx-z.dx)/2,(z.sy-z.dy)/2⟩⟩

def Matrix.sumDiff (m : Matrix) : SumDiff :=
  ⟨m.a+m.b,m.a-m.b,m.d-m.c,m.d+m.c⟩

def SumDiff.toMatrix (z : SumDiff) : Matrix :=
  ⟨(z.dx+z.dy)/2,(z.dx-z.dy)/2,(z.sy-z.sx)/2,(z.sy+z.sx)/2⟩

theorem SignedPair.toPair_sumDiff (p : SignedPair) : p.sumDiff.toPair = p := by
  cases p with
  | mk u v =>
    have hu : (SignedPair.sumDiff ⟨u,v⟩).toPair.u = u := by
      apply Vec.ext <;> simp only [SignedPair.sumDiff,SumDiff.toPair] <;> omega
    have hv : (SignedPair.sumDiff ⟨u,v⟩).toPair.v = v := by
      apply Vec.ext <;> simp only [SignedPair.sumDiff,SumDiff.toPair] <;> omega
    cases hs : (SignedPair.sumDiff ⟨u,v⟩).toPair
    rw [hs] at hu hv
    cases hu
    cases hv
    rfl

theorem Matrix.toMatrix_sumDiff (m : Matrix) : m.sumDiff.toMatrix = m := by
  apply Matrix.ext <;> simp only [Matrix.sumDiff,SumDiff.toMatrix] <;> omega

theorem SumDiff.sumDiff_toPair (z : SumDiff) (odd : z.odd) : z.toPair.sumDiff = z := by
  obtain ⟨hx,hy,hs,ht⟩ := odd
  apply SumDiff.ext <;> simp only [SumDiff.toPair,SignedPair.sumDiff] <;> omega

theorem SumDiff.sumDiff_toMatrix (z : SumDiff) (odd : z.odd) : z.toMatrix.sumDiff = z := by
  obtain ⟨hx,hy,hs,ht⟩ := odd
  apply SumDiff.ext <;> simp only [SumDiff.toMatrix,Matrix.sumDiff] <;> omega

theorem SignedPair.dot_sumDiff (p : SignedPair) : p.sumDiff.dot = p.gap := by
  simp only [SignedPair.sumDiff,SumDiff.dot,SignedPair.gap,Vec.norm,
    Int.mul_add,Int.mul_sub,Int.mul_comm]
  omega

theorem Matrix.dot_sumDiff (m : Matrix) : m.sumDiff.dot = 2*m.det := by
  simp only [Matrix.sumDiff,SumDiff.dot,Matrix.det,
    Int.mul_add,Int.mul_sub,Int.mul_comm]
  omega

theorem SignedPair.squares_sumDiff (p : SignedPair) :
    p.sumDiff.squares = 2*(p.u.norm+p.v.norm) := by
  simp only [SignedPair.sumDiff,SumDiff.squares,Vec.norm,
    Int.add_mul,Int.mul_add,Int.mul_sub,Int.mul_comm]
  omega

theorem Matrix.squares_sumDiff (m : Matrix) : m.sumDiff.squares = 2*m.frob := by
  simp only [Matrix.sumDiff,SumDiff.squares,Matrix.frob,
    Int.add_mul,Int.mul_add,Int.mul_sub,Int.mul_comm]
  omega

end EvenHalfGap
