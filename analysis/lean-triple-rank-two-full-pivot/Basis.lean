import Geometry

namespace RankTwoPivot

open RankOneLine

/-- An oriented integer basis given by a signed primitive pivot and a companion. -/
structure Basis where
  w : Vec
  q : Vec
  det_one : w.det q=1

def Basis.dualW (B : Basis) : Vec := ⟨B.q.y,-B.q.x⟩

theorem Basis.dual_dot_w (B : Basis) : B.dualW.dot B.w=1 := by
  have h := B.det_one
  unfold Vec.det at h
  simp only [Basis.dualW,Vec.dot]
  grind

theorem Basis.dual_perp (B : Basis) : B.dualW.perp=B.q := by
  apply Vec.ext <;> simp [Basis.dualW,Vec.perp]

theorem Basis.dual_det (B : Basis) (v : Vec) : B.dualW.det v=v.dot B.q := by
  simp only [Basis.dualW,Vec.det,Vec.dot]
  grind

theorem Basis.dual_dot (B : Basis) (v : Vec) : B.dualW.dot v=v.det B.q := by
  simp only [Basis.dualW,Vec.dot,Vec.det]
  grind

def Basis.vector (B : Basis) (a b : Int) : Vec := (B.w.scale a).add (B.q.scale b)

def Basis.coordinates (B : Basis) (d : Vec) : Int × Int := (d.det B.q,B.w.det d)

theorem Basis.vector_coordinates (B : Basis) (d : Vec) :
    B.vector (B.coordinates d).1 (B.coordinates d).2=d := by
  have h := parallel_coordinates B.w B.dualW d B.dual_dot_w
  rw [B.dual_perp,B.dual_dot] at h
  exact h.symm

theorem Basis.coordinates_vector (B : Basis) (a b : Int) :
    B.coordinates (B.vector a b)=(a,b) := by
  have h := B.det_one
  unfold Vec.det at h
  apply Prod.ext
  · simp only [Basis.coordinates,Basis.vector,Vec.add,Vec.scale,Vec.det]
    grind
  · simp only [Basis.coordinates,Basis.vector,Vec.add,Vec.scale,Vec.det]
    grind

def Basis.recover (B : Basis) (r s : Int) : Vec := line B.w B.dualW r s

theorem Basis.recover_dot_w (B : Basis) (r s : Int) : (B.recover r s).dot B.w=r :=
  line_dot B.w B.dualW r s B.dual_dot_w

theorem Basis.recover_dot_q (B : Basis) (r s : Int) : (B.recover r s).dot B.q=s := by
  rw [← B.dual_det]
  exact parameter_line B.w B.dualW r s B.dual_dot_w

theorem Basis.recover_dot_coordinates (B : Basis) (V : Vec) :
    B.recover (V.dot B.w) (V.dot B.q)=V := by
  rw [← B.dual_det]
  exact line_parameter B.w B.dualW V (V.dot B.w) B.dual_dot_w rfl

def Basis.A (B : Basis) : Int := B.w.norm
def Basis.C (B : Basis) : Int := B.q.dot B.w
def Basis.D (B : Basis) : Int := B.q.norm

theorem Basis.A_pos (B : Basis) : 0<B.A := primitive_norm_pos B.w ⟨B.dualW,B.dual_dot_w⟩

theorem Basis.gram (B : Basis) : B.A*B.D=B.C^2+1 := by
  have h := norm_dot_det B.w B.q
  rw [B.det_one] at h
  exact h

def Basis.eta (B : Basis) (a b : Int) : Int := B.A*a+b*B.C

theorem Basis.dot_vector (B : Basis) (v : Vec) (a b : Int) :
    v.dot (B.vector a b)=a*(v.dot B.w)+b*(v.dot B.q) := by
  simp only [Basis.vector,Vec.dot,Vec.add,Vec.scale]
  grind

theorem Basis.vector_norm (B : Basis) (a b : Int) :
    (B.vector a b).norm=B.A*a^2+2*a*b*B.C+b^2*B.D := by
  simp only [Basis.vector,Basis.A,Basis.C,Basis.D,Vec.dot,Vec.add,Vec.scale,Vec.norm,
    Int.pow_succ,Int.pow_zero,Int.one_mul]
  grind

theorem Basis.eta_dot (B : Basis) (a b : Int) : (B.vector a b).dot B.w=B.eta a b := by
  simp only [Basis.vector,Basis.A,Basis.C,Basis.eta,Vec.dot,Vec.add,Vec.scale,Vec.norm]
  grind

theorem Basis.eta_norm (B : Basis) (a b : Int) :
    B.A*(B.vector a b).norm=(B.eta a b)^2+b^2 := by
  have h := norm_dot_det B.w (B.vector a b)
  have det := congrArg Prod.snd (B.coordinates_vector a b)
  change B.w.det (B.vector a b)=b at det
  rw [B.eta_dot,det] at h
  exact h

theorem Basis.det_from_dots (B : Basis) (V : Vec) :
    B.w.det V=B.A*(V.dot B.q)-B.C*(V.dot B.w) := by
  have h := B.det_one
  unfold Vec.det at h
  simp only [Basis.A,Basis.C,Vec.norm,Vec.dot,Vec.det]
  grind

end RankTwoPivot
