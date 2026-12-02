import Std

namespace Mod3Twist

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

def Matrix.parity (m : Matrix) : Prop :=
  (m.a%2=1 ∧ m.b%2=0 ∧ m.c%2=0 ∧ m.d%2=1) ∨
  (m.a%2=0 ∧ m.b%2=1 ∧ m.c%2=1 ∧ m.d%2=0)

instance (m : Matrix) : Decidable m.parity := by
  unfold Matrix.parity
  infer_instance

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

private theorem square_mod_two (x : Int) : (x*x)%2 = x%2 := by
  rw [Int.mul_emod x x 2]
  have h : x%2=0 ∨ x%2=1 := by omega
  rcases h with h | h <;> simp [h]

private theorem evenProduct (x y : Int) (hx : x%2=0) (hy : y%2=0) : (x*y)%4=0 := by
  have h1 : x%4=0 ∨ x%4=2 := by omega
  have h2 : y%4=0 ∨ y%4=2 := by omega
  rw [Int.mul_emod x y 4]
  rcases h1 with h1 | h1 <;> rcases h2 with h2 | h2 <;> simp [h1,h2]

theorem SumDiff.odd_of_dot {z : SumDiff} {H : Int} (od : H%2=1)
    (dot : z.dot=2*H) (parx : z.dx%2=z.sx%2) (pary : z.dy%2=z.sy%2) :
    z.odd := by
  have evenDot : z.dot%2=0 := by omega
  have mx : (z.dx*z.sx)%2=z.dx%2 := by
    rw [Int.mul_emod z.dx z.sx 2,← parx,← Int.mul_emod z.dx z.dx 2,square_mod_two]
  have my : (z.dy*z.sy)%2=z.dy%2 := by
    rw [Int.mul_emod z.dy z.sy 2,← pary,← Int.mul_emod z.dy z.dy 2,square_mod_two]
  unfold SumDiff.dot at evenDot
  rw [Int.add_emod,mx,my] at evenDot
  have same : z.dx%2=z.dy%2 := by omega
  have hx : z.dx%2=1 := by
    by_cases zero : z.dx%2=0
    · have zdy : z.dy%2=0 := by omega
      have zsx : z.sx%2=0 := by omega
      have zsy : z.sy%2=0 := by omega
      have modFour : z.dot%4=0 := by
        unfold SumDiff.dot
        rw [Int.add_emod,evenProduct _ _ zero zsx,evenProduct _ _ zdy zsy]
        decide
      omega
    · omega
  exact ⟨hx,by omega,by omega,by omega⟩

theorem SignedPair.odd_sumDiff {p : SignedPair} {H : Int} (oh : H%2=1)
    (gap : p.gap=2*H) : p.sumDiff.odd := by
  apply SumDiff.odd_of_dot oh (p.dot_sumDiff.trans gap)
  · change (p.u.x-p.v.x)%2 = (p.u.x+p.v.x)%2
    omega
  · change (p.u.y-p.v.y)%2 = (p.u.y+p.v.y)%2
    omega

theorem Matrix.odd_sumDiff (m : Matrix) (allowed : m.parity) : m.sumDiff.odd := by
  unfold Matrix.parity at allowed
  unfold Matrix.sumDiff SumDiff.odd
  rcases allowed with ⟨ha,hb,hc,hd⟩ | ⟨ha,hb,hc,hd⟩ <;>
    simp only <;> exact ⟨by omega,by omega,by omega,by omega⟩

theorem Matrix.parity_of_odd_sumDiff (m : Matrix) (odd : m.sumDiff.odd)
    (detOdd : m.det%2=1) : m.parity := by
  have ha : (m.a+m.b)%2=1 := odd.1
  have hc : (m.d+m.c)%2=1 := odd.2.2.2
  have hd : ((m.a%2)*(m.d%2)-(m.b%2)*(m.c%2))%2=1 := by
    simpa only [Matrix.det,Int.sub_emod,Int.mul_emod,Int.emod_emod] using detOdd
  by_cases ae : m.a%2=0
  · have bo : m.b%2=1 := by omega
    simp only [ae,bo,Int.zero_mul,Int.one_mul,Int.zero_sub] at hd
    have co : m.c%2=1 := by omega
    exact Or.inr ⟨ae,bo,co,by omega⟩
  · have ao : m.a%2=1 := by omega
    have be : m.b%2=0 := by omega
    simp only [ao,be,Int.one_mul,Int.zero_mul,Int.sub_zero,Int.emod_emod] at hd
    exact Or.inl ⟨ao,be,by omega,hd⟩

abbrev Gap (H : Int) := {p : SignedPair // p.gap=2*H}
abbrev Determinant (H : Int) := {m : Matrix // m.det=H ∧ m.parity}

def forward {H : Int} (odd : H%2=1) (p : Gap H) : Determinant H := by
  let z := p.val.sumDiff
  have oz := SignedPair.odd_sumDiff odd p.property
  have back : z.toMatrix.sumDiff = z := z.sumDiff_toMatrix oz
  have dot := z.toMatrix.dot_sumDiff
  rw [back,p.val.dot_sumDiff,p.property] at dot
  have eq : z.toMatrix.det=H := by omega
  exact ⟨z.toMatrix,eq,Matrix.parity_of_odd_sumDiff _ (back.symm ▸ oz) (eq.symm ▸ odd)⟩

def inverse {H : Int} (m : Determinant H) : Gap H := by
  let z := m.val.sumDiff
  have oz := m.val.odd_sumDiff m.property.2
  have back : z.toPair.sumDiff = z := z.sumDiff_toPair oz
  have dot := z.toPair.dot_sumDiff
  rw [back,m.val.dot_sumDiff,m.property.1] at dot
  exact ⟨z.toPair,dot.symm⟩

theorem inverse_forward {H : Int} (odd : H%2=1) (p : Gap H) :
    inverse (forward odd p) = p := by
  apply Subtype.ext
  change p.val.sumDiff.toMatrix.sumDiff.toPair = p.val
  rw [SumDiff.sumDiff_toMatrix _ (SignedPair.odd_sumDiff odd p.property),p.val.toPair_sumDiff]

theorem forward_inverse {H : Int} (odd : H%2=1) (m : Determinant H) :
    forward odd (inverse m) = m := by
  apply Subtype.ext
  change m.val.sumDiff.toPair.sumDiff.toMatrix = m.val
  rw [SumDiff.sumDiff_toPair _ (m.val.odd_sumDiff m.property.2),m.val.toMatrix_sumDiff]

theorem frobenius {H : Int} (odd : H%2=1) (p : Gap H) :
    (forward odd p).val.frob = p.val.u.norm+p.val.v.norm := by
  have m := p.val.sumDiff.toMatrix.squares_sumDiff
  rw [SumDiff.sumDiff_toMatrix _ (SignedPair.odd_sumDiff odd p.property),p.val.squares_sumDiff] at m
  change p.val.sumDiff.toMatrix.frob = _
  omega

end Mod3Twist
