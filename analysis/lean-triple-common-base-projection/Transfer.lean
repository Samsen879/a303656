import Companion
import Chart

namespace CommonProjection

open RankOneLine RankTwoPivot

/-- A third vector is encoded by a point on the specified lattice circle. -/
def OnCircle (p : Pivot) (v x : Vec) : Prop :=
  InLattice p.B x ∧ x.norm=p.B.A*(v.norm+p.h₂)

def parameters (p : Pivot) (v x : Vec) : Int × Int :=
  p.B.coordinates ((unproject p.B x).sub v)

theorem parameters_formula (p : Pivot) (v x : Vec) (dot : v.dot p.B.w=p.u₀)
    (valid : InLattice p.B x) :
    let a := (parameters p v x).1
    let b := (parameters p v x).2
    b=x.y-p.B.w.det v ∧ p.B.A*a=x.x-p.u₀-p.B.C*b ∧
      a=(x.x-p.u₀-p.B.C*b)/p.B.A := by
  let z := (unproject p.B x).sub v
  let ab := p.B.coordinates z
  have hv : project p.B v=⟨p.u₀,p.B.w.det v⟩ := Vec.ext dot rfl
  have h := congrArg (project p.B) (p.B.vector_coordinates z)
  rw [project_vector] at h
  change (⟨p.B.eta ab.1 ab.2,ab.2⟩ : Vec)=project p.B ((unproject p.B x).sub v) at h
  rw [project_sub,project_unproject p.B x valid,hv] at h
  have hy : ab.2=x.y-p.B.w.det v := congrArg Vec.y h
  have hx : p.B.eta ab.1 ab.2=x.x-p.u₀ := congrArg Vec.x h
  have aeq : p.B.A*ab.1=x.x-p.u₀-p.B.C*ab.2 := by
    unfold Basis.eta at hx
    rw [Int.mul_comm ab.2 p.B.C] at hx
    omega
  refine ⟨hy,aeq,?_⟩
  change ab.1=(x.x-p.u₀-p.B.C*ab.2)/p.B.A
  rw [← aeq,Int.mul_ediv_cancel_left _ (by have := p.B.A_pos; omega)]

theorem circle_realizes (p : Pivot) (v x : Vec) (dot : v.dot p.B.w=p.u₀)
    (h : OnCircle p v x) : p.Realizes (parameters p v x).1 (parameters p v x).2 v := by
  have equality := (inverse_norm p.B x h.1).trans h.2
  have norm := Int.eq_of_mul_eq_mul_left (show p.B.A≠0 by have := p.B.A_pos; omega) equality
  refine ⟨(p.first_iff_dot v).mpr dot,?_⟩
  unfold parameters
  rw [p.B.vector_coordinates,Vec.add_sub,norm]
  omega

theorem circle_full (p : Pivot) (v x : Vec) (dot : v.dot p.B.w=p.u₀)
    (h : OnCircle p v x) :
    let a := (parameters p v x).1
    let b := (parameters p v x).2
    p.Full a b ∧ p.h₂-((unproject p.B x).sub v).norm-2*a*p.u₀=2*b*(v.dot p.B.q) := by
  let a := (parameters p v x).1
  let b := (parameters p v x).2
  have real : p.Realizes a b v := circle_realizes p v x dot h
  have span : p.B.vector a b=(unproject p.B x).sub v := p.B.vector_coordinates _
  have eq : 2*b*(v.dot p.B.q)=p.numerator a b := (p.second_iff_dot a b v dot).mp real.2
  rw [numerator_gap,span] at eq
  exact ⟨p.full_of_realizes a b v real,eq.symm⟩

theorem chart_circle (p : Pivot) (v : Vec) (a b : Int) (h : p.Realizes a b v) :
    OnCircle p v (project p.B (v.add (p.B.vector a b))) := by
  refine ⟨project_lattice _ _,?_⟩
  rw [projection_norm]
  congr 1
  have eg := h.2
  omega

theorem chart_parameters (p : Pivot) (v : Vec) (a b : Int) :
    parameters p v (project p.B (v.add (p.B.vector a b)))=(a,b) := by
  unfold parameters
  rw [unproject_project]
  have sub : (v.add (p.B.vector a b)).sub v=p.B.vector a b := by
    apply Vec.ext <;> simp only [Vec.sub,Vec.add] <;> omega
  rw [sub,p.B.coordinates_vector]

def rhoInCut (p : Pivot) (c : Window) (rho : Int) : Prop :=
  p.B.A*c.low≤p.u₀^2+rho^2 ∧ p.u₀^2+rho^2≤p.B.A*c.high

theorem cut_rho_iff (p : Pivot) (c : Window) (rho : Int) (pos : 0<c.D)
    (h : RhoClass p.B p.u₀ rho) :
    c.Contains (baseOfRho p.B p.u₀ rho) ↔ rhoInCut p c rho := by
  rw [floor_cut _ _ pos]
  unfold rhoInCut
  rw [← base_norm p.B p.u₀ rho h,Int.mul_le_mul_left p.B.A_pos,Int.mul_le_mul_left p.B.A_pos]

end CommonProjection
