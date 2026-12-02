import Std

namespace RankOneLine

structure Vec where
  x : Int
  y : Int
  deriving DecidableEq, Repr

def Vec.add (p q : Vec) : Vec := ⟨p.x+q.x,p.y+q.y⟩
def Vec.sub (p q : Vec) : Vec := ⟨p.x-q.x,p.y-q.y⟩
def Vec.scale (p : Vec) (k : Int) : Vec := ⟨k*p.x,k*p.y⟩
def Vec.perp (p : Vec) : Vec := ⟨-p.y,p.x⟩
def Vec.dot (p q : Vec) : Int := p.x*q.x+p.y*q.y
def Vec.det (p q : Vec) : Int := p.x*q.y-p.y*q.x
def Vec.norm (p : Vec) : Int := p.dot p

def zero : Vec := ⟨0,0⟩
def Primitive (w : Vec) : Prop := ∃ u : Vec, u.dot w=1
def Normalized (w : Vec) : Prop := 0<w.x ∨ w.x=0 ∧ 0<w.y
def Wedge (v : Vec) : Prop := 0≤v.x ∧ v.x≤v.y

theorem Vec.ext {p q : Vec} (hx : p.x=q.x) (hy : p.y=q.y) : p=q := by
  cases p
  cases q
  cases hx
  cases hy
  rfl

theorem Vec.add_sub (v u : Vec) : v.add (u.sub v)=u := by
  apply Vec.ext <;> simp only [Vec.add,Vec.sub] <;> omega

private theorem square_nonneg (x : Int) : 0≤x*x := by
  by_cases h : 0≤x
  · exact Int.mul_nonneg h h
  · exact Int.mul_nonneg_of_nonpos_of_nonpos (by omega) (by omega)

theorem Vec.norm_nonneg (v : Vec) : 0≤v.norm :=
  Int.add_nonneg (square_nonneg _) (square_nonneg _)

theorem Vec.norm_zero (v : Vec) : v.norm=0 ↔ v=zero := by
  constructor
  · intro h
    have a := square_nonneg v.x
    have b := square_nonneg v.y
    change v.x*v.x+v.y*v.y=0 at h
    exact Vec.ext ((Int.mul_eq_zero.mp (show v.x*v.x=0 by omega)).elim id id)
      ((Int.mul_eq_zero.mp (show v.y*v.y=0 by omega)).elim id id)
  · rintro rfl
    rfl

theorem primitive_norm_pos (w : Vec) (primitive : Primitive w) : 0<w.norm := by
  obtain ⟨u,one⟩ := primitive
  have h : w.norm≠0 := by
    intro zeroNorm
    have ws := (w.norm_zero).mp zeroNorm
    simp [ws,Vec.dot,zero] at one
  have nn := w.norm_nonneg
  omega

theorem norm_gap (v d : Vec) : (v.add d).norm-v.norm=2*v.dot d+d.norm := by
  simp only [Vec.norm,Vec.dot,Vec.add]
  grind

theorem multiple_gap (v w : Vec) (m : Int) :
    (v.add (w.scale m)).norm-v.norm=m*(2*(v.dot w)+m*w.norm) := by
  rw [norm_gap]
  simp only [Vec.dot,Vec.norm,Vec.scale]
  grind

theorem parallel_det (w : Vec) (m₁ m₂ : Int) : (w.scale m₁).det (w.scale m₂)=0 := by
  simp only [Vec.det,Vec.scale]
  grind

theorem dot_direction (w u v : Vec) (one : u.dot w=1) :
    v=(u.scale (v.dot w)).add (w.perp.scale (u.det v)) := by
  have h : u.x*w.x+u.y*w.y=1 := one
  apply Vec.ext
  · change v.x=(v.x*w.x+v.y*w.y)*u.x+(u.x*v.y-u.y*v.x)*(-w.y)
    grind
  · change v.y=(v.x*w.x+v.y*w.y)*u.y+(u.x*v.y-u.y*v.x)*w.x
    grind

theorem parallel_coordinates (w u d : Vec) (one : u.dot w=1) :
    d=(w.scale (u.dot d)).add (u.perp.scale (w.det d)) := by
  have h : u.x*w.x+u.y*w.y=1 := one
  apply Vec.ext
  · change d.x=(u.x*d.x+u.y*d.y)*w.x+(w.x*d.y-w.y*d.x)*(-u.y)
    grind
  · change d.y=(u.x*d.x+u.y*d.y)*w.y+(w.x*d.y-w.y*d.x)*u.x
    grind

theorem parallel_multiple (w u d : Vec) (one : u.dot w=1) (parallel : w.det d=0) :
    d=w.scale (u.dot d) := by
  have eq := parallel_coordinates w u d one
  rw [parallel] at eq
  exact eq.trans (by apply Vec.ext <;> simp [Vec.add,Vec.scale])

theorem multiple_coordinate (w u : Vec) (m : Int) (one : u.dot w=1) :
    u.dot (w.scale m)=m := by
  have h : u.x*w.x+u.y*w.y=1 := one
  simp only [Vec.dot,Vec.scale]
  grind

theorem parallel_multiple_unique (w u d : Vec) (one : u.dot w=1) (parallel : w.det d=0) :
    ∃ m : Int, d=w.scale m ∧ ∀ n : Int, d=w.scale n → n=m := by
  refine ⟨u.dot d,parallel_multiple w u d one parallel,?_⟩
  intro n hn
  rw [hn,multiple_coordinate w u n one]

/-- The dot and determinant coordinates have squared length |w|²|v|². -/
theorem norm_dot_det (w v : Vec) :
    w.norm*v.norm=(v.dot w)^2+(w.det v)^2 := by
  simp only [Vec.norm,Vec.dot,Vec.det,Int.pow_succ,Int.pow_zero,Int.one_mul]
  grind

def affine (w base : Vec) (z : Int) : Vec := base.add (w.perp.scale z)

theorem affine_dot (w base : Vec) (z : Int) : (affine w base z).dot w=base.dot w := by
  simp only [affine,Vec.add,Vec.perp,Vec.scale,Vec.dot]
  grind

theorem affine_det (w base : Vec) (z : Int) :
    w.det (affine w base z)=w.det base+w.norm*z := by
  simp only [affine,Vec.add,Vec.perp,Vec.scale,Vec.det,Vec.norm,Vec.dot]
  grind

theorem affine_norm (w base : Vec) (z : Int) :
    w.norm*(affine w base z).norm=(base.dot w)^2+(w.det base+w.norm*z)^2 := by
  rw [norm_dot_det,affine_dot,affine_det]

def line (w u : Vec) (q z : Int) : Vec := affine w (u.scale q) z

theorem line_dot (w u : Vec) (q z : Int) (one : u.dot w=1) :
    (line w u q z).dot w=q := by
  rw [line,affine_dot]
  have h : u.x*w.x+u.y*w.y=1 := one
  simp only [Vec.dot,Vec.scale]
  grind

theorem parameter_line (w u : Vec) (q z : Int) (one : u.dot w=1) :
    u.det (line w u q z)=z := by
  have h : u.x*w.x+u.y*w.y=1 := one
  simp only [line,affine,Vec.add,Vec.scale,Vec.det,Vec.perp]
  grind

theorem line_parameter (w u v : Vec) (q : Int) (one : u.dot w=1) (h : v.dot w=q) :
    line w u q (u.det v)=v := by
  rw [← h]
  exact (dot_direction w u v one).symm

theorem line_norm (w u : Vec) (q z : Int) (one : u.dot w=1) :
    w.norm*(line w u q z).norm=q^2+(w.det (u.scale q)+w.norm*z)^2 := by
  rw [norm_dot_det,line_dot w u q z one,line,affine_det]

/-- Each canonical wedge pulls back to two explicit linear inequalities in z. -/
theorem wedge_affine (w base : Vec) (m z : Int) :
    Wedge ((affine w base z).add (w.scale m)) ↔
      0≤base.x+z*(-w.y)+m*w.x ∧
        base.x+z*(-w.y)+m*w.x≤base.y+z*w.x+m*w.y := by
  rfl

/-- A primitive direction picked by first-nonzero-coordinate sign is unique on its line. -/
theorem normalized_direction_unique (w w' u u' : Vec) (p : u.dot w=1) (p' : u'.dot w'=1)
    (n : Normalized w) (n' : Normalized w') (collinear : w.det w'=0) : w'=w := by
  let k := u.dot w'
  have eq : w'=w.scale k := parallel_multiple w u w' p collinear
  have product : k*(u'.dot w)=1 := by
    rw [eq] at p'
    simp only [Vec.dot,Vec.scale] at p' ⊢
    grind
  have nonneg : 0≤k := by
    by_cases h : 0≤k
    · exact h
    · have neg : k<0 := by omega
      unfold Normalized at n n'
      rcases n with nx | ⟨nx,ny⟩
      · have bad : w'.x<0 := by
          rw [eq]
          exact Int.mul_neg_of_neg_of_pos neg nx
        omega
      · have x : w'.x=0 := by rw [eq]; simp [Vec.scale,nx]
        have bad : w'.y<0 := by
          rw [eq]
          exact Int.mul_neg_of_neg_of_pos neg ny
        omega
  have unit := Int.eq_one_of_mul_eq_one_right nonneg product
  rw [eq,unit]
  apply Vec.ext <;> simp [Vec.scale]

end RankOneLine
